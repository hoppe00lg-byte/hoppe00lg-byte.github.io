#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「전체 산업 데일리 12선」 2026-12-03 — en·zh·ja 판을 직접 씁니다.
   각 언어판은 번역이 아니라 그 시장 독자가 보는 지표·산업으로 다시 씁니다."""
import json, hashlib, os

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "industry-daily-12-20261203"

en_body = """US stocks split on December 2: the Dow closed higher for a seventh session while the Nasdaq fell as Nvidia dropped 3% into its chief executive's Senate testimony. The 10-year Treasury closed at 5.076%, Brent settled at 95.33 dollars after two more tankers struck mines near Hormuz, and ADP payrolls came in at 76,000. On the same day Adobe reported the largest online shopping day in US history. This page collects the twelve numbers that frame the morning of December 3.

:::cardnews 2026-12-03

## A flat index with a different leader underneath

The Dow rose 321.99 points, or 0.63%, to 51,257.32 for a seventh consecutive gain. The S&P 500 slipped 2.94 points to 7,401.26 and the Nasdaq fell 111.03 points, or 0.45%, to 24,689.01. Healthcare was the strongest sector at +1.7%, with Amgen up 3.4% after Wells Fargo raised it to overweight; technology and basic materials lagged.

What matters is the rotation, not the level. Advancing issues outnumbered decliners 1.9 to 1 inside the S&P 500, so the average stock was fine while the largest technology names were sold. Volume was 16.7 billion shares against a 20.1 billion 20-session average, which means the move came from position changes rather than new money. Nvidia's 3% decline ahead of Thursday's hearing did most of the index damage.

## The rate that sets December

The 10-year Treasury yield rose 2.2 basis points to 5.076%, with the 30-year at 5.425% and the 2-year at 4.868%. The curve is upward sloping by 20.6 basis points from 2 to 10 years, and the 10-year breakeven inflation rate sits at 2.163%. A December Fed move is still priced close to fully, and officials are in their pre-meeting blackout.

November ADP private payrolls rose 76,000, below the 80,000 consensus. Yields dipped on the release and then turned higher through the afternoon, which tells you the market is treating one soft labor print as noise against a 55.4 ISM manufacturing reading and 7.739 million job openings published the day before. Every loan repriced this month will use this curve, not the Fed's next statement.

| Asset | Dec 2 close | Move | Driver |
| --- | --- | --- | --- |
| Dow | 51,257.32 | +0.63% | Healthcare, financials |
| S&P 500 | 7,401.26 | -0.04% | Nvidia, tech |
| Nasdaq | 24,689.01 | -0.45% | Semis, software |
| US 10-year | 5.076% | +2.2bp | ADP, oil |
| Brent (Feb) | 95.33 dollars | +0.57% | Hormuz mines |

## Oil is paying for the route, not the barrel

Brent for February settled 0.54 dollars higher at 95.33 dollars a barrel and January WTI rose 0.58 dollars to 86.99 after Iran's Revolutionary Guard said two more tankers struck mines near the Strait of Hormuz. The EIA reported commercial crude inventories up 3.3 million barrels to 422.2 million, the highest since October 2, and prices ignored it.

That combination is the signal. When inventories build and crude still rallies, the market is charging for the chokepoint and for insurance, not for physical scarcity. Freight, jet fuel and marine insurance reprice first; refined product cracks follow. For importers, the exposure is not the headline Brent price but the delivered cost, which includes war-risk premiums that do not appear in the futures curve.

## The AI trade splits into demand and delivery

Nvidia's finance chief Colette Kress raised the company's FY2028 revenue growth outlook to 75% from 70% at a UBS conference on December 1, and said data-centre revenue reached 107.6 billion dollars in the October quarter, up 110% from a year earlier. Cloud customers hold more than 2.5 trillion dollars of agreements to execute over the next couple of years.

The financing side is tightening at the same time. Nvidia cut commitments to neocloud operators to 32 billion dollars from 36 billion three months earlier, and gross guarantees stand at 118 billion, including a 105 billion dollar credit line behind an OpenAI-leased campus in Texas. The Information reported on November 30 that some long-term GPU rental contracts have fallen in price as operators look for new tenants after tighter US curbs on China.

