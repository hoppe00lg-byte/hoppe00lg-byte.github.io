#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「전체 산업 데일리 12선」 2026-12-04 — en·zh·ja 판을 직접 씁니다.
   각 언어판은 번역이 아니라 그 시장 독자가 보는 지표·산업으로 다시 씁니다."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "industry-daily-12-20261204"
HASH = "517fd63ca0ef"

en_body = """The S&P 500 ended Dec 3 almost exactly where it started, at 7,405.98, but the day was anything but calm underneath. Chips rallied 3.9%, the Dow's seven-day winning streak ended, Nvidia's chief executive conceded under oath that its processors reached China, and the National Security Agency told companies to harden systems against AI-assisted attacks. Oil fell 3% as US crude output set another record, gold jumped 2.5% to 3,771.10 dollars, and bitcoin lost nearly 12% after eight technology companies called for a move to post-quantum cryptography. This page collects the twelve numbers that frame the morning of December 4.

:::cardnews 2026-12-04

## A flat index with a different leader underneath

The S&P 500 added 4.72 points, or 0.06%, to 7,405.98. The Nasdaq rose 84.01 points, or 0.34%, to 24,773.02, while the Dow fell 100.45 points, or 0.20%, to 51,156.87 and snapped a seven-session run. Volume was 20.6 billion shares against a 20.1 billion 20-day average, so the move came from repositioning rather than new money.

The rotation is the story. The PHLX Semiconductor Index rose 3.9% while megacap software fell: Micron gained nearly 6%, AMD 7%, and Marvell and Intel about 4% each. The S&P 500 now trades near 17 times forward earnings, its lowest multiple since 2023, and is still up 8% this year.

## Nvidia's hearing moved risk from the White House to Congress

Nvidia closed 0.8% lower at 150.57 dollars after Jensen Huang appeared before the Senate Banking Committee. He acknowledged that Nvidia chips had been smuggled into China and committed to stopping it; senators pressed him on his relationship with a woman suspected of being a Chinese spy. The general counsel had given House panels a more detailed account earlier in the week, and lawmakers said the two versions did not fully match.

That matters beyond one stock. Export policy had been written largely by the administration; a public hearing shifts part of it to legislation, where the defense authorization bill and pending AI-chip bills give Congress leverage. Any rule that reaches remote access to overseas data centres hits both Nvidia's revenue and the cloud providers that rent capacity.

## Five per cent is now the reference rate for everything

The 10-year Treasury yield rose 2.3 basis points to 5.093%, the 2-year to 4.877% and the 30-year to 5.427%. Futures price roughly a 92% chance of a 25bp hike on Dec 10, with the policy rate at 3.75-4.00%. The November jobs report lands Friday at 8:30 a.m. ET; consensus is 90,000 payrolls and 4.1% unemployment after 165,000 in October.

The labour data send two signals. Initial claims fell to 181,000 for the week ended Nov 28, the lowest since May 1969, while continuing claims rose to 1.73 million. Challenger reported announced layoffs up 71% to 75,321 in November. Low claims with heavy layoff announcements is what a market looks like when hiring, not firing, is the weak link.

The ISM services index rose to 55.8 from 54.5, the strongest since February. New orders jumped 6 points to 61.9 while the employment index fell 2.5 points to 48.9. One respondent put it plainly:

> "Business is growing, but we're utilising AI to cover the workload."
> — ISM services survey respondent, November 2026

## Oil, gold and the dollar are pricing three different things

January WTI settled 3.02% lower at 84.36 dollars and February Brent fell 2.51% to 92.94 after US crude production hit a record for a sixth straight week and EIA inventories rose more than expected. The IEA expects a fourth-quarter surplus. Attacks near the Strait of Hormuz limited the decline but did not reverse it.

Gold rose 2.5% to 3,771.10 dollars an ounce, its best level since Nov 18, while the dollar index climbed 0.2% to 105.05, the highest since March 2025. A strong dollar and strong gold at the same time is not a contradiction: investors are paying for inflation protection and for dollar liquidity, not choosing between them.

| Asset | Dec 3 close | Move | Driver |
| --- | --- | --- | --- |
| S&P 500 | 7,405.98 | +0.06% | Chips |
| Nasdaq | 24,773.02 | +0.34% | Semis up, software down |
| Dow | 51,156.87 | -0.20% | Healthcare, retail |
| US 10-year | 5.093% | +2.3bp | Claims, ISM |
| Brent (Feb) | 92.94 dollars | -2.51% | Record US output |
| Gold | 3,771.10 dollars | +2.5% | Inflation hedge |

## Consumers spent a record, then software warned

Adobe put Cyber Monday at 15.6 billion dollars online, up 9.5% and the largest single online shopping day on record, with Cyber Week at 48.6 billion. AI-driven traffic to retail sites rose 91% year over year. The same day Salesforce fell 4.8% after its fourth-quarter guidance missed, which is the other side of the same coin: demand is real, but software contracts are being repriced against cheaper AI tooling.

## What is confirmed and what is not

Index closes, Treasury yields, the dollar index and gold are Dec 3 closing values cross-checked across CNBC, Reuters and Treasury data. The 10-year at 5.093% differs from the Fed's daily series by a few thousandths. Brent is the ICE February contract and WTI the NYMEX January contract, so the two are not directly comparable. The payrolls consensus of 90,000 comes from a Reuters survey and is not our forecast. The December hike probability is a market price, not a decision. Nvidia's 0.8% decline and the 3.9% chip index gain are closing values; intraday moves were wider. The post-quantum statement was issued Dec 2 by eight companies; bitcoin's 11.9% fall is measured at 8:35 p.m. KST on Dec 3 and moved further afterwards. USTR describes the Section 301 overcapacity conclusion as happening by year-end; the 7.5% figure is reported, not announced."""

