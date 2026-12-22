#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 산업 데일리 12선 — 카드뉴스 데이터(4개 언어) 생성."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-23"


def item(n, cat, kind, title, body, take):
    return {"n": n, "cat": cat, "kind": kind, "title": title, "body": body, "take": take}


# ───────────────────────────── 한국어 ─────────────────────────────
ko_items = [
    item(1, "증시", "finance",
         "코스피 5,173.41(-2.21%)·코스닥 744.27(-1.97%)…5,150선 턱걸이",
         "12월 22일 코스피는 116.93포인트(2.21%) 내린 **5,173.41**, 코스닥은 14.92포인트(1.97%) 내린 **744.27**로 마쳤다. 5,261.63에서 출발해 장중 5,289.79까지 올랐다가 오후 낙폭을 키워 5,152.49까지 밀렸고, 전날 오른 2.72%를 하루 만에 대부분 되돌렸다. 전기·전자 업종이 **-4.06%**로 하락을 이끈 반면 제약(+2.43%), 오락·문화(+2.14%), 운송장비·부품(+1.87%)은 올라, 코스피 상승 종목 486개가 하락 377개를 앞섰다.",
         "지수는 반도체에서 2%가량 빠졌지만 23개 업종 중 14개가 올랐다. 하락이 반도체 한 곳에 쏠린 만큼 23일 미국 PCE와 외국인 수급이 방향을 가른다."),
    item(2, "수급", "finance",
         "외국인 1조1,357억 순매도, 13거래일 연속…개인 1조44억이 받았다",
         "한국거래소 기준 22일 유가증권시장에서 외국인은 **1조1,357억 원**을 순매도해 12월 4일부터 **13거래일 연속** 매도 우위를 이어갔다. 개인은 1조44억 원, 기관은 61억 원을 순매수했다. 외국인 매도는 삼성전자(4,380억 원)와 SK하이닉스(3,067억 원) 두 종목에 집중돼 합계 7,447억 원으로 유가증권시장 전체 순매도액의 약 **66%**를 차지했고, 코스피200 선물에서도 외국인은 1,927억 원을 순매도했다.",
         "외국인 매도가 13거래일째 이어졌지만 규모는 반도체 투톱에 몰렸고, 지수보다 업종 순환매의 성격이 강했다."),
    item(3, "반도체", "chip",
         "삼성전자 178,900원(-3.61%)·SK하이닉스 1,182,000원(-5.21%)",
         "미국 하원이 12월 21일(현지시간) 대중 반도체 수출통제 강화 패키지를 331대 0으로 통과시킨 여파로 22일 삼성전자는 3.61% 내린 **178,900원**, SK하이닉스는 5.21% 급락한 **118만2,000원**으로 마감했다. SK스퀘어(-5.86%)와 삼성전기(-5.70%)도 동반 하락했다. 매치법(MATCH Act)이 일본·네덜란드 등 동맹국의 대중 장비 수출통제를 미국 수준으로 끌어올리고, 중국 공장을 둔 한국 기업에도 간접 영향이 갈 수 있다는 우려가 매도로 이어졌다.",
         "법안은 아직 트럼프 미국 대통령 서명 전이라, 실제 적용 범위는 시행령과 라이선스 기준에서 정해진다."),
    item(4, "수출·무역", "trade",
         "1~11월 수출 사상 첫 1조 달러…반도체 4,616억 달러·44%",
         "관세청 집계 기준 올해 1~11월 누적 수출은 **1조518억 달러**로 사상 처음 1조 달러를 넘었고, 이 가운데 반도체가 **4,616억 달러**로 약 44%를 차지했다. 같은 기간 자동차 수출은 648억 달러로 전년 동기보다 1.8% 줄었고, 이차전지는 75억7,400만 달러로 16.3% 늘었다. 정부는 2027년 수출이 통관 기준으로 16.9% 늘고 경상수지 흑자가 5,600억 달러 안팎에 이를 것으로 전망했다.",
         "수출 1조 달러의 절반에 가까운 몫을 반도체가 만들었고, 2027년 성장률 3.9% 전망도 같은 전제 위에 서 있다."),
    item(5, "정책", "policy",
         "내년 성장률 3.9%, 3대 민생 프로젝트에 50조 원 투입",
         "정부는 12월 22일 청와대 국무회의에서 '2027년 경제정책방향'을 확정하고 내년 실질 GDP 성장률을 **3.9%**(올해 3.8%)로 전망했다. 일자리(11조5,000억 원)·서민금융(3조7,000억 원)·주거(35조 원) 3대 민생 프로젝트에 모두 **50조 원**을 투입해 239만 명에게 일자리와 훈련 기회를, 207만 명에게 서민금융을, 251만 가구에 주거 지원을 제공한다. 소비자물가 상승률 전망은 2.4%(올해 2.7%), 취업자 증가는 22만 명이다.",
         "반도체 호황으로 2년 연속 3%대 후반 성장이 예상되는 가운데, 정부는 정책의 무게중심을 성장에서 민생·양극화로 옮겼다."),
    item(6, "AI 인프라", "ai",
         "반도체·피지컬 AI·AI데이터센터…3대 메가프로젝트 본궤도",
         "정부는 2027년 정책에서 반도체, 피지컬 AI, AI데이터센터를 **3대 메가프로젝트**로 묶어 속도를 내기로 했다. 내년 1분기 SK하이닉스 용인 1호 팹 가동을 지원하고 7월에는 호남권 반도체 국가산업단지를 지정하며, 공공부문에 AI 로봇 **1,400여 대**를 사들여 2030년까지 누적 1만5,000대를 보급한다. 정부 연구개발(R&D) 투자는 35조5,000억 원에서 **39조4,000억 원**으로 늘리고, 국민성장펀드의 첨단전략산업 지원도 30조 원에서 40조 원으로 확대한다.",
         "반도체가 잘되는 지금, 그 이후를 준비할 전력·용수·자금을 국가가 먼저 깔아주겠다는 구상이다."),
    item(7, "에너지·전기요금", "power",
         "내년 4월 산업용 전기료 지역 차등…남부권 최대 16.4원 인하",
         "정부는 12월 22일 국무회의에서 내년 **4월 1일**부터 제주를 뺀 전국 228개 시군구를 11개 지역으로 나눠 산업용 전기요금을 차등 적용하는 '산업용 지역요금제'를 확정했다. 서울·경기 남부는 동결이고, 경기 북부·인천은 4.4~7.4원, 충청·강원은 9.5~13.5원, 영호남은 12.4~16.4원(최대 9.0%) 내려간다. 산업용 평균 판매단가는 1kWh당 181.9원에서 **172.9원**으로 낮아지며 산업계 부담은 연 2조5,000억 원 줄어들 전망이다.",
         "철강·석유화학을 겨냥한 전기료 인하지만, 한전 판매수입이 연 2.5조 원 줄어 가정용 요금 인상이 상반기 과제로 남았다."),
    item(8, "조선", "ship",
         "올해 선박 수출 307억 달러…HD한국조선해양 목표 100.6% 초과",
         "관세청 기준 12월 1~20일 선박 수출은 16억400만 달러로 지난해 같은 기간보다 9.8% 늘었고, 1~11월 누적 291억3,300만 달러를 더하면 **307억3,700만 달러**로 지난해 연간 기록(318억 달러)에 바짝 다가섰다. HD한국조선해양은 234억5,300만 달러를 수주해 연간 목표(233억1,000만 달러)의 **100.6%**를 넘었고, 삼성중공업은 131억 달러로 목표의 94.2%, 한화오션은 113억5,000만 달러로 2년 연속 100억 달러를 넘었다.",
         "수주는 목표를 채웠지만 1~11월 글로벌 점유율은 한국 14%(-4%p)·중국 78%(+15%p)로, 중국과의 격차가 더 벌어졌다."),
    item(9, "자동차", "auto",
         "현대차 316,000원·기아 107,000원…CES 앞두고 로봇 기대",
         "12월 22일 현대차는 **0.64%** 오른 **316,000원**, 기아는 **3.68%** 오른 **107,000원**, 현대모비스는 0.78% 오르며 마감했다. 전날 15.23% 급등한 현대차는 장중 327,500원(+4.30%)까지 올랐다가 차익 매물에 숨을 고른 반면, CES 2027에서 AI·로봇 전략을 예고한 기아에 매수세가 더 몰렸다. 운송장비·부품 업종은 1.87% 올랐고, 올해 1~11월 자동차 수출은 648억 달러로 1.8% 감소한 사이 11월 전기차 수출은 47.5% 늘었다.",
         "15% 관세와 파업으로 수출이 줄었지만, 하이브리드·전기차와 CES 로봇 기대가 밸류에이션을 지탱한다."),
    item(10, "배터리", "battery",
         "현대글로비스·SK온 맞손…북미 EV·ESS 배터리 공급망 구축",
         "현대글로비스는 12월 22일 SK온과 북미 전기차 배터리·에너지저장장치(ESS) 공급망의 원부자재 조달부터 회수·재활용까지 묶는 업무협약을 맺었다고 밝혔다. SK온 미국 조지아 공장의 EV·ESS 제품을 대상으로 국제·현지 운송과 창고 운영, 재고관리를 함께 맡는다. 앞서 포스코퓨처엠은 4,200억 원 규모의 음극재 장기 공급계약을 체결하고 국내 첫 LFP 양극재 양산품을 출하했다.",
         "미국 전기차 보조금 폐지로 주문이 줄자 배터리사들의 무게중심은 ESS와 공급망으로 옮겨가고 있다."),
    item(11, "정치·정책", "policy",
         "본회의 파행→23일 일몰법안 표결…10시 공공기관 이전 발표",
         "국회는 22일 본회의에서 연말 일몰을 앞둔 기업구조조정촉진법(기촉법) 개정안 등을 상정했으나, 국민의힘이 대법원장 탄핵에 반발해 필리버스터에 들어가 처리가 지연됐다. 더불어민주당은 오후 2시 44분 무제한 토론 종결동의를 제출해, 23일 오후 표결을 거쳐 기촉법·예금자보호법 등 일몰법안 9건을 처리할 전망이다. 주택공급 3법은 29일 본회의로 밀렸고, 정부는 23일 오전 10시 제2차 공공기관 지방이전 계획(수도권 350여 기관 대상)을 발표한다.",
         "연말 일몰법안은 23일 넘기더라도 주택공급 3법과 민생 입법은 29일 여야 대치에 다시 걸려 있다."),
    item(12, "환율·물가", "percent",
         "원/달러 1,339.3원(+6.9원), 생산자물가 4개월 만에 하락",
         "서울 외환시장에서 22일 원/달러 환율은 6.9원 오른 **1,339.3원**(15시 30분)으로 4거래일 만에 상승했고, 뉴욕에서 달러지수는 106.12로 소폭 내렸다. 한국은행이 22일 발표한 11월 생산자물가지수는 129.27로 전월보다 **0.4%** 하락해 4개월 만에 내렸지만 전년 동월보다는 6.6% 높았다. 기준금리는 3.25%(11월 26일 인상)이고, 23일 밤 10시 30분 미국 11월 PCE와 3분기 GDP 확정치, WTI 2월물 84.34달러(+3.27%)가 다음 재료다.",
         "물가의 선행 지표는 꺾였지만 유가와 환율이 다시 올라, 23일 밤 미국 PCE가 원화와 국내 금리의 방향을 정한다."),
]

