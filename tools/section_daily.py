#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""인사이트 브리프 — 섹션별 매일 발행(0원: GitHub Actions + Groq 무료 모델)

경제·금융 / 무역·원자재 / AI·테크 / 소방·안전 네 섹션을 **하루 한 편씩** 발행합니다.
한 편은 한국어 원고 + 그 나라 시장 기준으로 따로 쓴 영문·중국어·일본어 원고
(`data/i18n-articles/{ID}.json`)로 나갑니다. 기계번역이 아니라 현지 제도·통화·사례로
다시 쓴 원고입니다(도구: auto_publish_webzine.py 의 LANGS·PROMPT_LANG).

피클 크레딧은 쓰지 않습니다. 엔진은 Groq 무료 플랜(카드 불필요) 세 모델뿐이고,
무료 한도(모델별 8,000 TPM · 200,000 TPD)를 넘지 않도록 이 스크립트가 직접 계산합니다.

  python3 tools/section_daily.py --status                  # 오늘 어디까지 했는지
  python3 tools/section_daily.py --section auto            # 지금 시간에 밀린 섹션 1편
  python3 tools/section_daily.py --section economy         # 경제 1편 지금 발행
  python3 tools/section_daily.py --section trade --dry-run # 생성·빌드·검증만(커밋 없음)
  IB_FAKE_LLM=1 python3 tools/section_daily.py --section ai --dry-run  # API 없이 배관 점검

무료 한도를 지키는 방법
  · 모델마다 분당 토큰 창(TPM)을 따로 계산해 호출 간격을 벌립니다 → 세 모델이 동시에 돕니다.
  · 모델마다 하루 사용량(TPD)을 `tools/section_daily_state.json` 에 기록해 두고,
    190,000 토큰을 넘으면 그 모델은 그날 쓰지 않습니다(200,000 한도에 여유 5%).
  · 한 회차에 쓰는 토큰에도 상한(IB_RUN_TOKEN_CAP, 기본 130,000)을 둡니다.
  · 429(TPD) 를 받으면 그 모델을 그날 '소진'으로 기록하고 다음 모델로 넘어갑니다.

발행 전 게이트(하나라도 걸리면 그 편은 싣지 않습니다)
  · 개인정보 0건 — 이종근·윈스메이드·백석동·비엠인터내셔날·비엠아이 등(DENYLIST)이
    원고·국가별 원고·빌드된 페이지 어디에도 없어야 합니다.
  · 팩트체크 — 근거 자료에 없는 수치·미래 날짜를 이미 일어난 일로 쓴 문장·수치 모순은
    결정적 점검(auto_publish_webzine.content_gate)과 검증 모델 호출로 막습니다.
  · 외국어판 한글 0자 — en/·ja/·zh/ 기사 페이지를 실제로 읽어 [가-힣] 이 0인지 확인합니다.
  · 빌드 — tools/build.py 가 0으로 끝나야 하고, 4개 언어 페이지가 생겨야 합니다.
  · IndexNow — 푸시 뒤 새 4개 URL 을 제출합니다.

git 충돌
  · 푸시 전에 `git fetch origin main` 으로 원격을 확인하고, 그 사이 다른 워크플로
    (07:15 국가별 산업 12선·시세·색인)가 먼저 올렸으면 원격을 받은 뒤 새 기사만 다시
    얹고 다시 빌드해 올립니다(최대 3회). 그래서 매일 07:15 작업과 부딪히지 않습니다.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import auto_publish_webzine as apw  # noqa: E402  (자료 수집·원고·게이트·국가별 원고 재사용)

KST = apw.KST
UTC = timezone.utc
ROOT = apw.ROOT
DATA = apw.DATA
ARTICLES = apw.ARTICLES
SITE = apw.SITE
NATIVE = apw.NATIVE_DIR
IMG_DIR = ROOT / "assets" / "img" / "articles"
STATE = ROOT / "tools" / "section_daily_state.json"
BASE = "https://insightbriefnews.com"

# 섹션 정의 — 이름(사용자 표현) → 실제 카테고리·발행 시각(KST)·순서
SECTIONS = {
    "economy": {"cat": "economy", "at": "06:40", "label": "경제·금융"},
    "trade": {"cat": "trade", "at": "09:40", "label": "무역·원자재"},
    "ai": {"cat": "ai", "at": "12:40", "label": "AI·테크"},
    "safety": {"cat": "fire", "at": "15:40", "label": "소방·안전"},
}
SECTION_ORDER = ["economy", "trade", "ai", "safety"]

