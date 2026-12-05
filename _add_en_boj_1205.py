#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-05 11:30 회차 — 인사이트 브리프 영문 독자 기사(BOJ 12월 인상·엔/원/위안).

영문 전용(lang=en, locales=["en"]) 기사 1편을 data/articles.json 맨 앞에 넣습니다.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(ROOT, "data", "articles.json")

ID = "boj-december-18-hike-yen-160-87-jgb-2-645"

body = """Three numbers describe Asia's currency problem this month: 160.87 yen, 2.645% and 820 won.

On 1 December the dollar traded at 160.87 yen, a four-month high, seventeen days before a Bank of Japan meeting at which a quarter-point rise to 1.5% is treated as settled. The same day the 10-year Japanese government bond yielded 2.645%. In Seoul on 3 December, 100 yen bought 820.5 won, the least in 19 years. A central bank raising rates to their highest level since 1995 has left its currency near the bottom of its range, and the arithmetic that explains why runs through Washington, Seoul and Beijing.

| Item | Value | As of |
| --- | --- | --- |
| BOJ policy rate | about 1.25% | effective 24 September 2026 |
| Swap-implied odds of a 25bp rise on 18 December | 93%, then 75-86% after Ueda's Nagoya speech | 1-3 December 2026 |
| Dollar/yen | 160.87 | 1 December 2026 |
| 10-year JGB yield | 2.645%; 2.779% average at the 3 December auction | 1-3 December 2026 |
| Japan core CPI, year on year | 2.2% | October 2026 |
| Bank of Korea policy rate | 3.25% | 26 November 2026 |
| Won per 100 yen | 820.5 | 3 December 2026 |
| Yuan per dollar, onshore | 6.6641 | 2 December 2026 |
| US 10-year Treasury yield | 4.94% | 27 November 2026 |
| Cross-border yen borrowing | 360 trillion yen, about $2.35 trillion | March 2026 |

## What does the 18 December meeting actually change?

The Bank of Japan has held its policy rate around 1.25% since 24 September, when the board voted 7-2 for a quarter-point increase — the second rise in three months and the highest level since 1995. The next meeting runs 17-18 December. Swaps implied a 93% chance of another quarter point on 1 December, then moved between 86% and about 75% after Governor Kazuo Ueda spoke in Nagoya on 30 November and clarified that he was not signalling December; Reuters reported on 4 December that a rise to 1.5% is "all but certain".

Ueda's sentence was the signal:

> "The Bank will thoroughly analyze developments in economic activity and prices as well as financial conditions and make policy decisions as appropriate at each MPM, including the next meeting."
> — Kazuo Ueda, Governor, Bank of Japan, Nagoya, 30 November 2026

The case is price, not growth. October's consumer price index rose 2.3% from a year earlier and 2.2% excluding fresh food, the Statistics Bureau said on 20 November, with electricity up 5.0% on the month and city gas 5.5% as energy subsidies lapsed. The board's median forecast puts core inflation at 2.5% for this fiscal year, with monthly readings that could exceed 3% before April. Output went the other way: gross domestic product shrank at an annualised 0.1% in July-September, private consumption fell 0.3% and net exports subtracted 0.6 point, with a revised estimate due on 8 December.

## Why is the yen at 160.87 while Japan raises rates?

Because the other central bank is raising too. The Federal Reserve has held 3.75-4.00% since 17 September and futures price a quarter-point increase on 9 December at 99%. If both move 25 basis points, the policy gap stays at 2.5 to 2.75 points, roughly where it stood all autumn. The dollar index reached a 21-month high on 3 December, up 6.8% this year, and the 10-year Treasury yielded 4.94% at the 27 November close.

Currencies price the difference, and Japan's budget widens it. Requests for the fiscal year starting in April total 143 trillion yen ($896 billion), close to pandemic levels, alongside a 370 trillion yen investment plan to 2040 and a two-year cut in the consumption tax on food from 8% to 1%, which costs about 5 trillion yen in revenue. The long end carries that supply: the Ministry of Finance sold 2 trillion yen of new 10-year bonds on 3 December at an average 2.779%, with bids 3.3 times the amount accepted.

Tokyo has also drawn a line under the currency. After the yen fell to a 40-year low near 164 per dollar in late July, Japan and the United States intervened jointly on 31 July, the first such action since 2011. On 3 December Finance Minister Satsuki Katayama met Treasury Secretary Scott Bessent by video for 25 minutes and said afterwards that both countries agree "yen undervaluation is not desirable". Traders treat 160 as the level the two governments defend.

## What does 820 won per 100 yen do to Korean exporters?

The won is the mirror image. Korea's policy rate is 3.25% after the Bank of Korea's 26 November rise, two points above Japan's, and the won closed at 1,322.7 per dollar on 4 December — firm rather than weak, because a semiconductor boom has produced a current account surplus the central bank forecasts at $500 billion this year. Against the yen that strength becomes a price cut for every Japanese competitor. The BIS real effective exchange rate puts Korea at 95.05 and Japan at 66.81 for October, a gap of 28.24 points, the widest since the series began in 1994.

The exposure is specific. The Korea International Trade Association's export similarity index with Japan is 0.45 across all goods, but 0.90 for petroleum products and 0.73 for auto parts. Korean auto parts exports fell 4.1% in January-October. The association estimates that a 10% fall in the yen cuts Korean export unit prices by 1.43%, with volume recovering 1.36% — a 0.07% net effect on total exports, and a larger one in steel, at 1.91%. November's record $121.6 billion of exports, up 100.2%, hides the split: semiconductors were $62.98 billion of it, up 264.9%, and memory chips are not sold on price against Japan.

![A shopper in a dark winter coat holds a shopping basket and compares two packages of dried noodles in a supermarket aisle, shelves blurred behind her](assets/img/articles/boj-december-18-hike-yen-160-87-jgb-2-645.jpg)

## What is Beijing doing with the same dollar?

Appreciating, deliberately slowly. The onshore yuan traded at 6.6641 per dollar on 2 December and the People's Bank of China fixed the midpoint at 6.7052 on 3 December, its strongest since July 2022, after raising banks' foreign-currency reserve requirement from 4% to 6% when the currency passed 6.65 in early November. The yuan is up about 5% against the dollar this year while the dollar index gained 6.8%, and the trade-weighted basket sits at 105.53, up 7.7%, the highest since April 2022.

That is unusual with a 352-basis-point gap between 10-year US and Chinese government yields, near September's record 361. Beijing is holding the loan prime rate at 3.00% and 3.50% and accepting appreciation to blunt trade complaints, while setting daily fixings about 400 pips weaker than Reuters' estimates to slow the move.

China's leverage over Tokyo runs through people, not prices. Travel advisories in place since November 2025 cut Chinese arrivals 44.5% in September to 430,800, and 55.5% over January-September; Chinese visitor spending fell 39.8% in the third quarter. That is a hole in Japan's exports of services which a stronger yen does not fill.

## Who pays in Tokyo?

Households, in items rather than averages. Teikoku Databank's survey of food makers found plans to raise prices on 4,144 items by April 2027, four times the number for all of 2026. Wholesale inflation ran at 7.1% in the year to October and ocean freight cost 120% more than a year earlier, BOJ data showed. Real wages rose 1.5% in August, the eighth consecutive gain, but electricity and gasoline subsidies are being scaled back from December, and the food tax cut does not begin until April.

The other bill sits with everyone who borrowed yen. Cross-border yen borrowing reached a record 360 trillion yen, about $2.35 trillion, in March, by Jefferies' analysis of BIS data — the largest build-up in three decades. The BIS's own carry-specific estimate was about 40 trillion yen in 2024, and its authors called it low. On Insight Brief's arithmetic, each quarter-point rise adds roughly 90 billion yen a year in interest on 40 trillion yen, and 900 billion if all 360 trillion repriced, which it will not. August 2024 showed the fast version: TOPIX fell 12% in a day and the VIX passed 60.

## What is the counterargument?

That this is what normal looks like, and that the market is absorbing it. A 1.5% policy rate remains 2.5 points below the Fed's, real short rates are negative, and the BOJ calls conditions accommodative. The 3 December auction drew 6.61 trillion yen of bids for 2 trillion yen of paper, with a narrower tail than November's, so buyers are still there. Two board members, Toichiro Asada and Ayano Sato, dissented in September, arguing that inflation comes from energy and subsidies rather than demand; State Street's Krishna Bhimavarapu called the third-quarter contraction "hardly a green light". And a hike is no guarantee for the yen: September's increase was read as dovish and the currency fell anyway, while investment banks' end-2027 forecasts reach 164.

## What should a reader check?

For a US reader with Japanese assets, the rate is not the question; the hedge is. An unhedged Japanese equity or bond fund gains when the yen strengthens and loses when it weakens faster than the assets rise, while a yen-hedged share class pays a hedge cost that tracks the same short-rate gap described above — so a 25-basis-point move reaches the hedged version before the unhedged one. For anyone sending money to Korea or Japan, the cross rate, 820 won per 100 yen on 3 December, matters more than either currency against the dollar.

The limits: the BOJ had not decided when this was published, the revised third-quarter GDP due on 8 December may change the growth picture, and every price here is a reading on the date given. Nothing here is a forecast or investment advice.

### Frequently Asked Questions

**Q. Will the Bank of Japan raise rates on 18 December?**

A. No decision has been announced. Swap pricing moved between about 93% and 75% in the first week of December depending on the measure and the day, Reuters reported on 4 December that a rise to 1.5% is all but certain, and the board split 7-2 at its September meeting.

**Q. Why is the yen weak while Japan raises interest rates?**

A. Because the Federal Reserve is at 3.75-4.00% and expected to move on 9 December. If both raise a quarter point the gap stays at 2.5 to 2.75 points, Japan's fiscal expansion keeps long yields and outflows high, and a weak yen raises import prices, which is the BOJ's own argument for tightening.

**Q. What does 820 won per 100 yen mean for Korean exporters?**

A. It is a price cut for Japanese competitors in goods where the two countries compete on cost. Export similarity is 0.90 for petroleum products and 0.73 for auto parts, and a 10% yen fall is estimated to cut Korean export unit prices by 1.43%, largely offset by higher volume; memory chips, November's biggest export, are not priced against Japan.
"""

