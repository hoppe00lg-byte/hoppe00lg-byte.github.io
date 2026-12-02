#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「전체 산업 데일리 12선」 2026-12-02 — en·zh·ja 판을 직접 씁니다.
   각 언어판은 번역이 아니라 그 시장 독자가 보는 지표·산업으로 다시 씁니다."""
import json, hashlib, os

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "industry-daily-12-20261202"

en_body = """US stocks rose for a third straight session on December 1 even as the 10-year Treasury yield closed back above 5%. The S&P 500 added 0.81% to 7,404.20 and the Nasdaq 1.31% to 24,800.05, while Brent jumped 4.8% after three tankers struck mines near the Strait of Hormuz. Nvidia's finance chief used the same day to argue that AI capital spending has not peaked. This page collects the twelve numbers that frame the morning of December 2.

:::cardnews 2026-12-02

## A rally priced in a more expensive dollar

The S&P 500 closed at 7,404.20, its first three-day winning streak since before Halloween, and the Nasdaq at 24,800.05. The Dow added 111.60 points to 50,935.33 and the Russell 2000 rose 0.54% to 2,766.06. What makes the move unusual is that it happened while the 10-year yield rose 13 basis points to 5.056%, the first close above 5% since November 19, and the 30-year climbed to 5.412%. Normally higher long rates pull equity multiples down. This time the AI complex pulled the buying: Nvidia and its supply chain rose, and the VIX fell 12.3% to 19.26.

The reason is the data. November ISM manufacturing came in at 55.4 against a 55.0 consensus, and October job openings rose to 7.739 million, above the 7.40 million forecast and the highest since May 2024. Strong growth with sticky inflation is a hiking story: futures now put a December Fed move at about 95%. The dollar index rose 0.32% to 104.73, the euro fell to 1.0852 dollars, its weakest since April 2025, and the yen closed at 160.75-85, the lowest since the July 31 joint intervention.

| Asset | Close (Dec 1) | Move | Driver |
| --- | --- | --- | --- |
| S&P 500 | 7,404.20 | +0.81% | AI complex, strong data |
| Nasdaq | 24,800.05 | +1.31% | Semis, software |
| US 10-year | 5.056% | +13bp | ISM, JOLTS, oil |
| Brent (Feb) | 94.79 dollars | +4.8% | Hormuz mines |
| Dollar index | 104.73 | +0.32% | Rate differentials |

> "There's really no data that is showing that" AI capex peaks in 2027 or 2028. — Colette Kress, Nvidia CFO and interim CEO, UBS technology conference, December 1, 2026

## Oil is the inflation channel again

Brent for February settled 4.8% higher at 94.79 dollars a barrel and WTI rose 4.9% to 86.41 after Reuters reported that three tankers leaving the Strait of Hormuz hit mines and caught fire. This is the kind of supply event that moves headline inflation within weeks, and it arrives at the worst moment for a Fed trying to convince the market it is done. Coal, freight and jet fuel contracts reset on this number, and so does the December inflation print that the January FOMC will read.

## The AI build-out is now a credit story

Nvidia's CFO said cloud customers hold more than 2.5 trillion dollars of agreements to execute over the next couple of years, up from about 2 trillion, and that hyperscalers have grown for six straight quarters. Data-centre revenue reached 107.6 billion dollars in the October quarter, up 110% from a year earlier. But the same briefing disclosed the constraint: commitments to neoclouds fell to 32 billion dollars from 36 billion three months earlier, as higher capital costs force those operators to slow expansion. Gross guarantees stand at 118 billion, including a 105 billion credit line behind an OpenAI-leased campus in Texas, and total forward commitments across supply, leases, equity and capex reached 518 billion.

That is the number to watch rather than any benchmark. The demand story is intact; the financing story is where a wobble would start. Higher-for-longer rates raise the cost of every gigawatt under construction, and the operators least able to fund themselves are the ones the guarantees touch.

## Trade: the tariff moves to machinery

USTR published on December 1 the proposed duties behind its November 25 finding that 14 economies maintain structural excess capacity. China faces up to 20% on most goods, rising to 40% if talks fail; Vietnam 35%, India 25%, Singapore 20%, and Korea, Japan, Taiwan, Switzerland and the EU 15%. The carve-out matters more than the headline: goods already covered by Section 232 — steel, aluminium, copper, passenger vehicles and parts, semiconductors — are excluded from the second layer. The exposure therefore sits in machinery, batteries, solar, chemicals, textiles and electronics that are not yet Section 232 derivatives. None of this is final; tariffs take effect only after a final notice.

