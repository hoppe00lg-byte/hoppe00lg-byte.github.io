#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-24 산업 데일리 12선 — 카드뉴스 데이터(4개 언어) 생성."""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-24"


def item(n, cat, kind, title, body, take):
    return {"n": n, "cat": cat, "kind": kind, "title": title, "body": body, "take": take}


# ───────────────────────────── 한국어 ─────────────────────────────
ko_items = [
    item(1, "증시", "bar",
         "코스피 5,223.44(+0.97%)·코스닥 740.53(-0.50%)…5,312 터치 뒤 5,200을 지켰다",
         "12월 23일 코스피는 50.03포인트(0.97%) 오른 **5,223.44**로 마감했다. 5,200.64(+0.53%)에 출발해 장초반 **5,312.77**(+2.69%)까지 올랐다가 오후에 5,177.49까지 밀렸고, 장 막판 기관 매수로 5,200선을 지켜냈다. 코스닥은 3.74포인트(0.50%) 내린 **740.53**으로 이틀째 하락했고, 원/달러 환율은 0.4원 내린 **1,338.9원**에 주간거래를 마쳤다.",
         "지수는 반등했지만 코스닥과 반도체가 따라오지 못해, 상승의 폭보다 수급 주체가 다음 거래일의 관건이다."),
    item(2, "수급", "finance",
         "미래대응기금 39.4조 위탁 개시…기관 9,596억, 외국인은 14거래일 만에 순매수",
         "정부는 12월 23일부터 2026년도 미래기금운용계획에 따라 미래대응기금 여유자금을 연기금투자풀에 위탁 운용하기 시작했다. 연말까지 초과세수(내국세 56조2,000억 원)에서 국채상환 5조 원과 지방교부세 10조8,000억 원 등을 뺀 **39조4,000억 원**이 전입되며, 목표 수익률은 연 4.2%, 자산 배분은 채권 61.9%·주식 15.2%(국내 64.9%·해외 12.2%)다. 이날 기관은 **9,596억 원** 순매수(8거래일 연속)했고, 외국인도 14거래일 만에 순매수로 돌아섰다(거래소 기준 59억 원, 넥스트레이드 포함 2,400억 원 안팎).",
         "내년 말 예상 여유자금 129조2,000억 원에 같은 비율을 적용하면 주식 19조6,000억 원이지만, 실제 집행 속도와 종목은 공개되지 않았다."),
    item(3, "반도체", "chip",
         "삼성전자 180,800원(+1.06%)·SK하이닉스 1,177,000원(-0.42%)…반등은 오전에 끝났다",
         "미국 하원의 대중 수출통제 법안 통과와 엔비디아 신용등급 강등에도 삼성전자는 장초반 185,700원(+3.80%)까지 올랐고 **180,800원(+1.06%)**에 마감했다. SK하이닉스는 121만5,000원(+2.79%)까지 올랐다가 **117만7,000원(-0.42%)**으로 돌아섰다. 외국인은 삼성전자 1,757억 원, SK하이닉스 896억 원을 순매수해 두 종목이 순매수 1·2위였고, 코스닥에서는 심텍(-3.81%)·주성엔지니어링(-2.23%) 등 장비주가 약했다.",
         "트럼프 대통령이 서명을 미뤘고, 법안이 중국 현지의 기존 생산시설을 규제 대상에서 빼는 조항을 담은 점이 반발 매수의 근거가 됐다."),
    item(4, "정책", "policy",
         "공공기관 174곳 지방 이전…한은 세종, 농협 전북, 코트라 부산, 2027년 하반기부터",
         "정부는 12월 23일 한성숙 국무총리 주재 합동브리핑에서 제2차 공공기관 지방이전 계획을 발표했다. 수도권 340개 기관 중 **174개(51.2%)**가 2027년 하반기부터 12개 혁신도시와 세종으로 옮긴다. 세종 27곳(한국은행·예금보험공사·서민금융진흥원), 대전 19곳(KIST), 충북 16곳(한국공항공사), 전북 15곳(농협중앙회·한국투자공사), 부산 14곳(코트라·코이카), 전남광주 16곳(수협중앙회), 강원 18곳 등이다. 산업은행·수출입은행·기업은행과 금감원·무역보험공사는 서울에 남는다.",
         "2005년 1차 이전 이후 21년 만이지만, 한국은행은 이전 시기와 한은법 개정을 협의하기로 해 세종행 시점은 아직 열려 있다."),
    item(5, "원전·희토류", "power",
         "현대건설 +8.55%·두산에너빌리티 +7.71%·유니온머티리얼 상한가…순환매가 돌았다",
         "EU가 한국수력원자력이 수주한 체코 두코바니 원전 사업의 보조금 지원을 승인하자 원전주가 올랐다. 한전기술 **+10.24%**, 두산에너빌리티 **+7.71%**, 한전산업 +5.33%, 한국전력 +3.43%였다. 공공기관 이전 기대가 겹친 건설주는 현대건설 **+8.55%(91,400원)**, 대우건설 +3.80%, GS건설 +3.05%였다. 희토류 테마에서는 유니온머티리얼이 상한가(+30%), LS에코에너지 +29.80%, 고려아연 +9.18%였고 한화에어로스페이스는 +2.20%였다.",
         "로이터가 전한 중국의 '희토류 전면 수출금지 검토'는 보도이며 중국 정부의 공식 발표가 아니어서, 법안 서명 여부에 따라 재료가 약해질 수 있다."),
    item(6, "금융안정", "finance",
         "한은 금융안정보고서…취약 자영업자 연체율 12.54%, 비취약의 16.5배",
         "한국은행이 12월 23일 발표한 금융안정보고서에서 11월 금융불안지수(FSI)는 **19.7**으로 '주의' 단계를 유지했고, 3분기 금융취약성지수(FVI)는 46.7로 장기평균(46.5)을 웃돌았다. 3분기 말 가계신용은 2,030조5,000억 원(전년비 +3.3%)이고 가계대출은 10월 6조4,000억 원·11월 5조8,000억 원 늘어 두 달간 12조2,000억 원 증가했다. 가계대출 연체율은 1.01%, 취약차주 비중은 6.8%였고, 자영업자 대출 연체율 2.04% 가운데 취약 자영업자는 **12.54%**로 비취약(0.76%)의 16.5배였다.",
         "한은은 기준금리를 0.75%포인트 더 올리면 수도권 아파트 실거래가가 1년 후 6.5%, 2년 후 9.6% 낮아질 것으로 추정했다."),
    item(7, "소비심리", "percent",
         "12월 소비심리 102.0, 석 달 연속 하락…집값 전망 -12p에 금리 전망 +4p",
         "한국은행이 12월 24일 발표한 소비자동향조사에서 12월 소비자심리지수(CCSI)는 **102.0**으로 전월(103.1)보다 1.1포인트 내려 석 달 연속 하락했고 4월(99.2) 이후 8개월 만에 가장 낮았다. 현재경기판단이 75(-3p)로 가장 많이 빠졌고 취업기회전망도 80(-3p)으로 장기평균(85)을 밑돌았다. 주택가격전망지수는 106으로 12포인트 급락(전월 118)해 3월(-12p) 이후 최대 낙폭이었고, 금리수준전망은 128(+4p), 기대인플레이션율은 2.7%(+0.1%p)였다.",
         "증시 조정과 반도체 불확실성이 소비 인식에 먼저 반영됐고, 미국 금리 인상 기대까지 겹쳐 금리 전망만 높아졌다."),
    item(8, "미국 물가", "percent",
         "미 11월 근원 PCE 3.4%, 3년 만에 최고…헤드라인 3.8%는 예상 3.7% 상회",
         "미 상무부 경제분석국이 12월 23일(현지시간) 발표한 11월 개인소비지출(PCE) 가격지수는 전년 대비 **3.8%**, 근원은 **3.4%** 올라 2023년 11월 이후 가장 높았다. 전월 대비로는 헤드라인 +0.1%, 근원 +0.2%였고 10월 헤드라인은 3.9%로 상향됐다. 휘발유 -7.9% 등 에너지(-4.6%)가 헤드라인을 눌렀지만 주거비를 뺀 근원 서비스는 전월비 0.4%·전년비 3.8%로 2024년 3월 이후 최고였고, 3분기 GDP 확정치는 연율 **4.3%**였다.",
         "근원 물가가 4개월 연속 올라 1월 연방공개시장위원회 인상 확률은 83% 안팎에서 85%로 올랐다."),
    item(9, "미국 증시", "ai",
         "S&P 7,378.44(+0.82%)·나스닥 25,028.96(+1.14%)·다우 50,106.46…9거래일 만에 5만",
         "12월 23일 뉴욕에서 S&P 500은 60.37포인트(0.82%) 오른 **7,378.44**, 나스닥은 282.98포인트(1.14%) 오른 **25,028.96**, 다우는 325.23포인트(0.65%) 오른 **50,106.46**으로 마감했다. 필라델피아 반도체지수는 1.75% 오른 9,831.26으로 전날 -4.57%를 되돌렸고, VIX는 1.65 내린 **15.70**(-9.5%)이었다. 엔비디아가 4.36% 오른 140.81달러, 앤트로픽이 **10.92%** 오른 **152.91달러**로 시가총액 2조 달러를 회복했고, 10년물은 5.02%, 달러지수는 106.34였다.",
         "지수는 AI 종목이 끌었지만 iShares 반도체 ETF(SOXX)는 0.4% 하락해, 랠리가 반도체 전반으로 번졌다고 보기는 어렵다."),
    item(10, "무역·수출통제", "trade",
         "미중 휴전 2027년 7월 10일까지 6개월 연장…수출통제법 서명 시한은 1월 1일",
         "스콧 베선트 미국 재무장관과 제이미슨 그리어 무역대표부 대표는 12월 23일 공동성명에서 2027년 1월 10일 만료 예정이던 미중 무역휴전(부산 합의)을 **7월 10일**까지 6개월 연장한다고 밝혔다. 트럼프 대통령은 마러라고의 농업법 서명 행사에서 \"양측이 추가 확대(관세)를 피할 것\"이라고 말했다. 같은 날 그는 월스트리트저널 인터뷰에서 만장일치로 통과한 수출통제 현대화법이 \"대규모 무역전쟁과 그보다 나쁜 상황\"을 부를 수 있다고 경고했고, 이 법안은 12월 21일 송부돼 서명 시한이 2027년 1월 1일 오후 11시 59분이다.",
         "법안은 동맹국에 150일의 규제 동참 시한과 90일 유예를 두고 있어, 서명 여부와 별개로 실제 시행은 내년 말까지 밀릴 수 있다."),
    item(11, "유가", "oil",
         "WTI 81.29달러(-3.62%)·브렌트 90.65달러(-3.46%)…트럼프 \"이란 즉각 행동 없다\"",
         "뉴욕상업거래소에서 2월물 WTI는 3.05달러(3.62%) 내린 **81.29달러**, 런던 ICE 2월물 브렌트는 3.25달러(3.46%) 내린 **90.65달러**로 마감해 브렌트의 5거래일 상승이 멈췄다. 트럼프 대통령이 이스라엘 아이젠코트 총리와의 회담 뒤 이란에 대한 즉각적인 군사행동 계획이 없다고 말한 것이 배경이고, 미 에너지정보청(EIA)은 원유 재고가 82만8,000배럴 늘어난 4억2,330만 배럴이라고 발표했다. 오피넷 기준 두바이유는 12월 22일 현물 **84.21달러**(+0.70달러)로 공시됐고 23일 가격은 아직 나오지 않았다.",
         "브렌트가 5거래일 동안 약 13% 올랐던 만큼, 이란 리스크가 다시 커지지 않으면 유가의 하방 압력이 더 크다."),
    item(12, "일정", "percent",
         "오늘 크리스마스 이브…한국·일본 정상 거래, 미국은 오후 1시 조기 폐장·내일 휴장",
         "12월 24일 목요일 서울은 정상 거래일(9:00~15:30)이고, 25일 성탄절에 휴장한 뒤 28~30일 사흘만 더 거래한다. 결산배당 배당락일은 29일이어서 배당을 받으려면 28일까지 매수해야 한다. 뉴욕증시는 24일 오후 1시(한국시간 25일 03:00)에, 채권시장은 오후 2시에 조기 폐장하고 25일 휴장한 뒤 28일 재개한다. 오늘 한국에서는 제논이 코스닥에 신규 상장하고, 10시 금융위원회 주간업무회의, 15시 새도약기금 대부업권 간담회가 열린다.",
         "미국 물가와 휴전 연장이 확인된 뒤 첫 국내장인 만큼, 외국인 순매수가 이틀째 이어지는지가 5,300선 안착의 조건이다."),
]

