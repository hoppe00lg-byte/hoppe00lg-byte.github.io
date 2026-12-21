#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
시황판 확장 품목(글로벌 증시·반도체 지수 · 에너지/귀금속/농산 선물 · 주요 통화)의
시세를 공개 출처에서 받아 data/market.json 의 해당 행만 갱신합니다.

  python3 tools/fetch_market_quotes.py            # 갱신 후 저장
  python3 tools/fetch_market_quotes.py --dry-run  # 저장 없이 결과만 확인

원칙
  · 공개 시세만 담습니다. 받지 못한 품목은 직전 값을 그대로 두고, 값을 만들어 넣지 않습니다.
  · 지수·선물은 Yahoo Finance 일별 종가(거래소 현지 기준)를 씁니다. 오늘 장이 아직
    끝나지 않은 거래소(한국·일본·중국·유럽)는 마지막으로 확정된 종가를 그대로 쓰고
    기준일을 함께 적습니다(장중 값을 종가로 적지 않음).
  · 원화 환율(USD·JPY·CNY·EUR·GBP·AUD·CAD·CHF)은 하나은행 고시 매매기준율을
    다음금융 공개 API 로 받습니다(사이트 환율 기준과 동일).
  · 달러지수·EUR/USD·USD/JPY·USD/CNY 는 24시간 시장 환율이라 조회 시점 값을 쓰고
    기준 시각을 함께 적습니다.