> "Our stance of taking resolute action when necessary is unchanged."
> — Satsuki Katayama, Japan's finance minister, December 2, 2026

## Two trade instruments, one direction

USTR's Section 301 overcapacity proposal covers 14 economies. China faces up to 20% on most goods, rising to 40% if talks fail; Vietnam 35%, India 25%, and Korea, Japan, Taiwan, Switzerland and the EU up to 15%. Goods already under Section 232 — steel, aluminium, copper, passenger vehicles and parts, semiconductors — are carved out of the second layer, so the exposure sits in machinery, batteries, solar and chemicals.

Europe has chosen a different instrument for the same problem. From December 1 the EU applies a safeguard on hybrid and plug-in hybrid vehicles for up to 200 days, with country quotas: China 191,780 units, Japan 170,889, Korea 67,924, Turkey 126,320 and the UK 100,402 through June 2027. Because WTO safeguard rules require non-discriminatory application, a measure aimed at China also binds Japanese and Korean exports. Tokyo's government has raised the issue with Berlin and Paris, and Korea's trade ministry made the same point to EU ambassadors in Seoul on December 2.

## A record consumer day, partly bought with higher prices

Adobe reported 15.6 billion dollars of US online spending on Cyber Monday, up 9.5% from a year earlier and above its own 15.1 billion forecast — the largest single online shopping day on record. Cyber Week, the five days from Thanksgiving, totalled 48.6 billion dollars, up 9.9%. The NRF counted 219.7 million shoppers, above last year's record 202.9 million, spending an average of 346.73 dollars.

The composition is worth more than the headline. Electronics took 4.2 billion dollars of Cyber Monday spend, with discounts peaking at 32%; buy-now-pay-later reached an all-time high of 1.10 billion dollars; mobile accounted for 59% of sales. Traffic arriving from AI assistants and browsers rose 91% year over year and converted 72% better than non-AI traffic. Some of the growth is tariff- and oil-driven price rather than volume, which is why January's markdowns will be the real test of the season.

## Checked and not checked

Index, yield and currency figures are the December 2 US close as reported by AP, CNBC and Reuters; the Treasury's official par curve posts 5.07% for the 10-year, a basis point below the market close quoted here. Brent is the ICE February contract and WTI the NYMEX January contract — different expiries, so the two are not averaged. The EIA inventory figure covers the week ended November 27. ADP is a private survey and frequently diverges from the official payrolls report due December 4. Nvidia's growth outlook and commitment figures are company statements made on December 1 and in its October-quarter disclosure; they are not audited. Section 301 rates remain proposals, and the EU safeguard quotas are provisional until the investigation concludes. Adobe's figures measure online transactions, not total retail sales."""

