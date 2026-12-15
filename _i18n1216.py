#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 산업 데일리 12선 — en/zh/ja 직접 원고."""
import json, os, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "industry-daily-12-20261216"

EN_BODY = """The KOSPI changed direction twice on Dec 15. It opened at 5,105.12, fell to **4,899.99** by early afternoon, then recovered 110.05 points into the close to finish at **5,010.04**, down **121.20 points (2.36%)**. The KOSDAQ dropped as much as 2.48% to 715.98 before turning positive and closing at **740.52**, up 0.86%.

Two things came out of New York overnight. November core producer prices rose **0.4%**, double the 0.2% forecast, and Oracle reported higher revenue alongside negative free cash flow of $24.4 billion and a lower backlog. With the New York Fed president saying more tightening is likely, all 11 S&P 500 sectors fell and the Dow lost **786.04 points (1.62%)**, wiping out its gain for the year.

:::cardnews 2026-12-16

## The line at 5,000 was held by buybacks, not by the index

Foreigners sold a net **2.80 trillion won** on the main board, an eighth consecutive session of selling that takes the running total to **10.55 trillion won** since Dec 4. Individuals bought 1.69 trillion won and institutions 3,015 billion won, and other corporations, where treasury share purchases are booked, added 810.3 billion won.

Half of that support is one-off. SK Hynix has spent about **19.1 trillion won** of the 20 trillion won buyback it approved in late October, leaving roughly **900 billion won**. The programme was originally due to run to Jan 28 but the financial regulator raised the daily purchase limit last month, so it can finish within a day or two. On the same day the iShares MSCI South Korea ETF (EWY) went ex-distribution, with a 2026 payout of **$16.08** against $2.04 last year, 63% of it capital gains. That is why some of the selling looked mechanical rather than fundamental.

The two largest stocks show the pressure plainly. Samsung Electronics fell **2.17%** to **171,700 won** and SK Hynix **3.02%** to **1,155,000 won**. Samsung's market value briefly slipped to **990.4 trillion won** intraday before closing at **1,003.8 trillion won**. Foreigners sold 850.4 billion won of SK Hynix and 788.1 billion won of Samsung, the two largest single-stock sells of the session.

## A won at 1,344 and a dollar index above 106

The won closed daytime trading at **1,344.40 per dollar**, up **22.10 won (1.67%)** from the previous close of 1,322.30, its highest since Nov 23 and a move that reached 1,345.00 intraday. The dollar index rose to **106.014**, above 106 for the first time since March 2025, and the yen weakened to 161.886 per dollar, close to the level at which Japanese authorities intervened on July 30.

The immediate cause is the equity selling itself. Won from foreign share sales become dollar demand, so the stock market's outflow and the currency's rise are the same event. Expectations of further Fed tightening supplied the second push.

What this leaves behind is import cost. A company buying raw materials in dollars is paying 1.67% more for them than a day earlier. Crude at **$76.08**, the lowest since early August, offsets part of that, but only if the currency stops rising faster than oil falls.

## Core PPI at 0.4% set the 85%, and the Bank of Korea governor used the same words

US producer prices fell **0.1%** in November and the annual rate eased to **5.7%** from 6.3%, but all of the decline came from energy, which dropped 6.8%. Core PPI rose **0.4%** against a 0.2% consensus, and services prices rose 0.5%. Traders read the core number: CME FedWatch put the odds of a January quarter-point hike at **85%**, and Kalshi at 79%.

The Fed has raised twice since September and now targets **4.00% to 4.25%**. New York Fed President John Williams said on Dec 15 that some further tightening will likely be needed next year. Treasuries rallied anyway, with the 10-year falling to **4.838%** and the 2-year to **4.689%**, because money moved to bonds as stocks fell. A market pricing higher policy rates while buying duration is pricing slower growth.

In Seoul the same day, Bank of Korea Governor Shin Hyun-song said the central bank will respond "until we are confident inflation converges on 2%", and the bank kept its 2% inflation target through the next review in 2028. It also said next year's semiconductor export strength and government spending will add to demand-side price pressure.

> "We will respond until we are confident inflation converges on 2%." — Bank of Korea Governor Shin Hyun-song, Dec 15

## Crude at $76 and assessed values up 2.83%: prices falling, taxes rising

The Ministry of Land, Infrastructure and Transport published draft assessed values for 2027: standardised detached houses up **2.83%** and standard land parcels up **3.64%**, the largest increases since 2022. Seoul led at **5.45%** and **5.37%**. The assessment ratio was frozen for a fifth year at 53.6% for houses and 65.5% for land, so the increase comes entirely from market prices.

The tax change makes it heavier. A bill passed on Dec 2 raises the statutory floor of the fair market value ratio used for the comprehensive real estate tax from 60% to 70% and lifts the top rate for owners of one or two homes from 2.7% to 3.5%. Analysts estimate the ten most valuable standardised houses will see holding taxes rise **47% to 48%**. The draft values are open for comment from Dec 16 to Jan 4, are published on Jan 22 and finalised on Mar 12.

| Indicator | Dec 15, 2026 close | Change | Basis |
| --- | --- | --- | --- |
| KOSPI | 5,010.04 | -121.20 (-2.36%) | Korea Exchange |
| KOSDAQ | 740.52 | +6.35 (+0.86%) | Korea Exchange |
| USD/KRW | 1,344.40 | +22.10 won | Seoul FX daytime close |
| S&P 500 | 6,893.46 | -91.12 (-1.30%) | New York, Dec 15 |
| Dow | 47,713.51 | -786.04 (-1.62%) | New York, Dec 15 |
| WTI (Jan) | 76.08 | -1.44 (-1.86%) | NYMEX settlement |

## Three trillion won and 591.9 billion won, announced on the same day

Capital spending kept coming even as share prices fell. LG Innotek disclosed a **3 trillion won** programme: 1.05 trillion won for a new domestic FC-BGA substrate plant, 1.22 trillion won for its Vietnamese facility and 700 billion won to upgrade existing domestic lines. HD Hyundai Electric said it will invest **591.9 billion won**, including 265.5 billion won for a transformer plant and 214.7 billion won for a generator plant in Ulsan. Both companies cited AI server and grid demand.

The caution is that this is capacity ahead of confirmed orders. LG Innotek cited Intel Market Research projections of the global FC-BGA market growing from **$5.42 billion** in 2025 to **$9.55 billion** in 2032, a 10.6% annual rate. The payback works only if that growth holds, and if AI server orders stall the depreciation arrives first.

The chip supply chain also moved. Nikkei reported that SK Hynix plans a back-end packaging and testing plant in Miyagi prefecture, northeastern Japan, with an announcement targeted for 2027 and an investment in the hundreds of billions of yen. The candidate site is a roughly 300,000 square metre plot in Ohira village's second Sendai northern industrial park. SK Hynix said nothing has been decided. Moving back-end work rather than front-end avoids Korea's review of national core technology and puts the plant next to equipment and materials suppliers.

## Retail sales tonight, Micron tomorrow

The rest of the week decides direction. US November retail sales arrive on Dec 16 with consensus at **0.0%** month over month and core at **-0.1%**, alongside flash PMIs and EIA crude inventories.

Micron reports on Dec 17 against guidance of **$61.5 billion** in revenue and **$38.15** in adjusted EPS. The ECB is expected to raise its deposit rate to **2.75%** and the Bank of England to **4.25%** the same day, and the Bank of Japan decides on Dec 18 with a move to **1.50%** from 1.25% expected. Four central banks and one memory maker will settle whether December was about rates or about AI demand.

For Korea the next check is closer: whether anyone replaces SK Hynix's buyback as a buyer of foreign selling, and whether foreigners turn while the won stays in the 1,340s. As of Dec 15, neither question had an answer."""

