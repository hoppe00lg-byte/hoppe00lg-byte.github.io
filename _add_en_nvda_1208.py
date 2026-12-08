#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 11:30 회차 — 인사이트 브리프 영문 독자 기사(Nvidia 10-Q 지연·한/대만/일/중 공급망).

영문 전용(lang=en, locales=["en"]) 기사 1편을 data/articles.json 맨 앞에 넣습니다.
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(ROOT, "data", "articles.json")

ID = "nvidia-10q-delay-130-87-december-9-supply-chain"

body = open(os.path.join(ROOT, "tools", "_body_nvda_1208.txt"), encoding="utf-8").read().strip()

entry = {
    "id": ID,
    "lang": "en",
    "locales": ["en"],
    "category": "ai",
    "title": "$130.87, $115.8 billion and December 9 — who carries Nvidia's unsigned 10-Q",
    "deck": (
        "Nvidia reported $115.8 billion for the quarter ended 25 October, then told the SEC on 4 December that an "
        "investigation had found material weaknesses in the controls behind those numbers. It has until 9 December to "
        "file the 10-Q that would explain them, and the bill for that gap is being counted in Seoul, Taipei, Tokyo and "
        "Beijing before Santa Clara."
    ),
    "date": "2026-12-08",
    "sample": False,
    "author": "Insight Brief Editorial",
    "authorRole": "AI & Tech Desk",
    "publishedAt": "2026-12-08T11:50:00+09:00",
    "readMinutes": 6,
    "tags": [
        "Nvidia 10-Q delay December 2026",
        "Nvidia material weakness internal controls",
        "SK hynix Samsung Electronics December 2026",
        "Korea semiconductor exports November 2026",
        "TSMC November revenue 2026",
        "Tokyo Electron Samsung sales 15.1%",
        "Tencent Alibaba ByteDance 2027 chip budget",
    ],
    "views": 0,
    "featured": False,
    "cover": {"label": "CHIPS FILE 03", "word": "10-Q"},
    "coverImage": "assets/img/articles/%s.jpg" % ID,
    "summary": [
        "Nvidia reported $115.8 billion of revenue for the quarter ended 25 October, up 103%, and guided the current "
        "quarter to $130 billion; on 4 December it told the SEC it could not file the Form 10-Q for that quarter and "
        "took a five-day extension that ends on 9 December, citing material weaknesses in internal control.",
        "The shares closed at $130.87 on 7 December, 13.1% below the 3 December close, and Korea's memory makers fell "
        "1.75% and 1.52% the same day after 5.02% and 6.28% falls on 4 December, even as November semiconductor exports "
        "reached $62.98 billion and 51.8% of all Korean exports.",
        "The same notice says Nvidia is re-evaluating shipments of controlled products in Taiwan, where TSMC's October "
        "revenue was a record NT$586.89 billion; Japanese chip equipment sales rose 48.2% to ¥1.89 trillion, and "
        "Tencent, Alibaba and ByteDance are moving part of their 2027 budgets to domestic chips.",
    ],
    "body": body,
    "sources": [
        {
            "name": "NVIDIA — Form 12b-25, notification of late filing for the quarter ended 25 October 2026 (US SEC EDGAR)",
            "date": "2026-12-04",
            "url": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm",
            "note": "2026-12-04 · board investigation commenced 8 November 2026; material weaknesses in ICFR (control environment, tone at the top, conflict-of-interest disclosure, hotline escalation); 2026 10-K management conclusion and PwC ICFR opinion no longer relied upon; no misstatement of previously issued statements; re-evaluating certain shipments of controlled products in Taiwan; five-day extension under Rule 12b-25(b); signed by CFO Colette M. Kress",
        },
        {
            "name": "NVIDIA — Financial results for the third quarter of fiscal 2027",
            "date": "2026-11-17",
            "url": "https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx",
            "note": "2026-11-17 · revenue $115.844 billion (+103% y/y, +20% q/q), data centre $107.6 billion (+110%), GAAP gross margin 74.8%; Q4 guide $130.0 billion ±3%, gross margin 71-72%; outlook assumes no data centre compute revenue from China",
        },
        {
            "name": "Reuters — Nvidia delays 10-Q, admits management failings as scrutiny over Huang mounts",
            "date": "2026-12-04",
            "url": "https://www.investing.com/news/stock-market-news/nvidia-likely-to-delay-its-quarterly-financial-report-semafor-reports-5067539",
            "note": "2026-12-04 · SEC 40-day deadline, five-day extension; shares -8% in the session, -3.5% after hours; Senate Banking hearing 3 December, House interview 1 December; re-evaluating Taiwan shipments of controlled products",
        },
        {
            "name": "Axios — Nvidia acknowledges material weaknesses in its internal control over financial reporting",
            "date": "2026-12-04",
            "url": "https://www.axios.com/2026/12/04/nvidia-jensen-huang-scandal-10q",
            "note": "2026-12-04 · CFO told a UBS conference on 1 December 'we do still expect, of course, to be on time'; company said it intends to file by the following Wednesday",
        },
        {
            "name": "CFO Dive — Nvidia discloses material weaknesses, delays 10-Q",
            "date": "2026-12-07",
            "url": "https://www.cfodive.com/news/nvidia-discloses-material-weaknesses-delays-10-q-Jensen-Huang/876614/",
            "note": "2026-12-07 · five calendar day extension under Rule 12b-25(b); last possible filing day 9 December 2026",
        },
        {
            "name": "Reuters — Nvidia's Huang to appear before US House Intelligence panel on December 10",
            "date": "2026-12-07",
            "url": "https://apac.entrepreneur.com/business-news/nvidias-huang-to-appear-before-us-house-intelligence-panel-on-december-10",
            "note": "2026-12-07 · classified hearing on 10 December; third congressional appearance since the relationship was acknowledged; House interview 1 December, Senate Banking hearing 3 December",
        },
        {
            "name": "Reuters — Asian shares extend slump as AI jitters weigh (8 December session)",
            "date": "2026-12-08",
            "url": "https://live.euronext.com/en/financial-news/asian-shares-extend-slump-ai-jitters-weigh-oil-aussie-dollar-fall",
            "note": "2026-12-08 · Nikkei 225 -1.37% early; Nvidia -5.7% overnight; Fed two-day meeting begins 8 December with the decision on 9 December; Nov CPI on 10 December",
        },
        {
            "name": "Intelwire — US market close brief, 7 December 2026",
            "date": "2026-12-07",
            "url": "https://intelwire.uk/",
            "note": "2026-12-07 · NVDA $130.87 (-5.72%), S&P 500 -1.02%, Nasdaq -1.49%, Philadelphia Semiconductor Index -3.96%; Bernstein cut Micron to market perform, target $760 from $1,300 (NAND peak within six months, conventional DRAM within twelve, HBM contracts roughly doubling); Goldman Sachs raised Micron to buy at $1,100; SanDisk -11.35%, Micron -6.73%",
        },
        {
            "name": "Economy Radar — Nvidia CEO to testify at classified House hearing Dec. 10",
            "date": "2026-12-04",
            "url": "https://economyradar.com/en/news/nvidia-jensen-huang-house-intelligence-hearing-dec-10-2026",
            "note": "2026-12-04 · shares fell 7.81% to $138.81 from a previous close of $150.57; traded as low as $136.51",
        },
        {
            "name": "Ministry of Trade, Industry and Resources (Korea) — Korea's exports soar 100.2% to record high in November",
            "date": "2026-12-01",
            "url": "https://english.motir.go.kr/eng/article/EATCLdfa319ada/2816/view",
            "note": "2026-12-01 · exports $121.64 billion (+100.2%), imports $73.03 billion, surplus $48.61 billion; semiconductors $62.98 billion (+264.9%) on HBM and eSSD demand; computers +410.3% to $7.13 billion; exports to China $30.62 billion (+154.3%), to the US $26.22 billion (+153.3%); January-November above $1 trillion; provisional",
        },
        {
            "name": "Yonhap — Seoul stocks close tad lower amid AI volatility",
            "date": "2026-12-07",
            "url": "https://en.yna.co.kr/view/AEN20261207006351320",
            "note": "2026-12-07 · KOSPI -17.61 points (-0.34%) to 5,223.94 after falling to 5,128.12; Samsung Electronics -1.75% to 185,500 won, SK hynix -1.52% to 1,234,000 won; foreigners net sold 586.3 billion won; LG Energy Solution -2.74%",
        },
        {
            "name": "Newsis — Samsung and SK hynix fall together on US AI weakness",
            "date": "2026-12-07",
            "url": "https://www.newsis.com/view/NISX20261207_0003898939",
            "note": "2026-12-07 · Samsung -1.75% and SK hynix -1.52% on 7 December after 5.02% and 6.28% falls on 4 December",
        },
        {
            "name": "Korea Times — Korean chipmakers deepen ties with Japanese suppliers",
            "date": "2026-12-07",
            "url": "https://www.koreatimes.co.kr/business/companies/20261207/korean-chipmakers-deepen-ties-with-japanese-suppliers",
            "note": "2026-12-07 · Tokyo Electron booked 368.1 billion yen of sales to Samsung in April 2025-March 2026, 15.1% of total revenue, Samsung its largest customer ahead of TSMC",
        },
        {
            "name": "J-Core Research (citing Nikkei Asia) — Japan semiconductor equipment sales rise 48.2% to ¥1.89tn in the third quarter",
            "date": "2026-11-27",
            "url": "https://jcoreresearch.com/en/news/2026-11-27-japan-semiconductor-equipment-sales-rise-48-2-percent-to-1-89tn-yen-in-the-third-quarter/",
            "note": "2026-11-27 · July-September 2026 sales of Japanese semiconductor manufacturing equipment 1.89 trillion yen, +48.2% y/y; Tokyo Electron reports continued requests for expedited delivery and additional purchases",
        },
        {
            "name": "Advantest — Q2 FY2026 results presentation",
            "date": "2026-10-28",
            "url": "https://www.advantest.com/document/en/investors/ir-library/result/JE_BIZ_261028_note.pdf",
            "note": "2026-10-28 · memory tester market of $2.5-3.0 billion for CY2026; SoC tester market about $11.5 billion; annual tester capacity already above 5,000 systems with a 10,000 target ahead of the original schedule",
        },
        {
            "name": "TIKR — TSMC fell 26% from its high; next week's November sales",
            "date": "2026-12-06",
            "url": "https://www.tikr.com/blog/tsmc-fell-26-from-its-high-next-weeks-november-sales-will-show-if-china-curbs-hurt",
            "note": "2026-12-06 · October revenue NT$586.9 billion (+59.7% y/y, +14.7% m/m), a record; fourth-quarter guidance $52.3-54.3 billion at NT$31.8; October covered about 35% of the midpoint; November sales expected around 10 December; TSMC suspended some advanced orders from Chinese designers",
        },
        {
            "name": "Taipei Times — Export orders increase to record high",
            "date": "2026-11-21",
            "url": "https://www.taipeitimes.com/News/biz/archives/2026/11/21/2003868104",
            "note": "2026-11-21 · October export orders a record $123.82 billion (+78.3%); ICT orders +107.2% to $46.77 billion, electronic products +89.8% to $53.91 billion",
        },
        {
            "name": "Reuters via SCMP — Tencent, Alibaba, ByteDance shift Nvidia budgets to domestic chips after US curbs",
            "date": "2026-12-02",
            "url": "https://www.scmp.com/tech/big-tech/article/3376564/tencent-alibaba-bytedance-shift-nvidia-budgets-domestic-chips-after-us-curbs-sources",
            "note": "2026-12-02 · Commerce Department tightened restrictions in November on remote access to cutting-edge Nvidia computing at overseas data centres; Tencent had planned at least 30 billion yuan ($4.2 billion) on Nvidia chips for 2027 and may move as much as half; Alibaba toward T-Head, ByteDance toward its own chips, Huawei and Cambricon; sources, companies declined to comment",
        },
        {
            "name": "Chosun English — China's AI ambitions waver as US blocks Nvidia chips",
            "date": "2026-12-03",
            "url": "https://www.chosun.com/english/industry-en/2026/12/03/II5R5YSFNVHTNIAGGWEWIVBS3Y/",
            "note": "2026-12-03 · EpochAI: Nvidia cumulative AI chip sales 13.4 million units through the second quarter; Huawei 1.82 million, Cambricon 230,000; Chris Miller (Tufts) in the New York Times on 1 December: Huawei's output next year may equal about 4% of Nvidia's compute; Commerce rule of 16 November 2026",
        },
    ],
    "factCheck": {
        "title": "Fact check & sources",
        "note": (
            "Every price, figure and date is taken from the filing, release or report named beside it in the text: Nvidia's "
            "Form 12b-25 of 4 December 2026 and its 17 November results release, Reuters, Axios, CFO Dive and Intelwire for "
            "the filing, the 7 December close and the analyst notes, Korea's Ministry of Trade, Industry and Resources for "
            "November exports, Yonhap and Newsis for the 7 December Seoul session, TSMC's monthly revenue as reported for "
            "October, Taiwan's Ministry of Finance and Ministry of Economic Affairs for export orders, the Semiconductor "
            "Equipment Association of Japan figures as reported by Nikkei Asia, Tokyo Electron's fiscal 2026 report for "
            "regional sales and Korea Times for the Samsung share of revenue, Advantest for tester capacity, and Reuters "
            "reports of 2 December for Chinese budgets. Two figures are Insight Brief arithmetic and are marked as such: the "
            "13.1% two-session decline in Nvidia shares, obtained from the $150.57 close on 3 December and the $130.87 close "
            "on 7 December, and the 51.8% semiconductor share of Korean exports, obtained from $62.98 billion of $121.64 "
            "billion. Nothing in the 4 December notice states that a customer cancelled an order, and no supplier cited here "
            "has disclosed one; the relationship between the governance findings and export-control diversion is the "
            "company's stated area of review, not a finding. Nvidia had not filed the 10-Q when this article was published. "
            "The 2 December report on Chinese budgets is based on four people familiar with the matter; the companies did "
            "not comment."
        ),
    },
    "disclaimer": (
        "This article is built from regulatory filings, government trade releases and market reports, all as dated in the "
        "text. Share prices are closing levels for the sessions named and move continuously. Nvidia's Form 10-Q for the "
        "quarter ended 25 October 2026 had not been filed when this was published, and the material weaknesses described "
        "in its 4 December notice are the company's own, not an adjudicated finding of misconduct."
    ),
}

arts = json.load(open(ART, encoding="utf-8"))
arts = [a for a in arts if a.get("id") != ID]
arts.insert(0, entry)
json.dump(arts, open(ART, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("inserted", ID, "total articles", len(arts))
