#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 산업 데일리 12선 — 외국어 원고(en·zh·ja) 생성."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))

en_body = """US stocks rose on Dec 16 for the first time in three days, and the reason mattered more than the size. The S&P 500 climbed 1.17% to 6,974.08, the Nasdaq Composite added 1.48% to 23,448.50 and the Dow rose 0.43% to 47,916.42, as chipmakers and other AI-linked companies led. It was the index's biggest gain since the session after Thanksgiving. The same session lifted the 10-year Treasury yield to 4.889% and the dollar index to 106.59, its highest since early March 2025. Oil rose 3% after four tankers exploded near the Strait of Hormuz.

:::cardnews 2026-12-17

## The rally came with a higher discount rate

The move reversed a pattern that had held for three sessions: US indexes climbed in the morning and handed the gains back by the close. On Dec 16 they finished near the day's highs, and all four major benchmarks closed higher. Breadth improved with the price, and the Nasdaq's gain was more than three times the Dow's, which is what a chip-led advance looks like.

But the bond market did not confirm a risk-on session. The 10-year yield rose 5 basis points to 4.889% from 4.84%, the 30-year added 4.8bp to 5.291% and the 2-year rose 1.5bp to 4.706%, steepening the 2s10s spread to about 18 basis points. The dollar index gained 0.83% to 106.59 and the dollar rose against all seven major currencies. EUR/USD fell 0.88% to 1.0667 after the euro-area composite PMI came in at 51.3 against 52.0 expected, and GBP/USD slipped 0.68% to 1.2755 after UK headline CPI held at 3.6%.

For equity investors the arithmetic is simple. A 1.17% index gain financed at a 4.889% risk-free rate is a narrower bet than the same gain at 4.84%. If the next leg depends on multiple expansion, the 10-year has to stop rising first.

## A flat retail headline hid a firm consumer

The Census Bureau reported November retail and food services sales of $748.7 billion, virtually unchanged from October and up 6.2% from a year earlier. Gas station sales fell 5.27%, the biggest drop since June, and subtracted 0.48 percentage points from the headline. Excluding autos and gasoline, sales rose 0.68%, the most since August, and the control group that feeds into GDP rose 0.73% against a 0.4% estimate and above every bank forecast in the preview.

That split matters for the rate debate. Cheaper fuel flattened the top line while households spent more on electronics, clothing, restaurants and online retail. Nominal control-group sales are up 6.11% from a year earlier, the most since September 2022. A consumer that keeps spending into a 4.889% 10-year is exactly the combination that keeps a central bank from sounding dovish.

## Four tankers, one strait, and a 3% move

NYMEX January WTI settled up $2.26, or 2.97%, at $78.34 a barrel, rebounding from Tuesday's four-month closing low of $76.08. ICE February Brent settled $3.01, or 3.62%, higher at $86.18, its largest one-day gain since Nov 5. Two things drove it: a surprise draw in US crude inventories and fresh attacks on shipping.

Iran's Revolutionary Guard said four oil tankers were hit by explosions and caught fire east and west of the Strait of Hormuz on Dec 16 — two during ship-to-ship transfers and two after striking naval mines. UKMTO reported a tanker struck by an unknown projectile about 96 nautical miles east of Ras Al Khafji in Saudi Arabia, and later a vessel sunk about 33 nautical miles northeast of Djibouti with multiple casualties. Iran's president said Tehran was open to dialogue but would not bow to US demands, while a senior military official warned of pre-emptive strikes on US vessels if the naval blockade continues.

## The four markets on Dec 16

| Market | Level | Change |
| --- | --- | --- |
| S&P 500 | 6,974.08 | +1.17% |
| Nasdaq Composite | 23,448.50 | +1.48% |
| US 10-year yield | 4.889% | +5.0bp |
| Dollar index | 106.59 | +0.83% |
| WTI (Jan) | $78.34 | +2.97% |
| Brent (Feb) | $86.18 | +3.62% |
| KOSPI | 5,039.69 | +0.59% |
| Nikkei 225 | 58,033.11 | -0.28% |
| Shanghai Composite | 3,622.14 | -0.15% |

The Asian sessions told a different story. Seoul's KOSPI rose 0.59% despite a ninth straight session of foreign net selling, because Samsung Electronics and SK hynix rebounded. Tokyo's Nikkei fell 0.28% after trading more than 1,300 yen lower intraday. Shanghai slipped 0.15% while ChiNext gained 1.29%, with turnover up 50.2 billion yuan to 1.41 trillion.

## Nvidia's compliance is now stricter than the rule

On Dec 15 Reuters reported that Nvidia told Chinese customers it would suspend shipments of several AI chips that US export rules still permit, including the L20, RTX Pro 5000 and RTX Pro 6000D. The company also cancelled December shipments of the RTX Pro 5500, a product Chinese buyers had ordered more than 3 million units of, worth over $35 billion at list prices.

A day later, Beijing's account of the Trump-Xi dinner pointed the other way. China's foreign ministry and Xinhua said Trump told Xi the US was willing to export more chips to China and that the two sides agreed to cooperate on semiconductors. Neither account named products, volumes or any change to export controls. Xinhua made no mention of extending the tariff truce, which expires Jan 10, and China's foreign ministry spokesman declined to confirm an extension, saying only that both sides should implement the leaders' consensus.

That leaves two clocks running at different speeds. Chip supply is tightening through corporate compliance decisions that need no new rule, while the tariff truce needs a political decision within 24 days.

## Fifteen hours, three central banks, then Micron

Thursday brings the Bank of England at 12:00 GMT and the ECB at 13:15 GMT; Friday brings the Bank of Japan. Markets price a BOE rise to 4.25% at roughly 71% and an ECB deposit-rate rise to 2.75% at about 99%. The BOJ is expected to lift its policy rate to 1.5%, a 31-year high and the first time since 1989 that it has tightened three times in a year; the move is 98% priced.

Micron reports fiscal first-quarter results after Thursday's US close, which is 06:00 KST on Friday. Guidance is $61.5 billion in revenue, give or take $1.5 billion, with gross margin near 86.25% and adjusted EPS of $38.15. Consensus is $61.8-62.0 billion. Morgan Stanley expects HBM contract prices to rise nearly 100% when long-term agreements reprice in early 2027, and cut its target to $1,080 from $1,200 while keeping an overweight rating.

> The index gained, the dollar gained and the yield gained. Only one of those three can be right for long.

The near-term question is not whether AI demand is real — the guidance and the $35 billion of cancelled orders both say it is. It is whether the market can pay 4.889% for the privilege of owning it while a Gulf war reprices freight and crude. Thursday's central bank decisions and Friday's memory numbers will set the next price, but the discount rate has already voted."""

