# -*- coding: utf-8 -*-
import re, os, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _picks_data import UI, P, ICO, CATS, TIER_TEXT, TAG, AMZ, UPDATED

ROOT = os.path.dirname(os.path.abspath(__file__))
DONOR = {"ko": "sourcing.html", "en": "en/sourcing.html", "ja": "ja/sourcing.html", "zh": "zh/sourcing.html"}
PREFIX = {"ko": "", "en": "../", "ja": "../", "zh": "../"}
NAV_LABEL = {"ko": "BRIEF PICKS (아마존)", "en": "BRIEF PICKS (Amazon)", "ja": "BRIEF PICKS（Amazon）", "zh": "BRIEF PICKS（亚马逊）"}
HREF = {"ko": "picks.html", "en": "picks.html", "ja": "picks.html", "zh": "picks.html"}
TODAY = {"ko": "2026년 12월 2일 수요일", "en": "December 2, 2026 (Wednesday)",
         "ja": "2026年12月2日(水曜日)", "zh": "2026年12月2日 星期三"}
CANON = {"ko": "https://insightbriefnews.com/picks.html",
         "en": "https://insightbriefnews.com/en/picks.html",
         "ja": "https://insightbriefnews.com/ja/picks.html",
         "zh": "https://insightbriefnews.com/zh/picks.html"}
ALT = {"ko": "https://insightbriefnews.com/picks.html",
       "en": "https://insightbriefnews.com/en/picks.html",
       "ja": "https://insightbriefnews.com/ja/picks.html",
       "zh": "https://insightbriefnews.com/zh/picks.html"}


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def blocks(lang):
    s = read(DONOR[lang])
    h0 = s.index('<header class="site-header">')
    h1 = s.index("</header>", h0) + len("</header>")
    header = s[h0:h1]
    n0 = s.index('<div class="nav-wrap">')
    f = s.index("</form>", n0)
    n1 = s.index("</div>\n</div>", f) + len("</div>\n</div>")
    nav = s[n0:n1]
    ft0 = s.index('<footer class="site-footer"')
    ft1 = s.index("</footer>", ft0) + len("</footer>")
    footer = s[ft0:ft1]
    # add BRIEF PICKS into the nav (after the Coupang gear-picks link)
    nav = re.sub(r'(<a href="links\.html"[^>]*>[^<]*</a>)',
                 r'\1\n          <a href="picks.html" data-nav-key="picks">' + NAV_LABEL[lang] + '</a>', nav, count=1)
    # today's date in the top bar (the donor page keeps a stale string)
    header = re.sub(r'(id="today-date">)[^<]*(<)', lambda m: m.group(1) + TODAY[lang] + m.group(2), header, count=1)
    # footer: add to the Publication column when present
    footer = footer.replace('<li><a href="sitemap.html">', '<li><a href="picks.html">' + NAV_LABEL[lang] + '</a></li>\n          <li><a href="sitemap.html">', 1)
    # strip Opensignal/analytics noise not needed
    return header, nav, footer


def esc(t):
    return html.escape(t, quote=True)


def card(lang, p):
    d = p[lang]
    ui = UI[lang]
    if p.get("asin"):
        url = AMZ % p["asin"]
    else:
        url = p["url"]
    tier = TIER_TEXT[lang][p["tier"]]
    specs = "".join(
        f'<li data-k="{esc(k)}"><b>{esc(k)}</b><span>{esc(v)}</span></li>' for k, v in d["s"])
    pros = "".join(f"<li>{esc(x)}</li>" for x in d["pro"])
    cons = "".join(f"<li>{esc(x)}</li>" for x in d["con"])
    return f'''      <article class="pk-card" id="pk-{p["k"]}" data-cat="{p["cat"]}" data-tier="{p["tier"]}" data-rank="{p["rank"]}" data-name="{esc(d["name"])}">
        <div class="pk-card-top">
          <span class="pk-ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{ICO[p["ico"]]}</svg></span>
          <div class="pk-id"><h3>{esc(d["name"])}</h3><p><b class="pk-code">{p["code"]}</b> {esc(d["sub"])}</p></div>
          <span class="pk-tier" aria-label="{esc(ui["tier_label"])}">{esc(tier)}</span>
        </div>
        <p class="pk-best"><b>{esc(ui["best"])}</b> {esc(d["best"])}</p>
        <ul class="pk-specs">{specs}</ul>
        <div class="pk-pc">
          <div class="pk-pros"><h4>{esc(ui["pro"])}</h4><ul>{pros}</ul></div>
          <div class="pk-cons"><h4>{esc(ui["con"])}</h4><ul>{cons}</ul></div>
        </div>
        <div class="pk-cta-row">
          <a class="pk-cta" href="{esc(url)}" target="_blank" rel="sponsored noopener noreferrer">{esc(ui["cta"])}
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
          <span class="pk-cta-note">{esc(ui["cta_note"])}</span>
        </div>
      </article>'''


