#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""japan-bpa-duty-7-lgchem-exempt-20261212 수동 번역(영·중·일) 적용.

i18n 자동번역이 관용구를 잘못 옮겨(예: '지웠다'→'delete') 손으로 쓴 원고로 덮어쓴다.
i18n_data 를 다시 돌린 뒤에는 이 스크립트를 다시 실행하고
  python3 tools/i18n_pages.py --no-ko
로 페이지를 다시 만들어야 한다.
"""
import json, os

AID = "japan-bpa-duty-7-lgchem-exempt-20261212"
ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")

IMG = f"assets/img/articles/{AID}.jpg"

EN_BODY = """Tariffs attach to a country of origin. This one attaches to a company name. Under Cabinet Order No. 366, decided on 27 November 2026 and promulgated on 2 December, Japan charges an anti-dumping duty on bisphenol A (BPA) from 3 December 2026 to 2 December 2031: 7.0% on Korean product and 2.4% to 8.7% on Taiwanese (Ministry of Finance). Korean product made by LG Chem is excluded. Same country, same product, and the rate runs from 0% to 7.0% depending on who filled the bag.

## Which company's name carries the 7%

The product is 4,4'-isopropylidenediphenol under tariff heading 2907.23, the white flake or powder sold as BPA. Tokyo Customs set the codes to declare in a notice on 2 December: S015001 for Korean product other than LG Chem's, S015002 for Chang Chun Plastics, S015003 for Nanya and other Taiwanese suppliers. Taiwanese rates divide into 2.4% and 8.7% by producer; on the Korean side everyone except LG Chem pays 7.0%.

It began with an application filed on 2 June 2025 by Mitsubishi Chemical and Mitsui Chemicals. The Ministry of Finance and the Ministry of Economy, Trade and Industry opened the investigation on 20 August 2025, the Council on Customs, Tariff, Foreign Exchange and Other Transactions reported on 20 November 2026, and the five-year duty started on 3 December.

## Why Japan removed its own supply first

Behind the duty is capacity Japan shut itself. BPA plants with 301,000 tonnes a year of capacity - Nittetsu Chemical Kyushu, Mitsubishi Chemical Kurosaki, Idemitsu Kosan Chiba - stopped in 2023 and 2024, leaving Mitsubishi Chemical and Mitsui Chemicals as producers (Ministry of Finance, via Chemdo). Demand fell too: fiscal 2024 BPA demand was 28% below fiscal 2021 and domestic sales fell 40%.

Imports filled the space. Japan imported 69,727 tonnes of BPA in the first half of 2026, 60.8% more than a year earlier (Japan Customs, via S&P Global, 4 August). Korea went from 18,688 tonnes to 40,834 tonnes, up 118.5%, and became the largest supplier; Taiwan supplied 25,749 tonnes and China 3,144 tonnes, up from 384. Korea and Taiwan together were 95.5%.

> "There were supply shortages in Japan and prices remained high."
> — A North Asian BPA exporter, S&P Global, 4 August 2026

## The 7 percentage points that a minus 6.74% produced

The rate splits by producer because the dumping margins did. Japan's investigators compared LG Chem's normal value with its export price and calculated a margin of -6.74%: the export price sat above normal value, no dumping was found, and the company was left out. Kumho P&B Chemicals' margin was 7.43% and its rate 7.0%. In Taiwan, Chang Chun pays 2.4% and Nanya and others 8.7%, a 6.3 percentage point spread within one origin (Ministry of Finance investigation papers, as reported by Korea's Saturday Economy on 21 November).

In money the 7% is not small. Japan's BPA import unit value in 2025 was $1.17 a kilogram (UN Comtrade), so 7% of $1,170 a tonne is $82. Applied to the 40,834 tonnes that came from Korea in the first half of 2026, that is about $3.3 million a half-year. That is arithmetic on a unit value and a volume; the actual export prices and the duty each company will pay are not disclosed.