ko = {
    "aria": "2026년 12월 24일 전체 산업 데일리 12선",
    "title": "근원 PCE 3.4%·1월 인상 85%, 그래도 뉴욕은 반등 — 12월 24일 산업 12선",
    "subtitle": "미국 11월 근원 PCE가 3.4%로 3년 만에 최고를 찍고 1월 인상 확률이 85%로 올랐는데도 뉴욕은 S&P 500 7,378.44(+0.82%)·나스닥 25,028.96(+1.14%)로 반등했다. 미중 무역휴전이 2027년 7월 10일까지 6개월 연장됐고 WTI는 3.62% 내린 81.29달러였다. 한국은 미래대응기금 39.4조 원 위탁 개시와 외국인 14거래일 만의 순매수로 코스피가 5,223.44(+0.97%)에 올랐고, 정부는 공공기관 174곳의 지방이전을 발표했다.",
    "dateLabel": "26/12/24 (목)",
    "badges": ["전체산업", "목요일 개장 전", "12/23 종가 · 근원 PCE 3.4% · 미중 휴전 7/10"],
    "indicators": [
        {"label": "코스피", "value": "5,223.44", "delta": "+0.97%", "sub": "12/23 종가"},
        {"label": "코스닥", "value": "740.53", "delta": "-0.50%", "sub": "12/23 종가"},
        {"label": "원/달러", "value": "1,338.90", "delta": "-0.40원", "sub": "12/23 주간 종가"},
        {"label": "WTI", "value": "81.29", "delta": "-3.62%", "sub": "2월물 12/23"},
        {"label": "브렌트", "value": "90.65", "delta": "-3.46%", "sub": "2월물 12/23"},
    ],
    "stripNote": [
        "12/24(목) 07:21 기준 — 한국·중국·일본 증시는 개장 전, 미국은 12/23(수) 장을 한국시간 12/24 06:00에 마감했습니다. 지표는 12/23 종가·정산가이고 등락률은 12/23 하루 기준입니다",
        "원/달러는 서울 외환시장 주간 거래(15:30) 종가, 두바이유는 오피넷 12/22 공시(84.21달러)입니다. 24일 크리스마스 이브에는 한국·일본은 정상 거래, 미국은 25일 03:00 조기 폐장, 25일 한국·미국 휴장입니다",
    ],
    "flowLabel": "오늘의 흐름",
    "flow": "12월 24일 목요일 07:21, 서울과 상하이·도쿄는 개장을 앞두고 뉴욕은 12월 23일 장을 한국시간 06:00에 막 마쳤다. 미국 11월 근원 PCE가 **3.4%**로 3년 만에 최고를 찍고 1월 인상 확률이 85%로 올랐지만, 뉴욕은 **S&P 500 7,378.44(+0.82%)**·**나스닥 25,028.96(+1.14%)**·**다우 50,106.46(+0.65%)**로 반등했고 **WTI는 81.29달러(-3.62%)**로 급락했다. 오후 늦게 미중 무역휴전이 2027년 7월 10일까지 6개월 연장된다는 발표가 나왔고, 트럼프 대통령은 수출통제법에 거부권을 시사했다. 한국은 **코스피 5,223.44(+0.97%)**·**코스닥 740.53(-0.50%)**로 엇갈렸고 원/달러는 1,338.9원(-0.4원), 일본은 **닛케이 60,196.63(-1.34%)**, 중국은 **상하이 3,578.63(-0.68%)**로 반도체가 무거웠다. 오늘은 한국·일본 정상 거래, 미국 조기 폐장, 내일 성탄절 휴장이다.",
    "side": [
        "지표: 2026-12-23 종가·정산가 — 한국거래소, 서울 외환시장, 뉴욕 증시(미국 10년물·달러지수 포함), 도쿄·상하이 증시, ICE/NYMEX, 한국석유공사 오피넷(두바이유 12/22)",
        "12월 24일(목) 07:21 기준. 한국·중국·일본 증시는 개장 전, 미국은 12월 23일(수) 장을 한국시간 12월 24일 06:00에 마감했습니다",
        "출처: 한국거래소·기획예산처·기획재정부·한국은행·국토교통부·국무조정실, 연합뉴스·한국경제·매일경제·파이낸셜뉴스·머니투데이·이코노미스트, Reuters·CNBC·AP·Bloomberg·MarketWatch·CBS, 니혼게이자이·NHK·아사히, 신화사·중국인민은행·상무부·발개위",
        "오늘: 한국 정상 거래(25일 휴장) · 제논 코스닥 상장 · 10:00 금융위 주간업무회의 · 15:00 새도약기금 간담회 / 미국 24일 13:00(한국시간 25일 03:00) 조기 폐장·25일 휴장 / 일본 12:45 우에다 총재 경단련 강연·25일 도쿄 CPI",
    ],
}