# ---------------------------------------------------------------- Groq 무료 한도 관리
GROQ_ROOT = "https://api.groq.com/openai/v1"
MODELS = ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"]
TPM = float(os.environ.get("GROQ_TPM") or "8000")       # 모델별 분당 토큰
TPM_MARGIN = 350                                      # 헤더·추정 오차 여유


def _int_env(name: str, default: int) -> int:
    """워크플로 Variables 가 비어 있을 때도 기본값으로 돈다."""
    try:
        return int(str(os.environ.get(name) or "").strip() or default)
    except ValueError:
        return default


TPD_CAP = _int_env("GROQ_TPD_CAP", 190000)   # 모델별 하루 상한(실제 200,000)
RUN_CAP = _int_env("IB_RUN_TOKEN_CAP", 130000)
UA = apw.UA

# 언어별 첫 모델 — 세 모델에 고루 흩어 놓아 en·zh·ja 가 실제로 동시에 돌게 한다.
LANG_MODEL = {
    "ko": "openai/gpt-oss-120b",
    "en": "openai/gpt-oss-20b",
    "zh": "qwen/qwen3.8-27b",
    "ja": "openai/gpt-oss-20b",
}

_WINDOWS: dict[str, list[tuple[float, int]]] = {m: [] for m in MODELS}
_LOCKS = {m: threading.Lock() for m in MODELS}
_SPENT: dict[str, int] = {m: 0 for m in MODELS}   # 이번 실행에서 모델별로 쓴 토큰(추정·실측)
_DAY_SPENT: dict[str, int] = {m: 0 for m in MODELS}  # 오늘(UTC) 누적
_DEAD: dict[str, str] = {}
_TLS = threading.local()
_FAKE = os.environ.get("IB_FAKE_LLM") == "1"


def log(msg: str) -> None:
    print(msg, flush=True)


def now_kst() -> datetime:
    return datetime.now(KST)


def utc_day() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%d")


def est_tokens(text: str) -> int:
    """프롬프트 길이로 토큰 수를 어림한다(auto_publish_webzine 실측 2.3자/토큰)."""
    return int(len(text or "") / 2.3) + 80


class ModelDead(RuntimeError):
    """이 모델은 이번 회차에 쓸 수 없다(하루 한도 소진·키 오류 등)."""


def load_state() -> dict:
    st = apw.load_json(STATE, {})
    if not isinstance(st, dict):
        st = {}
    st.setdefault("note", "섹션별 매일 발행 기록 — 워크플로가 커밋한다(러너가 사라져도 남는다).")
    st.setdefault("sections", {})
    st.setdefault("budget", {})
    st.setdefault("dead", {})
    st.setdefault("used", {})
    st.setdefault("runs", [])
    return st


def save_state(st: dict) -> None:
    day = utc_day()
    # 기록은 4일치만 남긴다
    cutoff = (datetime.now(UTC) - timedelta(days=4)).strftime("%Y-%m-%d")
    for key in ("sections", "budget", "dead", "used"):
        st[key] = {d: v for d, v in (st.get(key) or {}).items() if d >= cutoff}
    st["budget"].setdefault(day, {})
    for m, n in _DAY_SPENT.items():
        if n:
            st["budget"][day][m] = max(int(n), int(st["budget"][day].get(m) or 0))
    st["runs"] = (st.get("runs") or [])[-60:]
    st["last_run"] = now_kst().isoformat(timespec="seconds")
    apw.save_json(STATE, st)


def prime_budget(st: dict) -> None:
    """이전 회차가 커밋해 둔 오늘(UTC) 사용량에서 이어 센다."""
    day = utc_day()
    for m in MODELS:
        _DAY_SPENT[m] = int((st.get("budget", {}).get(day, {}) or {}).get(m) or 0)
        if _DAY_SPENT[m] >= TPD_CAP:
            _DEAD[m] = f"오늘 {_DAY_SPENT[m]:,}토큰 사용(상한 {TPD_CAP:,})"
    for m in (st.get("dead", {}).get(day) or []):
        _DEAD.setdefault(m, "오늘 429(하루 한도) 응답")


