#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""화제·트렌드 2호 발행 — 한국어 + en/zh/ja 직접 원고, 페이지·데이터·티커·피드·사이트맵·아카이브."""
import copy, hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build, i18n_core as C, i18n_data as D, i18n_pages as P
import build_archive_pages as A, build_sitemap_page as SM, structured_data

import _trends2_content as K
import _trends2_i18n as I

AID = K.AID
DATE = K.DATE
DATA = os.path.join(ROOT, "data")
HANGUL = re.compile(r"[가-힣]")
LANGS = ("en", "zh", "ja")

TICKER = {
    "ko": "해외에서 먼저 뜬 것들 2호 — 5만 5,300건의 조롱과 18만 개의 티슈",
    "en": "Overseas first, not in Korea yet — 55,300 mockery posts, 182,052 tissue packs",
    "ja": "海外で先に動いた5つの信号 — 5万5,300件の嘲笑と18万個のティッシュ",
    "zh": "先在海外动起来的五个信号——5万5,300条嘲讽与18万包纸巾",
}


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def dump(name, obj):
    with open(os.path.join(DATA, name), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


# ── 1. 한국어 기사 ───────────────────────────────────────────
body_ko = K.KO_BODY.strip()
src_hash = hashlib.sha1((K.KO_TITLE + "\n" + body_ko).encode("utf-8")).hexdigest()[:12]

ko = {
    "id": AID,
    "category": "trends",
    "title": K.KO_TITLE,
    "deck": K.KO_DECK,
    "date": DATE,
    "sample": False,
    "author": "인사이트 브리프 편집실",
    "authorRole": "화제·트렌드팀",
    "publishedAt": f"{DATE}T21:20:00+09:00",
    "readMinutes": 9,
    "tags": K.KO_TAGS,
    "views": 0,
    "featured": False,
    "cover": {"label": "TRENDS & BUZZ FILE 02", "word": "SIGNAL"},
    "coverImage": f"assets/img/articles/{AID}.jpg",
    "summary": K.KO_SUMMARY,
    "body": body_ko,
    "sources": K.KO_SOURCES,
    "factCheck": K.KO_FACTCHECK,
    "related": [
        "fandom-age-debate-community-20261211",
        "aitestbed-40000-points-20261211",
        "sideproject-mrr-290-median-20261209",
    ],
}

articles = [x for x in load("articles.json") if x["id"] != AID]
for x in articles:
    x["featured"] = False
articles.insert(0, ko)
dump("articles.json", articles)
print("articles.json", len(articles), "hash", src_hash, "chars", len(body_ko))

# ── 2. 티커 ─────────────────────────────────────────────────
site = load("site.json")
ticker = [t for t in site.get("ticker", []) if t.get("articleId") != AID]
ticker.insert(0, {"text": TICKER["ko"], "articleId": AID})
site["ticker"] = ticker[:4]
dump("site.json", site)
print("ticker ko", [t["articleId"] for t in site["ticker"]])

# ── 3. 외국어 원고 파일 ─────────────────────────────────────
native = {
    "articleId": AID,
    "lang": "en,zh,ja",
    "sourceHash": src_hash,
    "generatedAt": f"{DATE}T21:20:00+09:00",
    "note": "해외 1~2단계 신호 5선. 기계번역 대신 각 언어로 직접 쓴 원고. tools/i18n_data.py 가 읽는다.",
}
for L, block in (("en", I.EN), ("ja", I.JA), ("zh", I.ZH)):
    b = copy.deepcopy(block)
    b["coverImage"] = f"/assets/img/articles/{AID}.jpg"
    native[L] = b
with open(os.path.join(DATA, "i18n-articles", AID + ".json"), "w", encoding="utf-8") as f:
    json.dump(native, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("i18n native written")

# ── 4. 한국어 기사 페이지 ───────────────────────────────────
tpl = open(os.path.join(ROOT, "article.html"), encoding="utf-8").read()
page = build.prefix_relative_urls(tpl, "../")
page = build.HEAD_RE.sub(lambda m: build.article_head(site, ko), page, count=1)
page = build.NOSCRIPT_RE.sub(lambda m: build.article_noscript(site, ko), page, count=1)
locales = build.article_locales(ko)
page = P.retarget_shell(page, "ko", f"a/{AID}.html", locales=locales)
page = structured_data.inject(page, structured_data.article_ld(site, ko, "ko"),
                              structured_data.faq_ld(ko, "ko"))
try:
    import seo_static
    page = seo_static.inject_article_root(page, site, ko, "ko")
except Exception as e:  # noqa: BLE001
    print(f"  ! ko 정적 본문: {e}")
page = build.ARTICLE_PAGE_MARK + "\n" + page
open(os.path.join(ROOT, "a", AID + ".html"), "w", encoding="utf-8").write(page)
print("ko page ok")

# ── 5. 언어별 데이터·페이지·피드 ────────────────────────────
for L in LANGS:
    s = load(f"site.{L}.json")
    tk = [t for t in s.get("ticker", []) if t.get("articleId") != AID]
    tk.insert(0, {"text": TICKER[L], "articleId": AID})
    s["ticker"] = tk[:4]
    dump(f"site.{L}.json", s)

    arts = load(f"articles.{L}.json")
    arts = [a for a in arts if a["id"] != AID]
    for a in arts:
        a["featured"] = False
    b = copy.deepcopy(ko)
    D.apply_native(b, native[L], L)
    D.localize_urls(b)
    arts.insert(0, b)
    dump(f"articles.{L}.json", arts)

    bad = [k for k in ("title", "deck", "body") if HANGUL.search(b.get(k) or "")]
    bad += ["summary"] if any(HANGUL.search(x) for x in b.get("summary") or []) else []
    bad += ["tags"] if any(HANGUL.search(x) for x in b.get("tags") or []) else []
    print(f"[{L}] total {len(arts)} · hangul {bad or 'none'} · chars {len(b['body'])} · {b['title'][:48]}")

    art = [a for a in arts if a["id"] == AID][0]
    locales_L = C.article_locales(art)
    path_rel = f"a/{AID}.html"
    pg = P.lang_page(P.ARTICLE_SRC, L, path_rel, f"{P.BASE_URL}/{L}/{path_rel}", locales=locales_L)
    pg = P.HEAD_RE.sub(lambda m: P.article_head_localized(s, art, L), pg, count=1)
    pg = P.NOSCRIPT_RE.sub(lambda m: P.article_noscript_localized(s, art, L), pg, count=1)
    try:
        pg = structured_data.inject(pg, structured_data.article_ld(s, art, L),
                                    structured_data.faq_ld(art, L))
    except Exception as e:  # noqa: BLE001
        print(f"  ! {L} 구조화 데이터: {e}")
    try:
        import seo_static
        pg = seo_static.inject_article_root(pg, s, art, L)
    except Exception as e:  # noqa: BLE001
        print(f"  ! {L} 정적 본문: {e}")
    pg = (f"<!-- generated by tools/build.py ({L}) - do not edit this file; "
          f"edit data/articles.json and run tools/build.py -->\n") + pg
    dst = os.path.join(ROOT, L, "a", AID + ".html")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    P.write(dst, pg)

    P.write_lang_data(L, s, arts, None, None)
    P.write_lang_feed(L, s, arts)
    print(f"[{L}] page + data + feed ok")

# ── 6. 파생 파일·아카이브·사이트맵 ─────────────────────────
build.write_fallbacks(site, articles)
build.write_feed(site, articles)
build.write_sitemap(site, articles)
print("feed/sitemap/fallback ok")

print("archive:", A.build(["ko", "en", "zh", "ja"]))
print("sitemap page:", SM.build(["ko", "en", "zh", "ja"]))
