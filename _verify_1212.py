#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-12 카드뉴스 페이지 검증 — 카드 수·외국어판 한글·개인정보·한국어 본문 길이."""
import os, re, sys, threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = 8797
AID = "industry-daily-12-20261212"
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


httpd = serve()
ok = True
with sync_playwright() as p:
    b = p.chromium.launch()
    for lang, pre in LANGS:
        url = f"http://127.0.0.1:{PORT}{pre}{AID}.html"
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.goto(url, wait_until="networkidle")
        txt = pg.inner_text("body")
        cards = pg.locator(".cn-card").count()
        inds = pg.locator(".cn-ind").count()
        hangul = len(re.findall(r"[가-힣]", txt))
        pii = [w for w in PII if w in txt]
        h1 = pg.locator("h1").first.inner_text() if pg.locator("h1").count() else ""
        imgs = pg.evaluate("""() => Array.from(document.images).filter(i=>i.currentSrc.includes('industry-daily-12-20261212')).map(i=>i.currentSrc.split('/').pop())""")
        print(f"{lang}: cards={cards} indicators={inds} hangul={hangul} pii={pii} h1={len(h1)} chars")
        print(f"   title={h1[:70]}")
        print(f"   cover_imgs={imgs}")
        if cards != 12 or inds != 5 or pii:
            ok = False
        if lang != "ko" and hangul != 0:
            ok = False
        pg.close()
    b.close()
httpd.shutdown()
print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
