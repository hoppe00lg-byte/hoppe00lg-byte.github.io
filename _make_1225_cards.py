#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-25 산업 데일리 12선 — 카드뉴스 데이터(4개 언어) 생성."""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-25"


def item(n, cat, kind, title, body, take):
    return {"n": n, "cat": cat, "kind": kind, "title": title, "body": body, "take": take}


# ───────────────────────────── 한국어 ─────────────────────────────
ko_items = [
    item(1, "증시", "bar",
         "코스피 5,246.43(+0.44%)·코스닥 737.23(-0.45%)…5,297까지 올랐다가 5,230에서 지켜낸 5,200",
         "12월 24일 코스피는 22.99포인트(0.44%) 오른 **5,246.43**으로 마감했다. 69.88포인트(1.34%) 오른 5,293.32에 출발해 장 초반 **5,297.60**까지 올랐으나, 오후 들어 개인과 외국인의 매도로 **5,230.48**까지 밀린 뒤 강보합권에서 끝났다. 코스닥은 3.30포인트(0.45%) 내린 **737.23**으로 하락 전환했고, 원/달러 환율은 3.5원 내린 **1,335.4원**에 주간 거래를 마쳤다. 유가증권시장 거래대금은 **10조3,734억 원**으로 전날(12조8,235억 원)보다 19.1% 줄며 연중 최저를 기록했다. 상승 종목 368개, 하락 490개였다.",
         "지수는 이틀 연속 올랐지만 거래대금이 연중 최저로 줄어, 상승의 질보다 성탄절 연휴 뒤 외국인 수급이 방향을 가른다."),
    item(2, "수급", "finance",
         "기관 1조5,442억 이틀째 '사자'…외국인 3,930억·개인 1조1,824억은 팔았다",
         "12월 24일 유가증권시장에서 기관은 **1조5,442억 원**을 순매수해 전날(9,596억 원)에 이어 이틀 연속 1조 원을 넘겼다. 금융투자 6,004억 원, 사모펀드 5,568억 원, 투신 2,717억 원이 주체였다. 반면 외국인은 **3,930억 원**, 개인은 **1조1,824억 원**을 순매도했고, 외국인은 하루 만에 매도로 돌아섰다. 외국인은 SK하이닉스 1,552억 원, 삼성전자 909억 원, 삼성전자우 516억 원 등 반도체 투톱과 우선주를 집중적으로 팔았고, 기관은 삼성전자 5,540억 원, SK하이닉스 4,577억 원을 순매수했다. 코스피200 선물도 외국인이 2,470억 원 순매도했다.",
         "외국인이 하루 만에 돌아섰지만 매도 규모는 작았고, 기관이 받아낸 물량이 반도체 두 종목에 집중됐다."),
    item(3, "반도체", "chip",
         "삼성전자 183,700원(+1.60%)·SK하이닉스 1,178,000원(+0.08%)…코스닥 새내기 제논은 185.6%",
         "트럼프 대통령이 대중 반도체 수출통제법 서명에 거부권을 시사한 가운데, 12월 24일 삼성전자는 1.60% 오른 **183,700원**, SK하이닉스는 0.08% 오른 **117만8,000원**에 마감했다. 삼성전자는 184,100원(+1.83%)에 출발했고, SK하이닉스는 장 초반 120만1,000원(+2.04%)에서 2.63%까지 올랐다가 상승분을 반납했다. 코스닥에서는 기업용 생성형 AI 솔루션 기업 **제논이 상장 첫날 공모가(8,000원) 대비 185.63% 오른 2만2,850원**에 마감했다. 시초가는 25,300원(+216%), 장중 고가 28,800원(+260%)이었고 시가총액은 3,175억 원이 됐다. 올해 공모주 시장은 제논으로 마감됐다.",
         "수출통제 법안을 두고 트럼프 대통령의 말이 바뀔 때마다 반도체 주가가 출렁이고, 연말엔 신규 상장주로 수급이 옮겨 붙었다."),
    item(4, "통상", "trade",
         "트럼프 \"거부권 쓰지 않고 서명하겠다\"…중국 \"단호히 반제하겠다\"",
         "도널드 트럼프 미국 대통령은 12월 24일(현지시간) NBC뉴스 전화 인터뷰에서 의회가 만장일치로 통과시킨 수출통제 현대화법에 대해 \"문제를 일으킬 수 있는 법이지만 서명하겠다. 거부권은 쓰지 않겠다\"고 말했다. \"보내주는 대로 곧\" 서명하겠다고도 했다. 같은 날 중국 외교부 대변인은 \"미국이 경제·무역·기술 문제를 정치화·무기화하는 것을 멈추지 않으면 중국은 단호히 반제할 것\"이라고 경고했고, 주미 중국대사관도 성명을 냈다. 중국 상무부는 이날 미중 무역휴전 6개월 연장(2027년 7월 10일까지)을 확인했다. 법안은 대중 AI 칩 수출 규제를 강화하고 의회의 감독 권한을 넓히는 내용을 담고 있다.",
         "휴전 연장과 수출통제 입법이 동시에 진행되면서, 반도체·희토류·관세 세 축이 내년 7월 전까지 다시 협상 테이블에 오른다."),
    item(5, "미국 증시", "ai",
         "S&P 500 7,430.93(+0.71%)·나스닥 25,187.15(+0.63%)·다우 50,539.15(+0.86%)…11개 업종 전부 올랐다",
         "12월 24일 뉴욕의 조기 폐장(현지시간 오후 1시)에서 S&P 500은 52.49포인트(0.71%) 오른 **7,430.93**, 나스닥종합은 158.19포인트(0.63%) 오른 **25,187.15**, 다우는 432.69포인트(0.86%) 오른 **50,539.15**로 마감했다. 러셀2000은 0.47% 오른 2,701.40, 나스닥100은 0.50% 오른 28,003.51이었다. S&P 500의 11개 업종이 모두 올랐고 상승 종목이 하락 종목의 4배(약 400 대 100)였다. VIX는 5.48% 내린 **14.82**, 10년물은 5.03%로 보합, 달러지수는 0.29% 내린 **106.06**이었다. 금은 0.78% 오른 **3,646.70달러**, 비트코인은 3.66% 오른 **4만8,726달러**였다.",
         "AI 종목만이 아니라 11개 업종이 고르게 올랐지만, 거래가 적은 날이라 상승 폭은 실제보다 크게 보일 수 있다."),
    item(6, "산타 랠리", "percent",
         "산타 랠리 첫날, 사상 최고 7,818.93까지 5.0%…연초 대비 +8.55%",
         "12월 24일부터 뉴욕의 '산타 랠리' 기간(연말 마지막 5거래일과 1월 첫 2거래일)이 시작됐다. 주식투자자 연감(Stock Trader's Almanac)에 따르면 이 7거래일 동안 S&P 500은 1969년 이후 평균 1.2% 올랐지만, 2023년(-0.9%)·2024년(-0.5%)·2025년(-0.1%) 3년 연속 실패했다. 24일 종가 7,430.93은 사상 최고 종가(10월 6일 **7,818.93**)보다 **4.96% 낮고**, 2025년 말(6,845.50)보다는 8.55% 높다. 지수는 이날 40주 이동평균선 위에서 마감했다. 이번 주 다우와 S&P 500은 나란히 2% 가까이 올라 2주 연속 주간 상승을 향하고 있다.",
         "사상 최고까지 388포인트가 남았고, 2026년 남은 거래일은 12월 28~31일 네 번뿐이다."),
    item(7, "유가", "oil",
         "WTI 80.93달러(-0.44%)·브렌트 90.80달러(+0.17%)…주간은 WTI -0.4%·브렌트 +0.9%",
         "뉴욕상업거래소에서 2월물 WTI는 0.36달러(0.44%) 내린 **80.93달러**, 런던 ICE 2월물 브렌트는 0.15달러(0.17%) 오른 **90.80달러**로 마감했다. 전주 종가와 견주면 WTI는 0.32달러(0.4%) 하락, 브렌트는 0.20달러(0.22%) 상승이었다. 로이터는 이란에 대한 즉각적인 군사행동 가능성이 낮아지며 중동 공급 우려가 줄었지만, 올해 연간으로는 두 유종 모두 40% 이상 상승했다고 전했다. 한국석유공사 오피넷의 두바이유는 12월 23일 현물 **84.51달러**(+0.30달러)로 공시됐다. 이란 해군은 호르무즈 해협 동쪽에서 이틀간 12척의 배가 기뢰에 닿아 불이 났다고 밝혔다.",
         "호르무즈 긴장은 남아 있지만 시장은 공급 차질보다 연말 수요 둔화와 40%대 연간 상승의 부담을 먼저 보고 있다."),
    item(8, "국내 유가", "oil",
         "석유 최고가격 14차는 휘발유 1,724원·경유 1,713원 동결…3분기 손실보전 1조 78억 원",
         "산업통상부는 12월 24일 25일 0시부터 2주간 적용될 14차 석유 최고가격을 13차와 같은 리터당 **휘발유 1,724원, 경유 1,713원, 등유 1,320원**으로 동결한다고 발표했다. 국제 제품가격은 휘발유 배럴당 97달러, 경유 123달러, 등유 121달러 수준이다. 정부는 2026년 3분기(7~9월) 석유 최고가격제 대상 제품에 대한 5개 정유사(SK에너지·GS칼텍스·S-OIL·HD현대오일뱅크·한화토탈에너지스)의 손실보전금액을 **1조 78억 원**으로 확정해 통지했고, 최고가격제의 단계적 정상화를 검토하겠다고 했다. 기획예산처는 같은 날 부탄 판매부과금 면제를 내년 2월까지 연장한다고 밝혔다.",
         "국제유가가 90달러 안팎에서 멈추면서 최고가격제를 걷어내는 속도 조절이 초읽기에 들어갔다."),
    item(9, "신용등급", "finance",
         "피치, 한국 신용등급 'AA-·안정적' 유지…내년 성장률 3.7%, 국가채무비율 42.4%",
         "국제 신용평가사 피치(Fitch)는 12월 23일 한국의 국가신용등급을 **AA-, 전망은 '안정적'**으로 유지했다. 재정경제부가 24일 전한 내용에 따르면 피치는 한국이 AI 수출 호황에 힘입어 2026년 3.8%, 2027년 **3.7%** 성장할 것으로 봤다. 잠재성장률은 1.9%, 2028년 성장률은 반도체 수요 정상화로 2.5%로 낮아진다고 전망했다. 올해 국가채무비율은 전년보다 6.3%포인트 내린 **42.4%**로, 한 단계 위인 AA 국가 중위값(44.1%)을 밑돌 것으로 봤다. 통합재정수지는 올해 GDP 대비 1.6% 적자에서 2027~2028년 연평균 1.5% 흑자로 전환하지만, 2029년 다시 적자로 돌아서고 2030년 국가채무비율은 51%에 오른다고 추정했다. 피치는 한국은행이 내년 상반기 두 차례 기준금리를 올려 3.75%에 도달한 뒤 2028년까지 동결할 것으로 봤다.",
         "AI 반도체가 세수와 경상수지(올해 GDP 대비 20.2%)를 받치면서 등급을 지켰지만, 2029년 이후가 지표의 시험대다."),
    item(10, "국민연금", "finance",
         "국민연금, 국내주식 SAA 한시 확대 종료…±4.0%p 적용, 비중 상한 24.8%·환헤지 연장",
         "보건복지부는 12월 24일 오후 4시 제9차 국민연금기금운용위원회를 열어 자산배분 관련 안건을 의결했다. 위원회는 변동성에 대응해 한시적으로 넓혔던 국내주식 전략적자산배분(SAA) 허용범위를 **종료**하고, 2027년 1월부터 국내주식은 ±3%포인트에서 **±4.0%포인트**로, 국내채권은 ±7%포인트에서 ±8.9%포인트로 조정하기로 했다. 내년 국내주식 목표 비중은 20.8%로 같아 상한은 **24.8%**가 된다. 한시적 전략적 환헤지 비율 조정기간은 **2027년까지 연장**해 한국은행과의 외환스왑을 2027년 12월 31일까지 이어간다. 2023~2027년 5년 누적 목표 초과수익률은 **0.248%p**로 의결했고, 성과평가에서는 절대성과 비중을 30%에서 20%로 줄이고 상대성과 비중을 40%에서 50%로 늘렸다.",
         "국내주식 비중이 6월 말 29.1%에서 9월 말 26.2%로 내려온 상태라, 한시 확대를 접어도 당장 대규모 리밸런싱 매도는 없다."),
    item(11, "특허", "policy",
         "특허등록 300만 호, 78년 만·세계 4번째…300만호는 리벨리온 AI 반도체 설계",
         "한성숙 국무총리는 12월 24일 정부세종청사에서 특허등록 300만 호 달성 기념 특별등록증에 서명하고 제43차 국가지식재산위원회를 주재했다. 1948년 제1호 특허 이후 78년 만으로, 미국·일본·중국에 이어 세계 네 번째다. 300만 호 특허는 AI 반도체 팹리스 기업 리벨리온의 AI 반도체 설계 기술이다. 위원회는 **제4차 국가지식재산 기본계획('27~'31)**을 확정하고 AI를 활용한 발명·창작의 권리귀속 기준을 마련하겠다고 밝혔다. 특허법조약(PLT) 가입 추진과 지식재산 집약산업 통계를 2028년부터 매년 공표하는 방안도 의결했다.",
         "AI 반도체 설계가 300만 호 특허가 된 것은 한국 특허의 중심이 메모리에서 AI로 옮겨왔다는 뜻이다."),
    item(12, "일정", "percent",
         "오늘 성탄절 한국·미국 휴장…28일 재개, 29일 배당락, 도쿄는 08:30 CPI",
         "12월 25일은 성탄절로 한국과 미국, 홍콩 증시가 휴장한다. 국내 증시는 28~30일 사흘만 더 거래하고 31일 휴장, 내년 1월 4일 개장한다. 결산배당 **배당락일은 29일**이어서 배당을 받으려면 28일까지 매수해야 한다. 도쿄는 25일 정상 거래하며 **오전 8시 30분 12월 도쿄도구부 소비자물가**(코어 예상 3.2%)와 11월 실업률(예상 2.4%)을 발표한다. 일본 정부는 이날 2027년도 예산안(일반회계 151조6,600억 엔)을 각의 결정한다. 중국도 정상 거래하며, 27일 1~11월 공업기업 이익을 발표한다.",
         "한국·미국은 쉬지만 도쿄 CPI와 일본 예산안, 중국 개장이 아시아 수급의 다음 재료다."),
]

