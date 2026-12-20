#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-21 산업 데일리 12선 — en·zh·ja 원고."""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

cover = {"label": "INDUSTRY 12", "word": "DAILY"}

en_title = "S&P 500 at 7,301 faces Anthropic's Nasdaq-100 debut and a Dec 23 PCE — Industry Daily 12 for Dec 21"
en_deck = ("Friday's three-day rally left the S&P 500 up 3.33% for the week; Anthropic enters the Nasdaq-100 before Monday's open, "
           "Brent holds $90.02 and November PCE lands Wednesday.")
en_summary = [
    "The S&P 500 rose 1.46% to 7,301.33 on Dec 18 and finished the week up 3.33%, its first weekly gain in three weeks; the Nasdaq Composite added 1.92% to 24,888.18. Micron's 6.22% drop kept the SOX to +0.14%.",
    "Anthropic (ANT) joins the Nasdaq-100 before Monday's open alongside GM, Hilton, Kimberly-Clark and Medline; JPMorgan estimates index buying above $12 billion. CoreWeave and four others leave the index.",
    "Oil held its gains after Iran's Revolutionary Guard claimed four more tanker explosions near Hormuz: Brent settled at $90.02, up 6.19% on the week. November PCE (core seen at 3.3%) and the Q3 GDP third estimate arrive Dec 23."
]
en_tags = ["S&P 500", "Nasdaq-100", "Anthropic", "Micron", "Fed", "PCE", "Brent", "Hormuz", "Bitcoin", "Gold",
           "Nike", "Mar-a-Lago", "Bank of Japan"]

en_body = """Monday morning in Asia opens with Friday's US close still doing the talking. The S&P 500 ended Dec 18 at 7,301.33, up 1.46% on the day and 3.33% on the week, its first weekly gain in three weeks. The Nasdaq Composite rose 1.92% to 24,888.18 and the Dow gained 600.84 points to 49,574.63. But the weekend was not quiet: Anthropic joins the Nasdaq-100 before Monday's opening bell, Iran's Revolutionary Guard claimed four more tanker explosions near the Strait of Hormuz, and Wednesday brings the November PCE report that decides whether the Federal Reserve raises rates again in January.

:::cardnews 2026-12-21

## Friday's third straight rally — and what it still owes the PCE

The rally was broad by any measure. All 11 S&P 500 sectors closed higher, 398 of 493 index members advanced, and the S&P 500's three-day gain of 5.9% was its best since April 2025. The index is still 6.62% below its Oct 6 record of 7,818.93, but it has clawed back most of the near-12% drawdown that followed. The Russell 2000 rose 0.72% to 2,687.17.

The move was not a clean AI trade. The Philadelphia Semiconductor Index added just 0.14% to 10,194.41 after surging 15.2% over the previous two sessions — its best two-day gain since November 2002. Micron Technology fell 6.22% to $806.37 after a record quarter whose guidance only narrowly beat forecasts, and it dragged the memory complex with it: SanDisk fell 4.38%, Western Digital 3.93% and Seagate 2.73%. Nvidia erased early losses and closed up 2.50% at $141.22; Apple rose 2.75% and Microsoft 2.95%. Consumer discretionary led the sectors at +2.0%, helped by Carnival's 6.5% jump after earnings, Tesla's 4.6% and Amazon's 1.9%.

The one conspicuous loser was Nike, down 6.7% after fiscal second-quarter revenue missed estimates and China sales slumped, a 2013 low. That split is the story heading into the holiday week: services and travel are holding, China-exposed retail is not.

## Anthropic enters the Nasdaq-100 before the bell

Nasdaq's annual reconstitution takes effect before Monday's open. Anthropic, which listed on Nov 19 at $83 and closed Friday at $155.07 (+12.78%), enters under Nasdaq's fast-entry rules alongside General Motors, Hilton Worldwide, Kimberly-Clark and Medline. CoreWeave — which joined only in June and has lost roughly two-thirds of its value since — Alnylam Pharmaceuticals, DexCom, Microchip Technology and Old Dominion Freight Line leave the index.

The mechanical trade is mostly done. JPMorgan estimated that index funds may need to buy more than $12 billion of Anthropic, and put its index weight near 2.4%; index-tracking funds manage more than $800 billion and typically rebalance at the prior Friday close. What remains is two-way risk: if the index buyers are finished, the stock has to stand on earnings and on the lock-up calendar. The first tranche of 303 million shares becomes available on Jan 5, the second of 353 million on Jan 19.

Anthropic is also reported to be in talks to buy roughly $17 billion of Nvidia hardware, a report traders cited as a catalyst for Thursday's 11.8% jump in Nvidia. Congress has widened its probe into chip sales to China, which remains a headline risk for the whole complex.

## The Fed: 84% for January and a 2-year at 4.81%

The Fed raised its target range by 25bp to 4.00%–4.25% on Dec 9 and its median dot for end-2027 rose to 4.6%, implying two more quarter-point hikes. As of Friday's New York close, 30-day fed funds futures implied an 84% chance of another 25bp hike on Jan 27. The 2-year Treasury yield closed at 4.81% — 68bp above the effective funds rate — and the 10-year at 4.98%, down a basis point on the day. The dollar index firmed to 106.44 even after the Bank of Japan raised its policy rate to 1.5%.

The bond market and the futures market are saying the same thing: policy is not done. The dissenting case rests on the labor market, where November payrolls fell by 6,000 against an expected gain of about 90,000. A second weak jobs report, due Jan 8, would give the doves their argument; until then, the inflation prints carry more weight.

## Wednesday's PCE — the one print that can stop the rally

At 8:30 a.m. ET on Dec 23, the BEA releases November PCE, personal income and spending, durable goods orders and the third estimate of Q3 GDP, followed by new home sales at 10:00. A Bloomberg consensus cited by NH Investment sees 3.7% headline and 3.3% core PCE. Citi expects 3.3% core; Nomura's median is 3.4%, so a cooler reading is not yet a consensus.

The stakes are clear from October: core PCE was 3.3%, the highest since November 2023, and headline 3.8%. The Fed's target is 2%. A core print above 3.3% would revive the January-hike trade and could test three days of equity gains within minutes. A soft print would leave the S&P on track for a fourth weekly gain into year-end.

The rest of the calendar is thin: Conference Board consumer confidence and the Richmond Fed on Dec 22; weekly jobless claims on Dec 24, when US equity markets close early at 1:00 p.m. ET (bonds at 2:00 p.m.); and a full close on Dec 25. KB Home is the only notable earnings report all week. With institutional desks thinning out, even modest orders can move prices more than usual.

## Oil holds $90 on Hormuz claims while barrels keep moving

Brent for February settled at $90.02 (+0.40%) and WTI for January at $81.25 (-0.32%) on Dec 18. The week was the move: Brent +6.19%, WTI +5.25%, after Iran's Revolutionary Guard claimed four more tankers exploded near the Strait of Hormuz on Dec 19 — two on mines and two during ship-to-ship transfers. Reuters could not verify the claim, and maritime analysts have questioned similar mine claims.

The physical market tells a different story. JPMorgan estimates Middle East crude exports are running at 110% of pre-war levels even with Iranian seaborne exports near zero. Only 25 vessels transited Hormuz on Dec 18, about 28% of the roughly 88 a day before the war, but the count has been rising. War-risk insurance remains roughly 32 times normal. Goldman Sachs said the cost of hedging upside oil risk has risen sharply; expectations of a 2027 supply surplus are capping the top end.

## The rest of the tape — VIX, gold, crypto

The Cboe volatility index fell 14.67% to 17.39 on Dec 18 from 20.38, its lowest in a week. Spot gold slipped about 1.0% to $3,657.89 (a second feed showed $3,677.90) and silver lost 1.2% as the dollar firmed. The euro gained 0.55% to 1.0731; the yen closed the New York session at 161.77 per dollar.

Bitcoin closed at $45,700, up 2.08% on the day but down about 2.7% on the week and roughly 64% below its October 2025 high near $126,000. Ether rose 5.5% to about $1,515. The crypto Fear & Greed gauge read 10 — extreme fear — and US spot Bitcoin ETFs saw $915 million of net withdrawals across four sessions. Friday's low was $42,478; the next support analysts cite is $40,800.

## The four-day week in numbers

| Gauge | Dec 11 | Dec 18 | Change |
| --- | --- | --- | --- |
| S&P 500 | 7,066.17 | 7,301.33 | +3.33% |
| Nasdaq Composite | 23,587.96 | 24,888.18 | +5.51% |
| Dow Jones | 48,991.28 | 49,574.63 | +1.19% |
| Russell 2000 | 2,665.62 | 2,687.17 | +1.55% |
| US 10-year yield | 4.93% | 4.98% | +5bp |
| VIX | 19.22 | 17.39 | -9.5% |
| WTI (Jan) | $77.20 | $81.25 | +5.25% |
| Brent (Feb) | $84.77 | $90.02 | +6.19% |
| Bitcoin | ~$46,989 | $45,700 | -2.7% |

The week ahead is compressed: Nasdaq-100 reconstitution Monday, consumer confidence Tuesday, PCE and the GDP third estimate Wednesday morning, and an early close Thursday before Christmas. Two things can change the tone. First, whether Wednesday's core PCE comes in at or below 3.3%. Second, whether Anthropic's index-driven demand was fully spent at Friday's close — the stock's next real test comes on Jan 5.

> Friday's rally was the market's bet that inflation is cooling and AI spending is intact. Wednesday's PCE scores the first claim; Anthropic's January lock-up scores the second.

The S&P 500 enters the shortened week at 7,301.33 with the VIX below 18 and the 10-year under 4.98%. Those three numbers are the cleanest summary of the past week — and all three face the same 8:30 a.m. print on Dec 23. Until then, the market is trading a weekend's worth of headlines: an index change in New York, four tanker claims in Hormuz, and a summit in Florida that ended without a joint statement."""