ko = {
    "aria": "2026년 12월 23일 전체 산업 데일리 12선",
    "title": "반도체 수출통제가 만든 2.21% 하락, 5,173과 50조의 아침 — 12월 23일 산업 12선",
    "subtitle": "미 하원의 대중 반도체 수출통제 법안 통과로 코스피가 2.21% 내린 5,173.41, 코스닥이 1.97% 내린 744.27로 밀렸다. 외국인은 13거래일 연속 순매도했고, 같은 날 정부는 2027년 성장률 3.9%와 3대 민생 프로젝트 50조 원을 발표했다. 밤사이 S&P 500은 0.42% 내린 7,318.07, 10년물은 5.011%, WTI는 3.27% 오른 84.34달러였고, 오늘 밤 미국 11월 PCE가 남았다.",
    "dateLabel": "26/12/23 (수)",
    "badges": ["전체산업", "수요일 개장 전", "12/22 종가 · 2027 성장률 3.9% · 23일 美 PCE"],
    "indicators": [
        {"label": "코스피", "value": "5,173.41", "delta": "-2.21%", "sub": "12/22 종가"},
        {"label": "코스닥", "value": "744.27", "delta": "-1.97%", "sub": "12/22 종가"},
        {"label": "원/달러", "value": "1,339.30", "delta": "+6.90원", "sub": "12/22 주간 종가"},
        {"label": "S&P 500", "value": "7,318.07", "delta": "-0.42%", "sub": "12/22 뉴욕"},
        {"label": "WTI", "value": "84.34", "delta": "+3.27%", "sub": "2월물 12/22"},
    ],
    "stripNote": [
        "12/23(수) 07:15 기준 — 한국·중국 증시는 개장 전, 일본은 천황탄생일로 휴장, 미국은 12/22(화) 장을 한국시간 12/23 06:00에 마감했습니다. 지표는 12/22 종가·정산가이고 등락률은 12/22 하루 기준입니다",
        "원/달러는 서울 외환시장 주간 거래(15:30) 종가이고 일본 지표는 12/22 대장(大引け)입니다. 오늘 밤 22:30 미국 11월 PCE와 3분기 GDP 확정치가 나오며, 23일 10시 정부가 제2차 공공기관 지방이전 계획을 발표합니다",
    ],
    "flowLabel": "오늘의 흐름",
    "flow": "12월 23일 수요일 07:15, 서울과 상하이는 개장을 앞두고 일본은 천황탄생일로 쉬며 뉴욕은 12월 22일 장을 막 마쳤다. 미국 하원의 331-0 수출통제 법안 통과가 반도체를 흔들어 코스피는 **5,173.41(-2.21%)**, 코스닥은 **744.27(-1.97%)**로 밀렸고, 닛케이도 **61,013.60(-0.69%)**으로 4일 만에 반락했다. 뉴욕은 **S&P 500 7,318.07(-0.42%)**로 4거래일 상승을 마감하고 **나스닥 24,745.98(-1.08%)**, **SOX 9,662.63(-4.57%)**가 떨어졌으며 **10년물 5.011%**는 5% 위에 머물렀다. 반면 유가는 **WTI 84.34달러(+3.27%)·브렌트 93.90달러(+3.63%)**로 5거래일 연속 올랐고, 상하이는 **3,603.06(-0.59%)**으로 4,400개 종목이 하락했다. 오늘 밤 미국 11월 PCE와 3분기 GDP 확정치, 오전 10시 공공기관 지방이전 발표와 국회 일몰법안 표결이 다음 방향을 정한다.",
    "side": [
        "지표: 2026-12-22 종가·정산가 — 한국거래소, 서울 외환시장, 뉴욕 증시(미국 10년물·달러지수 포함), 도쿄·상하이 증시, ICE/NYMEX",
        "12월 23일(수) 07:15 기준. 한국·중국 증시는 개장 전, 일본은 천황탄생일로 휴장, 미국은 12월 22일(화) 장을 한국시간 12월 23일 06:00에 마감했습니다",
        "출처: 한국거래소·관세청·기획재정부·기후에너지환경부·국회·국토교통부·한국은행, 연합뉴스·한국경제·매일경제·조선일보·중앙일보·파이낸셜뉴스·머니투데이, Reuters·CNBC·AP·Bloomberg·MarketWatch, 니혼게이자이·NHK·아사히, 신화사·중국인민은행·상무부·국가통계국",
        "오늘: 10:00 제2차 공공기관 지방이전 계획 발표 · 오후 국회 일몰법안 표결 · 22:30 미국 11월 PCE·3분기 GDP 확정치·내구재 주문·주간 실업수당 / 24일 0시 미국 11월 신규주택판매·06:00 한은 12월 소비자심리지수·뉴욕 조기폐장 / 25일 한국·미국·일본·홍콩 휴장",
    ],
}

