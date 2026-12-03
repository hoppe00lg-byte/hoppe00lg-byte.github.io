#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sitemap.xml · robots.txt 만 다시 씁니다(전체 빌드 없이).

  python3 tools/build_sitemap_only.py

손으로 고친 index.html·기사 CSS 를 건드리지 않고, tools/build.py 와 같은 규칙
(4개국어 hreflang · SEA 곡별 페이지 포함)으로 사이트맵만 갱신할 때 씁니다.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

site = build.load("site.json")
articles = build.load("articles.json")
build.write_sitemap(site, articles)
n = sum(1 for line in open(os.path.join(build.ROOT, "sitemap.xml"), encoding="utf-8") if "<loc>" in line)
print("sitemap.xml:", n, "URL")