![A worker in a light blue uniform and white hard hat checks a blank sack against a clipboard in front of pallets of white powder sacks in a petrochemical warehouse, with a forklift parked beside them](IMG)

| Item | Value | As of |
| --- | --- | --- |
| Korean BPA rate | 7.0% (LG Chem product excluded) | In force 2026-12-03 |
| Taiwanese BPA rate | Chang Chun 2.4%, Nanya and others 8.7% | In force 2026-12-03 |
| LG Chem dumping margin | -6.74% | Council report 2026-11-20 |
| Kumho P&B dumping margin | 7.43% | Council report 2026-11-20 |
| Japan BPA imports, H1 | 69,727 t (+60.8%), Korea 40,834 t (+118.5%) | January-June 2026 |
| Korea and Taiwan share | 95.5% | January-June 2026 |
| BPA capacity Japan closed | 301,000 t a year | 2023-2024 |
| East China BPA | 9,120 yuan/t (week -1.08%) | 2026-12-11 |
| Yuyao PC, China | 12,100-13,700 yuan/t | 2026-12-10 |
| Galvanised steel confirmed the same day | POSCO 29.2% to KG Steel 38.0% | In force 2026-12-03 |

## The taxed market gets dearer, the untaxed one cheaper

The two markets are moving opposite ways. East China BPA was 9,120 yuan a tonne on 11 December, down 1.08% on the week (SunSirs), after falling 12.44% in two weeks from 10,450 yuan on 23 November to 9,150 yuan on 3 December. Phenol fell 7.27% and acetone 12.95% over the same period, BPA plants ran near 68%, and Shandong Ruilin restarted.

The downstream is weak too. Yuyao PC was 12,100 to 13,700 yuan a tonne on 10 December (Mysteel), and the SunSirs PC benchmark 13,550 yuan, down 0.97% on the week and 3.21% on the year. Japan's 7% is smaller than the 12.44% that two weeks made in China: the protected market pays more while the open one falls faster.

Korea has somewhere else to go. Korea supplied 40,822 of the 48,703 tonnes of BPA the EU imported from outside its borders between August 2025 and July 2026, 83.8% (Eurostat, via PetroApex). China, the obvious substitute, sent 3,144 tonnes to Japan in the half-year, too little to cover 40,000.

## The other side: the 7% lands on Japanese plants

Japan's case is not baseless. The applicants argued that imported product undersold Japanese material from April 2023, that they could not pass on cost increases, and that they ran operating and ordinary losses; the Ministry of Finance found dumped imports and material injury. The WTO Anti-Dumping Agreement allows a duty where dumping and injury are shown.

The bill, though, is divided inside Japan. The duty is on BPA, not on PC: a Korean company selling polycarbonate into Japan is not a direct target, while the Japanese plant that buys BPA to make PC and epoxy meets the 7% first. On the same day Korea's hot-dip galvanised steel was confirmed at 29.2% to 38.0% and potassium hydroxide at 49.5% for another five years, with hot- and cold-rolled investigations opened on 1 June still running. Japan is narrowing the door in chemicals and steel at once.

Anyone shipping BPA to Japan should check first that the certificate of origin and the producer named on the analysis certificate match the plant that made it. The LG Chem exemption applies when the producer is LG Chem, not when the origin is Korea, so the producer name on the COA is the evidence. Check the declaration codes S015001 to S015003 and heading 2907.23, and put in the contract who bears the duty under CIF or DDP terms. What remains undisclosed is each company's volume and duty bill, how far Japanese PC and epoxy plants pass the cost on, and - because the Chinese quote includes value-added tax - how the two prices compare at the customs gate."""

