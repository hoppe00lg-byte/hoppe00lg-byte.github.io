#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-13 회차 정정: (1) 한국어 제목의 '3,000조 원의 AI 부채' → 코어위브 채권으로, (2) zh 신규대출 예상치 1,800억 위안 기준."""
import json, os, sys, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build, i18n_pages, build_archive_pages, build_sitemap_page, structured_data

AID = "industry-daily-12-20261213"
DATE = "2026-12-13"
NEW_TITLE = "5,064에서 시작하는 월요일, 17%로 뛴 코어위브 채권 — 12월 13일 산업 12선"

# 1) 카드 데이터: zh 8번 문구 조정
p = os.path.join(ROOT, "data", "cardnews", DATE + ".json")
cards = json.load(open(p, encoding="utf-8"))
zh8 = cards["langs"]["zh"]["items"][7]
zh8["body"] = ("财联社C50风向指数调查显示，机构对11月新增人民币贷款的预测中值为**1,800亿元**"
               "（10月为减少1,000亿元；部分数据商口径为2,200亿元），新增社融中值**1.93万亿元**，"
               "同比少增约6,300亿元；M2增速预计**7.1%**，与10月持平。支撑来自去年同期低基数与"
               "新型政策性金融工具的配套贷款，拖累来自企业\"以债替贷\"和居民中长期贷款偏弱。")
json.dump(cards, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("cardnews zh8 ok", flush=True)
json.dump(cards["langs"]["zh"], open(os.path.join(ROOT, "_cn1213_zh.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

# 2) 한국어 기사 제목
ap = os.path.join(ROOT, "data", "articles.json")
articles = json.load(open(ap, encoding="utf-8"))
a = next(x for x in articles if x["id"] == AID)
a["title"] = NEW_TITLE
json.dump(articles, open(ap, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 3) i18n sourceHash 갱신(직접 쓴 원고 유지 — 기계번역 대체 방지)
h = hashlib.sha1((a["title"] + "\n" + a["body"]).encode("utf-8")).hexdigest()[:12]
ip = os.path.join(ROOT, "data", "i18n-articles", AID + ".json")
i18n = json.load(open(ip, encoding="utf-8"))
i18n["sourceHash"] = h
json.dump(i18n, open(ip, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("hash", h, flush=True)

# 4) 한국어 기사 페이지 재생성
site = json.load(open(os.path.join(ROOT, "data", "site.json"), encoding="utf-8"))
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

# 5) 목록·피드·사이트맵·사본
print("archive:", build_archive_pages.build(), flush=True)
build.write_feed(site, articles)
build.write_sitemap(site, articles)
build.write_llms_txt(site, articles)
print("sitemap pages:", build_sitemap_page.build(), flush=True)
build.write_fallbacks(site, articles)
print("done", flush=True)
