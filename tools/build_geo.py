#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI 검색(GEO·AEO) 진단기 · GEO 원고 생성기 — geo.html × 4개국어 생성.

  python3 tools/build_geo.py              # 한국어·영어·중국어·일본어
  python3 tools/build_geo.py --lang ko    # 한 언어만

원칙
  · 마크업은 이 파일에 한 번만 적고, 화면 문구는 tools/geo_str.py 의 손번역 표에서 가져옵니다.
  · 영·중·일 페이지에 한글이 한 글자도 남지 않으면 그 자리에서 멈춥니다(검사 후 저장).
  · 점수 계산·원고 생성은 assets/js/geo.js 가 브라우저 안에서만 합니다(서버·API 없음).
  · 상단 메뉴는 tools/nav_spec.py, 푸터는 해당 언어의 기존 페이지(freight.html) 푸터를 그대로 씁니다.
"""
import argparse
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nav_spec
from geo_str import PAGE, JS, ITEMS, LANGS

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE = "https://insightbriefnews.com"
SLUG = "geo"
HTML_LANG = {"ko": "ko", "en": "en", "zh": "zh-Hans", "ja": "ja"}
OG_LOCALE = {"ko": "ko_KR", "en": "en_US", "zh": "zh_CN", "ja": "ja_JP"}
DIRS = {"ko": "", "en": "en", "zh": "zh", "ja": "ja"}
CSS_V = "20261201a"
JS_V = "20261201a"
NAV_CSS_V = "20261130a"
NAV_JS_V = "20261124c"
HANGUL = re.compile(r"[가-힣]")

DATE_TEXT = {
    "ko": "2026년 12월 1일 화요일",
    "en": "1 December 2026",
    "zh": "2026年12月1日 星期二",
    "ja": "2026年12月1日 火曜日",
}
BRAND_NOTE = {
    "ko": "독립 경제·탐사 리서치 웹진",
    "en": "Independent economics & investigative research magazine",
    "zh": "独立经济·调查报道研究网络杂志",
    "ja": "独立系・経済調査報道リサーチ誌",
}
MASTHEAD = {
    "ko": ("인사이트 브리프", "숫자 뒤의 맥락을 읽습니다", "INSIGHT BRIEF 홈으로"),
    "en": ("Insight Brief", "We read the context behind the numbers", "INSIGHT BRIEF home"),
    "zh": ("洞察简报", "解读数字背后的脉络", "INSIGHT BRIEF 首页"),
    "ja": ("インサイトブリーフ", "数字の向こうの文脈を読む", "INSIGHT BRIEF ホームへ"),
}
SKIP = {"ko": "본문 바로가기", "en": "Skip to content", "zh": "跳到正文", "ja": "本文へ"}
TIP = {"ko": "제보하기", "en": "Send a tip", "zh": "提供线索", "ja": "情報提供"}
SUBSCRIBE = {"ko": "주간 브리핑 구독", "en": "Subscribe to the weekly brief", "zh": "订阅每周简报", "ja": "週刊ブリーフを購読"}
SEARCH_OPEN = {"ko": "검색 열기", "en": "Open search", "zh": "打开搜索", "ja": "検索を開く"}
SEARCH_PH = {"ko": "키워드로 검색", "en": "Search by keyword", "zh": "输入关键词搜索", "ja": "キーワードで検索"}
SEARCH_ARIA = {"ko": "기사 검색", "en": "Search articles", "zh": "搜索文章", "ja": "記事を検索"}
FOOTER_TOOL = {
    "ko": '<li><a href="geo.html">무료 도구 · AI 검색(GEO) 진단기</a></li>',
    "en": '<li><a href="geo.html">Free tool · AI search (GEO) checker</a></li>',
    "zh": '<li><a href="geo.html">免费工具 · AI 搜索（GEO）诊断器</a></li>',
    "ja": '<li><a href="geo.html">無料ツール · AI検索（GEO）診断ツール</a></li>',
}


def t(d, key, lang):
    val = d.get(key)
    if isinstance(val, dict):
        out = val.get(lang) or val.get("ko") or ""
    elif isinstance(val, str):
        out = val
    else:
        out = ""
    return out


def e(s):
    return html.escape(str(s), quote=True)


# --------------------------------------------------------------------------- 공통 조각
def url_for(lang):
    folder = DIRS[lang]
    return "%s/%s%s.html" % (BASE, (folder + "/") if folder else "", SLUG)


def lang_switch(lang):
    links = []
    for code, label in (("ko", "KO"), ("en", "EN"), ("zh", "CN"), ("ja", "JP")):
        if lang == code:
            links.append('<a href="%s" hreflang="%s" lang="%s" class="is-on" aria-current="true">%s</a>'
                         % (SLUG, HTML_LANG[code], HTML_LANG[code], label))
            continue
        if lang == "ko":
            href = "%s/%s" % (DIRS[code], SLUG)
        elif code == "ko":
            href = "../%s" % SLUG
        else:
            href = "../%s/%s" % (code, SLUG)
        links.append('<a href="%s" hreflang="%s" lang="%s">%s</a>'
                     % (href, HTML_LANG[code], HTML_LANG[code], label))
    return '<div class="lang-switch" role="group" aria-label="Language">' + "".join(links) + "</div>"


def footer_block(lang):
    src = open(os.path.join(ROOT, DIRS[lang], "freight.html"), encoding="utf-8").read()
    m = re.search(r'<footer class="site-footer".*?</footer>', src, re.S)
    if not m:
        raise SystemExit("푸터를 찾지 못했습니다: %s/freight.html" % lang)
    footer = m.group(0)
    line = FOOTER_TOOL[lang]
    marker = '<li><a href="freight.html">'
    idx = footer.find(marker)
    if idx >= 0 and "geo.html" not in footer:
        footer = footer[:idx] + line + "\n          " + footer[idx:]
    return footer


CRUMB_HOME = {"ko": "인사이트 브리프", "en": "Insight Brief", "zh": "洞察简报", "ja": "インサイトブリーフ"}
CRUMB_SELF = {"ko": "AI 검색·GEO 진단기", "en": "AI search & GEO checker", "zh": "AI 搜索·GEO 诊断器", "ja": "AI検索・GEO診断ツール"}


def _crumb_home(lang):
    return CRUMB_HOME[lang]


def _crumb_self(lang):
    return CRUMB_SELF[lang]


def breadcrumb(lang):
    return ('<nav class="iv-crumb" aria-label="Breadcrumb">'
            '<a href="./">%s</a><i aria-hidden="true">/</i><span>%s</span>'
            '<i aria-hidden="true">/</i><span>%s</span></nav>'
            % (e(_crumb_home(lang)), e(t(PAGE, "crumb_group", lang)), e(_crumb_self(lang))))


# --------------------------------------------------------------------------- 본문
def field(label, fid, value, hint=None, typ="text", ph=None, extra=""):
    a = ['class="iv-inw"']
    attrs = ' id="%s" type="%s" value="%s" autocomplete="off"' % (fid, typ, e(value))
    if ph:
        attrs += ' placeholder="%s"' % e(ph)
    return ('<div class="iv-f"><label for="%s">%s</label><div %s><input%s%s></div>%s</div>'
            % (fid, e(label), a[0], attrs, (" " + extra) if extra else "",
               ('<span class="iv-hint">%s</span>' % e(hint)) if hint else ""))


def textarea(label, fid, value, hint, rows=3):
    return ('<div class="iv-f iv-f-w"><label for="%s">%s</label>'
            '<div class="iv-inw"><textarea class="geo-ta" id="%s" rows="%d" autocomplete="off">%s</textarea></div>'
            '<span class="iv-hint">%s</span></div>'
            % (fid, e(label), fid, rows, e(value), e(hint)))


def body_inputs(lang):
    return (
        '<div class="iv-card"><h2><span class="iv-n">01</span>%s <small>%s</small></h2>'
        '<div class="iv-grid iv-g2">%s%s%s%s%s%s</div>%s%s</div>'
        % (e(t(PAGE, "c1t", lang)), e(t(PAGE, "c1n", lang)),
           field(t(PAGE, "lb_brand", lang), "geo-brand", t(PAGE, "ex_brand", lang)),
           field(t(PAGE, "lb_cat", lang), "geo-cat", t(PAGE, "ex_cat", lang)),
           field(t(PAGE, "lb_product", lang), "geo-product", t(PAGE, "ex_product", lang)),
           field(t(PAGE, "lb_audience", lang), "geo-audience", t(PAGE, "ex_audience", lang)),
           field(t(PAGE, "lb_url", lang), "geo-url", t(PAGE, "ex_url", lang),
                 hint=t(PAGE, "h_url", lang)),
           field(t(PAGE, "lb_contact", lang), "geo-contact", t(PAGE, "ex_contact", lang),
                 hint=t(PAGE, "h_contact", lang)),
           textarea(t(PAGE, "lb_strengths", lang), "geo-strengths",
                    t(PAGE, "ex_strengths", lang), t(PAGE, "h_strengths", lang)),
           textarea(t(PAGE, "lb_questions", lang), "geo-questions",
                    t(PAGE, "ex_questions", lang), t(PAGE, "h_questions", lang)))
    )


DEFAULTS = {
    "site": "2", "schema": "0", "faq": "1", "qa": "1", "robots": "1", "llms": "0",
    "cite": "1", "naver": "2", "entity": "1", "gbp": "0", "fresh": "2", "price": "1",
}


def body_checklist(lang):
    rows = []
    for key, weight in ITEMS:
        opts = []
        for val, lab in (("0", t(PAGE, "opt0", lang)), ("1", t(PAGE, "opt1", lang)), ("2", t(PAGE, "opt2", lang))):
            sel = " selected" if DEFAULTS.get(key) == val else ""
            opts.append('<option value="%s"%s>%s</option>' % (val, sel, e(lab)))
        rows.append(
            '<div class="geo-row"><div class="geo-row-l"><b>%s</b><span>%s</span></div>'
            '<span class="geo-w" aria-hidden="true">%d</span>'
            '<div class="iv-inw"><select class="geo-sel" id="geo-%s" data-item="%s">%s</select></div></div>'
            % (e(t(PAGE, "it_" + key, lang)), e(t(PAGE, "ih_" + key, lang)), weight, key, key, "".join(opts)))
    return ('<div class="iv-card"><h2><span class="iv-n">02</span>%s <small>%s</small></h2>'
            '<div class="geo-rows">%s</div></div>'
            % (e(t(PAGE, "c2t", lang)), e(t(PAGE, "c2n", lang)), "".join(rows)))


def body_toolbar(lang):
    return ('<div class="iv-toolbar"><p>%s</p>'
            '<button class="iv-btn iv-btn-primary" type="button" id="geo-print">%s</button>'
            '<button class="iv-btn" type="button" id="geo-copy-all">%s</button>'
            '<button class="iv-btn" type="button" id="geo-reset">%s</button></div>'
            % (e(t(PAGE, "toolbar_note", lang)), e(t(PAGE, "btn_print", lang)),
               e(t(PAGE, "btn_copyall", lang)), e(t(PAGE, "btn_reset", lang))))


def body_principles(lang):
    return ('<section class="geo-prin" aria-labelledby="geo-prin-t">'
            '<div class="iv-sec-head"><h2 id="geo-prin-t">%s</h2><span>3</span></div>'
            '<div class="geo-prin-grid">'
            '<div><b>01</b><p>%s</p></div><div><b>02</b><p>%s</p></div><div><b>03</b><p>%s</p></div>'
            '</div><p class="geo-honest">%s</p></section>'
            % (e(t(PAGE, "prin_t", lang)), e(t(PAGE, "prin1", lang)),
               e(t(PAGE, "prin2", lang)), e(t(PAGE, "prin3", lang)), e(t(PAGE, "honest", lang))))


def body_how(lang):
    return ('<section class="iv-how" aria-labelledby="geo-how-t">'
            '<div class="iv-sec-head"><h2 id="geo-how-t">%s</h2><span>3</span></div>'
            '<div class="iv-how-grid">'
            '<div class="iv-how-card"><span class="k">STEP 01</span><h3>%s</h3><p>%s</p></div>'
            '<div class="iv-how-card"><span class="k">STEP 02</span><h3>%s</h3><p>%s</p></div>'
            '<div class="iv-how-card"><span class="k">STEP 03</span><h3>%s</h3><p>%s</p></div>'
            '</div></section>'
            % (e(t(PAGE, "how_t", lang)),
               e(t(PAGE, "how1t", lang)), e(t(PAGE, "how1p", lang)),
               e(t(PAGE, "how2t", lang)), e(t(PAGE, "how2p", lang)),
               e(t(PAGE, "how3t", lang)), e(t(PAGE, "how3p", lang))))


def body_faq(lang):
    items = []
    for i in range(1, 6):
        items.append("<dt>%s</dt><dd>%s</dd>" % (e(t(PAGE, "faq%dq" % i, lang)),
                                                e(t(PAGE, "faq%da" % i, lang))))
    return ('<section class="iv-faq" aria-labelledby="geo-faq-t">'
            '<div class="iv-sec-head"><h2 id="geo-faq-t">%s</h2><span>5</span></div>'
            '<dl>%s</dl></section>' % (e(t(PAGE, "faq_t", lang)), "".join(items)))


def body_related(lang):
    rel = [("adsense.html", "rel1t", "rel1p"), ("review-reply.html", "rel2t", "rel2p"),
           ("seller.html", "rel3t", "rel3p"), ("ad.html", "rel4t", "rel4p")]
    cards = "".join('<a class="iv-link" href="%s"><b>%s</b><span>%s</span></a>'
                    % (href, e(t(PAGE, kt, lang)), e(t(PAGE, kp, lang))) for href, kt, kp in rel)
    return ('<section aria-labelledby="geo-rel-t" style="margin-top:clamp(20px,3vw,30px)">'
            '<div class="iv-sec-head"><h2 id="geo-rel-t">%s</h2><span>INSIGHT BRIEF</span></div>'
            '<div class="iv-links">%s</div></section>' % (e(t(PAGE, "rel_t", lang)), cards))


def body_legal(lang):
    return ('<section class="iv-legal" aria-labelledby="geo-legal-t">'
            '<h3 id="geo-legal-t">%s</h3>'
            '<p><b>%s</b> — %s</p><p><b>%s</b> — %s</p><p><b>%s</b> — %s</p></section>'
            '<p class="iv-disclaimer">%s</p>'
            % (e(t(PAGE, "legal_t", lang)),
               e(t(PAGE, "legal1b", lang)), e(t(PAGE, "legal1p", lang)),
               e(t(PAGE, "legal2b", lang)), e(t(PAGE, "legal2p", lang)),
               e(t(PAGE, "legal3b", lang)), e(t(PAGE, "legal3p", lang)),
               e(t(PAGE, "disclaimer", lang))))


def body_main(lang):
    badges = [t(PAGE, k, lang) for k in ("b_free", "b_nosignup", "b_noserver", "b_4lang", "b_pdf")]
    return (
        breadcrumb(lang)
        + '<div class="iv-head"><span class="iv-kicker">%s</span><h1>%s<br><em>%s</em></h1>'
          '<p class="iv-dek">%s</p><div class="iv-badges">%s</div></div>'
        % (e(t(PAGE, "kicker", lang)), e(t(PAGE, "h1", lang)), e(t(PAGE, "h1em", lang)),
           e(t(PAGE, "dek", lang)), "".join("<span>%s</span>" % e(b) for b in badges))
        + body_inputs(lang)
        + body_checklist(lang)
        + '<div class="iv-out" id="geo-out" aria-live="polite"></div>'
        + '<div class="iv-card" id="geo-gen-card"><h2><span class="iv-n">04</span>%s <small>%s</small></h2>'
          '<div id="geo-gen"></div></div>'
        % (e(t(PAGE, "c4t", lang)), e(t(PAGE, "c4n", lang)))
        + body_toolbar(lang)
        + body_principles(lang)
        + body_how(lang)
        + body_faq(lang)
        + body_related(lang)
        + body_legal(lang)
    )


# --------------------------------------------------------------------------- 문서 조립
def str_payload(lang):
    out = {}
    for key, val in JS.items():
        out[key] = val.get(lang) or val.get("ko") or ""
    # 브라우저가 그리는 문구 가운데 PAGE 표에 있는 것(항목 이름·힌트·입력 라벨)도 같이 넣습니다.
    for key, val in PAGE.items():
        if key.startswith(("it_", "ih_", "lb_")):
            out[key] = val.get(lang) or val.get("ko") or ""
    return out


def build_page(lang):
    folder = DIRS[lang]
    A = "../" if folder else ""
    url = url_for(lang)
    title = t(PAGE, "meta_title", lang)
    desc = t(PAGE, "meta_desc", lang)
    ogt = t(PAGE, "og_title", lang)
    ogd = t(PAGE, "og_desc", lang)
    html_lang = HTML_LANG[lang]
    mh = MASTHEAD[lang]

    ld = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": t(PAGE, "schema_name", lang),
        "url": url,
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Any",
        "inLanguage": html_lang,
        "description": desc,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
        "isAccessibleForFree": True,
        "publisher": {"@type": "Organization", "name": "INSIGHT BRIEF", "url": BASE},
    }
    crumbs = [
        {"@type": "ListItem", "position": 1, "name": CRUMB_HOME[lang], "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": t(PAGE, "crumb_group", lang), "item": BASE + "/biz.html"},
        {"@type": "ListItem", "position": 3, "name": CRUMB_SELF[lang], "item": url},
    ]
    ld2 = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumbs}

    alt = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (HTML_LANG[l], url_for(l))
                  for l in LANGS) + '<link rel="alternate" hreflang="x-default" href="%s">' % url_for("ko")

    head = f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-adsense-account" content="ca-pub-7853253075143438">
<!-- 애드센스: 운영 도메인(insightbriefnews.com)에서만 로드 — 로컬·미리보기에서는 요청하지 않습니다 -->
<script>(function(){var h=(location.hostname||"").toLowerCase();var ok=(h==="insightbriefnews.com"||h==="www.insightbriefnews.com");window.__ibAdsAllowed=ok;if(!ok)return;var s=document.createElement("script");s.async=true;s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7853253075143438";s.crossOrigin="anonymous";s.setAttribute("data-adsense-loader","");document.head.appendChild(s);})();</script>
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#17140f">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="INSIGHT BRIEF">
<meta property="og:title" content="{e(ogt)}">
<meta property="og:description" content="{e(ogd)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
<meta property="og:image" content="{BASE}/assets/img/og.png">
<meta name="twitter:image" content="{BASE}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(ogt)}">
<meta name="twitter:description" content="{e(ogd)}">
<link rel="icon" href="{A}assets/img/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="INSIGHT BRIEF RSS" href="feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600;700;900&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{A}assets/css/style.css?v=20261206d">
<link rel="stylesheet" href="{A}assets/css/monetize.css?v=20261123m">
<link rel="stylesheet" href="{A}assets/css/invest.css?v=20261130a">
<link rel="stylesheet" href="{A}assets/css/geo.css?v={CSS_V}">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<script type="application/ld+json">
{json.dumps(ld2, ensure_ascii=False, indent=2)}
</script>
<link rel="stylesheet" href="{A}assets/css/nav.css?v={NAV_CSS_V}">
<script nowprocket data-noptimize="1" data-cfasync="false" data-wpfc-render="false" seraph-accel-crit="1" data-no-defer="1" data-cmp-ab="2"> (function () {{ var script = document.createElement("script"); script.async = 1; script.setAttribute("data-cmp-ab","2"); script.src = 'https://emrldco.com/NjA3Mjc5.js?t=607279'; document.head.appendChild(script); }})(); </script>
<!-- IB:I18N-HEAD -->
{alt}
<link rel="stylesheet" href="{A}assets/css/i18n.css?v=20261124a">
<script src="{A}assets/js/i18n.js?v=20261124a" defer></script>
<!-- /IB:I18N-HEAD -->
<!-- IB:VENDORS -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-GXYJ52M3GC"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-GXYJ52M3GC");</script>
<script src="https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js" defer></script>
<script src="{A}assets/js/vendors.js?v=20261126a" defer></script>
<link rel="stylesheet" href="{A}assets/css/widgets.css?v=20261126a">
<link rel="stylesheet" href="{A}assets/css/chat.css?v=20261124c">
<!-- /IB:VENDORS -->
</head>
<body data-page="tool" data-tool="geo">
<a class="skip" href="#main">{e(SKIP[lang])}</a>

<header class="site-header">
  <div class="topbar">
    <div class="container">
      <div class="tb-left">
        <span class="live"><i></i>INDEPENDENT</span>
        <span class="tb-sep"></span>
        <span id="today-date">{e(DATE_TEXT[lang])}</span>
      </div>
      <div class="tb-right">{lang_switch(lang)}
        <span class="opt">{e(BRAND_NOTE[lang])}</span>
        <span class="tb-sep opt"></span>
        <span>VOL. 01</span>
      </div>
    </div>
  </div>
  <div class="masthead">
    <div class="container">
      <div class="brand">
        <a href="./" aria-label="{e(mh[2])}">
          <span class="mark" aria-hidden="true"></span>
          <span class="name">INSIGHT <em>BRIEF</em></span>
        </a>
        <div class="sub">
          <b>{e(mh[0])}</b>
          <span class="bar" aria-hidden="true"></span>
          <span>{e(mh[1])}</span>
        </div>
      </div>
      <div class="mast-tools">
        <a class="btn btn-ghost btn-sm" href="contact.html#tip">{e(TIP[lang])}</a>
        <a class="btn btn-accent btn-sm" href="./#subscribe">{e(SUBSCRIBE[lang])}</a>
        <button class="icon-btn search-toggle" type="button" aria-label="{e(SEARCH_OPEN[lang])}" aria-expanded="false" aria-controls="search-mobile">
          <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="1.7"></circle><path d="m20 20-3.6-3.6" fill="none" stroke="currentColor" stroke-width="1.7"></path></svg>
        </button>
      </div>
    </div>
  </div>
</header>

<div class="nav-wrap">
  <div class="container">
    {nav_spec.render(lang, "", ("trade", "geo"))}
    <form class="search search-desktop" role="search" action="./" method="get">
      <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="1.7"></circle><path d="m20 20-3.6-3.6" fill="none" stroke="currentColor" stroke-width="1.7"></path></svg>
      <input type="search" name="q" placeholder="{e(SEARCH_PH[lang])}" aria-label="{e(SEARCH_ARIA[lang])}" autocomplete="off">
    </form>
  </div>
</div>
<div class="search-mobile" id="search-mobile" hidden>
  <form class="search" role="search" action="./" method="get">
    <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="1.7"></circle><path d="m20 20-3.6-3.6" fill="none" stroke="currentColor" stroke-width="1.7"></path></svg>
    <input type="search" name="q" placeholder="{e(SEARCH_PH[lang])}" aria-label="{e(SEARCH_ARIA[lang])}" autocomplete="off">
  </form>
</div>
"""

    payload = json.dumps(str_payload(lang), ensure_ascii=False).replace("</", "<\\/")
    main = ('<main id="main" class="iv-main">\n<div class="container iv-wrap">\n'
            + body_main(lang)
            + '</div>\n</main>\n\n<div id="iv-print" aria-hidden="true"></div>\n'
            '<div class="iv-toast" id="iv-toast" role="status" aria-live="polite"></div>\n'
            '<script type="application/json" id="iv-str">%s</script>\n' % payload)

    tail = f"""
{footer_block(lang)}

<script src="{A}assets/js/monetize.js?v=20261129c" defer></script>
<script src="{A}assets/js/invest-core.js?v=20261130a" defer></script>
<script src="{A}assets/js/geo.js?v={JS_V}" defer></script>
<script src="{A}assets/js/nav.js?v={NAV_JS_V}"></script>
<!-- IB:CHAT-FLOAT -->
<script src="{A}assets/js/chat-float.js?v=20261124c" defer></script>
<!-- /IB:CHAT-FLOAT -->
</body>
</html>
"""
    return head + main + tail