# ───────────────────────────── English ─────────────────────────────
en_items = [
    item(1, "Equities", "bar",
         "S&P 500 falls 0.42% to 7,318.07, ending a four-day winning streak",
         "The S&P 500 lost **31.09 points, or 0.42%, to 7,318.07** on Tuesday, its first loss in five sessions, while the Nasdaq Composite fell **1.08% to 24,745.98** and the Dow slipped 18.60 points to **49,781.23**. The Russell 2000 dropped 0.70% to 2,676.87 and the Nasdaq-100 lost 1.32% to 27,528.26. The S&P 500 sits 6.41% below its October 6 record of 7,818.93, and a lower December would mark a fourth straight monthly decline, a year-end streak last seen in 1941.",
         "Chip stocks did the damage while the Dow was flat and breadth held, so the pullback still looks like sector rotation rather than a reversal."),
    item(2, "Semiconductors", "chip",
         "SOX drops 4.57% as Nvidia falls 4.6% and Cadence slides 13.9%",
         "The Philadelphia Semiconductor Index fell **4.57% to 9,662.63** on Tuesday after the House voted 331-0 to send a package of AI chip export controls to President Trump. Nvidia dropped **4.6% to $134.93**, hit also by S&P Global's downgrade to \"AA-\", while AMD fell 5.8%, Intel 3.9%, Micron 3.3% and Broadcom 2.7%. Cadence Design Systems plunged 13.9% to $277.71, Synopsys fell 10.7%, Coherent 12.6% and Marvell 7.6%.",
         "The bill gives allies 150 days to match U.S. tool controls or face U.S. rules, so the market is already pricing a cost that has not taken effect."),
    item(3, "AI stocks", "ai",
         "Anthropic falls 7.2% to $137.85 in its second Nasdaq-100 session",
         "Anthropic closed **7.17% lower at $137.85** on Tuesday, extending Monday's 4.2% decline in its first session as a Nasdaq-100 member, as investors booked profits after a six-day rally of about 32%. JPMorgan estimated passive buying tied to the index inclusion at **$12.8 billion**, much of which appeared already priced in. The stock also faces two lock-up expiry dates in January, the first on Jan. 5, and criticism of its decision to limit how Claude helps train competing AI models.",
         "The AI trade now punishes any change in model-access policy faster than an index inclusion can lift it."),
    item(4, "Rates", "finance",
         "10-year holds at 5.011% as 20-year auction draws a strong 2.80 bid",
         "The 10-year Treasury yield finished at **5.011%**, little changed, while the 2-year slipped 1 basis point to **4.841%** and the 30-year rose 1bp to **5.409%** for a fifth straight gain. The Treasury sold **$13 billion** of 20-year bonds at a high yield of **5.440%**, with bid-to-cover at **2.80**, the strongest since January, and direct bidders taking a record **32.2%**; primary dealers were left just 6.3%. A year ago the same 20-year auction cleared at 4.798%.",
         "Demand is fine, but the price of money stays high: the 20-year sits above 5.4% even as dealers walk away with almost nothing."),
    item(5, "Fed", "percent",
         "January hike odds ease to 71% ahead of the last PCE of 2026",
         "The Fed raised its target range to **4.00-4.25%** on Dec. 9 and signaled two more hikes in 2027; markets put roughly **83%** on a January move late Monday, while CME FedWatch showed **71.2%** on Wednesday amid the growth-stock selloff. The next test is **November PCE on Dec. 23 at 8:30 a.m. ET**, expected at 0.2% m/m with the annual core rate split between 3.3% and 3.4%. Cleveland Fed nowcasts put core at 0.25% m/m and 3.36% year over year.",
         "A core print at or above 3.4% would put a January hike back near certain, while 3.3% leaves it a close call in thin holiday trading."),
    item(6, "Consumers", "finance",
         "Consumer confidence falls to 92.2 in December from a revised 102.4",
         "The Conference Board's consumer confidence index dropped **10.2 points to 92.2** in December, far below the 101.5 consensus and nearly erasing November's post-election surge. The Present Situation Index fell 11.4 points to **119.9** and the Expectations Index 9.2 points to **73.8**, with the labor-market differential down 6.3 points to +5.9%. The survey, taken Dec. 1-16, cited equity losses, higher rates, persistent inflation and weaker hiring perceptions, partly offset by cheaper gasoline.",
         "Households are looking at the same things as the bond market — inflation, rates and a cooling jobs market — and they turned less confident before the holiday data land."),
    item(7, "Inflation", "percent",
         "Wednesday's PCE: headline seen at 3.7%, core split between 3.3% and 3.4%",
         "The BEA releases November personal income and outlays on Wednesday at 8:30 a.m. ET, together with the third estimate of third-quarter GDP (forecast **4.3%**), durable goods (forecast -0.6%) and jobless claims (about 190,000). October's PCE rose 0.3% m/m and **3.8%** y/y, with core at 0.3% and **3.3%**. Forecasters now expect headline PCE near 3.7% on cheaper gasoline, while core is seen at 0.2% m/m and either 3.3% (Reuters, Bloomberg) or 3.4% (U.S. Bank, Cleveland Fed nowcast).",
         "It is the last major U.S. data cluster of 2026, and with thin holiday liquidity one tenth of a point can move the dollar and front-end yields more than usual."),
    item(8, "Energy", "oil",
         "WTI jumps 3.27% to $84.34 and Brent 3.63% to $93.90 on Gulf attacks",
         "February WTI settled **$2.67, or 3.27%, higher at $84.34** a barrel on Tuesday and February Brent rose **$3.29, or 3.63%, to $93.90**, the fifth consecutive gain for Brent. A projectile strike on a tanker at Iraq's Basra port and claimed Houthi attacks on Saudi energy sites added to the risk premium, and the two benchmarks have risen more than 4% over two sessions. Higher Saudi crude exports and weaker U.S. consumer confidence capped the gains.",
         "With Brent near $94, every dollar higher feeds straight into the inflation prints the Fed is watching."),
    item(9, "Nvidia / people", "ai",
         "Nvidia cut to AA- as Huang scandal draws Congress closer",
         "S&P Global Ratings cut Nvidia's credit rating to **\"AA-\" from \"AA\"**, citing \"potential export-control violations and ongoing investigations\". The downgrade follows Reuters revelations about CEO Jensen Huang's affair with a former Megaspeed executive suspected of ties to Chinese intelligence. Lawmakers have questioned Huang and Commerce Secretary Howard Lutnick and now plan to question more Nvidia executives and Treasury Secretary Scott Bessent. Nvidia shares fell **4.6% to $134.93**.",
         "The issue has shifted from export permits to governance and credit, which is harder for Nvidia to argue away with a signing statement."),
    item(10, "Trade", "policy",
         "Chip curbs reach allies while the U.S.-China truce runs to Jan. 10",
         "The House's 331-0 passage of the Export Controls Modernization Act, which folds in the AI Overwatch, MATCH and Chip Security acts, would give allied governments **150 days** to match U.S. restrictions on chipmaking equipment, including DUV immersion tools and servicing. The Netherlands' trade minister said the country \"cannot accept this law coming into effect\", and ASML, which expects China to supply about a fifth of 2026 sales, said the vote brings no immediate change. China's commerce ministry warned of \"resolute measures\", and the U.S.-China trade truce expires **Jan. 10**.",
         "Beijing shipped 678 tons of rare-earth magnets to the U.S. in November — up 20% — which is the leverage it will hold over the truce's renewal."),
    item(11, "Dollar & volatility", "percent",
         "Dollar index holds 106.12 as VIX rises to 17.35; gold slips to $3,614",
         "The ICE U.S. Dollar Index finished near **106.12**, down 0.03%, as the yen held around 161.66 per dollar. The VIX rose **0.35 to 17.35**, still below its long-run average, while February gold futures fell 0.56% to **$3,615.70** an ounce and spot gold traded near $3,614. The dollar's stability with Treasury yields pinned above 5% keeps pressure on gold and on non-U.S. assets.",
         "A calm dollar and a modest VIX say nobody is panicking yet, but markets are paying up to hedge around PCE."),
    item(12, "Crypto", "crypto",
         "Bitcoin jumps 6% to $47,716 as $258 million of shorts are liquidated",
         "Bitcoin rose about **6.1% to $47,716** on Tuesday (Yahoo Finance), recovering from an intraday low near $44,949 and lifting total digital-asset market value 3.31% to **$1.72 trillion**. Short positions worth **$258 million** were liquidated in the move, while the Crypto Fear & Greed Index sat at **8**, deep in \"extreme fear\". Ether was last near **$1,486**, down 3.5% on the prior UTC close.",
         "A squeeze, not a change of trend: sentiment remains at extreme fear and bitcoin is still more than 30% below its 50-day average."),
]

