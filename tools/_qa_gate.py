#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""발행 전 게이트 점검 — auto_publish_webzine.content_gate 가 무엇을 잡고 무엇을 통과시키는지 확인한다.

  python3 tools/_qa_gate.py              # 단위 시험 + 삭제한 6편 재검 + 현행 기사 오탐 점검
  python3 tools/_qa_gate.py --only unit  # 단위 시험만

2026-11-30, 지어낸 수치·미래 날짜·자리표시자가 라이브로 나간 뒤 넣은 그물이라
게이트 자체를 시험으로 고정해 둡니다(모델 호출 없음).
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import auto_publish_webzine as A  # noqa: E402

TODAY = "2026-11-30"
FAIL = []


def expect(cond: bool, label: str, detail: str = "") -> None:
    if cond:
        print(f"  ok   {label}")
    else:
        print(f"  FAIL {label}  {detail}")
        FAIL.append(label)


def held(body: str, cat: str = "economy", today: str = TODAY, lang: str = "ko") -> list[str]:
    cfg = A.CATEGORIES[cat]
    # 언어별 원고 시험 — 외국어판에는 한국어 제목·요약을 쓸 수 없으므로(번역 게이트) 언어에 맞게 만든다.
    if lang == "en":
        head = {"title": "The big picture — a test article and 12.3%", "deck": "1.1%, 2.2%, 3.3%",
                "summary": ["Figure 1.0% · January 2026", "Figure 2.0%", "Figure 3.0%"]}
    elif lang == "ja":
        head = {"title": "大局 — 試験用記事と12.3%", "deck": "1.1%, 2.2%, 3.3%",
                "summary": ["数値 1.0% · 2026年1月", "数値 2.0%", "数値 3.0%"]}
    elif lang == "zh":
        head = {"title": "大局 — 测试文章与12.3%", "deck": "1.1%, 2.2%, 3.3%",
                "summary": ["数值 1.0% · 2026年1月", "数值 2.0%", "数值 3.0%"]}
    else:
        head = {"title": "큰 그림 — 시험용 기사와 12.3%", "deck": "1.1%, 2.2%, 3.3%",
                "summary": ["숫자 1.0% · 2026년 1월", "숫자 2.0%", "숫자 3.0%"]}
    return A.content_gate(dict(head, body=body), cfg, today, lang)


GOOD_KO = (
    "기준금리는 3.25%로 유지됐다(한국은행, 2026-11-27).\n\n"
    "## 금리를 올리면 대출 이자는 언제 오르나\n\n"
    "변동금리 대출은 12월 15일부터 재산정된다. 3.00%에서 3.25%로 0.25%p 올랐다.\n\n"
    "| 항목 | 값 | 기준일 |\n| --- | --- | --- |\n| 기준금리 | 3.25% | 2026-11-27 |\n"
)