ZH_BODY = """关税按原产地征收，这一笔却按企业名称征收。依据2026年11月27日内阁会议决定、12月2日公布的第366号政令，日本自2026年12月3日至2031年12月2日对韩国产双酚A（BPA）加征7.0%、对台湾产加征2.4~8.7%的反倾销税（日本财务省）。但韩国产品中由LG化学生产的部分被排除在外。同一个国家、同一种产品，税率按生产商名字分成0%和7.0%。

## 7%挂在哪个企业的名字上

对象是关税税率表2907.23号的4,4'-异丙叉二酚，即以白色颗粒或粉末流通的BPA。东京海关在12月2日的通知中确定了申报时输入的代码：除LG化学产品外的韩国产为S015001，长春石化为S015002，南亚及其他台湾产为S015003。台湾按企业分为2.4%和8.7%，韩国则除LG化学之外一律7.0%。

起点是2025年6月2日三菱化学与三井化学提出的申请。日本财务省与经济产业省于同年8月20日启动调查，2026年11月20日经关税·外汇等审议会答复，12月3日起开始五年征税。

## 日本为什么先抹掉了自己的原料

背景是日本自己削减的产能。新日铁化学九州、三菱化学黑崎、出光兴产千叶的BPA装置合计年产30万1,000吨，于2023~2024年停产（日本财务省，据Chemdo整理）。剩下的生产商只有三菱化学与三井化学两家。需求也在下降：2024财年BPA需求比2021财年低28%，国内销售减少40%。

空缺由进口填补。2026年上半年日本BPA进口6万9,727吨，同比增长60.8%（日本海关，S&P Global 8月4日）。韩国从1万8,688吨增至4万0,834吨，增长118.5%，成为最大供应方；台湾为2万5,749吨，中国从384吨增至3,144吨。韩国与台湾合计占95.5%。

> "日本出现了供应短缺，价格一直居高不下。"
> — 向日本销售BPA的北亚某出口商，S&P Global 2026年8月4日

## 负6.74%造出的7个百分点

税率按企业分化，是因为倾销差额分化。日本调查当局比较LG化学的正常价格与对日出口价格，算出倾销差额为-6.74%。出口价高于正常价格，倾销不成立，企业因此被排除。锦湖P&B化学的倾销差额为7.43%，适用税率为7.0%。台湾长春2.4%、南亚及其他8.7%，同一原产地内部相差6.3个百分点（日本财务省调查资料，经韩国《周六经济》11月21日确认）。

按金额算，7%并不小。2025年日本BPA进口单价为每公斤1.17美元（UN Comtrade），每吨1,170美元的7%是82美元。以2026年上半年来自韩国的4万0,834吨乘以该单价，7%约为半年330万美元。这是用单价与数量相乘得出的算术，各企业实际出口价格与关税负担额并未公开。

![一名穿浅蓝色工装、戴白色安全帽的工人在石化仓库里对照写字板核对一只空白包装袋，身后是码放在托盘上的白色粉末包装袋和一排放着的叉车](IMG)

| 项目 | 数值 | 基准日 |
| --- | --- | --- |
| 韩国产BPA税率 | 7.0%（LG化学生产品除外） | 2026-12-03起 |
| 台湾产BPA税率 | 长春2.4%，南亚及其他8.7% | 2026-12-03起 |
| LG化学倾销差额 | -6.74% | 2026-11-20 审议会答复 |
| 锦湖P&B倾销差额 | 7.43% | 2026-11-20 审议会答复 |
| 日本BPA进口（上半年） | 6万9,727吨（+60.8%），韩国4万0,834吨（+118.5%） | 2026年1~6月 |
| 韩国、台湾占比 | 95.5% | 2026年1~6月 |
| 日本停掉的BPA产能 | 每年30万1,000吨 | 2023~2024年 |
| 中国华东BPA | 每吨9,120元（周环比-1.08%） | 2026-12-11 |
| 中国余姚PC | 每吨1万2,100~1万3,700元 | 2026-12-10 |
| 同日确定的镀锌钢板 | 浦项29.2%~KG制铁38.0% | 2026-12-03起 |

## 被征税的市场变贵，未被征税的市场变便宜

两边的价格正朝相反方向走。中国华东BPA在12月11日为每吨9,120元，比一周前跌1.08%（SunSirs），延续了从11月23日1万0,450元跌到12月3日9,150元、两周跌12.44%的走势。原料苯酚与丙酮同期分别下跌7.27%和12.95%，BPA开工率在68%上下，又叠加山东睿霖装置重启。

下游同样疲弱。余姚PC国产价格在12月10日为每吨1万2,100~1万3,700元（Mysteel），SunSirs的PC基准价为1万3,550元，一周跌0.97%，同比跌3.21%。日本的7%小于中国两周造出的12.44%：被保护的市场在涨价，开放的市场跌得更快。

韩国产品并非只能去日本。2025年8月至2026年7月，欧盟从域外进口的BPA为4万8,703吨，其中韩国4万0,822吨，占83.8%（欧盟统计局，据PetroApex整理）。作为替代来源的中国，上半年只向日本送去3,144吨，短期内难以填补4万吨的空缺。

## 反方：7%落在日本工厂的成本上

日本的措施并非毫无依据。申请人主张，2023年4月以后进口产品售价持续低于日本产品，成本上涨无法转嫁，出现营业与经常亏损；财务省称已确认倾销进口与实质损害。世贸组织反倾销协定也允许在倾销与损害被证明时征税。

但账单在日本国内是分开的。关税加在BPA上，不加在PC上：向日本销售韩国产PC的企业不是直接对象，而在日本买BPA做PC和环氧树脂的工厂先承受这7%。同一天，韩国产溶融镀锌钢板确定29.2~38.0%，氢氧化钾49.5%再延五年，6月1日启动的热轧、冷轧调查尚无结论。日本正在化工与钢铁两侧同时收窄大门。

向日本出口BPA的一方，首先要核对原产地证书和分析报告（COA）上的生产商与实际生产工厂是否一致。LG化学的豁免适用于"生产商是LG化学"，而不是"原产地是韩国"，因此COA上的生产商名称就是证据。还要在申报单上确认S015001~S015003的代码和品目号2907.23，并在合同中写明关税由谁承担（CIF或DDP）。仍未公开的是各企业的出口量与关税负担额、日本PC与环氧工厂的成本转嫁幅度，以及——因中国报价含增值税——两者在通关环节的价格如何比较。"""

