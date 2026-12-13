# -*- coding: utf-8 -*-
"""12-14 회차 렌더 검증 — 카드 12장, 외국어판 한글 0자, 개인정보 0건, 390px 넘침."""
import http.server, socketserver, threading, re, sys, os, json
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.dirname(__file__))
PORT = 8797
AID = "industry-daily-12-20261214"
HANGUL = re.compile(r"[가-힣]")
PRIVATE = ["이종근", "윈스메이드", "백석동", "비엠인터내셔날"]


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def log_message(self, *a):
        pass


srv = socketserver.TCPServer(("127.0.0.1", PORT), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()

paths = {"ko": f"/a/{AID}.html", "en": f"/en/a/{AID}.html", "zh": f"/zh/a/{AID}.html", "ja": f"/ja/a/{AID}.html"}
with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"])
    for lang, path in paths.items():
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="networkidle")
        pg.wait_for_timeout(700)
        cards = pg.eval_on_selector_all(".cn-card", "els => els.length")
        n = pg.evaluate("document.querySelectorAll('.cn-card').length")
        txt = pg.inner_text("body")
        hang = HANGUL.findall(txt)
        priv = {w: txt.count(w) for w in PRIVATE if w in txt}
        ind = pg.evaluate("document.querySelectorAll('.cn-ind').length")
        title = pg.title()
        print(lang, "cards:", n, "indicators:", ind, "hangul:", len(hang),
              ("sample=" + "".join(hang[:12])) if hang else "", "private:", priv,
              "consoleErr:", len(errs), "|", title[:60], flush=True)
        # 모바일 390
        m = b.new_page(viewport={"width": 390, "height": 844}, is_mobile=True)
        m.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="networkidle")
        m.wait_for_timeout(400)
        sw = m.evaluate("({sw: document.documentElement.scrollWidth, iw: window.innerWidth})")
        print("   mobile", sw, flush=True)
        m.close()
        pg.close()
    b.close()
srv.shutdown()
