#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-20 산업 데일리 12선 — 외국어 원고(_i18n_1220.json) 생성 (en/zh/ja 직접 작성)."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))

EN_BODY = """The last full trading week of 2026 ended with a rally that few want to call finished. The S&P 500 rose 1.46% on Dec 18 to 7,301.33 and finished the week up 3.33%, its first weekly gain in three weeks. Sunday has closed every major market — New York finished its Dec 18 session at 06:00 KST on Dec 19 — so every number below is Friday's close or settlement, with weekly moves measured from Dec 11.

:::cardnews 2026-12-20

## A 3.33% weekly gain, and the S&P 500 is still 6.6% below its October peak

The S&P 500 added 104.73 points (1.46%) to 7,301.33 on Dec 18, the Dow Jones Industrial Average gained 600.84 points (1.23%) to 49,574.63 and the Nasdaq Composite climbed 468.00 points (1.92%) to 24,888.18. The Russell 2000 rose 0.72% to 2,687.17. For the week the S&P 500 gained 3.33%, the Nasdaq Composite 5.51%, the Nasdaq-100 5.75%, the Dow 1.19% and the Russell 2000 1.55%. Wednesday through Friday the S&P 500 and the Nasdaq posted their largest three-day point gains on record.

It is still a repair, not a recovery. The S&P 500 is up 6.7% in 2026 but sits 6.6% below its Oct 6 record of 7,818.93, and a weaker December would mark its fourth straight monthly decline — the first such run since 1941. Friday was also triple witching: options on about $8.3 trillion of equities expired, yet the VIX fell 14.7% to 17.39, well below the 30 handle it crossed earlier in December.

Semiconductors and AI led the rebound. The Philadelphia Semiconductor Index rose more than 11% for the week and Nvidia gained 10.73%. Micron dropped 6.2% on Friday even after fiscal first-quarter revenue of $63.61 billion (+366%) and adjusted EPS of $39.93, because its roughly $68 billion current-quarter guide landed short of the $70 billion some investors wanted; the stock still finished the week up 6.56%. Oracle jumped nearly 24% for the week after earnings, and Anthropic was a standout performer ahead of its Dec 21 addition to the Nasdaq-100. The annual reconstitution, effective before the Dec 21 open, also adds General Motors, Hilton, Kimberly-Clark and Medline, and removes Alnylam, CoreWeave, DexCom, Microchip Technology and Old Dominion Freight Line.

## Santa rally math and the Dec 23 PCE print

The Santa Claus rally window — the last five trading days of the year plus the first two of the next — opens Thursday, Dec 24, and runs through Jan 5. Since 1950 the seven-day stretch has averaged a 1.2% gain for the S&P 500, according to the Stock Trader's Almanac, but it failed to appear in 2024 and 2025. The NYSE closes early at 1 p.m. ET on Dec 24 and is shut on Dec 25, so thin volume could amplify moves.

The number that matters most lands at 8:30 a.m. ET on Dec 23: the November PCE price index. Economists polled by Reuters expect core PCE, the Fed's preferred gauge, to rise 0.2% on the month and 3.3% from a year earlier, while Bloomberg's consensus puts headline PCE at 3.7%. The final reading of third-quarter GDP is due the same morning; the second estimate showed 4.3% annualized growth. November durable goods orders (expected -0.5%) and new home sales follow, and the Conference Board's December consumer confidence index arrives Dec 22 with ADP's weekly employment change and the Richmond Fed index.

The Fed raised its policy range to 4.00-4.25% on Dec 9, its second hike of 2026, and its dot plot pointed to two more 25-basis-point increases in 2027. CME FedWatch put the odds of a January hike above 80% on Dec 18 (82.7% in OANDA's tally), and LSEG data showed markets pricing about two hikes next year. The 10-year Treasury yield closed at 4.975%, the 2-year at 4.813% and the 30-year at 5.369%, while the dollar index held at 106.33, near a 21-month high. Gold fell 1.75% to $3,669.30 and is heading for its weakest year since 2013. Bitcoin slipped about 3% to roughly $43,988 on Dec 18, taking its 30-day loss to 31.1%; US spot bitcoin ETFs lost about $1.13 billion over seven days, and CryptoQuant put realized losses at more than $17 billion across Dec 16-17.

## Three hikes and a hold: BOJ, ECB and BOE all moved this week

Central banks did most of the heavy lifting this week. The Bank of Japan raised its policy rate to 1.5% on Dec 18 by a 7-2 vote — the highest since 1995 and its third hike of 2026, the fastest annual pace since 1989 — effective Dec 21, when the basic loan rate rises to 1.75%. Governor Kazuo Ueda said the BOJ will keep adjusting the degree of easing but gave no timing for the next move. The ECB raised its deposit rate to 2.75% and its refinancing rate to 2.90% on Dec 17, effective Dec 23, and the Bank of England held at 4.00% on a 5-4 vote the same day.

Markets took the BOJ decision in stride. The Nikkei 225 rose 716.39 points (1.20%) to 60,482.35 on Dec 18 and finished the week up 5.07% (2,917.74 points), recovering the 60,000 level for the first time in two weeks; TOPIX gained 1.72% on the week to 3,844.38. The yen ended at 161.78 in New York (161.75-85), a fourth straight weekly decline: it touched 162.26 on Dec 17, its weakest since July 30, and 160.78 on Dec 18. Japan's 10-year yield closed at 2.690% after trading as high as 2.720%, up from 2.540% a week earlier. In Seoul the KOSPI rose 1.70% for the week to 5,150.48 despite 5.48 trillion won of foreign net selling, and in Shanghai the composite slipped 0.26% to 3,619.74.

## Hormuz, the weekend tanker attacks and $81 WTI

Oil was the weekend's live wire. WTI settled at $81.25 and Brent at $90.01 on Dec 18 — up 5.25% and 6.18% for the week — after a run of tanker attacks near the Strait of Hormuz. On Saturday Iran's Revolutionary Guard said four tankers caught fire after hitting mines east of the strait while carrying out what it called unlicensed ship-to-ship transfers, according to Iranian state media; about 30 tankers have been damaged in December. Bloomberg reported that war-risk insurance for tankers transiting Hormuz has risen from about 5% to about 7% of hull value, and Kpler estimates ship-to-ship transfers in the Gulf of Oman at about 1.75 million barrels a day, nearly double October's level. Oil markets reopen on Monday, when the weekend news will meet prices for the first time.

The political calendar is just as loaded. President Donald Trump's Florida schedule lists an intelligence briefing and a press announcement on Dec 21 and a visit from Israeli Prime Minister Gadi Eisenkot at Mar-a-Lago on Dec 22 — their first face-to-face meeting — with Axios reporting that whether to resume a major military operation against Iran is a central agenda item. Trump has also said the US will call for a snapback of UN sanctions on Iran. In Congress, lawmakers overrode his veto for the first time, 415-5 in the House and 98-1 in the Senate. China's LPR fixing on Dec 21 is expected to hold at 3.00% and 3.50% for a 19th straight month (26 of 26 economists in a Reuters poll), and China's 10-year yield dipped below 1.5% for the first time on Dec 16 as the China-US 10-year spread widened to 350 basis points, near September's record 361.

## What else to watch in a four-day week

The US data calendar is light but back-loaded: ADP weekly employment, December consumer confidence and the Richmond Fed index on Dec 22; November durable goods, final Q3 GDP, the November PCE report, personal income and new home sales at 8:30 a.m. ET on Dec 23; weekly jobless claims and a speech by Fed Governor Lisa Cook on Dec 24, when the NYSE closes at 1 p.m. ET. The University of Michigan's final December sentiment index came in at 56.4, the highest in ten months, while housing starts fell 7.1% and permits hit a 2020 low; weekly claims were 181,000.

| Market | Dec 11 | Dec 18 | Week |
| --- | --- | --- | --- |
| S&P 500 | 7,066.17 | 7,301.33 | +3.33% |
| Nasdaq Composite | 23,587.96 | 24,888.18 | +5.51% |
| Dow Jones | 48,973.79 | 49,574.63 | +1.19% |
| Nikkei 225 | 57,564.61 | 60,482.35 | +5.07% |
| KOSPI | 5,064.32 | 5,150.48 | +1.70% |
| Shanghai Composite | 3,629.10 | 3,619.74 | -0.26% |
| WTI (Jan) | $77.20 | $81.25 | +5.25% |
| Brent (Feb) | $84.77 | $90.01 | +6.18% |

> The rebound was bought by three days of chip and AI buying, not by a change in policy. Wednesday's PCE report is the first real test of whether 7,301 holds through the holidays.

For all the fireworks, the week ended with the same question it began with: whether the AI trade and the Fed's 2027 tightening path can coexist at a 5% 10-year yield. The S&P 500 answered yes for three days. The next answer comes at 8:30 a.m. ET on Dec 23, with oil, the yen and a holiday-shortened calendar watching.

US equities rose for a third straight session on Friday to close the week higher, with the S&P 500 up 3.33% and the Nasdaq up 5.51%. With the VIX at 17.39 and the dollar at 106.33, the market enters the holiday week hoping for a Santa rally while the Fed's preferred inflation gauge arrives Wednesday."""