ZH_BODY = """12月15日的韩国股市一天之内两次转向。KOSPI以5,105.12点开盘，午后一度跌至**4,899.99点**，尾盘拉回110.05点，收于**5,010.04点**，比前一交易日下跌**121.20点（2.36%）**。KOSDAQ盘中最低跌2.48%至715.98点，随后转涨，收于**740.52点**，上涨0.86%。

隔夜纽约传来两件事：11月核心生产者价格环比上涨**0.4%**，是预期0.2%的两倍；甲骨文营收增长，但自由现金流为负244亿美元、剩余履约义务下降。纽约联储总裁表示还需要进一步紧缩，标普500的11个行业板块全部下跌，道指跌**786.04点（1.62%）**，回吐全年涨幅。

:::cardnews 2026-12-16

## 守住5,000点的不是指数，而是回购

当天外资在主板净卖出**2.8029万亿韩元**，为连续第8个交易日净卖出，自12月4日以来累计**10.5528万亿韩元**。个人净买入1.6905万亿韩元，机构净买入3,015亿韩元，计入自社股买入的其他法人净买入8,103亿韩元。

问题是这道防线有一半是一次性的。SK海力士10月底决议的**20万亿韩元**回购，到15日已执行约**19.1万亿韩元**，剩余约9,000亿韩元。原定执行到2027年1月28日，但金融当局上月放宽了每日买入上限，因此一两天内就可能结束。同一天，MSCI韩国ETF（EWY）除息，2026年分红为**16.08美元**，是去年2.04美元的8倍，其中63%来自资本利得。部分卖盘因此带有机械性质，而不是看空基本面。

两大权重股的压力最直观。三星电子跌**2.17%**至**171,700韩元**，SK海力士跌**3.02%**至**1,155,000韩元**。三星电子盘中市值一度降至**990.4万亿韩元**，收盘回到**1,003.8万亿韩元**。外资净卖出SK海力士8,504亿韩元、三星电子7,881亿韩元，位居个股净卖出前两位。

## 1,344韩元的汇率与突破106的美元指数

韩元对美元白天交易收于**1,344.40韩元**，比前一交易日收盘价1,322.30上涨**22.10韩元（1.67%）**，为11月23日以来最高，盘中触及1,345.00。美元指数升至**106.014**，是2025年3月以来首次突破106；日元对美元报161.886，接近7月30日日本当局干预前的水准。

直接原因是股票卖盘本身。外资卖出韩股换来的韩元变成美元需求，股市资金外流与汇率上升是同一件事。美国进一步紧缩的预期提供了第二推力。

留下的是进口成本。用美元采购原料的企业，成本比前一天高出1.67%。WTI跌至**76.08美元**、创8月初以来最低，能抵消一部分，但前提是汇率不再比油价跌得更快。

## 核心PPI 0.4%推出85%，韩国央行总裁说了同一句话

美国11月生产者价格环比下降**0.1%**，同比涨幅从6.3%降至**5.7%**，但降幅全部来自下跌6.8%的能源。剔除食品与能源的核心PPI上涨**0.4%**，是预期0.2%的两倍，服务价格涨0.5%。市场交易的是核心数据：CME美联储观察工具显示1月加息25个基点的概率为**85%**，Kalshi为79%。

美联储自9月以来已加息两次，当前目标区间为**4.00%至4.25%**。纽约联储总裁威廉姆斯15日表示，明年可能还需要进一步紧缩。但美债仍然上涨，10年期收益率降至**4.838%**，2年期降至**4.689%**——股票下跌时资金流向债券。一边给更高的政策利率定价、一边买入久期，本身就是对增长放缓的定价。

同一天在首尔，韩国银行总裁申铉松表示，将"在确信物价向2%收敛之前持续应对"，并把2%的物价稳定目标维持到2028年的下次检查。韩国银行还判断，明年半导体出口向好与政府支出将加大需求侧物价压力。

> "在确信物价向2%收敛之前，我们会持续应对。" —— 韩国银行总裁申铉松，12月15日

## 76美元的油价与2.83%的公示价：物价在降，税在涨

韩国国土交通部公布2027年标准公示价格草案：标准单独住宅上涨**2.83%**，标准地价上涨**3.64%**，为2022年以来最大涨幅。首尔分别为**5.45%**和**5.37%**，居全国首位。市价反映率连续5年冻结在住宅53.6%、土地65.5%，因此这轮上涨全部来自市价而非现实化率。

税制叠加后体感更重。12月2日国会通过的综合不动产税法修正案，把公允市场价值比率法定下限从60%提高到70%，1至2套住房持有者的最高税率从2.7%升至3.5%。据测算，公示价格最高的10套标准住宅持有税将增加**47%至48%**。草案自12月16日至2027年1月4日公开征求意见，1月22日公布，3月12日最终调整公布。

| 指标 | 2026-12-15收盘 | 变动 | 基准 |
| --- | --- | --- | --- |
| KOSPI | 5,010.04 | -121.20 (-2.36%) | 韩国交易所 |
| KOSDAQ | 740.52 | +6.35 (+0.86%) | 韩国交易所 |
| 韩元/美元 | 1,344.40 | +22.10韩元 | 首尔外汇市场白天收盘 |
| 标普500 | 6,893.46 | -91.12 (-1.30%) | 纽约 12/15 |
| 道指 | 47,713.51 | -786.04 (-1.62%) | 纽约 12/15 |
| WTI（1月） | 76.08 | -1.44 (-1.86%) | NYMEX结算 |

## 同一天公布的3万亿韩元与5,919亿韩元

股价下跌的同一天，设备订单仍在出来。LG伊诺特公示**3万亿韩元**投资：国内FC-BGA基板新厂1.05万亿韩元、越南生产法人1.22万亿韩元、既有国内产线升级7,000亿韩元。HD现代电气表示将在国内外投资**5,919亿韩元**，其中蔚山变压器新厂2,655亿韩元、发电机新厂2,147亿韩元。两家公司给出的依据都是AI服务器与电网需求。

需要留意的是，这是面向客户需求的提前投资，而不是已确认的订单。LG伊诺特引用的Intel Market Research预测认为，全球FC-BGA市场将从2025年的**54.2亿美元**增至2032年的**95.5亿美元**，年均增长10.6%。只有这个增速成立，回收才算得过账；若AI服务器订单停滞，折旧会先到。

半导体产能布局也在变化。日本经济新闻报道，SK海力士计划在日本宫城县新建后工序（封装、检测）工厂，目标在2027年内公布计划，投资规模达**数千亿日元**。候选地是大衡村第二仙台北部核心工业园区约**30万平方米**的地块。SK海力士表示"尚无确定事项"。先移后工序而非前工序，既可避开韩国政府对国家核心技术的审查，又能贴近设备与材料供应链。

## 16日夜美国零售，17日美光

本周剩下的日程决定方向。12月16日公布美国11月零售销售，市场预期环比**0.0%**、核心**-0.1%**，同日还有初值PMI与EIA原油库存。

12月17日美光发布财报，公司指引为营收**615亿美元**（±15亿）、调整后EPS **38.15美元**（±1.00）。同日欧洲央行预计将存款利率上调至**2.75%**、英国央行上调至**4.25%**，12月18日日本央行预计从1.25%上调至**1.50%**。四家央行加一家存储厂，将判定12月的下跌究竟是利率问题还是AI需求问题。

对韩国股市来说，下一个观察点更近：SK海力士回购结束后有没有新的买盘承接外资卖压，韩元停留在1,340区间时外资是否转向。截至12月15日，这两个问题都还没有答案。"""

