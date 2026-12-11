#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""인사이트 브리프 — 표지 에디토리얼 일러스트 렌더러(0원, Pillow만)

무엇을 그리나
-------------
'판화 포스터' 한 장. 화면 전체를 채운 **큰 정물 실루엣**(서류 더미·동전·장부·원료
드럼·컨테이너·칩·바이알·집·송전탑)이 앞에 서고, 그 뒤로 **빛무리와 얇은 선으로 그린
스카이라인**(광장·부두·플랜트·송전탑·무대)이 깔린다. 잉크 실루엣에는 판화식 해칭과
따뜻한 윤곽광이 들어가고, 마지막에 종이결·안료 얼룩·비네트로 무거운 인쇄물 질감을 낸다.

왜 직접 그리나
--------------
2026-11-30 사용자 지시로 자동 발행 기사 표지도 `유럽 복지의 청구서 — 프랑스가 남긴 세
개의 숫자` 기사 같은 **무겁고 세련된 에디토리얼 일러스트** 톤으로 맞춘다. 자동 발행은
GitHub Actions(무료 러너)에서 도는데, 이미지 생성 API(Pollinations·HF·Gemini 이미지)는
2026-11 기준 모두 유료이거나 키가 필요하다. 그래서 외부 API 없이 Pillow만으로 그린다.

  python3 tools/editorial_art.py --test all          # 카테고리별 견본(scratch-art/)
  python3 tools/editorial_art.py --id {기사ID}        # data/articles.json 기사 1편
  python3 tools/editorial_art.py --title "..." --tags a,b --out scratch-art/x.jpg

계약
----
`render(out_path, article) -> str | None` — 성공하면 저장 경로, Pillow가 없으면 None.
같은 기사 ID는 같은 그림이 나온다(제목·태그 해시를 시드로 쓴다).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import random
import sys

W, H = 1600, 900
S = 2

try:
    from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
    _PIL_OK = True
except Exception:  # noqa: BLE001
    Image = ImageChops = ImageDraw = ImageEnhance = ImageFilter = None  # type: ignore
    _PIL_OK = False

P = {
    "paper": (233, 224, 202),
    "paper_hi": (250, 243, 222),
    "paper_mid": (206, 194, 168),
    "paper_low": (168, 154, 126),
    "wash": (146, 132, 104),
    "ink": (33, 28, 22),
    "ink_2": (48, 41, 32),
    "ink_3": (70, 60, 46),
    "ochre": (150, 112, 54),
    "brass": (178, 141, 74),
    "brass_hi": (219, 189, 126),
    "rust": (128, 78, 44),
}

SCENE_HINTS = [
    ("port", ["container", "freight", "shipping", "cargo", "port", "운임", "해상", "수출", "수입",
              "물류", "컨테이너", "선적", "항만", "통관", "배송"]),
    ("plant", ["oil", "naphtha", "petrochem", "plastic", "chemical", "refinery", "원유", "석유",
               "나프타", "화학", "플라스틱", "재생원료", "정유", "공장", "제조"]),
    ("grid", ["power", "electric", "grid", "nuclear", "reactor", "solar", "energy", "전력", "전기",
              "원전", "에너지", "태양광", "송전", "배출", "탄소"]),
    ("lab", ["vaccine", "drug", "clinical", "health", "hospital", "의료", "백신", "치료", "임상",
             "건강", "병원", "질환", "의약", "급여"]),
    ("stage", ["k-pop", "idol", "concert", "album", "drama", "webtoon", "아이돌", "콘서트", "앨범",
               "드라마", "웹툰", "공연", "가수", "차트", "팬덤"]),
    ("city", ["ai", "chip", "datacenter", "semiconductor", "반도체", "데이터센터", "모델", "gpu",
              "플랫폼", "스타트업", "부동산", "아파트", "주택", "전세", "집값", "청약"]),
    ("market", ["tariff", "trade", "customs", "관세", "무역", "원자재", "구리", "철광", "곡물"]),
]
MOTIF_HINTS = [
    ("documents", ["document", "report", "contract", "filing", "budget", "tax", "서류", "보고서",
                   "계약", "공시", "예산", "세금", "청구서", "신청", "판결", "법", "약관"]),
    ("coins", ["coin", "money", "dollar", "price", "revenue", "동전", "달러", "금리", "가격",
               "수익", "예산", "환율", "자산", "코인", "결제", "통장"]),
    ("barrel", ["oil", "naphtha", "chemical", "원유", "석유", "나프타", "화학", "원료"]),
    ("container", ["container", "cargo", "freight", "컨테이너", "화물", "운임", "선적"]),
    ("chip", ["ai", "chip", "gpu", "semiconductor", "반도체", "모델", "데이터센터", "컴퓨트"]),
    ("vial", ["vaccine", "drug", "clinical", "백신", "치료", "임상", "의약", "질환"]),
    ("house", ["housing", "apartment", "property", "부동산", "아파트", "주택", "전세", "집값"]),
    ("pylon", ["power", "electric", "grid", "전력", "송전", "원전", "에너지"]),
    ("stage", ["concert", "album", "idol", "콘서트", "앨범", "아이돌", "공연", "팬덤"]),
]
CAT_SCENE = {"economy": "square", "trade": "port", "ai": "city", "fire": "city", "world": "square",
             "property": "square", "energy": "grid", "health": "lab", "culture": "stage",
             "trends": "stage", "investigative": "square"}
CAT_MOTIF = {"economy": ["coins"], "trade": ["barrel"], "ai": ["chip"], "fire": ["pylon"],
             "world": ["barrel", "coins"], "property": ["house", "coins"], "energy": ["pylon"],
             "health": ["vial"], "culture": ["stage"], "trends": ["stage", "coins"],
             "investigative": ["coins"]}


# ---------------------------------------------------------------- 기본
def _mix(a, b, t: float):
    t = max(0.0, min(1.0, t))
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def _alpha(c, a):
    return (c[0], c[1], c[2], max(0, min(255, int(a))))