ZH_BODY = """12月20日是周日，中国、美国、韩国、日本股市全部休市，一周的最后一个价格停在12月18日（周五）。上证指数全周下跌0.26%，收报3,619.74点，深证成指与创业板指分别上涨0.36%和0.92%，但两市日均成交缩至13,880亿元、较前一周减少12.5%。海外方面，纽约标普500按周上涨3.33%，东京日经225上涨5.07%，而布伦特原油一周上涨6.18%。下周的核心是21日的中国12月LPR、23日的美国11月PCE和三季度GDP终值，以及24日的国内成品油调价。

:::cardnews 2026-12-20

## 沪指周跌0.26%守住3,600点，缩量才是硬约束

12月14日至18日，上证指数累计下跌0.26%，收报3,619.74点，周线三连阳就此终结；深证成指涨0.36%报10,722.55点，创业板指涨0.92%报2,338.39点，科创50跌0.30%报1,343.90点。18日沪指尾盘在银行、石油和白酒权重带动下翻红，微涨0.10%，但创业板指由早盘涨超1%转为收跌1.19%，全市场3,724只股票下跌。

量能是本周最明显的信号。两市五个交易日合计成交6.94万亿元，日均13,880亿元，较前一周的7.94万亿元缩量12.5%，已回到11月中旬水平，18日单日成交1.35万亿元创本月新低。申万31个一级行业10涨21跌，通信涨3.81%领涨、房地产跌3.48%垫底；全周涨停220家次、跌停82家次，指数波动有限，个股和题材的回撤却明显放大。

海外市场在同一周给了A股方向上的对照，却没有带来成交量。12月18日纽约标普500涨1.46%报7,301.33点，按周涨3.33%，为三周来首次周线收涨；纳斯达克综合指数涨1.92%报24,888.18点，按周涨5.51%；费城半导体指数一周涨超11%，英伟达一周涨10.73%。东京日经225指数按周涨5.07%报60,482.35点，日本央行加息至1.5%的决定在21日生效。首尔KOSPI按周涨1.70%报5,150.48点，尽管外资一周净卖出约5.48万亿韩元。

## 周一LPR：19个月不变几成定局，息差与利差锁住空间

中国人民银行将于12月21日公布12月贷款市场报价利率（LPR）。路透调查的26家市场参与者全数预计，1年期维持3.00%、5年期以上维持3.50%，这将是连续第19个月按兵不动。

两个约束非常具体。其一是银行息差：三季度商业银行净息差为1.41%，仅比一季度历史低点1.40%微升；到9月，新发放企业贷款利率3.0%、个人住房贷款利率3.1%，已低于LPR本身，下调报价的边际意义有限。其二是中美利差：12月18日中美10年期国债收益率利差走阔至350个基点，接近9月创下的361个基点纪录，利差过宽会带来资本流出压力。中国10年期国债收益率12月16日盘中首次跌破1.5%，长端已提前反映了降息预期。

中央经济工作会议已明确2027年实施更加积极有效的财政政策和适度宽松的货币政策，突出扩大内需与就业优先。财政部数据显示，1—11月全国一般公共预算收入20.96万亿元，同比增长4.5%；其中证券交易印花税2,675亿元，同比增长44.2%。支出端如何在扩内需与防风险之间找平衡，将是明年财政政策的看点。

## 政策落地：核电零碳证书、人形机器人标准与三季度用电

12月19日，国家发展改革委、国家能源局联合印发的《关于核发核电零碳电力证书的通知》集中披露：自2027年1月1日起在全国核发核电零碳电力证书，以机组为单位按月核发，覆盖上网电量和自发自用电量，1个证书对应1,000千瓦时，有效期2年，现阶段与可再生能源绿证独立核发、暂不交易。我国在运及核准在建核电机组共120台、装机超1.3亿千瓦，居全球首位；核电碳足迹因子仅6.5克/千瓦时，为八类电源最低。

能源需求的增量在电力和算力。国家能源局12月19日发布，11月全社会用电量8,720亿千瓦时，同比增长4.3%，较9月、10月分别提高3.1和2.8个百分点，为下半年最高增速；第三产业用电增长11.7%，其中充换电服务业增长67.2%、互联网数据服务增长36.3%。2026年全国能源生产总量达52亿吨标准煤，预计年底发电总装机超43亿千瓦，同比增长10.5%。工业和信息化部等九部门12月18日发布人形机器人产业标准体系建设指南（2026版），提出到2028年完成至少100项关键标准制定，开展标准宣贯和实施推广的企事业单位超过200家。

## 监管与贸易：EPDM反倾销税、证监会罚单与1,800亿元回购

商务部12月19日发布2026年第69号公告，裁定若终止措施，原产于美国、韩国和欧盟的进口三元乙丙橡胶对华倾销及产业损害可能继续或再度发生，决定自12月20日起继续征收反倾销税，期限5年。税率沿用2020年第60号公告口径：美国公司214.9%—222.0%，韩国公司12.5%—24.5%，欧盟公司14.7%—31.7%。

监管部门在年末集中补制度。国务院总理李强12月18日主持召开国务院常务会议，听取公立医院改革工作进展情况汇报，研究预算管理制度改革有关工作；证监会党委书记、主席吴清12月17日召开座谈会，听取对当前资本市场和明年资本市场工作的意见建议。证监会另对中昊芯英、天普股份及相关主体重大违法案件拟罚没合计3.9亿元，认定中昊芯英虚增2023年、2024年营收4.66亿元、3.84亿元。上周上交所对80起、深交所对134起证券异常交易行为采取自律监管措施。

市场端的另一条线索是回购。截至12月17日，今年以来A股回购金额已超过1,800亿元，创历史新高：1,486家上市公司实施回购、合计1,828.05亿元，美的集团以136.32亿元居首；今年前10个月沪深两市645家公司披露700单回购计划、合计2,377亿元，其中注销式回购1,150亿元、占比接近50%。工商银行、农业银行12月18日晚间公告，拟分别向中国互联网投资基金出资100亿元和50亿元，合计150亿元。

## 下周看点：LPR、美国PCE与成品油调价窗口

国内方面，12月24日24时国内成品油迎来调价窗口。据金联创测算，截至12月18日第六个工作日，参考原油品种均价为82.61美元/桶，变化率为-6.59%，对应汽柴油零售价预计下调330元/吨，机构测算降幅在320—400元/吨。国际油价近期一度创四个月新低后反弹，主因伊朗袭击多艘油轮叠加美国原油库存下降。

海外方面，12月23日美国将同时公布11月PCE物价指数与三季度GDP终值。路透调查预计11月核心PCE同比上涨3.3%、环比上涨0.2%，彭博调查的总体PCE预期为3.7%；三季度GDP终值前值为4.3%。12月21日美国纳斯达克100指数年度调整生效：Anthropic、通用汽车、希尔顿、金佰利和Medline获纳入，Alnylam、CoreWeave、DexCom、微芯科技和Old Dominion Freight Line被剔除。

| 指数/商品 | 12月11日 | 12月18日 | 周涨跌 |
| --- | --- | --- | --- |
| 上证指数 | 3,629.10 | 3,619.74 | -0.26% |
| 深证成指 | 10,684.14 | 10,722.55 | +0.36% |
| 创业板指 | 2,317.06 | 2,338.39 | +0.92% |
| 科创50 | 1,347.94 | 1,343.90 | -0.30% |
| 标普500 | 7,066.17 | 7,301.33 | +3.33% |
| 日经225 | 57,564.61 | 60,482.35 | +5.07% |
| KOSPI | 5,064.32 | 5,150.48 | +1.70% |
| 布伦特原油（2月） | 84.77 | 90.01 | +6.18% |

> 指数守住了3,600点，但日均成交回到11月中旬水平；下周一的LPR与周三的美国PCE，决定的是资金愿不愿意在世年末重新进场。

年末的A股并不缺题材：中央经济工作会议定调、核电零碳证书、人形机器人标准、成百上千亿元的回购都在同一周落地。缺的是成交量。当两市日成交回到1.35万亿元，任何政策利好都需要更长的时间传导到价格，这也是投资者在2027年前最后一周必须面对的节奏。"""