JA_BODY = """12月15日の韓国市場は一日に二度、向きを変えた。KOSPIは5,105.12で寄り付き、午後に**4,899.99**まで下げたあと、大引けにかけて110.05ポイント戻して**5,010.04**。前日比**121.20ポイント（2.36%）安**である。KOSDAQは一時2.48%安の715.98まで下げたが、プラスに転じて**740.52**、0.86%高で引けた。

前夜のニューヨークから届いた材料は二つ。11月のコア生産者物価が**0.4%**上昇して予想0.2%の2倍となり、オラクルは増収ながらフリーキャッシュフローが244億ドルの赤字、受注残も減少した。ニューヨーク連銀総裁が追加引き締めに言及したことも重なり、S&P500は11業種すべてが下げ、ダウは**786.04ポイント（1.62%）安**と年初来の上昇分をすべて返上した。

:::cardnews 2026-12-16

## 5,000を守ったのは指数ではなく自社株買いだった

需給を見ると、防御線がどこから来たか分かる。外国人は主力市場で**2兆8,029億ウォン**を売り越し、12月4日から**8営業日連続**、累計**10兆5,528億ウォン**となった。個人は1兆6,905億ウォン、機関は3,015億ウォンを買い、自社株買いが計上されるその他法人も8,103億ウォンを買った。

問題はこの支えの半分が一過性だという点である。SKハイニックスは10月末に決めた**20兆ウォン**の自社株買いのうち、15日までに約**19兆1,000億ウォン**を執行し、残りは約9,000億ウォンになった。当初は2027年1月28日までだったが、金融当局が先月、1日あたりの取得上限を緩和したため、1〜2日で終わる可能性がある。同日、MSCI韓国ETF（EWY）は分配落ちとなり、2026年の分配金は**16.08ドル**と前年2.04ドルの8倍、うち63%がキャピタルゲインだった。売りの一部が機械的だったのはこのためだ。

二大銘柄の下げはより明確である。サムスン電子は**2.17%安**の**171,700ウォン**、SKハイニックスは**3.02%安**の**1,155,000ウォン**。サムスンは一時**990兆4,000億ウォン**まで時価総額を減らし、終値では**1,003兆8,000億ウォン**を回復した。外国人はSKハイニックス8,504億ウォン、サムスン7,881億ウォンを売り、売り越し上位1・2位となった。

## 1,344ウォンとドル指数106

ウォンは昼間取引を**1ドル=1,344.40ウォン**で終え、前日終値1,322.30から**22.10ウォン（1.67%）**上昇した。11月23日以来の高値で、場中には1,345.00まで上がった。ドル指数は**106.014**と2025年3月以来はじめて106を超え、ドル円も161.886円まで円安が進んで7月30日の介入前の水準に近づいた。

直接の原因は株の売りそのものだ。外国人が株を売って得たウォンがドル需要になるため、株式からの流出と為替の上昇は同じ出来事である。米国の追加引き締め観測が二段目の押し上げになった。

残るのは輸入コストである。ドルで原料を買う企業のコストは前日より1.67%上がった計算になる。WTIが**76.08ドル**と8月初旬以来の安値まで下がったことが一部を相殺するが、ウォンが原油より速く下落すれば相殺にはならない。

## コアPPI 0.4%が示した85%、韓国銀行総裁も同じ言葉

米国の11月生産者物価は前月比**0.1%下落**、前年比は6.3%から**5.7%**に鈍化した。だが下落分はすべて6.8%下がったエネルギーである。食品とエネルギーを除くコアは**0.4%**上昇し、予想0.2%の2倍、サービスは0.5%上がった。市場が読んだのはコアである。CMEフェドウォッチの1月利上げ確率は**85%**、Kalshiは79%を示した。

FRBは9月以降2回利上げし、政策金利は**4.00〜4.25%**にある。ニューヨーク連銀のウィリアムズ総裁は15日、来年も追加の引き締めが必要になると述べた。それでも米国債は買われ、10年債利回りは**4.838%**、2年債は**4.689%**に低下した。株安で資金が債券に向かったためである。より高い政策金利を織り込みながらデュレーションを買う動きは、成長鈍化の値付けでもある。

同日のソウルでは、韓国銀行の申鉉松（シン・ヒョンソン）総裁が「物価が2%に収束するという確信が持てるまで対応する」と述べ、2%の物価安定目標を2028年の次回点検まで維持するとした。来年の半導体輸出の好調と政府支出が需要側の物価圧力を高めるという判断も示した。

> 「物価が2%に収束するという確信が持てるまで対応します」 — 韓国銀行総裁 申鉉松、12月15日

## 原油76ドルと公示価格2.83%――物価は下がり、税は上がる

韓国国土交通部は2027年基準の標準公示価格案を発表した。標準単独住宅は**2.83%**、標準地は**3.64%**上昇し、2022年以来5年ぶりの大きさとなった。ソウルは**5.45%**と**5.37%**で全国最高だった。市価反映率は住宅53.6%、土地65.5%で5年連続の据え置きであり、今回の上昇はすべて市価から来ている。

税制が重なる。12月2日に国会を通過した総合不動産税法改正で、公正市場価額比率の法定下限が60%から70%に上がり、1・2住宅保有者の最高税率は2.7%から3.5%になる。公示価格上位10件の標準住宅は保有税が**47〜48%**増えると推計された。案は12月16日から1月4日まで縦覧され、1月22日に公示、3月12日に最終調整される。

| 指標 | 2026年12月15日終値 | 前日比 | 基準 |
| --- | --- | --- | --- |
| KOSPI | 5,010.04 | -121.20 (-2.36%) | 韓国取引所 |
| KOSDAQ | 740.52 | +6.35 (+0.86%) | 韓国取引所 |
| ウォン/ドル | 1,344.40 | +22.10ウォン | ソウル外国為替市場 昼間終値 |
| S&P500 | 6,893.46 | -91.12 (-1.30%) | ニューヨーク 12/15 |
| ダウ | 47,713.51 | -786.04 (-1.62%) | ニューヨーク 12/15 |
| WTI（1月限） | 76.08 | -1.44 (-1.86%) | NYMEX清算値 |

## 同じ日に出た3兆ウォンと5,919億ウォン

株価が揺れた日にも設備発注は出た。LGイノテックはFC-BGA基板の国内新工場に1兆492億ウォン、ベトナム生産法人に1兆2,194億ウォン、既存国内設備の高度化に7,000億ウォンを投じ、総額**3兆ウォン**の投資を公示した。HD現代エレクトリックは蔚山の変圧器新工場2,655億ウォン、発電機新工場2,147億ウォンなど国内外に**5,919億ウォン**を投じると発表した。両社ともAIサーバーと電力網の需要を根拠に挙げている。

注意すべきは、これが確定受注ではなく需要先取りの投資だという点である。LGイノテックが引いたIntel Market Researchの予測では、世界のFC-BGA市場は2025年の**54億2,000万ドル**から2032年に**95億5,000万ドル**へ年率10.6%で成長する。この成長が続く場合にだけ回収は合い、AIサーバーの発注が止まれば減価償却が先に残る。

半導体の生産網も動いた。日本経済新聞は、SKハイニックスが宮城県に後工程（パッケージ・検査）工場を新設する方針で日韓両政府と調整を進め、2027年中の計画発表を視野に入れていると報じた。投資規模は数千億円とされ、候補地は大衡村の第2仙台北部中核工業団地の約**30万平方メートル**。SK側は「確定した事項はない」としている。前工程ではなく後工程を先に移すのは、韓国政府が審査する国家核心技術を避け、装置・材料の供給網に近づくためである。

## 16日夜の米小売売上高、17日のマイクロン

今週残りの日程が方向を決める。12月16日に米11月小売売上高が発表され、市場予想は前月比**0.0%**、自動車を除くコアは**-0.1%**。同日にフラッシュPMIとEIA原油在庫も出る。

12月17日にはマイクロンが決算を発表する。会社側のガイダンスは売上高**615億ドル**（±15億）、調整後EPS**38.15ドル**（±1.00）。同日にECBが預金金利を**2.75%**へ、イングランド銀行が**4.25%**へ引き上げると予想され、12月18日には日銀が1.25%から**1.50%**へ上げるとみられている。中央銀行4行とメモリー1社が、12月の下落が金利のせいなのかAI需要のせいなのかを判定する。

韓国市場の次の確認点はもっと近い。SKハイニックスの自社株買いが終わったあと外国人売りを受け止める買い手がいるのか、ウォンが1,340ウォン台にとどまる間に外国人が戻るのか。12月15日時点で、どちらにも答えは出ていない。"""