## Two deaths and one succession

Warren Buffett died on December 1 at 96, Berkshire Hathaway said. He had given away at least 66 billion dollars of stock and left instructions for his three children to distribute his remaining shares. Greg Abel, chief executive since September, wrote the company's tribute, and Howard Buffett chairs the board. For markets the question is not the succession, which was settled, but whether the conglomerate's discipline survives the loss of the person who wrote it down. Berkshire's operating businesses — insurance, rail, energy — are the part that pays the dividend either way.

## Checked and not checked

Index closes, yields and the dollar index come from the December 1 US close as reported by AP, CNBC and the Yahoo/FRED series; small differences between providers exist because FRED posts official Treasury closes the following morning. The Brent figure is the ICE February contract settlement, not the front-month WTI price, and the two should not be averaged. ISM and JOLTS figures are the December 1 releases. Nvidia's numbers are from its October-quarter disclosure of November 17 and the December 1 conference remarks, which are statements by the company, not audited figures. Section 301 rates are proposals. Bitcoin and Ether prices are the site's CoinGecko snapshot for December 1 and move continuously."""

zh_body = """12月1日A股缩量收跌：上证指数报3,653.22点跌0.58%，创业板指跌2.88%，两市成交降至1.90万亿元。同一天，11月制造业PMI公布为49.4%，连续两个月低于荣枯线；商务部把稀土等出口管制的暂停期延至2027年1月10日；比亚迪11月新能源销量首次突破50万辆。这一页用12个数字，把12月2日早晨的产业面梳理一遍。

:::cardnews 2026-12-02

## 缩量下跌，离49.4有多远

12月1日四大股指集体收跌。上证指数3,653.22点跌0.58%，深证成指11,001.46点跌1.37%，创业板指2,469.09点跌2.88%，科创综指跌2.74%。沪深两市成交1.90万亿元，比上一交易日缩量4,242亿元，全市场逾3,900只个股下跌，涨停72只。房地产、稀土永磁、MLCC概念涨幅居前，影视院线、云游戏走低。

把指数和PMI放在一起看，逻辑更清楚。11月制造业PMI为49.4%，比上月升0.1个百分点，但连续两个月低于50：生产指数50.5%回到扩张区间，新订单49.4%持平，新出口订单48.9%，从业人员指数48.3%。高技术制造业PMI 50.9%，已连续22个月扩张；高耗能行业47.5%。价格指数明显回落，主要原材料购进价格49.5%、出厂价格46.3%，分别比上月降7.3和5.4个百分点。

| 指标 | 11月 | 变化 | 含义 |
| --- | --- | --- | --- |
| 制造业PMI | 49.4% | +0.1pct | 连续两月低于50 |
| 生产指数 | 50.5% | +0.7pct | 回到扩张 |
| 新订单 | 49.4% | 持平 | 内需仍弱 |
| 新出口订单 | 48.9% | 连续两月<50 | 外需承压 |
| 高技术制造业 | 50.9% | 22个月扩张 | 结构性亮点 |

> “11月份制造业PMI上升，止住了10月的回落势头，景气水平略有回升，但仍处于收缩区间。” —— 余金艳，北京第二外国语学院区域国别学院院长，2026年12月1日

## 政策的两头：稀土窗口与房地产

11月9日商务部、海关总署第58号公告把2025年第55至58号及第61、62号公告的管制措施继续暂停至2027年1月10日；11月24日第59号公告把镓、锗、锑对美出口的“原则上不予许可”暂停至2027年1月27日。暂停不等于取消：许可清单、法律依据和管制权限全部保留，对美出口仍须逐笔申请。留给出口企业的定价窗口只剩五周。

房地产则在另一端。12月1日房地产板块领涨，万科A涨停并获主力净流入3.52亿元；11月建筑业商务活动指数49.5%，比上月升1.5个百分点，业务活动预期54.2%。但服务业中的零售与房地产仍在收缩区间。政策预期先动，销售数据还没动，12月的成交与开工才是验证点。

## 火车头换成了海外

