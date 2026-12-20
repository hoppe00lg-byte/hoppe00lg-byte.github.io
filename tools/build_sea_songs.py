#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""세아(SEA) 53곡 개별 페이지 + 디스코그래피 허브 (4개국어 140쪽) 생성.

  python3 tools/build_sea_songs.py            # 전부 생성
  python3 tools/build_sea_songs.py --lang ja  # 한 언어만

데이터: data/sea/songs.json  (제목·장르·영상 ID·스토리·훅·가사, 4개국어)
출력:   /sea/song-01.html … song-33.html  ·  /sea/index.html
        /en/sea/…  /zh/sea/…  /ja/sea/…   (같은 이름)

원칙
  · 모든 문장은 이 파일의 언어 사전에서 나온다 — 외국어판에 한글이 남지 않는다.
  · 영상은 실제 유튜브 MV/쇼츠 ID 만 쓴다(자동재생 없음, 누르면 임베드).
  · 발매일처럼 확인되지 않은 값은 넣지 않는다.
"""
import json, os, sys, html, argparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
BASE = "https://insightbriefnews.com"
DATA = os.path.join(ROOT, "data", "sea", "songs.json")
VER = "20261215c"

# 곡별 페이지는 본문이 짧다(250~300자). 2026-12-14 애드센스가 '가치가 별로 없는 콘텐츠'로
# 사이트를 반려했을 때 사이트맵 1,135개 중 177개가 이 곡 페이지였다. 색인에서 빼고
# (noindex, follow) 사이트맵에서도 제외한다 — 링크는 남겨 독자가 이어 읽을 수 있게 한다.
ROBOTS_SONG = '<meta name="robots" content="noindex, follow">\n'

LOC = {
    "ko": dict(dir="", htmllang="ko", og="ko_KR", hl="ko"),
    "en": dict(dir="en", htmllang="en", og="en_US", hl="en"),
    "zh": dict(dir="zh", htmllang="zh-Hans", og="zh_CN", hl="zh-Hans"),
    "ja": dict(dir="ja", htmllang="ja", og="ja_JP", hl="ja"),
}
LANGS = ["ko", "en", "zh", "ja"]

T = {
 "ko": dict(
  brand_tag="ARTIST", nav_disco="디스코그래피", nav_artist="아티스트",
  crumb_disco="디스코그래피", crumb_here="{title}",
  title="{title} — SEA (세아) | {genre} · 가사와 스토리 | 트랙 {n}",
  desc="{story} 세아(SEA) 53곡 중 {n}번째, {genre} 트랙 「{title}」의 가사와 스토리, 공식 뮤직비디오.",
  kick="TRACK {n} / {total} · {genre}",
  h_lyrics="가사", h_lyrics_sub="실제 음원 자막에서 옮긴 가사입니다.",
  h_info="곡 정보", h_artist="아티스트", h_story="이 곡의 장면",
  l_genre="장르", l_artist="아티스트", l_album="앨범", l_video="영상",
  v_mv="뮤직비디오", v_shorts="쇼츠", v_play="영상 재생",
  album="SEA — 53곡 디스코그래피",
  prev="이전 곡", next="다음 곡", all="53곡 전체 보기",
  cta_k="잠시 눈을 쉬어가세요", cta_t="세아의 53곡, 한 곡씩 들어보세요",
  cta_b="세아의 53곡 전부와 기분별 추천곡, 쇼츠용 BGM을 공식 아티스트 페이지에서 한 번에 볼 수 있습니다.",
  cta_btn="세아 아티스트 페이지 →",
  hub_title="SEA (세아) 53곡 디스코그래피 — 곡별 가사와 스토리",
  hub_desc="세아(SEA)의 53곡을 한 곡씩 정리한 디스코그래피. 곡마다 장르, 스토리, 가사, 공식 뮤직비디오를 볼 수 있습니다.",
  hub_k="DISCOGRAPHY · 53 TRACKS", hub_h="53곡 한 곡씩",
  hub_lead="최신곡부터. 곡을 누르면 그 곡의 스토리와 가사, 공식 뮤직비디오가 있는 페이지로 갑니다.",
  hub_all="아티스트 페이지로",
  foot_note="© 2026 INSIGHT BRIEF · SEA(세아) 공식 아티스트 페이지",
  foot_about="매체 소개", foot_contact="문의", foot_privacy="개인정보처리방침", foot_terms="이용약관", foot_home="홈",
  skip="본문 바로가기", lang_label="언어", breadcrumb="위치",
  empty_lyrics="가사는 곧 올립니다.",
 ),
 "en": dict(
  brand_tag="ARTIST", nav_disco="Discography", nav_artist="Artist",
  crumb_disco="Discography", crumb_here="{title}",
  title="{title} — SEA | {genre} · lyrics and story | Track {n}",
  desc="{story} Track {n} of 42 from SEA, {genre} “{title}”: the story, the lyrics and the official video.",
  kick="TRACK {n} / {total} · {genre}",
  h_lyrics="Lyrics", h_lyrics_sub="Transcribed from the released vocal track.",
  h_info="Track info", h_artist="Artist", h_story="The scene behind the song",
  l_genre="Genre", l_artist="Artist", l_album="Album", l_video="Video",
  v_mv="Music video", v_shorts="Shorts", v_play="Play video",
  album="SEA — 53-track discography",
  prev="Previous track", next="Next track", all="All 53 songs",
  cta_k="Rest your eyes for a minute", cta_t="Hear all 53 songs, one at a time",
  cta_b="All 53 songs, mood-based picks and free BGM for Shorts are on the official artist page.",
  cta_btn="Go to the artist page →",
  hub_title="SEA — 53-track discography, song by song",
  hub_desc="Every SEA song in one place: genre, the story behind it, the lyrics and the official music video, one page per track.",
  hub_k="DISCOGRAPHY · 53 TRACKS", hub_h="All 53 songs",
  hub_lead="Newest first. Open a track for its story, lyrics and official video.",
  hub_all="Artist page",
  foot_note="© 2026 INSIGHT BRIEF · official SEA artist page",
  foot_about="About", foot_contact="Contact", foot_privacy="Privacy", foot_terms="Terms", foot_home="Home",
  skip="Skip to content", lang_label="Language", breadcrumb="Breadcrumb",
  empty_lyrics="Lyrics coming soon.",
  ko_note="The full lyrics are in Korean on the Korean page.",
  ko_link="Korean lyrics",
 ),
 "zh": dict(
  brand_tag="ARTIST", nav_disco="全部歌曲", nav_artist="艺人",
  crumb_disco="全部歌曲", crumb_here="{title}",
  title="{title} — SEA | {genre} · 歌词与故事 | 第 {n} 首",
  desc="{story} 这是 SEA 53 首中的第 {n} 首，{genre}《{title}》的故事、歌词与官方视频。",
  kick="第 {n} 首 / 共 {total} 首 · {genre}",
  h_lyrics="歌词", h_lyrics_sub="根据已发布的人声音轨整理。",
  h_info="歌曲信息", h_artist="艺人", h_story="这首歌的场景",
  l_genre="曲风", l_artist="艺人", l_album="专辑", l_video="视频",
  v_mv="MV", v_shorts="短视频", v_play="播放视频",
  album="SEA — 53 首作品",
  prev="上一首", next="下一首", all="全部 53 首",
  cta_k="让眼睛休息一下", cta_t="53 首，一首一首地听",
  cta_b="53 首全部、按心情推荐和短视频配乐，都在官方艺人页。",
  cta_btn="前往艺人页 →",
  hub_title="SEA 53 首作品一览 — 每首的故事与歌词",
  hub_desc="SEA 的 53 首歌逐首整理：曲风、背后的故事、歌词和官方 MV，一首一页。",
  hub_k="DISCOGRAPHY · 53 TRACKS", hub_h="全部 53 首",
  hub_lead="从最新一首开始。点开就是那首歌的故事、歌词和官方视频。",
  hub_all="艺人页",
  foot_note="© 2026 INSIGHT BRIEF · SEA 官方艺人页",
  foot_about="关于", foot_contact="联系", foot_privacy="隐私", foot_terms="使用条款", foot_home="首页",
  skip="跳到正文", lang_label="语言", breadcrumb="位置",
  empty_lyrics="歌词即将上传。",
  ko_note="完整歌词为韩语，在韩语页面。",
  ko_link="韩语歌词",
 ),
 "ja": dict(
  brand_tag="ARTIST", nav_disco="ディスコグラフィー", nav_artist="アーティスト",
  crumb_disco="ディスコグラフィー", crumb_here="{title}",
  title="{title} — SEA | {genre}・歌詞とストーリー | トラック {n}",
  desc="{story} SEA の53曲中{n}曲目、{genre}「{title}」のストーリーと歌詞、公式ミュージックビデオ。",
  kick="TRACK {n} / {total} · {genre}",
  h_lyrics="歌詞", h_lyrics_sub="リリースされたボーカルから書き起こした歌詞です。",
  h_info="曲の情報", h_artist="アーティスト", h_story="この曲の場面",
  l_genre="ジャンル", l_artist="アーティスト", l_album="アルバム", l_video="映像",
  v_mv="ミュージックビデオ", v_shorts="ショート", v_play="映像を再生",
  album="SEA — 53曲ディスコグラフィー",
  prev="前の曲", next="次の曲", all="53曲すべて",
  cta_k="少し目を休めてください", cta_t="53曲を、一曲ずつ",
  cta_b="53曲すべてと気分別のおすすめ、ショート用BGMは公式アーティストページで。",
  cta_btn="アーティストページへ →",
  hub_title="SEA 53曲ディスコグラフィー — 曲ごとの歌詞とストーリー",
  hub_desc="SEA の53曲を一曲ずつまとめたディスコグラフィー。ジャンル、ストーリー、歌詞、公式ミュージックビデオを曲ごとに。",
  hub_k="DISCOGRAPHY · 53 TRACKS", hub_h="53曲を一曲ずつ",
  hub_lead="最新曲から。曲を開くと、その曲のストーリーと歌詞、公式映像のページへ。",
  hub_all="アーティストページ",
  foot_note="© 2026 INSIGHT BRIEF · SEA 公式アーティストページ",
  foot_about="媒体紹介", foot_contact="お問い合わせ", foot_privacy="個人情報", foot_terms="利用規約", foot_home="ホーム",
  skip="本文へ", lang_label="言語", breadcrumb="現在位置",
  empty_lyrics="歌詞は近日公開です。",
  ko_note="歌詞の全文は韓国語で、韓国語ページにあります。",
  ko_link="韓国語の歌詞",
 ),
}

SW = {"ko": ("/", "KO"), "en": ("/en/", "EN"), "zh": ("/zh/", "CN"), "ja": ("/ja/", "JP")}


def esc(s):
    return html.escape(s, quote=True)


def song_url(lang, n):
    d = LOC[lang]["dir"]
    return f"{BASE}/{d + '/' if d else ''}sea/song-{n:02d}.html"


def hub_url(lang):
    d = LOC[lang]["dir"]
    return f"{BASE}/{d + '/' if d else ''}sea/"


def artist_url(lang):
    d = LOC[lang]["dir"]
    return f"{BASE}/{d + '/' if d else ''}sea.html"


def prefix(lang):
    """자산 경로 접두사 — /sea/ (ko) 는 ../, /xx/sea/ 는 ../../"""
    return "../" if not LOC[lang]["dir"] else "../../"


def head_common(lang, title, desc, canonical, og_image, jsonld, n=None, kind="song"):
    t, L = T[lang], LOC[lang]
    p = prefix(lang)
    alts = "".join(
        f'<link rel="alternate" hreflang="{LOC[l]["hl"]}" href="{song_url(l, n) if kind == "song" else hub_url(l)}">\n'
        for l in LANGS)
    xdef = song_url("ko", n) if kind == "song" else hub_url("ko")
    serif = {"ko": "Noto+Serif+KR", "en": "Noto+Serif", "ja": "Noto+Serif+JP", "zh": "Noto+Serif+SC"}[lang]
    fonts = "&".join([f"family={serif}:wght@400;500;600;700;900", "family=Oswald:wght@300;400;500;600"])
    sw = "".join(
        f'<a href="{SW[l][0]}{"sea/song-%02d.html" % n if kind == "song" else "sea/"}" hreflang="{LOC[l]["hl"]}" lang="{LOC[l]["hl"]}"'
        f'{" class=\"is-on\" aria-current=\"true\"" if l == lang else ""}>{SW[l][1]}</a>'
        for l in LANGS)
    return f"""<!DOCTYPE html>