en = {
    "title": "A KOSPI that held 5,010, a dollar above 106 and four-month-low crude: industry daily 12 for Dec 16",
    "deck": "Foreigners sold a net 2.80 trillion won for an eighth straight session, the KOSPI touched 4,899.99 and buybacks plus retail investors held the 5,000 line. Core producer prices at 0.4% put a January hike at 85%, the Dow gave back its 2026 gain, and Seoul publishes draft assessed values from Dec 16.",
    "summary": [
        "The KOSPI closed at 5,010.04, down 121.20 points (2.36%), after trading as low as 4,899.99. Foreigners sold a net 2.80 trillion won, an eighth consecutive session, taking the total to 10.55 trillion won since Dec 4, while individuals bought 1.69 trillion won.",
        "November core PPI rose 0.4% against a 0.2% forecast and CME FedWatch put a January hike at 85%. The Dow fell 786.04 points (1.62%) to erase its gain for the year, the S&P 500 closed at 6,893.46 and WTI settled at $76.08, the lowest since early August.",
        "The won closed at 1,344.40 per dollar, up 22.10, and the dollar index reached 106.014 for the first time since March 2025. Seoul's draft 2027 assessed values rose 2.83% nationally and 5.45% in Seoul, with comments open from Dec 16.",
    ],
    "tags": ["KOSPI", "foreign selling", "won", "US PPI", "Federal Reserve", "SK Hynix", "assessed value", "LG Innotek", "crude oil"],
    "body": EN_BODY,
    "sources": [
        {"name": "Yonhap News — KOSPI closes at 5,010.04, down 2.36%", "url": "https://www.yna.co.kr/view/AKR20261215140351008",
         "note": "KOSPI 5,010.04 (-121.20), KOSDAQ 740.52 (+6.35), intraday low 4,899.99, foreigners net sellers for an eighth session, cumulative 10.55 trillion won"},
        {"name": "Yonhap News — Samsung Electronics falls 2.17%, market value briefly below 1,000 trillion won", "url": "https://www.yna.co.kr/view/AKR20261215043152008",
         "note": "Samsung 171,700 won (-2.17%), SK Hynix 1,155,000 won (-3.02%), foreign sales of 850.4 billion and 788.1 billion won"},
        {"name": "Edaily — Won closes at 1,344.4 per dollar on foreign equity selling", "url": "https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=04149206645678848",
         "note": "1,344.40 (+22.10, +1.67%), highest since Nov 23, dollar index 106.04"},
        {"name": "CNBC — 10-year Treasury yield slides as traders seek safety", "url": "https://www.cnbc.com/2026/12/15/treasury-yields-wholesale-inflation-data.html",
         "note": "PPI -0.1% m/m and 5.7% y/y, core +0.4%, 10-year 4.835%, 2-year 4.683%, January hike odds 85%, fed funds 4.00-4.25%"},
        {"name": "Yonhap News — Oil falls nearly 2% to a four-month low", "url": "https://www.yna.co.kr/view/AKR20261216010100072",
         "note": "Brent $83.17 (-1.61, -1.90%), WTI $76.08 (-1.44, -1.86%), lowest since early August"},
        {"name": "Ministry of Land, Infrastructure and Transport — 2027 draft standard land and house values", "url": "https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793785",
         "note": "Standard land +3.64%, standard houses +2.83%, assessment ratios 65.5% and 53.6%, comments Dec 16 to Jan 4"},
        {"name": "LG Innotek — 3 trillion won investment in semiconductor substrates", "url": "https://www.lg.co.kr/media/release/30896",
         "note": "1.05 trillion won new domestic FC-BGA plant, 1.22 trillion won Vietnam, 700 billion won upgrades"},
        {"name": "Nikkei via Yonhap — SK Hynix plans back-end plant in Miyagi", "url": "https://www.yna.co.kr/view/AKR20261215014951073",
         "note": "Announcement targeted for 2027, hundreds of billions of yen, 300,000 square metre site in Ohira, SK says nothing decided"},
    ],
    "factCheck": {
        "title": "What we verified and what we could not",
        "note": ("All figures are Dec 15, 2026 closes and settlements, checked at 07:15 KST on Dec 16, when Korean, Chinese and Japanese markets had not opened and the US had closed at 06:00 KST.\n\n"
                 "Verified: KOSPI 5,010.04 (-121.20, -2.36%), KOSDAQ 740.52 (+6.35, +0.86%), intraday low 4,899.99, Samsung 171,700 won (-2.17%), SK Hynix 1,155,000 won (-3.02%), USD/KRW 1,344.40 (+22.10), dollar index 106.014, Dow 47,713.51 (-786.04), S&P 500 6,893.46 (-91.12), Nasdaq 23,106.43 (-202.32), 10-year 4.838%, 2-year 4.689%, 30-year 5.241%, November PPI -0.1% with a 5.7% annual rate and core +0.4%, WTI $76.08 and Brent $83.17, standard house values +2.83% and land +3.64%, LG Innotek 3 trillion won, HD Hyundai Electric 591.9 billion won.\n\n"
                 "Where sources differ: foreign net selling on the KOSPI is reported as 2.8034 trillion won by Yonhap and 2.8029 trillion won by MoneyToday and BusinessKorea; we used 2.8029 trillion and noted the range. The S&P 500 close appears as 6,893.46 on CNBC, MarketWatch and AP and 6,895.22 on some quote aggregators; we used 6,893.46. The 10-year yield ranged from 4.831% to 4.851% across sources and is rounded to 4.84%. The dollar index is 106.014 per Yonhap and 106.04 per Edaily.\n\n"
                 "Not verified: the Dec 15 Dubai crude assessment (the strip uses WTI instead), actual November US retail sales (only the 0.0% and -0.1% consensus), Micron's Dec 17 results, the ECB and Bank of England decisions, the Bank of Japan decision on Dec 18, and whether the SK Hynix Miyagi plant is confirmed, its investment size and construction date. SK Hynix says nothing has been decided. The 900 billion won remaining in the SK Hynix buyback is as of Dec 15 and may already have changed."),
    },
    "disclaimer": "This article is for information only and is not investment advice. Figures may differ from later official revisions.",
    "author": "Insight Brief editorial desk",
    "authorRole": "Markets and industry",
    "readMinutes": 12,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
}

