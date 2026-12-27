# -*- coding: utf-8 -*-
"""2026-12-27 Industry Daily 12 — English cards."""


def item(n, cat, kind, title, body, take):
    return {"n": n, "cat": cat, "kind": kind, "title": title, "body": body, "take": take}


en = {
    "aria": "Industry Daily 12 for December 27, 2026",
    "title": "S&P 500 ends 2026 up 8.55% with the Santa window open and a chip deadline at midnight Jan 1 — Industry Daily 12 for Dec 27",
    "subtitle": (
        "Sunday, Dec 27: all four markets are shut. The last trades were Dec 24 for Korea, the US and Hong Kong and "
        "Dec 25 for Japan and China, so the indicator strip carries the same prints as Saturday and the changes are "
        "weekly, against the Dec 18 close. The S&P 500 sits at 7,430.93, up 8.55% in 2026 and 4.96% below its Oct 6 "
        "record, with four US sessions left. The Export Controls Modernization Act passed Congress 331-0 on Dec 21 "
        "and President Trump said on Dec 24 he would sign it, but as of Dec 26 there was no signing record and the "
        "deadline is Jan 1. China reports January-November industrial profits of 14.8% growth on Sunday, and the "
        "Fed's December minutes land Dec 30 at 2 p.m. ET."
    ),
    "dateLabel": "Sat 27/12 (Sun)",
    "badges": ["All industries", "Sunday — markets closed", "2026 review · chip bill"],
    "indicators": [
        {"label": "S&P 500", "value": "7,430.93", "delta": "+1.78%", "sub": "Dec 24 close · week"},
        {"label": "Nasdaq", "value": "25,187.15", "delta": "+1.2%", "sub": "Dec 24 close · week"},
        {"label": "10Y Treasury", "value": "5.03%", "delta": "+6bp", "sub": "Dec 24 close · week"},
        {"label": "Dollar index", "value": "106.06", "delta": "-0.25%", "sub": "Dec 24 close · week"},
        {"label": "WTI", "value": "80.93", "delta": "-0.4%", "sub": "Feb contract, Dec 24 · week"},
    ],
    "stripNote": [
        "Compiled at 13:30 KST on Sunday, Dec 27 — it is Sunday, so all four markets are closed. The last sessions were Dec 24 (Thursday) for Korea, the US and Hong Kong and Dec 25 (Friday) for Japan and China, so the strip carries the same closes as the Dec 26 issue; changes are weekly, against the Dec 18 close. The next session is Monday, Dec 28",
        "The won's 1,335.40 is the Dec 24 onshore close (15:30 KST), down 2.70 won on the week; Dubai crude is the Opinet Dec 23 posting of $84.51 (weekly average $84.10). Korea trades Dec 28-30, closes Dec 31 and reopens at 10:00 KST on Jan 4 (last day to buy for dividends Dec 28, ex-dividend Dec 29); Japan trades Dec 28-30, rings the Omisoka bell Dec 30 and reopens Jan 4; China's last session is Dec 31, closed Jan 1-3, reopens Jan 4; the US trades Dec 28-31 and is closed Jan 1",
    ],
    "flowLabel": "Today's thread",
    "flow": (
        "Sunday, Dec 27, 13:30 KST: every market is shut, and this issue reads the last week of 2026 before it starts. "
        "**The S&P 500 is up 8.55% for the year at 7,430.93**, still 4.96% below its Oct 6 record, while the "
        "Philadelphia semiconductor index fell 4.43% last week. **The export-control bill Trump said he would sign "
        "has a Jan 1 deadline** and no signing record as of Dec 26, and Beijing has promised 'resolute countermeasures' "
        "with a rare-earth pause due to lapse in January. China's January-November industrial profits rose 14.8%, but "
        "electronics (+103.1%) and autos (-28.5%) moved in opposite directions, and the Fed minutes on Dec 30 at "
        "2 p.m. ET (04:00 KST Dec 31) will show how divided the committee is on two more hikes in 2027. Four US "
        "sessions from Dec 28 close the year, with the December jobs report due Jan 8."
    ),
    "side": [
        "Data: Dec 24 closes (Korea, US, Hong Kong) and Dec 25 closes (Japan, China) — KRX, Seoul FX market, New York (incl. 10-year Treasury, dollar index), Tokyo and Shanghai bourses, ICE/NYMEX, Korea Petroleum Association Opinet (Dubai, Dec 23)",
        "Compiled at 13:30 KST on Sunday, Dec 27. All markets are closed; the strip carries the same prints as the Dec 26 issue and weekly changes are measured from the Dec 18 close",
        "Sources: NYSE/Nasdaq, US Treasury, Federal Reserve, BEA, Census Bureau, DOL, Morningstar, CNBC, Reuters, Bloomberg, AP, The Wall Street Journal, Coinbase, Deribit, Farside Investors, KRX, Bank of Korea, Yonhap, Nikkei, Statistics Bureau of Japan, MOF, Xinhua, National Bureau of Statistics of China, MOFCOM, MIIT",
        "Next week: Dec 28 US wholesale inventories, Dallas Fed, 2y/5y auctions · Dec 29 Case-Shiller, 7y auction · Dec 30 Chicago PMI, EIA crude, FOMC minutes (2 p.m. ET) · Dec 31 jobless claims, full session, bond market early close · Jan 1 closed · Jan 4 reopen · Jan 5 ISM · Jan 8 December jobs report · Jan 6-9 CES 2027",
    ],
    "items": [
        item(1, "Equities", "bar",
             "S&P 500 ends the year up 8.55% at 7,430.93 — a turbulent 2026 with four sessions left",
             "The S&P 500 closed at **7,430.93** on Dec 24, up **8.55% in 2026** from 6,845.50 and **4.96% below its Oct 6 record close of 7,818.93**. Reuters calls it a turbulent year: a steep fourth-quarter slide driven by worries about the AI trade gave way to a 7% rebound in the past week. The Dow sits at 50,539.15 (+1.95% on the week), the Nasdaq at 25,187.15 (+1.2%) and the Russell 2000 at 2,701.40. Four US sessions remain, beginning Monday, Dec 28.",
             "An 8.55% year built on a 7% week shows how much of 2026 was decided in a handful of sessions — and how much now rests on the AI trade holding."),
        item(2, "Seasonals", "percent",
             "The Santa Claus rally window is open through Jan 5 — and the index already has a 7% week",
             "CNBC notes the seasonal stretch in which the S&P 500 typically climbs **1.6%** runs from Thursday, Dec 24 to Tuesday, Jan 5. But the market had already rallied 7% in the past seven sessions, prompting Gabelli's Justin Bergner to say the Santa rally 'could have been pulled forward.' As of Dec 23 the S&P 500 and Nasdaq were more than 7% higher for the year and the Dow more than 4%. Trading volumes are expected to stay thin through New Year's Eve.",
             "A rally pulled forward is still a rally, but with the gain already booked the window is now a test of whether buyers show up on thin volume."),
        item(3, "Fed", "finance",
             "Fed minutes land Dec 30 at 2 p.m. ET — the last clue on 2027 hikes before the Jan 26-27 meeting",
             "The Fed raised its target range by a quarter point to **4.00%–4.25%** on Dec 8-9 in a unanimous 12-0 vote, and its median projection for the end of 2027 jumped to **4.6%** from 4.1% in September. Minutes are due **Wednesday, Dec 30 at 2 p.m. ET** (04:00 KST Dec 31). November PCE inflation ran at **3.8%** headline and **3.4%** core, and LSEG data show markets pricing at least two more quarter-point hikes in 2027, including one at the **Jan 26-27** meeting. Reuters says investors will read the minutes for how divided the committee is under Chair Kevin Warsh.",
             "The dot plot said two hikes in 2027; the minutes will show whether the committee is as eager to get there as the median voter."),
        item(4, "Export controls", "chip",
             "The chip bill is still unsigned: Congress shows 'Presented to President' and the deadline is Jan 1",
             "The Export Controls Modernization Act (S.6088) passed the Senate by unanimous consent on Dec 20 and the House **331-0** on Dec 21, and was presented to the President the same day. Trump told NBC on Dec 24: 'I think it's a bill that can cause lots of problems but I'm going to sign it.' As of Dec 26, Congress.gov still listed 'Presented to President' with no signing record, and the 10-day clock excluding Sundays runs out **Jan 1, 2027**. The package includes the AI Overwatch Act, the Chip Security Act and the MATCH Act, which sets a 150-day deadline to bring allies into line and allows a 90-day national-security waiver.",
             "A signature is the market's base case; the trade now is in what Commerce writes in the 90-day equipment list that follows."),
        item(5, "China", "trade",
             "Beijing promises 'resolute countermeasures' — and its rare-earth pause lapses in January",
             "China's Commerce Ministry said on Dec 25 that it firmly opposes the export-control bill and will 'resolutely take countermeasures' if it is implemented, and the Foreign Ministry urged Washington to stop turning trade and technology into weapons. US officials say the six-month truce extension to **July 10, 2027** covers trade only, not export controls, and the SCMP reported the talks nearly collapsed. China's October pause on rare-earth export controls, one likely lever, is due to lapse in **January**.",
             "The market priced a trade truce on Dec 23; what it has not priced is a rare-earth response timed to the chip bill's signing."),
        item(6, "Chips", "chip",
             "Chips fell 4.43% in a week the S&P rose 1.78% — the AI trade is now a stock-picker's market",
             "The Philadelphia Semiconductor Index closed at **9,743.25** on Dec 24, down 0.90% on the day and **4.43% for the week**, while the S&P 500 gained 1.78%. Morningstar's sector tally shows communication services (+4.12%) and energy (+3.9%) led the week, with technology at just +0.34%. After Trump's signing comments on Dec 24, Micron and AMD turned negative and Nvidia ended only slightly higher, according to Yonhap; SK Hynix's ADR fell 2.40%. Manulife's Matthew Miskin said: 'In what should be a sleepy week for markets, the AI trade is 24-7.'",
             "The index can rise without chips only while the rest of the market keeps absorbing what semiconductors give back."),
        item(7, "Oil", "oil",
             "Oil ends the week flat and waits for Riyadh: WTI $80.93, Brent $90.80",
             "WTI for February settled at **$80.93** on Dec 24 (-0.44%, -0.4% on the week) and Brent at **$90.80** (+0.17%, +0.9% on the week). Crude has not traded since, so the first price reaction to the **Dec 26 Houthi missile** whose intercepted debris fell on Riyadh comes at the Asian open on Dec 28. Saudi Civil Defense said two women, one Egyptian and one Syrian, were killed and 24 people injured; the Houthis said they struck two power stations in the capital, the first reported deaths in Riyadh from such attacks since October. Brent is up about 48% in 2026.",
             "With crude shut since Dec 24, a deadly strike on Riyadh adds a geopolitical premium the market has not yet been allowed to price."),
        item(8, "Crypto", "crypto",
             "Bitcoin touched $50,681 on Christmas and was back at $49,277 by Saturday",
             "Bitcoin rose above **$50,000** on Christmas Day, reaching **$50,681.33** on Coinbase early Dec 25, its highest since Dec 9, then slipped to **$49,276.99** by 10:03 a.m. ET on Dec 26, 2.8% below the holiday high. A roughly **$9.2 billion** Deribit options expiry on Dec 25 settled at $49,697.15, up from $47,772.01 the day before. US spot bitcoin ETFs took in a net **$281.7 million** on Dec 24 — Fidelity's FBTC $140.8 million, BlackRock's IBIT $135.7 million — yet the Dec 21-24 week totaled just $7.6 million. Bitcoin is still about 61% below its October 2025 peak of $126,296.",
             "$50,000 remains the ceiling: one strong ETF day carried the whole holiday week, a sign the rally is still fragile."),
        item(9, "Dollar & gold", "finance",
             "Gold $3,646.70 and the dollar index at 106.06, with the 10-year yield above 5%",
             "Gold futures rose 0.78% on Dec 24 to **$3,646.70** an ounce and the dollar index closed at **106.06**, down 0.25% on the week. The 10-year Treasury yield finished the shortened session at **5.03%** (2-year 4.85%, 30-year 5.43%), leaving a wide cushion for the greenback while the Fed is still hiking. The dollar has been supported by expectations of further tightening — markets see about an 85% chance of a January hike — and by the rate gap with Japan, where the 10-year yields 2.72%.",
             "A 10-year above 5% and gold near $3,650 say the same thing: investors want an inflation hedge, not a risk hedge."),
        item(10, "Housing & labor", "property",
             "New home sales fell 11.1% in November — the next jobs report is Jan 8",
             "November new home sales ran at **562,000** annualized, down **11.1%** from October, and durable goods orders fell 1.6% on Dec 23. Initial jobless claims for the week to Dec 12 were **181,000**, while November payrolls slipped by 6,000 with unemployment at 4.0% and average hourly earnings up 3.0% from a year earlier. Next week brings the October FHFA house price index and Case-Shiller gauge on Dec 29 and the December Chicago PMI on Dec 30; the December jobs report is due **Jan 8**.",
             "A soft housing tape and flat payrolls are the one argument against the January hike the market has already priced."),
        item(11, "Week ahead", "policy",
             "The last week: FOMC minutes, note auctions, a full New Year's Eve session — then Jan 4",
             "Monday, Dec 28 brings November wholesale inventories, the Dallas Fed index and 2-year and 5-year note auctions; Tuesday brings the FHFA and Case-Shiller home price gauges and a 7-year auction. Wednesday, Dec 30 is the big day: Chicago PMI at 9:45 a.m., EIA crude inventories and **FOMC minutes at 2 p.m. ET**. Thursday, Dec 31 is a full session for NYSE and Nasdaq — the last day of the year and of tax-loss harvesting — with jobless claims at 8:30 a.m. and bonds closing early at 2 p.m. US markets are closed **Jan 1** and reopen **Jan 4**; London stays shut on Dec 28 for the Boxing Day substitute holiday.",
             "Five data points and a minutes release sit between here and 2027, and four of them land on one Wednesday and Thursday."),
        item(12, "2027 outlook", "ai",
             "January is the real test: Q4 earnings, a jobs report on Jan 8, and CES 2027",
             "Reuters reports that earnings season begins in the middle of January and will address whether corporate profit growth slows in 2027, with the sustainability of AI data-centre spending the question behind it. January brings fresh employment and inflation data before the Jan 26-27 FOMC meeting, then ISM manufacturing on Jan 5, the December jobs report on Jan 8 and **CES 2027** in Las Vegas on Jan 6-9, where physical AI is a headline theme. Art Hogan of B. Riley Wealth warned investors may decide 'we've done a pretty efficient job of pricing in some bad news.'",
             "The Santa rally is a four-day trade; January's earnings and jobs data decide whether the AI trade deserves its 2026 multiple."),
    ],
}
