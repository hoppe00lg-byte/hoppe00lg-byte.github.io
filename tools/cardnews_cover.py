#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""카드뉴스 표지 썸네일(1600x900) — 컴포넌트만 담은 포스터 페이지에서 캡처합니다.
   사이트 머리·내비가 겹치지 않아 공유 카드가 깨끗합니다."""
import os, sys, threading, functools, http.server, socketserver, time
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PORT = 8796


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def main():
    date = sys.argv[1] if len(sys.argv) > 1 else "2026-12-02"
    AID = "industry-daily-12-" + date.replace("-", "")
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), functools.partial(H, directory=ROOT))
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for lang in ("ko", "en", "zh", "ja"):
            ctx = b.new_context(viewport={"width": 1200, "height": 1400}, device_scale_factor=2)
            pg = ctx.new_page()
            pg.goto(f"http://127.0.0.1:{PORT}/tools/cn-poster.html?lang={lang}&date={date}", wait_until="networkidle")
            pg.wait_for_selector(".cn-wrap .cn-card", timeout=15000)
            el = pg.query_selector(".cn-wrap")
            tmp = f"/tmp/cncover-{lang}.png"
            el.screenshot(path=tmp)
            row_end = pg.evaluate("""() => {
                const wrap = document.querySelector('.cn-wrap');
                const cards = wrap.querySelectorAll('.cn-card');
                const r = cards[7].getBoundingClientRect(), w = wrap.getBoundingClientRect();
                return r.bottom - w.top;
            }""")
            im = Image.open(tmp).convert("RGB")
            w, h = im.size
            css_w = el.bounding_box()["width"]          # device_scale_factor=2 → 이미지 픽셀과 다릅니다
            scale = w / css_w if css_w else 1
            ch = int(max(300, min(h, row_end * scale)))
            if ch * 16 / 9 <= w:
                cw = int(ch * 16 / 9)
            else:
                cw, ch = w, int(w * 9 / 16)
            x = (w - cw) // 2
            im = im.crop((x, 0, x + cw, ch)).resize((1600, 900), Image.LANCZOS)
            dst = os.path.join(ROOT, "assets", "img", "articles",
                               f"{AID}.jpg" if lang == "ko" else f"{AID}.{lang}.jpg")
            im.save(dst, "JPEG", quality=92, optimize=True)
            out.append(dst)
            ctx.close()
        b.close()
    httpd.shutdown()
    for o in out:
        print(o, os.path.getsize(o))


if __name__ == "__main__":
    main()