def _reserve(model: str, need: int) -> None:
    """모델별 분당 토큰 창에 이번 호출 몫을 넣을 수 있을 때까지 기다린다."""
    waited = 0.0
    while True:
        with _LOCKS[model]:
            t = time.time()
            _WINDOWS[model][:] = [(ts, n) for ts, n in _WINDOWS[model] if t - ts < 60]
            used = sum(n for _, n in _WINDOWS[model])
            if used + need <= TPM - TPM_MARGIN or not _WINDOWS[model]:
                _WINDOWS[model].append((t, need))
                return
            oldest = min(ts for ts, _ in _WINDOWS[model])
            sleep_for = max(2.0, 61 - (t - oldest))
        if waited > 240:
            raise ModelDead(f"{model} 분당 창이 240초 넘게 비지 않음")
        log(f"    · {model} 분당 토큰 창 대기 {sleep_for:.0f}초 (사용 {used:,} / 한도 {TPM:,.0f})")
        time.sleep(sleep_for)
        waited += sleep_for


def _note_usage(model: str, tokens: int) -> None:
    with _LOCKS[model]:
        _SPENT[model] = _SPENT.get(model, 0) + tokens
        _DAY_SPENT[model] = _DAY_SPENT.get(model, 0) + tokens
        if _DAY_SPENT[model] > TPD_CAP:
            _DEAD[model] = f"오늘 사용 {_DAY_SPENT[model]:,}토큰 — 상한 {TPD_CAP:,} 도달"


def _order(pref: str | None = None) -> list[str]:
    """지금 쓸 수 있는 모델 순서 — 선호 모델 먼저, 그다음 오늘 남은 토큰 많은 순."""
    alive = [m for m in MODELS if m not in _DEAD]
    if not alive:
        return []
    if pref in alive:
        alive.remove(pref)
        alive.insert(0, pref)
    rest = sorted(alive[1:], key=lambda m: _DAY_SPENT.get(m, 0))
    return alive[:1] + rest


def groq_chat(prompt: str, max_tokens: int = 4000, model: str | None = None,
              temperature: float = 0.85, json_mode: bool = True,
              timeout: int = 180, expect_out: int = 2200) -> tuple[str, str]:
    """Groq 무료 모델 한 번 호출. 모델별 TPM·TPD 를 지킨다."""
    if _FAKE:
        return apw._fake_response(prompt), "fake"
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        raise ModelDead("GROQ_API_KEY 없음")
    errors: list[str] = []
    for m in _order(model):
        est_in = est_tokens(prompt)
        cap = min(int(max_tokens), int(TPM - TPM_MARGIN - est_in), 8000)
        if cap < 700:
            errors.append(f"{m}: 프롬프트 {est_in:,}토큰으로 분당 한도에 출력 여유 없음")
            continue
        if _DAY_SPENT.get(m, 0) + est_in + cap > TPD_CAP:
            _DEAD[m] = f"오늘 사용 {_DAY_SPENT.get(m, 0):,}토큰 — 상한 {TPD_CAP:,}"
            errors.append(f"{m}: 하루 토큰 상한")
            continue
        body = {"model": m, "messages": [{"role": "user", "content": prompt}],
                "temperature": temperature, "top_p": 0.95, "max_tokens": cap}
        if json_mode:
            body["response_format"] = {"type": "json_object"}
        if m.startswith("openai/gpt-oss"):
            body["reasoning_effort"] = os.environ.get("GROQ_REASONING_EFFORT", "low")
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        for attempt in range(2):
            _reserve(m, est_in + min(cap, max(800, expect_out)))
            try:
                req = urllib.request.Request(
                    f"{GROQ_ROOT}/chat/completions", data=data,
                    headers={"Content-Type": "application/json",
                             "Authorization": f"Bearer {api_key}", "User-Agent": UA})
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    payload = json.loads(r.read().decode("utf-8"))
                choice = (payload.get("choices") or [{}])[0]
                text = (choice.get("message") or {}).get("content") or ""
                if not text.strip():
                    raise RuntimeError(f"빈 응답(finish_reason={choice.get('finish_reason')})")
                used = payload.get("usage") or {}
                real = int(used.get("total_tokens") or (est_in + len(text) / 2.3))
                _note_usage(m, real)
                log(f"    · Groq {m} OK — 입력 {used.get('prompt_tokens', '?')} / 출력 "
                    f"{used.get('completion_tokens', '?')} / 하루 {_DAY_SPENT[m]:,}")
                return text, f"groq:{m}"
            except urllib.error.HTTPError as exc:
                detail = ""
                try:
                    detail = exc.read().decode("utf-8", "replace")[:240]
                except Exception:  # noqa: BLE001
                    pass
                if exc.code in (401, 403, 402):
                    _DEAD[m] = f"HTTP {exc.code}"
                    errors.append(f"{m} HTTP {exc.code}: {detail}")
                    break
                if exc.code == 429:
                    low = detail.lower()
                    if "per day" in low or "tpd" in low:
                        _DEAD[m] = "429 하루 토큰 한도(TPD)"
                        errors.append(f"{m} 429 TPD: {detail}")
                        break
                    try:
                        wait = int(float(exc.headers.get("retry-after") or 0))
                    except Exception:  # noqa: BLE001
                        wait = 0
                    if attempt == 0:
                        log(f"    · {m} 429(분당) — {max(wait, 20)}초 쉬고 다시")
                        time.sleep(min(max(wait, 20), 65))
                        continue
                    errors.append(f"{m} 429: {detail}")
                    break
                if exc.code in (400, 404):
                    errors.append(f"{m} HTTP {exc.code}: {detail}")
                    break
                errors.append(f"{m} HTTP {exc.code}: {detail}")
                if attempt == 0:
                    time.sleep(8)
                    continue
                break
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{m} {type(exc).__name__}: {exc}")
                if attempt == 0:
                    time.sleep(5)
                    continue
                break
    raise ModelDead(" | ".join(errors[-3:]) or "쓸 수 있는 Groq 모델이 없다")