def _box(x0, y0, x1, y1):
    if x1 < x0:
        x0, x1 = x1, x0
    if y1 < y0:
        y0, y1 = y1, y0
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def _sc(x, y):
    return (x * S, y * S)


def _seed_of(*parts: str) -> int:
    return int(hashlib.sha1("|".join(parts).encode("utf-8")).hexdigest()[:12], 16)


def _pick(words: str, table, default):
    low = words.lower()
    hits = [name for name, keys in table if any(k in low for k in keys)]
    return hits or list(default)


# 표지 앞자리를 차지하는 주 정물(hero). 예전에는 무엇을 쓰든 '검은 서류 더미 + 펼친 장부'
# 하나로 고정돼 있어서, 다른 기사인데도 메인에 같은 그림이 반복돼 보였다(2026-12-01 지적).
# 이제는 기사 주제(모티프)에 따라 hero 를 고르고, 최근에 쓴 hero 는 avoid 로 피한다.
HEROES = ["documents", "coins", "barrel", "container", "chip", "vial", "house", "pylon", "stage"]
MOTIF_TO_HERO = {"documents": "documents", "coins": "coins", "barrel": "barrel",
                 "container": "container", "chip": "chip", "vial": "vial",
                 "house": "house", "pylon": "pylon", "stage": "stage"}


def hero_for(plan: dict) -> str:
    hero = plan.get("hero")
    if hero in HEROES:
        return hero
    for m in plan.get("motifs") or []:
        h = MOTIF_TO_HERO.get(m)
        if h:
            return h
    return "documents"


def decide(article: dict, avoid=None) -> dict:
    text = " ".join(str(article.get(k, "")) for k in ("title", "deck", "image_brief", "imageBrief", "_image_brief"))
    text += " " + " ".join(article.get("tags") or [])
    # 주제어(태그·부제)를 먼저 본다 — 편집 제목의 상투어('청구서', '문턱')가 표지 주제를
    # 서류 더미로 끌고 가지 않도록, 제목은 태그·부제에서 아무것도 못 찾았을 때만 쓴다.
    topic = " ".join(str(article.get(k, "")) for k in ("deck", "image_brief", "imageBrief", "_image_brief"))
    topic += " " + " ".join(article.get("tags") or [])
    cat = (article.get("category") or "economy").strip()
    seed = _seed_of(article.get("id") or text, cat)
    scenes = _pick(topic, SCENE_HINTS, _pick(text, SCENE_HINTS, [CAT_SCENE.get(cat, "square")]))
    motifs = _pick(topic, MOTIF_HINTS, _pick(text, MOTIF_HINTS, CAT_MOTIF.get(cat, ["coins"])))
    # hero 후보 — 기사 주제에 맞는 것부터, 주제에 맞는 게 없으면 카테고리 기본값
    cands = []
    for m in motifs:
        h = MOTIF_TO_HERO.get(m)
        if h and h not in cands:
            cands.append(h)
    if not cands:
        for m in CAT_MOTIF.get(cat, ["coins"]):
            h = MOTIF_TO_HERO.get(m)
            if h and h not in cands:
                cands.append(h)
    if not cands:
        cands = ["documents"]
    used = [a for a in (avoid or []) if a]
    used_topic = used[-4:]          # 주제 적합도를 양보하는 창(최근 4편)
    hero = next((h for h in cands if h not in used_topic), None)
    if hero is None:
        # 주제 후보가 전부 최근에 쓰였으면, 최근에 안 쓴 hero 로 돌려 구도가 겹치지 않게 한다
        rest = [h for h in HEROES if h not in used]
        hero = rest[seed % len(rest)] if rest else cands[0]
    # 서류 더미는 화면 인상이 가장 강해 한 번 나오면 '또 그 그림'으로 읽힌다.
    # 최근 8편 안에 서류 더미가 있었으면 다른 주제 정물로 돌린다.
    if hero == "documents" and "documents" in used:
        rest = [h for h in HEROES if h not in used and h != "documents"]
        if rest:
            hero = rest[seed % len(rest)]
    return {"scene": scenes[0], "motifs": motifs, "hero": hero, "seed": seed,
            "light": "left" if seed % 2 == 0 else "right"}


class Sheet:
    """종이 위에 그리는 캔버스 — 잉크 실루엣과 해칭을 얹는다."""

    def __init__(self, seed: int):
        self.rng = random.Random(seed)
        self.img = Image.new("RGB", (W * S, H * S), P["paper"])
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def flush(self):
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def poly(self, pts, color, a=255):
        self.d.polygon([_sc(x, y) for x, y in pts], fill=_alpha(color, a))

    def rect(self, x0, y0, x1, y1, color, a=255):
        self.d.rectangle(_box(x0, y0, x1, y1), fill=_alpha(color, a))

    def ellipse(self, x0, y0, x1, y1, color, a=255):
        self.d.ellipse(_box(x0, y0, x1, y1), fill=_alpha(color, a))

    def line(self, pts, color, width=1.0, a=255):
        self.d.line([_sc(x, y) for x, y in pts], fill=_alpha(color, a), width=max(1, int(round(width * S))))

    def gradient(self, y0, y1, top, bottom):
        """밴딩 없는 세로 그라디언트(1px 열을 늘려 붙인다)."""
        h = max(1, int((y1 - y0) * S))
        col = Image.new("RGB", (1, h))
        px = col.load()
        for i in range(h):
            px[0, i] = _mix(top, bottom, i / max(1, h - 1))
        col = col.resize((W * S, h), Image.BILINEAR)
        self.img.paste(col, (0, int(y0 * S)))
        self.flush()

    def blur(self, radius=1.0):
        self.img = self.img.filter(ImageFilter.GaussianBlur(radius * S / 2))
        self.flush()

    def soft(self, fn, radius=14.0):
        layer = Image.new("RGBA", self.img.size, (0, 0, 0, 0))
        fn(ImageDraw.Draw(layer))
        layer = layer.filter(ImageFilter.GaussianBlur(radius * S / 2))
        self.img = Image.alpha_composite(self.img.convert("RGBA"), layer).convert("RGB")
        self.flush()


