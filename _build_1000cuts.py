#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
1000칼 썰기(vs 1000 Cuts) 페이지 빌더
- 사이트의 실제 헤더·내비·푸터·애드센스 호스트 가드를 lotto.html / en/lotto.html 에서 그대로 가져와
  새 페이지 1000-cuts.html(한국어), en/1000-cuts.html(영어)를 만듭니다.
- 게임 본체는 assets/js/1000-cuts.js · assets/css/1000-cuts.css (언어 공용, 문구는 HTML data-*).
- 실행: cd work/webzine-site && python3 _build_1000cuts.py
"""
from __future__ import annotations
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
KO_URL = "https://insightbriefnews.com/1000-cuts.html"
EN_URL = "https://insightbriefnews.com/en/1000-cuts.html"
VER = "20261206c"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace('"', "&quot;")


# ------------------------------------------------------------------ 한국어
KO = {
    "lang": "ko",
    "src": "lotto.html",
    "pre": "",
    "out": "1000-cuts.html",
    "url": KO_URL,
    "title": "1000칼 썰기 — 무료 브라우저 썰기 게임 | INSIGHT BRIEF",
    "desc": "설치 없이 바로 하는 무료 썰기 게임. 원목 도마 위 비누·점토·젤리·치즈를 탭으로 썰어 10·25·50·100·250·500·1000컷 라운드를 통과하고, 최단 시간과 초당 컷 수를 기록하세요. 모바일·PC, 회원가입 없음.",
    "og_title": "1000칼 썰기 — 무료 브라우저 썰기 게임",
    "og_desc": "도마 위 물체를 탭 한 번에 한 칼. 10→1000컷 라운드, 최단 시간·초당 컷 수 기록. 설치·회원가입 없이 무료.",
    "nav": "1000칼 썰기 (무료 게임)",
    "crumb_home": "홈",
    "crumb_here": "1000칼 썰기",
    "kicker": "FREE BROWSER GAME · NO INSTALL",
    "h1": "1000칼 썰기",
    "h1sub": "vs 1000 Cuts",
    "lede": "원목 도마 위 물체를 탭 한 번에 한 칼. 10 → 25 → 50 → 100 → 250 → 500 → 1000컷까지 끊기지 않게 이어 가면, 걸린 시간과 초당 컷 수가 기록됩니다. 설치도, 회원가입도, 결제도 없습니다.",
    "chips": ["설치 없음", "모바일·PC", "회원가입 없음", "무료", "기록은 내 브라우저에만"],
    "ad_label": "광고 · ADVERTISEMENT",
    "ad_gap": "광고 영역",
    "hud": ["시간", "컷", "초당 컷", "콤보", "최고 기록"],
    "round_tag": "ROUND 1 · 10컷",
    "hint": "화면을 탭해서 썰기 · 스페이스바도 됩니다",
    "sound": "소리 끄기",
    "obj_label": "오브젝트",
    "objs": [("soap", "비누"), ("clay", "점토"), ("jelly", "젤리"), ("cheese", "치즈")],
    "btn_restart": "다시 시작",
    "btn_share": "기록 공유",
    "btn_clear": "기록 지우기",
    "how_h2": "노는 법",
    "steps": [
        "화면을 탭합니다. 칼이 내려오는 자리는 누른 곳입니다 — 왼쪽을 누르면 왼쪽이 썰립니다.",
        "1탭 = 1컷입니다. 0.9초 안에 이어서 누르면 콤보가 올라가고, 초당 컷 수가 빠르게 오릅니다.",
        "10 · 25 · 50 · 100 · 250 · 500 · 1000컷에서 라운드가 넘어갑니다. 1000컷을 채우면 시간이 멈추고 최고 기록과 비교합니다.",
    ],
    "about_h3": "이 게임에 대해",
    "about_p": "1000칼 썰기는 짧은 ‘만족감 썰기’ 영상에서 출발한 무료 브라우저 게임입니다. 서버도 계정도 없이 브라우저 안에서만 돌아가고, 광고는 페이지에 표시된 광고 영역에만 붙습니다. 게임을 하려고 광고를 누르거나 닫아야 하는 장치는 없습니다.",
    "store_h3": "기록이 저장되는 곳",
    "store_p": "최고 기록(1000컷 최단 시간·초당 컷 수·최고 콤보)과 음소거 설정은 이 브라우저의 저장 공간(localStorage)에만 남습니다. 서버로 보내지 않고 다른 사람에게 보이지 않으며, 브라우저 기록을 지우면 함께 사라집니다.",
    "faq_h2": "자주 묻는 질문",
    "faq": [
        ("휴대폰에서 화면이 확대되거나 튕기지 않나요?",
         "게임 화면은 touch-action과 overscroll을 잡아 두어 연속으로 빠르게 탭해도 더블탭 확대나 스크롤 튕김이 생기지 않습니다. 두 손가락 확대는 브라우저 기본 동작이라 페이지 전체에 적용될 수 있습니다."),
        ("설치나 회원가입이 필요한가요?",
         "없습니다. 페이지를 열면 바로 시작합니다. 광고 차단 프로그램을 쓰면 광고만 보이지 않고 게임은 그대로 동작합니다."),
        ("소리는 어떻게 끄나요?",
         "게임 화면 오른쪽 위 스피커 버튼을 누르면 됩니다. 설정은 다음 방문에도 유지됩니다."),
        ("기록은 어디에 남나요?",
         "이 브라우저에만 남습니다. 기기를 바꾸거나 기록을 지우면 초기화됩니다. ‘기록 공유’를 누르면 결과 문구가 클립보드에 복사되어 메신저에 붙여넣을 수 있습니다."),
    ],
    "res_kicker": "1000 / 1000",
    "res_title": "1000컷 완성",
    "res_sub": "도마 위 물체를 전부 썰었습니다. 기록은 이 브라우저에 저장됩니다.",
    "res_badge": "신기록입니다 — 지금까지 가장 빠른 1000컷입니다.",
    "res_labels": ["걸린 시간", "평균 컷/초", "최고 콤보", "오브젝트"],
    "res_share": "기록 복사",
    "res_again": "다시 썰기",
    "res_close": "닫기",
    "noscript": "이 게임은 자바스크립트가 필요합니다. 브라우저에서 자바스크립트를 켜고 다시 열어 주세요.",
    "data": {
        "msg-copied": "공유 문구를 복사했습니다. 붙여넣기만 하면 됩니다.",
        "msg-copy-fail": "복사가 막혔습니다. 주소창의 링크를 복사해 주세요.",
        "msg-record": "신기록입니다 — 지금까지 가장 빠른 1000컷입니다.",
        "msg-object": "오브젝트를 바꾸고 새로 시작합니다.",
        "msg-restart": "새 판을 시작합니다.",
        "msg-record-cleared": "최고 기록을 지웠습니다.",
        "msg-no-record": "—",
        "msg-sound-on": "소리 켜기",
        "msg-sound-off": "소리 끄기",
        "tpl-round": "ROUND {n} 클리어 · {cuts}컷",
        "tpl-round-sub": "초당 {cps}컷 · 최고 콤보 ×{combo}",
        "tpl-final-banner": "1000컷 완성!",
        "tpl-round-tag": "ROUND {n} · {cuts}컷",
        "tpl-final": "1000컷 완성",
        "tpl-combo": "COMBO ×{n}",
        "tpl-share": "1000칼 썰기를 1000컷까지 다 썰었습니다 — {time}, 초당 {cps}컷, 최고 콤보 ×{combo}.\n너도 해보기: {url}",
        "tpl-share-live": "1000칼 썰기 진행 중 — {cuts}컷, {time}, 초당 {cps}컷.\n같이 해보기: {url}",
    },
}

# ------------------------------------------------------------------ English
EN = {
    "lang": "en",
    "src": "en/lotto.html",
    "pre": "../",
    "out": "en/1000-cuts.html",
    "url": EN_URL,
    "title": "1000 Cuts — Free Browser Slicing Game | INSIGHT BRIEF",
    "desc": "A free slicing game that runs right in your browser. Tap to chop soap, clay, jelly or cheese on a wooden board, clear the 10 / 25 / 50 / 100 / 250 / 500 / 1000 cut rounds, and record your fastest time and cuts per second. Mobile and desktop, no sign-up.",
    "og_title": "1000 Cuts — Free Browser Slicing Game",
    "og_desc": "One tap, one cut. Seven rounds up to 1,000 cuts, with your fastest time and cuts per second. Free, no install, no sign-up.",
    "nav": "1000 Cuts (free game)",
    "crumb_home": "Home",
    "crumb_here": "1000 Cuts",
    "kicker": "FREE BROWSER GAME · NO INSTALL",
    "h1": "1000 Cuts",
    "h1sub": "free browser game",
    "lede": "One tap, one cut. Work through 10 → 25 → 50 → 100 → 250 → 500 → 1,000 cuts without losing your rhythm, and the clock keeps your time and cuts per second. No install, no account, no payment.",
    "chips": ["No install", "Mobile & desktop", "No sign-up", "Free", "Records stay in your browser"],
    "ad_label": "ADVERTISEMENT",
    "ad_gap": "AD",
    "hud": ["TIME", "CUTS", "CUTS/SEC", "COMBO", "BEST"],
    "round_tag": "ROUND 1 · 10 cuts",
    "hint": "Tap to cut · space bar works too",
    "sound": "Turn sound off",
    "obj_label": "Object",
    "objs": [("soap", "Soap"), ("clay", "Clay"), ("jelly", "Jelly"), ("cheese", "Cheese")],
    "btn_restart": "Start over",
    "btn_share": "Share result",
    "btn_clear": "Clear best",
    "how_h2": "How to play",
    "steps": [
        "Tap the board. The knife lands where you pressed — press left and the left side gets cut.",
        "One tap is one cut. Keep tapping within 0.9 seconds to build a combo; the window between taps is your cuts per second.",
        "Rounds advance at 10 / 25 / 50 / 100 / 250 / 500 / 1,000 cuts. At 1,000 the clock stops and your time is compared with your best.",
    ],
    "about_h3": "About this game",
    "about_p": "1,000 Cuts is a free browser game built from the short satisfying-slicing videos that keep showing up in feeds. It runs entirely in your browser with no server and no account, and advertising appears only in the labelled ad areas on the page. Nothing in the game asks you to click an ad to keep playing.",
    "store_h3": "Where records are stored",
    "store_p": "Your best result (fastest 1,000 cuts, cuts per second, best combo) and the mute setting are kept in this browser's localStorage only. Nothing is sent to a server, nobody else sees it, and clearing your browser data removes it.",
    "faq_h2": "Frequently asked",
    "faq": [
        ("Will my phone zoom in or scroll away when I tap fast?",
         "The play area sets touch-action and overscroll handling so double-tap zoom and scroll bounce do not fire during rapid taps. Two-finger zoom is a browser gesture and can still scale the whole page."),
        ("Do I need to install anything or sign up?",
         "No. The game starts as soon as the page loads. If you use an ad blocker, only the ads disappear; the game keeps working."),
        ("How do I turn the sound off?",
         "Press the speaker button at the top right of the play area. The setting is remembered on your next visit."),
        ("Where is my record kept?",
         "In this browser only. Changing devices or clearing site data resets it. Press “Share result” to copy the result text and paste it into a message."),
    ],
    "res_kicker": "1000 / 1000",
    "res_title": "All 1,000 cuts",
    "res_sub": "You sliced the whole block. This result is saved in your browser.",
    "res_badge": "New record — your fastest 1,000 cuts so far.",
    "res_labels": ["Time", "Cuts/sec", "Best combo", "Object"],
    "res_share": "Copy result",
    "res_again": "Slice again",
    "res_close": "Close",
    "noscript": "This game needs JavaScript. Enable it in your browser and reload the page.",
    "data": {
        "msg-copied": "Copied. Paste it anywhere.",
        "msg-copy-fail": "Copy was blocked — copy the link from the address bar instead.",
        "msg-record": "New record — your fastest 1,000 cuts so far.",
        "msg-object": "Object switched. Starting a fresh board.",
        "msg-restart": "Starting a fresh board.",
        "msg-record-cleared": "Best record cleared.",
        "msg-no-record": "—",
        "msg-sound-on": "Turn sound on",
        "msg-sound-off": "Turn sound off",
        "tpl-round": "ROUND {n} CLEAR · {cuts} cuts",
        "tpl-round-sub": "{cps} cuts/sec · best combo ×{combo}",
        "tpl-final-banner": "1,000 CUTS COMPLETE",
        "tpl-round-tag": "ROUND {n} · {cuts} cuts",
        "tpl-final": "1,000 CUTS DONE",
        "tpl-combo": "COMBO ×{n}",
        "tpl-share": "I sliced all 1,000 cuts in {time} — {cps} cuts/sec, best combo ×{combo}.\nTry it: {url}",
        "tpl-share-live": "Mid-run on 1000 Cuts — {cuts} cuts in {time}, {cps} cuts/sec.\nTry it: {url}",
    },
}


def main_html(c: dict) -> str:
    items = "".join(f"<li>{esc(x)}</li>" for x in c["chips"])
    hud = "".join(
        f'<div class="gc-cell{" is-cut" if i == 1 else (" is-combo" if i == 3 else "")}"><b>{c["hud"][i]}</b>'
        f'<span id="{["gcTime","gcCuts","gcCps","gcCombo","gcBest"][i]}">'
        f'{["0:00.0","0","0.0","×0","—"][i]}</span></div>'
        for i in range(5)
    )
    segs = "".join(
        f'<div class="gc-seg{" is-now" if i == 0 else ""}"><i></i><span>{lab}</span></div>'
        for i, lab in enumerate(["10", "25", "50", "100", "250", "500", "1,000"])
    )
    objs = "".join(
        f'<button class="gc-obj" type="button" data-obj="{k}" aria-pressed="{"true" if i == 0 else "false"}">'
        f'<i data-o="{k}"></i>{esc(name)}</button>'
        for i, (k, name) in enumerate(c["objs"])
    )
    steps = "".join(f"<li><b>{i + 1}</b><p>{esc(s)}</p></li>" for i, s in enumerate(c["steps"]))
    faq = "".join(f"<dt>{esc(q)}</dt><dd>{esc(a)}</dd>" for q, a in c["faq"])
    data_attrs = "\n    ".join(
        f'data-{k}="{esc(v)}"' for k, v in c["data"].items()
    )
    obj_names = " ".join(
        f'data-obj-{k}="{esc(name)}"' for k, name in c["objs"]
    )

    return f"""<main id="main" class="gc-main">
