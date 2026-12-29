#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""news-sitemap.xml 생성기 — Google 뉴스 사이트맵(최근 48시간 기사만).

Google 뉴스 사이트맵 규칙(developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap):
  · 최근 2일(48시간) 안에 발행한 기사만 넣는다. 오래된 URL 은 빼거나 <news:news> 를 뺀다.
  · 한 기사에 <news:news> 하나. 필수: news:publication(name·language), news:publication_date(W3C),
    news:title(사이트의 h1 제목 그대로, 매체명·날짜·작성자 붙이지 않음).
  · 한 파일에 news:news 1,000개까지.

사이트 저장소 루트에서 쓰는 법:
  python3 tools/build_news_sitemap.py                 # data/articles.json → news-sitemap.xml
  python3 tools/build_news_sitemap.py --hours 48
  python3 tools/build_news_sitemap.py --out news-sitemap.xml
  python3 tools/build_news_sitemap.py --from-feed https://insightbriefnews.com/feed.xml   # 라이브 피드에서 바로

빌드에 물리려면 tools/build.py 의 main 에서 write_feed(site, articles) 바로 아래에
    try:
        import build_news_sitemap
        build_news_sitemap.build()
    except Exception as e:
        warnings.append(f"news-sitemap.xml: {e}")
를 넣고, tools/build.py 의 robots_txt() 의 Sitemap 줄 아래에
    f"Sitemap: {base}/news-sitemap.xml",
를 한 줄 더합니다.
"""
from __future__ import annotations

import argparse
import datetime
import email.utils
import html
import json
import os
import re
import sys
import urllib.request

# 사이트 저장소 루트 (이 파일이 tools/ 안에 있다고 가정)
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
if not os.path.isdir(os.path.join(ROOT, "data")):
    ROOT = os.getcwd()
DATA = os.path.join(ROOT, "data")

KST = datetime.timezone(datetime.timedelta(hours=9))
DEFAULT_NAME = "INSIGHT BRIEF"
DEFAULT_BASE = "https://insightbriefnews.com"


def _load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def _ko_locale(a):
    """이 기사가 한국어판을 발행하는지 (i18n_core.article_locales 와 같은 규칙)."""
    src = (a or {}).get("lang") or "ko"
    if src not in ("ko", "en", "zh", "ja"):
        src = "ko"
    declared = a.get("locales")
    if isinstance(declared, list) and declared:
        picked = [l for l in ("ko", "en", "zh", "ja") if l in declared]
        if picked:
            if src not in picked:
                picked = [src] + picked
            return "ko" in picked
    return src == "ko"


def _to_kst(iso):
    d = datetime.datetime.fromisoformat(iso)
    if d.tzinfo is None:
        d = d.replace(tzinfo=KST)
    return d.astimezone(KST)


def collect_from_articles(hours=48, now=None):
    now = now or datetime.datetime.now(KST)
    cutoff = now - datetime.timedelta(hours=hours)
    site = _load("site.json")
    articles = _load("articles.json")
    base = (site.get("baseUrl") or DEFAULT_BASE).rstrip("/")
    name = (site.get("brand") or {}).get("name") or DEFAULT_NAME
    rows = []
    for a in articles:
        if not _ko_locale(a):
            continue
        published = _to_kst(a["publishedAt"])
        if published < cutoff or published > now + datetime.timedelta(hours=1):
            continue
        rows.append((published, f"{base}/a/{a['id']}.html", a["title"]))
    rows.sort(reverse=True)
    return name, rows


def parse_feed(xml_text):
    """feed.xml(RSS 2.0) → [(published KST, link, title)]"""
    rows = []
    for it in re.findall(r"<item>(.*?)</item>", xml_text, re.S):
        def g(tag):
            m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", it, re.S)
            return html.unescape(m.group(1)).strip() if m else ""
        link, title, pub = g("link"), g("title"), g("pubDate")
        if not (link and title and pub):
            continue
        dt = email.utils.parsedate_to_datetime(pub).astimezone(KST)
        rows.append((dt, link, title))
    return rows


def build(out=None, hours=48, feed=None):
    if feed:
        with urllib.request.urlopen(feed, timeout=30) as r:
            rows = parse_feed(r.read().decode("utf-8"))
        name = DEFAULT_NAME
        now = datetime.datetime.now(KST)
        cutoff = now - datetime.timedelta(hours=hours)
        rows = [r for r in rows if r[0] >= cutoff]
    else:
        name, rows = collect_from_articles(hours)
    body = ""
    for published, loc, title in rows:
        body += (
            "  <url>\n"
            f"    <loc>{html.escape(loc)}</loc>\n"
            "    <news:news>\n"
            "      <news:publication>\n"
            f"        <news:name>{html.escape(name)}</news:name>\n"
            "        <news:language>ko</news:language>\n"
            "      </news:publication>\n"
            f"      <news:publication_date>{published.isoformat(timespec='seconds')}</news:publication_date>\n"
            f"      <news:title>{html.escape(title)}</news:title>\n"
            "    </news:news>\n"
            "  </url>\n"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n'
        + body + "</urlset>\n"
    )
    out = out or os.path.join(ROOT, "news-sitemap.xml")
    with open(out, "w", encoding="utf-8") as f:
        f.write(xml)
    print(f"news-sitemap.xml: {len(rows)} URL → {out}")
    return len(rows)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=int, default=48)
    ap.add_argument("--out", default=None)
    ap.add_argument("--from-feed", default=None, help="RSS 주소(예: https://insightbriefnews.com/feed.xml)")
    args = ap.parse_args()
    build(out=args.out, hours=args.hours, feed=args.from_feed)