def check_tables():
    """영·중·일 문구 표에 한글이 섞였는지 먼저 확인합니다(손번역 검수)."""
    bad = []
    for name, table in (("PAGE", PAGE), ("JS", JS)):
        for key, val in table.items():
            for lang in ("en", "zh", "ja"):
                txt = val.get(lang)
                if txt and HANGUL.search(txt):
                    bad.append("%s.%s[%s]: %s" % (name, key, lang, txt[:60]))
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=list(LANGS))
    args = ap.parse_args()
    bad = check_tables()
    if bad:
        print("문구 표에 한글이 남아 있습니다(영·중·일은 손번역):")
        for b in bad[:20]:
            print("  x " + b)
        return 1
    langs = [args.lang] if args.lang else list(LANGS)
    made = 0
    for lang in langs:
        text = build_page(lang)
        folder = os.path.join(ROOT, DIRS[lang]) if DIRS[lang] else ROOT
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, SLUG + ".html")
        if lang != "ko":
            left = [l for l in text.split("\n") if HANGUL.search(l)]
            if left:
                print("! %s/%s.html 에 한글 %d줄 — 저장하지 않았습니다." % (DIRS[lang], SLUG, len(left)))
                for l in left[:8]:
                    print("   " + l.strip()[:160])
                return 1
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        made += 1
        print("built %s%s.html (%d bytes)" % ((DIRS[lang] + "/") if DIRS[lang] else "", SLUG, len(text)))
    print("완료: %d개 파일" % made)
    return 0


if __name__ == "__main__":
    sys.exit(main())