JA_BODY = """12月20日は日曜日で、日米韓中の市場はすべて閉じており、週の終値は前日18日に付いた。日経平均は週間で2,917円74銭（5.07%）高の6万482円35銭と2週ぶりに反発し、日銀の1.5%利上げを通過した。円はニューヨークで161円75〜85銭と4週連続の円安。ニューヨークのS&P500は週間3.33%高、原油はWTIが週間5.25%高の81.25ドルとなった。来週は23日の米11月PCE、24日の植田総裁講演、25日の12月都区部CPIが焦点になる。

:::cardnews 2026-12-20

## 日経平均は週間2,917円高、6万円台を回復

日経平均株価は12月18日、前日比716円39銭（1.20%）高の6万482円35銭で取引を終えた。前週末11日の5万7,564円61銭から週間で2,917円74銭（5.07%）高となり、2週ぶりに反発して終値で6万円台を回復した。TOPIXは28.41ポイント（0.74%）高の3,844.38、週間では65.14ポイント（1.72%）高だった。18日の大阪取引所の夜間取引（3月限）は6万1,450円で終えている。

週の流れは振れが大きかった。14日に1,118円95銭高の5万8,683円56銭と反発し、15日（5万8,198円21銭）と16日（5万8,033円11銭）は調整。17日は米国株高とAI・半導体株の買い戻しで1,732円85銭高の5万9,765円96銭と急伸し、18日も日銀の利上げ決定通過への安心感から続伸した。日銀が14日に発表した12月短観では大企業製造業の業況判断DIが前回9月から3ポイント改善のプラス27と、1991年5月以来約35年ぶりの高水準となった。

## 21日から日銀1.5%、円は161円台後半で4週連続安

日本銀行は12月17〜18日の金融政策決定会合で、政策金利を1.25%程度から1.5%程度へ0.25ポイント引き上げた。賛成7・反対2で、浅田・佐藤両審議委員が反対票を投じた。1995年4月以降の最高水準で、年3回の利上げは1989年以来37年ぶり。新しい金利は12月21日から適用され、基本貸出金利は1.75%となる。声明は「金融環境は緩和的」との判断を維持し、経済・物価・金融情勢が見通しに沿って推移すれば引き続き利上げを行う方針を示した。植田和男総裁は会見で、景気を過熱も冷やしもしない中立金利について再推計したうえで公表する可能性に言及した。

為替は利上げ後も円買いが続かなかった。18日のニューヨーク外国為替市場で円相場は前日比30銭円安・ドル高の1ドル=161円75〜85銭で取引を終えた。OANDA集計では前週末の161円36銭近辺から161円63銭近辺へ約0.27円上昇し、4週連続の円安。週間高値は17日未明の162円26銭（7月30日以来の安値圏）、安値は18日15時台の160円78銭だった。日米10年債の利回り差は約2.3%ポイント残り、円を売ってドル資産を持つ取引が解ける圧力は弱いままだ。

長期金利は上昇が続く。18日の新発10年国債利回りは前日比0.035%上昇の2.690%（午後3時時点）で、前週末11日の2.540%から1週間で約0.15%ポイント上がった。18日は一時2.720%まで上昇し、20年債は一時3.6%、30年債は3.95%に上がった。日本銀行が12月24日8時50分に発表する11月の企業向けサービス価格指数は、10月に前年同月比4.2%上昇（1990年3月以来の高さ）しており、外航貨物輸送が120.4%と過去最高を更新した。

## 都区部CPIは25日、予想コア3.2%と植田総裁講演

QUICKの12月18日時点の市場予想（13機関）では、25日8時30分発表の12月東京都区部消費者物価指数（生鮮食品を除く総合）の中央値が前年同月比3.2%（レンジ2.1〜3.4%）で、前月11月の2.9%からさらに加速する見通しだ。生鮮食品とエネルギーを除く日銀版コアの予想中心は2.7%。

来週の日程は詰まっている。21日に月例経済報告、22日14時に日銀の消費者物価のコア指標、23日には10月29・30日分の金融政策決定会合議事要旨と、11日間に延長された臨時国会の会期末・党首討論、24日8時50分に11月の企業向けサービス価格と12時台に経団連審議員会での植田総裁講演、25日に12月都区部CPIと11月の失業率・有効求人倍率が予定される。

11月の全国消費者物価指数は生鮮食品を除く総合が前年同月比2.6%上昇し、市場予想（2.6%）と一致した。10月の2.2%から伸びが拡大し2025年11月以来の高さ。政府の電気・ガス料金補助の終了でエネルギーが7.7%上昇し、生鮮食品とエネルギーを除く総合は2.2%だった。高市早苗首相は18日、ガソリンの基準価格を春先までは175円に据え置くと表明し、毎月5円ずつ引き上げる方針を一時止めた。電気・ガス料金の補助は来年3月使用分まで延長する。

## ホルムズと原油、11月貿易赤字1兆2,166億円

週末に材料が増えたのは中東だった。イラン革命防衛隊海軍は12月19日、ホルムズ海峡の東側で無許可の原油積み替えをしていたタンカーが機雷に触れて炎上したと発表した。イランの半国営通信は土曜朝からの被害を4隻と伝え、12月に入り爆発や火災の被害を受けたタンカーは約30隻に上る。イラン南部ホルモズガン州当局は、強風と高波の警報を受けて土曜の夜から日曜の朝まで小型船・大型船とも海峡の航行を禁じた。

18日のWTIは1月物が81.25ドル（-0.32%）、ブレントは2月物が90.01ドル（+0.39%）で、週間ではWTIが5.25%、ブレントが6.18%上昇した。ブルームバーグによると、ホルムズ海峡を通るタンカーの戦争保険料は船価の約5%から約7%に上がった。調査会社Kplerはオマーン湾での海上積み替えが日量約175万バレルと10月のほぼ2倍に増えたと推計する。原油市場は月曜に再開し、週末の攻撃が初めて価格に反映される。

日本の貿易収支は悪化が続く。12月16日の貿易統計（速報）によると、11月の貿易赤字は1兆2,166億円。輸出は前年同月比11.5%増の10兆8,300億円と15カ月連続で増えた一方、輸入は27.5%増の12兆500億円で、原粗油が84.0%増、LNGが69.8%増、中東からの輸入が57.5%増だった。税関長公示レートの平均は1ドル=158円21銭と前年同月より3.3%の円安で、輸出数量は1.3%減った。

## 半導体再編と次週の米統計

国内の半導体関連では再編の動きが相次いだ。ルネサスエレクトロニクスは12月15日、シャープの亀山第2工場の土地・建物・付帯設備を850億円で取得する契約を結んだと発表した。2027年4月9日の譲渡予定で、300mmウエハー対応の一貫ラインを構築し、AIデータセンター向けパワー半導体を中心に生産する。同社は18日、設計データ管理（PLM）ソフトウェアの米アラスを22億5,000万ドル（約3,645億円）で買収すると発表した。キオクシアは東芝のフィリピンSSD生産事業を買収する。Omdiaによると、2026年7〜9月の世界半導体売上高は前四半期比約19%増の5,212億ドルと6四半期連続で過去最高を更新した。

海外ではニューヨークが週間でS&P500 3.33%高の7,301.33、ナスダック総合5.51%高の24,888.18となった。エヌビディアが週間10.73%高、フィラデルフィア半導体指数が11%超上昇した一方、マイクロンは18日に6.2%下落した。23日には米11月PCE価格指数が発表される。ロイター調査ではコアPCEが前月比0.2%、前年比3.3%上昇の予想で、ブルームバーグのヘッドライン予想は3.7%。同じ日に7〜9月期GDP確定値（改定値4.3%）も出る。

| 指標 | 12月11日 | 12月18日 | 週間 |
| --- | --- | --- | --- |
| 日経平均 | 57,564.61 | 60,482.35 | +5.07% |
| TOPIX | 3,779.24 | 3,844.38 | +1.72% |
| S&P500 | 7,066.17 | 7,301.33 | +3.33% |
| ナスダック総合 | 23,587.96 | 24,888.18 | +5.51% |
| KOSPI | 5,064.32 | 5,150.48 | +1.70% |
| 上海総合 | 3,629.10 | 3,619.74 | -0.26% |
| WTI（1月物） | 77.20 | 81.25 | +5.25% |
| ブレント（2月物） | 84.77 | 90.01 | +6.18% |

> 日銀は1.5%に引き上げたが、円は161円台、10年債は2.69%で週を終えた。利上げの効果を測る最初の数字は、25日の12月都区部CPIになる。

12月20日の東京は材料を抱えたまま休んでいる。ホルムズ海峡でのタンカー被害とブレント90ドル台は、円安と重なって輸入物価を押し上げる経路にある。日銀は追加利上げの時期とペースを明言せず、政府はガソリンと電気・ガスの補助で家計の負担を抑える。年末の薄い商いの中で、市場は23日の米PCEと25日の都区部CPI、そして24日の植田総裁の発言を待つ。"""