def llm(prompt: str, max_output_tokens: int = 12000, json_mode: bool = True,
        temperature: float = 0.85, timeout: int = 240, attempts: int = 2) -> tuple[str, str]:
    """auto_publish_webzine.call_gemini 자리에 꽂는 엔진 — Groq 무료 모델만 쓴다."""
    if _FAKE:
        return apw._fake_response(prompt), "fake"
    # 분량 확장 요청은 직전 초안(수천 자)을 프롬프트에 다시 넣어 입력이 커진다. 무료 8,000 TPM
    # 에서는 출력이 잘려 JSON 이 깨지고(HTTP 400), 세 모델을 모두 헛되이 부른다. 입력이 큰
    # 확장 요청은 부르지 않고 넘긴다(호출부가 '확장 생략'으로 처리하고 초안 그대로 쓴다).
    if ("[확장]" in prompt or "[직전 초안" in prompt) and est_tokens(prompt) > TPM - 2600:
        raise apw.GeminiError("확장 요청이 무료 TPM에 비해 너무 크다 — 초안 그대로 쓴다")
    if sum(_SPENT.values()) > RUN_CAP:
        raise apw.QuotaExhausted(f"이번 회차 토큰 상한({RUN_CAP:,}) 도달 — 다음 회차로 넘깁니다")
    pref = getattr(_TLS, "model", None)
    if not _order(pref):
        raise apw.QuotaExhausted("Groq 세 모델 모두 오늘 한도 소진: "
                                 + " | ".join(f"{m}={_DEAD.get(m)}" for m in MODELS))
    try:
        return groq_chat(prompt, max_tokens=max_output_tokens, model=pref,
                         temperature=temperature, json_mode=json_mode, timeout=timeout)
    except ModelDead as exc:
        raise apw.QuotaExhausted(f"Groq 사용 불가: {exc}") from exc


apw.call_gemini = llm  # make_article·make_variant·fact_check_pass 가 이 함수를 쓴다


def attach_variants(article: dict, cat_id: str, pool: list[dict], langs: list[str]) -> dict[str, dict]:
    """en·zh·ja 원고를 언어별로 다른 모델에 붙여 병렬로 쓴다(모델별 분당 창이 따로라 동시에 돈다)."""
    todo = [l for l in langs if l != "ko" and l in apw.LANGS]
    if not todo:
        return {}
    out: dict[str, dict] = {}

    def work(lang: str):
        _TLS.model = LANG_MODEL.get(lang)
        return apw.make_variant(article, cat_id, lang, pool)

    with apw.ThreadPoolExecutor(max_workers=min(3, len(todo))) as ex:
        futs = {l: ex.submit(work, l) for l in todo}
        for lang, fut in futs.items():
            try:
                blk = fut.result()
            except apw.QuotaExhausted as exc:
                log(f"    ! {lang} 원고 실패(엔진) — 이 언어는 건너뜁니다: {str(exc)[:160]}")
                continue
            except Exception as exc:  # noqa: BLE001
                log(f"    ! {lang} 원고 실패: {exc}")
                continue
            if blk:
                out[lang] = blk
                log(f"    + {lang} 원고 {apw.measure_body(blk['body'], lang)[0]} — {blk['title'][:56]}")
    return out


