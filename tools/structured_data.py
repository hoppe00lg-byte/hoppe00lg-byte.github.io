#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""검색엔진용 구조화 데이터(JSON-LD)를 만듭니다.

  · 기사 페이지(a/{id}.html · /en/a/ …) → NewsArticle
  · 첫 페이지(index.html · /en/ · /zh/ · /ja/) → WebSite (+ publisher Organization)

구글 뉴스·리치 결과, 빙·네이버·다음·바이두가 제목·발행시각·언어·섹션을
기사 단위로 정확히 읽게 하는 부분입니다. 값은 data/articles.json·site.json 의
공개 정보만 쓰고 추정하지 않습니다.

  python3 tools/structured_data.py --check   # 사이트의 기사 페이지에 LD 가 있는지 점검
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from i18n_core import ALL_LANGS, KO, LANGS  # noqa: E402

BASE = "https://insightbriefnews.com"
MARK_START = "<!-- IB:JSONLD -->"
MARK_END = "<!-- /IB:JSONLD -->"
BLOCK_RE = re.compile(re.escape(MARK_START) + r".*?" + re.escape(MARK_END) + r"[ \t]*\n?", re.S)


def lang_meta(lang):
    return KO if lang == "ko" else LANGS[lang]


def absolute(url):
    url = str(url or "").strip()
    if not url:
        return ""
    if re.match(r"^[a-z]+://", url, re.I):
        return url
    return BASE + "/" + url.lstrip("/")


def article_url(a, lang):
    path = f"a/{a['id']}.html"
    return f"{BASE}/{path}" if lang == "ko" else f"{BASE}/{lang}/{path}"


def article_ld(site, a, lang):
    """기사 하나의 NewsArticle 구조화 데이터."""
    brand = site.get("brand") or {}
    name = brand.get("name") or "INSIGHT BRIEF"
    url = article_url(a, lang)
    meta = lang_meta(lang)
    cat = next((c for c in site.get("categories", []) if c["id"] == a.get("category")), {})
    author = (a.get("author") or "").strip()
    # 편집실·편집국 명의는 사람이 아니라 조직으로 적습니다.
    author_node = {
        "@type": "Organization" if ("편집" in author or "Desk" in author or "desk" in author or not author) else "Person",
        "name": author or name,
    }
    image = absolute(a.get("coverImage")) or f"{BASE}/assets/img/og.png"
    ld = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "url": url,
        "headline": a.get("title") or "",
        "description": a.get("deck") or "",
        "image": [image],
        "datePublished": a.get("publishedAt") or "",
        "dateModified": a.get("updatedAt") or a.get("publishedAt") or "",
        "inLanguage": meta["htmlLang"],
        "author": author_node,
        "publisher": {
            "@type": "NewsMediaOrganization",
            "name": name,
            "url": f"{BASE}/",
            "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/img/logo-masthead.png", "width": 1344, "height": 756},
        },
        "articleSection": cat.get("label") or a.get("category") or "",
        "keywords": ", ".join(a.get("tags") or []),
        "isAccessibleForFree": True,
    }
    summary = a.get("summary") or []
    if summary:
        ld["abstract"] = " ".join(summary)
    return ld


# --- FAQPage (본문 Q/A 블록 자동 추출) -----------------------------------------
# 새 기사 본문에 아래처럼 질문·답변 줄을 넣으면 FAQPage 구조화 데이터가 자동으로 붙습니다.
#
#   **Q.** 원료 가격은 왜 올랐나요?
#   **A.** 3분기 공급 계약이 줄어 현물 프리미엄이 붙었습니다.
#
# 기존 기사 본문은 건드리지 않습니다(사용자 지시: 신규 발행분만 적용).
Q_LINE_RE = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:\*\*|__)?\s*Q\s*\d{0,2}\s*[.．)）:：]\s*(?:\*\*|__)?\s*(.*)$"
)
A_LINE_RE = re.compile(
    r"^\s*(?:\*\*|__)?\s*A\s*\d{0,2}\s*[.．)）:：]\s*(?:\*\*|__)?\s*(.*)$"
)
HEADING_RE = re.compile(r"^\s*#{1,6}\s+")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((?:[^)]+)\)")
TAG_RE = re.compile(r"<[^>]+>")


def plain_text(s):
    """본문 한 줄의 마크다운 장식을 걷어내고 평문으로 만듭니다."""
    s = MD_LINK_RE.sub(r"\1", s or "")
    s = TAG_RE.sub("", s)
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = re.sub(r"^\s*[>\-*+]\s+", "", s)
    return re.sub(r"\s+", " ", s).strip(" \t")


