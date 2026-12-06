#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 산업 데일리 12선 — 새 기사 한 편만 골라 발행합니다.
   전체 빌드(tools/build.py)가 다른 언어판·손으로 쓴 페이지를 덮어쓰는 문제를 피합니다."""
import json, os, sys, hashlib, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build, i18n_pages, i18n_data, build_archive_pages, build_sitemap_page, structured_data

AID = "industry-daily-12-20261207"
DATE = "2026-12-07"

def load(name):
    return json.load(open(os.path.join(ROOT, name), encoding="utf-8"))

# ── 0. 카드뉴스 데이터 배치 ─────────────────────────────
cards = load("_cardnews_1207.json")
os.makedirs(os.path.join(ROOT, "data", "cardnews"), exist_ok=True)
json.dump(cards, open(os.path.join(ROOT, "data", "cardnews", DATE + ".json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("cardnews ok", {k: len(v["items"]) for k, v in cards["langs"].items()})

# ── 1. 한국어 기사 데이터 ────────────────────────────────
ko = load("_article_1207_ko.json")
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
    "publishedAt": "2026-12-07T07:15:00+09:00",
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
print("articles.json ok", len(articles), "hash", src_hash)

# ── 2. 외국어 원고 ───────────────────────────────────────
i18n = load("_i18n_1207.json")
out = {
    "articleId": AID,
    "lang": "en,zh,ja",
    "sourceHash": src_hash,
    "generatedAt": "2026-12-07T07:15:00+09:00",
    "note": i18n["note"],
}
for L in ("en", "zh", "ja"):
    b = dict(i18n[L])
    b["coverImage"] = f"assets/img/articles/{AID}.{L}.jpg"
    out[L] = b
json.dump(out, open(os.path.join(ROOT, "data", "i18n-articles", AID + ".json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("i18n ok")

# ── 3. 티커 ──────────────────────────────────────────────
site = json.load(open(os.path.join(ROOT, "data", "site.json"), encoding="utf-8"))
ticker = [t for t in site.get("ticker", []) if t.get("articleId") != AID]
ticker.insert(0, {"text": "산업 데일리 12선 — 5,241에서 시작하는 월, 96.6%의 인상과 12/10 FOMC", "articleId": AID})
site["ticker"] = ticker[:4]
json.dump(site, open(os.path.join(ROOT, "data", "site.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ticker ok", [t["articleId"] for t in site["ticker"]])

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
print("ko page ok")

# ── 5. en·zh·ja 데이터(번역본) 만들기 ─────────────────────
for lang in ("en", "zh", "ja"):
    n = i18n_data.build_articles(lang)
    print(lang, "articles:", n)

# ── 6. 세 언어 기사 페이지 ───────────────────────────────
for lang in ("en", "zh", "ja"):
    arts = json.load(open(os.path.join(ROOT, "data", f"articles.{lang}.json"), encoding="utf-8"))
    ls = json.load(open(os.path.join(ROOT, "data", f"site.{lang}.json"), encoding="utf-8"))
    aa = next(x for x in arts if x["id"] == AID)
    path_rel = f"a/{AID}.html"
    p = i18n_pages.lang_page(i18n_pages.ARTICLE_SRC, lang, path_rel,
                             f"{i18n_pages.BASE_URL}/{lang}/{path_rel}",
                             locales=build.article_locales(aa))
    p = i18n_pages.HEAD_RE.sub(lambda m: i18n_pages.article_head_localized(ls, aa, lang), p, count=1)
    p = i18n_pages.NOSCRIPT_RE.sub(lambda m: i18n_pages.article_noscript_localized(ls, aa, lang), p, count=1)
    p = structured_data.inject(p, structured_data.article_ld(ls, aa, lang), structured_data.faq_ld(aa, lang))
    p = (f"<!-- generated by tools/build.py ({lang}) - do not edit this file; "
         f"edit data/articles.json and run tools/build.py -->\n") + p
    os.makedirs(os.path.join(ROOT, lang, "a"), exist_ok=True)
    open(os.path.join(ROOT, lang, "a", AID + ".html"), "w", encoding="utf-8").write(p)
    print(lang, "page ok")

# ── 7. 목록·피드·사이트맵 ────────────────────────────────
print("archive:", build_archive_pages.build())
build.write_feed(site, articles)
build.write_sitemap(site, articles)
build.write_llms_txt(site, articles)
print("sitemap pages:", build_sitemap_page.build())

# ── 8. 언어 폴더 데이터 사본·피드 ─────────────────────────
for lang in ("en", "zh", "ja"):
    arts = json.load(open(os.path.join(ROOT, "data", f"articles.{lang}.json"), encoding="utf-8"))
    ls = json.load(open(os.path.join(ROOT, "data", f"site.{lang}.json"), encoding="utf-8"))
    i18n_pages.write_lang_data(lang, ls, arts, site, articles)
    i18n_pages.write_lang_feed(lang, ls, arts)
    print(lang, "data + feed ok")

# ── 9. 루트 fallback 데이터 ─────────────────────────────
build.write_fallbacks(site, articles)
print("done")