比亚迪11月新能源汽车销量500,170辆，同比增4.16%，今年首次突破50万辆；其中纯电322,520辆同比增35.78%，连续四个月创高；插混170,567辆同比降28.15%。出口172,834辆同比增31.00%，国内327,336辆同比降6.01%——连续19个月同比下降，但降幅是最小的一次。1至11月累计出口1,685,988辆，同比增84.68%；国内累计降25.49%。

新势力同样靠年末冲量：小鹏交付60,041辆同比增63.47%，连续两个月创高；零跑111,823辆，月交付首破11万，连续八个月刷新纪录；理想45,250辆，环比增逾55%；蔚来34,323辆，其中萤火虫品牌10,430辆首次破万。

## 成本表要重算：退税与关税

财政部、税务总局2026年第2号公告规定：光伏等产品自2026年4月1日起取消增值税出口退税；电池产品在2026年4月1日至12月31日退税率由9%降至6%，2027年1月1日起取消。适用税率以报关单上的出口日期为准，所以12月31日前后出运的同一批电池，报价差的就是这6个百分点。

外部则相反方向加码：美国贸易代表办公室11月25日认定14个经济体存在“结构性超额产能”，12月1日公布拟加征税率。中国多数商品最高20%，附件A商品10%，磋商不足则升至40%；越南35%、印度25%、日韩与欧盟15%。已受232条款约束的钢铝、汽车、半导体不叠加。清单要按HS编码逐条核对，不能用商品名判断。

## 核对与未确认

行情为2026年12月1日收盘，上证、深证、创业板数据与新华网、第一财经、每经一致；成交额口径为沪深两市1.90万亿元（含北交所约1.92万亿元）。PMI为国家统计局11月30日发布。稀土与镓锗锑的暂停期限以商务部第58号、第59号公告原文为准，暂停期结束后的安排尚未公布。比亚迪销量按公司公告的含商用车口径500,170辆，若只算乘用车为493,087辆，媒体两种写法都有。出口退税按财政部2026年第2号公告附件清单执行，具体HS编码须逐条核对。301条款税率为提案，最终税率与生效日未定。"""

ja_body = """12月1日の東京市場は日経平均が285円高の60,355円と4日続伸し、TOPIXも0.68%上げた。同じ日、円は1ドル=160円台後半まで売られ7月末以来の安値をつけ、新発10年債利回りは2.655%へ上昇した。ブレントはホルムズ海峡の機雷報道で4.8%高の94.79ドル。株高・円安・金利高・原油高が同時に進む、輸入国にとって息苦しい組み合わせを12の数字で整理する。

:::cardnews 2026-12-02

## 株高と円安が同じ日に進む

日経平均は前日比285円10銭（0.47%）高の60,355円85銭で4日続伸した。TOPIXは26.35ポイント高の3,905.01。上げを主導したのはソフトバンクG（3,300円、+211円）で、1銘柄で日経平均を約170円押し上げた。イビデン+545円、TDK+127円、東京エレクトロン+124円、アドバンテスト+230円、キオクシアHD+251円と半導体関連が続いた。半面、ファーストリテイリングは1銘柄で約149円押し下げ、小売・ゲーム関連も売られた。

需給も特殊だ。3月期決算企業の中間配当の再投資に伴う買いが入り、海外投機筋が日経平均先物を断続的に買った。前日までの3営業日で3,000円超上げた後の続伸であり、現物の商いは薄い。AI関連が上げ、物価高に弱い小売が下げるという、業種の明暗がそのまま指数に反映されている。

| 指標 | 12月1日 | 変化 | 補足 |
| --- | --- | --- | --- |
| 日経平均 | 60,355.85円 | +285.10円 | 4日続伸 |
| TOPIX | 3,905.01 | +0.68% | 26.35pt高 |
| ドル円 | 160.75〜85銭 | 1円20銭の円安 | 7/31以来の安値 |
| 新発10年債 | 2.655% | +1.5bp | 債券先物は3日続落 |
| ブレント(2月限) | 94.79ドル | +4.8% | ホルムズの機雷 |

> 「次回会合を含め、毎回の決定会合において、経済・物価・金融情勢をしっかりと分析し、適切に政策を判断していく」 — 植田和男・日銀総裁、2026年11月30日

## 12月会合までの3つの数字

