#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""모든 페이지 푸터 맨 위에 법적 링크 줄을 넣습니다(멱등).

  python3 tools/add_footer_legal.py

  회사 소개 | 개인정보처리방침 | 이용약관 | 제휴 고지 | 문의

· 한국어 원본 페이지의 <footer class="site-footer"> 안에 <!-- IB:LEGAL-NAV --> 블록을 넣습니다.
  en·zh·ja 페이지는 tools/i18n_pages.py 가 사전으로 번역해 다시 만들므로 손대지 않습니다.
· app.js 가 그리는 푸터(빈 <footer>)는 assets/js/app.js renderFooter 안에서 같은 줄을 만듭니다.
· build_invest.py·build_geo.py 가 만드는 계산기 페이지는 각자 freight.html 푸터를 복사하므로
  여기서는 건너뜁니다(빌드 순서: 이 스크립트 → build.py → build_invest.py / build_geo.py).
"""
import glob
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

MARK_START = "<!-- IB:LEGAL-NAV -->"
MARK_END = "<!-- /IB:LEGAL-NAV -->"

LEGAL = (
    MARK_START + "\n"
    '<nav class="f-legal" aria-label="정책·문의 링크">'
    '<a href="about.html">회사 소개</a>'
    '<a href="privacy.html">개인정보처리방침</a>'
    '<a href="terms.html">이용약관</a>'
    '<a href="affiliate-disclosure.html">제휴 고지</a>'
    '<a href="contact.html">문의</a>'
    "</nav>\n"
    + MARK_END
)

# build_invest.py / build_geo.py 가 생성하는 페이지 — 각 스크립트가 freight.html 푸터를 씁니다.
GENERATED = {
    "investment.html", "portfolio.html", "bond-price.html", "bond-ytm.html",
    "stock-profit.html", "stock-avg.html", "stock-target.html", "stock-dividend.html",
    "geo.html",
}

FOOT_RE = re.compile(r'<footer class="site-footer" id="site-footer">(\s*<div class="container">)?', re.S)


def inject(src):
    """푸터 안 첫머리에 법적 링크 줄을 넣습니다. 이미 있으면 위치만 맞춥니다."""
    if MARK_START in src:
        # 이미 있으면 그대로 (문구가 바뀐 경우만 교체)
        src = re.sub(re.escape(MARK_START) + r".*?" + re.escape(MARK_END), LEGAL, src, flags=re.S)
        return src
    m = FOOT_RE.search(src)
    if not m:
        return src
    end = m.end()
    return src[:end] + "\n    " + LEGAL + src[end:]


def main():
    changed = []
    for path in sorted(glob.glob(os.path.join(ROOT, "*.html"))):
        name = os.path.basename(path)
        if name in GENERATED:
            continue
        src = open(path, encoding="utf-8").read()
        if '<footer class="site-footer"' not in src:
            continue
        out = inject(src)
        if out != src:
            open(path, "w", encoding="utf-8").write(out)
            changed.append(name)
    print("  법적 링크 줄 반영: %d개 페이지" % len(changed))
    for n in changed[:10]:
        print("    - " + n)
    if len(changed) > 10:
        print("    … 외 %d개" % (len(changed) - 10))


if __name__ == "__main__":
    main()