# ───────────────────────────── English ─────────────────────────────
en_items = [
    item(1, "Equities", "bar",
         "S&P 500 rises 0.82% to 7,378.44 and the Dow reclaims 50,000 for the first time in nine sessions",
         "The S&P 500 gained **60.37 points, or 0.82%, to 7,378.44** on Wednesday and the Nasdaq Composite rose **1.14% to 25,028.96**. The Dow added 325.23 points, or 0.65%, to **50,106.46**, its first close above 50,000 since Dec. 9, while the Russell 2000 gained 0.45% to 2,688.78 and the Nasdaq-100 rose 1.22% to 27,865.04. The index sits about 0.4% below its 200-day moving average.",
         "The rebound was led by two AI names and a trade-truce headline, not by broad demand — breadth stayed narrow."),
    item(2, "Inflation", "percent",
         "Core PCE accelerates to 3.4%, the highest in three years; headline 3.8% tops the 3.7% forecast",
         "The BEA's November PCE price index rose **0.1% on the month and 3.8% on the year**, above the 3.7% consensus, while core PCE rose **0.2% m/m and 3.4% y/y**, matching the forecast and marking the highest since November 2023. October headline was revised up to 3.9%. Gasoline fell 7.9% and energy goods and services dropped 4.6%, but core services ex-housing rose 0.4% on the month and 3.8% on the year. Q3 GDP growth was left at an annualized **4.3%**.",
         "The Fed's preferred gauge has now risen four straight months, which is why the January hike probability moved from about 83% to 85%."),
    item(3, "Fed & rates", "finance",
         "January hike odds rise to 85% as the 10-year holds 5.02% and 5-year TIPS clear at 2.712%",
         "Fed funds futures priced an **85%** chance of a 25bp hike at the Jan. 26-27 meeting, up from about 83% before the data. The 10-year Treasury yield finished near **5.02%**, after touching 5.042%, its highest since Dec. 7; the 2-year rose 1.5bp to **4.865%** and the 30-year to **5.423%**. The Treasury sold **$24 billion** of 5-year TIPS at a real yield of **2.712%**, the highest since 2008, with the auction stopping through by 1.3bp. The Fed's target range is 4.00-4.25% after the Dec. 9 hike.",
         "Markets now price two to three hikes in 2027, so the question is not whether money gets tighter but for how long."),
    item(4, "Trade truce", "trade",
         "U.S. and China extend the Busan trade truce six months, to July 10, 2027",
         "Treasury Secretary Scott Bessent and USTR Jamieson Greer announced Wednesday that the U.S.-China trade truce, due to expire Jan. 10, will be extended to **July 10, 2027**. Trump confirmed it at a farm-bill signing event at Mar-a-Lago, saying both sides would \"avoid further escalation — that means tariffs.\" The 2025 Busan agreement kept U.S. tariffs from rising in exchange for China easing rare-earth export controls and buying more U.S. farm goods.",
         "The extension removes the January cliff for tariffs and rare earths but does not touch the chip-export bill sitting on the president's desk."),
    item(5, "Chip bill", "chip",
         "Trump weighs a veto on the chip bill with a Jan. 1 deadline; Beijing threatens retaliation",
         "The Export Controls Modernization Act, passed unanimously by the Senate and 331-0 by the House, reached Trump on Dec. 21; he must sign or veto by **Jan. 1 at 11:59 p.m.**, or let it die by pocket veto if Congress is out of session. Trump told the WSJ the bill could trigger \"a massive trade war and worse\" and said the semiconductor market is \"collapsing.\" China has warned of \"resolute measures\"; Reuters reported Beijing is weighing broad rare-earth export curbs, including a full ban and restrictions on foreign equipment made with Chinese rare earths.",
         "Even if signed, MATCH gives allies 150 days plus a 90-day waiver, so the actual rules could slip to late 2027."),
    item(6, "AI stocks", "ai",
         "Anthropic jumps 10.9% to $152.91 and retakes a $2 trillion market value",
         "Anthropic rose **10.92% to $152.91** on Wednesday, adding about **$201 billion** in market value and recovering most of an 11% two-day slide in its first week as a Nasdaq-100 member. Jefferies kept it a top pick with a **$165** target, and Yorkville Ives' Dan Ives laid out a **$200** bull case. The stock is 2.1% below its Dec. 18 record close of $155.07, with a second lock-up tranche of up to **303 million shares** due Jan. 5.",
         "The rebound was credited to the Dec. 21 launch of Claude Opus 5.6 and Sonnet 5.6 and bullish analyst notes, not to a change in the chip rules."),
    item(7, "Semiconductors", "chip",
         "Nvidia rebounds 4.36% to $140.81 and the SOX gains 1.75% after Tuesday's 4.57% slide",
         "Nvidia rose **4.36% to $140.81** on Wednesday, a day after S&P Global cut its credit rating to AA- from AA and a report said its Jetson chips were found in Russian drones. AMD gained 2.52% to $487.62, Broadcom 2.75% to $399.65 and Micron slipped 0.37% to $771.03. The Philadelphia Semiconductor Index rose **1.75% to 9,831.26**, yet the iShares Semiconductor ETF (SOXX) fell 0.4%; SK Hynix's ADR added 1.72% to $127.49.",
         "A one-day rebound in the index with a lower chip ETF says buyers came back for specific names, not for the whole sector."),
    item(8, "Energy", "oil",
         "WTI falls 3.62% to $81.29 and Brent 3.46% to $90.65 after Trump rules out an immediate Iran strike",
         "WTI for February delivery settled **$3.05, or 3.62%, lower at $81.29** a barrel and Brent fell **$3.25, or 3.46%, to $90.65**, ending a five-day run of about 13%. Trump said there was no \"immediate plan\" for new military action on Iran after meeting Israeli Prime Minister Gadi Eisenkot. The EIA reported crude inventories rose **828,000 barrels to 423.3 million**, against an expected draw, and the U.S. rig count rose two to 614, the highest since April 2024.",
         "Even with tankers reportedly attacked in the Strait of Hormuz, traders treated the Iran premium as temporary."),
    item(9, "Housing & data", "property",
         "New home sales drop 11.1% to 562,000, the lowest since September 2022",
         "November new single-family home sales fell **11.1% to a 562,000 annual rate**, far below the 650,000 forecast, after October was revised down to 632,000; sales were **25.8% lower than a year earlier**. The median price rose 2.3% to $411,800 and supply reached 10.1 months, the highest since 2022, with sales in the South down 22.5%. Weekly jobless claims held at 181,000, core capital goods orders fell 1.5% m/m, and the Atlanta Fed's Q4 GDPNow estimate sits at 1.5%.",
         "The data show the rate increases are biting housing and investment first, even as inflation stays hot."),
    item(10, "Dollar & volatility", "percent",
         "Dollar index holds 106.34 near a 21-month high as the VIX slides 9.5% to 15.70",
         "The ICE U.S. Dollar Index rose 0.22% to **106.34**, within 0.3% of its 52-week high of 106.65 set Dec. 16 and up about 8% this year, while the dollar traded near **161.82 yen**. The VIX fell 1.65 points, or **9.5%, to 15.70**. Spot gold rose about 0.8% to around **$3,620** an ounce after testing Tuesday's low at $3,567.98, still capped by yields above 5%.",
         "A calm VIX with a firm dollar means the market is hedging inflation risk through rates, not through equity selling."),
    item(11, "Crypto", "crypto",
         "Bitcoin holds near $47,100 as the Treasury finalizes its state stablecoin rule",
         "Bitcoin traded around **$47,100** into the U.S. close, down 1.8% from its daily open of $47,961 and recovering from a session low of $46,075 hit after the PCE print. Ether was near **$1,520** and Coinbase rose 1.18% to $98.23. The Treasury finalized its rule for state-chartered stablecoin issuers on Wednesday, while equities rallied and volatility collapsed.",
         "Crypto ended flat on a day when stocks rallied and oil fell 3%, a sign the bid is waiting for a policy catalyst rather than rates."),
    item(12, "Calendar", "percent",
         "Christmas Eve: U.S. stocks close at 1 p.m. ET, bonds at 2 p.m.; markets shut Dec. 25",
         "Wednesday's PCE report was the last major U.S. data cluster of 2026, with jobless claims and new home sales also released early. On Dec. 24 U.S. equities close at **1 p.m. ET** (03:00 KST Dec. 25) and bonds at 2 p.m., and markets are closed Dec. 25, reopening Dec. 28; Dec. 31 is a normal U.S. session. Korea and Japan trade normally Dec. 24, Korea is shut Dec. 25 and ends 2026 on Dec. 30; Tokyo is open Dec. 25, when it releases December CPI.",
         "With U.S. catalysts exhausted until Dec. 28, the holiday session will trade on positioning, thin liquidity and the Tokyo CPI print."),
]

