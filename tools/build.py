#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
INSIGHT BRIEF static build helper.

  python3 tools/build.py            # 검증 + 파생 파일 생성 + 다국어(en·zh·ja) 갱신
  python3 tools/build.py --check    # 검증만
  python3 tools/build.py --no-i18n  # 한국어만 빌드(다국어 건너뛰기)

articles.json / site.json / market.json 을 고친 뒤 실행하면
  data/articles.fallback.js   (file:// 로 열어도 화면이 보이게 하는 사본)
  data/site.fallback.js
  data/market.fallback.js
  a/{id}.html                 (기사별 전용 페이지 — SNS 공유 카드용 기사별 og 메타)
  feed.xml  /  sitemap.xml  /  robots.txt  /  llms.txt
  assets/img/og.png
가 다시 만들어집니다. 웹에 올린 뒤에는 fallback 없이도 JSON을 직접 읽습니다.

기사 공유 주소는 https://insightbriefnews.com/a/{id}.html 입니다.
예전 article.html?id={id} 주소도 그대로 열립니다(삭제하지 않음).
"""
import json, os, sys, html, datetime, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DATA = os.path.join(ROOT, "data")

# 언어별 발행 범위 — 기사마다 locales(발행 언어)·lang(처음 쓴 언어)를 읽습니다.
sys.path.insert(0, os.path.join(ROOT, "tools"))
from i18n_core import ALL_LANGS, article_locales, article_source_lang  # noqa: E402

REQUIRED_SITE = ["brand", "categories", "ticker", "footer"]
REQUIRED_ARTICLE = ["id", "category", "title", "deck", "author", "publishedAt", "body"]
REQUIRED_MARKET = ["updatedAt", "oilFx", "commodities"]
MARKET_GROUPS = ("metal", "petrochem", "shipping", "agri", "chinafutures", "koreamacro", "indices", "energy")
MARKET_ITEM_FIELDS = ["name", "code", "price", "unit", "date", "sourceName", "sourceUrl"]

errors, warnings = [], []


def load(name):
    path = os.path.join(DATA, name)
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def validate(site, articles):
    for k in REQUIRED_SITE:
        if k not in site:
            errors.append(f"site.json: '{k}' 항목이 없습니다.")
    brand = site.get("brand", {})
    for k in ["name", "nameKo", "tagline", "email"]:
        if not brand.get(k):
            errors.append(f"site.json: brand.{k} 값이 비어 있습니다.")
    cat_ids = [c.get("id") for c in site.get("categories", [])]
    if len(cat_ids) != len(set(cat_ids)):
        errors.append("site.json: 카테고리 id가 중복됩니다.")

    seen = set()
    for i, a in enumerate(articles):
        label = a.get("id") or f"#{i}"
        for k in REQUIRED_ARTICLE:
            if not a.get(k):
                errors.append(f"articles.json[{label}]: '{k}' 값이 비어 있습니다.")
        if a.get("id") in seen:
            errors.append(f"articles.json: id '{a.get('id')}' 가 중복됩니다.")
        seen.add(a.get("id"))
        if a.get("category") not in cat_ids:
            errors.append(f"articles.json[{label}]: 알 수 없는 카테고리 '{a.get('category')}'")
        try:
            datetime.datetime.fromisoformat(a.get("publishedAt", ""))
        except Exception:
            errors.append(f"articles.json[{label}]: publishedAt 형식이 올바르지 않습니다 (예: 2026-11-20T07:30:00+09:00)")
        if not isinstance(a.get("summary"), list) or not a.get("summary"):
            warnings.append(f"articles.json[{label}]: summary(핵심 요약)가 없습니다.")
        if not a.get("tags"):
            warnings.append(f"articles.json[{label}]: tags가 없습니다.")
        # 언어별 발행 범위 — 잘못 적으면 그 언어 목록·사이트맵에서 조용히 빠지므로 여기서 잡습니다.
        src_lang = (a.get("lang") or "ko")
        if src_lang not in ALL_LANGS:
            errors.append(f"articles.json[{label}]: lang 은 " + ", ".join(ALL_LANGS) + " 중 하나여야 합니다(지금 '{src_lang}').")
        declared = a.get("locales")
        if declared is not None:
            if not isinstance(declared, list) or not declared:
                errors.append(f"articles.json[{label}]: locales 는 비어 있지 않은 목록이어야 합니다.")
            else:
                bad = [l for l in declared if l not in ALL_LANGS]
                if bad:
                    errors.append(f"articles.json[{label}]: 알 수 없는 언어 {bad} (사용 가능: " + ", ".join(ALL_LANGS) + ")")
                if src_lang != "ko" and any(l != src_lang for l in declared):
                    warnings.append(
                        f"articles.json[{label}]: {src_lang} 로 직접 쓴 기사를 {', '.join(l for l in declared if l != src_lang)} 에도 "
                        "같은 본문 그대로 싣습니다(자동 번역하지 않음). 그 언어 독자용으로 옮겨 쓸 문장은 본문을 따로 준비하세요."
                    )
        if len(a.get("body", "")) < 400:
            warnings.append(f"articles.json[{label}]: 본문이 짧습니다 ({len(a.get('body',''))}자).")

    check_body_tables(articles)

    feat = [a["id"] for a in articles if a.get("featured")]
    if len(feat) > 1:
        warnings.append("featured 기사가 2편 이상입니다. 첫 번째만 톱 스토리로 씁니다: " + ", ".join(feat))
    if not feat:
        warnings.append("featured 기사가 없습니다. 가장 최근 기사가 톱 스토리가 됩니다.")


PIPE_LINE_RE = re.compile(r"^\s*\|.*\|\s*$")
PIPE_SEP_CELL_RE = re.compile(r"^:?-{2,}:?$")


def _table_cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def _is_sep_row(line):
    cells = [c.replace(" ", "") for c in _table_cells(line) if c.strip()]
    return bool(cells) and all(PIPE_SEP_CELL_RE.match(c) for c in cells)


def check_body_tables(articles):
    """본문 마크다운 표(| 셀 |)를 점검합니다.

    웹진 본문은 assets/js/app.js 의 renderBody 가 그립니다. 표는
    `| 머리글 | ... |` 줄 + `| --- | ... |` 구분선 + 본문 행 순서여야 표로 그려지고,
    구분선이 빠지면 파이프 문자열이 문단으로 그대로 찍힙니다.
    (2026-11-28 크립토카드 기사 모바일 화면에서 표가 깨져 보인 원인)
    """
    for a in articles:
        lines = (a.get("body") or "").replace("\r", "").split("\n")
        i = 0
        while i < len(lines):
            if not PIPE_LINE_RE.match(lines[i]):
                i += 1
                continue
            rows = []
            while i < len(lines) and PIPE_LINE_RE.match(lines[i]):
                if len(rows) > 1 and _is_sep_row(lines[i]):
                    break
                rows.append(lines[i])
                i += 1
            label = a.get("id") or "?"
            if len(rows) < 2 or not _is_sep_row(rows[1]):
                errors.append(
                    f"articles.json[{label}]: 본문 표에 구분선(| --- |)이 없어 표로 그려지지 않습니다"
                    f" — 첫 줄: {rows[0].strip()[:40]}"
                )
                continue
            head = len(_table_cells(rows[0]))
            for r in rows[2:]:
                n = len(_table_cells(r))
                if n != head:
                    warnings.append(
                        f"articles.json[{label}]: 표 열 수가 머리글({head})과 다릅니다({n}) — {r.strip()[:40]}"
                    )


def validate_market(market):
    """market.json 은 공개 시세만 담습니다.
    값이 없으면 추정하지 않고 항목을 비우거나 '미확인'으로 적어야 하므로,
    출처·기준일이 빠진 항목은 오류로 처리합니다."""
    for k in REQUIRED_MARKET:
        if k not in market:
            errors.append(f"market.json: '{k}' 항목이 없습니다.")
    try:
        datetime.datetime.fromisoformat(market.get("updatedAt", ""))
    except Exception:
        errors.append("market.json: updatedAt 형식이 올바르지 않습니다 (예: 2026-11-22T06:50:00+09:00)")

    for group_key in ["oilFx", "commodities"]:
        rows = market.get(group_key)
        if not isinstance(rows, list) or not rows:
            errors.append(f"market.json: '{group_key}' 가 비어 있습니다.")
            continue
        seen = set()
        for i, row in enumerate(rows):
            label = row.get("code") or f"{group_key}#{i}"
            for k in MARKET_ITEM_FIELDS:
                if row.get(k) in (None, ""):
                    errors.append(f"market.json[{label}]: '{k}' 값이 비어 있습니다.")
            code = row.get("code")
            if code in seen:
                errors.append(f"market.json: code '{code}' 가 중복됩니다.")
            seen.add(code)
            if not isinstance(row.get("price"), (int, float)):
                errors.append(f"market.json[{label}]: price 가 숫자가 아닙니다.")
            try:
                datetime.date.fromisoformat(row.get("date", ""))
            except Exception:
                errors.append(f"market.json[{label}]: date 는 YYYY-MM-DD 형식이어야 합니다.")
            url = row.get("sourceUrl") or ""
            if not url.startswith("http"):
                errors.append(f"market.json[{label}]: sourceUrl 이 http(s) 주소가 아닙니다.")
            pct = row.get("changePct")
            if pct is None:
                warnings.append(f"market.json[{label}]: changePct 가 없어 등락 없이 표시됩니다.")
            elif abs(pct) >= 15:
                warnings.append(f"market.json[{label}]: 일간 등락 {pct}% 는 이례적입니다. 기준일·단위를 확인하세요.")
            if row.get("date") and row.get("date") > market.get("asOf", ""):
                warnings.append(f"market.json[{label}]: 기준일({row['date']})이 asOf({market.get('asOf')})보다 최신입니다.")

    for row in market.get("commodities", []):
        if row.get("group") not in MARKET_GROUPS:
            warnings.append(
                f"market.json[{row.get('code')}]: group 은 " + ", ".join(MARKET_GROUPS) + " 중 하나여야 합니다."
            )

    validate_periods(market)
    validate_history()


def validate_periods(market):
    """주간·월간·연간 요약은 실측 공개값만 담습니다.
    기간 표의 각 행도 출처·기준일과 두 기준값(있을 때)을 검사합니다."""
    periods = market.get("periods")
    if periods is None:
        warnings.append("market.json: periods 가 없어 기간 탭이 보이지 않습니다.")
        return
    if not isinstance(periods, dict):
        errors.append("market.json: periods 는 객체여야 합니다.")
        return

    tabs = periods.get("tabs")
    ids = []
    if isinstance(tabs, list) and tabs:
        for t in tabs:
            tid = (t or {}).get("id")
            if tid not in ("daily", "weekly", "monthly", "yearly", "recycled"):
                errors.append(f"market.json periods.tabs: 알 수 없는 탭 id '{tid}'")
            if tid in ids:
                errors.append(f"market.json periods.tabs: 탭 id '{tid}' 가 중복됩니다.")
            ids.append(tid)
        if ids and ids[0] != "daily":
            warnings.append("market.json periods.tabs: 첫 탭은 daily 여야 기본 화면이 맞습니다.")
    else:
        warnings.append("market.json: periods.tabs 가 없어 기간 탭이 보이지 않습니다.")

    for pid in ["weekly", "monthly", "yearly", "recycled"]:
        p = periods.get(pid)
        if not isinstance(p, dict):
            warnings.append(f"market.json periods: '{pid}' 뷰가 없습니다.")
            continue
        groups = p.get("groups")
        if not isinstance(groups, list) or not groups:
            errors.append(f"market.json periods.{pid}: groups 가 비어 있습니다.")
            continue
        count = 0
        for gi, g in enumerate(groups):
            label = f"periods.{pid}.groups[{gi}]"
            for k in ["label", "prevHeader", "nowHeader"]:
                if not (g or {}).get(k):
                    warnings.append(f"market.json {label}: '{k}' 가 없어 표 머리글이 비어 보입니다.")
            rows = (g or {}).get("rows")
            if not isinstance(rows, list) or not rows:
                errors.append(f"market.json {label}: rows 가 비어 있습니다.")
                continue
            for ri, r in enumerate(rows):
                count += 1
                rl = f"{label}.rows[{ri}]"
                code = (r or {}).get("code", "?")
                for k in ["code", "name", "price", "unit", "date", "sourceName", "sourceUrl"]:
                    if (r or {}).get(k) in (None, ""):
                        errors.append(f"market.json[{code}] {pid}: '{k}' 값이 비어 있습니다.")
                if not isinstance((r or {}).get("price"), (int, float)):
                    errors.append(f"market.json[{code}] {pid}: price 가 숫자가 아닙니다.")
                if (r or {}).get("prev") is not None and not isinstance(r.get("prev"), (int, float)):
                    errors.append(f"market.json[{code}] {pid}: prev 가 숫자가 아닙니다.")
                if (r or {}).get("changePct") is None:
                    warnings.append(f"market.json[{code}] {pid}: changePct 가 없어 등락 없이 표시됩니다.")
                try:
                    datetime.date.fromisoformat((r or {}).get("date", ""))
                except Exception:
                    errors.append(f"market.json[{code}] {pid}: date 는 YYYY-MM-DD 형식이어야 합니다.")
                if not str((r or {}).get("sourceUrl", "")).startswith("http"):
                    errors.append(f"market.json[{code}] {pid}: sourceUrl 이 http(s) 주소가 아닙니다.")
                if (r or {}).get("prev") is None and not r.get("prevNote"):
                    warnings.append(f"market.json[{code}] {pid}: 이전 기준값(prev)이 없어 이전 기간 열이 '—' 로 보입니다.")
        if count < 3:
            warnings.append(f"market.json periods.{pid}: 행이 {count}개뿐입니다.")


HISTORY = {"data": None}

# 상단 내비게이션은 5개 대표 메뉴로 각 페이지 HTML 에 직접 적혀 있습니다.
# 메뉴 정의는 tools/nav_spec.py 한 곳에 있고, tools/apply_nav.py · tools/i18n_pages.py ·
# tools/build_tax_pages.py 가 그 정의를 그대로 씁니다. 여기서는 페이지마다 메뉴가
# 빠지지 않았는지만 확인합니다.
# 생활·엔터 도구(lotto·saju·music·creator·style·links)는 상단 5번째 섹션 '크리에이터 · 라이프'로
# 모았고(2026-11-28), 푸터에서는 같은 링크를 걷어냈습니다. 여기서는 전문 메뉴만 확인합니다.
NAV_REQUIRED = ("market.html", "salary.html", "tax.html", "biz.html",
                "forms.html", "law.html", "seller.html", "freight.html",
                "sourcing.html", "realestate.html", "mfg-cost.html", "resell.html", "review-reply.html", "exhibitions.html", "trade-directory.html", "trade-sites-36.html",
                "seller-seo.html", "seller-margin.html", "seller-thumb.html",
                "insurance.html", "sitemap.html", "about.html", "ad.html", "contact.html",
                "saju.html", "lotto.html", "music.html", "creator.html", "adsense.html", "margin-kr.html", "travel-duty.html", "customs-duty.html", "jeonse-guarantee.html", "cbam-calculator.html", "car-tax.html", "health-dependent.html", "card-deduction.html", "rent-credit.html", "pension-credit.html", "donation-credit.html", "education-credit.html", "child-tax-credit.html", "itlg.html", "visa-work.html", "style.html", "links.html")


def validate_nav():
    missing = []
    for name in sorted(os.listdir(ROOT)):
        if not name.endswith(".html") or name.startswith("."):
            continue
        path = os.path.join(ROOT, name)
        try:
            with open(path, encoding="utf-8") as f:
                body = f.read()
        except OSError:
            continue
        if 'id="site-nav"' not in body:
            continue
        for target in NAV_REQUIRED:
            # global.html#portal 처럼 해시로 들어가는 링크도 그 페이지 링크로 봅니다.
            if f'href="{target}"' not in body and f'href="{target}#' not in body:
                missing.append(f"{name}: 내비에 {target} 링크가 없습니다.")
    spec_path = os.path.join(ROOT, "tools", "nav_spec.py")
    try:
        with open(spec_path, encoding="utf-8") as f:
            spec = f.read()
        for target in NAV_REQUIRED:
            if f'"{target}"' not in spec and f'"{target}#' not in spec:
                missing.append(f"tools/nav_spec.py: 내비에 {target} 링크가 없습니다.")
    except OSError:
        missing.append("tools/nav_spec.py 를 읽지 못했습니다.")
    warnings.extend(missing)
    return missing



def validate_history(path_name="market-history.json"):
    """일별 스냅샷 파일은 날짜별로 한 건씩 쌓입니다. 없으면 알리기만 합니다."""
    path = os.path.join(DATA, path_name)
    if not os.path.exists(path):
        warnings.append("market-history.json 이 없습니다. 일별 스냅샷이 쌓이지 않습니다.")
        return None
    try:
        with open(path, encoding="utf-8") as f:
            hist = json.load(f)
    except json.JSONDecodeError as e:
        errors.append(f"market-history.json: JSON 형식 오류 ({e})")
        return None
    snaps = hist.get("snapshots")
    if not isinstance(snaps, list) or not snaps:
        errors.append("market-history.json: snapshots 가 비어 있습니다.")
        return None
    seen = set()
    for i, s in enumerate(snaps):
        d = (s or {}).get("date")
        try:
            datetime.date.fromisoformat(d or "")
        except Exception:
            errors.append(f"market-history.json snapshots[{i}]: date 는 YYYY-MM-DD 형식이어야 합니다.")
        if d in seen:
            errors.append(f"market-history.json: date '{d}' 스냅샷이 중복됩니다.")
        seen.add(d)
        if not isinstance((s or {}).get("values"), dict) or not s.get("values"):
            errors.append(f"market-history.json snapshots[{d or i}]: values 가 비어 있습니다.")
    HISTORY["data"] = hist
    return hist


def validate_series(path_name="market-series.json", market=None):
    """품목별 그래프용 실제 일별 종가 파일.
    값이 비어 있거나 날짜가 뒤섞인 행은 오류로 잡습니다(가짜 곡선 방지)."""
    path = os.path.join(DATA, path_name)
    if not os.path.exists(path):
        warnings.append("market-series.json 이 없습니다. 품목별 그래프가 실측 기준점만으로 그려집니다.")
        return None
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except json.JSONDecodeError as e:
        errors.append(f"market-series.json: JSON 형식 오류 ({e})")
        return None
    series = doc.get("series")
    if not isinstance(series, dict) or not series:
        errors.append("market-series.json: series 가 비어 있습니다.")
        return None
    codes = set()
    if market:
        codes = {r.get("code") for r in (market.get("oilFx") or []) + (market.get("commodities") or [])}
    for code, s in series.items():
        s = s or {}
        for k in ["unit", "sourceName", "sourceUrl", "points"]:
            if not s.get(k):
                errors.append(f"market-series.json[{code}]: '{k}' 값이 비어 있습니다.")
        if not str(s.get("sourceUrl", "")).startswith("http"):
            errors.append(f"market-series.json[{code}]: sourceUrl 이 http(s) 주소가 아닙니다.")
        pts = s.get("points") or []
        if len(pts) < 2:
            errors.append(f"market-series.json[{code}]: 점이 {len(pts)}개뿐입니다.")
            continue
        prev = ""
        for i, p in enumerate(pts):
            if not isinstance(p, list) or len(p) != 2:
                errors.append(f"market-series.json[{code}]: points[{i}] 형식이 [날짜, 값] 이 아닙니다.")
                continue
            d, v = p[0], p[1]
            try:
                datetime.date.fromisoformat(str(d))
            except Exception:
                errors.append(f"market-series.json[{code}]: points[{i}] 날짜 형식 오류({d}).")
                continue
            if not isinstance(v, (int, float)) or v != v:
                errors.append(f"market-series.json[{code}]: points[{i}] 값이 숫자가 아닙니다.")
            if d <= prev:
                errors.append(f"market-series.json[{code}]: points[{i}] 날짜가 오름차순이 아닙니다({prev} → {d}).")
            prev = d
        if codes and code not in codes:
            warnings.append(f"market-series.json[{code}]: 시황표(market.json)에 없는 코드입니다.")
    doc["_codes"] = len(codes)
    return doc


def write_market_series_fallback(doc):
    with open(os.path.join(DATA, "market-series.fallback.js"), "w", encoding="utf-8") as f:
        f.write("/* 자동 생성 파일입니다. 직접 수정하지 말고 data/market-series.json 을 고친 뒤 tools/build.py 를 실행하세요. */\n")
        f.write("window.__FALLBACK_SERIES__ = ")
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")


def write_market_fallback(market):
    with open(os.path.join(DATA, "market.fallback.js"), "w", encoding="utf-8") as f:
        f.write("/* 자동 생성 파일입니다. 직접 수정하지 말고 data/market.json 을 고친 뒤 tools/build.py 를 실행하세요. */\n")
        f.write("window.__FALLBACK_MARKET__ = ")
        json.dump(market, f, ensure_ascii=False, indent=1)
        f.write(";\n")


def validate_glossary(g):
    """market-glossary.json 은 '용어·제품 상식' 탭의 원본입니다.
    항목마다 분류·요약·출처가 있어야 화면이 비지 않습니다."""
    cats = [c.get("id") for c in g.get("categories") or []]
    if not cats:
        errors.append("market-glossary.json: categories 가 비어 있습니다.")
    seen = set()
    for i, e in enumerate(g.get("entries") or []):
        label = e.get("id") or f"#{i}"
        for k in ["id", "term", "ko", "cat", "summary"]:
            if not e.get(k):
                errors.append(f"market-glossary.json[{label}]: '{k}' 값이 비어 있습니다.")
        if e.get("id") in seen:
            errors.append(f"market-glossary.json: id '{e.get('id')}' 가 중복됩니다.")
        seen.add(e.get("id"))
        if e.get("cat") not in cats:
            errors.append(f"market-glossary.json[{label}]: 알 수 없는 분류 '{e.get('cat')}'")
        if not (e.get("sources") or []):
            warnings.append(f"market-glossary.json[{label}]: 출처가 없습니다.")
        for s in e.get("sources") or []:
            if not str(s.get("url", "")).startswith("http"):
                errors.append(f"market-glossary.json[{label}]: 출처 url 이 http(s) 주소가 아닙니다.")
        o = e.get("origin") or {}
        if o and not str(o.get("url", "")).startswith("http"):
            errors.append(f"market-glossary.json[{label}]: origin.url 이 http(s) 주소가 아닙니다.")


def write_glossary_fallback(g):
    with open(os.path.join(DATA, "market-glossary.fallback.js"), "w", encoding="utf-8") as f:
        f.write("/* 자동 생성 파일입니다. 직접 수정하지 말고 data/market-glossary.json 을 고친 뒤 tools/build.py 를 실행하세요. */\n")
        f.write("window.__FALLBACK_GLOSSARY__ = ")
        json.dump(g, f, ensure_ascii=False, indent=1)
        f.write(";\n")


def write_fallbacks(site, articles):
    # 화면용 사본도 한국어판에는 한국어로 발행되는 기사만 넣습니다.
    ko_articles = [a for a in articles if "ko" in article_locales(a)]
    with open(os.path.join(DATA, "articles.fallback.js"), "w", encoding="utf-8") as f:
        f.write("/* 자동 생성 파일입니다. 직접 수정하지 말고 data/articles.json 을 고친 뒤 tools/build.py 를 실행하세요. */\n")
        f.write("window.__ARTICLES__ = ")
        json.dump(ko_articles, f, ensure_ascii=False, indent=1)
        f.write(";\n")
    with open(os.path.join(DATA, "site.fallback.js"), "w", encoding="utf-8") as f:
        f.write("/* 자동 생성 파일입니다. data/site.json 을 고친 뒤 tools/build.py 를 실행하세요. */\n")
        f.write("window.__SITE__ = ")
        json.dump(site, f, ensure_ascii=False, indent=1)
        f.write(";\n")


def rfc822(iso):
    d = datetime.datetime.fromisoformat(iso)
    if d.tzinfo is None:
        d = d.replace(tzinfo=datetime.timezone(datetime.timedelta(hours=9)))
    return d.strftime("%a, %d %b %Y %H:%M:%S %z")


def write_feed(site, articles):
    base = (site.get("baseUrl") or "").rstrip("/")
    b = site["brand"]
    # 한국어 피드에는 한국어로 발행되는 기사만 싣습니다(다른 언어 전용 기사 제외).
    ko_articles = [a for a in articles if "ko" in article_locales(a)]
    items = []
    for a in sorted(ko_articles, key=lambda x: x["publishedAt"], reverse=True)[:20]:
        link = f"{base}/a/{a['id']}.html"
        items.append(f"""    <item>
      <title>{html.escape(a['title'])}</title>
      <link>{html.escape(link)}</link>
      <guid isPermaLink="true">{html.escape(link)}</guid>
      <pubDate>{rfc822(a['publishedAt'])}</pubDate>
      <category>{html.escape(next((c['label'] for c in site['categories'] if c['id'] == a['category']), a['category']))}</category>
      <description>{html.escape(a['deck'])}</description>
    </item>""")
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%a, %d %b %Y %H:%M:%S %z")
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{html.escape(b['name'])} — {html.escape(b['tagline'])}</title>
    <link>{html.escape(base)}/</link>
    <atom:link href="{html.escape(base)}/feed.xml" rel="self" type="application/rss+xml"/>
    <description>{html.escape(b['description'])}</description>
    <language>ko</language>
    <lastBuildDate>{now}</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""
    with open(os.path.join(ROOT, "feed.xml"), "w", encoding="utf-8") as f:
        f.write(xml)


# 다국어 사이트맵: 같은 페이지의 네 언어 주소를 hreflang 으로 묶습니다.
SITEMAP_LANGS = [("", "ko"), ("en", "en"), ("zh", "zh-Hans"), ("ja", "ja")]
LANG_FOLDER = {"ko": "", "en": "en", "zh": "zh", "ja": "ja"}
HREFLANG = {"ko": "ko", "en": "en", "zh": "zh-Hans", "ja": "ja"}


# 검색엔진·소셜 미리보기 봇을 모두 명시적으로 허용합니다.
# IndexNow 로 알린 URL 을 Bing·Yahoo·DuckDuckGo·Naver 가 바로 크롤링할 수 있어야 하고,
# 바이두(Baiduspider)·네이버(Yeti)는 robots.txt 에 자기 이름이 있을 때 수집을 확실히 시작합니다.
ROBOTS_AGENTS = (
    # 주요 검색엔진
    "Googlebot", "Googlebot-News", "Googlebot-Image", "Googlebot-Video",
    "Bingbot", "msnbot",
    "Baiduspider", "Baiduspider-image", "Baiduspider-video",
    "Sogou web spider", "Sogou inst spider", "360Spider", "YisouSpider", "PetalBot",
    "Yeti", "Daumoa",
    "YandexBot", "SeznamBot",
    "DuckDuckBot", "DuckDuckGo-Favicons-Bot",
    "Applebot", "Slurp",
    # 소셜·메신저 미리보기 (LINE·위챗·카카오톡 카드 썸네일 수집)
    "facebookexternalhit", "Twitterbot", "LinkedInBot", "KakaoTalk-Scrap", "Line",
)

# AI 검색·인용 크롤러(GEO·AEO) — 생성형 검색이 우리 기사를 읽고 인용할 수 있게 명시 허용합니다.
# robots.txt 에 자기 이름이 없으면 보수적으로 수집을 피하는 봇이 있어, 이름을 하나씩 적어 둡니다.
ROBOTS_AI_AGENTS = (
    # OpenAI — 학습(GPTBot) · 검색 색인(OAI-SearchBot) · 사용자 요청 대신 읽기(ChatGPT-User)
    "GPTBot", "OAI-SearchBot", "ChatGPT-User",
    # Perplexity — 색인(PerplexityBot) · 사용자 질문 대신 읽기(Perplexity-User)
    "PerplexityBot", "Perplexity-User",
    # Anthropic — 크롤러(ClaudeBot) · 예전 이름(anthropic-ai·Claude-Web)
    "ClaudeBot", "anthropic-ai", "Claude-Web",
    # Google — Gemini 학습·그라운딩 범위(Google-Extended) · Vertex AI(Google-CloudVertexBot)
    "Google-Extended", "Google-CloudVertexBot",
    # Apple — Apple Intelligence 학습 범위
    "Applebot-Extended",
    # 기타 생성형 검색·에이전트
    "Amazonbot", "meta-externalagent", "CCBot",
)


def robots_txt(base):
    """robots.txt 본문. 모든 경로 허용 + AI 크롤러 명시 + 사이트맵·llms.txt 안내."""
    lines = [
        "# INSIGHT BRIEF — https://insightbriefnews.com",
        "# 한국어(/) · English(/en/) · 中文(/zh/) · 日本語(/ja/) 전 경로를 모든 크롤러에 허용합니다.",
        "",
        "User-agent: *",
        "Allow: /",
        "",
        "# 검색엔진·메신저 미리보기 봇 명시",
    ]
    for agent in ROBOTS_AGENTS:
        lines += [f"User-agent: {agent}", "Allow: /", ""]
    lines += ["# AI 검색·인용 크롤러 (GEO·AEO) — 기사 인용·요약 허용", ""]
    for agent in ROBOTS_AI_AGENTS:
        lines += [f"User-agent: {agent}", "Allow: /", ""]
    lines += [
        f"# AI 크롤러용 사이트 안내: {base}/llms.txt",
        f"Sitemap: {base}/sitemap.xml",
        f"Sitemap: {base}/news-sitemap.xml",
        "",
    ]
    return "\n".join(lines)


# AI 검색 엔진이 읽는 llms.txt 에 실을 무료 도구 목록 (경로, 한 줄 설명)
LLMS_TOOLS = (
    ("market.html", "원자재·해상운임·재생원자재 시황판 — 유가·환율, 중국 3대 선물거래소, SCFI·CCFI, 한국환경공단 재활용가능자원 공시"),
    ("geo.html", "AI 검색(GEO·AEO) 진단기 — 100점 GEO 점수·감점 사유·FAQPage JSON-LD 생성"),
    ("salary.html", "2027 급여·4대보험·연차·국민연금·실업급여 계산기"),
    ("tax.html", "세무·결산 자체처리 툴 — 부가세·원천세·분개·결산(입력값은 브라우저에만)"),
    ("law.html", "법률·판례 리포트 — 법령 원문 확인 + 4단 대응 리포트"),
    ("insurance.html", "실손 4·5세대 전환 손익·보험 청구 서류·자차 vs 자비 계산기"),
    ("biz.html", "1인 사업자 툴 9종 — 견적서·마진·수입원가·계약서·무역서식·자금흐름"),
    ("realestate.html", "부동산·토지 인사이트 — 전세가율·갭투자·DSR/LTV·취득세·맹지 판독"),
    ("resell.html", "해외직구·중고 리셀 마진 계산기 — 정산액·순수익·손익분기 매입가"),
    ("sourcing.html", "B2B·B2C·C2C 글로벌 소싱 집 앞 도착원가 계산기(관부가세 포함)"),
    ("freight.html", "해상운임·수입물류비(Landing Cost) 선사 비교 계산기"),
    ("mfg-cost.html", "직접생산 vs 외주가공 원가 산출기 — 사출 성형 원가·BEP"),
    ("investment.html", "투자 분석 센터 — 수익률·평단가·배당·채권 YTM·자산배분 7종"),
    ("forms.html", "서식 138종 — 근로계약서·B/L·원산지증명·사업계획서·A4 PDF"),
    ("global.html", "글로벌 무역·출장 툴 — 4개국어 무역 이메일·출장비·해외 기업 조회"),
    ("exhibitions.html", "전세계 전시회 캘린더 — 플라스틱·산업·IT·뷰티 일정"),
    ("trade-directory.html", "무역 조회 사이트 30선 — 관세·원산지·바이어·물류·지재권 조회 창구"),
    ("trade-sites-36.html", "바이어 발굴 사이트 36선 — 8묶음 36곳·6단계 발굴 순서"),
    ("review-reply.html", "리뷰 답글 생성기 — 네이버 플레이스·배달앱·구글맵"),
    ("travel-duty.html", "여행자 휴대품 관세 계산기 — 800달러 면세한도·간이세율·자진신고 감면"),
    ("customs-duty.html", "해외직구 관부가세 계산기 — 목록통관 150달러·미국 200달러·합산과세"),
    ("jeonse-guarantee.html", "전세보증보험 보증료 계산기 — 가입한도·공시가 126%·HUG·HF·SGI 비교"),
    ("cbam-calculator.html", "EU CBAM 인증서 비용 계산기 — 기본값 vs 실측·2026~2034 무상할당 폐지"),
    ("car-tax.html", "자동차세 계산기 — 12월 2기분·차령 경감·1월 연납 절감액"),
    ("health-dependent.html", "건강보험 피부양자 자격 계산기 — 소득 2,000만원·재산 5.4억 탈락 판정"),
    ("card-deduction.html", "신용카드 등 소득공제 계산기 — 총급여 25% 문턱·자녀 가산 한도·12월 카드 전략"),
    ("medical-credit.html", "의료비 세액공제 계산기 — 실손보험금 차감·총급여 3% 문턱·700만 한도"),
    ("health-continuation.html", "건강보험 임의계속가입 보험료 계산기 — 퇴직 후 36개월·50% 경감·지역보험료 비교"),
    ("rent-credit.html", "월세 세액공제 계산기 — 전입일 일할·주말부부 배우자·2027년 1,400만 원 한도"),
    ("pension-credit.html", "연금저축·IRP 세액공제 계산기 — 12월 31일 마감·남은 한도·ISA 만기 전환·결정세액 한도"),
    ("donation-credit.html", "기부금 세액공제 계산기 — 12월 31일 마감·고향사랑 40%·10년 이월공제"),
    ("education-credit.html", "교육비 세액공제 계산기 — 자녀 300만·900만 한도·초등 예능학원·학자금대출"),
    ("child-tax-credit.html", "자녀세액공제 계산기 — 9세 이상 25·55·95만·출산·입양 30·50·70만·2017년생 제외"),
    ("mortgage-interest.html", "장기주택저당차입금 이자상환액 소득공제 계산기 — 주담대 이자 600만~2,000만 원 한도·2027 실거주 요건 3년 유예"),
    ("cheongyak-score.html", "주택청약 가점 계산기 — 무주택기간 32·부양가족 35·청약통장 17점(84점 만점)·2026.11.24 같이 거주 요건"),
    ("insurance-credit.html", "보험료 세액공제 계산기 — 일반 보장성 12%·장애인전용 15%(각 연 100만 원)·실손·자동차보험·12월 31일 마감·표준세액공제 비교"),
    ("freelance-withholding.html", "프리랜서 원천징수 계산기 2027 — 3.3%→2.2%(2027.1.1 지급분부터)·지급일 기준·3% 유지 업종·실수령액·원천세 기한"),
    ("sme-tax-relief.html", "중소기업 취업자 소득세 감면 계산기 2027 — 지방우대 1~4권역별 청년 90%·5~10년, 청년 외 3년·70~90%, 연 200만 원 한도·감면 종료일·근로소득세액공제 조정"),
    ("national-pension.html", "국민연금 보험료 계산기 2027 — 1월 1일부터 10%(근로자 5%·지역 10%)·상한 659만 원·하한 41만 원·2026년 9.5% 대비 인상액·저소득 지역가입자 50% 지원·청년 첫 보험료 41,000원"),
    ("first-home-tax.html", "생애최초 취득세 감면 계산기 2027 — 40세 미만 300만 원·주거용 오피스텔 포함·취득세율 1~3% 누진/4%·지방교육세·농어촌특별세·2026년 종전 규정 비교"),
    ("itlg.html", "ITLG 가짜 토큰 판별기 — Base·Solana 사칭 주소 확인·보유 수량 시나리오·P2P 5단계 체크리스트"),
    ("seller.html", "셀러 무료툴 — 썸네일·상세페이지 860·SEO 분석·QR/UTM"),
    ("seller-seo.html", "상품명 SEO·상세 카피 생성기 — 상품명 5종·헤드라인·FAQ·태그"),
    ("seller-margin.html", "경쟁사 가격·수수료·마진 시뮬레이터 — 원가 상한·손익분기 ROAS"),
    ("seller-thumb.html", "썸네일 배지·리사이즈 툴 — 1000×1000 합성·PNG/JPG"),
)


def write_llms_txt(site, articles):
    """llms.txt — AI 검색 엔진이 우리 사이트를 한 번에 이해하는 안내문.

    llmstxt.org 권장 형식(Markdown: H1 → 인용 요약 → 섹션별 링크 목록)을 따릅니다.
    값은 data/site.json·data/articles.json 의 공개 정보만 쓰고,
    개인정보·실제 회사명·카페 출처는 넣지 않습니다.
    """
    base = (site.get("baseUrl") or "https://insightbriefnews.com").rstrip("/")
    b = site.get("brand") or {}
    name = b.get("name") or "INSIGHT BRIEF"
    tagline = b.get("tagline") or ""
    desc = b.get("description") or ""
    email = b.get("email") or ""

    quote = f"{tagline} — {desc}" if tagline and not desc.startswith(tagline) else (desc or tagline)
    lines = [
        f"# {name} (insightbriefnews.com)",
        "",
        f"> {quote}",
        "> An independent research webzine (economy, trade & commodities, AI, industrial safety). Free to read — no paywall.",
        "",
        f"- 발행: {name} (인사이트 브리프) · {base}",
        "- 성격: 인터넷신문 등록 언론사가 아닌 독립 미디어. 모든 기사 무료 열람(페이월·회원가입 없음).",
        "- 언어: 한국어(/), English(/en/), 中文(/zh/), 日本語(/ja/) — 같은 기사를 4개 언어로 발행합니다.",
        "- 인용 표기: 기사 제목 · 발행일 · 원문 주소(https://insightbriefnews.com/a/{id}.html)를 함께 적어 주세요.",
        "- 숫자는 공개 출처(정부·거래소·기관 발표)와 기준일을 기사 안에 적습니다. 기준일이 다른 값을 섞지 마세요.",
    ]
    if email:
        lines.append(f"- 문의: {email}")
    lines += [
        "",
        "## 언어별 주소",
        "",
        f"- [한국어 기본판]({base}/): 기준판. 새 기사가 가장 먼저 올라갑니다.",
        f"- [English]({base}/en/)",
        f"- [中文]({base}/zh/)",
        f"- [日本語]({base}/ja/)",
        "",
        "## 주요 카테고리",
        "",
    ]
    for c in site.get("categories") or []:
        en = c.get("en") or ""
        d = c.get("desc") or ""
        label = c.get("label") or ""
        head = f"{label} ({en})" if en else label
        lines.append(f"- [{head}]({base}/?cat={c.get('id')}): {d}")
    lines += [
        "",
        "## 무료 도구 (회원가입·결제 없음, 계산은 브라우저 안에서만)",
        "",
    ]
    for path, note in LLMS_TOOLS:
        lines.append(f"- [{path[:-5]}]({base}/{path}): {note}")
    lines += [
        "",
        "## 기사 목록 · 피드",
        "",
        f"- [RSS feed]({base}/feed.xml): 최신 한국어 기사 20건",
        f"- [sitemap.xml]({base}/sitemap.xml): 4개국어 전체 주소(hreflang 포함)",
        f"- [전체 지면 목록]({base}/sitemap.html)",
        "",
        "## 최근 리포트",
        "",
    ]
    ko = [a for a in articles if "ko" in article_locales(a)]
    for a in sorted(ko, key=lambda x: x["publishedAt"], reverse=True)[:8]:
        lines.append(f"- [{a['title']}]({base}/a/{a['id']}.html) — {a['publishedAt'][:10]}")
    lines.append("")

    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("  llms.txt (AI 크롤러용 사이트 안내문)")


def write_sitemap(site, articles):
    base = (site.get("baseUrl") or "").rstrip("/")
    today = datetime.date.today().isoformat()
    pages = [
        ("index.html", "1.0"),        ("market.html", "0.9"),
        ("lotto.html", "0.8"),
        ("saju.html", "0.8"),
        ("music.html", "0.8"),
        ("creator.html", "0.8"),
        ("adsense.html", "0.8"),
        ("margin-kr.html", "0.8"),
    ("travel-duty.html", "0.9"),
        ("travel-duty.html", "0.9"),
        ("customs-duty.html", "0.9"),
        ("jeonse-guarantee.html", "0.9"),
        ("cbam-calculator.html", "0.9"),
        ("car-tax.html", "0.9"),
        ("health-dependent.html", "0.9"),
        ("card-deduction.html", "0.9"),
        ("medical-credit.html", "0.9"),
        ("health-continuation.html", "0.9"),
        ("rent-credit.html", "0.9"),
        ("pension-credit.html", "0.9"),
        ("donation-credit.html", "0.9"),
        ("education-credit.html", "0.9"),
        ("child-tax-credit.html", "0.9"),
        ("mortgage-interest.html", "0.9"),
        ("cheongyak-score.html", "0.9"),
        ("insurance-credit.html", "0.9"),
        ("freelance-withholding.html", "0.9"),
        ("sme-tax-relief.html", "0.9"),
        ("national-pension.html", "0.9"),
        ("first-home-tax.html", "0.9"),
        ("itlg.html", "0.9"),
        ("visa-work.html", "0.9"),
        ("style.html", "0.8"),
        ("freight.html", "0.8"),
        ("realestate.html", "0.8"),
        ("investment.html", "0.9"),
        ("stock-profit.html", "0.8"),
        ("stock-avg.html", "0.8"),
        ("stock-target.html", "0.8"),
        ("stock-dividend.html", "0.8"),
        ("bond-ytm.html", "0.8"),
        ("bond-price.html", "0.8"),
        ("portfolio.html", "0.8"),
        ("review-reply.html", "0.9"),
        ("seller-seo.html", "0.9"),
        ("seller-margin.html", "0.9"),
        ("seller-thumb.html", "0.9"),
        ("geo.html", "0.9"),
        ("area-marketing.html", "0.9"),
        ("sourcing.html", "0.8"),
        ("mfg-cost.html", "0.8"),
        ("resell.html", "0.8"),
        ("salary.html", "0.8"),
        ("tax.html", "0.8"),
        ("biz.html", "0.8"),
        ("global.html", "0.8"),
        ("exhibitions.html", "0.8"),
        ("trade-directory.html", "0.9"),
        ("trade-sites-36.html", "0.9"),
        ("forms.html", "0.8"),
        ("law.html", "0.8"),
        ("insurance.html", "0.8"),
        ("seller.html", "0.8"),
        ("experts.html", "0.8"),
        ("links.html", "0.5"),
        ("sea.html", "0.8"),
        ("store.html", "0.9"),
        ("db-partners.html", "0.7"),
        ("sea-photobook.html", "0.8"),
        ("sitemap.html", "0.6"),
        ("pro.html", "0.6"),
        ("a/", "0.9"),
        ("ad.html", "0.5"),
        ("about.html", "0.4"),
        ("contact.html", "0.4"),
        ("privacy.html", "0.3"),
        ("terms.html", "0.3"),
        ("affiliate-disclosure.html", "0.3"),
    ]
    # 한국어 단일 페이지 — 4개국어 복제가 없는 페이지는 ko 주소만 넣습니다.
    # (없는 /en·/zh·/ja 주소를 사이트맵에 넣으면 검색엔진이 404 를 받습니다.)
    KO_ONLY_PAGES = {"db-partners.html", "medical-credit.html", "mortgage-interest.html", "cheongyak-score.html", "insurance-credit.html", "freelance-withholding.html", "sme-tax-relief.html", "national-pension.html", "first-home-tax.html"}
    groups = [(path, today, prio, (["ko"] if path in KO_ONLY_PAGES else list(LANG_FOLDER)))
              for path, prio in pages]
    # 기사는 그 기사가 실제로 발행된 언어만 사이트맵·hreflang 에 넣습니다.
    # (영어 전용 기사의 한국어 주소를 넣으면 없는 페이지를 가리키게 됩니다.)
    for a in articles:
        groups.append((f"a/{a['id']}.html", a["publishedAt"][:10], "0.8", article_locales(a)))
    # SEA 곡별 페이지 + 곡 디스코그래피 허브 — tools/build_sea_songs.py 가 만듭니다.
    # 곡별 페이지는 본문 250~300자짜리 얇은 쪽이라 **사이트맵에서 빼고 noindex** 입니다(2026-12-15).
    # 사이트맵 1,135개 중 177개가 곡 페이지였고, 애드센스가 '가치가 별로 없는 콘텐츠'로
    # 사이트를 반려한 신호 중 하나였습니다. 링크는 남기고(독자 동선) 색인만 뺍니다.
    # 다시 색인하려면 SEA_SONG_PAGES_INDEXED = True 로 바꾸고 build_sea_songs.py 의
    # ROBOTS_SONG 도 같이 지우세요.
    SEA_SONG_PAGES_INDEXED = False
    sea_hub = [lang for lang, folder in LANG_FOLDER.items()
               if os.path.isfile(os.path.join(ROOT, folder, "sea", "index.html"))]
    if sea_hub:
        groups.append(("sea/index.html", today, "0.7", sea_hub))
    sea_songs = {}  # 곡 번호 -> 그 곡 페이지가 있는 언어
    for lang, folder in LANG_FOLDER.items():
        sea_dir = os.path.join(ROOT, folder, "sea")
        if not os.path.isdir(sea_dir):
            continue
        for name in os.listdir(sea_dir):
            m = re.match(r"song-(\d+)\.html$", name)
            if m:
                sea_songs.setdefault(int(m.group(1)), []).append(lang)
    for _n in (sorted(sea_songs) if SEA_SONG_PAGES_INDEXED else []):
        groups.append((f"sea/song-{_n:02d}.html", today, "0.6", sea_songs[_n]))

    def url_for(folder, path):
        """index.html 은 폴더 주소(/ , /en/ 등)로 씁니다 — /index.html 로 끝나는 중복 주소를 만들지 않습니다."""
        if path == "index.html":
            return f"{base}/{folder}/" if folder else f"{base}/"
        if path.endswith("/index.html"):
            sub = path[:-len("index.html")]
            return f"{base}/{folder}/{sub}" if folder else f"{base}/{sub}"
        return f"{base}/{folder}/{path}" if folder else f"{base}/{path}"

    rows = []
    for path, mod, prio, locales in groups:
        folders = [(LANG_FOLDER[l], HREFLANG[l]) for l in ALL_LANGS if l in locales]
        if not folders:
            continue
        # 이 페이지가 실제로 있는 언어끼리만 서로를 가리킵니다(상호 참조).
        alts = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{hl}" href="{html.escape(url_for(f, path))}"/>'
            for f, hl in folders
        )
        default_folder = LANG_FOLDER["ko"] if "ko" in locales else folders[0][0]
        alts += (f'\n    <xhtml:link rel="alternate" hreflang="x-default" '
                 f'href="{html.escape(url_for(default_folder, path))}"/>')
        for folder, _hl in folders:
            rows.append(
                f"  <url><loc>{html.escape(url_for(folder, path))}</loc>"
                f"<lastmod>{mod}</lastmod><priority>{prio}</priority>{alts}</url>"
            )
    # 카테고리 필터 주소(?cat=)는 사이트맵에서 뺍니다(2026-12-07).
    # 홈과 같은 정적 HTML 한 장으로 서비스되므로 원본 HTML 의 canonical 이 홈을 가리킵니다.
    # 색인해 달라고 제출하면서 동시에 '홈의 사본'이라고 말하던 자기모순을 없애고,
    # 필터 화면은 화면 안 링크·검색으로 들어오게 둡니다(렌더 후 canonical 은 자기 주소).
    # 파나마 운하 3D 인터랙티브 기사(2027-01-02) — /panama-3d/ 아래 언어별 하위 폴더 구조라
    # 일반 url_for(/{lang}/...) 규칙 밖이라 따로 넣습니다.
    if os.path.isfile(os.path.join(ROOT, "panama-3d", "index.html")):
        panama_locales = [("ko", "", "panama-3d/"), ("en", "en/", "panama-3d/en/"),
                          ("zh", "zh/", "panama-3d/zh/"), ("ja", "ja/", "panama-3d/ja/")]
        p_alts = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{base}/{sub}"/>'
            for l, _f, sub in panama_locales
        ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{base}/panama-3d/"/>'
        for _l, _f, sub in panama_locales:
            rows.append(
                f"  <url><loc>{base}/{sub}</loc><lastmod>{today}</lastmod><priority>0.9</priority>{p_alts}</url>"
            )
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
{chr(10).join(rows)}
</urlset>
"""
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)

    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots_txt(base))