zh_body = """12月2日A股四大股指集体收涨，上证指数报3,667.76点涨0.40%，创业板指涨0.62%，但两市成交缩至1.82万亿元。同一天，郑州把商品房预售门槛提高到主体封顶，四部门定下2027年底10万台大功率充电设施的目标；招商银行间市场人民币中间价调贬10个基点至6.7079。这一页用12个数字，把12月3日早晨的产业面梳理一遍。

:::cardnews 2026-12-03

## 缩量普涨，主线换到了算力

12月2日四大股指集体收涨。上证指数收报3,667.76点，涨14.54点（0.40%）；深证成指11,062.43点，涨0.55%；创业板指2,484.30点，涨0.62%；科创50涨1.90%，北证50涨2.53%。沪深两市成交1.8182万亿元，比上一交易日缩量813亿元，全市场3,803只个股上涨、1,598只下跌。

盘面结构比指数更有信息量。算力芯片、数据安全、软件服务领涨，华为算力链多只个股连续涨停，半导体板块午后拉升；汽车整车、工程机械、建材、锂电池领跌。成交额前五名是新易盛180.3亿元、中际旭创179.91亿元、寒武纪171.31亿元、宁德时代156.94亿元、长鑫科技125.54亿元——资金集中在算力和存储，而不是全面加仓。

把指数和PMI放在一起看，逻辑更清楚。11月制造业PMI为49.4%，比上月升0.1个百分点，但连续两个月低于50：生产指数50.5%回到扩张区间，新订单49.4%持平，新出口订单48.9%，从业人员指数48.3%。生产在恢复、订单没跟上，这正是缩量上涨的宏观背景。

| 指标 | 12月2日 | 变化 | 含义 |
| --- | --- | --- | --- |
| 上证指数 | 3,667.76 | +0.40% | 四连阳 |
| 深证成指 | 11,062.43 | +0.55% | 缩量上行 |
| 创业板指 | 2,484.30 | +0.62% | 算力领涨 |
| 两市成交 | 1.82万亿元 | -813亿 | 存量博弈 |
| 中间价 | 6.7079 | -10bp | 美元偏强 |

## 房地产：从预售转向现房

郑州市住房保障和房地产管理局等五部门发布《关于郑州市贯彻落实〈关于完善商品住房销售制度的通知〉的实施意见》，自发布之日起执行。文件以2026年8月28日为时间节点，把项目分为新增、存量、过渡、历史遗留四类：新增项目实行预售的，单体建筑主体结构须完成屋面结构层混凝土浇筑并经现场核查；新出让土地项目优先选择现房销售，定金原则上不超过总价款的5%，并全部存入监管账户。

> "这份《实施意见》，是商品房销售制度改革在库存压力较大的省会城市的代表性落地方案。"
> —— 宋向清，中国商业经济学会副会长，2026年12月2日

北京、上海、广州此前已出台同类细则，郑州的方案把节奏放慢、把存量项目单独归类，这对二线城市更具参考价值。制度从预售转向现房，先被淘汰的是资金链最紧的中小房企；对购房者来说，"所见即所得"降低了交付风险，但也意味着短期新房供应会更慢。

## 车：出口在涨，国内在打价格战

比亚迪11月新能源汽车销量500,170辆，同比增4.16%，为今年首次突破50万辆；其中纯电322,520辆同比增35.78%，连续四个月创高；插混170,567辆同比降28.15%。出口172,834辆同比增31.00%，国内327,336辆同比降6.01%——连续19个月同比下降，但降幅是最小的一次。1至11月累计出口1,685,988辆，同比增84.68%。

基础设施端同日补位。国家发展改革委办公厅等四部门发布《关于促进大功率充电设施科学规划建设的通知》，要求重大节假日利用率超过40%的高速公路服务区充电设施率先实施大功率改造，到2027年底全国大功率充电设施力争超过10万台，设备可用率不低于98%，并要求车企自建网络原则上无差别开放。充电桩正从数量竞赛转向功率竞赛。

## 汇率与税政：两个方向的成本

12月2日人民币兑美元中间价报6.7079，较前一交易日调贬10个基点。美元指数升至104.84，美国10年期国债收益率回到5.076%，中美利差仍是主要压力。中间价稳、美元强，管理浮动的空间正被利差一点点吃掉。

税政的方向相反。财政部、税务总局2026年第2号公告明确：光伏等产品自2026年4月1日起取消增值税出口退税；电池产品2026年4月1日至12月31日退税率由9%降至6%，2027年1月1日起取消。适用税率以报关单出口日期为准。对电池厂来说，12月31日前后出运，报价差的就是这6个百分点；对海外客户来说，明年的采购价已经可以算出来了。

## 政策窗口与原料价格

按惯例，12月上旬至中旬将召开研究经济工作的中央政治局会议，随后举行中央经济工作会议，为2027年定调。市场关注赤字率是否维持4%左右、降准降息空间，以及"十五五"开局之年的扩内需安排。会议日期尚未正式公布，任何"具体日期"的说法都只是预测。

原料端，12月2日工业品期货多数上涨：氢氧化锂涨5.09%、碳酸锂涨2.57%、铜涨1.33%、铁矿石涨1.32%。螺纹钢主力合约收3,053元/吨涨0.33%，热卷3,197元跌1元，焦炭涨14元至2,116元；现货热轧板卷全国均价3,202元/吨涨2元，PB澳粉646元/湿吨涨6元。河北、河南、山东重污染天气预警限制了部分钢厂生产，市场处于供需双弱、钢厂挺价的状态。

## 数据口径与未确认事项

行情为2026年12月2日收盘，与第一财经、金十数据、同花顺的收盘数据一致；成交额按沪深两市1.8182万亿元计，含北交所约1.83万亿元。PMI为国家统计局11月30日发布。郑州《实施意见》为五部门发布、即日执行，具体项目分类由属地住房保障部门核查认定。比亚迪销量按公司公告含商用车口径500,170辆，若仅计乘用车为493,087辆，两种写法媒体均有使用。大功率充电设施10万台为"力争"目标，补贴与专项债支持仍在研究阶段。人民币中间价为12月2日9时15分公布值，与离岸、在岸即期价格不同。中央经济工作会议日期尚未公布，文中表述为按惯例推测。301条款关税为提案，最终税率与生效日未定。"""