ko = {
    "aria": "2026년 12월 25일 전체 산업 데일리 12선",
    "title": "산타 랠리가 문을 열었다, 7,430.93의 뉴욕과 5,246의 코스피 — 12월 25일 산업 12선",
    "subtitle": "뉴욕의 산타 랠리 기간이 시작된 12월 24일 S&P 500은 0.71% 오른 7,430.93, 나스닥은 0.63% 오른 25,187.15, 다우는 0.86% 오른 50,539.15로 마감했다. 트럼프 대통령은 수출통제법에 거부권을 쓰지 않고 서명하겠다고 밝혔고 중국은 반제를 경고했다. WTI는 80.93달러(-0.44%), 금은 3,646.70달러(+0.78%)였다. 한국은 기관 1조5,442억 원 순매수에 코스피가 5,246.43(+0.44%)에 올랐고, 피치는 한국 신용등급 AA-를 유지했다.",
    "dateLabel": "26/12/25 (금)",
    "badges": ["전체산업", "성탄절 휴장", "12/24 종가 · S&P 7,430.93 · 트럼프 서명 시사"],
    "indicators": [
        {"label": "코스피", "value": "5,246.43", "delta": "+0.44%", "sub": "12/24 종가"},
        {"label": "코스닥", "value": "737.23", "delta": "-0.45%", "sub": "12/24 종가"},
        {"label": "원/달러", "value": "1,335.40", "delta": "-3.50원", "sub": "12/24 주간 종가"},
        {"label": "WTI", "value": "80.93", "delta": "-0.44%", "sub": "2월물 12/24"},
        {"label": "브렌트", "value": "90.80", "delta": "+0.17%", "sub": "2월물 12/24"},
    ],
    "stripNote": [
        "12/25(금) 07:21 기준 — 오늘은 성탄절로 한국·미국·홍콩 증시가 휴장합니다. 지표는 직전 거래일인 12/24(목) 종가·정산가이고, 미국은 12/24 조기 폐장(한국시간 12/25 03:00)을 반영했습니다. 등락률은 12/24 하루 기준입니다",
        "원/달러는 12/24 서울 외환시장 주간 거래(15:30) 종가 1,335.4원, 두바이유는 오피넷 12/23 공시(84.51달러)입니다. 일본·중국은 25일 정상 거래이며, 국내 증시는 28~30일 사흘만 더 거래하고 31일 휴장·1월 4일 개장합니다(배당락 29일)",
    ],
    "flowLabel": "오늘의 흐름",
    "flow": "12월 25일 금요일 07:21, 성탄절인 오늘 한국과 미국 증시는 휴장한다. 지표는 모두 12월 24일 종가다. 뉴욕은 조기 폐장에서 **S&P 500 7,430.93(+0.71%)**·**나스닥 25,187.15(+0.63%)**·**다우 50,539.15(+0.86%)**로 올랐고, 11개 업종이 모두 상승했다. 같은 날 트럼프 대통령은 의회가 보낸 수출통제법에 \"거부권을 쓰지 않고 서명하겠다\"고 말했고 중국은 \"단호히 반제\"로 맞섰다. 한국은 **코스피 5,246.43(+0.44%)**·**코스닥 737.23(-0.45%)**로 엇갈렸고 원/달러는 1,335.4원, 일본은 **닛케이 60,615.39(+0.70%)**, 중국은 **상하이 3,583.72(+0.14%)**였다. **WTI는 80.93달러(-0.44%)**, 금은 3,646.70달러(+0.78%), 비트코인은 4만8,726달러(+3.66%)다. 오늘 도쿄는 정상 거래하며 08:30(한국시간)에 12월 도쿄 CPI를 발표하고, 2027년도 예산안을 각의 결정한다.",
    "side": [
        "지표: 2026-12-24 종가·정산가 — 한국거래소, 서울 외환시장, 뉴욕 증시(미국 10년물·달러지수 포함), 도쿄·상하이 증시, ICE/NYMEX, 한국석유공사 오피넷(두바이유 12/23)",
        "12월 25일(금) 07:21 기준. 25일 성탄절로 한국·미국·홍콩 증시는 휴장하고, 미국은 전일 조기 폐장(한국시간 25일 03:00)했습니다",
        "출처: 한국거래소·산업통상부·기획재정부·보건복지부·국무조정실, 연합뉴스·한국경제·매일경제·파이낸셜뉴스·머니투데이, Reuters·CNBC·AP·NBC·MarketWatch·CBS, 니혼게이자이·NHK·아사히, 신화사·중국인민은행·상무부·발개위",
        "오늘: 한국·미국·홍콩 휴장 · 도쿄 정상 거래 및 08:30 도쿄 CPI(코어 예상 3.2%)·11월 실업률 · 일본 2027년도 예산안 각의 결정 · 중국 정상 거래 / 국내 28~30일 거래·29일 배당락·31일 휴장·1월 4일 개장",
    ],
}