ARTICLE_PAGE_MARK = "<!-- generated by tools/build.py — 직접 수정하지 말고 data/articles.json 을 고친 뒤 빌드하세요. -->"
ARTICLE_REDIRECT_MARK = "<!-- generated by tools/build.py — 다른 언어 전용 기사 안내 페이지(한국어판 리다이렉트) -->"
HEAD_RE = re.compile(r"<title>.*?<meta name=\"twitter:card\"[^>]*>", re.S)
NOSCRIPT_RE = re.compile(r"<noscript[^>]*>.*?</noscript>", re.S)
REL_ATTR_RE = re.compile(r'\b(href|src)="([^"]*)"')
ABSOLUTE_PREFIXES = ("#", "http://", "https://", "//", "mailto:", "tel:", "data:", "javascript:")


def prefix_relative_urls(markup, prefix):
    """a/ 폴더 안에서도 상대 경로가 루트를 가리키도록 href·src 값을 한 단계 올립니다.
    이미 절대 주소(https://, //), 앵커(#), mailto: 등은 그대로 둡니다."""
    def repl(m):
        tag, val = m.group(1), m.group(2)
        v = val.strip()
        if not v or v.startswith(ABSOLUTE_PREFIXES) or v.startswith("/"):
            return m.group(0)
        # 홈 폴더 주소('./')는 한 단계 올리고, 앵커·질의는 폴더 기준으로 유지합니다.
        if v in ("./", "."):
            return f'{tag}="{prefix}"'
        if v.startswith("./"):
            return f'{tag}="{prefix}{v[2:]}"'
        return f'{tag}="{prefix}{v}"'
    return REL_ATTR_RE.sub(repl, markup)