def unit() -> None:
    print("[단위 시험]")
    expect(not held(GOOD_KO), "정상 문장은 통과", str(held(GOOD_KO)))

    must_hold = [
        ("템플릿 자리표시자", "![장면을 설명하는 한국어 캡션 1줄](assets/img/articles/x.jpg)\n본문입니다.", "ko"),
        ("자료 번호 S1 노출", "S1 자료에 따르면 2025년 미국은 34쿼드의 에너지를 썼다.", "ko"),
        ("미래 날짜를 이미 일어난 일로", "유럽연합은 2026년 12월 1일 보고서를 공개했다.", "ko"),
        ("미래 날짜 past(영문)", "The EU published a report on December 1, 2026.", "en"),
        ("유지와 상승 모순", "연준은 기준금리를 5.25%로 유지했으며, 이는 4.75% 대비 0.5%p 상승한 수치다.", "ko"),
        ("퍼센트 차 계산 오류", "금리는 3.00%에서 3.25%로 0.50%p 인하됐다.", "ko"),
        ("괄호 짝", "미국 에너지정보청(2026-11-30 이 발표했다.", "ko"),
        ("겹친 낱말", "준비금은 준비금은 늘었다.", "ko"),
        ("소제목 미상", "## 손실 구조 (미국 에너지정보청, 미상)\n\n본문입니다.", "ko"),
        ("치환 안 된 placeholder", "이 기사는 {article_id} 파일로 저장된다.", "ko"),
    ]
    for label, body, lang in must_hold:
        got = held(body, lang=lang)
        expect(bool(got), f"잡아야 함 → {label}", "통과시킴")

    must_pass = [
        ("예정된 일은 통과", "연방공개시장위원회는 12월 9일 회의를 연다. 금리 인상은 예정대로 진행될 전망이다.", "ko"),
        ("까지 요구는 통과", "2027년 1월까지 모든 금융기관이 256비트 AES를 도입하도록 요구한다.", "ko"),
        ("지난 날짜는 통과", "국무부는 2026년 11월 29일 성명을 발표했다.", "ko"),
        ("영문 예정 일정", "The FOMC meets on December 9, 2026 and a hike is expected.", "en"),
    ]
    for label, body, lang in must_pass:
        got = held(body, lang=lang)
        expect(not got, f"통과해야 함 → {label}", str(got))

    links = held("직접 계산·확인하기: [AI 음악·가사 생성기](https://insightbriefnews.com/music.html)",
                 cat="ai")
    expect(any("무관한" in x for x in links), "분야와 무관한 툴 링크(music.html→ai) 차단", str(links))
    own = held("더 보기: [무료 리포트 구독](https://insightbriefnews.com/pro.html)", cat="ai")
    expect(not own, "자기 분야 툴 링크는 통과", str(own))


def translation_gate() -> None:
    """외국어판 번역 게이트(2026-12-15) — 한글 잔존·대표 오역을 잡는지, 정상 원고는 통과하는지."""
    print("\n[외국어판 번역 게이트]")
    cfg = A.CATEGORIES["trade"]
    base = {"title": "Oil falls 22% while ABS loses only $25", "deck": "1.1%, 2.2%, 3.3%",
            "summary": ["ABS offers fell $25 a tonne.", "Run rates are 55.7%.", "Feedstock fell 3.8%."],
            "body": ("The starting point is the oil price. Brent fell nearly 20% in a week.\n\n"
                     "## Why the floor holds\n\nChina cut runs to 55.7% (Longzhong, 2026-11-19).\n"),
            "author": "INSIGHT BRIEF Editorial Desk", "authorRole": "Trade & Materials Desk"}
    expect(not A.content_gate(dict(base), cfg, TODAY, "en"),
           "정상 영문 원고는 통과", str(A.content_gate(dict(base), cfg, TODAY, "en")))
    ko = dict(base, author="인사이트 브리프 편집실")
    expect(any("한국어" in x for x in A.content_gate(ko, cfg, TODAY, "en")),
           "영문 원고에 한국어 바이라인 → 발행 보류", str(A.content_gate(ko, cfg, TODAY, "en")))
    ko_body = dict(base, body=base["body"] + "\n출발점은 유가다. 브렌트는 20% 빠졌다.\n")
    expect(any("한국어" in x for x in A.content_gate(ko_body, cfg, TODAY, "zh")),
           "중문 원고에 한국어 본문 → 발행 보류", str(A.content_gate(ko_body, cfg, TODAY, "zh")))
    conf = dict(base, body="The starting point is Confucianism. Brent fell 20%.\n")
    expect(any("오역" in x for x in A.content_gate(conf, cfg, TODAY, "en")),
           "유가→Confucian 오역 → 발행 보류", str(A.content_gate(conf, cfg, TODAY, "en")))
    rujia = dict(base, body="出发点是儒家思想。布伦特下跌20%。\n")
    expect(bool(A.content_gate(rujia, cfg, TODAY, "zh")),
           "유가→儒家思想 오역 → 발행 보류", str(A.content_gate(rujia, cfg, TODAY, "zh")))
    yuka = dict(base, body="出発点は有価です。ブレントは20%下落した。\n")
    expect(bool(A.content_gate(yuka, cfg, TODAY, "ja")),
           "유가→有価 오역 → 발행 보류", str(A.content_gate(yuka, cfg, TODAY, "ja")))
    # 한국어 원고는 이 게이트와 무관하다(한글이 정상).
    expect(not any("한국어" in x for x in A.content_gate(
        {"title": "유가 급락 — 12.3%", "deck": "1.1%, 2.2%, 3.3%",
         "summary": ["숫자 1.0%", "숫자 2.0%", "숫자 3.0%"],
         "body": "출발점은 유가다. 브렌트는 20% 빠졌다(로이터, 2026-11-19).\n"}, cfg, TODAY, "ko")),
        "한국어 원고는 번역 게이트에 걸 리지 않는다")


