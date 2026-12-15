#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""외국어판(en·zh·ja) 번역 품질 검사 — 한글이 남은 페이지와 대표 오역을 찾습니다.

  python3 tools/i18n_quality.py                 # 사이트 전체 검사(문제 있으면 종료코드 1)
  python3 tools/i18n_quality.py --report        # 파일별로 자세히
  python3 tools/i18n_quality.py --fix-terms     # fixes.json 의 확정 표기로 오역 토큰만 바로잡기
  python3 tools/i18n_quality.py --article ID    # 한 기사의 en·zh·ja 페이지만 검사
  python3 tools/i18n_quality.py --json          # 기계가 읽는 결과

왜 필요한가
  2026-12-14 애드센스가 '가치가 별로 없는 콘텐츠'로 사이트를 반려했습니다. 가장 강한 신호는
  검수 없는 기계번역이었습니다 — 한국어 "출발점은 유가다"가 영어 "The starting point is
  Confucianism.", 중국어 "出发点是儒家思想。", 일본어 "出発点は有価です。"로 색인됐고,
  외국어판 여러 쪽에 한국어 문단이 그대로 남아 있었습니다.
  이 검사는 그 두 가지(대표 오역 토큰 · 한글 잔존)를 발행 전과 배포 전에 결정적으로 잡습니다.