def article_og_image(site, a):
    base = (site.get("baseUrl") or "").rstrip("/")
    cover = str(a.get("coverImage") or "").strip()
    if cover and not re.match(r"^[a-z]+://", cover, re.I):
        cover = base + "/" + cover.lstrip("/")
    return cover or f"{base}/assets/img/og.png"


def article_head(site, a):
    """SNS(X·스레드·카톡)가 읽는 기사별 메타 태그."""
    e = html.escape
    base = (site.get("baseUrl") or "").rstrip("/")
    name = site["brand"].get("name") or "INSIGHT BRIEF"
    url = f"{base}/a/{a['id']}.html"
    title = a["title"]
    desc = a.get("deck") or ""
    image = article_og_image(site, a)
    cat = next((c for c in site.get("categories", []) if c["id"] == a.get("category")), {})
    tags = "".join(
        f'\n<meta property="article:tag" content="{e(t)}">' for t in (a.get("tags") or [])[:6]
    )
    return (
        f'<title>{e(title)} — {e(name)}</title>\n'
        f'<meta name="description" content="{e(desc)}">\n'
        '<meta name="robots" content="max-image-preview:large">\n'
        '<meta name="theme-color" content="#17140f">\n'
        f'<link rel="canonical" href="{e(url)}">\n'
        '<meta property="og:type" content="article">\n'
        f'<meta property="og:site_name" content="{e(name)}">\n'
        '<meta property="og:locale" content="ko_KR">\n'
        f'<meta property="og:title" content="{e(title)}">\n'
        f'<meta property="og:description" content="{e(desc)}">\n'
        f'<meta property="og:image" content="{e(image)}">\n'
        '<meta property="og:image:width" content="1600">\n'
        '<meta property="og:image:height" content="900">\n'
        f'<meta property="og:url" content="{e(url)}">\n'
        f'<meta property="article:published_time" content="{e(a["publishedAt"])}">\n'
        f'<meta property="article:modified_time" content="{e(a.get("updatedAt") or a["publishedAt"])}">\n'
        f'<meta property="article:section" content="{e(cat.get("label", ""))}">{tags}\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:title" content="{e(title)}">\n'
        f'<meta name="twitter:description" content="{e(desc)}">\n'
        f'<meta name="twitter:image" content="{e(image)}">'
    )


