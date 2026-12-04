#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 전기차 생산세액공제 기사 1편 등록.

tools/_draft_ev_1205.json (한국어) 과 tools/_draft_ev_1205_i18n.json (en·zh·ja 직접 원고)를
data/articles.json 과 data/i18n-articles/{id}.json 에 넣습니다.
"""
import hashlib, json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(ROOT, "data", "articles.json")

a = json.load(open(os.path.join(ROOT, "tools", "_draft_ev_1205.json"), encoding="utf-8"))
arts = json.load(open(ART, encoding="utf-8"))

if any(x.get("id") == a["id"] for x in arts):
    print("이미 있음:", a["id"])
else:
    arts.insert(0, a)
    json.dump(arts, open(ART, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("등록:", a["id"], "총", len(arts), "건")

# 국가별 원고 — 한국어판 해시를 넣어야 i18n_data 가 그대로 씁니다.
doc = json.load(open(os.path.join(ROOT, "tools", "_draft_ev_1205_i18n.json"), encoding="utf-8"))
doc["sourceHash"] = hashlib.sha1(((a["title"] or "") + "\n" + (a["body"] or ""))
                                 .encode("utf-8")).hexdigest()[:12]
out = os.path.join(ROOT, "data", "i18n-articles", a["id"] + ".json")
json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("국가별 원고:", out, "sourceHash", doc["sourceHash"])
