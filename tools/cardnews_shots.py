#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""카드뉴스 검증용 렌더 + 표지 썸네일 생성.

  python3 tools/cardnews_shots.py 2026-12-02

- 로컬 HTTP 서버를 같은 프로세스에 띄워(스레드) 기사 페이지를 엽니다.
- 네 언어판 카드뉴스 컴포넌트를 1600x900 표지 썸네일로 캡처합니다.
- 데스크톱(1280) · 모바일(390) 전체 화면 스크린샷을 work/cardnews-shots/ 에 남깁니다.
"""
import os, sys, threading, functools, http.server, socketserver, time
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = "/workspace/screenshots/brief-daily-12"
PORT = 8791
LANGS = [("ko", "/a/"), ("en", "/en/a/"), ("zh", "/zh/a/"), ("ja", "/ja/a/")]


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    socketserver.TCPServer.allow_reuse_address = True
    h = functools.partial(Handler, directory=ROOT)
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), h)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd


def cover_from_element(page, el, out_path):
    el.scroll_into_view_if_needed()
    time.sleep(0.3)
    # 카드 8번(두 번째 줄 끝)의 컴포넌트 기준 오프셋 — 표지에 담을 높이
    row_end = page.evaluate("""() => {
        const wrap = document.querySelector('.cn-wrap');
        const cards = wrap.querySelectorAll('.cn-card');
        if (cards.length < 8) return null;
        const w = wrap.getBoundingClientRect();
        return cards[7].getBoundingClientRect().bottom - w.top;
    }""")
    tmp = out_path + ".raw.png"
    el.screenshot(path=tmp)
    im = Image.open(tmp).convert("RGB")
    w, h = im.size
    crop_h = int(row_end) if row_end else int(w * 9 / 16)
    crop_h = max(200, min(h, crop_h))
    if crop_h * 16 / 9 <= w:
        cw, ch = int(crop_h * 16 / 9), crop_h
    else:
        cw, ch = w, int(w * 9 / 16)
    x = (w - cw) // 2
    im = im.crop((x, 0, x + cw, ch)).resize((1600, 900), Image.LANCZOS)
    im.save(out_path, "JPEG", quality=90, optimize=True)
    os.remove(tmp)
    return out_path


def main():
    date = sys.argv[1] if len(sys.argv) > 1 else "2026-12-02"
    AID = "industry-daily-12-" + date.replace("-", "")
    os.makedirs(OUT, exist_ok=True)
    httpd = serve()
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        # 데스크톱
        for lang, prefix in LANGS:
            ctx = b.new_context(viewport={"width": 1280, "height": 1000}, device_scale_factor=2)
            pg = ctx.new_page()
            url = f"http://127.0.0.1:{PORT}{prefix}{AID}.html"
            pg.goto(url, wait_until="networkidle")
            pg.wait_for_selector(".cn-wrap", timeout=15000)
            el = pg.query_selector(".cn-wrap")
            shot = os.path.join(OUT, f"{lang}-desktop-{date}.png")
            pg.screenshot(path=shot, full_page=False)
            cards = pg.eval_on_selector_all(".cn-wrap .cn-card", "els => els.length")
            cov = os.path.join(ROOT, "assets", "img", "articles",
                               f"{AID}.jpg" if lang == "ko" else f"{AID}.{lang}.jpg")
            cover_from_element(pg, el, cov)
            results.append((lang, "desktop", url, cards, shot, cov))
            ctx.close()
        # 모바일
        for lang, prefix in LANGS:
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                                is_mobile=True, has_touch=True)
            pg = ctx.new_page()
            url = f"http://127.0.0.1:{PORT}{prefix}{AID}.html"
            pg.goto(url, wait_until="networkidle")
            pg.wait_for_selector(".cn-wrap", timeout=15000)
            el = pg.query_selector(".cn-wrap")
            pg.screenshot(path=os.path.join(OUT, f"{lang}-mobile-top-{date}.png"))
            el.scroll_into_view_if_needed()
            pg.screenshot(path=os.path.join(OUT, f"{lang}-mobile-cards-{date}.png"))
            # 가로 넘침 검사
            overflow = pg.evaluate("""() => {
                const w = document.querySelector('.cn-wrap');
                const b = w.getBoundingClientRect();
                const cards = [...document.querySelectorAll('.cn-card')];
                const bad = cards.filter(c => c.getBoundingClientRect().right > b.right + 1).length;
                return {wrap: Math.round(b.width), docW: document.documentElement.clientWidth,
                        scrollW: document.documentElement.scrollWidth, cardsOutside: bad};
            }""")
            results.append((lang, "mobile", url, overflow, None, None))
            ctx.close()
        b.close()
    httpd.shutdown()
    for r in results:
        print(r)


if __name__ == "__main__":
    main()
