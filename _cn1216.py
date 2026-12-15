#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 산업 데일리 12선 — 카드뉴스 데이터 생성."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))

ko = {
    "aria": "2026년 12월 16일 전체 산업 데일리 12선",
    "title": "전체 산업으로 본 경제·산업 데일리 12선",
    "subtitle": "5,010선에서 멈춘 낙폭, 8거래일째 팔린 10조5,528억 원",
    "dateLabel": "26/12/16 (수)",
    "badges": ["전체산업", "개장 전", "16일 미 소매판매, 18일 日銀"],
    "indicators": [
        {"label": "코스피", "value": "5,010.04", "delta": "-2.36%", "sub": "12/15 종가"},
        {"label": "코스닥", "value": "740.52", "delta": "+0.86%", "sub": "12/15 종가"},
        {"label": "원/달러", "value": "1,344.40", "delta": "+22.10원", "sub": "12/15 주간 종가"},
        {"label": "S&P 500", "value": "6,893.46", "delta": "-1.30%", "sub": "12/15 뉴욕"},
        {"label": "WTI", "value": "76.08", "delta": "-1.86%", "sub": "1월물 12/15"},
    ],
    "stripNote": [
        "12/16(수) 07:15 기준 — 한국·중국·일본은 개장 전이고, 미국은 12/15(화) 장을 마감(한국시간 12/16 06:00)했습니다",
        "지표는 직전 거래일인 2026-12-15 종가·정산가입니다. 두바이유는 오피넷 최신 공시를 확인하지 못해 WTI로 구성했습니다",
    ],
    "items": [
        {
            "n": 1, "cat": "증시", "kind": "finance",
            "title": "코스피 5,010.04, 장중 4,899.99까지 밀린 뒤 5,000선을 지켰다",
            "body": "12월 15일 코스피는 **121.20포인트(2.36%)** 내린 **5,010.04**로 마감했다. 5,105.12로 출발해 오후 1시 30분께 **4,899.99(-4.51%)**까지 밀렸다가 저점 대비 110.05포인트 반등했다. 외국인은 **2조8,029억 원**을 순매도해 8거래일 연속 팔았고 누적 순매도는 **10조5,528억 원**이다. 개인 1조6,905억 원과 기관 3,015억 원, 자사주 매입이 잡히는 기타법인 8,103억 원이 받아냈다.",
            "take": "5,000선은 지켰지만 지수를 떠받친 것이 개인과 자사주라면, 다음 하루의 방어선은 아직 비어 있다.",
        },
        {
            "n": 2, "cat": "증시", "kind": "bar",
            "title": "코스닥 740.52, -2.48% 저점에서 상승 전환해 0.86% 올랐다",
            "body": "코스닥은 **6.35포인트(0.86%)** 오른 **740.52**로 마감했다. 장중 **2.48% 내린 715.98**까지 밀렸다가 오후 들어 로봇·바이오·장비주 매수로 방향을 바꿨다. 이날 코스피·코스닥 2,665종목 가운데 오른 종목은 992개, 내린 종목은 1,555개였다.",
            "take": "지수보다 종목이 먼저 돌아섰고, 자금은 반도체 대신 로봇과 바이오를 골랐다.",
        },
        {
            "n": 3, "cat": "환율", "kind": "finance",
            "title": "원/달러 1,344.40, 하루 22.10원 급등…달러지수는 106을 넘었다",
            "body": "원/달러 환율은 15일 주간 거래를 전일 종가(1,322.30원)보다 **22.10원(1.67%)** 오른 **1,344.40원**에 마쳤다. 11월 23일(1,345.90원) 이후 3주 만의 최고 수준이고, 장중 1,345.00원까지 올랐다. 달러지수는 **106.014**로 2025년 3월 이후 처음 106을 웃돌았고 엔/달러도 161.886엔으로 올랐다.",
            "take": "외국인 주식 매도 대금이 달러 수요로 바뀐 결과이고, 원화 약세는 다음 달 수입 원가로 넘어간다.",
        },
        {
            "n": 4, "cat": "반도체", "kind": "chip",
            "title": "삼성전자 -2.17%·SK하이닉스 -3.02%, 시총 1,000조 원도 장중 붕괴",
            "body": "삼성전자는 **2.17% 내린 17만1,700원**, SK하이닉스는 **3.02% 내린 115만5,000원**에 마감했다. 삼성전자는 장중 **16만9,400원**까지 밀리며 시가총액이 **990조3,596억 원**으로 내려갔다가 종가 기준 **1,003조8,060억 원**을 회복했다. 외국인은 SK하이닉스 **8,504억 원**, 삼성전자 **7,881억 원**을 순매도해 매도 상위 1·2위에 올렸다.",
            "take": "두 종목에서만 1조6,385억 원이 빠졌고, 전기·전자 업종 외국인 순매도는 1조8,994억 원이었다.",
        },
        {
            "n": 5, "cat": "수급", "kind": "bar",
            "title": "SK하이닉스 20조 원 자사주, 19조1,000억 원을 사고 9,000억 원을 남겼다",
            "body": "10월 말 결의된 **20조 원** 자사주 매입은 15일까지 약 **19조1,000억 원**을 집행해 남은 금액이 9,000억 원 수준이다. 당초 내년 1월 28일까지였으나 금융당국이 지난달 일일 취득 한도를 완화하면서 1~2일 안에 끝날 수 있다. 같은 날 MSCI 한국 ETF(EWY)는 분배락을 맞았고, 올해 분배금은 **16.08달러**로 지난해(2.04달러)의 8배였다.",
            "take": "고정 매수 주체가 사라지는 날, 지수를 받칠 다음 수급은 개인과 연기금 몫으로 남는다.",
        },
        {
            "n": 6, "cat": "해외증시", "kind": "bar",
            "title": "다우 -786.04, 올해 상승분을 다 토해낸 뉴욕",
            "body": "15일 다우는 **786.04포인트(1.62%)** 내린 **47,713.51**, S&P500은 **91.12포인트(1.30%)** 내린 **6,893.46**, 나스닥은 **202.32포인트(0.87%)** 내린 **23,106.43**으로 마감했다. 다우와 나스닥은 연초 이후로도 각각 **0.73%**, **0.58%** 하락으로 돌아섰다. S&P500은 11개 업종이 모두 내렸고 12월 들어 **6.1%** 빠졌다.",
            "take": "지수 503개 종목 중 오른 것이 77개였고, 장을 저가에 마감했다는 점이 낙폭보다 무겁다.",
        },
        {
            "n": 7, "cat": "금리", "kind": "percent",
            "title": "근원 PPI 0.4%, 1월 인상 확률 85%…한은 총재도 같은 말을 했다",
            "body": "미국 11월 생산자물가는 전월 대비 **0.1% 하락**했고 전년 대비로는 **5.7%**(10월 6.3%) 올랐다. 다만 식품·에너지를 뺀 근원은 **0.4%** 올라 예상(0.2%)의 두 배였고, 에너지가 6.8% 빠진 것이 물가 하락의 전부였다. 윌리엄스 뉴욕 연은 총재는 \"추가 긴축이 필요할 것\"이라고 했고 CME 페드워치의 1월 인상 확률은 **85%**다. 같은 날 신현송 한국은행 총재는 \"물가가 2%로 수렴한다는 확신이 들 때까지 대응하겠다\"고 말했다.",
            "take": "두 중앙은행이 같은 방향을 보고 있어, 인하 기대는 내년 상반기로 밀렸다.",
        },
        {
            "n": 8, "cat": "AI", "kind": "ai",
            "title": "엔비디아 119.18달러, 1년 최저…코어위브 부채는 1,350억 달러",
            "body": "엔비디아는 **3.59% 내린 119.18달러**로 1년 최저를 새로 썼고 연초 이후 **36%** 빠졌다. 로이터는 중국향 AI 칩 일부 선적을 중단했다고 전했다. AI 데이터센터를 빌려주는 코어위브의 부채는 **1,350억 달러**에 이르렀고, S&P500 정보기술 업종은 고점 대비 20% 넘게 빠진 약세장에 들어갔다. 반대로 클라우드플레어는 **86억 달러** AI 컴퓨팅 계약으로 10.27% 올랐다.",
            "take": "빌려서 짓는 구조가 금리 상승과 만나면 가장 먼저 가격이 조정되고, 그 자리에 계약을 따낸 회사가 남는다.",
        },
        {
            "n": 9, "cat": "에너지", "kind": "oil",
            "title": "WTI 76.08달러, 8월 초 이후 가장 낮은 종가",
            "body": "1월물 WTI는 **1.44달러(1.86%)** 내린 **76.08달러**, 2월물 브렌트는 **1.61달러(1.90%)** 내린 **83.17달러**로 마감해 두 유종 모두 8월 초 이후 최저를 기록했다. 2027년 공급 과잉 전망이 호르무즈 해협 리스크를 눌렀다. 미국 휘발유 소매가는 3월 초 이후 가장 낮은 수준으로 내려왔다.",
            "take": "유가 하락은 물가 계산에는 도움이 되고, 정유·에너지 업종에는 그대로 이익 감소다.",
        },
        {
            "n": 10, "cat": "부동산", "kind": "property",
            "title": "표준주택 공시가 2.83%, 서울은 5.45%…보유세 상위 10채는 48% 는다",
            "body": "국토교통부는 2027년 기준 표준주택 공시가격안이 전국 평균 **2.83%**, 표준지가 **3.64%** 올랐다고 밝혔다. 2022년(7.34%) 이후 5년 만에 가장 큰 폭이다. 서울은 표준주택 **5.45%**, 표준지 **5.37%**로 전국에서 가장 높았고, 시세반영률은 표준주택 53.6%·표준지 65.5%로 5년 연속 동결됐다. 종부세 개편이 겹치면서 공시가 상위 10채의 보유세는 **47~48%** 늘어나는 것으로 추산됐다.",
            "take": "현실화율을 묶어둔 채 시세만 반영한 결과가 고가 주택에 몰려 있고, 16일부터 열람이 시작된다.",
        },
        {
            "n": 11, "cat": "반도체", "kind": "wafer",
            "title": "SK하이닉스, 미야기현에 후공정 공장…한국 반도체 기업 첫 일본 생산거점",
            "body": "니혼게이자이신문은 SK하이닉스가 일본 미야기현에 반도체 후공정(패키징·검사) 공장을 신설하기 위해 양국 정부와 조율 중이며 내년 중 계획을 발표할 방침이라고 15일 보도했다. 투자 규모는 **수천억 엔**으로 전해졌다. 후보지는 오히라촌 제2센다이 북부 중핵공업단지로 **약 30만㎡** 부지가 준비돼 있다. SK하이닉스는 \"확정된 사항은 없다\"고 밝혔다.",
            "take": "전공정 대신 후공정을 먼저 옮기는 이유는 수출통제와 국가핵심기술 심사를 피해 가는 데 있다.",
        },
        {
            "n": 12, "cat": "투자", "kind": "factory",
            "title": "LG이노텍 3조 원, HD현대일렉 5,919억 원…AI 설비 투자가 같은 날 나왔다",
            "body": "LG이노텍은 FC-BGA 기판 국내 신공장 **1조492억 원**, 베트남 설비 **1조2,194억 원**, 기존 설비 고도화 **7,000억 원**을 합쳐 **3조 원** 규모 투자를 15일 공시했다. HD현대일렉트릭은 울산 전력변압기 신공장 2,655억 원과 발전기 신공장 2,147억 원 등 국내외에 **5,919억 원**을 투자한다고 밝혔다. 두 회사 모두 AI 서버와 전력망 수요를 근거로 제시했다.",
            "take": "반도체 주가가 흔들리는 날에도 설비 발주는 계속 나오고, 그 차이가 내년 실적을 가른다.",
        },
    ],
    "flowLabel": "오늘의 흐름",
    "flow": "12월 16일 네 시장에 걸린 재료는 하나로 모인다 — AI에 들어간 돈의 값이다. 미국에서는 근원 생산자물가가 0.4% 올라 1월 인상 확률이 85%로 뛰었고, 그 금리가 엔비디아를 1년 최저로 밀어냈다. 한국에서는 외국인이 8거래일째 2조8,029억 원을 팔아 코스피를 장중 4,899.99까지 끌어내렸고, 원/달러는 1,344.40원으로 3주 만의 최고를 기록했다. 일본에서는 18일 금리 인상이 예고된 은행주가 고점 대비 21.5% 빠져 약세장에 들어갔고, 중국은 소매판매 0.5%·투자 -8.9%를 확인하면서도 반도체와 로봇으로 자금이 몰려 지수가 갈렸다. 네 시장 모두 지수보다 업종과 수급이 먼저 움직였고, 16일 밤 미국 소매판매와 17일 마이크론 실적이 그 다음 갈림길이다.",
    "side": [
        "지표: 2026-12-15(화) 종가·정산가 — 한국거래소, 서울 외환시장, 미국 재무부·뉴욕 채권시장, ICE/NYMEX",
        "12월 16일 07:15 기준이며 한국·중국·일본은 개장 전, 미국은 12월 15일 장을 마감(한국시간 12월 16일 06:00)했습니다. 두바이유는 오피넷 최신 공시를 확인하지 못해 WTI로 구성했습니다",
        "출처: 한국거래소·국토교통부·한국은행, 연합뉴스·한국경제·조선비즈·이데일리·머니투데이, Reuters·CNBC·AP·MarketWatch, 니혼게이자이·요미우리, 국가통계국·차이신·澎湃新闻",
    ],
}

