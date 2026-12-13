# -*- coding: utf-8 -*-
"""2026-12-14 산업 데일리 12선 — 데이터 파일 조립."""
import json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from _mk1214_cards_ko import KO
from _mk1214_cards_en import EN
from _mk1214_cards_zh import ZH
from _mk1214_cards_ja import JA
from _mk1214_article_ko import KO_ARTICLE
from _mk1214_i18n_en import I18N
from _mk1214_i18n_zh import I18N2
from _mk1214_i18n_ja import I18N3

AID = "industry-daily-12-20261214"
DATE = "2026-12-14"

cards = {
    "date": DATE,
    "updatedAt": "2026-12-14T07:15:00+09:00",
    "note": "인사이트 브리프 편집실이 4개 언어를 각 시장 기준으로 따로 작성했습니다. 모든 수치는 2026-12-11 종가·정산가(주말 휴장, 12-14 개장 전)입니다.",
    "langs": {"ko": KO, "en": EN, "zh": ZH, "ja": JA},
}
json.dump(cards, open(os.path.join(ROOT, "_cardnews_1214.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump(KO_ARTICLE, open(os.path.join(ROOT, "_article_1214_ko.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

i18n = {
    "note": I18N["note"],
    "en": I18N["en"],
    "zh": I18N2["zh"],
    "ja": I18N3["ja"],
}
for L in ("en", "zh", "ja"):
    i18n[L] = dict(i18n[L])
    i18n[L]["coverImage"] = f"assets/img/articles/{AID}.{L}.jpg"
json.dump(i18n, open(os.path.join(ROOT, "_i18n_1214.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

for L, v in cards["langs"].items():
    print(L, "items", len(v["items"]), "title", len(v["title"]), "body chars",
          sum(len(i["body"]) for i in v["items"]))
print("ko article body chars", len(KO_ARTICLE["body"]))
for L in ("en", "zh", "ja"):
    print(L, "i18n body chars", len(i18n[L]["body"]), "summary", len(i18n[L]["summary"]))