zh_body = """12月3日A股小幅回落。沪指收报3,664.02点，跌0.10%；深成指跌0.25%至11,035.20点，创业板指跌0.80%至2,464.51点。两市成交1.63万亿元，比前一交易日缩量1,900亿元，但全市场仍有超过3,500只个股上涨。半导体受美国对华限制预期拖累，化工股则大面积涨停；财新服务业PMI升至51.4，官方制造业PMI仍在49.4。本篇用12个数字整理12月4日早间的产业图景。

:::cardnews 2026-12-04

## 指数小跌，结构在换

沪指全天在3,649.47至3,673.76点之间波动，收盘跌0.10%。权重科技股是主要拖累：北矿科技跌3.0%，长电科技跌2.3%，华微电子跌1.9%，生益科技跌1.5%，科创综指跌0.67%至1,569.45点。英伟达CEO黄仁勋在美国参议院银行委员会作证，市场担心美国进一步收紧对华半导体出口，相关板块因此承压。

资金没有离场，而是换了方向。化工板块全天强势，金牛化工、昊华化工、中盐化工、滨化集团均以10.0%涨停，联盛化学、长华化学等多股涨停；通信、量子科技、数字货币概念午后走高。反面，AI漫剧、人形机器人、稀土永磁和白酒下跌，芒果超媒跌11.21%。全市场上涨个股超过3,500只，说明这是一次板块轮动，而不是全面撤退。

## PMI的两个口径讲了不同的故事

财新与S&P Global在12月3日公布，11月中国服务业PMI为51.4，高于10月的50.8和市场预期的50.6，综合产出指数升至52.3。但新订单增速降至四个月最低，就业分项自4月以来首次收缩，裁员速度为八个月最快，投入成本涨幅为四个月最低，销售价格连续三个月下调。

官方数据更弱。国家统计局11月30日公布，11月制造业PMI为49.4，比10月上升0.1点，但连续两个月低于50；生产指数升0.7点至50.5，新订单指数持平于49.4，新出口订单48.9；非制造业商务活动指数49.7。高技术制造业PMI为50.9，连续22个月高于50，是唯一稳定的支点。

## 比亚迪创单月新高，乘用车零售却降24%

比亚迪11月新能源汽车销量500,170辆，同比增长4.2%，今年首次单月突破50万辆。纯电322,520辆，同比增长35.8%，连续四个月刷新纪录；插混170,567辆，同比下降28%；当月出口新能源车172,834辆。乘联分会数据显示，11月新能源乘用车批发预估185万辆，同比增长8%，比亚迪以49.31万辆居首。

但整体市场在收缩。11月1至30日全国乘用车零售169.3万辆，同比下降24%，环比增长3%；厂商批发263.9万辆，同比下降12%。新能源批发在增长、整体零售在大幅下滑，说明购置税优惠退坡后的需求真空已经出现，增长集中在新能源和出口两端。

## 人民币走强，关税休战进入倒计时

12月3日人民币对美元中间价报6.7052，较前一交易日上调27个基点；在岸人民币16:30收报6.6590，夜盘收6.6617，离岸在6.6610附近。在岸价低于中间价约0.7%，市场价强于官方参考价。

外部压力没有消失。美国贸易代表格里尔表示，针对中国产能过剩的301调查将在年底前结束，报道指向在现行12.5%强迫劳动关税之上再加7.5%。中美关税休战期至2027年1月10日，12月14至15日将在佛罗里达举行G20峰会。中方暗示可接受合计20%的税率。对出口企业而言，未来六周的政策窗口比汇率更重要。

| 指标 | 12月3日 | 变化 | 说明 |
| --- | --- | --- | --- |
| 上证指数 | 3,664.02 | -0.10% | 成交1.63万亿元 |
| 深证成指 | 11,035.20 | -0.25% | 创业板 -0.80% |
| 财新服务业PMI | 51.4 | +0.6点 | 就业分项转降 |
| 人民币中间价 | 6.7052 | +27点 | 在岸收6.6590 |
| 布伦特（2月） | 92.94美元 | -2.51% | 美国产量创新高 |

## 房地产：新房探底，二手房以价换量

中指研究院数据显示，1至11月百强房企销售总额2兆7,730.7亿元，同比降幅比前10个月收窄0.4个百分点；千亿房企7家，比去年同期减少1家。CREIS口径下，百强房企11月合约销售额同比下降14%，降幅比10月的负13%小幅扩大，环比下降12%。重点城市二手房成交同比仍增长6%，但增速比10月的20%以上明显放缓。

> “前11个月房企销售分化明显，央国企与优质民企的抗跌能力更强。”
> — 《每日经济新闻》房产早参点评（2026.12.01）

## 确认与未确认

指数、成交额与汇率来自交易所和中国外汇交易中心12月3日数据；PMI分别来自国家统计局11月30日和财新12月3日发布；比亚迪销量来自公司11月产销快报；乘用车零售与批发来自乘联分会预估。百强房企销售额存在中指研究院与CREIS两个口径，本文分别注明。美国301调查的7.5%关税为媒体报道，尚未正式公布；关税休战期限为2027年1月10日。英伟达芯片流入中国的细节来自公开听证与报道，具体数量未披露。"""

