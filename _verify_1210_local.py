#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-10 카드뉴스 로컬 검증: 카드 12장·지표 5·외국어판 한글 0자·개인정보 0건·390px 가로넘침 0."""
import os, re, sys, json, threading, functools, http.server, socketserver, time
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__))))
PORT = 8796
AID = "industry-daily-12-20261210"
LANGS = [("ko", "/a/"), ("en", "/en/a/"), ("zh", "/zh/a/"), ("ja", "/ja/a/")]
PII = ["이종근", "윈스메이드", "백석동", "비엠인터내셔날"]


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    socketserver.TCPServer.allow_reuse_address = True
    h = functools.partial(Handler, directory=ROOT)
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), h)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    httpd = serve()
    out = {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        for lang, prefix in LANGS:
            url = f"http://127.0.0.1:{PORT}{prefix}{AID}.html"
            pg = br.new_page(viewport={"width": 1280, "height": 900})
            pg.goto(url, wait_until="networkidle")
            try:
                pg.wait_for_selector(".cn-card", timeout=15000)
            except Exception as e:
                out[lang] = {"error": f"no cards: {e}"}
                pg.close()
                continue
            time.sleep(0.6)
            info = pg.evaluate("""() => {
              const cards = document.querySelectorAll('.cn-card');
              const inds = document.querySelectorAll('.cn-ind');
              const txt = document.body.innerText;
              return {cards: cards.length, inds: inds.length, text: txt,
                      overflowX: document.documentElement.scrollWidth - document.documentElement.clientWidth};
            }""")
            txt = info["text"]
            hangul = re.findall(r"[가-힣]", txt)
            pii = {k: txt.count(k) for k in PII if k in txt}
            # mobile 390
            pg2 = br.new_page(viewport={"width": 390, "height": 844})
            pg2.goto(url, wait_until="networkidle")
            pg2.wait_for_selector(".cn-card", timeout=15000)
            time.sleep(0.5)
            mob = pg2.evaluate("""() => {
              const w = document.querySelector('.cn-wrap');
              const cards = [...document.querySelectorAll('.cn-card')];
              const r = w.getBoundingClientRect();
              const bad = cards.filter(c => { const b = c.getBoundingClientRect(); return b.right > r.right + 1 || b.left < r.left - 1; }).length;
              return {cardsOutside: bad, overflowX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                      cards: cards.length};
            }""")
            shot = f"/workspace/screenshots/brief-daily-12/{AID}-{lang}-390.png"
            os.makedirs(os.path.dirname(shot), exist_ok=True)
            pg2.screenshot(path=shot, full_page=False)
            out[lang] = {"cards": info["cards"], "indicators": info["inds"],
                         "hangul": len(hangul), "hangul_sample": "".join(hangul[:20]),
                         "pii": pii, "desktopOverflow": info["overflowX"], "mobile": mob, "shot": shot}
            pg.close(); pg2.close()
        br.close()
    httpd.shutdown()
    print(json.dumps(out, ensure_ascii=False, indent=1))


main()