ja_body = """2日の東京市場は日経平均が276円高の60,632円で5日続伸したが、前場の1,400円高を後場にほぼ返した。円は一時161円47銭まで売られ4カ月ぶりの安値、新発10年債は2.720%へ上昇した。米国ではダウが7日続伸する一方ナスダックが0.45%安となり、ブレントはホルムズの機雷報道で95.33ドル。国内では11月の新車販売が3.6%減、10月の失業率は2.4%だった。12月3日朝の産業面を12の数字で整理する。

:::cardnews 2026-12-03

## 5日続伸でも、中身は失速

2日の日経平均は前日比276円88銭（0.46%）高の60,632円73銭で5日続伸した。TOPIXは12.09ポイント（0.31%）高の3,917.10、グロース250は1.79%高の689.31。東証プライムの売買代金は概算8兆7,000億円で、値上がり948銘柄・値下がり553銘柄だった。

朝と午後で相場が別物になった。寄り付き後は米国のAI関連高を受けて半導体・電線株に買いが入り、前場は1,001円高の61,357円、10時前には61,764円まで上げた。ところが後場に入るとソフトバンクGが3%超の下落に転じ、アドバンテストも9%高から1%高へ失速。日経平均の25日移動平均線（6万372円）を上回ったところで戻り待ちの売りが出た。

| 指標 | 12/2 | 前日比 | 補足 |
| --- | --- | --- | --- |
| 日経平均 | 60,632.73 | +276.88 | 5日続伸 |
| TOPIX | 3,917.10 | +12.09 | +0.31% |
| ドル円 | 160.83 | ほぼ横ばい | 一時161.47 |
| 新発10年債 | 2.720% | +0.065% | 12月会合を意識 |
| ブレント | 95.33ドル | +0.54 | 2月限 |

## 円161円台と、財務相の一言

2日の海外市場で円は1ドル=161円47銭まで下げ、7月末の日米協調介入以来ほぼ4カ月ぶりの安値をつけた。NY終盤は160円83銭まで戻した。市場が介入の目安とみる160円台を超えたことで警戒感が強まり、片山さつき財務相は「断固たる措置をいざとなったら取るということは変わらない」と述べた。片山財務相とベセント米財務長官のオンライン会談が日本時間3日23時に予定されていると各社が報じている。

国内債券市場では新発10年物国債利回りが前日比0.065%高い2.720%に上昇した。米長期金利の上昇と円安が重荷となり、日銀の国債買い入れオペが「弱め」の結果になったことも相場を押した。3日には10年債の入札が予定され、発行予定額は2兆6,000億円程度。12月17〜18日の金融政策決定会合での利上げ観測が、住宅ローンにも企業の借入にも先に効いてくる。

## 半導体は「株」より「投資」が動いた

ソフトバンクGは寄り後に3,420円（前日比5.7%高）まで買われたが、後場に売りに転じて3,135円（3.1%安）で引けた。前日の米市場で傘下のアーム・ホールディングス株が4.76%高となったことが買いの起点だったが、買いは続かなかった。

一方、設備投資の発表は続いている。NGKは半導体製造装置向けセラミック部品の生産能力を7割増強するため、総額約2,065億円を投じると発表した。成膜・エッチング時にウエハーを保持する部品が対象で、国内外に工場を新設する。富士フイルムも台湾・新竹の先端半導体材料工場が2027年4月に稼働すると発表している。株価はAI関連の持ち高調整で上下しても、装置・材料の増産投資は着実に積み上がっている。

## 自動車：国内は減、海外は制約

11月の国内新車販売は前年同月比3.6%減の35万6,247台で2カ月連続マイナス、登録車は8カ月ぶりに前年を割った。日産は中南米市場に中国合弁の東風日産で開発し中国国内で生産するEV2車種を投入すると発表、三菱自は豪州・NZで鴻海製EVを販売する。国内の担い手不足を海外生産で補う動きが続く。

輸出側には制約が増えた。EUは12月1日、域外からのハイブリッド車とPHVを対象に200日間の緊急輸入制限を暫定発動した。日本製の輸入枠は17万889台、韓国製6万7,924台、中国製19万1,780台、トルコ製12万6,320台、英国製10万402台。WTOのセーフガード規定は輸入元を問わない適用を求めるため、中国を狙った措置が日本車も縛る。2027年6月まで続き、正式措置に移行するかは調査の結果で決まる。

## 設備投資5.4%増、失業率2.4%

7〜9月期の法人企業統計で、設備投資は前年同期比5.4%増、全産業の経常利益は12%増となった。AI・データセンター向けと省力化投資が牽引した。この統計は12月8日に公表されるGDP改定値の基礎になる。

雇用は底堅い。総務省の労働力調査で10月の完全失業率は2.4%と前月と同じ水準、厚生労働省の一般職業紹介状況では有効求人倍率が1.19倍で横ばい、新規求人倍率は2.19倍だった。人手不足は続くが、賃金上昇を背景に企業は採用に慎重になっている。実質賃金は前年比プラスが続いており、消費の下支え役になっている。

## 中国49.4、米国はまちまち

中国国家統計局の11月製造業PMIは49.4で前月から0.1ポイント改善したが、2カ月連続で50を下回った。新規受注49.4、輸出向け新規受注48.9、従業員指数48.3、非製造業49.7。日本の工作機械・部品の受注は中国の新規受注に2〜3カ月遅れて出るため、1〜2月の受注が試される。

2日の米市場はダウが0.63%高の51,257.32と7日続伸した一方、S&P500は0.04%安の7,401.26、ナスダックは0.45%安の24,689.01だった。エヌビディアが3%下落し、医療セクターが1.7%上昇して指数を支えた。VIXは4.57%低下の18.38。3日にはエヌビディアのCEOが米上院で証言する予定で、AI関連の方向はそこで一度決まる。

## 数値の基準と未確認事項

株価・為替は2026年12月2日の終値（日本経済新聞、野村證券市況、NY終盤）、金利は同日の新発10年物国債利回りです。日経平均の前場・後場の値動きは取引時間中の値で、大引けの寄与度とは異なります。ドル円161円47銭は海外時間の高値で、NY終盤は160円83銭。片山財務相・ベセント長官の会談は報道ベースで、正式発表は確認していません。EUセーフガードの国別枠はEU官報の告示による暫定値です。法人企業統計は7〜9月期の速報で、12月8日のGDP改定値で変わり得ます。中国PMIは国家統計局11月30日発表。米国株・VIX・原油は12月2日の終値・清算値です。"""

