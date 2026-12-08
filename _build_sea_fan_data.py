#!/usr/bin/env python3
"""Extract the SONGS table from assets/js/sea-hub.js into assets/js/sea-fan-data.js.

The fan-test section (sea-fan.js) needs the same 40-song catalogue: titles in
four languages, YouTube id, genre key and the mood/scene tags used by the
existing Mood Match quiz. Keeping one source (sea-hub.js) means a new song is
added in one place and both sections pick it up on the next build.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
src = (ROOT / "assets/js/sea-hub.js").read_text(encoding="utf-8")

start = src.index("var SONGS = [")
end = src.index("\n  ];", start)
block = src[start:end]

lines = [ln for ln in block.splitlines() if ln.strip().startswith("{ n:")]
assert len(lines) == 40, f"expected 40 songs, found {len(lines)}"


def split_list(text):
    """Split a JS array literal body into its string items."""
    items, buf, quote, depth = [], [], None, 0
    for ch in text:
        if quote:
            if ch == quote and not buf[-1:] == ["\\"]:
                quote = None
            buf.append(ch)
        elif ch in "'\"":
            quote = ch
            buf.append(ch)
        elif ch == "[":
            depth += 1
            buf.append(ch)
        elif ch == "]":
            depth -= 1
            buf.append(ch)
        elif ch == "," and depth == 0:
            items.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if "".join(buf).strip():
        items.append("".join(buf).strip())
    return items


def unjs(token):
    token = token.strip()
    if token.startswith("'") and token.endswith("'"):
        body = token[1:-1]
        return body.replace("\\'", "'").replace("\\\\", "\\")
    if token.startswith('"') and token.endswith('"'):
        body = token[1:-1]
        return body.replace('\\"', '"').replace("\\\\", "\\")
    return token


def listfield(line, name):
    m = re.search(name + r":\s*\[", line)
    if not m:
        return []
    i = m.end() - 1
    depth, quote = 0, None
    j = i
    while j < len(line):
        ch = line[j]
        if quote:
            if ch == quote and line[j - 1] != "\\":
                quote = None
        elif ch in "'\"":
            quote = ch
        elif ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth == 0:
                break
        j += 1
    body = line[i + 1:j]
    return [unjs(x) for x in split_list(body)]


songs = []
for ln in lines:
    n = int(re.search(r"n:\s*(\d+)", ln).group(1))
    g = re.search(r"\bg:\s*'([^']*)'", ln).group(1)
    gk = re.search(r"gk:\s*'([^']*)'", ln).group(1)
    mv = re.search(r"mv:\s*'([^']*)'", ln).group(1)
    sh = re.search(r"sh:\s*'([^']*)'", ln)
    ti = listfield(ln, "ti")
    assert len(ti) == 4, (n, ti)
    songs.append({
        "n": n,
        "ti": ti,
        "g": g,
        "gk": gk,
        "mv": mv,
        "sh": sh.group(1) if sh else "",
        "m": listfield(ln, "m"),
        "qm": listfield(ln, "qm"),
        "qs": listfield(ln, "qs"),
        "h": listfield(ln, "h"),
    })

# genre label table (4 languages) — same keys as sea-hub.js
genres = {}
for m in re.finditer(r"^\s{4}(\w+): \['([^']*)', '([^']*)', '([^']*)', '([^']*)'\]", src, re.M):
    key = m.group(1)
    if key in ("citypop", "rnb", "soulrnb", "ballad", "rock", "rockballad", "rockindie",
               "hiphoprnb", "dreampop", "indie", "funk", "synthpop", "dance", "trot",
               "carol", "indiefolk"):
        genres[key] = [m.group(i) for i in (2, 3, 4, 5)]

out = ROOT / "assets/js/sea-fan-data.js"
out.write_text(
    "/* SEA fan section — 40-song catalogue for the 30-second test.\n"
    "   Generated from assets/js/sea-hub.js by _build_sea_fan_data.py; edit the\n"
    "   catalogue in sea-hub.js and re-run so both sections stay in step. */\n"
    "window.SEA_FAN_GENRES = " + json.dumps(genres, ensure_ascii=False) + ";\n"
    "window.SEA_FAN_SONGS = " + json.dumps(songs, ensure_ascii=False) + ";\n",
    encoding="utf-8",
)
print("songs:", len(songs), "genres:", len(genres), "->", out)
