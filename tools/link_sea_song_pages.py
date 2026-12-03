#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""sea.html(4개국어) 디스코그래피 카드를 유튜브 대신 곡별 페이지로 연결합니다.

  python3 tools/link_sea_song_pages.py

· data/sea/songs.json 의 유튜브 ID → 곡 번호로 바꿉니다. 커버를 누르면 /sea/song-NN.html.
· 이미 바뀐 카드는 건드리지 않습니다(여러 번 돌려도 안전).
"""
import json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
data = json.load(open(os.path.join(ROOT, "data", "sea", "songs.json"), encoding="utf-8"))
by_vid = {s["mv"]: s["n"] for s in data["songs"]}

HEAD_LINE = {
    "sea.html": ("커버를 누르면 유튜브 뮤직비디오로 이어집니다.",
                 "커버를 누르면 곡별 페이지에서 스토리·가사·공식 영상을 함께 볼 수 있습니다."),
    "en/sea.html": ("Open a cover to watch the music video on YouTube.",
                    "Open a cover for the song's page: story, lyrics and the official video in one place."),
    "ja/sea.html": ("ジャケットを押すとYouTubeのミュージックビデオが開きます。",
                    "ジャケットを押すと曲ページへ。ストーリー・歌詞・公式映像がまとめて見られます。"),
    "zh/sea.html": ("点击封面会打开 YouTube 音乐视频。",
                    "点击封面进入歌曲页，故事、歌词与官方视频一次看完。"),
}

total = 0
for rel, (old_line, new_line) in HEAD_LINE.items():
    path = os.path.join(ROOT, rel)
    src = open(path, encoding="utf-8").read()
    before = src

    def repl(m):
        vid = m.group("vid")
        n = by_vid.get(vid)
        if not n:
            return m.group(0)
        return (f'<a class="alb" href="sea/song-{n:02d}.html">')

    src = re.sub(r'<a class="alb" href="https://youtu\.be/(?P<vid>[\w-]+)" target="_blank" rel="noopener noreferrer">',
                 repl, src)
    if old_line in src:
        src = src.replace(old_line, new_line)
    if src != before:
        open(path, "w", encoding="utf-8").write(src)
        total += 1
        print("patched", rel, "· alb cards →",
              len(re.findall(r'class="alb" href="sea/song-', src)))
print("files:", total)
