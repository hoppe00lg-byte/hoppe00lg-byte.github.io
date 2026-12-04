#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「全体産業デイリー12選」2026-12-05 — en/zh/ja 版を直接書きます（翻訳ではなく各市場の記事）。"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "industry-daily-12-20261205"
HASH = "a6b40a1c9bad"

en_body = """US stocks gave back the week's gains on Dec 4, and the trigger was not the jobs report. The S&P 500 fell 1.47% to 7,297.07, the Nasdaq 2.37% to 24,186.78 and the Dow 0.77% to 50,760.79 after the Wall Street Journal reported that OpenAI ended November roughly 20% short of its internal fourth-quarter revenue target, and Semafor reported that Nvidia would likely delay its quarterly filing. Payrolls then fell 6,000 against a forecast of +90,000, which pulled Treasury yields lower rather than pushing stocks further down. This page collects the twelve numbers that closed the week on Dec 5.

:::cardnews 2026-12-05

## The AI trade lost its growth assumption, not its revenue

The distinction matters. OpenAI's annualised revenue was about 50 billion dollars at the end of November, roughly where it stood at the end of September, so the company is still enormous and still growing from a large base. What stopped is the rate of growth that the data-centre build-out is financed against. The company has said it plans about 750 billion dollars of infrastructure spending through 2030, including Stargate with SoftBank and Oracle.

The market repriced the financing leg first. Oracle fell 9.5% to its lowest level in more than three years, and CoreWeave, Nebius and IREN each lost more than 11% in a single session because they borrow against contracted AI capacity. Nvidia fell 7.81% to 138.81 dollars on the filing report; the PHLX Semiconductor Index dropped 6.4% but remains up 32% this year. Server makers Super Micro and Dell both lost more than 5%.

Breadth was not the problem. Advancing issues outnumbered decliners 1.3 to 1 within the S&P 500, and six of eleven sectors fell, led by information technology at -3.8%. The index lost ground because its heaviest members did.

## A jobs report the Fed cannot fully ignore

November payrolls fell by 6,000, against a Reuters consensus of +90,000, and October was revised down to 144,000 from 165,000. The unemployment rate fell to 4.0% from 4.1% for the wrong reason: the labour force shrank. Average hourly earnings rose 3.0% year on year, which suggests wages are not adding to inflation.

> "Our takeaway is that labor market conditions remain healthy. We don't think this morning's numbers will impact next week's FOMC meeting, where we look for a unanimous decision to hike the funds rate 25 basis points."
> - Michael Feroli, chief US economist, JPMorgan, Dec 4

Traders still price a quarter-point increase at the Dec 8-9 meeting, taking the target range to 4.00-4.25%, but they have cut the number of 2027 hikes they expect from three to two. October core PCE inflation was 3.3%, so the Fed is tightening into a slowing labour market rather than an overheating one.

| Gauge | Dec 4 close | Change |
| --- | --- | --- |
| S&P 500 | 7,297.07 | -108.91 (-1.47%) |
| Nasdaq | 24,186.78 | -2.37% |
| Dow | 50,760.79 | -396.08 (-0.77%) |
| US 10-year | 5.014% | -6.6bp |
| WTI (Jan) | 83.15 dollars | -1.21 (-1.43%) |
| Gold (spot) | 3,728.51 dollars | -0.1% (week +2%) |

## Three assets, three different questions

Oil fell on supply rather than on geopolitics. January WTI settled 1.43% lower at 83.15 dollars and February Brent 1.41% lower at 91.63, leaving Brent down about 4% for the week. A 3.3 million-barrel build in US crude inventories and record domestic output outweighed Middle East risk. The Brent-WTI spread narrowed to 8.48 dollars, which helps Asian refiners and hurts US shale hedges.

Gold rose about 2% over the week to 3,728.51 dollars an ounce even as the dollar index held near 105 and Treasury yields stayed above 5%. That combination usually does not happen unless investors are buying insurance rather than duration. The trigger was a warning from the NSA, CISA and the White House cyber office that AI advances could threaten widely used encryption, echoed by eight large technology firms. Banks that had planned to migrate to post-quantum cryptography by 2035 are now reassessing that timetable.

Bitcoin fell below 50,000 dollars for the first time in two years, trading at 48,256 after touching 47,468, and lost about 15% on the week for a ninth consecutive weekly decline. It is roughly 61% below the record above 126,000 dollars set in October 2025. Glassnode put Thursday's realised losses at about 4 billion dollars, the largest capitulation day on record.

## The onshoring plan that was withdrawn

SK Hynix's US subsidiary Solidigm dropped a plan to build two NAND plants in Marcy, New York, at a cost of 45 billion dollars, Reuters reported on Dec 4. Governor Kathy Hochul's office confirmed the decision and said it was unfortunate that the administration could not clear a path for the investment. The company had sought US export licences to add equipment at its Dalian plant in China before proceeding with the US project; those licences have not been granted, and the NAND market has slowed.

This is the first large memory investment to be cancelled rather than delayed in this cycle, and it cuts against the tariff logic that pushed chipmakers toward US capacity. For equipment suppliers and for New York's construction pipeline, the effect is immediate; for the memory cycle, it removes about 45 billion dollars of future supply that the market had been pricing.

## What the weekend changes

Nothing trades until Monday, but the questions are set. The FOMC decision on Dec 9 and the dot plot matter more than the hike itself: two hikes in 2027 is the market's base case, and three would be hawkish. November CPI lands Dec 10 and Broadcom reports in the same week, which puts AI demand and inflation in the same 48 hours. Korea's first-ten-days export figures on Dec 11 will show whether the semiconductor price cycle is still climbing after a month in which chip exports reached 62.98 billion dollars, 51.8% of the country's total."""