en = {
    "aria": "Industry Daily 12 for December 23, 2026",
    "title": "Chip export controls built a 2.21% drop, and 50 trillion won for households — Industry Daily 12 for Dec 23",
    "subtitle": "The House's China chip-export package knocked the Kospi down 2.21% to 5,173.41 and the Kosdaq 1.97% to 744.27, while Seoul announced a 3.9% growth forecast and a 50 trillion-won household program. Overnight the S&P 500 fell 0.42% to 7,318.07, the 10-year held 5.011% and WTI jumped 3.27% to $84.34. November PCE lands tonight.",
    "dateLabel": "Wed, Dec 23, 2026",
    "badges": ["All industries", "Wednesday — pre-open", "Dec 22 closes · 2027 growth 3.9% · Nov PCE tonight"],
    "indicators": [
        {"label": "S&P 500", "value": "7,318.07", "delta": "-0.42%", "sub": "Dec 22 close"},
        {"label": "Nasdaq", "value": "24,745.98", "delta": "-1.08%", "sub": "Dec 22 close"},
        {"label": "10Y Treasury", "value": "5.011%", "delta": "+0.1bp", "sub": "Dec 22 close"},
        {"label": "Dollar index", "value": "106.12", "delta": "-0.03%", "sub": "Dec 22 close"},
        {"label": "WTI", "value": "84.34", "delta": "+3.27%", "sub": "Feb contract, Dec 22"},
    ],
    "stripNote": [
        "Compiled at 07:15 KST on Dec 23 — Korean and Chinese markets are pre-open, Tokyo is closed for the Emperor's Birthday, and New York finished its Dec 22 session at 06:00 KST on Dec 23. Levels are Dec 22 closes and settlements; changes are for Dec 22",
        "US figures are Dec 22 New York closes; Tokyo and Shanghai figures are Dec 22 closes. November PCE and the final Q3 GDP estimate are due at 22:30 KST today",
    ],
    "flowLabel": "Today's thread",
    "flow": "Wednesday 07:15 KST: Seoul and Shanghai are pre-open, Tokyo is shut for a national holiday, and New York has just closed a Tuesday session. The House's 331-0 chip-export vote hit semiconductors, pulling the **Kospi down 2.21% to 5,173.41** and the **Kosdaq 1.97% to 744.27**, while the **Nikkei fell 0.69% to 61,013.60**. In New York the **S&P 500 lost 0.42% to 7,318.07**, the **Nasdaq fell 1.08% to 24,745.98** and the **SOX dropped 4.57%**, with the **10-year at 5.011%**. Oil ran the other way: **WTI +3.27% to $84.34** and **Brent +3.63% to $93.90**. Tonight's November PCE, the final Q3 GDP estimate and Korea's 10:00 a.m. public-agency relocation plan set the next move.",
    "side": [
        "Data: Dec 22, 2026 closes and settlements — NYSE and Nasdaq, Korea Exchange, Tokyo and Shanghai bourses, US Treasury, ICE/NYMEX, ICE dollar index",
        "Compiled at 07:15 KST on Dec 23. Korean and Chinese markets are pre-open, Tokyo is closed for the Emperor's Birthday, and New York closed its Dec 22 session at 06:00 KST on Dec 23",
        "Sources: US BEA, Federal Reserve, Labor Department, Census Bureau, Conference Board, S&P Global Ratings, Reuters, CNBC, AP, Bloomberg, MarketWatch, Investor's Business Daily, Nikkei, NHK, Bank of Japan, Xinhua, China's commerce ministry and central bank, Korea Customs Service, Korea Exchange",
        "Next: Dec 23 10:00 KST public-agency relocation plan, afternoon National Assembly vote on sunset bills / Dec 23 22:30 KST November PCE, final Q3 GDP, durable goods, jobless claims, 00:00 new home sales / Dec 24 early close 1 p.m. ET / Dec 25 closed",
    ],
}