en = {
    "aria": "Industry Daily 12 for December 24, 2026",
    "title": "Core PCE at a three-year high of 3.4% and 85% odds of a January hike — and stocks still rose: Industry Daily 12 for Dec 24",
    "subtitle": "November core PCE accelerated to 3.4% and January hike odds rose to 85%, yet New York rallied: the S&P 500 added 0.82% to 7,378.44 and the Nasdaq 1.14% to 25,028.96. Washington and Beijing extended their trade truce to July 10, 2027, and WTI fell 3.62% to $81.29. In Seoul, a 39.4 trillion-won fund launch and the first foreign net buying in 14 sessions lifted the Kospi 0.97% to 5,223.44 as the government announced the relocation of 174 public agencies.",
    "dateLabel": "Thu, Dec 24, 2026",
    "badges": ["All industries", "Thursday — pre-open", "Dec 23 closes · Core PCE 3.4% · Truce to Jul 10"],
    "indicators": [
        {"label": "S&P 500", "value": "7,378.44", "delta": "+0.82%", "sub": "Dec 23 close"},
        {"label": "Nasdaq", "value": "25,028.96", "delta": "+1.14%", "sub": "Dec 23 close"},
        {"label": "10Y Treasury", "value": "5.02%", "delta": "+1bp", "sub": "Dec 23 close"},
        {"label": "Dollar index", "value": "106.34", "delta": "+0.22%", "sub": "Dec 23 close"},
        {"label": "WTI", "value": "81.29", "delta": "-3.62%", "sub": "Feb contract, Dec 23"},
    ],
    "stripNote": [
        "Compiled at 07:21 KST on Dec 24 — Korean, Chinese and Japanese markets are pre-open, and New York finished its Dec 23 session at 06:00 KST on Dec 24. Levels are Dec 23 closes and settlements; changes are for Dec 23",
        "US figures are Dec 23 New York closes; Tokyo and Shanghai figures are Dec 23 closes. Dec 24 is Christmas Eve: Korea and Japan trade normally, US stocks close at 1 p.m. ET (03:00 KST Dec 25), and markets are shut Dec 25",
    ],
    "flowLabel": "Today's thread",
    "flow": "Thursday 07:21 KST: Seoul, Shanghai and Tokyo are pre-open and New York has just closed a Wednesday session. November core PCE printed **3.4%**, the highest in three years, and January hike odds rose to 85%, yet the **S&P 500 rose 0.82% to 7,378.44**, the **Nasdaq gained 1.14% to 25,028.96** and the **Dow reclaimed 50,000 at 50,106.46** as Nvidia and Anthropic rebounded and **WTI fell 3.62% to $81.29**. Late in the session Washington and Beijing extended their trade truce to **July 10, 2027**. Asia was mixed: **Kospi +0.97% to 5,223.44**, **Nikkei -1.34% to 60,196.63**, **Shanghai -0.68% to 3,578.63**. Today is a normal session in Seoul and Tokyo and an early close in New York.",
    "side": [
        "Data: Dec 23, 2026 closes and settlements — NYSE and Nasdaq, Korea Exchange, Tokyo and Shanghai bourses, US Treasury, ICE/NYMEX, ICE dollar index",
        "Compiled at 07:21 KST on Dec 24. Korean, Chinese and Japanese markets are pre-open; New York closed its Dec 23 session at 06:00 KST on Dec 24",
        "Sources: US BEA, Federal Reserve, Labor Department, Census Bureau, Treasury, Reuters, CNBC, AP, Bloomberg, MarketWatch, Investor's Business Daily, CBS News, Nikkei, NHK, Bank of Japan, Xinhua, China's commerce ministry, NDRC and central bank, Korea Exchange, Bank of Korea",
        "Next: Dec 24 US early close 1 p.m. ET (stocks) / 2 p.m. (bonds), Korea and Japan trade normally / Dec 25 Christmas — US and Korea closed, Tokyo CPI (core expected 3.2%) / Dec 28 US and Korea reopen; Dec 30 last Korean session of 2026",
    ],
}

