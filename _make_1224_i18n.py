#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-24 산업 데일리 12선 — 외국어 원고(en·zh·ja) 생성."""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

# ───────────────────────────── English ─────────────────────────────
en_title = "Core PCE at a three-year high of 3.4% and 85% odds of a January hike — and stocks still rose: Industry Daily 12 for Dec 24"
en_deck = ("November core PCE accelerated to 3.4% and January hike odds rose to 85%, yet New York rallied: the S&P 500 added "
           "0.82% to 7,378.44 and the Nasdaq 1.14% to 25,028.96. Washington and Beijing extended their trade truce to July 10, 2027, "
           "and WTI fell 3.62% to $81.29. In Seoul, a 39.4 trillion-won fund launch and the first foreign net buying in 14 sessions "
           "lifted the Kospi 0.97% to 5,223.44 as the government announced the relocation of 174 public agencies.")
en_summary = [
    "US November PCE showed headline inflation at 3.8% year over year and core at 3.4%, the highest since November 2023, pushing the odds of a January Fed hike to 85%. Q3 GDP growth was left at 4.3% and new home sales fell 11.1% to a 562,000 pace.",
    "Stocks rose anyway: the S&P 500 gained 0.82% to 7,378.44, the Nasdaq 1.14% to 25,028.96 and the Dow 0.65% to 50,106.46 as Nvidia jumped 4.36% and Anthropic 10.92%. The US and China extended their trade truce six months to July 10, 2027, while Trump signaled he might veto the chip-export bill before a Jan. 1 deadline.",
    "WTI fell 3.62% to $81.29 and Brent 3.46% to $90.65 after Trump ruled out an immediate strike on Iran. In Seoul the Kospi rose 0.97% to 5,223.44, the Kosdaq slipped 0.50% to 740.53 and the won closed at 1,338.9 as a 39.4 trillion-won government fund began investing.",
]
en_body = r"""Thursday morning in New York's wake: the S&P 500 finished Dec 23 at **7,378.44, up 60.37 points or 0.82%**, the Nasdaq Composite at **25,028.96, up 1.14%**, and the Dow at **50,106.46**, back above 50,000 for the first time in nine sessions. Then came the data. November core PCE rose **3.4% on the year**, the hottest since November 2023, and headline PCE rose 3.8%, above the 3.7% consensus. January hike odds moved to 85%. Yet the market closed higher because two AI names rebounded, oil fell 3.6%, and late in the session Washington and Beijing agreed to extend their trade truce to **July 10, 2027**.

:::cardnews 2026-12-24

## A 0.82% gain carried by two names — both of which had just been sold

Nvidia rose **4.36% to $140.81**, one day after S&P Global cut its long-term credit rating to AA- from AA and a report said its Jetson chips had been found in Russian drones. Anthropic jumped **10.92% to $152.91**, recovering most of an 11% two-day slide that followed its first sessions as a Nasdaq-100 member; its market value rose by roughly **$201 billion** to back above $2 trillion. Jefferies kept the stock a top pick with a $165 target and Yorkville Ives' Dan Ives outlined a $200 bull case. The two names alone added more value than the rest of the megacap complex.

The breadth was uneven. The Philadelphia Semiconductor Index gained **1.75% to 9,831.26**, reversing Tuesday's 4.57% drop, but the iShares Semiconductor ETF (SOXX) finished down 0.4%. AMD rose 2.52% to $487.62, Broadcom 2.75% to $399.65, while Micron slipped 0.37% to $771.03. The Russell 2000 added 0.45% and the Nasdaq-100 1.22%. The VIX fell 1.65 points, or 9.5%, to **15.70**, its lowest in weeks. The S&P 500 still sits about 0.4% below its 200-day moving average.

## 3.4% and 85%: the last inflation print of 2026

The BEA's November report put headline PCE at **+0.1% on the month and +3.8% on the year**; October was revised up to 3.9%. Core PCE rose **0.2% m/m and 3.4% y/y**, in line with the 3.4% consensus but up from 3.3% and the highest in three years. Gasoline fell 7.9% and energy goods and services dropped 4.6%, flattering the headline; services excluding housing rose 0.4% on the month and 3.8% on the year. The Dallas Fed's trimmed-mean measure shows 56% of 177 price categories running at 3% or more, the widest share this year. Personal income rose 0.3% and spending 0.4%, leaving the saving rate at 4.2%.

The third estimate of third-quarter GDP held at **4.3%** annualized, and weekly jobless claims came in at 181,000. Fed funds futures now imply an **85%** chance of a 25bp increase at the Jan. 26-27 meeting, up from about 83% before the release, with two to three hikes priced across 2027. The 10-year Treasury yield finished near **5.02%** after touching 5.042%, its highest since Dec. 7; the 2-year rose to **4.865%** and the 30-year to **5.423%**. The Treasury sold **$24 billion** of 5-year TIPS at a real yield of **2.712%**, the highest since 2008, and the auction stopped through by 1.3 basis points.

## July 10 and Jan. 1: two clocks running in opposite directions

Treasury Secretary Scott Bessent and USTR Jamieson Greer said in a joint statement Wednesday that the U.S.-China trade truce, due to lapse Jan. 10, will be extended six months to **July 10, 2027**. Trump confirmed it at a farm-bill signing at Mar-a-Lago, saying both sides would "avoid further escalation — that means tariffs." The 2025 Busan agreement had frozen higher U.S. tariffs in return for China easing rare-earth export controls and buying more American farm goods; the extension keeps all three legs alive through the summer.

On the other desk sits the Export Controls Modernization Act, passed unanimously by the Senate on Dec. 20 and 331-0 by the House on Dec. 21. It reached Trump on Dec. 21, giving him until **Jan. 1 at 11:59 p.m.** to sign or veto; if Congress is out of session, letting the clock run out can kill it by pocket veto. Trump told the Wall Street Journal the bill could trigger "a massive trade war and worse" and said the semiconductor market is "collapsing," arguing only the most advanced AI chips should be restricted. An override would need two-thirds of both chambers. China's commerce ministry has promised "resolute measures," and Reuters reported Beijing is weighing broad rare-earth curbs, including a full export ban and restrictions on foreign chipmaking equipment made with Chinese rare earths. Even if signed, MATCH gives allies 150 days to match U.S. curbs plus a 90-day waiver — pushing real enforcement toward late 2027.

## Oil's 3.6% slide, a dollar near a 21-month high, and a four-year low in housing

February WTI settled **$3.05, or 3.62%, lower at $81.29** a barrel and February Brent fell **$3.25, or 3.46%, to $90.65**, snapping a five-day run of about 13%. Trump said there was no "immediate plan" for new military action on Iran after meeting Israeli Prime Minister Gadi Eisenkot. The EIA reported crude stocks rose **828,000 barrels to 423.3 million**, against expectations of a draw, and the U.S. rig count rose two to 614, the highest since April 2024. Tanker attacks near the Strait of Hormuz continued, but traders treated the risk premium as temporary.

The dollar index rose 0.22% to **106.34**, within 0.3% of its 52-week high of 106.65 set Dec. 16, and the dollar traded near **161.82 yen**. Spot gold rose about 0.8% to around $3,620 an ounce. Bitcoin held near **$47,100**, down 1.8% from its daily open and recovering from a $46,075 low after the PCE print; ether was near $1,520 and Coinbase rose 1.18% to $98.23 as the Treasury finalized its rule for state-chartered stablecoin issuers.

Housing was the weak spot. November new single-family home sales fell **11.1% to a 562,000 annual rate**, missing the 650,000 forecast, after October was revised down to 632,000; sales were 25.8% below a year earlier and the weakest since September 2022. The median price rose 2.3% to $411,800 and supply reached **10.1 months**, the highest since 2022. The South fell 22.5%. Core capital goods orders dropped 1.5% m/m, and the Atlanta Fed's GDPNow estimate for the fourth quarter is 1.5%.

| Indicator | Dec 22 | Dec 23 | Change |
| --- | --- | --- | --- |
| S&P 500 | 7,318.07 | 7,378.44 | +60.37 (+0.82%) |
| Nasdaq Composite | 24,745.98 | 25,028.96 | +282.98 (+1.14%) |
| Dow Jones | 49,781.23 | 50,106.46 | +325.23 (+0.65%) |
| Russell 2000 | 2,676.87 | 2,688.78 | +0.45% |
| PHLX Semiconductor | 9,662.63 | 9,831.26 | +168.63 (+1.75%) |
| 10-year Treasury | 5.011% | 5.02% | +1bp |
| Dollar index | 106.12 | 106.34 | +0.22% |
| WTI (Feb) | $84.34 | $81.29 | -$3.05 (-3.62%) |
| Brent (Feb) | $93.90 | $90.65 | -$3.25 (-3.46%) |

## Seoul's own session: a 0.97% rebound, a 39.4 trillion-won fund and 174 agencies

Korea's Kospi rose **0.97% to 5,223.44** on Dec 23 while the Kosdaq slipped 0.50% to 740.53, and the won closed at 1,338.9 per dollar. Institutions bought 959.6 billion won, an eighth straight session, and foreign investors turned net buyers for the first time in 14 sessions, though the KRX-only figure was just 5.9 billion won (about 244 billion won including the Nextrade venue). The trigger was a supply-side announcement: the government began investing the **39.4 trillion won** of surplus funds in its Future Response Fund through the pension investment pool, targeting 4.2% a year with 61.9% bonds and 15.2% equities. The government expects 129.2 trillion won by end-2027, which would imply about 19.6 trillion won for stocks.

The same day the government announced it will move **174 of 340** public agencies in the capital region — 51.2% — to 12 innovation cities and Sejong starting in the second half of 2027, including the Bank of Korea and the Korea Deposit Insurance Corporation to Sejong, NH Nonghyup to North Jeolla and KOTRA to Busan. State lenders KDB, Eximbank and IBK, along with the Financial Supervisory Service, stay in Seoul. Construction shares rallied on the plan (Hyundai Engineering & Construction +8.55%) and nuclear names rose after the EU approved subsidies for the Czech Dukovany project (KEPCO E&C +10.24%, Doosan Enerbility +7.71%). Rare-earth names surged on the China retaliation talk, with Union Materials up 30% at the daily limit.

## What a Christmas Eve session can trade on

Wednesday was the last major U.S. data cluster of 2026. On Dec 24 U.S. stocks close at **1 p.m. ET** (03:00 KST Dec. 25) and bonds at 2 p.m.; markets are shut Dec. 25 and reopen Dec. 28, and Dec. 31 is a normal session. Korea and Japan trade normally Dec. 24; Korea is closed Dec. 25, will hold only three more sessions (Dec. 28-30) this year and has its dividend ex-date on Dec. 29. Tokyo is open Dec. 25, when it publishes December CPI for the wards — core is expected at 3.2% from 2.9% — and BOJ Governor Kazuo Ueda speaks to the Keidanren on Dec. 24 at 12:45 p.m. JST.

> The economy is still running hot enough for 85% January odds, and the trade truce only pushes the tariff cliff to July. What changed on Dec 23 was the price of two AI names and a 39.4 trillion-won bid; with U.S. data done until Dec. 28, thin holiday liquidity will decide whether that holds."""