def translation_pages() -> None:
    """지금 저장소의 외국어판 페이지에 한국어·대표 오역이 남았는지 전수 점검(회귀 시험)."""
    print("\n[외국어판 페이지 전수 점검]")
    try:
        import i18n_quality as Q
    except Exception as exc:  # noqa: BLE001
        expect(False, "i18n_quality 를 불러오지 못했다", str(exc))
        return
    report = Q.check()
    for path, probs in list(report.items())[:10]:
        print(f"    - {path}: {probs[0][:100]}")
    expect(not report, f"외국어판 {len(report)}개 페이지에 한글·대표 오역이 없다", "")


def adsense_gate() -> None:
    """애드센스 스크립트가 운영 도메인에서만 로드되는지(127.0.0.1·localhost 제외)."""
    print("\n[애드센스 로컬 요청 차단]")
    root = Path(A.ROOT)
    pages = [p for p in root.rglob("*.html") if "/node_modules/" not in str(p)]
    guarded, direct, bare = 0, [], 0
    for p in pages:
        src = p.read_text(encoding="utf-8", errors="ignore")
        if "adsbygoogle.js" not in src:
            continue
        if 'var ok=(h==="insightbriefnews.com"||h==="www.insightbriefnews.com")' in src:
            guarded += 1
        elif '<script async src="https://pagead2.googlesyndication.com' in src:
            direct.append(str(p.relative_to(root)))
        else:
            bare += 1
    expect(guarded > 900, f"운영 도메인 한정 로더를 쓰는 페이지 {guarded}개", str(guarded))
    expect(not direct, "정적 adsbygoogle 스크립트 태그(로컬에서도 요청)가 없다", str(direct[:5]))
    expect(bare == 0, "adsbygoogle 문자열만 있고 로더가 없는 페이지가 없다", str(bare))


def sea_pages() -> None:
    """SEA 곡 페이지 — noindex + 사이트맵 제외(2026-12-15)."""
    print("\n[SEA 곡 페이지 색인 정리]")
    root = Path(A.ROOT)
    songs = sorted(list(root.glob("sea/song-*.html")) + list(root.glob("*/sea/song-*.html")))
    noindex = [p for p in songs if 'content="noindex, follow"' in p.read_text(encoding="utf-8")]
    expect(len(songs) > 100 and len(noindex) == len(songs),
           f"곡 페이지 {len(songs)}개 모두 noindex", f"noindex {len(noindex)}개")
    site = (root / "sitemap.xml").read_text(encoding="utf-8")
    expect("sea/song-" not in site, "사이트맵에 곡 페이지 URL 이 없다")
    expect("https://insightbriefnews.com/sea/" in site, "아티스트·디스코그래피 페이지는 사이트맵에 남아 있다")


