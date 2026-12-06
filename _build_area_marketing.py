# -*- coding: utf-8 -*-
"""area-marketing.html 빌드 (ko / en / ja / zh).

사용:
  python3 _build_area_marketing.py
결과:
  area-marketing.html, en/area-marketing.html, ja/area-marketing.html, zh/area-marketing.html
"""
import json, os, re, sys, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, 'data', 'area-marketing.json')
ORDER = os.path.join(ROOT, 'data', 'area-marketing-order.json')
FOOD_CODES = ['한식음식점', '분식전문점', '치킨전문점', '호프-간이주점', '커피-음료', '제과점',
              '일식음식점', '중식음식점', '양식음식점', '패스트푸드점']

sys.path.insert(0, ROOT)
from _am_i18n import UI, IND, GU, TY, EXT, AGES, DAYS_SHORT, DAYS_LONG, HOURS_SHORT, HOURS_LONG, CHANNELS, GOALS, KW, ITEMS
from _am_i18n2 import COPY, PAGE

BASE = 'https://insightbriefnews.com/'
LANGS = [
    ('ko', '', 'ko'),
    ('en', 'en/', 'en'),
    ('ja', 'ja/', 'ja'),
    ('zh', 'zh/', 'zh-Hans'),
]

HEAD = '''<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-adsense-account" content="ca-pub-7853253075143438">
<!-- 애드센스: 운영 도메인(insightbriefnews.com)에서만 로드 — 로컬·미리보기에서는 요청하지 않습니다 -->
<script>(function(){var h=(location.hostname||"").toLowerCase();var ok=(h==="insightbriefnews.com"||h==="www.insightbriefnews.com");window.__ibAdsAllowed=ok;if(!ok)return;var s=document.createElement("script");s.async=true;s.src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7853253075143438";s.crossOrigin="anonymous";s.setAttribute("data-adsense-loader","");document.head.appendChild(s);})();</script>
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#17140f">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="INSIGHT BRIEF">
<meta property="og:title" content="{ogt}">
<meta property="og:description" content="{ogd}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:image" content="https://insightbriefnews.com/assets/img/og.png">
<meta name="twitter:image" content="https://insightbriefnews.com/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{ogt}">
<meta name="twitter:description" content="{ogd}">
<link rel="icon" href="{A}assets/img/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="INSIGHT BRIEF RSS" href="{A}feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@400;500;600;700;900&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{A}assets/css/style.css?v=20261206d">
<link rel="stylesheet" href="{A}assets/css/monetize.css?v=20261123m">
<link rel="stylesheet" href="{A}assets/css/invest.css?v=20261130a">
<link rel="stylesheet" href="{A}assets/css/area.css?v=20261201j">
<script type="application/ld+json">
{ld}
</script>
<link rel="stylesheet" href="{A}assets/css/nav.css?v=20261130a">
<!-- IB:I18N-HEAD -->
{hreflang}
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
'''