<html lang="{L['htmllang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-adsense-account" content="ca-pub-7853253075143438">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{ROBOTS_SONG if kind == "song" else ""}<meta name="theme-color" content="#080a0e">
<link rel="canonical" href="{canonical}">
{alts}<link rel="alternate" hreflang="x-default" href="{xdef}">
<meta property="og:type" content="music.song">
<meta property="og:site_name" content="SEA">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{L['og']}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="720">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_image}">
<link rel="icon" href="{p}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://i.ytimg.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="{p}assets/css/style.css?v=20261213a">
<link rel="stylesheet" href="{p}assets/css/sea-song.css?v={VER}">
<script type="application/ld+json">
{jsonld}
</script>
<!-- Google Analytics 4 -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-GXYJ52M3GC"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-GXYJ52M3GC");</script>
</head>
<body class="sea ss">
<a class="skip" href="#main">{t['skip']}</a>
<header class="ss-head">
  <div class="ss-head__in">
    <a class="ss-brand" href="{p}sea.html" aria-label="SEA">SEA<span>{t['brand_tag']}</span></a>
    <nav class="ss-nav" aria-label="SEA">
      <a href="index.html">{t['nav_disco']}</a>
      <a href="{p}sea.html">{t['nav_artist']}</a>
    </nav>
    <div class="ss-lang" role="group" aria-label="{t['lang_label']}">{sw}</div>
  </div>
