#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""전 페이지 상단과 기사 하단에 텔레그램 브리프방 CTA 배너를 넣습니다(4개국어).

  python3 tools/add_tg_banner.py           # 삽입·갱신
  python3 tools/add_tg_banner.py --check   # 대상만 확인

· ko/en/zh/ja 각 언어 문안으로 상단 배너를 넣고, 기사 페이지(a/*.html 및
  article.html 틀)의 본문 끝에도 같은 배너를 넣습니다.
· CSS 링크(assets/css/tg-banner.css)도 <head> 에 함께 넣습니다.
· 이미 있으면 지우고 다시 넣으므로 여러 번 실행해도 안전합니다(멱등).
· tools/build.py 에서 add_sea_banner 다음, thirdparty.sync_all 앞에 실행됩니다.
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
VER = "20261222a"
TOP_MARK = "<!-- IB:TG-BANNER-TOP -->"
TOP_END = "<!-- /IB:TG-BANNER-TOP -->"
BOT_MARK = "<!-- IB:TG-BANNER-BOTTOM -->"
BOT_END = "<!-- /IB:TG-BANNER-BOTTOM -->"
CSS_MARK = "<!-- IB:TG-BANNER-CSS -->"
CSS_END = "<!-- /IB:TG-BANNER-CSS -->"

SKIP_DIRS = {".git", "node_modules", "screenshots", "assets", "data", "supabase", ".github", "tools", ".local", "browser"}
SKIP_FILES = {"sea.html", "db-partners.html", "store-bot-chat.html"}
# 2027-01-01: en/links.html 은 미국 아마존 쇼퍼용 랜딩 페이지라 텔레그램 배너를 넣지 않습니다
# (기존 배너가 있으면 지웁니다).
SKIP_RELS = {"en/links.html"}
SKIP_DIR_PREFIXES = ("ai-room/", "sea/")


def is_skipped(rel):
    rel = rel.replace(os.sep, "/")
    if rel in SKIP_RELS:
        return True
    name = rel.split("/")[-1]
    if name in SKIP_FILES or name.startswith("sea-"):
        return True
    if rel.replace(os.sep, "/").startswith(SKIP_DIR_PREFIXES):
        return True
    if re.search(r"(^|/)(?:en|zh|ja)/sea/", rel.replace(os.sep, "/")):
        return True
    return False

TOP_BLOCK = re.compile(r"\n?[ \t]*" + re.escape(TOP_MARK) + r"[\s\S]*?" + re.escape(TOP_END) + r"[ \t]*\n?")
BOT_BLOCK = re.compile(r"\n?[ \t]*" + re.escape(BOT_MARK) + r"[\s\S]*?" + re.escape(BOT_END) + r"[ \t]*\n?")
CSS_BLOCK = re.compile(r"\n?[ \t]*" + re.escape(CSS_MARK) + r"[\s\S]*?" + re.escape(CSS_END) + r"[ \t]*\n?")

TXT = {
    "ko": dict(
        kick="TELEGRAM · INSIGHT BRIEF",
        title="실시간 시황·주간 39쪽 브리핑 PDF 무료 받기",
        sub="텔레그램 채널에서 매일 시황과 주간 PDF 소식을 먼저 받습니다.",
        btn="텔레그램 채널",
        abtn="텔레그램 채널에서 받기",
        aria="텔레그램 브리프방 채널 안내",
    ),
    "en": dict(
        kick="TELEGRAM · INSIGHT BRIEF",
        title="Live market data & the 39-page weekly briefing PDF — free on Telegram",
        sub="Get the daily market notes and the weekly PDF first in your Telegram feed.",
        btn="Open Telegram",
        abtn="Get it on Telegram",
        aria="Telegram channel",
    ),
    "zh": dict(
        kick="TELEGRAM · INSIGHT BRIEF",
        title="实时行情·39页周报 PDF，Telegram 免费领取",
        sub="每日行情和每周 PDF 在 Telegram 频道第一时间送达。",
        btn="打开 Telegram",
        abtn="在 Telegram 接收",
        aria="Telegram 频道",
    ),
    "ja": dict(
        kick="TELEGRAM · INSIGHT BRIEF",
        title="リアルタイム市況・週間39ページのブリーフィングPDFを無料配信",
        sub="毎日の市況と週間PDFをTelegramチャンネルでいち早く受け取れます。",
        btn="Telegramチャンネル",
        abtn="Telegramで受け取る",
        aria="Telegramチャンネルのご案内",
    ),
}

ICON = (
    '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M21.6 4.1 2.9 11.3c-1 .4-1 1.8.1 2.2l4.4 1.5 1.6 4.7c.3.9 1.5 1.1 2.1.4l2.4-2.6 4.4 3.2c.8.6 1.9.1 2.1-.8l3.2-14.3c.2-1-.7-1.8-1.6-1.5ZM8.2 14.6l9.2-6.9-6.8 7.8-.2 3.5-1.5-4.2a1.2 1.2 0 0 0-.7-.2Z"/>'
    '</svg>'
)


def lang_of(path, src):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    for prefix in ("en/", "zh/", "ja/"):
        if rel.startswith(prefix):
            return prefix[:-1]
    m = re.search(r'<html\b[^>]*\blang=["\']([^"\']+)', src, re.I)
    raw = (m.group(1) if m else "ko").lower()
    if raw.startswith("en"):
        return "en"
    if raw.startswith("zh"):
        return "zh"
    if raw.startswith("ja"):
        return "ja"
    return "ko"


def prefix_for(path):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    return "../" * (rel.count("/"))


def is_article(rel):
    rel = rel.replace(os.sep, "/")
    if rel == "article.html":
        return True
    return bool(re.search(r"(^|/)(?:en|zh|ja/)?a/[^/]+\.html$", rel))


def top_block(path, lang):
    t = TXT[lang]
    return f"""
{TOP_MARK}
<div class="ib-tgbus ib-tgbus--top" role="complementary" aria-label="{t['aria']}">
  <div class="container">
    <div class="ib-tgbus__in">
      <span class="ib-tgbus__ico" aria-hidden="true">{ICON}</span>
      <div class="ib-tgbus__copy">
        <span class="ib-tgbus__kick">{t['kick']}</span>
        <p class="ib-tgbus__title">{t['title']}</p>
      </div>
      <a class="ib-tgbus__btn" href="https://t.me/insightbrief_kr" target="_blank" rel="noopener noreferrer">{t['btn']} <span aria-hidden="true">→</span></a>
    </div>
  </div>
</div>
{TOP_END}
"""


def bottom_block(path, lang):
    t = TXT[lang]
    return f"""
{BOT_MARK}
<div class="container">
  <aside class="ib-tgbus ib-tgbus--article" aria-label="{t['aria']}">
    <div class="ib-tgbus__in">
      <span class="ib-tgbus__ico" aria-hidden="true">{ICON}</span>
      <div class="ib-tgbus__copy">
        <span class="ib-tgbus__kick">{t['kick']}</span>
        <p class="ib-tgbus__title">{t['title']}</p>
        <p class="ib-tgbus__sub">{t['sub']}</p>
      </div>
      <a class="ib-tgbus__btn" href="https://t.me/insightbrief_kr" target="_blank" rel="noopener noreferrer">{t['abtn']} <span aria-hidden="true">→</span></a>
    </div>
  </aside>
</div>
{BOT_END}
"""


def css_block(path):
    p = prefix_for(path)
    return f"""
{CSS_MARK}
<link rel="stylesheet" href="{p}assets/css/tg-banner.css?v={VER}">
{CSS_END}
"""


def apply(path, check=False):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    try:
        with open(path, encoding="utf-8") as f:
            src = f.read()
    except (OSError, UnicodeDecodeError):
        return False
    if is_skipped(rel):
        # 이전 실행에서 들어간 배너가 있으면 지웁니다(멱등·원복).
        cleaned = CSS_BLOCK.sub("", src)
        cleaned = TOP_BLOCK.sub("", cleaned)
        cleaned = BOT_BLOCK.sub("", cleaned)
        if cleaned != src:
            if not check:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(cleaned)
            return True
        return False
    name = os.path.basename(rel)
    if len(src) < 1000 or '<meta http-equiv="refresh"' in src.lower():
        return False
    if "</head>" not in src or "<body" not in src:
        return False
    lang = lang_of(path, src)
    new = CSS_BLOCK.sub("", src)
    new = TOP_BLOCK.sub("", new)
    new = BOT_BLOCK.sub("", new)

    # CSS link (head)
    if "</head>" in new:
        new = new.replace("</head>", css_block(path) + "</head>", 1)

    # 상단 배너 — main 앞, main 이 없는 주간 리포트는 wk-top 앞
    if "<main" in new:
        new = re.sub(r"(?m)^([ \t]*<main\b)", lambda m: top_block(path, lang) + m.group(1), new, count=1)
    elif '<div class="wk-top"' in new:
        new = new.replace('<div class="wk-top"', top_block(path, lang) + '<div class="wk-top"', 1)
    else:
        # main 도 wk-top 도 없는 일반 페이지는 nav-wrap 다음 빈 줄 앞이 아니라 </header> 뒤에 둡니다.
        new = new.replace("</header>", "</header>" + top_block(path, lang), 1)

    # 기사 하단 배너 — 본문 끝. SEA 추천 카드가 있으면 그 앞에 둡니다.
    if is_article(rel):
        if "<!-- IB:SEA-RECO -->" in new:
            new = new.replace("<!-- IB:SEA-RECO -->", bottom_block(path, lang) + "<!-- IB:SEA-RECO -->", 1)
        elif "</main>" in new:
            new = new.replace("</main>", bottom_block(path, lang) + "</main>", 1)

    if new == src:
        return False
    if not check:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
    return True


def main():
    check = "--check" in sys.argv
    changed = 0
    total = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if not fn.endswith(".html"):
                continue
            total += 1
            if apply(os.path.join(dirpath, fn), check=check):
                changed += 1
    print(("확인만: " if check else "배너 반영: ") + f"{changed}쪽 / 전체 {total}쪽")


if __name__ == "__main__":
    main()