zh_body = """12月4日，A股三大指数集体回调，创业板指收在当日最低。沪指跌1.24%报3,618.69点，深成指跌3.03%报10,701.06点，创业板指跌4.48%报2,354.09点。转折点在上午11时前后：华尔街日报报道OpenAI四季度收入低于内部目标，纳斯达克100期货下跌约2%，亚洲市场同步走弱。同日美国11月非农就业减少6,000人，10年期美债收益率降至5.014%。本文以12月4日收盘数据，整理下周一开盘前的十二条线索。

:::cardnews 2026-12-05

## 一条报道击穿四个市场

消息本身并不复杂：OpenAI在11月底的年化收入约500亿美元，与9月底基本持平，比内部四季度目标低约20%。但这条消息在首尔时间上午11时前后传出后，纳指期货跌约2%，韩国综指从5,682.55点跌至5,241.55点，日经平均从62,157点跌至59,944点，沪指与深成指分别跌1.24%和3.03%。原因是同一条逻辑：过去两年亚洲科技股的估值，建立在北美数据中心资本开支继续加速的假设上。

A股的跌幅结构说明了这一点。创业板指跌4.48%，北证50跌5.73%，而下跌家数达5,096只；与此同时白酒涨2.23%、银行板块收红。中际旭创、新易盛单日成交额均超过200亿元，说明换手集中在算力硬件上，而不是全面撤离。

| 指数 | 12月4日收盘 | 涨跌 |
| --- | --- | --- |
| 上证指数 | 3,618.69 | -45.33 (-1.24%) |
| 深证成指 | 10,701.06 | -334.14 (-3.03%) |
| 创业板指 | 2,354.09 | -110.42 (-4.48%) |
| 科创50 | 1,361.08 | -1.60% |
| 北证50 | - | -5.73% |

## 成交放量，资金在同一市场内换仓

沪深京三市成交额2.0401万亿元，比前一交易日增加3,958亿元，属于放量下跌；涨停家数从88家降至37家，最高连板从6板降至3板。放量与跌停结构同时出现，意味着卖盘是主动的。ETF当日成交6,408.50亿元，增加1,115.15亿元，说明部分资金通过指数工具承接，而不是离场。

宏观数据给出的画面同样是“生产回来了、需求没有”。11月制造业PMI为49.4%，升0.1个百分点，生产指数升0.7个百分点至50.5%，新订单指数持平于49.4%，新出口订单指数升0.2个百分点至48.9%。高技术制造业PMI为50.9%，连续22个月扩张；出厂价格指数降5.4个百分点至46.3%，为年内新低。产需缺口从-0.4个百分点扩大到-1.1个百分点，产成品库存指数从47.5%升至48.9%——这是被动补库的早期信号。

## 政策的两条线：托底与定调

第一条线是流动性。人民银行12月4日开展8,000亿元买断式逆回购，期限3个月（91天），到期日2027年3月5日，覆盖跨年与春节。第二条线是资金。彭博汇总数据显示，国有背景资金11月买入约640亿美元ETF，为2024年有统计以来最高；11月27日国务院常务会议新闻稿首次出现“国家队”表述。

定调在12月上旬。中央经济工作会议将为2027年定方向，高盛等机构预计增长目标设在4.5%左右，略低于今年的4.5%至5%；彭博分析认为，在美国收紧AI芯片出口的背景下，明年重心可能更偏向科技自主。如果目标下调0.5个百分点，财政与货币的力度会随之改变，这是本月最值得等的一句话。

## 硬科技指数与国产算力

恒生科技指数成分股由30只增至50只，12月7日生效，是该指数2020年推出以来最大调整。新纳入半导体、机器人及新能源硬件公司，包括宁德时代、立讯精密、中际旭创，券商测算被动配置需求约291亿港元。指数从“互联网”变成“硬科技”，被动资金的买入标的也随之改变。

国产模型在另一条路上推进。MiniMax发布M4，总参数2.74万亿，已在华为昇腾950DT和阿里平头哥真武M890超节点上完成推理部署，训练尚未在国产芯片上完成。该模型通过压缩缓存体积、把存储压力转移到廉价SSD，降低对HBM的依赖。与此同时，港交所发布文件，讨论在开市前增设上午6时至9时的早间交易时段、收市后增设下午6时至凌晨1时的晚间时段，以便接住欧美时段的中国资产交易。

## 下周一开盘前要看的三件事

第一，12月8至9日美联储会议，25bp加息已被充分定价，真正的变量是点阵图显示2027年加息两次还是三次。第二，12月10日美国11月CPI，若核心通胀仍停在3.3%附近，风险资产的压力不会解除。第三，12月11日中国11月贸易数据，市场需要确认AI相关出口是否仍在拉动整体增速。三条线索中任何一条转向，都会先反映在创业板和半导体设备上，而不是上证指数。"""