zh_body = """12月16日的A股没有给出方向，只给出了分歧。上证指数收跌0.15%报3,622.14点，深证成指涨0.32%报10,806.19点，创业板指涨1.29%报2,359.21点，科创50基本持平。沪深京三市成交额1.41万亿元，比上一交易日放量502亿元，但全市场下跌个股3,944只，上涨仅1,513只。资金没有离场，只是换了两三个方向。

:::cardnews 2026-12-17

## 指数微跌，创业板上涨：钱从消费换到了算力

当天的领涨主线非常集中。CPO概念盘中拉升，源杰科技涨超10%，中际旭创、天孚通信涨超6%，新易盛涨超5%；人形机器人板块反复活跃，维宏股份20%涨停，兆威机电走出2连板；固态电池、电子化学品、油气开采同步走强。另一端，厨卫电器、软件、医药商业、旅游、游戏、美容护理、保险、汽车服务领跌。

三大指数盘中冲高后回落，创业板指一度涨逾2%，收盘把涨幅收窄到1.29%。这种形态说明买盘有明确的行业偏好，却没有整体加仓的意愿。成交额放量而个股普跌，赚钱效应只有27.73%，是典型的存量资金轮动。

## “适度宽松”的第三年，重点从总量转向结构

12月9日至10日举行的中央经济工作会议提出，2027年继续实施适度宽松的货币政策。这是连续第三年保持同一基调，但内涵有新侧重。总量层面，中央财办负责人表示将“综合运用降准降息等多种货币政策工具，保持流动性充裕”；结构性工具的支持重点，从扩大内需、科技创新、中小微企业，转向科技创新、“六张网”建设、民营和中小微企业、服务消费。

政策措辞的变化有数据支撑。11月末社会融资规模存量达470.67万亿元，同比增长7.0%；广义货币M2余额361.04万亿元，同比增长7.1%，两者都高于同期名义GDP增速。分析人士认为，在适度宽松取向下，流动性充裕将更多表现为DR001贴近隔夜逆回购利率的低波稳健运行，而不是总量的快速扩张。对市场而言，这意味着指数级别的估值抬升空间有限，行业选择的重要性上升。

## 二手房占比52.6%，房地产进入存量时代

中央经济工作会议今年把房地产放进了“推动经济转型发展”的框架，位置从去年的第八项升至第二项，也是四年来首次从“化解重点领域风险”移出。部署的措辞是“坚定不移控增量、分类施策去库存”“努力稳住房地产市场”。

市场结构已经变了。按新建商品房销售面积与二手房网签面积合计计算，2026年1至10月二手房交易面积占比达52.6%，今年上半年二手房交易面积首次超过新房。国家统计局数据显示，10月末新建商品房待售面积同比下降1.7%，连续8个月下降；一线城市二手住宅价格同比降幅收窄1.1个百分点。9月29日，中央财政首次对居民购房贷款给予贴息。

供给端做减法、需求端做加法，是这次部署的主线。对产业来说，考核指标正从卖地和开工，转向交易、更新与存量盘活。

## 四个市场的数字

| 市场 | 点位 | 涨跌 |
| --- | --- | --- |
| 上证指数 | 3,622.14 | -0.15% |
| 深证成指 | 10,806.19 | +0.32% |
| 创业板指 | 2,359.21 | +1.29% |
| 人民币中间价 | 6.7061 | 调升5基点 |
| 布伦特原油 | 86.18美元 | +3.62% |
| 美元指数 | 106.59 | +0.83% |
| 标普500 | 6,974.08 | +1.17% |
| 日经225 | 58,033.11 | -0.28% |

外部条件在收紧。美元指数升至106.59，为2025年3月初以来最高；美国10年期国债收益率升到4.889%，单日上行5个基点；布伦特原油在霍尔木兹海峡4艘油轮爆炸后涨3.62%至86.18美元。人民币中间价报6.7061，调升5个基点，在岸16:30收6.6980，靠中间价与结汇盘守住了6.70一线。

## 特朗普说愿意多卖芯片，英伟达却停了四款

12月16日，中国外交部与新华社介绍了15日晚在迈阿密G20期间的元首晚宴。据新华社报道，特朗普总统表示“美国愿意向中国出口更多芯片”，双方同意在半导体领域开展合作，实现互利共赢。报道没有说明涉及哪些芯片、出口规模，也没有说明美方是否会调整出口管制。

同一天的路透报道给出了相反的信号。英伟达已通知中国客户，暂停供应L20、RTX Pro 5000、RTX Pro 6000D等在美国出口规定下仍被允许销售的AI芯片，并取消了RTX Pro 5500的12月出货计划。路透此前报道，字节跳动、阿里巴巴、腾讯等企业已订购该产品超过300万颗，按标价计规模超过350亿美元。

国产替代也在推进。12月14日晚，DeepSeek发布V4.1 Flash新版本，并说明训练同时使用了英伟达芯片与华为昇腾950DT。财新称，这是DeepSeek首次明确表示在模型训练中使用国产芯片，但未披露昇腾承担的比重。

## 稀土与1月10日：休战还没落纸

关税休战将在2027年1月10日到期。12月16日外交部例行记者会上，发言人郭嘉昆被问及是否已达成延长协议时表示，具体问题建议向中方主管部门询问，中美双方应当共同落实两国元首达成的重要共识，维护中美经贸关系稳定发展态势。商务部同日回应稀土出口管制称，中美将通过经贸磋商机制保持沟通。

按现行安排，如果北京同意延期，将继续暂停稀土出口管制并增加农产品采购。特朗普此前称休战将延长，但没有给出细节。对制造业而言，真正的风险不是税率，而是1月10日之后规则是否可预期。

> 一句话放松、四款产品停供，同一天出现在同一个市场。

12月17日，英国央行与欧洲央行将先后公布决定，市场对欧洲央行存款利率升至2.75%的定价约为99%，对英国央行升至4.25%的定价约71%；18日日本央行预计加息至1.5%，为31年最高。同一天，美光将公布第一财季业绩，营收指引615亿美元，市场关注第二财季指引与2027年一季度通用DRAM合约价。对A股而言，算力和机器人的行情能否延续，取决于这两组外部数字，而不是当天的成交额。"""