article = {
    "id": ID,
    "lang": "en",
    "locales": ["en"],
    "category": "economy",
    "title": "160.87 yen, 2.645% and 820 won — the December week that reprices Asia",
    "deck": "The Bank of Japan is expected to raise its policy rate to 1.5% on 18 December, the highest since 1995, while the yen sits at 160.87 and the 10-year JGB yields 2.645%. The gap that holds all three in place is set in Washington, and the bill is being counted in Seoul, where 100 yen now buys 820 won, and in Beijing.",
    "date": "2026-12-05",
    "sample": False,
    "author": "Insight Brief Editorial",
    "authorRole": "Asia Markets Desk",
    "publishedAt": "2026-12-05T11:40:00+09:00",
    "readMinutes": 7,
    "tags": [
        "Bank of Japan December 2026 rate hike",
        "USD/JPY 160 forecast",
        "yen carry trade 2026",
        "10-year JGB yield 2.6%",
        "won yen 820 per 100 yen",
        "Bank of Korea 3.25% base rate",
        "yuan 6.66 PBOC fixing",
        "Japan core CPI October 2026",
    ],
    "views": 0,
    "featured": False,
    "cover": {"label": "MARKETS FILE 01", "word": "JPY"},
    "coverImage": f"assets/img/articles/{ID}.jpg",
    "summary": [
        "The Bank of Japan has held its policy rate around 1.25% since 24 September and meets on 17-18 December; swap markets put a rise to 1.5%, the highest since 1995, between 75% and 93% in the first week of December. October core inflation was 2.2% and the median board forecast is 2.5% for this fiscal year, while third-quarter GDP shrank 0.1% annualised.",
        "The yen traded at 160.87 per dollar on 1 December and 100 yen bought 820.5 won on 3 December, the least in 19 years, even as the Federal Reserve holds 3.75-4.00% and is expected to raise on 9 December; both moves leave the policy gap at 2.5-2.75 points. The 10-year JGB yielded 2.645%, and the 3 December auction cleared at an average 2.779%.",
        "The bill arrives in items and in spreads: food makers plan rises on 4,144 items by April 2027, and the BIS real effective exchange rate gap between Korea (95.05) and Japan (66.81) is the widest since 1994. China is letting the yuan rise about 5% this year with the fixing at its strongest since July 2022.",
    ],
    "body": body,
    "sources": [
        {
            "name": "Bank of Japan — Speech by Governor Ueda, \"Japan's Economy and Monetary Policy\", Nagoya",
            "date": "2026-11-30",
            "url": "https://www.boj.or.jp/en/about/press/koen_2026/ko261130a.htm",
            "note": "2026-11-30 · \"make policy decisions as appropriate at each MPM, including the next meeting\" · core CPI 2.0-2.5% range, board median 2.5% for FY2026, monthly figure could pass 3% toward fiscal year-end, policy rate around 1.25%, financial conditions accommodative",
        },
        {
            "name": "Bank of Japan — Change in the Guideline for Money Market Operations (18 September 2026)",
            "date": "2026-09-18",
            "url": "https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k260918a.pdf",
            "note": "2026-09-18 · 7-2 vote(찬성 7·반대 2)로 1.25% 결정, 9-24 시행, 반대 Asada Toichiro·Sato Ayano, 기본대출금리 1.5%",
        },
        {
            "name": "Statistics Bureau of Japan — Consumer Price Index, October 2026 (2025 base)",
            "date": "2026-11-20",
            "url": "https://www.stat.go.jp/data/cpi/sokuhou/tsuki/index-z.html",
            "note": "2026-11-20 공표 · 총합 2.3%, 생선제외 2.2%, 생선·에너지제외 2.2%, 전기대 5.0%·도시가스 5.5%·등유 2.7% 전월비, 에너지 기여 +0.16",
        },
        {
            "name": "Cabinet Office via CNBC — Japan's economy contracts in the third quarter",
            "date": "2026-11-16",
            "url": "https://www.cnbc.com/2026/11/16/japan-q3-gdp-energy-oil-prices.html",
            "note": "2026-11-16 · 3분기 실질 GDP 연율 -0.1%(전기 -0.02%), 예상 +0.3% 하회, 순수출 -0.6%p, 민간소비 -0.3%, LSEG 12월 인상 확률 75.6%",
        },
        {
            "name": "Reuters — BOJ sees rising inflation risks, but no wage-price spiral, sources say",
            "date": "2026-12-04",
            "url": "https://www.investing.com/news/economy-news/boj-sees-rising-inflation-risks-but-no-wageprice-spiral-sources-say-5066200",
            "note": "2026-12-04 · \"all but certain to raise its policy rate by 25 basis points to 1.5% at its meeting on December 17 and 18\" · 식품 4,144품목 4월까지 인상(제국데이터뱅크, 2026년 전체의 4배) · 해상운임 전년비 +120%(10월) · 내년 예산요구 143조 엔($896bn), 370조 엔 투자계획, 도매물가 10월 +7.1% · $1=159.55엔",
        },
        {
            "name": "Reuters — BOJ faces pressure on messaging, rate-hike plans from hawkish Fed and strong dollar",
            "date": "2026-12-02",
            "url": "https://www.investing.com/news/economy-news/analysisbank-of-japan-faces-pressure-on-messaging-ratehike-plans-from-hawkish-fed-and-strong-dollar-5060384",
            "note": "2026-12-02 · 달러/엔 160.87(4개월 최고) · 가타야마 재무상 \"decisive action\" 경고 · 우에다 12월 인상 사실상 확정 · 정책금리 1.5%면 중립대역(1.1~2.5%) 중심에 근접",
        },
        {
            "name": "Bloomberg via The Japan Times — BOJ officials said to see high chance of December hike",
            "date": "2026-12-01",
            "url": "https://www.japantimes.co.jp/business/2026/12/01/economy/boj-officials-december-hike/",
            "note": "2026-12-01 · 익일물지수스왑(OIS) 12월 인상 확률 약 93%, 1.25%→1.5%",
        },
        {
            "name": "Capital Times — Japan 10-year JGB auction draws 3.3x cover at 2.779% yield",
            "date": "2026-12-03",
            "url": "https://capitaltimes.asia/markets/bonds/japan-10-year-bond-auction-december-boj-hike-bets/",
            "note": "2026-12-03 · 10년물 2조 엔 입찰 평균 2.779%(11월 2.768%), 응찰배율 약 3.3배(11월 3.2배), 테일 0.14엔(11월 0.25엔), 10년 금리 2.645%(12-01), 스왑 기준 12월 인상 확률 75%",
        },
        {
            "name": "Bank of Korea — Monetary Policy Decision, 26 November 2026",
            "date": "2026-11-26",
            "url": "https://www.bok.or.kr/eng/bbs/E0000634/view.do?depth=400007&menuNo=400423&nttId=11067086&oldMenuNo=400022&pageIndex=1&pageUnit=10&programType=newsDataEng&searchCnd=2&searchKwd=Monetary+Policy+Decision",
            "note": "2026-11-26 · 기준금리 3.00→3.25%(5-2, 반대 황건일·이수형), CPI 2.8%(10월), 2026년 2.7%·2027년 2.4% 전망, 원/달러 안정·경상수지 흑자",
        },
        {
            "name": "Ministry of Economy and Finance (Korea) — Latest indicators",
            "date": "2026-12-04",
            "url": "https://english.mofe.go.kr/?i=485&t=eh_news_press",
            "note": "2026-12-04 · KRW/USD 종가 1,322.7원, KRW/JPY(100엔) 820.9원, 기준금리 3.25%, CD 3.41%",
        },
        {
            "name": "Seoul Economic Daily — Won-yen rate hits 19-year low, squeezing Korean auto parts, chip equipment",
            "date": "2026-12-03",
            "url": "https://en.sedaily.com/economy/2026/12/03/won-yen-rate-hits-19-year-low-squeezing-korean-auto-parts",
            "note": "2026-12-03 · 원/엔 820.53원(15:30), 2007년 11월 이후 최저, 연초 918.61·6-05 962.24 · BIS 실질실효환율 10월 한국 95.05·일본 66.81, 격차 28.24p(1994년 통계 이후 최대) · 한일 수출경합도 0.45(석유제품 0.90·자동차부품 0.73) · 자동차부품 수출 1~10월 -4.1% · 엔 10% 약세 시 수출단가 -1.43%·물량 +1.36%",
        },
        {
            "name": "Ministry of Trade, Industry and Resources (Korea) — November 2026 exports and imports",
            "date": "2026-12-01",
            "url": "https://english.motir.go.kr/eng/article/EATCLdfa319ada/2816/view",
            "note": "2026-12-01 · 11월 수출 1,216.4억 달러(+100.2%), 반도체 629.8억(+264.9%), 석유화학 42.6억(+36.8%), 철강 22억(+23%), 자동차 62.3억(-2.8%)",
        },
        {
            "name": "Reuters via Business Recorder — Yuan slips against dollar, climbs to strongest trade-weighted level since 2022",
            "date": "2026-12-02",
            "url": "https://www.brecorder.com/news/40451730/yuan-slips-against-dollar-climbs-to-strongest-trade-weighted-level-since-2022",
            "note": "2026-12-02 · 역내 위안 6.6641, 고시 6.7079(로이터 추정보다 409핍 약세), CFETS 바스켓 105.53(2022년 4월 이후 최고, 연중 +7.7%), 미·중 10년물 금리차 약 352bp(9월 기록 361bp), 중국 10년물 사상 최저",
        },
        {
            "name": "Capital Times — Yuan near 6.66 as PBOC sets strongest fixing since July 2022",
            "date": "2026-12-04",
            "url": "https://capitaltimes.asia/markets/currencies/yuan-pboc-strongest-fixing-since-2022-dollar-21-month-high/",
            "note": "2026-12-04 · 12-03 고시 6.7052(2022년 7월 이후 최강), 달러지수 2025년 3월 이후 최고·연중 +6.8%, 위안 연중 약 5% 절상",
        },
        {
            "name": "The Straits Times / Bloomberg — Why China wants to slow the yuan's rise",
            "date": "2026-12-01",
            "url": "https://www.straitstimes.com/business/why-china-wants-to-slow-down-the-yuans-rise",
            "note": "2026-12-01 · 11-02 위안 6.65 통과 후 외화지급준비율 4%→6% 인상, 관리변동환율·고시·국유은행 개입 수단",
        },
        {
            "name": "Beijing Post — PBOC holds lending rates steady and moves to curb yuan's rapid rise",
            "date": "2026-12-05",
            "url": "https://beijingpost.com/people-s-bank-of-china-holds-lending-rates-steady-and-moves-to-curb-yuan-s-rapid-rise",
            "note": "2026-12-05 · 1년 LPR 3.00%·5년 3.50% 동결, 예상보다 약한 고시로 절상 속도 조절",
        },
        {
            "name": "The Japan Times — Japan tourist spending rises despite drop in visitor arrivals",
            "date": "2026-10-21",
            "url": "https://www.japantimes.co.jp/news/2026/10/21/japan/foreign-visitors-spending/",
            "note": "2026-10-21 · 9월 중국인 입국 430,800명(-44.5%), 1~9월 334만명(-55.5%), 3분기 중국인 지출 3,583억 엔(-39.8%), 2025년 11월부터 중국 여행자제령",
        },
        {
            "name": "Reuters via The Globe and Mail — The yen's sudden surge upsets the carry trade faithful",
            "date": "2026-09-08",
            "url": "https://www.theglobeandmail.com/investing/article-the-yens-sudden-surge-upsets-the-carry-trade-faithful/",
            "note": "2026-09-08 · 역외 엔화 차입 잔액 3월 360조 엔(약 2.35조 달러, 제프리스의 BIS 데이터 분석), 30년來 최대 · 7월 40년 최저 후 미·일 공동개입",
        },
        {
            "name": "BBC — US and Japan take action to prop up yen in rare joint move",
            "date": "2026-08-03",
            "url": "https://www.bbc.com/news/articles/cglj1pr0wjwo",
            "note": "2026-08-03 · 7월 말 미·일 공동 개입(2011년 이후 처음), 엔 40년 최저(164엔 근처), 일본 당국 약 590억 달러 매도 추정",
        },
        {
            "name": "Newsis — 원·엔 820원대 19년 만에 최저, 미·일 재정 협의",
            "date": "2026-12-04",
            "url": "https://www.newsis.com/view/NISX20261204_0003895769",
            "note": "2026-12-04 · 12-03 베선트 미 재무장관-가타야마 일본 재무상 25분 화상회담, \"엔화 저평가는 바람직하지 않다\" 공동 인식, 8월 공동개입 공동성명 기조 유지 · 한국은행 2026년 경상수지 흑자 5,000억 달러 전망, 외환보유액 4,492.6억 달러",
        },
        {
            "name": "The Asahi Shimbun — Takaichi: top priority in Diet is sharply reducing tax rate on food",
            "date": "2026-10-05",
            "url": "https://www.asahi.com/ajw/articles/16941220",
            "note": "2026-10-05 · 식품 소비세 8%→1% 2년(2027년 4월부터), 세수 약 5조 엔($31.7bn) 감소, 저·중소득 근로자 지원금",
        },
        {
            "name": "The Japan Times / Bloomberg — Japan's real wages rise again, aided by Takaichi's relief",
            "date": "2026-10-07",
            "url": "https://www.japantimes.co.jp/business/2026/10/07/economy/takaichi-real-wages/",
            "note": "2026-10-07 · 8월 실질임금 +1.5%(8개월 연속), 명목 +3.8%(311,364엔), 기본급 +3.8%",
        },
        {
            "name": "Icarus Asia Research / Asian Value Investor — Japan's savings start to stay home (BIS carry estimates, August 2024 episode)",
            "date": "2026-09-21",
            "url": "https://www.asianvalueinvestor.com/deep-dives/japan-savings-stay-home",
            "note": "2026-09-21 · BIS 2024년 캐리 추정 약 40조 엔(2,500억 달러) · 25bp당 40조 엔 기준 연 1,000억 엔·360조 엔 전액 재가격 시 9,000억 엔(자체 산술) · 2024-08 TOPIX 하루 -12%, VIX 60 상회",
        },
    ],
    "factCheck": {
        "title": "Fact check & sources",
        "note": "Every rate, price and date is taken from the institution and date named in the text: the Bank of Japan's 18 September 2026 policy statement and Governor Ueda's 30 November speech in Nagoya for the policy rate and guidance, the Statistics Bureau's 20 November release for October CPI, the Cabinet Office's 16 November preliminary estimate for third-quarter GDP, Reuters reports of 2 and 4 December for dollar/yen at 160.87, the 2011 precedent for joint intervention, the Teikoku Databank food-price survey and BOJ freight data, the Bank of Korea's 26 November decision, the Korean Ministry of Economy and Finance's 4 December indicators for 1,322.7 won per dollar and 820.9 won per 100 yen, the Seoul Economic Daily's 3 December market report for 820.53 won and the BIS real effective exchange rates, the Korea International Trade Association's export similarity index and elasticity estimates, the Ministry of Trade, Industry and Resources' 1 December export release, Reuters' yuan reports of 2 December and the Beijing Post's 5 December LPR report. Two figures are Insight Brief arithmetic and are marked as such: the 2.5 to 2.75 point policy gap, obtained by subtracting the BOJ's policy rate from the midpoint of the federal funds range before and after both quarter-point moves, and the annual interest cost of a quarter-point rise on 40 trillion and 360 trillion yen of yen funding, which assumes full repricing and does not. The 360 trillion yen cross-border borrowing figure is a broad funding measure from Jefferies' analysis of BIS data, not a count of carry positions, and the BIS's own carry estimate is far smaller. The Bank of Japan had not decided on 18 December when this was published.",
    },
    "disclaimer": "This article is built from central bank statements and decisions, national statistics offices and market reports, all as dated in the text. Exchange rates, bond yields and auction results are point-in-time readings and move continuously. The Bank of Japan's 18 December decision had not been made when this was published, and the revised third-quarter GDP estimate due on 8 December may change the growth picture. Nothing here is a forecast, a recommendation or investment, legal or tax advice.",
}


def main():
    global body
    with open(os.path.join(ROOT, "tools", "_body_boj_1205.txt"), encoding="utf-8") as f:
        body = f.read().strip()
    article["body"] = body
    arts = json.load(open(ART, encoding="utf-8"))
    ids = {a.get("id") for a in arts}
    if ID in ids:
        for i, a in enumerate(arts):
            if a.get("id") == ID:
                arts[i] = article
        print("교체:", ID)
    else:
        arts.insert(0, article)
        print("등록:", ID, "총", len(arts), "건")
    json.dump(arts, open(ART, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    # word count: body text excluding tables and the image line
    text = "\n".join(
        l for l in body.split("\n")
        if not l.strip().startswith("|") and not l.strip().startswith("![")
    )
    words = re.findall(r"[A-Za-z0-9$%.'’-]+", text)
    print("본문 단어 수(표·캡션 제외):", len(words))
    print("제목 길이:", len(article["title"]))


if __name__ == "__main__":
    main()
