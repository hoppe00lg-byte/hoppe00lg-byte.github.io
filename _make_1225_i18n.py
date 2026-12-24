#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-25 산업 데일리 12선 — 외국어 원고(en·zh·ja) 생성."""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

# ───────────────────────────── English ─────────────────────────────
en_title = "The Santa rally opens: S&P 500 at 7,430.93 and Kospi at 5,246 — Industry Daily 12 for Dec 25"
en_deck = ("On Dec 24, the first day of the Santa Claus rally window, the S&P 500 rose 0.71% to 7,430.93, the Nasdaq 0.63% to "
           "25,187.15 and the Dow 0.86% to 50,539.15. Trump said he will sign the chip export bill without a veto, and Beijing "
           "warned of countermeasures. WTI settled at $80.93 (-0.44%) and gold at $3,646.70 (+0.78%). In Seoul, 1.54 trillion "
           "won of institutional buying lifted the Kospi 0.44% to 5,246.43, and Fitch kept Korea at AA-.")
en_summary = [
    "The S&P 500 added 0.71% to 7,430.93, the Nasdaq 0.63% to 25,187.15 and the Dow 0.86% to 50,539.15 in a shortened Dec 24 session, with all 11 S&P sectors higher. It was the first day of the seven-session Santa Claus rally window; the index is 4.96% below its Oct 6 record close of 7,818.93 and up 8.55% this year.",
    "President Trump told NBC News he will sign the Export Controls Modernization Act and will not veto it, while Beijing promised \"resolute countermeasures.\" China's Commerce Ministry confirmed the US-China trade truce was extended six months to July 10, 2027. WTI settled at $80.93 (-0.44%), Brent at $90.80 (+0.17%), gold at $3,646.70 and bitcoin at $48,726 (+3.66%).",
    "Seoul's Kospi rose 0.44% to 5,246.43 on 1.54 trillion won of institutional net buying while foreigners sold 393 billion won; the Kosdaq slipped 0.45% to 737.23. Fitch kept Korea at AA- with a stable outlook and a 3.7% growth forecast for 2027, the National Pension Service ended its temporary SAA widening, and the 10-year JGB yield held 2.730%.",
]

en_body = r"""Friday, Dec 25, 07:21 KST: Seoul and New York are closed for Christmas, so every figure below is a Dec 24 close. New York's shortened session ended with the **S&P 500 at 7,430.93 (+0.71%)**, the **Nasdaq Composite at 25,187.15 (+0.63%)** and the **Dow at 50,539.15 (+0.86%)**. Dec 24 was the first day of the Santa Claus rally window. The same day President Trump said he would not veto the Export Controls Modernization Act, and Beijing warned of "resolute countermeasures." In Seoul, 1.54 trillion won of institutional buying lifted the Kospi to **5,246.43 (+0.44%)**. Tokyo trades normally today and releases December Tokyo CPI at 08:30 KST before finalizing its FY2027 budget.

:::cardnews 2026-12-25

## The Kospi held 5,246.43 as institutions bought 1.54 trillion won; foreigners sold again

The Kospi closed at **5,246.43**, up 22.99 points or 0.44%. It opened at 5,293.32 (+1.34%) on the US-China truce extension and New York's rebound, touched **5,297.60**, then slid to **5,230.48** as retail and foreign investors sold before institutions stepped in near the close. The Kosdaq fell 0.45% to 737.23 and the won finished at **1,335.4** per dollar, down 3.5 won. Trading value on the main board was **10.37 trillion won**, 19.1% below the previous session and the lowest of the year; 368 stocks rose and 490 fell.

Institutions bought a net **1.54 trillion won**, led by financial investment firms (600.4 billion won), private funds (556.8 billion won) and investment trusts (271.7 billion won). Foreigners sold 393 billion won and retail investors 1.18 trillion won. Foreigners turned net sellers again after just one session of buying, unloading SK Hynix (155.2 billion won), Samsung Electronics (90.9 billion won) and Samsung Electronics preferred (51.6 billion won); institutions absorbed 554.0 billion won of Samsung Electronics and 457.7 billion won of SK Hynix.

Samsung Electronics rose 1.60% to **183,700 won** and SK Hynix 0.08% to **1,178,000 won** after opening at 184,100 and 1,201,000 respectively. On the Kosdaq, enterprise AI firm Xenon debuted at **22,850 won, 185.63% above its 8,000-won IPO price**, after an opening print of 25,300 won (+216%) and an intraday high of 28,800 won (+260%); its market value reached about 317.5 billion won. Xenon was the last IPO of 2026.

## Trump will sign, Beijing will retaliate — a truce to July 10 and a bill to Jan 1

President Trump told NBC News by phone on Dec 24 that he will sign the Export Controls Modernization Act, which passed both chambers unanimously. "I think it's a bill that can cause lots of problems but I'm going to sign it," he said. "I'm not going to do a veto." He said he would sign "soon, as it gets sent to me." The bill tightens controls on advanced AI chip exports to China, gives Congress more oversight, and includes a MATCH provision requiring allies to mirror US equipment controls within 150 days, with a 90-day waiver. China's Foreign Ministry spokesman said Beijing would "resolutely" counter if Washington keeps "politicizing and weaponizing trade and tech issues," and the Chinese embassy in Washington issued a similar statement. Reuters reported that Beijing was weighing broad new rare-earth export restrictions, including a possible outright ban.

The same day China's Commerce Ministry confirmed the trade truce was extended six months to **July 10, 2027**, after Treasury Secretary Scott Bessent and USTR Jamieson Greer announced it on Dec 23. The Busan agreement trades a pause in US tariff increases for eased Chinese rare-earth controls and purchases of US farm goods. With the truce easing supply fears, US rare-earth and critical-minerals stocks gave back part of Wednesday's rally, while China-linked ADRs rose (the Nasdaq Golden Dragon China Index gained 2.03%). The two clocks now run separately: the bill reaches its signing or veto deadline at 11:59 p.m. on Jan 1, 2027, and the truce expires again on July 10.

## Santa rally day one: 7,430.93, 388 points from the record

New York closed at 1 p.m. ET. The S&P 500 added **52.49 points, or 0.71%, to 7,430.93**, the Nasdaq gained 158.19 points (0.63%) to 25,187.15 and the Dow rose 432.69 points (0.86%) to 50,539.15. The Russell 2000 added 0.47% to 2,701.40 and the Nasdaq-100 0.50% to 28,003.51. All 11 S&P 500 sectors closed higher, led by communication services and real estate; information technology was among the smallest gainers. Advancers outnumbered decliners about four to one (roughly 400 to 100).

The Santa Claus rally, as catalogued by the Stock Trader's Almanac, covers the last five trading sessions of the year and the first two of January. Since 1969 the S&P 500 has averaged a 1.2% gain over those seven sessions, but the pattern failed three years running: -0.9% in 2023, -0.5% in 2024 and -0.1% in 2025. At **7,430.93** the index is **4.96% (388 points) below** its record close of **7,818.93** set on Oct 6, and up **8.55%** from the 6,845.50 close of 2025. It closed above its 40-week moving average. The Dow and S&P 500 are each up nearly 2% this week, heading for a second straight weekly gain.

Among megacaps, Microsoft rose 1.40%, Alphabet 1.21%, Apple 0.95%, Meta 0.91%, Nvidia 0.72% to $141.83 and Amazon 0.35%; Tesla fell 0.13%. The New York Times reported that SpaceX could buy roughly $250 billion of Nvidia AI chips in 2027, a figure neither company confirmed. Nvidia traded 116.5 million shares, about half its three-month average. Anthropic rose more than 2% to a record close. Broadcom fell 0.32% to $398.38 and Micron 1.41%, while ASML, AMD, Arm and Intel each lost more than 1% — a split between platform and model names on one side and equipment and memory names on the other.

| Item | Index / price | Dec 23 | Dec 24 | Change |
| --- | --- | --- | --- | --- |
| US | S&P 500 | 7,378.44 | 7,430.93 | +52.49 (+0.71%) |
| US | Nasdaq Composite | 25,028.96 | 25,187.15 | +158.19 (+0.63%) |
| US | Dow Jones | 50,106.46 | 50,539.15 | +432.69 (+0.86%) |
| US | 10-year Treasury | 5.02% | 5.03% | +1bp |
| Korea | Kospi | 5,223.44 | 5,246.43 | +22.99 (+0.44%) |
| Korea | Kosdaq | 740.53 | 737.23 | -3.30 (-0.45%) |
| Korea | Won/dollar | 1,338.90 | 1,335.40 | -3.50 won |
| Japan | Nikkei 225 | 60,196.63 | 60,615.39 | +418.76 (+0.70%) |
| Japan | TOPIX | 3,899.59 | 3,925.33 | +25.74 (+0.66%) |
| China | Shanghai Composite | 3,578.63 | 3,583.72 | +5.10 (+0.14%) |
| Oil | WTI (Feb) | $81.29 | $80.93 | -$0.36 (-0.44%) |
| Oil | Brent (Feb) | $90.65 | $90.80 | +$0.15 (+0.17%) |

## Fitch AA-, NPS ends its SAA widening, and a 3 millionth patent

Fitch kept Korea's sovereign rating at **AA- with a stable outlook** on Dec 23, the Ministry of Economy and Finance said on Dec 24. The agency sees growth of 3.8% in 2026 and **3.7% in 2027**, slowing to 2.5% in 2028 as chip demand normalizes; it puts Korea's potential growth at 1.9%. The debt-to-GDP ratio is forecast at **42.4%** this year, down 6.3 percentage points and below the 44.1% median of AA-rated peers. Fitch sees the consolidated fiscal balance swinging from a 1.6% of GDP deficit this year to an average 1.5% surplus in 2027-28, then back to deficit in 2029 and a 51% debt ratio by 2030. It expects the Bank of Korea to raise its policy rate twice in the first half of 2027 to 3.75% and hold through 2028.

The National Pension Service's fund management committee, meeting on Dec 24, ended the temporary widening of the strategic asset allocation (SAA) range it adopted in May. From January 2027 domestic equities will have a ±4.0 percentage point range (from ±3.0) and domestic bonds ±8.9 points (from ±7.0). With the 2027 domestic equity target unchanged at 20.8%, the upper limit becomes **24.8%**. The fund's domestic equity weight was 29.1% at the end of June and 26.2% at the end of September. The committee also extended the temporary strategic FX hedge adjustment through 2027, keeping the won swap line with the Bank of Korea to Dec 31, 2027, set a five-year cumulative excess-return target of **0.248%p**, and rebalanced performance scoring (absolute 30% to 20%, relative 40% to 50%).

Prime Minister Han Seong-sook on Dec 24 signed the certificate for Korea's **3 millionth patent** — 78 years after patent No. 1 in 1948 and the fourth country after the US, Japan and China. Patent No. 3,000,000 is an AI chip design by fabless firm Rebellions. The presidential committee on intellectual property adopted the fourth national IP master plan for 2027-31, including rules on the ownership of AI-generated inventions, and endorsed joining the Patent Law Treaty. Also on Dec 24, the Ministry of Trade, Industry and Energy kept the 14th petroleum price cap unchanged at **1,724 won per liter for gasoline** (1,713 diesel, 1,320 kerosene) for two weeks from Dec 25, confirmed **1.01 trillion won** in Q3 loss compensation for five refiners, and said it is reviewing a phased normalization of the cap.

## $80.93 and 2.730% — Tokyo, Shanghai and Seoul on Dec 24

February WTI fell 36 cents (0.44%) to **$80.93** and February Brent rose 15 cents (0.17%) to **$90.80**. For the week WTI lost 0.4% and Brent gained 0.9%; Reuters noted both remain up more than 40% for the year after Trump ruled out immediate military action against Iran. Iran's navy said 12 ships struck mines and caught fire east of the Strait of Hormuz in two days. Dubai crude was assessed at **$84.51** on Dec 23 (+$0.30, Opinet). Gold rose 0.78% to **$3,646.70** (spot $3,641.58) and bitcoin 3.66% to **$48,726**. The dollar index slipped 0.29% to 106.06, the VIX fell 5.48% to 14.82, and the 10-year Treasury yield held 5.03%.

In Tokyo the Nikkei 225 rose 418.76 points (0.70%) to **60,615.39**, its first gain in three sessions, and TOPIX added 25.74 points (0.66%) to 3,925.33 after touching 61,036 intraday at 09:06. Prime-market turnover was 5.48 trillion yen, the lowest since April 6, with 1,281 gainers against 232 decliners. The 10-year JGB yield held **2.730%**, with 2-year 1.885% and 30-year 3.985%; the yen was 161.91-92 at 17:00 Tokyo time and 161.95 in New York. BOJ Governor Kazuo Ueda told a Keidanren meeting that "AI and the Japanese economy" — specifically AI trends — is one important checkpoint when weighing the timing and pace of future rate hikes. The November corporate services price index rose 3.7% y/y (4.2% in October). Nissan jumped and Honda fell on a report the two had resumed merger talks.

In China the Shanghai Composite rose 5.10 points (0.14%) to **3,583.72**, the Shenzhen Component 0.39% to 10,478.06 and ChiNext 0.48% to 2,238.04, the first gain in three sessions; the STAR 50 rose 1.35%. Combined turnover fell 8.6% to 1.198 trillion yuan, with 2,943 gainers and 2,383 decliners. Automation equipment (+4.04%) and auto parts (+3.39%, 11 limit-ups) led; Hainan, dairy, travel and liquor lagged. The yuan midpoint was set at **6.7040 per dollar, 41 pips firmer**, the strongest since July 11, 2022. The PBOC drained a net 58.5 billion yuan via overnight reverse repos, and seven ministries published new measures on legal protection for private enterprises.

> At 7,430.93 the S&P 500 is 388 points from its record; the Kospi's 5,246.43 sits on the year's thinnest turnover. The real catalysts on Dec 25 are not in New York but in Tokyo's 08:30 CPI, a 151.66 trillion-yen budget, and the Dec 28 reopening in Seoul and New York.

## Christmas Day — Tokyo CPI at 08:30, a 151.66 trillion-yen budget, and Dec 28

US, Korean and Hong Kong markets are closed on Dec 25 for Christmas. Korea trades on Dec 28-30 only, is closed Dec 31 and reopens Jan 4; the ex-dividend date for year-end payouts is Dec 29. New York reopens on Dec 28. Four US sessions remain in 2026 — Dec 28, 29, 30 and 31 — and the Santa rally window runs through the first two sessions of January.

Tokyo trades normally on Dec 25. At 08:30 KST the statistics bureau releases December Tokyo-area CPI (mid-month flash): the QUICK consensus for core CPI (ex-fresh food) is **3.2%** y/y, up from 2.9% and above 3% for the first time since June 2025, with the ex-energy core at 2.6% and headline at 3.1%; November unemployment is forecast at 2.4%. The government is expected to approve the FY2027 budget: a record **151.66 trillion yen** in general-account spending (the first above 150 trillion), **39.51 trillion yen** of new bond issuance and **99.76 trillion yen** of tax revenue, with defense at 13.39 trillion, social security at 40.89 trillion and debt service at 34.67 trillion; the assumed interest rate rises to 3.9% from 3.0%. A second supplementary budget for FY2026 of 14.11 trillion yen is due the same day.

China also trades normally on Dec 25. The PBOC will conduct 200 billion yuan of one-year MLF, industrial profits for January-November are due Dec 27, and December PMIs on Dec 31; the NPC Standing Committee meets Dec 28-31 to review a financial law and an AI law. Seoul's last session of 2026 is Dec 30."""

