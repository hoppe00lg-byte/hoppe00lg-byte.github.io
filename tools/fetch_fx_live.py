#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
시황판 실시간 환율 수집 — 하나은행 고시 (data/fx-live.json).

  python3 tools/fetch_fx_live.py            # 수집 후 저장
  python3 tools/fetch_fx_live.py --dry-run  # 저장 없이 화면 출력만

원칙
  · 하나은행이 고시한 실제 값만 담습니다. 값이 없으면 그 품목을 빼고, 만들어 넣지 않습니다.
  · 출처는 다음금융이 하나은행 고시를 그대로 내려 주는 공개 API입니다
    (https://finance.daum.net/api/exchanges/FRX.KRWUSD, FRX.KRWJPY, FRX.KRWCNY).
  · 원·엔은 100엔 기준(JPY100/KRW)입니다. API가 1엔 기준으로 내려오면 100을 곱해 맞춥니다.
  · change가 "FALL"이면 changePrice·changeRate를 음수로 바꿔 저장합니다.
  · 고시회차(recurrenceCount)·고시시각(date)을 함께 남겨 화면에서 "하나은행 1307회차 (12/11 21:10)"로
    표시할 수 있게 합니다.

파일 구조
  { "version": 1, "generatedAt": ..., "provider": "하나은행", "asOf": "2026-12-11 21:10:00",
    "recurrenceCount": 1307, "note": ...,
    "items": { "USD/KRW": { code, name, unit, decimals, price, change, changePct, changeDir,
               recurrenceCount, quotedAt, date, cashBuyingPrice, cashSellingPrice,
               ttBuyingPrice, ttSellingPrice, sourceName, sourceUrl }, ... } }
  같은 내용을 en/·zh/·ja/ 폴더의 data/fx-live.json 에도 사본으로 씁니다(외국어판 시황판용).
"""
import json
import os
import sys
import datetime
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "data", "fx-live.json")
# /en/ /zh/ /ja/ 페이지는 자기 폴더의 data/ 를 읽습니다. 같은 값을 사본으로도 씁니다.
LOCALES = ("en", "zh", "ja")
API = "https://finance.daum.net/api/exchanges/FRX.KRW{cur}"
API_DUNAMU = "https://quotation-api-cdn.dunamu.com/v1/forex/recent?codes=FRX.KRW{cur}"
REFERER = "https://finance.daum.net/"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36"
TIMEOUT = 8

# 통화, 표시 코드, 단위, 소수, 100단위 여부
TARGETS = [
    ("USD", "USD/KRW", "원", 2, False),
    ("JPY", "JPY/KRW", "원/100엔", 2, True),
    ("CNY", "CNY/KRW", "원/위안", 2, False),
]

NUM_FIELDS = ("cashBuyingPrice", "cashSellingPrice", "ttBuyingPrice", "ttSellingPrice")


def fetch(cur):
    last_err = None
    for url, ref in ((API.format(cur=cur), REFERER), (API_DUNAMU.format(cur=cur), "https://dunamu.com/")):
        try:
            req = urllib.request.Request(url, headers={
                "Referer": ref, "User-Agent": UA, "Accept": "application/json",
            })
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                data = json.loads(r.read().decode("utf-8"))
                return data[0] if isinstance(data, list) else data
        except Exception as e:
            last_err = e
    raise last_err


def num(v):
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return f if f == f else None  # NaN 제외


def build_item(cur, code, unit, dec, per100, raw):
    base = num(raw.get("basePrice"))
    if not base or base <= 0:
        return None
    # 원·엔은 100엔 기준. 1엔 기준으로 내려오면 100을 곱합니다(값이 50 미만이면 1엔 기준으로 봅니다).
    if per100 and base < 50:
        base = base * 100
    sign = -1 if str(raw.get("change", "")).upper() == "FALL" else 1
    chg = num(raw.get("changePrice"))
    rate = num(raw.get("changeRate"))
    # API는 FALL일 때 이미 음수를 내려 주기도 하고 양수를 내려 주기도 합니다.
    # 절댓값에 부호를 다시 붙여 어느 쪽이든 한 방향으로 맞춥니다.
    chg = sign * abs(chg) if chg is not None else None
    pct = sign * abs(rate) * 100 if rate is not None else None
    if per100 and chg is not None and chg < 50 and raw.get("basePrice") and num(raw.get("basePrice")) < 50:
        chg = chg * 100
    item = {
        "code": code,
        "currency": cur,
        "name": raw.get("name") or "",
        "unit": unit,
        "decimals": dec,
        "price": round(base, 4),
        "change": round(chg, 4) if chg is not None else None,
        "changePct": round(pct, 4) if pct is not None else None,
        "changeDir": str(raw.get("change", "")).upper(),
        "recurrenceCount": raw.get("recurrenceCount"),
        "quotedAt": raw.get("date"),
        "date": (raw.get("date") or "")[:10],
        "sourceName": "하나은행 고시 (다음금융)",
        "provider": raw.get("provider") or "하나은행",
        "sourceUrl": "https://finance.daum.net/exchanges/FRX.KRW" + cur,
    }
    for k in NUM_FIELDS:
        v = num(raw.get(k))
        if v is not None:
            item[k] = v
    return item


def main():
    dry = "--dry-run" in sys.argv
    items, errors = {}, []
    for cur, code, unit, dec, per100 in TARGETS:
        try:
            it = build_item(cur, code, unit, dec, per100, fetch(cur))
            if it:
                items[code] = it
            else:
                errors.append("%s: basePrice 없음" % code)
        except Exception as e:  # noqa: BLE001
            errors.append("%s: %s" % (code, e))

    if not items:
        print("수집 실패: " + "; ".join(errors), file=sys.stderr)
        return 1

    # 고시 시각이 가장 늦은 품목을 파일 기준 시각으로 씁니다(보통 세 통화가 같습니다).
    quoted = sorted((v.get("quotedAt") or "") for v in items.values())
    as_of = quoted[-1] if quoted else ""
    recs = [v.get("recurrenceCount") for v in items.values() if v.get("recurrenceCount")]
    data = {
        "version": 1,
        "generatedAt": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%Y-%m-%dT%H:%M:%S+09:00"),
        "provider": "하나은행",
        "sourceName": "하나은행 고시 (다음금융)",
        "asOf": as_of,
        "recurrenceCount": max(recs) if recs else None,
        "note": "하나은행이 고시한 매매기준율입니다. 평일 15분 간격으로 자동 갱신하며, 값이 바뀔 때만 커밋합니다.",
        "errors": errors,
        "items": items,
    }

    if dry:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    for path in [OUT] + [os.path.join(ROOT, lg, "data", "fx-live.json") for lg in LOCALES]:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
    for code, it in items.items():
        print("%s %s%s (%.2f%%) %s회차 %s" % (
            code, format(it["price"], ",.2f"), it["unit"],
            it["changePct"] or 0.0, it["recurrenceCount"], it["quotedAt"]))
    if errors:
        print("일부 실패: " + "; ".join(errors))
    return 0


if __name__ == "__main__":
    sys.exit(main())