# ───────────────────────────── English ─────────────────────────────
en_items = [
    item(1, "Equities", "bar",
         "S&P 500 rises 0.71% to 7,430.93 as the Santa Claus rally opens; Dow gains 0.86% to 50,539.15",
         "In the shortened Christmas Eve session on Dec 24, the S&P 500 added **52.49 points, or 0.71%, to 7,430.93**, the Nasdaq Composite rose **0.63% to 25,187.15** and the Dow Jones Industrial Average climbed **432.69 points, or 0.86%, to 50,539.15**. The Russell 2000 gained 0.47% to 2,701.40 and the Nasdaq-100 added 0.50% to 28,003.51. All 11 S&P 500 sectors closed higher, led by communication services and real estate, and advancers outnumbered decliners about four to one. The market closed at 1 p.m. ET and reopens on Dec 28.",
         "Broad breadth, not just AI, carried the tape — but volume was thin, which can exaggerate moves."),
    item(2, "Seasonality", "percent",
         "The seven-session Santa Claus rally begins: S&P 500 is 5.0% from its record and up 8.55% this year",
         "Dec 24 was the first day of the Santa Claus rally window — the last five trading sessions of the year plus the first two of January. The Stock Trader's Almanac says the S&P 500 has averaged a gain of **1.2%** over those seven sessions since 1969, but the pattern failed three years in a row: -0.9% in 2023, -0.5% in 2024 and -0.1% in 2025. At **7,430.93** the index is **4.96% below** its record close of **7,818.93** (Oct 6) and up **8.55%** from the 6,845.50 close of 2025. It closed above its 40-week moving average. The Dow and S&P 500 are up almost 2% this week, their second straight weekly gain.",
         "With four sessions left in 2026, the gap to the record is 388 points — reachable only if the holiday rally lasts."),
    item(3, "Megacaps", "ai",
         "Microsoft +1.40% leads the Magnificent Seven; Nvidia closes at $141.83 and Anthropic at a record",
         "Six of the Magnificent Seven rose on Dec 24: Microsoft **+1.40%**, Alphabet **+1.21%**, Apple **+0.95%**, Meta **+0.91%**, Nvidia **+0.72% to $141.83** and Amazon **+0.35%**; Tesla slipped 0.13%. Anthropic gained more than 2% and closed at a record high, according to Cailian Press. The New York Times reported that SpaceX could buy about **$250 billion** of Nvidia AI chips in 2027, a figure neither company has confirmed. Nvidia traded 116.5 million shares, about 48% below its three-month average. Broadcom fell 0.32% to $398.38 and Micron 1.41%, while ASML, AMD, Arm and Intel each lost more than 1%.",
         "The AI trade is splitting: platform and model names rose while chip equipment and memory names lagged."),
    item(4, "Chip bill", "trade",
         "Trump says he will sign the chip export bill — 'I'm not going to do a veto' — and Beijing vows countermeasures",
         "President Trump told NBC News by phone on Dec 24 that he will sign the Export Controls Modernization Act, which passed both chambers unanimously. \"I think it's a bill that can cause lots of problems but I'm going to sign it,\" he said. \"I'm not going to do a veto.\" He added that he would act \"soon, as it gets sent to me.\" Beijing warned it would \"respond with resolute countermeasures\"; the Chinese embassy said Washington should stop \"politicizing and weaponizing trade and tech issues.\" The same day China's Commerce Ministry confirmed a six-month extension of the US-China trade truce, to **July 10, 2027**, and said both sides would announce implementation in due course.",
         "A truce extension and a chip crackdown in the same week: both are now live as separate clocks into 2027."),
    item(5, "Rates", "finance",
         "10-year Treasury holds 5.03%, 2-year 4.85% and 30-year 5.43%; VIX falls 5.5% to 14.82",
         "The bond market closed at 2 p.m. ET with the **10-year Treasury yield at 5.03%**, little changed after Wednesday's PCE report; the 2-year was 4.85% and the 30-year **5.43%**. The dollar index fell **0.29% to 106.06**, with EUR/USD at 1.0708 and USD/JPY near **161.95**. The VIX dropped **5.48% to 14.82** as demand for protection faded into the holiday. The Federal Reserve's overnight reverse repo facility took in $850 million. Yields above 5% on the 10-year and a softer dollar were the dominant macro signals for Asian markets heading into Dec 28.",
         "Yields stayed put near 5% while the dollar slipped — that mix sets the tone for Asian FX when Seoul and Tokyo trade again."),
    item(6, "Oil", "oil",
         "WTI settles at $80.93 (-0.44%) and Brent at $90.80 (+0.17%), with 2026 gains above 40%",
         "February WTI fell **36 cents, or 0.44%, to $80.93** a barrel and February Brent rose **15 cents, or 0.17%, to $90.80** in a holiday-shortened session. For the week WTI lost 0.4% and Brent gained 0.9%, Reuters and DTN reported. Both benchmarks remain on track for annual gains of at least **40%** after Trump ruled out immediate military action against Iran, which unwound some geopolitical premium. Iran's navy said 12 ships have struck mines and caught fire east of the Strait of Hormuz in two days. Israeli media said the security cabinet was told Israel is planning a military operation to coordinate with a US blockade of Iran.",
         "Neither a truce nor a mine strike moved crude much: the market is pricing a Hormuz that stays open but never fully calms."),
    item(7, "Gold & crypto", "crypto",
         "Gold rises 0.78% to $3,646.70 and bitcoin jumps 3.66% to $48,726",
         "Gold settled at **$3,646.70 an ounce, up 0.78%**, with spot gold at $3,641.58 (+0.44%) and COMEX silver up 2.40% to $42.81. Bitcoin climbed **3.66% to $48,726**, lifting crypto-linked equities: Strategy rose more than 7% and Coinbase more than 3%, while Circle gained over 2%. Money-market fund assets rose to **$8.08 trillion**, according to the Investment Company Institute. NYSE short interest rose 2.2% in mid-December to **23.79 billion shares**. The dollar's 0.29% slide and steady rate expectations left metals and digital assets as the day's clearest winners.",
         "With the dollar softer and rate expectations steady, gold and bitcoin caught the same late-year bid."),
    item(8, "Rare earths", "trade",
         "Rare earth stocks swing as the truce eases supply fears; Beijing still weighs curbs",
         "Rare-earth shares gave back part of Wednesday's rally after the US and China extended their trade truce, which eases fears of a disruption to critical-mineral supply. Reuters reported on Dec 23 that Beijing was considering broad new restrictions on rare-earth exports — including a possible outright ban — if the chip bill became law. Under the Busan agreement extended on Dec 23, China pledged not to impose restrictions on rare-earth exports while the truce runs to **July 10, 2027**. Analysts note the bill's MATCH provision would push US allies to mirror export controls within 150 days, with a 90-day waiver.",
         "Rare earths are now a two-way trade: every headline on the chip bill moves the miners in both directions."),
    item(9, "Labor", "percent",
         "Jobless claims hold at 181,000; the four-week average of 184,500 is the lowest since June 1969",
         "Initial jobless claims were unchanged at **181,000** for the week ended Dec 19, the Labor Department reported, below the 190,000 forecast; the four-week average fell 2,500 to **184,500**, its lowest since June 1969. Continuing claims declined 19,000 to **1.652 million** for the week ended Dec 12, the lowest since February 2023, and the insured unemployment rate held at 1.1%. Economists cautioned that cyberattacks on unemployment systems in at least 17 states, including Texas and Pennsylvania, had muddied the data and could push claims higher once resolved.",
         "A 1969-low layoff pace is why the Fed can keep tightening even with the 10-year at 5%."),
    item(10, "Housing & cash", "percent",
         "30-year mortgage rate climbs to 7.21% from 7.15% as money-market funds swell to $8.08 trillion",
         "Freddie Mac said the average 30-year fixed mortgage rate rose to **7.21%** for the week ended Dec 24, from 7.15% a week earlier, as the 10-year Treasury held 5.03% and the 30-year 5.43%. In the same week, assets in US money-market funds rose to **$8.08 trillion**, according to the Investment Company Institute, as investors parked cash at yields above 4%. The Fed's overnight reverse repo facility took in $850 million on Dec 24. NYSE data showed short interest rose 2.2% in mid-December to 23.79 billion shares.",
         "High cash yields and 7%-plus mortgages are the same coin: both pull money away from riskier assets."),
    item(11, "China ADRs", "trade",
         "Nasdaq Golden Dragon China index jumps 2.03% as the trade-truce extension lifts China-linked shares",
         "The Nasdaq Golden Dragon China Index rose **2.03%** on Dec 24, with Chinese ADRs broadly higher: Bilibili and Li Auto gained more than 2%, while XPeng, JD.com and NIO each added more than 1%. The gains came after Washington and Beijing extended their trade truce six months to **July 10, 2027**, easing fears of renewed tariff escalation. The rally was tempered by Trump's plan to sign the chip export bill, which China's Foreign Ministry said it would \"resolutely\" counter. The move came in a thin holiday session in which volume ran well below average.",
         "The same truce that lifted Chinese ADRs took wind out of rare-earth names — a rotation, not a re-rating."),
    item(12, "Holiday", "percent",
         "Markets closed on Christmas Day; next session Dec 28 — what is left in 2026",
         "US stock and bond markets are closed on Dec 25 for Christmas and reopen on **Dec 28**. Only four sessions remain in 2026: Dec 28, 29, 30 and 31. The Santa Claus rally window runs through the first two sessions of January. Economic data return after the holiday. Week to date, the Dow and S&P 500 are each up nearly 2% and the Nasdaq more than 1%, with the S&P 500 **4.96% below** its Oct 6 record of 7,818.93. The S&P 500 is up 8.55% in 2026.",
         "With volume thin and just four sessions left, the year's final prints will be set by positioning, not fundamentals."),
]