en = {
    "aria": "Industry Daily 12 for December 16, 2026",
    "title": "The full industry picture in 12 cards",
    "subtitle": "Wall Street gave back its 2026 gain while 4.4% core PPI put a January hike at 85%",
    "dateLabel": "Dec 16, 2026 (Wed)",
    "badges": ["All industries", "Pre-market", "Retail sales today, BOJ Friday"],
    "indicators": [
        {"label": "S&P 500", "value": "6,893.46", "delta": "-1.30%", "sub": "Dec 15 close"},
        {"label": "Nasdaq", "value": "23,106.43", "delta": "-0.87%", "sub": "Dec 15 close"},
        {"label": "Dow", "value": "47,713.51", "delta": "-1.62%", "sub": "Dec 15 close"},
        {"label": "US 10Y", "value": "4.84%", "delta": "-2bp", "sub": "Dec 15 close"},
        {"label": "VIX", "value": "25.28", "delta": "+2.7%", "sub": "Dec 15 close"},
    ],
    "stripNote": [
        "As of 07:15 KST on Dec 16 — Seoul, Shanghai and Tokyo have not opened; the US closed its Dec 15 session at 06:00 KST on Dec 16",
        "All figures are Dec 15, 2026 closes and settlements. Dubai crude was not available from the latest published source, so the strip uses WTI",
    ],
    "items": [
        {
            "n": 1, "cat": "Equities", "kind": "bar",
            "title": "The S&P 500 closed at its low, down 1.3%, with 426 of 503 stocks falling",
            "body": "The S&P 500 fell **91.12 points (1.30%)** to **6,893.46** on Dec 15 and settled at the session low. The Nasdaq Composite lost **202.32 points (0.87%)** to **23,106.43** and the Dow dropped **786.04 points (1.62%)** to **47,713.51**. Breadth inside the index was **77 advancers to 426 decliners**, and all 11 sectors fell, led by energy at **-2.26%**.",
            "take": "A close on the low with nine stocks down for every one up is a de-risking tape, not a rotation.",
        },
        {
            "n": 2, "cat": "Equities", "kind": "bar",
            "title": "The Dow and the Nasdaq are both negative for 2026 again",
            "body": "The Dow's 1.62% decline left it **0.73%** below its 2025 close, the first negative year-to-date reading since April 10. The Nasdaq is **0.58%** lower for the year. The S&P 500 is still up **0.70%** but sits **11.8%** below its Oct 6 high and **8.84%** lower over the past month.",
            "take": "Two of the three main indexes erased the whole year in nine sessions, and the third is one bad day from joining them.",
        },
        {
            "n": 3, "cat": "Markets", "kind": "percent",
            "title": "A fourth straight monthly decline would be the first September-to-December slide since 1941",
            "body": "The S&P 500 is down **6.1%** in December after falling in September, October and November. A fourth consecutive monthly decline would mark the first time the index fell in the final four months of a year since **1941**, according to Reuters. Traders on Kalshi cut the odds that the S&P ends 2026 higher by 8 points to **66%**.",
            "take": "Streaks this long are usually made by the discount rate rather than by earnings, which is why the Fed calendar matters more than the holiday calendar.",
        },
        {
            "n": 4, "cat": "Economy", "kind": "percent",
            "title": "Core PPI rose 0.4%, double the forecast, while the headline fell",
            "body": "November producer prices fell **0.1%** month over month, in line with forecasts, and the annual rate eased to **5.7%** from 6.3%. Core PPI, excluding food and energy, rose **0.4%** against an expected 0.2%. Energy prices dropped **6.8%** and services rose 0.5%, which is why the report read as hot despite the decline in the headline number.",
            "take": "All of the relief came from energy, and energy is the component now falling fastest.",
        },
        {
            "n": 5, "cat": "Fed", "kind": "finance",
            "title": "Fed funds sit at 4.00-4.25% and traders put an 85% chance on a January hike",
            "body": "The Fed has raised rates twice since September and now targets **4.00% to 4.25%**. New York Fed President John Williams said on Dec 15 that \"some further tightening\" will likely be needed next year to return inflation to target. CME FedWatch shows an **85%** probability of a quarter-point move in January; Kalshi traders price it at **79%**. Goldman's Jan Hatzius has reportedly cut his US growth forecast.",
            "take": "The debate has stopped being whether the Fed hikes again and started being how far it goes without breaking something.",
        },
        {
            "n": 6, "cat": "Rates", "kind": "finance",
            "title": "The 10-year fell to 4.84% on a safety bid, its fifth straight decline",
            "body": "The 10-year Treasury yield fell about **2 basis points to 4.838%**, its fifth consecutive session of declines, and is down **32 basis points** over the past month. The 2-year dropped **4.4 basis points to 4.689%** and the 30-year was unchanged at **5.241%**. Yields fell in the same session that core inflation surprised higher, because money went into bonds as equities sold off.",
            "take": "Yields falling while inflation runs hot is the market pricing slower growth, not easier policy.",
        },
        {
            "n": 7, "cat": "AI", "kind": "ai",
            "title": "Nvidia fell 3.6% to a one-year low of $119.18 and is down 36% this year",
            "body": "Nvidia dropped **3.59%** to **$119.18**, a one-year low, after Reuters reported the company was suspending some AI chip shipments to China. The stock is down **36%** year to date and Barron's removed it from its stock picks. The S&P 500 information technology sector is in a bear market, more than **20%** below its recent high.",
            "take": "The company that built the trade is now the single largest source of index losses.",
        },
        {
            "n": 8, "cat": "AI finance", "kind": "ai",
            "title": "CoreWeave's debt is nearing $135 billion as the AI build-out moves into credit",
            "body": "CoreWeave, which rents AI computing capacity to model builders including OpenAI and SpaceX, now carries debt approaching **$135 billion**. Oracle's fiscal second-quarter revenue rose **38%** to **$22.1 billion**, but remaining performance obligations fell **4%** quarter over quarter to **$638 billion** and free cash flow was negative **$24.4 billion**.",
            "take": "The question has moved from who sells the chips to who can finance the buildings, and the second question has a harder answer.",
        },
        {
            "n": 9, "cat": "Volatility", "kind": "bar",
            "title": "The VIX closed at 25.28, and two banks cut their S&P targets the same day",
            "body": "The VIX rose **2.72%** to **25.28**, what its publisher calls a stress regime, with options pricing a **±1.59%** move for the next session. JPMorgan and Jefferies both cut their S&P 500 targets on Dec 15. The index closed at its low of the day for the second session in a row, and the futures curve moved into backwardation.",
            "take": "Rising volatility into a falling market is the opposite of the dip-buying tape that carried most of 2026.",
        },
        {
            "n": 10, "cat": "Energy", "kind": "oil",
            "title": "WTI settled at $76.08, the lowest since early August, on a 2027 surplus outlook",
            "body": "January WTI fell **$1.44 (1.86%)** to **$76.08** and February Brent lost **$1.61 (1.90%)** to **$83.17**, the lowest settlements since early August. Forecasts of a 2027 supply surplus outweighed shipping risk around the Strait of Hormuz, where flows have held up. US retail gasoline prices are at their lowest since early March.",
            "take": "Cheaper crude improves the inflation arithmetic and subtracts directly from the energy sector, which was the day's worst performer.",
        },
        {
            "n": 11, "cat": "Calendar", "kind": "policy",
            "title": "Retail sales land today, then Micron, the ECB, the Bank of England and the BOJ in 48 hours",
            "body": "November retail sales are due at **08:30 ET on Dec 16** with consensus at **0.0%** month over month and core at **-0.1%**. Micron reports on Dec 17 against its own guidance of **$61.5 billion** in revenue and **$38.15** in adjusted EPS. The ECB is expected to lift its deposit rate to **2.75%** and the Bank of England to **4.25%** on Dec 17, and the Bank of Japan decides on Dec 18 with a move to **1.50%** from 1.25% expected.",
            "take": "Four central banks and one memory maker will settle whether December was about rates or about AI demand.",
        },
        {
            "n": 12, "cat": "Trade", "kind": "trade",
            "title": "The G20 ended with a 'Doral Declaration' and two bilateral deals",
            "body": "The G20 summit in Miami closed on Dec 15 with a declaration that places **AI and energy policy under national sovereignty**, and the UK took over the chair. The US signed a deal with Vietnam under which Hanoi removes tariffs on American goods and buys **$2.6 billion** of US farm products plus Boeing aircraft. A separate India framework is valued at \"at least **$500 billion**\", with Indian exports facing a **17%** US tariff plus 2% to 5% most-favoured-nation duties.",
            "take": "The AI sovereignty language matters more for chip supply chains than the tariff numbers, which are not final until early 2027.",
        },
    ],
    "flowLabel": "Today's thread",
    "flow": "The four markets are priced off one question on Dec 16: what the money spent on AI now costs. In the US, core producer prices at 0.4% pushed the odds of a January hike to 85% and that rate took Nvidia to a one-year low, while bonds rallied as stocks fell. In Korea, foreigners sold a net 2.8 trillion won for an eighth session and the won closed at 1,344.40 per dollar, a three-week low for the currency, as the KOSPI held 5,010. In Japan, bank stocks that were supposed to benefit from a hike entered a bear market, down 21.5% from their September high, and in China retail sales at 0.5% and investment at -8.9% split the index between chips and consumption. Everywhere the sector and the flow moved before the index did, and US retail sales on Dec 16 plus Micron on Dec 17 decide the next leg.",
    "side": [
        "Data: Dec 15, 2026 closes and settlements — NYSE/Nasdaq, US Treasury, ICE/NYMEX, Cboe",
        "As of 07:15 KST on Dec 16, Asian markets have not opened and the US closed at 06:00 KST. Dubai crude was unavailable, so the strip uses WTI",
        "Sources: CNBC, Reuters, AP, MarketWatch, US Bureau of Labor Statistics, US Treasury, CME FedWatch, Kalshi, Nikkei, Yonhap, Korea Exchange",
    ],
}