doc = {
    "articleId": AID,
    "lang": "ko",
    "sourceHash": hashlib.sha1((json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))[0]["title"] + "\n" + json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))[0]["body"]).encode()).hexdigest()[:12],
    "generatedAt": "2026-12-03T07:55:00+09:00",
    "note": "네 국가판은 서로 다른 12개 기사를 씁니다. 카드뉴스 데이터는 data/cardnews/2026-12-03.json.",
    "en": {
        "title": "A seventh Dow session, a 5.076% ten-year — twelve industry stories, Dec 3",
        "deck": "The Dow rose 0.63% and the Nasdaq fell 0.45% as Nvidia dropped 3% into its CEO's Senate testimony. The 10-year closed at 5.076%, Brent settled at 95.33 dollars after more tanker attacks, and Cyber Monday set a 15.6 billion dollar record.",
        "summary": [
            "The Dow rose 0.63% to 51,257.32 for a seventh straight gain while the S&P 500 slipped 0.04% and the Nasdaq fell 0.45%, with Nvidia down 3% before Jensen Huang's Senate hearing.",
            "The 10-year Treasury closed at 5.076% and ADP payrolls came in at 76,000, below the 80,000 consensus; Brent settled at 95.33 dollars as two more tankers struck mines near Hormuz.",
            "Adobe put Cyber Monday at a record 15.6 billion dollars online, and the EU's hybrid safeguard caps Japanese shipments at 170,889 units through June 2027.",
        ],
        "tags": ["US markets", "10-year Treasury", "Nvidia", "Hormuz", "Brent crude", "Cyber Monday", "Section 301", "EU safeguard", "yen", "industry daily"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261203.en.jpg",
        "readMinutes": 8,
        "author": "Insight Brief Editorial Desk",
        "authorRole": "Industry & Policy",
        "body": en_body,
        "disclaimer": "This article collects data published up to the morning of December 3, 2026 in Korea time. Section 301 tariff rates are proposals, EU safeguard quotas are provisional, and index levels can be revised by the provider.",
        "factCheck": {
            "title": "Fact check & sources",
            "note": "Index, yield and currency figures are the December 2 US close as reported by AP, CNBC and Reuters; the Treasury par curve posts 5.07% for the 10-year against the 5.076% market close quoted here, and both appear in different feeds. Brent is the ICE February contract and WTI the NYMEX January contract, so the two are not averaged. The EIA inventory figure covers the week ended November 27. ADP is a private survey and often diverges from the official report due December 4. Nvidia's FY2028 outlook and commitment figures are company statements from December 1 and its October-quarter disclosure, not audited numbers. Section 301 rates are proposals without an effective date, and EU safeguard quotas run provisionally to June 2027. Adobe measures online transactions only.",
            "sources": [
                {"name": "Markets", "note": "AP/Reuters final close, CNBC market report, U.S. Treasury daily par yield curve — 2026-12-02"},
                {"name": "Data", "note": "ADP national employment report 2026-12-02 / ISM November manufacturing and BLS JOLTS October, released 2026-12-01"},
                {"name": "Energy", "note": "ICE Brent February and NYMEX WTI January settlements 2026-12-02 / EIA weekly petroleum status"},
                {"name": "Trade & consumer", "note": "USTR Section 301 proposal / EU Official Journal safeguard 2026-12-01 / Adobe Analytics Cyber Monday 2026-12-01 / NRF holiday survey"},
            ],
        },
    },
    "zh": {
        "title": "3,667点与49.4之间 — 12月3日全产业12条",
        "deck": "12月2日A股缩量普涨，上证3,667.76点涨0.40%，成交降至1.82万亿元；11月制造业PMI仍是49.4%。郑州把预售门槛提到主体封顶，四部门定下2027年底10万台大功率充电设施的目标。",
        "summary": [
            "上证指数3,667.76点涨0.40%，深证成指涨0.55%，创业板指涨0.62%，两市成交1.82万亿元，比前一交易日缩量813亿元。",
            "11月制造业PMI 49.4%，连续两个月低于荣枯线；郑州商品房预售须主体封顶，新出让土地项目优先现房销售。",
            "比亚迪11月新能源销量500,170辆，出口172,834辆增31%；人民币中间价6.7079调贬10个基点，电池出口退税2027年起取消。",
        ],
        "tags": ["上证指数", "制造业PMI", "郑州房地产", "比亚迪", "大功率充电", "人民币中间价", "电池出口退税", "螺纹钢", "301条款", "产业日报"],
        "cover": {"label": "产业 12", "word": "每日"},
        "coverImage": "assets/img/articles/industry-daily-12-20261203.zh.jpg",
        "readMinutes": 8,
        "author": "洞察简报编辑部",
        "authorRole": "产业与政策组",
        "body": zh_body,
        "disclaimer": "本文整理截至2026年12月3日上午公开的数据，不构成投资建议。301条款税率为提案，出口退税与地方房地产细则以公告原文为准。",
        "factCheck": {
            "title": "事实核对与来源",
            "note": "行情为2026年12月2日收盘，与第一财经、金十数据、同花顺的收盘数据一致；成交额按沪深两市1.8182万亿元计。PMI为国家统计局11月30日发布。郑州《实施意见》由五部门发布、即日执行，项目分类由属地住房保障部门核查认定。比亚迪销量按公司公告含商用车口径500,170辆，若仅计乘用车为493,087辆。大功率充电10万台为“力争”目标，补贴与专项债支持仍在研究阶段。人民币中间价为12月2日9时15分公布值，与即期价格不同。中央经济工作会议日期尚未公布，文中为按惯例推测。301条款为提案，最终税率与生效日未定。",
            "sources": [
                {"name": "股市", "note": "第一财经、金十数据、同花顺iFinD 2026-12-02 收盘数据"},
                {"name": "宏观", "note": "国家统计局 2026-11-30 中国采购经理指数 / 中国外汇交易中心 2026-12-02 中间价"},
                {"name": "政策", "note": "郑州市五部门《实施意见》2026-12-02 / 发改委等四部门大功率充电通知 / 财政部2026年第2号公告"},
                {"name": "行业", "note": "比亚迪 2026-12-01 产销快报 / Mysteel、生意社 2026-12-02 钢材与原料价格"},
            ],
        },
    },
    "ja": {
        "title": "60,632円と161円台が同じ日に — 12月3日 産業デイリー12選",
        "deck": "日経平均は276円高の60,632円で5日続伸したが後場に失速。円は一時161円47銭まで売られ4カ月ぶりの安値、10年債は2.720%へ。ブレントは95.33ドル、11月の新車販売は3.6%減だった。",
        "summary": [
            "日経平均は60,632.73円（+276.88円）で5日続伸、TOPIXは3,917.10（+0.31%）。前場の1,400円高を後場にほぼ返した。",
            "円は一時161円47銭で4カ月ぶり安値、新発10年債は2.720%。片山財務相とベセント米財務長官の会談が3日23時に予定される。",
            "11月の新車販売は3.6%減の35万6,247台、10月の失業率は2.4%。EUのHVセーフガードで日本枠は17万889台となった。",
        ],
        "tags": ["日経平均", "円安", "日銀", "新発10年債", "半導体株", "NGK", "新車販売", "EUセーフガード", "中国PMI", "産業デイリー"],
        "cover": {"label": "産業 12", "word": "デイリー"},
        "coverImage": "assets/img/articles/industry-daily-12-20261203.ja.jpg",
        "readMinutes": 8,
        "author": "インサイト・ブリーフ編集部",
        "authorRole": "産業・政策チーム",
        "body": ja_body,
        "disclaimer": "本記事は2026年12月3日午前までに公表された資料を整理したもので、投資勧誘ではありません。EUセーフガードの国別枠は暫定値、日銀の12月利上げは市場の見方です。",
        "factCheck": {
            "title": "ファクトチェックと出典",
            "note": "株価・為替は2026年12月2日の終値（日本経済新聞、野村證券市況、NY終盤）、金利は同日の新発10年物国債利回りです。日経平均の前場・後場の値動きは取引時間中の値で、大引けの寄与度とは異なります。ドル円161円47銭は海外時間の高値で、NY終盤は160円83銭。片山財務相・ベセント長官の会談は報道ベースで、正式発表は確認していません。EUセーフガードの国別枠はEU官報の告示による暫定値です。法人企業統計は7〜9月期の速報で、12月8日のGDP改定値で変わり得ます。中国PMIは国家統計局11月30日発表、米国株・VIX・原油は12月2日の終値・清算値です。",
            "sources": [
                {"name": "市場", "note": "日本経済新聞 2026-12-02 大引け / 野村證券 東証市況 / 日本銀行 外国為替市況"},
                {"name": "統計", "note": "法人企業統計 2026年7〜9月期 / 労働力調査 2026年10月 / 自販連・全軽自協 11月新車販売"},
                {"name": "海外", "note": "中国国家統計局 2026-11-30 PMI / EU官報 セーフガード 2026-12-01 / 米AP・CNBC 2026-12-02 終値"},
                {"name": "企業", "note": "NGK 2026-12-01 発表 / 富士フイルム 2026-12-01 発表 / ソフトバンクG 市況"},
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
    print(lang, "chars:", len(doc[lang]["body"].replace("\n", "")), "hangul:", len(hangul), "h2:", doc[lang]["body"].count("\n## "), "cardnews:", ":::cardnews 2026-12-03" in doc[lang]["body"])
print("sourceHash:", doc["sourceHash"])
