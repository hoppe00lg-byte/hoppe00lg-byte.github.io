#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-27 산업 데일리 12선 — 카드뉴스 데이터(4개 언어) 조립."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from _1227_cards_ko import ko
from _1227_cards_en import en
from _1227_cards_zh import zh
from _1227_cards_ja import ja

DATE = "2026-12-27"

cardnews = {
    "date": DATE,
    "updatedAt": "2026-12-27T13:30:00+09:00",
    "note": (
        "4개 언어 카드는 국가별로 다른 기사를 씁니다(단순 번역 금지). 12월 27일(일) 13:30 KST 기준이며 "
        "일요일 휴장으로 직전 거래일(한국·미국·홍콩 12/24, 일본·중국 12/25) 종가를 쓰고 지표 값은 12/26호와 같습니다. "
        "등락률은 주간(12/18 대비)입니다. 카드 구성은 2026년 결산·주말 뉴스·다음 주(12/28~) 일정 중심입니다."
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
        assert not re.search(r"이종근|윈스메이드|백석동|비엠인터내셔날", it["title"] + it["body"] + it["take"]), (L, it["n"])
    for fld in ("title", "subtitle", "flow"):
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", k[fld]), (L, fld)
        assert not re.search(r"이종근|윈스메이드|백석동|비엠인터내셔날", k[fld]), (L, fld)
    for s in k["stripNote"] + k["side"] + k["badges"] + [k["aria"], k["dateLabel"], k["flowLabel"]]:
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", s), (L, s[:30])
    for ind in k["indicators"]:
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", ind["label"] + ind["sub"]), (L, ind)

out = os.path.join(ROOT, "_cardnews_1227.json")
json.dump(cardnews, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
for L in ("ko", "en", "zh", "ja"):
    k = cardnews["langs"][L]
    print(L, "title", len(k["title"]), "items", len(k["items"]), "flow", len(k["flow"]),
          "maxtitle", max(len(i["title"]) for i in k["items"]))
