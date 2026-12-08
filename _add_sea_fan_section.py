#!/usr/bin/env python3
"""Insert the NIGHTERS fan zone (4 features) into the four SEA language pages.

The section markup carries no visible text: every label is rendered by
assets/js/sea-fan.js from its four-language dictionary, so the en/zh/ja pages
cannot keep Korean behind. Idempotent — running twice changes nothing.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = ["sea.html", "en/sea.html", "zh/sea.html", "ja/sea.html"]
VER = "20261209a"

SECTION = """  <!-- ================= NIGHTERS FAN ZONE ================= -->
  <section class="sec sec--fan" id="fan" aria-labelledby="sea-fan-title">
    <div class="sec__in">
      <div class="sec__head">
        <h2 id="sea-fan-title">NIGHTERS <i>11</i></h2>
        <p data-fan="lead"></p>
      </div>
      <div class="fanz-host" data-sea-fan></div>
    </div>
  </section>

"""

for name in FILES:
    p = ROOT / name
    html = p.read_text(encoding="utf-8")
    pre = "" if name == "sea.html" else "../"

    if 'data-sea-fan' in html:
        print("skip (already there):", name)
        continue

    # 1) stylesheet — right after the sea-hub.css link
    anchor = f'<link rel="stylesheet" href="{pre}assets/css/sea-hub.css?v=20261202b">'
    assert anchor in html, name
    html = html.replace(anchor, anchor + f'\n<link rel="stylesheet" href="{pre}assets/css/sea-fan.css?v={VER}">', 1)

    # 2) section — before the MV & SHORTS block
    mark = "  <!-- ================= MV & SHORTS ================= -->"
    assert mark in html, name
    html = html.replace(mark, SECTION + mark, 1)

    # 3) nav link right after the Mood link (header nav)
    nav_old = '<a href="#mood">Mood</a>'
    html = html.replace(nav_old, nav_old + '<a href="#fan">Fan</a>', 1)

    # 4) footer nav link
    foot_old = '<a href="#mood">Mood</a>\n          <a href="#mv">MV</a>'
    if foot_old in html:
        html = html.replace(foot_old, '<a href="#mood">Mood</a>\n          <a href="#fan">Fan</a>\n          <a href="#mv">MV</a>', 1)

    # 5) scripts — before the sea-player block at the end of body
    tail = "<!-- IB:SEA-PLAYER -->"
    assert tail in html, name
    html = html.replace(
        tail,
        f'<script src="{pre}assets/js/sea-fan-data.js?v={VER}" defer></script>\n'
        f'<script src="{pre}assets/js/sea-fan.js?v={VER}" defer></script>\n\n' + tail,
        1,
    )

    p.write_text(html, encoding="utf-8")
    print("updated:", name)
