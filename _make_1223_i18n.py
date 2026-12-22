#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-23 산업 데일리 12선 — 외국어 원고(en·zh·ja) 생성."""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))

# ───────────────────────────── English ─────────────────────────────
en_title = "Chip export controls built a 2.21% drop, and 50 trillion won for households — Industry Daily 12 for Dec 23"
en_deck = ("The House's China chip-export package knocked the Kospi down 2.21% to 5,173.41 and the Kosdaq 1.97% to 744.27, "
           "while Seoul announced a 3.9% growth forecast and a 50 trillion-won household program. Overnight the S&P 500 fell "
           "0.42% to 7,318.07, the 10-year held 5.011% and WTI jumped 3.27% to $84.34. November PCE lands tonight.")
en_summary = [
    "Chip stocks led an Asia selloff on Dec 22: the Kospi fell 2.21% to 5,173.41 and the Kosdaq 1.97% to 744.27, with Samsung Electronics down 3.61% to 178,900 won and SK Hynix down 5.21% to 1,182,000 won. Foreign investors sold a 13th straight session, 1.14 trillion won.",
    "Seoul's 2027 policy direction sets 3.9% growth and a 50 trillion-won 'three livelihood projects' package (jobs, household finance, housing) for about 7 million people, plus a regional industrial power tariff cut of up to 16.4 won/kWh from April 2027.",
    "In New York the S&P 500 fell 0.42% to 7,318.07, ending a four-day streak, the Nasdaq lost 1.08% and the SOX 4.57%. The 10-year held 5.011%, WTI jumped 3.27% to $84.34 and consumer confidence fell to 92.2. November PCE is due at 8:30 a.m. ET tonight.",
]
en_body = r"""Wednesday morning in Asia opens with New York's Tuesday close still in the tape. The S&P 500 finished Dec 22 at **7,318.07, down 31.09 points or 0.42%**, its first loss in five sessions; the Nasdaq Composite fell **1.08% to 24,745.98**, the Dow slipped 18.60 points to **49,781.23**, and the Russell 2000 lost 0.70% to 2,676.87. The 10-year Treasury yield ended at **5.011%**, barely changed, while February WTI settled **$2.67, or 3.27%, higher at $84.34** and February Brent rose **3.63% to $93.90**. The House's 331-0 vote on a China chip-export package was the day's main event: it cost the Philadelphia Semiconductor Index 4.57% and left the S&P 500 6.41% below its October 6 record of 7,818.93.

:::cardnews 2026-12-23

## A 2.21% drop made in semiconductors — SOX -4.57%, Nvidia -4.6%, Anthropic -7.2%

The House of Representatives passed the Export Controls Modernization Act 331-0 late Monday, a day after the Senate cleared it without objection, sending the package to President Trump. It folds together the AI Overwatch Act, the MATCH Act, the Chip Security Act and a provision aimed at distillation of leading AI models. The MATCH Act gives allied governments **150 days** to match U.S. restrictions on chipmaking equipment, including DUV immersion machines and their servicing; if they do not, U.S. rules would reach equipment made in those countries. The Netherlands' trade minister said the country "cannot accept this law coming into effect," and ASML, which expects China to supply roughly a fifth of its 2026 sales, said the vote brings no immediate change to its business.

Chip stocks sold off before any signature. The Philadelphia Semiconductor Index dropped **4.57% to 9,662.63**. Nvidia fell **4.6% to $134.93**, hit by both the bill and S&P Global Ratings' cut of its credit rating to "AA-" from "AA," which cited "potential export-control violations and ongoing investigations." AMD lost 5.8%, Intel 3.9%, Micron 3.3% and Broadcom 2.7%. The design and optical names fell further: Cadence Design Systems plunged 13.9% to $277.71, Synopsys 10.7%, Coherent 12.6% and Marvell 7.6%. Reuters reported that Intel had won major purchase commitments for new AI chips in China a day before the vote, a deal the legislation could now complicate.

The AI trade's newest member took the hardest hit. Anthropic closed **7.17% lower at $137.85**, extending Monday's 4.2% drop in its first session as a Nasdaq-100 constituent. JPMorgan estimated passive buying tied to the index inclusion at **$12.8 billion**, much of which now looks priced in; the stock had rallied about 32% in six sessions before Monday. Two lock-up expiry dates in January — the first on Jan. 5 — and criticism of Anthropic's decision to limit how Claude helps train competing models added pressure. Nvidia's own overhang is now about governance as much as exports: Reuters reported that CEO Jensen Huang's affair with a former Megaspeed executive suspected of Chinese intelligence ties prompted lawmakers to question Huang and Commerce Secretary Howard Lutnick, and that they now plan to question more Nvidia executives and Treasury Secretary Scott Bessent.

## The 331-0 vote reaches Asia: Kospi -2.21%, Nikkei -0.69%, Shanghai -0.59%

In Asia the same trade played out with local weights. Korea's Kospi fell **2.21% to 5,173.41** and the Kosdaq 1.97% to 744.27; Samsung Electronics dropped 3.61% to 178,900 won and SK Hynix 5.21% to 1,182,000 won. Japan's Nikkei 225 fell 0.69% to 61,013.60, though the TOPIX rose 0.30% as Toyota (+3.87%) and Honda (+4.63%) drew buyers. In China the Shanghai Composite lost 0.59% to 3,603.06, the Shenzhen Component 1.95% and the ChiNext 3.40%, with 4,404 stocks falling. Beijing's commerce ministry warned that if Washington "persists in its wrong approach," China "will resolutely take measures to counter," while the Foreign Ministry repeated its position on the U.S.-China trade truce that expires **Jan. 10**. China shipped 678 tons of rare-earth magnets to the U.S. in November, up 20% from October and the most since January 2025 — leverage it holds over any renewal.

## Seoul answers with 3.9% growth and 50 trillion won

The day's second theme came from Seoul rather than New York. Korea's Finance Ministry laid out its 2027 economic policy direction at a cabinet meeting chaired by President Lee Jae-myung: real GDP growth of **3.9%** next year after an estimated 3.8% in 2026, inflation of 2.4%, and a **50 trillion-won** "three livelihood projects" package — 11.5 trillion won for jobs, 3.7 trillion for household finance and 35 trillion for housing — aimed at about 7 million people. The government expects exports to rise 16.9% and the current-account surplus to reach around $560 billion next year; Korean exports passed $1 trillion for the first time in the January-November period of 2026, with semiconductors at $461.6 billion, or about 44%. It also approved a regional industrial electricity tariff effective April 1, 2027 that cuts rates in the south by up to 16.4 won/kWh (9.0%) while leaving Seoul and southern Gyeonggi unchanged; the average industrial rate falls from 181.9 to 172.9 won/kWh, saving industry about 2.5 trillion won a year at the cost of KEPCO's already strained balance sheet. Korean shipbuilders reached cumulative ship exports of $30.74 billion through Dec 20 against $31.8 billion for all of 2025, Hyundai Motor rose 0.64% and Kia 3.68% ahead of CES 2027, and Hyundai Glovis and SK On signed a North American EV-and-ESS battery supply-chain agreement.

## Then the tape turned to oil: WTI +3.27%, Brent +3.63%, VIX 17.35

Oil was the day's cleanest trend. A projectile strike on a tanker at Iraq's Basra port and claimed Houthi attacks on Saudi energy sites lifted front-month crude for a second day, and February Brent's settlement at **$93.90** was its fifth consecutive gain. Higher Saudi crude exports and weaker U.S. consumer confidence capped the advance, but the two benchmarks have each risen more than 4% in two sessions. With Brent near $94, every dollar feeds directly into the inflation prints the Federal Reserve is watching.

Rates and the dollar barely moved by comparison. The 2-year Treasury yield slipped 1 basis point to **4.841%**, the 10-year held **5.011%** and the 30-year rose 1bp to **5.409%**, its fifth straight gain. The Treasury sold **$13 billion** of reopened 20-year bonds at a high yield of **5.440%** with a bid-to-cover of **2.80**, the strongest since January, and direct bidders took a record **32.2%**; primary dealers were left just 6.3%. A year ago the same 20-year auction cleared at 4.798%. The ICE dollar index finished near **106.12**, down 0.03%, with the yen around 161.66 per dollar, the VIX up 0.35 at **17.35**, February gold down 0.56% at **$3,615.70** and spot gold near $3,614. Bitcoin jumped about 6% to **$47,716** (Yahoo Finance), liquidating **$258 million** of short positions and lifting total crypto market value 3.31% to $1.72 trillion, even as the Crypto Fear & Greed Index sat at 8 — "extreme fear."

## 92.2 and a 2.80 bid: the last data before the holiday

The Conference Board's December consumer confidence index dropped **10.2 points to 92.2**, far below the 101.5 consensus and nearly erasing November's post-election surge. November was revised down to 102.4 from 103.3. The Present Situation Index fell 11.4 points to **119.9**, the Expectations Index fell 9.2 points to **73.8**, and the labor-market differential — the share saying jobs are plentiful minus those saying they are hard to get — slid 6.3 points to +5.9%. The survey was taken Dec. 1-16; respondents cited equity losses, higher rates, persistent inflation and weaker hiring perceptions, partly offset by cheaper gasoline.

That leaves Wednesday's 8:30 a.m. ET data cluster as the last word of 2026. The BEA releases November personal income and outlays — including the PCE price index — together with the third estimate of third-quarter GDP, expected unchanged at **4.3%**. October PCE rose 0.3% on the month and **3.8%** on the year, with core at 0.3% and **3.3%**. Forecasters expect headline PCE near 3.7% year over year on cheaper gasoline and 0.1% on the month, while core is seen at 0.2% on the month and either 3.3% (Reuters and Bloomberg surveys) or 3.4% (U.S. Bank, Fed Vice Chair for Supervision Michelle Bowman, Cleveland Fed nowcast at 3.36%). Durable goods orders (forecast -0.6%) and weekly jobless claims (about 190,000) land at the same moment. The Fed raised its target range to **4.00-4.25%** on Dec. 9 and signaled two more hikes in 2027; CME FedWatch showed a **71.2%** chance of a January move on Wednesday, down from roughly 83% late Monday.

## What Wednesday decides: PCE at 8:30, then an early close

| Indicator | Dec 21 | Dec 22 | Change |
| --- | --- | --- | --- |
| S&P 500 | 7,349.16 | 7,318.07 | -31.09 (-0.42%) |
| Nasdaq Composite | 25,017.28 | 24,745.98 | -271.30 (-1.08%) |
| Dow Jones | 49,799.83 | 49,781.23 | -18.60 (-0.04%) |
| Russell 2000 | 2,696.08 | 2,676.87 | -0.70% |
| PHLX Semiconductor | 10,125.26 | 9,662.63 | -4.57% |
| 10-year Treasury | 5.010% | 5.011% | +0.1bp |
| Dollar index | 106.15 | 106.12 | -0.03% |
| WTI (Feb) | $81.67 | $84.34 | +$2.67 (+3.27%) |
| Brent (Feb) | $90.61 | $93.90 | +$3.29 (+3.63%) |
| Gold (Feb) | $3,636.20 | $3,615.70 | -0.56% |

> The S&P 500 lost 0.42% while the Dow was flat: this was a semiconductor tax, not a market verdict. But with the 10-year at 5.011%, Brent at $93.90 and consumer confidence at 92.2, the December 23 PCE print decides whether the chip selloff stays a rotation or becomes something broader.

Three things to watch from here. First, whether the chip complex can steady before Trump signs the bill, because the 150-day allied-equipment clock and its servicing rules will be written in implementing guidance, not the statute. Second, the 20-year auction's strong direct demand — a record 32.2% — suggests long-end buyers still show up above 5.4%, which limits how far the bond market can hurt equities on a hot PCE print. Third, the holiday calendar: Wall Street closes at 1 p.m. ET Thursday and is shut Friday, so a surprise 3.4% core print would land in the thinnest liquidity of the year. For 2027, the market is already pricing a January hike near 71% and two hikes for the year; one tenth of a point on Thursday's PCE, not the chip vote, will decide whether that path survives the new year."""