en = {
    "aria": "Industry Daily 12 for December 25, 2026",
    "title": "The Santa rally opens: S&P 500 at 7,430.93 and Kospi at 5,246 — Industry Daily 12 for Dec 25",
    "subtitle": "On Dec 24, the first day of the Santa Claus rally window, the S&P 500 rose 0.71% to 7,430.93, the Nasdaq 0.63% to 25,187.15 and the Dow 0.86% to 50,539.15. Trump said he will sign the chip export bill without a veto, and Beijing warned of countermeasures. WTI settled at $80.93 (-0.44%) and gold at $3,646.70 (+0.78%). In Seoul, 1.54 trillion won of institutional buying lifted the Kospi 0.44% to 5,246.43, and Fitch kept Korea at AA-.",
    "dateLabel": "Fri, Dec 25, 2026",
    "badges": ["All industries", "Christmas — markets closed", "Dec 24 closes · S&P 7,430.93 · Trump to sign"],
    "indicators": [
        {"label": "S&P 500", "value": "7,430.93", "delta": "+0.71%", "sub": "Dec 24 close"},
        {"label": "Nasdaq", "value": "25,187.15", "delta": "+0.63%", "sub": "Dec 24 close"},
        {"label": "10Y Treasury", "value": "5.03%", "delta": "0bp", "sub": "Dec 24 close"},
        {"label": "Dollar index", "value": "106.06", "delta": "-0.29%", "sub": "Dec 24 close"},
        {"label": "WTI", "value": "80.93", "delta": "-0.44%", "sub": "Feb contract, Dec 24"},
    ],
    "stripNote": [
        "Compiled at 07:21 KST on Dec 25 — US and Korean markets are closed today for Christmas. Levels are the last closes and settlements of Dec 24 (Thursday); New York traded a shortened session that ended at 03:00 KST on Dec 25. Changes are for Dec 24",
        "US figures are the Dec 24 early close; the dollar index, 10-year yield, gold and bitcoin are Dec 24 New York marks. Tokyo and Shanghai trade normally on Dec 25. Next US session is Dec 28; Korea trades Dec 28-30 and reopens Jan 4",
    ],
    "flowLabel": "Today's flow",
    "flow": "Friday, Dec 25, 07:21 KST: US and Korean markets are closed for Christmas, so every figure is a Dec 24 close. New York's shortened session ended with the **S&P 500 at 7,430.93 (+0.71%)**, the **Nasdaq at 25,187.15 (+0.63%)** and the **Dow at 50,539.15 (+0.86%)**, with all 11 S&P sectors higher. Trump said he will sign the Export Controls Modernization Act without a veto; Beijing promised \"resolute countermeasures\". The **Kospi finished at 5,246.43 (+0.44%)** and the Kosdaq at 737.23 (-0.45%), the won at 1,335.4; Tokyo closed at **60,615.39 (+0.70%)** and Shanghai at **3,583.72 (+0.14%)**. **WTI settled at $80.93 (-0.44%)**, gold at $3,646.70 (+0.78%) and bitcoin at $48,726 (+3.66%). Tokyo trades normally today, releases December Tokyo CPI at 08:30 KST and finalizes its 151.66 trillion-yen budget for FY2027.",
    "side": [
        "Data: Dec 24, 2026 closes and settlements — KRX, Seoul FX market, New York (incl. 10-year Treasury, dollar index), Tokyo and Shanghai bourses, ICE/NYMEX, Korea Petroleum Association Opinet (Dubai, Dec 23)",
        "Compiled at 07:21 KST on Dec 25. US and Korean markets are closed for Christmas; New York's shortened Dec 24 session ended at 03:00 KST on Dec 25",
        "Sources: KRX, MOTIE, MOEF, MOHW, Office for Government Policy Coordination, Yonhap, Hankyung, MK, FN News, Money Today, Reuters, CNBC, AP, NBC, MarketWatch, CBS, Nikkei, NHK, Asahi, Xinhua, PBOC, MOFCOM, NDRC",
        "Today: US and Korea closed; Tokyo normal with Dec Tokyo CPI at 08:30 KST (core forecast 3.2%) and FY2027 budget cabinet decision; Shanghai normal / Korea trades Dec 28-30, ex-dividend Dec 29, closed Dec 31, opens Jan 4",
    ],
}