def removed_six() -> None:
    """삭제한 6편이 게이트에서 실제로 걸리는지(같은 원고가 다시 나오지 않는지) 확인.

    구조적 결함(자리표시자·자료 번호·미래 날짜·수치 모순)은 결정적 단계에서 잡고,
    '지어낸 금액'만 있는 원고(NHS·관세)는 발행 전 팩트체크 패스가 잡는다.
    """
    print("\n[삭제한 6편 재검 — 이전 커밋에서 읽음]")
    ids = [
        "ai-bombshell-revelations-2026-11-30-20261130",
        "switzerland-army-export-reform-2026-20261130",
        "nhs-record-share-patient-cost-nov-2026-20261130",
        "reserve-balance-survey-2026-nov-30-20261130",
        "tariff-cost-calculation-nov-2026-20261130",
        "energy-loss-60pct-us-2025-analysis-20261130",
    ]
    try:
        raw = subprocess.run(["git", "show", "6018a46~1:data/articles.json"], cwd=str(A.ROOT),
                             capture_output=True, text=True, check=True).stdout
        arts = {a["id"]: a for a in json.loads(raw)}
    except Exception as exc:  # noqa: BLE001
        print(f"  (건너뜀 — 이전 커밋을 읽지 못했습니다: {exc})")
        return
    caught, missed = 0, []
    for i in ids:
        a = arts.get(i)
        if not a:
            print(f"  skip {i} (이전 커밋에 없음)")
            continue
        cfg = A.CATEGORIES.get(a.get("category") or "economy", A.CATEGORIES["economy"])
        got = A.content_gate(a, cfg, TODAY, "ko")
        if got:
            caught += 1
            print(f"  ok   결정적 단계에서 차단 → {i}")
            for g in got[:2]:
                print(f"        · {g}")
        else:
            missed.append(i)
            print(f"  ·    팩트체크 패스 대상(구조적 신호 없음) → {i}")
    expect(caught >= 4, f"6편 중 {caught}편을 결정적 단계에서 차단", str(missed))


def current_false_positives() -> None:
    """현행 기사(정상 발행분)를 게이트에 넣어 오탐이 얼마나 나는지 본다."""
    print("\n[현행 기사 오탐 점검]")
    arts = json.loads((A.DATA / "articles.json").read_text(encoding="utf-8"))
    bad = []
    for a in arts:
        cfg = A.CATEGORIES.get(a.get("category") or "economy", A.CATEGORIES["economy"])
        got = A.content_gate(a, cfg, TODAY, "ko")
        if got:
            bad.append((a["id"], a["category"], got))
    print(f"  {len(arts)}편 중 {len(bad)}편이 걸림")
    for i, cat, got in bad[:15]:
        print(f"    - {i} [{cat}] {got[0][:110]}")


def factcheck_layer() -> None:
    """팩트체크 패스(모델 검증자)의 판정 처리 — 모델을 가짜로 바꿔 시험한다."""
    print("\n[팩트체크 패스 시험 — 모델 응답 가짜]")
    art = {"title": "큰 그림 — 시험용", "deck": "1% 2% 3%", "body": "본문입니다. 3억 원."}
    orig = A.call_gemini
    try:
        A.call_gemini = lambda *a, **k: (json.dumps({"verdict": "hold",
                                                    "unsupported_numbers": ["3억 원", "700건"],
                                                    "reason": "자료에 없는 금액"}, ensure_ascii=False), "fake")
        got = A.fact_check_pass(art, [{"title": "t", "source": "s", "excerpt": "e"}], TODAY)
        expect(bool(got) and "3억 원" in " ".join(got), "hold 판정 → 발행 보류 사유 반환", str(got))
        A.call_gemini = lambda *a, **k: (json.dumps({"verdict": "pass"}), "fake")
        got2 = A.fact_check_pass(art, [], TODAY)
        expect(not got2, "pass 판정 → 통과", str(got2))
        def boom(*a, **k):
            raise A.GeminiError("boom")
        A.call_gemini = boom
        got3 = A.fact_check_pass(art, [], TODAY)
        expect(not got3, "검증 호출 실패 → 결정적 점검만 적용(발행 막지 않음)", str(got3))
    finally:
        A.call_gemini = orig


