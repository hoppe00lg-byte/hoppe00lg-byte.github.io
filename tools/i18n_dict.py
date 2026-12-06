#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""화면 문자열 사전(data/i18n/{lang}.json)을 만듭니다.

  python3 tools/i18n_dict.py            # 세 언어 모두(새 문장만 기계번역)
  python3 tools/i18n_dict.py --lang en  # 한 언어만

재료
  tools/i18n_ui_strings.json  ← tools/i18n_extract.py 가 실제 화면에서 모은 문장
  data/i18n/overrides.json    ← 손으로 다듬은 고정 번역(항상 우선)
  data/i18n/fixes.json        ← 기계번역에서 자주 틀리는 표현 교정
"""
import json, os, sys, re, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n_core as C

ROOT = C.ROOT
UI_STRINGS = os.path.join(ROOT, "tools", "i18n_ui_strings.json")
OVERRIDES = os.path.join(ROOT, "data", "i18n", "overrides.json")
FIXES = os.path.join(ROOT, "data", "i18n", "fixes.json")
OUT_DIR = os.path.join(ROOT, "data", "i18n")

HANGUL = re.compile(r"[가-힣]")
DATE_KO = re.compile(r"^\d{4}년 \d{1,2}월 \d{1,2}일( \S+요일)?$")
NUM_ONLY = re.compile(r"^[\s\d.,%+\-–~()/:·]+$")


def article_content_strings():
    """기사 데이터가 직접 담는 문자열(제목·요약·본문 문단·태그·출처)은 사전에서 뺍니다.
    기사 페이지의 머리말·안내 문구(funnel·뉴스레터·목차)는 사전에 남깁니다."""
    path = os.path.join(ROOT, "data", "articles.json")
    out = set()
    with open(path, encoding="utf-8") as f:
        arts = json.load(f)

    def norm(s):
        return re.sub(r"\s+", " ", s).strip()

    for a in arts:
        for k in ("title", "deck", "author", "authorRole", "disclaimer", "subtitle"):
            if isinstance(a.get(k), str):
                out.add(norm(a[k]))
        for s in (a.get("summary") or []):
            if isinstance(s, str):
                out.add(norm(s))
        for line in (a.get("body") or "").split("\n"):
            t = line.strip()
            if not t:
                continue
            out.add(norm(t))
            out.add(norm(re.sub(r"^(#{2,3}\s+|>\s?|[-*]\s+|\d+\.\s+)", "", t)))
            for chunk in re.split(r"(?<=[.!?])\s+", t):
                out.add(norm(chunk))
        for src in (a.get("sources") or []):
            if isinstance(src, dict):
                for k in ("name", "note"):
                    if isinstance(src.get(k), str):
                        out.add(norm(src[k]))
    return out


def jsonld_strings():
    """한국어 원본 페이지의 구조화 데이터(<script type="application/ld+json">) 안 문자열.
    마크업 치환은 script 안을 건너뛰므로 검색엔진·리치 결과가 읽는 이름·설명이
    언어 페이지에 한국어로 남습니다. 여기서 같이 모아 기계번역해 두고,
    tools/i18n_pages.py 의 localize_json_ld 가 사전으로 바꿉니다."""
    out = []
    seen = set()

    def walk(node, add):
        if isinstance(node, dict):
            for v in node.values():
                walk(v, add)
        elif isinstance(node, list):
            for v in node:
                walk(v, add)
        elif isinstance(node, str):
            add(node)

    for name in sorted(os.listdir(ROOT)):
        if not name.endswith(".html"):
            continue
        try:
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                src = f.read()
        except OSError:
            continue
        if "ld+json" not in src:
            continue
        for m in re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', src, re.S):
            try:
                doc = json.loads(m.group(1))
            except Exception:
                continue

            def add(s):
                key = re.sub(r"\s+", " ", s).strip()
                if not key or not HANGUL.search(key) or len(key) > 1200 or key in seen:
                    return
                seen.add(key)
                out.append(key)

            walk(doc, add)
    return out


def static_page_strings():
    """원본 HTML 에서 화면에 보이는 한국어를 직접 모읍니다.

    tools/i18n_ui_strings.json 은 렌더링 추출기를 따로 돌릴 때만 갱신되어,
    추출 뒤에 원본 페이지에 새로 붙인 정적 섹션(예: 2026-12-04 홈 B2B DESK)은
    사전에서 빠지고 그대로 한국어로 남았습니다. 그래서 빌드 때마다 원본을 훑어
    새 문장이 자동으로 사전에 들어가게 합니다.
    """
    from html.parser import HTMLParser
    try:
        import i18n_pages  # 같은 목록을 쓰기 위해 (순환 임포트 없음)
        pages = list(i18n_pages.PAGE_FILES)
        attrs = set(i18n_pages.TR_ATTRS)
    except Exception:
        pages = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".html")]
        attrs = {"placeholder", "aria-label", "title", "alt"}
    skip_tags = {"script", "style", "noscript", "code", "textarea"}
    out = []

    class P(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            # (태그, 이 안은 건너뛸지) — script/style 과 data-ib-block 요소 내용은
            # translate_markup 이 아니라 replace_blocks 가 통째로 바꿉니다.
            self.stack = []

        def _skip(self):
            return any(b for _, b in self.stack)

        def handle_starttag(self, tag, attrs_list):
            blocked = (self._skip() or tag in skip_tags
                       or any(k == "data-ib-block" for k, _ in attrs_list))
            self.stack.append((tag, blocked))
            if blocked:
                return
            for k, v in attrs_list:
                if k in attrs and v and HANGUL.search(v):
                    t = re.sub(r"\s+", " ", v).strip()
                    if t:
                        out.append(t)

        def handle_startendtag(self, tag, attrs_list):
            if self._skip() or tag in skip_tags:
                return
            for k, v in attrs_list:
                if k in attrs and v and HANGUL.search(v):
                    t = re.sub(r"\s+", " ", v).strip()
                    if t:
                        out.append(t)

        def handle_endtag(self, tag):
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag:
                    del self.stack[i:]
                    return

        def handle_data(self, data):
            if self._skip() or not HANGUL.search(data):
                return
            t = re.sub(r"\s+", " ", data).strip()
            if t:
                out.append(t)

    for name in pages:
        path = os.path.join(ROOT, name)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                P().feed(f.read())
    return out


def load_sources():
    with open(UI_STRINGS, encoding="utf-8") as f:
        ui = json.load(f)
    art_strings = article_content_strings()
    texts = []
    seen = set()

    def add(t):
        key = re.sub(r"\s+", " ", t).strip()
        if key in art_strings or t in art_strings:
            return  # 기사 본문·제목은 articles.{lang}.json 이 담당
        if not HANGUL.search(t) or NUM_ONLY.match(t):
            return
        if len(t) > 1200:
            return
        if t in seen:
            return
        seen.add(t)
        texts.append(t)

    for rec in ui:
        add(rec["text"])
    for t in static_page_strings():
        add(t)
    for t in jsonld_strings():
        if t in art_strings or t in seen:
            continue
        seen.add(t)
        texts.append(t)
    return texts


RUN_RE = re.compile(r"[가-힣]+(?:\s?[가-힣]+)*")


def repair_hangul(text, strings, over, lang):
    """번역 결과에 한글이 남아 있으면 사전에서 그 조각만 다시 바꿔 끼웁니다.
    (예: 'Average for December 2025 대비 +309 USD' → '…: +309 USD')"""
    if not text or not HANGUL.search(text):
        return text
    idx = {"en": 0, "zh": 1, "ja": 2}[lang]

    def repl(m):
        frag = m.group(0)
        v = strings.get(frag) or strings.get(frag.replace(" ", ""))
        if v is None and frag in over:
            v = over[frag][idx]
        return v if v else frag

    return RUN_RE.sub(repl, text)


def over_and_mt(over, todo, trans, lang):
    idx = {"en": 0, "zh": 1, "ja": 2}[lang]
    out = {}
    for t, v in zip(todo, trans):
        out[t] = v or t
    for k, v in over.items():
        out[k] = v[idx]
    return out


def build(langs=None, no_mt=False):
    """언어별 사전을 만듭니다(새 문장만 기계번역). build.py 가 부릅니다."""
    if no_mt:
        os.environ["IB_MT"] = "off"
    langs = langs or list(C.LANGS)
    with open(OVERRIDES, encoding="utf-8") as f:
        ov = json.load(f)
    over = ov["strings"]
    patterns = ov.get("patterns", [])
    fixes = {}
    if os.path.exists(FIXES):
        with open(FIXES, encoding="utf-8") as f:
            fixes = json.load(f)

    texts = load_sources()
    # 정규식 패턴으로 바꾸는 문장(날짜·숫자·등락 칩 등)은 기계번역 사전에 넣지 않습니다.
    # 사전에 들어가면 패턴보다 먼저 맞아, 손으로 맞춘 표현 대신 기계번역이 나옵니다.
    pat_res = []
    for p in patterns:
        try:
            rep = {l: re.sub(r"\$(\d)", r"\\g<\1>", p.get(l, "")) for l in ("en", "zh", "ja")}
            pat_res.append((re.compile(p["ko"]), rep))
        except re.error:
            pass

    def by_pattern(t):
        """패턴 치환 결과가 세 언어 모두 한글 없이 깨끗할 때만 '패턴이 처리하는
        문장'으로 봅니다. 패턴이 일부만 바꿔 한글이 남는 문장(예: '단가 기준'
        → '단가')은 사전에 번역을 넣어 두어야 합니다."""
        for rx, rep in pat_res:
            if rx.match(t):
                try:
                    outs = [rx.sub(rep[l], t) for l in ("en", "zh", "ja")]
                except re.error:
                    return False
                return all(o and not HANGUL.search(o) for o in outs)
        return False

    os.makedirs(OUT_DIR, exist_ok=True)
    made = {}
    for lang in langs:
        meta = C.LANGS[lang]
        todo = [t for t in texts if t not in over and not by_pattern(t)]
        trans = C.translate(todo, lang)
        strings = dict(over_and_mt(over, todo, trans, lang))
        for k, v in list(strings.items()):
            strings[k] = C.apply_fixes(v, lang)
            strings[k] = repair_hangul(strings[k], strings, over, lang)
        pats = [{"re": p["ko"], "rep": p[lang]} for p in patterns]
        doc = {
            "lang": lang,
            "htmlLang": meta["htmlLang"],
            "locale": meta["locale"],
            "ogLocale": meta["ogLocale"],
            "label": meta["label"],
            "patterns": pats,
            "strings": strings,
        }
        with open(os.path.join(OUT_DIR, f"{lang}.json"), "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=0, sort_keys=True)
        made[lang] = len(strings)
    return made


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", action="append", default=None)
    ap.add_argument("--no-mt", action="store_true")
    args = ap.parse_args()
    print(f"사전 재료: 화면 문자열 — 고정 번역 우선")
    for lang, n in build(args.lang, no_mt=args.no_mt).items():
        print(f"  {lang}: {n}개 → data/i18n/{lang}.json")


if __name__ == "__main__":
    main()