# ---------------------------------------------------------------- 게이트·검증
def trim_pool(pool: list[dict], excerpt_chars: int = 700, keep: int = 6) -> list[dict]:
    """근거 자료 발췌를 줄여 프롬프트를 가볍게 한다 — 무료 8,000 TPM 에서 출력 여유를 만든다.

    발췌 1,200자 × 7건이면 입력만 3,600토큰이라 원고 쓸 출력 한도가 3,000토큰 밑으로 줄고,
    초안이 2,000자에 못 미치거나 확장 요청이 잘린다(HTTP 400). 700자 × 6건이면 입력이
    절반쯤으로 줄어 2,000~2,600자 원고가 한 번에 나온다.
    """
    out: list[dict] = []
    for s in pool[:keep]:
        s = dict(s)
        if s.get("excerpt"):
            s["excerpt"] = s["excerpt"][:excerpt_chars]
        out.append(s)
    return out


def denylist_hits(obj) -> list[str]:
    text = json.dumps(obj, ensure_ascii=False) if not isinstance(obj, str) else obj
    return [w for w in apw.DENYLIST if w in text]


def page_paths(article_id: str) -> list[tuple[str, Path]]:
    return [
        ("ko", ROOT / "a" / f"{article_id}.html"),
        ("en", ROOT / "en" / "a" / f"{article_id}.html"),
        ("ja", ROOT / "ja" / "a" / f"{article_id}.html"),
        ("zh", ROOT / "zh" / "a" / f"{article_id}.html"),
    ]


COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def verify_pages(article_id: str) -> list[str]:
    """빌드 산출물 점검 — 4개 언어 페이지 존재·외국어판 한글 0자·개인정보 0건."""
    problems: list[str] = []
    for lang, path in page_paths(article_id):
        if not path.exists():
            problems.append(f"{lang} 페이지가 없다: {path.relative_to(ROOT)}")
            continue
        text = path.read_text("utf-8", errors="replace")
        hits = denylist_hits(text)
        if hits:
            problems.append(f"{lang} 페이지에 개인정보 문자열: {', '.join(sorted(set(hits)))}")
        if lang != "ko":
            # HTML 주석은 화면에 나오지 않는다 — 템플릿 주석(예: 애드센스 안내)의
            # 한글까지 세면 외국어판이 항상 검증에 걸린다. 화면·속성 글자만 센다.
            visible = re.findall(r"[가-힣]+", COMMENT_RE.sub("", text))
            if visible:
                problems.append(
                    f"{lang} 페이지에 한글이 {sum(len(h) for h in visible)}자 남았다"
                    f" (예: {' / '.join(visible[:4])})")
    return problems


def sitemap_has(article_id: str) -> list[str]:
    sm = ROOT / "sitemap.xml"
    if not sm.exists():
        return ["sitemap.xml 없음"]
    text = sm.read_text("utf-8", errors="replace")
    missing = [f"/{lang}/a/{article_id}.html" if lang != "ko" else f"/a/{article_id}.html"
               for lang in ("ko", "en", "ja", "zh")
               if (f"/{lang}/a/{article_id}.html" if lang != "ko" else f"/a/{article_id}.html") not in text]
    return [f"sitemap 에 없다: {m}" for m in missing]


# ---------------------------------------------------------------- git
def git(*args: str) -> int:
    log("$ git " + " ".join(args))
    return subprocess.call(["git", *args], cwd=str(ROOT))


def prepare_git() -> None:
    git("config", "user.name", "insightbrief-bot")
    git("config", "user.email", "bot@insightbriefnews.com")