# ───────────────────────────── 中文 ─────────────────────────────
zh_items = [
    item(1, "股市", "bar",
         "沪指跌0.68%报3,578.63点，创业板指重挫2.52%，超4,800只个股下跌",
         "12月23日沪指跌**24.43点（0.68%）**收报**3,578.63点**，深证成指跌**1.73%**报10,437.29点，创业板指跌**2.52%**报2,227.33点，科创50跌2.67%报1,246.21点，北证50跌2.84%报781.82点。沪深北三市成交额**1.319万亿元**，较前一交易日缩量约1,230亿元；全市场717只个股上涨、4,815只下跌，涨停35家、跌停35家。",
         "成交缩至阶段低位，指数失守3,600点，说明年末资金并未离场，而是在算力与红利之间重新分配。"),
    item(2, "盘面", "chip",
         "CPO、半导体集体下挫，中际旭创创年内新低；银行、港口、高速公路逆势走强",
         "12月23日AI硬件方向集体调整，中际旭创股价创年内新低，光库科技、景旺电子、剑桥科技、新易盛等大跌；通信、电子、机械设备板块跌幅居前。银行、石油石化、煤炭、港口、高速公路、航运港口板块涨幅居前，红利资产展现韧性。光刻机概念走势活跃，东方嘉盛、华亚智能涨停；食品饮料板块持续活跃，安记食品2连板。",
         "美国芯片出口管制预期压着成长股，资金转进现金流稳定的红利板块，年末的防御特征明显。"),
    item(3, "出口管制", "trade",
         "商务部：美《2026年出口管制现代化法案》性质恶劣，必将坚决反制",
         "针对美国会通过的《2026年出口管制现代化法案》（含AI监管、芯片安全、MATCH等法案），商务部新闻发言人表示，美方泛化国家安全，把商业芯片、通用算力正常研发贴上安全标签，严重破坏国际经贸秩序，“如美方一意孤行，中方必将坚决采取措施予以反制”。据路透社报道，中国正评估包括全面禁止出口在内的广泛稀土出口限制，并考虑将使用中国稀土的外国半导体设备纳入管制；商务部未回应置评请求。",
         "法案还差特朗普签字，而据路透社报道的稀土选项仍是评估阶段，中方官方并未宣布具体措施。"),
    item(4, "民营经济", "policy",
         "八部门发文：支持民企参与铁路、核电、AI、集成电路等国家重大项目",
         "国家发展改革委等八部门印发《关于完善民营企业参与国家重大项目建设长效机制的实施方案》，鼓励民企参与铁路、高速公路、机场、核电、水电、风光大基地、进口LNG接收储运、供水等基础设施项目，支持发起人工智能、集成电路、具身智能、生物制造等新兴产业重大项目，牵头承担量子科技、可控核聚变、生命科学等重大科技任务。方案同时严禁违法违规设置参与障碍，支持股权投资基金融资参与。",
         "1—11月民间投资同比下降12.1%，方案能否奏效要看项目清单和资金到位，而非文件数量。"),
    item(5, "人民币与流动性", "finance",
         "人民币中间价调贬21个基点报6.7081，央行单日净回笼1,300亿元",
         "12月23日人民币对美元中间价报**6.7081**，较前一交易日调贬**21个基点**（前值6.7060），在岸人民币16时30分收报**6.70520**，对美元继续走强。央行当日开展**1,170亿元**隔夜逆回购操作（利率1.25%），对冲2,470亿元到期后单日净回笼**1,300亿元**。银行间资金面整体均衡，隔夜回购R001成交额突破6.4万亿元。",
         "中间价小幅调贬、在岸价却走强，叠加净回笼，显示央行在年末既稳汇率又不愿过度投放。"),
    item(6, "外汇管理", "policy",
         "外汇局发布新规：贸易外汇结算便利化推广至全国，2027年2月1日起施行",
         "国家外汇管理局12月23日发布通知，进一步优化经常项目外汇管理，措施覆盖货物贸易、服务贸易以及企业、个人、保险公司和支付机构，自**2027年2月1日**起施行。货物贸易方面，将跨境贸易外汇结算便利化试点推广至全国，并优化贸易信贷报告以降低中小企业运营成本；服务贸易方面，为经批准的国际展会、赛事等提供绿色通道，允许主办城市银行在活动期间为境外运动员、裁判等提供服务。",
         "新规把便利化从试点扩展到全国，但贸易信贷报告的具体实施日期另行公布，企业还需等待细则。"),
    item(7, "中美经贸", "trade",
         "中美宣布将贸易休战延长6个月至2027年7月10日",
         "美国财长贝森特与贸易代表格里尔12月23日发表联合声明，宣布将原定2027年1月10日到期的中美贸易休战（釜山协议）延长6个月，至**2027年7月10日**。特朗普在佛罗里达州海湖庄园的农业法案签署活动上确认了这一消息，称双方将“避免进一步升级，也就是关税”。原协议签于2025年10月，美方暂缓提高关税，中方放松稀土出口管制并承诺扩大采购美国农产品。",
         "休战延长稳住了关税与稀土两条线，但没有解决国会送交白宫的芯片出口管制法案。"),
    item(8, "芯片法案", "chip",
         "特朗普暗示可能否决芯片管制法案，签署期限为1月1日",
         "美国国会参众两院先后一致通过《2026年出口管制现代化法案》，法案于12月21日送交特朗普，他须在**2027年1月1日23时59分**前签署或否决。特朗普在接受《华尔街日报》采访时称，该法案可能引发“大规模贸易战以及更糟的局面”，并表示半导体市场“正在崩塌”，主张只管制最先进的AI芯片。若他不行使否决权而拖到国会休会，法案可能在10天后自动作废（口袋否决）。",
         "即便签署，MATCH法案给盟友150天并允许再延期90天，实际管制可能推迟到2027年底。"),
    item(9, "汽车", "auto",
         "前11个月汽车销量2,937.6万辆，新能源占56%，出口首破千万辆",
         "中国汽车工业协会数据显示，2026年前11个月汽车销量达**2,937.6万辆**，其中新能源汽车**1,646.1万辆**，同比增长**11.4%**，占新车总销量的**56%**。同期汽车出口**1,030.3万辆**，同比增长**62.4%**，年内累计出口量首次突破1,000万辆。在“反内卷”整治背景下，车企从调整产品结构、加大关键零部件自研到完善海外经营体系展开调整。",
         "出口增速远高于国内销量，海外市场已成为增量主力，但也意味着贸易摩擦风险的敞口更大。"),
    item(10, "大宗商品", "oil",
         "国际油价大跌逾3%，WTI结算81.29美元、布伦特90.65美元",
         "12月23日，特朗普表示目前没有对伊朗采取新军事行动的计划，加上美元走强与美国原油库存增加，国际油价大跌。WTI 2月合约结算价下跌3.05美元（3.62%）至**81.29美元/桶**，布伦特2月合约下跌3.25美元（3.46%）至**90.65美元/桶**。美国能源信息署数据显示，截至12月18日当周原油库存增加82.8万桶至4.233亿桶，市场预期为减少76.4万桶。",
         "据韩国石油公社数据，迪拜现货12月22日报84.21美元（+0.70美元），12月23日报价尚未公布。"),
    item(11, "美国宏观", "percent",
         "美国11月核心PCE同比3.4%创三年新高，1月加息概率升至85%",
         "美国11月PCE物价指数同比上涨**3.8%**（预期3.7%），环比上涨0.1%；核心PCE同比上涨**3.4%**（预期3.3%），创2023年11月以来新高，环比上涨0.2%。汽油价格下跌7.9%拖累整体，但剔除住房的核心服务价格环比涨0.4%、同比涨3.8%。三季度GDP终值维持年化4.3%。数据公布后，10年期美债收益率升至5.02%附近，美元指数涨0.22%至106.34，联邦基金利率期货显示1月加息概率约85%。",
         "对人民币而言，中美利差再度走阔，中间价小幅调贬的压力仍在。"),
    item(12, "日程", "percent",
         "平安夜：A股正常交易，美股提前至美东13时收盘，25日美股休市",
         "12月24日为平安夜，A股正常交易（12月25日不因圣诞节休市），港股12月25日休市。美国股市24日提前至美东时间**13时**收盘（韩国时间25日03时），美债市场14时收盘，25日休市，28日恢复交易；12月31日美股正常交易。韩国股市25日休市，28日至30日为年内最后三个交易日，30日为年末收官。",
         "美国重要数据要到12月28日才恢复发布，节前A股主要看外盘情绪与年末资金的调仓方向。"),
]