def hatch(sh: Sheet, clip, color, gap=6.0, width=0.9, a=52, angle=42.0, jitter=0.5):
    """clip = (x0,y0,x1,y1) 안쪽에만 사선 해칭."""
    x0, y0, x1, y1 = clip
    w, h = max(1, int((x1 - x0) * S)), max(1, int((y1 - y0) * S))
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    rad = math.radians(angle)
    dx, dy = math.cos(rad), math.sin(rad)
    span = math.hypot(w, h)
    n = 0
    off = -span
    while off < span:
        cx, cy = w / 2 + dx * off, h / 2 + dy * off
        px, py = -dy, dx
        md.line([(cx - px * span / 2, cy - py * span / 2), (cx + px * span / 2, cy + py * span / 2)],
                fill=255, width=max(1, int(width * S)))
        off += max(1.0, gap * S) + sh.rng.uniform(-jitter, jitter) * S
        n += 1
    layer = Image.new("RGBA", (w, h), _alpha(color, 0))
    ImageDraw.Draw(layer).rectangle([0, 0, w, h], fill=_alpha(color, a))
    sh.img.paste(layer, (int(x0 * S), int(y0 * S)), mask)
    sh.flush()


# ---------------------------------------------------------------- 배경
def backdrop(sh: Sheet, plan: dict):
    """빛무리 + 바탕 얼룩 + 바닥."""
    rng = sh.rng
    light = plan["light"]
    gx = W * (0.40 if light == "left" else 0.60)
    sh.img.paste(Image.new("RGB", sh.img.size, P["paper_mid"]), (0, 0))
    sh.flush()

    def glow(d):
        d.ellipse(_box(gx - 900, H * 0.10 - 560, gx + 900, H * 0.92), fill=_alpha(P["paper_hi"], 210))
        d.ellipse(_box(gx - 640, H * 0.18 - 380, gx + 640, H * 0.95), fill=_alpha(P["paper_hi"], 150))
    sh.soft(glow, radius=110)

    # 위쪽 어둑한 띠 — 무게를 위에 싣는다
    def top(d):
        d.rectangle(_box(0, 0, W, H * 0.30), fill=_alpha(P["wash"], 90))
    sh.soft(top, radius=90)

    # 바닥 — 지평선 아래는 한 단계 어둡게
    floor_y = H * 0.76
    sh.gradient(floor_y, H, _mix(P["paper_low"], P["wash"], 0.25), _mix(P["wash"], P["ink"], 0.18))
    sh.line([(0, floor_y), (W, floor_y)], P["ink_3"], 1.6, 90)
    for i in range(120):
        yy = rng.uniform(floor_y + 6, H)
        x0 = rng.uniform(-60, W)
        sh.line([(x0, yy), (x0 + rng.uniform(60, 320), yy + rng.uniform(-1.5, 1.5))],
                _mix(P["ink"], P["paper_low"], 0.55), 0.8, rng.randint(12, 30))