1つ目は金利だ。新発10年物国債利回りは2.655%に上がり、債券先物は3日続落した。植田総裁の発言を市場は12月17〜18日会合での利上げ予告と受け止め、日銀はこれまで6回利上げしている。中立金利の推計レンジは1.1〜2.5%で、総裁は「手探りで判断する」と述べた。2つ目は円だ。1日のNY市場で160円75〜85銭、一時160円90銭と7月31日の協調介入以来の安値をつけた。3つ目は物価で、総裁は年度末にかけて消費者物価が3%を超える可能性に触れた。

企業側の数字も裏づける。7〜9月期の法人企業統計（ソフトウェア含む全産業）で設備投資は前年同期比5.4%増と、前回の1.6%増から伸びが拡大した。10月の完全失業率は2.4%、有効求人倍率1.19倍で雇用は底堅い。投資が伸び、人手が足りず、賃金が上がる——日銀が利上げを続けられる条件は整っている。

## 自動車と半導体、明暗

11月の国内新車販売は前年同月比4%減の35万6,247台で2カ月連続マイナス。登録車は3%減の22万8,551台で8カ月ぶりに前年割れ、軽は5%減の12万7,696台。トヨタは10%減の11万943台で、小型乗用車が22%減と全体を押し下げた。三菱自17%減、ホンダ9%減。一方ダイハツは5%増の4万6,571台で、軽では2カ月連続でスズキを上回った。

半導体は逆だ。SIAによると2026年7〜9月の世界半導体売上高は5,177億ドルで前四半期比24.1%増。キオクシアは11月25日、低遅延フラッシュ「XL-FLASH」第3世代の試作品を発表し、平均読み出しレイテンシ3マイクロ秒、ビット密度は第2世代比で約70%向上とした。機能評価用サンプルは2027年3月出荷予定で、量産仕様はまだ示されていない。

## 中国49.4と米301条

中国の11月製造業PMIは49.4で、前月から0.1ポイント改善したものの2カ月連続で50を下回った。新規受注49.4、輸出向け新規受注48.9、従業員指数48.3。非製造業は49.7で横ばい、総合は50.0。日本の工作機械・電子部品の受注は中国の新規受注に数カ月遅れて現れるため、12月から1月の受注統計で確認したい。

米国は11月25日に14の経済圏の構造的過剰生産を301条違反と認定し、12月1日に税率案を公表した。日本は最大15%（MFNと既存301条を含む）、交渉が不調なら20%へ。中国は最大20%、決裂なら40%、ベトナム35%、インド25%。232条対象の鉄鋼・アルミ・自動車・半導体は二重課税から外れるため、残るリスクは機械・電子部品・電池・太陽光に集まる。

## 確認したこと・できなかったこと

