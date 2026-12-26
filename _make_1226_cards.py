#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-26 산업 데일리 12선 — 카드뉴스 데이터(4개 언어) 조립."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from _1226_cards_ko import ko
from _1226_cards_en import en
from _1226_cards_zh import zh
from _1226_cards_ja import ja

DATE = "2026-12-26"

cardnews = {
    "date": DATE,
    "updatedAt": "2026-12-26T13:18:00+09:00",
    "note": (
        "4개 언어 카드는 국가별로 다른 기사를 씁니다(단순 번역 금지). 지표는 한국·미국·홍콩이 2026-12-24(목) 종가, "
        "일본·중국이 2026-12-25(금) 종가이며 12월 26일(토) 13:18 기준입니다. 12월 25일은 성탄절로 한국·미국·홍콩이 "
        "휴장했고, 12월 26일은 토요일로 네 시장 모두 휴장입니다. 등락률은 주간(12/18 대비)입니다."
    ),
    "langs": {"ko": ko, "en": en, "zh": zh, "ja": ja},
}

for L in ("ko", "en", "zh", "ja"):
    k = cardnews["langs"][L]
    assert len(k["items"]) == 12, L
    assert len(k["indicators"]) == 5, L
    assert [it["n"] for it in k["items"]] == list(range(1, 13)), L
    for it in k["items"]:
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", it["title"] + it["body"] + it["take"]), (L, it["n"])
        assert len(it["title"]) <= 120, (L, it["n"], len(it["title"]))
        assert it["kind"] in ("chip", "wafer", "ai", "auto", "ship", "steel", "energy", "oil", "retail",
                              "finance", "trade", "policy", "battery", "bio", "crypto", "property",
                              "factory", "power", "plane", "people", "grid", "percent", "bar"), (L, it["kind"])
    for fld in ("title", "subtitle", "flow"):
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", k[fld]), (L, fld)
    for s in k["stripNote"] + k["side"] + k["badges"] + [k["aria"], k["dateLabel"], k["flowLabel"]]:
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", s), (L, s[:30])
    for ind in k["indicators"]:
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", ind["label"] + ind["sub"]), (L, ind)

out = os.path.join(ROOT, "_cardnews_1226.json")
json.dump(cardnews, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
for L in ("ko", "en", "zh", "ja"):
    k = cardnews["langs"][L]
    print(L, "title", len(k["title"]), "items", len(k["items"]), "flow", len(k["flow"]))