ja_body = """12月16日の東京市場は、指数の小さな下落と、値動きの大きさが食い違う一日だった。日経平均は前日比165円10銭（0.28%）安の5万8,033円11銭で大引けたが、取引中には5万6,803円63銭まで下げ、後場には5万8,375円63銭まで戻した。1日の値幅は1,572円。TOPIXは0.99%安の3,748.34で、プライムの75%にあたる1,167銘柄が下げた。市場を支えたのはソフトバンクグループの7.23%高だった。

:::cardnews 2026-12-17

## 上昇したのは4業種だけ、それでも指数は小幅安で収まった

前日の米市場で主要3指数がそろって下落し、11月の米卸売物価指数はコアが前月比0.4%上昇と予想を上回った。追加利上げ観測が強まり、東京でも朝方は幅広い銘柄に売りが出た。日経平均の下げ幅は一時1,300円を超え、取引時間中としては11月25日以来約3週間ぶりに5万6,000円台に下落した。

切り返しのきっかけは3つ重なった。5万7,000円前後で地銀や個人の押し目買いが入ったこと、韓国のKOSPIが上げに転じたこと、そして中国メディアが米中首脳の半導体分野での協力合意を報じたことだ。後場は東エレクやソフトバンクグループが一段高となり、指数を押し上げた。米テキサス州のアボット知事が15日、TSMCが新たな半導体製造団地の立地先としてテキサス州を選んだと発表したことも材料視された。

それでも中身は弱い。33業種で上昇したのは空運、非鉄金属、機械、情報通信の4業種だけ。輸送用機器、医薬品、不動産業、鉱業、陸運など29業種が下げ、トヨタやホンダ、三菱UFJなど銀行も安い。指数の小幅安は、値幅1,572円の荒い一日の結果にすぎない。

## 日銀は1.5%へ、31年ぶりの水準

日銀は12月17日から2日間の日程で金融政策決定会合を開く。政策金利を1.25%から1.5%へ引き上げる見通しで、市場の織り込みは98%（トータンICAP、16日朝）。1995年4月以来約31年ぶりの水準となり、年3回の利上げは1989年以来37年ぶりとなる。植田和男総裁の利上げは7回目で、戦後に就任した15人の総裁の中で最多となる。

焦点は決定そのものではなく、その後の言葉だ。市場が見ているのは、18日15時30分からの記者会見で総裁が「次回会合」に自ら言及するかどうか。1月の米FOMCの利上げは約8割織り込まれている一方、1月の日銀会合はほぼゼロ。日米金利差は拡大方向にあり、円は16日の東京17時で162円06〜08銭、17時すぎに162円20銭まで下げて7月30日以来の安値をつけた。

長期金利は2.560%へ0.010%低下した。株安と原油安が国内債を支え、日経平均が下げ幅を広げた場面では2.525%まで低下した。利上げ前日に金利が下がるのは、市場が利上げそのものより景気の減速を先に見ているからだ。

## 貿易統計：輸出は11月として過去最大、赤字は7カ月連続

財務省が16日発表した11月の貿易統計で、輸出額は前年同月比11.5%増の10兆8,295億円と11月として過去最大だった。15カ月連続の増加で、半導体等電子部品が47.2%増の8,489億円、半導体等製造装置が29.9%増と牽引した。韓国向けの製造装置は696億円で12.8%増、EU向けは185億円で前年同月の2倍だった。

輸入は27.5%増の12兆461億円で、貿易収支は1兆2,166億円の赤字と7カ月連続になった。原油輸入額は84.0%増の1兆3,707億円、円建て単価は1キロリットルあたり12万5,120円と82.1%上昇して過去最高を更新した。ホルムズ海峡を避ける代替調達で輸送距離が伸びたためで、中東からの輸入量は11.1%減の879万キロリットル、米国からの輸入量は前年同月の約3倍に増えた。

## 四つの市場の数字

| 市場 | 水準 | 前日比 |
| --- | --- | --- |
| 日経平均 | 58,033.11 | -0.28% |
| TOPIX | 3,748.34 | -0.99% |
| ドル円（東京17時） | 162.06 | 21銭の円安 |
| 日本10年債 | 2.560% | -0.010% |
| WTI（1月物） | 78.34ドル | +2.97% |
| ブレント（2月物） | 86.18ドル | +3.62% |
| S&P500 | 6,974.08 | +1.17% |
| 上海総合 | 3,622.14 | -0.15% |

## 原油が反転した夜、空運株が買った材料は消えた

16日の東京市場では原油安を背景にANAHDやJALなど空運株が上昇し、上昇した4業種の筆頭になった。ところが同じ日のニューヨークで、WTIは2.26ドル（2.97%）高の78.34ドル、ブレントは3.01ドル（3.62%）高の86.18ドルに反発した。15日には76.08ドルと8月初旬以来の安値をつけていた。

原因はイラン革命防衛隊の発表と米在庫だ。革命防衛隊は16日、ホルムズ海峡の東側と西側で油輪4隻が爆発し火災が起きたと発表した。2隻は洋上での原油積み替え中、2隻は海峡西側で機雷に接触したという。UKMTOはサウジアラビアのラス・アル・ハフジ東96海里で油輪が被弾し機関室で火災が発生したと報告し、ジブチ北東33海里では船舶が沈没し複数の死傷者が出たと伝えた。米原油在庫の予想外の取り崩しも重なった。

> 指数は小幅安、値幅は1,572円、上昇は4業種。数字は同じ一日の別の顔だ。

12月18日午前8時30分には11月の全国消費者物価指数が発表される。10月の生鮮食品を除く総合は前年比2.2%上昇で、日銀の目標2%を上回った。同日昼に日銀の決定内容、15時30分から総裁会見が予定される。米国では17日に英国と欧州中央銀行が決定を出し、夜には米国の小売売上高と地区連銀報告が続く。東京の次の値段は、円でも株でもなく、この二日間の言葉で決まる。"""