zh = {
    "title": "守住5,010点的KOSPI、突破106的美元与四个月低点油价——12月16日产业日报12条",
    "deck": "外资连续8个交易日净卖出2.8029万亿韩元，KOSPI盘中跌至4,899.99点，回购与个人投资者守住5,000点。同日核心PPI上涨0.4%，1月加息概率升至85%，道指回吐全年涨幅。韩国16日起公开2027年标准公示价格草案。",
    "summary": [
        "KOSPI收于5,010.04点，下跌121.20点（2.36%），盘中最低4,899.99点。外资净卖出2.8029万亿韩元，为连续第8个交易日，自12月4日以来累计10.5528万亿韩元，个人净买入1.6905万亿韩元。",
        "美国11月核心PPI环比涨0.4%，是预期的两倍，CME美联储观察工具显示1月加息概率85%。道指跌786.04点（1.62%）回吐全年涨幅，标普500收于6,893.46点，WTI结算价76.08美元，为8月初以来最低。",
        "韩元收于1美元兑1,344.40韩元，上涨22.10韩元；美元指数升至106.014，为2025年3月以来首次。韩国2027年标准公示价格草案全国上涨2.83%、首尔上涨5.45%，16日起公开征求意见。",
    ],
    "tags": ["KOSPI", "外资净卖出", "韩元汇率", "美国PPI", "美联储", "SK海力士", "公示价格", "LG伊诺特", "原油"],
    "body": ZH_BODY,
    "sources": [
        {"name": "韩联社 — KOSPI下跌2.36%收于5,010.04点", "url": "https://www.yna.co.kr/view/AKR20261215140351008",
         "note": "KOSPI 5,010.04（-121.20），KOSDAQ 740.52（+6.35），盘中低点4,899.99，外资连续8个交易日净卖出，累计10.5528万亿韩元"},
        {"name": "韩联社 — 三星电子跌2.17%，盘中市值跌破1,000万亿韩元", "url": "https://www.yna.co.kr/view/AKR20261215043152008",
         "note": "三星171,700韩元（-2.17%），SK海力士1,155,000韩元（-3.02%），外资卖出8,504亿与7,881亿韩元"},
        {"name": "Edaily — 韩元收于1,344.4韩元，受外资卖股影响", "url": "https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=04149206645678848",
         "note": "1,344.40（+22.10，+1.67%），11月23日以来最高，美元指数106.04"},
        {"name": "CNBC — 10年期美债收益率因避险买盘下滑", "url": "https://www.cnbc.com/2026/12/15/treasury-yields-wholesale-inflation-data.html",
         "note": "PPI环比-0.1%、同比5.7%，核心+0.4%，10年期4.835%，2年期4.683%，1月加息概率85%，联邦基金利率4.00~4.25%"},
        {"name": "韩联社 — 国际油价跌近2%，创四个月新低", "url": "https://www.yna.co.kr/view/AKR20261216010100072",
         "note": "布伦特83.17美元（-1.61，-1.90%），WTI 76.08美元（-1.44，-1.86%），8月初以来最低"},
        {"name": "韩国国土交通部 — 2027年标准地、标准住宅公示价格草案", "url": "https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793785",
         "note": "标准地+3.64%，标准住宅+2.83%，市价反映率65.5%与53.6%，12月16日至1月4日公开"},
        {"name": "LG伊诺特 — 向半导体基板投资3万亿韩元", "url": "https://www.lg.co.kr/media/release/30896",
         "note": "国内FC-BGA新厂1.05万亿韩元、越南1.22万亿韩元、既有产线升级7,000亿韩元"},
        {"name": "日本经济新闻（韩联社转引）— SK海力士拟在宫城设后工序工厂", "url": "https://www.yna.co.kr/view/AKR20261215014951073",
         "note": "目标2027年内公布，规模数千亿日元，大衡村约30万平方米用地，SK称尚无确定事项"},
    ],
    "factCheck": {
        "title": "已核实与未能核实的内容",
        "note": ("所有指标为2026年12月15日收盘价与结算价，基准时间为12月16日07:15（韩国时间），此时韩、中、日市场尚未开盘，美股已于06:00收盘。\n\n"
                 "已核实：KOSPI 5,010.04（-121.20，-2.36%）、KOSDAQ 740.52（+6.35，+0.86%）、盘中低点4,899.99、三星电子171,700韩元（-2.17%）、SK海力士1,155,000韩元（-3.02%）、韩元1,344.40（+22.10）、美元指数106.014、道指47,713.51（-786.04）、标普500 6,893.46（-91.12）、纳指23,106.43（-202.32）、10年期4.838%、2年期4.689%、30年期5.241%、11月PPI环比-0.1%、同比5.7%、核心+0.4%、WTI 76.08美元、布伦特83.17美元、标准住宅+2.83%、标准地+3.64%、LG伊诺特3万亿韩元、HD现代电气5,919亿韩元。\n\n"
                 "口径存在差异的：外资KOSPI净卖出，韩联社报2.8034万亿韩元，MoneyToday与BusinessKorea报2.8029万亿韩元，本文采用2.8029万亿并注明区间；标普500收盘价CNBC、MarketWatch与AP为6,893.46，部分行情聚合为6,895.22，本文采用6,893.46；10年期收益率各来源在4.831%至4.851%之间，取4.84%；美元指数韩联社为106.014、Edaily为106.04。\n\n"
                 "未能核实：12月15日迪拜原油官方公布值（指标带改用WTI）、11月美国零售销售实际值（仅引用0.0%与-0.1%的预期）、12月17日美光业绩、欧洲央行与英国央行决议、12月18日日本央行决议，以及SK海力士宫城工厂是否最终确定、投资额与开工时间（公司称尚无确定事项）。SK海力士回购剩余9,000亿韩元为12月15日数据，之后可能变化。"),
    },
    "disclaimer": "本文仅供信息参考，不构成投资建议。数据可能因后续官方修订而变化。",
    "author": "Insight Brief 编辑部",
    "authorRole": "市场与产业",
    "readMinutes": 12,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
}

