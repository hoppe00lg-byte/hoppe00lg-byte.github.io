#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-22 산업 데일리 12선 — 외국어 원고(en·zh·ja) 생성."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "industry-daily-12-20261222"

# ───────────────────────────── English ─────────────────────────────
en_body = r"""Tuesday morning in Asia opens with Monday's US close still in the tape. The S&P 500 finished Dec 21 at 7,349.16, up 0.66% for a fourth straight gain and its best four-session run since April 2025. The Nasdaq Composite added 0.52% to 25,017.28 and the Dow rose 0.45% to 49,799.83. The catch was in rates: the 10-year Treasury yield climbed back above 5% to 5.016%, gold fell 1.05% and bitcoin dropped 3.4%. Hours later, at about 06:36 KST on Tuesday (4:36 p.m. ET Monday), the US House voted 331-0 to pass a package of China chip export controls and sent it to President Trump's desk.

:::cardnews 2026-12-22

## A fourth straight S&P gain — 7,349.16, and a 10-year back above 5%

The S&P 500 added 47.83 points to 7,349.16, its fourth consecutive advance and the largest four-session gain since April 2025. The Dow gained 225.20 points to 49,799.83 and the Nasdaq Composite rose 129.10 points to 25,017.28, still 9.4% below its October record. A report that pension funds would buy tens of billions of dollars of US equities by month-end helped offset the rise in yields, and every major sector except parts of technology participated.

The bond market was less relaxed. The 10-year yield rose 3.7 basis points to 5.016%, the 2-year added 4.3bp to 4.860% and the 30-year reached 5.401%. The dollar index slipped 0.10% to 106.19 even as yields rose — an unusual pairing that puts the inflation worry squarely in bonds rather than currencies. Markets are pricing roughly 84% odds of a January hike after the Fed lifted its target range to 4.00-4.25% on Dec 9. New York Fed President John Williams said on Dec 18 that AI-related investment is adding to inflation pressure and that policy needs somewhat more tightening.

## House passes the chip export-control package 331-0

The House approved the Export Controls Modernization Act package 331-0 under suspension of the rules on the House's final scheduled day before a Democratic-controlled Congress begins on Jan 3. The Senate cleared the same package by unanimous consent early Sunday. The bills include AI OVERWATCH, which gives Congress more oversight of advanced AI chip export licensing; the Chip Security Act, which requires restricted chips to carry mechanisms to detect diversion; the MATCH Act, which pushes allies such as Japan and the Netherlands to match US controls on chipmaking equipment; and measures on distillation of leading AI models and stiffer penalties for export violations.

The trigger was bipartisan concern over how Nvidia's advanced chips kept reaching China, and over Commerce Secretary Howard Lutnick's enforcement record at a Senate hearing last week. Lawmakers had tried to fold the measures into the National Defense Authorization Act, then moved them separately as the NDAA stalled. Trump's signature is the last step; the implementing rules will determine how far the MATCH provisions reach into allied equipment and materials suppliers.

## Anthropic's Nasdaq-100 debut: minus 4.2%

Anthropic joined the Nasdaq-100 before Monday's open under fast-entry rules, replacing CoreWeave, and closed 4.2% lower after falling as much as 10% intraday. The slide followed criticism of the company's decision to restrict Claude's ability to help train competing AI models, ending a six-day rally. CoreWeave rose about 2% after Cantor Fitzgerald named it one of five top 2027 neocloud picks, though those gains faded for the group by the close.

Passive demand from index funds could not offset the drawdown: Anthropic's first day as a constituent showed how quickly the market now re-prices any change in its model-access policy. Alphabet rose 2.7% and Meta 1.4%, lifting the S&P 500 communication services sector 1.95%, while Microsoft added about 1.7% and Amazon 1%.

## The chip divide: SOX down, equipment sold, Micron cut

The Philadelphia Semiconductor Index fell about 1.4% even as the broader market rose. KLA dropped more than 5%, Applied Materials and Lam Research each fell more than 4%, and Astera Labs lost almost 9%. Micron slipped about 2% after Argus Research cut its price target to $1,200 from $1,500. Broadcom rose about 1.2% and Nvidia was little changed.

The export bill had already passed the Senate when the week began, so the Monday trade in chips was cautious rather than panicked. The bigger question is whether the MATCH Act and its licensing rules slow equipment shipments to China enough to hurt suppliers in Korea, Japan and the Netherlands, and whether tighter Chinese capacity growth becomes a medium-term benefit for the remaining memory makers.

## Wednesday's PCE and the 84% January bet

The BEA releases November personal consumption expenditures at 8:30 a.m. ET Wednesday, together with the third estimate of third-quarter GDP, durable goods, personal income and spending, and new home sales. Economists polled by Reuters expect core PCE to rise 0.2% m/m, with the annual core rate at 3.3% and headline inflation at 3.7%, down from 3.8% in October. The Cleveland Fed's nowcast is hotter: 0.25% m/m and 3.4% year over year.

Before that, Tuesday brings the Conference Board's December consumer confidence index at 10:00 a.m. ET, forecast near 101.5-101.6 after November's 103.3; the Richmond Fed manufacturing index (forecast 4-5); and a 20-year Treasury auction at 1:00 p.m. ET. The Fed lifted rates 25bp to 4.00-4.25% on Dec 9, and markets price about two more hikes in 2027, with January the first live meeting. A core print at or above 3.4% would harden that case in a thin week; a soft print would offer the rally a fifth day.

## What else moved: oil, gold, bitcoin, single names

Oil rose as attacks on shipping continued. The expiring January WTI contract settled 69 cents higher at $81.94 a barrel; the more active February contract traded in the $81.6 area. ICE February Brent added 59 cents, or 0.66%, to $90.61. A bulk carrier and a tanker were reported hit near the Strait of Hormuz and Houthi forces struck Saudi Arabia's Jazan port, keeping a supply-risk premium against 2027 surplus forecasts from Goldman Sachs, Bank of America and the IEA.

Spot gold fell $38.59, or 1.05%, to $3,619.31 an ounce and silver dropped 1.99% to $42.03 as the 10-year yield retook 5%. Bitcoin traded near $44,819, down 3.42%, giving back its weekend gains and slipping below its 100- and 200-hour moving averages; ether fell to about $1,482. The VIX finished at 16.94.

Among single names, Vistra rose 6.2% and X-Energy 7.5% on a joint development agreement for an Amazon-backed nuclear project. AST SpaceMobile jumped more than 24% after AT&T, T-Mobile and Verizon chose it as their first direct-to-device satellite partner. Viking Therapeutics fell 25% after AbbVie licensed an obesity drug from China's Raynovent, ending takeover speculation.

## The four-day week ahead

This is a holiday-shortened week. Tuesday holds consumer confidence, the Richmond Fed and the 20-year auction; Wednesday's 8:30 a.m. ET cluster carries PCE, final Q3 GDP (forecast 4.3%), durable goods, personal income and spending, and new home sales, with the crude inventory report at 10:30 a.m. ET; Thursday the NYSE closes at 1 p.m. ET and bonds at 2 p.m. ET; and markets are shut Friday for Christmas.

| Gauge | Dec 18 | Dec 21 | Change |
| --- | --- | --- | --- |
| S&P 500 | 7,301.33 | 7,349.16 | +47.83 (+0.66%) |
| Nasdaq Composite | 24,888.18 | 25,017.28 | +129.10 (+0.52%) |
| Dow Jones | 49,574.63 | 49,799.83 | +225.20 (+0.45%) |
| US 10-year yield | 4.975% | 5.016% | +3.7bp |
| US 2-year yield | 4.81% | 4.860% | +4.3bp |
| Dollar index | 106.33 | 106.19 | -0.10% |
| WTI (Jan) | $81.25 | $81.94 | +0.85% |
| Brent (Feb) | $90.02 | $90.61 | +0.66% |
| Gold (spot) | $3,658.00 | $3,619.31 | -1.05% |
| Bitcoin | $45,700 | $44,819 | -3.42% |
| VIX | 17.39 | 16.94 | -2.59% |

> The S&P 500's fourth straight gain and 10-year yield at 5.016% are two halves of the same trade: equities are buying the AI rebound, and the bond market is charging more for the inflation risk that comes with it. Wednesday's core PCE at 3.3% — or 3.4% in the Cleveland Fed's nowcast — decides which half holds into 2027.

The US 10-year yield at 5% is the line to watch. If Wednesday's PCE lands at or below the 3.3% consensus, rate-sensitive growth stocks can extend the rally into the Santa Claus window. If it prints 3.4% or higher, the burden shifts to earnings that can still beat a 5% discount rate. Add the House-passed export controls and the holiday liquidity drain, and the last four trading days of 2026 will be driven by a handful of numbers rather than by volume."""

