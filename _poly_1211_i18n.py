# -*- coding: utf-8 -*-
"""신규 기사 1편(en/zh/ja) 직접 원고 — 2026-12-11 폴리실리콘 MIP."""
import json, os

AID = "polysilicon-mip-21-dollars-20261211"
IMG = f"assets/img/articles/{AID}.jpg"

EN_BODY = f"""Lower the price and the duty rises. From 12:01 a.m. Eastern on 4 December 2026, polysilicon, ingots, wafers, solar cells and modules entering the United States face a minimum import price (MIP). That is the substance of Proclamation 11052, signed by President Donald Trump on 6 August and published at 91 FR 51975 on 11 August. US Customs and Border Protection set out the mechanics on 3 December (CSMS #70580692): where the entered value is below the floor, the difference is collected as duty; where no certification is filed, the full floor is collected.

## Why does declaring a lower price cost more?

There are four floors: $21 per kilogram for polysilicon, $100 per kilogram for ingots and wafers, $0.22 per watt for cells and $0.38 per watt for modules. CBP's own example: 1,000 W of cells entered at $200 works out to $0.20/W, two cents under the $0.22 floor, and the duty is 0.02 multiplied by 1,000 W, or $20. Without a certification that the first US sale will be at or above the floor, the importer pays $220 on the same 1,000 W, the full floor amount. Troutman Pepper Locke runs 100 tonnes entered at $15 per kilogram: $600,000 with the paperwork, $2.1 million without it.

The floor does not care where the goods were made. Korean and Japanese product meets the same $21 and $0.38. Only the ad valorem rate differs: the proclamation caps the combined Section 232 and MFN rate at 15% for Korea, Japan, Taiwan, Switzerland, Liechtenstein and the European Union, and sets the United Kingdom at 10%. China has no such cap. The forced-labour Section 301 duties introduced in July are switched off for these goods (heading 9903.05.90), while anti-dumping and countervailing duties continue to apply.

## How many times the market price is $21?

The distance from the market is the point of the scheme. On 10 December the Shanghai Metals Market index for Chinese n-type polysilicon stood at 35.65 yuan a kilogram, around $4.7. PVinsights put PV-grade polysilicon at $4.71 on 9 December, and TrendForce put the average outside China at $17.50. Against the $5.27 world average IRENA recorded in January, $21 is four times the price. Cells at $0.058 are a quarter of the $0.22 floor, and Chinese module export prices of $0.103-0.108/W on 10 December are under a third of $0.38.

The floor is not a line that holds prices up. It converts a low price into a duty. Declare a module at $0.105 and the $0.275 gap brings the burden to 3.6 times the declared value; declare polysilicon at $4.71 and the $16.29 gap makes it 4.5 times.

## How did the four countries end up on different sides?

The proclamation's own numbers show how much of the market the United States lost. Its share of global polysilicon production capacity fell from 50% in 2005 to under 2% in 2024, and its share of wafer fabrication capacity from 37% in 1990 to 10% in 2024. China sits on the other side: a HKUST global solar supply chain report dated December 2026 counts 1.367 million tonnes of the world's 1.485 million tonnes of polysilicon output in 2025, or 92.1%, made in China, with the top five producers holding around 70%.

Korea and Japan sit in a different column. Their polysilicon is mostly for semiconductors. Japan's Tokuyama puts its global share of semiconductor-grade polysilicon at 20%, and Shin-Etsu, SUMCO and Taiwan's GlobalWafers hold more than 75% of the silicon wafer market. Korea sold $2.2 million of polysilicon and $430 million of derivatives to the United States in 2025, according to the Ministry of Trade, Industry and Energy. The derivative trade is 200 times larger.

The dates also collide. On 6 August, the day the proclamation was signed, eight Chinese polysilicon producers issued a joint anti-involution pledge in Shanghai not to sell below full cost; together they hold more than 90% of China's effective capacity. The United States put a floor under import prices while China put one under export prices. Output is already falling: the Silicon Industry Branch counted 88,100 tonnes in November, down 19.5% from October.

| Item | Value | As of |
| --- | --- | --- |
| Polysilicon minimum import price | $21 per kg | From 4 December 2026 |
| Ingot and wafer minimum import price | $100 per kg | From 4 December 2026 |
| Cell and module minimum import price | $0.22 and $0.38 per W | From 4 December 2026 |
| Additional ad valorem cap | Korea, Japan, EU, Taiwan, Switzerland 15%; UK 10%; no cap for China | From 4 December 2026 |
| China n-type polysilicon index | $4.73 (35.65 yuan) | 10 December 2026 |
| Polysilicon outside China | $17.50 per kg | 9 December 2026 |
| Chinese module export price, TOPCon 182mm | $0.103-0.108 per W | 10 December 2026 |
| US imported module median | $0.380 per W, up 43.4% since July | October 2026 |
| US-cell module median | $0.505 per W | October 2026 |
| Korean exports to the US | $2.2 million polysilicon, $430 million derivatives | 2025 |
| China's share of polysilicon output | 92.1% (1.367 of 1.485 million tonnes) | 2025 |
| US share of polysilicon capacity | 50% to under 2% | 2005 to 2024 |

![Pallets of black-framed solar modules stacked in a container yard, with a worker in a safety vest checking a clipboard beside a forklift]({IMG})

## The counter-argument: a floor does not guarantee a price

In a 8 September analysis, the Center for Strategic and International Studies said the scheme sets floors far above global prices and noted that earlier trade measures failed to revive the US polysilicon industry. The worry is that firms sheltered from price competition lose the ability to compete worldwide. The market is not fully convinced either: the US procurement platform Anza put the October median for imported modules at $0.38/W, right on the floor, yet noted that some suppliers were still quoting below it after 4 December.

The Korean share does not arrive immediately either. Industry estimates put US module inventory at 60-70GW, and US module capacity of 91GW exceeds 2027 installation demand of 42GW. Hanwha Qcells has already contracted its 2027 volumes, and OCI has sold most of its Malaysian output on long-term contracts. Many analysts expect the tariff effect to reach selling prices only between late in the second quarter and early in the third quarter of 2027.

## The numbers Korean companies should check

Hanwha Qcells makes 3.3GW each of ingots, wafers and cells in Cartersville, Georgia, and has 8.6GW of module capacity including Dalton. Third-quarter utilisation was 97.8% for ingots, 93.0% for wafers and 98.3% for cells, according to IBK Investment & Securities. Chief executive Park Seung-duk said in an August statement that the decision advances the shared goal of moving the whole supply chain, from polysilicon to finished panels, into the United States.

For importers, the number to check is the heading on the entry summary: 9903.45.43 to .46 with the price certification, 9903.45.47 to .50 without it, 9903.45.41 for the 15% cap on Korean, Japanese and other partner goods, and 9903.45.51 for companies with an approved US investment plan. Applications opened at the Commerce Department's Bureau of Industry and Security on 8 December, and construction must start by 20 January 2029. The floor can be adjusted by the Commerce Secretary, and only contracts with fixed price, fixed quantity and a limited term, signed before 6 August, qualify for the exemption. Without those three terms in the contract, the floor becomes the invoice.

### Frequently asked questions

**Q. Does the minimum import price apply to Korean modules too?**

A. Yes. The 15% cap applies only to the ad valorem duty. The floor applies regardless of origin, so a Korean module declared at $0.30 per watt carries a further $0.08 in duty.

**Q. Are contracts signed before 4 December exempt?**

A. Only contracts signed before the proclamation on 6 August 2026 with fixed price, fixed quantity and a limited term. The contract must be produced at entry, and framework agreements with open volumes or no end date do not qualify.

**Q. What is the total duty rate on Chinese goods?**

A. The 15% Section 232 duty is stacked on MFN rates and anti-dumping and countervailing duties. The bigger burden is the floor rather than the percentage: a module declared at $0.105 carries a $0.275 difference, or 3.6 times the declared value."""