행 구성(코드·이름·단위·설명)은 아래 SPEC 에 있습니다. 새 품목을 늘리려면 SPEC 에
한 줄 추가하고 실행하면 market.json 에 행이 생기고, 그다음부터는 값만 갱신됩니다.
"""
import json, os, sys, time, datetime, subprocess, urllib.parse, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MARKET = os.path.join(ROOT, "data", "market.json")
KST = datetime.timezone(datetime.timedelta(hours=9))
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
YAHOO_URL = "https://query2.finance.yahoo.com/v8/finance/chart/{sym}?range=5d&interval=1d"
DAUM_API = "https://finance.daum.net/api/exchanges/FRX.KRW{cur}"

# ---------------------------------------------------------------- 품목 정의
# kind: 'index' | 'future' | 'fx_market' | 'fx_hana'
INDICES = [
    ("SOX", "^SOX", "필라델피아 반도체지수", "PHLX Semiconductor", "포인트", 2,
     "미국 반도체 30종의 시가총액 가중 지수입니다. 국내 반도체·장비주와 방향이 가장 가깝게 움직입니다."),
    ("DJI", "^DJI", "다우존스 산업평균", "Dow Jones Industrial Average", "포인트", 2,
     "미국 우량주 30종 가격 가중 지수입니다(가격이 높은 종목의 영향이 큼)."),
    ("SPX", "^GSPC", "S&P 500", "S&P 500", "포인트", 2,
     "미국 대형주 500종 시가총액 가중 지수입니다. 글로벌 주식형 펀드의 기준 지수로 가장 많이 쓰입니다."),
    ("IXIC", "^IXIC", "나스닥 종합", "Nasdaq Composite", "포인트", 2,
     "나스닥 상장 전 종목 시가총액 가중 지수로, 기술주 비중이 큽니다."),
    ("RUT", "^RUT", "러셀 2000", "Russell 2000", "포인트", 2,
     "미국 소형주 2,000종 지수입니다. 대형주와 달리 내수·금리 민감도가 커 경기 신호로 읽습니다."),
    ("VIX", "^VIX", "VIX 변동성지수", "CBOE Volatility Index", "포인트", 2,
     "S&P 500 옵션의 30일 내재변동성입니다. 오르면 위험회피, 내리면 위험선호로 읽습니다."),
    ("KOSPI", "^KS11", "코스피", "KOSPI", "포인트", 2,
     "유가증권시장 전체 종목 시가총액 지수입니다."),
    ("KOSDAQ", "^KQ11", "코스닥", "KOSDAQ", "포인트", 2,
     "코스닥시장 전체 종목 시가총액 지수입니다."),
    ("N225", "^N225", "니케이 225", "Nikkei 225", "포인트", 2,
     "도쿄증권거래소 프라임 225종 가격 가중 지수입니다."),
    ("SHCOMP", "000001.SS", "상해종합", "Shanghai Composite", "포인트", 2,
     "상하이증권거래소 전 종목 시가총액 지수입니다."),
    ("DAX", "^GDAXI", "DAX", "DAX 40", "포인트", 2,
     "독일 프랑크푸르트 DAX 40종 지수입니다(유럽 경기 대표 지수)."),
    ("FTSE", "^FTSE", "FTSE 100", "FTSE 100", "포인트", 2,
     "영국 런던증권거래소 대형주 100종 지수입니다."),
]

FUTURES = [
    ("NG", "NG=F", "천연가스", "Natural Gas", "energy", "USD/MMBtu", 3,
     "NYMEX 헨리허브 천연가스 근월물입니다. 겨울 난방 수요와 재고에 민감합니다."),
    ("RB", "RB=F", "가솔린 (RBOB)", "RBOB Gasoline", "energy", "USD/gal", 3,
     "NYMEX 개질 무연휘발유 근월물입니다. 미국 여름 성수기 수요의 선행 지표입니다."),
    ("HO", "HO=F", "난방유 (ULSD)", "Heating Oil", "energy", "USD/gal", 3,
     "NYMEX 저유황 경유(난방유) 근월물입니다. 경유·항공유 원가와 방향이 같습니다."),
    ("PL", "PL=F", "백금", "Platinum", "metal", "USD/oz", 2,
     "NYMEX 백금 근월물입니다. 자동차 촉매·수소 연료전지 수요와 남아공 공급이 가격을 좌우합니다."),
    ("PA", "PA=F", "팔라듐", "Palladium", "metal", "USD/oz", 2,
     "NYMEX 팔라듐 근월물입니다. 가솔린차 촉매 수요 비중이 커 자동차 생산과 함께 움직입니다."),
    ("SB", "SB=F", "원당", "Sugar No.11", "agri", "¢/lb", 2,
     "ICE 원당 11호 근월물입니다. 브라질·인도 작황과 에탄올 배분이 가격을 가릅니다."),
    ("KC", "KC=F", "커피 (아라비카)", "Coffee Arabica", "agri", "¢/lb", 2,
     "ICE 아라비카 커피 근월물입니다. 브라질 서리·베트남 로부스타 재고에 민감합니다."),
    ("CC", "CC=F", "코코아", "Cocoa", "agri", "USD/t", 0,
     "ICE 런던·뉴욕 코코아 근월물입니다. 서아프리카(코트디부아르·가나) 작황 영향이 큽니다."),
    ("CT", "CT=F", "면화", "Cotton", "agri", "¢/lb", 2,
     "ICE 면화 2호 근월물입니다. 중국 방직 수요와 미국 재배 면적이 가격을 가릅니다."),
]

# 하나은행 고시 매매기준율(다음금융 공개 API) — 통화, 코드, 이름, 영문명, 단위, 소수, 100단위
FX_HANA = [
    ("USD", "USD/KRW", "원·달러", "USD/KRW", "원", 2, False),
    ("JPY", "JPY/KRW", "원·엔 (100엔)", "JPY/KRW (per 100)", "원/100엔", 2, True),
    ("CNY", "CNY/KRW", "원·위안", "CNY/KRW", "원/위안", 2, False),
    ("EUR", "EUR/KRW", "원·유로", "EUR/KRW", "원/유로", 2, False),
    ("GBP", "GBP/KRW", "원·파운드", "GBP/KRW", "원/파운드", 2, False),
    ("AUD", "AUD/KRW", "원·호주달러", "AUD/KRW", "원/호주달러", 2, False),
    ("CAD", "CAD/KRW", "원·캐나다달러", "CAD/KRW", "원/캐나다달러", 2, False),
    ("CHF", "CHF/KRW", "원·스위스프랑", "CHF/KRW", "원/스위스프랑", 2, False),
]

# 24시간 시장 환율 — 심볼, 코드, 이름, 영문명, 단위, 소수
FX_MARKET = [
    ("DX-Y.NYB", "DXY", "달러인덱스 (DXY)", "US Dollar Index", "포인트", 2),
    ("EURUSD=X", "EUR/USD", "유로·달러", "EUR/USD", "USD", 4),
    ("USDJPY=X", "USD/JPY", "달러·엔", "USD/JPY", "엔", 3),
    ("USDCNY=X", "USD/CNY", "달러·위안", "USD/CNY", "위안", 4),
]

INDEX_SRC = "Yahoo Finance · %s 일별 종가"
FUT_SRC = "Yahoo Finance · %s 일별 종가"


def kst_now():
    return datetime.datetime.now(KST)


def curl(url, timeout=30, attempts=3):
    last = None
    for i in range(attempts):
        try:
            p = subprocess.run(["curl", "-sS", "-L", "-m", str(timeout), "-A", UA, url],
                               capture_output=True, text=True, timeout=timeout + 15)
            if p.returncode == 0 and p.stdout.strip():
                return p.stdout
            last = p.stderr.strip()[:160] or "빈 응답"
        except subprocess.TimeoutExpired:
            last = "응답 대기 초과"
        if i + 1 < attempts:
            time.sleep(2 * (i + 1))
    raise RuntimeError(last)


def yahoo_daily(sym):
    """[{date, close}] — 거래소 현지 날짜 기준 일별 종가."""
    from zoneinfo import ZoneInfo
    raw = json.loads(curl(YAHOO_URL.format(sym=urllib.parse.quote(sym, safe=""))))
    res = (raw.get("chart") or {}).get("result") or []
    if not res:
        raise RuntimeError("Yahoo 응답에 데이터가 없습니다: %s" % sym)
    r = res[0]
    tzname = (r.get("meta") or {}).get("exchangeTimezoneName") or "UTC"
    try:
        tz = ZoneInfo(tzname)
    except Exception:
        tz = datetime.timezone.utc
    ts = r.get("timestamp") or []
    close = ((r.get("indicators") or {}).get("quote") or [{}])[0].get("close") or []
    rows = []
    for t, c in zip(ts, close):
        if c is None:
            continue
        d = datetime.datetime.fromtimestamp(t, tz)
        rows.append({"date": d.date().isoformat(), "close": float(c), "local": d, "tz": tz})
    if not rows:
        raise RuntimeError("종가가 비어 있습니다: %s" % sym)
    return rows, (r.get("meta") or {})


def yahoo_live(sym):
    """24시간 시장 환율 — 조회 시점 값과 전일 대비."""
    raw = json.loads(curl(YAHOO_URL.format(sym=urllib.parse.quote(sym, safe=""))))
    r = ((raw.get("chart") or {}).get("result") or [{}])[0]
    mt = r.get("meta") or {}
    price = mt.get("regularMarketPrice")
    pct = mt.get("regularMarketChangePercent")
    chg = mt.get("regularMarketChange")
    if price is None:
        raise RuntimeError("시세가 없습니다: %s" % sym)
    return {"price": float(price),
            "change": float(chg) if chg is not None else None,
            "changePct": float(pct) if pct is not None else None}


def last_complete_close(rows, meta=None):
    """마지막으로 확정된 종가만 씁니다.

    ① 거래소가 지금 정규 거래 중(meta.currentTradingPeriod.regular 안)이고 마지막 봉이
       그 세션의 봉이면, 그 봉은 장중 값이므로 건너뜁니다 — 일요일 저녁 전자거래가
       막 시작된 NYMEX 선물(12/20 봉)이 18시 이후라며 종가로 잡히던 문제를 막습니다.
    ② 거래소 현지 시각이 오늘 장 종료(18시) 전이면 오늘 봉은 장중 값이므로 건너뜁니다.
    (한국·일본·중국·유럽 거래소가 조회 시점에 열려 있는 경우)
    """
    now_local = datetime.datetime.now(rows[-1]["tz"])
    out = list(rows)
    reg = ((meta or {}).get("currentTradingPeriod") or {}).get("regular") or {}
    s, e = reg.get("start"), reg.get("end")
    if s and e and s <= time.time() < e:
        sess_date = datetime.datetime.fromtimestamp(s, out[-1]["tz"]).date().isoformat()
        if out[-1]["date"] == sess_date:
            out = out[:-1]
    if out and out[-1]["date"] == now_local.date().isoformat() and now_local.hour < 18:
        out = out[:-1]
    if not out:
        raise RuntimeError("확정 종가가 없습니다")
    return out


def hana(cur):
    req = urllib.request.Request(DAUM_API.format(cur=cur), headers={
        "Referer": "https://finance.daum.net/", "User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8"))
    d = data[0] if isinstance(data, list) else data
    base = float(d["basePrice"])
    chg = float(d.get("changePrice") or 0)
    if str(d.get("change", "")).upper() == "FALL":
        chg = -abs(chg)
    prev = base - chg
    pct = round(chg / prev * 100, 2) if prev else 0.0
    return {"price": base, "change": chg, "changePct": pct,
            "quotedAt": d.get("date") or "", "round": d.get("recurrenceCount")}


def load_market():
    with open(MARKET, encoding="utf-8") as f:
        return json.load(f)


def find_row(m, code):
    for key in ("oilFx", "commodities"):
        for i, r in enumerate(m.get(key) or []):
            if r.get("code") == code:
                return key, i
    return None, None


def upsert(m, key, code, row):
    k, i = find_row(m, code)
    if k is None:
        m[key].append(row)
        return "추가"
    base = dict(m[k][i])
    base.update({x: row[x] for x in ("price", "change", "changePct", "date", "sourceName", "sourceUrl",
                                     "changeBasis", "contract", "name", "nameEn", "unit", "decimals",
                                     "group", "grade", "note") if x in row})
    m[k][i] = base
    return "갱신"


def main():
    dry = "--dry-run" in sys.argv
    m = load_market()
    now = kst_now()
    stamp = now.strftime("%-m/%-d %H:%M") if os.name != "nt" else now.strftime("%m/%d %H:%M")
    log = []
    errors = []

    # 1) 지수
    for code, sym, name, name_en, unit, dec, note in INDICES:
        try:
            rows, meta = yahoo_daily(sym)
            rows = last_complete_close(rows, meta)
            last, prev = rows[-1], (rows[-2] if len(rows) > 1 else None)
            chg = round(last["close"] - prev["close"], 4) if prev else None
            pct = round((last["close"] / prev["close"] - 1) * 100, 2) if prev and prev["close"] else None
            row = {
                "code": code, "name": name, "nameEn": name_en, "group": "indices",
                "grade": "지수 종가", "price": round(last["close"], 2), "unit": unit, "decimals": dec,
                "change": chg, "changePct": pct,
                "changeBasis": "%s 종가 대비" % (prev["date"][5:].replace("-", "/") if prev else "전일"),
                "date": last["date"],
                "sourceName": INDEX_SRC % sym, "sourceUrl": "https://finance.yahoo.com/quote/%s/" % urllib.parse.quote(sym, safe=""),
                "note": "%s %s 종가 %s포인트입니다. %s" % (
                    last["date"].replace("-", "/"), name, format(round(last["close"], 2), ","), note),
            }
            log.append("%-4s %-8s %-6s %s  %s%%" % (upsert(m, "commodities", code, row), code,
                                                    row["date"], format(row["price"], ","), row["changePct"]))
        except Exception as e:
            errors.append("%s(%s): %s" % (code, sym, e))
            print("ERR  %-6s %s" % (code, e))

    # 2) 선물
    for code, sym, name, name_en, group, unit, dec, note in FUTURES:
        try:
            rows, meta = yahoo_daily(sym)
            rows = last_complete_close(rows, meta)
            last, prev = rows[-1], (rows[-2] if len(rows) > 1 else None)
            chg = round(last["close"] - prev["close"], 4) if prev else None
            pct = round((last["close"] / prev["close"] - 1) * 100, 2) if prev and prev["close"] else None
            row = {
                "code": code, "name": name, "nameEn": name_en, "group": group,
                "grade": "근월물 종가", "price": round(last["close"], dec), "unit": unit, "decimals": dec,
                "change": chg, "changePct": pct,
                "changeBasis": "%s 종가 대비" % (prev["date"][5:].replace("-", "/") if prev else "전일"),
                "date": last["date"],
                "sourceName": FUT_SRC % sym, "sourceUrl": "https://finance.yahoo.com/quote/%s/" % urllib.parse.quote(sym, safe=""),
                "note": "%s %s 근월물 종가 %s입니다. %s" % (
                    last["date"].replace("-", "/"), name, format(round(last["close"], dec), ","), note),
            }
            log.append("%-4s %-8s %-6s %s  %s%%" % (upsert(m, "commodities", code, row), code,
                                                    row["date"], format(row["price"], ","), row["changePct"]))
        except Exception as e:
            errors.append("%s(%s): %s" % (code, sym, e))
            print("ERR  %-6s %s" % (code, e))

    # 3) 원화 환율(하나은행 고시)
    for cur, code, name, name_en, unit, dec, per100 in FX_HANA:
        try:
            d = hana(cur)
            # 원·엔은 100엔 기준으로 표시합니다. API가 1엔 기준(값이 50 미만)이면 100을 곱합니다.
            mult = 100 if (per100 and d["price"] < 50) else 1
            price = d["price"] * mult
            row = {
                "id": code.lower().replace("/", ""), "code": code, "name": name, "nameEn": name_en,
                "price": round(price, dec), "unit": unit, "decimals": dec,
                "change": round(d["change"] * mult, dec), "changePct": d["changePct"],
                "changeBasis": "직전 하나은행 고시 대비",
                "date": (d["quotedAt"] or "")[:10] or now.date().isoformat(),
                "sourceName": "하나은행 고시 매매기준율 (%s %s회차 고시)" % ((d["quotedAt"] or "")[5:16], d["round"]),
                "sourceUrl": "https://finance.daum.net/exchanges/FRX.KRW%s" % cur,
                "note": "%s 하나은행 고시 매매기준율 %s입니다. 같은 시각 다른 통화 고시와 함께 비교할 수 있습니다." % (
                    (d["quotedAt"] or "")[5:16], format(round(price, dec), ",")),
            }
            log.append("%-4s %-8s %-6s %s  %s%%" % (upsert(m, "oilFx", code, row), code,
                                                    row["date"], format(row["price"], ","), row["changePct"]))
        except Exception as e:
            errors.append("%s(%s): %s" % (code, cur, e))
            print("ERR  %-6s %s" % (code, e))

    # 4) 24시간 시장 환율
    for sym, code, name, name_en, unit, dec in FX_MARKET:
        try:
            d = yahoo_live(sym)
            row = {
                "id": code.lower().replace("/", ""), "code": code, "name": name, "nameEn": name_en,
                "price": round(d["price"], dec), "unit": unit, "decimals": dec,
                "change": round(d["change"], dec) if d["change"] is not None else None,
                "changePct": d["changePct"],
                "changeBasis": "전일 종가 대비 (%s 조회)" % stamp,
                "date": now.date().isoformat(),
                "sourceName": "Yahoo Finance · %s (%s KST 조회)" % (sym, stamp),
                "sourceUrl": "https://finance.yahoo.com/quote/%s/" % urllib.parse.quote(sym, safe=""),
                "note": "%s 24시간 시장 환율로, 조회 시점(%s KST) 값입니다. 원화 환율 표의 하나은행 고시와는 기준이 다릅니다." % (name, stamp),
            }
            log.append("%-4s %-8s %-6s %s  %s%%" % (upsert(m, "oilFx", code, row), code,
                                                    row["date"], format(row["price"], ","), row["changePct"]))
        except Exception as e:
            errors.append("%s(%s): %s" % (code, sym, e))
            print("ERR  %-6s %s" % (code, e))

    for line in log:
        print(line)

    if not log:
        print("새로 받은 시세가 없어 저장하지 않습니다.")
        return 1

    # 기준일: 행 중 가장 최근 날짜(오늘 이후 값은 오늘로 자름)
    dates = [r.get("date") for k in ("oilFx", "commodities") for r in (m.get(k) or []) if r.get("date")]
    newest = max(dates) if dates else now.date().isoformat()
    m["asOf"] = newest
    m["updatedAt"] = now.replace(microsecond=0).isoformat()

    def span(key, codes):
        ds = sorted({r["date"] for r in (m.get(key) or []) if r.get("code") in codes and r.get("date")})
        if not ds:
            return ""
        last = ds[-1][5:].replace("-", "/")
        return last if len(ds) == 1 else "%s~%s" % (ds[0][5:].replace("-", "/"), last)

    us = span("commodities", {c for c, *_ in INDICES[:6]})
    glob = span("commodities", {c for c, *_ in INDICES[6:]})
    fut = span("commodities", {c for c, *_ in FUTURES})
    krw = span("oilFx", {c for _, c, *_ in FX_HANA})
    m["asOfNote"] = (
        "새로 넓힌 품목의 기준일입니다 — 글로벌 증시·반도체 지수는 미국 %s(현지 종가)·유럽·아시아 %s 종가, "
        "에너지·귀금속·농산 선물은 %s(현지) 종가입니다. 원화 환율(%s)은 하나은행 고시 매매기준율이고, "
        "달러지수·EUR/USD·USD/JPY·USD/CNY 는 24시간 시장 환율로 조회 시점(%s KST) 값을 적었습니다. "
        "유가·비철·중국 현물·석유화학·해운·국내 지표는 직전에 확인한 값과 기준일을 그대로 두었습니다. "
        "받지 못한 값은 비우고 추정하지 않았습니다." % (us, glob, fut, krw, stamp)
    )
    if dry:
        print("(dry-run: 저장하지 않았습니다)")
        return 0
    with open(MARKET, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
    print("saved %s (asOf %s)" % (MARKET, m["asOf"]))
    if errors:
        print("실패 %d종: %s" % (len(errors), "; ".join(errors[:5])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