en_sources = [
    {"name": "CNBC — Stock market news for Dec. 23, 2026", "url": "https://www.cnbc.com/2026/12/22/stock-market-today-live-updates.html", "note": "S&P 500 7,378.44 (+0.82%), Nasdaq 25,028.96 (+1.14%), Dow 50,106.46 (+0.65%), PCE 3.8%/3.4%, Q3 GDP 4.3%, trade truce extension"},
    {"name": "MarketWatch — U.S. Stocks Rise as AI Optimism Returns", "url": "https://www.marketwatch.com/story/u-s-stocks-rise-as-ai-optimism-returns-07c67517", "note": "2-year 4.865%, 10-year 5.027%, 30-year 5.425%, WTI January -$3.05 (-3.6%) to $81.29, gold futures +$13.50 to $3,602.60"},
    {"name": "investingLive — Americas FX news wrap 23 Dec", "url": "https://investinglive.com/news/investinglive-americas-fx-news-wrap-23-dec-it-s-a-wrap-pce-inflation-remains-elevated-but-ai-stocks-rebound-ahead-of-christmas/", "note": "PCE details, 85% January hike probability, $24bn 5-year TIPS at 2.712% real yield, Russell 2000 2,688.78, Nasdaq-100 27,865.04"},
    {"name": "Newsquawk — US Market Wrap: Stocks gain on tech rebound despite hot-leaning PCE", "url": "https://www.newsquawk.com/headlines/us-market-wrap----stocks-gain-on-tech-rebound-despite-hot-leaning-pce", "note": "56% of 177 PCE categories at 3%+, supercore +0.36% m/m and 3.8% y/y, yields at settlement"},
    {"name": "Yahoo Finance — Stock market today: Dow, S&P 500, Nasdaq gain as tech rebounds, Anthropic stock surges", "url": "https://finance.yahoo.com/markets/live/stock-market-today-wednesday-december-23-dow-sp-500-nasdaq-090642629.html", "note": "Nvidia +4%, Anthropic +10.92% to $152.91"},
    {"name": "stockanalysis.com — Anthropic rebounds 10% to retake $2T market cap", "url": "https://stockanalysis.com/news/anthropic-jumps-10-percent-back-above-2-trillion/", "note": "$201bn added, $2tn market value, Jefferies $165 target, Dan Ives $200 bull case, Jan 5 lock-up of up to 303m shares, record close $155.07 (Dec 18)"},
    {"name": "Financial News (en) — [New York Stocks] Turn Higher in a Day on Tech Rebound... Nvidia Surges 4.4%", "url": "https://en.fnnews.com/news/202612240623455105", "note": "VIX 15.70 (-1.65, -9.51%), Nvidia $140.81 (+4.36%), AMD +2.52%, Broadcom +2.75%, Micron -0.37%, SK hynix ADR +1.72%, Dow first above 50,000 since Dec 9"},
    {"name": "Investor's Business Daily — Stock Market Today: Dow Climbs As U.S.-China Extend Trade Truce", "url": "https://www.investors.com/market-trend/stock-market-today/dow-jones-sp500-nasdaq-inflation-anthropic-stock-ant/", "note": "SOXX -0.4%, S&P 500 0.4% below 200-day average, S&P Global cut to AA- with negative outlook, Jetson chips in Russian drones report"},
    {"name": "Tallac Options — SOX end-of-day data, Dec 23 2026", "url": "https://www.tallacoptions.com/Data/EOD/SOX", "note": "SOX 9,831.26 (+168.67, +1.75%)"},
    {"name": "CBS News — Trump says U.S. and China agreed to trade truce 6-month extension", "url": "https://www.cbsnews.com/news/trump-u-s-china-trade-truce-6-month-extension/", "note": "Busan Agreement, Mar-a-Lago farm-bill signing, \"avoid further escalation — that means tariffs\""},
    {"name": "AP — Trump administration says the US and China have agreed to extend their trade truce for 6 months", "url": "https://apnews.com/article/china-us-trade-truce-trump-35c0c1d24eaae230333cc930de3d7061", "note": "Extended to July 10, 2027"},
    {"name": "CNBC — Trump's U.S.-China trade truce extended by six months, Bessent says", "url": "https://www.cnbc.com/2026/12/23/trump-china-trade-truce-extension-bessent-greer.html", "note": "Bessent-Greer joint statement, China commerce ministry retaliation warning"},
    {"name": "Financial News (KR/News1) — Trump hints at veto of chip control bill", "url": "https://www.fnnews.com/news/202612240641318655", "note": "WSJ/Politico interviews, delivered Dec 21, veto deadline Jan 1 23:59, two-thirds override, MATCH 150 days + 90-day waiver, pocket veto, Reuters on Chinese rare-earth ban review"},
    {"name": "Reuters via CNBC — Oil prices settle 3% lower after Trump rules out immediate military action against Iran", "url": "https://www.cnbc.com/2026/12/23/oil-price-today-wti-brent-hormuz.html", "note": "Brent $90.65 (-$3.25, -3.46%), WTI $81.29 (-$3.05, -3.62%), EIA crude +828k to 423.3m, dollar near 21-month high"},
    {"name": "Bloomberg via Rigzone — Oil Falls as Trump Eases Iran Strike Fears", "url": "https://www.rigzone.com/news/oil_falls_as_trump_eases_iran_strike_fears-23-dec-2026-185394-article/", "note": "Brent snaps five-day ~13% gain, IRGC claims tanker attacks, WTI February $81.29"},
    {"name": "US Census Bureau — New Residential Sales, November 2026", "url": "https://content.govdelivery.com/accounts/USCENSUS/bulletins/4377700", "note": "562,000 annual rate, -11.1%, October revised to 632,000"},
    {"name": "Reuters via CNBC — U.S. new home sales drop to more than four-year low in November", "url": "https://www.cnbc.com/2026/12/23/us-new-home-sales-drop-to-more-than-four-year-low-in-november.html", "note": "Forecast 650,000, -25.8% y/y, median $411,800 (+2.3%), 10.1 months supply, South -22.5%"},
    {"name": "Gaitame.com — USD/JPY daily report, Dec 24, 2026", "url": "https://www.gaitame.com/media/entry/2026/12/24/061912", "note": "Jobless claims 181,000, core capital goods -1.5% m/m, USD/JPY 161.945 to 161.558 in NY, Jan hike odds 83% to 85%, Atlanta Fed Q4 nowcast 1.5% (Korean Economic TV)"},
    {"name": "Nikkei — Market data (Dec 23-24)", "url": "https://www.nikkei.com/markets/", "note": "Nikkei 225 60,196.63 (-1.34%), TOPIX 3,899.59 (-0.56%), SOX 9,831.265 (+1.74%), JGB 10-year 2.725% (+0.015), USD/JPY 161.71-77 at 07:12 KST Dec 24"},
    {"name": "Yonhap — Kospi 0.97% up at 5,223.44 on Future Response Fund launch", "url": "https://www.yna.co.kr/view/AKR20261223132551008", "note": "Institutions +959.6bn won, foreign +5.9bn won on KRX, 39.4tn won fund, KRW 1,338.9"},
    {"name": "Yonhap — 174 public agencies to relocate", "url": "https://www.yna.co.kr/view/AKR20261223050651001", "note": "Sejong 27 including BOK, North Jeolla 15 including NH Nonghyup, Busan 14 including KOTRA, 2027 H2 start"},
]