zh = {
    "aria": "2026年12月24日全产业每日十二选",
    "title": "核心PCE 3.4%创三年新高、1月加息概率85%，美股为何仍反弹——12月24日产业十二选",
    "subtitle": "美国11月核心PCE同比涨3.4%创三年新高，1月加息概率升至85%，但美股依然反弹：标普500涨0.82%至7,378.44点，纳指涨1.14%至25,028.96点。中美将贸易休战延长至2027年7月10日，WTI跌3.62%至81.29美元。A股12月23日承压，沪指跌0.68%报3,578.63点，创业板指跌2.52%，超过4,800只个股下跌；韩国KOSPI涨0.97%至5,223.44点。",
    "dateLabel": "26/12/24（周四）",
    "badges": ["全行业", "周四开盘前", "12/23收盘 · 核心PCE 3.4% · 休战延至7/10"],
    "indicators": [
        {"label": "上证指数", "value": "3,578.63", "delta": "-0.68%", "sub": "12/23收盘"},
        {"label": "深证成指", "value": "10,437.29", "delta": "-1.73%", "sub": "12/23收盘"},
        {"label": "创业板指", "value": "2,227.33", "delta": "-2.52%", "sub": "12/23收盘"},
        {"label": "人民币中间价", "value": "6.7081", "delta": "-21基点", "sub": "12/23"},
        {"label": "布伦特原油", "value": "90.65", "delta": "-3.46%", "sub": "2月合约 12/23"},
    ],
    "stripNote": [
        "数据截至12月24日07:21（韩国时间）——韩国、中国、日本股市尚未开盘，美国于韩国时间12月24日06:00结束12月23日（周三）交易。所有指数均为12月23日收盘价，涨跌幅为当日变动",
        "人民币中间价为12月23日数据，布伦特为2月合约12月23日结算价。24日为平安夜：韩国、日本正常交易，美国股市提前至美东13时（韩国时间25日03时）收盘，25日韩国、美国休市",
    ],
    "flowLabel": "今日脉络",
    "flow": "12月24日（周四）韩国时间07:21，沪深、首尔、东京尚未开盘，纽约已结束12月23日交易。美国11月核心PCE同比**3.4%**创三年新高，1月加息概率升至85%，但美股在英伟达与Anthropic反弹、油价大跌带动下走高：**标普500涨0.82%至7,378.44点**，纳指涨1.14%，道指重返5万点。盘后美国与中国宣布将贸易休战延长至**2027年7月10日**。A股12月23日承压：**上证指数跌0.68%报3,578.63点**，深证成指跌1.73%，创业板指跌2.52%，超过4,800只个股下跌，AI硬件与CPO领跌，银行、港口逆势走强；韩国KOSPI涨0.97%，日经跌1.34%。今日A股正常交易。",
    "side": [
        "数据：2026年12月23日收盘价与结算价——上海、深圳、北京证券交易所，中国外汇交易中心，纽约股市，美国财政部，ICE/NYMEX",
        "编制于12月24日07:21（韩国时间）。韩国、中国、日本股市尚未开盘，纽约于韩国时间12月24日06:00结束12月23日交易",
        "来源：新华社、中国政府网、国家统计局、发改委、商务部、中国人民银行、国家外汇管理局、财政部、澎湃新闻、第一财经、财新、上海证券报、证券时报、Reuters、CNBC、Bloomberg、日本银行、日本财务省、韩国交易所、韩国银行",
        "今日：A股正常交易（25日不因圣诞节休市，港股25日休市）· 美国股市24日提前收盘（韩国时间25日03时）、25日休市 · 12月30日为韩国股市年内最后交易日",
    ],
}