def article_faq_noscript(a, lang="ko"):
    """본문에 FAQ 블록(Q./A.)이 있으면 JavaScript 없이도 보이는 FAQ 로 그립니다.

    FAQPage 구조화 데이터는 화면에 보이는 질문·답변과 내용이 같아야 하므로
    (Google 구조화 데이터 기본 요건) 크롤러·AI 봇이 읽는 noscript 에도 같은 문장을 넣습니다.
    """
    try:
        from structured_data import faq_pairs
    except Exception:
        return ""
    pairs = faq_pairs(a.get("body") or "")
    if not pairs:
        return ""
    e = html.escape
    head = {
        "ko": "자주 묻는 질문",
        "en": "Frequently asked questions",
        "zh": "常见问题",
        "ja": "よくある質問",
    }.get(lang, "자주 묻는 질문")
    items = "".join(
        f'<dt style="font-weight:600;margin-top:14px">Q. {e(q)}</dt>'
        f'<dd style="margin:4px 0 0;color:var(--ink-2)">{e(ans)}</dd>'
        for q, ans in pairs
    )
    return (
        f'\n      <div style="margin-top:30px;padding-top:20px;border-top:1px solid var(--line)">\n'
        f'        <h2 style="font-family:var(--serif);font-size:20px;line-height:1.4">{e(head)}</h2>\n'
        f'        <dl style="margin-top:6px;line-height:1.75;font-size:15px">{items}</dl>\n'
        '      </div>'
    )