en_fact = {
    "title": "What we verified and what we could not",
    "note": """All levels are Dec 23, 2026 closes and settlements, compiled at 07:21 KST on Dec 24. Korean, Chinese and Japanese markets were pre-open; New York closed its Dec 23 session at 06:00 KST on Dec 24. Percentage changes are for Dec 23.

Verified: S&P 500 7,378.44 (+60.37, +0.82%), Nasdaq 25,028.96 (+282.98, +1.14%), Dow 50,106.46 (+325.23, +0.65%), Russell 2000 2,688.78 (+0.45%), Nasdaq-100 27,865.04 (+1.22%), SOX 9,831.26 (+1.75%), SOXX -0.4%, VIX 15.70 (-1.65, -9.5%), Nvidia $140.81 (+4.36%), AMD $487.62 (+2.52%), Broadcom $399.65 (+2.75%), Micron $771.03 (-0.37%), SK hynix ADR $127.49 (+1.72%), Anthropic $152.91 (+10.92%, about $201bn market-value gain, back above $2tn), headline PCE +0.1% m/m and +3.8% y/y (October revised to 3.9%), core +0.2% m/m and +3.4% y/y, energy goods and services -4.6% and gasoline -7.9%, supercore +0.4% m/m and +3.8% y/y, Q3 GDP final 4.3%, jobless claims 181,000, core capital goods -1.5% m/m, January hike odds about 85%, 10-year about 5.02% (intraday 5.042%), 2-year 4.865%, 30-year 5.423%, $24bn 5-year TIPS at 2.712% real yield, dollar index 106.34 (+0.22%), WTI February $81.29 (-$3.05, -3.62%), Brent February $90.65 (-$3.25, -3.46%), EIA crude +828k barrels to 423.3m, rig count 614, November new home sales 562,000 (-11.1%, October revised to 632,000, -25.8% y/y, median $411,800, 10.1 months supply, South -22.5%), trade truce extended to July 10, 2027, chip bill delivered Dec 21 with a Jan 1 23:59 deadline, MATCH 150-day allied deadline plus 90-day waiver, Reuters report on a possible full Chinese rare-earth ban.

Where sources differ: the 10-year yield was reported at 5.016% (investingLive), 5.020% (Hyperdash), 5.027% (MarketWatch) and 5.028% (Newsquawk); we used 5.02% and +1bp. WTI's move was given as -$3.05 (-3.62%) by Reuters/CNBC and -$2.93 (-3.46%) for the February contract by DTN; we used Reuters and note that some outlets label the contract January. Spot gold ranged from $3,619.93 (+0.55%, FXNX) to $3,637 (+0.81%, Hyperdash); we wrote around $3,620. Nasdaq-100 closed at 27,865.04 (+1.22%) per investingLive, while one digest showed 27,855.89; we used the former. Market breadth figures on SOXX (-0.4%) and the SOX (+1.75%) come from different index families and do not conflict. Bitcoin's daily open and low are from Kraken hourly data.

Not verified: whether President Trump signs, vetoes or pocket-vetoes the chip bill (undecided as of 07:21 KST Dec 24), the scope of any Chinese rare-earth measures (no official announcement), how much of the Future Response Fund was actually deployed and into which stocks, Dec 24 US jobless claims (the 181,000 print we cite is the Dec 23 release), Japan's November services PPI and December Tokyo CPI (forecasts only), and the Dec 23 Dubai crude assessment (OPECNet had published only through Dec 22)."""
}

en = {
    "title": en_title,
    "deck": en_deck,
    "summary": en_summary,
    "tags": ["S&P 500", "core PCE", "Fed", "January hike", "Anthropic", "Nvidia", "trade truce", "chip export controls", "WTI", "Brent", "new home sales", "Kospi", "Future Response Fund"],
    "author": "Insight Brief Editorial",
    "authorRole": "Industry & Policy Desk",
    "readMinutes": 12,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "This article is for information only and is not investment advice. Figures may be revised in official releases.",
    "sources": en_sources,
    "factCheck": en_fact,
    "body": en_body,
}

# ───────────────────────────── 中文 ─────────────────────────────
zh_title = "核心PCE 3.4%创三年新高、1月加息概率85%，美股为何仍反弹——12月24日产业十二选"
zh_deck = ("美国11月核心PCE同比涨3.4%创三年新高，1月加息概率升至85%，但美股依然反弹：标普500涨0.82%至7,378.44点，"
           "纳指涨1.14%至25,028.96点。中美将贸易休战延长至2027年7月10日，WTI跌3.62%至81.29美元。A股12月23日承压，"
           "沪指跌0.68%报3,578.63点，创业板指跌2.52%，超过4,800只个股下跌；韩国KOSPI涨0.97%至5,223.44点。")