def build(lang):
    ui = UI[lang]
    pre = PREFIX[lang]
    header, nav, footer = blocks(lang)
    cards_by_cat = {c: [p for p in P if p["cat"] == c] for c, *_ in CATS}

    sections = []
    for cat, kk, kh, kp, aid in CATS:
        items = "\n".join(card(lang, p) for p in cards_by_cat[cat])
        sections.append(f'''    <section class="pk-sec" id="{aid}" aria-labelledby="{aid}-h">
      <div class="pk-sec-head">
        <span class="pk-sec-k">{esc(ui[kk])}</span>
        <h2 id="{aid}-h">{esc(ui[kh])}</h2>
        <p>{esc(ui[kp])}</p>
      </div>
      <div class="pk-grid pk-grid--{len(cards_by_cat[cat])}">
{items}
      </div>
    </section>''')
    sections = "\n".join(sections)

    faq = [(ui["q1"], ui["a1"]), (ui["q2"], ui["a2"]), (ui["q3"], ui["a3"]), (ui["q4"], ui["a4"])]
    faq_html = "\n".join(
        f'      <details class="pk-faq-i"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)
    faq_ld = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq],
    }
    itemlist = {
        "@context": "https://schema.org", "@type": "ItemList",
        "name": ui["ogtitle"],
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": p[lang]["name"], "url": (AMZ % p["asin"]) if p.get("asin") else p["url"]}
                            for i, p in enumerate(P)],
    }

    jsi18n = {"tpl": ui["rec_n"], "empty": ui["rec_empty"], "cta": ui["cta"], "specCol": ui["spec_col"], "tierRow": ui["tier_label"], "hint": ui["rec_hint"]}
    badges = "".join(f"<span>{esc(b)}</span>" for b in ui["badges"])
    use_opts = [("any", ui["use_any"]), ("ai", ui["use_ai"]), ("office", ui["use_office"]), ("ind", ui["use_ind"]), ("bounty", ui["use_bounty"])]
    bud_opts = [("any", ui["bud_any"]), ("low", ui["bud_low"]), ("mid", ui["bud_mid"]), ("high", ui["bud_high"])]
    use_html = "".join(f'<option value="{v}">{esc(t)}</option>' for v, t in use_opts)
    bud_html = "".join(f'<option value="{v}">{esc(t)}</option>' for v, t in bud_opts)

    head = f'''<!DOCTYPE html>
<html lang="{ui["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="google-adsense-account" content="ca-pub-7853253075143438">
<!-- 애드센스: 운영 도메인(insightbriefnews.com)에서만 로드 — 로컬·미리보기에서는 요청하지 않습니다 -->
<script>(function(){var h=(location.hostname||"").toLowerCase();var ok=(h==="insightbriefnews.com"||h==="www.insightbriefnews.com");window.__ibAdsAllowed=ok;if(!ok)return;var s=document.createElement("script");s.async=true;s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7853253075143438";s.crossOrigin="anonymous";s.setAttribute("data-adsense-loader","");document.head.appendChild(s);})();</script>
<title>{esc(ui["title"])}</title>
<meta name="description" content="{esc(ui["desc"])}">
<meta name="theme-color" content="#17140f">
<link rel="canonical" href="{CANON[lang]}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="INSIGHT BRIEF">
<meta property="og:title" content="{esc(ui["ogtitle"])}">
<meta property="og:description" content="{esc(ui["desc"])}">
<meta property="og:url" content="{CANON[lang]}">
<meta property="og:locale" content="{ui["locale"]}">
<meta property="og:image" content="https://insightbriefnews.com/assets/img/og.{ "ko" if lang=="ko" else lang }.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(ui["ogtitle"])}">
<meta name="twitter:description" content="{esc(ui["desc"])}">
<link rel="icon" href="{pre}assets/img/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="INSIGHT BRIEF RSS" href="{pre}feed.xml">
<link rel="alternate" hreflang="ko" href="{ALT["ko"]}">
<link rel="alternate" hreflang="en" href="{ALT["en"]}">
<link rel="alternate" hreflang="ja" href="{ALT["ja"]}">
<link rel="alternate" hreflang="zh-Hans" href="{ALT["zh"]}">
<link rel="alternate" hreflang="x-default" href="{ALT["ko"]}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif:wght@400;500;600;700;900&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{pre}assets/css/style.css?v=20261206d">
<link rel="stylesheet" href="{pre}assets/css/nav.css?v=20261130a">
<link rel="stylesheet" href="{pre}assets/css/picks.css?v=20261202a">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-GXYJ52M3GC"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-GXYJ52M3GC");</script>
<script type="application/ld+json">{json.dumps(itemlist, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq_ld, ensure_ascii=False)}</script>
</head>
<body data-page="tool">
<a class="skip" href="#main">Skip</a>
{header}
{nav}

<main id="main" class="pk-main">
  <div class="container">

    <aside class="pk-disc" aria-label="{esc(ui["disc_title"])}">
      <div class="pk-disc-k">{esc(ui["disc_title"])}</div>
      <p>{esc(ui["disc"])}</p>
      <p class="pk-disc-tail">{esc(ui["disc_tail"])} <code>insightbrief2-20</code> · <a href="{pre}affiliate-disclosure.html">{esc(ui["disc_more"])}</a></p>
    </aside>

    <header class="pk-head">
      <div class="pk-head-meta">
        <span class="kicker">{esc(ui["kicker"])}</span>
        <span class="pk-stamp">{esc(ui["updated"])}</span>
      </div>
      <h1><span>{esc(ui["h1a"])}</span> <em>{esc(ui["h1b"])}</em></h1>
      <p class="pk-dek">{esc(ui["dek"])}</p>
      <div class="pk-badges">{badges}</div>
    </header>

    <section class="pk-filter" id="pk-filter" aria-labelledby="pk-filter-h">
      <div class="pk-filter-txt">
        <h2 id="pk-filter-h">{esc(ui["f_title"])}</h2>
        <p>{esc(ui["f_sub"])}</p>
      </div>
      <form class="pk-filter-form" id="pk-form" onsubmit="return false">
        <label>{esc(ui["f_use"])}
          <select id="pk-use" name="use">{use_html}</select>
        </label>
        <label>{esc(ui["f_budget"])}
          <select id="pk-budget" name="budget">{bud_html}</select>
        </label>
        <button type="button" class="pk-go" id="pk-go">{esc(ui["f_go"])}</button>
        <button type="button" class="pk-reset" id="pk-reset" hidden>{esc(ui["f_reset"])}</button>
      </form>
    </section>

    <section class="pk-rec" id="pk-rec" hidden aria-live="polite">
      <div class="pk-rec-head">
        <h2>{esc(ui["rec_h"])}</h2>
        <p id="pk-rec-sum"></p>
      </div>
      <div class="pk-rec-list" id="pk-rec-list"></div>
      <div class="pk-cmp" id="pk-cmp" hidden>
        <h3>{esc(ui["cmp_h"])}</h3>
        <div class="pk-cmp-scroll"><table id="pk-cmp-table"></table></div>
        <p class="pk-cmp-note">{esc(ui["cmp_p"])}</p>
      </div>
    </section>

{sections}

    <section class="pk-method" id="pk-method" aria-labelledby="pk-method-h">
      <span class="pk-sec-k">{esc(ui["m_k"])}</span>
      <h2 id="pk-method-h">{esc(ui["m_h"])}</h2>
      <div class="pk-method-grid">
        <div><h3>{esc(ui["m1_t"])}</h3><p>{esc(ui["m1"])}</p></div>
        <div><h3>{esc(ui["m2_t"])}</h3><p>{esc(ui["m2"])}</p></div>
        <div><h3>{esc(ui["m3_t"])}</h3><p>{esc(ui["m3"])}</p></div>
        <div><h3>{esc(ui["m4_t"])}</h3><p>{esc(ui["m4"])}</p></div>
      </div>
      <p class="pk-tool-row"><a class="pk-tool" href="{pre}{ui["tool_href"]}">{esc(ui["tool_link"])}
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a></p>
    </section>

    <section class="pk-faq" id="pk-faq" aria-labelledby="pk-faq-h">
      <span class="pk-sec-k">{esc(ui["faq_k"])}</span>
      <h2 id="pk-faq-h">{esc(ui["faq_h"])}</h2>
{faq_html}
    </section>

    <aside class="pk-disc pk-disc--bottom">
      <p>{esc(ui["disc2"])} <a href="{pre}affiliate-disclosure.html">{esc(ui["disc_more"])}</a></p>
    </aside>

  </div>
</main>

{footer}
<script type="application/json" id="pk-i18n">{json.dumps(jsi18n, ensure_ascii=False)}</script>
<script src="{pre}assets/js/nav.js?v=20261124c"></script>
<script src="{pre}assets/js/picks.js?v=20261202a"></script>
</body>
</html>
'''
    return head


if __name__ == "__main__":
    outs = {"ko": "picks.html", "en": "en/picks.html", "ja": "ja/picks.html", "zh": "zh/picks.html"}
    for lang, path in outs.items():
        s = build(lang)
        with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f:
            f.write(s)
        print(path, len(s), "hangul" , sum(1 for ch in s if "\uac00" <= ch <= "\ud7a3"))