en_sources = [
    {"name": "MarketWatch — U.S. Stocks Fall as AI, War Worries Return", "url": "https://www.marketwatch.com/story/u-s-stocks-fall-as-ai-war-worries-return-34cc8b86", "note": "Dow 49,781.23 (-18.60, -0.04%), S&P 500 7,318.07 (-31.09, -0.42%), Nasdaq 24,745.98 (-271.30, -1.08%), 2-year 4.841%, 10-year 5.010%, 30-year 5.409%"},
    {"name": "Portfolio Terminal — Stock Market Close December 22, 2026", "url": "https://portfolio-terminal.com/markets/stock-market-close/december-22-2026", "note": "S&P 500 7,318.07 (-0.42%), Russell 2000 2,676.87 (-0.70%), VIX 17.35 (+0.35), 10-year 5.011%, 6.41% below the Oct 6 record 7,818.93, fourth straight monthly decline would be first since 1941"},
    {"name": "AP — Tech stocks fall and help break Wall Street's 4-day winning streak", "url": "https://apnews.com/article/stock-markets-ai-earnings-oil-chips-c6868dc9f41bfd4c81ebe09fdf5faa8b", "note": "S&P 500 -0.4% for first loss in five days, Dow -18 points, Nasdaq -1.1%"},
    {"name": "MLQ.ai — S&P 500 falls 0.4% as chip stocks slide and Anthropic drops 7%", "url": "https://mlq.ai/news/sp-500-falls-04-as-chip-stocks-slide-and-anthropic-drops-7/", "note": "SOX 9,662.63 (-4.57%), Nasdaq-100 27,528.26 (-1.32%), Nvidia -4.6% $134.93, AMD -5.8%, Intel -3.9%, Micron -3.3%, Broadcom -2.7%, Cadence -13.9% $277.71, Synopsys -10.7%, Coherent -12.6%, Marvell -7.6%, Anthropic -7.2% $137.85"},
    {"name": "Reuters (StreetInsider) — S&P 500, Nasdaq end lower on chip-export curbs, Nvidia downgrade", "url": "https://www.streetinsider.com/Reuters/Wall+St+falls+as+chip+export+curbs+jolt+AI+trade/27503844.html", "note": "S&P Global cut Nvidia to AA- from AA, Huang scandal, lawmaker plans to question more Nvidia executives and Treasury Secretary Bessent, Intel China AI chip commitments"},
    {"name": "Motley Fool — Stock Market Today, Dec. 22: Anthropic Falls Amid Tighter AI Chip Export Limits", "url": "https://www.fool.com/coverage/stock-market-today/2026/12/22/stock-market-today-dec-22-anthropic-falls-amid-tighter-ai-chip-export-limits/", "note": "Anthropic $137.85 (-7.17%), volume 148.2 million shares, first lock-up Jan. 5"},
    {"name": "Fortell Markets — House Clears Chip Curbs 331-0", "url": "https://foretellmarkets.com/p/house-clears-chip-curbs-331-0-the-white-house-hasn-t-said-if-trump-will-sign-chipmakers-slide-before", "note": "Allies get 150 days to match U.S. tool controls including DUV and servicing, Dutch trade minister opposition, ASML China ~20% of 2026 sales, November U.S. rare-earth magnet imports 678 tons (+20%)"},
    {"name": "Reuters (Investing.com) — Morning Bid: Congress turns up the heat on the AI trade", "url": "https://www.investing.com/news/economy-news/morning-bid-congress-turns-up-the-heat-on-the-ai-trade-5099519", "note": "House vote 331-0 after Senate passage Sunday, Jan hike odds ~83%, core PCE seen at 3.4%"},
    {"name": "Charles Schwab — Chips Dive Early After House Votes to Curb Exports", "url": "https://www.schwab.com/learn/story/stock-market-update-open", "note": "CME FedWatch January hike odds 83% late Monday, March 60%"},
    {"name": "investingLive — US Treasury auctions $13B of 20-year bonds at 5.440%", "url": "https://investinglive.com/news/the-us-treasury-auctions-of-13b-of-20-year-bonds-at-a-high-yield-of-5-440/", "note": "High yield 5.440%, bid-to-cover 2.80, directs 32.2%, dealers 6.3%"},
    {"name": "RatesQuant — 20-year bond sale draws strong demand at 5.44%", "url": "https://ratesquant.com/news/20-year-treasury-auction-results-dec-22-2026-5-44-percent-2-80-bid-to-cover-dealers-6-3/", "note": "Bid-to-cover 2.80 highest since January, direct share record 32.2% since the bond returned in May 2020, a year ago 4.798%"},
    {"name": "The Conference Board — US Consumer Confidence Retreated in December", "url": "https://www.conference-board.org/topics/consumer-confidence/", "note": "December 92.2 (-10.2 pts), November revised to 102.4, Present Situation 119.9 (-11.4), Expectations 73.8 (-9.2), labor differential +5.9% (-6.3 pts), survey Dec. 1-16"},
    {"name": "AP — US consumer confidence slumps after post-election bump", "url": "https://apnews.com/article/consumer-confidence-inflation-jobs-layoffs-e581fc0c4543d232c2475d5ab2a6a493", "note": "Consensus 101.5 missed, November gain nearly wiped out"},
    {"name": "investingLive — US PCE preview: core inflation near a peak or still climbing", "url": "https://investinglive.com/news/us-pce-preview-core-inflation-near-a-peak-or-still-climbing-as-fed-hike-path-is-tested/", "note": "Nov PCE Dec 23 13:30 GMT, core +0.2% m/m, 3.2-3.3% y/y, headline 3.7%, GDP final 4.3%, Fed at 4.00-4.25% since Dec 9 with two 2027 hikes signaled"},
    {"name": "Newsquawk — PRIMER: US PCE due Wednesday Dec 23 at 13:30 GMT", "url": "https://www.newsquawk.com/headlines/primer-us-pce-due-wednesday-december-23rd-at-1330gmt0830est", "note": "Core seen at 3.4% y/y and 0.2% m/m, headline 3.7% and 0.1% m/m"},
    {"name": "Stock Titan — Why Core PCE Inflation Could Hit a Three-Year High", "url": "https://www.stocktitan.net/articles/november-2026-pce-inflation-preview", "note": "Bloomberg survey 3.3%, U.S. Bank and Bowman 3.4%, Cleveland Fed nowcast 3.36%"},
    {"name": "GMT Eight — CME FedWatch: January hike probability 71.2%", "url": "https://gmteight.com/flash/detail/1654543", "note": "Dec 23 CME FedWatch: January hold 28.8%, 25bp hike 71.2%; cumulative 50bp by March 45.3%"},
    {"name": "Xinhua (The Star) — Crude futures settle higher", "url": "https://www.thestar.com.my/news/world/2026/12/23/crude-futures-settle-higher", "note": "WTI Feb +$2.67 (+3.27%) to $84.34, Brent Feb +$3.29 (+3.63%) to $93.90"},
    {"name": "DTN — WTI, Brent Rally Over 3% on Basra Tanker Strike", "url": "https://www.dtnpf.com/agriculture/web/ag/news/world-policy/article/2026/12/22/wti-brent-rally-3-basra-tanker", "note": "Basra tanker strike, Houthi attacks on Saudi energy sites, two-day gains above 4%, WTI prior Feb settlement $81.67"},
    {"name": "Corgano — Markets Technical Board (22 Dec)", "url": "https://goldprice.corgano.com/markets-technical-board", "note": "Gold $3,614 (-0.61%), dollar index 106.09, bitcoin 30% below its 50-day average"},
    {"name": "StockPlus — New York crypto close: bitcoin +5.2%, $258M shorts liquidated", "url": "https://newsroom.stockplus.com/news/16701084", "note": "BTC $47,412.99 (+5.23%), intraday low $44,949.36, crypto market cap $1.72T (+3.31%), Fear & Greed 8"},
    {"name": "K Stock Hub — Bitcoin daily prices", "url": "https://kospimap.com/prices/bitcoin", "note": "Dec 22 BTC-USD 47,715.83 (+6.07%)"},
    {"name": "Nikkei — Tokyo stocks close: Nikkei falls 425 yen, semis sold, autos bought", "url": "https://www.nikkei.com/article/DGXZQOFL225DC0S6A221C2000000/", "note": "Nikkei 61,013.60 (-425.16, -0.69%), TOPIX 3,921.51 (+11.82, +0.30%), Toyota +3.87%, Honda +4.63%"},
    {"name": "Yonhap — Kospi ends 2.21% lower on US chip export control bill", "url": "https://www.yna.co.kr/view/AKR20261222137751008", "note": "Kospi 5,173.41 (-2.21%), Kosdaq 744.27 (-1.97%), Samsung Electronics 178,900 (-3.61%), SK Hynix 1,182,000 (-5.21%)"},
    {"name": "The Paper — MOFCOM response to the US 2026 Export Controls Modernization Act", "url": "https://www.thepaper.cn/newsDetail_forward_34760327", "note": "Commerce Ministry statement Dec 22 vowing countermeasures"},
]