zh = {
    "aria": "2026年12月16日全产业经济与产业日报12条",
    "title": "从全产业看经济与产业日报12条",
    "subtitle": "核心PPI 0.4%把1月加息概率推到85%，道指与纳指回吐全年涨幅",
    "dateLabel": "26/12/16（周三）",
    "badges": ["全产业", "开盘前", "16日美国零售，18日日本央行"],
    "indicators": [
        {"label": "上证指数", "value": "3,627.56", "delta": "-0.14%", "sub": "12/15收盘"},
        {"label": "深证成指", "value": "10,771.87", "delta": "+0.21%", "sub": "12/15收盘"},
        {"label": "创业板指", "value": "2,329.16", "delta": "+0.28%", "sub": "12/15收盘"},
        {"label": "人民币中间价", "value": "6.7066", "delta": "调贬9点", "sub": "12/15"},
        {"label": "沪深成交", "value": "1.36万亿", "delta": "-1,385亿", "sub": "12/15"},
    ],
    "stripNote": [
        "12月16日07:15（韩国时间）— 沪深尚未开盘，美股已于12月15日收盘（韩国时间12月16日06:00）",
        "指标均为2026年12月15日收盘价与结算价。迪拜原油未能确认最新公布值，指标带以WTI替代",
    ],
    "items": [
        {
            "n": 1, "cat": "股市", "kind": "bar",
            "title": "上证微跌0.14%，科创50逆势涨0.80%",
            "body": "12月15日上证指数收跌**5.02点（0.14%）**报**3,627.56点**，深证成指涨**22.99点（0.21%）**报**10,771.87点**，创业板指涨**6.52点（0.28%）**报**2,329.16点**。科创50涨**0.80%**报1,343.80点，沪深300跌0.17%报3,991.33点。全市场成交额**1.3605万亿元**，比上一交易日减少1,385亿元，超过3,200只个股下跌。",
            "take": "指数几乎没动，钱却从消费板块换到了半导体和机器人。",
        },
        {
            "n": 2, "cat": "消费", "kind": "retail",
            "title": "11月社零增长0.5%，汽车是最大拖累",
            "body": "11月社会消费品零售总额**4.4096万亿元**，同比增长**0.5%**，低于市场预期；1—11月累计**46.056万亿元**，增长**1.0%**。其中商品零售额3.7991万亿元增长0.4%，餐饮收入6,105亿元增长0.8%。国家统计局表示，商品零售增速回落主要受汽车等大宗耐用消费品拉动减弱影响，以旧换新带来的需求正在透支。",
            "take": "服务消费比商品更稳，耐用品的好转要先等置换周期走完。",
        },
        {
            "n": 3, "cat": "工业", "kind": "factory",
            "title": "11月工业增加值增长4.6%，工业机器人产量涨17.2%",
            "body": "11月规模以上工业增加值同比增长**4.6%**，比上月放缓，略低于预期；1—11月累计增长**5.2%**。结构上高技术制造支撑明显：工业机器人产量同比增长**17.2%**，3D打印设备增长**75.3%**，锂离子电池增长**27.7%**，工业企业出口交货值维持高位。",
            "take": "总量在放缓，增量几乎全部来自设备和新产品，这也是机器人板块当天走强的原因。",
        },
        {
            "n": 4, "cat": "投资", "kind": "percent",
            "title": "1—11月固定资产投资下降8.9%，房地产开发投资降22.1%",
            "body": "1—11月全国固定资产投资（不含农户）**39.5107万亿元**，同比下降**8.9%**；扣除房地产开发后下降6.0%。分领域看，基础设施投资下降**6.0%**，制造业投资下降**3.7%**，房地产开发投资下降**22.1%**。11月单月固定资产投资环比下降0.57%。",
            "take": "中央项目还在投，地方配套的资金缺口是这条曲线的主因。",
        },
        {
            "n": 5, "cat": "房地产", "kind": "property",
            "title": "一线城市新房价格同比35个月来首次转正",
            "body": "11月70个大中城市中，一线城市新建商品住宅价格同比由降转涨，上涨**0.4%**，为连续35个月下跌后的首次转正；二手住宅同比上涨**0.5%**，结束连续41个月下跌。上海新房同比涨**3.1%**、二手涨**3.3%**，四项指标均居70城首位；深圳二手同比涨**0.4%**，是第二个转正的一线城市。北京新房、二手同比分别下跌2.3%和0.6%。",
            "take": "转正是真的，但只发生在上海和深圳，北京和广州仍在筑底。",
        },
        {
            "n": 6, "cat": "货币", "kind": "finance",
            "title": "人民币中间价6.7066，11月社融同比少增8,915亿元",
            "body": "12月15日人民币对美元中间价报**6.7066**，比上一交易日调贬9个基点。11月社会融资规模同比少增**8,915亿元**，结构上人民币贷款好于市场预期，但住户贷款连续两个月收缩。中央财办表示将研究合理调降中央项目地方配套比例，减轻地方筹资压力。",
            "take": "政府债和信贷之外，居民端还在还债而不是借钱，这才是社融少增的实质。",
        },
        {
            "n": 7, "cat": "税制", "kind": "policy",
            "title": "消费税改革落地，2027年起汽车等5类商品改在零售环节征收",
            "body": "自**2027年1月1日**起，小汽车、摩托车、游艇、其他贵重首饰和珠宝玉石、烟花爆竹**5个品目**的消费税征收环节后移至零售端，部分品目税率同步调整。改革初期收入仍归中央，稳定运行后再研究下划地方，以适当增加地方自主财力。",
            "take": "税源跟着消费地走，对生产大省和消费大省的财政是两种结果。",
        },
        {
            "n": 8, "cat": "资本市场", "kind": "finance",
            "title": "证监会提出加力发挥“国家队”稳市作用",
            "body": "证监会党委在传达中央经济工作会议精神时提出，支持中央汇金公司发挥类“平准基金”功能，用好用足两项结构性货币政策工具。9月以来沪市ETF累计净流入**8,411亿元**，其中股票ETF净流入**6,799亿元**；华泰柏瑞沪深300ETF单只净流入**1,490亿元**，易方达沪深300ETF净流入887亿元。",
            "take": "稳市的钱已经进场，接下来要看保险和居民资金是否跟上。",
        },
        {
            "n": 9, "cat": "出口管制", "kind": "trade",
            "title": "商务部解除一德企出口管制，美方新增量子与半导体4类物项管制",
            "body": "12月15日商务部解除对德国辛德豪瑟材料公司的出口管制，该公司生产半导体精密光学制造所需的上游材料，高度依赖中国的稀土和关键矿产供应。同一天，美国新增量子与半导体领域**四类物项**出口管制，适用全球出口许可要求，商务部称美方滥用出口管制措施。",
            "take": "管制已经打到上游材料，谁掌握中间品谁就有筹码。",
        },
        {
            "n": 10, "cat": "制造", "kind": "plane",
            "title": "C919首架空地互联客机交付东航，机队已达20架",
            "body": "中国东航12月11日接收全球首架搭载相控阵天线空地互联系统的C919客机（注册号B-65CS），近期将投入商业航班，旅客可在万米高空免费上网。该系统由东航、中国商飞、中国电科、中国卫通共同研发。东航C919机队已达**20架**，截至2026年12月累计执行商业航班超**3.5万班**，承运旅客突破**500万人次**。",
            "take": "国产大飞机的下一步不是造多少架，而是航线密度和运营数据能不能撑住。",
        },
        {
            "n": 11, "cat": "贸易", "kind": "policy",
            "title": "G20在迈阿密闭幕，英国接任主席国",
            "body": "二十国集团领导人第二十一次峰会12月15日在美国迈阿密闭幕，英国接棒成为下一任轮值主席国。会议文件把人工智能与能源政策置于各国主权之下。峰会期间中美元首会面，特朗普称双方同意将关税暂停期延长至1月截止日之后，中国外交部表示将适时发布消息。",
            "take": "多边文本越写越软，真正的约束都在双边协议里。",
        },
        {
            "n": 12, "cat": "科技", "kind": "chip",
            "title": "海光发布深算四号，DeepSeek新模型同时使用英伟达与昇腾",
            "body": "海光信息发布AI芯片“深算四号”，对标英伟达B300；DeepSeek更新的Flash模型在训练算力上同时使用英伟达和华为昇腾芯片。12月15日A股半导体板块领涨，先导基电、大港股份涨停，存储芯片与光刻机方向活跃。",
            "take": "国产算力的竞争已经从“能不能做”变成“生态能不能留住开发者”。",
        },
    ],
    "flowLabel": "今日脉络",
    "flow": "12月16日亚洲三个市场面对的是同一个问题：投进人工智能的钱现在值多少。美国核心生产者价格环比涨0.4%，把1月加息概率推到85%，这个利率把英伟达压到一年新低；韩国外国人连续8个交易日净卖出2.8万亿韩元，韩元收于1美元兑1,344.40韩元，KOSPI勉强守住5,010点；日本被看作加息受益者的银行股反而进入熊市，较9月高点下跌21.5%。中国11月社零只增0.5%、固定资产投资降8.9%，但半导体和机器人吸走资金，指数因此分化。四个市场都是板块和资金先动、指数后动，16日夜间的美国零售销售和17日的美光业绩决定下一段方向。",
    "side": [
        "指标：2026年12月15日收盘价与结算价 — 上交所、深交所、中国外汇交易中心、美国财政部、ICE/NYMEX",
        "基准时间为12月16日07:15（韩国时间），沪深尚未开盘，美股已于12月15日收盘。迪拜原油未能确认，指标带以WTI替代",
        "来源：国家统计局、商务部、证监会、中国外汇交易中心、财新、澎湃新闻、第一财经、CNBC、路透、日本经济新闻",
    ],
}

