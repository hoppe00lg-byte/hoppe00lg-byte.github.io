#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""모든 HTML 페이지에 SEA 미니 플레이어(CSS+JS) 한 줄을 넣습니다.

  python3 tools/add_sea_player.py          # 삽입/갱신
  python3 tools/add_sea_player.py --check  # 넣을 파일만 확인

· 이미 들어 있으면 버전만 갱신합니다(여러 번 돌려도 안전).
· sea.html·화보·스티커·월드투어는 JS 가 스스로 건너뜁니다(자체 오디오가 있음).
"""
import os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
VER = "20261203a"
MARK = "<!-- IB:SEA-PLAYER -->"
END = "<!-- /IB:SEA-PLAYER -->"
SKIP_DIRS = {".git", "node_modules", "screenshots", "assets", "data", "supabase", ".github", "tools"}
BLOCK = re.compile(r"\n?" + re.escape(MARK) + r"[\s\S]*?" + re.escape(END) + r"\n?")


def rel_prefix(path):
    depth = os.path.relpath(path, ROOT).count(os.sep)
    return "" if depth == 0 else "../" * depth


def snippet(path):
    p = rel_prefix(path)
    return (f'\n{MARK}\n'
            f'<link rel="stylesheet" href="{p}assets/css/sea-player.css?v={VER}">\n'
            f'<script src="{p}assets/js/sea-player.js?v={VER}" defer></script>\n'
            f'{END}\n')


def main():
    check = "--check" in sys.argv
    changed = skipped = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if not fn.endswith(".html"):
                continue
            path = os.path.join(dirpath, fn)
            src = open(path, encoding="utf-8").read()
            if "</body>" not in src:
                skipped += 1
                continue
            new = BLOCK.sub("", src)
            new = new.replace("</body>", snippet(path) + "</body>", 1)
            if new == src:
                continue
            changed += 1
            if not check:
                open(path, "w", encoding="utf-8").write(new)
    print(("확인만: " if check else "삽입: ") + str(changed) + "쪽 · 건너뜀 " + str(skipped))


if __name__ == "__main__":
    main()