zh_summary = [
    "12月23日A股震荡走低，沪指跌0.68%报3,578.63点，深证成指跌1.73%，创业板指跌2.52%，北证50跌2.84%，全市场成交额1.319万亿元、较前一日缩量约1,230亿元，717只个股上涨、4,815只下跌，CPO与AI硬件领跌，银行、港口、高速公路逆势走强。",
    "商务部就美国《2026年出口管制现代化法案》警告将坚决反制；国家发改委等八部门印发方案，支持民企参与铁路、核电、AI、集成电路等国家重大项目。人民币中间价调贬21个基点报6.7081，央行净回笼1,300亿元；外汇局发布新规，2027年2月1日起施行。",
    "美国11月PCE同比涨3.8%、核心涨3.4%创三年新高，三季度GDP终值4.3%，但标普500涨0.82%至7,378.44点、纳指涨1.14%、道指重返5万点；中美将贸易休战延长至2027年7月10日，特朗普暗示可能否决芯片法案；WTI跌3.62%至81.29美元，布伦特跌3.46%至90.65美元。",
]
zh_body = r"""12月24日（周四）韩国时间07:21，沪深、首尔、东京尚未开盘，纽约已结束12月23日交易。美国11月核心PCE同比上涨**3.4%**，创2023年11月以来新高，1月加息概率升至85%；但美股三大指数仍全线收高，标普500涨0.82%报7,378.44点，纳指涨1.14%报25,028.96点，道指涨0.65%重返5万点。推动反弹的是英伟达与Anthropic的回升、国际油价大跌逾3%，以及盘后公布的中美贸易休战延长至**2027年7月10日**。A股12月23日则在缩量中收跌，沪指失守3,600点。

:::cardnews 2026-12-24

## 两个AI名字撑起的美股反弹，而它们前一天刚被卖出

英伟达12月23日上涨**4.36%**至**140.81美元**，前一天标普全球刚将其长期信用评级从AA下调至AA-，并有报道称其Jetson芯片出现在俄罗斯无人机中。Anthropic大涨**10.92%**至**152.91美元**，市值重回**2万亿美元**上方，单日增加约2,010亿美元；Jefferies维持买入评级与165美元目标价，Dan Ives给出200美元的看涨情景。小盘股罗素2000涨0.45%，纳斯达克100涨1.22%，VIX指数下跌1.65点（9.5%）至15.70。

半导体板块分化。费城半导体指数上涨**1.75%**至9,831.26点，收复前一日4.57%的跌幅，但iShares半导体ETF（SOXX）收跌0.4%。AMD涨2.52%至487.62美元，博通涨2.75%至399.65美元，美光跌0.37%至771.03美元。标普500仍低于200日均线约0.4%，说明反弹的广度有限，主要靠少数权重股拉动。

## 3.4%与85%：2026年最后一份通胀数据

美国11月PCE物价指数环比涨**0.1%**、同比涨**3.8%**（预期3.7%），10月同比上修至3.9%；核心PCE环比涨**0.2%**、同比涨**3.4%**，高于前值3.3%，为2023年11月以来最高。汽油价格下跌7.9%、能源商品与服务下跌4.6%，压低了整体读数；但剔除住房的核心服务价格环比涨0.4%、同比涨3.8%。达拉斯联储截尾均值显示，177个价格类别中有56%的同比涨幅达到3%以上，为年内最广。个人收入环比增0.3%，消费增0.4%，储蓄率4.2%。三季度GDP终值维持年化**4.3%**，上周初请失业金人数18.1万。

数据公布后，联邦基金利率期货显示1月26日至27日会议加息25个基点的概率约**85%**（公布前约83%），2027年全年计入两到三次加息。10年期美债收益率收在**5.02%**附近，盘中一度触及5.042%（12月7日以来最高）；2年期升至**4.865%**，30年期**5.423%**。美国财政部标售240亿美元5年期通胀保值国债（TIPS），实际收益率**2.712%**，为2008年以来最高，中标收益率低于发行前交易水平1.3个基点。

## 7月10日与1月1日：两口方向相反的时钟

美国财长贝森特与贸易代表格里尔12月23日发表联合声明，将原定2027年1月10日到期的中美贸易休战（釜山协议）延长6个月，至**2027年7月10日**。特朗普在佛罗里达海湖庄园的农业法案签署活动上确认，称双方将“避免进一步升级，也就是关税”。2025年10月签署的釜山协议以美方暂缓提高关税，换取中方放松稀土出口管制并扩大采购美国农产品；此次延长使关税、稀土、农产品三项安排至少维持到明年夏天。

另一口时钟在总统办公桌上。参议院12月20日一致通过、众议院21日以331票对0票通过的《2026年出口管制现代化法案》于12月21日送交特朗普，他须在**2027年1月1日23时59分**前签署或否决；若国会休会，拖延可使法案因“口袋否决”自动作废。特朗普对《华尔街日报》表示，法案可能引发“大规模贸易战以及更糟的局面”，并称半导体市场“正在崩塌”，主张只限制最先进的AI芯片。即便否决，两院三分之二仍可推翻。中国商务部已警告将采取坚决措施，路透社报道称中国正评估包括全面禁止出口在内的广泛稀土限制，并考虑将使用中国稀土的外国半导体设备纳入管制。即使法案签署，MATCH条款给盟友150天并允许再延90天，实际执行可能推迟至2027年底。

## 油价跌3.6%、美元逼近21个月高点与四年新低的美国楼市

WTI 2月合约结算价下跌**3.05美元（3.62%）**至**81.29美元/桶**，布伦特2月合约下跌**3.25美元（3.46%）**至**90.65美元/桶**，结束约13%的五日连涨。特朗普在会见以色列总理艾森科特后表示，目前没有对伊朗采取新军事行动的“即时计划”。美国能源信息署数据显示，原油库存增加**82.8万桶**至4.233亿桶，市场预期为减少；美国活跃钻机数增加2台至614台，为2024年4月以来最高。霍尔木兹海峡附近仍有油轮遇袭的报告，但市场把伊朗风险溢价视为短期因素。

美元指数涨0.22%至**106.34**，距12月16日创下的52周高点106.65仅差0.3%，美元兑日元在161.82附近。现货黄金涨约0.8%至3,620美元/盎司附近。比特币在**47,100美元**附近持平，较当日开盘低1.8%，PCE数据后一度下探46,075美元；以太坊约1,520美元，Coinbase涨1.18%至98.23美元，美国财政部当日敲定了州级稳定币发行人规则。

楼市是明显的弱项。11月新屋销售环比下降**11.1%**至年化**56.2万套**，远低于65万套的预期，10月数据下修至63.2万套，同比降25.8%，为2022年9月以来最低；中位价涨2.3%至41.18万美元，库存升至**10.1个月**，南部销量骤降22.5%。核心资本品订单环比降1.5%，亚特兰大联储GDPNow模型将四季度增速预估下调至1.5%。

| 指标 | 12月22日 | 12月23日 | 变动 |
| --- | --- | --- | --- |
| 上证指数 | 3,603.06 | 3,578.63 | -24.43 (-0.68%) |
| 深证成指 | 10,621.37 | 10,437.29 | -1.73% |
| 创业板指 | 2,284.84 | 2,227.33 | -2.52% |
| 标普500 | 7,318.07 | 7,378.44 | +60.37 (+0.82%) |
| 纳斯达克 | 24,745.98 | 25,028.96 | +282.98 (+1.14%) |
| 道琼斯 | 49,781.23 | 50,106.46 | +325.23 (+0.65%) |
| 人民币中间价 | 6.7060 | 6.7081 | -21基点 |
| 布伦特原油 | 93.90 | 90.65 | -3.25 (-3.46%) |

## 人民币6.7081、8部门民企新规与1.319万亿元的地量成交

A股12月23日低开低走。沪指跌**0.68%**报**3,578.63点**，深证成指跌1.73%报10,437.29点，创业板指跌2.52%报2,227.33点，科创50跌2.67%，北证50跌2.84%。沪深北三市成交额1.319万亿元，较前一日缩量约1,230亿元，全市场717只个股上涨、4,815只下跌，涨停与跌停均为35家。CPO、空间计算、半导体等AI硬件方向领跌，中际旭创创年内新低；银行、石油石化、煤炭、港口、高速公路逆势走强，光刻机概念中的东方嘉盛、华亚智能涨停。融资融券余额方面，12月22日为2.2231万亿元，较前一日减少85亿元。

政策面消息密集。国家发展改革委等八部门印发《关于完善民营企业参与国家重大项目建设长效机制的实施方案》，鼓励民企参与铁路、高速公路、机场、核电、水电、风光大基地、进口LNG接收储运等基础设施项目，支持发起人工智能、集成电路、具身智能、生物制造等重大项目，并可牵头承担量子科技、可控核聚变、生命科学等重大科技任务，严禁违法违规设置参与障碍。1—11月民间投资同比下降12.1%，方案能否奏效取决于项目清单和资金到位。

汇率与流动性方面，人民币对美元中间价报**6.7081**，调贬**21个基点**，但在岸人民币16时30分收报**6.70520**，对美元继续走强。央行开展1,170亿元隔夜逆回购（利率1.25%），对冲2,470亿元到期后单日净回笼**1,300亿元**，银行间资金面整体均衡。国家外汇管理局发布新规，自2027年2月1日起将跨境贸易外汇结算便利化试点推广至全国，优化贸易信贷报告，并为国际展会、赛事提供外汇绿色通道。

## 平安夜与年末日程：A股正常交易，美股提前收盘

12月24日为平安夜，A股正常交易，港股12月25日休市而A股不因圣诞节休市。美国股市24日提前至美东时间**13时**收盘（韩国时间25日03时），美债市场14时收盘，25日休市，28日恢复交易，12月31日正常交易。韩国股市25日休市，28日至30日为2026年最后三个交易日，29日为结算分红除权日。日本东京股市24日、25日正常交易，25日早间公布12月东京都区部CPI（核心预期3.2%，前值2.9%）。

> 通胀顽固到足以让1月加息概率停在85%，而贸易休战只把关税悬崖推到7月。12月23日真正变化的是两只AI权重股的价格和一笔39.4万亿韩元的买盘；在12月28日美国恢复发布数据之前，节前清淡的流动性将决定这轮反弹能否延续。"""