ja_body = """3日の東京市場は、日経平均が977円高の6万1,609円と6日続伸した。米グーグルがジョージア州に170億ドルを投じるデータセンター計画を発表したことでAI投資への懸念が和らぎ、半導体・電線株に買いが集まった。一方で長期金利は2.755%に上昇し、円は一時161円台半ばまで売られた。11月の新車販売は3.6%減、消費者態度指数は34.5に低下し、企業収益と家計の温度差が残る。このページは12月4日朝までに確認できた数字で、産業の12枚を整理する。

:::cardnews 2026-12-04

## 977円高の中身は3銘柄で813円

日経平均は前日比977円17銭（1.61%）高の6万1,609円90銭。TOPIXは68.35ポイント高の3,985.45、グロース250は3.85%高だった。東証プライムの売買代金は8兆6,800億円、値上がり1,141銘柄・値下がり374銘柄で、上昇銘柄は全体の約74%に達した。

けん引役はアドバンテスト（6.53%）、ソフトバンクグループ（8.74%）、東京エレクトロン（4.48%）の3社で、日経平均を合わせて813円押し上げた。イビデン7.39%、キオクシアホールディングス7.53%、KOKUSAI ELECTRIC 9.29%も高い。前日2日の東証合計の空売り比率が約1カ月ぶりに45%台へ上がっており、買い戻しが上昇を増幅した面もある。

## グーグルの170億ドルと電線

グーグルは2日、ジョージア州コロンビア郡にデータセンターを新設し、170億ドル（約2兆7,000億円）を投じると発表した。エネルギーコストは100%自社負担とし、住宅の断熱・省エネ改修にも支出する。州知事はデータセンター新設に反対の立場だが、家計の電気料金負担が軽くなるなら反対姿勢が和らぐとの期待が市場に広がった。

東京ではフジクラが8.21%、古河電気工業が一時11.9%上昇し、非鉄金属が業種別上昇率の上位に入った。半面、ファーストリテイリングが7.60%安、良品計画3.48%安、ニトリHD、三越伊勢丹HDも下落した。33業種中28業種が上昇する一方、小売業とサービス業は下げた。リスクオンへの傾きが、内需高PER銘柄からの資金流出を同時に起こしている。

## 円161円台と2.755%の長期金利

東京外国為替市場で円は一時1ドル=161円台半ばまで下落し、7月31日以来約4カ月ぶりの円安となった。15時時点は160.94円。米国の利上げ観測で日米金利差が意識された。片山財務大臣は3日午後11時からベセント米財務長官とオンラインで会談し、8月の日米協調介入時のプレス声明のラインに沿って高い警戒感をもって連携することで一致した。会談後、財務相は次のように述べた。

> 「急激で一方的な動きについては、断固として阻止する」
> — 片山財務大臣、日米財務大臣会談後（2026.12.03）

債券市場では新発10年債（384回債）の終値利回りが前日比0.035%高い2.755%となった。財務省の10年債入札が「やや弱め」と受け止められ、需給の緩みが意識された。10年国債先物12月限は20銭安の127円24銭。

## 設備投資は増え、家計の見方は弱い

財務省が1日発表した法人企業統計（7〜9月期）では、設備投資が前年同期比5.4%増の14兆5,482億円と7四半期連続で増え、四半期として過去最高を更新した。製造業は7.4%増で、AI・データセンター向けの情報通信機械がけん引した。経常利益は12.0%増の30兆8,362億円で8四半期連続の増益、製造業は46.1%増、非製造業は7.5%減だった。

家計は逆を向く。内閣府が2日発表した11月の消費者態度指数は34.5で前月から0.5ポイント低下し、4つの構成指標がすべて下がった。耐久消費財の買い時判断は26.7、1年後に物価が上昇すると答えた世帯は89.9%にのぼる。11月の国内新車販売は3.6%減の35万6,247台で2カ月連続のマイナス、登録車は8カ月ぶりの減少だった。

| 指標 | 12月3日 | 前日比 | 備考 |
| --- | --- | --- | --- |
| 日経平均 | 61,609.90 | +977.17 | 6日続伸 |
| TOPIX | 3,985.45 | +68.35 | +1.74% |
| ドル円 | 160.94 | +0.11 | 15時時点 |
| 新発10年債 | 2.755% | +3.5bp | 384回債 |
| ブレント（2月） | 92.94ドル | -2.51% | 米産油量が最高 |

## 政策は「貯蓄から投資」へ軸を移す

政府・与党は設備投資減税の対象となる中小企業の売上高目標を、現行の「100億円超」から「10億円超」に広げる方向で調整に入った。2026年度末の期限は2年間延長し、2027年度与党税制改正大綱に盛り込む。政府は同時に、社債の発行残高を2031年度までに300兆円規模へ倍増する計画を打ち出す。官民で370兆円超を投じる成長戦略の資金を、預金の伸び悩みで余力が乏しくなった銀行貸し出しから市場調達へ移す構想だ。

## 確認できたこと・できなかったこと

株価と為替は12月3日の東京市場終値、金利は新発10年債の終値利回り。法人企業統計は12月1日発表の速報で、12月8日のGDP改定値とは別物だ。11月の新車販売は自販連・全軽自協の統計、消費者態度指数は内閣府12月2日発表。片山財務相とベセント長官の会談内容は財務省の公表資料に基づく。グーグルの投資額は同社発表の170億ドル。米国の11月雇用統計は12月4日22時30分（日本時間）発表予定で、本稿執筆時点では結果が出ていない。社債300兆円計画は報道段階で、官民協議会の初会合は2027年2月をめどとされている。"""