def push_with_rebuild(article: dict, langs: list[str], state: dict, section: str,
                      attempts: int = 3) -> bool:
    """커밋·푸시. 그 사이 다른 워크플로가 먼저 올렸으면 원격을 받아 새 기사만 다시 얹고 재빌드."""
    aid = article["id"]
    for i in range(attempts):
        git("fetch", "origin", "main")
        prepare_git()
        if subprocess.call(["git", "add", "-A"], cwd=str(ROOT)) != 0:
            log("! git add 실패")
            return False
        subprocess.call(["git", "commit", "-m", f"Publish: {aid} ({section} daily)"], cwd=str(ROOT))
        if subprocess.call(["git", "push", "origin", "HEAD:main"], cwd=str(ROOT)) == 0:
            return True
        log(f"· push 실패({i + 1}/{attempts}) — 원격을 받아 새 기사만 다시 얹고 재빌드합니다")
        keep = Path(tempfile.mkdtemp(prefix="ib-sec-"))
        for p in [NATIVE / f"{aid}.json", *IMG_DIR.glob(aid + "*")]:
            if p.exists():
                shutil.copy2(p, keep / p.name)
        if subprocess.call(["git", "reset", "--hard", "FETCH_HEAD"], cwd=str(ROOT)) != 0:
            shutil.rmtree(keep, ignore_errors=True)
            return False
        for p in keep.iterdir():
            shutil.copy2(p, (NATIVE if p.suffix == ".json" else IMG_DIR) / p.name)
        shutil.rmtree(keep, ignore_errors=True)
        # 원격 최신 + 우리 기사 다시 얹기
        arts = [a for a in apw.load_json(ARTICLES, []) if a.get("id") != aid]
        clean = {k: v for k, v in article.items() if not k.startswith("_")}
        apw.save_json(ARTICLES, [clean] + arts)
        site = apw.load_json(SITE, {})
        site["ticker"] = [{"text": clean["title"], "articleId": aid}] + [
            t for t in (site.get("ticker") or []) if t.get("articleId") != aid][:3]
        apw.save_json(SITE, site)
        save_state(state)
        if run_build() != 0:
            log("! 재빌드 실패 — 다음 회차가 이어받습니다")
            return False
        problems = verify_pages(aid) + sitemap_has(aid)
        if problems:
            log("! 재빌드 뒤 검증 실패 — 발행하지 않습니다: " + "; ".join(problems[:4]))
            return False
    return False


def run_build() -> int:
    log("$ python3 tools/build.py")
    r = subprocess.call([sys.executable, "tools/build.py"], cwd=str(ROOT))
    return r


def ping_indexnow(article_id: str) -> None:
    urls = [f"{BASE}/a/{article_id}.html"] + [
        f"{BASE}/{lang}/a/{article_id}.html" for lang in ("en", "ja", "zh")]
    cmd = [sys.executable, "tools/indexnow_ping.py"]
    for u in urls:
        cmd += ["--url", u]
    log("$ " + " ".join(cmd))
    rc = subprocess.call(cmd, cwd=str(ROOT))
    if rc != 0:
        log(f"· IndexNow 제출 실패(rc={rc}) — 기사 발행에는 영향 없음")


def revert_local(article_id: str, full: bool) -> None:
    """발행 전 실패 — 작업 트리를 되돌린다(러너에서는 전체, 로컬에서는 데이터만)."""
    if full:
        subprocess.call(["git", "checkout", "--", "."], cwd=str(ROOT))
    else:
        subprocess.call(["git", "checkout", "--", "data/articles.json", "data/site.json"], cwd=str(ROOT))
    for p in [NATIVE / f"{article_id}.json", *IMG_DIR.glob(article_id + "*")]:
        try:
            p.unlink()
        except OSError:
            pass


# ---------------------------------------------------------------- 상태·선택
def done_today(state: dict) -> dict:
    return (state.get("sections") or {}).get(now_kst().strftime("%Y-%m-%d"), {}) or {}


def due_sections(state: dict) -> list[str]:
    """오늘 아직 안 끝났고 발행 시각이 지난 섹션(순서대로)."""
    now = now_kst()
    done = done_today(state)
    out = []
    for name in SECTION_ORDER:
        if name in done:
            continue
        hh, mm = SECTIONS[name]["at"].split(":")
        at = now.replace(hour=int(hh), minute=int(mm), second=0, microsecond=0)
        if now >= at:
            out.append(name)
    return out