MAIN = '''<main id="main" class="iv-main">
<div class="container iv-wrap">
<nav class="iv-crumb" aria-label="Breadcrumb"><a href="./">{bc0}</a><i aria-hidden="true">/</i><span>{bc1}</span><i aria-hidden="true">/</i><span>{bc2}</span></nav>
<div class="iv-head">
<span class="iv-kicker">{kicker}</span>
<h1>{h1a}<br><em>{h1b}</em></h1>
<p class="iv-dek">{dek}</p>
<div class="iv-badges">{badges}</div>
</div>

<div class="iv-card">
<h2><span class="iv-n">01</span>{card1} <small>{card1s}</small></h2>
<div class="iv-grid iv-g2">
  <div class="am-f"><label for="am-gu">{lb_gu}</label>
    <select class="am-sel" id="am-gu"></select>
    <span class="am-hint">{hint_gu}</span></div>
  <div class="am-f"><label for="am-ind">{lb_ind}</label>
    <select class="am-sel" id="am-ind"></select></div>
  <div class="am-f"><label for="am-ty">{lb_ty}</label>
    <select class="am-sel" id="am-ty"></select></div>
  <div class="am-f"><label for="am-aov">{lb_aov}</label>
    <select class="am-sel" id="am-aov">
      <option value="0">{aov0}</option>
      <option value="1">{aov1}</option>
      <option value="2">{aov2}</option>
      <option value="3">{aov3}</option>
    </select>
    <span class="am-hint" id="am-aov-hint"></span></div>
  <div class="am-f am-f-w"><label>{lb_goal}</label>
    <div class="am-goals">
      <label class="am-radio"><input type="radio" name="am-goal" value="new" checked><span>{goal_new}</span></label>
      <label class="am-radio"><input type="radio" name="am-goal" value="repeat"><span>{goal_repeat}</span></label>
      <label class="am-radio"><input type="radio" name="am-goal" value="ticket"><span>{goal_ticket}</span></label>
    </div>
    <span class="am-hint">{hint_goal}</span></div>
</div>
</div>

<div class="iv-toolbar">
<p>{tb_note}</p>
<button class="iv-btn iv-btn-primary" type="button" id="am-print">{btn_print}</button>
</div>

<div class="iv-out am-report" id="am-out" aria-live="polite"></div>

<section class="iv-sec" aria-labelledby="am-src-t" style="margin-top:clamp(20px,3vw,30px)">
<div class="iv-sec-head"><h2 id="am-src-t">{src_t}</h2><span>DATA</span></div>
<p class="am-lead">{src_s}</p>
<div style="overflow-x:auto">
<table class="am-src"><thead><tr><th>{sh0}</th><th>{sh1}</th><th>{sh2}</th></tr></thead><tbody>
{src_rows}
</tbody></table></div>
<p class="am-note"><b>{lim_t}</b> — {lim_p}</p>
</section>

<section class="iv-how" aria-labelledby="am-how-t">
<div class="iv-sec-head"><h2 id="am-how-t">{how_t}</h2><span>3</span></div>
<div class="iv-how-grid">{steps}</div>
</section>

<section class="iv-faq" aria-labelledby="am-faq-t">
<div class="iv-sec-head"><h2 id="am-faq-t">{faq_t}</h2><span>5</span></div>
<dl>{faq}</dl>
</section>

<section aria-labelledby="am-rel-t" style="margin-top:clamp(20px,3vw,30px)">
<div class="iv-sec-head"><h2 id="am-rel-t">{rel_t}</h2><span>INSIGHT BRIEF</span></div>
<div class="iv-links">{rel}</div>
<div class="am-copy" style="margin-top:12px">
  <div class="am-copy-h"><b>{kmong_t}</b></div>
  <p>{kmong_p}</p>
</div>
</section>

<section class="iv-legal" aria-labelledby="am-lg-t">
<h3 id="am-lg-t">{legal_t}</h3>
{lg}
</section>
<p class="iv-disclaimer">{disc}</p>
</div>
</main>

<div id="iv-print" aria-hidden="true"></div>
<div class="iv-toast" id="iv-toast" role="status" aria-live="polite"></div>
'''

TAIL = '''<script src="{A}assets/js/monetize.js?v=20261129c" defer></script>
<script src="{A}assets/js/invest-core.js?v=20261130a" defer></script>
<script src="{A}assets/js/area-marketing.js?v=20261201j" defer></script>
<script src="{A}assets/js/nav.js?v=20261124c"></script>
<!-- IB:CHAT-FLOAT -->
<script src="{A}assets/js/chat-float.js?v=20261124c" defer></script>
<!-- /IB:CHAT-FLOAT -->
</body>
</html>
'''

AOV_LABELS = {
    'ko': ['1만원 이하', '1만~2만원', '2만~4만원', '4만원 이상'],
    'en': ['under KRW 10,000', 'KRW 10,000 – 20,000', 'KRW 20,000 – 40,000', 'over KRW 40,000'],
    'ja': ['1万ウォン以下', '1万〜2万ウォン', '2万〜4万ウォン', '4万ウォン以上'],
    'zh': ['1万韩元以下', '1万~2万韩元', '2万~4万韩元', '4万韩元以上'],
}
OG_LOCALE = {'ko': 'ko_KR', 'en': 'en_US', 'ja': 'ja_JP', 'zh': 'zh_CN'}
HREFLANG = {'ko': 'ko', 'en': 'en', 'ja': 'ja', 'zh': 'zh-Hans'}