JA_BODY = """関税は原産地に付く。この関税は企業名に付いた。2026年11月27日に閣議決定され、12月2日に公布された政令第366号により、日本は2026年12月3日から2031年12月2日まで、韓国産ビスフェノールA（BPA）に7.0%、台湾産に2.4~8.7%のアンチダンピング関税を課す（財務省）。ただし韓国産のうちLG化学が生産した貨物は対象から外れた。同じ国、同じ品目でありながら、税率は生産者名によって0%と7.0%に分かれる。

## 7%はどの企業の名前に付いたか

対象は関税率表2907.23号の4,4'-イソプロピリデンジフェノール、白い粒や粉として流通するBPAだ。東京税関は12月2日の案内で、申告時に入力するコードを定めた。LG化学製を除く韓国産はS015001、長春石油化学製はS015002、南亜などその他の台湾産はS015003である。台湾は企業別に2.4%と8.7%に分かれ、韓国はLG化学以外がすべて7.0%となる。

発端は2025年6月2日の三菱ケミカルと三井化学の申請だった。財務省と経済産業省は同年8月20日に調査を開始し、2026年11月20日の関税・外国為替等審議会の答申を経て、12月3日から5年間の課税が始まった。

## なぜ日本は自らの原料を先に消したのか

背景には日本が自ら減らした生産能力がある。日鉄ケミカル九州、三菱ケミカル黒崎、出光興産千葉のBPA設備 年30万1,000トンが2023~2024年に止まった（財務省、Chemdo整理）。残る生産者は三菱ケミカルと三井化学の2社だけである。需要も減った。2024年度のBPA需要は2021年度より28%少なく、国内販売は40%減った。

空いた分は輸入が埋めた。2026年上半期の日本のBPA輸入は6万9,727トンで、前年同期より60.8%増えた（日本税関、S&P Global 8月4日）。韓国産は1万8,688トンから4万0,834トンへ118.5%増えて最大の供給元となり、台湾産は2万5,749トン、中国産は384トンから3,144トンに増えた。韓国と台湾を合わせると95.5%になる。

> 「日本では供給不足があり、価格は高いままだった」
> — 日本にBPAを販売する北アジアの輸出企業、S&P Global 2026年8月4日

## マイナス6.74%が生んだ7ポイント

税率が企業ごとに分かれたのは、ダンピング差額が分かれたからだ。日本の調査当局はLG化学の正常価格と対日輸出価格を比べ、ダンピング差額を-6.74%と算定した。輸出価格が正常価格を上回ったためダンピングは成立せず、企業単位で対象から外れた。錦湖P&B化学のダンピング差額は7.43%で、適用税率は7.0%だ。台湾は長春2.4%、南亜など8.7%で、同じ原産地の中で6.3ポイント開く（財務省調査資料、韓国・土曜経済11月21日確認）。

金額で見れば7%は小さくない。2025年の日本のBPA輸入単価は1キロ1.17ドルだったので（UN Comtrade）、1トン1,170ドルの7%は82ドルになる。2026年上半期の韓国産4万0,834トンにこの単価を当てると、7%は半年で約330万ドルだ。これは単価と数量を掛けた計算であり、企業ごとの実際の輸出価格と関税負担額は公開されていない。

![薄いブルーの作業服と白いヘルメットの作業員が、石油化学倉庫でパレットに積まれた白い粉体の袋の前で、無地の袋を帳票と照合している。脇にフォークリフトが停まっている](IMG)

| 項目 | 値 | 基準日 |
| --- | --- | --- |
| 韓国産BPA税率 | 7.0%（LG化学製を除く） | 2026-12-03施行 |
| 台湾産BPA税率 | 長春2.4%、南亜など8.7% | 2026-12-03施行 |
| LG化学のダンピング差額 | -6.74% | 2026-11-20 審議会答申 |
| 錦湖P&Bのダンピング差額 | 7.43% | 2026-11-20 審議会答申 |
| 日本のBPA輸入（上期） | 6万9,727トン（+60.8%）、韓国4万0,834トン（+118.5%） | 2026年1~6月 |
| 韓国・台湾の比率 | 95.5% | 2026年1~6月 |
| 日本が止めたBPA能力 | 年30万1,000トン | 2023~2024年 |
| 中国華東BPA | 1トン9,120元（週-1.08%） | 2026-12-11 |
| 中国余姚PC | 1トン1万2,100~1万3,700元 | 2026-12-10 |
| 同日に確定した溶融亜鉛めっき鋼板 | ポスコ29.2%~KGスチール38.0% | 2026-12-03施行 |

## 課税された市場は高く、されていない市場は安く

両市場の値は逆に動いている。中国華東BPAは12月11日1トン9,120元で、1週間前に比べて1.08%下がった（SunSirs）。11月23日の1万0,450元から12月3日9,150元へ2週間で12.44%下げた流れが続いている。原料のフェノールとアセトンは同じ期間に7.27%、12.95%下がり、BPA稼働率は68%前後に山東睿霖の再稼働が重なった。

下流も弱い。余姚PCの国産価格は12月10日1トン1万2,100~1万3,700元（Mysteel）、SunSirsのPCベンチマークは1万3,550元で、1週間に0.97%、1年前より3.21%下がった。日本の7%は、中国が2週間で作った12.44%より小さい。守られた市場の値は上がり、開いた市場の値はもっと速く下がっている。

韓国産の行き先は日本だけではない。2025年8月から2026年7月まで、EUが域外から輸入したBPA 4万8,703トンのうち韓国産が4万0,822トン、83.8%だった（ユーロスタット、PetroApex整理）。代替として浮上した中国産は上半期に日本へ3,144トンを送っただけで、4万トンの穴をすぐに埋めるのは難しい。

## 反対側の計算：7%は日本の工場の原価になる

日本の措置を根拠なしとだけ言うのは難しい。申請者らは2023年4月以降、輸入品の販売価格が日本産を下回り続け、原価上昇分を価格に転嫁できず営業・経常赤字になったと主張した。財務省はダンピング輸入と実質的な損害を確認したとしている。WTOのアンチダンピング協定も、ダンピングと損害が立証されれば関税を認める。

ただし請求書は日本の中で分かれる。関税はBPAに付き、PCには付かない。韓国産PCを日本に売る企業は直接の対象ではなく、日本でBPAを買ってPCやエポキシを作る工場がまず7%を負う。同じ日に韓国産溶融亜鉛めっき鋼板は29.2~38.0%、水酸化カリウムは49.5%で5年延長が確定し、6月1日に始まった熱延・冷延の調査は結論が出ていない。日本は化学と鉄鋼の両方で門を狭めている局面だ。

BPAを日本に送る側は、原産地証明書と分析証明書（COA）に書かれた生産者が実際の工場と一致するかをまず確かめるべきだ。LG化学の除外は「原産地が韓国」ではなく「生産者がLG化学」のときに適用されるので、COAの生産者名が証拠になる。申告書でコードS015001~S015003と品目番号2907.23を確認し、関税を誰が負うか（CIF・DDP）を契約に書き込む必要がある。公開されていないのは、企業ごとの輸出量と関税負担額、日本のPC・エポキシ工場の原価転嫁幅、そして中国の価格が付加価値税を含む国内現物価格であるため通関価格と直接比べられない点だ。"""