</header>
"""


def footer(lang):
    t, p = T[lang], prefix(lang)
    return f"""<footer class="ss-foot">
  <div class="ss-foot__in">
    <p>{t['foot_note']}</p>
    <nav aria-label="footer">
      <a href="{p}about.html">{t['foot_about']}</a>
      <a href="{p}contact.html">{t['foot_contact']}</a>
      <a href="{p}privacy.html">{t['foot_privacy']}</a>
      <a href="{p}terms.html">{t['foot_terms']}</a>
      <a href="{p}">{t['foot_home']}</a>
    </nav>
  </div>
</footer>
<script src="{p}assets/js/sea-song.js?v={VER}" defer></script>
<!-- IB:SEA-PLAYER -->
<link rel="stylesheet" href="{p}assets/css/sea-player.css?v={VER}">
<script src="{p}assets/js/sea-player.js?v={VER}" defer></script>
<!-- /IB:SEA-PLAYER -->
</body>
</html>
"""


def jsonld_song(lang, s, total):
    L = LOC[lang]
    name_artist = "SEA (세아)" if lang == "ko" else "SEA"
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "MusicRecording",
                "@id": song_url(lang, s["n"]) + "#recording",
                "name": s["title"][lang],
                "url": song_url(lang, s["n"]),
                "inLanguage": L["htmllang"],
                "genre": s["genre"][lang],
                "byArtist": {"@type": "MusicGroup", "@id": artist_url(lang) + "#artist", "name": name_artist},
                "sameAs": [f"https://www.youtube.com/watch?v={s['mv']}"],
                "isPartOf": {"@type": "MusicAlbum", "name": T[lang]["album"], "numTracks": total},
            },
            {
                "@type": "MusicGroup",
                "@id": artist_url(lang) + "#artist",
                "name": name_artist,
                "url": artist_url(lang),
                "genre": ["City Pop", "K-R&B", "Indie Pop", "Korean Ballad"],
                "foundingDate": "2026-11-21",
                "sameAs": [
                    "https://www.youtube.com/@SEA-citypop",
                    "https://www.instagram.com/sea.singer.official",
                    "https://www.threads.com/@sea.singer.official",
                    "https://x.com/sea_offthesign",
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "SEA", "item": artist_url(lang)},
                    {"@type": "ListItem", "position": 2, "name": T[lang]["crumb_disco"], "item": hub_url(lang)},
                    {"@type": "ListItem", "position": 3, "name": s["title"][lang], "item": song_url(lang, s["n"])},
                ],
            },
        ],
    }
    return json.dumps(ld, ensure_ascii=False, indent=1)


def song_page(lang, s, songs):
    t, p = T[lang], prefix(lang)
    n = s["n"]
    total = len(songs)
    title = t["title"].format(**{"title": s["title"][lang], "genre": s["genre"][lang], "n": n})
    desc = t["desc"].format(**{"story": s["story"][lang], "n": n, "genre": s["genre"][lang], "title": s["title"][lang]})
    og = f"https://i.ytimg.com/vi/{s['mv']}/maxresdefault.jpg"
    older = next((x for x in songs if x["n"] == n - 1), None)   # 다음 곡 = 이전 번호
    newer = next((x for x in songs if x["n"] == n + 1), None)
    mv = (f'<a class="ss-vbtn" href="https://www.youtube.com/watch?v={s["mv"]}" target="_blank" rel="noopener">{t["v_mv"]} ↗</a>')
    sh = (f'<a class="ss-vbtn" href="https://www.youtube.com/shorts/{s["shorts"]}" target="_blank" rel="noopener">{t["v_shorts"]} ↗</a>'
          if s.get("shorts") else "")
    lyrics = [x for x in s.get("lyrics") or [] if x.strip()]
    if lang == "ko":
        if lyrics:
            lyric_html = '<div class="ss-lyr">' + "\n".join(f"<p>{esc(x)}</p>" for x in lyrics) + "</div>"
        else:
            lyric_html = f'<p class="ss-dim">{t["empty_lyrics"]}</p>'
        lyric_sec = f'<section class="ss-sec" id="lyrics"><h2>{t["h_lyrics"]}</h2><p class="ss-secsub">{t["h_lyrics_sub"]}</p>{lyric_html}</section>'
    else:
        ko_url = song_url("ko", n)
        lyric_sec = (
            f'<section class="ss-sec" id="lyrics"><h2>{t["h_lyrics"]}</h2>'
            f'<p class="ss-secsub">{t["ko_note"]}</p>'
            f'<p class="ss-lyrlink"><a class="ss-btn ss-btn--light" href="{ko_url}" hreflang="ko">{t["ko_link"]} ↗</a>'
            f'<a class="ss-btn ss-btn--line" href="https://www.youtube.com/watch?v={s["mv"]}" target="_blank" rel="noopener">{t["v_mv"]} ↗</a></p></section>')

    pn = []
    if newer:
        pn.append(f'<a class="ss-pn__i" href="song-{newer["n"]:02d}.html"><span>{t["prev"]}</span><b>{esc(newer["title"][lang])}</b></a>')
    if older:
        pn.append(f'<a class="ss-pn__i ss-pn__i--next" href="song-{older["n"]:02d}.html"><span>{t["next"]}</span><b>{esc(older["title"][lang])}</b></a>')
    pn_html = '<nav class="ss-pn" aria-label="tracks">' + "".join(pn) + "</nav>"

    return head_common(lang, title, desc, song_url(lang, n), og, jsonld_song(lang, s, total), n=n) + f"""