ZH_BODY = f"""价格报得越低，关税越高。自2026年12月4日美国东部时间0时01分起，进入美国的多晶硅、硅锭、硅片、太阳能电池和组件适用最低进口价（MIP）。这是唐纳德·特朗普总统8月6日签署、8月11日刊登于《联邦公报》（91 FR 51975）的第11052号公告的内容。美国海关与边境保护局12月3日的指引（CSMS #70580692）规定：申报价低于下限的，差额作为关税征收；未提交证明的，按下限全额征收。

## 为什么报价越低反而越贵？

下限有四个：多晶硅每公斤21美元，硅锭与硅片每公斤100美元，太阳能电池每瓦0.22美元，组件每瓦0.38美元。海关举的例子是：1,000瓦电池申报200美元，即每瓦0.20美元，比0.22美元的下限低0.02美元，关税为0.02乘以1,000瓦，即20美元。若无法提交"美国首次销售价不低于下限"的证明，同一批1,000瓦要缴220美元，即下限全额。律所Troutman Pepper Locke以100吨、每公斤申报15美元为例：有文件缴60万美元，没有则缴210万美元。

下限不看原产地。韩国和日本产品同样适用21美元和0.38美元，不同的只是从价税率。公告将韩国、日本、台湾、瑞士、列支敦士登和欧盟的第232条关税与最惠国关税合计上限设为15%，英国为10%。中国没有这一上限。7月起实施的强迫劳动相关第301条关税在这些商品上停用（税号9903.05.90），但反倾销与反补贴税继续适用。

## 21美元是市场价的几倍？

与市场价的差距正是这套制度的核心。12月10日上海有色网（SMM）的中国N型多晶硅指数为每公斤35.65元，约合4.7美元。12月9日PVinsights的太阳能级多晶硅均价为4.71美元，TrendForce统计的中国以外均价为17.50美元。与国际可再生能源署1月记录的全球均价5.27美元相比，21美元是四倍。电池0.058美元只有0.22美元下限的四分之一，12月10日中国组件出口价0.103至0.108美元/瓦还不到0.38美元的三分之一。

下限不是托住价格的线，而是把低价换算成关税的装置。组件按0.105美元申报，差额0.275美元把负担推到申报价的3.6倍；多晶硅按4.71美元申报，16.29美元的差额使其达到4.5倍。

## 四个国家的份额如何划分？

公告给出的数字显示美国失去了多少。美国占全球多晶硅产能的份额从2005年的50%降至2024年的不足2%，硅片加工能力从1990年的37%降至2024年的10%。另一边是中国：香港科技大学2026年12月的全球光伏供应链报告统计，2025年全球多晶硅产量148.5万吨中有136.7万吨（92.1%）产自中国，前五大企业约占全球产量的70%。

韩国和日本处在另一栏。两国多晶硅以半导体用途为主。日本德山公司按自身估算占半导体级多晶硅全球份额20%，信越化学、SUMCO与台湾环球晶圆三家占硅片市场75%以上。据韩国产业通商部，2025年韩国对美国出口多晶硅220万美元、衍生产品4.3亿美元，后者是前者的200倍。

日期也撞在一起。公告签署的8月6日，中国八家多晶硅企业在上海共同发布"反内卷"倡议，承诺不以低于完全成本的价格销售，这些企业合计占中国有效产能九成以上。美国给进口价设了下限，中国给出口价设了下限。减产已经开始：硅业分会统计11月中国产量8.81万吨，环比下降19.5%。

| 项目 | 数值 | 基准日 |
| --- | --- | --- |
| 多晶硅最低进口价 | 每公斤21美元 | 2026-12-04起 |
| 硅锭、硅片最低进口价 | 每公斤100美元 | 2026-12-04起 |
| 电池、组件最低进口价 | 每瓦0.22美元、0.38美元 | 2026-12-04起 |
| 附加从价税上限 | 韩国、日本、欧盟、台湾、瑞士15%；英国10%；中国无上限 | 2026-12-04起 |
| 中国N型多晶硅指数 | 4.73美元（35.65元） | 2026-12-10 |
| 中国以外多晶硅均价 | 每公斤17.50美元 | 2026-12-09 |
| 中国组件出口价（TOPCon 182mm） | 每瓦0.103至0.108美元 | 2026-12-10 |
| 美国进口组件中位价 | 每瓦0.380美元，较7月上涨43.4% | 2026年10月 |
| 使用美国电池的组件中位价 | 每瓦0.505美元 | 2026年10月 |
| 韩国对美出口 | 多晶硅220万美元，衍生产品4.3亿美元 | 2025年 |
| 中国多晶硅产量占比 | 92.1%（136.7万吨/148.5万吨） | 2025年 |
| 美国多晶硅产能占比 | 从50%降至不足2% | 2005年→2024年 |

![集装箱堆场中码放的黑色边框太阳能组件托盘，一名穿安全背心的工人手持记录板站在叉车旁]({IMG})

## 反方观点：下限并不保证价格

美国战略与国际问题研究中心在9月8日的分析中指出，这套措施设定的下限远高于国际价格，并认为过去的贸易措施并未让美国多晶硅产业复苏。担忧在于，被隔开价格竞争的企业可能在全球失去竞争力。市场也没有完全相信下限：美国采购平台Anza统计10月进口组件中位价为每瓦0.38美元，正好触到下限，但同时指出12月4日之后仍有供应商报出低于下限的价格。

韩国企业的份额也不会立刻到来。业界估计美国组件库存达60至70吉瓦，而美国91吉瓦的组件产能超过2027年42吉瓦的装机需求。韩华Qcells已签完2027年数量，OCI马来西亚法人的大部分产量也已以长期合同售出。多数观点认为关税效果要到2027年第二季度末至第三季度初才反映到售价。

## 韩国企业需要核对的数字

韩华Qcells在佐治亚州卡特斯维尔各建成年产3.3吉瓦的硅锭、硅片和电池产能，加上道尔顿工厂共有8.6吉瓦组件产能。据IBK投资证券，三季度开工率为硅锭97.8%、硅片93.0%、电池98.3%。代表理事朴承德在8月声明中表示，这一决定推进了把从多晶硅到成品组件的整条供应链迁入美国的共同目标。

进口方要看的是申报单上的税号：提交最低进口价证明用9903.45.43至46，未提交用9903.45.47至50，韩国、日本等15%上限用9903.45.41，获批美国投资计划的企业用9903.45.51。申请自12月8日起由商务部工业与安全局受理，且须在2029年1月20日前开工。下限可由商务部长依市况调整，只有8月6日之前以固定价格、固定数量、限定期间签订的合同才属例外。合同里没有这三项，下限就会变成账单。

### 常见问题

**Q. 韩国产组件也适用最低进口价吗？**

A. 适用。15%的上限只针对从价税，与原产地无关的最低进口价同样适用于韩国和日本产品。韩国组件若按每瓦0.30美元申报，还要加缴0.08美元差额。

**Q. 12月4日之前签的合同可以豁免吗？**

A. 只有2026年8月6日公告签署前，以固定价格、固定数量、限定期间签订的合同才属例外。通关时须提交合同证明，数量未定或期限不明的框架协议不被认可。

**Q. 中国产品要缴多少百分比？**

A. 第232条15%之外，还叠加最惠国税率与反倾销、反补贴税。但真正抬高负担的是最低进口价而非百分比：组件按0.105美元申报，差额0.275美元相当于申报价的3.6倍。"""