# ───────────────────────────── 中文 ─────────────────────────────
zh_items = [
    item(1, "股市", "bar",
         "沪指跌0.59%报3,603.06点，创业板指重挫3.40%，4,404只个股下跌",
         "12月22日沪指跌**21.20点（0.59%）**收报**3,603.06点**，深证成指跌**1.95%**报10,621.37点，创业板指跌**3.40%**报2,284.84点，科创50跌**3.73%**报1,280.35点，北证50跌3.01%报804.67点。沪深两市成交额约**1.43万亿元**，较上一交易日放量741亿元；全市场1,081只个股上涨、4,404只下跌，涨停32家、跌停29家。白酒、海南自贸、银行、食品领涨，CPO、半导体、算力、量子科技领跌。",
         "成交放量却普跌，资金从算力硬件撤向白酒、银行等防御板块，年末的板块轮动比指数跌幅更值得注意。"),
    item(2, "出口管制", "policy",
         "商务部：美《2026年出口管制现代化法案》性质恶劣，必将坚决反制",
         "针对美国国会美东时间12月21日通过的《2026年出口管制现代化法案》（含MATCH法案、AI监管法案、芯片安全法案等），商务部新闻发言人12月22日表示，美方泛化国家安全，将商业芯片、通用算力正常研发贴上安全标签，“如美方一意孤行，中方必将坚决采取措施予以反制”。外交部同日就中美贸易“休战”续期问题表示，中方立场一贯明确。据报道，国家发改委上周已召集长鑫存储、长江存储等企业评估DUV设备及关键备件库存。",
         "法案还要特朗普签字，但中方反制清单与明年1月10日到期的贸易休战已经摆上同一张桌子。"),
    item(3, "人民币", "finance",
         "人民币中间价调升23个基点报6.7060，央行净回笼1,490亿元",
         "12月22日人民币对美元中间价报**6.7060**，较前一交易日调升**23个基点**（前值6.7083）；在岸人民币16时30分收报**6.70779**。央行当日开展**2,470亿元**7天期逆回购（利率1.25%），对冲3,960亿元到期后单日净回笼**1,490亿元**。美元指数微跌至106.12，市场等待23日美国11月PCE数据。",
         "汇率走强与流动性净回笼同时出现，说明央行在稳汇率的同时并不愿在年末过度投放。"),
    item(4, "房地产", "property",
         "中央财办：2027年推动现房销售落地，首提“代际分居购房”",
         "中央财办分管日常工作的副主任韩文秀12月20日在第18届中国经济年会上表示，2027年要推动项目公司制、主办银行制、现房销售制等基础制度平稳落地，坚持控增量、去库存、扩需求，打通“卖旧买新”通道。中央财办解读中首次提出释放“代际分居购房、旅居购房”等需求潜力。国家统计局数据显示，1—11月全国二手房网签面积74,689万平方米，同比增11.7%，但房地产开发投资同比下降22.1%。",
         "存量房交易撑住了成交量，但开发投资仍在两位数下滑，2027年能否稳住新房销售才是关键。"),
    item(5, "新能源汽车", "auto",
         "11月新能源乘用车零售渗透率72.6%首破七成，2030年保有量目标30%",
         "《人民日报》12月22日报道，11月国内新能源乘用车零售渗透率达**72.6%**，首次突破70%，创历史新高，但销量同比有所减少。截至2026年上半年，全国新能源汽车保有量达**4,897万辆**（2025年底为4,397万辆）；《“十五五”碳达峰行动方案》提出到2030年新能源汽车保有量占比力争达到**30%**。截至11月底，全国充电基础设施（枪）总数达**2,606.6万个**。",
         "渗透率已超七成、销量却开始下降，行业正从增量扩张转入存量替换，政策重心也转向使用端与回收体系。"),
    item(6, "新势力", "ai",
         "小鹏Robotaxi面向公众开放，固态电池安全国标启动编制",
         "12月22日，何小鹏宣布小鹏Robotaxi正式面向公众开放；同日，中国汽研公告拟投资**17.08亿元**建设智能网联汽车试验场。我国启动固态电池安全技术国家标准编制，宁德时代、比亚迪等多家龙头企业参与；北京发布京津冀协同创新联合体建设指引，将智能网联汽车纳入重点攻关领域。",
         "自动驾驶商业化与固态电池标准同步推进，新一轮竞争的门槛正从续航转向安全与运营资质。"),
    item(7, "税收", "finance",
         "2027年起消费税征收环节后移：汽车、珠宝、游艇改在零售环节征收",
         "财政部、海关总署、税务总局2026年第31号公告明确，自**2027年1月1日**起，将小汽车、摩托车、游艇、其他贵重首饰和珠宝玉石的消费税由生产（进口）环节调整为零售环节征收；游艇按艇长5—24米10%、24米及以上15%两档征收，其他贵重首饰和珠宝玉石税率由10%降至5%，烟花爆竹改为生产10%加批发5%双环节，取消部分实木地板和木制一次性筷子征税。税务总局同步发布2026年第25号公告更新申报表。",
         "税源跟着消费走：征收环节后移把消费税收入从产地转向消费地，也为地方增加自主财力留出空间。"),
    item(8, "政策", "policy",
         "发改委年度第11场民企座谈会举行，前11月民间投资下降12.1%",
         "国家发改委主任郑栅洁12月21日主持召开民营企业座谈会，与鲁花集团、鼎力机械、三环集团、佳惠百货、镁伽科技等5家企业负责人交流，强调把扩大内需和就业优先摆在突出位置。2023年7月以来，发改委已召开**33场**民企座谈会，其中今年11场、面对面交流161家企业。国家统计局数据显示，1—11月民间投资同比下降**12.1%**，降幅较1—10月扩大0.7个百分点。",
         "座谈会常态化之后，民间投资仍在加速下滑，2027年“止跌回稳”要靠项目准入和资金到位，而非表态。"),
    item(9, "PMI与宏观", "percent",
         "11月制造业PMI 49.4仍处收缩区间，工业增加值增4.6%",
         "国家统计局数据显示，11月制造业采购经理指数为**49.4%**，比上月上升0.1个百分点，连续两个月低于荣枯线；生产指数50.5%、新订单指数49.4%，高技术制造业PMI 50.9%已连续22个月扩张。11月规模以上工业增加值同比增**4.6%**（1—11月增5.2%），社会消费品零售总额44,096亿元、同比增0.5%；1—11月固定资产投资同比下降8.9%，房地产开发投资下降22.1%。",
         "制造业靠高技术产线撑住生产端，但新订单与投资仍在收缩，内需是四季度数据里最弱的一环。"),
    item(10, "稀土", "percent",
         "北方稀土3.33亿元整合产业链，氧化镨钕价格两连涨",
         "北方稀土公告拟出资约**3.33亿元**，通过收购及增资取得金蒙汇磁**51%**股权、并增资奉兴新材料持股**67%**，打通永磁材料与萃取剂环节。12月22日氧化镨钕均价较前一交易日涨**0.34%**，连续两日上涨；稀土永磁概念指数涨0.81%，英洛华涨停。高盛将2027年全球氧化镨钕供应缺口预测由约2,400吨上调至**6,900吨**；美国地质调查局数据显示，中国稀土储量4,400万吨、占全球51.76%。",
         "在出口管制与总量调控下，稀土龙头的竞争已从“抢矿”转向全链条整合与定价权。"),
    item(11, "钢铁", "steel",
         "热卷均价3,114元/吨继续下探，澳铁矿石出口收入五年或降25%",
         "12月22日国内热卷5.5×1500×C十大重点城市均价3,114元/吨，较上一交易日下调6元；期货主力低位震荡，下游观望、议价增多。世界钢铁协会称，2015—2025年74国钢铁间接出口量由3.22亿吨增至**4.36亿吨**（增35%），相当于直接出口量的97%。澳大利亚政府预测，该国铁矿石出口收入将从本财年的1,030亿澳元降至2030—31财年的770亿澳元，铁矿石价格由每吨**79美元**降至71美元。",
         "地产与基建需求偏弱、澳矿价格见顶预期升温，钢铁产业链的利润修复要等明年开春的开工数据。"),
    item(12, "关税", "trade",
         "中美贸易休战1月10日到期，欧盟英国推迟电动车贸易规则",
         "中美贸易与关税“休战”将于**2027年1月10日**到期，商务部已就美国芯片法案警告将采取反制措施；11月中国对美出口稀土磁体678吨，环比增加20%，为2025年1月以来最高。欧盟与英国决定推迟电动车贸易规则以避免征收10%关税，欧盟“欧洲制造”立法也推迟至2027年；12月22日欧盟汽车政策谈判破裂的消息同样说明贸易规则正在被重新议价。",
         "关税休战续期与稀土供应是同一场谈判的两只手，1月10日之前任何法案签署都可能改变筹码。"),
]