def article_noscript(site, a):
    """(2026-12-07) 본문을 원본 HTML 에 그리게 되면서 noscript 대체 화면은 없앴습니다.

    예전에는 JS 를 끈 크롤러에게 제목·요약만 보여 주는 <noscript> 블록을 두었지만,
    이제 #article-root 안에 본문 전체가 들어 있어 같은 내용이 두 번 보입니다.
    """
    return ""
    e = html.escape
    cat = next((c for c in site.get("categories", []) if c["id"] == a.get("category")), {})
    items = "".join(f'<li>{e(s)}</li>' for s in (a.get("summary") or []))
    summary = f'<ol style="margin-top:18px;padding-left:20px;line-height:1.85;color:var(--ink-2)">{items}</ol>' if items else ""
    faq_block = article_faq_noscript(a, "ko")
    return (
        '<noscript>\n    <div class="container" style="padding:40px 0;max-width:760px">\n'
        f'      <p style="font-family:var(--mono);font-size:11px;letter-spacing:.16em;color:var(--accent)">{e(cat.get("label", ""))}</p>\n'
        f'      <h1 style="font-family:var(--serif);font-size:30px;line-height:1.32;letter-spacing:-.02em">{e(a["title"])}</h1>\n'
        f'      <p style="margin-top:12px;color:var(--ink-3);line-height:1.7">{e(a.get("deck") or "")}</p>'
        f'{summary}\n'
        f'      <p style="margin-top:20px;font-size:13px;color:var(--ink-3)">{e(a.get("author") or "")} · {e(a["publishedAt"][:10])}</p>\n'
        f'{faq_block}'
        '      <p style="margin-top:16px;font-size:13px;color:var(--ink-3)">본문 전체를 읽으려면 JavaScript를 켜 주세요.</p>\n'
        '      <p style="margin-top:12px"><a href="../">전체 리포트 목록</a></p>\n'
        '    </div>\n  </noscript>'
    )


