#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""개인정보처리방침 4개국어 페이지를 2026-12 기준으로 맞춥니다(멱등).

  python3 tools/patch_policy_nav.py

· 시행일을 2026년 12월 2일로 갱신
· '쿠키와 제3자 서비스'에 제휴(어필리에이트) 마케팅 쿠키·거부 안내 추가
· 머리말 메뉴·바닥글에 '제휴 고지(Affiliate Disclosure)' 링크 추가
· 언어 전환 줄(KO·EN·CN·JP) 추가
이미 반영된 페이지는 건드리지 않습니다.
"""
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

LANG_CSS = """  .lang{display:flex;gap:10px;flex-wrap:wrap;font-size:12px;margin:0 0 18px}
  .lang a{padding:3px 8px;border:1px solid var(--rule);border-radius:4px;color:var(--ink-3);text-decoration:none}
  .lang a.is-on{background:var(--ink);border-color:var(--ink);color:#fff}
  footer.site nav.legal{display:flex;gap:10px;flex-wrap:wrap}
  header.site nav.top{display:flex;flex-wrap:wrap;align-items:center;gap:2px 0}
  header.site nav.top a{margin-left:0;margin-right:16px}
  @media(max-width:560px){header.site .wrap{padding-bottom:12px}header.site nav.top a{margin-right:14px;font-size:12.5px}}
"""

PAGES = {
    "ko": {
        "file": "privacy.html", "prefix": "/", "dir": "",
        "date_from": "시행일 2026년 11월 27일", "date_to": "시행일 2026년 12월 2일",
        "nav_after": '<a href="/contact.html">제보 · 문의</a>',
        "nav_add": '<a href="/affiliate-disclosure.html">제휴 고지</a>',
        "aff_link": '<a href="/affiliate-disclosure.html">제휴 마케팅 고지</a>',
        "bullet_after": "<li><strong>호스팅</strong>",
        "bullet": '<li><strong>제휴(어필리에이트) 마케팅</strong> — 기사·도구의 일부 링크는 제휴 링크이며, 쿠팡 파트너스와 Impact.com·PartnerStack·TradingView 등 제휴 네트워크가 클릭 시점에 쿠키를 설정해 유입 경로와 구매·가입 여부를 기록합니다. 이 쿠키는 해당 사업자가 관리하며, 보존 기간은 프로그램마다 다릅니다(통상 1일~90일). 거부 방법과 수수료 구조는 %s에 적었습니다.</li>',
        "note_from": "편집 원칙과 광고·협찬 기준은",
        "note_add": " 제휴 링크를 통한 수수료 발생 가능성과 편집 독립성 원칙은 제휴 마케팅 고지에 밝혔습니다.",
    },
    "en": {
        "file": "en/privacy.html", "prefix": "/en/", "dir": "en",
        "date_from": "Effective 27 November 2026", "date_to": "Effective 2 December 2026",
        "nav_after": '<a href="/en/contact.html">Contact</a>',
        "nav_add": '<a href="/en/affiliate-disclosure.html">Affiliate Disclosure</a>',
        "aff_link": '<a href="/en/affiliate-disclosure.html">Affiliate Disclosure</a>',
        "bullet_after": "<li><strong>Hosting</strong>",
        "bullet": '<li><strong>Affiliate marketing</strong> — some links in articles and tools are affiliate links. Coupang Partners and affiliate networks such as Impact.com, PartnerStack and TradingView set cookies when you click, recording the referring page and whether a purchase or sign-up followed. Those cookies are managed by the operator, and their lifetime differs by programme (typically 1 to 90 days). How to opt out, and how commissions work, is set out in the %s.</li>',
        "note_from": "Our editorial and advertising standards are described in",
        "note_add": " How affiliate links are disclosed, and how we keep them separate from editorial decisions, is set out in the Affiliate Disclosure.",
    },
    "zh": {
        "file": "zh/privacy.html", "prefix": "/zh/", "dir": "zh",
        "date_from": "生效日期 2026 年 11 月 27 日", "date_to": "生效日期 2026 年 12 月 2 日",
        "nav_after": '<a href="/zh/contact.html">联系</a>',
        "nav_add": '<a href="/zh/affiliate-disclosure.html">联盟营销披露</a>',
        "aff_link": '<a href="/zh/affiliate-disclosure.html">联盟营销披露</a>',
        "bullet_after": "<li><strong>托管",
        "bullet": '<li><strong>联盟营销（推广）</strong> — 报道与工具中的部分链接为推广链接。Coupang Partners 以及 Impact.com、PartnerStack、TradingView 等联盟网络会在点击时设置 Cookie，记录来源页面与是否完成购买或注册。这些 Cookie 由各运营方管理，保存期限因计划而异（通常1至90天）。拒绝方式与佣金结构见%s。</li>',
        "note_from": "编辑原则与广告（赞助）标准见",
        "note_add": " 推广链接的佣金可能性与编辑独立性原则见联盟营销披露。",
    },
    "ja": {
        "file": "ja/privacy.html", "prefix": "/ja/", "dir": "ja",
        "date_from": "施行日 2026年11月27日", "date_to": "施行日 2026年12月2日",
        "nav_after": '<a href="/ja/contact.html">お問い合わせ</a>',
        "nav_add": '<a href="/ja/affiliate-disclosure.html">アフィリエイト開示</a>',
        "aff_link": '<a href="/ja/affiliate-disclosure.html">アフィリエイト開示</a>',
        "bullet_after": "<li><strong>ホスティング",
        "bullet": '<li><strong>アフィリエイト（成果報酬型）マーケティング</strong> — 記事やツールの一部リンクはアフィリエイトリンクです。Coupang Partners や Impact.com、PartnerStack、TradingView などのアフィリエイトネットワークは、クリック時に Cookie を設定し、参照元ページと購入・登録の有無を記録します。Cookie は各事業者が管理し、保存期間はプログラムごとに異なります（通常1〜90日）。拒否方法と報酬の仕組みは%sに記載しています。</li>',
        "note_from": "編集原則と広告（提供）基準は",
        "note_add": " アフィリエイトリンクによる報酬の可能性と編集の独立性についてはアフィリエイト開示に記載しています。",
    },
}


def ensure_lang_css(src):
    if ".lang{display:flex" in src:
        return src
    return src.replace("</style>", LANG_CSS + "</style>", 1)


def lang_row(code, prefix):
    out = []
    for other, label, hreflang in (("ko", "KO", "ko"), ("en", "EN", "en"), ("zh", "CN", "zh-Hans"), ("ja", "JP", "ja")):
        p = {"ko": "/", "en": "/en/", "zh": "/zh/", "ja": "/ja/"}[other]
        cls = ' class="is-on" aria-current="true"' if other == code else ""
        out.append('<a href="%sprivacy.html" hreflang="%s" lang="%s"%s>%s</a>' % (p, hreflang, hreflang, cls, label))
    return '<nav class="lang" aria-label="Language">' + "".join(out) + "</nav>"


def patch(code):
    cfg = PAGES[code]
    path = os.path.join(ROOT, cfg["file"])
    src = open(path, encoding="utf-8").read()
    before = src

    src = src.replace(cfg["date_from"], cfg["date_to"])

    if cfg["aff_link"] not in src:
        src = src.replace(cfg["bullet_after"], cfg["bullet"] % cfg["aff_link"] + "\n      " + cfg["bullet_after"], 1)

    # 머리말 메뉴에만 추가합니다(본문·바닥글 링크와 같은 문자열이라 위치를 확인).
    t0 = src.find('<nav class="top">')
    t1 = src.find("</nav>", t0) if t0 >= 0 else -1
    if t0 >= 0 and t1 > t0 and cfg["aff_link"] not in src[t0:t1] and cfg["nav_after"] in src[t0:t1]:
        head = src[:t0]
        seg = src[t0:t1].replace(cfg["nav_after"], cfg["nav_after"] + cfg["nav_add"], 1)
        src = head + seg + src[t1:]

    # 바닥글 법적 링크 줄: 개인정보처리방침 링크 뒤에 제휴 고지를 붙입니다.
    foot_anchor = '<a href="%sprivacy.html">' % cfg["prefix"]
    idx = src.find(foot_anchor)
    if idx >= 0 and "footer" in src[:idx]:
        close = src.find("</a>", idx) + 4
        if cfg["aff_link"] not in src[close:close + 400]:
            src = src[:close] + cfg["aff_link"] + src[close:]

    if cfg["note_from"] in src and cfg["note_add"].strip() not in src:
        i = src.find(cfg["note_from"])
        j = src.find("</div>", i)
        if j > i:
            src = src[:j] + cfg["note_add"] + src[j:]

    src = ensure_lang_css(src)
    if 'class="lang"' not in src:
        block = '</header>\n<div class="wrap">' + lang_row(code, cfg["prefix"]) + "</div>"
        src = src.replace("</header>", block, 1)

    if src != before:
        open(path, "w", encoding="utf-8").write(src)
        return True
    return False


def main():
    for code in ("ko", "en", "zh", "ja"):
        print("  %s: %s" % (PAGES[code]["file"], "수정" if patch(code) else "변경 없음"))


if __name__ == "__main__":
    main()