zh = {
    "aria": "2026年12月23日全产业每日十二选",
    "title": "沪指3,603点忧出口管制，美债5.011%与今晚PCE——12月23日产业十二选",
    "subtitle": "12月22日A股三大指数集体收跌，沪指跌0.59%报3,603.06点、创业板指跌3.40%，4,404只个股下跌；商务部就美《2026年出口管制现代化法案》警告将坚决反制。隔夜标普500跌0.42%至7,318.07点，10年期美债收益率5.011%，WTI涨3.27%至84.34美元，今晚美国11月PCE出炉。",
    "dateLabel": "26/12/23（周三）",
    "badges": ["全行业", "周三开盘前", "12/22收盘 · 商务部反制警告 · 23日美国PCE"],
    "indicators": [
        {"label": "上证指数", "value": "3,603.06", "delta": "-0.59%", "sub": "12/22收盘"},
        {"label": "深证成指", "value": "10,621.37", "delta": "-1.95%", "sub": "12/22收盘"},
        {"label": "创业板指", "value": "2,284.84", "delta": "-3.40%", "sub": "12/22收盘"},
        {"label": "人民币中间价", "value": "6.7060", "delta": "+23基点", "sub": "12/22"},
        {"label": "布伦特原油", "value": "93.90", "delta": "+3.63%", "sub": "2月合约 12/22"},
    ],
    "stripNote": [
        "数据截至12月23日07:15（韩国时间）——韩国、中国股市尚未开盘，日本因天皇诞辰休市，美国于韩国时间12月23日06:00结束12月22日（周二）交易。所有指数均为12月22日收盘价，涨跌幅为当日变动",
        "人民币中间价与在岸收盘价为12月22日数据；美国11月PCE与三季度GDP终值将于韩国时间23日22:30公布",
    ],
    "flowLabel": "今日脉络",
    "flow": "12月23日（周三）韩国时间07:15，沪深尚未开盘，东京因天皇诞辰休市，纽约已结束12月22日交易。美国众议院331票对0票通过芯片出口管制法案，半导体承压：**沪指跌0.59%报3,603.06点**，深证成指跌1.95%，创业板指跌3.40%，全市场4,404只个股下跌；韩国KOSPI跌**2.21%**，日经跌0.69%。海外方面，**标普500跌0.42%至7,318.07点**、**纳指跌1.08%**、**费城半导体指数跌4.57%**，10年期美债收益率5.011%。**WTI涨3.27%至84.34美元、布伦特涨3.63%至93.90美元**。今晚美国11月PCE与三季度GDP终值、韩国上午10时公营机构迁址方案与国会表决是下一个风向标。",
    "side": [
        "数据：2026年12月22日收盘价与结算价——上海、深圳、北京证券交易所，中国外汇交易中心，纽约股市，美国财政部，ICE/NYMEX",
        "编制于12月23日07:15（韩国时间）。韩国、中国股市尚未开盘，日本因天皇诞辰休市，纽约于韩国时间12月23日06:00结束12月22日交易",
        "来源：新华社、中国政府网、国家统计局、财政部、商务部、中国人民银行、国家发改委、税务总局、人民日报、第一财经、澎湃新闻、财新、证券时报、Reuters、CNBC、AP、Bloomberg、日本内阁府、日本银行、日本财务省、韩国关税厅",
        "今日：韩国时间10:00韩国公营机构迁址方案 · 下午韩国国会表决议程 · 22:30美国11月PCE与三季度GDP终值、耐用品订单、初请失业金 / 24日0:00美国11月新屋销售 · 24日平安夜美股提前收盘 / 25日韩国、美国、日本、香港休市",
    ],
}