zh_sources = [
    {"name": "财联社 — 收评：双创指数均跌超2% 沪深两市成交额仅1.31万亿", "url": "https://www.cls.cn/detail/2570163", "note": "沪指 -0.68%、深成指 -1.73%、创业板指 -2.52%、成交额1.31万亿、超4,800只个股下跌"},
    {"name": "广发基金 — 12.23收评", "url": "https://www.gffunds.com.cn/tzgd/hgsy/201904/t20190408_350608.shtml", "note": "上证指数 3,578.63、深证成指 10,437.29、创业板指 2,227.33、成交额1.31万亿元、缩量1,230亿元、银行/石油石化/煤炭上涨"},
    {"name": "同花顺 — 12月23日收盘快讯", "url": "http://yuanchuang.10jqka.com.cn/20261223/c683184309.shtml", "note": "北证50 781.82 (-2.84%)、成交1.32万亿元 (-8.59%)、涨跌比717:4815"},
    {"name": "上海证券报 — A股市场震荡调整 光刻机概念走势活跃", "url": "https://www.cnstock.com/commonDetail/846470", "note": "成交13,190亿元、光刻机概念东方嘉盛/华亚智能涨停、安记食品2连板"},
    {"name": "同花顺(金投网) — 12月23日人民币对美元中间价报6.7081", "url": "https://fe.10jqka.com.cn/20261223/c683172652.shtml", "note": "中间价调贬21个基点、隔夜逆回购1,170亿元、利率1.25%"},
    {"name": "上海证券报 — 人民银行开展1170亿元隔夜逆回购操作 实现净回笼1300亿元", "url": "https://www.cnstock.com/commonDetail/846394", "note": "到期2,470亿元、净回笼1,300亿元"},
    {"name": "新华社 — China unveils new forex measures to cut costs for small firms, boost opening-up", "url": "https://english.news.cn/20261223/e706024d8b594f9fba4ce9363b3ef88b/c.html", "note": "外汇局新规、2027年2月1日施行、贸易结算便利化推广全国、贸易信贷报告优化"},
    {"name": "澎湃新闻 — 牛市早报｜完善民企参与国家重大项目长效机制实施方案印发", "url": "https://www.thepaper.cn/newsDetail_forward_34765797", "note": "八部门实施方案内容、商务部回应、1—11月汽车销量2,937.6万辆、新能源1,646.1万辆(+11.4%)、出口1,030.3万辆(+62.4%)"},
    {"name": "新华网(英文) — Unlocking investment potential, China moves to boost private participation in major national projects", "url": "https://english.news.cn/20261223/d797b5cfa89640edb19075e0fafd3fd8/c.html", "note": "铁路、公路、机场、核电、水电、风光基地、LNG、AI、集成电路、具身智能、生物制造、量子、可控核聚变"},
    {"name": "财新 — 财经早知道｜国家发改委：鼓励民营企业参与国家重大项目建设", "url": "https://finance.caixin.com/2026-12-23/102517971.html", "note": "1—11月民间投资同比下降12.1%、商务部强硬回应"},
    {"name": "CNBC — Stock market news for Dec. 23, 2026", "url": "https://www.cnbc.com/2026/12/22/stock-market-today-live-updates.html", "note": "标普500 7,378.44 (+0.82%)、纳指25,028.96 (+1.14%)、道指50,106.46 (+0.65%)、PCE与GDP数据、贸易休战延长"},
    {"name": "investingLive — Americas FX news wrap 23 Dec", "url": "https://investinglive.com/news/investinglive-americas-fx-news-wrap-23-dec-it-s-a-wrap-pce-inflation-remains-elevated-but-ai-stocks-rebound-ahead-of-christmas/", "note": "11月核心PCE 3.4%、1月加息概率约85%、5年期TIPS 240亿美元实际收益率2.712%"},
    {"name": "Newsquawk — US Market Wrap", "url": "https://www.newsquawk.com/headlines/us-market-wrap----stocks-gain-on-tech-rebound-despite-hot-leaning-pce", "note": "177个类别中56%涨幅超3%、核心服务剔除住房同比3.8%"},
    {"name": "MarketWatch — U.S. Stocks Rise as AI Optimism Returns", "url": "https://www.marketwatch.com/story/u-s-stocks-rise-as-ai-optimism-returns-07c67517", "note": "10年期5.027%、2年期4.865%、WTI 81.29美元(-3.6%)"},
    {"name": "Yahoo Finance — Stock market today: Dow, S&P 500, Nasdaq gain as tech rebounds, Anthropic stock surges", "url": "https://finance.yahoo.com/markets/live/stock-market-today-wednesday-december-23-dow-sp-500-nasdaq-090642629.html", "note": "英伟达+4%、Anthropic +10.92%至152.91美元"},
    {"name": "Financial News (en) — [New York Stocks] Turn Higher in a Day on Tech Rebound", "url": "https://en.fnnews.com/news/202612240623455105", "note": "VIX 15.70 (-9.51%)、英伟达140.81美元(+4.36%)、AMD +2.52%、博通+2.75%、美光-0.37%"},
    {"name": "CBS News — Trump says U.S. and China agreed to trade truce 6-month extension", "url": "https://www.cbsnews.com/news/trump-u-s-china-trade-truce-6-month-extension/", "note": "釜山协议、海湖庄园农业法案签署、避免进一步升级"},
    {"name": "AP — US and China agree to extend trade truce for 6 months", "url": "https://apnews.com/article/china-us-trade-truce-trump-35c0c1d24eaae230333cc930de3d7061", "note": "延长至2027年7月10日"},
    {"name": "Financial News (KR/News1) — Trump hints at veto of chip control bill", "url": "https://www.fnnews.com/news/202612240641318655", "note": "12月21日送交、签署期限2027年1月1日23:59、两院三分之二可推翻、MATCH 150天+90天、口袋否决、路透社稀土全面禁运评估"},
    {"name": "Reuters via CNBC — Oil prices settle 3% lower after Trump rules out immediate military action against Iran", "url": "https://www.cnbc.com/2026/12/23/oil-price-today-wti-brent-hormuz.html", "note": "WTI 81.29美元(-3.62%)、布伦特90.65美元(-3.46%)、EIA原油库存+82.8万桶至4.233亿桶"},
    {"name": "Bloomberg via Rigzone — Oil Falls as Trump Eases Iran Strike Fears", "url": "https://www.rigzone.com/news/oil_falls_as_trump_eases_iran_strike_fears-23-dec-2026-185394-article/", "note": "布伦特结束五日约13%涨幅、霍尔木兹油轮遇袭"},
    {"name": "US Census Bureau — New Residential Sales, November 2026", "url": "https://content.govdelivery.com/accounts/USCENSUS/bulletins/4377700", "note": "11月新屋销售56.2万套、环比-11.1%、10月下修至63.2万套"},
    {"name": "Reuters via CNBC — U.S. new home sales drop to more than four-year low in November", "url": "https://www.cnbc.com/2026/12/23/us-new-home-sales-drop-to-more-than-four-year-low-in-november.html", "note": "预期65万套、同比-25.8%、中位价41.18万美元、库存10.1个月、南部-22.5%"},
    {"name": "Gaitame.com — USD/JPY daily report, Dec 24, 2026", "url": "https://www.gaitame.com/media/entry/2026/12/24/061912", "note": "初请失业金18.1万、核心资本品订单-1.5%、1月加息概率83%→85%"},
    {"name": "韩国联合通讯社 — 韩国KOSPI涨0.97%至5,223.44点", "url": "https://www.yna.co.kr/view/AKR20261223132551008", "note": "机构净买入9,596亿韩元、外国人14个交易日来首次净买入、未来应对基金39.4万亿韩元、韩元1,338.9"},
]

zh_fact = {
    "title": "已核实与未能核实的内容",
    "note": """所有数据均为2026年12月23日（周三）收盘价与结算价，截至12月24日（周四）07:21（韩国时间）。韩国、中国、日本股市尚未开盘，美国于韩国时间12月24日06:00结束12月23日交易。涨跌幅为12月23日单日变动。

已核实：上证指数3,578.63（-24.43，-0.68%）、深证成指10,437.29（-1.73%）、创业板指2,227.33（-2.52%）、科创50 1,246.21（-2.67%）、北证50 781.82（-2.84%）、沪深北成交额约1.319万亿元（缩量约1,230亿元）、上涨717只、下跌4,815只、涨停35家、跌停35家；人民币中间价6.7081（调贬21个基点）、在岸价6.70520（16:30）、隔夜逆回购1,170亿元（1.25%）、净回笼1,300亿元；外汇局新规2027年2月1日施行；八部门民企实施方案；1—11月民间投资-12.1%、汽车销量2,937.6万辆、新能源1,646.1万辆（+11.4%，占56%）、出口1,030.3万辆（+62.4%）；美国11月PCE同比3.8%、核心3.4%、环比0.1%/0.2%、能源-4.6%、汽油-7.9%、超级核心+0.4%环比与3.8%同比、三季度GDP终值4.3%、初请失业金18.1万、核心资本品订单-1.5%、1月加息概率约85%；标普500 7,378.44（+60.37，+0.82%）、纳指25,028.96（+282.98，+1.14%）、道指50,106.46（+325.23，+0.65%）、罗素2000 2,688.78（+0.45%）、纳指100 27,865.04（+1.22%）、费城半导体9,831.26（+1.75%）、SOXX -0.4%、VIX 15.70（-1.65）、英伟达140.81美元（+4.36%）、AMD +2.52%、博通+2.75%、美光-0.37%、Anthropic 152.91美元（+10.92%，市值重回2万亿美元、单日约+2,010亿美元）；10年期美债约5.02%（盘中5.042%）、2年期4.865%、30年期5.423%、5年期TIPS 240亿美元实际收益率2.712%；美元指数106.34（+0.22%）、比特币约47,100美元；WTI 2月合约81.29美元（-3.05，-3.62%）、布伦特2月合约90.65美元（-3.25，-3.46%）、EIA原油库存+82.8万桶至4.233亿桶、钻机614台；11月新屋销售56.2万套（-11.1%，10月下修至63.2万套，同比-25.8%，中位价41.18万美元，库存10.1个月）；中美贸易休战延长至2027年7月10日；芯片法案12月21日送交、签署期限2027年1月1日23:59。

来源之间的差异：10年期美债收益率在各来源分别为5.016%（investingLive）、5.020%（Hyperdash）、5.027%（MarketWatch）、5.028%（Newsquawk），本文取5.02%。WTI跌幅路透/CNBC为-3.05美元（-3.62%），DTN对2月合约记为-2.93美元（-3.46%），本文采用路透，并注明部分媒体标注为1月合约。现货黄金有3,619.93美元（+0.55%，FXNX）与3,637美元（+0.81%，Hyperdash）两种收盘，本文写“约3,620美元”。纳斯达克100收盘一处为27,865.04（+1.22%），另一摘要为27,855.89，本文采用前者。融资余额2.2231万亿元为12月22日数据，来自微博财经汇总，未与交易所公告逐项核对。

未能核实：特朗普是否签署、否决或口袋否决芯片法案（截至韩国时间12月24日07:21未定）；中国稀土限制的具体措施（官方未公布）；未来应对基金的实际买入标的与执行速度；12月24日美国初请失业金（文中18.1万为12月23日公布的当周数据）；日本11月企业服务价格指数与12月东京CPI实际值（仅有预期）；12月23日迪拜原油官价（韩国石油公社仅公布至12月22日）。"""
}

zh = {
    "title": zh_title,
    "deck": zh_deck,
    "summary": zh_summary,
    "tags": ["上证指数", "创业板指", "核心PCE", "美联储", "中美贸易休战", "出口管制", "稀土", "人民币中间价", "逆回购", "外汇局", "民营经济", "国际油价", "新能源汽车"],
    "author": "Insight Brief 编辑部",
    "authorRole": "产业与政策组",
    "readMinutes": 11,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "本文仅供信息参考，不构成投资建议。数据可能因官方后续发布而修正。",
    "sources": zh_sources,
    "factCheck": zh_fact,
    "body": zh_body,
}

# ───────────────────────────── 日本語 ─────────────────────────────
ja_title = "コアPCE3.4%・1月利上げ確率85%、それでもNY株は反発——12月24日 産業12選"
ja_deck = ("米11月コアPCEは前年比3.4%と3年ぶり高水準、1月利上げ確率は85%に上昇したが、米国株は反発しS&P500は0.82%高の7,378.44、"
           "ナスダックは1.14%高の25,028.96だった。米中は貿易休戦を2027年7月10日まで6カ月延長し、WTIは3.62%安の81.29ドル。"
           "東京は日経平均60,196.63（-1.34%）と続落したが、夜間先物は61,050円と反発した。")