<div class="gc-wrap">

  <nav class="gc-crumb" aria-label="Breadcrumb">
    <a href="./">{esc(c['crumb_home'])}</a><i>›</i><span>{esc(c['crumb_here'])}</span>
  </nav>

  <header class="gc-hero">
    <p class="gc-kicker">{esc(c['kicker'])}</p>
    <h1>{esc(c['h1'])}<em>{esc(c['h1sub'])}</em></h1>
    <p class="gc-lede">{esc(c['lede'])}</p>
    <ul class="gc-chips">{items}</ul>
  </header>

  <aside class="gc-ad" aria-label="{esc(c['ad_label'])}"><span class="gc-ad-label">{esc(c['ad_label'])}</span><div class="gc-ad-box">{esc(c['ad_gap'])}</div></aside>

  <section class="gc-board" id="gcApp" aria-label="{esc(c['h1'])}"
    data-share-url="{c['url']}"
    {obj_names}
    {data_attrs}>
    <div class="gc-hud">{hud}</div>
    <div class="gc-stage" id="gcStage" role="application" aria-label="{esc(c['hint'])}">
      <canvas id="gcCanvas" role="img" aria-label="{esc(c['h1'])}"></canvas>
      <div class="gc-round-tag" id="gcRoundTag">{esc(c['round_tag'])}</div>
      <div class="gc-hint" id="gcHint">{esc(c['hint'])}</div>
      <button class="gc-sound" id="gcSound" type="button" aria-pressed="false" aria-label="{esc(c['sound'])}">🔊</button>
      <div class="gc-banner" id="gcBanner" aria-live="polite"><b id="gcBannerMain"></b><i id="gcBannerSub"></i></div>
    </div>
    <div class="gc-progress" aria-hidden="true">{segs}</div>
    <div class="gc-controls">
      <div class="gc-field">
        <span>{esc(c['obj_label'])}</span>
        <div class="gc-objs" role="group" aria-label="{esc(c['obj_label'])}">{objs}</div>
      </div>
      <div class="gc-actions">
        <button class="gc-btn" id="gcRestart" type="button">{esc(c['btn_restart'])}</button>
        <button class="gc-btn gc-btn--accent" id="gcShare" type="button">{esc(c['btn_share'])}</button>
        <button class="gc-btn" id="gcClear" type="button">{esc(c['btn_clear'])}</button>
      </div>
    </div>
  </section>

  <aside class="gc-ad" aria-label="{esc(c['ad_label'])}"><span class="gc-ad-label">{esc(c['ad_label'])}</span><div class="gc-ad-box">{esc(c['ad_gap'])}</div></aside>

  <section class="gc-read">
    <div>
      <h2>{esc(c['how_h2'])}</h2>
      <ol class="gc-steps">{steps}</ol>
      <h3>{esc(c['about_h3'])}</h3>
      <p>{esc(c['about_p'])}</p>
      <h3>{esc(c['store_h3'])}</h3>
      <p>{esc(c['store_p'])}</p>
    </div>
    <div>
      <h2>{esc(c['faq_h2'])}</h2>
      <dl class="gc-faq">{faq}</dl>
    </div>
  </section>

  <noscript><p class="gc-lede">{esc(c['noscript'])}</p></noscript>