株価・為替は12月1日終値（日本経済新聞、日本銀行外国為替市況）、金利は12月1日の新発10年物国債利回り。SIＡの5,177億ドルは7〜9月の販売額で、11月単月の数字ではない。キオクシアの3マイクロ秒は試作品の読み出しレイテンシで、SSD製品の速度ではない。米301条の税率は提案であり、最終公示前に変わり得る。日銀の12月利上げは市場の見方であって決定ではない。中国PMIの項目別数値は国家統計局と各社報道で一致している。"""

doc = {
    "articleId": AID,
    "lang": "ko",
    "sourceHash": hashlib.sha1((json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))[0]["title"] + "\n" + json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))[0]["body"]).encode()).hexdigest()[:12],
    "generatedAt": "2026-12-02T11:25:00+09:00",
    "note": "네 국가판은 서로 다른 12개 기사를 씁니다. 카드뉴스 데이터는 data/cardnews/2026-12-02.json.",
    "en": {
        "title": "A 1.2 trillion dollar export month and a 5.06% ten-year — twelve industry stories, Dec 2",
        "deck": "US stocks rose a third day even as the 10-year closed at 5.056% and December hike odds hit 95%. Brent jumped 4.8% to 94.79 dollars after tankers struck mines near Hormuz, and USTR put numbers on its overcapacity tariffs for 14 economies.",
        "summary": [
            "The S&P 500 rose 0.81% to 7,404.20 and the Nasdaq 1.31% to 24,800.05, while the 10-year Treasury closed at 5.056% and futures priced a December Fed hike at 95%.",
            "Brent for February settled 4.8% higher at 94.79 dollars and WTI at 86.41 after three tankers hit mines near the Strait of Hormuz; ISM came in at 55.4 and JOLTS at 7.739 million.",
            "Nvidia says cloud customers hold 2.5 trillion dollars of agreements, but cut neocloud commitments to 32 billion. USTR's Section 301 proposal covers 14 economies; Section 232 goods are carved out.",
        ],
        "tags": ["US markets", "10-year Treasury", "Brent crude", "Hormuz", "AI capex", "Nvidia", "Section 301", "Warren Buffett", "ISM", "industry daily"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261202.en.jpg",
        "readMinutes": 8,
        "author": "Insight Brief Editorial Desk",
        "authorRole": "Industry & Policy",
        "body": en_body,
        "disclaimer": "This article collects data published up to the morning of December 2, 2026 in Korea time. Section 301 tariff rates are proposals, and index levels can be revised by the provider.",
        "factCheck": {
            "title": "Fact check & sources",
            "note": "Index and yield figures are the December 1 US close as reported by AP and CNBC; FRED posts the official Treasury close the following morning and may differ by a basis point. Brent is the ICE February contract settlement; WTI is the front-month NYMEX price, and the two are not averaged. ISM and JOLTS are the December 1 releases. Nvidia's revenue and commitment figures come from its October-quarter update of November 17 and the December 1 UBS conference; they are company statements, not audited numbers. Section 301 rates are proposals published December 1 following determinations of November 25, with no effective date. Bitcoin and Ether prices are a CoinGecko snapshot taken December 1 and move continuously.",
            "sources": [
                {"name": "Markets", "note": "AP final close 2026-12-01 / CNBC 2026-12-01 / Yahoo Finance and FRED series"},
                {"name": "Data", "note": "ISM November manufacturing / BLS JOLTS October, both released 2026-12-01"},
                {"name": "Energy", "note": "Reuters report on Hormuz mines 2026-12-01 / ICE Brent February and NYMEX WTI settlements"},
                {"name": "Trade & company", "note": "USTR Section 301 determinations 2026-11-25 and notices 2026-12-01 / Nvidia Q3 FY2027 commentary 2026-11-17 and UBS conference 2026-12-01 / Berkshire Hathaway release 2026-12-01"},
            ],
        },
    },
    "zh": {
        "title": "3,653点与49.4之间 — 12月2日全产业12条",
        "deck": "12月1日A股缩量收跌，创业板跌2.88%，成交降至1.90万亿元；11月制造业PMI为49.4%，连续两个月低于荣枯线。稀土出口管制暂停期延至2027年1月10日，比亚迪11月新能源销量首次突破50万辆。",
        "summary": [
            "上证指数3,653.22点跌0.58%，深证成指跌1.37%，创业板指跌2.88%，两市成交1.90万亿元，比前一交易日缩量4,242亿元。",
            "11月制造业PMI 49.4%，生产指数回到50.5%，新订单49.4%持平；高技术制造业50.9%已连续22个月扩张。",
            "比亚迪11月新能源销量500,170辆（+4.16%），出口172,834辆（+31%）；电池出口退税2027年1月1日起取消，美301条款关税中国最高40%。",
        ],
        "tags": ["上证指数", "制造业PMI", "稀土出口管制", "比亚迪", "电池出口退税", "301条款", "新型储能", "房地产", "产业日报"],
        "cover": {"label": "产业 12", "word": "每日"},
        "coverImage": "assets/img/articles/industry-daily-12-20261202.zh.jpg",
        "readMinutes": 8,
        "author": "洞察简报编辑部",
        "authorRole": "产业与政策组",
        "body": zh_body,
        "disclaimer": "本文整理截至2026年12月2日上午公开的数据，不构成投资建议。301条款税率为提案，出口退税与稀土管制以公告原文为准。",
        "factCheck": {
            "title": "事实核对与来源",
            "note": "行情为2026年12月1日收盘，与新华网、第一财经、每日经济新闻的收盘数据一致；成交额按沪深两市1.90万亿元计，含北交所约1.92万亿元。PMI为国家统计局11月30日发布。比亚迪销量按公司公告含商用车口径500,170辆，若仅计乘用车为493,087辆，两种写法媒体均有使用。稀土与镓锗锑的暂停期限以商务部第58号（2027年1月10日）、第59号（2027年1月27日）公告原文为准，期满后的安排尚未公布。电池出口退税按财政部、税务总局2026年第2号公告，具体HS编码须逐条核对附件。301条款税率为提案，最终税率与生效日未定。",
            "sources": [
                {"name": "股市", "note": "新华网、第一财经、每日经济新闻 2026-12-01 收盘数据 / Wind"},
                {"name": "宏观", "note": "国家统计局 2026-11-30 中国采购经理指数 / 霍丽慧解读"},
                {"name": "政策", "note": "商务部、海关总署2026年第58号公告 / 商务部2026年第59号公告 / 财政部2026年第2号公告"},
                {"name": "行业", "note": "CnEVPost 及各公司公告 2026-12-01 / 中钢协 2026-11 / 发改委、能源局发改能源〔2026〕1565号"},
            ],
        },
    },
    "ja": {
        "title": "60,355円と160円台が同じ日に — 12月2日 産業デイリー12選",
        "deck": "日経平均は285円高の60,355円で4日続伸。同じ日、円は160円台後半まで売られ7月末以来の安値、10年債は2.655%へ。ブレントはホルムズの機雷報道で4.8%高の94.79ドル。株高・円安・金利高が同時に進む。",
        "summary": [
            "日経平均は60,355.85円（+285.10円）で4日続伸、TOPIXは3,905.01（+0.68%）。ソフトバンクG1銘柄で約170円押し上げた。",
            "円は1ドル=160円75〜85銭で7月31日以来の安値、新発10年債は2.655%。12月17〜18日の日銀会合での利上げが意識される。",
            "11月の国内新車販売は4%減の35万6,247台、トヨタは10%減。ブレントは94.79ドル、中国PMIは49.4と2カ月連続で50割れ。",
        ],
        "tags": ["日経平均", "円安", "日銀", "新発10年債", "ソフトバンクG", "自動車販売", "半導体", "中国PMI", "301条", "産業デイリー"],
        "cover": {"label": "産業 12", "word": "デイリー"},
        "coverImage": "assets/img/articles/industry-daily-12-20261202.ja.jpg",
        "readMinutes": 8,
        "author": "インサイト・ブリーフ編集部",
        "authorRole": "産業・政策チーム",
        "body": ja_body,
        "disclaimer": "本記事は2026年12月2日午前までに公表された資料を整理したもので、投資勧誘ではありません。301条の税率は提案、日銀の12月利上げは市場の見方です。",
        "factCheck": {
            "title": "ファクトチェックと出典",
            "note": "株価・為替は2026年12月1日の終値（日本経済新聞、日本銀行外国為替市況）、金利は同日の新発10年物国債利回りです。日経平均の寄与度は財経新聞の前引け時点の数値で、大引けの寄与度とは異なる場合があります。SIAの5,177億ドルは2026年7〜9月の世界半導体売上高で、11月単月ではありません。キオクシアの3マイクロ秒は試作品の平均読み出しレイテンシで、製品のSSD速度ではありません。中国PMIは国家統計局11月30日発表、項目別数値は各社報道と一致しています。米301条は11月25日認定・12月1日公表の提案で、最終税率と施行日は未定です。日銀の12月利上げは市場の織り込みであり、決定ではありません。",
            "sources": [
                {"name": "市場", "note": "日本経済新聞 2026-12-01 大引け / 日本銀行 外国為替市況 2026-12-01 / OANDA Lab 2026-12-01"},
                {"name": "統計", "note": "法人企業統計 2026年7〜9月期 / 労働力調査 2026年10月 / 自販連・全軽自協 11月新車販売"},
                {"name": "海外", "note": "中国国家統計局 2026-11-30 PMI / USTR 301条 2026-11-25 / SIA 2026年第3四半期"},
                {"name": "企業", "note": "ソフトバンクG 開示 2026-11 / キオクシア 2026-11-25 発表"},
            ],
        },
    },
}

out = os.path.join(ROOT, "data", "i18n-articles", f"{AID}.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)

for lang in ("en", "zh", "ja"):
    t = doc[lang]["title"] + "\n" + doc[lang]["body"]
    hangul = [c for c in t if "\uac00" <= c <= "\ud7a3"]
    print(lang, "chars:", len(doc[lang]["body"].replace("\n", "")), "hangul:", len(hangul), "h2:", doc[lang]["body"].count("\n## "))
print("sourceHash:", doc["sourceHash"])
