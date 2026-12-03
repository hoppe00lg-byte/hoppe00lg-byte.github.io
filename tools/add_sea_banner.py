#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""기사 본문 끝에 세아(SEA) 네이티브 추천 카드를 넣습니다(4개국어).

  python3 tools/add_sea_banner.py           # 삽입·갱신
  python3 tools/add_sea_banner.py --check   # 대상만 확인

· a/*.html (한국어) 과 en|zh|ja/a/*.html 에 각 언어 문안으로 넣습니다.
· article.html 틀에도 넣어, 새 기사 페이지가 만들어질 때 따라가게 합니다.
· 이미 있으면 갱신합니다(여러 번 안전).
"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MARK = "<!-- IB:SEA-RECO -->"
END = "<!-- /IB:SEA-RECO -->"
BLOCK = re.compile(r"\n?[ \t]*" + re.escape(MARK) + r"[\s\S]*?" + re.escape(END) + r"\n?")

LATEST = ("31", "ZXBd2O8h2I0")

TXT = {
    "ko": dict(
        kick="잠시 눈을 쉬어가세요",
        title="서울의 밤을 노래하는 AI 아티스트, 세아(SEA)의 신곡 「들은 사람」",
        body="기사 읽느라 쉬지 못한 눈과 귀에. 세아의 31곡 중 지금 기분에 맞는 한 곡을 골라 들으세요.",
        more="곡 페이지에서 스토리와 가사까지",
        go1="신곡 듣기 →", go2="31곡 전체"),
    "en": dict(
        kick="Rest your eyes for a minute",
        title="The latest from SEA, the AI artist who sings the nights of Seoul — “The Ones Who Heard”",
        body="For eyes and ears that have not rested while reading. Pick one of 31 songs for the mood you are in.",
        more="Each song page has the story and the lyrics",
        go1="Hear the single →", go2="All 31 songs"),
    "ja": dict(
        kick="少し目を休めてください",
        title="ソウルの夜を歌うAIアーティスト、SEAの新曲「聞いた人」",
        body="記事を読んで休めていない目と耳に。31曲の中から今の気分に合う一曲を選んでください。",
        more="曲ページにはストーリーと歌詞も",
        go1="新曲を聴く →", go2="31曲すべて"),
    "zh": dict(
        kick="让眼睛休息一下",
        title="唱首尔之夜的 AI 艺人 SEA 的新歌《听过的人》",
        body="读文章读到疲倦的眼睛和耳朵。31 首里挑一首符合此刻心情的。",
        more="歌曲页里还有故事和歌词",
        go1="听这首新歌 →", go2="全部31首"),
}


def prefix(path):
    depth = os.path.relpath(path, ROOT).count(os.sep)
    return "../" * depth


def block(path, lang):
    t = TXT[lang]
    p = prefix(path)
    song = f"{p}sea/song-{LATEST[0]}.html"
    hub = f"{p}sea/"
    return f"""\n{MARK}
<div class="container">
<aside class="sea-reco" aria-label="SEA">
  <a class="sea-reco__cv" href="{song}">
    <img src="https://i.ytimg.com/vi/{LATEST[1]}/mqdefault.jpg" width="320" height="180" alt="" loading="lazy" decoding="async">
    <span class="sea-reco__pl" aria-hidden="true"></span>
  </a>
  <div class="sea-reco__tx">
    <p class="sea-reco__k">{t['kick']}</p>
    <p class="sea-reco__t">{t['title']}</p>
    <p class="sea-reco__b">{t['body']}</p>
    <p class="sea-reco__go"><a href="{song}">{t['go1']}</a><a href="{hub}">{t['go2']}</a></p>
  </div>
</aside>
</div>
{END}
"""


def insert(path, lang, check=False):
    src = open(path, encoding="utf-8").read()
    if "</main>" not in src:
        return False
    new = BLOCK.sub("", src)
    new = new.replace("</main>", block(path, lang) + "</main>", 1)
    if new == src:
        return False
    if not check:
        open(path, "w", encoding="utf-8").write(new)
    return True


def main():
    check = "--check" in sys.argv
    n = 0
    targets = [("a", "ko")]
    for lang in ("en", "zh", "ja"):
        targets.append((f"{lang}/a", lang))
    for folder, lang in targets:
        d = os.path.join(ROOT, folder)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".html") and fn != "index.html":
                if insert(os.path.join(d, fn), lang, check):
                    n += 1
    # 새 기사 틀
    if insert(os.path.join(ROOT, "article.html"), "ko", check):
        n += 1
    print(("확인만: " if check else "삽입: ") + str(n) + "쪽")


if __name__ == "__main__":
    main()