JA_BODY = f"""安く申告するほど関税が高くなる。2026年12月4日午前0時1分（米東部時間）から、米国に入るポリシリコン、インゴット、ウエハー、太陽電池セル、モジュールに最低輸入価格（MIP）が適用される。ドナルド・トランプ大統領が8月6日に署名し、8月11日の連邦官報（91 FR 51975）に載った布告11052の内容だ。米国税関・国境警備局（CBP）は12月3日の指針（CSMS #70580692）で、申告価格が下限を下回れば差額を、証明を出さなければ下限全額を関税として徴収すると定めた。

## 安く申告すると、なぜ高くつくのか

下限は四つある。ポリシリコン1キロ21ドル、インゴットとウエハー1キロ100ドル、セル1ワット0.22ドル、モジュール1ワット0.38ドルだ。CBPの例はこうだ。1,000ワットのセルを200ドルで申告すると1ワット0.20ドルとなり、下限0.22ドルに0.02ドル足りない。関税は0.02ドル×1,000ワットで20ドルになる。米国内の初回販売を下限以上にするとの証明を出せなければ、同じ1,000ワットに220ドル、下限全額を払う。法律事務所トラウトマン・ペッパーは100トン（1キロ15ドル申告）を例に、書類があれば60万ドル、なければ210万ドルと計算した。

下限は原産地を問わない。韓国産にも日本産にも同じ21ドルと0.38ドルがかかる。違うのは従価税率だけだ。布告は韓国、日本、台湾、スイス、リヒテンシュタイン、EU産について第232条関税と最恵国税率の合計を15%に、英国を10%に抑えた。中国に上限はない。7月に始まった強制労働に関する第301条関税はこの品目では外れる（税番9903.05.90）が、反ダンピング・相殺関税は残る。

## 21ドルは市場価格の何倍か

市場価格との距離がこの制度の核心だ。12月10日、上海有色網（SMM）の中国N型ポリシリコン指数は1キロ35.65元、ドルで4.7ドル前後。12月9日のPVinsightsの太陽電池級は4.71ドル、TrendForceが集計した中国外の平均は17.50ドルだった。国際再生可能エネルギー機関が1月に記録した世界平均5.27ドルと比べれば、21ドルは4倍になる。セルは0.058ドルで0.22ドルの4分の1、モジュールは12月10日の中国輸出価格0.103〜0.108ドルで0.38ドルの3分の1にも届かない。

下限は価格を支える線ではなく、安い価格を関税に換算する装置だ。モジュールを0.105ドルで申告すれば差額0.275ドルが乗り、負担は3.6倍。ポリシリコンは4.71ドルに16.29ドルが加わり4.5倍になる。

## 四か国の分担はどう分かれたか

布告の数字は米国が失った分を示す。世界のポリシリコン生産能力に占める米国の割合は2005年の50%から2024年には2%未満へ、ウエハー加工能力は1990年の37%から2024年の10%へ下がった。反対側が中国だ。香港科技大学の世界太陽光サプライチェーン報告書（2026年12月）は、2025年の世界生産148万5,000トンのうち136万7,000トン（92.1%）を中国が生産し、上位5社で世界生産の7割前後を占めると集計した。

韓国と日本は別の欄にいる。両国のポリシリコンは半導体向けが中心だ。日本のトクヤマは半導体用ポリシリコンの世界シェア20%を会社推計として示し、信越化学、SUMCO、台湾の环球晶圓（グローバルウェーハズ）の3社がウエハー市場の75%以上を分ける。韓国は2025年に米国へポリシリコン220万ドル分と派生製品4億3,000万ドル分を輸出した（韓国産業通商部）。派生製品が200倍大きい。

日付も重なる。布告に署名した8月6日、中国のポリシリコン大手8社は上海で、完全コストを下回る価格で売らないとする「反内巻」の共同宣言を出した。中国の有効生産能力の9割以上を握る企業だ。米国が輸入価格に、中国が輸出価格に下限を置いた形である。減産はすでに進む。シリコン産業分科会の集計で11月の中国生産は8万8,100トンと前月比19.5%減った。

| 項目 | 値 | 基準日 |
| --- | --- | --- |
| ポリシリコンの最低輸入価格 | 1キロ21ドル | 2026-12-04適用 |
| インゴット・ウエハーの最低輸入価格 | 1キロ100ドル | 2026-12-04適用 |
| セル・モジュールの最低輸入価格 | 1ワット0.22ドル・0.38ドル | 2026-12-04適用 |
| 追加従価関税の上限 | 韓国・日本・EU・台湾・スイス15%、英国10%、中国は上限なし | 2026-12-04適用 |
| 中国N型ポリシリコン指数 | 4.73ドル（35.65元） | 2026-12-10 |
| 中国外ポリシリコン平均 | 1キロ17.50ドル | 2026-12-09 |
| 中国モジュール輸出価格（TOPCon 182mm） | 1ワット0.103〜0.108ドル | 2026-12-10 |
| 米国輸入モジュール中央値 | 1ワット0.380ドル、7月比43.4%上昇 | 2026年10月 |
| 米国産セル使用モジュール中央値 | 1ワット0.505ドル | 2026年10月 |
| 韓国の対米輸出 | ポリシリコン220万ドル、派生製品4億3,000万ドル | 2025年 |
| 中国のポリシリコン生産シェア | 92.1%（136万7,000トン/148万5,000トン） | 2025年 |
| 米国のポリシリコン生産能力シェア | 50%から2%未満へ | 2005年→2024年 |

![コンテナ置き場に積まれた黒い枠の太陽光モジュールのパレットと、フォークリフトの横で記録板を確認する安全ベスト姿の作業員]({IMG})

## 反対論：下限は価格を保証しない

米国の戦略国際問題研究所は9月8日の分析で、この制度が国際価格を大きく上回る下限を設けたとし、過去の貿易措置が米国のポリシリコン産業を復活させられなかったと指摘した。価格競争から守られた市場で育った企業は世界市場で競争力を失いかねないという懸念だ。市場も下限を信じ切れてはいない。米国の調達プラットフォーム、アンザは10月の輸入モジュール中央値が1ワット0.38ドルで下限に達したと集計しつつ、12月4日以降も下限を下回る価格を示す供給者が残ると付け加えた。

韓国企業の取り分もすぐには来ない。米国のモジュール在庫が60〜70ギガワットに積み上がったとの業界推計があり、2027年の設置需要42ギガワットを米国内のモジュール生産能力91ギガワットが上回る。韓華Qcellsは2027年分をすでに契約し、OCIはマレーシア法人の大半を長期契約で売った。関税効果が販売価格に映るのは2027年第2四半期末から第3四半期初との見方が多い。

## 韓国企業が確認すべき数字

韓華Qcellsはジョージア州カートスビルでインゴット、ウエハー、セルをそれぞれ年3.3ギガワット生産し、ダルトン工場を合わせてモジュール8.6ギガワットを持つ。第3四半期の稼働率はインゴット97.8%、ウエハー93.0%、セル98.3%だった（IBK投資証券）。朴承徳代表は8月の声明で、この決定がポリシリコンから完成パネルまでの供給網を米国内へ移す共同目標を前進させると評価した。

輸入する側が見るのは申告書の税番だ。最低輸入価格の証明を出す場合は9903.45.43〜46、出さない場合は9903.45.47〜50、韓国・日本など15%上限は9903.45.41、米国投資計画の承認企業は9903.45.51となる。申請は12月8日から商務省産業安全保障局が受け付け、2029年1月20日までの着工が条件だ。下限は商務長官が市況に応じて調整でき、8月6日より前に固定価格・固定数量・期間限定で結んだ契約だけが例外となる。契約書にその三つがなければ、下限はそのまま請求書になる。

### よくある質問

**Q. 韓国産モジュールにも最低輸入価格はかかりますか。**

A. かかります。15%の上限は従価関税にだけ付く仕組みで、原産地を問わない最低輸入価格は韓国産にも日本産にも適用されます。韓国産モジュールを1ワット0.30ドルで申告すれば0.08ドルの差額が関税として加わります。

**Q. 12月4日より前に結んだ契約は例外ですか。**

A. 2026年8月6日の布告署名前に、固定価格・固定数量・期間限定の条件で結んだ契約だけが例外です。通関時に契約書を示す必要があり、数量が開いている枠契約や期間の定めがない契約は認められません。

**Q. 中国産の関税は何パーセントですか。**

A. 第232条の15%に最恵国税率と反ダンピング・相殺関税が加わります。ただ実際の負担を押し上げるのは割合ではなく最低輸入価格です。モジュールを0.105ドルで申告すれば差額0.275ドルが付き、申告価格の3.6倍を払うことになります。"""

