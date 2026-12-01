#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""한국어 원본 페이지에서 아직 번역되지 않은 화면 문장을 모아 사전(overrides.json)에 채웁니다.

  python3 tools/fill_missing_i18n.py --dry     # 무엇이 비었는지만 보기
  python3 tools/fill_missing_i18n.py           # 기계번역해 overrides.json 에 추가

i18n_pages.py 는 문장을 '텍스트 노드 단위'로 사전에서 찾으므로, 여기서도 같은 단위
(텍스트 노드 + placeholder·aria-label·title·alt)로 모읍니다. 이미 세 언어 사전에
있는 문장은 건너뜁니다. 번역문은 tools/i18n_cache.json 에도 쌓입니다.
"""
import argparse
import glob
import html as htmlmod
import json
import os
import re
import sys
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n_core as C

ROOT = C.ROOT
OVERRIDES = os.path.join(ROOT, "data", "i18n", "overrides.json")
HANGUL = re.compile(r"[가-힣]")
ATTRS = ("placeholder", "aria-label", "title", "alt", "content", "value",
         "data-ask", "data-buy", "data-mid", "data-wait", "data-th-badge", "data-label", "label")

# 번역하지 않고 그대로 두는 것(곡명·고유명사 등)
KEEP = {"낯가림", "쫑이", "세아", "인사이트 브리프", "비엠아이 컬럼", "정보공유집단"}

SKIP = {"SCRIPT", "STYLE", "NOSCRIPT", "CODE", "TEXTAREA"}


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.texts = []

    def handle_starttag(self, tag, attrs):
        self.stack.append(tag.upper())
        for k, v in attrs:
            if k in ATTRS and v and HANGUL.search(v):
                self.texts.append(re.sub(r"\s+", " ", v).strip())

    def handle_endtag(self, tag):
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if any(t in SKIP for t in self.stack):
            return
        if HANGUL.search(data):
            t = re.sub(r"\s+", " ", data).strip()
            if t:
                self.texts.append(t)


def collect(paths):
    out = []
    seen = set()
    for p in paths:
        try:
            src = open(p, encoding="utf-8").read()
        except OSError:
            continue
        c = Collector()
        c.feed(src)
        for t in c.texts:
            if t in seen or len(t) > 600:
                continue
            seen.add(t)
            out.append(t)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--pages", default="", help="쉼표로 구분한 페이지 목록(기본: 루트 전체)")
    ap.add_argument("--report", default="")
    args = ap.parse_args()

    if args.pages:
        paths = [os.path.join(ROOT, x) for x in args.pages.split(",")]
    else:
        paths = sorted(glob.glob(os.path.join(ROOT, "*.html")))

    texts = collect(paths)
    over = json.load(open(OVERRIDES, encoding="utf-8"))
    known = over["strings"]

    dicts = {}
    for lang in ("en", "zh", "ja"):
        with open(os.path.join(ROOT, "data", "i18n", "%s.json" % lang), encoding="utf-8") as f:
            dicts[lang] = json.load(f).get("strings", {})

    missing = []
    for t in texts:
        if t in KEEP:
            continue
        if all(t in dicts[lang] for lang in ("en", "zh", "ja")):
            continue
        if t in known:
            continue
        missing.append(t)

    print("화면 문장 %d개 · 사전에 없는 문장 %d개" % (len(texts), len(missing)))
    if args.dry:
        for t in missing:
            print("  -", t[:120])
        return

    trans = {}
    for lang in ("en", "zh", "ja"):
        trans[lang] = C.translate(missing, lang)
    added = 0
    for i, t in enumerate(missing):
        over["strings"][t] = [trans["en"][i], trans["zh"][i], trans["ja"][i]]
        added += 1
    json.dump(over, open(OVERRIDES, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("overrides.json 에 %d개 추가 (총 %d개)" % (added, len(over["strings"])))
    if args.report:
        json.dump({t: [trans["en"][i], trans["zh"][i], trans["ja"][i]] for i, t in enumerate(missing)},
                  open(os.path.join(ROOT, args.report), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