def src(name, url, note):
    return {"name": name, "url": url, "note": note}


EN_SOURCES = [
    src("CNBC — Stocks' big rebound fuels cautious hopes for Santa Claus rally in the week ahead", "https://www.cnbc.com/2026/12/18/stock-market-week-ahead-santa-claus-rally-christmas-2026.html", "Santa Claus rally window Dec 24-Jan 5, average 1.2-1.3% since 1950, absent in 2024 and 2025; VIX below 20; full week-ahead calendar"),
    src("Reuters (Investing.com) — Inflation data headlines holiday-shortened week as investors hope for Santa rally", "https://www.investing.com/news/economy-news/inflation-data-headlines-holidayshortened-week-as-investors-hope-for-santa-rally-5094619", "S&P 500 more than 6% below Oct 6 high, +6.7% YTD, fourth straight monthly decline would be first since 1941; core PCE seen +3.3% y/y (Reuters poll); about two 2027 hikes priced"),
    src("Schwab Network — Week in Review: Can Tech Bulls Gift Santa Claus Rally?", "https://schwabnetwork.com/articles/week-in-review-can-tech-bulls-gift-santa-claus-rally", "Weekly: NDX +5.75%, SOX +11%+, Dow +1.19%, S&P 500 +3.33%, Russell 2000 +1.55%, Nvidia +10.73%, Oracle about +24%, Micron +6.56%, oil about +5%"),
    src("Investor's Business Daily — Stock Market Week Ahead: Challenges To A New Uptrend", "https://www.investors.com/research/investing-action-plan/stock-market-week-ahead-challenges-to-a-new-uptrend/", "S&P 500 and Nasdaq posted their largest three-day point gains on record, Wednesday to Friday"),
    src("Investor's Business Daily — Stock Market Rallies Ahead Of Holiday Week; PCE Inflation Data Due", "https://www.investors.com/market-trend/the-big-picture/dow-jones-stock-market-rallies-nasdaq-triggers-shift-holiday-week-pce-inflation-data/", "Anthropic a standout performer; PCE inflation data due in shortened holiday week"),
    src("Alumina — Morning briefing for Dec 20, 2026", "https://alumina-ai.jp/morning/", "SOX 10,194.41 (+0.14%), S&P 500 7,301.33, Nasdaq 24,888.18, Dow 49,574.63, 10Y 4.98%, USD/JPY 161.80, WTI 81.25, Brent 90.02; IRGC claims 4 tankers hit mines east of Hormuz; Hormuz passage banned overnight; Houthis threaten Saudi Red Sea ports; war-risk insurance 5% to 7%; Kpler 1.75 mb/d"),
    src("Nasdaq — Nasdaq Announces Annual Reconstitution of the Nasdaq-100 Index", "https://nasdaqinc.gcs-web.com/news-releases/news-release-details/nasdaq-announces-annual-reconstitution-nasdaq-100-indexr", "Effective before Dec 21 open; adds Anthropic, GM, Hilton, Kimberly-Clark, Medline; removes Alnylam, CoreWeave, DexCom, Microchip, Old Dominion"),
    src("Bloomberg (Yahoo Finance) — Anthropic to Enter Nasdaq 100, CoreWeave Exit in Index Reshuffle", "https://finance.yahoo.com/markets/stocks/articles/anthropic-enter-nasdaq-100-coreweave-014333648.html", "QQQ $442 billion tracks the index; Anthropic qualified under fast-entry rules"),
    src("CoinCodex — Bitcoin Price Update: BTC ETF Outflows Hit $1.15B", "https://coincodex.com/article/97226/bitcoin-price-update-btc-etf-outflows-hit-115b-as-realized-losses-reach-15-year-high/", "Bitcoin about -3% to $43,988 on Dec 18, 30-day -31.1%, 1-year -50.6%; ETF outflows about $1.13 billion over seven days, December above $1.72 billion; CryptoQuant over $17 billion realized losses Dec 16-17, 1.49 million BTC 30-day net realized loss"),
    src("TokenPost — Bitcoin Falls Below $45,000 as Spot ETF Outflows Near $915 Million", "https://www.tokenpost.com/news/investing/78161", "Bitcoin $44,495 early Dec 18, down more than 6% for the week; ETF outflows $914.88 million through Thursday; yearly low $40,832"),
    src("Just The News — Trump announces U.S. call for 'snapback' of U.N. sanctions against Iran", "https://justthenews.com/video/trump-announces-us-call-snapback-un-sanctions-against-iran", "Trump says the US plans to reimpose UN sanctions on Iran"),
    src("Times News Network — Trump's Florida schedule packs in CEOs, foreign leaders and policy meetings", "https://timesnewsnetworks.com/trumps-florida-schedule-packs-in-ceos-foreign-leaders-and-policy-meetings/", "Fox News: Dec 21 intelligence briefing and press announcement; Dec 22 foreign leader visit; Dec 23 policy meeting"),
    src("CBS News — Trump G20 press conference in Miami", "https://www.cbsnews.com/live-updates/trump-g20-press-conference-miami/", "G20 summit in Doral, Miami; Trump-Xi meeting on margins"),
    src("Nikkei — NY dollar-yen falls back to 161.75-85", "https://www.nikkei.com/article/DGXZQOFL18D0E0Y6A211C2000000/", "Dec 18 NY close 161.75-85 yen, 30 sen weaker on the day; high 161.87, low 161.47"),
    src("Newsweek Japan (Reuters) — NY FX: yen falls, dollar heads for eighth weekly gain", "https://www.newsweekjapan.jp/articles/-/343865?display=b", "USD/JPY NY close 161.78/161.80; dollar index 106.29; euro $1.068 (-0.39%, ninth weekly drop); pound $1.279"),
    src("OANDA — USD/JPY weekly wrap and next week outlook (Dec 14-18)", "https://www.oanda.jp/lab-education/market_news/weekly-usdjpy-20261219/", "Weekly 161.36 to 161.63 (+0.27), fourth straight weekly gain for USD; high 162.26 on Dec 17, low 160.78 on Dec 18"),
    src("Minkabu FX — Next week's main events: Christmas week, US PCE, Ueda speech", "https://fx.minkabu.jp/news/387674", "Dec 22 BOJ core CPI indicator; Dec 23 US PCE and Q3 GDP final; Dec 24 Ueda speech at Keidanren; Dec 25 Tokyo CPI"),
    src("FinGroup — Weekly market recap, Dec 19, 2026", "https://www.fingroup.jp/news/weekly-recap-20261219.html", "Nikkei weekly +2,917.74 (+5.07%) to 60,482.35; TOPIX +65.14 (+1.72%) to 3,844.38; December Tankan large manufacturers +27, highest since May 1991; November core CPI +2.6%; BOJ 7-2 vote"),
    src("Nikkei — Tokyo's December CPI seen up 3.2% in QUICK survey", "https://www.nikkei.com/article/DGXZQOE2QET18ZW6A211C2000000/", "Due Dec 25 08:30; core median 3.2% (prior 2.9%), range 2.1-3.4%, 13 institutions as of Dec 18"),
    src("Reuters (Investing.com) — China seen holding lending rates for 19th month as Fed tightening looms", "https://www.investing.com/news/economy-news/china-seen-holding-lending-rates-for-19th-month-as-fed-tightening-looms-5094246", "All 26 survey participants expect 1-year LPR 3.00% and 5-year 3.50% on Dec 21; China-US 10-year spread 350bp vs September record 361bp"),
    src("Gemidata — KOSPI weekly close Dec 19, 2026", "https://www.gemidata.co.kr/briefs/2026-12-19-weekly.html", "KOSPI +1.70% to 5,150.48, KOSDAQ +5.52% to 746.92; foreign net selling 5.48 trillion won; institutions +2.1951 trillion won"),
    src("Conderi — Foreigners sold 5.5 trillion won; institutions and buybacks absorbed it", "https://www.conderi.com/insights/kospi-5150-held-week-2026-12-20/", "Foreigners net bought 1.7406 trillion won of KOSPI 200 futures; 11 straight sessions of cash selling since Dec 4"),
]