<main id="main">
  <div class="ss-wrap">
    <nav class="ss-crumb" aria-label="{t['breadcrumb']}">
      <a href="{p}sea.html">SEA</a><i>/</i><a href="index.html">{t['crumb_disco']}</a><i>/</i><span>{esc(s['title'][lang])}</span>
    </nav>

    <article class="ss-art">
      <p class="ss-kick">{t['kick'].format(n=n, total=total, genre=esc(s['genre'][lang]))}</p>
      <h1 class="ss-h1">{esc(s['title'][lang])}</h1>
      {'' if lang == "en" else f'<p class="ss-sub">{esc(s["title"]["en"])}</p>'}

      <div class="ss-media">
        <button class="ss-yt" type="button" data-yt="{s['mv']}" aria-label="{t['v_play']}: {esc(s['title'][lang])}">
          <img src="https://i.ytimg.com/vi/{s['mv']}/maxresdefault.jpg" width="1280" height="720"
               alt="{esc(s['title'][lang])} — {esc(s['genre'][lang])}" loading="lazy"
               onerror="this.onerror=null;this.src='https://i.ytimg.com/vi/{s['mv']}/hqdefault.jpg'">
          <span class="ss-yt__play" aria-hidden="true"></span>
          <span class="ss-yt__cap">{t['v_play']}</span>
        </button>
      </div>

      <p class="ss-lead">{esc(s['story'][lang])}</p>
      <blockquote class="ss-hook">“{esc(s['hook'][lang])}”</blockquote>

      <dl class="ss-meta">
        <div><dt>{t['l_genre']}</dt><dd>{esc(s['genre'][lang])}</dd></div>
        <div><dt>{t['l_artist']}</dt><dd><a href="{p}sea.html">SEA</a></dd></div>
        <div><dt>{t['l_album']}</dt><dd>{esc(t['album'])}</dd></div>
        <div><dt>{t['l_video']}</dt><dd class="ss-vids">{mv}{sh}</dd></div>
      </dl>

      {lyric_sec}

      {pn_html}

      <aside class="ss-cta">
        <p class="ss-cta__k">{t['cta_k']}</p>
        <p class="ss-cta__t">{t['cta_t']}</p>
        <p class="ss-cta__b">{t['cta_b']}</p>
        <div class="ss-cta__go">
          <a class="ss-btn" href="index.html">{t['all']}</a>
          <a class="ss-btn ss-btn--ghost" href="{p}sea.html">{t['cta_btn']}</a>
        </div>
      </aside>
    </article>
  </div>