en_fact = {
    "title": "What we verified and what we could not",
    "note": """All levels are Dec 22, 2026 closes and settlements, compiled at 07:15 KST on Dec 23. Korean and Chinese markets were pre-open, Tokyo was closed for the Emperor's Birthday, and New York closed its Dec 22 session at 06:00 KST on Dec 23. Changes are for Dec 22.

Verified: ① S&P 500 7,318.07 (-31.09, -0.42%, first loss in five sessions), Nasdaq Composite 24,745.98 (-271.30, -1.08%), Dow 49,781.23 (-18.60, -0.04%), Russell 2000 2,676.87 (-0.70%), Nasdaq-100 27,528.26 (-1.32%), PHLX Semiconductor 9,662.63 (-4.57%), VIX 17.35 (+0.35) ② House passed the Export Controls Modernization Act 331-0 on Dec 21 (Senate cleared it Dec 20), including AI Overwatch, MATCH and Chip Security acts; allies get 150 days to match tool controls including DUV and servicing; White House has not said whether Trump will sign ③ Nvidia $134.93 (-4.6%), S&P Global cut to AA- from AA; AMD -5.8%, Intel -3.9%, Micron -3.3%, Broadcom -2.7%; Cadence $277.71 (-13.9%), Synopsys -10.7%, Coherent -12.6%, Marvell -7.6%; Anthropic $137.85 (-7.17%), Monday -4.2%, JPMorgan passive estimate $12.8B, first lock-up Jan 5 ④ 10-year 5.011%, 2-year 4.841% (-1bp), 30-year 5.409% (+1bp); 20-year auction $13B at 5.440%, bid-to-cover 2.80, direct 32.2%, dealers 6.3%, a year ago 4.798% ⑤ Conference Board December confidence 92.2 (-10.2 pts), November revised 102.4, expectations 73.8, present 119.9, labor differential +5.9%, survey Dec 1-16 ⑥ October PCE +0.3% m/m, +3.8% y/y, core +0.3%, +3.3%; Nov PCE due Dec 23 8:30 ET, core forecast 0.2% m/m and 3.3% (Reuters/Bloomberg) or 3.4% (U.S. Bank/Bowman/Cleveland Fed 3.36%), headline ~3.7%; Q3 GDP final forecast 4.3% ⑦ Fed target 4.00-4.25% since Dec 9, two 2027 hikes signaled; CME FedWatch Jan 27 hike 71.2% as of Dec 23, ~83% late Monday (Schwab, Reuters); Polymarket ~85% ⑧ WTI Feb $84.34 (+$2.67, +3.27%), Brent Feb $93.90 (+$3.29, +3.63%, fifth straight gain), prior WTI Feb $81.67 (DTN); Basra tanker strike, Houthi claims on Saudi sites ⑨ Dollar index 106.12 (-0.03%), USD/JPY ~161.66, gold Feb $3,615.70 (-0.56%), spot ~$3,614, bitcoin $47,715.83 (+6.07%, Yahoo) / $47,412.99 (+5.23%, StockPlus), $258M shorts liquidated, market cap $1.72T, Fear & Greed 8 ⑩ Korea: Kospi 5,173.41 (-2.21%), Kosdaq 744.27 (-1.97%), Samsung Electronics 178,900 won (-3.61%), SK Hynix 1,182,000 won (-5.21%), foreign net selling 1.1357 trillion won for a 13th session; 2027 growth forecast 3.9%, 50 trillion-won livelihood package, regional industrial power tariff cut effective April 1, 2027 ⑪ Japan: Nikkei 61,013.60 (-0.69%), TOPIX 3,921.51 (+0.30%), BOJ policy rate 1.5% (Dec 18, 7-2), 10-year JGB 2.710%, core CPI 2.6% in November, November exports +11.5% ⑫ China: Shanghai 3,603.06 (-0.59%), Shenzhen Component 10,621.37 (-1.95%), ChiNext 2,284.84 (-3.40%), 4,404 decliners, MOFCOM statement Dec 22, yuan fix 6.7060 (+23 pips), PBOC net drain 149 billion yuan, November rare-earth magnet shipments to U.S. 678 tons (+20%) ⑬ March 2027 cumulative odds and holiday calendar (early close Dec 24, closed Dec 25).

Where sources differ, we took the conservative figure: January hike odds were 83% late Monday (Schwab, Reuters) and 71.2% on Dec 23 per CME FedWatch (GMT Eight); core PCE year-over-year is 3.3% (Reuters, Bloomberg) vs 3.4% (Newsquawk, U.S. Bank, Bowman), and we show both. The 10-year is 5.011% (Yahoo ^TNX) vs 5.010% (MarketWatch) and 5.02% on the Treasury par curve. Bitcoin is quoted at both $47,715.83 (+6.07%, Yahoo) and $47,412.99 (+5.23%, StockPlus). Nvidia's intraday low and each chipmaker's exact close beyond those listed were not confirmed. The White House has not announced a signing; the bill's 150-day clock starts only on enactment. Japan's 10-year JGB close is 2.710% (Nishinippon) vs 2.705% (Nikkei, 17:26), and we use the closing yield. Korea's per-capita GDP comparison (Japan $36,414 vs Korea $36,408) is the Cabinet Office estimate; the IMF WEO of October 2026 shows Korea at $36,408 and Japan at $36,119.

Not verified: whether and when President Trump signs the chip bill and its implementing rules; the Dec 23 Korea National Assembly vote result; the specific agencies and regions in Korea's 10:00 a.m. public-agency relocation plan; November PCE, final Q3 GDP, durable goods and jobless claims actuals; November new home sales and Korea's December consumer sentiment; China's concrete retaliatory measures; the Dec 22 Dubai crude assessment; Korea's December CPI (Dec 31). These are marked as forecasts or expectations in the text.""",
}

en = {
    "title": en_title,
    "deck": en_deck,
    "summary": en_summary,
    "tags": ["S&P 500", "chip export controls", "Nvidia", "Anthropic", "10-year Treasury", "20-year auction", "consumer confidence", "PCE", "WTI", "Brent", "Kospi", "Samsung Electronics", "SK Hynix", "2027 growth", "Hyundai", "Kia", "SK On", "public-agency relocation"],
    "author": "Insight Brief Editorial",
    "authorRole": "Markets & Industry",
    "readMinutes": 12,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "This article is for information only and is not investment advice. Figures may be revised in official releases.",
    "sources": en_sources,
    "factCheck": en_fact,
    "body": en_body,
}

i18n = {
    "note": "en·zh·ja 직접 원고. 카드뉴스 마커(:::cardnews 2026-12-23) 포함, 태그·필명 현지화.",
    "en": en,
}

# ───────────────────────────── 中文 ─────────────────────────────
zh_title = "沪指3,603点忧出口管制，美债5.011%与今晚PCE——12月23日产业十二选"
zh_deck = ("12月22日A股三大指数集体收跌，沪指跌0.59%报3,603.06点、创业板指跌3.40%，4,404只个股下跌；"
           "商务部就美《2026年出口管制现代化法案》警告将坚决反制。隔夜标普500跌0.42%至7,318.07点，"
           "10年期美债收益率5.011%，WTI涨3.27%至84.34美元，今晚美国11月PCE出炉。")