OVERRIDES = {
    "en": {
        "title": "7% and -6.74% — Japan's BPA duty follows the producer, not the origin",
        "deck": "From 3 December Japan charges 7.0% on Korean bisphenol A and 2.4% to 8.7% on Taiwanese for five years, but LG Chem's product is exempt because its export price sat 6.74% above normal value. This article follows who pays the 7%.",
        "summary": [
            "Japan's Cabinet ordered the duty on 27 November 2026 and it took effect on 3 December, running to 2 December 2031: 7.0% on Korean BPA except LG Chem's product, 2.4% on Chang Chun and 8.7% on Nanya and other Taiwanese suppliers.",
            "The split follows the dumping margins: -6.74% for LG Chem, 7.43% for Kumho P&B. Japan shut 301,000 tonnes a year of BPA capacity in 2023-24, and first-half 2026 imports rose 60.8% to 69,727 tonnes, with Korea at 40,834 tonnes (+118.5%) and Korea plus Taiwan at 95.5%.",
            "The taxed market and the untaxed one move opposite ways: East China BPA fell 12.44% in two weeks to 9,150 yuan on 3 December and stood at 9,120 yuan on 11 December, a wider swing than the 7%, while Japanese PC and epoxy plants meet the duty first.",
        ],
        "tags": ["bisphenol A", "BPA", "anti-dumping duty", "polycarbonate", "Japan Ministry of Finance", "LG Chem", "Kumho P&B", "trade remedy", "supply chain", "tariffs"],
        "body": EN_BODY,
    },
    "zh": {
        "title": "7%与-6.74%——日本的BPA反倾销税按企业名征收，而非原产地",
        "deck": "自12月3日起，日本对韩国产双酚A征收7.0%、对台湾产征收2.4~8.7%的反倾销税，为期五年；唯独倾销差额为-6.74%的LG化学产品被排除在外。本文追踪这7%最终记在谁的账上。",
        "summary": [
            "日本于2026年11月27日内阁会议决定、12月2日公布第366号政令，自12月3日至2031年12月2日对韩国产BPA征收7.0%、对台湾产征收2.4~8.7%的反倾销税。韩国产品中只有LG化学生产的部分被排除在征税对象之外。",
            "决定税率分化的是倾销差额。日本调查当局算出LG化学的倾销差额为-6.74%，锦湖P&B化学为7.43%。日本在2023~2024年停掉年产30万1,000吨的BPA产能，2026年上半年进口增至6万9,727吨（+60.8%），其中韩国4万0,834吨（+118.5%）。",
            "被征税与未被征税市场的价格反向而动。中国华东BPA 12月11日为每吨9,120元，一周跌1.08%，自11月23日以来两周跌12.44%。7%小于这一跌幅，账单先落在购买BPA的日本PC与环氧树脂工厂身上。",
        ],
        "tags": ["双酚A", "BPA", "反倾销税", "聚碳酸酯", "日本财务省", "LG化学", "锦湖P&B", "贸易救济", "供应链", "关税"],
        "body": ZH_BODY,
    },
    "ja": {
        "title": "7%と-6.74%——日本のBPA関税は原産地ではなく企業名に付いた",
        "deck": "日本は12月3日から韓国産ビスフェノールAに7.0%、台湾産に2.4~8.7%のアンチダンピング関税を5年間課す。ダンピング差額が-6.74%だったLG化学製だけが対象から外れた。この記事は、同じ原料に付いた7%が誰の請求書に載るのかを追った。",
        "summary": [
            "日本は2026年11月27日の閣議で政令第366号を決め、12月3日から2031年12月2日まで韓国産BPAに7.0%、台湾産に2.4~8.7%のアンチダンピング関税を課す。韓国産のうちLG化学が生産した貨物だけが対象から外れた。",
            "税率を分けたのはダンピング差額だ。日本の調査当局はLG化学を-6.74%、錦湖P&B化学を7.43%と算定した。日本は2023~2024年に年30万1,000トンのBPA設備を止め、2026年上半期の輸入は6万9,727トン（+60.8%）に増え、韓国産が4万0,834トン（+118.5%）を占めた。",
            "課税された市場とされていない市場の値は逆に動く。中国華東BPAは12月11日に1トン9,120元で、1週間に1.08%、11月23日以降2週間で12.44%下がった。7%はこの下げ幅より小さく、請求書はBPAを買う日本のPC・エポキシ工場が先に負う。",
        ],
        "tags": ["ビスフェノールA", "BPA", "アンチダンピング関税", "ポリカーボネート", "日本財務省", "LG化学", "錦湖P&B", "貿易救済", "サプライチェーン", "関税"],
        "body": JA_BODY,
    },
}