def skyline(sh: Sheet, plan: dict, base_y: float):
    """뒤쪽 얇은 선 스카이라인 — 장면마다 다른 실루엣."""
    scene = plan["scene"]
    rng = sh.rng
    tone = _mix(P["ink_3"], P["paper_mid"], 0.18)

    if scene in ("square", "market"):
        x = -20
        while x < W * 0.62:
            w = rng.uniform(90, 200)
            h = rng.uniform(40, 120)
            sh.rect(x, base_y - h, x + w, base_y, _mix(tone, P["paper_mid"], 0.55), 150)
            sh.poly([(x - 8, base_y - h), (x + w * 0.5, base_y - h - h * 0.4), (x + w + 8, base_y - h)],
                    _mix(tone, P["paper_mid"], 0.5), 130)
            for c in range(int(w // 26)):
                sh.rect(x + 12 + c * 26, base_y - h * 0.7, x + 22 + c * 26, base_y - h * 0.5, tone, 80)
            x += w + rng.uniform(6, 24)
        # 기념탑
        mx = W * 0.30
        sh.rect(mx - 9, base_y - 250, mx + 9, base_y, tone, 190)
        sh.rect(mx - 16, base_y - 270, mx + 16, base_y - 250, tone, 190)
        sh.poly([(mx - 9, base_y - 250), (mx, base_y - 300), (mx + 9, base_y - 250)], tone, 190)
    elif scene == "port":
        for i in range(9):
            cx = W * (0.05 + i * 0.09)
            sh.rect(cx - 10, base_y - rng.uniform(70, 150), cx + 10, base_y, tone, 150)
        for cx in (W * 0.16, W * 0.44, W * 0.72):
            h = rng.uniform(180, 280)
            sh.line([(cx - 10, base_y), (cx - 10, base_y - h)], tone, 2.0, 170)
            sh.line([(cx + 10, base_y), (cx + 10, base_y - h)], tone, 2.0, 170)
            sh.line([(cx, base_y - h), (cx + 190, base_y - h - 22)], tone, 2.4, 180)
            sh.line([(cx - 12, base_y - h + 20), (cx + 12, base_y - h - 20)], tone, 1.0, 120)
        for i in range(6):  # 컨테이너 열
            sh.rect(W * (0.56 + i * 0.055), base_y - 70, W * (0.56 + i * 0.055) + 60, base_y, tone, 120)
    elif scene == "plant":
        for tx, th, tw in ((0.12, 210, 34), (0.22, 300, 26), (0.58, 260, 40), (0.88, 200, 30)):
            sh.rect(W * tx - tw / 2, base_y - th, W * tx + tw / 2, base_y, tone, 150)
        for tx, tw in ((0.36, 130), (0.48, 100), (0.72, 120)):
            sh.rect(W * tx - tw / 2, base_y - tw * 0.8, W * tx + tw / 2, base_y, tone, 130)
            sh.ellipse(W * tx - tw / 2, base_y - tw * 0.9, W * tx + tw / 2, base_y - tw * 0.7, tone, 120)
        for k in range(3):
            yy = base_y - 90 - k * 26
            sh.line([(0, yy), (W, yy - 12)], tone, 3.0, 90)
    elif scene == "grid":
        for i, ph in enumerate((300, 250, 320, 270)):
            cx = W * (0.10 + i * 0.26)
            h = ph
            sh.line([(cx - h * 0.13, base_y), (cx, base_y - h)], tone, 2.2, 160)
            sh.line([(cx + h * 0.13, base_y), (cx, base_y - h)], tone, 2.2, 160)
            for k in range(1, 5):
                yy = base_y - h * k / 5
                half = h * 0.13 * (1 - k / 5)
                sh.line([(cx - half, yy), (cx + half, yy)], tone, 1.4, 140)
            sh.line([(cx - h * 0.22, base_y - h * 0.7), (cx + h * 0.22, base_y - h * 0.7)], tone, 2.2, 160)
            sh.line([(cx - h * 0.22, base_y - h * 0.7), (W * (i + 1) * 0.24, base_y - h * 0.7 + 40)], tone, 0.9, 70)
    elif scene == "city":
        x = -20
        while x < W:
            w = rng.uniform(60, 150)
            h = rng.uniform(150, 380)
            sh.rect(x, base_y - h, x + w, base_y, _mix(tone, P["paper_mid"], 0.45), 130)
            for r in range(int(h // 34)):
                for c in range(max(1, int(w // 24))):
                    if rng.random() < 0.4:
                        sh.rect(x + 8 + c * 24, base_y - h + 10 + r * 34, x + 16 + c * 24,
                                base_y - h + 20 + r * 34, tone, 60)
            x += w + rng.uniform(8, 26)
    elif scene == "lab":
        for i in range(3):
            sy = base_y - 60 - i * 70
            sh.line([(0, sy), (W * 0.55, sy)], tone, 2.0, 120)
            for k in range(7):
                bx = W * (0.03 + k * 0.07)
                sh.rect(bx, sy - 46, bx + 22, sy, tone, 110)
        sh.rect(W * 0.60, base_y - 300, W * 0.98, base_y - 40, tone, 60)
        for k in range(1, 4):
            sh.line([(W * 0.60 + (W * 0.38) * k / 4, base_y - 300), (W * 0.60 + (W * 0.38) * k / 4, base_y - 40)],
                    tone, 2.0, 90)
    elif scene == "stage":
        for gx in (0.18, 0.42, 0.64, 0.86):
            def beam(d, gx=gx):
                d.polygon([_sc(W * gx - 16, -30), _sc(W * gx + 16, -30),
                           _sc(W * gx + 150, base_y + 60), _sc(W * gx - 150, base_y + 60)],
                          fill=_alpha(P["paper_hi"], 90))
            sh.soft(beam, radius=22)
        for i in range(6):
            cx = W * (0.06 + i * 0.16)
            sh.rect(cx - 26, base_y - 90, cx + 26, base_y, tone, 110)


# ---------------------------------------------------------------- 정물(잉크 실루엣)
def sheet_stack(sh: Sheet, x, base_y, w, n=11, height=520, rot=-2.0):
    """큰 서류·봉투 더미. 봉투 입구(V자)와 테이프, 가장자리 하이라이트."""
    rng = sh.rng
    y = base_y
    dh_total = height / n
    for i in range(n):
        dh = dh_total * rng.uniform(0.82, 1.18)
        t = rot + rng.uniform(-1.2, 1.2)
        dx = rng.uniform(-w * 0.03, w * 0.03)
        x0 = x + dx
        x1 = x0 + w
        top_ink = _mix(P["ink_2"], P["ink"], rng.uniform(0, 0.5))
        side_ink = _mix(P["ink"], (0, 0, 0), 0.25)
        # 윗면(봉투) — 살짝 기울어진 사각형
        sh.poly([(x0, y - dh), (x1 + t * 0.6, y - dh - t * 0.3), (x1 + t * 0.6, y - t * 0.3), (x0, y)], top_ink)
        # 앞면(두께)
        sh.poly([(x0, y), (x1 + t, y - t * 0.5), (x1 + t + 6, y + dh * 0.42), (x0 + 6, y + dh * 0.42)], side_ink)
        # 봉투 V자 접힘
        vy = y - dh * 0.55
        sh.line([(x0 + w * 0.08, vy - dh * 0.18), (x0 + w * 0.5, vy + dh * 0.16)], _mix(P["ink"], P["paper_low"], 0.35), 1.2, 150)
        sh.line([(x1 - w * 0.08, vy - dh * 0.24), (x0 + w * 0.5, vy + dh * 0.16)], _mix(P["ink"], P["paper_low"], 0.35), 1.2, 150)
        # 테이프/봉인
        if rng.random() > 0.45:
            sx = x0 + w * rng.uniform(0.22, 0.62)
            sh.poly([(sx, y - dh * 0.62), (sx + w * 0.10, y - dh * 0.66), (sx + w * 0.10, y - dh * 0.44),
                     (sx, y - dh * 0.40)], P["brass"], 200)
        # 윗 모서리 빛
        sh.line([(x0, y - dh), (x1 + t, y - dh - t * 0.5)], P["paper_hi"], 1.6, 190)
        y -= dh
    # 오른쪽 면 그늘 — 블록에 부피를 준다
    sh.poly([(x + w * 0.90, base_y - height * 0.99), (x + w, base_y - height * 0.94),
             (x + w, base_y), (x + w * 0.90, base_y)], P["ink"], 90)
    hatch(sh, (x, base_y - height * 0.95, x + w * 0.30, base_y), P["ink"], gap=7, a=38, angle=62)
    hatch(sh, (x + w * 0.62, base_y - height * 0.9, x + w, base_y - 20), P["ink"], gap=9, a=30, angle=24)


def coin_pile(sh: Sheet, x, base_y, w, count=9):
    rng = sh.rng
    for i in range(count):
        y = base_y - i * w * 0.13
        sh.ellipse(x - w / 2, y - w * 0.30, x + w / 2, y + w * 0.02,
                   _mix(P["ink"], P["brass"], 0.55))
        sh.ellipse(x - w / 2, y - w * 0.34, x + w / 2, y - w * 0.02,
                   _mix(P["brass"], P["ink"], 0.45))
        sh.line([(x - w * 0.30, y - w * 0.22), (x + w * 0.10, y - w * 0.26)], P["brass_hi"], 2.0, 170)
    for i in range(5):
        cx = x + rng.uniform(-w * 1.4, w * 1.4)
        cy = base_y + rng.uniform(w * 0.18, w * 0.7)
        sh.ellipse(cx - w * 0.34, cy - w * 0.14, cx + w * 0.34, cy + w * 0.10, _mix(P["ink"], P["brass"], 0.5))


def open_ledger(sh: Sheet, cx, base_y, w, h=190):
    """받침 위에 펼친 장부 — 종이 밝은 면이 화면의 두 번째 초점."""
    page = _mix(P["paper_hi"], P["paper"], 0.35)
    edge = _mix(P["paper_low"], P["ink"], 0.15)
    sh.poly([(cx - w / 2, base_y - h * 0.18), (cx, base_y - h * 0.45), (cx, base_y - h * 0.05),
             (cx - w / 2, base_y + h * 0.18)], page)
    sh.poly([(cx, base_y - h * 0.45), (cx + w / 2, base_y - h * 0.18), (cx + w / 2, base_y + h * 0.18),
             (cx, base_y - h * 0.05)], page)
    sh.poly([(cx - w / 2, base_y + h * 0.18), (cx, base_y - h * 0.05), (cx, base_y + h * 0.04),
             (cx - w / 2, base_y + h * 0.28)], edge)
    sh.poly([(cx, base_y - h * 0.05), (cx + w / 2, base_y + h * 0.18), (cx + w / 2, base_y + h * 0.28),
             (cx, base_y + h * 0.04)], edge)
    rng = sh.rng
    for side in (0, 1):
        for i in range(6):
            t0 = 0.16 + i * 0.05
            p0 = (cx - w / 2 + w * 0.10, base_y - h * 0.10 + h * t0 * 0.5) if side == 0 else \
                 (cx + w * 0.06, base_y - h * 0.36 + h * t0 * 0.5)
            p1 = (cx - w * 0.06, base_y - h * 0.40 + h * t0 * 0.35) if side == 0 else \
                 (cx + w / 2 - w * 0.08, base_y - h * 0.06 + h * t0 * 0.5)
            sh.line([p0, p1], _mix(P["ink"], page, 0.62), 0.9, rng.randint(40, 70))
    sh.line([(cx, base_y - h * 0.45), (cx, base_y - h * 0.05)], edge, 2.0, 150)


def drum(sh: Sheet, x, base_y, w, h):
    """원료 드럼 — 원통 실루엣과 띠."""
    sh.rect(x - w / 2, base_y - h, x + w / 2, base_y, _mix(P["ink_2"], P["rust"], 0.25))
    sh.ellipse(x - w / 2, base_y - h - w * 0.13, x + w / 2, base_y - h + w * 0.13,
               _mix(P["ink"], P["rust"], 0.35))
    for k in (0.22, 0.56, 0.88):
        sh.line([(x - w / 2, base_y - h + h * k), (x + w / 2, base_y - h + h * k)], P["ink"], 3.0, 200)
    sh.rect(x - w / 2, base_y - h, x - w * 0.22, base_y, P["brass"], 26)
    hatch(sh, (x - w * 0.1, base_y - h, x + w / 2, base_y), P["ink"], gap=8, a=36, angle=70)


def container_box(sh: Sheet, x, base_y, w, h):
    """컨테이너 한 단 — 옆면 리브와 밝은 윗면(원근)."""
    body = _mix(P["ink_2"], P["rust"], 0.18)
    top = _mix(body, P["brass"], 0.35)
    sh.poly([(x - w / 2, base_y - h), (x + w / 2, base_y - h),
             (x + w / 2 - w * 0.10, base_y - h * 0.86), (x - w / 2 - w * 0.10, base_y - h * 0.86)], top, 245)
    sh.poly([(x - w / 2, base_y - h), (x - w / 2 - w * 0.10, base_y - h * 0.86),
             (x - w / 2 - w * 0.10, base_y - h * 0.04), (x - w / 2, base_y)], _mix(body, P["ink"], 0.25))
    sh.rect(x - w / 2, base_y - h, x + w / 2, base_y, body)
    for k in range(1, 7):
        sh.line([(x - w / 2 + w * k / 7, base_y - h), (x - w / 2 + w * k / 7, base_y)],
                _mix(body, P["ink"], 0.35), 1.6, 170)
    sh.line([(x - w / 2, base_y - h), (x + w / 2, base_y - h)], P["brass_hi"], 1.6, 150)
    hatch(sh, (x - w / 2, base_y - h * 0.95, x + w * 0.05, base_y), P["ink"], gap=8, a=30, angle=64)


def microchip(sh: Sheet, x, base_y, w):
    tone = _mix(P["ink"], P["ink_2"], 0.5)
    sh.poly([(x - w / 2, base_y), (x - w * 0.34, base_y - w * 0.30), (x + w * 0.34, base_y - w * 0.30),
             (x + w / 2, base_y)], tone)
    sh.poly([(x - w * 0.34, base_y - w * 0.30), (x - w * 0.16, base_y - w * 0.52),
             (x + w * 0.52, base_y - w * 0.52), (x + w * 0.34, base_y - w * 0.30)], _mix(tone, P["ochre"], 0.25))
    for i in range(18):
        px = x - w / 2 + w * (i + 0.5) / 18
        sh.line([(px, base_y), (px, base_y + 22)], P["brass"], 2.0, 210)
    for i in range(1, 4):
        sh.line([(x - w * 0.34 + w * 0.68 * i / 4, base_y - w * 0.30),
                 (x - w * 0.16 + w * 0.68 * i / 4, base_y - w * 0.52)], P["paper_low"], 1.0, 90)
    sh.line([(x - w * 0.34, base_y - w * 0.30), (x - w * 0.16, base_y - w * 0.52)], P["brass_hi"], 2.0, 180)


def vial(sh: Sheet, x, base_y, w, h):
    sh.rect(x - w / 2, base_y - h, x + w / 2, base_y, _mix(P["paper_hi"], P["ink"], 0.35), 220)
    sh.rect(x - w / 2, base_y - h * 0.55, x + w / 2, base_y, _mix(P["ink_2"], P["ochre"], 0.45), 235)
    sh.rect(x - w * 0.30, base_y - h * 1.16, x + w * 0.30, base_y - h, P["ink"], 245)
    sh.line([(x - w * 0.34, base_y - h * 0.9), (x - w * 0.34, base_y - h * 0.1)], P["paper_hi"], 2.2, 180)
    hatch(sh, (x - w / 2, base_y - h * 0.5, x + w / 2, base_y), P["ink"], gap=6, a=30, angle=70)


def house_shape(sh: Sheet, x, base_y, w):
    """주택 정물 — 낮은 고전 파사드 한 채(지붕·3창·문)."""
    body = _mix(P["ink"], P["rust"], 0.16)
    sh.rect(x - w * 0.44, base_y - w * 0.62, x + w * 0.44, base_y, body)
    sh.poly([(x - w * 0.54, base_y - w * 0.60), (x, base_y - w * 0.98), (x + w * 0.54, base_y - w * 0.60)],
            _mix(body, P["ink"], 0.35))
    sh.poly([(x - w * 0.54, base_y - w * 0.60), (x, base_y - w * 0.98), (x + w * 0.10, base_y - w * 0.95)],
            _mix(body, P["brass"], 0.30), 200)
    sh.rect(x - w * 0.46, base_y - w * 0.64, x + w * 0.46, base_y - w * 0.62, P["brass"], 150)
    # 창 3개 + 문
    for i in range(3):
        wx = x - w * 0.34 + i * w * 0.26
        sh.rect(wx, base_y - w * 0.46, wx + w * 0.14, base_y - w * 0.24, _mix(P["brass"], P["ink"], 0.35), 210)
        sh.line([(wx + w * 0.07, base_y - w * 0.46), (wx + w * 0.07, base_y - w * 0.24)], P["ink"], 1.2, 190)
    sh.rect(x - w * 0.08, base_y - w * 0.30, x + w * 0.08, base_y, _mix(body, P["ink"], 0.45), 240)
    sh.line([(x - w * 0.44, base_y - w * 0.62), (x + w * 0.44, base_y - w * 0.62)], P["brass_hi"], 1.4, 130)
    hatch(sh, (x - w * 0.44, base_y - w * 0.60, x + w * 0.44, base_y), P["ink"], gap=9, a=26, angle=70)


def pylon_shape(sh: Sheet, x, base_y, h):
    tone = P["ink"]
    sh.line([(x - h * 0.16, base_y), (x, base_y - h)], tone, 5.0, 235)
    sh.line([(x + h * 0.16, base_y), (x, base_y - h)], tone, 5.0, 235)
    for k in range(1, 6):
        t = k / 6
        yy = base_y - h * t
        half = h * 0.16 * (1 - t)
        sh.line([(x - half, yy), (x + half, yy)], tone, 2.6, 220)
        sh.line([(x - half, yy), (x + half, yy - h * 0.07)], tone, 1.4, 160)
    for k in (0.62, 0.80):
        yy = base_y - h * k
        sh.line([(x - h * 0.30, yy), (x + h * 0.30, yy)], tone, 4.0, 230)
    sh.line([(x - h * 0.30, base_y - h * 0.62), (x - W * 0.55, base_y - h * 0.62 + 80)], tone, 1.2, 90)
    sh.line([(x + h * 0.30, base_y - h * 0.80), (x + W * 0.45, base_y - h * 0.80 - 60)], tone, 1.2, 90)


def stage_light(sh: Sheet, x, base_y, w):
    """무대 조명기 — 원뿔 빛과 렌즈."""
    def cone(d):
        d.polygon([_sc(x - w * 0.18, base_y - w * 1.5), _sc(x + w * 0.18, base_y - w * 1.5),
                   _sc(x + w * 1.5, base_y), _sc(x - w * 1.5, base_y)], fill=_alpha(P["paper_hi"], 120))
    sh.soft(cone, radius=26)
    sh.rect(x - w * 0.34, base_y - w * 1.75, x + w * 0.34, base_y - w * 1.35, P["ink"])
    sh.ellipse(x - w * 0.26, base_y - w * 1.62, x + w * 0.26, base_y - w * 1.42, P["brass"], 210)
    sh.poly([(x - w * 0.34, base_y - w * 1.5), (x + w * 0.34, base_y - w * 1.5),
             (x + w * 0.46, base_y - w * 1.35), (x - w * 0.46, base_y - w * 1.35)], P["ink_2"])


# ---------------------------------------------------------------- 조립
def compose(sh: Sheet, plan: dict):
    """앞자리 주 정물(hero) + 오른쪽 보조 정물 + 스카이라인.

    hero 는 기사 주제에 따라 서류 더미·동전·원료 드럼·컨테이너·칩·바이알·집·송전탑·무대
    중에서 고른다(예전처럼 모든 기사가 서류 더미 하나로 고정되지 않는다).
    """
    rng = sh.rng
    hero = hero_for(plan)
    motifs = plan["motifs"]
    backdrop(sh, plan)
    floor_y = H * 0.76
    skyline(sh, plan, floor_y + 4)

    cx = W * 0.30                                  # 주 정물 중심
    tilt = -2.0 if plan["light"] == "left" else 2.0

    if hero == "documents":
        sheet_stack(sh, W * 0.045, H * 0.99, W * 0.36, n=rng.randint(10, 13), height=H * 0.86, rot=tilt)
        top_y = H * 0.99 - H * 0.86
        mx = W * 0.045 + W * 0.36 + W * 0.055
        if "coins" in motifs:
            coin_pile(sh, mx, H * 0.93, W * 0.028, count=7)
        if "vial" in motifs:
            vial(sh, mx + W * 0.02, H * 0.945, W * 0.040, H * 0.22)
        if "chip" in motifs:
            microchip(sh, mx + W * 0.03, H * 0.945, W * 0.16)
    elif hero == "coins":
        coin_pile(sh, cx, H * 0.94, W * 0.120, count=17)
        coin_pile(sh, cx + W * 0.20, H * 0.965, W * 0.070, count=9)
        if "documents" in motifs:
            sheet_stack(sh, W * 0.02, H * 0.99, W * 0.17, n=6, height=H * 0.30, rot=tilt)
    elif hero == "barrel":
        drum(sh, cx - W * 0.075, H * 0.945, W * 0.135, H * 0.44)
        drum(sh, cx + W * 0.085, H * 0.965, W * 0.105, H * 0.31)
        drum(sh, cx + W * 0.010, H * 0.995, W * 0.090, H * 0.20)
    elif hero == "container":
        container_box(sh, cx, H * 0.960, W * 0.34, H * 0.16)
        container_box(sh, cx + W * 0.015, H * 0.800, W * 0.27, H * 0.13)
        container_box(sh, cx - W * 0.130, H * 0.995, W * 0.13, H * 0.08)
    elif hero == "chip":
        microchip(sh, cx, H * 0.955, W * 0.40)
        if "container" in motifs:
            container_box(sh, W * 0.02, H * 0.99, W * 0.16, H * 0.10)
    elif hero == "vial":
        vial(sh, cx - W * 0.070, H * 0.950, W * 0.085, H * 0.44)
        vial(sh, cx + W * 0.045, H * 0.958, W * 0.065, H * 0.32)
        vial(sh, cx + W * 0.135, H * 0.985, W * 0.048, H * 0.20)
    elif hero == "house":
        house_shape(sh, cx, H * 0.950, W * 0.42)
        if "coins" in motifs:
            coin_pile(sh, W * 0.035, H * 0.965, W * 0.050, count=8)
    elif hero == "pylon":
        pylon_shape(sh, cx, H * 0.960, H * 0.66)
        pylon_shape(sh, cx + W * 0.20, H * 0.945, H * 0.44)
        if "house" in motifs:
            house_shape(sh, W * 0.045, H * 0.985, W * 0.17)
    elif hero == "stage":
        stage_light(sh, cx, H * 0.97, W * 0.30)
        stage_light(sh, cx + W * 0.26, H * 0.99, W * 0.20)
    else:  # 알 수 없는 값 — 예전 기본값
        sheet_stack(sh, W * 0.045, H * 0.99, W * 0.36, n=11, height=H * 0.86, rot=tilt)

    # 오른쪽 — 서류·동전 hero 일 때만 '펼친 장부'를 둔다. 다른 hero 는 낮은 석축과
    # 보조 소품만 두어 화면 인상이 서류 더미와 겹치지 않게 한다.
    if hero in ("documents", "coins"):
        ledger_cx = W * 0.80
        sh.rect(W * 0.60, H * 0.875, W * 1.02, H, _mix(P["ink"], P["ink_2"], 0.4), 235)
        sh.rect(W * 0.60, H * 0.875, W * 1.02, H * 0.890, _mix(P["brass"], P["ink"], 0.35), 200)
        open_ledger(sh, ledger_cx, H * 0.872, W * 0.36, h=H * 0.22)
        sh.rect(W * 0.645, H * 0.915, W * 0.682, H * 0.972, P["ink"], 245)
        sh.ellipse(W * 0.645, H * 0.902, W * 0.682, H * 0.932, _mix(P["ink"], P["brass"], 0.3))
        sh.line([(W * 0.668, H * 0.915), (W * 0.716, H * 0.81)], P["paper_hi"], 2.2, 220)
    else:
        sh.rect(W * 0.62, H * 0.930, W * 1.02, H, _mix(P["ink"], P["ink_2"], 0.45), 225)
        sh.rect(W * 0.62, H * 0.930, W * 1.02, H * 0.945, _mix(P["brass"], P["ink"], 0.4), 180)
        prop = next((m for m in motifs if MOTIF_TO_HERO.get(m) != hero), "")
        if prop == "documents":
            sheet_stack(sh, W * 0.70, H * 0.930, W * 0.16, n=5, height=H * 0.14, rot=1.5)
        elif prop == "coin" or prop == "coins":
            coin_pile(sh, W * 0.80, H * 0.912, W * 0.030, count=6)
        elif prop == "barrel":
            drum(sh, W * 0.80, H * 0.928, W * 0.070, H * 0.16)
        elif prop == "container":
            container_box(sh, W * 0.80, H * 0.928, W * 0.16, H * 0.07)
        elif prop == "chip":
            microchip(sh, W * 0.79, H * 0.928, W * 0.13)
        elif prop == "vial":
            vial(sh, W * 0.78, H * 0.928, W * 0.030, H * 0.13)
        elif prop == "house":
            house_shape(sh, W * 0.79, H * 0.928, W * 0.13)
        elif prop == "pylon":
            pylon_shape(sh, W * 0.80, H * 0.928, H * 0.20)

    # 바닥 접지 그림자 — 정물이 떠 보이지 않게
    def shadow(d):
        d.ellipse(_box(W * 0.06, H * 0.93, W * 0.56, H * 1.03), fill=_alpha(P["ink"], 90))
        d.ellipse(_box(W * 0.62, H * 0.93, W * 1.03, H * 1.02), fill=_alpha(P["ink"], 80))
    sh.soft(shadow, radius=18)

    # 판화 지면의 테두리 — 얇은 두 줄 액자선
    sh.rect(26, 26, W - 26, H - 26, P["ink"], 0)
    sh.d.rectangle([_box(26, 26, W - 26, H - 26)[0], _box(26, 26, W - 26, H - 26)[1],
                    _box(26, 26, W - 26, H - 26)[2], _box(26, 26, W - 26, H - 26)[3]],
                   outline=_alpha(P["ink"], 120), width=max(1, int(1.4 * S)))
    sh.d.rectangle([_box(40, 40, W - 40, H - 40)[0], _box(40, 40, W - 40, H - 40)[1],
                    _box(40, 40, W - 40, H - 40)[2], _box(40, 40, W - 40, H - 40)[3]],
                   outline=_alpha(P["ink"], 70), width=max(1, int(0.8 * S)))


def finish(sh: Sheet):
    img = ImageEnhance.Contrast(sh.img).enhance(1.06)
    img = ImageEnhance.Color(img).enhance(0.78)
    sh.img = img
    # 안료 얼룩 + 종이결
    rng = sh.rng
    base = Image.new("L", (W * S, H * S), 128)
    for size, amp in ((22, 0.85), (58, 0.55), (150, 0.35)):
        w, h = max(2, (W * S) // size), max(2, (H * S) // size)
        n = Image.new("L", (w, h))
        n.putdata([128 + int(rng.gauss(0, 24)) for _ in range(w * h)])
        base = ImageChops.blend(base, n.resize((W * S, H * S), Image.BICUBIC), amp)
    base = base.filter(ImageFilter.GaussianBlur(1.0 * S))
    sh.img = ImageChops.blend(sh.img, ImageChops.overlay(sh.img, base.convert("RGB")), 0.28)
    # 그라디언트 밴딩을 깨는 미세 디더 + 필름 그레인
    w, h = W * S, H * S
    dither = Image.new("L", (w // 3, h // 3))
    dither.putdata([128 + int(rng.gauss(0, 9)) for _ in range((w // 3) * (h // 3))])
    dither = dither.resize((w, h), Image.BILINEAR).convert("RGB")
    sh.img = ImageChops.blend(sh.img, ImageChops.overlay(sh.img, dither), 0.16)
    # 비네트
    mw, mh = 120, 68
    mask = Image.new("L", (mw, mh))
    mp = mask.load()
    for y in range(mh):
        for x in range(mw):
            r = math.hypot((x - mw / 2) / (mw / 2), (y - mh / 2) / (mh / 2)) / 1.32
            mp[x, y] = int(max(0, min(255, 255 * (1 - 0.55 * max(0.0, r - 0.34) ** 1.3 * 1.7))))
    mask = mask.resize((W * S, H * S), Image.BICUBIC)
    sh.img = Image.composite(sh.img, Image.new("RGB", sh.img.size, (26, 22, 16)), mask)
    sh.img = sh.img.resize((W, H), Image.LANCZOS)


def render(out_path: str, article: dict, avoid=None) -> str | None:
    if not _PIL_OK:
        return None
    plan = decide(article, avoid=avoid)
    sh = Sheet(plan["seed"])
    try:
        compose(sh, plan)
        finish(sh)
    except Exception as exc:  # noqa: BLE001
        print(f"  ! 일러스트 렌더 실패: {exc}")
        return None
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    sh.img.save(out_path, "JPEG", quality=90, optimize=True)
    return out_path


# ---------------------------------------------------------------- CLI
DEMO = {
    "economy": ("금리 3.25% 동결, 가계 이자 부담이 갈리는 지점", ["금리", "가계부채", "은행"]),
    "trade": ("해상운임 12% 반등 — 컨테이너선 공급 조정의 청구서", ["운임", "컨테이너", "수출"]),
    "ai": ("AI 데이터센터 2.4GW — 전력 계약이 먼저다", ["AI", "데이터센터", "반도체"]),
    "fire": ("소방시설 기준에 빠진 한 줄 — 대피 시간 8분", ["소방", "안전", "법"]),
    "world": ("관세 25%의 세 번째 경고 — EU 철강 몫", ["관세", "무역", "철강"]),
    "property": ("전세 3억 시대 — 청약과 세금이 갈라놓은 문턱", ["부동산", "전세", "세금"]),
    "energy": ("원전 6기 재가동 — 전기요금에 닿는 데 5년", ["전력", "원전", "에너지"]),
    "health": ("비만치료제 급여 3년 — 환자 몫은 12만원", ["백신", "치료", "건강"]),
    "culture": ("앨범 300만 장과 콘서트 12회 — 팬덤이 낸 숫자", ["K팝", "앨범", "콘서트"]),
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--id")
    ap.add_argument("--title", default="")
    ap.add_argument("--tags", default="")
    ap.add_argument("--category", default="economy")
    ap.add_argument("--out", default="")
    ap.add_argument("--test", default="")
    args = ap.parse_args()
    root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    if args.test:
        out_dir = os.path.join(root, "scratch-art")
        os.makedirs(out_dir, exist_ok=True)
        for c, (title, tags) in DEMO.items():
            art = {"id": f"{c}-demo", "category": c, "title": title, "tags": tags, "deck": ""}
            print(f"{c:9s} → {render(os.path.join(out_dir, f'art-{c}.jpg'), art)}")
        return 0
    if args.id:
        arts = json.load(open(os.path.join(root, "data", "articles.json"), encoding="utf-8"))
        art = next((a for a in arts if a.get("id") == args.id), None)
        if not art:
            print("기사를 찾지 못했습니다:", args.id)
            return 1
        out = args.out or os.path.join(root, "assets", "img", "articles", f"{args.id}.jpg")
        print(render(out, art))
        return 0
    art = {"id": "cli", "category": args.category, "title": args.title,
           "tags": [t for t in args.tags.split(",") if t], "deck": ""}
    print(render(args.out or os.path.join(root, "scratch-art", "cli.jpg"), art))
    return 0


if __name__ == "__main__":
    sys.exit(main())