</main>
""" + footer(lang)


def hub_page(lang, songs):
    t, p = T[lang], prefix(lang)
    title = t["hub_title"]
    desc = t["hub_desc"]
    og = f"https://i.ytimg.com/vi/{songs[0]['mv']}/maxresdefault.jpg"
    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": title,
        "url": hub_url(lang),
        "inLanguage": LOC[lang]["htmllang"],
        "description": desc,
        "about": {"@type": "MusicGroup", "name": "SEA", "url": artist_url(lang)},
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(songs),
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "url": song_url(lang, s["n"]), "name": s["title"][lang]}
                for i, s in enumerate(songs)
            ],
        },
    }
    cards = []
    for s in songs:
        cards.append(f"""      <a class="ss-card" href="song-{s['n']:02d}.html">
        <span class="ss-card__cv"><img src="https://i.ytimg.com/vi/{s['mv']}/mqdefault.jpg" width="320" height="180" alt="" loading="lazy"><i>{s['n']}</i></span>
        <span class="ss-card__tx"><b>{esc(s['title'][lang])}</b><em>{esc(s['genre'][lang])}</em></span>
      </a>""")
    return head_common(lang, title, desc, hub_url(lang), og, json.dumps(ld, ensure_ascii=False, indent=1), kind="hub") + f"""