# ---------------------------------------------------------------- 한 편 발행
def publish_one(section: str, state: dict, langs: list[str], dry: bool,
                skip_build: bool = False) -> int:
    spec = SECTIONS[section]
    cat = spec["cat"]
    today = now_kst().strftime("%Y-%m-%d")
    used = set()
    for urls in (((state.get("used") or {}).get(today, {}) or {}).values()):
        used.update(urls or [])
    log(f"\n[{section} · {spec['label']}] 근거 자료 수집…")
    pool = apw.build_source_pool(cat, exclude=used)
    if len(pool) < 2:
        log(f"! {section}: 근거 자료가 2건 미만 — 발행하지 않습니다(자료 없는 기사는 쓰지 않는다)")
        return 3
    log(f"  자료 {len(pool)}건 — {pool[0]['title'][:70]}")
    pool = trim_pool(pool)
    articles = apw.load_json(ARTICLES, [])
    try:
        article = apw.make_article(cat, pool, articles)
    except apw.QualityHold as exc:
        log(f"! {section} 발행 보류(품질 게이트) — 이 원고는 싣지 않습니다: {exc}")
        slot = state.setdefault("used", {}).setdefault(today, {}).setdefault(section, [])
        for s in pool[:4]:
            if s.get("url") and s["url"] not in slot:
                slot.append(s["url"])
        save_state(state)
        return 0   # 보류는 실패가 아니다 — 다음 회차가 다른 자료로 다시 쓴다(실패 메일 방지)
    except apw.QuotaExhausted as exc:
        log(f"! {section}: 엔진·한도로 이번 회차는 건너뜁니다 — {str(exc)[:200]}")
        save_state(state)
        return 0
    except Exception as exc:  # noqa: BLE001
        log(f"! {section} 기사 생성 실패: {exc}")
        return 5

    aid = article["id"]
    log(f"  제목: {article['title']}")
    log(f"  본문 {apw.count_chars_no_space(article['body'])}자 · 출처 {len(article.get('sources') or [])}건"
        f" · 모델 {article.get('_model')}")
    if denylist_hits(article):
        log(f"! 개인정보 문자열이 원고에 남았다 — 발행하지 않습니다: {denylist_hits(article)}")
        return 6

    variants: dict[str, dict] = {}
    if len(langs) > 1:
        log(f"  국가별 원고 {', '.join(l for l in langs if l != 'ko')} 병렬 작성…")
        variants = attach_variants(article, cat, pool, langs)
    article["_variants"] = variants
    missing = [l for l in langs if l != "ko" and l not in variants]
    if missing:
        log(f"  · {', '.join(missing)}: 원고 없음 — 기존 기계번역으로 매웁니다")

    apw.make_cover_art(article)

    if dry:
        log("· --dry-run: 국가별 원고 파일·빌드까지만 확인합니다(커밋 없음)")
        n = apw.write_variant_files([article])
        arts = [a for a in apw.load_json(ARTICLES, []) if a.get("id") != aid]
        apw.save_json(ARTICLES, [{k: v for k, v in article.items() if not k.startswith("_")}] + arts)
        if skip_build:
            log(f"· --skip-build: 빌드·페이지 검증을 건너뜁니다(로컬 배관 점검용) — 원고 {n}개")
            return 0
        if run_build() != 0:
            log("! build.py 실패")
            return 7
        problems = verify_pages(aid) + sitemap_has(aid)
        if problems:
            log("! 검증 실패: " + "; ".join(problems[:6]))
            return 8
        log(f"· (dry-run) 검증 통과 — {BASE}/a/{aid}.html · 국가별 원고 {n}개"
            f" ({', '.join(variants) or '없음'})")
        for lang, path in page_paths(aid):
            log(f"    {lang}: {path.relative_to(ROOT)} ({path.stat().st_size:,}B)")
        return 0

    # ---- 실제 발행
    n = apw.write_variant_files([article])
    if n:
        log(f"· 국가별 원고 파일 {n}개 — data/i18n-articles/{aid}.json")
    arts = [a for a in apw.load_json(ARTICLES, []) if a.get("id") != aid]
    clean = {k: v for k, v in article.items() if not k.startswith("_")}
    apw.save_json(ARTICLES, [clean] + arts)
    site = apw.load_json(SITE, {})
    site["ticker"] = [{"text": clean["title"], "articleId": aid}] + [
        t for t in (site.get("ticker") or []) if t.get("articleId") != aid][:3]
    apw.save_json(SITE, site)

    if run_build() != 0:
        log("! build.py 실패 — 되돌립니다")
        revert_local(aid, full=bool(os.environ.get("GITHUB_ACTIONS")))
        return 9

    problems = verify_pages(aid) + sitemap_has(aid)
    if problems:
        log("! 발행 전 검증 실패 — 되돌립니다: " + "; ".join(problems[:6]))
        revert_local(aid, full=bool(os.environ.get("GITHUB_ACTIONS")))
        return 10

    # 기록(섹션 완료·쓴 자료·토큰)은 커밋 안에 들어가야 다음 회차가 이어받는다.
    state.setdefault("sections", {}).setdefault(today, {})[section] = aid
    slot = state.setdefault("used", {}).setdefault(today, {}).setdefault(section, [])
    for s in pool[:4]:
        if s.get("url") and s["url"] not in slot:
            slot.append(s["url"])
    save_state(state)

    if not push_with_rebuild(article, langs, state, section):
        log("! 푸시 실패 — 섹션 완료 기록도 올라가지 않았습니다(다음 회차가 다시 시도)")
        return 11

    log(f"· 발행 완료: {aid} — {BASE}/a/{aid}.html")
    ping_indexnow(aid)
    state.setdefault("runs", []).append({
        "at": now_kst().isoformat(timespec="seconds"), "section": section, "id": aid,
        "langs": ["ko"] + list(variants), "tokens": sum(_SPENT.values())})
    save_state(state)
    return 0