def block(lang, title, deck, summary, tags, author, authorRole, body, sources, factCheck, disclaimer, minutes):
    return {
        "title": title, "deck": deck, "summary": summary, "tags": tags,
        "author": author, "authorRole": authorRole, "body": body,
        "sources": sources, "factCheck": factCheck, "disclaimer": disclaimer,
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "readMinutes": minutes,
    }

data = {
  "note": "en·zh·ja 직접 원고. 카드뉴스 마커(:cardnews) 포함, 태그·필명 현지화.",
  "en": block("en",
    "A 217-point round trip, 1,350 won and $78 oil — Industry Daily 12 for Dec 17",
    "The S&P 500 rose for the first time in three days, but the 10-year yield and the dollar rose with it. Brent jumped 3.62% after four tankers exploded near Hormuz, and Nvidia stopped shipping the China-bound chips it was still allowed to sell.",
    [
      "The S&P 500 rose 80.62 points (1.17%) to 6,974.08 on Dec 16, its first gain in three days and its best session since the day after Thanksgiving. The Nasdaq added 1.48% to 23,448.50 and the Dow 0.43% to 47,916.42, but the 10-year yield climbed 5 basis points to 4.889% and the dollar index to 106.59.",
      "November retail sales were $748.7 billion, virtually unchanged, as gas station sales fell 5.27%; the GDP control group rose 0.73% against a 0.4% estimate. WTI settled 2.97% higher at $78.34 and Brent 3.62% at $86.18 after four tankers exploded near the Strait of Hormuz and US crude inventories fell unexpectedly.",
      "Nvidia suspended shipments to China of the L20, RTX Pro 5000 and RTX Pro 6000D and cancelled December shipments of the RTX Pro 5500, while Beijing said Trump offered to export more chips. The tariff truce still expires Jan 10. The BOE and ECB decide on Thursday and the BOJ and Micron on Friday."
    ],
    ["S&P 500", "Treasury yields", "dollar index", "retail sales", "Hormuz", "Nvidia", "US-China", "BOJ", "Micron"],
    "Insight Brief Editorial", "Markets & Industry", en_body,
    [
      {"name": "AP — How major US stock indexes fared Wednesday 12/16/2026", "url": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-06c2cab741b294aee574c10ebe5e6073", "note": "S&P 500 +1.2%, Dow +0.4%, Nasdaq +1.5%; biggest gain since the day after Thanksgiving; first gain in three days"},
      {"name": "MarketWatch — U.S. Stocks Rise After Tech Deals Ease AI Fears", "url": "https://www.marketwatch.com/story/u-s-stocks-rise-after-tech-deals-ease-ai-fears-8a95158a", "note": "S&P 6,974.08 (+80.62), Nasdaq 23,448.50 (+342.07), Dow 47,916.42 (+202.91)"},
      {"name": "US Census Bureau — Advance Monthly Retail Trade, November 2026", "url": "https://www.census.gov/retail/sales.html", "note": "$748.7bn, virtually unchanged, +6.2% y/y; September-October revision to +0.3%"},
      {"name": "investingLive — Americas FX news wrap 16 Dec", "url": "https://investinglive.com/news/investinglive-americas-fx-news-wrap-16-dec-nasdaq-rebounds-as-the-dollar-yields-and-oil-climb/", "note": "10Y 4.889% (+5.0bp), 2Y 4.706%, 30Y 5.291%, DXY +0.83%, EUR/USD 1.0667, USD/JPY 162.18"},
      {"name": "Barchart — Dollar Soars on Crude Oil Strength and Higher T-Note Yields", "url": "https://www.barchart.com/story/news/9317372/dollar-soars-on-crude-oil-strength-and-higher-t-note-yields", "note": "DXY at a new 1.75-year high, +0.83%; euro-area PMI 51.3 vs 52.0; UK CPI 3.6%"},
      {"name": "Reuters (CNBC) — Oil prices rise 3% on Middle East tanker attacks", "url": "https://www.cnbc.com/2026/12/16/oi-price-today-wti-brent-hormuz.html", "note": "Brent $86.18 (+$3.01, +3.62%), WTI $78.34 (+$2.26, +2.97%), surprise US crude draw"},
      {"name": "Anadolu Agency — Iran says 4 oil tankers hit by explosions near Strait of Hormuz", "url": "https://aa.com.tr/en/us-israel-iran-war/iran-says-4-oil-tankers-hit-by-explosions-catch-fire-near-strait-of-hormuz/4161811", "note": "IRGC statement: two tankers during ship-to-ship transfers, two on naval mines"},
      {"name": "Gulf News — Middle East tensions escalate (live)", "url": "https://gulfnews.com/world/mena/middle-east-war-iran-moves-to-challenge-us-blockade-as-tankers-hit-in-hormuz-1.500785421", "note": "UKMTO: strike 96nm east of Ras Al Khafji; tanker sunk 33nm northeast of Djibouti with casualties"},
      {"name": "Reuters via Hankyoreh — Nvidia suspends China sales of chips allowed under US rules", "url": "https://www.hani.co.kr/arti/international/china/1292315.html", "note": "L20, RTX Pro 5000, RTX Pro 6000D suspended; RTX Pro 5500 December shipments cancelled; >3m units ordered, >$35bn at list"},
      {"name": "CNBC — Trump tells Xi U.S. is willing to export more chips to China: Xinhua", "url": "https://www.cnbc.com/2026/12/16/us-export-more-chips-china.html", "note": "No details on which chips; truce expires Jan 10; USTR said a short extension was possible"},
      {"name": "AP — China's Xi says Trump told him the US could export more computing chips", "url": "https://apnews.com/article/g20-trump-xi-china-chips-lutnick-6a3237aa5d5662e831e13795d972e7eb", "note": "White House did not respond; bipartisan concern in Congress"},
      {"name": "FinChiefs — ECB meeting preview, 17 December 2026", "url": "https://finchiefs.com/central-banks/ecb/meetings/2026-12-17", "note": "Deposit rate 2.50% to 2.75%, 99% priced; 44 of 45 research houses expect a hike"},
      {"name": "FXStreet — Bank of England: Hold expected before final February hike (SocGen)", "url": "https://www.fxstreet.com/news/bank-of-england-hold-expected-before-final-february-hike-societe-generale-202612161431", "note": "UK CPI 3.6%, core 2.8%, services PMI 50.5; markets price a 71% chance of a hike"},
      {"name": "Japan Times / Jiji Press — BOJ set to take rates to 31-year high", "url": "https://www.japantimes.co.jp/business/2026/12/16/economy/boj-dec-meeting-preview/", "note": "1.25% to 1.5% on Dec 18, 98% priced; first three hikes in a year since 1989"},
      {"name": "News1 — Micron to report Dec 17, guidance $61.5bn", "url": "https://www.news1.kr/industry/general-industry/6388963", "note": "FQ1 revenue guidance $61.5bn ±$1.5bn (+351% y/y), consensus $61.8-62.0bn, GM 86.25%, EPS $38.15"},
      {"name": "Morgan Stanley note via Cnyes — HBM contract repricing near 100%", "url": "https://news.cnyes.com/news/id/6694795", "note": "MS cuts Micron target to $1,080 from $1,200, keeps overweight; expects HBM contract prices up ~100% on repricing"}
    ],
    {"title": "What we verified and what we could not", "note": "All levels are Dec 16, 2026 closes and settlements, checked at 07:15 KST on Dec 17, after the New York close (06:00 KST) and before Asian opens.\n\nVerified: S&P 500 6,974.08 (+80.62, +1.17%), Nasdaq 23,448.50 (+342.07, +1.48%), Dow 47,916.42 (+202.91, +0.43%), Russell 2000 2,606.77 (+0.82%), 10-year 4.889% (+5.0bp), 2-year 4.706%, 30-year 5.291%, dollar index 106.59 (+0.83%), EUR/USD 1.0667 (-0.88%), USD/JPY 162.18, WTI $78.34 (+$2.26, +2.97%), Brent $86.18 (+$3.01, +3.62%), November retail sales $748.7bn (flat, +6.2% y/y) with control group +0.73%, VIX 23.77 (-3.41%), gold $3,676.50 (-1.65%), bitcoin $43,953 (-0.65%).\n\nNot verified: (1) whether Washington will actually change export-control rules after Trump's remark, and which chips would be covered; (2) whether the tariff truce will be extended past Jan 10 — Beijing's spokesman declined to confirm; (3) exact volume and value of the cancelled RTX Pro 5500 orders (Reuters reporting only); (4) casualty figures from the Djibouti sinking beyond UKMTO's 'multiple casualties'; (5) the BOE, ECB and BOJ decisions themselves; (6) Micron's FQ1 results and FQ2 guidance; (7) the source of the intraday VIX low. S&P 500 level is taken as 6,974.08 (AP, MarketWatch); Reuters published a preliminary close one hundredth of a point lower. Retail sales are nominal and not adjusted for inflation."},
    "This article is for information only and is not investment advice. Figures may be revised by later official releases.", 11),
  "zh": block("zh",
    "指数微跌0.15%、创业板涨1.29%，美元与油价同时走高 — 12月17日产业十二选",
    "成交额放量502亿元，下跌个股却有3,944只；中央经济工作会议定调2027年继续“适度宽松”，二手房成交占比升至52.6%，特朗普称愿向中国出口更多芯片，英伟达却停供四款AI芯片。",
    [
      "12月16日上证指数收跌0.15%报3,622.14点，深证成指涨0.32%报10,806.19点，创业板指涨1.29%报2,359.21点，科创50基本持平；沪深京三市成交额1.41万亿元，放量502亿元，但下跌个股达3,944只。",
      "中央经济工作会议提出2027年继续实施适度宽松的货币政策，为连续第三年；11月末社会融资规模存量470.67万亿元、M2余额361.04万亿元，同比分别增长7.0%和7.1%。1至10月二手房交易面积占比达52.6%，10月末新建商品房待售面积同比下降1.7%。",
      "特朗普在G20晚宴上表示美国愿意向中国出口更多芯片，双方同意在半导体领域合作；同日路透报道英伟达暂停对华供应L20、RTX Pro 5000、RTX Pro 6000D，并取消RTX Pro 5500的12月出货。人民币中间价报6.7061，调升5个基点。"
    ],
    ["上证指数", "创业板指", "中央经济工作会议", "社会融资", "房地产", "人民币", "中美芯片", "稀土", "储能电池"],
    "Insight Brief 编辑部", "产业与政策组", zh_body,
    [
      {"name": "金十数据 — 12月16日A股收盘数据", "url": "https://flash.jin10.com/detail/20261216150304644800", "note": "沪指3,622.14(-5.43, -0.15%)、深成指10,806.19(+34.32, +0.32%)、创业板指2,359.21(+30.05, +1.29%)、科创50 1,343.79(持平)"},
      {"name": "新华财经 — 收评：指数冲高回落创业板指涨1.29%", "url": "https://www.cnfin.com/yw-lb/detail/20261216/4509833_1.html", "note": "成交额1.41万亿元、放量502亿元；CPO、机器人活跃；涨跌1,513:3,944，赚钱效应27.73%"},
      {"name": "第一财经 — 收盘｜创业板指涨1.29% 算力硬件、机器人板块活跃", "url": "https://www.yicai.com/news/103493152.html", "note": "科创综指1,536.26(+0.1%)，四大股指涨跌不一"},
      {"name": "上海证券报 — 创业板指收涨1.29% 机器人、CPO板块走强", "url": "https://www.cs.com.cn/gppd/gsyj/2026/12/16/detail_2026121610059694.html", "note": "维宏股份20%涨停、兆威机电2连板、源杰科技涨超10%"},
      {"name": "经济参考报 — 货币政策延续'适度宽松' 优化金融供给成关键", "url": "https://www.jjckb.cn/20261216/e960393740de45ad9b4c784b71e1d6e4/c.html", "note": "2027年适度宽松为连续第三年；11月末社融存量470.67万亿元(+7.0%)、M2 361.04万亿元(+7.1%)；支持重点转向科技创新、六张网、民营中小微、服务消费"},
      {"name": "人民网 — 房地产为何纳入经济转型发展部署", "url": "http://finance.people.com.cn/n1/2026/1216/c1004-40852581.html", "note": "1—10月二手房交易面积占比52.6%；10月末待售面积同比下降1.7%、连续8个月下降；一线二手住宅同比降幅收窄1.1个百分点；9月29日中央财政首次房贷贴息"},
      {"name": "央广网 — 定调2027：房地产'位移'背后的新动向", "url": "https://house.cnr.cn/jdt/20261216/t20261216_527905513.shtml", "note": "房地产从'化解重点领域风险'移入'推动经济转型发展'，任务排序由第八升至第二"},
      {"name": "中国新闻网 — 12月16日人民币对美元中间价报6.7061 上调5个基点", "url": "http://www.chinanews.com.cn/cj/2026/12-16/10749448.shtml", "note": "中间价6.7061（前值6.7066）；同花顺iFinD：在岸16:30收6.69809"},
      {"name": "联合早报 — 中国外交部未证实中美达成协议延长贸易休战", "url": "https://www.zaobao.com.sg/news/china/story20261216-10163481", "note": "休战1月10日到期；发言人郭嘉昆建议向主管部门询问；晚宴持续两个半小时"},
      {"name": "中华人民共和国外交部 — 2026年12月16日例行记者会", "url": "https://www.mfa.gov.cn/web/wjdt_674879/fyrbt_674889/202612/t20261216_12081031.shtml", "note": "关税·稀土休战延长与芯片出口立法提问的官方答问原文"},
      {"name": "CNBC — Trump tells Xi U.S. is willing to export more chips to China: Xinhua", "url": "https://www.cnbc.com/2026/12/16/us-export-more-chips-china.html", "note": "未说明品类；英伟达暂停对华供应；休战1月10日到期"},
      {"name": "韩民族新闻(路透) — 英伟达对华停供获准出口的低配AI芯片", "url": "https://www.hani.co.kr/arti/international/china/1292315.html", "note": "L20、RTX Pro 5000、RTX Pro 6000D停供；RTX Pro 5500的12月出货取消；订购超300万颗、按标价超350亿美元"},
      {"name": "国务院 — 中国（内蒙古）自由贸易试验区总体方案", "url": "https://www.gov.cn/", "note": "19个方面改革创新举措；支持建设铜、钾肥、萤石等进口资源储备基地（经多家媒体转述）"},
      {"name": "新浪财经(内蒙古金融) — 二连浩特自贸片区跨境金融创新", "url": "https://finance.sina.com.cn/roll/2026-12-15/doc-inkefhim2173927.shtml", "note": "'融驿贷'累计23笔、1亿元；跨境移动支付商户超3,500户"},
      {"name": "US Census Bureau — Advance Monthly Retail Trade, November 2026", "url": "https://www.census.gov/retail/sales.html", "note": "美国11月零售销售7,487亿美元、环比基本持平、同比+6.2%"},
      {"name": "Reuters(CNBC) — Oil prices rise 3% on Middle East tanker attacks", "url": "https://www.cnbc.com/2026/12/16/oi-price-today-wti-brent-hormuz.html", "note": "布伦特86.18美元(+3.62%)、WTI 78.34美元(+2.97%)"},
      {"name": "东方证券黄汝南解读中央经济工作会议(每日经济新闻)", "url": "https://www.nbd.com.cn/articles/2026-12-16/4679432.html", "note": "六项任务、财政货币取向、消费向供给端倾斜、地产移入转型框架"}
    ],
    {"title": "已核实与未能核实", "note": "所有数据为2026年12月16日收盘与结算价，于12月17日07:15（韩国时间）核对，此时亚洲尚未开盘、纽约已于06:00收盘。\n\n已核实：上证指数3,622.14(-0.15%)、深证成指10,806.19(+0.32%)、创业板指2,359.21(+1.29%)、科创50 1,343.79(持平)、北证50 827.72(+0.39%)；成交额1.41万亿元、放量502亿元；涨跌1,513:3,944；人民币中间价6.7061(+5基点)、在岸6.6980；美元指数106.59(+0.83%)；布伦特86.18美元(+3.62%)；11月末社融存量470.67万亿元(+7.0%)、M2 361.04万亿元(+7.1%)；10月末商品房待售面积同比-1.7%、连续8个月下降；1—10月二手房占比52.6%；指数点位以交易所公布为准。\n\n未能核实：① 特朗普所说“更多芯片”的具体品类、数量与出口管制是否实际调整；② 中美关税休战是否已就延长达成协议（1月10日到期）；③ 内蒙古自贸区方案中资源储备基地的完整表述（依据媒体转述）；④ 四部门动力与储能电池座谈会的具体结论；⑤ DeepSeek在昇腾950DT上的训练比重；⑥ 12月LPR（22日公布）；⑦ 英伟达取消订单的准确金额（路透口径为按标价超350亿美元）。上证指数与深证成指的收盘点位在部分数据商存在1点以内的差异，本文采用交易所与金十数据口径。"},
    "本文仅供信息参考，不构成投资建议。数据可能因后续官方发布而修正。", 10),
  "ja": block("ja",
    "値幅1,572円と4業種だけの上昇、162円と78ドル — 12月17日 産業12選",
    "日経平均は小幅安でも取引中は1,300円超下げた。ソフトバンクGが7.23%高で支え、上昇は4業種のみ。18日は日銀1.5%と11月CPI、米国では英・ECBとマイクロン決算が続く。",
    [
      "12月16日の日経平均は165円10銭（0.28%）安の5万8,033円11銭で大引け。取引中は5万6,803円63銭まで下げ、後場に5万8,375円63銭まで戻した。値幅は1,572円、TOPIXは0.99%安、プライムは75%の1,167銘柄が下落した。",
      "日銀は17日から決定会合を開き、政策金利を1.25%から1.5%へ引き上げる見通し。市場の織り込みは98%で、1995年4月以来約31年ぶりの水準、年3回の利上げは1989年以来となる。円は東京17時で162円06〜08銭、長期金利は2.560%へ低下した。",
      "11月の貿易統計は輸出が11.5%増の10兆8,295億円と11月として過去最大、半導体等電子部品は47.2%増。輸入は27.5%増で貿易赤字は1兆2,166億円と7カ月連続、原油輸入単価は12万5,120円/klと過去最高を更新した。"
    ],
    ["日経平均", "TOPIX", "日銀", "円相場", "長期金利", "半導体", "貿易統計", "原油", "マイクロン"],
    "Insight Brief 編集部", "産業・政策チーム", ja_body,
    [
      {"name": "日本経済新聞 — 東証大引け 日経平均続落、165円安 AI・半導体は持ち直す", "url": "https://www.nikkei.com/article/DGXZQOFL165CE0W6A211C2000000/", "note": "5万8,033円11銭(-165.10)、TOPIX 3,748.34(-37.50)、プライム1,167銘柄下落(75%)、売買代金7兆8,975億円"},
      {"name": "時事エクイティ — 〔東京株式〕小幅続落＝幅広く売り（16日）", "url": "https://equity.jiji.com/market_conditions/2026121600983", "note": "一時1,300円超下落、後場に押し目買い、33業種の上昇は空運・非鉄金属・機械・情報通信"},
      {"name": "フィスコ — 米中の半導体協力報道で、AI関連株の一角に買い戻し【クロージング】", "url": "https://finance.yahoo.co.jp/news/detail/027c329467d68326250688238fffadfdb4671000", "note": "取引開始後5万6,803.63円、後場5万8,375.63円、SBG・東エレク・TDK・ファナック上昇、ファストリ・コナミG・イビデン下落"},
      {"name": "日本経済新聞 — 外為17時 円相場、4日続落 162円台前半", "url": "https://www.nikkei.com/article/DGXZQOFL167IA0W6A211C2000000/", "note": "東京17時162円06〜08銭（21銭の円安）、17時すぎ162円20銭（7月30日以来）"},
      {"name": "日本経済新聞 — 債券15時 長期金利、2.56%に低下", "url": "https://www.nikkei.com/article/DGXZQOFL164GP0W6A211C2000000/", "note": "新発10年物2.560%(-0.010%)、一時2.525%"},
      {"name": "時事通信 — 植田総裁、戦後最多7回目の利上げへ 17日から日銀決定会合", "url": "https://www.jiji.com/jc/article?g=eco&k=2026121600946", "note": "1.5%へ0.25%引き上げ見通し、31年ぶり、年3回は1989年以来"},
      {"name": "The Japan Times — Bank of Japan set to take rates to 31-year high", "url": "https://www.japantimes.co.jp/business/2026/12/16/economy/boj-dec-meeting-preview/", "note": "トータンICAP 98%織り込み、18日決定"},
      {"name": "日本経済新聞 — 11月輸出額、15カ月連続増 半導体関連が伸びけん引", "url": "https://www.nikkei.com/article/DGXZQOUA1023G0Q6A211C2000000/", "note": "輸出10兆8,295億円(+11.5%)、半導体等製造装置の韓国向け696億円(+12.8%)、EU向け185億円(2倍)"},
      {"name": "日本経済新聞 — 貿易赤字7カ月連続、11月1兆2,165億円 原油調達コスト高止まり", "url": "https://www.nikkei.com/article/DGXZQOUA156KE0V11C26A2000000/", "note": "原油輸入額1兆3,707億円(+84.0%)、円建て単価12万5,120円/kl(+82.1%)、中東輸入量879万kl(-11.1%)、米国から約3倍"},
      {"name": "NHK — 11月の貿易収支 1兆2166億円の赤字 赤字は7か月連続", "url": "https://news.web.nhk/newsweb/na/nd-20261216de92212", "note": "財務省貿易統計、7カ月連続赤字"},
      {"name": "日本経済新聞 — ソフトバンクG株が一段高 米時間外取引で英アーム上昇", "url": "https://www.nikkei.com/article/DGXZQOUB160JA0W6A211C2000000/", "note": "一時前日比415円(11.81%)高の3,927円、アームは15日2.98%高の156.44ドル"},
      {"name": "みんかぶ/zerokaratoshi — ソフトバンクグループ(9984) 12月16日大引け", "url": "https://zerokaratoshi.com/stock/9984", "note": "終値3,766円(+254円, +7.23%)、時価総額21.46兆円"},
      {"name": "Reuters(CNBC) — Oil prices rise 3% on Middle East tanker attacks", "url": "https://www.cnbc.com/2026/12/16/oi-price-today-wti-brent-hormuz.html", "note": "WTI 78.34ドル(+2.97%)、ブレント86.18ドル(+3.62%)、米在庫の予想外減少"},
      {"name": "Anadolu Agency — Iran says 4 oil tankers hit by explosions near Strait of Hormuz", "url": "https://aa.com.tr/en/us-israel-iran-war/iran-says-4-oil-tankers-hit-by-explosions-catch-fire-near-strait-of-hormuz/4161811", "note": "革命防衛隊: ホルムズ東・西で4隻が爆発、2隻は機雷"},
      {"name": "Gulf News — Middle East tensions escalate (live)", "url": "https://gulfnews.com/world/mena/middle-east-war-iran-moves-to-challenge-us-blockade-as-tankers-hit-in-hormuz-1.500785421", "note": "UKMTO: ラス・アル・ハフジ東96海里で被弾、ジブチ北東33海里で沈没・複数の死傷者"},
      {"name": "日本経済新聞 — TSMC、テキサス州に新工場団地（アボット知事発表）", "url": "https://www.nikkei.com/", "note": "12月15日にアボット知事が発表、フィスコが16日の相場材料として言及"},
      {"name": "外為どっとコム — 12月日銀会合とドル円見通し", "url": "https://www.gaitame.com/media/entry/2026/12/16/100000", "note": "18日8:30に11月CPI、15:30から総裁会見、1月の日銀利上げ織り込みはほぼゼロ"},
      {"name": "News1 — マイクロン、18日午前6時に決算", "url": "https://www.news1.kr/industry/general-industry/6388963", "note": "1Q売上高ガイダンス615億ドル、総利益率86.25%、調整EPS 38.15ドル"}
    ],
    {"title": "確認したこと・確認できなかったこと", "note": "水準はすべて2026年12月16日の終値・清算値で、12月17日07:15（韓国時間）に確認した。アジアは寄り前、ニューヨークは06:00に取引を終えている。\n\n確認したこと：日経平均5万8,033円11銭（-165円10銭、-0.28%）、取引中の安値5万6,803円63銭・高値5万8,375円63銭、TOPIX 3,748.34（-37.50、-0.99%）、プライム値下がり1,167・値上がり343、売買代金7兆8,975億円、ドル円162円06〜08銭（東京17時）・162円20銭（17時すぎ）、新発10年債2.560%、先物128円17銭、SBG 3,766円（+7.23%、取引中3,927円）、11月輸出10兆8,295億円（+11.5%）・半導体等電子部品8,489億円（+47.2%）・製造装置+29.9%・輸入12兆461億円（+27.5%）・貿易赤字1兆2,166億円、原油輸入単価12万5,120円/kl、日銀1.5%への織り込み98%、WTI 78.34ドル・ブレント86.18ドル、上海総合3,622.14（-0.15%）、S&P500 6,974.08（+1.17%）。\n\n確認できなかったこと：① 18日の日銀決定と植田総裁会見の内容、② 18日8:30発表の11月全国CPIの実数、③ 17日の英中銀・ECBの決定、④ マイクロンの1Q実績と2Qガイダンス、⑤ 米中間の半導体協力合意の具体的な中身（品目・数量・規制変更の有無）と関税休戦（1月10日期限）延長の有無、⑥ ソフトバンクGの売買代金（約5,000億円は動画解説ベースで一次情報未確認）、⑦ 原油の輸入単価上昇のうち為替要因と調達先変更要因の内訳。SBGの終値は3,766円（+7.23%）と3,798.43円（+7.63%）の集計があり、出来高・売買代金と整合する3,766円を採用した。貿易収支は1兆2,165億円（日経）と1兆2,166億円（NHK）で1億円差があり、本文では財務省発表に近い1兆2,166億円を用いた。"},
    "この記事は情報提供を目的としたものであり、投資勧誘ではありません。数値はその後の公式発表で訂正されることがあります。", 11),
}

out = {
  "lang": "en,zh,ja",
  "generatedAt": "2026-12-17T07:15:00+09:00",
  "note": data["note"],
}
for L in ("en", "zh", "ja"):
    out[L] = data[L]

path = os.path.join(ROOT, "_i18n_1217.json")
json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ok", path)
for L in ("en", "zh", "ja"):
    b = data[L]
    han = sum(1 for ch in L == "zh" and "" or "" for ch in b["body"]) if False else 0
    print(L, "body", len(b["body"]), "marker", ":::cardnews 2026-12-17" in b["body"],
          "h2", b["body"].count("\n## "), "table", b["body"].count("| --- |"))