# ───────────────────────────── 中文 ─────────────────────────────
zh_items = [
    item(1, "股市", "bar",
         "沪指涨0.14%报3,583.72点，深成指涨0.39%，创业板指涨0.48%——三日来首次反弹",
         "12月24日沪指涨**5.10点（0.14%）**收报**3,583.72点**，深证成指涨**40.77点（0.39%）**报10,478.06点，创业板指涨**10.72点（0.48%）**报2,238.04点，科创50涨1.35%报1,263.06点，北证50涨1.83%报796.15点。沪指低开0.01%后震荡，盘中最高3,586.27点、最低3,568.09点。沪深两市成交额**1.20万亿元**，较前一交易日缩量1,127亿元（-8.6%），全市场2,943只个股上涨、2,383只下跌，涨停63家、跌停31家。",
         "成交缩至年内低位，指数只在窄幅内修复，年底资金更愿意等明年再定方向。"),
    item(2, "板块", "auto",
         "自动化设备涨4.04%、汽车零部件涨3.39%——11只汽车零部件股涨停，人形机器人与汽车领涨",
         "12月24日板块分化明显：自动化设备涨**4.04%**，家电零部件涨3.42%，汽车零部件涨**3.39%**（244只成分股中205只上涨、11只涨停，成交624.36亿元），电机涨2.97%。个股方面，广东鸿图三连板，浙江黎明、正强股份20%涨停，文灿股份、铁流股份等多只汽车零部件股涨停。上涨题材还有人形机器人、网络安全和数据安全、贵金属；科创50涨1.35%跑赢其他指数，芯原股份涨5.4%、广东西运电路涨6.3%、三六零涨5.7%、用友网络涨3.8%。下跌方面，渔业跌3.11%，酒店餐饮跌2.26%，海南自贸区、乳业、旅游酒店和白酒走弱；石油石化股下跌，中国石化跌2.2%，中国石油跌2.1%。",
         "汽车零部件和机器人是今日最强主线，消费与石油则被年末资金卖出。"),
    item(3, "人民币", "percent",
         "人民币中间价上调41个基点至6.7040，为2022年7月11日以来最高",
         "中国外汇交易中心公告，12月24日人民币对美元中间价报**6.7040**，较上一交易日上调**41个基点**，创2022年7月11日以来新高，也是10月14日以来最大升幅。在岸人民币16:30收报**6.6814**，较上一交易日上涨238点；离岸人民币18:00报**6.6834**，上涨232点。美元指数同日下跌0.29%至106.06，人民币与主要非美货币一道走强。人民币1元对199.34韩元。",
         "美元回落加上贸易休战延长，让人民币在年末走出一波被动升值。"),
    item(4, "央行", "finance",
         "央行开展585亿元隔夜逆回购，净回笼585亿元；7天期Shibor报1.260%",
         "12月24日中国人民银行开展**585亿元**隔夜逆回购操作，操作利率1.25%，当日有1,170亿元逆回购到期，公开市场净回笼**585亿元**。资金面均衡转松：隔夜Shibor报1.2380%（-1.5个基点），7天期Shibor报1.2600%（-0.9个基点），3个月Shibor报1.3790%（-0.1个基点），7天期回购定盘利率1.29%（-2个基点）。银行间市场，1年期国债活跃券收益率约1.055%，10年期1.50%—1.5025%，30年期1.98%—1.9925%。",
         "跨年资金利率不升反降，央行用短端流动性托住了债市。"),
    item(5, "MLF", "finance",
         "央行12月25日开展2,000亿元MLF操作，期限1年；潘功胜与吴清会谈",
         "中国人民银行公告，为保持银行体系流动性充裕，2026年12月25日将以固定数量、利率招标、多重价位中标方式开展**2,000亿元**中期借贷便利（MLF）操作，期限1年。此前12月24日，央行行长潘功胜与证监会主席吴清举行会谈，就共同推动用好支持资本市场的两项工具、进一步优化中央汇金公司的类“平准基金”功能、提供充足流动性保障、完善资本市场稳市机制、推动债券市场互联互通和协同监管等议题进行了深入讨论。",
         "年末MLF与汇金稳市机制同时释放暖意，说明政策更在意跨年资金面与市场情绪的稳定。"),
    item(6, "中美", "trade",
         "中美确认将贸易休战延长6个月至2027年7月10日；外交部回应芯片法案：必将坚决反制",
         "12月24日，中国商务部确认中美双方同意将经贸休战延长**6个月至2027年7月10日**，并表示双方将适时各自公布实施安排。同日，外交部发言人郭嘉昆在例行记者会上就美国国会通过芯片立法表示，这种“逆流而动的行径损人害己、不得人心”，敦促美方停止将经贸和科技问题政治化、武器化，不得推动法案落地实施，“否则中方必将坚决反制”。特朗普当日对NBC表示，尽管有保留意见，他“仍将签署”这份出口管制立法，“不会行使否决权”。路透报道称，若法案生效，中国正考虑包括全面禁止在内的稀土出口新限制。",
         "休战与芯片立法同时推进，加上稀土反制预期，7月10日成为下一个谈判节点。"),
    item(7, "发改委", "policy",
         "发改委等七部门发布“法治护航民营经济”行动若干重点举措",
         "12月24日下午，国家发展改革委等**七部门**发布《关于深入贯彻民营经济促进法实施“法治护航民营经济”行动若干重点举措的通知》。通知提出，严格落实新出台的《公平竞争审查条例实施办法》，开展贯彻落实公平竞争审查制度专项行动，保障各类经营者公平参与市场竞争；适时推进市场准入负面清单动态调整，从制度上破除市场准入壁垒，推动健全清理和遏制隐性壁垒的长效机制。1—11月全国民间投资同比下降12.1%。",
         "民间投资两位数下滑之下，七部门把重点放在“准入公平”与“隐性壁垒清理”上，能否止跌要看2027年一季度数据。"),
    item(8, "以旧换新", "retail",
         "商务部：消费品以旧换新已带动销售超2.4万亿元、惠及3亿人次，明年继续优化实施机制",
         "商务部新闻发言人黄玲在12月24日例行新闻发布会上表示，今年扎实有序推进消费品以旧换新政策，带动相关商品销售超**2.4万亿元**，惠及**3亿人次**，有效推动消费提质升级。她表示，明年将会同相关部门进一步优化实施机制，更好发挥政策效能。就在前一日，发改委等七部门发布民营经济法治护航举措，显示年末政策继续在消费与民间投资两端加码。",
         "2.4万亿元的撬动效果已经在数据里，市场更关心的是2027年的补贴范围和退坡节奏。"),
    item(9, "成品油", "oil",
         "发改委：12月24日24时起国内汽油每吨下调275元、柴油每吨下调270元",
         "国家发展改革委公告，根据国际市场油价变化情况，自**12月24日24时**起，国内汽油、柴油（标准品）价格每吨分别下调**275元、270元**。全国平均来看，92号汽油、95号汽油和0号柴油每升分别下调0.22元、0.23元和0.23元，加满50升92号汽油将少花11元。同日国内商品期货收盘，低硫燃油、原油主力合约跌超5%，碳酸锂、氢氧化锂跌超4%；铂涨超5%、钯涨超3%、沪银涨近3%。",
         "国际油价在90美元附近横盘，国内成品油则迎来年内最后一次下调。"),
    item(10, "人大常委会", "policy",
         "全国人大常委会12月28—31日开会，审议金融法、人工智能法等法律草案",
         "据报道，全国人大常委会将于**12月28日至31日**召开会议，审议包括金融法和人工智能法在内的多项法律草案。此前12月24日，国家统计局公布的时间表显示，1—11月工业企业利润将于**12月27日**发布，12月制造业和非制造业采购经理指数（PMI）将于**12月31日**发布。11月官方制造业PMI为49.4，规模以上工业增加值同比增长4.6%。",
         "下周是年底政策密集窗口：金融法与AI法同审，工业企业利润和12月PMI也会给出四季度的最后一组读数。"),
    item(11, "债市", "finance",
         "上交所优化REITs发行交易机制：分类配售、探索高低价剔除机制",
         "上海证券交易所发布《关于进一步优化不动产投资信托基金（REITs）发行交易机制有关事项的通知》，鼓励认可REITs长期投资价值的投资者参与网下询价。基金管理人、财务顾问可以通过分类配售等方式，与网下投资者约定差异化的锁定份额比例及期限，鼓励长期投资；同时研究探索高低价剔除机制，引导投资者独立审慎报价，促进市场化合理定价。12月24日，10年期国债收益率约1.50%，30年期约1.98%，3个月Shibor报1.3790%。",
         "在低利率与“资产荒”背景下，让REITs定价更市场化，是为了把长期资金更稳地引进来。"),
    item(12, "今日", "percent",
         "今日A股正常交易，港股休市；12月27日工业企业利润、31日PMI、美韩休市",
         "12月25日A股正常交易，不因圣诞节休市；港股25日和26日休市。美国股市24日提前至美东时间13时收盘（韩国时间25日03时），25日休市，28日恢复交易。韩国股市25日休市，28—30日为年内最后三个交易日，12月30日为年末收官。国内方面，12月25日央行开展2,000亿元1年期MLF操作；中央气象台25日06时继续发布寒潮蓝色预警，中东部部分地区将降温6—8℃，局地降温可达14℃以上。",
         "外盘静默、港股停摆，A股今天更多是年末资金自己的博弈。"),
]