<main id="main">
  <div class="ss-wrap">
    <nav class="ss-crumb" aria-label="{t['breadcrumb']}"><a href="{p}sea.html">SEA</a><i>/</i><span>{t['crumb_disco']}</span></nav>
    <section class="ss-hub">
      <p class="ss-kick">{t['hub_k']}</p>
      <h1 class="ss-h1">{t['hub_h']}</h1>
      <p class="ss-lead">{t['hub_lead']}</p>
      <div class="ss-grid">
{chr(10).join(cards)}
      </div>
      <aside class="ss-cta">
        <p class="ss-cta__k">{t['cta_k']}</p>
        <p class="ss-cta__b">{t['cta_b']}</p>
        <div class="ss-cta__go"><a class="ss-btn" href="{p}sea.html">{t['hub_all']} →</a></div>
      </aside>
    </section>
  </div>
</main>
""" + footer(lang)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", action="append", choices=LANGS)
    args = ap.parse_args()
    langs = args.lang or LANGS
    data = json.load(open(DATA, encoding="utf-8"))
    songs = data["songs"]
    # 곡 수는 data/sea/songs.json 이 사실이다 — 생성기에서 숫자를 따로 들고 있지 않습니다.
    assert len(songs) == int(data.get("total") or len(songs)), (len(songs), data.get("total"))
    written = []
    for lang in langs:
        d = os.path.join(ROOT, LOC[lang]["dir"], "sea") if LOC[lang]["dir"] else os.path.join(ROOT, "sea")
        os.makedirs(d, exist_ok=True)
        for s in songs:
            path = os.path.join(d, f"song-{s['n']:02d}.html")
            open(path, "w", encoding="utf-8").write(song_page(lang, s, songs))
            written.append(path)
        path = os.path.join(d, "index.html")
        open(path, "w", encoding="utf-8").write(hub_page(lang, songs))
        written.append(path)
    print(f"wrote {len(written)} pages")
    for w in written[:3]:
        print("  ", os.path.relpath(w, ROOT))


if __name__ == "__main__":
    main()