</div>
</main>

<div class="gc-result" id="gcResult" role="dialog" aria-modal="true" aria-labelledby="gcResTitle" aria-hidden="true">
  <div class="gc-result-card">
    <p class="kicker">{esc(c['res_kicker'])}</p>
    <h2 id="gcResTitle">{esc(c['res_title'])}</h2>
    <p class="sub">{esc(c['res_sub'])}</p>
    <p class="gc-badge" id="gcResBadge">{esc(c['res_badge'])}</p>
    <div class="gc-result-grid">
      <div><b>{esc(c['res_labels'][0])}</b><span id="gcResTime">0:00.0</span></div>
      <div><b>{esc(c['res_labels'][1])}</b><span id="gcResCps">0.0</span></div>
      <div><b>{esc(c['res_labels'][2])}</b><span id="gcResCombo">×0</span></div>
      <div><b>{esc(c['res_labels'][3])}</b><span id="gcResObj">—</span></div>
    </div>
    <div class="gc-result-actions">
      <button class="gc-btn gc-btn--accent" id="gcResShare" type="button">{esc(c['res_share'])}</button>
      <button class="gc-btn" id="gcResAgain" type="button">{esc(c['res_again'])}</button>
    </div>
    <button class="gc-btn" id="gcResClose" type="button" style="width:100%;margin-top:8px">{esc(c['res_close'])}</button>
  </div>