def pipeline() -> None:
    """make_article 안에서 게이트가 실제로 발행을 막는지 — 모델 응답을 가짜로 바꿔 시험."""
    print("\n[make_article 연동 시험 — 모델 응답 가짜]")
    pool = [{"title": "미국 전력 손실 60% 분석", "source": "EIA", "published": "2026-11-29",
             "url": "https://example.com/a", "excerpt": "2025년 미국 1차 에너지 34쿼드 중 20쿼드가 손실됐다.",
             "kind": "기사", "_score": 6},
            {"title": "전력망 효율", "source": "IEA", "published": "2026-11-28",
             "url": "https://example.com/b", "excerpt": "송전 손실률 5%.", "kind": "기사", "_score": 4}]
    bad_body = ("2025년 미국은 34쿼드의 에너지를 썼다.\n\n"
                "## 손실 구조 (EIA, 미상)\n\nS1 자료에 따르면 20쿼드가 사라졌다.\n\n"
                "![장면을 설명하는 한국어 캡션 1줄](assets/img/articles/x.jpg)\n\n"
                "| 항목 | 값 | 기준일 |\n| --- | --- | --- |\n| 손실 | 60% | 2026-11-30 |\n\n"
                "유럽연합은 2026년 12월 1일 보고서를 공개했다.\n\n## 확인 지점\n\n"
                + "통장에서 확인할 수 있다. " * 90 + "\n")
    good_body = ("2025년 미국은 1차 에너지 34쿼드 가운데 20쿼드가 변환·전송에서 사라졌다(EIA, 2026-11-28).\n\n"
                 "## 손실은 어디서 생기나\n\n연소 과정의 폐열이 대부분이다. 송전 손실률은 5%다(IEA, 2026-11-28).\n\n"
                 "## 표로 보는 격차\n\n| 항목 | 값 | 기준일 |\n| --- | --- | --- |\n| 손실 | 60% | 2025-12-31 |\n\n"
                 "표는 손실 규모를 보여준다.\n\n## 확인 지점\n\n계약서에서 확인할 수 있다. "
                 + "전력 단가와 손실 배분을 따져야 한다. " * 70)
    base = {"tags": ["EIA", "전력"], "cover": {"label": "ENERGY FILE 01", "word": "GRID"},
            "readMinutes": 7, "sources": [], "fact_check": {"confirmed": [], "unconfirmed": []},
            "image_brief": "grid"}
    bad = dict(base, id_slug="test-bad", title="큰 그림 — 60% 손실과 20쿼드",
               deck="34쿼드, 20쿼드, 60%가 만나는 곳",
               summary=["34쿼드 중 20쿼드가 손실됐다.", "60% 손실이다.", "확인 지점은 계약서다."],
               body=bad_body)
    good = dict(base, id_slug="test-good", title="큰 그림 — 34쿼드 중 20쿼드가 사라진 이유",
                deck="34쿼드, 20쿼드, 5%가 만나는 곳",
                summary=["2025년 34쿼드 중 20쿼드가 손실됐다.", "송전 손실은 5%다.", "계약서에서 확인한다."],
                body=good_body)
    orig_call, orig_fc = A.call_gemini, A.fact_check_pass
    try:
        A.call_gemini = lambda *a, **k: (json.dumps(bad, ensure_ascii=False), "test")
        try:
            A.make_article("energy", pool, [])
            expect(False, "나쁜 원고는 make_article 이 막아야 함", "통과시킴")
        except A.QualityHold as exc:
            expect(True, "나쁜 원고 → QualityHold")
            print(f"        · {str(exc)[:110]}")
        A.call_gemini = lambda *a, **k: (json.dumps(good, ensure_ascii=False), "test")
        A.fact_check_pass = lambda *a, **k: []
        art = A.make_article("energy", pool, [])
        expect(bool(art.get("body")), "정상 원고는 그대로 발행 준비")
        A.fact_check_pass = lambda *a, **k: ["근거 없는 수치: 60%"]
        try:
            A.make_article("energy", pool, [])
            expect(False, "팩트체크 hold 가 make_article 을 멈춰야 함", "통과시킴")
        except A.QualityHold as exc:
            expect("팩트체크" in str(exc), "팩트체크 hold → QualityHold")
    finally:
        A.call_gemini, A.fact_check_pass = orig_call, orig_fc


if __name__ == "__main__":
    only = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--only" else None
    if only in (None, "unit"):
        unit()
    if only in (None, "factcheck"):
        factcheck_layer()
    if only in (None, "pipeline"):
        pipeline()
    if only in (None, "translation"):
        translation_gate()
    if only in (None, "i18n"):
        translation_pages()
    if only in (None, "ads"):
        adsense_gate()
    if only in (None, "sea"):
        sea_pages()
    if only in (None, "removed"):
        removed_six()
    if only in (None, "current"):
        current_false_positives()
    print()
    if FAIL:
        print(f"실패 {len(FAIL)}건: " + ", ".join(FAIL))
        sys.exit(1)
    print("게이트 시험 통과")