# ───────────────────────────── 日本語 ─────────────────────────────
ja_items = [
    item(1, "株式", "bar",
         "日経平均4日ぶり反落425円安の6万1,013円—TOPIXは4日続伸",
         "22日の東京株式市場で日経平均株価は前日比**425円16銭（0.69%）安**の**6万1,013円60銭**と4営業日ぶりに反落した。午前は一時61,653円91銭まで上げたが、後場は半導体株の売りで61,000円を割り込み、安値は60,973円58銭だった。TOPIXは**11.82ポイント（0.30%）高**の3,921.51と4日続伸し、JPXプライム150は0.08%高の1,637.54。東証プライムは値上がり927銘柄、値下がり563銘柄、売買代金は7兆314億円だった。23日は天皇誕生日で東京市場は休場となる。",
         "指数は半導体に引きずられたが、値上がり銘柄が6割近くを占め、中身は自動車・不動産への循環買いだった。"),
    item(2, "為替", "finance",
         "円相場は161円台半ば、年末の持ち高調整で20銭の円高",
         "22日の東京外国為替市場で円相場は反発し、17時時点で前日の同時点より**20銭円高・ドル安**の**1ドル=161円53〜55銭**だった。年末休暇を控えた利益確定・持ち高調整の円買いが優勢となり、23日早朝には**161円66〜67銭**で推移した。ユーロは1ユーロ=172円98銭。米利上げ継続観測と日銀の追加利上げ観測が綱引きとなり、日米10年債利回り差は2.29ポイントの大きさが残る。",
         "介入警戒感は強く、161円台後半では輸出株の支えと輸入物価の押し上げが同時に進む。"),
    item(3, "金融政策", "finance",
         "日銀1.5%政策金利が定着、10年債利回りは2.710%に上昇",
         "日銀は18日の金融政策決定会合で政策金利を**1.25%から1.5%**へ引き上げた（賛成7・反対2）。1995年4月以来約31年ぶりの水準で、年3回の利上げは1989年以来37年ぶりだ。植田和男総裁は会見で「引き続き政策金利を引き上げる」と述べ、2027年も利上げを続ける姿勢を示した。22日の国債市場で新発10年債（385回債）の終値利回りは前日比0.010%高い**2.710%**だった。",
         "利上げそのものより、2.7%台の長期金利と161円台の円安が続くことが、年末の株と家計の重しになる。"),
    item(4, "自動車", "auto",
         "トヨタ3.87%高の3,573円、ホンダ4.63%高—9カ月ぶり高値圏",
         "22日の東京市場で自動車株が買われ、トヨタ自動車は前日比**133円（3.87%）高**の**3,573円**と3日続伸、午前には3,588円を付け3月5日以来約9カ月ぶりの高値を付けた。ホンダは**4.63%高**の1,933.5円、SUBARUも大幅高となり、輸送用機器業種は2%超上昇した。証券会社の目標株価引き上げと円安継続が追い風で、値下がり上位の半導体から自動車・不動産へ資金が向かった。",
         "AI関連一色だった2026年の資金が、年末にようやく出遅れの自動車・不動産へ届いた。"),
    item(5, "半導体", "chip",
         "アドバンテスト・東エレク・ディスコ軒並み安、イビデン5.28%安",
         "米下院が21日、対中半導体輸出管理を強化する法案を331対0で可決したことを受け、22日の東京市場では半導体関連株に売りが出た。アドバンテスト、東京エレクトロン、ディスコが軒並み大幅安となり、イビデンは**5.28%安**の5,636円、SCREENホールディングスも急落した。日経半導体株指数は**2.27%安**の17,485.22。一方、ソフトバンクGは一時4%超高まで買われたが引けでは2%台の下げとなった。",
         "法案は同盟国に150日以内の同等規制を求めており、装置メーカーの中国売上への警戒が先に売り込まれた。"),
    item(6, "半導体統計", "trade",
         "11月輸出は11.5%増の10兆8,296億円、電子部品・装置が牽引",
         "財務省が16日発表した11月貿易統計によると、輸出額は**10兆8,296億円**と前年同月比**11.5%増**で15カ月連続の増加となった。半導体等電子部品と半導体等製造装置が伸び、アジア向けの半導体等電子部品は48.7%増、製造装置は27.0%増だった。輸入は**12兆462億円**（27.5%増）で、原油の輸入金額が84.0%増加し、貿易収支は**1兆2,166億円**の赤字と7カ月連続の赤字だった。",
         "輸出が数量ベースでは9カ月ぶりに減る中、金額を支えたのはAI関連の価格上昇と円安だ。"),
    item(7, "エネルギー", "oil",
         "WTI 84.34ドル・ブレント93.90ドル、中東攻撃で5日続伸",
         "22日の原油市場でWTI2月物は**2.67ドル（3.27%）高**の**1バレル=84.34ドル**、ブレント2月物は**3.29ドル（3.63%）高**の**93.90ドル**で清算され、ブレントは5日続伸した。イラク・バスラ港のタンカーへの攻撃やフーシ派によるサウジのエネルギー施設攻撃が警戒を強めた。日本では11月の原油輸入金額が前年比84.0%増、輸入単価が83.0%上昇しており、電気・ガス料金の補助は12月分から再び実施されている。",
         "原油高は貿易赤字と電気・ガス代に直結し、日銀の物価2%目標を上振れさせる最大の外生要因になる。"),
    item(8, "予算・税制", "policy",
         "2027年度予算案は一般会計150兆円超、税収90兆円超で調整",
         "政府は月内に閣議決定する2027年度当初予算案で、一般会計の歳出総額を**150兆円超**とする方向で調整している。26年度当初予算（122.3兆円）から大幅に増え、過去最大となる見通しだ。税収も過去最高の**90兆円超**を見込み、新規国債の発行額は前年並みの**40兆円程度**に抑える。一方、18日の与党税制改正大綱は法人事業税の国税化比率を約30%から約52%に引き上げ、都の税収約4,800億円を地方へ再配分する。",
         "積極財政と市場の信認のバランスが、2.7%台の長期金利が示す最大の論点だ。"),
    item(9, "物価・雇用", "percent",
         "11月コアCPI 2.6%、電気代10.2%上昇—米類は33.1%下落",
         "総務省が18日発表した11月の全国消費者物価指数は、生鮮食品を除く総合が前年同月比**2.6%上昇**（10月2.2%）だった。電気・ガス代の補助終了で電気代が10.2%、都市ガス代が11.7%上昇し、エネルギーは7.7%上昇。コアコアは2.2%、総合は2.5%だった。米類は33.1%下落し、1971年1月以降で最大の下げ幅となった。政府の12月月例経済報告は企業の業況判断を「改善の動きがみられる」に引き上げた。",
         "補助終了でエネルギーが押し上げた2.6%は、日銀が1月の追加利上げを判断する出発点になる。"),
    item(10, "中国", "policy",
         "中国商務省が米輸出規制に反発、対中輸出は8.8%増と下げ止まらず",
         "中国商務省は22日、米議会が対中先端半導体の輸出規制を強化する「輸出管理近代化法案」を可決したことに対し「国際ルールを無視しており悪質だ」と反発し、対抗措置を示唆する談話を発表した。日本などの装置供給国にも米国と同水準の規制導入を求めており、東京市場の半導体株の重しとなった。財務省の11月貿易統計では対中輸出は**8.8%増**、輸入は12.7%増で、対中貿易赤字は9,438億円と68カ月連続の赤字だった。",
         "中国の反発は同盟国にも及び、日本企業の対中事業計画は「米ルールの150日」を見据えたものになる。"),
    item(11, "市場", "percent",
         "1人当たりGDP、日本3万6,414ドル・韓国3万6,408ドル—6ドル差で逆転",
         "内閣府が22日発表した2025年の国民経済計算年次推計によると、日本の1人当たり名目GDPは**3万6,414ドル**でOECD加盟38カ国中**23位**、韓国は**3万6,408ドル**で24位だった。わずか**6ドル**差で日本が3年ぶりに韓国を上回った。名目GDPは4兆4,909億ドルで米国・中国・ドイツに次ぐ4位を維持した。2025年の平均為替レートは149.7円で前年（151.5円）より円高に振れ、ウォン安が重なったことが順位を入れ替えた。",
         "IMF推計では韓国が日本を上回っており、為替で1円動くだけで順位が入れ替わる差であることは前提に置くべきだ。"),
    item(12, "日程", "percent",
         "23日は東京休場、夜に米11月PCEと7—9月期GDP確報",
         "12月23日は天皇誕生日で東京市場が休場になる。海外は米国で、日本時間22時30分に**11月PCE物価指数**と**7—9月期GDP確報値**（予想4.3%）、耐久財受注、新規失業保険申請が発表される。11月の米消費者信頼感指数は日本時間23日0時に発表され、前月から10.2ポイント低下の92.2まで落ち込んだ。国内では11月訪日外客数が362万3,300人（3.0%増）と11月として過去最高を更新し、韓国が累計1,000万人を初めて超えた。",
         "東京が休む間に発表される米11月PCEは、24日朝の東京で最初に反映され、1月の日銀・米連邦の両方を左右する。"),
]