def faq_pairs(body, limit=20):
    """기사 본문에서 (질문, 답변) 쌍을 뽑습니다.

    질문 줄은 `Q.`·`**Q.**`·`Q1)`·`### Q.` 처럼 Q 뒤에 구분 기호가 있는 줄만 봅니다
    (분기 표기 'Q4 GDP …' 같은 줄을 질문으로 잘못 잡지 않기 위해서입니다).
    답변은 다음 줄이 `A.` 로 시작하면 그 줄부터, 아니면 바로 다음 일반 줄을 씁니다.
    답변은 빈 줄·다음 질문·다음 소제목에서 끊깁니다.
    """
    lines = (body or "").replace("\r", "").split("\n")
    pairs = []
    i = 0
    while i < len(lines) and len(pairs) < limit:
        m = Q_LINE_RE.match(lines[i])
        if not m:
            i += 1
            continue
        q = plain_text(m.group(1))
        # '**Q.**' 뒤에서 줄이 끝난 경우(질문이 다음 줄에 이어짐)
        if not q and i + 1 < len(lines) and lines[i + 1].strip():
            q = plain_text(lines[i + 1])
            i += 1
        if len(q) < 2:
            i += 1
            continue
        # 답변 수집
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j >= len(lines):
            break
        nxt = lines[j]
        if Q_LINE_RE.match(nxt) or HEADING_RE.match(nxt):
            i = j
            continue
        am = A_LINE_RE.match(nxt)
        parts = []
        if am:
            parts.append(plain_text(am.group(1)))
            j += 1
        while j < len(lines):
            line = lines[j]
            if not line.strip():
                break
            if Q_LINE_RE.match(line) or A_LINE_RE.match(line) or HEADING_RE.match(line):
                break
            if line.strip().startswith("|") or line.strip().startswith("---"):
                break
            parts.append(plain_text(line))
            j += 1
        answer = " ".join(p for p in parts if p).strip()
        if len(answer) >= 2:
            pairs.append((q, answer))
        i = j
    return pairs


def faq_ld(a, lang="ko"):
    """기사 하나의 FAQPage 구조화 데이터. FAQ 쌍이 없으면 None(기존 기사 그대로)."""
    pairs = faq_pairs(a.get("body") or "")
    if not pairs:
        return None
    meta = lang_meta(lang)
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": article_url(a, lang) + "#faq",
        "url": article_url(a, lang),
        "inLanguage": meta["htmlLang"],
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": ans},
            }
            for q, ans in pairs
        ],
    }


def website_ld(site, lang):
    """첫 페이지의 WebSite 구조화 데이터(사이트 이름·언어·발행처)."""
    brand = site.get("brand") or {}
    name = brand.get("name") or "INSIGHT BRIEF"
    home = f"{BASE}/" if lang == "ko" else f"{BASE}/{lang}/"
    node = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": f"{BASE}/#website-{lang}",
        "url": home,
        "name": name,
        "inLanguage": lang_meta(lang)["htmlLang"],
        "publisher": {
            "@type": "NewsMediaOrganization",
            "@id": f"{BASE}/#organization",
            "name": name,
            "url": f"{BASE}/",
            "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/img/logo-masthead.png", "width": 1344, "height": 756},
        },
    }
    alt = brand.get("nameKo") or brand.get("name")
    if alt and alt != name:
        node["alternateName"] = alt
    return node


def script_tag(obj):
    payload = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    # 본문에 </script> 가 들어가도 마크업이 끊기지 않게 합니다.
    payload = payload.replace("</", "<\\/")
    return f'<script type="application/ld+json">{payload}</script>\n'


def inject(src, *objs):
    """구조화 데이터 블록을 <head> 끝에 넣습니다(여러 번 실행해도 한 번만)."""
    src = BLOCK_RE.sub("", src)
    tags = "".join(script_tag(o) for o in objs if o)
    if not tags or "</head>" not in src:
        return src
    block = f"{MARK_START}\n{tags}{MARK_END}"
    return src.replace("</head>", block + "\n</head>", 1)


def check():
    """기사 페이지에 NewsArticle 이, 첫 페이지에 WebSite 가 있는지 확인합니다."""
    problems = []
    missing = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel_dir = os.path.relpath(dirpath, ROOT)
        dirnames[:] = [d for d in dirnames if d not in (".git", "assets", "data", "tools", "screenshots", "supabase")]
        for name in filenames:
            if not name.endswith(".html") or re.match(r"^(google|naver)[0-9a-z]+\.html$", name):
                continue
            rel = name if rel_dir == "." else os.path.join(rel_dir, name)
            try:
                with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                    src = f.read()
            except OSError:
                continue
            is_article = "/a/" in rel.replace(os.sep, "/")
            if is_article and '"@type":"NewsArticle"' not in src:
                problems.append(f"{rel}: NewsArticle 없음")
                missing += 1
            if rel.replace(os.sep, "/") in ("index.html", "en/index.html", "zh/index.html", "ja/index.html") \
                    and '"@type":"WebSite"' not in src:
                problems.append(f"{rel}: WebSite 없음")
                missing += 1
    for p in problems:
        print("·", p)
    print(f"구조화 데이터 점검: 문제 {missing}건")
    return 1 if missing else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="구조화 데이터(JSON-LD) 점검")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        sys.exit(check())
    ap.print_help()
