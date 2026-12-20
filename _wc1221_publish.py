#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 주간 원자재·환율 시황 발행 (한국어·영문·중문·일문).

사용자 [공개 발행] 승인 뒤에만 실행합니다.
  python3 _wc1221_publish.py          # 글 4개 언어 삽입 + 시세판 PDF 링크 교체 + 티커
  이후:  python3 tools/build.py && git add -A && git commit -m "Publish: weekly-commodities-2026-12-21" && git push origin main

* 입력: _wc1221/article.{ko,en,ja,zh}.json, assets/reports/weekly-commodities-2026-12-21.pdf,
        assets/img/articles/weekly-commodities-2026-12-21.jpg
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "weekly-commodities-2026-12-21"
OLD_PDF = "weekly-commodities-2026-12-14.pdf"
NEW_PDF = "weekly-commodities-2026-12-21.pdf"

TARGETS = [
    ("ko", os.path.join(ROOT, "data", "articles.json")),
    ("en", os.path.join(ROOT, "data", "articles.en.json")),
    ("ja", os.path.join(ROOT, "data", "articles.ja.json")),
    ("zh", os.path.join(ROOT, "data", "articles.zh.json")),
]

for lang, path in TARGETS:
    entry = json.load(open(os.path.join(ROOT, "_wc1221", f"article.{lang}.json"), encoding="utf-8"))
    arts = json.load(open(path, encoding="utf-8"))
    if any(a.get("id") == AID for a in arts):
        print("already exists:", lang, path)
        continue
    arts.insert(0, entry)
    json.dump(arts, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("inserted:", lang, path, len(arts))

# 시세판 PDF 버튼 링크 교체 (4개 언어)
for rel in ["market.html", "en/market.html", "ja/market.html", "zh/market.html"]:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if OLD_PDF in s:
        s = s.replace(OLD_PDF, NEW_PDF)
        open(p, "w", encoding="utf-8").write(s)
        print("pdf link:", rel)

# 티커
site_path = os.path.join(ROOT, "data", "site.json")
site = json.load(open(site_path, encoding="utf-8"))
ticker = [t for t in site.get("ticker", []) if t.get("articleId") != AID]
ticker.insert(0, {"text": "주간 원자재 — 유가 +6%인데 나프타 −4.8%, 중국 PP는 +5.9%",
                  "articleId": AID})
site["ticker"] = ticker[:4]
json.dump(site, open(site_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ticker ok", [t.get("articleId") for t in site["ticker"]])

print("next: python3 tools/build.py  → git add -A && git commit && git push origin main")