EN_FACT = "All levels are Dec 18, 2026 closes and settlements, checked at 07:15 KST on Dec 20. Dec 20 is a Sunday: US, Korean, Japanese and Chinese markets were closed, and New York finished its Dec 18 session at 06:00 KST on Dec 19. Daily moves are for Dec 18; weekly moves compare with the Dec 11 close.\n\nVerified: S&P 500 7,301.33 (+1.46%), Dow 49,574.63 (+1.23%), Nasdaq Composite 24,888.18 (+1.92%), Russell 2000 2,687.17 (+0.72%); weekly S&P 500 +3.33%, Nasdaq +5.51%, Nasdaq-100 +5.75%, Dow +1.19%, Russell +1.55%; VIX 17.39; 10Y 4.975%, 2Y 4.813%, 30Y 5.369%; dollar index 106.33; gold $3,669.30 (-1.75%), silver $42.99 (-1.67%); WTI $81.25, Brent $90.01 (weekly +5.25% and +6.18% from Dec 11 closes of $77.20 and $84.77); Nvidia +10.73% for the week; Micron -6.2% Friday, +6.56% week, revenue $63.61 billion (+366%), EPS $39.93, guide about $68 billion; SOX 10,194.41 (+0.14%) Friday, up more than 11% for the week; Nikkei 60,482.35 (+1.20%, week +5.07%), TOPIX 3,844.38 (+0.74%, week +1.72%); USD/JPY NY close 161.75-85; JGB 10Y 2.690% (intraday 2.720%); BOJ 1.5% (7-2, effective Dec 21, basic loan rate 1.75%); ECB deposit 2.75%, refinancing 2.90% (effective Dec 23); BOE held at 4.00% (5-4); Fed range 4.00-4.25% (Dec 9); Michigan final December sentiment 56.4; housing starts -7.1%; initial claims 181,000; current account -$361.4 billion.\n\nNot verified or noted: the Dec 23 PCE (core 3.3% y/y, 0.2% m/m Reuters poll; headline 3.7% Bloomberg), final Q3 GDP (4.3% second estimate), durable goods (-0.5%), Dec 22 consumer confidence (101.5 Fisco estimate) and the Dec 21 LPR are forecasts, not results. The Dec 22 Trump-Eisenkot meeting and the Dec 21 press announcement are from schedules and reports; topics of a resumed Iran military operation come from Axios via Yonhap. Bitcoin quotes ranged from $43,988 to $44,800 intraday on Dec 18, so we say about $43,988 and about -3%. Micron's $70 billion investor expectation is from Korean media accounts of the guide. Brent settles were reported at $90.01 (Reuters) and $90.02 (Xinhua); we use $90.01. USD/JPY closes vary by source (161.63 OANDA weekly, 161.78 Reuters, 161.80 Alumina); we use the 161.75-85 New York range. The Oct 6 S&P 500 record of 7,818.93 is from CNBC's report."