ja_summary = [
    "23日の東京市場で日経平均は816円97銭（1.34%）安の6万196円63銭と続落し、TOPIXは0.56%安の3,899.59と5営業日ぶり反落した。東証プライム売買代金は6兆2,437億円と4月7日以来の低水準で、アドバンテストが6%近く下落するなど半導体装置株が売られた。",
    "米11月コアPCEは前年比3.4%と2023年11月以来の高水準、ヘッドラインは3.8%で予想を上回り、1月利上げ確率は85%に上昇した。それでもS&P500は7,378.44（+0.82%）、ナスダックは25,028.96（+1.14%）、ダウは50,106.46（+0.65%）と反発し、SOXは1.75%高。米中は貿易休戦を2027年7月10日まで延長した。",
    "WTI2月物は3.62%安の81.29ドル、ブレントは3.46%安の90.65ドルで5日続伸を止めた。円相場は17時161円72〜73銭と反落し、10年債利回りは2.725%に上昇。政府の2027年度予算案は一般会計151.7兆円と過去最大になる見通しで、25日の閣議決定を待つ。",
]
ja_body = r"""12月24日（木）07:21、ソウル・上海・東京は寄り付き前で、ニューヨークは23日の取引を終えた。米11月コアPCEは前年比**3.4%**と3年ぶり高水準、1月利上げ確率は85%に上昇したが、米国株は反発した。**S&P500は7,378.44（+0.82%）**、**ナスダックは25,028.96（+1.14%）**、**ダウは50,106.46（+0.65%）**。エヌビディアとアンソロピックの戻り、原油の3%超の下落、そして23日夜の米中貿易休戦の6カ月延長が支えた。東京の日経平均は23日**60,196.63（-1.34%）**と続落したが、大証夜間の先物は61,050円と反発して引けた。

:::cardnews 2026-12-24

## NY株反発を支えた二つの名前——アンソロピック+10.9%、エヌビディア+4.4%

アンソロピックは23日**10.92%高**の**152.91ドル**と急反発し、時価総額は**2兆ドル**台を回復した。1日で約2,010億ドルの増加で、ナスダック100採用後最初の2日間の下げ（約11%）の大半を取り戻した。ジェフリーズは投資判断「買い」と目標株価165ドルを維持し、ヨークビル・アイブスのダン・アイブス氏は200ドルの強気シナリオを示した。12月21日に投入した新モデル「Claude Opus 5.6」「Sonnet 5.6」が材料で、1月5日には最大3億300万株のロックアップ解除が控える。

エヌビディアは**4.36%高**の**140.81ドル**だった。S&Pグローバルが長期格付けをAAからAA-に引き下げ、Jetsonチップがロシアのドローンに搭載されていたとの報道があった翌日で、最大の下げから戻した。AMDは2.52%高の487.62ドル、ブロードコムは2.75%高の399.65ドル、マイクロンは0.37%安の771.03ドル。フィラデルフィア半導体指数（SOX）は**1.75%高**の9,831.26と前日の4.57%安を戻したが、iシェアーズ・半導体ETF（SOXX）は0.4%安と銘柄差が残った。ラッセル2000は0.45%高、ナスダック100は1.22%高、VIXは1.65低下の**15.70**だった。

## 3.4%と85%——2026年最後の物価指標

米商務省経済分析局が23日発表した11月PCE価格指数は前年比**3.8%**上昇（予想3.7%）で、10月は3.9%へ上方改定された。食品とエネルギーを除くコアは前年比**3.4%**（予想3.3%）、前月比**0.2%**と4カ月連続で伸び、2023年11月以来の高水準となった。ガソリンが7.9%下落しエネルギー財・サービスは4.6%下がったが、住居費を除くコアサービスは前月比0.4%、前年比3.8%と2024年3月以来の高さだった。ダラス連銀の刈り込み平均では177品目中56%の価格カテゴリーが前年比3%以上と年内で最も広い。個人所得は0.3%増、消費は0.4%増、貯蓄率は4.2%。

7—9月期GDP確報値は年率**4.3%**で据え置かれ、新規失業保険申請は18万1,000件だった。FF金利先物は1月26〜27日会合での25bp利上げ確率を**85%**（発表前は約83%）に高め、2027年中に2〜3回の利上げを織り込む。米10年債利回りは一時**5.042%**と12月7日以来の高さまで上昇した後、**5.02%**前後で終え、2年債は**4.865%**、30年債は**5.423%**。財務省は5年物物価連動債（TIPS）240億ドルを実質利回り**2.712%**（2008年以来の高さ）で入札し、応札は入札前水準を1.3bp下回った。

## 7月10日と1月1日——逆向きに進む二つの時計

ベッセント米財務長官とグリアUSTR代表は23日、2027年1月10日に期限切れとなる米中貿易休戦（釜山合意）を6カ月延長し、**2027年7月10日**までとすると共同声明を出した。トランプ大統領はフロリダ州マー・ア・ラゴの農業法案署名式で「双方は追加のエスカレーション（関税だ）を避ける」と確認した。2025年10月の釜山合意は、米側の対中関税の引き上げ見送りと引き換えに、中国側がレアアース輸出規制を緩め米国産農産物の購入を約束したもので、今回の延長で関税・レアアース・農産物の三本柱が少なくとも夏までもつ。

もう一つの時計は議会が送った法案だ。上院が20日、下院が21日に331対0で可決した輸出管理近代化法案は、AI監視法、MATCH法、チップセキュリティ法などを束ね、21日にトランプ大統領へ送達された。署名か拒否権の期限は**2027年1月1日23時59分**で、議会休会中に放置すればポケット拒否権で廃案になり得る。大統領はWSJとのインタビューで「大規模な貿易戦争と、それより悪い事態を招きかねない」「半導体市場は崩壊している」と述べ、最先端AIチップだけを規制し残りは売るべきだと主張した。拒否権を出しても両院の3分の2で覆る。中国商務省は「断固たる措置」を警告し、ロイターは中国が全面輸出禁止を含む広範なレアアース規制や、中国産レアアースを使った外国製半導体製造装置への規制を検討していると報じた。署名されてもMATCH法は同盟国に150日の猶予とさらに90日の延長を認めており、実際の施行は2027年末までずれ込む可能性がある。

## 原油-3.6%と円相場161円台後半——エネルギーと為替

WTI2月物は**3.05ドル（3.62%）安**の**1バレル=81.29ドル**、ブレント2月物は**3.25ドル（3.46%）安**の**90.65ドル**で清算され、ブレントは約13%上げた5日続伸を止めた。トランプ大統領がイスラエルのアイゼンコット首相との会談後、イランへの即時の軍事行動計画はないと述べた。EIAは原油在庫が**82万8,000バレル増**の4億2,330万バレルと発表し、米国の掘削リグ稼働数は2基増の614基と2024年4月以来の高水準だった。ホルムズ海峡での油輪攻撃は続いたが、市場はイラン・プレミアムを一時的とみなした。

為替ではドル指数が0.22%高の**106.34**と12月16日の52週高値106.65まで0.3%に迫り、ドル円は**161.82円**近辺。金現物は約0.8%高の1オンス3,620ドル前後だった。ビットコインは**4万7,100ドル**前後で横ばい、PCE発表後に一時4万6,075ドルまで下げた。イーサは約1,520ドル、コインベースは1.18%高の98.23ドル。財務省は同日、州認可ステーブルコイン発行体の規則を最終決定した。

## 東京の23日——半導体装置に売り、石油・海運に買い

日経平均は**816円97銭（1.34%）安**の**6万196円63銭**と続落し、安値圏で引けた。TOPIXは**21.92ポイント（0.56%）安**の3,899.59と5営業日ぶりに反落し、JPXプライム150は0.78%安の1,624.81。東証プライムの売買代金は**6兆2,437億円**と4月7日以来の低水準で、値下がり764銘柄が値上がり712銘柄を上回った。アドバンテストが6%近く下落し、東京エレクトロン、スクリーン、コクサイエレクトロニクス、レーザーテックが下げ、日経半導体株指数は1.90%安の17,151.38。一方で石油・石炭、海運、鉱業が上昇し、トヨタ、テルモ、リクルート、三井物産、キオクシア、川崎汽船が買われた。米中対立への警戒が半導体に集中し、業種構成が指数の下げを和らげた。

## クリスマスイブの東京と年末日程

政府の2027年度予算案は一般会計総額が**151.7兆円**と過去最大になり、2026年度当初予算（122兆円）から約24.3%増える。高市早苗首相は23日、歳出規模がほぼ固まったと表明し、税収は**100兆円**に迫り、新規国債発行は**39.5兆円**に抑える方針を示した。成長戦略など投資関連に13兆円以上を配分し、基金を見直す「日本版政府効率化」で3兆円以上を国庫に戻す。予算案は25日の閣議で決定される。

日銀は23日、10月29〜30日分の金融政策決定会合議事要旨を公表し、政策委員が利上げ継続の必要性で一致し、一部委員が中立金利水準まで速やかに利上げすべきだと示した。日銀は18日に政策金利を1.25%から**1.5%**へ引き上げた（賛成7・反対2）。植田和男総裁は24日12時45分に経団連審議員会で講演する。24日は午前8時50分に11月企業向けサービス価格指数（予想前年比**+4.0%**、10月4.2%）、午前10時30分に2年物国債入札、25日朝には12月の東京都区部CPI（コア予想**+3.2%**、前月2.9%）が発表される。

| 指標 | 12月22日 | 12月23日 | 変動 |
| --- | --- | --- | --- |
| 日経平均 | 61,013.60 | 60,196.63 | -816.97 (-1.34%) |
| TOPIX | 3,921.51 | 3,899.59 | -21.92 (-0.56%) |
| S&P500 | 7,318.07 | 7,378.44 | +60.37 (+0.82%) |
| ナスダック | 24,745.98 | 25,028.96 | +282.98 (+1.14%) |
| SOX | 9,662.63 | 9,831.26 | +168.63 (+1.75%) |
| 米10年債 | 5.011% | 5.02% | +1bp前後 |
| ドル円(17時) | 161.53〜55 | 161.72〜73 | +0.20円 |
| 日本10年債 | 2.710% | 2.725% | +0.015% |
| WTI(2月物) | 84.34ドル | 81.29ドル | -3.05 (-3.62%) |
| ブレント(2月物) | 93.90ドル | 90.65ドル | -3.25 (-3.46%) |

24日の東京は通常取引で、大納会は12月30日、12月31日から1月3日まで休場となる。米国は24日が短縮取引（株式は東部時間13時、債券は14時、日本時間25日3時〜4時）で、25日は休場、28日に再開する。韓国は25日休場で、28〜30日が年内最後の取引。日本は25日も売買があり、朝に東京都区部CPIを発表する。年内の現物株受渡しを年内に終えるには、T+2決済の関係で12月28日の約定が目安となる。

> コアPCE3.4%は1月利上げ確率を85%に押し上げたが、株を支えたのは2銘柄の戻りと原油安、そして7月10日までの休戦延長だった。米国の主要指標が28日まで途切れる年末薄商いでは、東京は先物とアジア株、そして植田総裁の発言に反応しやすい。"""

