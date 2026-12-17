#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-18 산업 데일리 12선 — 외국어 원고(en·zh·ja) 생성."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))

en_body = """US stocks rose for a second day on Dec 17, and for the first time since August the S&P 500 gained more than 1% two days in a row. The index added 3.19% to 7,196.60, the Nasdaq Composite 4.14% to 24,420.18 and the Dow 2.21% to 48,973.79. Nvidia rose 11.9%, AMD more than 11% and the Philadelphia Semiconductor Index 8.64%. Two things sat behind the move: a belief that Washington will not tighten chip export rules further after the Trump-Xi dinner, and a $500 billion financing partnership between Nvidia and Wall Street that is finally finding its first borrower.

:::cardnews 2026-12-18

## The rally was bought with higher yields, not cheaper money

Treasury yields rose for a second day as investors sold bonds into the equity rally. The 10-year yield ended near 4.99%, up about 9 basis points and its highest close since Dec 8; the 2-year rose about 10bp to 4.81% and the 30-year added 8bp to 5.37–5.38%, leaving the 2s10s curve around 18 basis points. Cleveland Fed President Beth Hammack said the Fed "will need to raise rates a few more times" next year, and Chicago's Austan Goolsbee said high inflation remains his main policy focus. The Fed raised its benchmark to 4.00–4.25% on Dec 9 and indicated at least two more hikes in 2027.

The dollar did not confirm the yield move. The dollar index closed at 106.045, down 0.54%, a day after touching its strongest level since the 2025 tariff shock. EUR/USD rose 0.57% to 1.0727 and USD/JPY slipped to 161.45–161.50 before the Bank of Japan's decision. For equities the arithmetic is uncomfortable: a 3.2% one-day gain financed at a 4.99% risk-free rate is a narrower bet than the same gain at 4.84% a week earlier.

## Micron's record quarter and the $68 billion question

Micron reported fiscal first-quarter revenue of $63.61 billion, up 366% from $13.64 billion a year earlier, and adjusted earnings of $39.93 a share against a $38.44 consensus, on a non-GAAP gross margin of 87.0%. GAAP net income was $47.21 billion, or $41.19 a share, and operating income was $52.76 billion, 82.9% of revenue. Operating cash flow reached $48.25 billion and adjusted free cash flow $36.52 billion.

For the second quarter Micron guided to revenue of $68.0 billion, plus or minus $1.5 billion, and adjusted EPS of $42.50 to $44.50, both above estimates, with gross margin near 87%. The midpoint implies sequential growth of about 7%, down from about 17% in the first quarter. The stock closed 7.6% higher and then fell 4–5% after hours; Wells Fargo cut it to equal weight with a target of $860 from $1,400. A beat of less than 1% on revenue no longer moves a stock that has tripled in a year.

The call was where the real numbers were. Micron said its high-bandwidth memory for calendar 2027 is sold out with prices and volumes set, and it expects the industry's HBM market to triple to nearly $200 billion in 2027. Data center SSD revenue reached nearly $13 billion, up about 30% sequentially, and remaining performance obligations were about $172 billion. DRAM prices rose about 10% from the prior quarter and NAND in the low 20s, the CFO said. The board added $36 billion to the buyback authorization, and the company said it had bought about $19 billion of stock since Dec 9.

## A $25 billion bet on packaging, and a $200 million stake in Wolfspeed

Micron also said Dec 17 it will invest $25 billion in an advanced packaging site in Marcy, New York, its first in the US for HBM, with production targeted for 2031 and about 18,000 jobs including 3,000 direct hires. It signed a $600 million agreement with Wolfspeed to lease cleanroom space for a pilot line by 2028, including a $200 million equity investment. Wolfspeed rose 36.7%, the best performer in the S&P 500.

## Nvidia's $500 billion financing program finds its first test

Bloomberg reported that Anthropic is seeking about $17 billion to buy Nvidia chips, in what would be the first deal under a $500 billion partnership between Nvidia and Wall Street lenders announced earlier this year. Apollo, Blackstone and Goldman Sachs are involved in the talks, and Reuters said a final agreement could come early next year. Nvidia has said it may back up to 25% of the financing. The report eased worries about who pays for the AI build-out, a concern that deepened when cloud provider Nscale halted construction on a $45 billion Anthropic project for lack of funding.

The same day Commerce Secretary Howard Lutnick testified before the Senate banking committee about whether his department did enough to stop advanced Nvidia chips from reaching China. He said Alice Huang, the woman at the center of the smuggling probe, and her associate would be indicted soon. Nvidia closed up 11.9%; Anthropic rose about 6%. Oracle added about 7% after FERC approved, 5–0, a 17.8-mile gas pipeline for its Project Jupiter data center campus in New Mexico, a Stargate site for OpenAI with planned spending of up to $165 billion. Bloom Energy gained 12%.

## Oil, three central banks and a data split

NYMEX January WTI settled up $3.17, or 4.05%, at $81.51 a barrel and ICE February Brent rose $3.48, or 4.04%, to $89.66, the second straight 4% session after more tanker attacks in the Persian Gulf and a surprise draw in US crude inventories. The Brent-WTI spread is $8.15 and WTI has gained about 6.6% in two days.

The ECB raised its deposit rate by 25 basis points to 2.75%, its third hike of 2026, and forecast inflation averaging 3.1% in 2026 and 2027 before returning to 2% in 2029. The Bank of England surprised markets by holding Bank Rate at 4.00% on a 5–4 vote and lowering its 2027 inflation projection to about 4% from 5%. The Bank of Japan is expected to raise its policy rate to 1.5% on Dec 18, a 31-year high and the first three-hike year since 1989; markets price the move at 97–98%.

Economic data told two stories. Initial jobless claims fell to 181,000 for the week to Dec 12, matching the lowest in 57 years, while continuing claims rose to 1.683 million. November import prices jumped 0.8% on the month and 9.7% from a year earlier, the most since June 2022. Housing starts fell 7.1% to a 1.191 million pace, building permits dropped 8.2% and completions fell 12.4%, while the Philadelphia Fed index slid to 2.3 from 6.3 against a 12.0 forecast and pending home sales slipped 0.6%.

| Market | Dec 17 close | Change |
| --- | --- | --- |
| S&P 500 | 7,196.60 | +3.19% |
| Nasdaq Composite | 24,420.18 | +4.14% |
| Dow Jones | 48,973.79 | +2.21% |
| US 10-year yield | 4.99% | +9bp |
| Dollar index | 106.045 | -0.54% |
| WTI (Jan) | $81.51 | +4.05% |
| Brent (Feb) | $89.66 | +4.04% |
| Gold | ~$3,715 | +2.1% |
| Bitcoin | ~$45,850 | +4.2% |

> A 3.19% day that lifts the 10-year to 4.99% and oil by 4% is not a cheap-money rally. It is a bet that earnings can outrun the discount rate.

Friday brings the Bank of Japan decision and Governor Ueda's press conference at 15:30 Tokyo time, November CPI at 08:30, and the quarterly expiry of US equity futures and options. Micron's after-hours slide suggests the market has already paid for the AI beat; the next test is whether the BOJ's language keeps the yen above 160 and whether the 10-year stops short of 5%."""