zh_summary = [
    "12月22日沪指跌0.59%报3,603.06点，深证成指跌1.95%，创业板指跌3.40%，科创50跌3.73%，全市场4,404只个股下跌、成交约1.43万亿元；白酒、海南自贸、银行逆势上涨，CPO、半导体、算力领跌。",
    "商务部12月22日就美《2026年出口管制现代化法案》表示，如美方一意孤行，中方必将坚决采取措施予以反制；人民币中间价调升23个基点报6.7060，央行逆回购净回笼1,490亿元；11月新能源乘用车零售渗透率72.6%首破七成。",
    "隔夜标普500跌0.42%至7,318.07点、纳指跌1.08%、费城半导体指数跌4.57%，10年期美债收益率5.011%，WTI 2月合约涨3.27%至84.34美元、布伦特涨3.63%至93.90美元；美国11月PCE与三季度GDP终值今晚公布。",
]
zh_body = r"""12月23日（周三）韩国时间07:15，沪深尚未开盘，东京因天皇诞辰休市，纽约已结束12月22日交易。周二沪指收报**3,603.06点（-0.59%）**，深证成指跌1.95%，创业板指跌3.40%，4,404只个股下跌，成交约1.43万亿元。海外方面，标普500跌0.42%至7,318.07点、纳指跌1.08%、费城半导体指数跌4.57%，10年期美债收益率5.011%；WTI 2月合约涨3.27%至84.34美元，布伦特2月合约涨3.63%至93.90美元。美国众议院21日以331票对0票通过《2026年出口管制现代化法案》，中国商务部22日警告将坚决反制，今晚美国11月PCE是今年最后一个关键数据。

:::cardnews 2026-12-23

## 沪指跌0.59%失守3,610点，创业板指重挫3.40%

12月22日，A股三大指数低开后震荡下行。沪指跌**21.20点（0.59%）**收报**3,603.06点**，盘中最低3,595.26点、最高3,627.82点；深证成指跌**1.95%**报10,621.37点，创业板指跌**3.40%**报2,284.84点，科创50跌**3.73%**报1,280.35点，科创综指跌3.80%报1,477.87点，北证50跌3.01%报804.67点，沪深300跌0.78%报3,956.55点。沪深两市成交额约**1.43万亿元**，较上一交易日放量741亿元；全市场1,081只个股上涨、4,404只下跌，涨停32家、跌停29家。

板块分化明显：白酒、海南自贸、银行、食品、房地产服务逆势上涨，上海银行、宁波银行涨超2%；CPO、半导体、算力、量子科技、通信设备、软件开发跌幅居前，通信设备板块净流出131.4亿元。港股恒生指数小幅收涨。

亚洲其他市场同步承压。韩国KOSPI跌2.21%报5,173.41点，三星电子跌3.61%、SK海力士跌5.21%；日经225跌0.69%报61,013.60点，但TOPIX因丰田、本田上涨而收涨0.30%。

## 商务部：如美方一意孤行，必将坚决反制

美国国会美东时间12月21日审议通过《2026年出口管制现代化法案》，涵盖此前的MATCH法案、AI监管法案、芯片安全法案等。商务部新闻发言人12月22日答记者问时表示，美方泛化“国家安全”，把商业芯片、通用算力、人工智能正常研发随意贴上“国家安全”标签，通过“长臂管辖”、制裁胁迫强迫他国对齐单边管制，“如美方一意孤行，中方必将坚决采取措施予以反制”。外交部发言人郭嘉昆同日就中美贸易“休战”续期问题表示，中方立场一贯明确。

据《金融时报》报道，国家发改委上周已召集长鑫存储、长江存储等国内主要存储芯片厂商，评估美国法案可能带来的影响，并要求报告DUV光刻设备及关键备件库存。彭博社分析称，中国可能的反制手段包括收紧稀土供应、限制光模块等关键零部件、惩罚配合美方的外国企业。11月中国对美出口稀土磁体**678吨**，环比增加20%，为2025年1月以来最高。中美贸易与关税“休战”将于**2027年1月10日**到期。

## 人民币中间价6.7060，央行净回笼1,490亿元

12月22日人民币对美元中间价报**6.7060**，较前一交易日调升**23个基点**（前值6.7083）；在岸人民币16时30分收报**6.70779**，离岸人民币在6.705附近。央行当日开展**2,470亿元**7天期逆回购（利率1.25%），对冲3,960亿元到期后单日净回笼**1,490亿元**。美元指数微跌至106.12，美国10年期国债收益率报5.011%，市场等待今晚美国11月PCE。

中美利差仍处高位，人民币在6.71附近保持韧性；12月23日央行还将在香港招标发行两期共600亿元人民币央行票据。

## 中央财办定调2027年楼市，前11月二手房网签增11.7%

中央财办分管日常工作的副主任韩文秀12月20日在第18届中国经济年会上表示，2027年要推动项目公司制、主办银行制、现房销售制等基础制度平稳落地，坚持控增量、去库存、扩需求，打通“卖旧买新”通道。中央财办解读中首次提出释放“代际分居购房、旅居购房”等需求潜力。国家统计局数据显示，1—11月全国二手房网签面积74,689万平方米，同比增11.7%，但房地产开发投资同比下降22.1%、商品房销售面积下降14.6%、固定资产投资下降8.9%。

行业出清仍在进行。机构梳理显示34家出险房企明确化债金额约1.2万亿元，其中境外债务占75%；旭辉控股遭汇丰银行提出清盘呈请，首次聆讯定于2027年3月。深圳则放宽安居房申购门槛，符合条件的3人家庭可申购三房。

## 新能源渗透率72.6%，消费税征收环节后移

《人民日报》12月22日报道，11月国内新能源乘用车零售渗透率达**72.6%**，首次突破70%，创历史新高，但销量同比有所减少。截至2026年上半年，全国新能源汽车保有量达**4,897万辆**（2025年底4,397万辆），《“十五五”碳达峰行动方案》提出到2030年保有量占比力争达到**30%**；截至11月底，全国充电基础设施（枪）总数达**2,606.6万个**。同日，小鹏宣布Robotaxi面向公众开放，我国启动固态电池安全技术国家标准编制，宁德时代、比亚迪等参与，中国汽研拟投资17.08亿元建设智能网联汽车试验场。

税收方面，财政部、海关总署、税务总局2026年第31号公告明确，自**2027年1月1日**起，小汽车、摩托车、游艇、其他贵重首饰和珠宝玉石的消费税由生产（进口）环节改为零售环节征收；游艇按艇长5—24米10%、24米及以上15%两档征收，其他贵重首饰和珠宝玉石税率由10%降至5%，烟花爆竹改为生产10%加批发5%两个环节，取消部分实木地板和木制一次性筷子征税。税务总局同步发布2026年第25号公告更新申报表。

政策面，国家发改委主任郑栅洁12月21日主持召开今年第11场民营企业座谈会；国家统计局数据显示，1—11月民间投资同比下降**12.1%**，降幅较1—10月扩大0.7个百分点。稀土方面，北方稀土拟出资约3.33亿元取得金蒙汇磁51%股权、增资奉兴新材料持股67%；12月22日氧化镨钕均价涨0.34%，连续两日上涨。

宏观经济数据则呈现“生产稳、需求弱”：11月制造业PMI为**49.4%**（+0.1个百分点），仍处收缩区间，但高技术制造业PMI 50.9%已连续22个月扩张；11月规模以上工业增加值同比增**4.6%**，社会消费品零售总额44,096亿元、同比仅增0.5%。钢铁方面，12月22日热卷均价3,114元/吨（-6元），世界钢铁协会称2025年全球钢铁间接出口量达4.36亿吨，相当于直接出口量的97%；澳大利亚预计铁矿石出口收入五年内下降约25%。

## 今晚美国11月PCE与三季度GDP终值

美国12月消费者信心指数已先行转弱。世界大型企业联合会22日公布，12月消费者信心指数下降10.2点至**92.2**（11月由103.3下修至102.4），远低于市场预期的101.5；现况指数119.9、预期指数73.8。美国财政部22日拍卖130亿美元20年期国债，中标收益率**5.440%**，投标倍数2.80倍、为1月以来最高，直接投标者占比32.2%。

北京时间23日22:30，美国将公布11月PCE物价指数与三季度GDP终值。10月PCE同比3.8%、核心3.3%；市场预计11月核心PCE环比0.2%、同比在3.3%—3.4%之间（路透、彭博调查为3.3%，克利夫兰联储Nowcast为3.36%），整体PCE同比约3.7%。三季度GDP终值预期维持4.3%。同日公布的还有11月耐用品订单（预期-0.6%）和初请失业金人数（约19万）。联邦基金利率自12月9日起为4.00%—4.25%，市场对1月加息的定价从22日的约83%回落至23日CME FedWatch的**71.2%**。

| 指标 | 12月21日 | 12月22日 | 变动 |
| --- | --- | --- | --- |
| 上证指数 | 3,624.26 | 3,603.06 | -21.20 (-0.59%) |
| 深证成指 | 10,833.03 | 10,621.37 | -1.95% |
| 创业板指 | 2,365.32 | 2,284.84 | -3.40% |
| 科创50 | 1,329.98 | 1,280.35 | -3.73% |
| 北证50 | 829.65 | 804.67 | -3.01% |
| 人民币中间价 | 6.7083 | 6.7060 | +23基点 |
| 布伦特原油（2月） | 90.61 | 93.90 | +3.63% |
| WTI原油（2月） | 81.67 | 84.34 | +3.27% |
| 标普500 | 7,349.16 | 7,318.07 | -0.42% |
| 美国10年期国债 | 5.010% | 5.011% | +0.1bp |

> 周二A股跌的是半导体和算力，涨的是白酒、银行和海南；成交放量741亿元，说明资金在换仓而非离场。今晚美国11月PCE若停在3.3%，外围压力可控；若升至3.4%，5%以上的美债收益率和93美元的布伦特将成为1月10日贸易休战到期前的双重约束。

接下来三天，**今晚22:30的美国PCE与三季度GDP终值**是第一道关口，其次是中国央行23日在香港发行600亿元央票的认购情况，以及24日24时国内成品油调价窗口（目前国际油价两日累计涨超4%，下调幅度或收窄）。就A股而言，4,404只个股下跌之后，3,600点能否守住取决于两个变量：一是半导体权重能否在美国法案签署和PCE落地后止跌，二是白酒、银行等防御板块的轮动能否带来持续成交。外部方面，美国1月加息概率回落至71.2%，但中美贸易休战1月10日到期、稀土与芯片管制仍是悬而未决的筹码，年初的波动率大概率不会低于年末。"""