def header_footer(lang):
    src = os.path.join(ROOT, 'geo.html') if lang == 'ko' else os.path.join(ROOT, lang, 'geo.html')
    with open(src, encoding='utf-8') as f:
        h = f.read()
    body_start = h.index('<body')
    main_start = h.index('<main')
    seg = h[body_start:main_start]
    foot_start = h.index('<footer')
    foot_end = h.index('</footer>') + len('</footer>')
    foot = h[foot_start:foot_end]

    seg = seg.replace('data-tool="geo"', 'data-tool="area"')
    seg = seg.replace('data-nav-key="geo" class="is-active" aria-current="page"', 'data-nav-key="geo"')
    seg = re.sub(r'<a href="area-marketing\.html"[^>]*data-nav-key="area"[^>]*>[^<]*</a>', '', seg)
    # 언어 전환 링크를 이 페이지로
    FROM_HL = {'ko': 'ko', 'en': 'en', 'zh-Hans': 'zh', 'ja': 'ja'}
    TO_HL = {'ko': 'ko', 'en': 'en', 'zh': 'zh-Hans', 'ja': 'ja'}
    BASE = {'ko': 'area-marketing.html', 'en': 'en/area-marketing.html',
            'zh': 'zh/area-marketing.html', 'ja': 'ja/area-marketing.html'}

    def _lang(m):
        lk = FROM_HL[m.group(1)]
        if lang == 'ko':
            href = BASE[lk]
        elif lk == lang:
            href = 'area-marketing.html'
        else:
            href = '../' + BASE[lk]
        return '<a href="%s" hreflang="%s"' % (href, TO_HL[lk])

    seg = re.sub(r'<a href="[^"]*" hreflang="(ko|en|zh-Hans|ja)"', _lang, seg)
    # geo 링크 뒤에 새 메뉴 삽입
    i = seg.index('data-nav-key="geo"')
    j = seg.index('</a>', i) + 4
    anchor = ('<a href="area-marketing.html" data-nav-key="area" class="is-active" aria-current="page">'
              + PAGE[lang]['nav_label'] + '</a>')
    seg = seg[:j] + anchor + seg[j:]
    # 푸터 무료 도구 목록에도 한 줄
    m = re.search(r'<li><a href="geo\.html">[^<]*</a></li>', foot)
    if m:
        foot = foot[:m.end()] + ('<li><a href="area-marketing.html">'
                                 + PAGE[lang]['nav_label'] + '</a></li>') + foot[m.end():]
    return seg, foot