ja_sources = [
    {"name": "日本経済新聞 — 日経平均大引け 続落 816円安の6万196円", "url": "https://www.nikkei.com/article/DGXZQOFL235TT0T21C26A2000000/", "note": "日経平均60,196.63（-816.97、-1.34%）"},
    {"name": "日本経済新聞 — 東証大引け 日経平均は続落 816円安、米輸出規制で中国の報復警戒", "url": "https://www.nikkei.com/article/DGXZQOFL235UK0T21C26A2000000/", "note": "TOPIX 3,899.59（-21.92、-0.56%）、JPXプライム150 1,624.81、売買代金6兆2,437億円、値上がり712・値下がり764、アドバンテスト6%近く安"},
    {"name": "日本経済新聞 — 外為17時 円相場、反落 161円台後半 米利上げ継続観測が重荷", "url": "https://www.nikkei.com/article/DGXZQOFL236QF0T21C26A2000000/", "note": "17時161円72〜73銭（+20銭）、ユーロ172円73〜76銭"},
    {"name": "日本経済新聞 — マーケット（12/23〜24）", "url": "https://www.nikkei.com/markets/", "note": "大証夜間先物61,050円（+820円）、SOX 9,831.265（+1.74%）、日経半導体株指数17,151.38（-1.90%）、長期金利2.725%（+0.015）、24日7:12ドル円161.71〜77銭"},
    {"name": "NHK — 来年度予算案固まる 一般会計は過去最大 税収も過去最高に", "url": "https://news.web.nhk/newsweb/na/nd-20261223de96560", "note": "2027年度予算案、一般会計151兆円台、税収過去最高、新規国債39兆円台"},
    {"name": "ニュース1(フィナンシャルニュース) — 日 2027회계연도 예산안 151조7000억엔", "url": "https://www.fnnews.com/news/202612231607385931", "note": "151兆7,000億円（+24.3%）、税収100兆円接近、新規国債39兆5,000億円、投資関連13兆円以上、基金3兆円以上を国庫へ、25日閣議"},
    {"name": "OANDA — 東京マーケットダイジェスト・23日", "url": "https://www.oanda.jp/lab-education/market_news/mn_1050342_202612231540/", "note": "新発10年債2.730%（+0.020%）、TOPIX 3,899.59、ドル円161.71"},
    {"name": "外為どっとコム — 【今日のドル円】2026年12月24日", "url": "https://www.gaitame.com/media/entry/2026/12/24/061912", "note": "米時間161.945→161.558円、コアPCE3.4%、1月利上げ確率83%→85%、新規失業保険申請18.1万件、コア資本財-1.5%、10月会合議事要旨、24日の休場・短縮取引一覧"},
    {"name": "松井証券 — 明日の経済スケジュール（12月24日）", "url": "https://finance.matsui.co.jp/news/652452/index", "note": "企業向けサービス価格指数8:50、2年国債入札10:30、植田総裁講演12:45、景気動向指数改定14:00、米新規失業保険申請22:30"},
    {"name": "investingLive — Economic and event calendar in Asia Thursday, December 24, 2026: BOJ Gov Ueda speaks", "url": "https://investinglive.com/central-banks/economic-and-event-calendar-in-asia-thursday-december-24-2026-boj-governor-ueda-speaks/", "note": "11月サービスPPI予想+4.0%、12月都区部コアCPI予想+3.2%、12月18日1.5%（7-2）"},
    {"name": "CNBC — Stock market news for Dec. 23, 2026", "url": "https://www.cnbc.com/2026/12/22/stock-market-today-live-updates.html", "note": "S&P500 7,378.44（+0.82%）、ナスダック25,028.96（+1.14%）、ダウ50,106.46（+0.65%）、PCE 3.8%/3.4%、GDP 4.3%"},
    {"name": "MarketWatch — U.S. Stocks Rise as AI Optimism Returns", "url": "https://www.marketwatch.com/story/u-s-stocks-rise-as-ai-optimism-returns-07c67517", "note": "2年債4.865%、10年債5.027%、30年債5.425%、WTI 81.29ドル（-3.6%）"},
    {"name": "investingLive — Americas FX news wrap 23 Dec", "url": "https://investinglive.com/news/investinglive-americas-fx-news-wrap-23-dec-it-s-a-wrap-pce-inflation-remains-elevated-but-ai-stocks-rebound-ahead-of-christmas/", "note": "1月利上げ確率約85%、5年TIPS240億ドル・実質2.712%、ラッセル2000 2,688.78、ナスダック100 27,865.04"},
    {"name": "Newsquawk — US Market Wrap", "url": "https://www.newsquawk.com/headlines/us-market-wrap----stocks-gain-on-tech-rebound-despite-hot-leaning-pce", "note": "177品目中56%が3%以上、スーパーコア+0.36%前月比・3.8%前年比"},
    {"name": "Yahoo Finance — Stock market today: Dow, S&P 500, Nasdaq gain as tech rebounds, Anthropic stock surges", "url": "https://finance.yahoo.com/markets/live/stock-market-today-wednesday-december-23-dow-sp-500-nasdaq-090642629.html", "note": "アンソロピック+10.92% 152.91ドル、ロックアップ1月5日最大3億300万株"},
    {"name": "stockanalysis.com — Anthropic rebounds 10% to retake $2T market cap", "url": "https://stockanalysis.com/news/anthropic-jumps-10-percent-back-above-2-trillion/", "note": "時価総額2兆ドル回復（約+2,010億ドル）、ジェフリーズ165ドル、アイブス200ドル、12月18日終値155.07ドル"},
    {"name": "Financial News (en) — [New York Stocks] Turn Higher in a Day on Tech Rebound... Nvidia Surges 4.4%", "url": "https://en.fnnews.com/news/202612240623455105", "note": "VIX 15.70（-1.65、-9.51%）、エヌビディア140.81ドル（+4.36%）、AMD +2.52%、ブロードコム+2.75%、マイクロン-0.37%、SKハイニックスADR +1.72%"},
    {"name": "Investor's Business Daily — Stock Market Today: Dow Climbs As U.S.-China Extend Trade Truce", "url": "https://www.investors.com/market-trend/stock-market-today/dow-jones-sp500-nasdaq-inflation-anthropic-stock-ant/", "note": "SOXX -0.4%、S&P500は200日線の0.4%下、S&PグローバルAA→AA-"},
    {"name": "CBS News — Trump says U.S. and China agreed to trade truce 6-month extension", "url": "https://www.cbsnews.com/news/trump-u-s-china-trade-truce-6-month-extension/", "note": "釜山合意、マー・ア・ラゴ、追加エスカレーション回避"},
    {"name": "AP — Trump administration says the US and China have agreed to extend their trade truce for 6 months", "url": "https://apnews.com/article/china-us-trade-truce-trump-35c0c1d24eaae230333cc930de3d7061", "note": "2027年7月10日まで延長"},
    {"name": "Financial News (KR/News1) — Trump hints at veto of chip control bill", "url": "https://www.fnnews.com/news/202612240641318655", "note": "12月21日送達、署名期限2027年1月1日23:59、両院3分の2で再可決、MATCH 150日+90日、ポケット拒否権、ロイターの中国レアアース全面禁止検討報道"},
    {"name": "Reuters via CNBC — Oil prices settle 3% lower after Trump rules out immediate military action against Iran", "url": "https://www.cnbc.com/2026/12/23/oil-price-today-wti-brent-hormuz.html", "note": "WTI 81.29ドル（-3.62%）、ブレント90.65ドル（-3.46%）、EIA在庫+82.8万バレル・4億2,330万バレル"},
    {"name": "Bloomberg via Rigzone — Oil Falls as Trump Eases Iran Strike Fears", "url": "https://www.rigzone.com/news/oil_falls_as_trump_eases_iran_strike_fears-23-dec-2026-185394-article/", "note": "ブレント5日続伸（約13%）停止、ホルムズ海峡の油輪攻撃"},
    {"name": "US Census Bureau — New Residential Sales, November 2026", "url": "https://content.govdelivery.com/accounts/USCENSUS/bulletins/4377700", "note": "11月56万2,000戸（-11.1%）、10月63万2,000戸へ改定"},
    {"name": "Reuters via CNBC — U.S. new home sales drop to more than four-year low in November", "url": "https://www.cnbc.com/2026/12/23/us-new-home-sales-drop-to-more-than-four-year-low-in-november.html", "note": "予想65万戸、前年比-25.8%、中央値41万1,800ドル、在庫10.1カ月、南部-22.5%"},
    {"name": "聯合ニュース — コスピ0.97%高の5,223.44", "url": "https://www.yna.co.kr/view/AKR20261223132551008", "note": "機関+9,596億ウォン、外国人14営業日ぶり買い越し、未来対応基金39.4兆ウォン、ウォン1,338.9"},
    {"name": "聯合ニュース — 公共機関174機関が地方移転", "url": "https://www.yna.co.kr/view/AKR20261223050651001", "note": "世宗27（韓国銀行含む）、全北15（農協中央会）、釜山14（KOTRA）など、2027年下半期開始"},
]