zh = {
    "aria": "2026年12月25日全产业每日十二选",
    "title": "圣诞行情开场：标普500报7,430.93点，距历史高点5%——12月25日产业十二选",
    "subtitle": "12月24日圣诞行情窗口开启，标普500涨0.71%报7,430.93点，纳指涨0.63%报25,187.15点，道指涨0.86%报50,539.15点。特朗普表示将签署芯片出口管制法案、不行使否决权，中方警告将坚决反制。WTI结算价80.93美元（-0.44%），金价3,646.70美元（+0.78%）。韩国KOSPI在机构1.5442万亿韩元净买入带动下涨0.44%报5,246.43点，惠誉维持韩国AA-评级。",
    "dateLabel": "26/12/25（周五）",
    "badges": ["全行业", "圣诞节休市", "12/24收盘 · 标普7,430.93 · 特朗普将签署"],
    "indicators": [
        {"label": "上证指数", "value": "3,583.72", "delta": "+0.14%", "sub": "12/24收盘"},
        {"label": "深证成指", "value": "10,478.06", "delta": "+0.39%", "sub": "12/24收盘"},
        {"label": "创业板指", "value": "2,238.04", "delta": "+0.48%", "sub": "12/24收盘"},
        {"label": "人民币中间价", "value": "6.7040", "delta": "+41基点", "sub": "12/24"},
        {"label": "布伦特原油", "value": "90.80", "delta": "+0.17%", "sub": "2月合约 12/24"},
    ],
    "stripNote": [
        "数据截至12月25日07:21（韩国时间）——25日为圣诞节，美国、韩国、香港股市休市。所有指数均为12月24日（周四）收盘价与结算价，美国为24日提前收盘（韩国时间25日03时），涨跌幅为24日单日变动",
        "人民币中间价为12月24日数据，布伦特为2月合约12月24日结算价。25日中国A股正常交易、港股休市，日本正常交易并发布12月东京都区部CPI。韩国股市28—30日交易，31日休市，1月4日开市",
    ],
    "flowLabel": "今日脉络",
    "flow": "12月25日（周五）韩国时间07:21，圣诞节当天美国与韩国股市休市，所有数据均为12月24日收盘。纽约提前收盘：**标普500涨0.71%至7,430.93点**，**纳指涨0.63%至25,187.15点**，**道指涨0.86%至50,539.15点**，11个板块全部上涨。当天特朗普表示将签署出口管制现代化法、“不行使否决权”，中方警告将“坚决反制”。韩国**KOSPI收报5,246.43点（+0.44%）**、科斯达克737.23点（-0.45%），日经**60,615.39点（+0.70%）**，**上证指数3,583.72点（+0.14%）**。**WTI结算价80.93美元（-0.44%）**，金3,646.70美元（+0.78%），比特币48,726美元（+3.66%）。今日A股正常交易，日本发布12月东京CPI并敲定2027年度预算案。",
    "side": [
        "数据：2026年12月24日收盘价与结算价——韩国交易所、首尔外汇市场、纽约股市（含美国10年期国债、美元指数）、东京与上海股市、ICE/NYMEX、韩国石油公社Opinet（迪拜，12/23）",
        "编制于12月25日07:21（韩国时间）。25日圣诞节美国、韩国、香港休市，美国24日提前收盘（韩国时间25日03时）",
        "来源：韩国交易所、产业通商部、企划财政部、保健福祉部、国务调整室、韩联社、韩国经济、每日经济、首尔经济、Money Today、Reuters、CNBC、AP、NBC、MarketWatch、CBS、日本经济新闻、NHK、朝日新闻、新华社、中国人民银行、商务部、发改委",
        "今日：美国、韩国、香港休市 · 日本正常交易、08:30发布12月东京CPI（核心预期3.2%）与11月失业率、敲定2027年度预算案 · 中国A股正常交易 / 韩国28—30日交易、29日除息、31日休市、1月4日开市",
    ],
}