허용 목록(ALLOW)에 있는 것은 한글이어도 문제로 보지 않습니다 — 상호·대표자명·작품 원제·
언어명·판례 사건번호처럼 그 언어로 옮기면 오히려 사실이 틀어지는 고유명사입니다.
"""
from __future__ import annotations

import argparse
import glob
import html as htmllib
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
LOCALES = ("en", "zh", "ja")

HANGUL = re.compile(r"[\uac00-\ud7a3\u1100-\u11ff\u3130-\u318f]+")

# 한글이 남아도 되는 것 — 고유명사·원제·언어명·사건번호.
ALLOW_PATTERNS = [
    r"SEA\s*[(（]\s*세아\s*[)）]",   # 아티스트 고유명 표기 — 구조화 데이터의 정식 이름
    r"제이엔케이코리아",          # 판매자 법인명(스토어 푸터) — 등록 상호 그대로
    r"김정수",                    # 대표자 성명
    r"한국어",                    # 언어 선택기의 언어 이름
    r"폭싹\s*속았수다",           # 드라마 원제(일본어판은 원제를 병기)
    r"K-공감",                    # 정책브리핑 별칭
    r"20\d{2}다\d+",              # 판례 사건번호(2019다279283)
    r"다\s*\(\s*\d",              # 사건번호 앞뒤 조각
]
ALLOW_RE = re.compile("|".join(ALLOW_PATTERNS))

# 대표 오역 — 기계번역이 한국어 낱말을 동음이의어로 옮긴 것.
#   유가(油價, oil price) → 儒家(Confucian) / 有価(securities)
BANNED = {
    "en": [
        (re.compile(r"\bConfucianism\b"), "oil prices"),
        (re.compile(r"\bConfucian\b(?=\s+(?:thought|philosophy|tradition))"), "oil-price"),
        (re.compile(r"\bConfucianism\b"), "oil prices"),
        (re.compile(r"\bThe starting point is Confucian\w*"), "The starting point is the oil price"),
        (re.compile(r"\bConfucius\b"), "oil price"),
    ],
    "zh": [
        (re.compile(r"儒家思想"), "油价"),
        (re.compile(r"儒家"), "油价"),
        (re.compile(r"出发点是有価"), "出发点是油价"),
    ],
    "ja": [
        (re.compile(r"有価です"), "原油価格です"),
        (re.compile(r"出発点は有価"), "出発点は原油価格"),
        (re.compile(r"儒教思想"), "原油価格"),
        (re.compile(r"儒教"), "原油価格"),
    ],
}

BANNED_LABEL = {
    "en": "유가(油價)를 儒家(Confucian)로 옮긴 오역",
    "zh": "유가(油價)를 儒家思想으로 옮긴 오역",
    "ja": "유가(油價)를 有価로 옮긴 오역",
}


# ── 페이지에서 사람이 읽는 글만 뽑기 ──────────────────────────────────────────
TAG_RE = re.compile(r"<[^>]+>")
SCRIPT_RE = re.compile(r"<script\b[^>]*>.*?</script>", re.S | re.I)
STYLE_RE = re.compile(r"<style\b[^>]*>.*?</style>", re.S | re.I)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
META_RE = re.compile(r"<meta\b[^>]*>", re.I)
ATTR_RE = re.compile(r'(name|property|content|alt)="([^"]*)"', re.I)
JSONLD_RE = re.compile(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', re.S | re.I)


def _visible_lines(markup: str) -> list[str]:
    s = SCRIPT_RE.sub(" ", markup)
    s = STYLE_RE.sub(" ", s)
    s = COMMENT_RE.sub(" ", s)
    s = re.sub(r"<(br|/p|/div|/li|/h[1-6]|/tr|/td|/dt|/dd)\b[^>]*>", "\n", s, flags=re.I)
    s = TAG_RE.sub(" ", s)
    s = htmllib.unescape(s)
    return [re.sub(r"[ \t\u00a0]+", " ", line).strip() for line in s.split("\n") if line.strip()]


def _head_strings(markup: str) -> list[str]:
    """<title>·meta content·alt — 검색결과·공유 카드에 그대로 나오는 글."""
    out = []
    for m in TITLE_RE.finditer(markup):
        out.append(htmllib.unescape(m.group(1)).strip())
    for tag in META_RE.findall(markup):
        attrs = dict((k.lower(), htmllib.unescape(v)) for k, v in ATTR_RE.findall(tag))
        name = (attrs.get("name") or attrs.get("property") or "").lower()
        if name.startswith(("description", "og:title", "og:description", "twitter:title", "twitter:description")):
            if attrs.get("content"):
                out.append(attrs["content"].strip())
    for m in re.finditer(r'\balt="([^"]*)"', markup):
        v = htmllib.unescape(m.group(1)).strip()
        if v:
            out.append(v)
    return [s for s in out if s]


def _jsonld_strings(markup: str) -> list[str]:
    out = []

    def walk(node):
        if isinstance(node, dict):
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
        elif isinstance(node, str):
            out.append(node)

    for blob in JSONLD_RE.findall(markup):
        try:
            walk(json.loads(blob))
        except Exception:  # noqa: BLE001
            continue
    return out


def page_strings(markup: str) -> list[str]:
    return _visible_lines(markup) + _head_strings(markup) + _jsonld_strings(markup)


# ── 검사 ──────────────────────────────────────────────────────────────────
def hangul_left(text: str) -> list[str]:
    """허용 목록에 없는 한글 덩어리만 돌려줍니다."""
    stripped = ALLOW_RE.sub(" ", text)
    return HANGUL.findall(stripped)


def banned_hits(text: str, lang: str) -> list[str]:
    hits = []
    for rx, _good in BANNED.get(lang, []):
        for m in rx.finditer(text):
            hits.append(m.group(0))
    return list(dict.fromkeys(hits))


def check_markup(markup: str, lang: str) -> list[str]:
    problems = []
    seen = set()
    for s in page_strings(markup):
        ko = hangul_left(s)
        if ko and s not in seen:
            seen.add(s)
            problems.append("한글 잔존: " + re.sub(r"\s+", " ", s)[:110] + f"  [{', '.join(sorted(set(ko)))[:40]}]")
        bad = banned_hits(s, lang)
        if bad:
            problems.append(BANNED_LABEL.get(lang, "대표 오역") + ": " + re.sub(r"\s+", " ", s)[:110])
    # 같은 문장이 여러 번 나와도 한 번만 보고합니다.
    return list(dict.fromkeys(problems))


def iter_pages(lang: str, article: str | None = None) -> list[str]:
    if article:
        # 기사 하나만 — 그 언어판이 없는 기사는 isfile 로 걸러집니다.
        return [os.path.join(ROOT, lang, "a", article + ".html")]
    base = os.path.join(ROOT, lang)
    return sorted(glob.glob(os.path.join(base, "**", "*.html"), recursive=True))


def check(article: str | None = None, langs=LOCALES) -> dict[str, list[str]]:
    report: dict[str, list[str]] = {}
    for lang in langs:
        for path in iter_pages(lang, article):
            if not os.path.isfile(path):
                continue
            with open(path, encoding="utf-8") as f:
                markup = f.read()
            problems = check_markup(markup, lang)
            if problems:
                report[os.path.relpath(path, ROOT)] = problems
    return report


# ── 확정 표기로 바로잡기 ────────────────────────────────────────────────────
def load_fixes() -> dict[str, list[list[str]]]:
    path = os.path.join(ROOT, "data", "i18n", "fixes.json")
    try:
        with open(path, encoding="utf-8") as f:
            return {k: v for k, v in (json.load(f) or {}).items() if isinstance(v, list)}
    except Exception:  # noqa: BLE001
        return {}


def fix_terms(paths: list[str] | None = None, langs=LOCALES) -> int:
    """fixes.json 의 (잘못된 표기 → 확정 표기)를 페이지 본문·머리에 적용합니다."""
    fixes = load_fixes()
    changed = 0
    for lang in langs:
        rules = [(a, b) for a, b in fixes.get(lang, []) if isinstance(a, str) and isinstance(b, str)]
        if not rules:
            continue
        targets = paths or iter_pages(lang)
        for path in targets:
            if not os.path.isfile(path):
                continue
            with open(path, encoding="utf-8") as f:
                src = f.read()
            out = src
            for a, b in rules:
                out = out.replace(a, b)
            for rx, good in BANNED.get(lang, []):
                out = rx.sub(good, out)
            if out != src:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(out)
                changed += 1
    return changed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true", help="파일별 문제를 자세히 보여줍니다")
    ap.add_argument("--json", action="store_true", help="JSON 으로 출력")
    ap.add_argument("--fix-terms", action="store_true", help="fixes.json·확정 표기로 오역 토큰 교정")
    ap.add_argument("--article", default=None, help="기사 ID 하나만 검사")
    ap.add_argument("--lang", action="append", choices=LOCALES)
    args = ap.parse_args(argv)
    langs = tuple(args.lang or LOCALES)

    if args.fix_terms:
        n = fix_terms(langs=langs)
        print(f"오역 토큰 교정: {n}개 파일")

    report = check(article=args.article, langs=langs)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=1))
    else:
        total = sum(len(v) for v in report.values())
        print(f"외국어판 번역 검사: 파일 {len(report)}개 · 문제 {total}건")
        for path, problems in report.items():
            print(f"  - {path}  ({len(problems)}건)")
            if args.report:
                for p in problems:
                    print(f"      · {p}")
            else:
                print(f"      · {problems[0][:120]}")
    return 1 if report else 0


if __name__ == "__main__":
    sys.exit(main())