zh_body = """12月17日，A股三大指数涨跌不一，但个股涨多跌少。上证指数收跌0.17%报3,616.04点，深证成指涨0.07%，创业板指涨0.31%报2,366.47点，全市场成交额13,604亿元，较上日缩量504亿元。当天最大的政策信号来自商务部：中美将落实吉隆坡经贸磋商联合安排进一步延期。海外方面，纽约三大股指大涨，标普500涨3.19%、纳斯达克涨4.14%，但10年期美债收益率升到4.99%，WTI原油收81.51美元、涨4.05%。

:::cardnews 2026-12-18

## 指数原地不动，钱换了方向

12月17日上证指数收跌6.10点（0.17%）报3,616.04点，盘中最高3,633.41点、最低3,612.02点；深证成指涨0.07%报10,813.23点，创业板指涨7.26点（0.31%）报2,366.47点，科创50跌0.27%报1,340.12点，北证50涨0.19%报829.26点。全市场成交额13,604亿元，其中沪市6,242.71亿元、深市7,271.46亿元、北证91亿元，较上一交易日缩量504亿元。

指数没怎么动，内部却在换仓：上涨2,726只、下跌2,615只，50只涨停、24只跌停，赚钱效应51.04%。消费电子全天强势，国光电器走出8天4板，慧为智能30CM涨停；量子科技高开高走，思特奇20CM涨停，电科网安、海能达、天奥电子涨停；人形机器人反复活跃，首开股份4连板，鸣志电器2连板。另一边，煤炭开采加工、光伏设备、汽车整车、影视院线、教育跌幅居前。

## 商务部给了“延期”，但没给日期

商务部新闻发言人黄玲12月17日在例行新闻发布会上表示，中美双方经贸团队将以两国元首重要共识为引领，继续加强沟通，尊重彼此核心利益和重大关切，落实吉隆坡经贸磋商联合安排进一步延期，为中美双方企业提供稳定预期和良好环境。现行关税休战原定2027年1月10日到期，路透社指出，该休战阻止美国对华关税升至商定的20%以上，并包含中方对稀土等关键矿产的出口管制豁免，但本次并未公布具体的延长期限与条件。

双方此前同意的各300亿美元非战略商品降税，至今仍未落地。同一天，外交部发言人郭嘉昆就中美G20期间商定的芯片合作细节回应称，中方在美国输华芯片问题上的立场是一贯、明确的；针对美国参议院通过拟禁止中国联网汽车输美至2042年的法案，郭嘉昆敦促美方停止将经贸问题政治化、武器化。商务部还宣布对3家欧盟企业在华实体开展外国补贴影响初步调查。

## 三条题材线：端侧AI、量子、机器人

消费电子是本轮最强主线。分析师郭明錤预计，OpenAI首款消费级AI硬件将于明年第二季度启动量产，2027年出货量预计为600万至700万台，目标是发布一年后达到1,000万台；开源证券认为，端侧AI硬件产业链有望放量。量子科技方面，中科院院士潘建伟表示，应尽早部署向抗量子计算的密码体系迁移，到2035年有望实现容错通用量子计算机；谷歌同日推出网络安全模型Gemini Titanium，带动A股网络安全概念反弹。

机器人方面，Counterpoint Research数据显示，2026年第三季度全球人形机器人出货量超过1.6万台，全年有望超过3.8万台，服务场景贡献主要新增销量，物流、消费电子与汽车供应链预计在2027年上半年迎来更明显增长。A股中，北特科技涨停并创历史新高，广和通、金杨精密20CM涨停，正海磁材涨超10%。

## 消费税后移：地方政府的收入逻辑变了

财政部、海关总署、税务总局12月14日发布公告，自2027年1月1日起，小汽车、摩托车、游艇、贵重首饰及珠宝玉石由生产或进口环节后移至零售环节征收消费税，烟花爆竹由生产环节调整为生产与批发双环节。财新专栏作者周君芝测算，本次改革税率基本不变，按5%的“零售价—出厂价”价差静态测算增税约55亿至70亿元，占消费税总收入的0.3%至0.4%，实际落地可能更低。真正的看点是税源随消费地向地方转移，以及央地关系改革。

## 能化期货涨停与人民币收升

受霍尔木兹海峡局势影响，12月17日国内商品期货能化板块集体上涨：PTA、瓶片、短纤、对二甲苯、甲醇、聚乙烯、纯苯、乙二醇主力合约封涨停，涨幅在5.98%至6.03%之间；液化气涨近9%，原油涨超8%，燃料油涨超7%，苯乙烯涨超6%。新华社报道，伊朗革命卫队12月16日宣布4艘“违规”油轮在霍尔木兹海峡东部和西部海域爆炸并起火。国际市场上，WTI 1月合约收81.51美元（+4.05%），布伦特2月合约收89.66美元（+4.04%）。

人民币方面，12月17日对美元中间价报6.7087，较前一交易日调降26个基点，但仍较市场预测偏强154个基点；在岸人民币16:30收盘报6.7123，较上一交易日上涨25个基点，夜盘收报6.7130。同日美元指数下跌0.54%收于106.045，美元兑日元报161.45。

| 指标 | 12月17日收盘 | 涨跌幅 |
| --- | --- | --- |
| 上证指数 | 3,616.04 | -0.17% |
| 深证成指 | 10,813.23 | +0.07% |
| 创业板指 | 2,366.47 | +0.31% |
| 科创50 | 1,340.12 | -0.27% |
| 北证50 | 829.26 | +0.19% |
| 人民币中间价 | 6.7087 | -26基点 |
| 布伦特原油（2月） | 89.66美元 | +4.04% |
| WTI原油（1月） | 81.51美元 | +4.05% |

## 电力负荷与债券市场开放

国家发展改革委12月17日表示，受寒潮影响，12月15日至16日全国用电负荷连续创下冬季历史新高，最高达到14.64亿千瓦，较上个冬季极值提高3,100万千瓦。在AI算力扩张的讨论中，行业人士认为中国是“电在等算”，电力供应相对充裕，瓶颈在AI芯片产能。

同一天，中国金融债券面向全球投资者直投发行的首单业务在上海落地。发行人为中国农业发展银行，通过外汇交易中心债券发行系统直接面向境内外投资者发行2只共50亿元金融债（2年期30亿元、5年期20亿元）。共有41家境内外机构参与认购，其中来自新加坡、中国香港、中国澳门的13家境外机构认购占比超过20%；直投招标投标倍数达6.21倍，2年期利率1.3%、5年期1.3834%。

> 休战延期、消费电子涨停、人民币收升，三件事在同一天出现，但真正决定12月方向的，是1月10日那张到期的关税清单和22日的LPR。

12月18日关注三件事：日本央行是否加息至1.5%以及植田总裁的记者会、11月日本全国CPI，以及12月22日公布的新一期LPR。国内方面，11月16—24岁青年失业率降至16.7%（连续三个月下降）、全国城镇调查失业率5.1%的就业结构，仍是判断内需修复力度的核心变量。"""