def article_redirect_page(site, a, locales):
    """한국어판이 없는(외국어 전용) 기사의 /a/{id}.html 안내 페이지.

    기사 데이터에는 있지만 한국어 페이지를 만들지 않는 기사라, 이 주소로 들어온
    독자·검색로봇이 404 를 보지 않도록 그 기사가 실제로 발행된 언어판으로 보냅니다.
    (색인 duplicate 를 피하려고 noindex + canonical 은 실제 기사 주소)"""
    e = html.escape
    base = (site.get("baseUrl") or "").rstrip("/")
    lang = locales[0] if locales else "en"
    target = f"{base}/{lang}/a/{a['id']}.html"
    title = a.get("title") or a["id"]
    js_target = target.replace("\\", "\\\\").replace('"', '\\"')
    return (
        "<!DOCTYPE html>\n"
        '<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{e(title)} — INSIGHT BRIEF</title>\n"
        '<meta name="robots" content="noindex,follow">\n'
        f'<link rel="canonical" href="{e(target)}">\n'
        f'<meta http-equiv="refresh" content="0;url={e(target)}">\n'
        f'<script>location.replace("{js_target}");</script>\n'
        "</head>\n<body>\n"
        f'<p><a href="{e(target)}">{e(title)}</a></p>\n'
        "</body>\n</html>\n"
    )