ja = {
    "aria": "2026年12月23日 全産業デイリー12選",
    "title": "半導体輸出管理が生んだ2.21%安、5,173円と50兆ウォンの朝——12月23日 産業12選",
    "subtitle": "米下院の対中半導体輸出管理法案の可決を受け、韓国KOSPIは2.21%安の5,173.41、コスダックは1.97%安の744.27となった。外国人は13営業日連続で売り越す一方、韓国政府は2027年成長率3.9%と3大民生プロジェクト50兆ウォンを発表。米国はS&P500が0.42%安の7,318.07、10年債5.011%、WTIは3.27%高の84.34ドルで、今夜の米11月PCEを待つ。",
    "dateLabel": "26/12/23（水）",
    "badges": ["全産業", "水曜・寄り付き前", "12/22終値 · 2027年成長率3.9% · 23日米PCE"],
    "indicators": [
        {"label": "日経平均", "value": "61,013.60", "delta": "-0.69%", "sub": "12/22大引け"},
        {"label": "TOPIX", "value": "3,921.51", "delta": "+0.30%", "sub": "12/22大引け"},
        {"label": "ドル円", "value": "161.66", "delta": "+0.14円", "sub": "12/23 6:59"},
        {"label": "日本10年債", "value": "2.710%", "delta": "+0.010%", "sub": "12/22大引け"},
        {"label": "WTI", "value": "84.34", "delta": "+3.27%", "sub": "2月物 12/22"},
    ],
    "stripNote": [
        "12月23日07:15（韓国時間）時点 — 韓国・中国は寄り付き前、日本は天皇誕生日で休場、米国は12月22日（火）の取引を韓国時間12月23日06:00に終了。水準は12月22日の終値・清算値、騰落率は22日単日",
        "ドル円は東京17時161円53〜55銭、23日6:59に161円66〜67銭。米11月PCEと7—9月期GDP確報は日本時間23日22時30分に発表される",
    ],
    "flowLabel": "今日の流れ",
    "flow": "12月23日（水）07:15、ソウルと上海は寄り付き前、東京は天皇誕生日で休場、ニューヨークは22日の取引を終えた。米下院の331対0の輸出管理法案可決で半導体が売られ、韓国KOSPIは**5,173.41（-2.21%）**、コスダックは**744.27（-1.97%）**、日経平均も**6万1,013.60円（-0.69%）**と4日ぶりに反落した。米国は**S&P500 7,318.07（-0.42%）**で4日続伸を止め、**ナスダック24,745.98（-1.08%）**、**SOX 9,662.63（-4.57%）**が下落し、**10年債5.011%**は5%台に残った。一方、原油は**WTI 84.34ドル（+3.27%）・ブレント93.90ドル（+3.63%）**と5日続伸し、上海総合は**3,603.06（-0.59%）**で4,400銘柄が下げた。今夜の米11月PCEと7—9月期GDP確報、午前10時の韓国公的機関移転計画、韓国国会の法案採決が次の方向を決める。",
    "side": [
        "データ：2026年12月22日の終値・清算値 — 東京証券取引所、韓国取引所、上海・深圳証券取引所、ニューヨーク市場、米財務省、ICE/NYMEX",
        "12月23日07:15（韓国時間）作成。韓国・中国は寄り付き前、日本は天皇誕生日で休場、米国は12月22日の取引を韓国時間23日06:00に終了",
        "出典：日本銀行、総務省、財務省、内閣府、日本政府観光局、日本経済新聞、NHK、朝日新聞、時事通信、ロイター、ブルームバーグ、AP、CNBC、新華社、中国商務省、韓国関税庁・企画財政部・気候エネルギー環境部",
        "今日：韓国時間10:00 韓国第2次公的機関地方移転計画 · 午後 韓国国会の法案採決 · 22:30 米11月PCE・7—9月期GDP確報・耐久財受注・新規失業保険申請 / 24日0:00 米11月新築住宅販売・06:00 韓国銀行12月消費者心理指数 / 24日 クリスマスイブ（米国市場は早期取引終了） / 25日 韓国・米国・日本・香港休場",
    ],
}

ko["items"] = ko_items
en["items"] = en_items
zh["items"] = zh_items
ja["items"] = ja_items

cardnews = {
    "date": DATE,
    "updatedAt": "2026-12-23T07:15:00+09:00",
    "note": "4개 언어 카드는 국가별로 다른 기사를 씁니다(단순 번역 금지). 지표는 2026-12-22(화) 종가·정산가이며 12월 23일(수) 07:15 기준 한국·중국은 개장 전, 일본은 천황탄생일로 휴장, 미국은 12월 22일 장을 한국시간 12월 23일 06:00에 마감했습니다.",
    "langs": {"ko": ko, "en": en, "zh": zh, "ja": ja},
}

for L in ("ko", "en", "zh", "ja"):
    assert len(cardnews["langs"][L]["items"]) == 12, L
    assert len(cardnews["langs"][L]["indicators"]) == 5, L
    for it in cardnews["langs"][L]["items"]:
        if L != "ko":
            import re
            assert not re.search(r"[\uac00-\ud7a3]", it["title"] + it["body"] + it["take"]), (L, it["n"])

out = os.path.join(ROOT, "_cardnews_1223.json")
json.dump(cardnews, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