en = {
    "title": "Semiconductors built a 2.72% day, and the 10-year is back at 5.016% — Industry Daily 12 for Dec 22",
    "deck": "Korea's chip exports jumped 237.3% in the first 20 days of December and lifted the Kospi to 5,290.34, while the US House passed a chip export-control package 331-0 early Tuesday KST. New York rose for a fourth day, but the 10-year is back above 5% and Wednesday's PCE is the last test of 2026.",
    "summary": [
        "The S&P 500 rose 0.66% to 7,349.16 on Dec 21 for a fourth straight gain, with the Nasdaq at 25,017.28 (+0.52%) and the Dow at 49,799.83 (+0.45%). The 10-year yield climbed back to 5.016%, gold fell 1.05% and bitcoin dropped 3.4%.",
        "The US House passed a package of China chip export controls 331-0 on Monday afternoon ET (06:36 KST Tuesday), sending it to President Trump. It includes AI OVERWATCH, the Chip Security Act and the MATCH Act, which pushes allies' equipment controls toward US levels.",
        "Anthropic closed 4.2% lower in its first Nasdaq-100 session after a 10% intraday drop, while chip equipment names fell. Wednesday's November PCE (core seen at 3.3% y/y) and final Q3 GDP are the week's last major data; markets close early Thursday and shut Friday.",
    ],
    "tags": ["S&P 500", "10-year Treasury", "chip export controls", "AI OVERWATCH", "MATCH Act", "Anthropic", "Nasdaq-100", "Micron", "WTI", "Brent", "gold", "bitcoin", "PCE", "Federal Reserve"],
    "author": "Insight Brief Editorial",
    "authorRole": "Markets & Industry",
    "readMinutes": 12,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "This article is for information only and is not investment advice. Figures may be revised in official releases.",
    "sources": [
        {"name": "CNBC — S&P 500 rises for a fourth session as tech stocks extend rally", "url": "https://www.cnbc.com/2026/12/20/stock-market-today-live-updates.html", "note": "S&P 500 7,349.16 (+0.66%), Nasdaq 25,017.28 (+0.52%), Dow 49,799.83 (+225.20, +0.45%), best four-day stretch since April 2025"},
        {"name": "AP — How major US stock indexes fared Monday 12/21/2026", "url": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-716b4025c51d5d07e58a6dbe9dd2dd18", "note": "S&P 500 up 0.7%, Dow up 0.5%, fourth straight gain"},
        {"name": "Reuters (StreetInsider) — Wall St closes higher for fourth straight day as Alphabet, Meta climb", "url": "https://www.streetinsider.com/Reuters/Wall+St+posts+fourth+day+of+gains+as+Alphabet%2C+Meta+climb/27498252.html", "note": "Alphabet +2.7%, Meta +1.4%, communication services +1.95%, Anthropic -4.2% in first Nasdaq-100 session, Dow 49,799.83, S&P 7,349.16, Nasdaq 25,017.28"},
        {"name": "MarketWatch — U.S. Stocks Up as AI Rebound Resumes", "url": "https://www.marketwatch.com/story/u-s-stocks-up-as-ai-rebound-resumes-5fe373e6", "note": "S&P 500 +47.83 to 7,349.16, Nasdaq +129.10 to 25,017.28, Dow +225.20 to 49,799.83, Nasdaq 9.4% below October peak"},
        {"name": "investingLive — Americas FX news wrap 21 Dec", "url": "https://investinglive.com/news/investinglive-americas-fx-news-wrap-21-dec-it-s-a-wrap-stocks-climb-but-chip-stocks-struggle/", "note": "10Y 5.016% (+3.65bp), 2Y 4.860% (+4.34bp), 30Y 5.401%, spot gold $3,619.31 (-1.05%), silver $42.03 (-1.99%), bitcoin $44,819 (-3.42%), USD/JPY 161.69, EUR/USD 1.0696"},
        {"name": "Hyperdash — S&P 500 Posts Fourth Straight Gain as 10-Year Treasury Yield Retakes Key Level", "url": "https://hyperdash.com/news/s-p-500-posts-fourth-straight-gain-as-10-year-treasury-yield-retakes-key-level", "note": "10Y 5.018%, DXY 106.206 (-0.08%), gold 3,635 (-1.16%), VIX 16.94, bitcoin 44,742, WTI 82.02, Brent 90.62, month-end pension buying report"},
        {"name": "CrunchUpdates — Markets Today: S&P 500 Rises 0.7%, Bitcoin Down 3.9%, Gold Down 1.1%", "url": "https://crunchupdates.com/markets-today/", "note": "S&P 7,349.16, Dow 49,799.83, 10Y 5.016%, DXY 106.19, Brent 90.72, WTI 82.02, gold 3,636.40, bitcoin 44,791"},
        {"name": "The Hill — House passes chip bills, sending to Trump's desk", "url": "https://thehill.com/homenews/house/6295726-house-passes-chip-bills-export-controls-china/", "note": "House 331-0, 101 not voting, Senate cleared Sunday by unanimous consent, AI OVERWATCH / MATCH / Chip Security acts, model distillation and penalties measures"},
        {"name": "AP — House passes bill to tighten AI export controls in aftermath of Nvidia hearings", "url": "https://apnews.com/article/chips-china-nvidia-export-controls-c9e2cf6aa5d50855eb8328f43faa74f7", "note": "331-0, House's final day before new Congress on Jan 3, NDAA disagreements"},
        {"name": "Axios — House sends China chip sales crackdown to Trump's desk", "url": "https://www.axios.com/2026/12/21/house-passes-chip-export-controls-ai-nvidia", "note": "Export Controls Modernization Act, Nvidia scandal, Lutnick testimony, Senate passed early Sunday"},
        {"name": "CNN — House approves bill to crack down on chip smuggling amid Nvidia probe", "url": "https://edition.cnn.com/2026/12/21/politics/chip-smuggling-bill-passed", "note": "331-0, chip smuggling probe, Commerce Secretary Lutnick"},
        {"name": "CNBC — Stocks making the biggest moves Monday: Anthropic, Viking Therapeutics, X-Energy, CoreWeave & more", "url": "https://www.cnbc.com/2026/12/21/stocks-with-big-moves-premarket-monday-coreweave-anthropic-nike-more.html", "note": "Anthropic -8~10% intraday in Nasdaq-100 debut, CoreWeave +2%, KLA -5%, AMAT/Lam -4%, Astera -9%, Vistra +6%, X-Energy +6~7%, Viking -25%, AST SpaceMobile +24%"},
        {"name": "Investor's Business Daily — Stock Market Today: Dow Gains As Anthropic Fights Back", "url": "https://www.investors.com/market-trend/stock-market-today/dow-jones-sp500-nasdaq-nvidia-stock-nvda-anthropic-ant-stock/", "note": "Major indexes higher Monday, Nvidia rose, Anthropic and Nvidia in focus"},
        {"name": "Investing.com — AMD and Micron among market cap stock movers on Monday", "url": "https://www.investing.com/news/stock-market-news/amd-and-micron-among-market-cap-stock-movers-on-monday-93CH-5098594", "note": "META +2.91%, MU -2.21%, AMD -2.56%, AMAT -4.48%, KLAC -4.79%, Roblox +7.49%, X-Energy +7.26%, Viking -22.67%"},
        {"name": "FXEmpire — The Week Ahead: PCE Inflation Test Follows Stock Market Rebound", "url": "https://www.fxempire.com/forecasts/article/the-week-ahead-pce-inflation-test-follows-stock-market-rebound-1653770", "note": "Dec 22 CB consumer confidence forecast 101.6 (prior 103.3), Richmond 4 (prior 3); Dec 23 core PCE m/m 0.2% (prior 0.3%), GDP 4.3%, core PCE y/y 3.3%, durable goods -0.5%"},
        {"name": "Investing.com (Ed Yardeni) — Economic Week Ahead: PCE Inflation, GDP and Durable Goods in Focus", "url": "https://www.investing.com/analysis/1-economic-week-ahead-pce-inflation-gdp-and-durable-goods-in-focus-200693965", "note": "Cleveland Fed nowcast core PCE 0.25% m/m, 3.4% y/y, headline 3.7% vs 3.8% Oct, early close 1 p.m. Thursday, closed Friday"},
        {"name": "Fox Business — Week ahead: New inflation data, GDP reading and a possible Santa Claus rally", "url": "https://www.foxbusiness.com/economy/week-ahead-new-inflation-data-gdp-reading-possible-santa-claus-rally", "note": "Fed raised 25bp to 4.00-4.25% this month, headline PCE forecast 3.7%, November consumer confidence 103.3"},
        {"name": "Yahoo Finance (Investing.com) — Key data and Fed signals to watch: PCE, GDP, and jobless claims", "url": "https://finance.yahoo.com/economy/policy/articles/key-data-fed-signals-watch-212031354.html", "note": "Fed hiked Dec 9, markets price about two more hikes in 2027, some bets on January, early close Dec 24 (stocks 1 p.m., bonds 2 p.m.), closed Dec 25"},
        {"name": "Investing.com — CB consumer confidence headlines Tuesday's US economic calendar", "url": "https://www.investing.com/news/stock-market-news/cb-consumer-confidence-headlines-tuesdays-us-economic-calendar-93CH-5098739", "note": "Dec 22 10:00 ET CB consumer confidence (previous 103.3), Redbook prior 9.8%"},
        {"name": "Xinhua — 国际油价21日微涨", "url": "http://www.xinhuanet.com/fortune/20261222/5c17a9ce7cde4357b6de8470b3cdd894/c.html", "note": "WTI Jan $81.94 (+0.69, +0.85%), Brent Feb $90.61 (+0.59, +0.66%)"},
        {"name": "DTN — Oil Futures Up as Tanker Strikes Offset Elevated Storage", "url": "https://www.dtnpf.com/agriculture/web/AG/news/world-policy/article/2026/12/21/oil-futures-tanker-strikes-offset", "note": "NYMEX Jan WTI $81.94, intraday high $82.73; February WTI $81.67 (+1.21%); ICE February Brent $90.65 ahead of settlement; Hormuz and Red Sea attacks"},
        {"name": "Reuters (CNBC) — Oil prices rise on supply worries stoked by Middle East attacks", "url": "https://www.cnbc.com/2026/12/21/oil-price-today-wti-brent-hormuz.html", "note": "Brent +0.53% to $90.50 early Monday, WTI Feb +0.62%, Brent +6% last week, WTI +5%"},
        {"name": "Nikkei — 東証大引け 日経平均は3日続伸 一時1100円高、自動車や防衛関連に買い", "url": "https://www.nikkei.com/article/DGXZQOFL214PU0R21C26A2000000/", "note": "Nikkei 225 61,438.76 (+956.41, +1.58%), TOPIX 3,909.69 (+1.70%), JPX Prime 150 1,636.25, Prime turnover 7.3393 trillion yen"},
        {"name": "Kabutowire — 日本株そろって上昇、グロース250は2.68%高、TOPIXは1.70%高", "url": "https://kabutowire.com/ja/news/tokyo-market-2026-12-21", "note": "Nikkei +1.58%, TOPIX 3,909.69 (+1.70%), Growth 250 706.49 (+2.68%), JGB 10-year 2.705% (+0.022pt)"},
        {"name": "Nikkei — 2026年12月21日 日次サマリー", "url": "https://indexes.nikkei.co.jp/nkave/archives/summary?dt=20261221&idx=nk225", "note": "Open 61,055.46, high 61,632.06, low 60,858.94, close 61,438.76 (+1.58%)"},
        {"name": "Yonhap News Agency (English) — Seoul shares end nearly 3 pct higher on eased AI woes", "url": "https://en.yna.co.kr/view/AEN20261221005152320", "note": "Kospi 5,290.34 (+2.72%), highest close since Dec 10, Samsung Electronics +4.21% to 185,600 won, SK hynix +1.8% to 1.247 million won, Hyundai Motor +15.23% to 314,000 won, institutions net bought 1.3 trillion won"},
        {"name": "Yonhap News TV — Kospi closes at 5,290.34, up 2.72%; Kosdaq gains over 1%", "url": "https://www.yonhapnewstv.co.kr/news/AKR20261221153749AZF", "note": "Kospi 5,290.34, Kosdaq 759.19 (+1.64%), won-dollar 1,332.4 (-5.7)"},
        {"name": "Xinhua — 新一期贷款市场报价利率未作调整", "url": "https://www.xinhuanet.com/fortune/20261221/a696d5f3d71244c9a78a7933090e1495/c.html", "note": "December LPR unchanged: 1-year 3.0%, 5-year+ 3.5%"},
        {"name": "ChinaMoney — 2026年12月21日 LPR announcement", "url": "https://www.chinamoney.com.cn/chinese/rdgz/20261221/3469364.html", "note": "1-year LPR 3.0%, 5-year+ LPR 3.5%"},
        {"name": "Yicai — A股收盘｜创业板指涨1.15% 网络安全板块爆发", "url": "https://www.yicai.com/brief/103499470.html", "note": "Shanghai 3,624.26 (+0.12%), Shenzhen 10,833.03 (+1.03%), ChiNext 2,365.32 (+1.15%), STAR Composite 1,536.18 (+0.31%)"},
        {"name": "CNBC — Anthropic joins the Nasdaq-100; CoreWeave replaced", "url": "https://www.cnbc.com/2026/12/21/stocks-with-big-moves-premarket-monday-coreweave-anthropic-nike-more.html", "note": "Fast-entry addition before the open, replacing CoreWeave"},
    ],
    "factCheck": {
        "title": "What we verified and what we could not",
        "note": """All levels are Dec 21, 2026 closes and settlements, compiled at 07:15 KST on Dec 22. Korean, Chinese and Japanese markets were pre-open; New York closed its Dec 21 session at 06:00 KST on Dec 22. Changes are for Dec 21.

Verified: ① S&P 500 7,349.16 (+47.83, +0.66%, fourth straight gain, best four-day stretch since April 2025), Nasdaq Composite 25,017.28 (+129.10, +0.52%), Dow 49,799.83 (+225.20, +0.45%) ② US 10-year yield 5.016% (+3.7bp), 2-year 4.860%, 30-year 5.401%, dollar index 106.19 (-0.10%), spot gold $3,619.31 (-1.05%), silver $42.03 (-1.99%), bitcoin $44,819 (-3.42%), VIX 16.94 ③ WTI January $81.94 (+0.69, +0.85%), Brent February $90.61 (+0.59, +0.66%) ④ House passed the Export Controls Modernization Act package 331-0 on Dec 21 ET (about 06:36 KST Dec 22); Senate cleared it by unanimous consent early Sunday Dec 20; includes AI OVERWATCH, Chip Security Act, MATCH Act ⑤ Anthropic closed 4.2% lower on its first Nasdaq-100 day, replaced CoreWeave; Alphabet +2.7%, Meta +1.4%, communication services +1.95%; Philadelphia Semiconductor Index down about 1.4%; Micron target cut by Argus to $1,200 from $1,500 ⑥ Nov core PCE consensus +0.2% m/m, 3.3% y/y (Reuters); headline 3.7% (prior 3.8%); Cleveland Fed nowcast 0.25% m/m, 3.4% y/y; Q3 GDP third estimate forecast 4.3% ⑦ CB consumer confidence forecast 101.5-101.6 (prior 103.3); Richmond Fed prior 3; 20-year auction Dec 22 ⑧ Kospi 5,290.34 (+2.72%), Kosdaq 759.19 (+1.64%), won-dollar 1,332.4 (-5.7), Korea Dec 1-20 exports $78.86B (+83.5%), chips $39.28B (+237.3%, 49.8%), China LPR 3.0%/3.5%, Shanghai 3,624.26 (+0.12%), Nikkei 61,438.76 (+1.58%), BOJ policy rate 1.5% effective Dec 21.

Where sources differed, we chose conservatively: the 10-year close is quoted as 5.016% (investingLive), 5.018% (Hyperdash) and 5.02% (CrunchUpdates); we used 5.016%. Gold is spot $3,619.31 or futures $3,635; we used spot for the story and noted the futures level in the data list. Bitcoin printed $44,819 (-3.42%) or $44,742 (-4.02%); we used $44,819 and describe the move as -3.4% to -4.0%. February WTI was $81.64 (UAnalyze) or $81.67 (DTN); the text cites only the January settlement. January hike odds were 83.8% (lin11) or 85% (Yuanta); we wrote "about 84%".

Not verified: the House vote's exact timestamp beyond wire reports (06:36 KST), when President Trump will sign the bill and what the implementing rules say, the actual Dec 22 consumer confidence print, the actual Nov PCE and final Q3 GDP (forecasts only), the actual Dec 24 Chinese fuel price cut (forecast 330 yuan/tonne), the Dec 25 Tokyo CPI (forecast only), the Dec 21 Dubai crude assessment, and the size of Amazon's investment in the X-Energy project.""",
    },
}

# ───────────────────────────── 中文 ─────────────────────────────
zh_body = r"""12月22日（周二）韩国时间07:15，沪深尚未开盘，纽约已结束12月21日交易。周一沪指收报3,624.26点（+0.12%），深证成指涨1.03%报10,833.03点，创业板指涨1.15%报2,365.32点，全市场4,714只个股上涨、777只下跌，成交约1.37万亿元。海外方面，标普500涨0.66%至7,349.16点，纳指涨0.52%至25,017.28点，但10年期美债收益率重回5.016%，金价与比特币回落。韩国时间周二06:36左右，美国众议院以331票赞成、0票反对通过了对华芯片出口管制法案，送交特朗普总统签署。

:::cardnews 2026-12-22

## 沪指3,624点：网络安全与量子科技掀涨停潮

12月21日沪指微涨0.12%收报3,624.26点，深证成指、创业板指分别涨1.03%和1.15%，科创50跌1.04%报1,329.98点，北证50涨1.96%报829.65点。沪深两市成交约1.37万亿元，较上一交易日增加约130亿元，4,714只个股上涨、777只下跌。软件开发板块涨逾7%，网络安全、抗量子密码、量子科技、影视传媒、军工与医疗服务活跃；贵金属、银行、煤炭开采走低。

直接催化来自多条消息叠加：OpenAI于20日披露内部实验性AI智能体安全事件；微软将关键产品的后量子密码迁移目标从2029年底提前至2027年底；香港金管局21日宣布成立量子金融专家小组，并开放后量子密码工具包授权；国家安全部20日披露攻击者利用网站优化平台Optimizely漏洞，向汇丰、Zoom、宜家等178家机构官网注入恶意代码。安恒信息、三未信安、三六零、格尔软件、天融信等十余股涨停，海能达3连板，AI安全指数涨超11%。当晚二六三、格尔软件、亚信集团、安恒信息等密集公告，称相关业务收入占比极低或尚未产生收入。

## 12月LPR连续19个月不变，逆回购净投放1,495亿元

中国人民银行12月21日授权全国银行间同业拆借中心公布，12月1年期LPR为3.0%、5年期以上LPR为3.5%，均与上月持平，为连续第19个月不变。机构指出，新发放企业贷款、个人住房贷款利率已低于LPR，三季度商业银行净息差仅1.41%，报价行缺乏主动下调报价的动力。

同日央行开展3,960亿元隔夜逆回购操作，利率1.25%，对冲2,465亿元到期后单日净投放1,495亿元，以跨年流动性为重点。人民币对美元中间价报6.7083，较前一交易日调贬23个基点；在岸人民币16:30收盘报6.7100，调贬74个基点，离岸人民币报6.7091。当日美元指数微跌0.10%至106.19。

## 财政、消费与2027年：20.96万亿元收入与养老金

财政部数据显示，2026年1—11月全国一般公共预算收入209,592亿元，同比增长4.5%；印花税收入4,907亿元，同比增21.3%，其中证券交易印花税2,675亿元，同比增长44.2%。中国人民银行公告，将于12月23日在香港招标发行两期共600亿元人民币央行票据（6个月期400亿元、1年期200亿元）。

商务部12月20日召开党组扩大会议，部署2027年工作，提出把扩大内需和就业优先摆在突出位置，优化消费品以旧换新政策，培育银发经济、体验消费、文旅康养、家政服务等增长点；同日公告自12月20日起对原产于美国、韩国和欧盟的进口三元乙丙橡胶继续征收反倾销税，期限5年。中央财办副主任韩文秀在12月20日第18届中国经济年会上表示，2027年将适当提高城乡居民基础养老金和退休人员基本养老金，并加强对人工智能就业影响的监测；中国社科院副院长李雪松预计，基准情形下2027年GDP增速约4.5%—4.6%，乐观情形为4.7%—4.8%。韩文秀还提出隐性债务2028年底前清零、融资平台2027年6月底前退出。

## 房地产：60余省市细则落地，30城新房成交环比增17.4%

中指研究院12月21日披露，全国已有超60个省市落地商品住房销售制度改革实施细则，现房销售、项目公司制、主办银行制进入密集执行期。上周（12月14—20日）30城新房成交面积环比增长17.4%、同比下降40.6%；18城二手住宅成交26,703套，环比降3.3%、同比降1.6%。1—11月全国二手房网签面积74,689万平方米，同比增11.7%，一线城市新建商品住宅价格同比上涨0.4%，为连续35个月下跌后首次转正。

政策端，证监会近日提出稳步推进REITs扩围提质，支持构建房地产发展新模式；武汉自12月21日起实施公积金贷款还款纾困政策，福建多地完善商品住房销售制度。本周无新的70城房价数据，沿用12月15日发布的最近一期口径。

## 人民币、港股与能源：中间价6.7083、恒指涨0.95%

12月21日港股收高，恒生指数涨0.95%，恒生科技指数涨2.53%，AI应用与汽车股领涨。香港证监会当日表示，就12月17日涉及个别券商的未经授权交易，13家券商已合共出售约3,582万港元的环球战略集团股份，其中两家券商经交易双方同意取消了约765万港元的交易。

能源方面，按“十个工作日”原则，本轮国内成品油调价窗口为12月24日24时。据金联创测算，截至18日第六个工作日，参考原油均价82.61美元/桶，变化率-6.59%，对应汽柴油零售价预计下调330元/吨，折合每升汽油约降0.26—0.34元。12月21日国际油价小幅收涨，WTI 1月合约结算价81.94美元/桶（+0.85%），布伦特2月合约90.61美元/桶（+0.66%）；霍尔木兹海峡船只遇袭与胡塞武装袭击沙特吉赞港支撑了价格，但2027年供应过剩预期限制了涨幅。

## 海外与本周：美债5.016%、23日美国PCE

12月21日纽约市场，标普500涨47.83点（0.66%）报7,349.16点，为4日连涨；纳指涨129.10点（0.52%）报25,017.28点，道指涨225.20点（0.45%）报49,799.83点。美国10年期国债收益率上升3.7个基点至5.016%，2年期4.860%，30年期5.401%。费城半导体指数跌约1.4%，美光因Argus Research下调目标价至1,200美元而走低，博通与英伟达相对坚挺。

本周焦点是周三美国公布的11月PCE物价指数。路透调查中值预计核心PCE环比上涨0.2%、同比3.3%，整体同比3.7%（10月为3.8%）；克利夫兰联储的即时预测为核心环比0.25%、同比3.4%。美联储12月9日加息25个基点至4.00%—4.25%，市场预计1月加息概率约84%。此外，12月27日国家统计局将公布1—11月规模以上工业企业利润，12月25日港股、美股及多国市场休市。

| 指标 | 12月18日 | 12月21日 | 涨跌 |
| --- | --- | --- | --- |
| 上证指数 | 3,619.74 | 3,624.26 | +0.12% |
| 深证成指 | 10,722.55 | 10,833.03 | +1.03% |
| 创业板指 | 2,338.39 | 2,365.32 | +1.15% |
| 科创50 | 1,343.90 | 1,329.98 | -1.04% |
| 人民币中间价 | 6.7060 | 6.7083 | -23基点 |
| 恒生指数 | — | 涨0.95% | — |
| 布伦特原油（2月） | 90.02 | 90.61 | +0.66% |
| 标普500 | 7,301.33 | 7,349.16 | +0.66% |
| 美国10年期国债 | 4.975% | 5.016% | +3.7bp |

> 沪指在3,600点上方靠题材普涨修复，成交仅增约1%；海外标普500四连涨的同时，10年期美债收益率重新站上5%。能否把普涨变成趋势，取决于成交量能否放大，以及周三美国PCE是否给美联储留出继续加息的空间。

本周国内最重要的日期是12月27日：1—11月规模以上工业企业利润将检验企业盈利修复的持续性。12月24日24时成品油调价窗口预计下调约330元/吨，对CPI的直接影响有限；12月25日港股与美股休市，北向资金暂停。对A股而言，网络安全与量子科技的事件驱动行情在盘后已出现公司澄清，短期更可能是题材轮动而非全面进攻，成交量与融资余额的变化将决定3,600点能否守住。"""

zh = {
    "title": "沪指3,624点迎网络安全涨停潮，美债5.016%与23日PCE——12月22日产业十二选",
    "deck": "12月21日A股超4,700股上涨，网络安全与量子科技掀涨停潮，12月LPR连续19个月不变、央行逆回购净投放1,495亿元。隔夜标普500涨0.66%至7,349.16点，但10年期美债收益率重回5%上方，周三美国11月PCE是年内最后一个关键变量。",
    "summary": [
        "12月21日沪指涨0.12%报3,624.26点，深证成指涨1.03%，创业板指涨1.15%，全市场4,714只个股上涨，成交约1.37万亿元；网络安全、量子科技与医疗服务领涨，科创50跌1.04%。",
        "12月LPR连续19个月不变：1年期3.0%、5年期以上3.5%；央行开展3,960亿元隔夜逆回购，净投放1,495亿元。人民币中间价6.7083，在岸收6.7100。",
        "美国众议院以331票赞成、0票反对通过芯片出口管制法案包装，送交特朗普签署；标普500四连涨至7,349.16点，但10年期美债收益率升至5.016%，周三是11月PCE与三季度GDP终值。",
    ],
    "tags": ["上证指数", "网络安全", "量子科技", "LPR", "逆回购", "人民币汇率", "房地产", "成品油调价", "美国PCE", "美债收益率"],
    "author": "Insight Brief 编辑部",
    "authorRole": "产业与政策组",
    "readMinutes": 11,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "本文仅供信息参考，不构成投资建议。数据可能因官方后续发布而修正。",
    "sources": [
        {"name": "同花顺 — 12月21日收盘快讯", "url": "https://yuanchuang.10jqka.com.cn/20261221/c683090086.shtml", "note": "上证3,624.26(+0.12%)，深证成指10,833.03(+1.03%)，创业板指2,365.32(+1.15%)，北证50 829.65(+1.96%)，成交1.37万亿元，涨跌比4,714:777"},
        {"name": "第一财经 — A股收盘｜创业板指涨1.15% 网络安全板块爆发", "url": "https://www.yicai.com/brief/103499470.html", "note": "科创综指1,536.18(+0.31%)，量子科技、网络安全走强，贵金属、银行走低"},
        {"name": "新浪财经 — A股收评：深成指、创业板指双双涨超1%", "url": "https://finance.sina.com.cn/jjxw/2026-12-21/doc-inkewuyu2986558.shtml", "note": "三市成交13,685亿元，较上一日放量121亿元，超4,700家个股上涨"},
        {"name": "TekStocks — 2026年12月21日 七维观察", "url": "https://www.tekstocks.cn/morning/observations", "note": "科创50 1,329.98(-1.04%)，沪深300 3,987.46(-0.08%)，两融余额21,901.04亿元(12/18，-64.88亿元)，逆回购3,960亿元、净投放1,495亿元，中际旭创成交100.79亿元"},
        {"name": "中国基金报(新浪) — 一则大消息，引发的暴涨！", "url": "https://finance.sina.cn/2026-12-21/detail-inkewuyp7589010.d.html?node_id=76524&vt=4", "note": "香港金管局成立量子金融专家小组，涵盖PQC、QKD、QC；安恒信息、三未信安、三六零、吉大正元等多股涨停"},
        {"name": "手机金融界 — 刷屏大涨！A股网络安全板块涨疯了，晚间各大公司密集回应", "url": "https://m.jrj.com.cn/madapter/stock/2026/12/21212459594235.shtml", "note": "二六三、格尔软件、亚信集团、安恒信息、三未信安公告相关业务收入占比低或未产生收入；国家安全部披露Optimizely漏洞影响178家机构；香港证监会13家券商涉3,582万港元"},
        {"name": "中国证券报 — 大消息传来，这一板块迎来涨停潮", "url": "https://jnzstatic.cs.com.cn/zzb/htmlInfo/6a00adbf8b51f845188898784b7e5564.html", "note": "软件开发板块涨7%，成交13,685亿元，4,714只上涨、776只下跌；香港金管局公告；微软后量子密码目标提前至2027年底"},
        {"name": "中国货币网 — 2026年12月21日贷款市场报价利率（LPR）公告", "url": "https://www.chinamoney.com.cn/chinese/rdgz/20261221/3469364.html", "note": "1年期LPR 3.0%，5年期以上LPR 3.5%"},
        {"name": "新华网 — 新一期贷款市场报价利率未作调整", "url": "https://www.xinhuanet.com/fortune/20261221/a696d5f3d71244c9a78a7933090e1495/c.html", "note": "12月LPR 1年期3.0%、5年期以上3.5%均未调整"},
        {"name": "中国金融信息网 — 12月21日，人民币对美元中间价报6.7083，调降23个基点", "url": "https://www.cnfin.com/kx/detail/20261221/4511616_1.html", "note": "中间价6.7083(-23基点)，前一交易日6.7060，在岸16:30报6.70269，夜盘6.7030"},
        {"name": "每日经济新闻 — 在岸人民币兑美元收盘报6.71009", "url": "http://www.nbd.com.cn/articles/2026-12-21/4683423.html", "note": "在岸人民币6.71009，较上一交易日调贬74点"},
        {"name": "澎湃新闻 — 【下周看点】12月LPR报价即将公布 成品油迎来调价窗口", "url": "https://www.thepaper.cn/newsDetail_forward_34734197", "note": "12月24日24时成品油调价窗口，金联创测算下调330元/吨，参考原油均价82.61美元（-6.59%），前三季度净息差1.41%"},
        {"name": "lin11 — 每日财经要闻 2026年12月22日", "url": "https://lin11.cn/content/economy-daily.html", "note": "1—11月一般公共预算收入20.96万亿元(+4.5%)，证券交易印花税2,675亿元(+44.2%)，12月23日香港发行600亿元央票，韩文秀养老金表态，社科院GDP 4.5%—4.6%，中指研究院30城新房+17.4%，恒指+0.95%，1月加息概率约83.8%"},
        {"name": "凤凰网 — 下周关注丨12月LPR报价将出炉，两只上证REITs指数将发布", "url": "https://finance.ifeng.com/c/8z1PVvupFU2", "note": "12月21日LPR报价；11月1年期3.0%、5年期以上3.5%，已连续18个月不变"},
        {"name": "新华网 — 国际油价21日微涨", "url": "http://www.xinhuanet.com/fortune/20261222/5c17a9ce7cde4357b6de8470b3cdd894/c.html", "note": "WTI 1月合约81.94美元(+0.69，+0.85%)，布伦特2月合约90.61美元(+0.59，+0.66%)"},
        {"name": "FXEmpire — The Week Ahead: PCE Inflation Test Follows Stock Market Rebound", "url": "https://www.fxempire.com/forecasts/article/the-week-ahead-pce-inflation-test-follows-stock-market-rebound-1653770", "note": "12月23日核心PCE环比预期0.2%，同比3.3%；GDP终值预期4.3%；12月22日CB消费者信心预期101.6（前值103.3）"},
        {"name": "Investing.com (Ed Yardeni) — Economic Week Ahead: PCE Inflation, GDP and Durable Goods in Focus", "url": "https://www.investing.com/analysis/1-economic-week-ahead-pce-inflation-gdp-and-durable-goods-in-focus-200693965", "note": "克利夫兰联储预测核心PCE环比0.25%、同比3.4%，整体3.7%，10月核心3.3%、整体3.8%"},
        {"name": "Yahoo Finance (Investing.com) — Key data and Fed signals to watch: PCE, GDP, and jobless claims", "url": "https://finance.yahoo.com/economy/policy/articles/key-data-fed-signals-watch-212031354.html", "note": "美联储12月9日加息25个基点，市场预计2027年再加息两次，12月24日提前休市、25日休市"},
        {"name": "CNBC — S&P 500 rises for a fourth session as tech stocks extend rally", "url": "https://www.cnbc.com/2026/12/20/stock-market-today-live-updates.html", "note": "标普500 7,349.16(+0.66%)，纳指25,017.28(+0.52%)，道指49,799.83(+225.20，+0.45%)"},
        {"name": "investingLive — Americas FX news wrap 21 Dec", "url": "https://investinglive.com/news/investinglive-americas-fx-news-wrap-21-dec-it-s-a-wrap-stocks-climb-but-chip-stocks-struggle/", "note": "美国10年期5.016%(+3.65bp)，2年期4.860%，30年期5.401%，现货金3,619.31(-1.05%)，比特币44,819(-3.42%)"},
        {"name": "The Hill — House passes chip bills, sending to Trump's desk", "url": "https://thehill.com/homenews/house/6295726-house-passes-chip-bills-export-controls-china/", "note": "众议院331-0通过，101人未投票，参议院20日一致同意通过，包含AI OVERWATCH、MATCH、Chip Security等法案"},
        {"name": "同花顺 — A股每日行情复盘(12月21日)", "url": "https://news.10jqka.com.cn/20261221/c683090857.shtml", "note": "上证3,624.26(+0.12%)，深成指10,833.03(+1.03%)，创业板指2,365.32(+1.15%)，沪深300 3,987.46(-0.08%)，上证50 2,766.18(-0.59%)"},
    ],
    "factCheck": {
        "title": "已核实与未核实事项",
        "note": """所有数据为2026年12月21日（周一）收盘价与结算价，编制时间为12月22日07:15（韩国时间）。韩国、中国、日本股市尚未开盘，纽约于韩国时间12月22日06:00结束12月21日交易。涨跌幅均为12月21日单日变动。

已核实：① 上证3,624.26(+0.12%)、深证成指10,833.03(+1.03%)、创业板指2,365.32(+1.15%)、科创50 1,329.98(-1.04%)、北证50 829.65(+1.96%)，成交约1.37万亿元，4,714只上涨、777只下跌 ② 12月LPR：1年期3.0%、5年期以上3.5%，连续19个月不变；央行3,960亿元隔夜逆回购（利率1.25%），对冲2,465亿元后净投放1,495亿元 ③ 人民币中间价6.7083(-23基点)，在岸6.7100(-74基点)，离岸约6.7091，美元指数106.19(-0.10%) ④ 1—11月一般公共预算收入209,592亿元(+4.5%)，证券交易印花税2,675亿元(+44.2%)；央行12月23日在香港发行600亿元央票 ⑤ 商务部2027年工作部署、EPDM反倾销税延长5年（12月20日起）；韩文秀12月20日养老金与化债表态；社科院李雪松预计2027年GDP 4.5%—4.6% ⑥ 60余省市落地销售制度改革细则；上周30城新房成交面积环比+17.4%、同比-40.6%；18城二手住宅成交26,703套；1—11月二手房网签面积74,689万平方米(+11.7%) ⑦ 24日24时成品油调价窗口，预计下调330元/吨（金联创，截至18日参考原油82.61美元、变化率-6.59%） ⑧ 恒指+0.95%、恒生科技+2.53%；香港证监会13家券商卖出约3,582万港元环球战略集团股份；香港金管局成立量子金融专家小组 ⑨ WTI 1月合约81.94美元(+0.85%)、布伦特2月合约90.61美元(+0.66%) ⑩ 标普500 7,349.16(+0.66%)、纳指25,017.28(+0.52%)、道指49,799.83(+0.45%)；美国10年期5.016%；费城半导体指数跌约1.4% ⑪ 众议院12月21日以331-0通过芯片出口管制法案包装（韩国时间22日06:36左右）；参议院20日一致同意通过 ⑫ 12月23日美国11月核心PCE同比预期3.3%、整体预期3.7%，GDP终值预期4.3%；12月27日公布1—11月工业企业利润。

口径差异：沪深两市成交额有13,685亿元（同花顺）与13,599亿元（TekStocks）两个版本，本文取“约1.37万亿元”；涨停家数因是否剔除ST而有86只与92只两种口径，正文未使用具体家数；人民币在岸收盘有6.7100（金投网/每经）与6.70269（中国金融信息网夜盘/16:30口径）之别，本文采用6.7100；美国10年期国债收益率有5.016%（investingLive）与5.018%（Hyperdash）之差，本文取5.016%；1月加息概率有83.8%与85%两个数字，本文取“约84%”。

未核实：12月22日国内无重大数据发布；众议院表决后特朗普签署时间与实施细则；12月23日美国PCE、三季度GDP终值实际结果（仅预测）；12月24日成品油实际下调幅度（仅测算）；12月25日东京都区部CPI（仅预测）；12月21日迪拜原油评估价；12月27日工业企业利润实际数据。""",
    },
}

# ───────────────────────────── 日本語 ─────────────────────────────
ja_body = r"""12月22日（火）07:15、東京は寄り付き前で、ニューヨークは21日の取引を終えた。日経平均は21日に956円41銭（1.58%）高の6万1,438円76銭と3日続伸し、12営業日ぶりに6万円台を回復した。TOPIXは1.70%高の3,909.69。米国ではS&P500が0.66%高の7,349.16と4日続伸した一方、米10年債利回りは5.016%に上昇し、金とビットコインは下げた。日銀は21日から政策金利1.5%を適用した。韓国時間22日06:36ごろ、米下院は対中半導体輸出管理強化法案を331対0で可決し、トランプ大統領の署名待ちとなった。

:::cardnews 2026-12-22

## 日経平均6万1,438円—12営業日ぶり6万円台回復

21日の東京株式市場で日経平均株価は前週末比956円41銭（1.58%）高の6万1,438円76銭で終えた。終値で12営業日ぶりに6万1,000円の節目を回復し、取引時間中には一時1,100円を超える上げ幅で6万1,632円06銭まで上昇した。TOPIXは65.31ポイント（1.70%）高の3,909.69、JPXプライム150指数は1.83%高の1,636.25、東証グロース市場250指数は2.68%高の706.49だった。東証プライムの値上がり銘柄は1,101、値下がりは398に達し、売買代金は7兆3,393億円だった。

前週末の米国市場でハイテク株が買われた流れを引き継ぎ、主力株に幅広い買いが入った。33業種中29業種が上昇し、機械、輸送用機器、情報・通信、卸売などが上位に並んだ。下落は水産農林、パルプ紙、倉庫運輸、医薬品の4業種にとどまった。

## 日銀1.5%適用開始と10年債2.705%

日銀が18日まで開いた金融政策決定会合で決めた政策金利1.5%が21日から適用された。長期金利の指標である新発10年債利回りは前週末比0.022ポイント高い2.705%まで上昇し、長期国債先物2027年3月物は3銭安の127円15銭で終えた。利上げ継続観測が根強く、国内債は売り先行となった。

外国為替市場では円相場が1ドル=161円86〜88銭（17時時点）と前営業日比73銭の円安・ドル高となり、ニューヨーク終盤は161円69銭だった。ニューヨーク連銀のウィリアムズ総裁が18日、AI関連投資がインフレ圧力につながっており金融引き締めをもう少し強める必要があるとの見解を示したことで、米利上げ観測が台頭した。

## ソフトバンクG 6.88%高、防衛・自動車・半導体の明暗

指数を押し上げたのはソフトバンクグループだった。291円（6.88%）高の4,520円と5営業日続伸し、日中高値は4,658円を付けた。米アンソロピックの株価上昇と投資先OpenAIの早期上場観測が刺激材料で、指数寄与度の大きい同社が日経平均をけん引した。円安を追い風にトヨタ自動車が3.80%高の3,440円、三菱UFJフィナンシャル・グループが1.21%高の3,034円、ファーストリテイリングが0.39%高の7万6,850円だった。

防衛関連も急伸した。政府が18日に安全保障関連3文書の改定に合わせて初の防衛産業基盤戦略を決め、2035年度をめどに装備品・部品の供給網の国産化比率を約67%から約75%に上げ、装備品の海外移転額を約1兆円に増やす目標を掲げた。三菱重工業は248円（7.84%）高の3,410円、IHIは一時9.9%高、川崎重工業も7%超高となった。

半面、米上院が20日に対中輸出管理を強化する法案を可決したことで半導体関連の一角が売られた。キオクシアHDは3.40%安の9,296円、KOKUSAIは4.71%安、SCREENは3.20%安、ルネサスは3.80%安だった。一方、レーザーテックは5.33%高、アドバンテストは2.36%高の2万9,955円と逆行高した。ENEOSホールディングスは発行済み株式（自己株を除く）の5.27%にあたる1億4,030万株、上限1,500億円の自社株買いを発表し、12月22日から2027年8月31日まで買い付ける。

## 米国：S&P500 7,349.16と10年債5.016%

21日の米国株式市場でS&P500種株価指数は47.83ポイント（0.66%）高の7,349.16、ナスダック総合は129.10ポイント（0.52%）高の25,017.28、ダウ工業株30種平均は225.20ドル（0.45%）高の49,799.83で終わり、主要3指数は4日続伸した。S&P500の4日間の上昇幅は2025年4月以来の大きさだった。アルファベットが2.7%高、メタが1.4%高とコミュニケーションサービスを1.95%押し上げた。

ナスダック100に初めて組み入れられたアンソロピックは4.2%安で終えた。寄り付き前にコアウィーブと入れ替わり、取引時間中には一時10%安まで下げた。クロードが競合AIモデルの訓練を支援することを制限した決定への批判が売り材料となった。半導体ではフィラデルフィア半導体株指数が約1.4%安となり、KLAが5%超安、アプライド・マテリアルズとラム・リサーチが4%超安、アステラ・ラボズが9%近く下げた。マイクロンはアーガス・リサーチが目標株価を1,500ドルから1,200ドルに引き下げたことで約2%安だった。

米10年債利回りは3.7ベーシスポイント上昇して5.016%と5%を再び超え、2年債は4.860%、30年債は5.401%だった。ドル指数は0.10%安の106.19。金は1.05%安の1オンス3,619.31ドル、銀は1.99%安の42.03ドル、ビットコインは3.42%安の4万4,819ドルだった。VIXは2.59%安の16.94。

## 原油81.94ドル、ブレント90.61ドル

石油市場ではWTI原油1月限が0.69ドル（0.85%）高の81.94ドルで清算され、2月限は81.6ドル台で取引を終えた。ICEブレント2月限は0.59ドル（0.66%）高の90.61ドルだった。ホルムズ海峡でばら積み船とタンカーが相次いで攻撃を受け、フーシ派がサウジアラビアのジザン港を攻撃した。ゴールドマン・サックスやIEAの来年供給過剰予想が上値を抑え、取引量は細った。

## 今週の日程：23日東京休場、米PCE、25日都区部CPI

22日は日銀の消費者物価コア指標（14時）と閣議が予定され、米国ではコンファレンスボードの12月消費者信頼感指数が日本時間23日0時に発表される（予想101.5、前回103.3）。23日は天皇誕生日で東京市場が休場となり、朝に日銀10月会合の議事要旨、夜に米11月PCEと7—9月期GDP確報値が控える。PCEはコア前月比0.2%、前年比3.3%が市場予想で、ヘッドラインは3.7%（10月3.8%）が見込まれる。24日は植田総裁の講演、25日は12月東京都区部CPI（予想3.2%）と失業率が予定される。

| 指標 | 12月18日 | 12月21日 | 変動 |
| --- | --- | --- | --- |
| 日経平均 | 60,482.35 | 61,438.76 | +956.41 (+1.58%) |
| TOPIX | 3,844.38 | 3,909.69 | +65.31 (+1.70%) |
| グロース250 | 688.06 | 706.49 | +18.43 (+2.68%) |
| ドル円（東京17時） | 161.75 | 161.86 | +0.11円 |
| 日本10年債 | 2.683% | 2.705% | +0.022pt |
| ソフトバンクG | 4,229 | 4,520 | +291 (+6.88%) |
| トヨタ自動車 | 3,314 | 3,440 | +126 (+3.80%) |
| 三菱重工業 | 3,162 | 3,410 | +248 (+7.84%) |
| キオクシアHD | 9,623 | 9,296 | -327 (-3.40%) |
| WTI（1月限） | 81.25 | 81.94 | +0.85% |
| ブレント（2月限） | 90.02 | 90.61 | +0.66% |

> 21日の東京は米株高と円安を素直に引き継ぎ、日経平均は12営業日ぶりに6万円台へ戻した。ただし10年債2.705%と米10年債5.016%が揃うなかでの上昇であり、23日休場を挟んで24日朝に東京が最初に反応する米PCEが、年末の水準を決める。

日銀が1.5%へ利上げした直後の週を株高で越えたが、債券市場は追加利上げ観測を織り込み続けている。25日の東京都区部CPIが3%台に乗れば1月の追加利上げ観測が強まり、金利感応度の高い銘柄の上値は重くなる。一方で円安は輸出株の支えとなり、トヨタや重工株の業績期待を押し上げている。年末は薄商いのなかで材料に振れやすく、6万円台を終値で維持できるかが2027年の初値の前提となる。"""

ja = {
    "title": "日経6万1,438円と米10年債5%台、23日の米PCEを待つ——12月22日 産業12選",
    "deck": "21日の東京は日経平均が1.58%高の6万1,438円76銭と3日続伸し、12営業日ぶりに6万円台を回復した。日銀は1.5%の政策金利を適用し、10年債は2.705%に上昇。米国はS&P500が4日続伸したが10年債が5.016%と5%を再び超え、23日の米PCEが焦点となる。",
    "summary": [
        "12月21日の日経平均は956円41銭（1.58%）高の6万1,438円76銭と3日続伸し、12営業日ぶりに6万円台を回復。TOPIXは1.70%高の3,909.69、ソフトバンクGは6.88%高の4,520円だった。",
        "日銀は21日から政策金利1.5%を適用し、10年債利回りは2.705%に上昇。円相場は東京17時で161円86〜88銭、NY終値161円69銭。三菱重工は7.84%高、キオクシアは3.40%安。",
        "米国はS&P500が0.66%高の7,349.16と4日続伸したが、米10年債は5.016%、金とビットコインは下落。23日は東京休場で、米11月PCE（コア予想3.3%）とGDP確報値が発表される。",
    ],
    "tags": ["日経平均", "日銀", "1.5%", "10年債", "ソフトバンクG", "防衛産業", "半導体", "米PCE", "原油", "都区部CPI"],
    "author": "インサイト・ブリーフ編集部",
    "authorRole": "産業・政策チーム",
    "readMinutes": 11,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "本記事は情報提供を目的としており、投資勧誘ではありません。数値は後の公式発表で修正されることがあります。",
    "sources": [
        {"name": "日本経済新聞 — 東証大引け 日経平均は3日続伸 一時1100円高、自動車や防衛関連に買い", "url": "https://www.nikkei.com/article/DGXZQOFL214PU0R21C26A2000000/", "note": "日経平均 61,438.76（+956.41、+1.58%）、TOPIX 3,909.69（+1.70%）、JPXプライム150 1,636.25、東証プライム売買代金7兆3,393億円、値上がり1,101・値下がり398"},
        {"name": "日本経済新聞 — 日経平均大引け 3日続伸 956円高の6万1438円", "url": "https://www.nikkei.com/article/DGXZQOFL214PJ0R21C26A2000000/", "note": "SBGが大幅高、日経平均は一時1,100円超上昇"},
        {"name": "日経平均プロフィル — 日次サマリー 2026年12月21日", "url": "https://indexes.nikkei.co.jp/nkave/archives/summary?dt=20261221&idx=nk225", "note": "始値61,055.46、高値61,632.06、安値60,858.94、終値61,438.76（+1.58%）"},
        {"name": "QUICK Money World — 日経平均は3日続伸、一時1100円超高", "url": "https://moneyworld.jp/news/detail?id=225363", "note": "TOPIX 3,909.69、JPXプライム150 1,636.25、東証プライム売買代金7兆3,393億円、円相場161円86〜88銭、長期国債先物127円15銭、ウィリアムズ総裁発言"},
        {"name": "Kabutowire — 日本株そろって上昇、グロース250は2.68%高、TOPIXは1.70%高", "url": "https://kabutowire.com/ja/news/tokyo-market-2026-12-21", "note": "日経平均+1.58%、TOPIX 3,909.69（+1.70%）、グロース250 706.49（+2.68%）、日本10年債2.705%（+0.022pt）"},
        {"name": "ダイヤモンドZAi — 三菱重工業など防衛関連株が急伸！ ENEOSが大規模な自社株買い", "url": "https://money.diamond.jp/articles/-/1258", "note": "三菱重工3,410円（+248円）、防衛産業基盤戦略（2035年度めど国産化率75%、海外移転約1兆円、2027年度から5年間66.3兆円）、ENEOS 1億4,030万株（5.27%）・上限1,500億円、12月22日〜2027年8月31日、1,205円（+30.5円）"},
        {"name": "ザイ・オンライン（フィスコ） — ソフトバンクGがけん引し61000円回復", "url": "https://diamond.jp/zai/articles/-/1077263", "note": "12営業日ぶりに61,000円回復、33業種中29業種上昇、SBG・アドバンテスト・ファーストリテ・ファナック上昇、東エレク・キオクシア・イビデン下落"},
        {"name": "時事エクイティ — ソフトバンクグループ 9984", "url": "https://equity.jiji.com/stocks/9984", "note": "終値4,520.0円（+291.0、+6.88%）、始値4,400、高値4,658、安値4,351"},
        {"name": "時事エクイティ — トヨタ自動車 7203", "url": "https://equity.jiji.com/stocks/7203", "note": "終値3,440.0円（+126.0、+3.80%）"},
        {"name": "株探 — キオクシアホールディングス 285A 日足", "url": "https://kabutan.jp/stock/kabuka?ashi=shi&code=285A", "note": "終値9,296円（-327、-3.40%）、高値9,833、安値9,183"},
        {"name": "LIMO — キオクシア▲3.40％で逆行安、レーザーテックは+5.33％高「半導体・AI関連株7選」", "url": "https://limo.media/articles/-/154410", "note": "レーザーテック+5.33%、アドバンテスト+2.36%、キオクシア続落"},
        {"name": "松井証券 — 日経平均 大引け(12月21日)", "url": "https://finance.matsui.co.jp/news/651533/index", "note": "始値61,055.46、高値61,632.06、安値60,858.94、大引け61,438.76（+956.41、+1.58%）、売買高23億5,288万株"},
        {"name": "時事通信 — ９５６円高の６万１４３８円７６銭＝２１日の平均株価", "url": "https://sp.m.jiji.com/article/show/3936746", "note": "日経平均61,438円76銭（+956円41銭）、出来高概算23億5,200万株"},
        {"name": "財経新聞 — 今日の注目スケジュール：消費者物価のコア指標、英GDP、米消費者信頼感指数など", "url": "https://www.zaikei.co.jp/article/20261222/883547.html", "note": "12月22日14:00に日銀消費者物価コア指標、閣議、24:00に米CB消費者信頼感指数（予想101.5、前回103.3）"},
        {"name": "日本経済新聞 — マーケットカレンダー 12月22日", "url": "https://www.nikkei.com/markets/kabu/marketcalendar/?DispMonth=202612&SelectDate=20261222", "note": "国内：閣議、消費者物価コア指標（日銀14:00）、海外：米12月消費者信頼感指数（23日0:00）"},
        {"name": "米CNBC — S&P 500 rises for a fourth session as tech stocks extend rally", "url": "https://www.cnbc.com/2026/12/20/stock-market-today-live-updates.html", "note": "S&P500 7,349.16（+0.66%）、ナスダック25,017.28（+0.52%）、ダウ49,799.83（+225.20、+0.45%）"},
        {"name": "investingLive — Americas FX news wrap 21 Dec", "url": "https://investinglive.com/news/investinglive-americas-fx-news-wrap-21-dec-it-s-a-wrap-stocks-climb-but-chip-stocks-struggle/", "note": "米10年債5.016%（+3.65bp）、2年債4.860%、30年債5.401%、金3,619.31（-1.05%）、銀42.03（-1.99%）、ビットコイン44,819（-3.42%）、USD/JPY 161.69"},
        {"name": "Hyperdash — S&P 500 Posts Fourth Straight Gain as 10-Year Treasury Yield Retakes Key Level", "url": "https://hyperdash.com/news/s-p-500-posts-fourth-straight-gain-as-10-year-treasury-yield-retakes-key-level", "note": "10年債5.018%、DXY 106.206、VIX 16.94、金3,635（-1.16%）、ビットコイン44,742、WTI 82.02、ブレント90.62、年金基金の月末買い観測"},
        {"name": "CNBC — Stocks making the biggest moves Monday: Anthropic, Viking Therapeutics, X-Energy, CoreWeave & more", "url": "https://www.cnbc.com/2026/12/21/stocks-with-big-moves-premarket-monday-coreweave-anthropic-nike-more.html", "note": "アンソロピックはナスダック100初日-8〜10%台、コアウィーブ+2%、KLA -5%、AMAT・Lam -4%、アステラ -9%、ヴィストラ+6%、X-Energy+6〜7%、バイキング-25%、ASTスペースモバイル+24%"},
        {"name": "The Hill — House passes chip bills, sending to Trump's desk", "url": "https://thehill.com/homenews/house/6295726-house-passes-chip-bills-export-controls-china/", "note": "下院331-0可決、参院20日一致同意、AI OVERWATCH・MATCH・Chip Security各法案"},
        {"name": "新華社 — 国际油价21日微涨", "url": "http://www.xinhuanet.com/fortune/20261222/5c17a9ce7cde4357b6de8470b3cdd894/c.html", "note": "WTI 1月限81.94ドル（+0.69、+0.85%）、ブレント2月限90.61ドル（+0.59、+0.66%）"},
        {"name": "DTN — Oil Futures Up as Tanker Strikes Offset Elevated Storage", "url": "https://www.dtnpf.com/agriculture/web/AG/news/world-policy/article/2026/12/21/oil-futures-tanker-strikes-offset", "note": "NYMEX 1月限WTI 81.94ドル、日中高値82.73ドル、2月限81.67ドル（+1.21%）、ICEブレント2月限90.65ドル、ホルムズ・紅海攻撃"},
        {"name": "FXEmpire — The Week Ahead: PCE Inflation Test Follows Stock Market Rebound", "url": "https://www.fxempire.com/forecasts/article/the-week-ahead-pce-inflation-test-follows-stock-market-rebound-1653770", "note": "12月23日コアPCE前月比0.2%（前回0.3%）、前年比3.3%、GDP 4.3%、12月22日CB消費者信頼感指数予想101.6（前回103.3）"},
        {"name": "Yahoo Finance (Investing.com) — Key data and Fed signals to watch: PCE, GDP, and jobless claims", "url": "https://finance.yahoo.com/economy/policy/articles/key-data-fed-signals-watch-212031354.html", "note": "12月9日25bp利上げ、1月利上げ観測、12月24日短縮取引（株式13時・債券14時）、25日休場"},
        {"name": "日本経済新聞 — 日経平均株価が3日続伸、終値956円高の6万1438円", "url": "https://www.nikkei.com/article/DGXZQOFL210E70R21C26A2000000/", "note": "前週末の米株高を好感、主力株中心に買い優勢"},
        {"name": "SBI証券 夕刊12/21（月）", "url": "https://sbi.alpaca-tech.ai/pickup/jp/2026-12-21/evening/2", "note": "ソフトバンクG 12/21終値4,520円（+291、+6.8%）、時価総額25兆8,175億円"},
    ],
    "factCheck": {
        "title": "確認したことと確認できなかったこと",
        "note": """すべての水準は2026年12月21日（月）の終値・清算値で、12月22日07:15（韓国時間）時点です。韓国・中国・日本は寄り付き前、米国は12月21日の取引を韓国時間12月22日06:00に終了しました。騰落率は12月21日単日です。

確認したこと：① 日経平均61,438.76（+956.41、+1.58%、12営業日ぶり61,000円台回復）、TOPIX 3,909.69（+65.31、+1.70%）、JPXプライム150 1,636.25（+1.83%）、グロース250 706.49（+2.68%）、東証プライム売買代金7兆3,393億円、値上がり1,101・値下がり398 ② 日銀の政策金利1.5%が21日から適用、新発10年債利回り2.705%（+0.022pt）、長期国債先物127円15銭（3銭安） ③ 円相場は東京17時161円86〜88銭（73銭安）、NY終値161円69銭 ④ ソフトバンクG 4,520円（+291、+6.88%）、トヨタ3,440円（+126、+3.80%）、三菱重工3,410円（+248、+7.84%）、キオクシア9,296円（-327、-3.40%）、レーザーテック+5.33%、アドバンテスト+2.36%、KOKUSAI -4.71%、SCREEN -3.20% ⑤ ENEOS 1億4,030万株・上限1,500億円の自社株買い（12月22日〜2027年8月31日） ⑥ S&P500 7,349.16（+47.83、+0.66%、4日続伸）、ナスダック25,017.28（+129.10、+0.52%）、ダウ49,799.83（+225.20、+0.45%）、米10年債5.016%（+3.7bp）、2年債4.860%、30年債5.401%、ドル指数106.19（-0.10%）、金3,619.31（-1.05%）、銀42.03（-1.99%）、ビットコイン44,819（-3.42%）、VIX 16.94 ⑦ WTI 1月限81.94ドル（+0.85%）、ブレント2月限90.61ドル（+0.66%） ⑧ アンソロピックはナスダック100初日-4.2%で終了（一時-10%）、コアウィーブに代わり組み入れ、フィラデルフィア半導体株指数約-1.4%、マイクロン目標株価1,500→1,200ドル ⑨ 米下院は現地12月21日331対0で対中半導体輸出管理パッケージを可決（韓国時間22日06:36ごろ）、上院は20日一致同意、AI OVERWATCH・MATCH Act・Chip Security Act ⑩ 11月PCEはコア前月比0.2%・前年比3.3%（ロイター調査）、ヘッドライン3.7%（10月3.8%）、クリーブランド連銀の予測は前月比0.25%・前年比3.4%、7—9月期GDP確報値予想4.3%、12月CB消費者信頼感指数予想101.5（前回103.3） ⑪ 韓国コスピ5,290.34（+2.72%）、コスダック759.19（+1.64%）、ウォン・ドル1,332.4（-5.7ウォン）、韓国12月1〜20日輸出788.6億ドル（+83.5%）、半導体392.8億ドル（+237.3%、49.8%） ⑫ 中国LPR1年3.0%・5年超3.5%（19か月連続据え置き）、上海総合3,624.26（+0.12%）。

数値の食い違い：米10年債は5.016%（investingLive）と5.018%（Hyperdash）、5.02%（CrunchUpdates）が併存し5.016%を採用。金は現物3,619.31ドルと先物3,635ドルがあり、本文は現物、データ表には先物を含む。ビットコインは44,819ドル（-3.42%）と44,742ドル（-4.02%）があり、44,819ドルを採用し変動率は-3.4〜-4.0%と記載。WTI 2月限は81.64ドル（優分析）と81.67ドル（DTN）が食い違うため、本文では1月限の清算値のみ数値化。日本10年債は2.705%（Kabutowire）と2.700%（SBI新生銀行）があり2.705%を採用。1月米利上げ確率は83.8%と85%が併存し「約84%」と表現。

確認できなかったこと：トランプ大統領の署名時期と施行細則の内容、12月22日の米消費者信頼感指数実績、12月23日の米11月PCE・GDP確報値実績（予想のみ）、12月24日の中国製品油価格の実際の引き下げ幅（予想330元/トンのみ）、12月25日の東京都区部CPI（予想3.2%のみ）、12月21日のドバイ原油評価額、アマゾンのX-Energy案件への出資額。""",
    },
}

en["body"] = en_body
zh["body"] = zh_body
ja["body"] = ja_body

i18n = {
    "note": "en·zh·ja 직접 원고. 카드뉴스 마커(:::cardnews 2026-12-22) 포함, 태그·필명 현지화.",
    "en": en,
    "zh": zh,
    "ja": ja,
}

out = os.path.join(ROOT, "_i18n_1222.json")
json.dump(i18n, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
for L in ("en", "zh", "ja"):
    print(L, "body", len(i18n[L]["body"]), "sources", len(i18n[L]["sources"]))