# ───────────────────────────── 日本語 ─────────────────────────────
ja_items = [
    item(1, "株式", "bar",
         "日経平均続落816円安の6万196円—TOPIXは5営業日ぶり反落、売買代金6兆2,437億円",
         "23日の東京株式市場で日経平均株価は前日比**816円97銭（1.34%）安**の**6万196円63銭**と続落し、この日の安値圏で終えた。TOPIXは**21.92ポイント（0.56%）安**の3,899.59と5営業日ぶりに反落し、JPXプライム150は0.78%安の1,624.81だった。東証プライムの売買代金は**6兆2,437億円**と4月7日以来の低水準で、値下がり764銘柄が値上がり712銘柄を上回った。",
         "米中対立への警戒から半導体装置株が売られた一方、石油・海運・非鉄は買われ、指数の下げを業種構成が和らげた。"),
    item(2, "半導体株", "chip",
         "アドバンテストが6%近く下落、東エレク・スクリン・コクサイエレ安い—日経半導体株指数-1.90%",
         "米議会が対中半導体輸出規制を強める法案を可決したことを受け、23日の東京市場では半導体関連株に売りが出た。アドバンテストが**6%近く下落**し、中国売上比率が相対的に高い東京エレクトロン、スクリーン、コクサイエレクトロニクス、レーザーテックが下げた。日経半導体株指数は**1.90%安**の17,151.38だった。",
         "法案は同盟国に150日以内の同等規制を求めており、装置メーカーの中国売上への警戒が先に売り込まれた。"),
    item(3, "米株・先物", "ai",
         "米国株は反発、S&P500は0.82%高の7,378.44—大証夜間の日経平均先物は820円高の6万1,050円",
         "23日の米国市場でS&P500は**60.37ポイント（0.82%）高**の**7,378.44**、ナスダック総合は1.14%高の25,028.96、ダウ平均は325.23ドル高の**50,106.46**と9営業日ぶりに5万ドル台を回復した。フィラデルフィア半導体指数（SOX）は**1.74%高**の9,831.265、VIXは1.65低下の15.70。これを受け大証の夜間取引で日経平均先物（27年3月物）は**820円高の6万1,050円**で引け、CME先物も6万855円だった。",
         "原油安や米中休戦延長を好感した買い戻しで、東京市場も朝は反発して始まる可能性が高い。"),
    item(4, "為替", "percent",
         "円相場は161円台後半、17時161円72〜73銭—24日朝は161円71〜77銭で介入警戒",
         "23日の東京外国為替市場で円相場は反落し、17時時点で前日同時点より**20銭円安・ドル高**の**1ドル=161円72〜73銭**だった。米11月コアPCEが予想を上回り1月利上げ確率が85%に上昇、米国時間23日には161円95銭まで上伸したが、11月新築住宅販売の悪化と162円手前の介入警戒で161円55銭台まで戻した。24日7時台は161円71〜77銭、ユーロは対円で**1年2カ月ぶり安値**の172円台前半が続く。",
         "日米金利差は縮まらず、162円突破の試しと当局のけん制が今日の薄商いでぶつかる。"),
    item(5, "米物価", "percent",
         "米11月コアPCEは前年比3.4%と3年ぶり高水準—ヘッドラインは3.8%、1月利上げ確率85%",
         "米商務省経済分析局が23日発表した11月PCE価格指数は前年比**3.8%**上昇（予想3.7%）し、変動の大きい食品とエネルギーを除くコアは**3.4%**上昇（予想3.3%）と2023年11月以来の高水準となった。前月比はヘッドライン+0.1%、コア+0.2%。ガソリンが7.9%下落しエネルギーは4.6%下がったが、住居費を除くコアサービスは前月比0.4%・前年比3.8%上昇。7—9月期GDP確報値は年率**4.3%**で据え置かれた。",
         "利上げ確率は発表前の約83%から85%に上がり、2027年に2〜3回の利上げが織り込まれている。"),
    item(6, "債券", "finance",
         "10年債利回りは2.725%、米5年TIPSは実質2.712%で2008年以来の高利回り入札",
         "23日の国債市場で長期金利は前日比0.015%高い**2.725%**（17時45分）と上昇した。米国では10年債利回りが**5.02%**前後で推移し、財務省が実施した5年物物価連動国債（TIPS）240億ドルの入札は実質利回り**2.712%**と対象開始の2008年以来最高だった。24日は午前10時30分に2年物国債入札が予定され、米10年債利回りと並んで円債の重しとなる。",
         "日本の長期金利2.7%台と米10年5%台が同時に残る状態が、日銀の追加利上げ判断の環境になる。"),
    item(7, "日銀", "policy",
         "日銀議事要旨「利上げ継続の必要性で一致」、一部委員は中立金利まで速やかな引き上げを主張",
         "日銀が23日8時50分に公表した10月29〜30日分の金融政策決定会合議事要旨では、政策委員が**利上げ継続の必要性で一致**し、一部委員が**中立金利水準まで速やかに利上げすべき**との考えを示した。日銀は18日の会合で政策金利を1.25%から**1.5%**へ引き上げた（賛成7・反対2）。植田和男総裁は24日12時45分に日本経済団体連合会の審議員会で講演し、追加利上げの時期について手がかりを探る場になる。",
         "講演で春闘や為替、中立金利への踏み込んだ言及があれば、薄い流動性の中で円買いが瞬間的に強まりやすい。"),
    item(8, "2027年度予算", "policy",
         "2027年度予算案、一般会計151.7兆円で過去最大—新規国債は39.5兆円、25日閣議決定へ",
         "政府の2027年度予算案は一般会計総額が**151.7兆円**と過去最大になり、2026年度当初予算（122兆円）から約24.3%増える。高市早苗首相は23日、歳出規模がほぼ固まったと表明し、税収は**100兆円**に迫り、新規国債発行は**39.5兆円**に抑える方針を示した。成長戦略や危機対応の投資関連に13兆円以上を配分し、基金を見直す「日本版政府効率化」で3兆円以上を国庫に戻す。予算案は25日の閣議で決定される。",
         "歳出の拡大を税収と基金の見直しで賄う構図だが、2.7%台の長期金利は国債費の増加を静かに織り込んでいる。"),
    item(9, "エネルギー", "oil",
         "WTI 81.29ドル・ブレント90.65ドル、イラン行動後退で3%超下落",
         "23日の原油市場でWTI2月物は**3.05ドル（3.62%）安**の**1バレル=81.29ドル**、ブレント2月物は**3.25ドル（3.46%）安**の**90.65ドル**で清算され、ブレントは5日続伸を止めた。トランプ大統領がイスラエルのアイゼンコット首相と会談した後、イランへの即時の軍事行動計画はないと述べた。米エネルギー情報局（EIA）は原油在庫が82万8,000バレル増の4億2,330万バレルだったと発表し、米国の石油掘削リグ稼働数は2基増の614基と2024年4月以来の高水準だった。",
         "ホルムズ海峡での油輪攻撃が続いても、需給面では原油安が日本の輸入物価と家計の重しを軽くする。"),
    item(10, "経済指標", "percent",
         "24日8時50分に11月企業向けサービス価格指数、予想は前年比+4.0%—25日には東京CPI",
         "24日は午前8時50分に11月の企業向けサービス価格指数が発表される。市場予想は前年比**+4.0%**で、10月の4.2%（1990年以来の伸び）からやや鈍化するが日銀の目標を大きく上回る。同日は午後2時に10月の景気動向指数改定値と11月全国スーパー売上高、25日朝には12月の東京都区部消費者物価指数（コア予想**+3.2%**、前月2.9%）が発表される。",
         "サービス価格と東京CPIがともに予想を上回れば、1月の追加利上げ観測を直接後押しする。"),
    item(11, "中国", "trade",
         "上海総合-0.68%の3,578.63、人民元中間値6.7081—商務省は米法案に反発",
         "23日の中国株式市場で上海総合指数は**0.68%安**の**3,578.63**、深セン成分指数は1.73%安の10,437.29、創業板指数は2.52%安の2,227.33だった。人民元対ドル中間値は**6.7081**と前日比21ポイント元安。中国人民銀行は1,170億元の翌日物逆レポ（1.25%）を実施し、1,300億元を純回収した。中国商務省は米国の輸出管理近代化法案について「性質が悪質」と反発し、対抗措置を示唆した。",
         "人民元は対ドルでむしろ強含み（16時30分6.70520元）だが、株はAI・半導体が重く、政策と市場の温度差が大きい。"),
    item(12, "日程", "percent",
         "24日はクリスマスイブ—東京は通常取引、米国は短縮取引、25日は米韓が休場",
         "12月24日の東京市場は通常取引で、大納会は12月30日、12月31日から1月3日まで休場となる。米国は24日が短縮取引（株式は東部時間13時、債券は14時）で、25日はクリスマスで休場、28日に再開する。韓国は25日休場で、28〜30日が年内最後の取引、30日が大納会。日本は25日も売買があり、朝に12月の東京都区部CPIを発表する。",
         "米国の大型指標は28日まで途切れるため、年末薄商いの東京は先物とアジア株、植田総裁の発言に反応しやすい。"),
]