en_sources = [
    {"name": "CNBC — Dow gains 600 points, Nasdaq rises almost 2% to cap three-day rebound", "url": "https://www.cnbc.com/2026/12/17/stock-market-today-live-updates.html", "note": "Dec 18: S&P 500 7,301.33 (+1.46%), Nasdaq 24,888.18 (+1.92%), Dow 49,574.63 (+1.23%), weekly +3.3%/+5.5%/+1.2%, Micron down more than 6%"},
    {"name": "AP — How major US stock indexes fared Friday 12/18/2026", "url": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-d4b680a5fa081093dd08a4b022ae55ac", "note": "S&P 500 +1.5%, best three-day stretch since April 2025, 6.6% below all-time high"},
    {"name": "AP — US stocks rally to the finish of their best 3-day stretch since two Aprils ago", "url": "https://apnews.com/article/stocks-markets-rates-oil-nvidia-a75a8821396d828af35003cb0aafb3b7", "note": "Micron -6.2% weighed on the market; S&P 500 +1.5%"},
    {"name": "Morningstar/Dow Jones — S&P 500 Rises 3.33% This Week to 7301.33", "url": "https://www.morningstar.com/news/dow-jones/202612187275/sp-500-rises-333-this-week-to-730133-data-talk", "note": "Weekly +235.16 points, largest weekly gain since Nov 27"},
    {"name": "Reuters via StreetInsider — Stocks close higher for third day but Micron weighs on chip rally", "url": "https://www.streetinsider.com/Reuters/Stocks+close+higher+for+third+day+but+Micron+weighs+on+chip+rally/27495926.html", "note": "SOX +0.1% at 10,194.41 after two-day 15.2% surge; S&P 3-day +5.9%, Nasdaq +7.7%; all 11 sectors higher; Nike -6.7%; Micron -6.2%"},
    {"name": "Portfolio Terminal — Stock Market Close December 18, 2026", "url": "https://portfolio-terminal.com/markets/stock-market-close/december-18-2026", "note": "S&P 500 7,301.33, Dow 49,574.63, Nasdaq 24,888.18, Russell 2000 2,687.17 (+0.72%), 6.62% below record, NVDA +2.50%, Micron -6.22%"},
    {"name": "Yahoo Finance — Anthropic, GM, and Hilton stocks set to join the Nasdaq-100", "url": "https://finance.yahoo.com/markets/article/anthropic-gm-and-hilton-stocks-set-to-join-the-nasdaq-100-next-week-while-coreweave-will-get-booted-170724636.html", "note": "Addition of ANT, GM, HLT, MDLN, KMB; removal of ALNY, DXCM, ODFL, MCHP, CRWV; Anthropic IPO price $83"},
    {"name": "Reuters (Investing.com) — Anthropic to join tech heavyweights in Nasdaq 100 on December 21", "url": "https://www.investing.com/news/stock-market-news/anthropic-to-join-tech-heavyweights-in-nasdaq-100-on-december-21-5083213", "note": "Nasdaq announcement Dec 11; effective before open Dec 21"},
    {"name": "Chip Dispatch — Anthropic Joins Nasdaq-100 as Index Buying May Exceed $12 Billion", "url": "https://chipdispatch.com/articles/anthropic-joins-nasdaq-100-as-buying-may-exceed-12-billion", "note": "JPMorgan estimate >$12 billion, quad witching Dec 18, first lock-up expiries Jan 5 and Jan 19"},
    {"name": "Investor's Business Daily — What To Expect From Anthropic, Hilton and GM As They Join Nasdaq-100", "url": "https://www.investors.com/news/anthropic-nasdaq-hilton-gm-general-motors-sp-500-cheniere-kimberly-clark/", "note": "Nasdaq-100 and S&P 500 quarterly rebalance after Friday's close"},
    {"name": "Stockcircle — What to watch in Christmas week: Anthropic joins the Nasdaq-100 Monday", "url": "https://stockcircle.com/feed/what-to-watch-in-christmas-week-anthropic-joins-the-nasdaq-100-monday-and-8bc8e683", "note": "Anthropic $155.07 (+12.78%), CoreWeave $55.51 (+7.56%), funds >$800bn track index; Dec 24 early close 1pm, Dec 25 closed; Dec 23 PCE/GDP/durable goods"},
    {"name": "TalkMarkets — The Week Ahead: U.S. Inflation, Anthropic's Nasdaq-100 Debut And Santa Claus Rally", "url": "https://talkmarkets.com/article/the-week-ahead-us-inflation-anthropics-nasdaq-100-debut-and-santa-claus-rally-in", "note": "Anthropic joins before Monday's bell; CoreWeave, Alnylam, DexCom, Microchip, Old Dominion leave"},
    {"name": "Topstep — Weekly Market Kickoff: December 20, 2026", "url": "https://www.topstep.com/blog/weekly-market-kickoff", "note": "Reported Anthropic talks to buy ~$17B Nvidia hardware; lock-ups Jan 5 303M and Jan 19 353M; SOX +8.6% Thursday (some outlets 7-8%); week-ahead calendar"},
    {"name": "Reuters (Investing.com) — Factbox: Wall St brokerages expect Fed to raise rates in 2027", "url": "https://www.investing.com/news/economy-news/factboxwall-st-brokerages-expect-fed-to-raise-rates-in-2027-as-inflation-persists-5089590", "note": "Dec 16: CME FedWatch 80% for January; Goldman expects final hike in January; most peers see January and March"},
    {"name": "Ken Macro — Will the Fed Raise Rates in January 2027? The Odds and the Dots", "url": "https://kenmacro.com/will-the-fed-raise-rates-in-january-2027/", "note": "Dec 18 5pm NY fed funds futures: 84% for a 25bp hike Jan 27; 2-year 4.81%; target 4.00-4.25%; Oct core PCE 3.3%, headline 3.8%; dot median 4.6% end-2027"},
    {"name": "Kalshi — Fed Rate Odds", "url": "https://kalshi.com/economics/fed-rate-odds", "note": "85% chance of a 25bp hike Jan 27 (as of Dec 20)"},
    {"name": "Frenzy Capital — January 2027 FOMC Meeting: Rate Probabilities", "url": "https://www.frenzycap.com/fedwatch/2027-01-27", "note": "Dec 20: 84% hike, 16% hold; implied EFFR 4.350%"},
    {"name": "FXEmpire — Oil News: WTI and Brent Diverge as Tanker Attacks Meet Steady Exports", "url": "https://www.fxempire.com/forecasts/article/oil-news-wti-and-brent-diverge-as-tanker-attacks-meet-steady-exports-1653783", "note": "Brent Feb $90.02 (+$0.36), WTI Feb $80.69; Iran hit at least 8 tankers Thursday (6 carrying crude); JPMorgan Mideast exports 110% of pre-war"},
    {"name": "Qatar Tribune — Oil set for weekly gain on Middle East tanker attacks", "url": "https://www.qatar-tribune.com/article/270525/business/oil-set-for-weekly-gain-on-middle-east-tanker-attacks", "note": "Brent $90.02, WTI $81.25; weekly Brent +6.2%, WTI +5.2%"},
    {"name": "The Hormuz Strait — Live ship tracker, updated 20 Dec 2026", "url": "https://thehormuzstrait.com/", "note": "25 vessels transited Dec 18, about 28% of the ~88/day pre-war; IRGC claim of 4 tanker hits Dec 19 unverified by Reuters; war-risk cover ~32x normal (Nov 9)"},
    {"name": "Straits.live — Strait of Hormuz Daily Brief, 20 December 2026", "url": "https://straits.live/briefs/2026-12-20", "note": "IRGC claim of 4 more tanker explosions; IMF PortWatch 1 transit Dec 13 vs 85 baseline; Rubio said energy flows recovered to 80%"},
    {"name": "Bastille Post — Oil prices surge over 5 pct weekly as Middle East tanker attacks escalate", "url": "https://www.bastillepost.com/global/article/6474422-oil-prices-surge-over-5-pct-weekly-as-middle-east-tanker-attacks-escalate", "note": "Brent $90.02 (+0.4%), WTI $81.25 (-0.32%), weekly +6.19%/+5.25%; Goldman: hedge costs up sharply"},
    {"name": "Goodman Macro — December 20: Iran conflict update", "url": "https://www.goodman-macro.com/en/articles/20261220-iran/", "note": "IRGC Dec 19: 4 tankers exploded (2 mines, 2 STS transfers); AFP review of ~200 attacks found no mine record; BIMCO Larsen comment"},
    {"name": "Market Moves — Friday, December 18, 2026", "url": "https://marketmoves.rockypanda.com/archive/2026-12-18/", "note": "US 10Y 4.98% (-1bp), VIX 17.39 (-14.67%), dollar (UUP) +0.49%, gold -1.53%, Bitcoin +2.07%"},
    {"name": "Analytics24 — World View, Friday 18 December", "url": "https://www.analytics24.com/macro", "note": "DXY 106.29 (+0.23%), USD/JPY 161.50, EUR/USD 1.0731, gold 3,677.9 (-1.52%), VIX 17.39"},
    {"name": "Corgano — Why did gold go down on Friday? 18 Dec 2026", "url": "https://goldprice.corgano.com/why-is-gold-up-or-down-today", "note": "Gold $3,657.85 (-1.00%), DXY 106.44 (+0.14%), US 10Y 4.98%, WTI $80.69, VIX 17.39"},
    {"name": "ScionTrade — Crypto market recap, December 18, 2026", "url": "https://scion.trade/en/market-recap/2026-12-18", "note": "BTC $45,688 (+2.05%), ETH $1,514 (+5.48%), total market cap $1.7T, BTC dominance 54.2%, Fear & Greed 10"},
    {"name": "AltVerdict — Crypto market on 18 December 2026", "url": "https://altverdict.com/wrap/2026-12-18/", "note": "BTC $45,752 (+2.4%), 7d -2.1%, ETH $1,515 (+5.7%), Fear & Greed 10"},
    {"name": "crypto.news — Bitcoin price rebounds after 12.7% selloff: can BTC reclaim $50K?", "url": "https://crypto.news/bitcoin-price-weekly-analysis-50000-recovery/", "note": "BTC ~$45,677 Dec 18; weekly low $42,478; ~64% below Oct 2025 high near $126,000; US spot BTC ETFs -$915M over four sessions; support $40,800"},
    {"name": "Nikkei Asia — Takaichi cabinet approval rating falls 2 points to 58%: Nikkei poll", "url": "https://asia.nikkei.com/politics/takaichi-cabinet-approval-rating-falls-2-points-to-58-nikkei-poll", "note": "Dec 20 poll; 64% said the food consumption tax cut would not be effective"},
    {"name": "Nikkei — 日銀、政策金利1.5%に引き上げ決定 37年ぶり年3回利上げ", "url": "https://www.nikkei.com/article/DGXZQOUB180VI0Y6A211C2000000/", "note": "BOJ raised policy rate to 1.5% on Dec 18, third hike this year, first in 37 years"},
    {"name": "OANDA — 12月日銀会合の結果｜1.50%へ利上げ", "url": "https://www.oanda.jp/lab-education/market_news/boj-dec-2026-review/", "note": "7-2 vote; rate applies from Dec 21; basic loan rate 1.75%; OIS implied 56.9% chance of 1.75%+ by March"},
    {"name": "Nikkei — 日銀利上げでも円安圧力、日経平均には上昇余地も 今週の市場・予定", "url": "https://www.nikkei.com/article/DGXZQODL2009Z0Q6A221C2000000/", "note": "Dec 20: Jan Fed hike seen keeping yen-selling pressure; JTB year-end overseas travel 810,000 (+2.5%), avg cost 355,000 yen"},
    {"name": "Korea Tomorrow / News2day — Kospi weekly outlook", "url": "https://www.news2day.co.kr/article/20261220500076", "note": "Kospi 5,150.48 on Dec 18, weekly +1.70%; Korea Dec 1-20 exports due Dec 21 09:00; NH range 4,800-5,800"},
    {"name": "Korea Herald via FNNews — [Market Insight] US stocks gain third day; can Kospi join Santa rally?", "url": "https://www.fnnews.com/news/202612200600478334", "note": "Kospi 200 night futures +1.16%; SK Hynix ADR -3.33% to $132.26; Kospi 200 VIX 44.17"},
    {"name": "Korea JoongAng / Chosunbiz — Weekly market outlook", "url": "https://biz.chosun.com/stock/stock_general/2026/12/20/QNEMT35BFZECZGBKWBMDUYMC5I/", "note": "Nov PCE Bloomberg consensus 3.7% headline / 3.3% core; Dec 1-10 exports +83.4%; Micron -6.22%"},
    {"name": "Rise and Risk — Korea market calendar for Dec 21-24", "url": "https://riseandrisk.kr/weekly-stock-schedule/", "note": "Dec 21 Korea Dec 1-20 exports, Nasdaq-100 rebalance; Dec 23 US PCE and GDP third estimate; Dec 25 holiday"},
    {"name": "The Paper — 【下周看点】12月LPR报价即将公布 成品油迎来调价窗口", "url": "https://www.thepaper.cn/newsDetail_forward_34734197", "note": "China LPR Dec 21, 1Y 3.0% / 5Y 3.5% unchanged for 18 months; Q3 NIM 1.41%; refined oil price cut ~330 yuan/ton seen for Dec 24"},
    {"name": "Yicai — 下周关注丨12月LPR报价将出炉", "url": "https://www.yicai.com/news/103498173.html", "note": "China LPR Dec 21; Shanghai REITs indices launch Dec 21; 37 stocks unlock 39.2B yuan; two IPOs"},
    {"name": "Xinhua — 韩文秀：打通住房卖旧买新通道", "url": "https://www.news.cn/20261220/ee9c5e014f2647fbbcadd4649f1775b4/c.html", "note": "China Economic Annual Meeting Dec 20: project company, house-bank, completed-home sales systems; control new supply, destock by city"},
    {"name": "Xinhua Finance — 新华财经周报：12月14日至12月20日", "url": "https://m.cnfin.com/hb-lb/zixun/20261220/4511531_1.html", "note": "China Nov retail sales +0.5%, Jan-Nov property investment -22.1%, Nov power use +4.3%, first-tier new home prices +0.4% y/y"},
    {"name": "Yicai — 事关地方债、房地产、就业增收，韩文秀最新发声", "url": "https://www.yicai.com/news/103498300.html", "note": "Local hidden debt cleared by end-2028, LGFVs exit by end-June 2027; 2027 pensions raised"},
    {"name": "MOFCOM — Notice 2026 No.69 (EPDM anti-dumping sunset review)", "url": "https://www.mofcom.gov.cn/zcfb/blgg/art/2026/art_1a834049fb204fc385d4cf7ba855adc5.html", "note": "Dec 20: 5-year continuation; US 214.9-222.0%, Korea 12.5-24.5%, EU 14.7-31.7%"},
    {"name": "CNR — 2027怎么干 中国经济年会传递新信号", "url": "https://news.cnr.cn/native/gd/kx/20261220/t20261220_527910366.shtml", "note": "China 2027: invest in people, job-friendly growth, monitor AI impact on employment"},
    {"name": "21jingji — 周末要闻速递（12月20日）", "url": "http://www.21jingji.com/article/20261220/herald/8ffff662d09bf2ba61d62cfffd8722bd.html", "note": "State Council executive meeting on budget reform; Han Wenxiu debt deadlines;江淮 recall 25,321 vehicles; Nov electricity use"},
    {"name": "FYI — Anhui Jianghuai (JAC) recall of Zunjie vehicles", "url": "https://m.21jingji.com/article/20261220/herald/0b16d09ac97aa888e8eee168488c0152.html", "note": "JAC recalls Zunjie S800 21,161, V800 3,667, V680 493; brake pedal bracket structural design issue (Dec 19 joint investigation)"},
    {"name": "News.cn (Economic Information Daily) — China vehicle exports top 10 million units", "url": "https://www.news.cn/tech/20261211/d1b31245bde64af89d44632a4dff5ac8/c.html", "note": "Jan-Nov vehicle exports 10.303M (+62.4%); NEV exports 5.174M (+1.2x); Nov NEV exports 562k (+86.9%)"},
    {"name": "Caixin — China's annual vehicle exports top 10 million for first time", "url": "https://www.caixin.com/2026-12-11/102514200.html", "note": "Jan-Nov NEV exports 5.174M (+123%), ICE 5.129M (+27.3%)"},
    {"name": "21jingji — 21早新闻 (Dec 20)", "url": "https://m.21jingji.com/article/20261220/herald/0b16d09ac97aa888e8eee168488c0152.html", "note": "MOFCOM EPDM anti-dumping continuation from Dec 20 for five years; US index rebalance effective Dec 21"},
    {"name": "Straits/FNNews — Korea-US summit: no agreement, $90B deficit", "url": "https://www.fnnews.com/news/202612201817047138", "note": "Trump linked $90B trade deficit and USFK costs; claimed 45,000 USFK vs actual 28,500; Lee targets defense spending at 3.5% of GDP; no joint statement"},
    {"name": "Korea Policy Briefing — Readout of the Korea-US summit by NSA Wi Sung-lac", "url": "https://www.korea.kr/briefing/presidentView.do?newsId=148978358", "note": "Dec 18 summit at Mar-a-Lago 16:08-18:00; nuclear submarine, nuclear energy consultations to accelerate; shipbuilding cooperation"},
    {"name": "Dailian — Evaluation of the Mar-a-Lago summit", "url": "https://www.dailian.co.kr/news/view/1729457/%E6%9D%8E%ED%8A%B8%EB%9F%BC%ED%94%84-%EB%A7%88%EB%9F%AC-%ED%9A%8C%EB%8B%B4-%EC%84%B1%EC%A0%81%ED%91%9C%ED%95%B5%EC%9E%A0%EC%A1%B0%EC%84%A0-%EC%8B%A4-2026", "note": "No joint statement; nuclear sub bilateral agreement to be pursued; no timeline for OPCON transfer"},
    {"name": "Money Today — Korea-US summit: nuclear sub and MASGA to speed up, investment burden rises", "url": "https://www.mt.co.kr/industry/2026/12/20/2026122011155721550", "note": "Nuclear submarine project estimated at 28.9 trillion won; HD Hyundai Heavy +6.18%, Hanwha Ocean +2.71%; Samsung $133B, SK Hynix $44B US investment"},
]

en_fact = {
    "title": "What we verified and what we could not",
    "note": ("All levels are Dec 18, 2026 closes and settlements, checked at 07:15 KST on Dec 21. Dec 21 is a Monday: Korean, Chinese and Japanese markets have not opened and US markets were closed for the weekend; New York finished its Dec 18 session at 06:00 KST on Dec 19. Daily moves are for Dec 18; weekly changes compare with the Dec 11 close.\n\n"
            "Verified: S&P 500 7,301.33 (+1.46%, weekly +3.33%), Nasdaq Composite 24,888.18 (+1.92%, weekly +5.51%), Dow 49,574.63 (+1.23%), Russell 2000 2,687.17 (+0.72%), SOX 10,194.41 (+0.14%), VIX 17.39 (-14.67%), US 10-year 4.98%, 2-year 4.81%, dollar index 106.44, WTI Jan $81.25 (-0.32%, weekly +5.25%), Brent Feb $90.02 (+0.40%, weekly +6.19%); Micron -6.22% to $806.37 on $63.61B revenue; Nvidia +2.50% to $141.22; Nike -6.7%; Carnival +6.5%; Nasdaq-100 additions (Anthropic, GM, Hilton, Kimberly-Clark, Medline) and removals (CoreWeave, Alnylam, DexCom, Microchip, Old Dominion), effective Dec 21; Anthropic $155.07 (+12.78%), $83 IPO price Nov 19; JPMorgan estimate >$12B index buying; Fed target 4.00-4.25%, dot median 4.6% for end-2027, fed funds futures 84% for a Jan 27 hike (Dec 18 5pm NY); Oct core PCE 3.3%, headline 3.8%; Bloomberg consensus (via NH Investment) Nov PCE 3.7% headline / 3.3% core; Bitcoin $45,700 (+2.08%), Fear & Greed 10, spot BTC ETF outflows $915M over four sessions; IRGC Dec 19 claim of 4 tanker explosions (unverified by Reuters), 25 Hormuz transits Dec 18 (~28% of pre-war ~88/day), JPMorgan estimate of Mideast exports at 110% of pre-war; Korea-US summit Dec 18 ended with no joint statement; Korea Dec 1-10 exports $37.67B (+83.4%), chips $18.12B (+243.8%).\n\n"
            "Where sources differed: gold is $3,657.89 (-0.99%) on one feed and $3,677.90 (-1.52%) on another; we used 'about $3,658'. Brent appears as $90.02 and $90.01; we used $90.02. Dollar index appears as 106.44, 106.29 and 106.33; we used 106.44. WTI is quoted as January $81.25 and February $80.69 (contract roll); we used the January contract. The reported $17B Anthropic-Nvidia hardware talks come from a single weekly report (Topstep) and are not confirmed by the companies. Korean weekly foreign net selling ranges from 5.38T to 5.73T won by outlet; we did not cite a single figure.\n\n"
            "Not verified: Korea Dec 1-20 exports (due Dec 21 09:00 KST), China December LPR (due 10:00 KST), US November PCE and Q3 GDP third estimate (Dec 23), the Dec 24 China fuel-price adjustment, Tokyo December CPI (forecast only), final EU-UK EV rules-of-origin agreement (vote Dec 21), and the Dubai crude official price for Dec 18. These are labelled as expectations only."),
}

zh_title = "沪指3,619点周一迎LPR，韩文秀定调2027，尊界召回2.5万辆 — 12月21日产业十二选"
zh_deck = "12月LPR料连续第19个月持平；中国经济年会释放2027年财政、地产与养老信号；美国11月PCE与三季度GDP终值周三公布，Anthropic周一纳入纳斯达克100。"
zh_summary = [
    "12月18日沪指涨0.10%收报3,619.74点，周跌0.26%；深证成指跌0.84%，创业板指跌1.19%，沪深京成交1.36万亿元。12月1—10日出口376.7亿美元、增长83.4%，其中半导体181.2亿美元、增长243.8%。",
    "12月LPR周一10时公布，1年期3.00%、5年期以上3.50%料连续19个月不变。12月20日中国经济年会明确2027年财政更积极有效、地方隐性债务2028年底前清零、适当提高养老金。",
    "商务部对美韩欧EPDM续征反倾销税5年（12月20日起）；江淮召回尊界汽车25,321辆；美国11月PCE（核心预期3.3%）与三季度GDP终值23日公布，布伦特原油收于90.02美元。"
]
zh_tags = ["上证指数", "LPR", "中国经济年会", "韩文秀", "尊界V800", "汽车出口", "全社会用电量", "EPDM反倾销", "成品油调价", "美国PCE", "纳斯达克100"]

zh_body = """12月21日（周一）韩国时间07:15，沪深两市尚未开盘，美国股市处于周末休市。上周五沪指收报3,619.74点，深证成指10,722.55点，创业板指2,338.39点，两市成交1.36万亿元。本周国内有两个固定日程：周一10时公布12月贷款市场报价利率（LPR），周四24时迎来今年最后一轮成品油调价窗口；海外则是美国11月PCE物价指数（23日）和Anthropic纳入纳斯达克100指数（21日）。

:::cardnews 2026-12-21

## 上周五：沪指微涨0.10%，深证成指、创业板指回落

12月18日，沪指涨3.7点（0.10%）收报3,619.74点，深证成指跌90.68点（0.84%）报10,722.55点，创业板指跌28.08点（1.19%）报2,338.39点，科创50涨0.28%报1,343.90点，北证50跌1.88%。沪深京三市成交额1.36万亿元，其中沪市6,204亿元、深市7,262亿元，较前一日小幅缩量；全市场涨跌比1,631:3,726，赚钱效应约30%。盘面上，海南自贸区、旅游酒店、免税店、机场航运板块走高，AI PC、空间计算、元件板块走低。

从周线看，沪指较12月11日的3,629.10点跌0.26%，深证成指涨0.36%，创业板指涨0.92%。指数在3,600点附近反复，量能收窄，说明资金在等待政策与外部数据给出方向。

## 周一10时LPR：19个月不变的共识与真正的看点

全国银行间同业拆借中心于12月21日9时（韩国时间10时）公布12月LPR。11月1年期LPR为3.00%，5年期以上为3.50%，自2025年5月两个期限同步下调10个基点后，已连续18个月不变。市场普遍预期本月仍将維持3.00%和3.50%，这将是连续第19个月“按兵不动”。

不调整的理由集中在银行息差。三季度商业银行净息差为1.41%，仅比一季度1.40%的历史低点微幅回升；9月新发放企业贷款利率3.0%、个人住房贷款利率3.1%，均已低于LPR。东方金诚首席宏观分析师王青认为，9月底以来央行通过再贷款、抵押补充贷款等结构性工具加大对重点领域支持，总量性降息的必要性有所下降；预计2027年央行有望全面降息10到20个基点。

比LPR更直接的是公开市场操作。本周一（21日）有2,465亿元逆回购到期，周五（25日）有4,000亿元MLF到期；上周央行开展10,630亿元逆回购操作，因10,725亿元到期，净回笼95亿元。MLF续做规模将于24日发布预告。

## 中国经济年会：2027年的财政、地产与民生

12月20日，第18届中国经济年会（2026—2027）在北京举行。中央财办分管日常工作的副主任、中央农办主任韩文秀表示，2027年将实施更加积极有效的财政政策，从“量”和“质”两方面发力：一方面保持必要的财政支出强度，合理安排赤字率和债务规模；另一方面提高政策效果，慎重出台有收缩效应的增量政策，涉企重大政策调整要充分听取地方和企业意见，留出合理过渡期。

化债的时间表再次明确：地方政府隐性债务于2028年底之前清零，地方政府融资平台于2027年6月底之前退出。房地产方面，2027年要推动项目公司制、主办银行制、现房销售制等基础制度平稳落地，坚持供需双向发力，坚定不移控增量、分类施策去库存、多措并举扩需求，打通住房“卖旧买新”通道。国家统计局数据显示，1—11月全国房地产开发投资60,761亿元、同比下降22.1%；11月一线城市新建商品住宅价格同比由下降0.1%转为上涨0.4%（上海上涨3.1%），二三线城市同比降幅继续收窄。

民生方面，2027年将适当提高城乡居民基础养老金和退休人员基本养老金，并向待遇较低的群体倾斜；加强“一老一小”服务体系建设，优化生育支持政策。就业上，明年高校毕业生等劳动力供给刚性增长、高质量岗位不足，要构建就业友好型发展方式，并“加强对人工智能就业影响的监测评估和有效应对”。中国社科院副院长李雪松在同一年会上表示，基准情形下2027年GDP增速约为4.5%~4.6%，乐观情形4.7%~4.8%，低通胀格局延续。

## 尊界V800调查与江淮召回25,321辆

12月19日，工业和信息化部、中央网信办、市场监管总局联合调查组通报，尊界V800制动踏板总成支架断裂发生于销轴孔处，断口形貌符合常温下的瞬时过载断裂特征；主要原因是该踏板总成在同平台其他车型方案基础上修改，江淮汽车未充分评估结构变化对支架承载能力的影响，支架结构强度设计存在问题。调查未发现制造工艺、装配质量、环境与老化等问题。

同日，江淮汽车向市场监管总局备案召回计划：召回2025年4月21日至2026年9月27日生产的尊界S800汽车21,161辆，2026年7月3日至10月7日生产的V800汽车3,667辆，2026年7月22日至10月5日生产的V680汽车493辆，合计25,321辆，免费更换优化后的制动踏板总成。

汽车出口仍是亮点。中汽协数据显示，1—11月中国汽车出口1,030.3万辆，同比增长62.4%，年度累计首次突破千万辆；其中新能源汽车出口517.4万辆、同比增长1.2倍，占比首次超过50%。11月新能源汽车出口56.2万辆、同比增长86.9%。

## 用电、消费与商务：11月的几张结构图

国家能源局数据显示，11月全社会用电量8,720亿千瓦时，同比增长4.3%，较9月、10月分别提高3.1和2.8个百分点，为下半年最高增速。1—11月累计用电量98,162亿千瓦时、同比增长3.7%。结构上，充换电服务业用电量1,697亿千瓦时、增长57.1%，互联网数据服务用电量989亿千瓦时、增长40.3%。12月15—16日，全国用电负荷连创冬季历史新高，最高达14.64亿千瓦。

商务部12月20日召开党组扩大会议，明确2027年要把实施扩大内需战略和就业优先战略摆在突出位置，优化消费品以旧换新政策，实施零售业创新提升工程，培育银发经济、体验消费、文旅康养、家政服务等消费增长点；对外要扩大高水平自主开放，适当扩大进口，发展服务贸易、绿色贸易和数字贸易。

贸易救济方面，商务部公告2026年第69号（12月19日）公布期终复审裁定，自2026年12月20日起对原产于美国、韩国和欧盟的进口三元乙丙橡胶（EPDM）继续征收反倾销税，期限5年。税率为美国公司214.9%~222.0%、韩国公司12.5%~24.5%、欧盟公司14.7%~31.7%；对英国的进口措施已于2025年12月20日到期终止。EPDM主要用于汽车密封条、电线和建筑防水卷材。

## 本周日程与海外变量：PCE、纳指100、成品油

**周一（21日）。** 10时公布12月LPR；上交所与中证指数公司发布上证REITs全收益指数和价格指数。美国方面，纳斯达克100年度调整于开盘前生效，Anthropic（ANT）以快速纳入规则加入，通用汽车、希尔顿、金佰利、Medline同时纳入，CoreWeave、Alnylam、DexCom、Microchip、Old Dominion Freight Line被剔除。摩根大通估计指数基金需买入超过120亿美元的Anthropic股票。

**周二（22日）。** 创业板新股宇隆科技申购；美国公布12月消费者信心指数和里士满联储制造业指数。

**周三（23日）。** 北交所新股鑫巨宏申购；北京时间21时30分，美国公布11月PCE物价指数、核心PCE、三季度GDP终值、11月耐用品订单；23时公布11月新屋销售。10月核心PCE为3.3%（2023年11月以来最高），11月预期仍为3.3%，花旗预计3.3%、野村等机构中值3.4%，通胀降温远非共识。

**周四（24日）。** 24时国内成品油调价窗口。金联创测算，截至12月18日第六个工作日，参考原油均价82.61美元/桶，变化率-6.59%，对应汽柴油零售价预计下调330元/吨，机构区间320~400元/吨，92号汽油每升约降0.26~0.34元。上一轮12月10日调价因幅度不足50元/吨而搁浅。

**周五（25日）。** 圣诞节，港股、韩股、美股休市，A股照常交易。12月27日国家统计局公布1—11月规模以上工业企业利润（1—10月同比增长16.0%）。

| 指标 | 12月11日 | 12月18日 | 周变动 |
| --- | --- | --- | --- |
| 上证指数 | 3,629.10 | 3,619.74 | -0.26% |
| 深证成指 | 10,685.28 | 10,722.55 | +0.36% |
| 创业板指 | 2,316.95 | 2,338.39 | +0.92% |
| 科创50 | 1,347.90 | 1,343.90 | -0.30% |
| 沪深京成交额 | 1.54万亿元 | 1.36万亿元 | -11.7% |
| 布伦特原油（2月） | 84.77美元 | 90.02美元 | +6.19% |
| WTI原油（1月） | 77.20美元 | 81.25美元 | +5.25% |

海外市场方面，上周五标普500涨1.46%报7,301.33、周涨3.33%，纳斯达克综合指数涨1.92%报24,888.18、周涨5.51%；费城半导体指数仅涨0.14%，美光科技跌6.22%。伊朗革命卫队19日称霍尔木兹海峡附近4艘油轮爆炸，国际油价一周上涨5%以上。本周美国11月PCE和Anthropic的指数纳入，是A股之外最受关注的两件事。

> 沪指守在3,600点上方，等的不是LPR本身，而是2027年财政与地产政策如何落地；周内的2,465亿元逆回购、4,000亿元MLF和周三的美国PCE，是这段时间最直接的三组数字。

年底前的A股处在“数据公布+产业会议”的密集周：12月22日至23日，第三届中国具身智能与人形机器人创新峰会将在苏州举行；22日成都举办低空经济科创发展大会；23日上海举办2026量子产业大会。这些会议的催化能否兑现，仍取决于成交量和企业利润的修复。"""

zh_sources = [
    {"name": "同花顺 — 12月18日收盘快讯", "url": "https://yuanchuang.10jqka.com.cn/20261218/c683034328.shtml", "note": "沪指3,619.74(+0.10%)、深证成指10,722.55(-0.84%)、创业板指2,338.39(-1.19%)、北证50 813.68(-1.88%)、成交1.36万亿元、涨跌比1631:3726"},
    {"name": "第一财经 — A股收盘｜上证指数涨0.1% 机场航运板块走高", "url": "https://www.yicai.com/brief/103496873.html", "note": "12/18 沪指3,619.74(+0.1%)、深成指10,722.55(-0.84%)、创业板指2,338.39(-1.19%)、科创综指1,531.37(-0.34%)"},
    {"name": "金十数据 — 中国主要指数12月18日收盘", "url": "https://flash.jin10.com/detail/20261218150618292800", "note": "上证+3.7点、深成指-90.68点、沪深300 3,990.7(-0.05%)、创业板-28.08点、科创50 1,343.90(+0.28%)"},
    {"name": "新浪财经 — 收评：创业板指高开低走跌超1%", "url": "https://finance.sina.com.cn/jjxw/2026-12-18/doc-inkepxnk5968261.shtml", "note": "沪深京三市成交1.36万亿元，较昨日缩量40亿元；海南自贸、旅游酒店概念逆势走强"},
    {"name": "澎湃新闻 — 【下周看点】12月LPR报价即将公布 成品油迎来调价窗口", "url": "https://www.thepaper.cn/newsDetail_forward_34734197", "note": "12/21 LPR、11月1年期3.0%·5年期3.5%连续18个月不变、三季度净息差1.41%、9月新发放企业贷款3.0%·住房3.1%、12/24成品油预计下调330元/吨"},
    {"name": "第一财经 — 下周关注丨12月LPR报价将出炉，这些投资机会最靠谱", "url": "https://www.yicai.com/news/103498173.html", "note": "12/21 LPR与上证REITs指数发布、37只个股解禁392亿元、宇隆科技22日申购、鑫巨宏23日申购、产业大会日程"},
    {"name": "东方财富 — 下周，重要数据来了", "url": "https://finance.eastmoney.com/a/202612203959884591.html", "note": "12/23 美11月PCE（10月核心3.3%）、三季度GDP终值、12/24成品油、12/27 1—11月工业企业利润、1—10月+16.0%"},
    {"name": "新浪财经 — 重要数据将公布，来看下周财经大事", "url": "http://finance.sina.com.cn/jjxw/2026-12-20/doc-inkeufmt8212541.shtml", "note": "12/21 LPR、12/24 MLF续做预告、12/25 4000亿元MLF到期、Anthropic 12/21纳入纳斯达克100、美股24日提前收盘25日休市"},
    {"name": "21经济网 — 周末要闻速递（12月20日）", "url": "http://www.21jingji.com/article/20261220/herald/8ffff662d09bf2ba61d62cfffd8722bd.html", "note": "国常会预算改革、韩文秀隐性债务2028年底清零、提高养老金、尊界V800调查结果、江淮召回25,321辆"},
    {"name": "东方财富 — 周末要闻汇总（12月20日）", "url": "https://finance.eastmoney.com/a/202612203959858460.html", "note": "韩文秀财政政策、证监会座谈会、3.9亿元罚没、前11月证券交易印花税2,675亿元(+44.2%)、11月全社会用电量8,720亿千瓦时(+4.3%)"},
    {"name": "新华网 — 韩文秀：打通住房卖旧买新通道", "url": "https://www.news.cn/20261220/ee9c5e014f2647fbbcadd4649f1775b4/c.html", "note": "12/20 第18届中国经济年会、项目公司制·主办银行制·现房销售制、控增量·去库存·扩需求"},
    {"name": "第一财经 — 事关地方债、房地产、就业增收，韩文秀最新发声", "url": "https://www.yicai.com/news/103498300.html", "note": "2027年财政从量和质发力、隐性债务2028年底前清零、融资平台2027年6月底前退出、AI就业影响监测评估"},
    {"name": "央广网 — 2027怎么干 中国经济年会传递新信号", "url": "https://news.cnr.cn/native/gd/kx/20261220/t20261220_527910366.shtml", "note": "投资于人、研究合理调降地方配套比例、就业友好型发展方式、现房销售制"},
    {"name": "新华财经 — 新华财经周报：12月14日至12月20日", "url": "https://m.cnfin.com/hb-lb/zixun/20261220/4511531_1.html", "note": "11月社零+0.5%、1—11月固投-8.9%、房地产开发投资-22.1%、11月一线新房价格同比+0.4%、全社会用电量+4.3%"},
    {"name": "商务部 — 公告2026年第69号（EPDM反倾销期终复审裁定）", "url": "https://www.mofcom.gov.cn/zcfb/blgg/art/2026/art_1a834049fb204fc385d4cf7ba855adc5.html", "note": "12/19发布，12/20起续征5年；美国214.9%~222.0%、韩国12.5%~24.5%、欧盟14.7%~31.7%；英国措施2025/12/20终止"},
    {"name": "钛媒体 — 快报（下周市场大事预告、商务部党组扩大会议）", "url": "https://www.tmtpost.com/nictation/5535990", "note": "下周2,465亿元逆回购到期（集中于21日）、25日4,000亿元MLF到期、37只解禁392亿元、商务部2027年扩内需与就业优先"},
    {"name": "汇通网 — 财经周历 2026/12/21-12/27", "url": "https://rl.fx678.com/index_week/20261221.html", "note": "12/21 一年期LPR前值3.0%预测3.0%、五年期3.5%预测3.5%"},
    {"name": "21财经 — 21早新闻（12月20日）", "url": "https://m.21jingji.com/article/20261220/herald/0b16d09ac97aa888e8eee168488c0152.html", "note": "对美韩欧EPDM续征反倾销税5年、尊界V800调查结果与江淮召回、美股指数调整12/21生效"},
    {"name": "每日经济新闻 — 首次破千万辆！前11个月我国汽车累计出口1030.3万辆", "url": "https://www.nbd.com.cn/articles/2026-12-10/4674606.html", "note": "中汽协12/10发布，1—11月出口1030.3万辆(+62.4%)，首次突破1000万辆"},
    {"name": "经济参考报（新华网）— 前11个月我国汽车累计出口量突破1000万辆", "url": "https://www.news.cn/tech/20261211/d1b31245bde64af89d44632a4dff5ac8/c.html", "note": "11月汽车出口103.2万辆(+41.8%)、新能源汽车出口56.2万辆(+86.9%)；1—11月新能源汽车出口517.4万辆(+1.2倍)"},
    {"name": "财新网 — 中国汽车年度出口首次突破千万辆 新能源汽车占比过半", "url": "https://www.caixin.com/2026-12-11/102514200.html", "note": "1—11月新能源汽车出口517.4万辆(+123%)、燃油车512.9万辆(+27.3%)"},
    {"name": "21财经 — 每经：工信部等三部门通报尊界V800调查结果", "url": "https://m.21jingji.com/article/20261220/herald/0b16d09ac97aa888e8eee168488c0152.html", "note": "12/19通报：支架断裂于销轴孔处，结构强度设计问题；江淮召回尊界S800 21,161辆、V800 3,667辆、V680 493辆"},
    {"name": "澎湃新闻 — 连续18个月不变！政策利率换锚后首期LPR出炉", "url": "https://www.thepaper.cn/newsDetail_forward_34521360", "note": "11/20 LPR 1年期3.0%、5年期以上3.5%，政策利率换锚后首期；2027年降息10~20个基点展望"},
    {"name": "东方财富 — 下周重要数据（中国1—11月规上工业利润）", "url": "https://finance.eastmoney.com/a/202612203959884591.html", "note": "1—10月规上工业利润+16.0%、10月单月+20.1%、12/27公布1—11月、预期中值约15.5%"},
    {"name": "Reuters — Wall St brokerages expect Fed to raise rates in 2027", "url": "https://www.investing.com/news/economy-news/factboxwall-st-brokerages-expect-fed-to-raise-rates-in-2027-as-inflation-persists-5089590", "note": "12/16 1月加息概率80%(CME FedWatch)；高盛预计1月为最后一次加息"},
    {"name": "CNBC — Dow gains 600 points, Nasdaq rises almost 2% to cap three-day rebound", "url": "https://www.cnbc.com/2026/12/17/stock-market-today-live-updates.html", "note": "12/18 标普500 7,301.33(+1.46%)、纳指24,888.18(+1.92%)、道指49,574.63(+1.23%)；周涨3.3%/5.5%/1.2%"},
    {"name": "FXEmpire — Oil News: WTI and Brent Diverge as Tanker Attacks Meet Steady Exports", "url": "https://www.fxempire.com/forecasts/article/oil-news-wti-and-brent-diverge-as-tanker-attacks-meet-steady-exports-1653783", "note": "布伦特2月90.02美元、WTI 2月80.69美元；伊朗周四袭击至少8艘油轮；摩根大通：中东原油出口达战前110%"},
    {"name": "Bastille Post — Oil prices surge over 5 pct weekly as Middle East tanker attacks escalate", "url": "https://www.bastillepost.com/global/article/6474422-oil-prices-surge-over-5-pct-weekly-as-middle-east-tanker-attacks-escalate", "note": "布伦特90.02(+0.4%)、WTI 81.25(-0.32%)，一周分别涨6.19%和5.25%"},
    {"name": "Straits.live — Strait of Hormuz Daily Brief, 20 December 2026", "url": "https://straits.live/briefs/2026-12-20", "note": "伊朗革命卫队称19日又有4艘油轮爆炸（未证实）；IMF PortWatch 12/13通航1艘"},
    {"name": "MK — [Dongyeouido Weekly] Anthropic Joins Nasdaq-100 as U.S. Inflation Tests Santa Rally Hopes", "url": "https://www.mk.co.kr/en/stock/12238617", "note": "Anthropic 11/19上市后快速纳入纳斯达克100；CoreWeave等5只成分股剔除"},
    {"name": "Yahoo Finance — Anthropic, GM, and Hilton stocks set to join the Nasdaq-100", "url": "https://finance.yahoo.com/markets/article/anthropic-gm-and-hilton-stocks-set-to-join-the-nasdaq-100-next-week-while-coreweave-will-get-booted-170724636.html", "note": "新增 Anthropic、通用汽车、希尔顿、Medline、金佰利；剔除 Alnylam、DexCom、Old Dominion、Microchip、CoreWeave"},
    {"name": "Investing.com — Anthropic to join tech heavyweights in Nasdaq 100 on December 21", "url": "https://www.investing.com/news/stock-market-news/anthropic-to-join-tech-heavyweights-in-nasdaq-100-on-december-21-5083213", "note": "纳斯达克12/11宣布，12/21开盘前生效"},
    {"name": "Chip Dispatch — Anthropic Joins Nasdaq-100 as Index Buying May Exceed $12 Billion", "url": "https://chipdispatch.com/articles/anthropic-joins-nasdaq-100-as-buying-may-exceed-12-billion", "note": "摩根大通估计指数买入超过120亿美元；1/5和1/19两批限售解禁"},
    {"name": "Nikkei — 日銀、政策金利1.5%に引き上げ決定", "url": "https://www.nikkei.com/article/DGXZQOUB180VI0Y6A211C2000000/", "note": "日本央行12/18加息至1.50%，12/21起适用"},
    {"name": "The Hormuz Strait — Live ship tracker, updated 20 Dec 2026", "url": "https://thehormuzstrait.com/", "note": "12/18通航25艘，约为战前日均88艘的28%；战争险保费约为正常的32倍"},
    {"name": "Korea Policy Briefing — Korea-US summit outcome briefing", "url": "https://www.korea.kr/briefing/presidentView.do?newsId=148978358", "note": "12/18 韩美首脑会谈（马拉阿戈）约2小时，无联合声明；核潜艇、核电协商加速，造船合作"},
    {"name": "The Paper — 12月LPR报价即将公布（预计降息条件）", "url": "https://www.thepaper.cn/newsDetail_forward_34734197", "note": "同业活期存款利率自律上限或由1.40%下调至1.25%；净息差1.41%"},
    {"name": "Yicai — 2027年财政政策部署（韩文秀）", "url": "https://www.yicai.com/news/103498300.html", "note": "2027年实施更加积极有效财政政策；加强AI就业影响监测评估"},
]

zh_fact = {
    "title": "已核实与未核实事项",
    "note": ("所有指数均为2026年12月18日（周五）收盘价与结算价，数据截至12月21日07:15（韩国时间）。12月21日为周一，韩国、中国、日本股市尚未开盘，美国周末休市，纽约于韩国时间12月19日06:00结束12月18日交易。日涨跌幅为12月18日单日变动，周涨跌幅以12月11日收盘价为基准。\n\n"
             "已核实：上证指数3,619.74(+0.10%，周-0.26%)、深证成指10,722.55(-0.84%，周+0.36%)、创业板指2,338.39(-1.19%，周+0.92%)、科创50 1,343.90(+0.28%)、北证50 813.68(-1.88%)、沪深京成交额1.36万亿元、涨跌比1,631:3,726；12月1—10日出口376.7亿美元(+83.4%)、半导体181.2亿美元(+243.8%)；11月LPR 1年期3.00%、5年期以上3.50%，三季度净息差1.41%，本周逆回购到期2,465亿元、MLF到期4,000亿元；12月20日中国经济年会韩文秀讲话（隐性债务2028年底前清零、融资平台2027年6月底前退出、项目公司制·主办银行制·现房销售制、提高养老金），社科院李雪松2027年GDP基准4.5%~4.6%；1—11月房地产开发投资60,761亿元(-22.1%)、11月一线新房价格同比+0.4%、社零+0.5%、全社会用电量8,720亿千瓦时(+4.3%)、充换电+57.1%、互联网数据+40.3%，12月15—16日最高负荷14.64亿千瓦；商务部公告2026年第69号：12月20日起对美韩欧EPDM续征反倾销税5年（美214.9%~222.0%、韩12.5%~24.5%、欧14.7%~31.7%）；尊界V800调查结果与江淮召回25,321辆；1—11月汽车出口1,030.3万辆(+62.4%)、新能源汽车出口517.4万辆(+1.2倍)；12月24日成品油预计下调330元/吨（金联创，截至18日均价82.61美元、变化率-6.59%）；37只解禁392亿元；布伦特90.02美元(+0.40%，周+6.19%)、WTI 81.25美元(-0.32%，周+5.25%)；12月21日纳斯达克100调整（Anthropic、通用汽车、希尔顿、金佰利、Medline纳入；CoreWeave、Alnylam、DexCom、Microchip、Old Dominion剔除）；标普500 7,301.33(+1.46%)、纳指24,888.18(+1.92%)、美光-6.22%；12月23日美国11月PCE（10月核心3.3%）。\n\n"
             "口径差异：周度成交额与涨幅以交易所收盘数据计算，部分媒体对深成指周涨幅的统计为+0.36%，与12月11日收盘价对比一致；深成指12月11日收盘10,685.28点为按周涨幅反推，正文表格标注为周变动。国际油价中布伦特存在90.02与90.01美元两种收盘报价，本文采用90.02美元。人民币中间价6.7060（12月18日）。\n\n"
             "未核实/待公布：12月LPR实际报价（21日10时）、12月1—20日韩国出口（21日9时）、美国11月PCE与三季度GDP终值（23日）、12月24日24时成品油实际调价幅度、12月25日东京都区部CPI、欧盟—英国电动车原产地规则最终决定（12月21日）、12月18日迪拜原油官方价。上述均以预期或日程形式呈现。"),
}

ja_title = "日経先物6万1,450円、21日から日銀1.5%とキオクシア自社株買い — 12月21日 産業12選"
ja_deck = "日経平均は週間5.07%高の6万482円で終え、週明けは先物主導で6万1,000円台のスタートが視野。23日米11月PCE、24日植田総裁講演、25日12月都区部CPIが方向を決める。"
ja_summary = [
    "日経平均は12月18日に716円39銭（1.20%）高の6万482円35銭で終え、週間5.07%高と2週ぶりに反発した。大阪の夜間取引では先物が6万1,450円まで上がり、21日から日銀1.5%が適用される。",
    "21日からキオクシアが上限4億株・2.2兆円の自社株買いを開始し、ナスダック100にはアンソロピックが加わる。23日に米11月PCE（コア予想3.3%）と日銀10月会合の議事要旨、24日に植田総裁講演、25日に12月都区部CPI（予想コア3.2%）。",
    "高市内閣の支持率は58%に2ポイント低下し、食料品消費税減税に「効果があるとは思わない」が64%。ホルムズ海峡のタンカー炎上でブレントは90.02ドル、円は161円77銭で4週連続の円安となった。"
]
ja_tags = ["日経平均", "日銀", "利上げ", "キオクシア", "自社株買い", "アンソロピック", "ナスダック100", "円相場",
           "米PCE", "都区部CPI", "高市内閣", "消費税減税", "原油"]

ja_body = """12月21日（月）の東京市場は、18日に付けた金曜の終値と、週末に上がった先物の水準を抱えて始まる。日経平均の18日終値は6万482円35銭（前日比+716円39銭）、週間では2,917円74銭（5.07%）高と2週ぶりに反発した。大阪の夜間取引で先物は6万1,450円（+930円）、CMEは6万1,465円まで上がり、6万1,000円台での寄り付きが視野に入る。週明けは、日銀の1.5%利上げが21日から適用され、キオクシアの自社株買いが始まり、米国ではアンソロピックがナスダック100に加わる。今週の山場は23日の米11月PCEと24日の植田総裁講演、25日の12月都区部CPIだ。

:::cardnews 2026-12-21

## 金曜の東京：週間5.07%高、先物は6万1,450円

18日の日経平均は716円39銭（1.20%）高の**6万482円35銭**で終え、週間では**2,917円74銭（5.07%）高**だった。TOPIXは3,844.38（+0.74%、週間+1.72%）にとどまり、グロース250は688.06（-0.09%）と逆に下落した。値上がり971銘柄、値下がり525銘柄、東証プライムの売買代金は10兆340億円と今月の高水準。押し上げの中心はアドバンテストで1銘柄で約297円、続いてコナミグループ、ソフトバンクグループ、任天堂が並んだ。押し下げの首位はリクルートホールディングスだった。

16日の安値5万6,803円63銭から18日の高値まで4,000円を超える上昇で、週の想定レンジは5万9,200〜6万2,200円（25日線5万9,223円、12月4日高値6万2,157円84銭）。週明けは先物の水準がレンジの上端に近く、寄り付きで上げた後に利益確定売りが出やすい。

## 21日から日銀1.5%適用、キオクシア自社株買い開始

日銀は18日の決定会合で政策金利を0.25%引き上げ、**1.50%**とすることを決めた（賛成7・反対2）。6月、9月に続く年3回の利上げで、年3回は1989年以来37年ぶり、政策金利としては1995年以来31年ぶりの水準になる。無担保コール翌日物の誘導目標は**21日から**適用され、基準貸付利率は1.75%に上がる。声明は「基調的な物価上昇率が2%の目標と概ね整合的な水準」と評価を強め、引き続き利上げを進める方針を明記した。植田和男総裁は会見で、次の利上げの時期やペースについて予断を持っていないと述べた。

家計への波及はこれからだ。三菱UFJ銀行は2027年2月1日から普通預金金利を0.5%から**0.6%**に引き上げると発表した。100万円を1年預けた場合の利息は税引き前で5,000円から6,000円になる。変動型住宅ローンの基準金利も3メガバンクで0.25%引き上げられる見通しで、現在の3.375〜3.625%からさらに上がる。市場は次の利上げを3月会合とみており、OISから計算すると3月会合後に1.75%以上になっている確率は56.9%（16日時点）だった。

キオクシアホールディングスは12月4日に発表した自社株買いを**21日から**開始する。上限は**4億株・2兆2,000億円**、期限は2027年3月31日。約67営業日に均等に割ると1日あたり約330億円で、18日までの20営業日の平均売買代金（約1兆3,800億円）の約2.4%にあたる。一方、18日の米国ではマイクロンがガイダンスの弱さから6.22%下落し、キオクシアには逆風だ。自社株買いの買いとメモリー株安のどちらが勝つか、今週の半導体株の焦点になる。

## 為替と金利：円は161円77銭、10年債2.690%

18日のニューヨーク市場でドル円は**161円75〜85銭**と4週連続の円安で終えた。東京市場の終値は161円63銭前後、17日未明には一時**162円26銭**と7月30日以来の高値をつけた。日銀が利上げしても、植田総裁が次の時期を示さなかったことで円を買う動きは続かなかった。長い目で見れば日米金利差はすぐには縮まらない。次の材料は24日の経団連での植田総裁講演と28日の「主な意見」、1月21〜22日の会合と展望レポートだ。

長期金利の指標である10年債利回りは2.690%（一時2.720%）。163円に近づくほど政府・日銀による円買い介入への警戒が強まる。原油高と米金利高が同時に進めば円安圧力は残りやすい。

## アンソロピックが21日からナスダック100に、比率約2.4%

ナスダック100の年次見直しが21日の取引から反映される。11月19日に上場したばかりの**アンソロピック（ANT）**がファスト・エントリーで加わり、ゼネラル・モーターズ、ヒルトン、キンバリー・クラーク、メドラインも新規に採用される。コアウィーブ、アルナイラム、デクスコム、マイクロチップ、オールド・ドミニオンが外れる。

JPモルガンはアンソロピックの指数構成比を約**2.4%**と試算し、指数連動ファンドの買いが**120億ドル**を超える可能性があるとした。18日のアンソロピック株は**155.07ドル（+12.78%）**で終え、公開価格83ドルを大きく上回っている。買いが18日の大引けに集中したとすれば、21日の取引は一旦の需給通過になる。次の関門は1月5日（3億300万株）と1月19日（3億5,300万株）のロックアップ解除だ。アンソロピックがエヌビディアのハードウェアを約170億ドル規模で購入する協議をしているとの報道もある。

## 高市内閣支持率58%、税制大綱と防衛費

日本経済新聞とテレビ東京が18〜20日に実施した世論調査（946人）では、高市早苗内閣の支持率は**58%**と前回から2ポイント下がり、不支持率は35%に上がった。支持率が6割を下回るのは7月以来5カ月ぶりだ。2027年4月から2年間、食料品の消費税率を1%に下げる法が成立しているが、物価高対策として**「効果があるとは思わない」が64%**、「効果がある」は30%だった。減税を2029年3月末で終え延長しない方針を「評価しない」は56%。防衛費66兆円計画を「評価する」は52%、法人増税に賛成は54%で、財源の説明が次の争点になる。

18日には自民党・日本維新の会が2027年度の与党税制改正大綱をまとめた。法人税の租税特別措置による減収は24年度時点で3.2兆円に上るのに対し、今回の見直しによる増収は3,000億円程度にとどまった。防衛費は今後5年で66.3兆円（契約ベースで70兆円）に膨らみ、法人税増税やガソリン税の旧暫定税率廃止の財源手当ては先送りされた。政府は31年度の防衛費を13.5兆円程度とする方針で、高市首相は追加財源を「段階的に確保する」と述べている。

## ホルムズと原油90ドル、海外の数字

イランの革命防衛隊は19日、ホルムズ海峡の近くでタンカー**4隻**が爆発して炎上したと主張した。2隻は機雷、2隻は海峡東側での船から船への積み替え中だったとしているが、ロイターは確認できていない。17日にもイランが24時間でタンカー少なくとも8隻（原油輸送船6隻を含む）を攻撃したと報じられた。

18日の原油はブレント2月物が**90.02ドル（+0.40%）**、WTI 1月物が**81.25ドル（-0.32%）**で終え、週間ではブレントが**6.19%**、WTIが**5.25%**上がった。攻撃が増える一方で油は流れている。JPモルガンは、イランの海上輸出が実質ゼロでも中東の原油輸出は戦前の**110%**に達していると推計した。ホルムズの通航は18日で25隻と戦前の1日約88隻の**28%**まで戻ったが、まだ半分にも届かない。

そのほかの海外の数字として、台湾のIT企業19社の11月売上高は前年同月比**55%増**と、AIサーバー以外の産業用コンピューターにも需要が広がった（日経、21日7時）。オーストラリアの州首相はレアアースを日本へ安定供給するため鉄鉱石型の長期契約を提案した（日経、21日5時）。BYDは日本でピックアップトラック「サメ」を投入し、国内の低迷を打開する構えだ。日本政策金融公庫は中小企業向け融資枠を1.4倍、上限**20億円**に引き上げる。JTBは年末年始の海外旅行者を前年同期比2.5%増の81万人、1人あたり平均旅行費用を10%増の35万5,000円と予測し、費用は2000年以降で最高になる。

## 今週の日程：23日米PCE、24日植田講演、25日都区部CPI

| 指標 | 12月11日 | 12月18日 | 週間 |
| --- | --- | --- | --- |
| 日経平均 | 57,564.61 | 60,482.35 | +5.07% |
| TOPIX | 3,779.24 | 3,844.38 | +1.72% |
| ドル円（東京） | 161.36 | 161.63 | +0.27円 |
| 日本10年債 | 2.655% | 2.690% | +3.5bp |
| WTI（1月物） | 77.20ドル | 81.25ドル | +5.25% |
| ブレント（2月物） | 84.77ドル | 90.02ドル | +6.19% |

**21日（月）。** 日銀1.5%適用、キオクシア自社株買い開始。中国の12月LPR、韓国の1〜20日輸出が同じ日。米国ではアンソロピックがナスダック100に加わる。東京市場では年末の買い手が動き出す日になる。

**22日（火）。** 日銀が消費者物価のコア指標を公表。夜には米12月消費者信頼感指数。

**23日（水）。** 8時50分に日銀10月会合の議事要旨（利上げを見送った10月の議論）。22時30分に米11月PCE物価指数（コア予想3.3%、10月3.3%）、7〜9月期GDP確定値、耐久財受注。同じ夜に米新築住宅販売。

**24日（木）。** 植田総裁が経団連の審議員会で講演する。夜の米国市場はクリスマス前で短縮取引（日本時間25日3時まで）。

**25日（金）。** 8時30分に12月東京都区部CPI（コア予想+3.2%、11月+2.9%）。米欧の市場は休場。国内決算はしまむら、高島屋、J.フロントリテイリング。

> 日経平均は6万円台を回復し、先物は6万1,000円台を示す。だが14日発表の日銀短観で大企業製造業が置いた下期の想定為替は154円74銭で、18日の水準より約7円も円安が進んでいる。円安が輸出企業の業績を支える一方、23日の米PCEが予想を上回れば、円安と株安が同時に来る。

日経平均の18日終値は6万482円35銭、週間で5.07%上昇した。21日からは日銀の1.5%が適用され、キオクシアの自社株買いが始まり、ナスダック100にアンソロピックが加わる。23日の米11月PCE、24日の植田総裁講演、25日の12月都区部CPIが年度内最後の材料だ。クリスマス休暇で海外投資家が抜ければ、薄商いの中で小さな注文が値幅を大きくする。6万円台を維持できるかどうかが、年末相場の最初の確認点になる。"""

ja_sources = [
    {"name": "日本経済新聞 — 日銀、政策金利1.5%に引き上げ決定 37年ぶり年3回利上げ", "url": "https://www.nikkei.com/article/DGXZQOUB180VI0Y6A211C2000000/", "note": "12/18 政策金利0.25%引き上げ1.5%、6月・9月に続く年3回、1995年以来31年ぶり水準、AI関連需要と円安を警戒"},
    {"name": "OANDA — 12月日銀会合の結果｜1.50%へ利上げ", "url": "https://www.oanda.jp/lab-education/market_news/boj-dec-2026-review/", "note": "賛成7・反対2、12/21から適用、基準貸付利率1.75%、次の会合1/21〜22、3月会合後に1.75%以上確率56.9%(OIS・12/16時点)、11月コアCPI 2.6%"},
    {"name": "朝日新聞 — 【詳報】日銀1.5%利上げ", "url": "https://www.asahi.com/articles/ASVDK0SKXVDKULFA039M.html", "note": "政策金利1.5%は1995年4月以来約31年ぶり、変動型住宅ローン基準金利0.25%引き上げ見通し、3メガ3.375〜3.625%、預金金利引き上げ相次ぐ"},
    {"name": "日本経済新聞 — 日銀・植田総裁、金融環境「まだかなり緩和的」 追加利上げに意欲", "url": "https://www.nikkei.com/article/DGXZQOUB1753A0X11C26A2000000/", "note": "12/18 会見：引き続き政策金利を引き上げる、中東情勢・AI・為替をリスクに"},
    {"name": "日本経済新聞 — 利上げ継続の日銀、次の山場は「2027年春」", "url": "https://www.nikkei.com/article/DGXZQOUB16AFA0W6A211C2000000/", "note": "市場は2027年3月会合を有力視、日銀内には慎重な声"},
    {"name": "日本経済新聞 — 日銀利上げでも円安圧力、日経平均には上昇余地も 今週の市場・予定", "url": "https://www.nikkei.com/article/DGXZQODL2009Z0Q6A221C2000000/", "note": "12/20 18:00 1月FRB利上げ見込みで円売り続く、年末年始海外旅行者81万人(+2.5%)・平均35万5,000円(+10%、2000年以降最高)"},
    {"name": "ヨリビケ — 日経平均 来週の見通し（12/20）", "url": "https://yoribike.jp/a/2026-12-20-feature-next-week", "note": "大阪夜間先物6万1,450円、キオクシア自社株買い21日開始 上限4億株・2.2兆円、1日約330億円、20営業日平均売買代金約1兆3,800億円の2.4%、アンソロピック構成比約2.4%、12/21月例経済報告・中国LPR"},
    {"name": "TBL Advisory — 週間金融市場展望と投資戦略【12月21日-25日】", "url": "https://tbladvisory.com/2026122125weekly/", "note": "日経平均想定レンジ5万9,200〜6万2,200円、25日線5万9,223円、12/4高値6万2,157円84銭、23日米コアPCE・日銀議事要旨、24日植田講演、25日都区部CPI"},
    {"name": "Notro — 【12月21日〜12月25日】日経平均相場展望", "url": "https://note.com/notro/n/n4dfd8860ba0e", "note": "TOPIX 週間+1.72%、ドル円東京161.63円、17日未明162.26円(7/30以来)、12月都区部コアCPI予想+3.2%、クリスマス薄商い"},
    {"name": "ぴょんきち — マイクロン6%安でもナスダック1.9%高、週明けの日経は？", "url": "https://note.com/pyon_pyonkichi/n/nd734b09d779a", "note": "12/18 SOX 10,194.41(+0.14%)、米10年債4.98%、ドル円161.81円、日経平均先物61,450円(+930円)、マイクロン-6.22% 806.37ドル、金3,677.90ドル"},
    {"name": "外為どっとコム — 来週の日経平均見通し（12/21〜12/25）", "url": "https://www.gaitame.com/media/entry/2026/12/18/170741", "note": "6万1,000円突破なら6万2,000円、12月短観 企業想定為替154円88銭、24日米短縮取引・25日休場"},
    {"name": "日本経済新聞 — 高市内閣支持率、2ポイント低下の58% 消費税減税「効果ない」64%", "url": "https://www.nikkei.com/article/DGXZQOUA181000Y6A211C2000000/", "note": "12/18〜20 日経・テレ東世論調査(946人)、支持率58%(-2)、不支持35%(+1)、食料品消費税減税「効果あるとは思わない」64%"},
    {"name": "テレ東BIZ — 12月世論調査", "url": "https://txbiz.tv-tokyo.co.jp/readings/3012", "note": "消費税減税2年終了「評価しない」56%・「評価する」36%、防衛費66兆円「評価」52%、法人増税賛成54%、物価対策47%"},
    {"name": "日本経済新聞 — 消費税減税2年で終了、評価せず56%・評価36%", "url": "https://www.nikkei.com/article/DGXZQOUA17B7X0X11C26A2000000/", "note": "2029年3月末終了方針、40〜50歳代60%が評価せず"},
    {"name": "日本経済新聞 — ［社説］与党税制改正大綱 高市財政の規律を保つ努力が足りない", "url": "https://www.nikkei.com/article/DGXZQODK1913A0Z11C26A2000000/", "note": "2027年度与党税制改正大綱、法人税租特減収3.2兆円に対し見直し増収3,000億円程度、防衛費5年66.3兆円、財源先送り"},
    {"name": "日本経済新聞 — 高市首相、防衛力強化の追加財源「段階的に確保」", "url": "https://www.nikkei.com/article/DGXZQOUA1867P0Y6A211C2000000/", "note": "31年度防衛費13.5兆円程度、27年度8.9兆円から4.6兆円増、0.9兆円は税制措置を27年末まで検討"},
    {"name": "日本経済新聞 — 速報（経済・企業・政治）12月21日", "url": "https://www.nikkei.com/news/category/", "note": "台湾IT19社11月売上55%増、豪州州首相レアアース長期契約提案、BYDピックアップ「サメ」、日本公庫中小融資枠上限20億円、洋上風力特区27年新設へ"},
    {"name": "日本経済新聞 — 速報（経済ニュース）", "url": "https://www.nikkei.com/news/category/economy/", "note": "12/20 日本公庫の中小向け融資枠上限1.4倍20億円、国の産業投資に収益基準、高市内閣支持率・世論調査"},
    {"name": "日本経済新聞 — 高市早苗政権 トピックス", "url": "https://www.nikkei.com/topics/25093001", "note": "利上げ静観の高市政権、ガソリン補助縮小凍結、洋上風力特区27年新設へ"},
    {"name": "日本経済新聞 — 速報（政治ニュース）", "url": "https://www.nikkei.com/news/category/politics/", "note": "防衛費66兆円「評価」52%、法人増税賛成54%、陸自3尉死亡 小泉防衛相対応"},
    {"name": "FXEmpire — Oil News: WTI and Brent Diverge as Tanker Attacks Meet Steady Exports", "url": "https://www.fxempire.com/forecasts/article/oil-news-wti-and-brent-diverge-as-tanker-attacks-meet-steady-exports-1653783", "note": "ブレント2月物90.02ドル(+0.36ドル)、WTI2月物80.69ドル、イランが17日にタンカー少なくとも8隻攻撃(原油6隻)、JPモルガン中東輸出110%"},
    {"name": "Qatar Tribune — Oil set for weekly gain on Middle East tanker attacks", "url": "https://www.qatar-tribune.com/article/270525/business/oil-set-for-weekly-gain-on-middle-east-tanker-attacks", "note": "ブレント90.02ドル、WTI 81.25ドル、週間ブレント+6.2%・WTI+5.2%"},
    {"name": "The Hormuz Strait — Live ship tracker, updated 20 Dec 2026", "url": "https://thehormuzstrait.com/", "note": "12/18通航25隻(戦前1日約88隻の28%)、IRGC 19日4隻爆発主張・ロイター未確認、戦争リスク保険料通常の約32倍"},
    {"name": "Straits.live — Strait of Hormuz Daily Brief, 20 December 2026", "url": "https://straits.live/briefs/2026-12-20", "note": "IRGC 19日タンカー4隻爆発主張、IMF PortWatch 12/13通航1隻(基準85隻)"},
    {"name": "Bastille Post — Oil prices surge over 5 pct weekly as Middle East tanker attacks escalate", "url": "https://www.bastillepost.com/global/article/6474422-oil-prices-surge-over-5-pct-weekly-as-middle-east-tanker-attacks-escalate", "note": "ブレント90.02(+0.4%)、WTI 81.25(-0.32%)、週間+6.19%/+5.25%、ゴールドマン傘下ヘッジ費用急騰"},
    {"name": "Goodman Macro — December 20: Iran conflict update", "url": "https://www.goodman-macro.com/en/articles/20261220-iran/", "note": "IRGC 19日4隻爆発主張(機雷2・STS2)、AFPが過去約200件の攻撃を検証し機雷の記録なし"},
    {"name": "CNBC — Dow gains 600 points, Nasdaq rises almost 2% to cap three-day rebound", "url": "https://www.cnbc.com/2026/12/17/stock-market-today-live-updates.html", "note": "12/18 S&P500 7,301.33(+1.46%)、ナスダック24,888.18(+1.92%)、ダウ49,574.63(+1.23%)、週間+3.3%/+5.5%/+1.2%"},
    {"name": "Reuters via StreetInsider — Stocks close higher for third day but Micron weighs on chip rally", "url": "https://www.streetinsider.com/Reuters/Stocks+close+higher+for+third+day+but+Micron+weighs+on+chip+rally/27495926.html", "note": "SOX +0.1% 10,194.41、前2日15.2%上昇、S&P3日+5.9%、ナスダック3日+7.7%、ナイキ-6.7%"},
    {"name": "Portfolio Terminal — Stock Market Close December 18, 2026", "url": "https://portfolio-terminal.com/markets/stock-market-close/december-18-2026", "note": "S&P500 7,301.33、ラッセル2000 2,687.17(+0.72%)、史上最高値比-6.62%、エヌビディア+2.50%、マイクロン-6.22%"},
    {"name": "Yahoo Finance — Anthropic, GM, and Hilton stocks set to join the Nasdaq-100", "url": "https://finance.yahoo.com/markets/article/anthropic-gm-and-hilton-stocks-set-to-join-the-nasdaq-100-next-week-while-coreweave-will-get-booted-170724636.html", "note": "採用 ANT・GM・HLT・MDLN・KMB、除外 ALNY・DXCM・ODFL・MCHP・CRWV、アンソロピック公開価格83ドル"},
    {"name": "Reuters (Investing.com) — Anthropic to join tech heavyweights in Nasdaq 100 on December 21", "url": "https://www.investing.com/news/stock-market-news/anthropic-to-join-tech-heavyweights-in-nasdaq-100-on-december-21-5083213", "note": "12/11 ナスダック発表、12/21寄り前発効"},
    {"name": "Chip Dispatch — Anthropic Joins Nasdaq-100 as Index Buying May Exceed $12 Billion", "url": "https://chipdispatch.com/articles/anthropic-joins-nasdaq-100-as-buying-may-exceed-12-billion", "note": "JPモルガン推計120億ドル超、クアッド・ウィッチング12/18、ロックアップ1/5・1/19"},
    {"name": "Stockcircle — What to watch in Christmas week: Anthropic joins the Nasdaq-100 Monday", "url": "https://stockcircle.com/feed/what-to-watch-in-christmas-week-anthropic-joins-the-nasdaq-100-monday-and-8bc8e683", "note": "アンソロピック155.07ドル(+12.78%)、コアウィーブ55.51ドル(+7.56%)、24日13時早期終了・25日休場、23日PCE・GDP・耐久財"},
    {"name": "Topstep — Weekly Market Kickoff: December 20, 2026", "url": "https://www.topstep.com/blog/weekly-market-kickoff", "note": "アンソロピックがエヌビディアHW約170億ドル購入協議との報道、ロックアップ1/5 3億300万株・1/19 3億5,300万株"},
    {"name": "Reuters (Investing.com) — Factbox: Wall St brokerages expect Fed to raise rates in 2027", "url": "https://www.investing.com/news/economy-news/factboxwall-st-brokerages-expect-fed-to-raise-rates-in-2027-as-inflation-persists-5089590", "note": "12/16 1月利上げ確率80%(CME FedWatch)、ゴールドマンは1月が最後の利上げと予想"},
    {"name": "Ken Macro — Will the Fed Raise Rates in January 2027?", "url": "https://kenmacro.com/will-the-fed-raise-rates-in-january-2027/", "note": "12/18 NY17時 1月27日25bp利上げ確率84%、2年債4.81%、政策金利4.00〜4.25%、10月コアPCE3.3%・ヘッドライン3.8%"},
    {"name": "Market Moves — Friday, December 18, 2026", "url": "https://marketmoves.rockypanda.com/archive/2026-12-18/", "note": "米10年債4.98%(-1bp)、VIX 17.39(-14.67%)、ドル(UUP)+0.49%、金-1.53%、ビットコイン+2.07%"},
    {"name": "Corgano — Why did gold go down on Friday? 18 Dec 2026", "url": "https://goldprice.corgano.com/why-is-gold-up-or-down-today", "note": "金3,657.85ドル(-1.00%)、ドル指数106.44、VIX 17.39、WTI 80.69"},
    {"name": "crypto.news — Bitcoin price rebounds after 12.7% selloff", "url": "https://crypto.news/bitcoin-price-weekly-analysis-50000-recovery/", "note": "BTC 12/18約45,677ドル、週間安値42,478ドル、2025年10月高値約126,000ドル比約64%安、米現物ETF4日で9.15億ドル流出"},
    {"name": "同花順 — 12月18日收盘快讯", "url": "https://yuanchuang.10jqka.com.cn/20261218/c683034328.shtml", "note": "上海総合3,619.74(+0.10%)、深セン成分10,722.55(-0.84%)、創業板2,338.39(-1.19%)、成約1.36兆元"},
    {"name": "The Paper — 【下周看点】12月LPR报价即将公布", "url": "https://www.thepaper.cn/newsDetail_forward_34734197", "note": "中国12月LPR 21日発表、1年3.0%・5年3.5%が18カ月連続不変、商業銀行純利ざや1.41%、12/24成品油値下げ約330元/トン予想"},
    {"name": "Yicai — 下周关注丨12月LPR报价将出炉", "url": "https://www.yicai.com/news/103498173.html", "note": "12/21 LPR、上海REITs指数発表、37銘柄解禁392億元、新規上場2社"},
    {"name": "Xinhua — 韩文秀：打通住房卖旧买新通道", "url": "https://www.news.cn/20261220/ee9c5e014f2647fbbcadd4649f1775b4/c.html", "note": "12/20 中国経済年会、プロジェクト会社制・主取引銀行制・現物販売制、増量抑制・在庫除去・需要拡大"},
    {"name": "Xinhua Finance — 新华财经周报：12月14日至12月20日", "url": "https://m.cnfin.com/hb-lb/zixun/20261220/4511531_1.html", "note": "11月小売売上+0.5%、1—11月不動産開発投資-22.1%、11月全社会電力使用量+4.3%、一線都市新築住宅価格+0.4%"},
    {"name": "Yicai — 事关地方债、房地产、就业增收，韩文秀最新发声", "url": "https://www.yicai.com/news/103498300.html", "note": "地方隠れ債務2028年末までにゼロ、融資平台2027年6月末までに退出、AI雇用影響の監測評価"},
    {"name": "MOFCOM — 公告2026年第69号（EPDM反ダンピング期末再審裁定）", "url": "https://www.mofcom.gov.cn/zcfb/blgg/art/2026/art_1a834049fb204fc385d4cf7ba855adc5.html", "note": "12/20から5年間継続、米214.9〜222.0%、韓12.5〜24.5%、EU 14.7〜31.7%"},
    {"name": "21jingji — 周末要闻速递（12月20日）", "url": "http://www.21jingji.com/article/20261220/herald/8ffff662d09bf2ba61d62cfffd8722bd.html", "note": "国務院常務会議、韓文秀講話、尊界V800調査結果、江淮25,321台リコール"},
    {"name": "News.cn — 前11个月我国汽车累计出口量突破1000万辆", "url": "https://www.news.cn/tech/20261211/d1b31245bde64af89d44632a4dff5ac8/c.html", "note": "1—11月自動車輸出1,030.3万台(+62.4%)、新エネルギー車輸出517.4万台(+1.2倍)、11月NEV輸出56.2万台(+86.9%)"},
    {"name": "Nikkei Asia — Takaichi cabinet approval rating falls 2 points to 58%", "url": "https://asia.nikkei.com/politics/takaichi-cabinet-approval-rating-falls-2-points-to-58-nikkei-poll", "note": "12/20 日経世論調査、食料品消費税減税に効果なし64%"},
    {"name": "Korea Policy Briefing — 韓米首脳会談の結果ブリーフィング", "url": "https://www.korea.kr/briefing/presidentView.do?newsId=148978358", "note": "12/18 マー・ア・ラゴ会談 約2時間、共同声明なし、核潜水艦・原子力協議加速、造船協力"},
    {"name": "Money Today — 韓米「核潜水艦・MASGA」速度を上げるか", "url": "https://www.mt.co.kr/industry/2026/12/20/2026122011155721550", "note": "核潜水艦総事業費28.9兆ウォン推計、HD現代重工業+6.18%、ハンファオーシャン+2.71%"},
]

ja_fact = {
    "title": "確認したことと確認できなかったこと",
    "note": ("水準はすべて2026年12月18日（金）の終値・清算値で、12月21日07:15（韓国時間）時点の確認値です。12月21日は月曜日で韓国・中国・日本は寄り付き前、米国は週末休場、ニューヨークは韓国時間12月19日06:00に12月18日取引を終了しました。騰落率は12月18日単日、週間騰落は12月11日終値比です。\n\n"
            "確認したこと：日経平均60,482.35円（+716.39円、+1.20%、週間+2,917.74円・+5.07%）、TOPIX 3,844.38（+0.74%、週間+1.72%）、グロース250 688.06（-0.09%）、大阪夜間先物61,450円（+930円）・CME 61,465円、ドル円161円75〜85銭（NY）、東京161.63円前後、17日未明162.26円、日本10年債2.690%（一時2.720%）、日銀1.50%（賛成7・反対2、12/21適用、基準貸付利率1.75%）、三菱UFJ普通預金0.5→0.6%（2027/2/1）、キオクシア自社株買い上限4億株・2.2兆円（12/21開始、3/31まで）、アンソロピック155.07ドル（+12.78%）、ナスダック100構成比約2.4%・指数買い120億ドル超（JPモルガン推計）、S&P500 7,301.33（+1.46%、週間+3.33%）、ナスダック総合24,888.18（+1.92%、週間+5.51%）、SOX 10,194.41（+0.14%）、マイクロン-6.22%、VIX 17.39（-14.67%）、米10年債4.98%、2年債4.81%、ドル指数106.44、WTI 1月物81.25ドル（-0.32%、週間+5.25%）、ブレント2月物90.02ドル（+0.40%、週間+6.19%）、ホルムズ通航25隻（12/18、戦前約88隻の28%）、IRGC 19日タンカー4隻爆発主張（ロイター未確認）、JPモルガン中東輸出110%、高市内閣支持率58%（-2）・消費税減税「効果なし」64%・2年終了「評価せず」56%・防衛費66兆円「評価」52%・法人増税賛成54%（12/18〜20日経・テレ東調査946人）、台湾IT19社11月売上55%増、日本公庫融資枠上限20億円、JTB年末年始海外旅行81万人・平均35万5,000円、中国LPR 1年3.00%・5年3.50%、上海総合3,619.74（+0.10%）。\n\n"
            "集計が分かれたもの：金は3,657.89ドル（-0.99%）と3,677.90ドル（-1.52%）が併存し「約3,658ドル」と表記。ブレントは90.02ドルと90.01ドルが併存し90.02ドルを採用。ドル指数は106.44と106.29・106.33が併存し106.44を使用。WTIは1月物81.25ドルと2月物80.69ドル（限月交代）が併存し1月物を採用。アンソロピックのエヌビディア約170億ドル購入協議は週間リポート（Topstep）の単一出所であり、両社は確認していません。\n\n"
            "確認できなかったこと：韓国12月1〜20日輸出（21日09時）、中国12月LPR（21日10時）、米11月PCE・7〜9月期GDP確定値（23日）、12月24日中国のガソリン・軽油価格調整、12月25日の東京都区部CPI（予想のみ）、EU・英国のEV原産地規則猶予の最終合意（現地21日）、12月18日のドバイ原油公示価格。これらは予想または予定として表記しています。"),
}

i18n = {
    "note": "en·zh·ja 직접 원고. 카드뉴스 마커(:::cardnews 2026-12-21) 포함, 태그·필명 현지화.",
    "en": {
        "title": en_title, "deck": en_deck, "summary": en_summary, "tags": en_tags,
        "author": "Insight Brief Editorial", "authorRole": "Markets & Industry",
        "body": en_body, "sources": en_sources, "factCheck": en_fact,
        "disclaimer": "This article is for information only and is not investment advice. Figures may be revised by later official releases.",
        "cover": cover, "readMinutes": 12, "coverImage": "assets/img/articles/industry-daily-12-20261221.en.jpg",
    },
    "zh": {
        "title": zh_title, "deck": zh_deck, "summary": zh_summary, "tags": zh_tags,
        "author": "Insight Brief 编辑部", "authorRole": "产业与政策组",
        "body": zh_body, "sources": zh_sources, "factCheck": zh_fact,
        "disclaimer": "本文仅供信息参考，不构成投资建议。数据可能因官方后续发布而修正。",
        "cover": cover, "readMinutes": 11, "coverImage": "assets/img/articles/industry-daily-12-20261221.zh.jpg",
    },
    "ja": {
        "title": ja_title, "deck": ja_deck, "summary": ja_summary, "tags": ja_tags,
        "author": "インサイト・ブリーフ編集部", "authorRole": "産業・政策チーム",
        "body": ja_body, "sources": ja_sources, "factCheck": ja_fact,
        "disclaimer": "本記事は情報提供を目的としており、投資勧誘ではありません。数値は後の公式発表で修正されることがあります。",
        "cover": cover, "readMinutes": 11, "coverImage": "assets/img/articles/industry-daily-12-20261221.ja.jpg",
    },
}

if __name__ == "__main__":
    hangul = re.compile(r"[가-힣]")
    for L in ("en", "zh", "ja"):
        b = i18n[L]
        body_no_marker = b["body"].replace("2026-12-21", "")
        n = len(hangul.findall(body_no_marker))
        print(L, "body chars", len(b["body"]), "| hangul in body", n,
              "| has marker", ":::cardnews 2026-12-21" in b["body"],
              "| headings", sum(1 for l in b["body"].split("\n") if l.startswith("## ")),
              "| tables", sum(1 for l in b["body"].split("\n") if l.startswith("|")),
              "| quotes", sum(1 for l in b["body"].split("\n") if l.startswith(">")))
    out = os.path.join(ROOT, "_i18n_1221.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(i18n, f, ensure_ascii=False, indent=1)
    print("wrote", out)