zh_sources = [
    {"name": "第一财经 — 收盘｜双创指数均跌超3% CPO概念股下挫", "url": "https://www.yicai.com/news/103501452.html", "note": "上证3,603.06(-0.59%)、深成指10,621.37(-1.95%)、创业板指2,284.84(-3.40%)、科创综指1,477.87(-3.80%)，成交1.43万亿元(+741亿元)"},
    {"name": "同花顺 — 12月22日收盘快讯", "url": "https://yuanchuang.10jqka.com.cn/20261222/c683138096.shtml", "note": "北证50 804.67(-3.01%)，成交1.44万亿元，涨1,081·跌4,404，涨停32·跌停29"},
    {"name": "新华网 — Chinese shares close lower Tuesday", "url": "https://english.news.cn/20261222/c056b195c76f463e972fda34e401a8bc/c.html", "note": "上证-0.59%、深成指-1.95%、创业板-3.40%、科创综指1,477.87(-3.80%)"},
    {"name": "金十数据 — 上证综指12月22日收盘", "url": "https://flash.jin10.com/detail/20261222150324161800", "note": "沪深300 3,956.55(-0.78%)"},
    {"name": "商务部 — 新闻发言人就美国会审议通过《2026年出口管制现代化法案》答记者问", "url": "https://www.mofcom.gov.cn:8443/syxwfb/art/2026/art_1a7ced8e0f584776bf1a671403cd6df6.html", "note": "12月22日官方声明原文"},
    {"name": "澎湃新闻 — 美国国会审议通过《2026年出口管制现代化法案》，商务部：如美方一意孤行，中方必将坚决采取措施予以反制", "url": "https://www.thepaper.cn/newsDetail_forward_34760327", "note": "商务部答问全文（12/22）"},
    {"name": "澎湃新闻 — 美芯片出口管制是否影响中美贸易“休战”协议？外交部回应", "url": "https://www.thepaper.cn/newsDetail_forward_34761244", "note": "外交部郭嘉昆12/22例行记者会"},
    {"name": "联合早报 — 美通过新法收紧对华晶片出口 中国商务部警告必将反制", "url": "https://www.zaobao.com.sg/news/china/story20261222-10192178", "note": "5G通信板块-6.1%、AI与半导体约-4%；FT：发改委召集长鑫存储、长江存储评估DUV库存；彭博社反制选项；11月对美稀土磁体678吨(+20%)"},
    {"name": "新浪财经 — 中央财办详解“稳住房地产市场”", "url": "https://finance.sina.com.cn/roll/2026-12-22/doc-inkeyiaa2724788.shtml", "note": "韩文秀12/20中国经济年会：现房销售制、项目公司制、主办银行制；“代际分居购房、旅居购房”；1—11月二手房网签74,689万㎡(+11.7%)"},
    {"name": "金十数据 — 每日房地产行业动态汇总(2026-12-22)", "url": "https://flash.jin10.com/detail/20261222155421996800", "note": "34家出险房企化债约1.2万亿元(境外75%)、旭辉清盘呈请、深圳安居房门槛放宽"},
    {"name": "人民日报 — 新能源汽车，增量从哪来（解码“十五五”专项规划）", "url": "https://paper.people.com.cn/rmrb/pc/content/202612/22/content_30198325.html", "note": "11月新能源乘用车零售渗透率72.6%、2026上半年保有量4,897万辆、2030年30%目标、充电设施2,606.6万个(11月底)"},
    {"name": "金十数据 — 每日电动车行业动态汇总(2026-12-22)", "url": "https://flash.jin10.com/detail/20261222145130169800", "note": "小鹏Robotaxi面向公众开放、固态电池安全国标编制启动、中国汽研17.08亿元试验场"},
    {"name": "国家税务总局/中国会计报(新浪) — 消费税征收环节调整(2026年第31号公告)", "url": "https://finance.sina.com.cn/wm/2026-12-22/doc-inkeyhzv7214489.shtml", "note": "2027/1/1起小汽车、摩托车、游艇、珠宝玉石改零售环节；游艇10%/15%；珠宝10→5%；烟花爆竹10%+5%；取消部分实木地板和一次性筷子"},
    {"name": "第一财经 — 一年召开11场民企座谈会，国家发改委提振投资有新部署", "url": "https://www.yicai.com/news/103502090.html", "note": "12/21郑栅洁主持座谈会、33场座谈会161家企业、1—11月民间投资-12.1%"},
    {"name": "中国政府网 — 国家统计局：11月份经济运行总体平稳 向新向优态势明显", "url": "https://www.gov.cn/lianbo/202612/content_7088948.htm", "note": "11月工业增加值+4.6%、1—11月+5.2%、社零44,096亿元(+0.5%)、PMI 49.4%、1—10月工业利润67,374亿元(+16.0%)、房地产投资-22.1%、固定资产投资-8.9%"},
    {"name": "新华网 — 11月PMI出炉 新动能韧性凸显", "url": "https://www.xinhuanet.com/20261201/9188b160eaef4b379b151f8b1298dc8a/c.html", "note": "制造业PMI 49.4%(+0.1pt)、非制造业49.7%、综合50.0%、高技术制造业50.9%(连续22个月扩张)"},
    {"name": "澎湃新闻 — 指标稀缺，稀土南北“双雄”整合忙", "url": "https://www.thepaper.cn/newsDetail_forward_34762778", "note": "北方稀土约3.33亿元：金蒙汇磁51%、奉兴新材料67%"},
    {"name": "SMM/新浪财经 — 氧化镨钕两连涨 稀土永磁概念逆势走强", "url": "https://news.smm.cn/news/AMC7TBX563YCMAQE6VV4MEKI2TYB5Z4JB22YWKY", "note": "氧化镨钕均价+0.34%、稀土永磁指数+0.81%、英洛华涨停、高盛2027年缺口2,400→6,900吨"},
    {"name": "兰格钢铁网 — 12月22日钢市晚报", "url": "https://yanjiu.lgmi.com/html/202612/22/9029.htm", "note": "热卷均价3,114元/吨(-6元)、世界钢铁协会间接出口4.36亿吨、澳大利亚铁矿石出口收入1,030→770亿澳元、价格79→71美元"},
    {"name": "新华社 — 国际油价21日微涨 / Xinhua(The Star) — Crude futures settle higher", "url": "https://www.thestar.com.my/news/world/2026/12/23/crude-futures-settle-higher", "note": "WTI 2月合约+2.67美元(+3.27%)至84.34美元，布伦特2月合约+3.29美元(+3.63%)至93.90美元"},
    {"name": "DTN — WTI, Brent Rally Over 3% on Basra Tanker Strike", "url": "https://www.dtnpf.com/agriculture/web/ag/news/world-policy/article/2026/12/22/wti-brent-rally-3-basra-tanker", "note": "巴士拉油轮遇袭、两日涨超4%、WTI前值81.67美元"},
    {"name": "The Conference Board — US Consumer Confidence Retreated in December", "url": "https://www.conference-board.org/topics/consumer-confidence/", "note": "12月92.2(-10.2pt)、11月下修至102.4、现况119.9、预期73.8"},
    {"name": "investingLive — US PCE preview / Newsquawk — PRIMER: US PCE due Dec 23", "url": "https://investinglive.com/news/us-pce-preview-core-inflation-near-a-peak-or-still-climbing-as-fed-hike-path-is-tested/", "note": "11月核心PCE环比0.2%、同比3.3%—3.4%，整体3.7%；三季度GDP终值预期4.3%；12月9日加息至4.00%—4.25%"},
    {"name": "GMT Eight — CME FedWatch：1月加息概率71.2%", "url": "https://gmteight.com/flash/detail/1654543", "note": "12/23 CME FedWatch：1月不变28.8%、加息25bp 71.2%；3月累计50bp 45.3%"},
    {"name": "RatesQuant — 20-year bond sale draws strong demand at 5.44%", "url": "https://ratesquant.com/news/20-year-treasury-auction-results-dec-22-2026-5-44-percent-2-80-bid-to-cover-dealers-6-3/", "note": "130亿美元20年期国债中标收益率5.440%、投标倍数2.80、直接投标32.2%"},
    {"name": "Yonhap — Kospi ends 2.21% lower on US chip export control bill / Nikkei — Tokyo stocks close", "url": "https://www.yna.co.kr/view/AKR20261222137751008", "note": "韩国KOSPI 5,173.41(-2.21%)、日经225 61,013.60(-0.69%)、TOPIX 3,921.51(+0.30%)"},
]

zh_fact = {
    "title": "已核实与未核实事项",
    "note": """所有数据为2026年12月22日（周二）收盘价与结算价，编制时间为12月23日07:15（韩国时间）。韩国、中国股市尚未开盘，日本因天皇诞辰休市，纽约于韩国时间12月23日06:00结束12月22日交易。涨跌幅均为12月22日单日变动。

已核实：① 上证3,603.06(-0.59%)、深证成指10,621.37(-1.95%)、创业板指2,284.84(-3.40%)、科创50 1,280.35(-3.73%)、科创综指1,477.87(-3.80%)、北证50 804.67(-3.01%)、沪深300 3,956.55(-0.78%)，成交约1.43万亿元(+741亿元)，1,081只上涨、4,404只下跌，涨停32、跌停29 ② 商务部12月22日就《2026年出口管制现代化法案》答记者问，警告坚决反制；外交部同日回应贸易休战续期 ③ 人民币中间价6.7060(+23基点)，在岸6.70779；央行2,470亿元7天期逆回购(1.25%)，对冲3,960亿元后净回笼1,490亿元 ④ 中央财办韩文秀12月20日讲话：项目公司制、主办银行制、现房销售制；“代际分居购房、旅居购房”；1—11月二手房网签74,689万㎡(+11.7%)，房地产开发投资-22.1%，商品房销售面积-14.6%，固定资产投资-8.9% ⑤ 11月新能源乘用车零售渗透率72.6%，2026上半年保有量4,897万辆，2030年目标30%，11月底充电基础设施2,606.6万个；11月制造业PMI 49.4%、工业增加值+4.6%、社零44,096亿元(+0.5%)，1—11月民间投资-12.1% ⑥ 消费税31号公告自2027年1月1日实施；北方稀土约3.33亿元整合；氧化镨钕+0.34%；高盛2027年缺口预测6,900吨 ⑦ 韩国KOSPI 5,173.41(-2.21%)、三星电子-3.61%、SK海力士-5.21%；日经225 61,013.60(-0.69%)、TOPIX 3,921.51(+0.30%) ⑧ 标普500 7,318.07(-0.42%)、纳指24,745.98(-1.08%)、道指49,781.23(-0.04%)、费城半导体9,662.63(-4.57%)、10年期美债5.011%、WTI 2月84.34美元(+3.27%)、布伦特2月93.90美元(+3.63%) ⑨ 美国12月消费者信心92.2(-10.2点，11月下修至102.4)，20年期国债中标收益率5.440%、投标倍数2.80倍、直接投标32.2% ⑩ 11月核心PCE预测0.2%环比、3.3%—3.4%同比，三季度GDP终值预测4.3%，1月加息概率23日为71.2%。

来源差异：1月加息概率22日为约83%（Schwab/路透），23日CME FedWatch为71.2%（GMT Eight），文中并列；核心PCE同比3.3%（路透、彭博）与3.4%（Newsquawk、U.S. Bank、Bowman）并存，均已标注；美国10年期国债5.011%（Yahoo ^TNX）与5.010%（MarketWatch）、5.02%（财政部平价曲线）存在小数差异；WTI 12月21日为2月合约81.67美元（DTN），与1月合约到期价81.94美元不同；人民币在岸收盘价取自日经（6.70779），与部分平台报价存在细微差异；恒生指数仅写“小幅收涨”，因不同来源涨跌幅在0.07%—0.10%之间。

未核实：特朗普是否签署该法案及签署时间；12月23日韩国国会表决议程结果；韩国上午10时公营机构迁址方案的具体机构与地区；美国11月PCE、三季度GDP终值、耐用品订单、初请失业金实际值；美国11月新屋销售与韩国12月消费者心理指数；中国具体反制措施；12月22日迪拜原油官价。文中均已标注为预期或预测。""",
}