ja = {
    "aria": "2026年12月24日 全産業デイリー12選",
    "title": "コアPCE3.4%・1月利上げ確率85%、それでもNY株は反発——12月24日 産業12選",
    "subtitle": "米11月コアPCEは前年比3.4%と3年ぶり高水準、1月利上げ確率は85%に上昇したが、米国株は反発しS&P500は0.82%高の7,378.44、ナスダックは1.14%高の25,028.96だった。米中は貿易休戦を2027年7月10日まで6カ月延長し、WTIは3.62%安の81.29ドル。東京は日経平均60,196.63（-1.34%）と続落したが、夜間先物は61,050円と反発した。",
    "dateLabel": "26/12/24（木）",
    "badges": ["全産業", "木曜・寄り付き前", "12/23終値 · コアPCE3.4% · 休戦7/10まで"],
    "indicators": [
        {"label": "日経平均", "value": "60,196.63", "delta": "-1.34%", "sub": "12/23大引け"},
        {"label": "TOPIX", "value": "3,899.59", "delta": "-0.56%", "sub": "12/23大引け"},
        {"label": "ドル円", "value": "161.72", "delta": "+0.20円", "sub": "12/23 17時"},
        {"label": "日本10年債", "value": "2.725%", "delta": "+0.015%", "sub": "12/23 17:45"},
        {"label": "WTI", "value": "81.29", "delta": "-3.62%", "sub": "2月物 12/23"},
    ],
    "stripNote": [
        "12月24日07:21（韓国時間）時点 — 韓国・中国・日本は寄り付き前、米国は12月23日（水）の取引を韓国時間12月24日06:00に終了。水準は12月23日の終値・清算値、騰落率は23日単日",
        "ドル円は東京17時161円72〜73銭（24日7:12 161円71〜77銭）。24日はクリスマスイブで東京は通常取引、米国は短縮取引、25日は米韓が休場（東証は25日も売買あり）",
    ],
    "flowLabel": "今日の流れ",
    "flow": "12月24日（木）07:21、ソウル・上海・東京は寄り付き前、ニューヨークは23日の取引を終えた。米11月コアPCEは前年比**3.4%**と3年ぶり高水準、1月利上げ確率は85%に上昇したが、エヌビディアとアンソロピックの反発、原油安を背景に**S&P500は7,378.44（+0.82%）**、**ナスダックは25,028.96（+1.14%）**、**ダウは50,106.46（+0.65%）**と反発した。23日夜には米中が貿易休戦を**2027年7月10日**まで6カ月延長すると発表。東京は23日**日経平均60,196.63（-1.34%）**、TOPIX3,899.59（-0.56%）と続落したが、大証夜間先物は61,050円（+820円）で引けた。上海総合は3,578.63（-0.68%）。今日の東京は通常取引、米国は短縮取引だ。",
    "side": [
        "データ：2026年12月23日の終値・清算値 — 東京証券取引所、韓国取引所、上海・深圳証券取引所、ニューヨーク市場、米財務省、ICE/NYMEX",
        "12月24日07:21（韓国時間）作成。韓国・中国・日本は寄り付き前、米国は12月23日の取引を韓国時間24日06:00に終了",
        "出典：日本銀行、総務省、財務省、内閣府、日本経済新聞、NHK、朝日新聞、時事通信、ロイター、ブルームバーグ、AP、CNBC、新華社、中国商務省、韓国銀行・韓国取引所",
        "今日：東京 通常取引（大納会は12月30日、31日〜1月3日休場） · 12:45 植田日銀総裁の経団連講演 · 米国 短縮取引（株式13時、債券14時、日本時間25日3時〜） · 25日 東京都区部CPI（コア予想+3.2%）・米韓休場",
    ],
}

ko["items"] = ko_items
en["items"] = en_items
zh["items"] = zh_items
ja["items"] = ja_items

cardnews = {
    "date": DATE,
    "updatedAt": "2026-12-24T07:21:00+09:00",
    "note": "4개 언어 카드는 국가별로 다른 기사를 씁니다(단순 번역 금지). 지표는 2026-12-23(수) 종가·정산가이며 12월 24일(목) 07:21 기준 한국·중국·일본은 개장 전, 미국은 12월 23일 장을 한국시간 12월 24일 06:00에 마감했습니다. 24일은 크리스마스 이브로 한국·일본은 정상 거래, 미국은 조기 폐장, 25일 한국·미국 휴장입니다.",
    "langs": {"ko": ko, "en": en, "zh": zh, "ja": ja},
}

for L in ("ko", "en", "zh", "ja"):
    assert len(cardnews["langs"][L]["items"]) == 12, L
    assert len(cardnews["langs"][L]["indicators"]) == 5, L
    for it in cardnews["langs"][L]["items"]:
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", it["title"] + it["body"] + it["take"]), (L, it["n"])
        assert len(it["title"]) <= 120
    for fld in ("title", "subtitle", "flow"):
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", cardnews["langs"][L][fld]), (L, fld)

out = os.path.join(ROOT, "_cardnews_1224.json")
json.dump(cardnews, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