</div>
<div class="gc-toast" id="gcToast" role="status" aria-live="polite"></div>
"""


def ld_json(c: dict) -> str:
    obj = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "1000 Cuts" if c["lang"] == "en" else "1000칼 썰기",
        "url": c["url"],
        "applicationCategory": "GameApplication",
        "operatingSystem": "Any",
        "browserRequirements": "Requires JavaScript and HTML5 Canvas",
        "inLanguage": c["lang"],
        "description": c["desc"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"},
        "isAccessibleForFree": True,
        "publisher": {"@type": "Organization", "name": "INSIGHT BRIEF", "url": "https://insightbriefnews.com"},
    }
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=2) + "\n</script>"


def build(c: dict) -> str:
    src = (ROOT / c["src"]).read_text(encoding="utf-8")
    pre = c["pre"]

    head = src.split("</head>", 1)[0] + "</head>"
    body_start = src.index("<body")
    main_start = src.index("<main")
    shell = src[body_start:main_start]                    # <body> + skip + header + nav
    footer = src[src.index('<footer class="site-footer"'):]
    footer = footer[:footer.index("</footer>") + len("</footer>")]

    # ----- <head>
    head = re.sub(r"<title>.*?</title>", "<title>" + esc(c["title"]) + "</title>", head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*">',
                  '<meta name="description" content="' + esc(c["desc"]) + '">', head, count=1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">',
                  '<link rel="canonical" href="' + c["url"] + '">', head, count=1)
    head = re.sub(r'<meta property="og:title" content="[^"]*">',
                  '<meta property="og:title" content="' + esc(c["og_title"]) + '">', head, count=1)
    head = re.sub(r'<meta property="og:description" content="[^"]*">',
                  '<meta property="og:description" content="' + esc(c["og_desc"]) + '">', head, count=1)
    head = re.sub(r'<meta property="og:url" content="[^"]*">',
                  '<meta property="og:url" content="' + c["url"] + '">', head, count=1)
    head = re.sub(r'<meta name="twitter:title" content="[^"]*">',
                  '<meta name="twitter:title" content="' + esc(c["og_title"]) + '">', head, count=1)
    head = re.sub(r'<meta name="twitter:description" content="[^"]*">',
                  '<meta name="twitter:description" content="' + esc(c["og_desc"]) + '">', head, count=1)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: ld_json(c), head, count=1, flags=re.S)

    # 로또 전용 css 제거 + 게임 css 추가
    head = re.sub(r'\n?<link rel="stylesheet" href="[^"]*lotto\.css[^"]*">', "", head)
    css_tag = '<link rel="stylesheet" href="' + pre + 'assets/css/1000-cuts.css?v=' + VER + '">'
    head = re.sub(r'(<link rel="stylesheet" href="[^"]*assets/css/style\.css[^"]*">)',
                  lambda m: m.group(1) + "\n" + css_tag, head, count=1)

    # hreflang (ko/en만)
    i18n_head = f"""<!-- IB:I18N-HEAD -->