ja_body = """12月17日の東京市場は、米中半導体協力の観測と米半導体株の急伸を受け、日経平均が前日比1,732円85銭（2.99%）高の5万9,765円96銭と高値引けした。TOPIXは1.80%高の3,815.97、キオクシアホールディングスは10.72%高、アドバンテストは8.24%高、ソフトバンクグループは11.23%高だった。同じ日の東京外国為替市場で円は5日続落して162円16〜17銭、新発10年物国債利回りは2.655%へ上昇した。18日昼に日銀が政策金利を1.5%へ引き上げる見通しで、午前8時30分には11月の全国消費者物価指数が発表される。

:::cardnews 2026-12-18

## 1,732円高の中身は半導体と装置株だった

17日の日経平均は始値5万8,525円82銭からほぼ一方的に上昇し、高値引けとなった。日経225採用の225銘柄では値上がり165、値下がり58、変わらず2。プライムは値上がり917、値下がり580だった。上昇を引っ張ったのはキオクシア（+10.72%、9,690円）、アドバンテスト（+8.24%、2万7,905円）、東京エレクトロン（+5.88%、8,593円）、KOKUSAI ELECTRIC（+7.34%）、SCREENホールディングス（+6.56%）、SUMCO（+7.11%）などの半導体関連だった。

米国では前日16日のフィラデルフィア半導体指数（SOX）が5.99%上昇し、全30銘柄が上昇。サンディスク+11.87%、シーゲート+11.14%、ウエスタンデジタル+11.06%と記憶装置が先行し、AMD+9.30%、ARM+9.17%、クアルコム+7.69%、マイクロン+7.87%が続いた。マイクロンがアップルと85億ドル規模の米国産メモリー供給契約を結んだこと、米中首脳が半導体協力で合意したとの観測が材料視された。17日の米国ではSOXがさらに8.64%上昇し、NVIDIAは一時12%高となった。

## 日銀は18日、1.5%へ — 焦点は「その次」

日銀は17日から2日間の日程で金融政策決定会合を開き、18日に政策金利を1.25%から1.5%へ引き上げる見通しだ。9人の政策委員の賛成多数で決まる見込みで、実現すれば1995年4月以来約31年ぶりの高さ、年3回の利上げは1989年以来37年ぶりとなる。ロイターが調べたエコノミスト70人全員が利上げを予想し、市場の織り込みも97〜98%。植田総裁の記者会見は15時30分から予定されている。

利上げ後も日米の政策金利差は2.75%ポイント残り、FRBが12月9日に利上げする前と同じ幅になる。10月の消費者物価上昇率2.3%に対して政策金利1.5%は実質マイナスで、円を持つインセンティブは弱いままだ。焦点は会見で次の利上げ時期をどう示すかで、3月までの1.75%への追加利上げを予想する声が多い。利上げ自体は織り込まれており、タカ派的な示唆がなければ円は再び7月の安値163円99銭を試す可能性がある。

## 円162円、長期金利2.655%、弱めの20年入札

17日の東京外国為替市場で円は5日続落し、17時時点で前日同時点比7〜8銭円安の1ドル=162円16〜17銭。朝方には162円29銭と7月末以来の円安水準をつけ、取引中の安値は162円01銭だった。ユーロ円は173円17〜20銭。米長期金利の先高観と日米金利差を背景にした円売りが続く一方、政府・日銀による為替介入への警戒が上値を抑えた。

国内債券市場では新発10年物国債の利回りが前日比0.095%高い2.655%と1週間ぶりの高さになった。長期国債先物の中心限月（2027年3月物）は79銭安の127円38銭。財務省が実施した20年債入札が「弱め」の結果と受け止められ、金利先高感が意識された。日米の株高と原油高も債券売りを促した。ニューヨークでは10年債利回りが4.99%へ上昇し、2年債は4.81%、30年債は5.37〜5.38%だった。ドル指数は0.54%安の106.045に下落した。

## マイクロン好決算でも時間外4〜5%安

マイクロンは17日（米国時間）の取引終了後に2027会計年度第1四半期決算を発表した。売上高は636億1,000万ドル（前年同期比366%増）、調整後EPSは39.93ドル、GAAP EPSは41.19ドル、営業利益率は82.9%、調整後粗利率は87.0%だった。第2四半期の見通しは売上高680億ドル±15億ドル、調整後EPS 42.50〜44.50ドルで市場予想を上回ったが、株価は通常取引の7.6%高を返上し、時間外で4〜5%下落した。

決算説明では、2027年暦年のHBMが価格・数量とも確定して売り切れたこと、業界のHBM市場が2027年に約2,000億ドルへ3倍になるとの見方、データセンターSSD売上が約130億ドル（前四半期比約30%増）、残存履行義務が約1,720億ドルであることが示された。DRAM価格は前四半期比約10%、NANDは20%台前半上昇した。会社は自社株買い枠を360億ドル追加し、12月9日以降に約190億ドルを取得したと説明した。同日、マイクロンはニューヨーク州マーシーに250億ドルのHBM先端パッケージ施設を建設すると発表し、ウルフスピードと6億ドル（うち2億ドル出資）の戦略提携を結んだ。ウルフスピードは36.7%高となった。

## NVIDIAの80兆円融資支援とアンソロピック

日経新聞によると、NVIDIAとウォール街による5,000億ドル（約80兆円）規模のAI半導体購入向け融資で、アンソロピック向けが初案件として浮上した。同社はNVIDIA製チップの購入に向けて約170億ドルの調達を金融機関と協議しており、アポロ・グローバル・マネジメント、ブラックストーン、ゴールドマン・サックスが参加しているという。ロイターは年明けに最終合意に達する見通しと報じた。この報道で17日のNVIDIAは一時前日比12%高、アンソロピックは6%高となった。

同じ日、ラトニック米商務長官は上院銀行委員会の公聴会で、NVIDIAの対中密輸疑惑の中心人物とされるアリス・ホァン氏らが近く起訴されると述べた。オラクルは、ニューメキシコ州のAIデータセンター用ガスパイプラインが連邦エネルギー規制委員会（FERC）で5対0の承認を受けたことを受け約7%上昇した。

## 税制大綱と金利上昇の影

与党の2027年度税制改正大綱では、EVやHVなど電動車に対する新たな自動車税が重量別に年2.7万〜8.7万円とする大枠が固まり、基本方針は18日に決定する。ガソリン税の縮小に伴う税収減を補う狙いだ。日経新聞によれば、2026年度の国の税収は90兆円を超え過去最高となる見込みで、東京都の法人事業税からは約4,800億円を地方に配分する方針が決着した。

企業では、三菱UFJが中小企業向けAI経営支援サービスを始め、3年で10万口座の獲得を目指すと発表した。一方、金利上昇の影響で中古マンション売買のツクルバが新卒内定33人に解約を打診するなど、金利敏感セクターには影が落ちている。

| 指標 | 12月17日 | 前日比 |
| --- | --- | --- |
| 日経平均 | 59,765.96 | +2.99% |
| TOPIX | 3,815.97 | +1.80% |
| ドル円（東京17時） | 162.16 | +7銭 |
| 日本10年債 | 2.655% | +0.095% |
| WTI（1月物） | 81.51ドル | +4.05% |
| ブレント（2月物） | 89.66ドル | +4.04% |
| 米ナスダック | 24,420.18 | +4.14% |

> 利上げはもう決まった話だ。18日に相場が知りたいのは「次の一手」で、円が162円のままか、160円を割るかを分けるのもその一言だ。

18日の東京は、午前8時30分の11月全国CPI（予想は総合・生鮮食品除くコアとも前年比2.6%）、昼ごろの日銀決定（1.5%）、15時30分の植田総裁会見という順に材料が並ぶ。円は東京17時で162円16〜17銭、長期金利は2.655%、原油は2日連続の4%高となっており、利上げだけで円高に振れる余地は小さい。次の値段を決めるのは、決定文と会見の言葉だ。"""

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
    "Chips lift the S&P 3.19% and Micron beats, then slips — Industry Daily 12 for Dec 18",
    "The S&P 500 rose for a second day and Nvidia jumped 11.9%, but the 10-year yield climbed to 4.99% and oil rose 4% after more Gulf tanker attacks. Micron reported record revenue and a $68 billion guide, then fell 4-5% after hours. The Bank of Japan decides Friday.",
    [
      "The S&P 500 rose 222.52 points (3.19%) to 7,196.60 on Dec 17, the Nasdaq Composite gained 4.14% to 24,420.18 and the Dow 2.21% to 48,973.79. Nvidia rose 11.9%, AMD more than 11% and the Philadelphia Semiconductor Index 8.64%; the 10-year Treasury yield climbed about 9 basis points to 4.99% and the dollar index fell 0.54% to 106.045.",
      "Micron reported fiscal first-quarter revenue of $63.61 billion, up 366% from a year earlier, and adjusted EPS of $39.93, and guided the second quarter to $68.0 billion plus or minus $1.5 billion. The stock fell 4-5% in extended trading. WTI settled 4.05% higher at $81.51 and Brent 4.04% at $89.66.",
      "The ECB raised its deposit rate to 2.75%, the Bank of England held at 4% in a 5-4 vote and the Bank of Japan is expected to move to 1.5% on Dec 18. China's commerce ministry said the US-China trade truce will be extended again ahead of its Jan 10 expiry."
    ],
    ["S&P 500", "Treasury yields", "Micron", "HBM", "AI capex", "dollar", "oil", "ECB", "BOE", "US-China trade"],
    "Insight Brief Editorial", "Markets & Industry", en_body,
    [
      {"name": "AP — S&P 500 soars 3.2%, and the Dow jumps more than 1,000 points after AI stocks keep rallying", "url": "https://apnews.com/article/stocks-markets-ai-oil-rates-6594b5c3c6efd1493441d36fc1199bab", "note": "S&P 500 +3.19% to 7,196.60, Dow +1,057.37 to 48,973.79, Nasdaq +971.68 to 24,420.18, Nvidia +11.9%"},
      {"name": "CNBC — Dow pops 1,000 points, Nasdaq gains 4% as tech sector leads market rebound", "url": "https://www.cnbc.com/2026/12/16/stock-market-today-live-updates.html", "note": "Nvidia and AMD up more than 11%; Wells Fargo cuts Micron to equal weight, target $860 from $1,400; Anthropic up 4% for a fifth day"},
      {"name": "MarketWatch — U.S. Stocks Surge as AI Optimism Rekindles", "url": "https://www.marketwatch.com/story/u-s-stocks-surge-as-ai-optimism-rekindles-e73e6852", "note": "Dow +2.21%, S&P 500 +3.19%, Nasdaq +4.14%"},
      {"name": "CNBC — Treasury yields rise for a second day as stocks recover and oil climbs", "url": "https://www.cnbc.com/2026/12/17/treasury-yields-bonds-fed.html", "note": "10-year 4.995%, 2-year 4.817%, 30-year 5.38%; import prices +0.8% m/m, +9.7% y/y; Philly Fed 2.3; WTI $81.51, Brent $89.66"},
      {"name": "Micron — Reports Record Results for the First Quarter of Fiscal 2027", "url": "https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/default.aspx", "note": "Revenue $63.61bn, GAAP EPS $41.19, non-GAAP EPS $39.93, operating margin 82.9%, FQ2 guide $68.0bn ±$1.5bn, EPS $43.50 ±$1.00"},
      {"name": "StockAnalysis — Micron revenue grows 366% to $63.6B and guides to $68B, shares fall after hours", "url": "https://stockanalysis.com/news/mu-q1-fy2027-earnings-beat/", "note": "After-hours -4.3%, regular +7.6%; DRAM +10% q/q, NAND low 20s; data center SSD ~$13bn; RPO ~$172bn; buyback +$36bn; ~$19bn bought since Dec 9"},
      {"name": "Reuters (Investing.com) — Micron forecasts second-quarter revenue above estimates", "url": "https://www.investing.com/news/stock-market-news/micron-forecasts-secondquarter-revenue-above-estimates-on-steady-memory-chip-demand-5093496", "note": "FQ2 guide $68bn ±$1.5bn vs $67.64bn consensus, EPS $42.50-$44.50; shares down about 5% in extended trading"},
      {"name": "Micron — Micron to invest $25 billion in Marcy, New York", "url": "https://www.micron.com/about/press/news/micron-to-invest-25-billion-in-marcy-new-york-for-its-first-us-advanced-packaging-site-for-high-bandwidth-memory", "note": "$25bn HBM advanced packaging, production 2031, ~18,000 jobs, Wolfspeed deal $600m incl. $200m equity"},
      {"name": "Wolfspeed — Micron and Wolfspeed Announce $600 Million Strategic Collaboration", "url": "https://investor.wolfspeed.com/news/news-details/2026/Micron-and-Wolfspeed-Announce-600-Million-Strategic-Collaboration/default.aspx", "note": "Cleanroom lease and pilot line by 2028, $200m equity at 20% premium, target close Dec 18"},
      {"name": "日経新聞 — NVIDIAの80兆円融資支援が再始動 初案件はアンソロピックと協議", "url": "https://www.nikkei.com/article/DGXZQOGN175Q40X11C26A2000000/", "note": "$500bn ($80tn) financing partnership, Anthropic in talks for ~$17bn, Nvidia +12% intraday, Anthropic +6%"},
      {"name": "TipRanks — Oracle Stock Just Got a Win After U.S. Regulators Clear Gas Pipeline for $165 Billion OpenAI Campus", "url": "https://www.tipranks.com/news/oracle-stock-orcl-just-got-a-win-after-u-s-regulators-clear-gas-pipeline-for-165-billion-openai-campus", "note": "FERC 5-0 approval of 17.8-mile pipeline for Project Jupiter; Bloom Energy +12.1%; Oracle +6-7%"},
      {"name": "CNBC — European Central Bank follows Fed with rate hike after surprise UK hold", "url": "https://www.cnbc.com/2026/12/17/boe-ecb-fed-interest-rates.html", "note": "ECB deposit rate 2.75% (+25bp), inflation 3.1% in 2026 and 2027, 2.0% in 2029; BOE holds at 4% on 5-4 vote"},
      {"name": "Bank of England — Monetary Policy Summary and minutes, December 2026", "url": "https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy-summary-and-minutes/2026/monetary-policy-summary-and-minutes-december-2026", "note": "5-4 hold at 4%; 2027 inflation peak lowered to around 4%; a February hike is possible"},
      {"name": "日本経済新聞 — 日銀決定会合、金利1.5%に引き上げへ 年3回利上げは37年ぶり", "url": "https://www.nikkei.com/article/DGXZQOUB16A830W6A211C2000000/", "note": "BOJ expected to raise to 1.5% on Dec 18, 31-year high, third hike of 2026, majority of nine members"},
      {"name": "Bloomberg via Investing.com — Anthropic in talks to raise $17 billion to buy Nvidia chips", "url": "https://jp.investing.com/news/stock-market-news/article-1792617", "note": "$17bn (about 2.72 trillion yen) financing talks; Apollo, Blackstone and Goldman involved; Nvidia may backstop up to 25%; Reuters sees a final deal early next year"},
      {"name": "US Census Bureau — New Residential Construction, November 2026", "url": "https://www.census.gov/construction/nrc/current/index.html", "note": "Housing starts 1.191m (-7.1%), permits 1.191m (-8.2%), completions 1.109m (-12.4%)"},
      {"name": "US Department of Labor — Unemployment Insurance Weekly Claims", "url": "https://www.dol.gov/ui/data.pdf", "note": "Initial claims 181,000 (week to Dec 12), 4-week average 187,000, continuing claims 1.683m"},
      {"name": "Reuters via The Edge Malaysia — US yields rise as risk appetite improves", "url": "https://theedgemalaysia.com/node/830243", "note": "2-year 4.785-4.81%, 10-year 4.967-4.99%; Hammack and Goolsbee comments; claims at 57-year low"},
      {"name": "新华社 — 商务部：中美将落实吉隆坡经贸磋商联合安排进一步延期", "url": "https://www.news.cn/20261217/f13f471895214ada9c6470901d11696d/c.html", "note": "China's commerce ministry on Dec 17 said the two sides will implement a further extension of the Kuala Lumpur arrangement"},
      {"name": "Reuters (Investing.com) — China and US will work to extend trade truce, Chinese ministry says", "url": "https://www.investing.com/news/world-news/china-and-us-will-work-to-extend-trade-truce-chinese-ministry-says-5091939", "note": "Truce expires Jan 10, caps tariffs at 20%, includes rare-earth export waivers; $30bn tariff cut not implemented"}
    ],
    {"title": "What we verified and what we could not",
     "note": "All levels are Dec 17, 2026 closes and settlements, checked at 07:15 KST on Dec 18, after the New York close (06:00 KST) and before Asian opens.\n\nVerified: S&P 500 7,196.60 (+222.52, +3.19%), Nasdaq 24,420.18 (+971.68, +4.14%), Dow 48,973.79 (+1,057.37, +2.21%), Russell 2000 2,667.86 (+2.34%), VIX 20.38 (-14.26%), Nvidia +11.9%, SOX 10,180.03 (+8.64%), 10-year Treasury 4.99% (about +9bp), 2-year 4.81%, 30-year 5.37-5.38%, dollar index 106.045 (-0.54%), EUR/USD 1.0727, USD/JPY 161.45-161.50, WTI $81.51 (+$3.17, +4.05%), Brent $89.66 (+$3.48, +4.04%), Micron FQ1 revenue $63.61bn (+366%) and non-GAAP EPS $39.93, FQ2 guide $68.0bn ±$1.5bn, ECB deposit rate 2.75%, BOE hold at 4.00% (5-4), jobless claims 181,000, import prices +0.8% m/m / +9.7% y/y, housing starts 1.191m (-7.1%), Philly Fed 2.3, gold about $3,715 (+2.1%), bitcoin about $45,850 (+4.2%).\n\nNot verified: (1) the exact Micron after-hours close — reports ranged from -4.3% to -5%, so the text says 4-5%; (2) the Bank of Japan decision and Governor Ueda's press conference, and Japan's November CPI due at 08:30 JST (only the 2.6% consensus is known); (3) the exact terms and length of the US-China truce extension; (4) whether the FERC pipeline approval's remaining New Mexico air permit is granted; (5) how much of the $500bn Nvidia financing partnership will be drawn; (6) the final date of the Alice Huang indictment; (7) 2027 US rate path beyond the Fed's December guidance. The 10-year close is reported as 4.99% by most bond and wire services and 4.97% by some Yahoo-based trackers; we use 4.99%. Foreign selling on the KOSPI was reported between 471.7bn and 483.6bn won; we use the Yonhap figure of about 483bn won."},
    "This article is for information only and is not investment advice. Figures may be revised by later official releases.", 12),
  "zh": block("zh",
    "沪指微跌0.17%与商务部延长休战，创业板涨0.31% — 12月18日产业十二选",
    "成交额缩至1.36万亿元，消费电子、量子科技与人形机器人三条题材线接力；商务部称中美将落实吉隆坡经贸磋商联合安排进一步延期，距1月10日关税休战到期不到一个月。",
    [
      "12月17日上证指数收跌0.17%报3,616.04点，深证成指涨0.07%，创业板指涨0.31%报2,366.47点，全市场成交额13,604亿元、缩量504亿元，上涨2,726只、下跌2,615只。",
      "商务部发言人黄玲12月17日表示，中美双方经贸团队将落实吉隆坡经贸磋商联合安排进一步延期；现行关税休战原定2027年1月10日到期，具体延长期限与条件未公布。同日国家统计局公布11月16—24岁青年失业率16.7%，连续三个月下降。",
      "国内能化期货集体涨停，液化气涨近9%、原油涨超8%；人民币中间价6.7087调降26个基点，在岸收6.7123；首单金融债券直投发行落地，农发行发行50亿元，境外机构认购超20%。"
    ],
    ["上证指数", "消费电子", "量子科技", "人形机器人", "中美贸易休战", "青年失业率", "消费税改革", "人民币", "能化期货", "金融债直投"],
    "Insight Brief 编辑部", "产业与政策组", zh_body,
    [
      {"name": "第一财经 — 收盘｜上证指数跌0.17% 消费电子板块走高", "url": "https://www.yicai.com/news/103495012.html", "note": "沪指3,616.04(-0.17%)，深成指10,813.23(+0.07%)，创业板指2,366.47(+0.31%)，科创综指1,536.58(+0.02%)"},
      {"name": "同花顺 — 12月17日收盘快讯", "url": "https://yuanchuang.10jqka.com.cn/20261217/c682987453.shtml", "note": "成交1.36万亿元(沪6,242亿、深7,271亿、北证91亿)，缩量3.55%；涨跌2,726:2,615；赚钱效应51.04%"},
      {"name": "中国经济网 — 收评：沪指跌0.17%创指涨0.31% 通信设备板块涨幅居前", "url": "http://finance.ce.cn/stock/gsgdbd/202612/t20261217_3333710.shtml", "note": "上证3,616.04(-0.17%)、深成10,813.23(+0.07%)、创业板2,366.47(+0.31%)"},
      {"name": "财联社 — 【每日收评】三大指数缩量震荡涨跌不一，机器人产业链持续活跃", "url": "https://www.cls.cn/detail/2564986", "note": "国光电器8天4板、慧为智能30CM涨停、首开股份4连板、思特奇20CM涨停； Counterpoint 3Q人形机器人出货超1.6万台"},
      {"name": "新华社 — 商务部：中美将落实吉隆坡经贸磋商联合安排进一步延期", "url": "https://www.news.cn/20261217/f13f471895214ada9c6470901d11696d/c.html", "note": "商务部发言人黄玲12月17日例行发布会答问"},
      {"name": "中华人民共和国商务部 — 商务部召开例行新闻发布会（2026年12月17日）", "url": "https://www.mofcom.gov.cn/xwfbzt/2026/swbzklxxwfbh2026n12y17r/index.html", "note": "关税休战进一步延期；对3家欧盟企业在华实体开展外国补贴影响初步调查"},
      {"name": "Reuters (Investing.com) — China and US will work to extend trade truce, Chinese ministry says", "url": "https://www.investing.com/news/world-news/china-and-us-will-work-to-extend-trade-truce-chinese-ministry-says-5091939", "note": "休战1月10日到期；限制对华关税不超过20%；含稀土出口管制豁免；300亿美元降税未实施"},
      {"name": "South China Morning Post — Beijing says US, China to extend trade truce as chip, rare earth disputes linger", "url": "https://www.scmp.com/economy/global-economy/article/3378449/beijing-confirms-further-extension-us-china-trade-truce", "note": "确认将进一步延长，未公布具体期限与条件"},
      {"name": "澎湃新闻 — 国家统计局：11月全国城镇不包含在校生16-24岁劳动力失业率为16.7%，连续三个月下降", "url": "https://www.thepaper.cn/newsDetail_forward_34723182", "note": "16—24岁16.7%(-0.5p)，25—29岁7.4%(+0.1p)，30—59岁3.9%；全国城镇调查失业率5.1%"},
      {"name": "财新 — 消费税改革落地 小汽车等征收环节后移至零售端", "url": "https://economy.caixin.com/2026-12-14/102515383.html", "note": "2027年1月1日起小汽车、摩托车、游艇、贵重首饰及珠宝玉石后移至零售环节；烟花爆竹生产与批发双环节"},
      {"name": "财新 — 税改进度会影响消费“温度”吗", "url": "https://opinion.caixin.com/2026-12-17/102516409.html", "note": "税率基本不变；按5%价差静态测算增税55亿—70亿元，占消费税收入0.3%—0.4%"},
      {"name": "中国新闻网 — 12月17日人民币对美元中间价报6.7087 调降26个基点", "url": "https://www.cnfin.com/kx/detail/20261217/4510240_1.html", "note": "中间价6.7087(-26bp)，在岸16:30收6.7123，夜盘6.7130"},
      {"name": "每日经济新闻 — 在岸人民币兑美元收盘报6.71230，较上一交易日上涨25个基点", "url": "https://www.nbd.com.cn/articles/2026-12-17/4680931.html", "note": "在岸收6.7123(+25基点)"},
      {"name": "澎湃新闻 — 澎湃快讯 2026-12-17（能化期货、美元指数、国际油价）", "url": "https://www.thepaper.cn/expressNews/2026-12-17?channel=shishi", "note": "PTA、瓶片、短纤、PX、甲醇、聚乙烯、纯苯、乙二醇涨停；液化气涨近9%、原油涨超8%；美元指数106.045(-0.54%)；WTI 81.51美元(+4.05%)、布伦特89.66美元(+4.04%)"},
      {"name": "财联社/界面新闻 — 国家发改委：12月15—16日全国用电负荷连创冬季历史新高", "url": "https://www.thepaper.cn/channel_25951", "note": "最高14.64亿千瓦，较上个冬季极值提高3,100万千瓦"},
      {"name": "澎湃新闻 — 首单业务落地！中国金融债券直接面向全球投资者发行", "url": "https://www.thepaper.cn/newsDetail_forward_34723374", "note": "农发行2只共50亿元金融债（2年30亿元、5年20亿元）；41家境内外机构；13家境外机构认购占比超20%；投标倍数6.21倍；2年1.3%、5年1.3834%"},
      {"name": "国家统计局 — 2026年11月份分年龄组失业率数据", "url": "https://www.cnfin.com/kx/detail/20261217/4510490_1.html", "note": "全国城镇调查失业率5.1%；16-24岁16.7%、25-29岁7.4%、30-59岁3.9%"},
      {"name": "中国证券报 — 创业板指收涨0.31% 消费电子、量子科技板块领涨", "url": "https://www.cs.com.cn/gppd/gsyj/2026/12/17/detail_2026121710059971.html", "note": "全市场成交13,604亿元、缩量504亿元，超2,700只个股上涨"},
      {"name": "国新办/澎湃 — 人民银行新闻发言人李克歆谈2027年货币政策", "url": "https://www.thepaper.cn/newsDetail_forward_34723374", "note": "重点支持科技创新、“六张网”建设、民营小微企业、服务消费等方向"},
      {"name": "中央经济工作会议 — 突出扩内需稳就业 实施积极有为的宏观政策（财新）", "url": "https://economy.caixin.com/2026-12-10/102514159.html", "note": "2027年重点任务；前三季度GDP同比+4.6%"}
    ],
    {"title": "已核实与未能核实",
     "note": "所有数据为2026年12月17日收盘与结算价，于12月18日07:15（韩国时间）核对，此时亚洲尚未开盘、纽约已于06:00收盘。\n\n已核实：上证指数3,616.04(-0.17%)、深证成指10,813.23(+0.07%)、创业板指2,366.47(+0.31%)、科创50 1,340.12(-0.27%)、北证50 829.26(+0.19%)；成交额13,604亿元、缩量504亿元；涨跌2,726:2,615；人民币中间价6.7087(-26基点)、在岸6.7123(+25基点)；布伦特89.66美元(+4.04%)、WTI 81.51美元(+4.05%)；美元指数106.045(-0.54%)；11月16—24岁(不含在校生)失业率16.7%、25—29岁7.4%、30—59岁3.9%、全国城镇调查失业率5.1%；商务部关于吉隆坡经贸磋商联合安排进一步延期的表态；消费税5个品目征收环节后移自2027年1月1日起实施；农发行50亿元金融债直投发行。\n\n未能核实：① 中美关税休战延长的具体期限与条件（1月10日到期）；② 各300亿美元非战略商品降税的实施时间；③ 12月22日LPR调整与否（截至发稿未有报价）；④ 美国参议院禁止中国联网汽车法案的最终生效情况；⑤ 3家欧盟企业在华实体外国补贴初步调查的结论；⑥ 国新办招待会中人民银行提出的明年降息降准空间（发言人未作预测）；⑦ 产业链公司对郭明錤预测（OpenAI消费级AI硬件2027年600万—700万台）的官方确认。部分指数收盘点位在不同数据商间存在小数点后差异，本文采用交易所与第一财经、同花顺口径。"},
    "本文仅供信息参考，不构成投资建议。数据可能因后续官方发布而修正。", 11),
  "ja": block("ja",
    "日経平均1,732円高、キオクシア10.72%高 — 12月18日 産業12選",
    "米中半導体協力の観測でAI・半導体が全面高。18日は日銀1.5%と11月CPI、午後には植田総裁会見。マイクロンは好決算でも時間外で4〜5%安、原油は2日連続4%高。",
    [
      "12月17日の日経平均は1,732円85銭（2.99%）高の5万9,765円96銭と高値引け。TOPIXは1.80%高の3,815.97、キオクシアホールディングスは10.72%高、アドバンテストは8.24%高だった。",
      "日銀は18日に政策金利を1.25%から1.5%へ引き上げる見通しで、1995年以来約31年ぶりの高さ、年3回の利上げは1989年以来37年ぶり。円は東京17時で162円16〜17銭、新発10年債は2.655%、20年債入札は弱めだった。",
      "マイクロンは2027年度第1四半期の売上高636億1,000万ドル（前年同期比366%増）、営業利益率82.9%を発表したが、株価は時間外で4〜5%下落。WTIは81.51ドル（+4.05%）、ブレントは89.66ドル（+4.04%）に上昇した。"
    ],
    ["日経平均", "半導体", "日銀", "円相場", "長期金利", "マイクロン", "NVIDIA", "EV新税", "三菱UFJ", "原油"],
    "Insight Brief 編集部", "産業・政策チーム", ja_body,
    [
      {"name": "日本経済新聞 — 日経平均大引け 3日ぶり反発 1732円高の5万9765円", "url": "https://www.nikkei.com/article/DGXZQOFL175GC0X11C26A2000000/", "note": "5万9,765円96銭(+1,732.85, +2.99%)、高値引け、TOPIX 3,815.97(+67.63, +1.80%)"},
      {"name": "Kabutowire — 米中半導体協力の観測で半導体株に買い、アドバンテスト8.24%高・キオクシア10.72%高", "url": "https://kabutowire.com/ja/news/tokyo-market-2026-12-17", "note": "キオクシア+10.72%、アドバンテスト+8.24%、東京エレクトロン+5.88%、KOKUSAI+7.34%、SCREEN+6.56%、プライム917上昇・580下落"},
      {"name": "日本経済新聞 — 日銀決定会合、金利1.5%に引き上げへ 年3回利上げは37年ぶり", "url": "https://www.nikkei.com/article/DGXZQOUB16A830W6A211C2000000/", "note": "0.25%引き上げ1.5%へ、9人多数決、1995年以来31年ぶり、年3回は1989年以来"},
      {"name": "時事通信 — 日銀、1.5％に利上げへ 年3回は37年ぶり", "url": "https://www.jiji.com/jc/article?g=eco&k=2026121700853", "note": "6月・9月に続く利上げ、円安・AI需要による物価上振れを抑制"},
      {"name": "日本経済新聞 — 外為17時 円相場、5日続落 162円台前半", "url": "https://www.nikkei.com/article/DGXZQOFL175YJ0X11C26A2000000/", "note": "東京17時162円16〜19銭、朝方162円29銭(7月末以来)、取引中安値162円01銭、ユーロ円173円17〜20銭"},
      {"name": "日本経済新聞 — 債券15時 長期金利、2.655%に上昇 日米株高と「弱め」20年入札で", "url": "https://www.nikkei.com/article/DGXZQOFL175GY0X11C26A2000000/", "note": "新発10年物2.655%(+0.095〜0.100%)、先物127円38銭(-79銭)、20年債入札が弱め"},
      {"name": "日本経済新聞 — NY債券、長期債続落 10年債利回り4.99%", "url": "https://www.nikkei.com/nkd/company/article/?n_cid=SNSBS002&scode=7593", "note": "米10年債利回り4.99%(+0.09%)、米株高とインフレ警戒"},
      {"name": "日本経済新聞 — NVIDIAの80兆円融資支援が再始動 初案件はアンソロピックと協議", "url": "https://www.nikkei.com/article/DGXZQOGN175Q40X11C26A2000000/", "note": "5,000億ドル(約80兆円)規模の融資支援、アンソロピック約170億ドル調達協議、NVIDIA一時12%高・アンソロピック6%高"},
      {"name": "Investing.com — アンソロピック、NVIDIA製チップ購入に向け2.7兆円の調達協議中", "url": "https://jp.investing.com/news/stock-market-news/article-1792617", "note": "170億ドル調達、アポロ・ブラックストーン・ゴールドマン参加、NVIDIAが最大25%の保証オプション"},
      {"name": "Micron — Reports Record Results for the First Quarter of Fiscal 2027", "url": "https://investors.micron.com/news/press-release/2026/Micron-Technology-Inc--Reports-Record-Results-for-the-First-Quarter-of-Fiscal-2027/default.aspx", "note": "売上636.13億ドル、GAAP EPS 41.19ドル・調整後39.93ドル、営業利益率82.9%、2Q見通し680億ドル±15億ドル・EPS 43.50±1.00ドル"},
      {"name": "StockAnalysis — Micron revenue grows 366% to $63.6B and guides to $68B, shares fall after hours", "url": "https://stockanalysis.com/news/mu-q1-fy2027-earnings-beat/", "note": "時間外4.3%安・通常取引7.6%高、DRAM前四半期比約10%上昇、NAND20%台前半、データセンターSSD約130億ドル、残存履行義務約1,720億ドル、自社株買い枠360億ドル追加"},
      {"name": "Micron — Micron to invest $25 billion in Marcy, New York", "url": "https://www.micron.com/about/press/news/micron-to-invest-25-billion-in-marcy-new-york-for-its-first-us-advanced-packaging-site-for-high-bandwidth-memory", "note": "マーシーに250億ドルHBM先端パッケージ、2031年生産、約1万8,000人(直接3,000人)、ウルフスピードと6億ドル提携"},
      {"name": "日本経済新聞 — 与党税制改正大綱、EV新税 年2.7万〜8.7万円 18日決定へ", "url": "https://www.nikkei.com/news/category/economy/", "note": "重量別の新たな自動車税、EV・HV対象、2027年度税制改正大綱"},
      {"name": "日本経済新聞 — 26年度税収、過去最高の90兆円超見込み", "url": "https://www.nikkei.com/news/category/economy/", "note": "所得税などが伸びる、税の偏在是正で東京都の法人事業税から4,800億円を地方配分"},
      {"name": "日本経済新聞 — 三菱UFJが中小向け金融サービス AIで経営支援「3年で10万口座」", "url": "https://www.nikkei.com/news/category/economy/", "note": "中小企業向けAI経営支援サービス"},
      {"name": "日本経済新聞 — 日本郵政とトランスコスモスが資本業務提携、顧客対応にAI活用", "url": "https://www.nikkei.com/news/category/economy/", "note": "顧客対応へのAI活用"},
      {"name": "日本経済新聞 — 日銀、7度目利上げで資金調達に影響は？ 政策金利は31年ぶり水準", "url": "https://www.nikkei.com/news/category/economy/", "note": "利上げ7回目、資金調達への影響を解説"},
      {"name": "Newsquawk — CRUDE WRAP: WTI (G7) settles USD 2.97 higher at USD 80.91/bbl; Brent (G7) settles USD 3.48 higher at USD 89.66/bbl", "url": "https://www.newsquawk.com/headlines/crude-wrap-wti-g7-settles-usd-297-higher-at-usd-8091bbl-brent-g7-settles-usd-348-higher-at-usd-8966bbl", "note": "WTI/Brent取引レンジ(78.14-81.43、86.45-89.74)、ホルムズ情勢"},
      {"name": "DTN — Oil Jumps 4%, Rallying 2nd Day in Row on Gulf Attacks", "url": "https://www.dtnpf.com/agriculture/web/ag/news/world-policy/article/2026/12/17/oil-jumps-4-rallying-2nd-day-row", "note": "WTI1月物81.51ドル(+3.17、4.05%)、ブレント2月物89.66ドル(+3.48、4.04%)、取引中高値82.05ドル"},
      {"name": "日本経済新聞 — 米ナスダック総合4%高 AI悲観が巻き戻し、NVIDIA12%高", "url": "https://www.nikkei.com/", "note": "ナスダック+4.14%、NVIDIA一時+12%、ダウ+1,057ドル、オラクル+7%"},
      {"name": "日本経済新聞 — 日経平均先物、大取の夜間取引で上昇 1250円高の6万1150円", "url": "https://www.nikkei.com/", "note": "12月18日6:00時点の夜間取引、前日比+1,250円"},
      {"name": "日本経済新聞 — 欧州のEV優遇、日本と韓国の部品も認めず 理事会案でフランス強硬", "url": "https://www.nikkei.com/", "note": "EU理事会で18日に再協議"},
      {"name": "InvestingLive — 日銀、金曜日に1.5%への利上げ予想も、円安は続く可能性", "url": "https://www.bifu.co/ja-JP/news/detail/boj-expected-to-hike-to-1-5-on-friday-but-yen-s-slide-may-persist", "note": "ロイター調査70人全員が利上げ予想、織り込み97〜98%、7月安値163.99円"},
      {"name": "Mace News — Preview: Forecasters See Japan CPI Continuing to Heat Up in November Report", "url": "https://macenews.com/preview-forecasters-see-japan-cpi-continuing-to-heat-up-in-november-report/", "note": "11月CPI予想：総合2.6%、コア2.6%、コアコア2.1%、前月2.3%/2.2%"},
      {"name": "時事通信 — 〔金利・債券市況〕先物、反落＝現物も売られる（17日）", "url": "https://sp.m.jiji.com/article/show/3934123", "note": "長期国債先物2027年3月物127円38銭、新発10年債2.655%"}
    ],
    {"title": "確認したこと・確認できなかったこと",
     "note": "水準はすべて2026年12月17日の終値・清算値で、12月18日07:15（韓国時間）に確認した。アジアは寄り前、ニューヨークは06:00に取引を終えている。\n\n確認したこと：日経平均5万9,765円96銭（+1,732円85銭、+2.99%）、TOPIX 3,815.97（+67.63、+1.80%）、キオクシア+10.72%、アドバンテスト+8.24%、ソフトバンクG+11.23%、東京エレクトロン+5.88%、ドル円162円16〜17銭（東京17時、朝方162円29銭）、新発10年債2.655%、先物127円38銭、米10年債4.99%、ドル指数106.045（-0.54%）、WTI 81.51ドル（+4.05%）、ブレント89.66ドル（+4.04%）、米S&P500 7,196.60（+3.19%）、ナスダック24,420.18（+4.14%）、マイクロン1Q売上636億1,000万ドル・営業利益率82.9%・2Q見通し680億ドル、日銀1.5%への織り込み97〜98%、EUのEV優遇における日本・韓国部品除外案（理事会で18日再協議）、EV新税年2.7万〜8.7万円の大枠。\n\n確認できなかったこと：① 18日の日銀決定と植田総裁会見の内容、② 18日8:30発表の11月全国CPIの実数（予想2.6%のみ確認）、③ マイクロンの時間外終値の正確な下落率（報道で4.3〜5%と幅があり「4〜5%」と表記）、④ 米中関税休戦の延長期間・条件、⑤ Nvidiaの5,000億ドル融資提携の実行額とアンソロピック向け契約の最終条件、⑥ 税制改正大綱の最終決定内容（18日決定予定）、⑦ 12月17日のドバイ原油の公示価格。日経平均の終値は5万9,765円96銭（日経）と5万9,765円74銭（株探集計）で小数差があり、日経の値を採用した。日経のアンソロピック向け融資は当初「170億ドル」と報道され、金額はブルームバーグ引用の「約170億ドル」で表記した。"},
    "この記事は情報提供を目的としたものであり、投資勧誘ではありません。数値はその後の公式発表で訂正されることがあります。", 11),
}

out = {
  "lang": "en,zh,ja",
  "generatedAt": "2026-12-18T07:15:00+09:00",
  "note": data["note"],
}
for L in ("en", "zh", "ja"):
    out[L] = data[L]

path = os.path.join(ROOT, "_i18n_1218.json")
json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ok", path)
import re
for L in ("en", "zh", "ja"):
    b = data[L]
    han = len(re.findall(r"[가-힣]", json.dumps(b, ensure_ascii=False)))
    print(L, "body", len(b["body"]), "marker", ":::cardnews 2026-12-18" in b["body"],
          "h2", b["body"].count("\n## "), "table", b["body"].count("| --- |"),
          "quote", b["body"].count("\n> "), "hangul", han)