def write_article_pages(site, articles):
    """article.html 을 바탕으로 기사별 /a/{id}.html 전용 페이지를 만듭니다.
    각 페이지는 자기 기사의 제목·요약·대표 이미지를 head 에 담아
    X·스레드·카톡 링크 미리보기가 기사마다 다르게 뜨도록 합니다."""
    with open(os.path.join(ROOT, "article.html"), encoding="utf-8") as f:
        tpl = f.read()
    prefixed = prefix_relative_urls(tpl, "../")
    out_dir = os.path.join(ROOT, "a")
    os.makedirs(out_dir, exist_ok=True)

    made = set()
    redirects = {}
    for a in articles:
        locales = article_locales(a)
        if "ko" not in locales:
            # 다른 언어 전용 기사 — 한국어 기사 페이지 대신 실제 기사로 보내는 안내 페이지를 둡니다.
            redirects[a["id"] + ".html"] = article_redirect_page(site, a, locales)
            continue
        page = HEAD_RE.sub(lambda m: article_head(site, a), prefixed, count=1)
        page = NOSCRIPT_RE.sub(lambda m: article_noscript(site, a), page, count=1)
        # 언어 전환기·hreflang 을 이 기사 주소(a/{id}.html) 기준으로 다시 붙입니다.
        # 이 기사가 실제로 발행된 언어만 서로를 가리킵니다.
        try:
            sys.path.insert(0, os.path.join(ROOT, "tools"))
            import i18n_pages
            page = i18n_pages.retarget_shell(page, "ko", f"a/{a['id']}.html", locales=locales)
        except Exception as e:
            warnings.append(f"a/{a['id']}.html 언어 전환기: {e}")
        # 검색엔진용 구조화 데이터(NewsArticle + 본문에 FAQ 블록이 있을 때만 FAQPage)
        try:
            import structured_data
            page = structured_data.inject(
                page,
                structured_data.article_ld(site, a, "ko"),
                structured_data.faq_ld(a, "ko"),
            )
        except Exception as e:
            warnings.append(f"a/{a['id']}.html 구조화 데이터: {e}")
        # 본문을 원본 HTML 에 함께 그립니다(JS 없이도 네이버·다음·구글 크롤러가 전문을 읽도록).
        try:
            import seo_static
            page = seo_static.inject_article_root(page, site, a, "ko")
        except Exception as e:
            warnings.append(f"a/{a['id']}.html 정적 본문: {e}")
        page = ARTICLE_PAGE_MARK + "\n" + page
        path = os.path.join(out_dir, a["id"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page)
        made.add(a["id"] + ".html")

    # 기사에서 빠진 id의 옛 페이지는 정리합니다(빌드가 만든 파일만).
    for name in sorted(os.listdir(out_dir)):
        if not name.endswith(".html") or name in made or name in redirects or name == "index.html":
            continue
        path = os.path.join(out_dir, name)
        try:
            with open(path, encoding="utf-8") as f:
                if f.readline().strip() not in (ARTICLE_PAGE_MARK, ARTICLE_REDIRECT_MARK):
                    continue
            os.remove(path)
            print(f"  a/{name} (기사 없음 → 삭제)")
        except OSError:
            warnings.append(f"a/{name}: 오래된 기사 페이지를 지우지 못했습니다.")

    # 외국어 전용 기사 안내 페이지 — 카드·공유 링크가 404 로 떨어지지 않게 합니다.
    for name, markup in redirects.items():
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(ARTICLE_REDIRECT_MARK + "\n" + markup)

    print(f"  a/*.html : {len(made)}개 기사 페이지 + {len(redirects)}개 언어 안내 페이지")
    return made


def write_og(site):
    """공유 카드(1200×630) — 한국어 og.png 와 외국어판 og.{lang}.png 를 함께 그립니다.

    외국어판이 한국어 슬로건이 박힌 og.png 를 같이 쓰면 공유 카드에 한글이 남습니다.
    data/site.{lang}.json 의 제호·설명·슬로건으로 그 언어판을 만듭니다.
    """
    cases = [("og.png", site, "ko")]
    for lang in ("en", "zh", "ja"):
        try:
            with open(os.path.join(ROOT, "data", f"site.{lang}.json"), encoding="utf-8") as f:
                cases.append((f"og.{lang}.png", json.load(f), lang))
        except Exception:
            pass
    for name, doc, lang in cases:
        try:
            _write_og_image(name, doc, lang)
        except Exception as e:  # noqa: BLE001
            warnings.append(f"{name}를 만들지 못했습니다: {e}")


def _write_og_image(name, site, lang):
    try:
        from PIL import Image, ImageDraw
    except Exception:
        warnings.append("Pillow가 없어 og 이미지를 만들지 못했습니다.")
        return
    W, H = 1200, 630
    bg = (23, 20, 15)
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)

    # subtle diagonal rules
    for i in range(-H, W, 26):
        d.line([(i, 0), (i + H, H)], fill=(31, 27, 21), width=1)
    # accent block + ring
    d.rectangle([80, 78, 92, 90], fill=(179, 38, 30))
    d.ellipse([820, 300, 1240, 720], outline=(60, 52, 42), width=1)
    d.ellipse([880, 360, 1180, 660], outline=(48, 42, 34), width=1)

    def font(text, size, kind="serif"):
        try:
            import cover_card
            face = cover_card.pick_face(kind, lang, text or "INSIGHT BRIEF")
            if face:
                return cover_card._pil_font(face[0], face[1], size)
        except Exception:
            pass
        for p_ in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                   "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"):
            if os.path.exists(p_):
                try:
                    from PIL import ImageFont
                    return ImageFont.truetype(p_, size)
                except Exception:
                    pass
        from PIL import ImageFont
        return ImageFont.load_default()

    brand = site["brand"]
    tagline = brand.get("tagline") or ""
    slogan = brand.get("slogan") or ""

    def fit(text, size, max_w, kind="serif"):
        for s_ in (size, int(size * 0.88), int(size * 0.78), int(size * 0.68), int(size * 0.6)):
            f = font(text, s_, kind)
            if d.textlength(text, font=f) <= max_w:
                return f
        return font(text, int(size * 0.55), kind)

    f_name = font(brand["name"], 96, "serif")
    f_tag = fit(tagline, 30, W - 170, "serif")
    f_slog = fit(slogan, 30, W - 170, "serif")
    f_small = font("ECONOMY", 22, "sans")

    d.text((80, 118), brand["name"], font=f_name, fill=(251, 249, 244))
    d.text((84, 250), tagline, font=f_tag, fill=(200, 190, 172))
    d.text((84, 320), slogan, font=f_slog, fill=(140, 130, 112))
    d.line([(84, 400), (520, 400)], fill=(179, 38, 30), width=4)
    d.text((84, 440), "ECONOMY  ·  TRADE  ·  AI  ·  INVESTIGATION", font=f_small, fill=(120, 110, 96))
    d.text((84, 520), (site.get("baseUrl") or "").replace("https://", ""), font=f_small, fill=(90, 82, 70))

    out = os.path.join(ROOT, "assets", "img", name)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out, "PNG")
    print(f"  {name} 1200x630")


AMZ_START = "<!-- AMZ:PICKS:START"
AMZ_BLOCK = os.path.join(ROOT, "data", "amz_picks_block.html")
AMZ_HEAD_EN = {
    "<title>오늘의 추천템 모음 — 생활 꿀템 · 반려용품 큐레이션 | INSIGHT BRIEF</title>":
        "<title>Daily Smart Picks — Amazon Finds and Free Tools | INSIGHT BRIEF</title>",
    '<meta name="description" content="생활 꿀템부터 반려동물 추천템까지, 직접 비교하고 검증한 아이템과 무료 도구를 한곳에 모았습니다.">':
        '<meta name="description" content="Amazon picks for winter, the kitchen and travel, dog gear and free tools — one page that collects the items worth a second look.">',
    '<meta property="og:site_name" content="오늘의 추천템 모음">':
        '<meta property="og:site_name" content="Daily Smart Picks">',
    '<meta property="og:title" content="오늘의 추천템 모음 — 생활 꿀템 · 반려용품 큐레이션">':
        '<meta property="og:title" content="Daily Smart Picks — Amazon Finds and Free Tools">',
    '<meta property="og:description" content="생활 꿀템부터 반려동물 추천템, 무료 도구까지 한곳에.">':
        '<meta property="og:description" content="Amazon picks, dog gear and free tools in one place.">',
    '<meta name="twitter:title" content="Link to Zongi World — Shih Tzu videos and pet dog items">':
        '<meta name="twitter:title" content="Daily Smart Picks — Amazon Finds and Free Tools">',
    '<h1 class="name">오늘의 추천템 모음</h1>':
        '<h1 class="name">Daily Smart Picks</h1>',
    '<p class="handle">오늘의 생활픽 · 쫑이월드 공식 큐레이션</p>':
        '<p class="handle">Amazon finds · Jjongi World official curation</p>',
    '<p class="tagline">겨울철 생활 필수품부터 반려견 꿀템까지,<br>직접 꼼꼼히 살펴보고 고른 아이템만 모아둡니다.</p>':
        '<p class="tagline">Winter essentials, kitchen tools and dog gear —<br>only the items worth a second look.</p>',
}


def _restore_amz_picks():
    """en/links.html 의 영어 전용 아마존 섹션·영문 헤더를 빌드 뒤에 되돌린다(멱등).

    i18n_build 가 한국어 links.html 을 원본으로 en/links.html 을 매번 새로 만들기
    때문에, 영어 전용 섹션(Item #1~)이 발행마다 사라진다. data/amz_picks_block.html
    (CSS + 섹션)을 읽어 없을 때만 다시 넣고, 한국어로 돌아간 head/헤더를 영어로 맞춘다.
    """
    page_path = os.path.join(ROOT, "en", "links.html")
    if not (os.path.isfile(page_path) and os.path.isfile(AMZ_BLOCK)):
        return []
    block = open(AMZ_BLOCK, encoding="utf-8").read()
    cut = block.index(AMZ_START)
    css, section = block[:cut], block[cut:]
    page = open(page_path, encoding="utf-8").read()
    changed = []
    if AMZ_START not in page:
        if ".pick-num{" not in page:
            page = page.replace("</style>", css.rstrip() + "\n</style>", 1)
        page = page.replace('<main id="main">\n', '<main id="main">\n' + section, 1)
        changed.append("section")
    for ko, en in AMZ_HEAD_EN.items():
        if ko in page:
            page = page.replace(ko, en, 1)
            changed.append("head")
    if changed:
        open(page_path, "w", encoding="utf-8").write(page)
        print("  en/links.html 아마존 픽 복원: " + ", ".join(sorted(set(changed))))
    return sorted(set(changed))