zh = {
    "title": zh_title,
    "deck": zh_deck,
    "summary": zh_summary,
    "tags": ["上证指数", "出口管制", "商务部", "人民币汇率", "逆回购", "房地产", "新能源汽车", "消费税", "稀土", "钢铁", "PMI", "美国PCE"],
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
ja_title = "半導体輸出管理が生んだ2.21%安、5,173円と50兆ウォンの朝——12月23日 産業12選"
ja_deck = ("米下院の対中半導体輸出管理法案の可決を受け、韓国KOSPIは2.21%安の5,173.41、コスダックは1.97%安の744.27となった。"
           "外国人は13営業日連続で売り越す一方、韓国政府は2027年成長率3.9%と3大民生プロジェクト50兆ウォンを発表。"
           "米国はS&P500が0.42%安の7,318.07、10年債5.011%、WTIは3.27%高の84.34ドルで、今夜の米11月PCEを待つ。")
ja_summary = [
    "米下院が21日、対中半導体の輸出管理を強化する包括法案を331対0で可決。22日の東京は半導体株が売られ、日経平均は0.69%安の6万1,013円60銭、TOPIXは0.30%高の3,921.51と明暗が分かれた。トヨタは3.87%高の3,573円、ホンダは4.63%高だった。",
    "韓国は22日、2027年経済政策方向を発表し、成長率3.9%見通しと、雇用・生活金融・住宅の「3大民生プロジェクト」50兆ウォン（約7百万人対象）を提示。産業用電気料金の地域別制度は2027年4月1日から施行し、南部は最大16.4ウォン/kWh下がる。",
    "日銀は政策金利1.5%を維持し、10年債は2.710%に上昇。円は東京17時で161円53〜55銭、11月コアCPIは2.6%上昇、予算案は一般会計150兆円超で調整。米国はS&P500 -0.42%、ナスダック -1.08%、WTI 84.34ドルで、今夜23時30分（日本時間22時30分）の米11月PCEと7—9月期GDP確報が焦点。",
]
ja_body = r"""12月23日（水）07:15、ソウルと上海は寄り付き前、東京は天皇誕生日で休場に入り、ニューヨークは22日の取引を韓国時間6時に終えた。水準はすべて22日の終値・清算値だ。米下院の331対0の可決を受けて、東京では半導体株が売られ、日経平均は**425円16銭（0.69%）安**の**6万1,013円60銭**と4営業日ぶりに反落した。一方でTOPIXは11.82ポイント（0.30%）高の3,921.51と4日続伸。米国はS&P500が0.42%安の7,318.07、ナスダックが1.08%安、10年債利回りが5.011%で、WTI2月物は3.27%高の84.34ドル、ブレント2月物は3.63%高の93.90ドルだった。今夜の米11月PCEと7—9月期GDP確報が、年末最後の材料となる。

:::cardnews 2026-12-23

## 日経平均4日ぶり反落、TOPIXは4日続伸

22日の東京株式市場で日経平均株価は前日比**425円16銭（0.69%）安**の**6万1,013円60銭**と4営業日ぶりに反落した。米上院に続き下院が対中半導体の輸出管理を強化する法案を可決したことで、半導体製造装置や検査装置の売りが先行。午前中は一時61,653円91銭まで上げる場面もあったが、後場は下げに転じ、午後1時33分に60,973円58銭まで下落して6万1,000円を割り込んだ。

TOPIXは**11.82ポイント（0.30%）高**の3,921.51と4日続伸し、JPXプライム150指数は0.08%高の1,637.54。東証プライムは値上がり927銘柄、値下がり563銘柄、変わらず60銘柄で、売買代金は約7兆314億円、売買高は21億5,264万株だった。33業種のうち輸送用機器、不動産、電気・ガスなど23業種が上昇し、非鉄金属、ガラス・土石、電気機器など10業種が下落した。

アジア全体でも同じ構図が繰り返された。韓国KOSPIは2.21%安の5,173.41、コスダックは1.97%安の744.27、中国の上海総合は0.59%安の3,603.06、深セン成分は1.95%安の10,621.37、創業板は3.40%安の2,284.84だった。上海・深セン両市場では4,404銘柄が下落し、売買代金は1兆4,340億元に増えた。

## 半導体に売り、自動車に買い——法案可決が分けた明暗

米下院は21日、対中半導体輸出管理を強化する「輸出管理近代化法案」を331対0で可決した。AI監視法（AI OVERWATCH）、チップセキュリティ法、MATCH法などを束ねたもので、MATCH法は日本やオランダなどの同盟国に**150日**以内の同等の対中装置規制（DUV液浸装置とサービスを含む）を求め、応じなければ米国の規制を同盟国製の装置にも適用する。オランダの通商相は「この法律の発効を受け入れられない」と述べ、中国が2026年売上の約2割を占めるASMLは「直ちに変化はない」とコメントした。

東京市場ではアドバンテスト、東京エレクトロン、ディスコが軒並み大幅安。イビデンは**5.28%安**の5,636円、SCREENホールディングスも急落し、日経半導体株指数は2.27%安の17,485.22だった。ソフトバンクGは一時4%超高まで買われたが、引けでは2%台の下げに転じた。証券会社が目標株価を引き下げた銘柄も多く、装置・部品・検査に売りが広がった。

これに対し、出遅れ感のある自動車と不動産に買いが入った。トヨタ自動車は前日比**133円（3.87%）高**の**3,573円**と3日続伸し、午前には3,588円を付けて3月5日以来約9カ月ぶりの高値圏に達した。ホンダは**4.63%高**の1,933.5円、SUBARUも大幅高で、輸送用機器業種は2%超上昇した。証券会社の目標株価引き上げと円安継続が追い風となった。

## 日銀1.5%と10年債2.710%、円は161円台半ば

日銀は18日の金融政策決定会合で政策金利を**1.25%から1.5%**へ引き上げた。政策委員9人のうち賛成7、反対2（浅田統一郎、佐藤綾野の両委員）で、1995年4月以来約31年ぶりの高水準となり、年3回の利上げは1989年以来37年ぶりとなる。植田和男総裁は会見で「引き続き政策金利を引き上げる」と述べ、2027年も利上げを続ける姿勢を示した。物価の上振れリスクとして中東情勢、AIをめぐる動向、為替相場を挙げている。

債券市場では、長期金利の指標である新発10年債（385回債）の終値利回りが前日比0.010%高い**2.710%**となった。短期金利1.5%と長期金利2.7%台が定着するなか、円相場は22日の東京市場で反発し、17時時点で前日の同時点より20銭円高・ドル安の**1ドル=161円53〜55銭**。年末休暇を控えた持ち高調整の円買いが優勢となった。23日早朝には161円66〜67銭で推移し、対ユーロは172円98銭。日米10年債の利回り差は2.29ポイントと大きく、円の上値は重い。

## 11月コアCPI2.6%、輸出は11.5%増、予算案は150兆円超

総務省が18日発表した11月の全国消費者物価指数は、生鮮食品を除く総合が前年同月比**2.6%上昇**（10月2.2%）だった。電気・ガス代の補助終了で電気代が10.2%、都市ガス代が11.7%上昇し、エネルギーは7.7%上昇。コアコアは2.2%、総合は2.5%だった。米類は33.1%下落し、1971年1月以降で最大の下げ幅となった。政府は12月から2027年2月使用分まで電気・ガス料金の支援を再び実施する。

財務省の11月貿易統計では、輸出額が**10兆8,296億円**（前年同月比**11.5%増**、15カ月連続）となった。アジア向けの半導体等電子部品は48.7%増、半導体等製造装置は27.0%増。輸入は**12兆462億円**（27.5%増）で原油の輸入金額が84.0%増加し、貿易収支は**1兆2,166億円**の赤字と7カ月連続の赤字だった。輸出数量は1.3%減と9カ月ぶりに減少しており、金額を押し上げたのはAI関連の価格上昇と円安だ。

2027年度予算案は、一般会計の歳出総額を**150兆円超**とする方向で調整している。26年度当初予算の122.3兆円から大幅に増え過去最大となる一方、税収は過去最高の90兆円超を見込み、新規国債の発行額は前年並みの40兆円程度に抑える。18日の与党税制改正大綱は法人事業税の国税化比率を約30%から約52%に上げ、東京都の税収約4,800億円を地方へ再配分する。

## 韓国はKOSPI2.21%安、中国政府は反発——アジアの同じ一日

韓国では米法案の波及を警戒し、三星電子が3.61%安の178,900ウォン、SKハイニックスが5.21%安の118万2,000ウォンとなった。外国人は12月4日から13営業日連続で売り越し、この日は1兆1,357億ウォン。個人が1兆44億ウォン、機関が61億ウォンを買い受けた。同じ日、韓国政府は2027年の成長率3.9%と、雇用・生活金融・住宅の3大民生プロジェクト50兆ウォンを発表した。産業用電気料金の地域別制度は2027年4月1日から施行され、南部は最大16.4ウォン/kWh（9.0%）下がる。

中国商務省は22日、米議会の「輸出管理近代化法案」可決に対し「国際ルールを無視しており悪質だ」と反発し、「米国が誤ったやり方を改めなければ断固とした対抗措置を取る」と警告した。外交部も1月10日に期限を迎える米中貿易休戦についてコメントした。11月の中国から米国へのレアアース磁石輸出は678トンと前月比20%増え、2025年1月以来の多さだった。

内閣府が22日発表した2025年の国民経済計算年次推計では、日本の1人当たり名目GDPは**3万6,414ドル**でOECD加盟38カ国中23位、韓国は**3万6,408ドル**で24位となり、わずか6ドル差で日本が3年ぶりに韓国を上回った。11月の訪日外客数は362万3,300人（3.0%増）と11月として過去最高で、韓国が累計1,000万人を初めて超えた。

## 23日は東京休場——夜の米PCEとGDP確報が次の分かれ目

ニューヨークではS&P500が0.42%安の7,318.07、ナスダック総合が1.08%安の24,745.98、ダウが0.04%安の49,781.23、フィラデルフィア半導体株指数（SOX）が4.57%安の9,662.63となった。エヌビディアは4.60%安の134.93ドルで、S&Pグローバルが格付けを「AA」から「AA-」に引き下げたことも響いた。アンソロピックは7.17%安の137.85ドル。20年債入札は130億ドル、最高落札利回り5.440%、応札倍率2.80倍と1月以来の強さで、直接入札は32.2%と過去最高だった。米コンファレンスボードの12月消費者信頼感指数は10.2ポイント低下の92.2と予想を大きく下回った。

今夜の米11月PCEは、ヘッドラインが前年比約3.7%（10月3.8%）、コアが前月比0.2%・前年比3.3%（ロイター、ブルームバーグ）または3.4%（U.S. Bank、クラブ・ボウマンFRB副議長、クリーブランド連銀ナウキャスト3.36%）と予想が分かれる。7—9月期GDP確報は4.3%で据え置きが見込まれる。同じタイミングで週間新規失業保険申請（約19万件の予想）も発表される。12月9日に政策金利を4.00—4.25%へ引き上げたFRBは2027年の2回の追加利上げを示唆しており、1月の利上げ確率は22日時点の約83%から23日のCMEフェドウォッチでは**71.2%**に低下した。

| 指標 | 12月21日 | 12月22日 | 変動 |
| --- | --- | --- | --- |
| 日経平均 | 61,438.76 | 61,013.60 | -425.16 (-0.69%) |
| TOPIX | 3,909.69 | 3,921.51 | +11.82 (+0.30%) |
| ドル円（東京17時） | 161.73〜74 | 161.53〜55 | -20銭 |
| 日本10年債 | 2.700% | 2.710% | +0.010% |
| トヨタ自動車 | 3,440 | 3,573 | +133 (+3.87%) |
| イビデン | 5,950 | 5,636 | -314 (-5.28%) |
| WTI（2月物） | 81.67 | 84.34 | +2.67 (+3.27%) |
| ブレント（2月物） | 90.61 | 93.90 | +3.29 (+3.63%) |
| 米S&P500 | 7,349.16 | 7,318.07 | -0.42% |

> 22日の東京は「指数は下がっても中身は強い」日だった。日経平均は半導体の値がさ株に引きずられて425円安だが、値上がり銘柄は927と6割近く、TOPIXは4日続伸した。23日は休場で、24日朝の東京が最初に反応する米11月PCEが、年末の6万円台と2.710%の金利の行方を決める。

注目点は3つ。第1に、米法案の署名と150日後の同盟国規制が、日本の装置・部材メーカーの対中売上にどこまで及ぶか。第2に、原油高と電気・ガス補助の再開が12月CPIをどう押し上げるか。第3に、今夜の米11月PCEだ。コアが3.3%で止まれば半導体売りは循環的な調整で終わり得るが、3.4%に乗れば10年債5%台とブレント93ドルが2027年の出発点を書き換える。東京は23日休場、24日はクリスマスイブで米国市場が早期に引け、25日は主要市場が休む。年末の薄い流動性のなかでのデータ次第の相場が続く。"""

ja_sources = [
    {"name": "日本経済新聞 — 東証大引け 日経平均は4日ぶり反落 半導体に売り 自動車は買い", "url": "https://www.nikkei.com/article/DGXZQOFL225DC0S6A221C2000000/", "note": "日経平均61,013.60(-425.16、-0.69%)、TOPIX 3,921.51(+11.82、+0.30%)、JPXプライム150 1,637.54、プライム値上がり927・値下がり563・変わらず60、売買代金7兆314億円"},
    {"name": "ニッケイ・プロフィール — 日次サマリー 2026年12月22日", "url": "https://indexes.nikkei.co.jp/nkave/archives/summary?dt=20261222&idx=nk225", "note": "始値61,397.15・高値61,653.91・安値60,973.58・終値61,013.60"},
    {"name": "日本経済新聞 — 東証大引け 425円安、米規制可決で半導体株安（産経）", "url": "https://www.sankei.com/article/20261222-7ADYBS7C3JI3VENFZADDSA4HCE/", "note": "東京エレクトロンなどへの影響警戒、出来高21億5,264万株"},
    {"name": "トレーダーズ・ウェブ — マーケットの話題(12/22)", "url": "https://www.traders.co.jp/market_jp/wadai", "note": "アドバンテスト・東エレク・ディスコ大幅安、イビデン5%超安、ソフトバンクG2%台下げ、自動車・不動産に買い"},
    {"name": "MONEY BOX / 時事エクイティ — トヨタ・ホンダ・イビデン終値", "url": "https://equity.jiji.com/stocks/7203", "note": "トヨタ3,573円(+133、+3.87%)、ホンダ1,933.5円(+85.5、+4.63%)、イビデン5,636円(-314、-5.28%)"},
    {"name": "日本経済新聞 — トヨタ株が3日続伸、一時9カ月ぶり高値", "url": "https://www.nikkei.com/article/DGXZQOFL2214C0S6A221C2000000/", "note": "トヨタは午前10時15分に3,588円(+4.30%)、3月5日以来約9カ月ぶり高値"},
    {"name": "日本経済新聞 — 外為17時 円相場、反発 161円台半ば", "url": "https://www.nikkei.com/article/DGXZQOFL2275S0S6A221C2000000/", "note": "東京17時161円53〜55銭(+20銭円高)、ユーロ172円64〜67銭"},
    {"name": "日本経済新聞 — マーケット（12/22〜23）", "url": "https://www.nikkei.com/markets/", "note": "23日6:59 161円66〜67銭、長期金利2.705%(17:26)、SOX 9,662.635(-4.57%)、日経半導体株指数17,485.22(-2.27%)"},
    {"name": "西日本新聞 — 長期金利上昇2・710％", "url": "https://www.nishinippon.co.jp/theme/bankofjapan/", "note": "22日の新発10年債(385回債)終値利回り2.710%(前日比+0.010%)"},
    {"name": "NHK — 日銀が利上げ 政策金利1.5%に 年3回はバブル期以来", "url": "https://news.web.nhk/newsweb/na/nd-20261218de93478", "note": "12月18日、1.25%→1.5%、1995年4月以来約31年ぶり、年3回は1989年以来37年ぶり"},
    {"name": "朝日新聞 — 【詳報】日銀1.5%利上げ", "url": "https://www.asahi.com/articles/ASVDK0SKXVDKULFA039M.html", "note": "政策委員9人中賛成7(浅田・佐藤両委員反対)、植田総裁「引き続き政策金利を引き上げる」"},
    {"name": "総務省統計局 — 消費者物価指数 全国 2026年11月分", "url": "https://www.stat.go.jp/data/cpi/sokuhou/tsuki/index-z.htm", "note": "コア103.7(+2.6%)、総合103.6(+2.5%)、コアコア103.4(+2.2%)、エネルギー+7.7%、電気+10.2%、都市ガス+11.7%、米類-33.1%"},
    {"name": "日本経済新聞 — 11月の消費者物価指数2.6%上昇", "url": "https://www.nikkei.com/article/DGXZQOUA093T20Z01C26A2000000/", "note": "電気・ガス補助終了、米類-33.1%は1971年1月以降最大、宿泊3.6%"},
    {"name": "財務省 — 令和8年11月分貿易統計(速報)の概要", "url": "https://www.customs.go.jp/toukei/shinbun/trade-st/gaiyo2026_11.pdf", "note": "輸出10兆8,296億円(+11.5%)、輸入12兆462億円(+27.5%)、貿易収支-1兆2,166億円、アジア向け電子部品+48.7%・製造装置+27.0%、原油+84.0%"},
    {"name": "大和総研 — 2026年11月貿易統計", "url": "https://www.dir.co.jp/report/research/economics/japan/20261216_026262.pdf", "note": "輸出数量-1.3%(9カ月ぶり減)、輸出価格+13.0%、原油輸入単価+83.0%"},
    {"name": "朝日新聞 — 2027年度当初予算案の一般会計総額150兆円超、政府調整", "url": "https://www.asahi.com/articles/ASVDP7XD1VDPULFA033M.html", "note": "150兆円超、26年度122.3兆円、税収90兆円超、新規国債40兆円程度、月内閣議決定"},
    {"name": "時事通信 — 偏在是正へ4800億円再配分 法人増税は来年末検討―与党税制改正大綱決定", "url": "https://www.jiji.com/jc/article?g=pol&k=2026121800194", "note": "法人事業税の国税化比率30→52%、東京都税収約4,800億円再配分、EV重量課税"},
    {"name": "日本政府観光局(JNTO) — 訪日外客数(2026年11月推計値)", "url": "https://www.jnto.go.jp/news/press/20261216_monthly%20.html", "note": "11月362万3,300人(+3.0%)、韓国96万7,700人(+17.4%)、中国34万400人(-39.5%)、韓国累計1,026万6,200人"},
    {"name": "内閣府/聯合ニュース — 日本の1人当たりGDP 3万6414ドル、OECD23位", "url": "https://www.yna.co.kr/view/AKR20261222183100073", "note": "2025年日本3万6,414ドル(23位)、韓国3万6,408ドル(24位)、6ドル差、名目GDP4兆4,909億ドル4位、平均為替149.7円"},
    {"name": "ニッケイ/新華社 — 上海総合3,603.06(-0.59%)、深セン成分-1.95%、創業板-3.40%", "url": "https://english.news.cn/20261222/c056b195c76f463e972fda34e401a8bc/c.html", "note": "4,404銘柄下落、売買代金1.43兆元"},
    {"name": "聯合ニュース — KOSPI 2.21%安の5,173.41、コスダック1.97%安の744.27", "url": "https://www.yna.co.kr/view/AKR20261222137751008", "note": "三星電子178,900ウォン(-3.61%)、SKハイニックス118万2,000ウォン(-5.21%)、外国人1兆1,357億ウォン売り越し"},
    {"name": "中央日報 — 中央財弁「2027年に現房販売制など基礎制度定着」", "url": "https://finance.sina.com.cn/roll/2026-12-22/doc-inkeyiaa2724788.shtml", "note": "韓文秀12/20中国经济年会、1—11月中古住宅ネット契約7,4689万㎡(+11.7%)"},
    {"name": "AP — Tech stocks fall and help break Wall Street's 4-day winning streak", "url": "https://apnews.com/article/stock-markets-ai-earnings-oil-chips-c6868dc9f41bfd4c81ebe09fdf5faa8b", "note": "S&P500 -0.42%、ダウ-0.04%、ナスダック-1.08%"},
    {"name": "MLQ.ai — S&P 500 falls 0.4% as chip stocks slide and Anthropic drops 7%", "url": "https://mlq.ai/news/sp-500-falls-04-as-chip-stocks-slide-and-anthropic-drops-7/", "note": "SOX 9,662.63(-4.57%)、エヌビディア134.93ドル(-4.6%)、アンソロピック137.85ドル(-7.17%)、AMD-5.8%"},
    {"name": "Reuters(StreetInsider) — S&P 500, Nasdaq end lower on chip-export curbs, Nvidia downgrade", "url": "https://www.streetinsider.com/Reuters/Wall+St+falls+as+chip+export+curbs+jolt+AI+trade/27503844.html", "note": "S&PグローバルがエヌビディアをAA→AA-に引き下げ、ジェンセン・フアン氏をめぐる疑惑"},
    {"name": "Fortell Markets — House Clears Chip Curbs 331-0", "url": "https://foretellmarkets.com/p/house-clears-chip-curbs-331-0-the-white-house-hasn-t-said-if-trump-will-sign-chipmakers-slide-before", "note": "同盟国150日以内、DUV・サービス、オランダ通商相反対、ASML中国約2割、11月の対米レアアース磁石678トン(+20%)"},
    {"name": "The Conference Board — US Consumer Confidence Retreated in December", "url": "https://www.conference-board.org/topics/consumer-confidence/", "note": "12月92.2(-10.2pt)、11月102.4、現況119.9、期待73.8"},
    {"name": "investingLive — US PCE preview", "url": "https://investinglive.com/news/us-pce-preview-core-inflation-near-a-peak-or-still-climbing-as-fed-hike-path-is-tested/", "note": "コア前月比0.2%・前年比3.2〜3.3%、ヘッドライン3.7%、GDP確報4.3%、12月9日4.00〜4.25%"},
    {"name": "Newsquawk — PRIMER: US PCE due Wednesday December 23rd", "url": "https://www.newsquawk.com/headlines/primer-us-pce-due-wednesday-december-23rd-at-1330gmt0830est", "note": "コア前年比3.4%・前月比0.2%、ヘッドライン3.7%・前月比0.1%"},
    {"name": "GMT Eight — CME FedWatch: 1月利上げ確率71.2%", "url": "https://gmteight.com/flash/detail/1654543", "note": "12/23時点: 1月据え置き28.8%、25bp利上げ71.2%、3月までの累計50bp 45.3%"},
    {"name": "RatesQuant — 20-year bond sale draws strong demand at 5.44%", "url": "https://ratesquant.com/news/20-year-treasury-auction-results-dec-22-2026-5-44-percent-2-80-bid-to-cover-dealers-6-3/", "note": "20年債130億ドル、最高落札利回り5.440%、応札倍率2.80、直接32.2%"},
    {"name": "Xinhua(The Star) — Crude futures settle higher / DTN — WTI, Brent Rally Over 3% on Basra Tanker Strike", "url": "https://www.dtnpf.com/agriculture/web/ag/news/world-policy/article/2026/12/22/wti-brent-rally-3-basra-tanker", "note": "WTI2月物+2.67ドル(+3.27%)84.34ドル、ブレント2月物+3.29ドル(+3.63%)93.90ドル、バスラ油輪攻撃、前日WTI2月物81.67ドル"},
]

ja_fact = {
    "title": "確認したことと確認できなかったこと",
    "note": """すべての水準は2026年12月22日（火）の終値・清算値で、12月23日（水）07:15（韓国時間）時点です。韓国・中国は寄り付き前、日本は天皇誕生日で休場、米国は12月22日の取引を韓国時間12月23日06:00に終了しました。騰落率は12月22日単日です。

確認したこと：① 日経平均61,013.60（-425.16、-0.69%、4営業日ぶり反落）、TOPIX 3,921.51（+11.82、+0.30%、4日続伸）、JPXプライム150 1,637.54、東証プライム値上がり927・値下がり563・変わらず60、売買代金7兆314億円・売買高21億5,264万株 ② 米下院が21日に輸出管理近代化法案を331対0で可決（上院は20日）、AI OVERWATCH・MATCH・チップセキュリティ法を包含、同盟国に150日以内の同等規制（DUV・サービス）を要求、オランダ通商相反対、ASML中国売上約2割 ③ トヨタ3,573円（+133、+3.87%、午前3,588円）、ホンダ1,933.5円（+4.63%）、イビデン5,636円（-5.28%）、アドバンテスト・東エレク・ディスコ大幅安、日経半導体株指数17,485.22（-2.27%）、ソフトバンクGは引け2%台下げ ④ 日銀政策金利1.5%（12/18、賛成7・反対2）、植田総裁「引き続き引き上げ」、10年債終値2.710%（+0.010%） ⑤ 東京17時161円53〜55銭（+20銭円高）、23日6:59に161円66〜67銭、ユーロ172円98銭 ⑥ 11月コアCPI2.6%（10月2.2%）、総合2.5%、コアコア2.2%、エネルギー7.7%、電気10.2%、都市ガス11.7%、米類-33.1% ⑦ 11月輸出10兆8,296億円（+11.5%）、輸入12兆462億円（+27.5%）、貿易赤字1兆2,166億円（7カ月連続）、アジア向け電子部品+48.7%・製造装置+27.0%、輸出数量-1.3% ⑧ 2027年度予算案 一般会計150兆円超・税収90兆円超・新規国債40兆円程度、法人事業税の国税化30→52%・約4,800億円再配分 ⑨ 2025年1人当たり名目GDP 日本36,414ドル（23位）・韓国36,408ドル（24位）、6ドル差、名目GDP4兆4,909億ドル4位、平均為替149.7円 ⑩ 11月訪日外客362万3,300人（+3.0%）、韓国96万7,700人、中国34万400人（-39.5%）、韓国累計1,026万6,200人 ⑪ 米S&P500 7,318.07（-31.09、-0.42%）、ナスダック24,745.98（-271.30、-1.08%）、ダウ49,781.23（-18.60、-0.04%）、SOX 9,662.63（-4.57%）、VIX 17.35、10年5.011%・2年4.841%・30年5.409%、20年債130億ドル5.440%・応札2.80倍・直接32.2%・ディーラー6.3%、エヌビディア134.93ドル（-4.60%）、アンソロピック137.85ドル（-7.17%）、米12月消費者信頼感92.2（11月改定102.4）、WTI2月物84.34ドル（+2.67、+3.27%）、ブレント2月物93.90ドル（+3.29、+3.63%）、ドル指数106.12、金3,614ドル、ビットコイン47,715.83ドル（+6.07%、Yahoo） ⑫ 韓国KOSPI 5,173.41（-2.21%）、コスダック744.27（-1.97%）、三星電子178,900ウォン（-3.61%）、SKハイニックス118万2,000ウォン（-5.21%）、外国人1兆1,357億ウォン売り越し、2027年成長率見通し3.9%、3大民生プロジェクト50兆ウォン、産業用電気料金地域別制度2027年4月1日施行 ⑬ 中国 上海総合3,603.06（-0.59%）、深セン成分10,621.37（-1.95%）、創業板2,284.84（-3.40%）、4,404銘柄下落、商務省談話（12/22）、人民元中間値6.7060（+23ポイント）、資金純回収1,490億元、対米レアアース磁石678トン（+20%）。

数値の食い違い：1月利上げ確率は22日が約83%（Schwab、ロイター）、23日のCMEフェドウォッチが71.2%（GMT Eight）で、両方を併記。コアPCE前年比は3.3%（ロイター、ブルームバーグ）と3.4%（Newsquawk、U.S. Bank、ボウマン副議長、クリーブランド連銀3.36%）が並存し、両方を明記。米10年債は5.011%（Yahoo ^TNX）と5.010%（MarketWatch）、財務省の平価利回り曲線5.02%と小数差がある。日本10年債は2.710%（西日本新聞、大引け）と2.705%（日経、17:26）が食い違い、大引けの2.710%を採用し、前日比+0.010%から21日は2.700%とした。WTIの21日は2月物81.67ドル（DTN）を使い、1月物の満期清算値81.94ドルと区別した。ビットコインはYahoo 47,715.83ドル（+6.07%）とStockPlus 47,412.99ドル（+5.23%）があり、本文では「約6%高の4万7,700ドル」とした。1人当たりGDPは内閣府推計（日本36,414・韓国36,408）とIMF WEO 2026年10月版（韓国36,408・日本36,119）で順位が逆になるため本文で併記した。

確認できなかったこと：トランプ大統領の署名の有無と時期、法案の施行規則、韓国国会の23日午後の採決結果、韓国の23日10時の公的機関移転計画の中身（発表前）、23日夜の米11月PCE・7—9月期GDP確報・耐久財受注・新規失業保険申請の実績値（予想のみ）、米11月新築住宅販売、韓国銀行12月消費者心理指数、中国の具体的な対抗措置、12月22日のドバイ原油公示価格。本文では「予想」「見通し」と明記した。""",
}

ja = {
    "title": ja_title,
    "deck": ja_deck,
    "summary": ja_summary,
    "tags": ["日経平均", "半導体輸出管理", "日銀", "1.5%", "10年債", "トヨタ", "ホンダ", "イビデン", "米PCE", "原油", "ブレント", "KOSPI", "1人当たりGDP", "訪日外客"],
    "author": "インサイト・ブリーフ編集部",
    "authorRole": "産業・政策チーム",
    "readMinutes": 11,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "disclaimer": "本記事は情報提供を目的としており、投資勧誘ではありません。数値は後の公式発表で修正されることがあります。",
    "sources": ja_sources,
    "factCheck": ja_fact,
    "body": ja_body,
}

i18n["zh"] = zh
i18n["ja"] = ja

for L in ("en", "zh", "ja"):
    b = i18n[L]["body"]
    assert not re.search(r"[\uac00-\ud7a3]", b), L
    assert ":::cardnews 2026-12-23" in b, L
    assert len(re.findall(r"^## ", b, re.M)) >= 5, (L, len(re.findall(r"^## ", b, re.M)))
    assert b.count("\n> ") == 1, L
    assert b.count("\n| ---") == 1, L

out = os.path.join(ROOT, "_i18n_1223.json")
json.dump(i18n, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", out, os.path.getsize(out))
for L in ("en", "zh", "ja"):
    print(L, "len", len(i18n[L]["body"]), "headings", len(re.findall(r"^## ", i18n[L]["body"], re.M)))
