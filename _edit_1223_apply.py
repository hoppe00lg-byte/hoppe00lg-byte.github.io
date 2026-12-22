#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 기사 본문 정정 반영(삼성전자·SK하이닉스 장중 흐름)."""
import json, os, sys, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build, i18n_pages, structured_data

AID = "industry-daily-12-20261223"
ko = json.load(open(os.path.join(ROOT, "_article_1223_ko.json"), encoding="utf-8"))
articles = json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))
site = json.load(open(os.path.join(ROOT, "data", "site.json"), encoding="utf-8"))
a = next(x for x in articles if x["id"] == AID)
for k in ("title", "deck", "summary", "body", "sources", "factCheck"):
    a[k] = ko[k]
a["readMinutes"] = int(ko["readMinutes"])
a["tags"] = ko["tags"]
with open(os.path.join(ROOT, "data", "articles.json"), "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)

src_hash = hashlib.sha1((ko["title"] + "\n" + ko["body"]).encode("utf-8")).hexdigest()[:12]
ip = os.path.join(ROOT, "data", "i18n-articles", AID + ".json")
i18n = json.load(open(ip, encoding="utf-8"))
i18n["sourceHash"] = src_hash
json.dump(i18n, open(ip, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

tpl = open(os.path.join(ROOT, "article.html"), encoding="utf-8").read()
page = build.prefix_relative_urls(tpl, "../")
page = build.HEAD_RE.sub(lambda m: build.article_head(site, a), page, count=1)
page = build.NOSCRIPT_RE.sub(lambda m: build.article_noscript(site, a), page, count=1)
locales = build.article_locales(a)
page = i18n_pages.retarget_shell(page, "ko", f"a/{AID}.html", locales=locales)
page = structured_data.inject(page, structured_data.article_ld(site, a, "ko"), structured_data.faq_ld(a, "ko"))
page = build.ARTICLE_PAGE_MARK + "\n" + page
open(os.path.join(ROOT, "a", AID + ".html"), "w", encoding="utf-8").write(page)

build.write_fallbacks(site, articles)
print("edited", AID, "hash", src_hash, "bodylen", len(ko["body"]))