def main():
    site = load("site.json")
    articles = load("articles.json")
    validate(site, articles)
    validate_nav()

    market = None
    try:
        market = load("market.json")
        validate_market(market)
    except FileNotFoundError:
        errors.append("market.json: 파일이 없습니다. data/market.json 을 만들고 tools/build.py 를 다시 실행하세요.")
    except json.JSONDecodeError as e:
        errors.append(f"market.json: JSON 형식 오류 ({e})")

    series = None
    try:
        series = validate_series("market-series.json", market)
    except FileNotFoundError:
        warnings.append("market-series.json 이 없습니다. 품목별 그래프가 실측 기준점만으로 그려집니다.")

    glossary = None
    try:
        glossary = load("market-glossary.json")
        validate_glossary(glossary)
    except FileNotFoundError:
        warnings.append("market-glossary.json 이 없어 '용어·제품 상식' 탭이 비어 있습니다.")
    except json.JSONDecodeError as e:
        errors.append(f"market-glossary.json: JSON 형식 오류 ({e})")

    print("INSIGHT BRIEF build")
    # 이전 빌드가 홈(4개 언어)에 넣어 둔 정적 h1·톱기사 블록을 먼저 걱어냅니다.
    # (그 상태로 다국어 번역이 돌면 넣어 둔 문장을 또 번역하게 되므로, 빌드 맨 끝에서 다시 넣습니다.)
    try:
        import seo_static
        seo_static.strip_home_seo()
    except Exception as e:
        warnings.append(f"홈 정적 블록 초기화: {e}")
    print(f"  site     : {site['brand']['name']} / {site.get('baseUrl')}")
    print(f"  articles : {len(articles)}편")
    for a in sorted(articles, key=lambda x: x["publishedAt"], reverse=True):
        print(f"    - {a['publishedAt'][:10]}  {a['id']:<28} {a['title'][:34]}")
    if market:
        print(f"  market   : 유가·환율 {len(market.get('oilFx', []))}종 · 원자재 {len(market.get('commodities', []))}종 "
              f"(기준 {market.get('asOf')}, 갱신 {market.get('updatedAt')[:16].replace('T', ' ')})")
        for row in market.get("oilFx", [])[:5]:
            print(f"    - {row['code']:<9} {row['price']:>10,.2f} {row.get('unit','')}")
        periods = market.get("periods") or {}
        if periods:
            parts = []
            for pid in ["weekly", "monthly", "yearly", "recycled"]:
                n = sum(len((g or {}).get("rows") or []) for g in (periods.get(pid) or {}).get("groups", []))
                parts.append(f"{pid} {n}행")
            print("  periods  : " + " · ".join(parts))
        if glossary:
            print(f"  glossary : 용어 {len(glossary.get('entries') or [])}항목 · 분류 {len(glossary.get('categories') or [])}개")
        if series:
            pts = sum(len((v or {}).get("points") or []) for v in (series.get("series") or {}).values())
            print(f"  series   : {len(series.get('series') or {})}종 실측 시계열 · 점 {pts}개")
        hist = HISTORY["data"]
        if hist:
            print(f"  history  : 스냅샷 {len(hist.get('snapshots', []))}일 "
                  f"(최신 {hist['snapshots'][-1].get('date')})")

    if warnings:
        print("\n경고:")
        for w in warnings:
            print("  ! " + w)
    if errors:
        print("\n오류:")
        for e in errors:
            print("  x " + e)
        print("\n오류를 고친 뒤 다시 실행하세요.")
        return 1

    if "--check" in sys.argv:
        print("\n검증 통과.")
        return 0

    write_fallbacks(site, articles)
    if market:
        write_market_fallback(market)
    if series:
        write_market_series_fallback(dict(series))
    if glossary:
        write_glossary_fallback(glossary)
    write_feed(site, articles)
    # Google 뉴스 사이트맵(최근 48시간 한국어 기사) — 매 빌드마다 다시 씁니다.
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import build_news_sitemap
        build_news_sitemap.build()
    except Exception as e:
        warnings.append(f"news-sitemap.xml: {e}")
    write_sitemap(site, articles)
    write_llms_txt(site, articles)
    # 사이트맵 페이지(4개국어) — 지면 목록과 최신 기사 목록을 기사 발행 때마다 다시 씁니다.
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import build_sitemap_page
        print("  사이트맵 페이지: " + " · ".join(build_sitemap_page.build()))
    except Exception as e:
        warnings.append(f"사이트맵 페이지를 만들지 못했습니다: {e}")
    # 기사 하단 '관련 기사' 블록이 참조할 기사 목록(한국어).
    try:
        import seo_static as _seo
        _seo.set_articles(articles)
    except Exception as e:
        warnings.append(f"관련 기사 목록 등록: {e}")
    write_article_pages(site, articles)
    # 기사 아카이브(4개국어 /a/) — 폴더 주소(/a/)가 404 가 되지 않도록 매 빌드마다 다시 씁니다.
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import build_archive_pages
        print("  기사 아카이브: " + " · ".join(build_archive_pages.build()))
    except Exception as e:
        warnings.append(f"기사 아카이브 페이지를 만들지 못했습니다: {e}")
    write_og(site)
    print("\n생성 완료: data/*.fallback.js, a/*.html, feed.xml, sitemap.xml, robots.txt, assets/img/og.png")

    # 다국어(영·중·일) 페이지: 새 기사·새 문장만 번역해 a/·en/·zh/·ja/ 를 다시 만듭니다.
    # --no-i18n 으로 건너뛸 수 있고, 번역이 실패해도 한국어 빌드는 그대로 끝납니다.
    # 국가별 세무·결산 페이지(/en/ /zh/ /ja/ tax.html)는 기계번역이 아니라
    # tools/build_tax_pages.py 가 각국 제도에 맞춰 직접 씁니다.
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import build_tax_pages
        print("\n국가별 세무·결산 페이지 (en·zh·ja)")
        build_tax_pages.build()
    except Exception as e:
        warnings.append(f"국가별 세무·결산 페이지를 만들지 못했습니다: {e}")

    if "--no-i18n" not in sys.argv:
        try:
            sys.path.insert(0, os.path.join(ROOT, "tools"))
            import i18n_build
            print("\n다국어 빌드 (en·zh·ja)")
            r = i18n_build.run(no_mt=("--no-mt" in sys.argv))
            if r["errors"]:
                for e in r["errors"]:
                    warnings.append("다국어: " + e)
        except Exception as e:
            warnings.append(f"다국어 빌드를 건너뛰었습니다: {e}")

    # 세아 추천 카드 — 외국어판 기사 페이지는 article.html 틀에서 만들어져
    # 한국어 문안이 그대로 따라갑니다. 빌드 끝에 언어별 문안으로 다시 넣어
    # 외국어판에 한글이 남지 않게 합니다(멱등).
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import add_sea_banner
        add_sea_banner.main()
    except Exception as e:
        warnings.append(f"세아 추천 카드를 언어별로 다시 넣지 못했습니다: {e}")

    # en/links.html 아마존 추천(Item #1~) — 다국어 빌드가 한국어 원본으로 페이지를
    # 다시 만들면서 영어 전용 섹션이 사라지므로, 빌드 끝에 data/amz_picks_block.html
    # 에서 되돌려 넣습니다(멱등, 영어판에만 적용).
    try:
        _restore_amz_picks()
    except Exception as e:
        warnings.append(f"en/links.html 아마존 픽을 복원하지 못했습니다: {e}")

    # 검색·공유용 <head> 메타 보정(멱등). 손으로 만든 페이지까지 canonical·og:image 를
    # 절대 주소로 맞춰 두어야 LINE·위챗·카카오톡 공유 카드가 깨지지 않습니다.
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import seo_intl
        files, changed = seo_intl.apply(quiet=True)
        print(f"  head 메타 보정: {len(files)}개 페이지 중 {changed}개 수정")
    except Exception as e:
        warnings.append(f"head 메타 보정을 건너뛰었습니다: {e}")

    # 공통 써드파티(OneSignal)·플로팅 공유 바 — 생성된 페이지와 손으로 만든 페이지를 한 번에 맞춥니다.
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import thirdparty
        thirdparty.sync_all(quiet=False)
    except Exception as e:
        warnings.append(f"공통 스크립트를 넣지 못했습니다: {e}")

    # 홈(4개 언어)에 정적 h1·소개문과 톱기사 블록을 넣습니다(멱등).
    # 다국어 빌드 뒤에 넣어야 언어별 페이지에 그 언어 문장으로 들어갑니다.
    try:
        import seo_static
        seo_static.apply_home_seo(quiet=False)
    except Exception as e:
        warnings.append(f"홈 정적 h1·톱기사 블록: {e}")

    # 상단 '오늘 날짜' — 정적 HTML 의 날짜를 빌드한 날로 다시 씁니다(멱등).
    # 방문 시점 갱신은 전 페이지 공통 assets/js/today-date.js 가 합니다.
    # 다국어 빌드·홈 정적 블록이 페이지를 다시 쓰므로 그 뒤에 돌립니다.
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import today_date
        today_date.sync(quiet=False)
    except Exception as e:
        warnings.append(f"상단 오늘 날짜를 맞추지 못했습니다: {e}")

    # 텔레그램 브리프방 CTA 배너 — 전 페이지 상단·기사 하단에 4개국어로 넣습니다(멱등).
    # 다른 빌드 단계가 페이지를 다시 쓴 뒤 맨 마지막에 적용합니다.
    try:
        sys.path.insert(0, os.path.join(ROOT, "tools"))
        import add_tg_banner
        add_tg_banner.main()
    except Exception as e:
        warnings.append(f"텔레그램 배너를 넣지 못했습니다: {e}")

    # --ping : 빌드 직후 새 URL 을 IndexNow(Bing·야후·DuckDuckGo·네이버)로 바로 알립니다.
    if "--ping" in sys.argv:
        try:
            sys.path.insert(0, os.path.join(ROOT, "tools"))
            import indexnow_ping
            key = indexnow_ping.find_key()
            urls = indexnow_ping.dedupe(indexnow_ping.core_urls() + indexnow_ping.recent_article_urls(7))
            ok = indexnow_ping.submit(key, urls, indexnow_ping.ENDPOINT, f"{indexnow_ping.BASE}/{key}.txt")
            print(f"  IndexNow 제출: {len(urls)}개 URL · {ok}배치 접수")
        except Exception as e:
            warnings.append(f"IndexNow 제출을 건너뛰었습니다: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