EN = {
    "title": "S&P 500 up 3.33% for the week, and a Dec 23 PCE test — Industry Daily 12 for Dec 20",
    "deck": "The S&P 500 reclaimed 7,301.33 as Nvidia and the SOX led a three-day surge; oil gained 5% on Hormuz attacks and November PCE arrives Dec 23.",
    "summary": [
        "The S&P 500 rose 1.46% to 7,301.33 on Dec 18 and finished the week up 3.33%, its first weekly gain in three weeks; the Nasdaq Composite gained 5.51% to 24,888.18 and the Nasdaq-100 5.75%. Nvidia added 10.73% for the week and the SOX more than 11%.",
        "The Fed's preferred inflation gauge, November PCE, lands Dec 23 at 8:30 a.m. ET: core is seen at 3.3% year over year and 0.2% on the month, with headline at 3.7%. Markets price more than 80% odds of a January hike after the Fed's Dec 9 move to 4.00-4.25%.",
        "WTI settled at $81.25 and Brent at $90.01, up 5.25% and 6.18% for the week, after Iran's Revolutionary Guard said four tankers burned near the Strait of Hormuz on Saturday. The Bank of Japan's hike to 1.5% takes effect Dec 21; the yen ended at 161.78.",
    ],
    "tags": ["S&P 500", "PCE", "Santa rally", "Fed", "Nvidia", "Micron", "Bank of Japan", "ECB", "BOE", "Oil", "Hormuz", "Bitcoin", "Gold"],
    "author": "Insight Brief Editorial",
    "authorRole": "Markets & Industry",
    "body": EN_BODY,
    "sources": EN_SOURCES,
    "factCheck": {"title": "What we verified and what we could not", "note": EN_FACT},
    "disclaimer": "This article is for information only and is not investment advice. Figures may be revised by later official releases.",
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "readMinutes": 12,
}

ZH_SOURCES = [
    src("新华社/中国政府网 — 国务院常务会议（12月18日）", "https://www.cnfin.com/yw-lb/detail/20261219/4511360_1.html", "李强总理12月18日主持国务院常务会议：听取公立医院改革进展，研究预算管理制度改革，部署防灾减灾救灾和安全生产工作"),
    src("财联社 — 12月19日早报", "https://www.cls.cn/detail/2566703", "证监会吴清12月17日座谈会；中昊芯英、天普股份拟罚没3.9亿元；工行100亿元、农行50亿元出资中国互联网投资基金；1—11月财政收入20.96万亿元(+4.5%)、证券交易印花税2,675亿元(+44.2%)；2026年游戏市场实销收入3,714.19亿元(+5.88%)、自研海外237.20亿美元(+15.96%)"),
    src("新华财经 — 新华财经早报：12月19日", "https://www.cnfin.com/yw-lb/detail/20261219/4511360_1.html", "九部门人形机器人产业标准体系建设指南（2026版）：2028年前至少100项关键标准、200家单位；上交所对80起、深交所对134起异常交易采取自律监管措施；工行、农行公告细节"),
    src("澎湃新闻 — 【下周看点】12月LPR报价即将公布 成品油迎来调价窗口", "https://www.thepaper.cn/newsDetail_forward_34734197", "12月21日LPR；三季度商业银行净息差1.41%（一季度1.40%）；9月新发放企业贷款利率3.0%、个人住房3.1%；12月24日24时成品油调价窗口，截至18日第六个工作日原油均价82.61美元/桶、变化率-6.59%、预计下调330元/吨"),
    src("Reuters (Investing.com) — China seen holding lending rates for 19th month as Fed tightening looms", "https://www.investing.com/news/economy-news/china-seen-holding-lending-rates-for-19th-month-as-fed-tightening-looms-5094246", "26家受访机构全部预计1年期3.00%、5年期以上3.50%不变（连续19个月）；中美10年期国债利差18日走阔至350个基点，接近9月纪录361个基点；中央经济工作会议重申适度宽松"),
    src("sembr — 中国宏观追踪 2026年12月19日", "https://sembr.live/digests/cn-macro-20261219/", "12月16日10年期国债利率首次跌破1.5%；11月BCI企业投资前瞻指数51.1；11月社融存量增速7.0%"),
    src("千里眼 — 财经/政策简报（2026-12-19至20日）", "https://qianliyan.info/", "商务部2026年第69号公告：三元乙丙橡胶反倾销税续征5年，美国214.9%—222.0%、韩国12.5%—24.5%、欧盟14.7%—31.7%，12月20日起；核电零碳电力证书2027年1月1日起核发（1个证书=1,000千瓦时，有效期2年）；11月全社会用电量8,720亿千瓦时(+4.3%)、互联网数据服务+36.3%；A股年内回购超1,800亿元、1,486家公司1,828.05亿元、美的136.32亿元；央行授权中国银行澳门分行担任葡语国家人民币清算行"),
    src("JunQuant — 市场周报 2026-W51", "https://www.junquant.com/dashboard/weekly?week=2026-W51", "全周上证-0.26%报3,619.74点、深成指+0.36%、创业板指+0.92%、科创50-0.30%、恒指-0.99%；两市日均成交13,880亿元、较上周缩小12.5%；申万31个行业10涨21跌，通信+3.81%、房地产-3.48%；全周涨停220家次、跌停82家次"),
    src("TekStocks — 2026年12月18日 七维观察", "https://www.tekstocks.cn/morning/observations", "18日上证3,619.74(+0.10%)、深成指10,722.55(-0.84%)、创业板指2,338.39(-1.19%)、科创50 1,343.90(+0.28%)；3,724只股票下跌；沪指周线三连阳终结"),
    src("摩尔投研 — 科技股每周行情整理（12-14至12-18）", "https://www.moer.cn/articleDetails.htm?articleId=545450", "两市本周成交6.94万亿元、日均13,882亿元，环比缩量12.5%；18日成交1.35万亿元创本月新低；纳斯达克综指周涨5.51%"),
    src("新浪财经 — 恒生前海基金策略周报", "https://finance.sina.com.cn/wm/2026-12-18/doc-inkeqcuf1216760.shtml", "上证周跌0.26%、深成指周涨0.36%、创业板指周涨0.92%、科创50周跌0.30%；存量博弈、结构行情"),
    src("财联社 — 纳斯达克100年度重组下周一（21日）生效", "https://www.cls.cn/detail/2566794", "Anthropic、通用汽车、希尔顿、金佰利、Medline获纳入；Alnylam、CoreWeave、DexCom、微芯科技、Old Dominion Freight Line被剔除；Anthropic依据快速纳入规则"),
    src("CNBC — Stocks' big rebound fuels cautious hopes for Santa Claus rally", "https://www.cnbc.com/2026/12/18/stock-market-week-ahead-santa-claus-rally-christmas-2026.html", "12月23日公布11月PCE与三季度GDP终值；12月22日消费者信心；12月24日美股提前至13时收盘、25日休市"),
    src("Reuters (Investing.com) — Inflation data headlines holiday-shortened week", "https://www.investing.com/news/economy-news/inflation-data-headlines-holidayshortened-week-as-investors-hope-for-santa-rally-5094619", "路透调查：11月核心PCE同比+3.3%预期；标普500较10月6日高点低逾6%；2027年预计两次加息"),
    src("Alumina — Morning briefing for Dec 20, 2026", "https://alumina-ai.jp/morning/", "18日标普500 7,301.33(+1.46%)、纳指24,888.18(+1.92%)、道指49,574.63(+1.23%)；伊朗革命卫队称霍尔木兹海峡东侧4艘油轮触雷起火；布伦特90.02；Kpler阿曼湾转运约175万桶/日；战争险由船价约5%升至约7%"),
    src("Newsweek Japan (Reuters) — NY FX", "https://www.newsweekjapan.jp/articles/-/343865?display=b", "12月18日纽约美元指数106.29；欧元1.068美元(-0.39%)；美元/日元161.78/161.80"),
    src("FinGroup — 週間マーケットまとめ 2026年12月19日", "https://www.fingroup.jp/news/weekly-recap-20261219.html", "日经225周涨5.07%报60,482.35；东证TOPIX周涨1.72%报3,844.38；日本央行7对2加息至1.5%"),
    src("日本経済新聞 — 12月都区部消費者物価、3.2%上昇・QUICK調査", "https://www.nikkei.com/article/DGXZQOE2QET18ZW6A211C2000000/", "12月25日公布，核心CPI预测中值3.2%（前月2.9%），13家机构"),
    src("Gemidata — KOSPI weekly close Dec 19, 2026", "https://www.gemidata.co.kr/briefs/2026-12-19-weekly.html", "KOSPI周涨1.70%报5,150.48，KOSDAQ周涨5.52%报746.92；外资一周净卖出5.4835万亿韩元，机构净买入2.1951万亿韩元"),
]