# ───────────────────────────── 日本語 ─────────────────────────────
ja_items = [
    item(1, "株式", "bar",
         "日経平均3日ぶり反発、418円76銭高の6万615円39銭—TOPIXも25ポイント高の3,925.33",
         "24日の東京株式市場で日経平均株価は前日比**418円76銭（0.70%）高**の**6万0615円39銭**と3日ぶりに反発した。TOPIXは**25.74ポイント（0.66%）高**の3,925.33、JPXプライム150は10.68ポイント高の1,635.49。寄り付き直後の午前9時6分に一時**839円高の6万1,036円**まで上げたが、午後は6万600円前後でもみ合った。東証プライムの売買代金は概算5兆4,833億円と4月6日以来およそ8カ月半ぶりの低水準で、値上がり1,281銘柄が値下がり232銘柄を大きく上回った。",
         "米中休戦延長と原油安で買い戻しが入ったが、海外勢の少ない薄商いで上値は限られた。"),
    item(2, "個別株", "auto",
         "日産が急伸、TDK・東エレク・ファナック高—ホンダは上場来高値から売られ、トヨタ・キオクシア安",
         "24日の東京市場では、ホンダとの統合協議を再開したと伝わった日産自動車が急伸し、三菱自動車も買われた。一方、ホンダは売りが優勢となり、トヨタ自動車とキオクシアホールディングスも下落した。TDK、東京エレクトロン、ファナックが高く、電気機器・精密機器・情報通信など幅広い業種に買いが入った。東証33業種では28業種が上昇、5業種が下落し、鉄鋼・ガラス土石製品・金属製品が急伸、輸送用機器が安かった。",
         "統合協議の再開報道が日産とホンダの明暗を分けたが、自動車セクター全体は弱い。"),
    item(3, "為替", "percent",
         "円相場は161円台後半、17時161円91〜92銭—米金利の先高観で続落、ユーロ円は173円台",
         "24日の東京外国為替市場で円相場は続落し、17時時点で前日同時点より**19銭円安・ドル高**の**1ドル＝161円91〜92銭**だった。米11月コアPCEが予想を上回り、FRBが2027年1月も利上げするとの観測が広がった。一方、日銀は27年1月は利上げを見送るとみられており、日米金利差の拡大を見込んだ円売りが続いた。ユーロ円は17時時点で173円02〜05銭、ユーロドルは1.0687〜88ドル。ニューヨークではドル円は161円95銭近辺。",
         "日米の政策金利差が開く一方、為替介入への警戒で162円は重い。"),
    item(4, "債券", "finance",
         "長期金利は2.730%で高止まり、先物は6日続落—2年債入札は無難",
         "24日の国内債券市場で長期金利（新発10年物国債385回債）は前日比0.005%高い**2.730%**と高止まりした。長期国債先物は6営業日続落し、中心限月（2027年3月物）は前日比2銭安の126円92銭で終えた。午後に実施された2年債入札は「おおむね無難な結果」で、2年債利回りは1.885%（+0.5bp）、5年債2.150%、20年債3.645%、30年債3.985%、40年債4.145%だった。前日の米10年債利回りは5.02%で横ばいだった。",
         "米国の5%台金利が日本に波及し、財政政策が落ち着く中でも長期金利は2.73%から動かない。"),
    item(5, "日銀", "policy",
         "植田総裁が経団連で講演「AIと日本経済」—利上げ判断にAI動向が重要な点検ポイント",
         "日銀の植田和男総裁は24日、経団連審議員会で「AIと日本経済」をテーマに講演し、今後の利上げのタイミングやペースを検討するうえで、**AIを巡る動向が重要な点検ポイントの一つ**であるとの考えを示した。また23日に公表された10月会合の議事要旨では、政策委員会がコール翌日物金利を1.25%程度で据え置くことを賛成8・反対1で決定したことが明らかになった。高田創氏が1.5%程度への引き上げを提案し、反対した。同じ会合で、日銀は上場投資信託（ETF）の売却額を2027年1月から簿価ベースで**年約3,300億円から年約8,600億円**に引き上げることも全員一致で決めた。",
         "AI投資の収益性が物価の持続性を測る材料になるという発言は、1月会合の方向を占う。"),
    item(6, "物価", "percent",
         "11月企業向けサービス価格指数は前年比3.7%上昇—前月の4.2%から鈍化",
         "日銀が24日発表した11月の企業向けサービス価格指数（CSPI）は前年同月比**3.7%**上昇した。前月は4.2%だった。10月の景気動向指数改定値は先行指数が**117.1**（速報117.3）、一致指数が118.8（速報119.2）だった。対外対内証券売買契約等の状況（前週）では、対内株式が**2,488億円の取得超**（前週は5,460億円の処分超）、対外中長期債は1兆3,617億円の処分超だった。25日午前8時30分には12月の東京都区部消費者物価が発表される。",
         "サービス価格は3%台後半を保ち、日銀の「基調的な物価」論には強い材料が残る。"),
    item(7, "予算", "policy",
         "2027年度予算案は一般会計151兆6,600億円で過去最大—新規国債は39兆5,100億円",
         "政府は25日、2027年度予算案を閣議決定する。一般会計総額は過去最大の**151兆6,600億円**程度で、初の150兆円超えとなる。新規国債発行額は**39兆5,100億円**程度、税収は過去最大の**99兆7,600億円**程度を見込む。防衛関係費は13兆3,900億円、社会保障関係費は40兆8,900億円、国債費は34兆6,700億円で、想定金利は3.0%から**3.9%**に引き上げた。新設の「強く豊かな日本」投資枠は一般会計7兆9,100億円、特別会計を含め総額13兆1,000億円程度。26年度第2次補正予算案は14兆1,100億円程度で同時に閣議決定する。",
         "税収が増えても国債発行は39.5兆円、想定金利3.9%—利払い費の膨らみが来年度以降の財政の焦点になる。"),
    item(8, "米中", "trade",
         "米中が貿易休戦を2027年7月10日まで6カ月延長—トランプ氏はチップ法案に署名表明",
         "米国と中国は、2027年1月10日に期限を迎える貿易休戦（釜山合意）を**2027年7月10日**まで6カ月延長することで合意した。ベッセント財務長官とグリアUSTR代表が23日に発表し、中国商務省も24日に確認した。一方、トランプ米大統領は24日、議会が満場一致で可決した輸出管理現代化法についてNBCニュースに「問題を起こす法案だが署名する。拒否権は行使しない」と述べた。中国外務省は「断固たる対抗措置を取る」と警告している。",
         "休戦延長とチップ規制強化が同時に進み、日本の装置メーカーにも中国売上の逆風が残る。"),
    item(9, "原油", "oil",
         "WTI2月物が80.93ドル（-0.44%）、ブレントは90.80ドル（+0.17%）—週間ではWTI0.4%安",
         "ニューヨーク原油先物のWTI2月物は0.36ドル（0.44%）安の**80.93ドル**、ロンドンICEのブレント2月物は0.15ドル（0.17%）高の**90.80ドル**で清算された。週間ではWTIが0.4%安、ブレントが0.9%高。ロイターは、イランへの即時の軍事行動をトランプ大統領が否定したことで地政学リスクプレミアムが縮小した一方、年間では両指標が40%以上上昇していると報じた。イラン海軍は、ホルムズ海峡東で過去2日間に12隻の船舶が機雷に接触し炎上したと発表した。",
         "供給不安はくすぶるものの、年末の市場は需要側の鈍さを先に織り込んでいる。"),
    item(10, "米株", "ai",
         "S&P500は0.71%高の7,430.93、ダウは432ドル高—サンタラリー初日、VIX14.82",
         "24日の米国市場は短縮取引で、S&P500は**52.49ポイント（0.71%）高の7,430.93**、ナスダック総合は0.63%高の25,187.15、ダウ平均は432.69ドル（0.86%）高の50,539.15で終えた。S&P500の11業種すべてが上昇し、上昇銘柄が下落銘柄の約4倍。VIXは5.48%低下の14.82、米10年債利回りは5.03%で横ばい、ドル指数は0.29%安の106.06。金は0.78%高の3,646.70ドル、ビットコインは3.66%高の4万8,726ドル。24日からサンタラリーの期間（年末最後の5営業日と年始2営業日）が始まり、S&P500は10月6日の最高値7,818.93まで4.96%に迫っている。",
         "薄商いのなか全業種が揃って上がったが、最高値までの388ポイントを4営業日で埋められるか。"),
    item(11, "指標", "percent",
         "25日8時30分に12月都区部CPI—コア予想3.2%、11月失業率は2.4%予想、大納会は30日",
         "総務省は25日午前8時30分、12月の東京都区部消費者物価指数（中旬速報値）を発表する。QUICKの予想中央値は生鮮食品を除く総合（コア）が前年同月比**3.2%**（前月2.9%）で、2025年6月以来の3%台となる見通し。生鮮食品とエネルギーを除く指数は2.6%（前月2.5%）、ヘッドラインは3.1%と予想されている。同じ時刻に総務省が11月の完全失業率（予想2.4%）を発表する。東京市場は25日も通常取引で、年内最終売買日（大納会）は30日。31日から1月3日まで休場する。",
         "前年12月の低いベースとエネルギー価格が押し上げるが、日銀が重視する生鮮・エネルギー除く指数は2.6%予想にとどまる。"),
    item(12, "先物", "percent",
         "大証の夜間取引で日経平均先物は90円安の6万700円—ADRは買い優勢、米チップ法案が重荷",
         "大阪取引所の夜間取引で日経平均先物（27年3月物）は前日比**90円安の6万700円**で取引を終えた。CMEの日経平均先物は現地時間23日午後3時半ごろに6万1,100円近辺。24日の米国市場で日本株ADRは武田薬品やソニーグループなどが高く買い優勢だった。一方、トランプ氏が輸出管理現代化法に署名する意向を示したことは、日本企業の業績下振れ懸念として残っている。米国は25日休場、28日に取引を再開する。",
         "ADRは買われ、米中休戦も支えだが、チップ規制と薄い商いのなか、東京の25日は上値の重い展開が予想される。"),
]