block = {
    "articleId": AID,
    "lang": "ko",
    "generatedAt": "2026-12-11T07:00:00+09:00",
    "note": "2026-12-11 주간 탐사보도(무역) 직접 원고 — 폴리실리콘 232조 최저수입가격",
    "en": {
        "title": "Declare it cheaper and you pay more — $21 against $4.71",
        "deck": "From 4 December the United States charges a $21 minimum import price on a kilogram of polysilicon and $0.38 on a watt of solar module. PV-grade polysilicon traded at $4.71 on 9 December and Chinese modules exported at $0.105 on 10 December. This piece works out whose invoice the gap lands on.",
        "summary": [
            "Under Proclamation 11052, from 4 December 2026 (US Eastern time) imports of polysilicon face a $21/kg floor, ingots and wafers $100/kg, cells $0.22/W and modules $0.38/W. If the entered value is below the floor the difference is duty; without certification the full floor is duty.",
            "PV-grade polysilicon traded at $4.71 on 9 December and Chinese modules exported at $0.103-0.108/W on 10 December, about a third of the floor. The floor applies regardless of origin, so Korean and Japanese goods meet the same amounts.",
            "Korea, Japan, the EU, Taiwan and Switzerland have their Section 232 and MFN rates capped at 15% in total; China has no cap. With 60-70GW of US module inventory and 2027 volumes already contracted, many analysts see the effect reaching Korean selling prices only after the second quarter of 2027.",
        ],
        "tags": ["polysilicon", "solar", "minimum import price", "MIP", "Section 232", "Hanwha Qcells", "OCI", "Tokuyama", "tariffs", "supply chain"],
        "author": "Insight Brief Editorial",
        "authorRole": "Trade & Commodities Desk",
        "cover": {"label": "SOLAR FLOOR 01", "word": "$21"},
        "readMinutes": 7,
        "body": EN_BODY,
        "factCheck": {
            "title": "Facts and sources",
            "note": "This article uses only material published by 07:00 on 11 December 2026. Confirmed: Proclamation 11052 (signed 6 August 2026, 91 FR 51975) with floors of $21/kg, $100/kg for ingots and wafers, $0.22/W for cells and $0.38/W for modules, a 15% ad valorem duty on derivatives, effect from 00:01 ET on 4 December 2026, a combined 15% cap for Korea, Japan, Taiwan, Switzerland, Liechtenstein and the EU and 10% for the UK, replacing the Section 201 safeguard that expired in February 2026, onshoring with construction by 20 January 2029, the US capacity share falling from 50% in 2005 to under 2% in 2024 and wafer capacity from 37% in 1990 to 10% in 2024, semiconductor-grade at 2.4% of output, CBP's calculation and its 1,000W/$200 example, BIS opening applications on 8 December, Troutman's $600,000 and $2.1 million figures, SMM's 35.65 yuan index and $0.103-0.108/W export prices, PVinsights at $4.71, TrendForce at $17.50 outside China, IRENA's $5.27 January average and $0.058 cells, China's 1.367 million tonnes (92.1%) and top-five share of 70%, November output of 88,100 tonnes (-19.5%), the eight-producer pledge of 6 August, Korea's 2025 exports of $2.2 million and $430 million, Anza's October medians of $0.380 and $0.505, Cartersville's 3.3GW and utilisation of 97.8/93.0/98.3%, and Tokuyama's 20% share. Marked as estimates: 60-70GW of US module inventory, 42GW of 2027 demand and 91GW of US module capacity, all as reported by industry and brokerage estimates. Not verified: individual onshoring approvals and volumes, how many transactions actually closed below the floor after 4 December, compliance with the Chinese pledge, and the duty bills of individual Korean companies. The view that tariff effects reach prices after the second quarter of 2027 is attributed to analysts, not stated as fact."
        },
        "disclaimer": "This article summarises primary material published by the morning of 11 December 2026 and is not investment advice. The Commerce Secretary can adjust the minimum import prices, and actual duty depends on onshoring approvals and whether contracts qualify for the exemption. Check your own contracts and customs entries before making import or investment decisions.",
        "sources": [
            {"name": "White House — Proclamation 11052, Adjusting Imports of Polysilicon and Its Derivatives (6 August 2026, 91 FR 51975)", "url": "https://www.govinfo.gov/content/pkg/DCPD-202600522/html/DCPD-202600522.htm", "note": "Floors of $21 and $100 per kg and $0.22 and $0.38 per W, 15% on derivatives, 15% cap for Korea, Japan, EU, Taiwan, Switzerland, Liechtenstein and 10% for the UK, onshoring construction by 20 January 2029, US capacity share 50% to under 2%"},
            {"name": "Federal Register — Notice of clarifications to HTSUS for Proclamation 11052 (7 December 2026, effective 4 December)", "url": "https://www.federalregister.gov/documents/2026/08/11/2026-16400/adjusting-imports-of-polysilicon-and-its-derivatives-into-the-united-states", "note": "Ingots reclassified to 2804.61.00, headings 9903.45.40-53, Section 301 unstacking under 9903.05.90"},
            {"name": "CBP — CSMS #70580692, Guidance on Section 232 duties for polysilicon (3 December 2026)", "url": "https://content.govdelivery.com/accounts/USDHSCBP/bulletins/434f9d4", "note": "Calculation method, the 1,000W/$200 example, full floor without certification, 9903.45.51 onshoring at 0% and not covering modules"},
            {"name": "BIS — Polysilicon onshoring application notice (8 December 2026, 2026-24863)", "url": "https://www.federalregister.gov/documents/full_text/html/2026/12/08/2026-24863.html", "note": "Applications from 8 December, priority for combined solar and semiconductor-grade plans, semiannual audited reports, permanent import ban for false statements"},
            {"name": "Troutman Pepper Locke — Here Comes the Sun, and the Paperwork (9 December 2026)", "url": "https://www.troutman.com/insights/here-comes-the-sun-and-the-paperwork-commerce-tightens-the-rules-for-polysilicon-section-232-tariffs/", "note": "$15/kg gives $6 or $21 per kg, 100 tonnes at $600,000 or $2.1 million, unaffiliated-sale test, no FTA relief, AD/CVD continues"},
            {"name": "Shanghai Metals Market — weekly review (10 December 2026)", "url": "https://news.metal.com/newscontent/RLSQ3LIL3UN3BPAR6BT6VDGIQO7CSZZ56G4CS2Y-polysilicon-weakness-persists-distributed-module-prices-continue-to-grind-lower-smm-weekly-review", "note": "Polysilicon index 35.65 yuan/kg, module export FOB $0.10-0.106, $0.104-0.108 and $0.103-0.108 per W"},
            {"name": "PVinsights — PV polysilicon weekly spot price (9 December 2026)", "url": "http://pvinsights.com/indexUS.php", "note": "PV-grade average $4.71/kg (high $23.00, low $3.90)"},
            {"name": "TrendForce — PV price trends (9 December 2026)", "url": "https://www.trendforce.com/price/pv/polysilicon", "note": "Polysilicon outside China averaging $17.50/kg (13.10-22.00)"},
            {"name": "CSIS — Polysilicon and the Merits of Trade Measures as Industrial Policy (8 September 2026)", "url": "https://www.csis.org/analysis/polysilicon-and-merits-trade-measures-industrial-policy", "note": "IRENA January 2026 average $5.27/kg, cells $0.058/W, modules $0.07-0.25/W, past measures judged unsuccessful"},
            {"name": "HKUST — Global Solar PV Supply Chain Report (December 2026)", "url": "https://ustlfsci.hkust.edu.hk/sites/default/files/2026-11/GSCR2026_Solar.pdf", "note": "1.485 million tonnes of output in 2025, China 1.367 million (92.1%), top five 70%, Japan and Korea produce for semiconductors only"},
            {"name": "PV Tech — China's PV prices remain stuck despite rebalancing (8 December 2026)", "url": "https://www.pv-tech.org/china-pv-supply-chain-prices-sluggish-december-2026/", "note": "November output 88,100 tonnes, down 19.5% month on month"},
            {"name": "CNA — Eight Chinese polysilicon makers sign anti-involution pledge (7 August 2026)", "url": "https://www.cna.com.tw/news/acn/202608070173.aspx", "note": "Signed 6 August, more than 90% of China's effective capacity, no sales below full cost"},
            {"name": "Korea Ministry of Trade, Industry and Energy — statement on the US polysilicon measures (7 August 2026)", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172093/view", "note": "2025 exports to the US of about $2.2 million polysilicon and $430 million derivatives"},
            {"name": "Korea MOTIE — public-private response meeting (11 August 2026)", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172098/view", "note": "Samsung Electronics, Hanwha Qcells, OCI, SK Siltron and the semiconductor industry association attended"},
            {"name": "PV Tech — US module prices surge ahead of Section 232, Anza (20 November 2026)", "url": "https://www.pv-tech.org/us-module-prices-surge-section-232/", "note": "October median $0.385/W (+35.1%), imports $0.380 (+43.4%), US-cell modules $0.505, domestic premium 7.9 to 1.4 cents"},
            {"name": "Financial News (News1) — US solar price floor starts, opening for Korean firms (4 December 2026)", "url": "https://www.fnnews.com/news/202612041457447999", "note": "Cartersville 3.3GW each, utilisation 97.8/93.0/98.3% (IBK), Anza $0.265 to $0.38"},
            {"name": "Saturday Economy — Hanwha Qcells and OCI see duty relief take shape (3 December 2026)", "url": "https://sateconomy.co.kr/news/view/1065580858747063", "note": "Heading 9903.45.51, OCI TerraSus and NeoSilicon, Section 301 unstacking"},
            {"name": "Korea Economic TV — A price leash on Chinese solar (1 December 2026)", "url": "https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612010091", "note": "US module inventory of 60-70GW, capacity of 91GW against 42GW of 2027 demand (industry estimates), OCI long-term contracts"},
            {"name": "Yonhap — US curbs Chinese polysilicon, Korean solar may benefit (7 August 2026)", "url": "https://www.yna.co.kr/view/AKR20260807112700003", "note": "Statement by Hanwha Qcells chief executive Park Seung-duk"},
            {"name": "Tokuyama — business briefing 2024 and integrated report 2026", "url": "https://www.tokuyama.co.jp/ir/pdf/202401_zigyo.pdf", "note": "20% global share of semiconductor-grade polysilicon (company estimate), 8,500 tonnes a year"},
            {"name": "TECH+ — High-purity silicon trends (3 April 2026)", "url": "https://news.mynavi.jp/techplus/article/20260403-4291178/", "note": "Shin-Etsu, SUMCO and GlobalWafers hold over 75% of wafers, 2025 single-crystal output 10,001 tonnes, export ratio 68%"},
        ],
    },
    "zh": {
        "title": "报价越低，关税越高 — 21美元与4.71美元之间",
        "deck": "美国自12月4日起对每公斤多晶硅征收21美元、每瓦组件0.38美元的最低进口价。12月9日太阳能级多晶硅为4.71美元，12月10日中国组件出口价为0.105美元。本文算清了这一差额落到谁的账单上。",
        "summary": [
            "依据第11052号公告，自2026年12月4日（美国东部时间）起，多晶硅最低进口价每公斤21美元，硅锭与硅片100美元，电池每瓦0.22美元，组件每瓦0.38美元。申报价低于下限的差额计为关税，未提交证明则按下限全额征收。",
            "12月9日太阳能级多晶硅为4.71美元，12月10日中国组件出口价为每瓦0.103至0.108美元，约为下限的三分之一。下限不问原产地，韩国与日本产品同样适用。",
            "韩国、日本、欧盟、台湾、瑞士的第232条与最惠国税率合计上限为15%，中国没有上限。由于美国组件库存达60至70吉瓦且2027年数量已签约，多数观点认为关税效果要到2027年第二季度末之后才反映到韩国企业售价。",
        ],
        "tags": ["多晶硅", "太阳能", "最低进口价", "MIP", "第232条", "韩华Qcells", "OCI", "德山", "关税", "供应链"],
        "author": "Insight Brief 编辑部",
        "authorRole": "贸易·大宗商品组",
        "cover": {"label": "SOLAR FLOOR 01", "word": "$21"},
        "readMinutes": 7,
        "body": ZH_BODY,
        "factCheck": {
            "title": "事实核查与来源",
            "note": "本文只使用截至2026年12月11日7时公开的资料。已确认：第11052号公告（2026年8月6日签署，91 FR 51975）规定多晶硅每公斤21美元、硅锭与硅片100美元、电池每瓦0.22美元、组件每瓦0.38美元的最低进口价，衍生产品加征15%，2026年12月4日0时01分（美国东部时间）生效，韩国、日本、台湾、瑞士、列支敦士登与欧盟合计上限15%、英国10%，取代2026年2月到期的201条款保障措施，本土化投资须在2029年1月20日前开工，美国产能占比由2005年50%降至2024年不足2%、硅片加工由1990年37%降至10%、半导体级仅占2.4%，海关指引的计算方式与1,000瓦200美元示例，工业与安全局12月8日起受理申请，Troutman的60万与210万美元计算，SMM指数35.65元与出口价0.103至0.108美元，PVinsights 4.71美元，TrendForce中国以外17.50美元，国际可再生能源署1月均价5.27美元、电池0.058美元，中国产量136.7万吨（92.1%）与前五家约70%，11月产量8.81万吨（环比-19.5%），8月6日八家企业倡议，韩国2025年对美出口220万与4.3亿美元，Anza 10月进口组件0.380美元与美国电池组件0.505美元，卡特斯维尔3.3吉瓦与97.8/93.0/98.3%开工率，德山20%份额。标注为推算：美国组件库存60至70吉瓦、2027年装机需求42吉瓦、美国组件产能91吉瓦，均按业界与券商估算引用。未能确认：各企业本土化投资批准情况与数量、12月4日后实际低于下限成交的笔数、中国八家企业承诺的履行率、韩国企业的个别关税负担。关税效果在2027年第二季度末之后反映到售价的说法来自券商与业界，未作为事实断言。"
        },
        "disclaimer": "本文整理截至2026年12月11日上午公开的一手资料，不构成投资建议。最低进口价可由商务部长依市况调整，实际关税取决于本土化投资批准与合同是否符合例外条件。进口与投资判断请自行核对合同与报关单据。",
        "sources": [
            {"name": "白宫 — 第11052号公告《调整多晶硅及其衍生产品进口》（2026-08-06，91 FR 51975）", "url": "https://www.govinfo.gov/content/pkg/DCPD-202600522/html/DCPD-202600522.htm", "note": "每公斤21与100美元、每瓦0.22与0.38美元，衍生产品15%，韩国、日本、欧盟、台湾、瑞士15%与英国10%上限，2029-01-20前开工，美国产能占比50%降至不足2%"},
            {"name": "联邦公报 — 第11052号公告关税表澄清通知（2026-12-07，12-04生效）", "url": "https://www.federalregister.gov/documents/2026/08/11/2026-16400/adjusting-imports-of-polysilicon-and-its-derivatives-into-the-united-states", "note": "硅锭归入2804.61.00，新设9903.45.40至53，第301条重复征税以9903.05.90免除"},
            {"name": "美国海关 — CSMS #70580692 第232条关税指引（2026-12-03）", "url": "https://content.govdelivery.com/accounts/USDHSCBP/bulletins/434f9d4", "note": "计算方式、1,000瓦200美元示例、无证明按下限全额、9903.45.51本土化投资0%（不含组件）"},
            {"name": "工业与安全局 — 多晶硅本土化投资申请通知（2026-12-08，2026-24863）", "url": "https://www.federalregister.gov/documents/full_text/html/2026/12/08/2026-24863.html", "note": "12月8日起受理，半导体与太阳能兼用计划优先，半年审计报告，虚假申报永久禁止进口"},
            {"name": "Troutman Pepper Locke — 文件与关税（2026-12-09）", "url": "https://www.troutman.com/insights/here-comes-the-sun-and-the-paperwork-commerce-tightens-the-rules-for-polysilicon-section-232-tariffs/", "note": "每公斤15美元申报时为6或21美元，100吨60万或210万美元，须为非关联方销售，自贸协定不减免，反倾销税继续"},
            {"name": "上海有色网（SMM）周报（2026-12-10）", "url": "https://news.metal.com/newscontent/RLSQ3LIL3UN3BPAR6BT6VDGIQO7CSZZ56G4CS2Y-polysilicon-weakness-persists-distributed-module-prices-continue-to-grind-lower-smm-weekly-review", "note": "多晶硅指数35.65元/公斤，组件出口FOB每瓦0.10至0.106、0.104至0.108、0.103至0.108美元"},
            {"name": "PVinsights — 太阳能级多晶硅现货价（2026-12-09）", "url": "http://pvinsights.com/indexUS.php", "note": "均价4.71美元/公斤（高23.00、低3.90）"},
            {"name": "TrendForce — 光伏价格（2026-12-09）", "url": "https://www.trendforce.com/price/pv/polysilicon", "note": "中国以外均价17.50美元/公斤（13.10至22.00）"},
            {"name": "美国战略与国际问题研究中心 — 多晶硅与贸易措施（2026-09-08）", "url": "https://www.csis.org/analysis/polysilicon-and-merits-trade-measures-industrial-policy", "note": "国际可再生能源署2026年1月均价5.27美元、电池0.058美元、组件0.07至0.25美元，过去措施未成功"},
            {"name": "香港科技大学 — 全球光伏供应链报告（2026-12）", "url": "https://ustlfsci.hkust.edu.hk/sites/default/files/2026-11/GSCR2026_Solar.pdf", "note": "2025年产量148.5万吨、中国136.7万吨（92.1%）、前五家70%，日韩仅生产半导体级"},
            {"name": "PV Tech — 中国光伏价格仍低迷（2026-12-08）", "url": "https://www.pv-tech.org/china-pv-supply-chain-prices-sluggish-december-2026/", "note": "11月产量8.81万吨，环比下降19.5%"},
            {"name": "中央社 — 中国8家多晶硅大厂签署反内卷倡议书（2026-08-07）", "url": "https://www.cna.com.tw/news/acn/202608070173.aspx", "note": "8月6日签署，占中国有效产能九成以上，不低于完全成本销售"},
            {"name": "韩国产业通商部 — 美国多晶硅措施参考材料（2026-08-07）", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172093/view", "note": "2025年对美出口多晶硅约220万美元、衍生产品约4.3亿美元"},
            {"name": "韩国产业通商部 — 官民对策会议（2026-08-11）", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172098/view", "note": "三星电子、韩华Qcells、OCI、SK Siltron与半导体产业协会出席"},
            {"name": "PV Tech — 美国组件价格在232条前跳涨，Anza（2026-11-20）", "url": "https://www.pv-tech.org/us-module-prices-surge-section-232/", "note": "10月中位价0.385美元（+35.1%）、进口0.380美元（+43.4%）、美国电池组件0.505美元，溢价7.9降至1.4美分"},
            {"name": "파이낸셜뉴스（News1）— 美国太阳能最低价制度实施（2026-12-04）", "url": "https://www.fnnews.com/news/202612041457447999", "note": "卡特斯维尔各3.3吉瓦、开工率97.8/93.0/98.3%（IBK）、Anza 0.265升至0.38美元"},
            {"name": "토요경제 — 韩华Qcells与OCI关税豁免具体化（2026-12-03）", "url": "https://sateconomy.co.kr/news/view/1065580858747063", "note": "9903.45.51税号、OCI TerraSus与NeoSilicon、第301条重复征税免除"},
            {"name": "한국경제TV — 给中国太阳能上价格枷锁（2026-12-01）", "url": "https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612010091", "note": "美国组件库存60至70吉瓦、产能91吉瓦对2027年需求42吉瓦（业界估算）、OCI长期合同"},
            {"name": "韩联社 — 美国限制中国多晶硅（2026-08-07）", "url": "https://www.yna.co.kr/view/AKR20260807112700003", "note": "韩华Qcells代表朴承德声明"},
            {"name": "德山 — 2024年度事业说明会与2026综合报告", "url": "https://www.tokuyama.co.jp/ir/pdf/202401_zigyo.pdf", "note": "半导体级多晶硅全球份额20%（公司推算）、年产8,500吨"},
            {"name": "TECH+ — 高纯硅最新动向（2026-04-03）", "url": "https://news.mynavi.jp/techplus/article/20260403-4291178/", "note": "信越、SUMCO与环球晶圆占硅片75%以上，2025年单晶产量1.0001万吨，出口比重68%"},
        ],
    },
    "ja": {
        "title": "安く申告するほど高くつく — 21ドルと4.71ドルの間",
        "deck": "米国は12月4日からポリシリコン1キロに21ドル、太陽光モジュール1ワットに0.38ドルの最低輸入価格を課す。12月9日の太陽電池級ポリシリコンは4.71ドル、12月10日の中国製モジュール輸出価格は0.105ドルだった。この差額が誰の請求書に移るのかを計算した。",
        "summary": [
            "布告11052により、2026年12月4日（米東部時間）からポリシリコンは1キロ21ドル、インゴットとウエハーは100ドル、セルは1ワット0.22ドル、モジュールは0.38ドルの最低輸入価格が適用される。申告価格が下限を下回れば差額が、証明がなければ下限全額が関税となる。",
            "12月9日の太陽電池級ポリシリコンは4.71ドル、12月10日の中国製モジュール輸出価格は1ワット0.103〜0.108ドルで下限の3分の1程度だった。下限は原産地を問わず、韓国産と日本産にも同じ額がかかる。",
            "韓国、日本、EU、台湾、スイスは第232条と最恵国税率の合計が15%に抑えられ、中国に上限はない。米国のモジュール在庫60〜70ギガワットと2027年分の契約済み数量により、韓国企業の販売価格に反映されるのは2027年第2四半期末以降との見方が多い。",
        ],
        "tags": ["ポリシリコン", "太陽光", "最低輸入価格", "MIP", "第232条", "韓華Qcells", "OCI", "トクヤマ", "関税", "サプライチェーン"],
        "author": "インサイトブリーフ編集部",
        "authorRole": "貿易・商品デスク",
        "cover": {"label": "SOLAR FLOOR 01", "word": "$21"},
        "readMinutes": 7,
        "body": JA_BODY,
        "factCheck": {
            "title": "ファクトチェックと出所",
            "note": "本稿は2026年12月11日7時までに公表された一次資料だけを使う。確認したこと：布告11052（2026年8月6日署名、91 FR 51975）の下限1キロ21ドル・インゴットとウエハー100ドル・セル1ワット0.22ドル・モジュール0.38ドル、派生製品15%、2026年12月4日0時1分（米東部時間）発効、韓国・日本・台湾・スイス・リヒテンシュタイン・EUの合計15%と英国10%の上限、2026年2月に期限切れとなった第201条措置の代替、オンショアリングは2029年1月20日までの着工が条件、米国の生産能力シェアが2005年50%から2024年2%未満、ウエハー加工が1990年37%から2024年10%、半導体級は2.4%、CBPの計算式と1,000ワット200ドルの例、BISの12月8日受付開始、トラウトマンの60万・210万ドル、SMM指数35.65元と輸出価格0.103〜0.108ドル、PVinsights 4.71ドル、TrendForce中国外17.50ドル、IRENA1月平均5.27ドルとセル0.058ドル、中国生産136万7,000トン（92.1%）と上位5社70%、11月生産8万8,100トン（前月比19.5%減）、8月6日の8社宣言、韓国の2025年対米輸出220万・4億3,000万ドル、アンザ10月輸入モジュール0.380ドルと米国産セル0.505ドル、カートスビル3.3ギガワットと稼働率97.8/93.0/98.3%、トクヤマ20%。推計として示したこと：米国のモジュール在庫60〜70ギガワット、2027年設置需要42ギガワット、米国モジュール生産能力91ギガワットは業界・証券会社の推計として報じられた値をそのまま引いた。確認できなかったこと：企業別のオンショアリング承認と数量、12月4日以降に下限を下回って実際に成立した取引件数、中国8社宣言の履行率、韓国企業の個別関税負担額。関税効果が2027年第2四半期末以降に価格へ映るという見方は証券会社・業界の見方であり、事実としては断定していない。"
        },
        "disclaimer": "本稿は2026年12月11日午前までに公表された一次資料を整理したもので、投資勧誘ではない。最低輸入価格は商務長官が市況に応じて調整でき、オンショアリングの承認と契約の例外要件によって実際の関税負担は変わる。輸入・投資の判断は契約書と通関書類を直接確認して行ってほしい。",
        "sources": [
            {"name": "ホワイトハウス — 布告11052「ポリシリコン及びその派生品の輸入調整」（2026-08-06、91 FR 51975）", "url": "https://www.govinfo.gov/content/pkg/DCPD-202600522/html/DCPD-202600522.htm", "note": "1キロ21・100ドル、1ワット0.22・0.38ドル、派生品15%、韓国・日本・EU・台湾・スイス15%と英国10%の上限、2029-01-20までの着工、米国シェア50%から2%未満"},
            {"name": "連邦官報 — 布告11052に関する関税表の明確化通知（2026-12-07、12-04適用）", "url": "https://www.federalregister.gov/documents/2026/08/11/2026-16400/adjusting-imports-of-polysilicon-and-its-derivatives-into-the-united-states", "note": "インゴットを2804.61.00へ再分類、9903.45.40〜53の新設、第301条の重複を9903.05.90で免除"},
            {"name": "米国税関 — CSMS #70580692 第232条関税の指針（2026-12-03）", "url": "https://content.govdelivery.com/accounts/USDHSCBP/bulletins/434f9d4", "note": "計算式、1,000ワット200ドルの例、証明なしは下限全額、9903.45.51のオンショアリング0%（モジュール除く）"},
            {"name": "産業安全保障局 — ポリシリコン・オンショアリング申請通知（2026-12-08、2026-24863）", "url": "https://www.federalregister.gov/documents/full_text/html/2026/12/08/2026-24863.html", "note": "12月8日受付開始、半導体と太陽光兼用計画を優先審査、半期監査報告、虚偽申告は恒久的な輸入禁止"},
            {"name": "トラウトマン・ペッパー・ロック — 書類と関税（2026-12-09）", "url": "https://www.troutman.com/insights/here-comes-the-sun-and-the-paperwork-commerce-tightens-the-rules-for-polysilicon-section-232-tariffs/", "note": "1キロ15ドル申告で6ドルか21ドル、100トンで60万か210万ドル、非関連者販売の要件、FTAの減免なし、AD/CVDは継続"},
            {"name": "上海有色網（SMM）週報（2026-12-10）", "url": "https://news.metal.com/newscontent/RLSQ3LIL3UN3BPAR6BT6VDGIQO7CSZZ56G4CS2Y-polysilicon-weakness-persists-distributed-module-prices-continue-to-grind-lower-smm-weekly-review", "note": "ポリシリコン指数35.65元/kg、モジュール輸出FOB 1ワット0.10〜0.106、0.104〜0.108、0.103〜0.108ドル"},
            {"name": "PVinsights — 太陽電池級ポリシリコン现货価格（2026-12-09）", "url": "http://pvinsights.com/indexUS.php", "note": "平均4.71ドル/kg（高値23.00、安値3.90）"},
            {"name": "TrendForce — PV価格（2026-12-09）", "url": "https://www.trendforce.com/price/pv/polysilicon", "note": "中国外の平均17.50ドル/kg（13.10〜22.00）"},
            {"name": "戦略国際問題研究所（CSIS）— ポリシリコンと貿易措置（2026-09-08）", "url": "https://www.csis.org/analysis/polysilicon-and-merits-trade-measures-industrial-policy", "note": "IRENAの2026年1月平均5.27ドル、セル0.058ドル、モジュール0.07〜0.25ドル、過去の措置は不成功との評価"},
            {"name": "香港科技大学 — 世界太陽光サプライチェーン報告（2026-12）", "url": "https://ustlfsci.hkust.edu.hk/sites/default/files/2026-11/GSCR2026_Solar.pdf", "note": "2025年生産148万5,000トン、中国136万7,000トン（92.1%）、上位5社70%、日韓は半導体向けのみ"},
            {"name": "PV Tech — 中国のPV価格は低迷続く（2026-12-08）", "url": "https://www.pv-tech.org/china-pv-supply-chain-prices-sluggish-december-2026/", "note": "11月生産8万8,100トン、前月比19.5%減"},
            {"name": "中央社 — 中国ポリシリコン大手8社が反内巻宣言（2026-08-07）", "url": "https://www.cna.com.tw/news/acn/202608070173.aspx", "note": "8月6日署名、中国の有効生産能力の9割以上、完全コスト未満の販売を禁止"},
            {"name": "韓国産業通商部 — 米国のポリシリコン措置に関する参考資料（2026-08-07）", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172093/view", "note": "2025年の対米輸出はポリシリコン約220万ドル、派生製品約4億3,000万ドル"},
            {"name": "韓国産業通商部 — 官民合同対策会議（2026-08-11）", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172098/view", "note": "サムスン電子、韓華Qcells、OCI、SKシルトロン、韓国半導体産業協会が出席"},
            {"name": "PV Tech — 第232条を前に米国モジュール価格が急騰、アンザ（2026-11-20）", "url": "https://www.pv-tech.org/us-module-prices-surge-section-232/", "note": "10月中央値0.385ドル（+35.1%）、輸入0.380ドル（+43.4%）、米国産セル0.505ドル、国内プレミアム7.9から1.4セント"},
            {"name": "파이낸셜뉴스（News1）— 米国の太陽光最低価格制度が発効（2026-12-04）", "url": "https://www.fnnews.com/news/202612041457447999", "note": "カートスビル各3.3ギガワット、稼働率97.8/93.0/98.3%（IBK）、Anza 0.265から0.38ドル"},
            {"name": "토요경제 — 韓華QcellsとOCIの関税免除が具体化（2026-12-03）", "url": "https://sateconomy.co.kr/news/view/1065580858747063", "note": "9903.45.51、OCIテラサスとネオシリコン、第301条の重複免除"},
            {"name": "한국경제TV — 中国製太陽光に価格の足枷（2026-12-01）", "url": "https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612010091", "note": "米国のモジュール在庫60〜70ギガワット、能力91ギガワット対2027年需要42ギガワット（業界推計）、OCIの長期契約"},
            {"name": "聯合ニュース — 米国が中国製ポリシリコンを規制（2026-08-07）", "url": "https://www.yna.co.kr/view/AKR20260807112700003", "note": "韓華Qcells朴承徳代表の声明"},
            {"name": "トクヤマ — 2024年度事業説明会資料・2026統合報告書", "url": "https://www.tokuyama.co.jp/ir/pdf/202401_zigyo.pdf", "note": "半導体用ポリシリコンの世界シェア20%（会社推計）、年8,500トン"},
            {"name": "TECH+ — 高純度シリコンの最新動向（2026-04-03）", "url": "https://news.mynavi.jp/techplus/article/20260403-4291178/", "note": "信越、SUMCO、环球晶圓がウエハー75%以上、2025年単結晶生産1万1トン、輸出比率68%"},
        ],
    },
}

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "i18n-articles", AID + ".json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(block, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("written", out, os.path.getsize(out))
for lang in ("en", "zh", "ja"):
    b = block[lang]
    print(lang, len(b["body"]), "chars, h2:", b["body"].count("\n## "), "title:", len(b["title"]))