ZH_FACT = "所有指数均为2026年12月18日（周五）收盘价及结算价，数据截至12月20日07:15（韩国时间）。12月20日为周日，中、美、韩、日股市均休市，纽约于韩国时间12月19日06:00结束12月18日交易。日涨跌幅为12月18日单日变动，周涨跌幅以12月11日收盘价为基准。\n\n已核实：上证指数3,619.74(+0.10%，周-0.26%)、深证成指10,722.55(-0.84%，周+0.36%)、创业板指2,338.39(-1.19%，周+0.92%)、科创50 1,343.90(+0.28%，周-0.30%)；两市日均成交13,880亿元、周成交6.94万亿元，较前周缩量12.5%；申万31个行业10涨21跌；LPR26家调查机构一致预期不变；三季度净息差1.41%；财政部1—11月收入20.96万亿元(+4.5%)、证券交易印花税2,675亿元(+44.2%)；11月全社会用电量8,720亿千瓦时(+4.3%)；商务部第69号公告及税率；工行100亿元、农行50亿元出资；1,486家公司回购1,828.05亿元；标普500 7,301.33、纳指24,888.18、日经60,482.35、布伦特90.01、KOSPI 5,150.48。\n\n未核实或需注意：12月21日LPR、12月24日成品油调价（预计下调330元/吨，机构区间320—400元/吨）、12月23日美国11月核心PCE同比3.3%与三季度GDP终值均为发布前预测；中央经济工作会议和12月18日国常会的具体部署以官方通稿为准；深成指、创业板指、科创50的12月11日收盘价（10,684.14、2,317.06、1,347.94）为根据公开周涨跌幅推算，存在小幅误差；游戏产业年会数据来自财联社早报转述；宁德时代等回购个股数据未在本文单独列示。"

ZH = {
    "title": "沪指周跌0.26%守住3,600点，周一LPR与周三美国PCE — 12月20日产业十二选",
    "deck": "A股全周缩量震荡，沪指收报3,619.74点；21日LPR料连续19个月不变，23日美国11月PCE与三季度GDP终值为下周焦点。",
    "summary": [
        "12月14—18日上证指数周跌0.26%，收报3,619.74点，深证成指周涨0.36%，创业板指涨0.92%；两市日均成交13,880亿元，较前一周缩量12.5%。申万31个一级行业10涨21跌，通信涨3.81%领涨，房地产跌3.48%。",
        "12月21日公布12月LPR：路透调查26家机构全数预计1年期3.00%、5年期以上3.50%不变，为连续第19个月持稳。中央经济工作会议定调2027年更加积极有效的财政政策和适度宽松的货币政策；1—11月全国一般公共预算收入20.96万亿元，同比增长4.5%。",
        "12月19日商务部对美韩欧三元乙丙橡胶续征反倾销税5年；发改委、能源局明确2027年1月1日起核发核电零碳电力证书；11月全社会用电量同比增长4.3%。下周关注21日LPR、23日美国11月PCE与三季度GDP终值、24日国内成品油调价窗口。",
    ],
    "tags": ["上证指数", "LPR", "中央经济工作会议", "核电零碳证书", "人形机器人", "反倾销税", "回购", "电力", "成品油", "美国PCE"],
    "author": "Insight Brief 编辑部",
    "authorRole": "产业与政策组",
    "body": ZH_BODY,
    "sources": ZH_SOURCES,
    "factCheck": {"title": "已核实与未核实事项", "note": ZH_FACT},
    "disclaimer": "本文仅供信息参考，不构成投资建议。数据可能因官方后续发布而修正。",
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "readMinutes": 11,
}

JA_SOURCES = [
    src("日本経済新聞 — NY円相場、反落 1ドル=161円75〜85銭", "https://www.nikkei.com/article/DGXZQOFL18D0E0Y6A211C2000000/", "12月18日ニューヨーク終値161円75〜85銭（前日比30銭円安）、高値161円87銭・安値161円47銭"),
    src("OANDA — ドル円・週間まとめ（12/14〜18）", "https://www.oanda.jp/lab-education/market_news/weekly-usdjpy-20261219/", "週間161.36円→161.63円（約0.27円上昇、4週連続）、週間高値162.26円（17日未明）・安値160.78円（18日15時台）"),
    src("Newsweek Japan（ロイター） — NY外為市場＝円下落、ドルは8週続伸へ", "https://www.newsweekjapan.jp/articles/-/343865?display=b", "ドル円NY終値161.78/161.80、ドル指数106.29、ユーロ1.068ドル（0.39%安）、ポンド1.279ドル"),
    src("日本経済新聞 — 12月都区部消費者物価、3.2%上昇・QUICK調査", "https://www.nikkei.com/article/DGXZQOE2QET18ZW6A211C2000000/", "12月25日8時30分発表、コア予測中央値3.2%（前月2.9%）、レンジ2.1〜3.4%、13機関、12月18日11時30日時点"),
    src("みんかぶFX — 来週の主な予定 クリスマス週 米PCE価格指数 植田総裁が講演", "https://fx.minkabu.jp/news/387674", "21日月例経済報告、22日日銀コアCPI指標、23日米PCE・GDP確報値、24日植田総裁講演、25日都区部CPI"),
    src("日本銀行 — 公表予定", "https://www.boj.or.jp/about/calendar/index.htm", "12月22日14時 消費者物価のコア指標、23日8時50分 10月会合議事要旨、24日8時50分 企業向けサービス価格指数、24日 植田総裁講演（経団連審議員会）"),
    src("e-Stat（総務省） — 消費者物価指数 公表予定", "https://www.e-stat.go.jp/release-calendar/detail/00200573/202612250830", "12月25日8時30分 東京都区部（中旬速報値）2026年12月分・2026年平均"),
    src("上野泰也 — 来週のマーケット 主な材料（12月21〜25日）", "https://note.com/charm_jacana8795/n/n7ded2ab77505", "23日臨時国会会期末・党首討論、24日11月企業向けサービス価格（10月+4.2%、1990年3月以来）、11月都区部コア2.9%、12月都区部コア予想3.2%・日銀版2.7%"),
    src("FinGroup — 週間マーケットまとめ 2026年12月19日", "https://www.fingroup.jp/news/weekly-recap-20261219.html", "日経平均週間+2,917.74円（+5.07%）60,482.35円、TOPIX +65.14（+1.72%）3,844.38、12月短観大企業製造業+27（1991年5月以来）、11月コアCPI +2.6%、日銀7対2"),
    src("日本経済新聞 — 企業向けサービス価格の10月伸び率4.2%、36年ぶり高さ", "https://www.nikkei.com/article/DGXZQOUB244WI0U6A121C2000000/", "10月企業向けサービス価格116.9、前年比+4.2%（9月3.8%、1990年3月5.5%以来）、外航貨物+120.4%、宿泊+12.1%、自動車整備+5.5%"),
    src("日本銀行 — 企業物価指数（2026年11月速報）", "https://www.boj.or.jp/statistics/pi/cgpi_release/cgpi2611.pdf", "11月国内企業物価+7.7%、輸入物価+28.0%、輸出物価+15.2%（円ベース）"),
    src("Tokyo Brief — 第2026-12-18号", "https://tokyobrief.com/jp/email/issue-2026-12-18", "11月貿易赤字1兆2,166億円、輸出+11.5% 10.83兆円、輸入+27.5% 12.05兆円、原油+84.0%、LNG+69.8%、中東+57.5%、公示レート158.21円、輸出数量-1.3%"),
    src("MONOist — ルネサスはAras買収を発表", "https://monoist.itmedia.co.jp/mn/articles/2612/19/news008.html", "ルネサスがArasを22億5,000万ドル（約3,645億円）で買収、シャープ亀山第2工場を850億円で取得、2027年4月9日譲渡予定"),
    src("EE Times Japan — ルネサスが亀山第2工場買収へ", "https://eetimes.itmedia.co.jp/ee/articles/2612/18/news104.html", "Omdia: 2026年7〜9月世界半導体売上高5,212億ドル（前四半期比約19%増、6四半期連続最高）、上位4社で約6割、キオクシア東芝フィリピンSSD事業買収"),
    src("Alumina — モーニングブリーフィング 2026年12月20日", "https://alumina-ai.jp/morning/", "18日S&P500 7,301.33、ナスダック24,888.18、ダウ49,574.63、SOX 10,194.41、WTI 81.25、ブレント90.02、日経先物61,450円、イラン革命防衛隊がタンカー4隻炎上と主張、戦争保険料約5%→約7%、Kpler約175万バレル/日"),
    src("時事（ビジぱぐ） — 2026年12月19日（土）のビジネスニュース", "https://biz.pug-o.jp/news/2026-12/19/", "電気・ガス料金支援を2027年3月まで1カ月延長、ガソリン基準価格175円を春先まで据え置き、全トヨタ労連ベア1万5,000円、労働費用月45万9,587円"),
    src("CNBC — Stocks' big rebound fuels cautious hopes for Santa Claus rally", "https://www.cnbc.com/2026/12/18/stock-market-week-ahead-santa-claus-rally-christmas-2026.html", "12月23日米11月PCE・GDP確報値、24日NYSE短縮取引、25日休場"),
    src("Reuters（Investing.com） — Inflation data headlines holiday-shortened week", "https://www.investing.com/news/economy-news/inflation-data-headlines-holidayshortened-week-as-investors-hope-for-santa-rally-5094619", "11月コアPCE予想前年比+3.3%、2027年あと2回の利上げを市場が織り込む"),
    src("Reuters（Investing.com） — China seen holding lending rates for 19th month", "https://www.investing.com/news/economy-news/china-seen-holding-lending-rates-for-19th-month-as-fed-tightening-looms-5094246", "12月21日LPR、26社すべて1年3.00%・5年3.50%変わらず予想（19カ月連続）、米中10年債利差350bp"),
    src("Gemidata — KOSPI weekly close Dec 19, 2026", "https://www.gemidata.co.kr/briefs/2026-12-19-weekly.html", "KOSPI週間+1.70% 5,150.48、KOSDAQ +5.52% 746.92、外国人週間5兆4,835億ウォン売り越し"),
]

