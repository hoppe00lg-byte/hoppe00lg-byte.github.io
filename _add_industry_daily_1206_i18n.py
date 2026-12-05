#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""「全体産業デイリー12選」2026-12-06 — en/zh/ja 版を直接書きます（翻訳ではなく各市場の記事）。"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "industry-daily-12-20261206"
HASH = "d6140952d3a8"

en_body = """The last trading day of the week was Dec 4, and it settled three questions at once: whether AI revenue expectations still support the data-centre build-out, whether the Federal Reserve can hike into a labour market that lost jobs, and whether Washington will legislate or fight before Christmas. The answers were no, yes and not yet. US markets are closed on Sunday, so every figure here is the Dec 4 close or settlement.

:::cardnews 2026-12-06

## A flat week that ended with a 2% day

The S&P 500 finished at 7,297.07, down 1.47% on Dec 4 and 0.07% lower for the week. The Dow closed at 50,760.79 (-0.77%) and the Nasdaq Composite at 24,186.78 (-2.37%). Within the S&P 500, advancing issues still outnumbered decliners, and six of eleven sectors fell, led by information technology at -3.8%. That combination is the signature of a market falling on its heaviest members rather than on broad deterioration.

The trigger came from two reports rather than from data. The Wall Street Journal put OpenAI's annualised revenue at roughly 50 billion dollars at the end of November, flat with late September and about 20% below its internal fourth-quarter target. Semafor reported that Nvidia would likely miss the deadline for its quarterly 10-Q filing, and Nvidia fell 7.81% to 138.81 dollars. Oracle lost 9.5% to a three-year low, and CoreWeave, Nebius and IREN each fell more than 11% because they borrow against contracted AI capacity.

| Gauge | Dec 4 close | Day | Week |
| --- | --- | --- | --- |
| S&P 500 | 7,297.07 | -1.47% | -0.07% |
| Dow | 50,760.79 | -0.77% | -0.03% |
| Nasdaq Composite | 24,186.78 | -2.37% | -0.20% |
| US 10-year | 5.014% | -6.6bp | — |
| WTI (Jan) | 83.15 dollars | -1.43% | +0.07 dollars |
| Gold (spot) | 3,728.51 dollars | -0.1% | +2.0% |

## A Fed hiking into a labour market that lost jobs

November payrolls fell 6,000 against a consensus of +85,000 to +90,000, and September and October were revised down by a combined 78,000. The unemployment rate fell to 4.0% from 4.1% because the labour force shrank, not because hiring improved. Yet fed funds futures on Dec 4 still priced a 25bp increase at the Dec 8-9 meeting at 96.6%, taking the target range to 4.00-4.25%.

> "We think the labor market's problem is supply, not demand. The economy remains at full employment."
> - Ed Yardeni, Yardeni Research, Dec 5

That reading is defensible: October JOLTS, released Dec 1, showed 7.739 million openings against 7.435 million expected, and the November ISM services index came in at 55.8. Low hiring and low firing at the same time is what a supply-constrained labour market looks like. It is also why the December hike is treated as settled and the dot plot is not: September's projections had a 4.1% median for end-2027, while futures imply about 4.7%.

## Three deadlines in five days

The Federal Reserve decides on Dec 9 at 2 p.m. ET, publishing the Summary of Economic Projections for the first time since September. November CPI follows on Dec 10 at 8:30 a.m. ET; consensus is 0.0% month on month for headline and +0.2% for core, which would leave annual inflation at 3.7% and lift core to 2.9% from 2.6%. The Cleveland Fed's nowcast is -0.06% and +0.21%. Gasoline futures settled at 2.46 dollars a gallon on Dec 4, well below the 3.65 dollar retail price on Nov 30, so the energy contribution to November CPI is negative.

The third deadline is political. Federal funding expires on Dec 11, and Senate leaders had not released stopgap text as of Dec 5. Majority Leader John Thune has filed cloture on a Ukraine assistance bill to serve as the vehicle, and negotiators are still choosing between a narrow extension into March and a larger package that would carry the defense authorisation bill, the farm bill and disaster relief. Democrats want language restricting funds for offensive operations against Iran; Republicans want supplemental Pentagon spending. A shutdown is unlikely but not priced out.

## The AI trade's filing problem

Nvidia's 7.81% fall is worth separating from the OpenAI story. A late 10-Q is a disclosure event, not an order cut, and the PHLX Semiconductor Index is still up about 32% this year even after a 6.4% drop on Dec 4. But a delayed filing tells you management and its auditors are arguing about something, and in a stock priced at this multiple the market does not wait to learn what.

The read-through arrives this week. Broadcom reports on Dec 9 and Adobe the same evening, Costco and Ciena on Dec 10, and Micron on Dec 17 closes the September quarter. Broadcom is the cleanest gauge of custom AI accelerator demand, because its revenue is contracted rather than promised. If its order book holds while OpenAI's revenue growth stalls, the market has to decide whether the constraint is demand for AI or the ability to pay for it.

## Insurance, not duration

Gold ended at 3,728.51 dollars an ounce, up about 2% on the week and higher for a second week, while the dollar index held near 105 and the 10-year yield stayed above 5%. Gold rising with real yields is unusual, and the explanation this time is specific: the NSA, CISA and the White House cyber office warned jointly that advances in AI could threaten widely used encryption, and eight large technology firms echoed the call. Banks that had scheduled a post-quantum migration by 2035 are now reassessing the timetable.

Bitcoin's move belongs to the same story but ran further. It traded at 48,256 dollars on Dec 4 after touching 47,468, lost about 15% on the week for a ninth consecutive weekly decline, and sits roughly 61% below the October 2025 record above 126,000. Glassnode put Thursday's realised losses at about 4 billion dollars.

## What Monday prices

Oil is the quiet one. January WTI settled 1.43% lower at 83.15 dollars and February Brent at 91.63, leaving Brent down about 4% on the week while WTI was flat; the Brent-WTI spread narrowed to 8.48 dollars on a 3.3 million-barrel US inventory build and record domestic output. Cheap crude is what makes the November CPI print look benign, which is the mechanical reason the Fed can hike and still sound data-dependent.

Two trade risks enter the week that were not there on Friday. US funding runs out Dec 11. And Washington's campaign against Korea's penalties on Coupang has moved from rhetoric to a possible legal instrument: the White House and State Department criticised the fines publicly, and a Korean foreign ministry official said on Dec 4 that a USTR Section 301 investigation is possible. Coupang's combined penalties reach about 925.4 billion won, roughly 700 million dollars. Section 301 sits outside the 15% tariff agreement, which is what makes it matter for importers.

Monday opens with the S&P 500 at 7,297.07, the 10-year at 5.014% and a Fed that is 96.6% certain to hike. None of those is the question. The question is whether the AI trade can hold an earnings multiple while its largest customer admits it is growing slower than planned — and Broadcom answers part of that on Dec 9."""