FACTCHECK = {
    "en": "Rates, dates, heading and declaration codes come from Japan's Ministry of Finance announcement (27 November 2026) and the Tokyo Customs notice (2 December 2026, Cabinet Order No. 366 of Reiwa 8). The -6.74% for LG Chem and 7.43% for Kumho P&B are the margins in the Finance Ministry's investigation papers as reported by Korea's Saturday Economy (21 and 29 November); 7.43% is the dumping margin, not the 7.0% rate applied. The 28% fall in demand, the 40% fall in domestic sales and the 301,000 tonnes of closed capacity are the Finance Ministry's figures, quoted through Chemdo's summary of 7 December. Import volumes are Japan Customs data reported by S&P Global on 4 August 2026. Arithmetic performed for this article: 7% of $1,170 a tonne is $81.9; 40,834 tonnes at $1,170 a tonne is about $47.8 million, of which 7% is about $3.34 million. The 6.3 percentage point gap is 8.7% minus 2.4%. Comparing the 7% with the 12.44% two-week fall in East China BPA sets values from different markets, currencies and tax bases side by side; it does not subtract a duty burden from a price move on the same good. Company-level volumes, export prices and duty bills to Japan, and how far Japanese PC and epoxy plants pass the cost on, are not in public sources.",
    "zh": "税率、施行日、品目号与申报代码来自日本财务省公告（2026-11-27）与东京海关通知（2026-12-02，令和8年政令第366号）。LG化学-6.74%、锦湖P&B化学7.43%是日本财务省审议会答复与调查资料中的数值，经韩国《周六经济》（2026-11-21、11-29）确认报道；7.43%是倾销差额，与实际适用的7.0%不同。需求-28%、国内销售-40%、关停产能301,000吨是日本财务省在调查中给出的数值，经Chemdo（2026-12-07）整理引用。进口物量为日本海关统计，由S&P Global（2026-08-04）报道。本文自行计算：每吨1,170美元的7%为81.9美元；2026年上半年韩国产40,834吨按每吨1,170美元计约4,778万美元，其7%约334万美元。6.3个百分点为8.7%减2.4%。将7%与中国华东BPA两周12.44%的跌幅并列，是把不同市场、货币与税基的数值放在一起，并非用同一商品的关税负担去减价格变动。各企业对日出口量、出口价格与关税负担额，以及日本PC、环氧工厂的成本转嫁幅度，均未见公开资料。",
    "ja": "税率・施行日・品目番号・通関コードは、日本財務省の発表文（2026-11-27）と東京税関の案内文（2026-12-02、令和8年政令第366号）で確認した。LG化学の-6.74%、錦湖P&B化学の7.43%は、日本財務省の審議会答申書・調査資料の値で、韓国・土曜経済（2026-11-21・11-29）が確認して報じたもの。7.43%はダンピング差額であり、実際に適用される7.0%とは異なる。需要-28%・国内販売-40%・閉鎖能力301,000トンは日本財務省が調査で示した値で、Chemdo（2026-12-07）の整理を通じて引用した。輸入量は日本税関統計をS&P Global（2026-08-04）が報じた値。本記事の計算：1トン1,170ドルの7%は81.9ドル。2026年上半期の韓国産40,834トンに1トン1,170ドルを当てると約4,778万ドル、その7%は約334万ドル。6.3ポイントは8.7%から2.4%を引いた差。7%と中国華東BPAの2週間12.44%安を並べるのは、市場・通貨・税の基準が異なる値を横に置いたもので、同じ商品の関税負担から値動きを引いたものではない。企業別の対日輸出量・輸出価格・関税負担額、日本のPC・エポキシ工場の原価転嫁幅は公開資料で確認できない。",
}
DISCLAIMER = {
    "en": "This article draws on Japanese government announcements and customs notices, Japan Customs statistics, Chinese spot price indices, Eurostat and UN Comtrade trade data and dated reporting. The rates and effective dates are settled; company-level volumes, duty bills and the extent to which Japanese importers pass the cost on are not public and have not been estimated.",
    "zh": "本文依据日本政府公告与海关通知、日本海关统计、中国现货价格指数、欧盟统计局与UN Comtrade贸易统计以及有日期的报道撰写。税率与施行日为确定值；各企业出口量与关税负担额、日本进口方的成本转嫁幅度未见公开，本文不作推测。",
    "ja": "本記事は日本政府の発表文・税関案内、日本税関統計、中国現物価指数、ユーロスタットとUN Comtradeの貿易統計、日付のある報道に基づく。税率と施行日は確定値だが、企業別の輸出量と関税負担額、日本の輸入側の原価転嫁幅は公開されておらず、推計していない。",
}

for lang, ov in OVERRIDES.items():
    path = os.path.join(DATA, f"articles.{lang}.json")
    arts = json.load(open(path, encoding="utf-8"))
    hit = 0
    for a in arts:
        if a.get("id") == AID:
            for k in ("title", "deck", "body"):
                a[k] = ov[k].replace("(IMG)", "(" + IMG + ")")
            a["summary"] = [x.replace("(IMG)", "(" + IMG + ")") for x in ov["summary"]]
            a["tags"] = list(ov["tags"])
            if a.get("factCheck"):
                a["factCheck"]["note"] = FACTCHECK[lang]
            a["disclaimer"] = DISCLAIMER[lang]
            hit += 1
    json.dump(arts, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(lang, "patched", hit)