doc = {
    "articleId": AID,
    "lang": "ko",
    "sourceHash": HASH,
    "generatedAt": "2026-12-04T07:35:00+09:00",
    "note": "네 국가판은 서로 다른 12개 기사를 씁니다. 카드뉴스 데이터는 data/cardnews/2026-12-04.json.",
    "en": {
        "title": "A flat tape, a 3.9% chip rally and a 20-month dollar high - Dec 4 industry dozen",
        "deck": "The S&P 500 ended up 0.06% while chips rose 3.9% and the Dow's seven-day run ended. Claims fell to 181,000, ISM services hit 55.8, oil dropped 3% on record US output and bitcoin lost 12% after a post-quantum warning.",
        "summary": [
            "The S&P 500 rose 0.06% to 7,405.98 and the Nasdaq 0.34% to 24,773.02, while the Dow fell 0.20% to 51,156.87 and ended a seven-session streak; the chip index gained 3.9%.",
            "Nvidia closed 0.8% lower as its CEO conceded chips reached China, jobless claims fell to 181,000 and ISM services rose to 55.8, keeping a December hike about 92% priced before Friday's payrolls.",
            "WTI fell 3.02% to 84.36 dollars on record US output, gold rose 2.5% to 3,771.10, the dollar index hit 105.05 and bitcoin dropped about 12%.",
        ],
        "tags": ["S&P 500", "Nvidia", "semiconductors", "jobless claims", "ISM services", "Treasury yields", "Brent", "gold", "dollar index", "bitcoin", "Cyber Monday"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261204.en.jpg",
        "readMinutes": 8,
        "author": "Insight Brief Editorial",
        "authorRole": "Industry & Policy Desk",
        "body": en_body,
        "disclaimer": "This article summarises data published up to the morning of Dec 4, 2026 and is not investment advice. The BAAJA signing, the November payrolls report and the December Fed decision may change the figures and the interpretation.",
        "factCheck": {
            "title": "Fact check and sources",
            "note": "Index closes, Treasury yields, the dollar index and gold are Dec 3 closing values cross-checked across CNBC, Reuters and Treasury data; the 10-year at 5.093% differs from the Fed's daily series by a few thousandths. Brent is the ICE February contract and WTI the NYMEX January contract, so the two are not directly comparable. The payrolls consensus of 90,000 is a Reuters survey, and the 92% December hike probability is a market price, not a decision. Nvidia's 0.8% decline and the 3.9% chip index gain are closing values. The post-quantum statement was issued Dec 2 by eight companies; bitcoin's 11.9% fall is measured at 8:35 p.m. KST on Dec 3. USTR says the Section 301 overcapacity probe will conclude by year-end; the 7.5% tariff figure is reported, not announced.",
            "sources": [
                {"name": "Market close", "note": "CNBC and Reuters, Dec 3, 2026; AP index wrap"},
                {"name": "Rates", "note": "CNBC Treasury yields, Dec 3, 2026; Freddie Mac PMMS 7.21%"},
                {"name": "Labour", "note": "US Labor Department claims release and Challenger report, Dec 3, 2026"},
                {"name": "Services", "note": "ISM nonmanufacturing PMI, Dec 3, 2026"},
                {"name": "Energy and metals", "note": "NYMEX/ICE settlement Dec 3; EIA weekly stocks Dec 2; TreasuryBonds.com"},
                {"name": "Consumer", "note": "Adobe Digital Insights Cyber Monday release, Dec 1, 2026"},
            ],
        },
        "sources": [
            {"name": "CNBC - Stock market news for Dec. 3, 2026", "url": "https://www.cnbc.com/2026/12/02/stock-market-today-live-updates.html", "note": "S&P 500 7,405.98 (+0.06%), Nasdaq 24,773.02 (+0.34%), Dow 51,156.87 (-0.20%), ISM services 55.8"},
            {"name": "Reuters via Investing - Wall Street ends mixed after senators grill Nvidia CEO", "url": "https://www.investing.com/news/economy-news/wall-st-futures-fall-as-investors-await-huangs-senate-hearing-5063926", "note": "Nvidia 150.57 (-0.76%), SOX +3.9%, S&P at 17x forward earnings"},
            {"name": "Reuters via Investing - Jobless claims drop to 57-1/2-year low", "url": "https://www.investing.com/news/economic-indicators/us-weekly-jobless-claims-decline-further-5064579", "note": "Claims 181,000, continuing claims 1.73 million, Challenger layoffs 75,321, payrolls consensus 90,000"},
            {"name": "CNBC - Treasury yields steady ahead of jobs data", "url": "https://www.cnbc.com/2026/12/03/treasury-yields-bonds-fed.html", "note": "10-year 5.093%, 2-year 4.877%, 30-year 5.427%"},
            {"name": "TreasuryBonds.com - Bond market wrap-up, Dec 3", "url": "https://treasurybonds.com/news/2026-12-03-bond-market-wrap-up-treasuries-hold-steady-ahead-of-the-november-jobs-report/", "note": "Dollar index 105.05, WTI 84.37, gold 3,771.10"},
            {"name": "Adobe - US Cyber Monday hits record $15.6 billion", "url": "https://news.adobe.com/news/2026/12/us-cyber-monday-hits-record", "note": "Cyber Monday $15.6bn (+9.5%), Cyber Week $48.6bn, AI traffic +91%"},
            {"name": "Yonhap - Bitcoin plunges on Big Tech quantum statement", "url": "https://www.yna.co.kr/view/AKR20261203193600002", "note": "Bitcoin -11.88% on CoinMarketCap at 8:35 p.m. KST, eight companies' statement"},
        ],
    },
    "zh": {
        "title": "沪指微跌0.1%，化工涨停与半导体承压的同一交易日 - 12月4日产业十二条",
        "deck": "沪指跌0.10%至3,664.02点，创业板跌0.80%，两市成交1.63万亿元。化工股大面积涨停，半导体受美国管制预期拖累；财新服务业PMI升至51.4，比亚迪11月销量50.02万辆创新高。",
        "summary": [
            "沪指跌0.10%至3,664.02点，深成指跌0.25%，创业板跌0.80%，成交1.63万亿元、缩量1,900亿元，但上涨个股超过3,500只。",
            "财新服务业PMI升至51.4，就业分项七个月来首次收缩；官方制造业PMI仍为49.4，高技术制造业50.9连续22个月扩张。",
            "比亚迪11月新能源车销量50.02万辆、纯电32.25万辆创新高，整体乘用车零售同比下降24%；人民币中间价升至6.7052。",
        ],
        "tags": ["上证指数", "财新PMI", "比亚迪", "乘用车零售", "人民币", "房地产", "301调查", "半导体", "化工", "产业十二条"],
        "cover": {"label": "産業 12", "word": "每日"},
        "coverImage": "assets/img/articles/industry-daily-12-20261204.zh.jpg",
        "readMinutes": 8,
        "author": "洞察简报编辑部",
        "authorRole": "产业与政策组",
        "body": zh_body,
        "disclaimer": "本文整理2026年12月4日上午以前公开的资料，不构成投资建议。美国301调查结果、关税休战延期以及中央经济工作会议的政策取向都可能改变文中的数字与判断。",
        "factCheck": {
            "title": "事实核查与来源",
            "note": "指数、成交额与汇率来自交易所和中国外汇交易中心12月3日数据；财新服务业PMI来自12月3日发布，官方PMI来自国家统计局11月30日发布；比亚迪销量来自公司11月产销快报，乘用车零售与批发来自乘联分会预估。百强房企销售额存在中指研究院与CREIS两个口径，本文分别注明，两者不可直接相加。美国301调查可能加征的7.5%关税为媒体报道，尚未正式公布；关税休战期限为2027年1月10日。英伟达芯片流入中国的细节来自公开听证与报道，具体数量未披露。",
            "sources": [
                {"name": "指数", "note": "上海证券交易所、深圳证券交易所2026-12-03收盘"},
                {"name": "PMI", "note": "国家统计局2026-11-30；财新/S&P Global 2026-12-03"},
                {"name": "汇率", "note": "中国外汇交易中心2026-12-03中间价；在岸16:30收盘"},
                {"name": "汽车", "note": "比亚迪2026年11月产销快报；乘联分会2026-12-02预估"},
                {"name": "房地产", "note": "中指研究院2026-11-30；CREIS 11月数据（摩根大通整理）"},
            ],
        },
        "sources": [
            {"name": "东方财富 - 收盘：沪指跌0.1%，化工股爆发", "url": "https://finance.eastmoney.com/a/202612033946499243.html", "note": "沪指3,664.02(-0.10%)，深成指11,035.2(-0.25%)，创业板2,464.51(-0.8%)，成交1.63万亿"},
            {"name": "中国新闻网 - 12月3日人民币对美元中间价6.7052", "url": "https://www.chinanews.com.cn/cj/2026/12-03/10741774.shtml", "note": "中间价6.7052，上调27个基点"},
            {"name": "人民网日文版 - 11月制造业PMI 49.4", "url": "https://j.people.com.cn/n3/2026/1201/c94476-20524786.html", "note": "生产50.5，新订单49.4，高技术制造业50.9"},
            {"name": "比亚迪 - 2026年11月产销快报", "url": "http://static.cninfo.com.cn/finalpage/2026-12-02/1225701659.PDF", "note": "新能源车500,170辆，纯电322,520辆，出口172,834辆"},
            {"name": "观点网 - 乘联分会11月新能源乘用车批发预估185万辆", "url": "https://www.guandian.cn/article/20261203/637485.html", "note": "零售169.3万辆(-24%)，批发263.9万辆(-12%)，比亚迪49.31万辆"},
            {"name": "中国金融信息网 - 1至11月百强房企销售额2兆7,730.7亿元", "url": "https://www.cnfin.com/kx/detail/20261130/4502416_1.html", "note": "同比降幅收窄0.4个百分点，千亿房企7家"},
            {"name": "Investing.com - 财新中国服务业PMI 11月升至51.4", "url": "https://jp.investing.com/news/economic-indicators/article-1777580", "note": "综合产出52.3，就业自4月以来首次收缩"},
        ],
    },
    "ja": {
        "title": "977円高の中身と161円台 — 12月4日 産業デイリー12選",
        "deck": "日経平均は977円高の6万1,609円で6日続伸。グーグルの170億ドル計画で半導体・電線株が買われ、長期金利は2.755%、円は一時161円台半ば。11月の新車販売は3.6%減、消費者態度指数は34.5に低下した。",
        "summary": [
            "日経平均は61,609.90円（+977.17円）で6日続伸、TOPIXは3,985.45（+1.74%）。アドバンテスト、ソフトバンクG、東エレクの3社で813円を押し上げた。",
            "グーグルがジョージア州に170億ドルを投じるデータセンター計画を発表。長期金利は2.755%へ上昇し、円は一時161円台半ば、片山財務相はベセント長官と為替で連携を確認した。",
            "11月の国内新車販売は3.6%減の35万6,247台、消費者態度指数は34.5。7〜9月期の設備投資は5.4%増、社債残高を2031年度に300兆円へ倍増する計画が報じられた。",
        ],
        "tags": ["日経平均", "半導体", "データセンター", "円安", "長期金利", "法人企業統計", "新車販売", "消費者態度指数", "設備投資減税", "産業デイリー"],
        "cover": {"label": "産業 12", "word": "デイリー"},
        "coverImage": "assets/img/articles/industry-daily-12-20261204.ja.jpg",
        "readMinutes": 8,
        "author": "インサイト・ブリーフ編集部",
        "authorRole": "産業・政策チーム",
        "body": ja_body,
        "disclaimer": "本記事は2026年12月4日午前までに公表された資料を整理したもので、投資勧誘ではありません。米雇用統計、日銀の12月会合、税制改正大綱の内容により数字と解釈は変わり得ます。",
        "factCheck": {
            "title": "ファクトチェックと出典",
            "note": "株価と為替は2026年12月3日の東京市場終値、金利は新発10年債（384回債）の終値利回りです。法人企業統計は12月1日発表の速報で、12月8日のGDP改定値とは別物です。11月の新車販売は自販連・全軽自協の統計、消費者態度指数は内閣府12月2日発表、設備投資減税と社債300兆円計画は報道段階です。円の161円台半ばは取引時間中の高値で、15時時点は160.94円。グーグルの投資額は同社発表の170億ドル。米国の11月雇用統計は12月4日22時30分（日本時間）発表予定で、本稿時点では結果が出ていません。",
            "sources": [
                {"name": "市場", "note": "日経平均プロフィル 2026-12-03 / 日本経済新聞 大引け / トレーダーズ・ウェブ"},
                {"name": "為替・金利", "note": "財務省市況 / 日本経済新聞 債券15時 / 中日新聞"},
                {"name": "統計", "note": "法人企業統計 2026年7〜9月期 / 消費動向調査 11月 / 自販連・全軽自協 11月"},
                {"name": "政策", "note": "財務省 日米財務大臣会談 2026-12-03 / 時事通信 税制 / 日本経済新聞 社債"},
            ],
        },
        "sources": [
            {"name": "日経平均プロフィル - 日次サマリー 2026年12月3日", "url": "https://indexes.nikkei.co.jp/nkave/archives/summary?dt=20261203&idx=nk225", "note": "61,609.90（+977.17, +1.61%）、高値61,773.01"},
            {"name": "日本経済新聞 - 日経平均大引け 6日続伸 977円高", "url": "https://www.nikkei.com/article/DGXZQOFL035JB0T01C26A2000000/", "note": "グーグルのデータセンター計画、AI・半導体株に買い"},
            {"name": "産経ニュース - 東証続伸、終値977円高", "url": "https://www.sankei.com/article/20261203-J2IPR4HVVRNEBI4ILY2HSGDN2M/", "note": "TOPIX 3,985.45、出来高26億6,752万株"},
            {"name": "財務省 - 日米財務大臣会談（令和8年12月3日）", "url": "https://www.mof.go.jp/policy/international_policy/convention/dialogue/20261203171208.html", "note": "為替を含む市場動向で高い警戒感をもって連携、8月のプレス声明のライン"},
            {"name": "日本経済新聞 - 債券15時 長期金利2.755%に上昇", "url": "https://www.nikkei.com/article/DGXZQOFL035NV0T01C26A2000000/", "note": "10年債入札「やや弱め」、前日比+0.035%"},
            {"name": "日本経済新聞 - 設備投資5.4%増、7四半期連続プラス", "url": "https://www.nikkei.com/article/DGXZQOUA304DO0Q6A131C2000000/", "note": "14兆5,482億円、経常利益30兆8,362億円（+12.0%）"},
            {"name": "時事ドットコム - 中小設備投資減税の対象拡充", "url": "https://www.jiji.com/jc/article?g=pol&k=2026120300131", "note": "売上高100億円超→10億円超、期限2年延長"},
            {"name": "日本経済新聞 - 社債倍増300兆円規模", "url": "https://www.nikkei.com/article/DGXZQOUA026CF0S6A201C2000000/", "note": "2031年度までに300兆円規模、官民協議会は2027年2月めど"},
        ],
    },
}

out = os.path.join(ROOT, "data", "i18n-articles", f"{AID}.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)

for lang in ("en", "zh", "ja"):
    t = doc[lang]["title"] + "\n" + doc[lang]["body"]
    hangul = [c for c in t if "\uac00" <= c <= "\ud7a3"]
    print(lang, "chars:", len(doc[lang]["body"].replace("\n", "")), "hangul:", len(hangul),
          "h2:", doc[lang]["body"].count("\n## "), "cardnews:", ":::cardnews 2026-12-04" in doc[lang]["body"])
print("sourceHash:", doc["sourceHash"])