en_fc_note = ("All figures are Dec 4 closes or settlements; US markets are closed on Sunday, Dec 6. "
              "Week changes compare Nov 27 with Dec 4. Payrolls (-6,000), the October JOLTS level (7.739 million) and "
              "the unemployment rate (4.0%) are Bureau of Labor Statistics releases. The OpenAI revenue figure and the "
              "20% shortfall are Wall Street Journal reporting, not a company disclosure; Nvidia's delayed 10-Q is "
              "Semafor reporting and the company has not confirmed a delay. Fed pricing (96.6% for 25bp) is CME "
              "FedWatch as of Dec 4. The CPI consensus (+0.0% headline, +0.2% core) is the Bloomberg and FactSet "
              "survey median, not a published number. The Dec 11 funding deadline is statutory; whether a stopgap "
              "passes, and its size, is unresolved. USTR has not opened a Section 301 investigation into Korea's "
              "digital rules; a Korean official described it as possible. Coupang's 925.4 billion won total combines "
              "the Fair Trade Commission's provisional 300.8 billion won decision and a 624.7 billion won privacy "
              "fine, and the provisional figure can change on appeal. Spot gold and bitcoin prices are Dec 4 New York "
              "levels and move continuously after that.")

zh_body = """12月6日是周日，沪深两市休市，本文所用行情均为12月4日（周五）收盘。这一周A股走出了一条完整的“冲高—缩量—放量下跌”路径：周一成交额冲到2.32万亿元的年内新高，周五沪指跌1.24%、创业板指跌4.48%，全市场5,096只个股下跌。指数位置变化不大，内部的筹码结构已经换了。

:::cardnews 2026-12-06

## 沪指周涨0.34%，创业板指周跌3.68%

沪指12月4日收报3,618.69点，跌45.33点（1.24%），周涨0.34%；深证成指收10,701.06点，跌3.03%，周跌1.04%；创业板指收2,354.09点，跌4.48%，周跌3.68%；科创50收1,361.08点，周涨1.10%。12月4日开盘价3,685.62点即为全天最高，最低3,607.62点，尾盘没有反抽。两市成交额2.02万亿元，比前一交易日增加约3,950亿元，属于放量下跌。

| 指数 | 12/4收盘 | 当日 | 本周 |
| --- | --- | --- | --- |
| 上证指数 | 3,618.69 | -1.24% | +0.34% |
| 深证成指 | 10,701.06 | -3.03% | -1.04% |
| 创业板指 | 2,354.09 | -4.48% | -3.68% |
| 科创50 | 1,361.08 | -1.60% | +1.10% |

分化在风格内部更明显。上证50本周涨1.09%，沪深300涨1.28%，中证2000只涨0.29%；也就是说，权重蓝筹是这一周真正的资金去处，而中小盘只是跟着指数走。12月4日白酒涨2.23%、银行收红，电子化学品、元件、非金属材料领跌，这不是新主线，是防御性轮动。

## 本周最强的题材来自一个技术判断

本周涨幅前20的个股累计涨幅均超过38%，其中计算机板块占13席，抗量子密码、量子科技与网络安全是资金追逐的核心。驱动力不在国内：美国国家安全局、CISA与白宫网络安全办公室联合警告，人工智能的进展可能威胁广泛使用的加密体系，八家大型科技公司随后呼应，全球银行开始重新评估原定2035年的后量子迁移时间表。

同一个判断在两个市场被定价成完全不同的东西。美股卖的是合规成本——银行要提前十年更换系统；A股买的是订单预期——密码改造意味着设备与软件的替换周期。这两件事最终会连上，但时间差可能有几个季度。

## 两个PMI的缺口就是内需的缺口

国家统计局11月30日公布，11月制造业PMI为49.4%，比10月上升0.1个百分点，连续第二个月低于荣枯线；非制造业商务活动指数为49.7%，与10月持平。财新11月制造业PMI为51.6%，低于10月的52.0%；财新服务业PMI回升至51.4%，综合产出52.3%。

官方与财新的口径差异不是统计误差，而是样本差异：官方PMI偏重大中型企业，财新偏重中小与出口导向企业。官方在荣枯线下、财新在荣枯线上，说明大企业靠生产与投资撑住，中小企业靠出口订单撑住，而两者的共同短板是居民消费。11月生产指数回到50以上、新订单指数仍在49附近，这个1个点左右的缺口，就是库存将在明年一季度显现的地方。

## 12月8日看出口，12月9日看物价

海关总署将于12月8日公布11月进出口。10月出口按美元计同比增35.2%、进口增41.6%，贸易顺差1,052.8亿美元；市场对11月出口的预期分布在31%至38%之间，顺差预期约1,174亿美元。12月9日9时30分，国家统计局公布11月CPI与PPI，CPI同比预期0.6%，10月为0.7%。

两个数字要一起读。出口仍在高位，是2026年最稳的引擎；物价仍在低位，说明出口带来的收入没有转化为国内价格。这正是中央经济工作会议要处理的结构问题。

## 政策窗口：政治局会议为2027年定调

按惯例，12月政治局会议为中央经济工作会议定调，会议在12月上中旬召开。中信证券研究部12月4日的前瞻预计，会议将延续“稳中求进、提质增效”的总基调与“更加积极有为的宏观政策”框架，2027年实际GDP目标或在4.5%左右，赤字率维持4%附近，新增专项债约4.8万亿元。

> “随着出口高基数、人民币升值、海外监管趋严，外需对增长的拉动或减弱，扩内需、尤其扩消费的分量将显著上升。”
> —— 中信证券研究部《债市启明系列20261204》，12月4日

需要说明的是，会议日期与上述数字均为机构推算，官方尚未公布。已被市场计价的是4.5%与4%赤字率；真正的变量是消费补贴退坡的速度——以旧换新资金已从2025年的3,000亿元收缩至2026年的2,500亿元。

## 楼市：新房结构性上涨，二手房99城下跌

中指研究院12月1日数据显示，11月百城新建住宅均价17,338元/平方米，环比涨0.13%、同比涨1.77%；二手住宅均价12,303元/平方米，环比跌0.59%、同比跌6.39%。新房环比上涨城市只有20个、下跌73个；二手房100个城市中99个下跌，仅上海微涨0.02%。

成交量比价格更有信息。11月北京二手住宅网签14,945套，环比增14.2%；上海网签26,499套，创近6个月新高。这是典型的“以价换量”：业主主动调价促成交易，报价指数仍在低位。均价上涨来自核心城市高价盘入市，不等于市场回暖。

## 下周：四个数据、一场会议

12月7日外汇储备（预期3.423万亿美元）、12月8日贸易数据、12月9日CPI与PPI、12月11日社会融资与新增人民币贷款，加上月底前的中央经济工作会议。海外同日历更密：12月9日美联储议息（北京时间12月10日凌晨3时结果）、12月10日美国11月CPI。

对A股而言，最直接的不是美联储，而是两融。沪深两融余额截至12月3日为2.24万亿元，处于年内高位，融资盘集中在计算机、电子与电力设备；当周两市日均成交16,824亿元，较前一周减少2.40%。杠杆在高位、成交在缩量，这种组合下任何一次5%的下跌都会被放大成流动性事件。12月4日的5,096只下跌，就是一次预演。"""