ja_body = """4日の東京市場は7営業日ぶりに反落した。日経平均株価は前日比1,665円17銭（2.70%）安の5万9,944円73銭で、1週間ぶりに6万円を割れた。取引時間中の高値は6万2,157円84銭、安値は5万9,748円54銭で、下げ幅は一時1,800円を超えた。きっかけは日本ではなく、午前11時ごろに届いた米国の報道だった。本稿は12月4日終値で、週末と来週の焦点を12本に整理する。12月5日は休場である。

:::cardnews 2026-12-05

## 一本の報道が四つの市場を同時に動かした

米ウォールストリート・ジャーナルは、オープンAIの11月末時点の年換算売上高が約500億ドルで9月末とほぼ同じ水準になり、社内の第4四半期目標を約20%下回っていると報じた。同時刻にロイターなどが伝えたエヌビディアの四半期報告書提出遅延の観測も重なり、ナスダック100先物は約2%下落。韓国総合株価指数は5,682.55から5,241.55へ、上海総合は1.24%、深セン成分は3.03%下落し、東京も朝高から一転して全面安となった。

東京ではソフトバンクグループが一時10%安まで売られ、キオクシアも前場の上昇を返した。東証プライムの値下がり銘柄数は値上がりを大きく上回った。オープンAIに出資する企業が国内に上場していることが、日本のAIリスクを最も直接的な形で表した一日である。

## 半導体と電力、企業側の材料

キオクシアは最大2.2兆円の自社株買いを発表した。米国上場と株主還元を同時に進める狙いで、発表は4日15時43分。株価は前場に一段高となったあと、後場のAI株安に巻き込まれた。ルネサスエレクトロニクスはシャープの亀山第2工場を買収する方向で調整に入り、液晶パネルの工場をAI向け半導体の拠点に転換する。一方でラピダスは、主力の高性能AI半導体の量産開始が2028年度以降になる見通しを示した。先行顧客向けの27年度計画は維持する。

東京電力は原発を除く事業を新会社に移し、外部資本の過半出資を受け入れる方向で提携協議に入った。国は黄金株を保有して重要決定への拒否権を残す枠組みが想定されている。政府は南鳥島周辺のレアアース開発に2027年度から5年間で3,000億円を投じる方針も固めた。

| 指標 | 12月4日 | 前日比 |
| --- | --- | --- |
| 日経平均 | 59,944.73 | -1,665.17 (-2.70%) |
| JPX日経400 | 35,724 | -543 |
| 長期金利 | 2.755% | -0.025 |
| ドル円 | 160.60 | -0.23円（12/5 5:50） |
| WTI（1月物） | 83.07ドル | -1.29 (-1.52%) |

## 円・金利・財政のねじれ

円相場は1ドル160円台で推移した。片山さつき財務相は3日深夜にベセント米財務長官とオンライン会談し、円安について「躊躇なく断固たる措置を取る」と述べ、介入を辞さない姿勢を示した。2日のニューヨーク市場では一時161円41銭を付けており、7月31日には約28年ぶりの円買い協調介入に踏み切った経緯がある。会談後の円買いは広がらず、4日も160円台後半での取引が続いた。

長期金利は2.755%へ低下し、財務省は10年物国債の表面利率を2.8%に引き下げた。同じ日に政府は令和9年度予算編成の基本方針を閣議決定し、「責任ある積極財政元年」を掲げた。片山財務相は消費税引下げ分の1%支援金を含む4.2兆円を、税外収入や基金返納、補正予算依存からの脱却で賄う考えを示している。金利が下がる局面で歳出を増やす設計であり、財源の内訳が1〜2週間で示されるかが焦点になる。

## 米雇用と来週の焦点

米労働省が4日発表した11月の非農業部門雇用者数は6,000人減で、市場予想の9万人増に反して減少した。10月分は16万5,000人から14万4,000人へ下方改定された。失業率は4.1%から4.0%へ低下したが、労働参加の縮小によるものだ。平均時給は前年比3.0%増にとどまり、賃金からのインフレ圧力は弱い。

市場は12月8〜9日のFOMCでの25bp利上げを織り込み、政策金利は4.00〜4.25%になる見通しだ。焦点は声明と点字図表で、2027年の利上げ回数が2回か3回かで株と為替の反応が変わる。10日には米11月CPI、11日には韓国の12月上旬輸出統計が発表され、週前半にはブロードコムの決算も控える。AI需要と物価が同じ週に確認されることになる。

ビットコインは4日に15%下落し、一時4万7,468ドルまで売られた。5万ドル割れは2年ぶりで、週間では9週連続安となり2022年5月の記録に並ぶ。米政府機関と大手テック8社が次世代暗号への移行を求めたことが引き金で、暗号資産固有の事故ではない点が今回の特徴である。"""