ja = {
    "aria": "2026年12月25日 全産業デイリー12選",
    "title": "サンタラリーが開幕、S&P500は7,430.93・KOSPIは5,246——12月25日 産業12選",
    "subtitle": "サンタラリー期間初日の12月24日、S&P500は0.71%高の7,430.93、ナスダックは0.63%高の25,187.15、ダウは0.86%高の50,539.15で終えた。トランプ氏は輸出管理現代化法に拒否権を行使せず署名すると表明し、中国は対抗措置を警告。WTIは80.93ドル（-0.44%）、金は3,646.70ドル（+0.78%）。韓国は機関の1兆5,442億ウォン買いでKOSPIが5,246.43（+0.44%）に上昇し、フィッチは韓国のAA-を維持した。",
    "dateLabel": "26/12/25（金）",
    "badges": ["全産業", "クリスマス休場", "12/24終値 · S&P7,430.93 · トランプ氏署名表明"],
    "indicators": [
        {"label": "日経平均", "value": "60,615.39", "delta": "+0.70%", "sub": "12/24大引け"},
        {"label": "TOPIX", "value": "3,925.33", "delta": "+0.66%", "sub": "12/24大引け"},
        {"label": "ドル円", "value": "161.91", "delta": "+0.19円", "sub": "12/24 17時"},
        {"label": "日本10年債", "value": "2.730%", "delta": "横ばい", "sub": "12/24 15時"},
        {"label": "WTI", "value": "80.93", "delta": "-0.44%", "sub": "2月物 12/24"},
    ],
    "stripNote": [
        "12月25日07:21（韓国時間）時点 — 25日はクリスマスで米国・韓国・香港の株式市場は休場。水準は直近営業日である12月24日（木）の終値・清算値で、米国は24日の短縮取引（韓国時間25日03:00終了）を反映。騰落率は24日単日",
        "ドル円は東京17時161円91〜92銭、ドバイ原油は韓国石油公社オピネットの12月23日公示値84.51ドル。25日は東京・上海が通常取引（東京は8:30に12月都区部CPI発表、2027年度予算案を閣議決定）。韓国は28〜30日の3日のみ取引し31日休場、1月4日売買開始（配当落ちは29日）",
    ],
    "flowLabel": "今日の流れ",
    "flow": "12月25日（金）07:21、クリスマスの今日は米国と韓国の株式市場が休場。数値はすべて12月24日の終値だ。ニューヨークは短縮取引で**S&P500は7,430.93（+0.71%）**、**ナスダックは25,187.15（+0.63%）**、**ダウは50,539.15（+0.86%）**と上昇し、11業種すべてが上がった。24日、トランプ氏は議会が送った輸出管理現代化法について「拒否権は行使せず署名する」と述べ、中国は「断固たる対抗措置」で対抗した。韓国は**KOSPI 5,246.43（+0.44%）**・コスダック737.23（-0.45%）、ウォンは1,335.4。日本は**日経平均60,615.39（+0.70%）**、中国は**上海総合3,583.72（+0.14%）**。**WTIは80.93ドル（-0.44%）**、金3,646.70ドル（+0.78%）、ビットコイン4万8,726ドル（+3.66%）。東京は25日も通常取引で、8:30（韓国時間）に12月都区部CPIを発表し、2027年度予算案を閣議決定する。",
    "side": [
        "データ：2026年12月24日の終値・清算値 — 韓国取引所、ソウル外国為替市場、東京・上海証券取引所、ニューヨーク市場（米10年債・ドル指数を含む）、ICE/NYMEX、韓国石油公社オピネット（ドバイ12/23）",
        "12月25日07:21（韓国時間）作成。25日はクリスマスで米国・韓国・香港は休場、米国は前日短縮取引（韓国時間25日03:00終了）",
        "出典：日本銀行、総務省、財務省、内閣府、韓国取引所、韓国産業通商部、韓国企画財政部、保健福祉部、韓国国務調整室、聯合ニュース、韓国経済、毎日経済、ロイター、CNBC、AP、NBC、MarketWatch、CBS、日本経済新聞、NHK、朝日新聞、新華社、中国人民銀行、商務省、発改委",
        "今日：米国・韓国・香港休場 · 東京は通常取引、08:30 12月都区部CPI（コア予想+3.2%）・11月失業率、2027年度予算案閣議決定 · 上海は通常取引 / 韓国は28〜30日取引・29日配当落ち・31日休場・1月4日売買開始",
    ],
}

ko["items"] = ko_items
en["items"] = en_items
zh["items"] = zh_items
ja["items"] = ja_items

cardnews = {
    "date": DATE,
    "updatedAt": "2026-12-25T07:21:00+09:00",
    "note": "4개 언어 카드는 국가별로 다른 기사를 씁니다(단순 번역 금지). 지표는 2026-12-24(목) 종가·정산가이며 12월 25일(금) 07:21 기준 한국·미국·홍콩은 크리스마스 휴장, 일본·중국은 정상 거래입니다. 미국은 12/24 조기 폐장(한국시간 12/25 03:00)을 반영했습니다.",
    "langs": {"ko": ko, "en": en, "zh": zh, "ja": ja},
}

for L in ("ko", "en", "zh", "ja"):
    assert len(cardnews["langs"][L]["items"]) == 12, L
    assert len(cardnews["langs"][L]["indicators"]) == 5, L
    for it in cardnews["langs"][L]["items"]:
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", it["title"] + it["body"] + it["take"]), (L, it["n"])
        assert len(it["title"]) <= 120, (L, it["n"], len(it["title"]))
    for fld in ("title", "subtitle", "flow"):
        if L != "ko":
            assert not re.search(r"[\uac00-\ud7a3]", cardnews["langs"][L][fld]), (L, fld)

out = os.path.join(ROOT, "_cardnews_1225.json")
json.dump(cardnews, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