zh_fc_note = ("本文行情均为2026年12月4日（周五）收盘，12月6日为周日休市；周度涨跌为11月27日与12月4日收盘比较。"
              "沪指、深成指、创业板指、科创50数据来自上交所、深交所收盘；成交额与两融余额分别来自交易所与东方财富口径，"
              "两融为截至12月3日数据。“本周涨幅前20个股均超38%”来自金融界12月5日统计，剔除月内上市新股。"
              "官方PMI为国家统计局11月30日发布，财新PMI为12月3日发布，两者样本不同，不可直接相加或替代。"
              "百城价格指数为中指研究院12月1日发布，样本为固定小区挂牌价，与网签成交价不同。"
              "12月8日出口为市场预期区间（31%至38%来自etnet与MQL5两处预期），不是官方指引；CPI预期0.6%为市场调查值。"
              "政治局会议与中央经济工作会议的日期、2027年GDP目标4.5%、赤字率4%、专项债4.8万亿元均为券商推算，官方尚未公布。"
              "美联储议息结果按北京时间换算为12月10日凌晨，具体时间以美联储公告为准。")

ja_body = """12月6日は日曜で東京市場は休場のため、本稿の指標はすべて直前取引日である12月4日（金）の終値です。週間では日経平均が2.10%高、TOPIXが2.65%高となりましたが、金曜の1日で日経平均は1,665円安となり6万円台を守れませんでした。数字は上昇、中身は調整という一週間でした。

:::cardnews 2026-12-06

## 週間2.10%高でも、金曜に2.70%安

日経平均株価は11月27日の58,711円11銭から12月4日の59,944円73銭へ、週間1,233円62銭（2.10%）上昇し2週続伸となりました。3日には終値6万1,609円90銭まで上げ、4日朝には取引時間中として約1カ月ぶりに6万2,000円台を回復しましたが、その後は売りに押され、1,665円17銭（2.70%）安で引けました。4日の日中値幅は2,409円30銭、東証プライムの売買代金は概算10兆8,844億円と約1カ月ぶりの高水準でした。

| 指標 | 11/27 | 12/4 | 週間 |
| --- | --- | --- | --- |
| 日経平均 | 58,711.11円 | 59,944.73円 | +2.10% |
| TOPIX | 3,815.20 | 3,916.37 | +2.65% |
| ドル円（東京17時） | 159.33〜159.35円 | 160.93〜160.94円 | 約1.60円の円安 |
| 長期金利 | 2.645% | 2.755% | +0.110 |

値下がり銘柄は965、値上がりは550でした。指数を押し下げたのは半導体・AI関連の大型株ですが、下げは構成銘柄の過半数を大きく超えており、「一角が売られただけ」とは言えません。

## 日銀は12月17〜18日に動く

植田和男総裁は11月30日の名古屋での挨拶で、政策金利を1.25%程度と説明したうえで、次のように述べました。

> 「次回会合を含め、毎回の会合で経済・物価・金融情勢を分析し、適切に政策を判断していく」
> —— 植田和男日銀総裁、11月30日

OIS市場が織り込む12月17〜18日会合での利上げ確率は93.6%（12月4日時点）で、1週間前の74.7%から上昇しました。時事通信は政策金利を1.5%へ引き上げる公算が大きいと報じています。1月会合までの合計0.5%以上の利上げは67.8%が織り込まれ、日銀は米FRBとほぼ同時に、年明けも緩めない姿勢を示しています。

## 160円台と財務省のあいだ

ドル円は12月4日のニューヨーク市場で160円68銭となり、前週末の159円55銭から1円13銭のドル高・円安で越週しました。2日には一時161円48銭と7月30日以来の円安水準を付けています。片山さつき財務相は2日に「断固たる措置をとる方針に変わりない」と述べ、3日夜にはベセント米財務長官とオンラインで会談し、為替を含む市場動向について高い警戒感をもって連携することで一致しました。財務省が11月30日に公表した月次実績では、8月27日〜11月26日の介入額はゼロです。

発言と介入は別物です。7月31日の日米協調介入の記憶があるため、163円半ばが「介入ゾーン」として意識されています。上値を抑えているのは金利差ではなく、当局の言葉です。

## 設備投資5.4%増が示すもの

財務省が12月4日に公表した7〜9月期の法人企業統計で、設備投資（ソフトウエア含む）は前年同期比5.4%増となり、7四半期連続の増加でした。省力化と半導体関連の能力増強が牽引しています。10月の完全失業率は2.4%、有効求人倍率は1.19倍で、求人は2024年の1.3倍台から緩やかに減少しています。

設備投資が続く限り、日銀は利上げを続けられます。裏返せば、設備投資が止まったときに利上げの根拠が消えます。11月の消費者態度指数は34.5と3カ月連続で低下しており、家計の側はまだ回復していません。

## 貿易赤字6カ月、12月8日は上中旬分

財務省が11月18日に発表した10月分貿易統計（速報）では、輸出が11兆7,688億円（前年同月比20.5%増）、輸入が12兆2,453億円（同21.6%増）、差引は4,765億円の赤字で6カ月連続でした。輸出では自動車（19.9%増）、半導体等電子部品（49.7%増）、半導体等製造装置（49.7%増）が伸び、輸入では原粗油が60.5%増えています。

半導体関連の輸出が5割増えても赤字が続くのは、原油と部品の輸入がそれ以上に増えているからです。12月8日に11月上中旬分、12月16日に月分速報が発表されます。同じ12月8日には中国の11月輸出入、12月9日には中国のCPI・PPIが予定され、アジアの需給が同じ週に揃います。

## 来週の三つ

米FOMCは12月8〜9日の会合で、結果と経済見通しを日本時間12月10日午前4時に公表します。市場は0.25%の利上げ（4.00〜4.25%）を96.6%織り込んでいます。米11月CPIは12月10日22時30分、12月のミシガン大学消費者態度指数速報は55.7（予想53.1）でした。

日本側は12月8日の11月上中旬貿易統計と、17〜18日の日銀会合です。円相場にとっては、日銀会合よりも10日の米CPIの方が効く可能性があります。CPIが市場予想（前月比0.0%、コア0.2%）を上回れば、2027年の利上げ回数が再び増え、日米金利差は縮まりません。

日経平均が6万円を割れたまま週を終えたのは、AI関連の利益確定が日本で最も強く出たからです。来週は日銀と米CPIが、その調整が一服か継続かを決めます。"""

