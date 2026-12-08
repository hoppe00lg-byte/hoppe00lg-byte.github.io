#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 라이브 검증: 4개 언어 카드 12장·한글 0자(외국어판)·개인정보 0건·390px 가로넘침 0."""
import re, json, time
from playwright.sync_api import sync_playwright

AID = "industry-daily-12-20261209"
BASE = "https://insightbriefnews.com"
LANGS = [("ko", "/a/"), ("en", "/en/a/"), ("zh", "/zh/a/"), ("ja", "/ja/a/")]
PII = ["이종근", "윈스메이드", "백석동", "비엠인터내셔날"]

out = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for lang, prefix in LANGS:
        url = f"{BASE}{prefix}{AID}.html"
        pg = br.new_page(viewport={"width": 390, "height": 844})
        resp = pg.goto(url, wait_until="networkidle", timeout=60000)
        status = resp.status if resp else None
        try:
            pg.wait_for_selector(".cn-card", timeout=20000)
        except Exception:
            out[lang] = {"status": status, "error": "cards not rendered"}
            pg.close(); continue
        time.sleep(0.8)
        info = pg.evaluate("""() => {
          const cards = [...document.querySelectorAll('.cn-card')];
          const inds = document.querySelectorAll('.cn-ind');
          const w = document.querySelector('.cn-wrap');
          const r = w ? w.getBoundingClientRect() : null;
          const bad = r ? cards.filter(c => { const b = c.getBoundingClientRect(); return b.right > r.right + 1 || b.left < r.left - 1; }).length : -1;
          return {cards: cards.length, inds: inds.length,
                  overflowX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                  cardsOutside: bad, text: document.body.innerText};
        }""")
        txt = info["text"]
        hangul = re.findall(r"[가-힣]", txt)
        out[lang] = {"status": status, "cards": info["cards"], "indicators": info["inds"],
                     "hangul": len(hangul), "hangul_sample": "".join(hangul[:20]),
                     "pii": {k: txt.count(k) for k in PII if k in txt},
                     "overflowX": info["overflowX"], "cardsOutside": info["cardsOutside"]}
        shot = f"/workspace/screenshots/brief-daily-12/live-{AID}-{lang}-390.png"
        pg.screenshot(path=shot)
        out[lang]["shot"] = shot
        pg.close()
    # 홈 히어로·티커 확인
    hp = br.new_page(viewport={"width": 1280, "height": 900})
    hp.goto(BASE + "/", wait_until="networkidle", timeout=60000)
    time.sleep(1.2)
    out["home"] = hp.evaluate("""() => ({
      hero: !!document.querySelector('a[href*="industry-daily-12-20261209"]'),
      heroText: (document.querySelector('a[href*="industry-daily-12-20261209"]')||{}).innerText || '',
      tickerHas: document.body.innerText.includes('9,142억')
    })""")
    hp.close()
    br.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
