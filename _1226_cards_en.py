# -*- coding: utf-8 -*-
"""2026-12-26 산업 데일리 12선 — English cards."""


def item(n, cat, kind, title, body, take):
    return {"n": n, "cat": cat, "kind": kind, "title": title, "body": body, "take": take}


en = {
    "aria": "Industry Daily 12 for December 26, 2026",
    "title": "A 1.78% week leaves the S&P 500 5% from its record — Industry Daily 12 for Dec 26",
    "subtitle": (
        "Wall Street closed the Christmas week 1.78% higher at 7,430.93 while the Philadelphia semiconductor index "
        "fell 4.43% on export-control worries. Friday's Asia session gave the last real prints of the week: the "
        "Nikkei fell 0.61% to 60,245.04 and lost 0.39% for the week, the Shanghai composite slid 0.72% to 3,557.74 "
        "for a 1.71% weekly loss, and Tokyo's December core CPI rose 3.1%. Japan's cabinet approved a ¥151.6587 "
        "trillion budget for fiscal 2027. Four US sessions remain before New Year's Day, with the FOMC minutes due "
        "Dec 30."
    ),
    "dateLabel": "Sat, Dec 26, 2026",
    "badges": ["All industries", "Weekend — markets closed", "Weekly wrap · Tokyo CPI 3.1% · ¥151.66tn"],
    "indicators": [
        {"label": "S&P 500", "value": "7,430.93", "delta": "+1.78%", "sub": "Dec 24 close · week"},
        {"label": "Nasdaq", "value": "25,187.15", "delta": "+1.2%", "sub": "Dec 24 close · week"},
        {"label": "10Y Treasury", "value": "5.03%", "delta": "+6bp", "sub": "Dec 24 close · week"},
        {"label": "Dollar index", "value": "106.06", "delta": "-0.25%", "sub": "Dec 24 close · week"},
        {"label": "WTI", "value": "80.93", "delta": "-0.4%", "sub": "Feb contract, Dec 24 · week"},
    ],
    "stripNote": [
        "Compiled at 13:18 KST on Dec 26 — it is Saturday, so all four markets are closed. Korea, the US and Hong Kong last traded on Dec 24 (Thursday) because Dec 25 was Christmas; Japan and China traded normally on Dec 25 (Friday) and those closes are used here. Changes in the strip are weekly, against the Dec 18 close; daily moves are in the copy",
        "The won's 1,335.40 is the Dec 24 onshore close (15:30 KST) and it gained 2.70 won on the week. Dubai crude is the Opinet Dec 23 posting of $84.51 (weekly average $84.10, up $3.40). Korea trades Dec 28-30, closes Dec 31 and reopens at 10:00 KST on Jan 4 (ex-dividend Dec 29); Japan trades Dec 28-30, rings the Omisoka bell Dec 30 and reopens Jan 4; China's last session is Dec 31, closed Jan 1-3, reopens Jan 4",
    ],
    "flowLabel": "Today's thread",
    "flow": (
        "Saturday, Dec 26, 13:18 KST: all four markets are closed, so this issue is a weekly wrap built on the last "
        "real prints of the week. **The S&P 500 rose 1.78% for the week to 7,430.93** and **the Dow gained 1.95%**, "
        "while **the Philadelphia semiconductor index fell 4.43%** as Washington's export-control bill awaited "
        "Trump's signature. In Asia, **the Nikkei slipped 0.39% to 60,245.04** and **the Shanghai composite fell "
        "1.71% to 3,557.74** in Friday's session, and Tokyo's December core CPI came in at **3.1%**, the first "
        "print above 3% since June 2025. Japan's cabinet approved a **¥151.6587 trillion** budget for fiscal 2027. "
        "Four US sessions remain (Dec 28-31) before New Year's Day, with the FOMC minutes on Dec 30."
    ),
    "side": [
        "Data: Dec 24 closes (Korea, US, Hong Kong) and Dec 25 closes (Japan, China) — KRX, Seoul FX market, New York (incl. 10-year Treasury, dollar index), Tokyo and Shanghai bourses, ICE/NYMEX, Korea Petroleum Association Opinet (Dubai, Dec 23)",
        "Compiled at 13:18 KST on Saturday, Dec 26. Weekly changes are measured from the Dec 18 close (Korea and the US through Dec 24, Japan and China through Dec 25)",
        "Sources: KRX, MOTIE, MOEF, Korea FTC, Yonhap, Maeil Business, FN News, Newsis, Weekly Donga, Gemidata, Reuters, CNBC, AP, Morningstar, Schwab Network, Kiplinger, Statistics Bureau of Japan, MOF, MHLW, Cabinet Office, Nikkei, NHK, Asahi, Yomiuri, Xinhua, PBOC, China's Ministry of Finance, CSRC, MOFCOM, Shanghai Stock Exchange",
        "Next week: Dec 28 Seoul, New York and Tokyo reopen (last day to buy for year-end dividends; ex-dividend Dec 29) · Dec 29 BOK business survey and sentiment index, US Case-Shiller · Dec 30 Korea's final session and Tokyo's Omisoka, US Chicago PMI and FOMC minutes · Dec 31 Korea's December and annual CPI, China December PMI · Jan 1 closed · Jan 4 reopen (Seoul at 10:00)",
    ],
    "items": [
        item(1, "Equities", "bar",
             "S&P 500 ends the Christmas week at 7,430.93, up 1.78% and within 5% of its record",
             "The S&P 500 rose 0.71% to **7,430.93** in the shortened Dec 24 session and gained **1.78% for the week**, its second straight weekly advance. The Dow added 1.95% for the week to **50,539.15**, the Nasdaq Composite rose 1.2% to 25,187.15 and the Russell 2000 added 0.53% to 2,701.40. The index sits 4.96% below its Oct 6 record close of 7,818.93 and is up 8.55% in 2026. Communication services (+4.12%) and energy (+3.9%) led the week in Morningstar's sector tally, while technology managed just +0.34%. The VIX fell 5.48% to 14.82 on Dec 24.",
             "The rally is broadening beyond megacap tech, but with the index still 5% below its record the last four sessions decide whether the Santa rally breaks a three-year losing streak."),
        item(2, "Seasonality", "percent",
             "Five sessions left in the Santa Claus window, which has failed three years running",
             "The seven-session Santa Claus rally window — the last five trading days of December plus the first two of January — began on Dec 24, when the S&P 500 rose 0.71%. Since 1969 the index has averaged a gain of about 1.2% over the stretch, according to the Stock Trader's Almanac. It failed in each of the last three years, with losses of 0.9%, 0.5% and 0.1% from 2023 to 2025, the longest such streak in the data. The remaining sessions are Dec 28, 29, 30 and 31 plus Jan 4 and 5. The index closed above its 40-week moving average on Dec 24, a level Sykon Capital's Todd Stankiewicz called a bullish signal for the days ahead.",
             "Seasonality is a weak signal after three failed Decembers, so the outcome depends on whether the 40-week line holds through Dec 31."),
        item(3, "Chips", "chip",
             "SOX falls 4.43% in a winning week as the China export bill awaits Trump's signature",
             "The Philadelphia Semiconductor Index fell 0.90% on Dec 24 and **4.43% for the week**, even as the S&P 500 rose 1.78%. Congress passed the Export Controls Modernization Act on Dec 21; President Trump told NBC News he will sign it and will not use his veto, while Beijing said it would take \"resolute countermeasures.\" Nvidia ended the week up 0.43%, Broadcom rose 1.87% and Micron slipped 1.41% on Dec 24. Japan's equipment makers took the hit in Friday's session: Advantest fell 9.1% for the week and Tokyo Electron 6.8%. The bill includes language pressing allies including Japan to align their own equipment controls.",
             "A sign-and-retaliate sequence is now the base case, so chip equipment trades on Washington's calendar rather than on holiday volume."),
        item(4, "Rates & Fed", "percent",
             "Core PCE at 3.4% and 85% odds of a January hike keep the 10-year at 5.03%",
             "November PCE inflation rose 3.8% from a year earlier, above the 3.7% consensus, and core PCE accelerated to **3.4%**, its highest in three years. Third-quarter GDP grew at a 4.3% annualized pace. CME FedWatch put the probability of another quarter-point hike at the January FOMC meeting at **85%** as of Dec 24. The 10-year Treasury yield held **5.03%**, the 2-year 4.85% and the 30-year 5.43%, with the 10-year up about 6bp on the week. The Fed lifted its target range to 4.00-4.25% on Dec 9 and its December dot plot put the median end-2027 rate at 4.6%.",
             "With core inflation at a three-year high, the holiday calm in rates hides a market that expects another hike before it expects a cut."),
        item(5, "Dollar, gold, crypto", "finance",
             "Dollar index slips to 106.06; gold rises 0.78% to $3,646.70 and bitcoin adds 3.66%",
             "The dollar index ended Dec 24 at **106.06**, down 0.25% for the week, while gold rose 0.78% to **$3,646.70** an ounce and bitcoin gained 3.66% to **$48,726**. The VIX closed at 14.82. The 2-year yield at 4.85% and the 10-year at 5.03% kept the dollar supported against the yen, which traded at 161.80 per dollar in Tokyo on Dec 25, and the euro at $1.070. Gold's Dec 24 gain came as the dollar index slipped 0.29% that day and Treasury yields paused at 5%.",
             "Gold and bitcoin are drawing a hedging bid while the dollar cools, but a 5% 10-year yield keeps the cost of that hedge visible."),
        item(6, "Oil", "oil",
             "WTI ends the week at $80.93 (-0.4%), Brent at $90.80 (+0.9%) — up 40% and 48% in 2026",
             "WTI for February delivery fell 36 cents, or 0.44%, to settle at **$80.93** on Dec 24 and lost 0.4% for the week; Brent for February added 15 cents, or 0.17%, to **$90.80** and gained 0.9% on the week. Both benchmarks had dropped more than 3% on Dec 23. For 2026, Brent is on track for a **48% gain** and WTI for 40%, as tanker attacks near Hormuz and strikes on Saudi energy sites kept a risk premium in place. Trump ruled out immediate military action against Iran on Dec 24, taking some of that premium out.",
             "A 48% annual gain for Brent is the inflation story neither Washington nor Tokyo can cut, and it is already visible in Tokyo's 12.9% energy inflation."),
        item(7, "Trade", "trade",
             "Truce extended to July 10, 2027; Golden Dragon China index jumps 2.03%, Hang Seng gains 3.14% for the week",
             "Treasury Secretary Scott Bessent and USTR Jamieson Greer said the US and China agreed to extend their trade truce, first confirmed at the Busan summit in October 2025, for six months to **July 10, 2027**. China's Commerce Ministry confirmed the extension on Dec 24. The Nasdaq Golden Dragon China Index rose 2.03% on Dec 24 and Hong Kong's Hang Seng gained **3.14% for the week** to 22,697.41, with the Hang Seng Tech index up 1.94%. The extension runs opposite to the chip export bill, which Beijing says \"seriously deviates\" from the leaders' consensus.",
             "The truce buys six more months of tariff certainty, but export controls are now the main channel of US-China friction."),
        item(8, "Housing & labor", "finance",
             "Jobless claims hold at 181,000; 30-year mortgage rises to 7.21% as money funds reach $8.08 trillion",
             "Initial jobless claims were **181,000** in the week ending Dec 19, unchanged from the prior week, and the four-week average fell 2,500 to **184,500**, the lowest since June 1969. The 30-year fixed mortgage rate rose to **7.21%** from 7.15%, and money-market fund assets climbed to **$8.08 trillion**. Next week's data include the November goods trade balance on Dec 28, the Case-Shiller 20-city home price index for October on Dec 29 (consensus +2.4% y/y), the December Chicago PMI on Dec 30 (consensus 56.0 vs 57.4 prior) and jobless claims for the week of Dec 26 on Dec 31 (consensus 190,000).",
             "Labor at 1969 lows and mortgages at 7.2% is a split screen: strong income, frozen housing, and a Fed with little reason to stop hiking."),
        item(9, "Asia weekly", "bar",
             "Nikkei slips 0.39% for the week to 60,245.04; Shanghai drops 1.71% as ChiNext loses 6.37%",
             "Friday's Asia session was the last real trading of the year for Tokyo and Shanghai. The Nikkei 225 fell 0.61% to **60,245.04** and 0.39% for the week, while the TOPIX slipped 0.37% to 3,910.96 but rose 1.7% on the week. TSE Prime turnover was **4.33 trillion yen**, the lowest of the year. The Shanghai Composite fell 0.72% to **3,557.74**, down 1.71% for the week and its second straight weekly loss; Shenzhen fell 3.85% and the ChiNext index 6.37% on the week, with the STAR 50 down 8.13%. Hong Kong was closed Dec 25 after the Hang Seng's 3.14% weekly gain.",
             "Asia's week was a rotation, not a rally: Japanese defense and autos rose, China's banks and rare earths rose, and both markets' growth stocks fell."),
        item(10, "2027 outlook", "percent",
             "Strategists see a lower ceiling: AI capex doubts and a 4.6% Fed median cap the multiple",
             "Major brokers are pricing a slower 2027 for equities even after the 2026 rebound. JP Morgan's Korea strategists cut their 2027 Kospi target to **7,200** from 12,500 and set a bull case of 9,000, citing data-center permitting delays and funding costs. Goldman Sachs and Citi carry **7,500** targets, Morgan Stanley 7,000 and Macquarie a 5,000-10,000 range. For the US, the nine major banks tracked by the Herald averaged an S&P 500 target slightly above **8,500** for end-2027, more than 14% above the Dec 24 close. JP Morgan still expects Korean EPS to grow 50% in 2027.",
             "The consensus is not a bear market but a lower ceiling: earnings are expected to grow while the multiple is squeezed by rates."),
        item(11, "Single stocks", "ai",
             "Stellantis and Nissan lead the week; Nebius lags; Anthropic closes at a record",
             "Among single stocks, Stellantis and Nissan Motor were among the week's best performers in Morningstar's US coverage, while Nebius was among the biggest decliners. On Dec 24, Microsoft rose 1.40% and led the Magnificent Seven, with Alphabet +1.21%, Apple +0.95%, Meta +0.91%, Nvidia +0.72% ($141.83), Amazon +0.35% and Tesla -0.13%. Anthropic rose more than 2% to its highest close since listing, and several cybersecurity ETFs hit record highs as concern over encryption standards persisted. Value stocks outperformed growth: value rose 1.88% for the week against 1.56% for growth.",
             "Money moved out of AI hardware and into autos, communications and energy this week — a rotation that kept the index up even as tech rose just 0.34%."),
        item(12, "Next week", "percent",
             "Four sessions left: FOMC minutes Dec 30, Chicago PMI, jobless claims, then New Year's Day",
             "US markets reopen Dec 28 for a four-session week and close Jan 1 for New Year's Day. The calendar: November goods trade balance plus retail and wholesale inventories on Dec 28; the S&P/Case-Shiller 20-city index for October and the FHFA house price index on Dec 29; the December Chicago PMI and the minutes of the Dec 8-9 FOMC meeting on **Dec 30**; jobless claims for the week of Dec 26 on Dec 31. The first week of 2027 brings the ISM manufacturing index and JOLTS on Jan 5, ADP on Jan 6 and the December jobs report on Jan 8, during CES 2027 in Las Vegas (Jan 6-9).",
             "The FOMC minutes are the only event that can move the 85% January-hike odds before the year ends; everything else is housekeeping."),
    ],
}