ja_fact = {
    "title": "確認したことと確認できなかったこと",
    "note": """すべての水準は2026年12月23日（水）の終値・清算値で、12月24日（木）07:21（韓国時間）時点です。韓国・中国・日本は寄り付き前、米国は12月23日の取引を韓国時間12月24日06:00に終了しました。騰落率は12月23日単日です。

確認したこと：① 日経平均60,196.63（-816.97、-1.34%、続落）、TOPIX 3,899.59（-21.92、-0.56%）、JPXプライム150 1,624.81（-0.78%）、東証プライム売買代金6兆2,437億円・値上がり712・値下がり764、アドバンテスト約6%安、東エレク・スクリン・コクサイエレ・レーザーテク安、トヨタ・テルモ・リクルート・三井物産・キオクシア・川崎汽船高、日経半導体株指数17,151.38（-1.90%）② 米S&P500 7,378.44（+60.37、+0.82%）、ナスダック25,028.96（+282.98、+1.14%）、ダウ50,106.46（+325.23、+0.65%、9営業日ぶり5万ドル台）、ラッセル2000 2,688.78（+0.45%）、ナスダック100 27,865.04（+1.22%）、SOX 9,831.26（+168.63、+1.75%）、SOXX -0.4%、VIX 15.70（-1.65、-9.5%）、エヌビディア140.81ドル（+4.36%）、AMD 487.62ドル（+2.52%）、ブロードコム399.65ドル（+2.75%）、マイクロン771.03ドル（-0.37%）、SKハイニックスADR 127.49ドル（+1.72%）、アンソロピック152.91ドル（+10.92%、時価総額2兆ドル回復・約+2,010億ドル）、2年債4.865%・10年債約5.02%（一時5.042%）・30年債5.423%、5年TIPS240億ドル・実質2.712%、ドル指数106.34（+0.22%）、ビットコイン約4万7,100ドル ③ 米11月PCEヘッドライン+0.1%前月比・+3.8%前年比（10月3.9%へ改定）、コア+0.2%・+3.4%（2023年11月以来の高さ）、エネルギー-4.6%・ガソリン-7.9%、スーパーコア+0.4%前月比・+3.8%前年比、7—9月期GDP確報4.3%、新規失業保険申請18.1万件、コア資本財-1.5%、1月利上げ確率約85% ④ 米中貿易休戦を2027年7月10日まで6カ月延長（ベッセント・グリア共同声明）、トランプ氏のWSJ発言、12月21日送達・署名期限2027年1月1日23:59、MATCH法150日+90日猶予、ロイターの中国レアアース全面禁止検討報道 ⑤ WTI2月物81.29ドル（-3.05、-3.62%）、ブレント2月物90.65ドル（-3.25、-3.46%）、EIA原油在庫+82.8万バレル・4億2,330万バレル、リグ614基、ブレント5日続伸（約13%）停止 ⑥ 11月新築住宅販売56万2,000戸（-11.1%、10月63万2,000戸へ改定、前年比-25.8%、中央値41万1,800ドル、在庫10.1カ月、南部-22.5%）⑦ 円相場17時161.72〜73銭（+20銭）、24日7:12 161.71〜77銭、ユーロ円172円73銭前後、新発10年債2.725%（+0.015%、17:45）、大証夜間先物61,050円（+820円）、2027年度予算案一般会計151.7兆円・新規国債39.5兆円、日銀10月会合議事要旨、12月18日1.5%（7-2）⑧ 韓国KOSPI 5,223.44（+0.97%）、コスダック740.53（-0.50%）、公共機関174機関移転、韓国銀行金融安定報告書、12月消費者心理指数102.0 ⑨ 中国上海総合3,578.63（-0.68%）、深セン成分10,437.29（-1.73%）、創業板2,227.33（-2.52%）、人民元中間値6.7081（21ポイント安）、純回収1,300億元。

数値の食い違い：米10年債利回りは5.016%（investingLive）、5.020%（Hyperdash）、5.027%（MarketWatch）、5.028%（Newsquawk）とあり、本文は5.02%とした。WTIはロイター・CNBCが-3.05ドル（-3.62%）、DTNが2月物で-2.93ドル（-3.46%）としており、ロイターを採用した（1月物表記の媒体もある）。金現物は3,619.93ドル（+0.55%、FXNX）と3,637ドル（+0.81%、Hyperdash）があり「3,620ドル前後」とした。ナスダック100は27,865.04（+1.22%）と27,855.89の記載が併存し前者を採用。日本10年債は2.725%（日経17:45）と2.730%（OANDA）を併記。ドル円17時は161.72〜73銭（日経）と161.70〜80銭（FISCO）。韓国公共機関の地域別合計は世宗27のうち釜山移転2機関が重複するため純計174。

確認できなかったこと：トランプ大統領のチップ法案への署名・拒否権の判断（韓国時間12月24日07:21時点で未定）、中国の具体的な対抗措置・レアアース規制の内容（公式発表なし）、未来対応基金の実際の買付銘柄・執行ペース、12月24日の米新規失業保険申請（引用した18.1万件は12月23日発表分）、11月企業向けサービス価格指数・12月都区部CPIの実績（予想のみ）、12月23日のドバイ原油公示価格（韓国石油公社は12月22日まで）。"""
}

ja = {
    "title": ja_title,
    "deck": ja_deck,
    "summary": ja_summary,
    "tags": ["日経平均", "TOPIX", "半導体輸出管理", "コアPCE", "米利上げ", "アンソロピック", "エヌビディア", "米中休戦", "WTI", "円相場", "日銀", "2027年度予算", "東京都区部CPI"],
    "author": "インサイト・ブリーフ編集部",
    "authorRole": "産業・政策チーム",
    "readMinutes": 11,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "本記事は情報提供を目的としており、投資勧誘ではありません。数値は後の公式発表で修正されることがあります。",
    "sources": ja_sources,
    "factCheck": ja_fact,
    "body": ja_body,
}

i18n = {
    "note": "4개 언어 카드뉴스와 기사는 국가별로 다른 내용을 담습니다. 이 파일은 en·zh·ja 원고이며 한국어 원문과 함께 data/articles.{lang}.json에 반영됩니다.",
    "en": en, "zh": zh, "ja": ja,
}

for L in ("en", "zh", "ja"):
    b = i18n[L]["body"]
    assert not re.search(r"[\uac00-\ud7a3]", b), L
    assert ":::cardnews 2026-12-24" in b, L
    assert len(re.findall(r"^## ", b, re.M)) >= 5, (L, len(re.findall(r"^## ", b, re.M)))
    assert b.count("\n> ") == 1, L
    assert b.count("\n| ---") == 1, L
    for key in ("title", "deck"):
        assert not re.search(r"[\uac00-\ud7a3]", i18n[L][key]), (L, key)
    for s in i18n[L]["summary"]:
        assert not re.search(r"[\uac00-\ud7a3]", s), L

out = os.path.join(ROOT, "_i18n_1224.json")
json.dump(i18n, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
for L in ("en", "zh", "ja"):
    print(L, "len", len(i18n[L]["body"]), "headings", len(re.findall(r"^## ", i18n[L]["body"], re.M)))