ja_fc_note = ("12月6日は休場のため、株価・為替・金利はすべて直前取引日である12月4日の終値です。"
              "日経平均の週間騰落は11月27日終値（58,711円11銭）と12月4日終値の比較で計算しました。"
              "TOPIXの11月27日値は四捨五入した参考値で、週間変化率は日本経済新聞の集計に基づきます。"
              "ドル円の週間比較は東京17時の気配中間値であり、実際の約定価格ではありません。"
              "日銀の利上げ確率93.6%はOIS市場からの算出値（12月4日17時59分時点）で、日銀の公式見通しではありません。"
              "時事通信の1.5%引き上げ報道は関係者取材に基づくもので、決定は12月17〜18日の会合です。"
              "片山財務相の発言は12月2日、日米財務相会談は12月3日夜で、介入額ゼロは財務省の月次実績（8/27〜11/26）です。"
              "ミシガン大学消費者態度指数55.7は12月速報値です。"
              "米CPIとFOMCの日程は米労働省・FRBの公表予定に基づき、日本時間に換算したものです。")

doc = {
    "articleId": AID,
    "lang": "en",
    "sourceHash": HASH,
    "generatedAt": "2026-12-06T07:50:00+09:00",
    "note": "Written separately for each market. Dec 6 is a Sunday, so all figures are Dec 4 closes.",
    "en": {
        "title": "A flat week, a 96.6% hike and a Dec 11 funding cliff - Dec 6 industry dozen",
        "deck": "The S&P 500 ended the week flat at 7,297.07 even as it fell 1.47% on Friday. Payrolls lost 6,000 jobs, the Fed is still priced to hike on Dec 9, and US funding runs out on Dec 11. Gold gained 2%, bitcoin broke 50,000 and Broadcom answers the AI question on Dec 9.",
        "summary": [
            "The S&P 500 closed at 7,297.07, down 1.47% on Dec 4 and 0.07% lower for the week; the Nasdaq fell 2.37% after reports that OpenAI's revenue is about 20% short of target and Nvidia would delay its 10-Q.",
            "November payrolls fell 6,000 while JOLTS still showed 7.739 million openings, so futures held a 96.6% probability of a 25bp hike to 4.00-4.25% on Dec 9, with the dot plot now the risk.",
            "Three deadlines sit in five days: the FOMC and the projections on Dec 9, November CPI on Dec 10, and the expiry of federal funding on Dec 11. Broadcom and Adobe report in the same window.",
        ],
        "tags": ["S&P 500", "Federal Reserve", "US CPI", "government shutdown", "Nvidia", "OpenAI", "Broadcom", "gold", "bitcoin", "WTI", "Coupang", "industry daily"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261206.en.jpg",
        "readMinutes": 9,
        "author": "Insight Brief Editorial",
        "authorRole": "Industry & Policy Desk",
        "body": en_body,
        "disclaimer": "This article summarises data published up to the morning of Dec 6, 2026 and is not investment advice. The Dec 9 FOMC decision and projections, November CPI on Dec 10 and the Dec 11 funding deadline may change the figures and the reading.",
        "factCheck": {"title": "Verification", "note": en_fc_note,
                      "sources": [
                          {"name": "Market data", "note": "Dec 4 closes: NYSE/Nasdaq, US Treasury, ICE/NYMEX settlement"},
                          {"name": "US data", "note": "BLS employment situation (Dec 4), JOLTS (Dec 1), Michigan preliminary December (Dec 5), Cleveland Fed nowcast"},
                          {"name": "Policy", "note": "FOMC calendar and SEP schedule; Senate leadership and House Appropriations statements Dec 3-5"},
                          {"name": "Trading partners", "note": "Korea Fair Trade Commission and PIPC decisions; USTR Section 301 reporting"},
                      ]},
        "sources": [
            {"name": "CNBC - Stock market next week: Outlook for Dec. 7-11, 2026 (Dec 4, 2026)", "url": "https://www.cnbc.com/2026/12/04/stock-market-next-week-outlook-for-dec-7-11-2026.html", "note": "FOMC Dec 8-9, CPI Dec 10, target 4.00-4.25%, two further 2027 hikes in consensus"},
            {"name": "Yardeni Research - Economic week ahead: December 7-11 (Dec 5, 2026)", "url": "https://www.yardeniquicktakes.com/economic-week-ahead-december-7-11/", "note": "S&P 500 7,297.07 flat on week, Nvidia -7.8%, payrolls -6,000 vs +85,000, Sept/Oct revised -78,000, gasoline 2.46 dollars"},
            {"name": "CMC Markets - The week ahead: Fed meeting, US CPI, Broadcom earnings (Dec 4, 2026)", "url": "https://www.cmcmarkets.com/en-gb/news-and-analysis/the-week-ahead-fed-meeting-us-cpi-broadcom-earnings", "note": "CPI consensus 0.0% headline, +0.2% core; 3.7% and 2.9% annual"},
            {"name": "NBC News - Congress explores two paths to prevent a shutdown as deadline nears (Dec 5, 2026)", "url": "https://www.nbcnews.com/politics/congress/government-shutdown-deadline-nears-congress-two-paths-iran-war-rcna611985", "note": "Dec 11 deadline, no bill released, Iran war funding dispute"},
            {"name": "The Hill - Lawmakers weigh broad vs. narrow funding options ahead of Dec. 11 (Dec 3, 2026)", "url": "https://thehill.com/homenews/senate/6258380-congress-december-11-funding-deadline/", "note": "Thune files cloture on Ukraine bill as vehicle, CR to March versus larger package"},
            {"name": "Capital Street FX - Daily index report 05 Dec 2026", "url": "https://www.capitalstreetfx.com/market-analysis/daily-index-report-05-dec-2026/", "note": "S&P 500 -0.07% week, Dow -0.03%, Nasdaq 100 26,884.0, Hang Seng -2.61%"},
            {"name": "OANDA - US dollar weekly outlook, Dec 5 2026", "url": "https://www.oanda.jp/lab-education/market_news/weekly-usdjpy-20261205/", "note": "CME FedWatch 96.6% for 25bp; Michigan preliminary 55.7 vs 53.1"},
            {"name": "NPR/The Radar - Coupang penalties and US pushback (Dec 1, 2026)", "url": "https://theradar.co.kr/article/20261201000008", "note": "Coupang Eats 300.8bn won, Baemin 331.1bn won, PIPC 624.7bn won, total 925.4bn won; USTR 301 preparation"},
        ],
    },
    "zh": {
        "title": "沪指周涨0.34%、创业板跌3.68%，两个PMI的缺口 — 12月6日产业十二条",
        "deck": "沪指12月4日收3,618.69点，周涨0.34%但留下长上影；创业板指周跌3.68%，当日5,096只个股下跌、成交2.02万亿元。官方制造业PMI连续两月低于荣枯线，财新在线上；下周看12月8日出口、12月9日物价、月底中央经济工作会议。",
        "summary": [
            "沪指收3,618.69点，周涨0.34%，但12月4日单日跌1.24%、创业板指跌4.48%，全市场5,096只个股下跌，成交2.02万亿元放量约3,950亿元。",
            "11月官方制造业PMI 49.4、非制造业49.7，财新制造业51.6、服务业51.4，两个口径的缺口指向内需而非生产。",
            "11月百城新房均价17,338元环比涨0.13%、二手房12,303元环比跌0.59%且99城下跌；12月8日出口、12月9日CPI、月底中央经济工作会议定调2027年。",
        ],
        "tags": ["上证指数", "创业板指", "制造业PMI", "百城房价", "出口", "CPI", "中央经济工作会议", "抗量子密码", "新能源汽车", "人民币", "两融"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261206.zh.jpg",
        "readMinutes": 8,
        "author": "Insight Brief 编辑部",
        "authorRole": "产业与政策组",
        "body": zh_body,
        "disclaimer": "本文依据截至2026年12月6日上午公开的资料整理，不构成投资建议。12月8日贸易数据、12月9日CPI与美联储议息、以及中央经济工作会议的定调，都可能改变文中数字与判断。",
        "factCheck": {"title": "事实核查与来源", "note": zh_fc_note,
                      "sources": [
                          {"name": "行情", "note": "上交所、深交所2026-12-04收盘；两融余额截至12-03"},
                          {"name": "宏观", "note": "国家统计局11月PMI（11/30）、财新PMI（12/3）、海关总署与统计局公布日历"},
                          {"name": "楼市", "note": "中指研究院百城价格指数（12/1）"},
                          {"name": "政策", "note": "中信证券研究部《债市启明系列20261204》（12/4），国常会通稿（11/27）"},
                      ]},
        "sources": [
            {"name": "同花顺 - 大盘冲高回落 蓝筹股重拾升势（2026-12-04）", "url": "http://stock.10jqka.com.cn/20261204/c682572850.shtml", "note": "上证3,618.69（+0.34%周）、深成指10,701.06、创业板2,354.09、科创50 1,361.08，成交额逐日"},
            {"name": "新浪财经 - 12月4日收盘综述（2026-12-05）", "url": "https://www.sina.cn/media/5993708885", "note": "5,096只下跌、成交2.04万亿、北证50 -5.73%、两融2.24万亿（12/3）"},
            {"name": "金融界 - 指数分化冲高回落，抗量子密码引爆行情（2026-12-05）", "url": "https://m.jrj.com.cn/madapter/stock/2026/12/05094059390812.shtml", "note": "本周涨幅前20均超38%，计算机占13席"},
            {"name": "MQL5 经济日历 - 中国", "url": "https://www.mql5.com/zh/economic-calendar/china", "note": "11月制造业PMI 49.4、非制造业49.7、财新制造业51.6、服务业51.4、综合52.3；12/8出口预期、12/9 CPI预期0.6%"},
            {"name": "中指研究院 - 百城价格指数报告（2026年11月）", "url": "https://www.cih-index.com/report/detail/132420.html", "note": "新房17,338元（+0.13%）、二手12,303元（-0.59%、-6.39%），99城下跌"},
            {"name": "格隆汇 - 2026年中央经济工作会议前瞻（中信证券，2026-12-04）", "url": "https://www.gelonghui.com/p/7663411", "note": "2027年GDP目标约4.5%、赤字率4%、专项债4.8万亿元，以旧换新资金3,000亿→2,500亿"},
            {"name": "Lundgreen's Investor Insights - Next week in China: 7-11 December 2026", "url": "https://www.lundgreensinvestorinsights.com/next-week-in-china-7-11-december-2026/", "note": "12/7外储、12/8贸易、12/9 CPI与PPI、12/11社融与新增贷款"},
            {"name": "etnet - Economic figures", "url": "https://www.etnet.com.hk/www/eng/stocks/ci_cal_figure.php", "note": "11月出口预期31.0%、进口40.8%、顺差1,200亿美元"},
        ],
    },
    "ja": {
        "title": "週間2.10%高でも金曜2.70%安、12月17日の日銀 — 12月6日産業12本",
        "deck": "日経平均は週間1,233円高の59,944円で越週したが、金曜に1,665円安となり6万円台を守れなかった。日銀の12月利上げ確率は93.6%、ドル円は160円68銭。来週は8日の中国貿易統計、10日の米CPI、17〜18日の日銀会合が並ぶ。",
        "summary": [
            "日経平均は11月27日比1,233円62銭（2.10%）高の59,944円73銭、TOPIXは2.65%高の3,916.37で越週。ただし4日は1,665円17銭安で、値下がり965・値上がり550と下げが広がった。",
            "日銀の12月17〜18日会合での利上げ確率はOIS市場で93.6%、政策金利1.5%への引き上げ観測が優勢。ドル円は160円68銭、週間1円13銭のドル高で、介入警戒が上値を抑える。",
            "7〜9月期の設備投資は5.4%増で7四半期連続、10月の完全失業率2.4%・有効求人倍率1.19倍。来週は12月8日の中国貿易統計と11月上中旬分、10日の米CPIが焦点。",
        ],
        "tags": ["日経平均", "TOPIX", "日銀", "ドル円", "長期金利", "設備投資", "有効求人倍率", "貿易統計", "米CPI", "FOMC", "半導体製造装置", "産業デイリー"],
        "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
        "coverImage": "assets/img/articles/industry-daily-12-20261206.ja.jpg",
        "readMinutes": 8,
        "author": "インサイト・ブリーフ編集部",
        "authorRole": "産業・政策チーム",
        "body": ja_body,
        "disclaimer": "本記事は2026年12月6日午前までに公表された資料を整理したもので、投資勧誘ではありません。12月8日の中国貿易統計、9日のFOMCと中国CPI、10日の米CPI、17〜18日の日銀会合により数字と解釈は変わり得ます。",
        "factCheck": {"title": "ファクトチェックと出典", "note": ja_fc_note,
                      "sources": [
                          {"name": "市場", "note": "日経平均プロフィル 2026-12-04、日本経済新聞 大引け、東証プライム売買代金"},
                          {"name": "為替・金利", "note": "財務省 国債金利情報、日本経済新聞 債券15時、OANDA・財経新聞の週間為替"},
                          {"name": "統計", "note": "財務省 法人企業統計（12/4）、総務省 労働力調査、厚生労働省 職業安定業務統計、内閣府 消費者態度指数"},
                          {"name": "海外日程", "note": "CME FedWatch（12/4）、米労働省・FRB 公表予定、中国税関総署・国家统计局"},
                      ]},
        "sources": [
            {"name": "FinGroup - 週間マーケットまとめ 2026年12月5日", "url": "https://www.fingroup.jp/news/weekly-recap-20261205.html", "note": "日経59,944.73（+2.10%）、TOPIX 3,916.37（+2.65%）、長期金利2.755%、ドル円160円72銭、日銀12月利上げ観測"},
            {"name": "株探 - 今週の早わかり株式市況（2026-12-05）", "url": "https://kabutan.jp/news/marketnews/?b=n202612050072", "note": "週間1,233円高、6万2,000円台回復後に急失速、AI・半導体関連が売られた経緯"},
            {"name": "OANDA - ドル円 週間まとめと来週の見通し（2026-12-05）", "url": "https://www.oanda.jp/lab-education/market_news/weekly-usdjpy-20261205/", "note": "160.68円、高値161.48円、日銀利上げ確率93.6%、FOMC 96.6%、ミシガン55.7"},
            {"name": "財経新聞 - 為替週間見通し（2026-12-05）", "url": "https://www.zaikei.co.jp/article/20261205/880715.html", "note": "週間レンジ159円台半ば〜161円台半ば、介入警戒、163円98銭が年初来高値"},
            {"name": "財務省貿易統計 - 公表予定", "url": "https://www.customs.go.jp/toukei/calendar/calend.htm", "note": "11月分は上中旬12/8、月分速報12/16、確報12/25"},
            {"name": "税関 - 令和8年10月分貿易統計（速報）", "url": "https://www.customs.go.jp/toukei/info/", "note": "輸出11兆7,688億円（+20.5%）、輸入12兆2,453億円（+21.6%）、差引▲4,765億円"},
            {"name": "日本経済新聞 - 日銀総裁「次回会合を含め」判断（2026-11-30）", "url": "https://www.nikkei.com/", "note": "植田総裁の名古屋での挨拶、政策金利1.25%程度"},
        ],
    },
}

out = os.path.join(ROOT, "data", "i18n-articles", f"{AID}.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)

for lang in ("en", "zh", "ja"):
    t = json.dumps(doc[lang], ensure_ascii=False)
    hangul = [c for c in t if "\uac00" <= c <= "\ud7a3"]
    print(lang, "title chars:", len(doc[lang]["title"]),
          "body chars:", len(doc[lang]["body"].replace("\n", "")),
          "hangul:", len(hangul), "h2:", doc[lang]["body"].count("\n## "),
          "table:", doc[lang]["body"].count("\n| --- "),
          "quote:", doc[lang]["body"].count("\n> "),
          "cardnews:", ":::cardnews 2026-12-06" in doc[lang]["body"])
print("sourceHash:", doc["sourceHash"])
