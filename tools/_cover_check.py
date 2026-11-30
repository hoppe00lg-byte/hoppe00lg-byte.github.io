#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""표지 중복 방지 점검 — 최근 기사 14편을 그려 서로 다른 구도인지 잰다.

  python3 tools/_cover_check.py            # 최근 14편
  python3 tools/_cover_check.py 20         # 최근 20편
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import editorial_art  # noqa: E402
import auto_publish_webzine as ap  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
out_dir = os.path.join(ROOT, "scratch-art", "covers")
os.makedirs(out_dir, exist_ok=True)

n = int(sys.argv[1]) if len(sys.argv) > 1 else 14
arts = json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))
arts.sort(key=lambda a: a.get("publishedAt", ""), reverse=True)

recent_heroes, hashes = [], []
for a in arts[:n]:
    avoid = recent_heroes[-8:]
    got = None
    hero = ""
    for _ in range(4):
        p = os.path.join(out_dir, f"{a['id']}.jpg")
        got = editorial_art.render(p, a, avoid=avoid)
        if not got:
            break
        hero = editorial_art.decide(a, avoid=avoid).get("hero") or ""
        h = ap._cover_dhash(got)
        near = [x for x in hashes if h is not None and bin(h ^ x[1]).count("1") <= 24]
        if not near:
            break
        if hero:
            avoid.append(hero)
    h = ap._cover_dhash(got) if got else None
    hashes.append((a["id"], h))
    recent_heroes.append(hero)
    print(f"{a['id'][:46]:46s} hero={hero:9s} hash={h}")

worst = None
for i in range(len(hashes)):
    for j in range(i + 1, len(hashes)):
        if hashes[i][1] is None or hashes[j][1] is None:
            continue
        d = bin(hashes[i][1] ^ hashes[j][1]).count("1")
        if worst is None or d < worst[0]:
            worst = (d, hashes[i][0], hashes[j][0])
print("최소 거리(256비트):", worst)
print("hero 분포:", {h: recent_heroes.count(h) for h in sorted(set(recent_heroes))})