en_sources = [
    {"name": "CNBC — Stock market news for Dec. 24, 2026", "url": "https://www.cnbc.com/2026/12/23/stock-market-today-live-updates.html", "note": "S&P 500 7,430.93 (+0.71%), Nasdaq 25,187.15 (+0.63%), Dow 50,539.15 (+432.69, +0.86%), Santa rally 7 sessions, average +1.2% since 1969, 3 straight misses, 400 advancers vs 100 decliners"},
    {"name": "MarketWatch — U.S. Stocks Climb as Santa Rally Window Opens", "url": "https://www.marketwatch.com/story/u-s-stocks-climb-as-santa-rally-window-opens-03c0ecef", "note": "S&P +52.49 (+0.71%) to 7,430.93, Dow +432.69, Nasdaq +158.19 (+0.63%) to 25,187.15"},
    {"name": "investingLive — US stocks close higher as the Santa Claus rally gets off to a positive start", "url": "https://investinglive.com/stocks/us-stocks-close-higher-as-the-santa-claus-rally-gets-off-to-a-positive-start/", "note": "all 11 sectors higher, communication services and real estate led, IT smallest; Microsoft +1.40%, Alphabet +1.21%, Apple +0.95%, Meta +0.91%, Nvidia +0.72% $141.83, Amazon +0.35%, Tesla -0.13%"},
    {"name": "NBC News — Trump will sign sweeping export controls bill despite reservations", "url": "https://www.nbcnews.com/business/economy/trump-sign-export-controls-bill-reservations-rcna616312", "note": "\"I'm not going to do a veto\", \"soon, as it gets sent to me\"; Chinese Foreign Ministry and embassy warnings"},
    {"name": "Reuters (investing.com) — Trump to sign bill restricting China's access to AI chips", "url": "https://www.investing.com/news/stock-market-news/trump-to-sign-chip-export-controls-into-law-soon-nbc-news-reports-5103996", "note": "China Commerce Ministry confirmed the truce extension, MATCH 150-day plus 90-day waiver, Reuters report on Chinese rare-earth curbs"},
    {"name": "Yahoo Finance — Stock market today: Dow, S&P 500 enjoy second straight weekly gain", "url": "https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-24-dow-sp-500-nasdaq-santa-claus-rally-121804405.html", "note": "rare earth stocks fall on truce extension (MP Materials, USA Rare Earth, Critical Metals), Nvidia +1% intraday"},
    {"name": "The Motley Fool — Stock Market Today, Dec. 24: Nvidia Stock Climbs as SpaceX Reportedly Plans $250 Billion AI Chip Spending Spree", "url": "https://www.fool.com/coverage/stock-market-today/2026/12/24/stock-market-today-dec-24-nvidia-stock-climbs-as-spacex-reportedly-plans-usd250-billion-ai-chip-spending-spree/", "note": "Nvidia volume 116.5 million shares (-48% vs 3-month average), Broadcom $398.38 (-0.32%), NYT report unconfirmed"},
    {"name": "ad-hoc-news — VIX Closes 5.48% Lower at 14.82 Amid Holiday Trading", "url": "https://www.ad-hoc-news.de/boerse/news/marktberichte/vix-closes-5-48-prozent-lower-at-14-82-amid-holiday-trading/70700429", "note": "VIX 14.82 (-0.86, -5.48%), prior 15.68"},
    {"name": "Last Guard Finance — Market brief for Thursday, December 24, 2026", "url": "https://finance.lastguardbot.com/brief", "note": "10Y 5.03% (+0bp), dollar index 106.06 (-0.28%), WTI $80.93 (-0.44%), gold $3,646.70 (+0.78%), bitcoin $48,726 (+3.66%)"},
    {"name": "Reuters (investing.com) — Oil steady as Iran fears ease; crude set for 40% annual gain", "url": "https://www.investing.com/news/commodities-news/oil-prices-drop-as-supply-fears-recede-after-trump-rules-out-immediate-iran-action-5103601", "note": "Brent $90.80 (+0.15, +0.17%), WTI $80.93 (-0.36, -0.44%), weekly Brent +0.9% / WTI -0.4%, annual gain at least 40%"},
    {"name": "DTN — Oil Ends Christmas Week Lower Amid Brisk Hormuz Shipments", "url": "https://www.dtnpf.com/agriculture/web/AG/news/world-policy/article/2026/12/24/oil-ends-christmas-week-lower-amid", "note": "WTI weekly -$0.32 (-0.4%), Brent weekly +$0.20 (+0.22%), session low WTI $80.24 / Brent $89.45"},
    {"name": "Reuters — US weekly jobless claims unchanged at historically low levels", "url": "https://www.investing.com/news/economic-indicators/us-weekly-jobless-claims-unchanged-at-historically-low-levels-5102428", "note": "initial claims 181,000 (week ended Dec 19), 4-week average 184,500 lowest since June 1969, continuing claims 1.652 million lowest since Feb 2023, cyberattacks in 17 states"},
    {"name": "东方财富 — 财经早餐 12月25日周五", "url": "https://finance.eastmoney.com/news/1344,202612243963656565.html", "note": "US 2Y 4.851%, 10Y 5.032%, 30Y 5.433%; COMEX gold $3,651.5 (+0.91%), silver $42.81 (+2.40%); spot gold $3,641.58 (+0.44%)"},
    {"name": "财联社 — 周五你需要知道的隔夜全球要闻", "url": "https://www.cls.cn/detail/2572295", "note": "Iran says 12 ships hit mines east of Hormuz in two days, Freddie Mac 30-year mortgage 7.21% (prior 7.15%), money-market funds $8.08 trillion, NYSE short interest 23.79 billion shares (+2.2%), Nasdaq Golden Dragon +2.03%"},
    {"name": "Korea Policy Briefing (MOEF) — Fitch keeps Korea at AA-, stable; 3.7% growth seen for 2027", "url": "https://www.korea.kr/news/policyNewsView.do?newsId=148978737", "note": "Fitch AA- stable (Dec 23), growth 3.8% / 3.7%, potential growth 1.9%, debt 42.4% (-6.3%p), AA median 44.1%, 2029 deficit and 51% debt in 2030"},
    {"name": "Yonhap — National Pension Service caps domestic equity at 24.8% next year, extends FX hedge", "url": "https://www.yna.co.kr/view/AKR20261224170851530", "note": "SAA domestic equity ±4.0%p from January 2027, target 20.8% → cap 24.8%, FX hedge extended to Dec 31, 2027, five-year excess-return target 0.248%p"},
    {"name": "Office for Government Policy Coordination — 3 millionth patent is Rebellions' AI chip design", "url": "https://www.opm.go.kr/opm/index-top-banner-250529.do", "note": "3 millionth patent 78 years after No. 1, fourth country after US, Japan, China; Rebellions AI chip design; 4th IP master plan 2027-31; PLT accession"},
    {"name": "MOTIE — 14th petroleum price cap frozen; Q3 refinery loss compensation set", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172585/view?mno=&pageIndex=1", "note": "gasoline 1,724 won/L, diesel 1,713, kerosene 1,320 for two weeks from Dec 25; 1.01 trillion won Q3 compensation; phased normalization review"},
    {"name": "日本経済新聞 — 日経平均大引け 3日ぶり反発 418円高の6万615円", "url": "https://www.nikkei.com/article/DGXZQOFL23D850T21C26A2000000/", "note": "Nikkei 60,615.39 (+418.76, +0.70%), TOPIX 3,925.33 (+25.74, +0.66%), Prime turnover 5.48 trillion yen, 1,281/232/36"},
    {"name": "日本経済新聞 — 外為17時 円相場、続落 161円台後半", "url": "https://www.nikkei.com/article/DGXZQOFL2479C0U6A221C2000000/", "note": "17:00 161.91-92 yen (+19 sen), euro-yen 173.02-05, euro-dollar 1.0687-88"},
    {"name": "日本経済新聞 — 債券15時 長期金利、2.730%で高止まり", "url": "https://www.nikkei.com/article/DGXZQOFL240FM0U6A221C2000000/", "note": "10-year JGB 2.730% (+0.005%), futures 126.92 (sixth straight decline), 2-year 1.885%, 30-year 3.985%"},
    {"name": "NHK — 来年度予算案きょう閣議決定へ 一般会計は151.7兆円程度", "url": "https://news.web.nhk/newsweb/na/nd-20261224de97225", "note": "FY2027 general account 151.7 trillion yen, new bonds 39.5 trillion yen"},
    {"name": "時事通信 — 27年度予算案、151兆6,600億円 過去最大、税収99兆7,600億円", "url": "https://www.jiji.com/jc/article?g=eco&k=2026122400565", "note": "151.66 trillion yen general account, tax revenue 99.76 trillion, defense 13.39 trillion, social security 40.89 trillion, debt service 34.67 trillion, 2nd supplementary budget 14.11 trillion"},
    {"name": "investingLive — Two Tokyo CPI numbers to watch on Christmas Day", "url": "https://investinglive.com/central-banks/two-tokyo-cpi-numbers-to-watch-on-christmas-day-and-why-the-smaller-one-matters-more/", "note": "Dec Tokyo core CPI forecast 3.2% (Nov 2.9%), ex fresh food and energy 2.6% (2.5%), headline 3.1% (2.8%), Nov unemployment 2.4%, due 08:30 JST"},
    {"name": "同花顺 — 12月24日收盘快讯", "url": "https://yuanchuang.10jqka.com.cn/20261224/c683231201.shtml", "note": "Shanghai 3,583.72 (+0.14%), Shenzhen 10,478.06 (+0.39%), ChiNext 2,238.04 (+0.48%), BSE 50 796.15 (+1.83%), turnover 1.21 trillion yuan (-8.57%), 2,943 vs 2,383"},
    {"name": "中国新闻网 — 12月24日人民币对美元中间价报6.7040 上调41个基点", "url": "https://www.chinanews.com.cn/cj/2026/12-24/10753909.shtml", "note": "yuan midpoint 6.7040 (+41 pips), strongest since July 11, 2022"},
    {"name": "Yonhap — Kospi rises 0.44% for a second day; foreigners turn sellers again", "url": "https://www.yna.co.kr/view/AKR20261224123251008", "note": "Kospi 5,246.43 (+22.99, +0.44%), open 5,293.32, high 5,297.60, low 5,230.48, foreigners -393 billion won, retail -1.18 trillion won"},
    {"name": "FN News — Foreigners stay away on Christmas Eve; Kospi ends firm", "url": "https://www.fnnews.com/news/202612241538094057", "note": "institutions +1.5443 trillion won (financial investment 600.4 billion, private funds 556.8 billion, investment trusts 271.7 billion), value 10.37 trillion won (-19.1%), 368 up / 490 down"},
    {"name": "Yonhap — Samsung, SK Hynix close higher as Trump holds back chip export controls", "url": "https://www.yna.co.kr/view/AKR20261224035951008", "note": "Samsung Electronics 183,700 won (+1.60%), SK Hynix 1,178,000 won (+0.08%), Xenon +185.63% to 22,850 won"},
]

en_fact = {
    "title": "What we verified and what we could not",
    "note": """All levels are Dec 24, 2026 closes and settlements as of 07:21 KST on Dec 25. US, Korean and Hong Kong markets are closed on Dec 25 for Christmas; US figures reflect the Dec 24 early close (03:00 KST on Dec 25). Changes are for Dec 24 alone; Treasury yields, the dollar index, gold and bitcoin are Dec 24 New York marks.

Verified: S&P 500 7,430.93 (+52.49, +0.71%), Nasdaq 25,187.15 (+158.19, +0.63%), Dow 50,539.15 (+432.69, +0.86%), Russell 2000 2,701.40 (+0.47%), Nasdaq-100 28,003.51 (+0.50%), all 11 S&P sectors higher, advancers about 4:1, VIX 14.82 (-5.48%), 10Y 5.03%, 2Y 4.85%, 30Y 5.43%, dollar index 106.06 (-0.29%), EUR/USD 1.0708, USD/JPY 161.95, gold $3,646.70 (+0.78%; spot $3,641.58, COMEX $3,651.5), bitcoin $48,726 (+3.66%), money-market funds $8.08 trillion, Freddie Mac 30-year mortgage 7.21% (prior 7.15%), NYSE short interest 23.79 billion shares (+2.2%). Santa rally: last five sessions of the year plus first two of January; average +1.2% since 1969; 2023 -0.9%, 2024 -0.5%, 2025 -0.1%; record close 7,818.93 (Oct 6); -4.96% (388 points) from it; +8.55% YTD; closed above the 40-week moving average. Trump told NBC on Dec 24 he will not veto the Export Controls Modernization Act; China's Foreign Ministry and embassy warned of "resolute countermeasures"; China's Commerce Ministry confirmed the truce extension to July 10, 2027. WTI Feb $80.93 (-0.36, -0.44%), Brent Feb $90.80 (+0.15, +0.17%), weekly WTI -0.4% / Brent +0.9%, annual gains above 40%, Dubai $84.51 on Dec 23 (+0.30, Opinet), Iran's navy claims 12 ships hit mines east of Hormuz in two days. Kospi 5,246.43 (+22.99, +0.44%), open 5,293.32, high 5,297.60, low 5,230.48, Kosdaq 737.23 (-3.30, -0.45%), won 1,335.4 (-3.5), turnover 10.37 trillion won (-19.1%), 368 up / 490 down; institutions +1.54 trillion won, retail -1.18 trillion won, foreigners -393 billion won; foreigners sold SK Hynix 155.2 billion, Samsung Electronics 90.9 billion, Samsung Electronics preferred 51.6 billion won; institutions bought Samsung Electronics 554.0 billion and SK Hynix 457.7 billion won; foreign net selling of Kospi 200 futures 247 billion won. Samsung Electronics 183,700 won (+1.60%), SK Hynix 1,178,000 won (+0.08%), Xenon 22,850 won (+185.63%, IPO price 8,000 won, market value 317.5 billion won). Fitch AA- stable, growth 3.8% / 3.7% / 2.5% (2026-28), potential growth 1.9%, debt ratio 42.4% (AA median 44.1%), 2029 deficit, 2030 debt 51%, BOK two hikes to 3.75% in H1 2027. NPS: SAA domestic equity ±4.0%p, domestic bonds ±8.9%p from Jan 2027, 2027 target 20.8% → cap 24.8%, domestic equity weight 29.1% at end-June and 26.2% at end-September, FX hedge extended to Dec 31, 2027, five-year excess-return target 0.248%p, absolute 30%→20% / relative 40%→50%. Patent No. 3 million (78 years, fourth country, Rebellions AI chip design), 4th IP master plan 2027-31, PLT accession. Petroleum price cap No. 14 unchanged at 1,724 / 1,713 / 1,320 won from Dec 25 for two weeks; 1.01 trillion won Q3 compensation for five refiners; phased normalization under review. Japan: Nikkei 60,615.39 (+418.76, +0.70%; high 61,036.02, low 60,390.58), TOPIX 3,925.33 (+25.74, +0.66%), JPX Prime 150 1,635.49, Prime turnover 5.48 trillion yen (lowest since Apr 6), 1,281/232/36, 17:00 yen 161.91-92 (+19 sen), 10Y JGB 2.730%, 2Y 1.885%, 30Y 3.985%, futures 126.92, Nov CSPI +3.7% (Oct 4.2%), Ueda's Keidanren speech on AI, FY2027 budget 151.66 trillion yen / new bonds 39.51 trillion / tax revenue 99.76 trillion / defense 13.39 trillion / social security 40.89 trillion / debt service 34.67 trillion / assumed rate 3.9%, 2nd supplementary budget 14.11 trillion, Tokyo CPI core forecast 3.2% / ex-energy 2.6% / headline 3.1%, unemployment forecast 2.4%, Osaka night futures 60,700 (-90). China: Shanghai 3,583.72 (+5.10, +0.14%), Shenzhen 10,478.06 (+0.39%), ChiNext 2,238.04 (+0.48%), STAR 50 1,263.06 (+1.35%), BSE 50 796.15 (+1.83%), turnover 1.198 trillion yuan (-8.6%), 2,943/2,383, 63 limit-ups / 31 limit-downs, automation equipment +4.04%, auto parts +3.39% (11 limit-ups), electric motors +2.97%, fishery -3.11%, yuan midpoint 6.7040 (+41 pips, strongest since July 11, 2022), PBOC net drain 58.5 billion yuan, 7-day Shibor 1.2600%, 3-month 1.3790%.

Where sources differ: foreign net selling is 393.0 billion won (Yonhap, Newsis, FN 392.9 billion) vs 406.7 billion (Condery); institutional net buying is 1.5442 trillion (Yonhap) vs 1.5443 trillion (FN) vs 1.7874 trillion including Nextrade (Etoday). Foreign sales of Samsung Electronics and SK Hynix are 90.9 / 155.2 billion won in the Yonhap table and 95.8 / 160.3 billion in another tally. 10Y Treasury 5.03% (Yahoo, PulSafi, AllWallSt) vs 5.032% (Eastmoney) vs 5.028% (portfolio-terminal). Nasdaq close 25,187.15 (CNBC, MarketWatch) vs 25,193.85 (investingLive); Dow 50,539.15 (CNBC, AP) vs 50,544.04 (investingLive) — we used CNBC/MarketWatch/AP. Gold: futures $3,646.70 (Jiji) vs spot $3,641.58 vs COMEX $3,651.5 — we labeled each. Rare-earth moves differed widely by source (MP Materials +3.69% close per Motley Fool vs -3% / -5.36% premarket elsewhere), so no single-stock closes were cited. The Dec 23 JGB 10-year was reported as 2.725% (Nikkei) and 2.730% (Jiji "unchanged"); the Dec 24 close is 2.730% across Nikkei, Jiji and marketdata.

Not verified: the Dec 24 Dubai assessment (Opinet through Dec 23), December Tokyo CPI and November unemployment actuals (due 08:30 on Dec 25; forecasts only), the FY2027 budget cabinet approval (due later on Dec 25), China's Jan-Nov industrial profits (Dec 27) and December PMIs (Dec 31), the NPC Standing Committee session (Dec 28-31), the exact date Trump signs the bill, China's specific retaliation or rare-earth measures, SpaceX's reported $250 billion Nvidia purchase (unconfirmed), and corporate disclosures during the Dec 25 US/Korea holiday.""",
}

en = {
    "title": en_title,
    "deck": en_deck,
    "summary": en_summary,
    "tags": ["S&P 500", "Santa Claus rally", "Dow Jones", "chip export controls", "Trump", "US-China trade truce", "WTI", "Fitch", "National Pension Service", "3 million patents", "petroleum price cap", "Nikkei", "Shanghai", "Tokyo CPI"],
    "author": "Insight Brief Editorial Desk",
    "authorRole": "Industry & Policy Team",
    "readMinutes": 12,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "This article is for information only and is not investment advice. Figures may be revised by official releases.",
    "sources": en_sources,
    "factCheck": en_fact,
    "body": en_body,
}

# ───────────────────────────── 中文 ─────────────────────────────
zh_title = "圣诞行情开场：标普500报7,430.93点，距历史高点5%——12月25日产业十二选"
zh_deck = ("12月24日圣诞行情窗口开启，标普500涨0.71%报7,430.93点，纳指涨0.63%报25,187.15点，道指涨0.86%报50,539.15点。"
           "特朗普表示将签署芯片出口管制法案、不行使否决权，中方警告将坚决反制。WTI结算价80.93美元（-0.44%），金价3,646.70美元（+0.78%）。"
           "韩国KOSPI在机构1.5442万亿韩元净买入带动下涨0.44%报5,246.43点，惠誉维持韩国AA-评级。")
zh_summary = [
    "12月24日美股提前收盘：标普500涨0.71%报7,430.93点，纳指涨0.63%报25,187.15点，道指涨0.86%报50,539.15点，11个板块全部上涨。当天是圣诞行情七个交易日的首日；标普500较10月6日历史最高收盘价7,818.93点低4.96%，年内涨8.55%。",
    "特朗普对NBC表示将签署《出口管制现代化法》且不行使否决权，中方警告将坚决反制。中国商务部确认中美贸易休战延长6个月至2027年7月10日。WTI结算价80.93美元（-0.44%），布伦特90.80美元（+0.17%），金价3,646.70美元，比特币48,726美元（+3.66%）。",
    "韩国KOSPI在机构净买入1.5442万亿韩元带动下涨0.44%报5,246.43点，外资净卖出3,930亿韩元；科斯达克跌0.45%报737.23点。惠誉维持韩国AA-评级、展望稳定并预计2027年增长3.7%，国民年金结束战略资产配置临时扩围，日本10年期国债收益率报2.730%。",
]

zh_body = r"""12月25日（周五）韩国时间07:21，圣诞节当天首尔与纽约休市，以下均为12月24日收盘数据。纽约提前收盘：**标普500涨0.71%报7,430.93点**，**纳斯达克涨0.63%报25,187.15点**，**道指涨0.86%报50,539.15点**。12月24日是圣诞行情窗口的首日；同日特朗普表示不会否决《出口管制现代化法》，中方警告将"坚决反制"。首尔方面，机构净买入1.54万亿韩元，**KOSPI收报5,246.43点（+0.44%）**。25日东京正常交易，08:30（韩国时间）公布12月东京CPI，并敲定2027年度预算案。

:::cardnews 2026-12-25

## 机构净买入1.54万亿韩元撑起KOSPI 5,246.43点，外资一天后再度卖出

12月24日KOSPI收报**5,246.43点**，涨22.99点（0.44%）。受中美贸易休战延长和美股反弹提振，指数高开1.34%报5,293.32点，盘中最高**5,297.60点**，午后因个人与外资卖出回落至**5,230.48点**，尾盘靠机构买盘收在5,200点上方。科斯达克跌0.45%报737.23点；韩元对美元收报**1,335.4韩元**，跌3.5韩元。主板成交额**10.37万亿韩元**，较前一交易日减少19.1%，为年内最低；上涨368只、下跌490只。

机构净买入**1.5442万亿韩元**，其中金融投资6,004亿韩元、私募基金5,568亿韩元、投资信托2,717亿韩元。外资净卖出3,930亿韩元、个人净卖出1.1824万亿韩元。外资仅一日后又转为卖出，集中抛售SK海力士1,552亿韩元、三星电子909亿韩元、三星电子优先股516亿韩元；机构则买入三星电子5,540亿韩元、SK海力士4,577亿韩元。外资在KOSPI200期货上也净卖出2,470亿韩元。

三星电子涨1.60%报**183,700韩元**，SK海力士涨0.08%报**1,178,000韩元**。科斯达克方面，企业级生成式AI公司Xenon上市首日收报**22,850韩元，较8,000韩元发行价涨185.63%**，开盘25,300韩元（+216%）、盘中最高28,800韩元（+260%），市值达3,175亿韩元。Xenon是2026年最后一单IPO。

## 特朗普将签署、中国将反制——7月10日的休战与1月1日的法案

特朗普12月24日（当地时间）在NBC新闻电话采访中就国会一致通过的《出口管制现代化法》表示："这是一项可能带来很多问题的法案，但我会签署，不会行使否决权。"他说会在法案送达后"尽快"签署。该法案加强了对华先进AI芯片出口管制、扩大国会监督权，并要求盟友在150天内采取同等设备出口管制（MATCH条款），可再宽限90天。中国外交部发言人警告，若美方继续将经贸科技问题政治化、武器化，中方必将坚决反制；中国驻美使馆也发表声明。路透报道称，北京正考虑包括全面禁止在内的稀土出口新限制。

同一天，中国商务部确认中美贸易休战延长**6个月至2027年7月10日**。财政部长贝森特与贸易代表格里尔23日宣布了这一决定。釜山协议以美方暂缓上调对华关税，换取中方放宽稀土出口管制并采购美国农产品。休战延长缓解了供给担忧，美股稀土与关键矿产股回吐了23日的部分涨幅，中概股则上涨（纳斯达克中国金龙指数涨2.03%）。两项议程的时间表各自运行：法案须在2027年1月1日23:59前签署或否决，休战将于7月10日再次到期。

## 圣诞行情首日：标普7,430.93点，距历史高点388点

纽约股市美东时间13时提前收盘。标普500涨**52.49点（0.71%）**报7,430.93点，纳指涨158.19点（0.63%）报25,187.15点，道指涨432.69点（0.86%）报50,539.15点。罗素2000涨0.47%报2,701.40点，纳斯达克100涨0.50%报28,003.51点。标普500的11个板块全部收涨，通信服务与房地产领涨，信息技术涨幅偏小；上涨家数约为下跌家数的4倍（约400比100）。

圣诞行情是《股票交易者年鉴》统计的季节性规律，指年末最后5个交易日与1月前2个交易日。1969年以来标普500在这7个交易日平均上涨1.2%，但2023年（-0.9%）、2024年（-0.5%）、2025年（-0.1%）已连续三年落空。24日收盘7,430.93点较10月6日历史最高收盘价**7,818.93点低4.96%（388点）**，较2025年末的6,845.50点高**8.55%**。当日收盘站上40周均线。本周道指与标普500均上涨近2%，有望连续第二周收涨。

个股方面，微软+1.40%、谷歌+1.21%、苹果+0.95%、Meta +0.91%、英伟达+0.72%（141.83美元）、亚马逊+0.35%，仅特斯拉-0.13%。《纽约时报》报道SpaceX可能在2027年采购约2,500亿美元英伟达AI芯片，两家公司均未证实。英伟达成交量1.165亿股，约为三个月均值的一半。Anthropic涨超2%，创上市以来最高收盘价。博通-0.32%（398.38美元）、美光-1.41%，阿斯麦、AMD、Arm、英特尔均跌超1%——平台与模型公司同设备与存储公司的走势出现分化。

| 项目 | 指标 | 12月23日 | 12月24日 | 变动 |
| --- | --- | --- | --- | --- |
| 美国 | 标普500 | 7,378.44 | 7,430.93 | +52.49 (+0.71%) |
| 美国 | 纳斯达克 | 25,028.96 | 25,187.15 | +158.19 (+0.63%) |
| 美国 | 道琼斯 | 50,106.46 | 50,539.15 | +432.69 (+0.86%) |
| 美国 | 10年期国债 | 5.02% | 5.03% | +1bp |
| 韩国 | KOSPI | 5,223.44 | 5,246.43 | +22.99 (+0.44%) |
| 韩国 | 科斯达克 | 740.53 | 737.23 | -3.30 (-0.45%) |
| 韩国 | 韩元/美元 | 1,338.90 | 1,335.40 | -3.50韩元 |
| 日本 | 日经225 | 60,196.63 | 60,615.39 | +418.76 (+0.70%) |
| 日本 | TOPIX | 3,899.59 | 3,925.33 | +25.74 (+0.66%) |
| 中国 | 上证指数 | 3,578.63 | 3,583.72 | +5.10 (+0.14%) |
| 原油 | WTI 2月 | 81.29美元 | 80.93美元 | -0.36 (-0.44%) |
| 原油 | 布伦特 2月 | 90.65美元 | 90.80美元 | +0.15 (+0.17%) |

## 惠誉AA-、国民年金结束SAA扩围、专利300万件

惠誉12月23日维持韩国国家信用评级**AA-、展望稳定**，韩国企划财政部24日通报了上述内容。惠誉预计韩国2026年增长3.8%、2027年**3.7%**，2028年随芯片需求正常化放缓至2.5%；潜在增长率1.9%。今年国家债务占GDP比重预计为**42.4%**，同比下降6.3个百分点，低于高一档AA国家中位数（44.1%）。惠誉预计合并财政收支将从今年GDP的1.6%赤字转为2027—2028年年均1.5%盈余，但2029年重回赤字、2030年债务率升至51%。惠誉预计韩国央行2027年上半年两次加息至3.75%，此后维持至2028年。

韩国国民年金基金运用委员会24日下午召开第9次会议，决定结束5月为应对波动而临时扩大的国内股票战略资产配置（SAA）容许范围。自2027年1月起，国内股票容许范围为±4.0个百分点（原±3.0），国内债券为±8.9个百分点（原±7.0）；2027年国内股票目标比重维持20.8%，比重上限升至**24.8%**。国民年金国内股票比重已从6月底的29.1%降至9月底的26.2%。委员会还将临时战略外汇对冲比例调整期限延长至2027年，与韩国银行的外汇互换合约延至2027年12月31日；议决2023—2027年五年累计目标超额收益率为**0.248个百分点**；考核中将绝对收益权重由30%降至20%、相对收益由40%升至50%。

韩国国务总理韩成淑24日在政府世宗厅签署第**300万件**专利注册纪念证书，并主持第43次国家知识产权委员会。这是1948年第1号专利以来时隔78年，韩国成为继美国、日本、中国之后全球第四个达到该里程碑的国家；第300万件专利是AI芯片设计企业Rebellions的AI半导体设计技术。委员会确定了《第四次国家知识产权基本计划（2027—2031）》，提出建立AI发明与创作的权属标准，并议决推进加入《专利法条约》（PLT）、自2028年起每年公布知识产权密集型产业统计。同日，产业通商部决定自25日0时起两周内将第14次石油最高价格维持不变（汽油每升1,724韩元、柴油1,713韩元、煤油1,320韩元），确认5家炼油企业第三季度损失补偿1.0078万亿韩元，并表示正在研究最高价格制度的逐步正常化。

## 80.93美元与2.730%——东京、上海与首尔的12月24日

纽约商交所2月WTI跌0.36美元（0.44%）收于**80.93美元**，伦敦ICE 2月布伦特涨0.15美元（0.17%）收于**90.80美元**。周内WTI跌0.4%、布伦特涨0.9%；路透称，特朗普排除对伊朗立即动武后中东供给担忧缓解，但两油年内仍涨超40%。伊朗海军称两天内霍尔木兹海峡以东有12艘船触雷起火。韩国石油公社Opinet公示12月23日迪拜现货**84.51美元**（+0.30美元）。金价涨0.78%至**3,646.70美元**（现货3,641.58美元），比特币涨3.66%至**48,726美元**。美元指数跌0.29%报106.06，VIX跌5.48%报14.82，10年期美债收益率持平于5.03%。

东京方面，日经225涨418.76点（0.70%）报**60,615.39点**，三日来首次反弹；TOPIX涨25.74点（0.66%）报3,925.33点。早盘9:06一度涨至61,036点。东证Prime成交额5.48万亿日元，为4月6日以来约八个半月最低；上涨1,281只、下跌232只。日本10年期国债收益率持平于**2.730%**，2年期1.885%、30年期3.985%；东京17时日元报161.91—92、纽约161.95。日本银行行长植田和男当日在经团联审议员会上以"AI与日本经济"为题演讲，称评估今后加息时机与节奏时，AI动向是重要检查点之一。11月企业服务价格指数同比涨3.7%（10月4.2%）。日经与本田重启合并谈判的报道令日产大涨、本田下跌。

中国方面，上证指数涨5.10点（0.14%）报**3,583.72点**，深证成指涨0.39%报10,478.06点，创业板指涨0.48%报2,238.04点，三日来首次反弹；科创50涨1.35%、北证50涨1.83%。两市成交额1.198万亿元，较前日减少8.6%；上涨2,943只、下跌2,383只。自动化设备（+4.04%）、汽车零部件（+3.39%，11只涨停）领涨，海南自贸区、乳业、旅游酒店与白酒走弱。人民币对美元中间价报**6.7040**，上调41个基点，为2022年7月11日以来最高。央行开展585亿元隔夜逆回购、净回笼585亿元；国家发改委等七部门当日发布"法治护航民营经济"行动重点举措。

> 7,430.93点距历史高点还有388点，5,246.43点站在年内最低成交额之上。12月25日真正的催化剂不在纽约，而在东京08:30的CPI、151.66万亿日元预算案，以及28日首尔与纽约重新开市。

## 圣诞当天：东京08:30公布CPI，151.66万亿日元预算案，28日复市

12月25日圣诞节，美国、韩国与香港股市休市。韩国股市28—30日仅三个交易日，31日休市，1月4日开市；年末分红除权日为29日。纽约28日恢复交易，2026年只剩28、29、30、31日四个交易日，圣诞行情窗口延续至1月前两个交易日。

东京25日正常交易。08:30（韩国时间）总务省公布12月东京都区部消费者物价（中旬速报）：QUICK调查显示，除生鲜食品外的核心CPI预期同比上涨**3.2%**（前值2.9%），为2025年6月以来首次回到3%以上；除生鲜与能源的指数预期2.6%（前值2.5%），整体预期3.1%；同时公布11月失业率（预期2.4%）。日本政府当日敲定2027年度预算案：一般会计总额为历史最高的**151.66万亿日元**（首次超过150万亿），新增国债**39.51万亿日元**，税收**99.76万亿日元**；防卫13.39万亿日元、社会保障40.89万亿日元、国债费34.67万亿日元，假定利率由3.0%上调至3.9%。2026年度第二次补充预算案14.11万亿日元同日敲定。

中国25日同样正常交易。央行25日开展2,000亿元1年期MLF操作；27日公布1—11月工业企业利润，31日公布12月PMI；全国人大常委会28—31日审议金融法、人工智能法等法律草案。首尔年内最后一个交易日为12月30日。"""

zh_sources = [
    {"name": "CNBC — Stock market news for Dec. 24, 2026", "url": "https://www.cnbc.com/2026/12/23/stock-market-today-live-updates.html", "note": "标普500 7,430.93（+0.71%）、纳指25,187.15（+0.63%）、道指50,539.15（+432.69，+0.86%）、圣诞行情7个交易日平均+1.2%、连续三年落空、上涨400对下跌100"},
    {"name": "MarketWatch — U.S. Stocks Climb as Santa Rally Window Opens", "url": "https://www.marketwatch.com/story/u-s-stocks-climb-as-santa-rally-window-opens-03c0ecef", "note": "标普+52.49（+0.71%）至7,430.93、道指+432.69、纳指+158.19（+0.63%）至25,187.15"},
    {"name": "investingLive — US stocks close higher as the Santa Claus rally gets off to a positive start", "url": "https://investinglive.com/stocks/us-stocks-close-higher-as-the-santa-claus-rally-gets-off-to-a-positive-start/", "note": "11个板块全部上涨、通信服务与房地产领涨、IT涨幅最小；微软+1.40%、谷歌+1.21%、苹果+0.95%、Meta +0.91%、英伟达+0.72%（141.83美元）、亚马逊+0.35%、特斯拉-0.13%"},
    {"name": "NBC News — Trump will sign sweeping export controls bill despite reservations", "url": "https://www.nbcnews.com/business/economy/trump-sign-export-controls-bill-reservations-rcna616312", "note": "“不会行使否决权”“送达后尽快签署”；中国外交部与驻美使馆表态"},
    {"name": "Reuters (investing.com) — Trump to sign bill restricting China's access to AI chips", "url": "https://www.investing.com/news/stock-market-news/trump-to-sign-chip-export-controls-into-law-soon-nbc-news-reports-5103996", "note": "中国商务部确认休战延长、MATCH条款150天+90天、路透关于中国稀土出口限制的报道"},
    {"name": "Reuters (investing.com) — Oil steady as Iran fears ease; crude set for 40% annual gain", "url": "https://www.investing.com/news/commodities-news/oil-prices-drop-as-supply-fears-recede-after-trump-rules-out-immediate-iran-action-5103601", "note": "布伦特90.80（+0.15，+0.17%）、WTI 80.93（-0.36，-0.44%）、周内布伦特+0.9%/WTI -0.4%、年内涨超40%"},
    {"name": "财联社 — 周五你需要知道的隔夜全球要闻", "url": "https://www.cls.cn/detail/2572295", "note": "伊朗称两天内霍尔木兹以东12艘船触雷起火、美国30年固定房贷7.21%（前周7.15%）、货币市场基金8.08万亿美元、纽交所空头头寸237.9亿股（+2.2%）、纳斯达克中国金龙指数+2.03%"},
    {"name": "东方财富 — 财经早餐 12月25日周五", "url": "https://finance.eastmoney.com/news/1344,202612243963656565.html", "note": "美债2年4.851%、10年5.032%、30年5.433%；COMEX金3,651.5美元（+0.91%）、银42.81美元（+2.40%）；现货金3,641.58美元（+0.44%）"},
    {"name": "同花顺 — 12月24日收盘快讯", "url": "https://yuanchuang.10jqka.com.cn/20261224/c683231201.shtml", "note": "上证3,583.72（+0.14%）、深成10,478.06（+0.39%）、创业板2,238.04（+0.48%）、北证50 796.15（+1.83%）、成交1.21万亿元（-8.57%）、2,943对2,383"},
    {"name": "新华网(英文) — Chinese shares close higher Thursday", "url": "https://english.news.cn/20261224/db9009a258544d76aa9aab02e2ec565e/c.html", "note": "科创50 1,263.06（+1.35%）、成交约1.2万亿元、机器人、医疗服务、数据安全领涨"},
    {"name": "中国新闻网 — 12月24日人民币对美元中间价报6.7040 上调41个基点", "url": "https://www.chinanews.com.cn/cj/2026/12-24/10753909.shtml", "note": "中间价6.7040（+41基点）、2022年7月11日以来最高"},
    {"name": "韩国政策简报（企划财政部）— 惠誉维持韩国AA-、展望稳定；预计2027年增长3.7%", "url": "https://www.korea.kr/news/policyNewsView.do?newsId=148978737", "note": "惠誉AA-稳定（12月23日）、增长3.8%/3.7%、潜在增长1.9%、债务率42.4%（-6.3个百分点）、AA中位44.1%、2029年赤字与2030年51%"},
    {"name": "韩联社 — 国民年金明年国内股票比重上限24.8%，外汇对冲延长1年（综合）", "url": "https://www.yna.co.kr/view/AKR20261224170851530", "note": "SAA国内股票±4.0个百分点（2027年1月起）、目标20.8%→上限24.8%、外汇对冲延至2027年12月31日、五年超额收益目标0.248个百分点"},
    {"name": "韩国产业通商部 — 第14次最高价格冻结，炼油企业三季度损失补偿额确定", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172585/view?mno=&pageIndex=1", "note": "汽油1,724韩元/升、柴油1,713、煤油1,320（25日起两周）、三季度补偿1.0078万亿韩元、研究逐步正常化"},
    {"name": "日本経済新聞 — 日経平均大引け 3日ぶり反発 418円高の6万615円", "url": "https://www.nikkei.com/article/DGXZQOFL23D850T21C26A2000000/", "note": "日经60,615.39（+418.76，+0.70%）、TOPIX 3,925.33（+25.74，+0.66%）、Prime成交5.48万亿日元、1,281/232/36"},
    {"name": "日本経済新聞 — 外為17時 円相場、続落 161円台後半", "url": "https://www.nikkei.com/article/DGXZQOFL2479C0U6A221C2000000/", "note": "17时161.91—92（+19钱）、欧元/日元173.02—05、欧元/美元1.0687—88"},
    {"name": "日本経済新聞 — 債券15時 長期金利、2.730%で高止まり", "url": "https://www.nikkei.com/article/DGXZQOFL240FM0U6A221C2000000/", "note": "10年期2.730%（+0.005%）、期货126.92（六连跌）、2年1.885%、30年3.985%"},
    {"name": "NHK — 来年度予算案きょう閣議決定へ 一般会計は151.7兆円程度", "url": "https://news.web.nhk/newsweb/na/nd-20261224de97225", "note": "2027年度一般会计151.7万亿日元、新增国债39.5万亿日元"},
    {"name": "時事通信 — 27年度予算案、151兆6,600億円 過去最大、税収99兆7,600億円", "url": "https://www.jiji.com/jc/article?g=eco&k=2026122400565", "note": "151.66万亿日元、税收99.76万亿、防卫13.39万亿、社保40.89万亿、国债费34.67万亿、第二次补正14.11万亿"},
    {"name": "investingLive — Two Tokyo CPI numbers to watch on Christmas Day", "url": "https://investinglive.com/central-banks/two-tokyo-cpi-numbers-to-watch-on-christmas-day-and-why-the-smaller-one-matters-more/", "note": "12月东京核心CPI预期3.2%（前值2.9%）、除生鲜与能源2.6%（2.5%）、整体3.1%（2.8%）、11月失业率预期2.4%、08:30 JST发布"},
    {"name": "韩联社 — 圣诞行情火种？KOSPI连续两日上涨但仅涨0.4%（综合）", "url": "https://www.yna.co.kr/view/AKR20261224123251008", "note": "KOSPI 5,246.43（+22.99，+0.44%）、开盘5,293.32、最高5,297.60、最低5,230.48、外资-3,930亿韩元、个人-1.1824万亿韩元"},
    {"name": "韩国财经新闻(FN News) — 平安夜外资仍未回归…KOSPI小幅收涨", "url": "https://www.fnnews.com/news/202612241538094057", "note": "机构+1.5443万亿韩元（金融投资6,004亿、私募5,568亿、投信2,717亿）、成交10.37万亿韩元（-19.1%）、上涨368/下跌490"},
    {"name": "韩联社 — [个股] 三星、海力士因特朗普对芯片出口管制踩刹车而收涨（综合）", "url": "https://www.yna.co.kr/view/AKR20261224035951008", "note": "三星电子183,700韩元（+1.60%）、SK海力士1,178,000韩元（+0.08%）、Xenon +185.63%至22,850韩元"},
]

zh_fact = {
    "title": "已核实与未能核实",
    "note": """所有数据均为2026年12月24日收盘价与结算价，截至12月25日07:21（韩国时间）。25日圣诞节美国、韩国、香港休市；美国为24日提前收盘（韩国时间25日03:00结束）。涨跌幅为24日单日；美债收益率、美元指数、黄金、比特币为24日纽约收盘。

已核实：标普500 7,430.93（+52.49，+0.71%）、纳指25,187.15（+158.19，+0.63%）、道指50,539.15（+432.69，+0.86%）、罗素2000 2,701.40（+0.47%）、纳斯达克100 28,003.51（+0.50%）、11个板块全涨、上涨家数约4倍、VIX 14.82（-5.48%）、10年5.03%、2年4.85%、30年5.43%、美元指数106.06（-0.29%）、欧元/美元1.0708、美元/日元161.95、金3,646.70美元（+0.78%；现货3,641.58、COMEX 3,651.5）、比特币48,726美元（+3.66%）、货币市场基金8.08万亿美元、30年固定房贷7.21%（前周7.15%）、纽交所空头头寸237.9亿股（+2.2%）。圣诞行情：年末最后5个交易日加1月前2个交易日；1969年以来平均+1.2%；2023年-0.9%、2024年-0.5%、2025年-0.1%；历史最高收盘7,818.93（10月6日）；低4.96%（388点）；年内+8.55%；站上40周均线。特朗普24日对NBC称不会否决《出口管制现代化法》；中国外交部与驻美使馆警告“坚决反制”；中国商务部确认休战延至2027年7月10日。WTI 2月80.93美元（-0.36，-0.44%）、布伦特2月90.80美元（+0.15，+0.17%）、周内WTI -0.4%/布伦特+0.9%、年内涨超40%、迪拜12月23日84.51美元（+0.30，Opinet）、伊朗海军称两天内霍尔木兹以东12艘船触雷。KOSPI 5,246.43（+22.99，+0.44%）、开盘5,293.32、最高5,297.60、最低5,230.48、科斯达克737.23（-3.30，-0.45%）、韩元1,335.4（-3.5）、成交10.37万亿韩元（-19.1%）、上涨368/下跌490；机构+1.54万亿韩元、个人-1.18万亿韩元、外资-3,930亿韩元；外资卖出SK海力士1,552亿、三星电子909亿、三星电子优先股516亿韩元；机构买入三星电子5,540亿、SK海力士4,577亿韩元；外资KOSPI200期货净卖出2,470亿韩元。三星电子183,700韩元（+1.60%）、SK海力士1,178,000韩元（+0.08%）、Xenon 22,850韩元（+185.63%，发行价8,000韩元，市值3,175亿韩元）。惠誉AA-稳定，2026—2028年增长3.8%/3.7%/2.5%，潜在增长1.9%，债务率42.4%（AA中位44.1%），2029年赤字、2030年51%，韩国央行2027年上半年两次加息至3.75%。国民年金：国内股票±4.0个百分点、国内债券±8.9个百分点（2027年1月起），2027年目标20.8%→上限24.8%，国内股票比重6月底29.1%、9月底26.2%，外汇对冲延至2027年12月31日，五年超额收益目标0.248个百分点，绝对30%→20%/相对40%→50%。第300万件专利（78年、全球第四、Rebellions AI芯片设计），第四次知识产权基本计划（2027—2031），推进PLT。第14次石油最高价格自25日起两周维持1,724/1,713/1,320韩元，5家炼油企业三季度补偿1.0078万亿韩元，研究逐步正常化。日本：日经60,615.39（+418.76，+0.70%；最高61,036.02，最低60,390.58）、TOPIX 3,925.33（+25.74，+0.66%）、JPX Prime 150 1,635.49、Prime成交5.48万亿日元（4月6日以来最低）、1,281/232/36、17时161.91—92（+19钱）、10年期2.730%、2年1.885%、30年3.985%、期货126.92、11月企业服务价格指数+3.7%（10月4.2%）、植田经团联演讲、2027年度预算151.66万亿日元/新增国债39.51万亿/税收99.76万亿/防卫13.39万亿/社保40.89万亿/国债费34.67万亿/假定利率3.9%、第二次补正14.11万亿、东京核心CPI预期3.2%/除能源2.6%/整体3.1%、失业率预期2.4%、大阪夜间期货60,700（-90）。中国：上证3,583.72（+5.10，+0.14%）、深成10,478.06（+0.39%）、创业板2,238.04（+0.48%）、科创50 1,263.06（+1.35%）、北证50 796.15（+1.83%）、成交1.198万亿元（-8.6%）、2,943/2,383、63家涨停/31家跌停、自动化设备+4.04%、汽车零部件+3.39%（11家涨停）、电机+2.97%、渔业-3.11%、人民币中间价6.7040（+41基点，2022年7月11日以来最高）、央行净回笼585亿元、7天Shibor 1.2600%、3个月1.3790%。

口径差异：外资净卖出为3,930亿韩元（韩联社、Newsis、FN 3,929亿）与4,067亿（Condery）并存，采用韩联社口径；机构净买入为1.5442万亿（韩联社）、1.5443万亿（FN）与含Nextrade的1.7874万亿（Etoday）并存。外资对三星电子、SK海力士净卖出为90.9/155.2亿韩元（韩联社表）与95.8/160.3亿（另一统计）并存。美10年期5.03%（Yahoo、PulSafi、AllWallSt）与5.032%（Eastmoney）、5.028%（portfolio-terminal）并存。纳指收盘25,187.15（CNBC、MarketWatch）与25,193.85（investingLive）；道指50,539.15（CNBC、AP）与50,544.04（investingLive），采用CNBC/MarketWatch/AP。黄金：期货3,646.70（时事）、现货3,641.58、COMEX 3,651.5，文中已分别标注。稀土股涨跌各源差异较大（MP Materials收盘+3.69%与盘前-3%/-5.36%），未引用个股收盘价。日本10年期12月23日为2.725%（日经）与2.730%（时事“不变”）并存，24日收盘三者均为2.730%。

未能核实：12月24日迪拜原油公示值（Opinet截至12/23）、12月东京CPI与11月失业率实际值（25日08:30发布，仅有预期）、2027年度预算案阁议结果（25日）、中国1—11月工业企业利润（27日）与12月PMI（31日）、全国人大常委会审议结果（28—31日）、特朗普签署法案的具体日期、中国具体反制措施与稀土出口限制、SpaceX报道的2,500亿美元英伟达芯片采购（未经证实）、12月25日美韩休市期间的企业公告。""",
}

zh = {
    "title": zh_title,
    "deck": zh_deck,
    "summary": zh_summary,
    "tags": ["标普500", "圣诞行情", "道琼斯", "芯片出口管制", "特朗普", "中美贸易休战", "WTI", "惠誉", "国民年金", "专利300万件", "石油最高价格", "日经", "上证", "东京CPI"],
    "author": "Insight Brief 编辑部",
    "authorRole": "产业与政策组",
    "readMinutes": 11,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "本文仅供信息参考，不构成投资建议。数据可能因官方发布而修正。",
    "sources": zh_sources,
    "factCheck": zh_fact,
    "body": zh_body,
}

# ───────────────────────────── 日本語 ─────────────────────────────
ja_title = "サンタラリーが開幕、S&P500は7,430.93・KOSPIは5,246——12月25日 産業12選"
ja_deck = ("サンタラリー期間初日の12月24日、S&P500は0.71%高の7,430.93、ナスダックは0.63%高の25,187.15、ダウは0.86%高の50,539.15で終えた。"
           "トランプ氏は輸出管理現代化法に拒否権を行使せず署名すると表明し、中国は対抗措置を警告。WTIは80.93ドル（-0.44%）、金は3,646.70ドル（+0.78%）。"
           "韓国は機関の1兆5,442億ウォン買いでKOSPIが5,246.43（+0.44%）に上昇し、フィッチは韓国のAA-を維持した。")
ja_summary = [
    "12月24日の米国市場は短縮取引で、S&P500は0.71%高の7,430.93、ナスダックは0.63%高の25,187.15、ダウは0.86%高の50,539.15で終え、11業種すべてが上昇した。サンタラリー7営業日の初日で、10月6日の最高値7,818.93まで4.96%、年初来では8.55%高い。",
    "トランプ氏はNBCに輸出管理現代化法へ拒否権を行使せず署名すると述べ、中国は「断固たる対抗措置」を警告した。中国商務省は米中貿易休戦の6カ月延長（2027年7月10日まで）を確認。WTIは80.93ドル（-0.44%）、ブレントは90.80ドル（+0.17%）、金3,646.70ドル、ビットコイン4万8,726ドル（+3.66%）。",
    "韓国KOSPIは機関の1兆5,442億ウォン買いで0.44%高の5,246.43、外国人は3,930億ウォン売り越し、コスダックは0.45%安の737.23。フィッチは韓国をAA-（見通し安定的）に据え置き2027年3.7%成長を予想、国民年金はSAA許容範囲の時限拡大を終了し、日本10年債は2.730%で高止まりした。",
]

ja_body = r"""12月25日（金）07:21（韓国時間）、クリスマスでソウルとニューヨークは休場、以下の数値はすべて12月24日の終値だ。ニューヨークは短縮取引で、**S&P500は7,430.93（+0.71%）**、**ナスダックは25,187.15（+0.63%）**、**ダウは50,539.15（+0.86%）**。24日はサンタラリー期間の初日だった。同日、トランプ氏は輸出管理現代化法に拒否権を行使しないと述べ、中国は「断固たる対抗措置」を警告した。ソウルでは機関の1兆5,442億ウォン買いで**KOSPIが5,246.43（+0.44%）**。東京は25日も通常取引で、08:30（韓国時間）に12月都区部CPIを発表し、2027年度予算案を閣議決定する。

:::cardnews 2026-12-25

## 機関1兆5,442億ウォンでKOSPI 5,246.43—外国人は一日で売りに転じた

12月24日のKOSPIは22.99ポイント（0.44%）高の**5,246.43**で終えた。米中休戦延長と米株反発を受け、前日比1.34%高の5,293.32で寄り付き、朝方に**5,297.60**まで上げたが、午後に個人と外国人の売りで**5,230.48**まで下げ、引け際の機関買いで5,200台を維持した。コスダックは0.45%安の737.23、ウォンは1ドル=**1,335.4ウォン**（3.5ウォン高）。有価証券市場の売買代金は**10兆3,734億ウォン**と前日比19.1%減り年初来最低に。値上がり368銘柄に対し値下がり490銘柄だった。

機関は**1兆5,442億ウォン**の買い越しで、前日に続き2日連続で1兆ウォン台。金融投資6,004億、私募ファンド5,568億、投資信託2,717億ウォンが主体だった。外国人は3,930億ウォン、個人は1兆1,824億ウォンの売り越し。外国人は前日の14営業日ぶり買い越しから一転して売りに回り、SKハイニックス1,552億・サムスン電子909億・サムスン電子優先株516億ウォンを売った。機関はサムスン電子5,540億、SKハイニックス4,577億ウォンを買った。KOSPI200先物も外国人は2,470億ウォンの売り越しだった。

サムスン電子は1.60%高の**183,700ウォン**、SKハイニックスは0.08%高の**117万8,000ウォン**。寄り付きは184,100ウォンと120万1,000ウォンで、SKハイニックスは一時2.63%高まで上げた。コスダックでは企業向け生成AIのゼノンが上場初日に公募価格8,000ウォンを185.63%上回る**2万2,850ウォン**で終え、初値25,300ウォン（+216%）、高値28,800ウォン（+260%）、時価総額は3,175億ウォンとなった。今年の新規上場市場はゼノンで幕を閉じた。

## トランプ氏は署名、中国は反制—7月10日の休戦と1月1日の法案

トランプ米大統領は24日（現地時間）、NBCニュースの電話インタビューで、議会が全会一致で可決した輸出管理現代化法について「問題を起こしうる法案だが署名する。拒否権は行使しない」と述べ、「送られてきたらすぐに」署名すると語った。法案は対中先端AIチップ輸出規制を強化し、議会の監督権限を広げ、同盟国に150日以内に同水準の装置輸出規制を求めるMATCH条項（90日の猶予あり）を含む。中国外務省報道官は、米国が経済・貿易・技術問題の政治化・武器化をやめなければ「断固として反制する」と警告し、在米中国大使館も声明を出した。ロイターは、中国が全面的な輸出禁止を含むレアアース輸出制限を検討していると報じた。

同日、中国商務省は米中の貿易休戦を**2027年7月10日**まで6カ月延長すると確認した。ベッセント財務長官とグリアUSTR代表が23日に発表した内容だ。釜山合意は米国の対中関税引き上げ停止と引き換えに、中国のレアアース輸出規制緩和と米国産農産物の購入を柱とする。休戦延長で供給不安が和らぐと、米国市場ではレアアース・重要鉱物株が前日の上げの一部を返し、中国ADR（ナスダック・ゴールデン・ドラゴン中国指数+2.03%）は上昇した。法案の署名・拒否権の期限は2027年1月1日23時59分、休戦は7月10日に再び切れる。二つの時計は別々に動いている。

## サンタラリー初日—7,430.93、最高値まで388ポイント

ニューヨークは午後1時に取引を終えた。S&P500は**52.49ポイント（0.71%）高の7,430.93**、ナスダック総合は158.19ポイント（0.63%）高の25,187.15、ダウは432.69ドル（0.86%）高の50,539.15。ラッセル2000は0.47%高の2,701.40、ナスダック100は0.50%高の28,003.51だった。S&P500の11業種すべてが上昇し、コミュニケーションサービスと不動産が先行、情報技術は上昇率が小さい方に入った。値上がり銘柄は値下がりの約4倍（約400対100）だった。

サンタラリーはストック・トレーダーズ・アルマナックがまとめる季節性で、年末最後の5営業日と1月最初の2営業日を指す。1969年以降S&P500はこの7営業日で平均1.2%上昇してきたが、2023年（-0.9%）、2024年（-0.5%）、2025年（-0.1%）と3年連続で不発だった。24日の終値7,430.93は10月6日の最高値**7,818.93**より**4.96%（388ポイント）低く**、2025年末の6,845.50より**8.55%高い**。この日は40週移動平均線の上で引けた。今週のダウとS&P500はそろって2%近く上昇し、2週連続の週間上昇を目指している。

個別では、マイクロソフト+1.40%、アルファベット+1.21%、アップル+0.95%、メタ+0.91%、エヌビディア+0.72%（141.83ドル）、アマゾン+0.35%、テスラだけが-0.13%だった。ニューヨーク・タイムズはスペースXが2027年にエヌビディアのAIチップを約2,500億ドル購入する可能性があると報じたが、両社とも確認していない。エヌビディアの出来高は1億1,650万株で3カ月平均の約半分。アンソロピックは2%超上昇し上場来最高値で引けた。ブロードコム-0.32%（398.38ドル）、マイクロン-1.41%、ASML・AMD・ARM・インテルはいずれも1%超下落し、プラットフォーム・モデル企業と装置・メモリ企業の方向が分かれた。

| 項目 | 指標 | 12月23日 | 12月24日 | 変化 |
| --- | --- | --- | --- | --- |
| 米国 | S&P500 | 7,378.44 | 7,430.93 | +52.49 (+0.71%) |
| 米国 | ナスダック総合 | 25,028.96 | 25,187.15 | +158.19 (+0.63%) |
| 米国 | ダウ平均 | 50,106.46 | 50,539.15 | +432.69 (+0.86%) |
| 米国 | 10年債利回り | 5.02% | 5.03% | +1bp |
| 韓国 | KOSPI | 5,223.44 | 5,246.43 | +22.99 (+0.44%) |
| 韓国 | コスダック | 740.53 | 737.23 | -3.30 (-0.45%) |
| 韓国 | ウォン/ドル | 1,338.90 | 1,335.40 | -3.50ウォン |
| 日本 | 日経225 | 60,196.63 | 60,615.39 | +418.76 (+0.70%) |
| 日本 | TOPIX | 3,899.59 | 3,925.33 | +25.74 (+0.66%) |
| 中国 | 上海総合 | 3,578.63 | 3,583.72 | +5.10 (+0.14%) |
| 原油 | WTI2月物 | 81.29ドル | 80.93ドル | -0.36 (-0.44%) |
| 原油 | ブレント2月物 | 90.65ドル | 90.80ドル | +0.15 (+0.17%) |

## フィッチAA-・国民年金のSAA拡大終了・特許300万件—年末の政策3件

フィッチは23日、韓国の国家信用格付けを**AA-、見通し安定的**に据え置いた。韓国企画財政部が24日に伝えた。フィッチはAI輸出好況を背景に2026年3.8%、2027年**3.7%**の成長を見込み、2028年は半導体需要の正常化で2.5%に鈍るとした。潜在成長率は1.9%、今年の国家債務比率は前年比6.3ポイント減の**42.4%**で、一段上のAA国の中央値（44.1%）を下回ると推計した。統合財政収支は今年のGDP比1.6%赤字から2027〜28年に年平均1.5%の黒字に転じるが、2029年に再び赤字、2030年には債務比率51%に上がるとみる。韓国銀行は2027年上半期に2回利上げして3.75%に到達し、2028年まで据え置くと予想した。

国民年金基金運用委員会は24日午後4時の第9回会合で、5月に変動対応で時限的に広げた国内株式の戦略的資産配分（SAA）許容範囲の拡大を終了した。2027年1月から国内株式は±3%ポイントから**±4.0%ポイント**へ、国内債券は±7%ポイントから±8.9%ポイントへ調整される。2027年の国内株式目標比率は20.8%のままで、比率の上限は**24.8%**となる。国内株式比率は6月末の29.1%から9月末に26.2%へ下がっていた。委員会は時限的な戦略的為替ヘッジ比率の調整期間を2027年まで延長し、韓国銀行との通貨スワップを2027年12月31日まで続けること、2023〜27年の5年累積目標超過収益率を**0.248%p**とすること、成果評価で絶対成果を30%から20%へ、相対成果を40%から50%へ変えることも決めた。

韓成淑（ハン・ソンスク）国務総理は24日、政府世宗庁舎で**特許登録300万件**の記念特別登録証に署名し、第43回国家知識財産委員会を主宰した。1948年の第1号特許から78年で、米国・日本・中国に続く世界4番目。300万件目の特許はAI半導体ファブレス企業レベルリオンのAI半導体設計技術だ。委員会は第4次国家知識財産基本計画（2027〜31年）を確定し、AIを用いた発明・創作の権利帰属の基準を整えるとした。特許法条約（PLT）加入の推進と、知識財産集約産業の統計を2028年から毎年公表することも議決した。同じ日、産業通商資源部は25日0時から2週間の第14次石油最高価格を**ガソリン1リットル1,724ウォン**（軽油1,713、灯油1,320）に据え置き、5社の精油会社への2026年7〜9月期の損失補填**1兆78億ウォン**を確定・通知し、最高価格制度の段階的正常化を検討すると述べた。

## 80.93ドルと2.730%—東京・上海・ソウルの24日

ニューヨーク原油のWTI2月物は0.36ドル（0.44%）安の**80.93ドル**、ロンドンICEのブレント2月物は0.15ドル（0.17%）高の**90.80ドル**で清算された。週間ではWTIが0.4%安、ブレントが0.9%高。ロイターは、トランプ氏がイランへの即時軍事行動を否定して地政学リスクプレミアムが縮む一方、両指標とも年間40%超の上昇となっていると報じた。イラン海軍は、ホルムズ海峡東で2日間に12隻の船舶が機雷に触れ炎上したと発表した。韓国石油公社オピネットのドバイ原油は12月23日現物**84.51ドル**（+0.30ドル）。金は0.78%高の**3,646.70ドル**（現物3,641.58ドル）、ビットコインは3.66%高の**4万8,726ドル**。ドル指数は0.29%安の106.06、VIXは5.48%低い14.82、米10年債利回りは5.03%で横ばいだった。

東京では日経平均が418.76円（0.70%）高の**6万615.39円**と3日ぶりに反発し、TOPIXは25.74ポイント（0.66%）高の3,925.33。朝方9時6分に6万1,036円まで上げた。東証プライムの売買代金は5兆4,833億円と4月6日以来の低水準で、値上がり1,281銘柄に対し値下がり232銘柄。長期金利は**2.730%**で変わらず、2年債1.885%、30年債3.985%。円は東京17時161円91〜92銭、ニューヨーク161円95銭前後。植田和男日銀総裁は24日、経団連審議員会で「AIと日本経済」をテーマに講演し、今後の利上げの時期とペースを検討する際にAIの動向が重要な点検ポイントの一つだと述べた。11月企業向けサービス価格指数は前年比3.7%上昇（10月4.2%）。日産とホンダの統合協議再開の報道で、日産が急伸しホンダが売られた。

中国では上海総合が5.10ポイント（0.14%）高の**3,583.72**、深セン成分が0.39%高の10,478.06、創業板が0.48%高の2,238.04と3日ぶりに反発した。科創板50は1.35%、北証50は1.83%高。両市の売買代金は1兆1,980億元と前日比8.6%減り、値上がり2,943銘柄に対し値下がり2,383銘柄だった。自動化設備（+4.04%）と自動車部品（+3.39%、11銘柄がストップ高）が先行し、海南自由貿易港・乳製品・旅行・ホテル・白酒が下げた。人民元の対ドル仲値は**6.7040**と41ポイント切り上がり、2022年7月11日以来の高水準。人民銀行は585億元の翌日物リバースレポで585億元の純回収を行い、発改委など7部門は民間経済の「法治護衛」行動の重点措置を公表した。

> 7,430.93は最高値まで388ポイント、5,246.43は年初来最低の売買代金の上に立つ。25日の本当の材料はニューヨークではなく、東京の8時30分のCPIと151兆6,600億円の予算案、そして28日に戻ってくるソウルとニューヨークの扉だ。

## クリスマスの今日—東京8:30のCPI、151兆6,600億円予算、そして28日

12月25日はクリスマスで、米国・韓国・香港の株式市場が休場する。韓国は28〜30日の3日だけ取引して31日は休場、1月4日に売買を開始する。年末配当の権利落ち日は29日。ニューヨークは28日に再開し、2026年に残る取引日は28・29・30・31日の4日、サンタラリー期間は1月最初の2営業日まで続く。

東京は25日も通常取引。08:30（韓国時間）に総務省が12月の東京都区部消費者物価（中旬速報）を発表する。QUICK調査のコア（生鮮食品を除く）予想中央値は前年比**3.2%**（前月2.9%）で、2025年6月以来の3%台。生鮮食品とエネルギーを除く指数は2.6%（前月2.5%）、ヘッドラインは3.1%の予想。同じ時刻に11月の完全失業率（予想2.4%）が出る。政府はこの日、2027年度予算案を閣議決定する。一般会計総額は過去最大の**151兆6,600億円**（150兆円超えは初）、新規国債**39兆5,100億円**、税収**99兆7,600億円**。防衛関係費13兆3,900億円、社会保障関係費40兆8,900億円、国債費34兆6,700億円、想定金利は3.0%から3.9%に引き上げる。2026年度第2次補正予算案14兆1,100億円も同日閣議決定される。

中国は25日も通常取引。人民銀行は1年物MLF2,000億元を実施し、27日に1〜11月の工業企業利益、31日に12月のPMIが発表される。全人代常務委員会は28〜31日に金融法やAI法などの法律案を審議する。ソウルの年内最終売買日は30日。"""

ja_sources = [
    {"name": "日本経済新聞 — 日経平均大引け 3日ぶり反発 418円高の6万615円", "url": "https://www.nikkei.com/article/DGXZQOFL23D850T21C26A2000000/", "note": "日経平均60,615.39（+418.76、+0.70%）、TOPIX 3,925.33（+25.74、+0.66%）、JPXプライム150 1,635.49、プライム売買代金5兆4,833億円、1,281/232/36"},
    {"name": "日本経済新聞 — 外為17時 円相場、続落 161円台後半", "url": "https://www.nikkei.com/article/DGXZQOFL2479C0U6A221C2000000/", "note": "17時161円91〜92銭（+19銭）、ユーロ円173円02〜05銭、ユーロドル1.0687〜88"},
    {"name": "日本経済新聞 — 債券15時 長期金利、2.730%で高止まり", "url": "https://www.nikkei.com/article/DGXZQOFL240FM0U6A221C2000000/", "note": "10年債2.730%（+0.005%）、先物126円92銭（6日続落）、2年1.885%、5年2.150%、20年3.645%、30年3.985%"},
    {"name": "時事通信 — 〔金利・債券市況〕先物、6日続落＝長期金利は2.730%（24日）", "url": "https://sp.m.jiji.com/article/show/3938855", "note": "10年債385回債2.730%（変わらず）、2年債入札はおおむね無難、2年1.885%・5年2.150%・20年3.645%・30年3.985%・40年4.145%"},
    {"name": "NHK — 来年度予算案きょう閣議決定へ 一般会計は151.7兆円程度", "url": "https://news.web.nhk/newsweb/na/nd-20261224de97225", "note": "2027年度一般会計151兆7,000億円程度、新規国債39兆5,000億円程度"},
    {"name": "日本経済新聞 — 予算案25日決定へ、2027年度最大の151兆円 26年度2次補正は14兆円", "url": "https://www.nikkei.com/article/DGXZQOUA237ZY0T21C26A2000000/", "note": "一般会計151兆6,600億円、防衛関係費13兆3,900億円、強く豊かな日本投資枠、26年度2次補正"},
    {"name": "時事通信 — 27年度予算案、151兆6,600億円 過去最大、税収99兆7,600億円", "url": "https://www.jiji.com/jc/article?g=eco&k=2026122400565", "note": "税収99兆7,600億円、新規国債39兆5,100億円、社会保障40兆8,900億円、防衛13兆3,900億円、地方交付税25兆7,900億円、予備費4兆5,000億円、国債費34兆6,700億円"},
    {"name": "読売新聞 — 初の「150兆円超え」予算案、きょう閣議決定", "url": "https://www.yomiuri.co.jp/economy/20261224-GYT1T00369/", "note": "想定金利3.9%（26年度3.0%）、「強く豊かな日本」投資枠7兆9,100億円・特別会計込み13兆1,000億円、26年度2次補正14兆1,100億円、消費税26兆円"},
    {"name": "investingLive — Two Tokyo CPI numbers to watch on Christmas Day", "url": "https://investinglive.com/central-banks/two-tokyo-cpi-numbers-to-watch-on-christmas-day-and-why-the-smaller-one-matters-more/", "note": "12月都区部コア予想3.2%（前月2.9%）、除く生鮮・エネルギー2.6%（2.5%）、ヘッドライン3.1%（2.8%）、11月失業率予想2.4%、25日8:30 JST"},
    {"name": "SBI証券 — 国内市況デイリーコメント（2026年12月24日大引け）", "url": "https://www.sbisec.co.jp/ETGate/?_ActionID=DefaultAID&_ControlID=WPLETmgR001Control&_PageID=WPLETmgR001Mdtl20&burl=iris_morningInfo&cat1=market&cat2=morningInfo&dir=tl1-minfo%7Ctl2-stmkt%7Ctl3-dcmt&file=index.html&getFlg=on", "note": "高値61,036円（9時6分）、プライム出来高19億1,969万株、売買代金5兆4,833億円、騰落1,281/232/36、33業種28上昇5下落"},
    {"name": "ザイFX! — 東京マーケットダイジェスト・24日 ユーロ高・株高", "url": "https://zai.diamond.jp/articles/-/501368", "note": "植田総裁の経団連講演（AIと日本経済）、11月企業向けサービス価格指数3.7%（前回4.2%）、10月景気動向指数改定 先行117.1・一致118.8、対内株式2,488億円の取得超"},
    {"name": "日本経済新聞 — 東証大引け 日経平均は3日ぶり反発 米中貿易休戦で心理改善", "url": "https://www.nikkei.com/article/DGXZQOFL23D860T21C26A2000000/", "note": "SBGなどAI・半導体関連に買い、日産急伸・ホンダ売られ・トヨタ・キオクシア安、TDK・東エレク・ファナック高"},
    {"name": "CNBC — Stock market news for Dec. 24, 2026", "url": "https://www.cnbc.com/2026/12/23/stock-market-today-live-updates.html", "note": "S&P500 7,430.93（+0.71%）、ナスダック25,187.15（+0.63%）、ダウ50,539.15（+432.69、+0.86%）、サンタラリー7営業日平均+1.2%、3年連続不発、上昇400対下落100"},
    {"name": "investingLive — US stocks close higher as the Santa Claus rally gets off to a positive start", "url": "https://investinglive.com/stocks/us-stocks-close-higher-as-the-santa-claus-rally-gets-off-to-a-positive-start/", "note": "11業種すべて上昇、コミュニケーション・不動産が先行、IT最小、マイクロソフト+1.40%・アルファベット+1.21%・アップル+0.95%・メタ+0.91%・エヌビディア+0.72% 141.83ドル・アマゾン+0.35%・テスラ-0.13%"},
    {"name": "NBC News — Trump will sign sweeping export controls bill despite reservations", "url": "https://www.nbcnews.com/business/economy/trump-sign-export-controls-bill-reservations-rcna616312", "note": "「拒否権は行使しない」「送られてきたらすぐに」、中国外務省・大使館の反発"},
    {"name": "Reuters (investing.com) — Trump to sign bill restricting China's access to AI chips", "url": "https://www.investing.com/news/stock-market-news/trump-to-sign-chip-export-controls-into-law-soon-nbc-news-reports-5103996", "note": "中国商務省が休戦延長を確認、MATCH 150日+90日猶予、レアアース輸出制限検討の報道"},
    {"name": "Reuters (investing.com) — Oil steady as Iran fears ease; crude set for 40% annual gain", "url": "https://www.investing.com/news/commodities-news/oil-prices-drop-as-supply-fears-recede-after-trump-rules-out-immediate-iran-action-5103601", "note": "ブレント90.80ドル（+0.15、+0.17%）、WTI 80.93ドル（-0.36、-0.44%）、週間ブレント+0.9%・WTI -0.4%、年間40%超"},
    {"name": "DTN — Oil Ends Christmas Week Lower Amid Brisk Hormuz Shipments", "url": "https://www.dtnpf.com/agriculture/web/AG/news/world-policy/article/2026/12/24/oil-ends-christmas-week-lower-amid", "note": "WTI週間-0.32ドル（-0.4%）、ブレント週間+0.20ドル（+0.22%）、日中安値WTI 80.24・ブレント89.45"},
    {"name": "時事エクイティ — NY金 続伸、3,646.70ドル（24日）", "url": "https://equity.jiji.com/market_conditions/2026122400367", "note": "NY金3,646.70ドル、NY石油WTI80.93ドル、米株式ダウ432ドル高"},
    {"name": "财联社 — 周五你需要知道的隔夜全球要闻", "url": "https://www.cls.cn/detail/2572295", "note": "イランがホルムズ東で2日間12隻の船が機雷で炎上と発表、米30年固定モーゲージ7.21%（前週7.15%）、MMF 8.08兆ドル、NYSE空売り残237.9億株（+2.2%）、ナスダック中国金龍指数+2.03%"},
    {"name": "东方财富 — 财经早餐 12月25日周五", "url": "https://finance.eastmoney.com/news/1344,202612243963656565.html", "note": "米2年4.851%・10年5.032%・30年5.433%、COMEX金3,651.5ドル（+0.91%）・銀42.81ドル（+2.40%）、現物金3,641.58ドル（+0.44%）"},
    {"name": "同花顺 — 12月24日收盘快讯", "url": "https://yuanchuang.10jqka.com.cn/20261224/c683231201.shtml", "note": "上海総合3,583.72（+0.14%）、深セン成分10,478.06（+0.39%）、創業板2,238.04（+0.48%）、北証50 796.15（+1.83%）、売買代金1.21兆元（-8.57%）、2,943対2,383"},
    {"name": "中国新闻网 — 12月24日人民币对美元中间价报6.7040 上调41个基点", "url": "https://www.chinanews.com.cn/cj/2026/12-24/10753909.shtml", "note": "人民元仲値6.7040（+41ポイント）、2022年7月11日以来の高値"},
    {"name": "韓国政策ブリーフィング（企画財政部）— フィッチ、韓国信用「AA-、安定的」維持…来年成長率3.7%見通し", "url": "https://www.korea.kr/news/policyNewsView.do?newsId=148978737", "note": "フィッチAA-安定的（12月23日発表）、成長3.8%・3.7%、潜在成長率1.9%、債務比率42.4%（-6.3%p）・AA中央値44.1%、2029年赤字・2030年51%"},
    {"name": "聯合ニュース — 国民年金、来年国内株の比重上限24.8%…為替ヘッジ1年延長（総合）", "url": "https://www.yna.co.kr/view/AKR20261224170851530", "note": "SAA国内株式±4.0%p（2027年1月から）、目標20.8%→上限24.8%、為替ヘッジ2027年12月31日まで延長、5年累積目標超過収益率0.248%p"},
    {"name": "韓国産業通商資源部 — 第14次最高価格凍結、精油会社の3四半期損失補填額確定", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172585/view?mno=&pageIndex=1", "note": "ガソリン1,724ウォン・軽油1,713ウォン・灯油1,320ウォン（25日0時から2週間）、3四半期損失補填1兆78億ウォン、段階的正常化検討"},
    {"name": "聯合ニュース — サンタラリーの火種？KOSPI2日連続上昇も0.4%の小幅高（総合）", "url": "https://www.yna.co.kr/view/AKR20261224123251008", "note": "KOSPI 5,246.43（+22.99、+0.44%）、始値5,293.32・高値5,297.60・安値5,230.48、外国人-3,930億ウォン、個人-1兆1,824億ウォン"},
    {"name": "ファイナンシャルニュース — クリスマスイブも戻らない外国人…KOSPI強保合", "url": "https://www.fnnews.com/news/202612241538094057", "note": "機関+1兆5,443億ウォン（金融投資6,004億・私募5,568億・投信2,717億）、売買代金10兆3,734億ウォン（-19.1%）、上昇368・下落490"},
    {"name": "聯合ニュース — [特徴株] サムスン・ハイニックス、トランプ氏の半導体輸出規制にブレーキで上昇（総合）", "url": "https://www.yna.co.kr/view/AKR20261224035951008", "note": "サムスン電子183,700ウォン（+1.60%）、SKハイニックス1,178,000ウォン（+0.08%）、ゼノン+185.63% 2万2,850ウォン"},
]

ja_fact = {
    "title": "確認したこと・できなかったこと",
    "note": """すべての水準は2026年12月24日（木）の終値・清算値で、12月25日（金）07:21 KST時点です。25日はクリスマスで米国・韓国・香港の株式市場が休場、米国は12月24日の短縮取引（韓国時間25日03:00終了）を反映しています。騰落率は24日単日、米国債利回り・ドル指数・金・ビットコインは24日のニューヨーク終了時点です。

確認したこと：S&P500 7,430.93（+52.49、+0.71%）、ナスダック25,187.15（+158.19、+0.63%）、ダウ50,539.15（+432.69、+0.86%）、ラッセル2000 2,701.40（+0.47%）、ナスダック100 28,003.51（+0.50%）、11業種すべて上昇、値上がり対値下がり約4:1、VIX 14.82（-5.48%）、10年5.03%、2年4.85%、30年5.43%、ドル指数106.06（-0.29%）、ユーロ/ドル1.0708、ドル/円161.95、金3,646.70ドル（+0.78%、現物3,641.58、COMEX 3,651.5）、ビットコイン4万8,726ドル（+3.66%）、MMF 8.08兆ドル、30年固定モーゲージ7.21%（前週7.15%）、NYSE空売り残237.9億株（+2.2%）。サンタラリー：年末最後の5営業日と1月最初の2営業日、1969年以来平均+1.2%、2023年-0.9%・2024年-0.5%・2025年-0.1%、最高値7,818.93（10月6日）、-4.96%（388ポイント）、年初来+8.55%、40週移動平均線の上で引け。トランプ氏が24日にNBCへ拒否権不行使を表明、中国外務省・大使館が「断固たる対抗措置」、中国商務省が休戦の2027年7月10日までの6カ月延長を確認。WTI2月物80.93ドル（-0.36、-0.44%）、ブレント2月物90.80ドル（+0.15、+0.17%）、週間WTI -0.4%・ブレント+0.9%、年間40%超、ドバイ12月23日84.51ドル（+0.30、オピネット）、イラン海軍がホルムズ東2日間12隻の機雷炎上を発表。KOSPI 5,246.43（+22.99、+0.44%）、始値5,293.32・高値5,297.60・安値5,230.48、コスダック737.23（-3.30、-0.45%）、ウォン1,335.4（-3.5）、売買代金10兆3,734億ウォン（-19.1%）、上昇368・下落490、機関+1兆5,442億ウォン、個人-1兆1,824億ウォン、外国人-3,930億ウォン、外国人売りSKハイニックス1,552億・サムスン電子909億・サムスン電子優先株516億ウォン、機関買いサムスン電子5,540億・SKハイニックス4,577億ウォン、KOSPI200先物外国人-2,470億ウォン。サムスン電子183,700ウォン（+1.60%）、SKハイニックス1,178,000ウォン（+0.08%）、ゼノン2万2,850ウォン（+185.63%、公募価格8,000ウォン、時価総額3,175億ウォン）。フィッチAA-安定的、2026〜28年3.8%/3.7%/2.5%、潜在成長率1.9%、債務比率42.4%（AA中央値44.1%）、2029年赤字・2030年51%、韓国銀行は2027年上半期に2回利上げし3.75%。国民年金：国内株式±4.0%p・国内債券±8.9%p（2027年1月から）、2027年目標20.8%→上限24.8%、国内株式比率6月末29.1%・9月末26.2%、為替ヘッジ2027年12月31日まで延長、5年目標超過収益率0.248%p、絶対30→20%・相対40→50%。特許300万件（78年・世界4番目・レベルリオンのAI半導体設計）、第4次知的財産基本計画（2027〜31年）、PLT加入推進。第14次石油最高価格は25日から2週間1,724/1,713/1,320ウォン、5社の7〜9月期損失補填1兆78億ウォン、段階的正常化検討。日本：日経平均60,615.39（+418.76、+0.70%、高値61,036.02・安値60,390.58）、TOPIX 3,925.33（+25.74、+0.66%）、JPXプライム150 1,635.49、プライム売買代金5兆4,833億円（4月6日以来最低）、1,281/232/36、17時161円91〜92銭（+19銭）、10年債2.730%、2年1.885%、30年3.985%、先物126円92銭、11月CSPI +3.7%（10月4.2%）、植田総裁の経団連講演、2027年度予算151兆6,600億円・新規国債39兆5,100億円・税収99兆7,600億円・防衛13兆3,900億円・社会保障40兆8,900億円・国債費34兆6,700億円・想定金利3.9%、26年度2次補正14兆1,100億円、都区部CPIコア予想3.2%・除くエネルギー2.6%・ヘッドライン3.1%、失業率予想2.4%、大阪夜間先物60,700円（-90）。中国：上海総合3,583.72（+5.10、+0.14%）、深セン成分10,478.06（+0.39%）、創業板2,238.04（+0.48%）、科創板50 1,263.06（+1.35%）、北証50 796.15（+1.83%）、売買代金1兆1,980億元（-8.6%）、2,943/2,383、ストップ高63・ストップ安31、自動化設備+4.04%、自動車部品+3.39%（11銘柄ストップ高）、電機+2.97%、漁業-3.11%、人民元仲値6.7040（+41ポイント、2022年7月11日以来最高）、人民銀行585億元純回収、7日物Shibor 1.2600%、3カ月1.3790%。

媒体による違い：外国人売り越しは3,930億ウォン（聯合・Newsis・FN 3,929億）と4,067億（Condery）が併存し聯合を採用。機関買い越しは1兆5,442億（聯合）、1兆5,443億（FN）、ネクストレード込み1兆7,874億（Etoday）が併存。外国人によるサムスン電子・SKハイニックス売りは909億/1,552億（聯合表）と958億/1,603億（別集計）が併存し聯合表を採用。米10年債は5.03%（Yahoo・PulSafi・AllWallSt）と5.032%（Eastmoney）・5.028%（portfolio-terminal）が併存。ナスダック終値25,187.15（CNBC・MarketWatch）と25,193.85（investingLive）、ダウ50,539.15（CNBC・AP）と50,544.04（investingLive）が併存しCNBC・MarketWatch・APを採用。金は先物3,646.70ドル（時事）、現物3,641.58ドル、COMEX 3,651.5ドルが併存し本文で区別。レアアース株の騰落は媒体により大きく異なり（MP Materials終値+3.69%と時間外-3%/-5.36%など）、個別終値は引用していない。日本10年債の12月23日値は2.725%（日経・株式マーケットデータ）と2.730%（時事「変わらず」）が併存し、24日終値は三者とも2.730%。

確認できなかったこと：12月24日のドバイ原油公示値（オピネットは12月23日まで）、12月都区部CPI・11月失業率の実績（25日08:30発表前、予想のみ）、2027年度予算案の閣議決定結果（25日）、中国の1〜11月工業企業利益（27日）・12月PMI（31日）、全人代常務委員会の審議結果（28〜31日）、トランプ氏の法案署名の具体的な日時、中国の具体的な対抗措置・レアアース輸出制限、スペースXのエヌビディア製チップ2,500億ドル購入報道（未確認）、12月25日の米韓休場中の企業発表。""",
}

ja = {
    "title": ja_title,
    "deck": ja_deck,
    "summary": ja_summary,
    "tags": ["日経平均", "サンタラリー", "S&P500", "輸出管理現代化法", "トランプ", "米中休戦", "WTI", "フィッチ", "国民年金", "特許300万件", "石油最高価格", "東京都区部CPI", "上海総合"],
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
    assert not re.search(r"[\uac00-\ud7a3]", b), (L, re.findall(r"[\uac00-\ud7a3]", b)[:10])
    assert ":::cardnews 2026-12-25" in b, L
    assert len(re.findall(r"^## ", b, re.M)) >= 5, (L, len(re.findall(r"^## ", b, re.M)))
    assert b.count("\n> ") == 1, L
    assert b.count("\n| ---") == 1, L
    for key in ("title", "deck", "disclaimer"):
        assert not re.search(r"[\uac00-\ud7a3]", i18n[L][key]), (L, key)
    for s in i18n[L]["summary"]:
        assert not re.search(r"[\uac00-\ud7a3]", s), L
    for t in i18n[L]["tags"]:
        assert not re.search(r"[\uac00-\ud7a3]", t), (L, t)
    for s in i18n[L]["sources"]:
        assert not re.search(r"[\uac00-\ud7a3]", s["name"] + s["note"]), (L, s["name"])
    assert not re.search(r"[\uac00-\ud7a3]", i18n[L]["factCheck"]["note"]), L
    assert not re.search(r"[\uac00-\ud7a3]", i18n[L]["author"] + i18n[L]["authorRole"]), L

out = os.path.join(ROOT, "_i18n_1225.json")
json.dump(i18n, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
for L in ("en", "zh", "ja"):
    print(L, "len", len(i18n[L]["body"]), "headings", len(re.findall(r"^## ", i18n[L]["body"], re.M)))
