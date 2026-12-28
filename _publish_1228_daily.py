#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-28 산업 데일리 12선 — 0~4단계(카드뉴스·기사·i18n·티커·한국어 페이지)."""
import json, os, sys, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build, i18n_pages, i18n_data, build_archive_pages, build_sitemap_page, structured_data

AID = "industry-daily-12-20261228"
DATE = "2026-12-28"
PUB = "2026-12-28T13:30:00+09:00"


def load(name):
    return json.load(open(os.path.join(ROOT, name), encoding="utf-8"))


# ── 0. 카드뉴스 데이터 배치 ─────────────────────────────
cards = load("_cardnews_1228.json")
os.makedirs(os.path.join(ROOT, "data", "cardnews"), exist_ok=True)
json.dump(cards, open(os.path.join(ROOT, "data", "cardnews", DATE + ".json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("cardnews ok", {k: len(v["items"]) for k, v in cards["langs"].items()}, flush=True)
assert "5,19x" not in open(os.path.join(ROOT, "data", "cardnews", DATE + ".json"), encoding="utf-8").read()

# ── 1. 한국어 기사 데이터 ────────────────────────────────
ko = load("_article_1228_ko.json")
articles = json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))
if any(x["id"] == AID for x in articles):
    print("already in articles.json"); raise SystemExit(1)

src_hash = hashlib.sha1((ko["title"] + "\n" + ko["body"]).encode("utf-8")).hexdigest()[:12]
entry = {
    "id": AID,
    "category": "economy",
    "title": ko["title"],
    "deck": ko["deck"],
    "date": DATE,
    "sample": False,
    "author": "인사이트 브리프 편집실",
    "authorRole": "산업·정책팀",
    "publishedAt": PUB,
    "readMinutes": int(ko["readMinutes"]),
    "tags": ko["tags"],
    "views": 0,
    "featured": True,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "coverImage": f"assets/img/articles/{AID}.jpg",
    "summary": ko["summary"],
    "body": ko["body"],
    "sources": ko["sources"],
    "factCheck": ko["factCheck"],
    "disclaimer": ko["disclaimer"],
}
for x in articles:
    x["featured"] = False
articles.insert(0, entry)
with open(os.path.join(ROOT, "data", "articles.json"), "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)
print("articles.json ok", len(articles), "hash", src_hash, flush=True)

# ── 2. 외국어 원고 ───────────────────────────────────────
i18n = load("_i18n_1228.json")
if i18n.get("sourceHash") != src_hash:
    raise SystemExit(f"sourceHash mismatch: i18n={i18n.get('sourceHash')} calc={src_hash}")
out = {
    "articleId": AID,
    "lang": "en,zh,ja",
    "sourceHash": src_hash,
    "generatedAt": PUB,
    "note": i18n["note"],
}
for L in ("en", "zh", "ja"):
    b = dict(i18n[L])
    b["coverImage"] = f"assets/img/articles/{AID}.{L}.jpg"
    out[L] = b
json.dump(out, open(os.path.join(ROOT, "data", "i18n-articles", AID + ".json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("i18n ok", flush=True)

# ── 3. 티커 ──────────────────────────────────────────────
site = json.load(open(os.path.join(ROOT, "data", "site.json"), encoding="utf-8"))
ticker = [t for t in site.get("ticker", []) if t.get("articleId") != AID]
ticker.insert(0, {"text": "산업 데일리 12선 — 칩법 1월 1일 자동 발효·코스피 5,190 약세, 희토류 상한가·HBM4E 양산", "articleId": AID})
site["ticker"] = ticker[:4]
json.dump(site, open(os.path.join(ROOT, "data", "site.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ticker ok", [t["articleId"] for t in site["ticker"]], flush=True)

# ── 4. 한국어 기사 페이지 ────────────────────────────────
a = next(x for x in articles if x["id"] == AID)
tpl = open(os.path.join(ROOT, "article.html"), encoding="utf-8").read()
page = build.prefix_relative_urls(tpl, "../")
page = build.HEAD_RE.sub(lambda m: build.article_head(site, a), page, count=1)
page = build.NOSCRIPT_RE.sub(lambda m: build.article_noscript(site, a), page, count=1)
locales = build.article_locales(a)
page = i18n_pages.retarget_shell(page, "ko", f"a/{AID}.html", locales=locales)
page = structured_data.inject(page, structured_data.article_ld(site, a, "ko"), structured_data.faq_ld(a, "ko"))
page = build.ARTICLE_PAGE_MARK + "\n" + page
open(os.path.join(ROOT, "a", AID + ".html"), "w", encoding="utf-8").write(page)
print("ko page ok", flush=True)
print("done part 1", flush=True)
