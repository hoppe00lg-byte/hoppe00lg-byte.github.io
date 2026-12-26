#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-26 산업 데일리 12선 — 외국어 원고(en·zh·ja) 조립."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from _1226_i18n_en import en
from _1226_i18n_zh import zh
from _1226_i18n_ja import ja

i18n = {
    "note": "4개 언어 카드뉴스와 기사는 국가별로 다른 내용을 담습니다. 이 파일은 en·zh·ja 원고이며 한국어 원문과 함께 data/articles.{lang}.json에 반영됩니다.",
    "en": en, "zh": zh, "ja": ja,
}

for L in ("en", "zh", "ja"):
    b = i18n[L]["body"]
    assert ":::cardnews 2026-12-26" in b, L
    assert len(re.findall(r"^## ", b, re.M)) >= 5, (L, len(re.findall(r"^## ", b, re.M)))
    assert b.count("\n> ") == 1, (L, b.count("\n> "))
    assert b.count("\n| ---") == 1, (L, b.count("\n| ---"))
    for key in ("title", "deck", "disclaimer"):
        assert not re.search(r"[\uac00-\ud7a3]", i18n[L][key]), (L, key)
    for s in i18n[L]["summary"]:
        assert not re.search(r"[\uac00-\ud7a3]", s), (L, "summary")
    for t in i18n[L]["tags"]:
        assert not re.search(r"[\uac00-\ud7a3]", t), (L, t)
    for s in i18n[L]["sources"]:
        assert not re.search(r"[\uac00-\ud7a3]", s["name"] + s["note"]), (L, s["name"])
    fc = i18n[L]["factCheck"]
    assert not re.search(r"[\uac00-\ud7a3]", fc["title"] + fc["note"]), (L, "factCheck")
    assert not re.search(r"[\uac00-\ud7a3]", i18n[L]["author"] + i18n[L]["authorRole"]), (L, "author")
    assert not re.search(r"[\uac00-\ud7a3]", b), (L, re.findall(r"[\uac00-\ud7a3]", b)[:10])
    assert not re.search(r"이종근|윈스메이드|백석동|비엠인터내셔날", b + fc["note"]), L

out = os.path.join(ROOT, "_i18n_1226.json")
json.dump(i18n, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
for L in ("en", "zh", "ja"):
    b = i18n[L]["body"]
    print(L, "len", len(b), "headings", len(re.findall(r"^## ", b, re.M)), "sources", len(i18n[L]["sources"]),
          "fact", len(i18n[L]["factCheck"]["note"]))