doc = {
    "articleId": AID,
    "lang": "en",
    "sourceHash": HASH,
    "generatedAt": "2026-12-05T07:50:00+09:00",
    "note": "Written separately for each market. Dec 5 is a Saturday, so all figures are Dec 4 closes.",
    "en": {
        "title": "A $50bn revenue miss, a 6,000 job loss and a $45bn fab withdrawn - Dec 5 industry dozen",
        "deck": "The S&P 500 fell 1.47% and the Nasdaq 2.37% after OpenAI was reported to be about 20% short of its revenue target and Nvidia of delaying its 10-Q. Payrolls fell 6,000, the 10-year yield dropped to 5.014%, gold gained 2% on the week and bitcoin broke below 50,000 dollars.",
        "summary": [
            "The S&P 500 fell 1.47% to 7,297.07 and the Nasdaq 2.37% to 24,186.78 on Dec 4, erasing the week's gain, while six of eleven sectors fell and information technology lost 3.8%.",
            "November payrolls fell 6,000 against a forecast of +90,000 and the unemployment rate dropped to 4.0% on a smaller labour force; traders still expect a 25bp hike on Dec 9 but cut 2027 hikes to two.",
            "SK Hynix's Solidigm withdrew a $45 billion NAND plant in upstate New York, and bitcoin fell below 50,000 dollars for the first time in two years as AI-encryption fears spread.",
        ],
        "tags": ["S&P 500", "Nasdaq", "Nvidia", "OpenAI", "Oracle", "payrolls", "Federal Reserve", "Treasury yields", "WTI", "gold", "bitcoin", "post-quantum cryptography", "SK Hynix", "Solidigm"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261205.en.jpg",
        "readMinutes": 9,
        "author": "Insight Brief Editorial",
        "authorRole": "Industry & Policy Desk",
        "body": en_body,
        "disclaimer": "This article summarises data published up to the morning of Dec 5, 2026 and is not investment advice. The Dec 9 Fed decision and dot plot, November CPI on Dec 10 and Korea's early-December export data on Dec 11 may change the figures and the reading.",
        "factCheck": {
            "title": "Fact check and sources",
            "note": "All prices are Dec 4 closes, the last session of the week; US markets are shut on Saturday. The 10-year yield at 5.014% is the Dec 4 New York close and traded around 5.04% intraday. Payrolls, the unemployment rate and average hourly earnings are from the BLS release on Dec 4 and October was revised to 144,000 from 165,000. OpenAI's 50 billion dollar annualised revenue and the 20% shortfall come from Wall Street Journal reporting and have not been confirmed by the company; Nvidia's filing delay is from Semafor and has not been confirmed. The Solidigm withdrawal is from Reuters with confirmation from Governor Hochul's office; SK Hynix said no plan is finalised. Bitcoin prices are CoinMetrics and CoinDesk quotes at the Dec 4 New York close. The comparison order follows the Dec 4-5 top-item lists of the Wall Street Journal, Reuters, CNBC and AP, with each figure re-checked against the primary release.",
            "sources": [
                {"name": "Markets", "note": "NYSE/Nasdaq Dec 4 closes, US Treasury yields, CME FedWatch"},
                {"name": "Data", "note": "BLS November employment situation (Dec 4), EIA weekly inventories (Dec 2)"},
                {"name": "Corporate", "note": "WSJ and Semafor reports (Dec 3-4), Reuters on Solidigm (Dec 4), CNBC on gold and bitcoin"},
            ],
        },
        "sources": [
            {"name": "Reuters - Wall Street records sharp drop as Nvidia sparks fresh AI worries (Dec 4, 2026)", "url": "https://www.investing.com/news/economy-news/wall-st-futures-retreat-as-openai-report-rekindles-ai-concerns-5066825", "note": "S&P 500 7,297.07 (-1.47%), Nasdaq 24,186.78 (-2.37%), Dow 50,760.79 (-0.77%), Nvidia -7.81%"},
            {"name": "Reuters - Soft November jobs report complicates Fed math (Dec 4, 2026)", "url": "https://www.investing.com/news/economic-indicators/instant-view-soft-november-jobs-report-complicates-fed-math-5067510", "note": "Payrolls -6,000, October revised to 144,000, unemployment 4.0%, 10-year 5.04% intraday"},
            {"name": "CNBC - Oil falls after US employment declines, crude inventories build (Dec 4, 2026)", "url": "https://www.cnbc.com/2026/12/04/oil-prices-brent-wti.html", "note": "WTI 83.15 (-1.43%), Brent 91.63 (-1.41%), Brent -4% on the week"},
            {"name": "CNBC - Gold heads for second weekly gain as weak US jobs data eases higher-rate worries (Dec 4, 2026)", "url": "https://www.cnbc.com/2026/12/04/gold-eases-as-dollar-firms-ahead-of-us-payrolls-data.html", "note": "Spot gold 3,728.51 (-0.1%), February futures 3,753.30, +2% on the week"},
            {"name": "CNBC - Bitcoin drops below $50,000 for the first time in 2 years (Dec 4, 2026)", "url": "https://www.cnbc.com/2026/12/04/bitcoin-price-today-quantum-fears.html", "note": "Bitcoin 48,256, low 47,468, Glassnode $4bn realised losses"},
            {"name": "CNBC/Reuters - SK Hynix drops $45 billion NAND factory plan in upstate New York (Dec 4, 2026)", "url": "https://www.cnbc.com/2026/12/04/sk-hynix-drops-45-billion-factory-plan-in-upstate-new-york.html", "note": "Solidigm, Marcy NY, Dalian equipment licences, Hochul spokesperson confirmation"},
            {"name": "AP - How major US stock indexes fared Friday 12/4/2026", "url": "https://apnews.com/article/stocks-dow-nasdaq-wall-street-3bc4ddd96bd53fd0f3b81dafae86ad06", "note": "Weekly performance: S&P and Dow flat, Nasdaq +0.2%"},
        ],
    },
    "zh": {
        "title": "沪指跌1.24%、创业板跌4.48%，OpenAI收入缺口击穿算力板块 - 12月5日产业十二条",
        "deck": "12月4日A股三大指数集体回调，创业板指收在当日最低，成交放量至2.04万亿元。触发点是上午11时前后关于OpenAI四季度收入低于内部目标的报道；同日美国11月非农减少6,000人，10年期美债收益率降至5.014%。",
        "summary": [
            "沪指跌1.24%报3,618.69点，深成指跌3.03%，创业板指跌4.48%并收在当日最低，全市场5,096只个股下跌，成交额2.04万亿元、放量3,958亿元。",
            "11月制造业PMI为49.4%，生产指数回到50.5%而新订单持平49.4%，产需缺口扩大到-1.1个百分点；央行12月4日开展8,000亿元买断式逆回购。",
            "恒生科技指数扩容至50只、12月7日生效；中央经济工作会议将于12月上旬召开，2027年增长目标或设在4.5%左右。",
        ],
        "tags": ["上证指数", "创业板指", "成交额", "PMI", "央行", "逆回购", "人民币", "国家队", "中央经济工作会议", "恒生科技指数", "MiniMax", "港交所"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261205.zh.jpg",
        "readMinutes": 8,
        "author": "Insight Brief 编辑部",
        "authorRole": "产业与政策组",
        "body": zh_body,
        "disclaimer": "本文整理的是截至2026年12月5日上午公开的资料，不构成投资建议。美联储12月8至9日会议与点阵图、12月10日美国11月CPI、12月11日中国11月贸易数据公布后，数字与判断可能变化。",
        "factCheck": {
            "title": "事实核查与来源",
            "note": "12月5日为周六休市，所有指数、成交额、汇率均为12月4日收盘值。成交额2.0401万亿元与增加3,958亿元来自交易所与东方财富汇总，不同终端存在数千万元级差异。涨停家数88家降至37家为同花顺统计。11月PMI为国家统计局11月30日发布。央行8,000亿元买断式逆回购为人民银行12月3日公告、12月4日操作、期限91天。“国家队”11月买入约640亿美元ETF为彭博汇总数据，非官方披露。人民币6.6710为12月4日16时30分在岸收盘价。恒生科技指数调整于12月7日生效，291亿港元为券商测算的被动配置需求，不是确定流入。中央经济工作会议的具体日期与2027年增长目标尚未公布，文中4.5%为高盛等机构预测。",
            "sources": [
                {"name": "行情", "note": "上交所、深交所、港交所2026-12-04收盘，同花顺、东方财富汇总"},
                {"name": "宏观", "note": "国家统计局11月PMI（11/30），人民银行公开市场公告（12/3）"},
                {"name": "政策与预期", "note": "国务院常务会议（11/27），彭博、高盛、财新（12/4）"},
            ],
        },
        "sources": [
            {"name": "新浪财经/东方财富 - ETF市场日报：三大指数放量回调（2026-12-04）", "url": "https://finance.sina.com.cn/roll/2026-12-04/doc-inkaycth9863706.shtml", "note": "沪指3,618.69(-1.24%)、深成指10,701.06(-3.03%)、创业板2,354.09(-4.48%)、成交2.04万亿元"},
            {"name": "同花顺 - 涨停复盘：创业板指冲高回落跌超4%（2026-12-04）", "url": "https://yuanchuang.10jqka.com.cn/20261204/c682549347.shtml", "note": "5,096只下跌、涨停37家、北证50跌5.73%"},
            {"name": "新华网 - 11月PMI出炉 新动能韧性凸显（2026-12-01）", "url": "https://www.news.cn/20261201/9188b160eaef4b379b151f8b1298dc8a/c.html", "note": "制造业PMI 49.4%、生产50.5%、新订单49.4%、高技术50.9%"},
            {"name": "新华财经 - 新华财经早报：12月4日", "url": "https://www.cnfin.com/gs-lb/detail/20261204/4504365_1.html", "note": "央行8,000亿元买断式逆回购、民营企业项目推介901亿元、港交所交易时段讨论"},
            {"name": "财新网 - 11月统计局制造业PMI微升至49.4（2026-11-30）", "url": "https://economy.caixin.com/news/", "note": "生产指数重回扩张、出厂价格降至46.3%、建筑业回升"},
            {"name": "经济日报/联合报 - 陆将召开中央经济工作会议（2026-12-04）", "url": "https://money.udn.com/money/story/5603/9920886", "note": "2027年增长目标4.5%左右、国家队11月ETF买入约640亿美元、恒生科技扩容、11月物流指数50.9%"},
            {"name": "澎湃新闻 - 财经频道（2026-12-04）", "url": "https://www.thepaper.cn/channel_25951", "note": "比特币跌破5万美元、纽约股市三大股指下跌、国际油价下跌"},
        ],
    },
    "ja": {
        "title": "6万円割れと1,665円安、片山発言と「積極財政元年」 — 12月5日 産業デイリー12選",
        "deck": "日経平均は1,665円17銭（2.70%）安の5万9,944円73銭で7営業日ぶりに反落し、1週間ぶりに6万円を割れた。きっかけは午前11時ごろの米メディア報道だった。円は160円台、長期金利は2.755%へ低下し、政府は令和9年度予算編成方針を閣議決定した。",
        "summary": [
            "日経平均は2.70%安の5万9,944円73銭で7営業日ぶりに反落し、下げ幅は一時1,800円を超えた。ソフトバンクグループは一時10%安、半導体・AI関連が全面安となった。",
            "米11月雇用統計は6,000人減で市場予想に反して減少し、失業率は4.0%へ低下。市場は12月8〜9日のFOMCで25bp利上げを織り込み、2027年の利上げ回数を2回に減らした。",
            "政府は令和9年度予算編成の基本方針を決定し「責任ある積極財政元年」を掲げた。東電は外部資本の過半受け入れを検討し、国は黄金株を保有する枠組みとなる。",
        ],
        "tags": ["日経平均", "ソフトバンクグループ", "キオクシア", "ルネサス", "ラピダス", "東京電力", "ドル円", "長期金利", "予算編成", "米雇用統計", "FOMC", "ビットコイン"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261205.ja.jpg",
        "readMinutes": 8,
        "author": "インサイト・ブリーフ編集部",
        "authorRole": "産業・政策チーム",
        "body": ja_body,
        "disclaimer": "本記事は2026年12月5日午前までに公表された資料を整理したもので、投資勧誘ではありません。12月8〜9日のFOMCと点字図表、10日の米CPI、11日の韓国輸出統計により数字と解釈は変わり得ます。",
        "factCheck": {
            "title": "ファクトチェックと出典",
            "note": "12月5日は休場のため、株価・為替・金利はすべて直前取引日である12月4日の終値です。日経平均の高値6万2,157円84銭・安値5万9,748円54銭は日経平均プロフィルの日次データ、出来高31億5,000万株は時事通信の概算値です。ドル円160円60〜61銭は12月5日5時50分時点で、4日17時の東京市場は160円90銭台でした。片山財務相の発言は12月4日の記者団への発言、日米財務相会談は3日深夜で、7月31日の協調介入は政府公表に基づきます。長期金利2.755%は日本経済新聞の債券15時、10年債表面利率2.8%は財務省の入札結果です。キオクシアの自社株買い上限2.2兆円、ルネサスの亀山第2工場買収、ラピダスの量産時期、東電の資本受け入れ、南鳥島の3,000億円はいずれも報道段階で、会社・政府の正式発表とは表現が異なる場合があります。米雇用統計の6,000人減と10月の14万4,000人への改定は労働省の発表値です。オープンAIの売上高と目標未達は米紙報道で、同社は確認していません。",
            "sources": [
                {"name": "市場", "note": "日経平均プロフィル 2026-12-04 / 日本経済新聞 大引け・アクセスランキング"},
                {"name": "為替・金利", "note": "財務省 片山財務大臣会見（12/4）/ 日本経済新聞 債券・為替"},
                {"name": "統計", "note": "米労働省 雇用統計（12/4）/ 日本経済新聞 雇用"},
                {"name": "企業・政策", "note": "各社発表・報道（12/3〜4）、財務省 予算編成の基本方針"},
            ],
        },
        "sources": [
            {"name": "日経平均プロフィル - 日次サマリー 2026年12月4日", "url": "https://indexes.nikkei.co.jp/nkave/archives/summary?dt=20261204&idx=nk225", "note": "59,944.73（-1,665.17, -2.70%）、高値62,157.84、安値59,748.54"},
            {"name": "日本経済新聞 - 日経平均終値1665円安、6万円割れ（2026-12-04）", "url": "https://www.nikkei.com/article/DGXZQOUB03CK8TT01C26A2000000/", "note": "7営業日ぶり反落、下げ幅一時1,800円超、SBG10%安"},
            {"name": "日本経済新聞 - アクセスランキング（12/5 0:00更新）", "url": "https://www.nikkei.com/access/index/?bc=20261204&bd=hKijiNews", "note": "東電の過半出資、ルネサスによる亀山第2工場買収、キオクシア自社株買い2.2兆円、ラピダス量産先送り"},
            {"name": "財務省 - 片山財務大臣閣議後記者会見（令和8年12月4日）", "url": "https://www.mof.go.jp/public_relations/conference/my20261204.html", "note": "令和9年度予算編成の基本方針、「責任ある積極財政元年」、4.2兆円"},
            {"name": "産経ニュース - 円安に「断固たる措置」 介入示唆で市場牽制（2026-12-04）", "url": "https://www.sankei.com/article/20261204-7647GCJM4RJQPOV4JVDEA7U5TI/", "note": "日米財務相会談、161円41銭、7月31日の協調介入"},
            {"name": "NHKニュース - 株価 6万円割れ AI・半導体関連銘柄を中心に売り注文（2026-12-04）", "url": "https://news.web.nhk/newsweb/na/nd-20261204de86181", "note": "一時1,800円以上値下がり、半導体・AI関連に売り"},
            {"name": "四国新聞 - 経済（2026-12-04）", "url": "https://www.shikoku-np.co.jp/dg/list.aspx?dt=20261204&m=9", "note": "南鳥島レアアース3,000億円、東電提携協議、ラピダス量産28年度以降"},
        ],
    },
}

out = os.path.join(ROOT, "data", "i18n-articles", f"{AID}.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)

for lang in ("en", "zh", "ja"):
    t = doc[lang]["title"] + "\n" + doc[lang]["body"]
    hangul = [c for c in t if "\uac00" <= c <= "\ud7a3"]
    print(lang, "chars:", len(doc[lang]["body"].replace("\n", "")), "hangul:", len(hangul),
          "h2:", doc[lang]["body"].count("\n## "), "cardnews:", ":::cardnews 2026-12-05" in doc[lang]["body"])
print("sourceHash:", doc["sourceHash"])
