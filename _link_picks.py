# -*- coding: utf-8 -*-
"""BRIEF PICKS를 기존 사이트에 연결: index 4개 언어 nav·푸터, sitemap.xml, sitemap.html"""
import io, os, re

ROOT = "/workspace/work/webzine-site"
NAVLABEL = {"ko": "BRIEF PICKS (아마존)", "en": "BRIEF PICKS (Amazon)",
            "ja": "BRIEF PICKS（Amazon）", "zh": "BRIEF PICKS（亚马逊）"}
SM = {
 "ko": ("BRIEF PICKS — AI·오피스·산업용 장비 비교", "AI 워크스테이션·마이크·웹캠, 사무용 모니터·문서 스캐너, 산업용 캘리퍼·적외선 온도계·수분계·라벨러 15종을 제조사 공개 스펙과 사용 조건으로 비교. 예산대와 용도로 3~4개만 추리는 필터와 스펙 비교표. 제휴 고지·아마존 어소시에이트 링크 포함."),
 "en": ("BRIEF PICKS — AI, office & industrial gear compared", "AI microphones, webcams and mini PCs, office monitors, document scanners and industrial calipers, thermometers, moisture meters and label makers — 15 items compared by published specification and working conditions, with a budget/use filter and spec table."),
 "ja": ("BRIEF PICKS — AI・オフィス・産業用機器の比較", "AIマイク・Webカメラ・ミニPC、オフィスモニター・ドキュメントスキャナー、デジタルノギス・赤外線温度計・水分計・ラベルライターの15点を公表仕様と使用条件で比較。予算帯と用途で3〜4点に絞るフィルターと仕様比較表を掲載。"),
 "zh": ("BRIEF PICKS — AI、办公与工业设备对比", "AI 麦克风、摄像头、迷你主机，办公显示器、文档扫描仪，以及数显卡尺、红外测温仪、湿度计与标签机共 15 款，按厂商公开规格与使用条件对比，并提供预算/用途筛选与规格表。"),
}
FILES = {"ko": "", "en": "en/", "ja": "ja/", "zh": "zh/"}
URL = "https://insightbriefnews.com/%spicks.html"
ALT_BLOCK = """    <xhtml:link rel="alternate" hreflang="ko" href="https://insightbriefnews.com/picks.html"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://insightbriefnews.com/en/picks.html"/>
    <xhtml:link rel="alternate" hreflang="zh-Hans" href="https://insightbriefnews.com/zh/picks.html"/>
    <xhtml:link rel="alternate" hreflang="ja" href="https://insightbriefnews.com/ja/picks.html"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://insightbriefnews.com/picks.html"/>"""

# ---- 1) sitemap.xml
sm = os.path.join(ROOT, "sitemap.xml")
s = io.open(sm, encoding="utf-8").read()
if "picks.html" not in s:
    blocks = []
    for lg in ("ko", "en", "zh", "ja"):
        blocks.append(f'  <url><loc>{URL % FILES[lg]}</loc><lastmod>2026-12-02</lastmod><priority>0.9</priority>\n{ALT_BLOCK}</url>')
    s = s.replace("</urlset>", "\n".join(blocks) + "\n</urlset>", 1)
    io.open(sm, "w", encoding="utf-8").write(s)
    print("sitemap.xml +4")

# ---- 2) sitemap.html (4 languages)
for lg in ("ko", "en", "ja", "zh"):
    p = os.path.join(ROOT, FILES[lg] + "sitemap.html")
    s = io.open(p, encoding="utf-8").read()
    if 'href="picks.html"' in s.split("<main")[-1] and "pk-sm" in s:
        continue
    tag = {"ko": "비교·추천", "en": "Buying brief", "ja": "比較・推薦", "zh": "选购指南"}[lg]
    title, desc = SM[lg]
    block = f'''    <a class="sm-item is-tool pk-sm" href="picks.html">
      <span class="sm-tag">{tag}</span>
      <b>{title}</b>
      <span class="sm-desc">{desc}</span>
      <i>picks.html</i>
    </a>
'''
    anchor = '    <a class="sm-item is-tool" href="mfg-cost.html">'
    if anchor in s:
        s = s.replace(anchor, block + anchor, 1)
    else:
        s = s.replace("</main>", block + "</main>", 1)
    io.open(p, "w", encoding="utf-8").write(s)
    print("sitemap.html", lg)

# ---- 3) index nav + footer (4 languages)
for lg in ("ko", "en", "ja", "zh"):
    p = os.path.join(ROOT, FILES[lg] + "index.html")
    s = io.open(p, encoding="utf-8").read()
    if 'data-nav-key="picks"' in s:
        continue
    s = re.sub(r'(<a href="links\.html"[^>]*data-nav-key="links"[^>]*>[^<]*</a>)',
               lambda m: m.group(1) + f'\n          <a href="picks.html" data-nav-key="picks">{NAVLABEL[lg]}</a>', s, count=1)
    s = s.replace('<li><a href="sitemap.html">', f'<li><a href="picks.html">{NAVLABEL[lg]}</a></li>\n          <li><a href="sitemap.html">', 1)
    io.open(p, "w", encoding="utf-8").write(s)
    print("index", lg)
print("done")