JA_FACT = "水準はすべて2026年12月18日（金）の終値・清算値で、12月20日07:15（韓国時間）時点の確認値です。12月20日は日曜日で日米韓中の市場はすべて休場、ニューヨークは韓国時間12月19日06:00に12月18日取引を終了しました。騰落率は12月18日単日、週間騰落は12月11日終値比です。\n\n確認したこと：日経平均60,482.35円（+716.39円、+1.20%、週間+2,917.74円・+5.07%）、TOPIX 3,844.38（+0.74%、週間+1.72%）、S&P500 7,301.33、ナスダック総合24,888.18、ダウ49,574.63、KOSPI 5,150.48（週間+1.70%）、上海総合3,619.74（週間-0.26%）、WTI 81.25ドル・ブレント90.01ドル（週間+5.25%・+6.18%）、日銀1.5%（賛成7・反対2、12月21日適用、基本貸出金利1.75%）、11月全国コアCPI 2.6%（エネルギー+7.7%、除く生鮮・エネルギー2.2%）、12月短観大企業製造業+27、新発10年債2.690%（一時2.720%、前週末2.540%）、ドル円NY終値161円75〜85銭、11月貿易赤字1兆2,166億円、10月企業向けサービス価格+4.2%、Omdia世界半導体売上高5,212億ドル。\n\n確認できなかったこと・留意：12月都区部CPI（25日、予想コア3.2%）、米11月PCE（23日、コア+3.3%予想）、米7〜9月期GDP確報値（4.3%は改定値）、中国12月LPR（21日、予想3.00%/3.50%）は発表前の予想です。イラン革命防衛隊のタンカー4隻炎上発表はイラン側の主張で独立確認はありません。ドル円は集計先で161.63円（OANDA週間終値）・161.78円（ロイターNY終値）・161.80円（Alumina）と分かれるため、ニューヨーク終値の161円75〜85銭を採用しました。日経平均の週間騰落率5.07%は12月11日終値5万7,564.61円比、TOPIXの+1.72%は12月11日終値3,779.24比です。12月18日のドバイ原油は確認できませんでした。"

JA = {
    "title": "日経平均週間2,917円高、21日適用の日銀1.5%と25日都区部CPI — 12月20日 産業12選",
    "deck": "日銀1.5%は21日から適用、来週は米11月PCE（23日）と12月都区部CPI（25日、予想コア3.2%）、植田総裁講演（24日）。",
    "summary": [
        "日経平均は12月18日に716円39銭（1.20%）高の6万482円35銭で終え、週間では2,917円74銭（5.07%）高と2週ぶりに反発した。TOPIXは3,844.38（週間+1.72%）。日銀は1.5%へ利上げ（賛成7・反対2）、12月21日から適用される。",
        "ニューヨークのS&P500は週間3.33%高の7,301.33、ナスダック総合は5.51%高の24,888.18。円はニューヨーク終値161円75〜85銭と4週連続の円安で、新発10年債は2.690%に上昇した。",
        "12月25日発表の12月都区部CPIはQUICK調査でコア3.2%上昇の予想。11月貿易赤字は1兆2,166億円、ホルムズ海峡でのタンカー被害を受けWTIは週間5.25%高の81.25ドル、ブレントは6.18%高の90.01ドルとなった。",
    ],
    "tags": ["日経平均", "日銀", "利上げ", "円相場", "長期金利", "都区部CPI", "短観", "原油", "ホルムズ", "半導体", "ルネサス", "米PCE"],
    "author": "インサイト・ブリーフ編集部",
    "authorRole": "産業・政策チーム",
    "body": JA_BODY,
    "sources": JA_SOURCES,
    "factCheck": {"title": "確認したことと確認できなかったこと", "note": JA_FACT},
    "disclaimer": "本記事は情報提供を目的としており、投資勧誘ではありません。数値は後の公式発表で修正されることがあります。",
    "cover": {"label": "INDUSTRY 12", "word": "DAILY"},
    "readMinutes": 11,
}

out = {
    "lang": "en,zh,ja",
    "generatedAt": "2026-12-20T07:15:00+09:00",
    "note": "en·zh·ja 직접 원고. 카드뉴스 마커(:cardnews) 포함, 태그·필명 현지화.",
    "en": EN, "zh": ZH, "ja": JA,
}
p = os.path.join(ROOT, "_i18n_1220.json")
with open(p, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print("wrote", p, {k: (len(out[k]["body"]), len(out[k]["sources"])) for k in ("en", "zh", "ja")})