def status(state: dict) -> None:
    log(f"지금 {now_kst():%Y-%m-%d %H:%M} KST · UTC {utc_day()}")
    done = done_today(state)
    for name in SECTION_ORDER:
        spec = SECTIONS[name]
        mark = done.get(name) or "—"
        log(f"  {spec['at']}  {name:8s} {spec['label']:8s} : {mark}")
    log("  모델별 오늘(UTC) 사용 — " + ", ".join(
        f"{m.split('/')[-1]} {_DAY_SPENT.get(m, 0):,}" for m in MODELS))
    if _DEAD:
        log("  소진: " + ", ".join(f"{m}={why}" for m, why in _DEAD.items()))
    due = due_sections(state)
    log(f"  지금 발행 대상: {', '.join(due) if due else '없음'}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--section", default="auto",
                    help="economy|trade|ai|safety|auto (auto = 지금 시간에 밀린 것부터 1편)")
    ap.add_argument("--max", type=int, default=2, help="한 회차에 발행할 최대 편수(auto)")
    ap.add_argument("--langs", default=os.environ.get("SECTION_LANGS") or "ko,en,zh,ja",
                    help="국가별 원고 언어(기본 ko,en,zh,ja)")
    ap.add_argument("--dry-run", action="store_true", help="생성·빌드·검증만(커밋·푸시 없음)")
    ap.add_argument("--skip-build", action="store_true", help="--dry-run 에서 빌드·페이지 검증을 건너뛴다(로컬 점검용)")
    ap.add_argument("--status", action="store_true", help="오늘 진행 상황만 출력")
    args = ap.parse_args(argv)

    langs = [l.strip() for l in args.langs.split(",") if l.strip() in apw.LANGS] or ["ko"]
    state = load_state()
    prime_budget(state)

    if args.status:
        status(state)
        return 0

    if args.section == "auto":
        due = due_sections(state)
        if not due:
            log(f"· {now_kst():%Y-%m-%d %H:%M} KST — 지금 발행할 섹션이 없습니다.")
            status(state)
            return 0
        queue = due[:max(1, args.max)]
        log(f"· 밀린 섹션 {len(due)}개 중 {len(queue)}편: {', '.join(queue)}")
    else:
        if args.section not in SECTIONS:
            log(f"! 알 수 없는 섹션 '{args.section}' — {'/'.join(SECTIONS)} 중 하나")
            return 2
        queue = [args.section]

    if _FAKE and not args.dry_run:
        log("! IB_FAKE_LLM 시험 모드는 --dry-run 에서만 돕니다.")
        return 2

    rc = 0
    for i, name in enumerate(queue):
        if name in done_today(state):
            log(f"· {name}: 오늘 이미 발행됨({done_today(state)[name]}) — 건너뜀")
            continue
        if i and sum(_SPENT.values()) > RUN_CAP * 0.7:
            log("· 이번 회차 토큰을 이미 많이 썼습니다 — 남은 섹션은 다음 회차로 넘깁니다")
            break
        try:
            r = publish_one(name, state, langs, args.dry_run, args.skip_build)
        except Exception as exc:  # noqa: BLE001
            log(f"! {name} 처리 중 예외: {type(exc).__name__}: {exc}")
            r = 12
        rc = rc or r
        log(f"· {name} 결과 코드 {r} · 이번 회차 토큰 {sum(_SPENT.values()):,}")
    log("· 섹션별 발행 종료 · 토큰 " + ", ".join(
        f"{m.split('/')[-1]} {_SPENT.get(m, 0):,}" for m in MODELS)
        + f" / 하루 " + ", ".join(f"{_DAY_SPENT.get(m, 0):,}" for m in MODELS))
    return rc


def run_cli(argv: list[str] | None = None) -> int:
    """다른 스크립트(auto_publish_webzine.py)에서도 부를 수 있는 진입점."""
    try:
        return main(argv)
    except apw.QuotaExhausted as exc:  # 엔진 소진은 실패가 아니다 — 다음 회차가 이어받는다
        log(f"· 엔진 한도 소진으로 이번 회차를 마칩니다: {exc}")
        return 0
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(run_cli())