ja = {
    "aria": "2026年12月16日 全産業デイリー12選",
    "title": "全産業で見る経済・産業デイリー12選",
    "subtitle": "銀行株が弱気相場入り、コアPPI 0.4%で1月利上げ確率85%",
    "dateLabel": "26/12/16（水）",
    "badges": ["全産業", "寄り前", "16日米小売売上、18日日銀"],
    "indicators": [
        {"label": "日経平均", "value": "58,198.21", "delta": "-0.83%", "sub": "12/15終値"},
        {"label": "TOPIX", "value": "3,785.84", "delta": "-0.77%", "sub": "12/15終値"},
        {"label": "ドル円", "value": "161.86", "delta": "+0.21円", "sub": "12/15 17時"},
        {"label": "米10年債", "value": "4.84%", "delta": "-2bp", "sub": "12/15"},
        {"label": "WTI", "value": "76.08", "delta": "-1.86%", "sub": "1月限 12/15"},
    ],
    "stripNote": [
        "12月16日07:15時点 — 東京・上海・ソウルは寄り前、米国は12月15日の取引を終了（日本時間12月16日06:00）",
        "指標は直前取引日である2026年12月15日の終値・清算値。ドバイ原油は最新の公表値を確認できなかったため、指標帯はWTIで構成",
    ],
    "items": [
        {
            "n": 1, "cat": "株式", "kind": "bar",
            "title": "日経平均は485円安の58,198円、下げ幅の4割はアドバンテスト1銘柄",
            "body": "12月15日の日経平均は前日比**485円35銭（0.83%）安**の**58,198円21銭**で大引けた。下落幅のうち**185円54銭（38%）**はアドバンテスト1銘柄が押し下げたもので、同社は**3.23%安**の25,725円。レーザーテックも3.18%安だった。プライムは値上がり735銘柄・値下がり737銘柄とほぼ同数で、売買代金は**6兆7,654億円**。",
            "take": "指数の下落は半導体の値がさ株が作ったもので、市場全体が売られたわけではない。",
        },
        {
            "n": 2, "cat": "銀行", "kind": "finance",
            "title": "銀行株が弱気相場入り、三菱UFJは7カ月ぶり安値の2,960.5円",
            "body": "東証33業種で銀行業が**2.14%安**と下落率1位となり、銀行業指数は**615.18**。9月28日の高値783.50から**21.5%**下落し、弱気相場の目安である2割を超えた。三菱UFJは**2.33%安**の2,960.5円で5月15日以来の安値、みずほは**2.84%安**、三井住友は1.79%安。プライム上場の銀行69銘柄のうち68銘柄が下がった。",
            "take": "利上げで買われるはずの銀行株が決定直前に崩れたのは、長期金利が下がっているからだ。",
        },
        {
            "n": 3, "cat": "金利", "kind": "finance",
            "title": "長期金利は一時2.500%、5月中旬以来の低さ",
            "body": "15日午前の国内債券市場で新発10年国債利回りは一時**2.500%**まで低下し、5月中旬以来7カ月ぶりの低水準をつけた。引け後は**2.555%**前後、取引時間の終了時点では**2.570%**（前日比+0.035）だった。日銀は17〜18日に会合を開き、政策金利を**1.50%**へ引き上げる見方が有力になっている。",
            "take": "短期金利は上がるのに長期金利が下がるねじれが、銀行の利ざやを消している。",
        },
        {
            "n": 4, "cat": "短観", "kind": "percent",
            "title": "12月短観、大企業製造業DIは+27で7四半期連続の改善",
            "body": "日銀が14日に発表した12月短観で、大企業製造業の業況判断DIは前回9月から3ポイント上昇して**プラス27**となり、7四半期連続の改善、1991年5月以来約35年半ぶりの水準となった。非製造業は**プラス36**。先行きは製造業**プラス23**、非製造業**プラス31**と、いずれも悪化を見込む。2026年度は経常利益**9.0%増**、設備投資**8.5%増**、想定為替レートは**155円36銭**。",
            "take": "足元は強いが3カ月後は全区分で悪化見通し、というのが今回の短観の形だ。",
        },
        {
            "n": 5, "cat": "為替", "kind": "finance",
            "title": "ドル円は161円台、一時162.02円で7月30日以来の円安",
            "body": "15日の東京外為市場でドル円は3日続落し、17時時点で前日同時点比**17銭円安**の**161円81〜82銭**。午後に一時**162.02円**まで上昇し、政府・日銀が円買い介入した7月30日以来約4カ月半ぶりの円安水準に接近した。米利上げ継続観測に加え、5・10日の実需のドル買いが重なった。",
            "take": "162円は介入警戒ゾーンで、上値は当局とのにらみ合いになる。",
        },
        {
            "n": 6, "cat": "半導体", "kind": "wafer",
            "title": "SKハイニックス、宮城に後工程工場　韓国半導体企業で初の日本生産拠点",
            "body": "日本経済新聞は15日、SKハイニックスが宮城県に半導体の後工程（パッケージ・検査）工場を新設する方針で、日韓両政府と調整を進めていると報じた。2027年中の計画発表を視野に入れ、投資規模は**数千億円**。候補地は大衡村の第2仙台北部中核工業団地で、**約30万㎡**の工場用地と用水・インフラが整備されている。SK側は「確定した事項はない」としている。",
            "take": "前工程ではなく後工程から移すのは、韓国政府が審査する国家核心技術を避けるためだ。",
        },
        {
            "n": 7, "cat": "税制", "kind": "policy",
            "title": "食料品の消費税率1%法案が成立、2年間の時限措置",
            "body": "食料品の消費税率を地方消費税と合わせて**1%**に引き下げる法律が12月14日の参議院本会議で可決・成立した。適用は**2年間**の時限措置となる。国会の会期は11日間延長され、規制区域内の土地所有権移転を許可制にする改正法なども成立した。",
            "take": "2年で戻る税率を前提に、外食と小売は価格表示と仕入れを作り直す必要がある。",
        },
        {
            "n": 8, "cat": "賃金", "kind": "people",
            "title": "10月の実質賃金は0.9%増、家計消費は11カ月連続で減少",
            "body": "10月の実質賃金は前年同月比**0.9%増**となった一方、家計の消費支出は実質**1.4%減**で**11カ月連続**の減少となった。物価上昇が賃金の伸びを相殺し、消費に回らない構図が続いている。",
            "take": "賃金が増えても消費が減るなら、次の焦点は可処分所得ではなく将来不安になる。",
        },
        {
            "n": 9, "cat": "金融", "kind": "finance",
            "title": "地銀が社債市場で資金調達、発行額は7倍に",
            "body": "地方銀行が社債市場で資金を集める動きが広がり、発行額は**7倍**に増えた。融資需要が強く、地方の投資家層に照準を合わせた発行が続く。預金だけでは貸出を賄えない銀行が、市場調達に軸足を移しつつある。",
            "take": "預金で貸す銀行から、市場で調達して貸す銀行へ。金利上昇局面の体力差がここに出る。",
        },
        {
            "n": 10, "cat": "中国", "kind": "percent",
            "title": "中国11月の小売売上高は0.5%増、投資は8.9%減",
            "body": "中国の11月社会消費品小売総額は前年同月比**0.5%増**と伸びが鈍く、1〜11月の固定資産投資は**8.9%減**、不動産開発投資は**22.1%減**だった。工業生産は**4.6%増**と減速した。日本の素材・機械メーカーの受注環境に直結する数字である。",
            "take": "中国の内需停滞は、日本企業には数量ではなく単価の下落として届く。",
        },
        {
            "n": 11, "cat": "市場", "kind": "bar",
            "title": "2027年の日経平均予想は7万円台回復、非AIの利益成長が軸",
            "body": "証券各社の2027年予想では、日経平均が**7万円台**を回復するとの見方が出ている。AI関連以外の企業の利益成長を前提にした予想で、AI一本足の相場から脱する姿を想定している。",
            "take": "予想の根拠がAIから非AIへ移ったこと自体が、今年の相場への反省だ。",
        },
        {
            "n": 12, "cat": "政策", "kind": "policy",
            "title": "高齢者医療の負担増、2028年以降に3段階案",
            "body": "高齢者の医療費窓口負担について、**2028年以降**に**3段階**で引き上げる案が示された。70歳到達後も窓口3割を維持する方向で調整が進んでいる。現役世代の保険料上昇を抑える設計だが、対象世帯には数年単位で効いてくる。",
            "take": "制度の変更は一度に来ない。だから家計の計画には、いつ上がるかの年表が必要になる。",
        },
    ],
    "flowLabel": "今日の流れ",
    "flow": "12月16日の四つの市場は「AIに投じた資金の値段」という一本の問いで動いている。米国ではコア生産者物価が0.4%上昇して1月利上げ確率が85%に跳ね上がり、その金利がエヌビディアを1年ぶり安値へ押し込んだ。韓国では外国人が8営業日連続で2兆8,029億ウォンを売り、KOSPIは寄り前に5,010まで下げ、ウォンは1ドル1,344.40ウォンと3週間ぶりの安値をつけた。日本では利上げの恩恵を受けるはずの銀行株が高値から21.5%下落して弱気相場入りし、中国は小売売上高0.5%・投資8.9%減を確認しながら半導体とロボットに資金が寄って指数が分かれた。いずれも指数より業種と資金が先に動いており、16日夜の米小売売上高と17日のマイクロン決算が次の分岐点になる。",
    "side": [
        "指標：2026年12月15日の終値・清算値 — 東京証券取引所、日本銀行、米国財務省、ICE/NYMEX",
        "基準は12月16日07:15（韓国時間）。東京・上海・ソウルは寄り前、米国は12月15日の取引を終了。ドバイ原油は未確認のため指標帯はWTIで構成",
        "出典：日本経済新聞、読売新聞、共同通信、日本銀行、フィスコ、韓国取引所、国家統計局、CNBC、ロイター",
    ],
}

data = {
    "date": "2026-12-16",
    "updatedAt": "2026-12-16T07:15:00+09:00",
    "note": "4개 언어 카드는 국가별로 다른 기사를 씁니다(단순 번역 금지). 지표는 2026-12-15 종가·정산가.",
    "langs": {"ko": ko, "en": en, "zh": zh, "ja": ja},
}

for L, v in data["langs"].items():
    assert len(v["items"]) == 12, (L, len(v["items"]))
    assert len(v["indicators"]) == 5, L
    nums = [i["n"] for i in v["items"]]
    assert nums == list(range(1, 13)), (L, nums)

with open(os.path.join(ROOT, "_cardnews_1216.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print("ok", {k: len(v["items"]) for k, v in data["langs"].items()})