def build(lang, folder, html_lang):
    p = PAGE[lang]
    d = json.load(open(DATA, encoding='utf-8'))
    d.update(json.load(open(ORDER, encoding='utf-8')))
    canon = BASE + folder + 'area-marketing.html'

    alt = []
    for (lg, fd, hl) in LANGS:
        alt.append('<link rel="alternate" hreflang="%s" href="%s%sarea-marketing.html">' % (hl, BASE, fd))
    alt.append('<link rel="alternate" hreflang="x-default" href="%sarea-marketing.html">' % BASE)

    ld = {
        '@context': 'https://schema.org',
        '@type': 'WebApplication',
        'name': 'BRIEF ' + p['h1a'],
        'url': canon,
        'applicationCategory': 'BusinessApplication',
        'operatingSystem': 'Any',
        'inLanguage': html_lang,
        'description': p['desc'],
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'KRW'},
        'isAccessibleForFree': True,
        'publisher': {'@type': 'Organization', 'name': 'INSIGHT BRIEF', 'url': 'https://insightbriefnews.com'},
    }
    ld2 = {
        '@context': 'https://schema.org',
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': p['bc'][0], 'item': BASE + folder},
            {'@type': 'ListItem', 'position': 2, 'name': p['bc'][1], 'item': BASE + folder + 'biz.html'},
            {'@type': 'ListItem', 'position': 3, 'name': p['bc'][2], 'item': canon},
        ],
    }

    A = '../' if folder else ''
    head = HEAD.format(
        A=A, html_lang=html_lang, title=html.escape(p['title']), desc=html.escape(p['desc']),
        canon=canon, ogt=html.escape(p['ogt']), ogd=html.escape(p['ogd']),
        og_locale=OG_LOCALE[lang], hreflang=''.join(alt),
        ld=json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + json.dumps(ld2, ensure_ascii=False, indent=1),
    )

    seg, foot = header_footer(lang)
    aov = AOV_LABELS[lang]
    steps = ''.join(
        '<div class="iv-how-card"><span class="k">STEP 0%d</span><h3>%s</h3><p>%s</p></div>' % (i + 1, s[0], s[1])
        for i, s in enumerate(p['steps']))
    faq = ''.join('<dt>%s</dt><dd>%s</dd>' % (q, a) for q, a in p['faq'])
    src_rows = ''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % tuple(r) for r in p['src_rows'])
    rel = ''.join('<a class="iv-link" href="%s"><b>%s</b><span>%s</span></a>' % tuple(r) for r in p['rel'])
    lg = ''.join('<p><b>%s</b> — %s</p>' % (b, t) for b, t in p['lg'])

    main = MAIN.format(
        bc0=p['bc'][0], bc1=p['bc'][1], bc2=p['bc'][2], kicker=p['kicker'],
        h1a=p['h1a'], h1b=p['h1b'], dek=p['dek'],
        badges=''.join('<span>%s</span>' % b for b in p['badges']),
        card1=p['card1'], card1s=p['card1s'],
        lb_gu=p['lb_gu'], lb_ind=p['lb_ind'], lb_ty=p['lb_ty'], lb_aov=p['lb_aov'], lb_goal=p['lb_goal'],
        hint_gu=p['hint_gu'], hint_aov=p['hint_aov'], hint_goal=p['hint_goal'],
        aov0=aov[0], aov1=aov[1], aov2=aov[2], aov3=aov[3],
        goal_new=GOALS[lang]['goal_new'], goal_repeat=GOALS[lang]['goal_repeat'], goal_ticket=GOALS[lang]['goal_ticket'],
        tb_note=p['tb_note'], btn_print=p['btn_print'],
        src_t=p['src_t'], src_s=p['src_s'], sh0=p['src_head'][0], sh1=p['src_head'][1], sh2=p['src_head'][2],
        src_rows=src_rows, lim_t=p['lim_t'], lim_p=p['lim_p'],
        how_t=p['how_t'], steps=steps, faq_t=p['faq_t'], faq=faq,
        rel_t=p['rel_t'], rel=rel, kmong_t=p['kmong_t'], kmong_p=p['kmong_p'],
        legal_t=p['legal_t'], lg=lg, disc=p['disc'],
    )

    codes = list(d['ind_order'])
    strat = {
        'ui': UI[lang],
        'ind': [IND[lang][c] for c in codes],
        'gu': [GU[lang][g] for g in d['gu_order']],
        'ty': [TY[lang][t] for t in d['ty_order']],
        'food': [1 if c in FOOD_CODES else 0 for c in codes],
        'ages': AGES[lang], 'daysShort': DAYS_SHORT[lang], 'daysLong': DAYS_LONG[lang],
        'hoursShort': HOURS_SHORT[lang], 'hoursLong': HOURS_LONG[lang],
        'channels': CHANNELS[lang], 'goals': GOALS[lang], 'kw': KW[lang],
        'items': [ITEMS[lang][c] for c in codes], 'copy': COPY[lang],
        'ext': [e[1] for e in EXT[lang]],
    }
    embed = {'meta': d['meta'], 'd': d['d'], 't': d['t'], 'a': d['a']}
    datascript = '<script type="application/json" id="am-data">%s</script>' % json.dumps(embed, ensure_ascii=False, separators=(',', ':'))
    strscript = '<script type="application/json" id="am-str">%s</script>' % json.dumps(strat, ensure_ascii=False, separators=(',', ':'))

    out = head + seg + main + datascript + '\n' + strscript + '\n' + foot + '\n' + TAIL.replace('{A}', A)
    path = os.path.join(ROOT, folder + 'area-marketing.html')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(out)
    hangul = len(re.findall(r'[\uac00-\ud7a3]', out))
    return path, len(out), hangul


if __name__ == '__main__':
    for (lg, folder, hl) in LANGS:
        path, size, han = build(lg, folder, hl)
        print('%-40s %7d bytes  hangul=%d' % (path.replace(ROOT + '/', ''), size, han))