<link rel="alternate" hreflang="ko" href="{KO_URL}">
<link rel="alternate" hreflang="en" href="{EN_URL}">
<link rel="alternate" hreflang="x-default" href="{KO_URL}">
<link rel="stylesheet" href="{pre}assets/css/i18n.css?v=20261124a">
<script src="{pre}assets/js/i18n.js?v=20261124a" defer></script>
<!-- /IB:I18N-HEAD -->"""
    head = re.sub(r"<!-- IB:I18N-HEAD -->.*?<!-- /IB:I18N-HEAD -->", lambda m: i18n_head, head, count=1, flags=re.S)

    # 게임 스크립트
    head = head.replace("</head>", '<script src="' + pre + 'assets/js/1000-cuts.js?v=' + VER + '" defer></script>\n</head>')

    # ----- 헤더 / 내비
    if c["lang"] == "en":
        kr_comment = "<!-- 애드센스: 운영 도메인(insightbriefnews.com)에서만 로드 — 로컬·미리보기에서는 요청하지 않습니다 -->"
        en_comment = "<!-- AdSense: loads only on the production domain (insightbriefnews.com), never on local or preview builds -->"
        head = head.replace(kr_comment, en_comment)
        shell = shell.replace(kr_comment, en_comment)
    ko_link = "1000-cuts.html" if c["lang"] == "ko" else "../1000-cuts.html"
    en_link = "en/1000-cuts.html" if c["lang"] == "ko" else "1000-cuts.html"
    ko_on = ' class="is-on" aria-current="true"' if c["lang"] == "ko" else ""
    en_on = ' class="is-on" aria-current="true"' if c["lang"] == "en" else ""
    switch = ('<!-- IB:I18N-SWITCH --><div class="lang-switch" role="group" aria-label="Language">'
              f'<a href="{ko_link}" hreflang="ko" lang="ko"{ko_on}>KO</a>'
              f'<a href="{en_link}" hreflang="en" lang="en"{en_on}>EN</a>'
              '</div><!-- /IB:I18N-SWITCH -->')
    shell = re.sub(r"<!-- IB:I18N-SWITCH -->.*?<!-- /IB:I18N-SWITCH -->", lambda m: switch, shell, count=1, flags=re.S)

    def nav_fix(m):
        a = m.group(1).replace(' class="is-active" aria-current="page"', "")
        game = ('\n          <a href="1000-cuts.html" data-nav-key="cuts" class="is-active" aria-current="page">'
                + esc(c["nav"]) + "</a>")
        return a + game

    shell, n = re.subn(r'(<a href="lotto\.html" data-nav-key="lotto"[^>]*>.*?</a>)', nav_fix, shell, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("nav lotto anchor not found — site markup changed")

    # ----- 푸터에 게임 링크
    foot_link = ('<li><a href="1000-cuts.html">' +
                 ("Free game · 1000 Cuts" if c["lang"] == "en" else "무료 게임 · 1000칼 썰기") +
                 "</a></li>")
    footer = re.sub(r'(<li><a href="feed\.xml">)', lambda m: foot_link + "\n          " + m.group(1), footer, count=1)

    page = (head + "\n" + shell.rstrip() + "\n\n" + main_html(c) + "\n" + footer + "\n</body>\n</html>\n")
    return page, head, shell


def main() -> int:
    for c in (KO, EN):
        page, head, shell = build(c)
        out = ROOT / c["out"]
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        print(f"wrote {c['out']}  ({len(page):,} chars)")

        if c["lang"] == "en":
            bad = re.findall(r"[\uac00-\ud7a3]+", page)
            if bad:
                print("  !! Hangul found in EN page:", bad[:10], file=sys.stderr)
                return 2
        # 필수 요소 점검
        for needle in ("gcCanvas", "gcApp", "1000-cuts.js", "1000-cuts.css", "insightbriefnews.com"):
            if needle not in page:
                print(f"  !! missing {needle}", file=sys.stderr)
                return 3
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