ja = {
    "title": "5,010を守ったKOSPI、106を超えたドル、4カ月ぶり安値の原油 — 12月16日 産業デイリー12選",
    "deck": "外国人は8営業日連続で2兆8,029億ウォンを売り越し、KOSPIは一時4,899.99まで下げたが、自社株買いと個人が5,000を支えた。コア生産者物価0.4%で1月利上げ確率は85%に上がり、ダウは年初来の上昇分を返上した。韓国は16日から2027年公示価格案の縦覧が始まる。",
    "summary": [
        "KOSPIは5,010.04で引け、121.20ポイント（2.36%）安。場中は4,899.99まで下げた。外国人は2兆8,029億ウォンを売り越し、8営業日連続、12月4日からの累計は10兆5,528億ウォン。個人は1兆6,905億ウォンを買った。",
        "米国の11月コア生産者物価は予想0.2%に対し0.4%上昇し、CMEフェドウォッチの1月利上げ確率は85%。ダウは786.04ポイント（1.62%）安で年初来の上昇分を失い、S&P500は6,893.46、WTIは76.08ドルと8月初旬以来の安値で清算した。",
        "ウォンは1ドル=1,344.40ウォンと22.10ウォン上昇し、ドル指数は2025年3月以来はじめて106.014をつけた。韓国の2027年標準公示価格案は全国2.83%、ソウル5.45%の上昇で、16日から意見聴取が始まる。",
    ],
    "tags": ["KOSPI", "外国人売り", "ウォン", "米PPI", "FRB", "SKハイニックス", "公示価格", "LGイノテック", "原油"],
    "body": JA_BODY,
    "sources": [
        {"name": "聯合ニュース — KOSPIは2.36%安の5,010.04で引け", "url": "https://www.yna.co.kr/view/AKR20261215140351008",
         "note": "KOSPI 5,010.04（-121.20）、KOSDAQ 740.52（+6.35）、場中安値4,899.99、外国人8営業日連続売り越し、累計10兆5,528億ウォン"},
        {"name": "聯合ニュース — サムスン電子2.17%安、時価総額が一時1,000兆ウォンを下回る", "url": "https://www.yna.co.kr/view/AKR20261215043152008",
         "note": "サムスン171,700ウォン（-2.17%）、SKハイニックス1,155,000ウォン（-3.02%）、外国人8,504億・7,881億ウォンの売り"},
        {"name": "Edaily — ウォンは1,344.4ウォンで引け、外国人株売りが影響", "url": "https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=04149206645678848",
         "note": "1,344.40（+22.10、+1.67%）、11月23日以来の高値、ドル指数106.04"},
        {"name": "CNBC — 米10年債利回りは逃避買いで低下", "url": "https://www.cnbc.com/2026/12/15/treasury-yields-wholesale-inflation-data.html",
         "note": "PPI前月比-0.1%・前年比5.7%、コア+0.4%、10年4.835%、2年4.683%、1月利上げ確率85%、FF金利4.00〜4.25%"},
        {"name": "聯合ニュース — 原油は需要鈍化見通しで約2%安、4カ月ぶり安値", "url": "https://www.yna.co.kr/view/AKR20261216010100072",
         "note": "ブレント83.17ドル（-1.61、-1.90%）、WTI 76.08ドル（-1.44、-1.86%）、8月初旬以来の安値"},
        {"name": "韓国国土交通部 — 2027年標準地・標準住宅公示価格案", "url": "https://www.korea.kr/briefing/pressReleaseView.do?newsId=156793785",
         "note": "標準地+3.64%、標準住宅+2.83%、市価反映率65.5%と53.6%、12月16日〜1月4日縦覧"},
        {"name": "LGイノテック — 半導体基板に3兆ウォン投資", "url": "https://www.lg.co.kr/media/release/30896",
         "note": "国内FC-BGA新工場1兆492億ウォン、ベトナム1兆2,194億ウォン、既存設備高度化7,000億ウォン"},
        {"name": "日本経済新聞（聯合ニュース転載）— SKハイニックスが宮城に後工程工場", "url": "https://www.yna.co.kr/view/AKR20261215014951073",
         "note": "2027年中の計画発表を視野、数千億円規模、大衡村の約30万平方メートル、SKは確定事項なし"},
    ],
    "factCheck": {
        "title": "確認したこと・できなかったこと",
        "note": ("すべての指標は2026年12月15日の終値・清算値で、12月16日07:15（韓国時間）時点の確認。韓国・中国・日本は寄り前、米国は06:00に取引を終えている。\n\n"
                 "確認したこと：KOSPI 5,010.04（-121.20、-2.36%）、KOSDAQ 740.52（+6.35、+0.86%）、場中安値4,899.99、サムスン電子171,700ウォン（-2.17%）、SKハイニックス1,155,000ウォン（-3.02%）、ウォン1,344.40（+22.10）、ドル指数106.014、ダウ47,713.51（-786.04）、S&P500 6,893.46（-91.12）、ナスダック23,106.43（-202.32）、10年債4.838%、2年債4.689%、30年債5.241%、11月PPI前月比-0.1%・前年比5.7%・コア+0.4%、WTI 76.08ドル、ブレント83.17ドル、標準住宅+2.83%、標準地+3.64%、LGイノテック3兆ウォン、HD現代エレクトリック5,919億ウォン。\n\n"
                 "数値が分かれるもの：外国人のKOSPI売り越しは聯合ニュース2兆8,034億ウォン、MoneyTodayとBusinessKoreaは2兆8,029億ウォンで、本文は2兆8,029億ウォンを用い幅を明記した。S&P500の終値はCNBC・MarketWatch・APが6,893.46、一部の集計が6,895.22で、6,893.46を採用。10年債利回りは4.831〜4.851%と幅があり4.84%に丸めた。ドル指数は聯合ニュース106.014、Edaily 106.04。\n\n"
                 "確認できなかったこと：12月15日のドバイ原油の公表値（指標帯はWTIで代替）、11月米小売売上高の実績（0.0%と-0.1%の予想のみ）、12月17日のマイクロン決算、ECBとイングランド銀行の決定、12月18日の日銀決定、SKハイニックスの宮城工場の確定可否・投資額・着工時期（同社は確定事項なしと回答）。自社株買いの残り9,000億ウォンは12月15日時点で、その後変わりうる。"),
    },
    "disclaimer": "本記事は情報提供のみを目的とし、投資勧誘ではありません。数値は後日の公式発表で変わりうる。",
    "author": "インサイトブリーフ編集部",
    "authorRole": "市場・産業",
    "readMinutes": 12,
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
}

out = {
    "articleId": AID,
    "lang": "en,zh,ja",
    "sourceHash": "",
    "generatedAt": "2026-12-16T07:15:00+09:00",
    "note": "en·zh·ja 직접 원고. 지표는 2026-12-15 종가·정산가. 카드는 국가별로 다른 기사를 씁니다.",
}
for L, b in (("en", en), ("zh", zh), ("ja", ja)):
    blk = dict(b)
    blk["coverImage"] = f"assets/img/articles/{AID}.{L}.jpg"
    out[L] = blk
    for k in ("title", "deck", "body"):
        assert ":::" not in blk[k].replace(":::cardnews 2026-12-16", ""), (L, k)

ko = json.load(open(os.path.join(ROOT, "_article_1216_ko.json"), encoding="utf-8"))
src_hash = hashlib.sha1((ko["title"] + "\n" + ko["body"]).encode("utf-8")).hexdigest()[:12]
out["sourceHash"] = src_hash

with open(os.path.join(ROOT, "_i18n_1216.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("i18n ok, hash", src_hash)
print("len en/zh/ja body:", len(EN_BODY), len(ZH_BODY), len(JA_BODY))
