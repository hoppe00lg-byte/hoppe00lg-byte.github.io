#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""market.html 의 #market-sources 안에 '정부·공공 원자재 가격정보 5곳' 블록을 그립니다.

  python3 tools/build_official_sources.py --seed   # data/market.json 에 officialSources 최초 1회 기록
  python3 tools/build_official_sources.py          # market.html 블록만 다시 그림(멱등)

· 값은 data/market.json 의 officialSources 에서만 읽습니다(여기에 없는 숫자는 그리지 않습니다).
· 한국어 원본(market.html)만 고칩니다. /en · /zh · /ja 는 tools/i18n_build.py 가 사전으로 만듭니다.
· 마커(<!-- OFFICIAL:START --> … <!-- OFFICIAL:END -->) 사이만 다시 쓰므로 여러 번 실행해도 안전합니다.
· --seed 는 처음 한 번만. 이후 갱신은 officialSources 값만 고치고 이 스크립트를 다시 실행하세요.
"""
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MARKET = os.path.join(ROOT, "data", "market.json")
PAGE = os.path.join(ROOT, "market.html")
START = "<!-- OFFICIAL:START -->"
END = "<!-- OFFICIAL:END -->"

U_MOTIE = "https://www.motir.go.kr/kor/contents/103"
U_KOMIS = "https://www.komis.or.kr/Komis/RsrcPrice/BaseMetals"
U_PETRO = "https://www.petronet.co.kr/v3/index.jsp"
U_KORIS = "https://www.koris.or.kr/"
U_KPRC = "https://www.kprc.or.kr/main.do"
U_KOFAIR = "https://connect.kofair.or.kr/site/main/content/mainContent/priceInfo"

# 최초 기록용 값 — 2026-12-03 11:05 KST, 각 사이트 공개 화면에서 직접 확인한 값만.
SEED = {
    "updatedAt": "2026-12-03T11:20:00+09:00",
    "asOf": "2026-12-02",
    "checkedAt": "2026-12-03 11:05 KST",
    "groups": [
        {"label": "원유·에너지", "rows": [
            {"item": "두바이유 (싱가포르 FOB 현물)", "unit": "USD/bbl", "price": "89.60",
             "change": "+4.19", "pct": 4.91, "period": "일간", "src": "산업통상부·페트로넷",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "WTI (NYMEX)", "unit": "USD/bbl", "price": "86.99",
             "change": "+0.58", "pct": None, "period": "일간", "src": "페트로넷",
             "date": "2026-12-02", "url": U_PETRO},
            {"item": "브렌트 (ICE)", "unit": "USD/bbl", "price": "95.33",
             "change": "+0.54", "pct": None, "period": "일간", "src": "페트로넷",
             "date": "2026-12-02", "url": U_PETRO},
            {"item": "액화천연가스 (한국 수입가 CIF)", "unit": "USD/ton", "price": "906.93",
             "change": "+53.24", "pct": 6.24, "period": "월간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "전력용 연료탄 Global Coal Index (호주 뉴캐슬)", "unit": "USD/ton", "price": "154.51",
             "change": "+7.96", "pct": 5.43, "period": "주간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
        ]},
        {"label": "철강", "rows": [
            {"item": "열연코일 3.0x4x8mm (한국 도매가)", "unit": "KRW/ton", "price": "988,200",
             "change": None, "pct": None, "period": "월간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "고철 생철 (한국 서울 도매가)", "unit": "KRW/ton", "price": "345,000",
             "change": "-20,000", "pct": -5.48, "period": "월간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "철광석 61% (북중국 CFR)", "unit": "USD/ton", "price": "92.70",
             "change": "+1.20", "pct": 1.31, "period": "일간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "제철용 원료탄 (호주 FOB)", "unit": "USD/ton", "price": "249.00",
             "change": None, "pct": None, "period": "일간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "고철 스크랩 중량A 매입가 (한국, 전월 대비)", "unit": "KRW/kg", "price": "295",
             "change": None, "pct": -6.35, "period": "월간", "src": "한국물가협회",
             "date": "2026-12-01", "dateLabel": "2026.12", "url": U_KPRC},
        ]},
        {"label": "석유화학", "rows": [
            {"item": "나프타 (일본 CFR)", "unit": "USD/ton", "price": "819.00",
             "change": "-11", "pct": -1.33, "period": "일간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "나프타 (싱가포르 FOB)", "unit": "USD/bbl", "price": "90.66",
             "change": "+2.27", "pct": None, "period": "일간", "src": "페트로넷",
             "date": "2026-12-02", "url": U_PETRO},
            {"item": "에틸렌 (한국 FOB)", "unit": "USD/ton", "price": "1,200.00",
             "change": "-50", "pct": -4.00, "period": "주간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "폴리프로필렌 PP 수지용 일반 (한국, 전월 대비)", "unit": "KRW/ton", "price": "2,300,000",
             "change": None, "pct": 4.55, "period": "월간", "src": "한국물가협회",
             "date": "2026-12-01", "dateLabel": "2026.12", "url": U_KPRC},
        ]},
        {"label": "비철금속", "rows": [
            {"item": "전기동 (LME 현물)", "unit": "USD/ton", "price": "12,296.50",
             "change": "+4.50", "pct": 0.04, "period": "일간", "src": "산업통상부·KOMIS",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "알루미늄 (LME 현물)", "unit": "USD/ton", "price": "2,961.00",
             "change": "+56", "pct": 1.93, "period": "일간", "src": "산업통상부·KOMIS",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "니켈 (LME 현물)", "unit": "USD/ton", "price": "15,650.00",
             "change": "-380", "pct": -2.37, "period": "일간", "src": "산업통상부·KOMIS",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "아연 (LME 현물)", "unit": "USD/ton", "price": "3,711.00",
             "change": "+4", "pct": 0.11, "period": "일간", "src": "산업통상부·KOMIS",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "납 (LME 현물)", "unit": "USD/ton", "price": "1,856.00",
             "change": "+13", "pct": 0.71, "period": "일간", "src": "산업통상부·KOMIS",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "주석 (LME 현물)", "unit": "USD/ton", "price": "41,900.00",
             "change": "+850", "pct": 2.07, "period": "일간", "src": "KOMIS",
             "date": "2026-12-02", "url": U_KOMIS},
            {"item": "전기동 Cu 99.99% (한국 도매, 전월 대비)", "unit": "KRW/ton", "price": "21,338,700",
             "change": None, "pct": -1.24, "period": "월간", "src": "한국물가협회",
             "date": "2026-12-01", "dateLabel": "2026.12", "url": U_KPRC},
        ]},
        {"label": "펄프·종이", "rows": [
            {"item": "펄프 SBHK (한국 고시가)", "unit": "USD/ton", "price": "785.00",
             "change": "+25", "pct": 3.29, "period": "월간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
            {"item": "OCC 폐골판지 (한국 국내가)", "unit": "KRW/kg", "price": "93.90",
             "change": "+0.40", "pct": 0.43, "period": "월간", "src": "산업통상부",
             "date": "2026-12-02", "url": U_MOTIE},
        ]},
    ],
    "sources": [
        {"id": "motie", "name": "산업통상부 원자재가격정보", "access": "무료", "url": U_MOTIE,
         "what": "에너지·철강·석유화학·비철금속·펄프·종이 16종을 일간·주간·월간으로 공개합니다. "
                 "현지시각 2026년 12월 2일 기준 값 16종을 위 표에 넣었습니다. "
                 "경로는 정책·정보 → 통계정보 → 원자재가격정보이고, 기존 주소 motie.go.kr 은 산업통상부 개편 뒤 motir.go.kr 로 넘어갑니다."},
        {"id": "komis", "name": "한국자원정보서비스 KOMIS", "access": "무료", "url": U_KOMIS,
         "what": "광물가격(비철 6종·희소금속)·광물종합지수·시장전망지표를 로그인 없이 공개합니다. "
                 "LME 현물 기준 12월 2일 주석 41,900달러를 확인해 표에 넣었습니다. 경로는 광물자원가격 → 비철금속입니다."},
        {"id": "petronet", "name": "한국석유공사 페트로넷", "access": "일부 무료", "url": U_PETRO,
         "what": "국제원유(WTI·브렌트·두바이)·국제제품(휘발유·경유·등유·나프타)·국내 주유소·LPG 주간가격을 공개합니다. "
                 "12월 2일 국제유가 3종과 나프타(싱가포르 FOB)를 표에 넣었습니다. 심층 분석 자료 일부는 유료입니다."},
        {"id": "koris", "name": "유통물가 (한국응용통계연구원)", "access": "유료", "url": U_KORIS,
         "what": "구리·알루미늄·아연 가격과 변동 추이를 회원에게 제공합니다. "
                 "메인 화면에도 구리·알루미늄·아연과 금 소매가가 보이지만 기준일이 적혀 있지 않고 최근 LME 값과 크게 달라"
                 "(구리 11,703달러) 기준일을 확인할 수 없어 표에는 넣지 않았습니다."},
        {"id": "kprc", "name": "한국물가협회", "access": "유료", "url": U_KPRC,
         "what": "물가자료 인터넷 회원제(연 27만 원)로 20만 품목을 제공합니다. "
                 "다만 메인 화면에 2026년 12월 주요품목 가격변동 현황을 무료로 보여 주므로 PP·전기동·고철 3종을 표에 넣었습니다."},
    ],
    "notes": [
        "표의 값은 각 사이트가 공개한 화면 그대로이고, 계산하거나 추정한 값은 없습니다. 등락률을 표시하지 않은 품목은 —로 두었습니다.",
        "같은 품목이라도 기준이 다릅니다. 산업통상부 나프타는 일본 CFR(USD/ton), 페트로넷 나프타는 싱가포르 FOB(USD/bbl)이고, "
        "LME 값은 산업통상부·KOMIS 모두 12월 2일 현물입니다. 이 페이지의 중국 현물(SunSirs)·관세청 단가와도 기준이 다르니 "
        "계약·견적에는 어느 기준인지 확인하세요.",
        "정부·공공 5곳은 공정거래조정원 하도급대금 연동 확산 지원본부의 「원재료 가격정보 제공 사이트」 안내를 기준으로 골랐습니다. "
        "값은 영업일마다 갱신되고, 한국물가협회 주요품목은 매월 초에 바뀝니다.",
    ],
}


def load():
    with open(MARKET, encoding="utf-8") as f:
        return json.load(f)


def seed():
    doc = load()
    old = doc.get("officialSources")
    if old == SEED:
        print("officialSources: 이미 같습니다.")
        return
    doc["officialSources"] = SEED
    with open(MARKET, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("officialSources: data/market.json 에 기록했습니다.")


def chg(change, pct):
    if pct is None and not change:
        return '<i class="is-flat">—</i>'
    if pct is None:
        sign = "+" if str(change).startswith("+") else ("−" if str(change).startswith("-") else "")
        val = str(change).lstrip("+-")
        cls = "pr-up" if sign == "+" else ("pr-down" if sign == "−" else "is-flat")
        arrow = "▲" if sign == "+" else ("▼" if sign == "−" else "")
        return f'<i class="{cls}">{arrow}{val}</i>'
    if abs(pct) < 0.005:
        return '<i class="is-flat">0.00%</i>'
    cls = "pr-up" if pct > 0 else "pr-down"
    arrow = "▲" if pct > 0 else "▼"
    return f'<i class="{cls}">{arrow}{abs(pct):.2f}%</i>'


def md(date):
    return date[5:].replace("-", ".")


def render_block(off):
    groups = off.get("groups") or []
    body = []
    for g in groups:
        body.append(f'<tr class="pr-grp"><td colspan="5"><b>{g["label"]}</b></td></tr>')
        for r in g["rows"]:
            body.append(
                f'<tr><td class="pr-o-n"><a href="{r["url"]}" target="_blank" rel="noopener noreferrer">{r["item"]}</a></td>'
                f'<td>{r["price"]} <em>{r["unit"]}</em></td>'
                f'<td>{chg(r.get("change"), r.get("pct"))}</td>'
                f'<td>{r["period"]}</td>'
                f'<td class="pr-o-src"><span>{r["src"]}</span> · {r.get("dateLabel") or md(r["date"])}</td></tr>')

    cards = []
    for s in off.get("sources") or []:
        cards.append(
            '<div class="pr-hub-item">'
            f'<b><a href="{s["url"]}" target="_blank" rel="noopener noreferrer">{s["name"]}</a>'
            f'<em>{s["access"]}</em></b>'
            f'<span>{s["what"]}</span></div>')

    notes = "".join(f"<span>{n}</span>" + ("<br>" if i < len(off.get("notes") or []) - 1 else "")
                    for i, n in enumerate(off.get("notes") or []))

    return f'''{START}
<div class="msrc-block" id="official-prices">
  <h3>정부·공공 원자재 가격정보 5곳 — 무료 3곳은 값을, 유료 2곳은 확인 경로를</h3>
  <p class="msrc-note"><span>공정거래조정원 「원재료 가격정보 제공 사이트」 안내에 실린 곳 가운데 이 시황판에 없던 5곳을 직접 확인해 더했습니다. 산업통상부·KOMIS·페트로넷은 로그인 없이 열리는 공개 화면에서 값을 읽어 아래 표에 그대로 실었고, 유통물가·한국물가협회는 상세 시세가 회원제라 값을 추정하지 않고 확인 경로와 무료 공개분만 적었습니다.</span><br>
  <span class="pr-o-date">기준일 {off.get("asOf", "")} · 확인 {off.get("checkedAt", "")}</span></p>
  <div class="pr-scroll"><table class="pr-table pr-o-table">
    <thead><tr><th>품목 · 기준</th><th>단가</th><th>전기 대비</th><th>주기</th><th>출처 · 기준일</th></tr></thead>
    <tbody>{"".join(body)}</tbody>
  </table></div>
  <p class="pr-note">{notes}</p>
  <div class="pr-hub-grid">{"".join(cards)}</div>
  <p class="msrc-note"><span>무료·유료 구분과 확인 경로는 공정거래조정원 안내를 따랐습니다.</span> <a href="{U_KOFAIR}" target="_blank" rel="noopener noreferrer">connect.kofair.or.kr</a></p>
</div>
{END}'''


def build():
    off = load().get("officialSources")
    if not off:
        sys.exit("market.json 에 officialSources 가 없습니다. 먼저 --seed 로 기록하세요.")
    with open(PAGE, encoding="utf-8") as f:
        html = f.read()
    block = render_block(off)
    if START in html and END in html:
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, html, count=1, flags=re.S)
    else:
        sys.exit("market.html 에 OFFICIAL 마커가 없습니다(SOURCES 블록 안에 넣어 주세요).")
    if new != html:
        with open(PAGE, "w", encoding="utf-8") as f:
            f.write(new)
        print("market.html: official-prices 블록을 다시 그렸습니다.")
    else:
        print("market.html: 바뀐 내용이 없습니다.")


if __name__ == "__main__":
    if "--seed" in sys.argv:
        seed()
    build()
