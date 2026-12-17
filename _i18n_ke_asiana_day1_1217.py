#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 23:15 — 통합 대한항공 첫날: en·zh·ja 직접 원고."""
import hashlib, json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "ke-asiana-integration-day1-20261217"
arts = json.load(open(os.path.join(ROOT, "data", "articles.json"), encoding="utf-8"))
a = next(x for x in arts if x["id"] == AID)
HASH = hashlib.sha1(((a["title"] or "") + "\n" + (a["body"] or "")).encode("utf-8")).hexdigest()[:12]

EN_BODY = """On December 17, 2026, the two letters OZ disappeared from departure boards at airports in Korea and abroad. Korean Air completed its merger with Asiana Airlines that day and launched as the integrated Korean Air (Korean Air Newsroom, Dec 17, 2026). It was six years and one month after the November 2020 decision to acquire Asiana, and the day the two-carrier structure of Korea's full-service airlines, running since 1988, ended after 38 years.

![An airport departure hall in the early morning. A traveler in a heavy winter coat holds a paper boarding pass and looks up at the large departure board overhead, while a wide-body airliner with a dark blue tail stands at a gate beyond the glass wall. This photograph is an illustration generated to explain the story, not a picture of the actual event.](assets/img/articles/ke-asiana-integration-day1-20261217.jpg)

## What changed and what did not

The integrated carrier operates about 230 aircraft with roughly 28,100 employees and connects 126 cities in 41 countries as of the end of 2026. The 66 aircraft Asiana owned fly under Korean Air flight numbers from this day. In-flight meals, tableware and amenity kits follow Korean Air standards, and Asiana's multicolored tail design will be repainted in line with maintenance schedules.

Bookings had already moved. Asiana reservations were converted to KE flight numbers between November 2 and December 3, and passengers can keep using the six-character alphanumeric reservation number they were given. Departure and arrival times, aircraft type and preselected seats stay the same. Asiana's website closed at 11 p.m. on December 16 and now sends visitors to Korean Air's site (Newsis, Dec 17, 2026).

| Item | Before the merger | After December 17 |
| --- | --- | --- |
| Flight code | Asiana OZ | Korean Air KE |
| Reservation number | Six letters and digits | Unchanged |
| Airport | Incheon Terminal 2 | Unchanged; counters and lounges unified under Korean Air |
| In-flight service | Asiana standard | Korean Air standard (meals, tableware, amenities) |
| Aircraft livery | Multicolored tail | Repainted in stages with the flying schedule |
| Alliance | Star Alliance (left at 23:59 on Dec 16) | SkyTeam |
| Size | A separate Asiana entity | About 230 aircraft, about 28,100 employees, 126 cities in 41 countries |

## Ten years for the miles, no extension of expiry

What changed most is how the miles are accounted for. Existing Asiana miles do not disappear; they are managed separately inside the Korean Air account for 10 years. Even without converting them, members can use them for award tickets on every route Korean Air operates itself, for seat upgrades, and for mixed payments that cover up to 40% of a regular fare. The redemption rates follow Asiana's table. A one-way economy award from Incheon to New York costs 35,000 miles in off-peak season and 52,500 miles in peak season.

Three conditions come with that. First, the 10 years is a storage period, not an extension of validity. When the original expiry date arrives, the miles expire as before. Second, to combine them with Korean Air miles, a member must convert the entire Asiana balance. Partial conversion is not allowed, and a conversion cannot be reversed. Third, the conversion rate depends on how the miles were earned: 1 to 1 for miles earned by flying, and 1 to 0.82 for miles earned through partners such as credit cards. A card-earned balance of 100,000 miles becomes 82,000.

| Using Asiana miles | Conditions | Watch out for |
| --- | --- | --- |
| Spend as they are | Award tickets, upgrades and mixed payments on routes Korean Air operates | Asiana redemption rates; validity is not extended |
| Convert to SKYPASS | 1 to 1 for flight earnings, 1 to 0.82 for partner earnings | Whole balance at once, cannot be reversed |
| Automatic conversion after 10 years | Any remaining miles | Same rates; original expiry still applies |

The alliance changed as well. Asiana left Star Alliance at 23:59 on December 16. Tickets on Star Alliance members such as United Airlines and Lufthansa can no longer be issued with Asiana miles; members must convert to SKYPASS first. Elite status carried over automatically. Asiana Club Gold moved to Morning Calm, while Diamond and Diamond Plus (term) moved to the newly created Morning Calm Select.

## The price that moved in the same month

While the ticket stayed the same, the price moved. Ahead of the merger, Korean Air raised round-trip base fares on 11 U.S. routes by 50,000 to 350,000 won depending on booking class. The figures exclude fuel surcharges and taxes and use off-peak weekday travel. Economy S class on New York and Washington routes, held at 2.70 million won for years, became 3.05 million won, up 13.0%, and New York K class rose from 1.80 million to 2.05 million won, up 13.9%. S class to Los Angeles, San Francisco and Seattle went from 2.15 million to 2.40 million won, up 11.6%. Prestige C class rose by 300,000 won on all 11 routes (Dong-A Ilbo, Dec 9, 2026).

| Route and class (off-peak weekday round-trip base fare) | Before | December 2026 | Increase |
| --- | --- | --- | --- |
| New York, Washington economy S | 2.70m won | 3.05m won | 350,000 won (13.0%) |
| New York economy K | 1.80m won | 2.05m won | 250,000 won (13.9%) |
| Los Angeles, San Francisco, Seattle economy S | 2.15m won | 2.40m won | 250,000 won (11.6%) |
| New York, Washington peak-season S | 3.20m won | 3.55m won | 350,000 won (10.9%) |
| Prestige C on 11 U.S. routes | By route | By route | 300,000 won |

The burden grows for families. Four people flying round trip to New York in the same S class pay 1.4 million won more in base fares alone; on the Los Angeles route the extra is 1 million won. Including fuel surcharges and taxes, an off-peak weekday round trip in S class to New York rose from 3,063,200 won in February 2025 to 3,931,500 won this month, up 28.3%. The fuel surcharge climbing from 231,000 won to 755,600 won over the same period drove much of that (Woori Economy, Dec 9, 2026).

The timing stands out. When the Fair Trade Commission conditionally approved the merger in 2022, it required average fares on 40 routes to stay within the inflation rate and supply to be maintained. On 34 routes it added structural remedies, transferring traffic rights and takeoff and landing slots to other carriers. As many of those remedies were completed, the fare cap ended at the end of October this year. Data submitted to the National Assembly in October showed Korean Air's affiliated carriers holding more than 50% of capacity on 20 of the 26 international routes covered by the remedies, and 100% on New York (Dong-A Ilbo, Oct 12, 2026).

> "The fare adjustment does not use a dominant position created by the merger; it reflects changes in the environment such as oil prices, exchange rates, inflation and supply and demand in the global aviation market."
> — Korean Air, quoted by Dong-A Ilbo on Dec 9, 2026

The company said it lowered some low-fare booking classes by 50,000 to 250,000 won and is running discount promotions on major routes. Seoul Shinmun compared 99 economy booking classes on the 11 U.S. routes with June last year and found 52 higher, 40 unchanged and 7 lower (Seoul Shinmun, Dec 9, 2026). Because the cap applied to average fares rather than individual base fares, this round of increases alone does not establish a violation.

## What is left on the ticket

Passengers have little to do right away. Tickets already bought from Asiana can be flown without repurchase or any separate request. Changing the date or itinerary of a ticket bought directly on Asiana's website, however, requires a call to the Korean Air service center; it cannot be done online yet. Tickets bought from a travel agency or an online booking site go through the original seller. Miles not credited for Asiana flights taken before the merger can be claimed at a Korean Air service center from December 17.

Traces of the systems integration remain. From midnight to 10 a.m. on December 17, mileage lookups, award ticket issuance and seat upgrades were suspended on Korean Air's website and app (Chosun Ilbo). It was the moment when 38 years of status, miles and reservations moved into one company's account overnight. The two letters printed on the ticket changed; most of what the holder was entitled to stayed. What changed was the price list behind that ticket."""

ZH_BODY = """2026年12月17日，韩国国内外机场的出发信息屏上，“OZ”两个字母消失了。大韩航空当天完成与韩亚航空的合并程序，以“统合大韩航空”之名启航（大韩航空新闻室，2026-12-17）。距2020年11月决定收购已过去6年1个月，也是1988年以来延续的国内两大大型航空公司（FSC）双强格局在38年后落幕的一天。

![清晨机场出发层的场景。身穿冬季外套的旅客手拿纸质登机牌，抬头看着头顶的大型出发信息屏，玻璃幕墙外停着一架深蓝色尾翼的宽体客机。此照片为说明报道内容而生成的示意图，并非实际事件现场。](assets/img/articles/ke-asiana-integration-day1-20261217.jpg)

## 变了的东西和没变的东西

统合大韩航空拥有约230架飞机、约2.81万名员工，连接41个国家126个城市（以2026年底为准）。韩亚航空持有的66架飞机从当天起以大韩航空航班号执飞。机上餐食、餐具和机供品统一为大韩航空标准，尾翼的彩色条纹涂装将按维修日程依次更换。

预订已经完成迁移。韩亚航空的预订在11月2日至12月3日之间转换为KE航班号，旅客此前收到的英文字母加数字6位预订编号可以继续使用。出发和到达时间、机型、事先选好的座位也都保留。韩亚航空官网于16日晚11点关闭，现在访问会跳转至大韩航空网站（纽西斯通讯社，2026-12-17）。

| 项目 | 合并前 | 12月17日以后 |
| --- | --- | --- |
| 航班号 | 韩亚 OZ | 大韩航空 KE |
| 预订编号 | 6位字母与数字 | 继续使用 |
| 机场 | 仁川机场第2航站楼 | 不变，柜台与休息室统一为大韩航空 |
| 机上服务 | 韩亚标准 | 大韩航空标准（餐食、餐具、机供品） |
| 机体涂装 | 彩色尾翼 | 按航班计划依次更换 |
| 所属联盟 | 星空联盟（16日23时59分退出） | 天合联盟 |
| 规模 | 韩亚为独立法人 | 约230架飞机、约2.81万名员工、41国126城 |

## 里程保留十年，有效期不变

变化最大的是里程的记账方式。原有韩亚里程不会消失，将在大韩航空账户内单独管理十年。即使不转换，也可用于大韩航空自营所有航线的奖励机票、升舱，以及用里程支付最高40%票价的混合结算。兑换标准沿用韩亚航空的规则。仁川至纽约经济舱单程为淡季3.5万里程、旺季5.25万里程。

但附带三个条件。首先，十年是保管期，并非延长有效期。原到期日一到，里程照旧作废。其次，若要与大韩航空里程合并使用，必须将韩亚里程全部转换。不能只转不足的部分，也不能转回。第三，转换比例按累积途径不同：飞行累积为1比1，信用卡等合作累积为1比0.82。用信用卡攒下的10万里程将变成8.2万里程。

| 韩亚里程的用法 | 条件 | 注意事项 |
| --- | --- | --- |
| 直接使用 | 大韩航空自营航线的奖励机票、升舱、混合结算 | 沿用韩亚兑换标准，有效期不延长 |
| 转换为SKYPASS | 飞行累积1比1，合作累积1比0.82 | 必须全额转换，不可撤回 |
| 十年后自动转换 | 剩余里程 | 同一比例，仍按原有效期 |

航空联盟也变了。韩亚航空于16日晚11时59分退出星空联盟。美国联合航空、汉莎航空等星空联盟成员公司的机票，已不能用韩亚里程开具，必须转换为SKYPASS。精英会员等级自动承继：韩亚俱乐部金卡转为Morning Calm，钻石卡及有期限钻石卡Plus转为新设的Morning Calm Select。

## 同一个月上涨的价格

机票没变的时候，价格动了。大韩航空在合并前将美国11条航线的往返基础票价按预订舱位上调5万至35万韩元。这是不含燃油附加费和税费的淡季平日价格。纽约、华盛顿经济舱S舱多年维持270万韩元的票价变为305万韩元（13.0%），纽约K舱从180万韩元涨至205万韩元（13.9%）。洛杉矶、旧金山、西雅图S舱从215万韩元涨至240万韩元（11.6%）。商务舱C舱在11条航线上全部上调30万韩元（东亚日报，2026-12-09）。

| 航线与舱位（淡季平日往返基础票价） | 原价 | 2026年12月 | 涨幅 |
| --- | --- | --- | --- |
| 纽约、华盛顿经济舱S | 270万韩元 | 305万韩元 | 35万韩元（13.0%） |
| 纽约经济舱K | 180万韩元 | 205万韩元 | 25万韩元（13.9%） |
| 洛杉矶、旧金山、西雅图经济舱S | 215万韩元 | 240万韩元 | 25万韩元（11.6%） |
| 纽约、华盛顿旺季S | 320万韩元 | 355万韩元 | 35万韩元（10.9%） |
| 美国11条航线商务舱C | 按航线 | 按航线 | 30万韩元 |

以家庭为单位负担更大。四人同订S舱往返纽约，基础票价就多出140万韩元，洛杉矶多出100万韩元。若把燃油附加费和税费计入总额，纽约S舱淡季平日往返从2025年2月的306.32万韩元涨至本月393.15万韩元，涨幅28.3%。同期燃油附加费从23.1万韩元跃升至75.56万韩元，影响很大（我们经济新闻，2026-12-09）。

时点值得注意。公平交易委员会2022年附条件批准企业合并时，要求40条航线的平均票价涨幅控制在物价涨幅以内，并维持供给座位。34条航线还附加了将航权和起降时刻转让给其他航司的结构性纠正措施。随着相当一部分措施完成，票价上涨限制于今年10月底结束。今年10月提交国会的资料显示，在纠正措施对象的26条国际航线中，有20条大韩航空系航司的份额超过50%，纽约为100%（东亚日报，2026-10-12）。

> “票价调整并非利用企业合并带来的支配地位，而是反映油价、汇率、物价上涨以及全球航空市场供需等环境变化的措施。”
> —— 大韩航空，东亚日报 2026-12-09

公司表示，部分低价预订舱位下调了5万至25万韩元，主要航线也在进行折扣促销。首尔新闻将美国11条航线经济舱99个预订舱位与去年6月比较，52个上涨、40个持平、7个下调（首尔新闻，2026-12-09）。由于票价上涨限制以平均票价为基准而非单个基础票价，仅凭此次上调无法断定是否违反纠正措施。

## 留在机票上的东西

旅客眼下要做的事不多。已购买的韩亚机票无需重新购买或另行申请即可登机。只是若要更改在韩亚官网直接购买的机票日期或行程，需拨打大韩航空服务中心电话，无法在线办理。通过旅行社或预订平台购买的机票，向原购买处咨询。合并前乘坐韩亚航班却未累积的里程，从17日起可向大韩航空服务中心申请。

系统整合的痕迹也留了下来。17日0时至上午10时，大韩航空官网和App的里程查询、奖励机票开具和升舱暂停（据朝鲜日报报道）。38年间累积的会员等级、里程和预订在一夜之间转入一家公司的账户。机票上印的两个字母变了，持票人的大部分权益原样保留。变的是那张票的价目表。"""

JA_BODY = """2026年12月17日、韓国国内外の空港の出発案内板から「OZ」の二文字が消えた。大韓航空はこの日、アシアナ航空との合併手続きを終え、「統合大韓航空」として出発した（大韓航空ニュースルーム、2026-12-17）。2020年11月の買収決議から6年1か月、1988年から続いた国内大手航空会社（FSC）2強体制が38年で終わった日である。

![早朝の空港出発フロア。冬のコートを着た旅客が紙の搭乗券を手に、頭上の大型出発案内板を見上げている。ガラス壁の向こうには濃紺の尾翼を持つ大型旅客機がゲートに停まっている。この写真は記事の内容を説明するために生成したイメージで、実際の現場ではない。](assets/img/articles/ke-asiana-integration-day1-20261217.jpg)

## 変わったもの、変わらないもの

統合大韓航空は航空機約230機、従業員約2万8,100人、41か国126都市を結ぶ航空会社になった（2026年末基準）。アシアナが保有していた機体66機はこの日から大韓航空の便名で運航する。機内食と食器、アメニティは大韓航空基準に統一され、尾翼の色とりどりのデザインは整備日程に合わせて順次塗り替えられる。

予約はすでに移行していた。アシアナの予約は11月2日から12月3日までにKE便名へ切り替えられ、利用者が案内された英数字6桁の予約番号はそのまま使える。出発・到着時刻、機種、事前に選んだ座席も維持される。アシアナのホームページは16日午後11時に閉鎖され、今はアクセスすると大韓航空のサイトへ転送される（ニューシス、2026-12-17）。

| 項目 | 統合前 | 12月17日以降 |
| --- | --- | --- |
| 便名 | アシアナ OZ | 大韓航空 KE |
| 予約番号 | 英数字6桁 | そのまま使用 |
| 空港 | 仁川空港第2旅客ターミナル | 変更なし、カウンターとラウンジは大韓航空に一本化 |
| 機内サービス | アシアナ基準 | 大韓航空基準（機内食・食器・アメニティ） |
| 機体塗装 | カラフルな尾翼 | 運航日程に合わせ順次塗り替え |
| 所属アライアンス | スターアライアンス（16日23時59分脱退） | スカイチーム |
| 規模 | アシアナは別法人 | 約230機、約2万8,100人、41か国126都市 |

## マイルは10年、有効期限はそのまま

最も大きく変わったのはマイルの会計だ。既存のアシアナマイルは消えず、大韓航空のアカウント内で10年間別に管理される。交換しなくても、大韓航空が自社運航する全路線の特典航空券、座席アップグレード、運賃の最大40%をマイルで支払う複合決済に使える。必要マイルはアシアナの基準による。仁川〜ニューヨークのエコノミー片道はオフシーズン3万5,000マイル、ピーク時5万2,500マイルだ。

ただし三つの条件が付く。まず10年は保管期間であり、有効期限の延長ではない。本来の期限が来ればマイルはそのまま失効する。次に、大韓航空のマイルと合算するにはアシアナマイルを全額交換しなければならない。不足分だけの交換も、元に戻すこともできない。三つ目に、交換比率は積算経路で分かれる。搭乗で貯めた分は1対1、クレジットカードなど提携で貯めた分は1対0.82。カードで貯めた10万マイルは8万2,000マイルになる。

| アシアナマイルの使い方 | 条件 | 注意点 |
| --- | --- | --- |
| そのまま使う | 大韓航空自社運航路線の特典航空券・アップグレード・複合決済 | アシアナ基準、有効期限は延びない |
| SKYPASSへ交換 | 搭乗分1対1、提携分1対0.82 | 全額一括、取り消し不可 |
| 10年後に自動交換 | 残ったマイル | 同じ比率、元の有効期限のまま |

アライアンスも変わった。アシアナは16日午後11時59分にスターアライアンスを脱退した。ユナイテッド航空やルフトハンザなどスターアライアンス加盟社の航空券は、アシアナマイルではもう発券できず、SKYPASSへ交換する必要がある。上級会員資格は自動承継された。アシアナクラブのゴールドはモーニングカームへ、ダイヤモンドと期間制ダイヤモンドプラスは新設のモーニングカームセレクトへ移った。

## 同じ月に上がった値段

航空券はそのままの間に、値段は動いた。大韓航空はアシアナ統合を前に、米国11路線の往復基本運賃を予約クラス別に5万〜35万ウォン引き上げた。燃油サーチャージと税金を除くオフシーズン平日の基準だ。ニューヨーク・ワシントンのエコノミーSクラスは長年270万ウォンだった運賃が305万ウォン（13.0%）となり、ニューヨークKクラスは180万ウォンから205万ウォン（13.9%）に上がった。ロサンゼルス・サンフランシスコ・シアトルのSクラスは215万ウォンから240万ウォン（11.6%）。プレステージCクラスは11路線すべてで30万ウォン引き上げられた（東亜日報、2026-12-09）。

| 路線・クラス（オフシーズン平日往復基本運賃） | 従来 | 2026年12月 | 引き上げ |
| --- | --- | --- | --- |
| ニューヨーク・ワシントン エコノミーS | 270万ウォン | 305万ウォン | 35万ウォン（13.0%） |
| ニューヨーク エコノミーK | 180万ウォン | 205万ウォン | 25万ウォン（13.9%） |
| ロサンゼルス・サンフランシスコ・シアトル エコノミーS | 215万ウォン | 240万ウォン | 25万ウォン（11.6%） |
| ニューヨーク・ワシントン ピークS | 320万ウォン | 355万ウォン | 35万ウォン（10.9%） |
| 米国11路線 プレステージC | 路線別 | 路線別 | 30万ウォン |

家族単位では負担がさらに大きい。同じSクラスで4人がニューヨークを往復すると基本運賃だけで140万ウォン、ロサンゼルスは100万ウォン増える。燃油サーチャージと税金を含む総額では、ニューヨークSクラスのオフシーズン平日往復は2025年2月の306万3,200ウォンから今月393万1,500ウォンへ28.3%上がった。同じ期間に燃油サーチャージが23万1,000ウォンから75万5,600ウォンへ跳ね上がった影響が大きい（ウリ経済新聞、2026-12-09）。

タイミングが目に留まる。公正取引委員会は2022年に企業結合を条件付きで承認する際、40路線の平均運賃の引き上げ幅を物価上昇率以内に抑え、供給座席を維持するよう求めた。34路線には運航権と発着枠（スロット）を他社へ移す構造的是正措置が付いた。こうした措置の多くが完了し、運賃引き上げ制限は今年10月末に終わった。今年10月に国会へ提出された資料では、是正措置の対象となる国際線26路線のうち20路線で大韓航空系のシェアが50%を超え、ニューヨークは100%だった（東亜日報、2026-10-12）。

> 「運賃調整は企業結合による支配的地位を利用したものではなく、油価・為替・物価上昇およびグローバル航空市場の需給など環境変化を反映した措置だ」
> —— 大韓航空、東亜日報 2026-12-09

会社は一部の低価格予約クラスを5万〜25万ウォン下げ、主要路線で割引プロモーションを実施していると説明した。ソウル新聞が米国11路線のエコノミー99予約クラスを昨年6月と比べたところ、52が上昇、40が同水準、7が下落した（ソウル新聞、2026-12-09）。運賃引き上げ制限は個別の基本運賃ではなく平均運賃を基準に適用されたため、今回の引き上げだけで是正措置違反かどうかを断じることはできない。

## 航空券に残ったもの

利用者がすぐにすべきことは多くない。すでに買ったアシアナの航空券は再購入や別途の申請なしでそのまま搭乗できる。ただしアシアナのホームページで直接買った航空券の日付や旅程を変更するには、オンラインではなく大韓航空のサービスセンターに電話する必要がある。旅行会社や予約サイトで買った航空券は従来の購入先に問い合わせる。統合前にアシアナ便に乗って積算できなかったマイルは、17日から大韓航空サービスセンターに申請すればよい。

システム統合の跡も残った。17日0時から午前10時まで、大韓航空のホームページとアプリでマイル照会、特典航空券の発券、座席アップグレードが止まった（朝鮮日報報道）。38年間積み上がった会員資格とマイル、予約が一夜にして一社のアカウントへ移った場面だった。航空券に印字された二文字は変わり、券を持つ人の取り分はほとんどそのまま残った。変わったのは、その券の価格表だった。"""


def sources(lang):
    if lang == "en":
        return [
            {"name": "Korean Air Newsroom — Integrated Korean Air launches on December 17, 2026", "url": "https://news.koreanair.com/2026%eb%85%84-12%ec%9b%94-17%ec%9d%bc-%ed%86%b5%ed%95%a9-%eb%8c%80%ed%95%9c%ed%95%ad%ea%b3%b5-%ec%b6%9c%eb%b2%94-%eb%8c%80%ed%95%9c%eb%af%bc%ea%b5%ad-%ed%95%ad%ea%b3%b5%ec%82%b0%ec%97%85/", "date": "2026-12-17", "note": "Six years and one month after the November 2020 acquisition decision; about 230 aircraft, about 28,100 employees, 126 cities in 41 countries; OZ changed to KE; six-character reservation numbers kept; Terminal 2 and lounges unified; in-flight service standardized; livery repainted in stages; timeline including the FTC mileage approval on Sept 15, 2026 and AOC approval on Dec 16."},
            {"name": "Newsis via Financial News — Ten questions and answers on day one of the integrated Korean Air", "url": "https://www.fnnews.com/news/202612171613249302", "date": "2026-12-17", "note": "Asiana website closed at 23:00 and call center at 22:00 on Dec 16; existing tickets valid; 66 Asiana aircraft flying under KE codes; Korean Air meals and amenities; Asiana miles held separately for 10 years; conversion 1 to 1 for flight miles and 1 to 0.82 for partner miles; no partial conversion and no reversal; automatic conversion after 10 years; Incheon-New York one-way economy 35,000 miles off-peak and 52,500 peak; elite status mapping; Star Alliance exit at 23:59 on Dec 16."},
            {"name": "Yonhap News — Korean Air absorbs Asiana and takes off as one airline", "url": "https://www.yna.co.kr/view/AKR20261216154000003", "date": "2026-12-17", "note": "Six years and one month; OZ to KE with advance flight-number work; six-character reservation number; counters and lounges unified; 10-year use of Asiana miles and conversion rates."},
            {"name": "Dong-A Ilbo — Korean Air raised U.S. fares by up to 350,000 won before the merger", "url": "https://www.donga.com/news/Economy/article/all/20261209/135165510/1", "date": "2026-12-09", "note": "11 U.S. routes up 50,000-350,000 won in off-peak weekday round-trip base fares; New York and Washington S class 2.70m to 3.05m won (13.0%); New York K 1.80m to 2.05m won (13.9%); Los Angeles, San Francisco and Seattle S 2.15m to 2.40m won (11.6%); peak season 3.20m to 3.55m won; Prestige C up 300,000 won on all 11 routes; four-person family pays 1.4m won more; fare cap ended in late October; Korean Air statement quoted."},
            {"name": "Seoul Shinmun — Korean Air's U.S. fare increases", "url": "https://www.seoul.co.kr/news/economy/industry/2026/12/09/20261209500132", "date": "2026-12-09", "note": "Of 99 economy booking classes on 11 U.S. routes, 52 rose, 40 were unchanged and 7 fell; increases of 50,000 to 350,000 won; Honolulu 1.85m to 2.10m won."},
            {"name": "Woori Economy — Korean Air raises U.S. fares; New York up 350,000 won", "url": "https://woorieconomy.com/View.aspx?No=4350508", "date": "2026-12-09", "note": "New York S class off-peak weekday round trip including surcharges and taxes 3,063,200 won in Feb 2025 to 3,931,500 won in Dec 2026, up 28.3%; fuel surcharge 231,000 to 755,600 won; Los Angeles 2,471,200 to 3,198,700 won, up 29.4%; FTC remedies on 40 routes and 34 structural measures."},
            {"name": "Dong-A Ilbo — Korean Air above 50% on 20 of 26 international routes", "url": "https://www.donga.com/news/Economy/article/all/20261011/134821457/2", "date": "2026-10-12", "note": "2022 conditional approval with structural remedies; affiliated carriers above 50% on 20 of 26 routes; New York 100%; 11 routes completed by October 2026, ending the fare cap."},
            {"name": "Focus Times — Asiana miles usable without conversion", "url": "https://focustimes.co.kr/View.aspx?No=4362442", "date": "2026-12-17", "note": "10-year separate management; conversion rates; FTC approval conditions requiring award-seat performance at or above 2024 levels for 10 years and 2023 levels on long-haul routes."},
        ]
    if lang == "zh":
        return [
            {"name": "大韩航空新闻室 — 2026年12月17日“统合大韩航空”启航", "url": "https://news.koreanair.com/2026%eb%85%84-12%ec%9b%94-17%ec%9d%bc-%ed%86%b5%ed%95%a9-%eb%8c%80%ed%95%9c%ed%95%ad%ea%b3%b5-%ec%b6%9c%eb%b2%94-%eb%8c%80%ed%95%9c%eb%af%bc%ea%b5%ad-%ed%95%ad%ea%b3%b5%ec%82%b0%ec%97%85/", "date": "2026-12-17", "note": "2020年11月收购决议后6年1个月；约230架飞机、约2.81万名员工、41国126城；OZ全面改为KE；6位预订编号保留；第2航站楼与休息室统一；机上服务统一；涂装依次更换；含2026-09-15公平交易委员会批准里程方案、2026-12-16取得AOC等日程。"},
            {"name": "纽西斯通讯社（通过每日经济TV/财经新闻）— 统合大韩航空启航首日十问十答", "url": "https://www.fnnews.com/news/202612171613249302", "date": "2026-12-17", "note": "韩亚网站16日23时、电话预订中心22时关闭；已购机票无需重买；韩亚66架飞机以KE航班号执飞；餐食与机供品按大韩航空标准；韩亚里程单独保管10年；飞行累积1比1、合作累积1比0.82；不可部分转换、不可撤回；10年后自动转换；仁川至纽约经济舱单程淡季3.5万、旺季5.25万里程；会员等级承继；16日23时59分退出星空联盟。"},
            {"name": "韩联社 — 大韩航空吸收韩亚航空后启航", "url": "https://www.yna.co.kr/view/AKR20261216154000003", "date": "2026-12-17", "note": "6年1个月；OZ改为KE并提前完成航班号转换；6位预订编号；柜台与休息室统一；里程10年使用与转换比例。"},
            {"name": "东亚日报 — 合并前大韩航空美国航线票价最高上调35万韩元", "url": "https://www.donga.com/news/Economy/article/all/20261209/135165510/1", "date": "2026-12-09", "note": "美国11条航线淡季平日往返基础票价上调5万至35万韩元；纽约、华盛顿S舱270万→305万韩元（13.0%）；纽约K舱180万→205万韩元（13.9%）；洛杉矶、旧金山、西雅图S舱215万→240万韩元（11.6%）；旺季320万→355万韩元；商务舱C全部上调30万韩元；四人家庭多付140万韩元；10月底票价限制结束；引用大韩航空说明。"},
            {"name": "首尔新闻 — 大韩航空美国航线票价上调", "url": "https://www.seoul.co.kr/news/economy/industry/2026/12/09/20261209500132", "date": "2026-12-09", "note": "美国11条航线经济舱99个预订舱位中52个上涨、40个持平、7个下调；上调幅度5万至35万韩元；檀香山185万→210万韩元。"},
            {"name": "我们经济新闻 — 大韩航空上调美国主要航线票价，纽约上涨35万韩元", "url": "https://woorieconomy.com/View.aspx?No=4350508", "date": "2026-12-09", "note": "含燃油附加费与税费的纽约S舱淡季平日往返从2025年2月306.32万韩元涨至2026年12月393.15万韩元，涨幅28.3%；燃油附加费23.1万→75.56万韩元；洛杉矶247.12万→319.87万韩元，涨幅29.4%；40条航线纠正措施与34项结构性措施。"},
            {"name": "东亚日报 — 国际线26条中20条大韩航空系份额超过50%", "url": "https://www.donga.com/news/Economy/article/all/20261011/134821457/2", "date": "2026-10-12", "note": "2022年附条件批准并附加结构性纠正措施；26条国际线中20条份额超过50%；纽约100%；截至2026年10月11条完成，票价限制解除。"},
            {"name": "焦点时报 — 韩亚里程无需转换即可使用", "url": "https://focustimes.co.kr/View.aspx?No=4362442", "date": "2026-12-17", "note": "10年单独管理；转换比例；公平交易委员会批准条件（10年奖励座位实绩不低于2024年合计水平，长途不低于2023年水平）。"},
        ]
    return [
        {"name": "大韓航空ニュースルーム — 2026年12月17日「統合大韓航空」出発", "url": "https://news.koreanair.com/2026%eb%85%84-12%ec%9b%94-17%ec%9d%bc-%ed%86%b5%ed%95%a9-%eb%8c%80%ed%95%9c%ed%95%ad%ea%b3%b5-%ec%b6%9c%eb%b2%94-%eb%8c%80%ed%95%9c%eb%af%bc%ea%b5%ad-%ed%95%ad%ea%b3%b5%ec%82%b0%ec%97%85/", "date": "2026-12-17", "note": "2020年11月の買収決議から6年1か月、約230機・約2万8,100人・41か国126都市、OZからKEへの全面変更、6桁予約番号の維持、第2ターミナルとラウンジの一本化、機内サービスの統一、塗装の順次変更、2026-09-15の公正取引委員会マイル統合案承認・12-16のAOC承認などの日程。"},
        {"name": "ニューシス（フィナンシャルニュース）— 統合大韓航空 出発初日の10問10答", "url": "https://www.fnnews.com/news/202612171613249302", "date": "2026-12-17", "note": "アシアナのウェブ・アプリは16日23時、電話予約センターは22時に終了、既存券は再購入不要、アシアナ機66機がKE便名で運航、機内食・食器・アメニティは大韓航空基準、アシアナマイルは10年間別管理、交換比率は搭乗1対1・提携1対0.82、部分交換不可・取消不可、10年後に自動交換、仁川〜ニューヨーク片道エコノミー3万5,000マイル（オフシーズン）、上級会員の承継、16日23時59分のスターアライアンス脱退。"},
        {"name": "聯合ニュース — アシアナを吸収した統合大韓航空が出発", "url": "https://www.yna.co.kr/view/AKR20261216154000003", "date": "2026-12-17", "note": "6年1か月、OZからKEへの変更と事前の便名作業、6桁予約番号、カウンター・ラウンジの一本化、マイル10年使用と交換比率。"},
        {"name": "東亜日報 — 統合前の大韓航空、米国路線運賃を最大35万ウォン引き上げ", "url": "https://www.donga.com/news/Economy/article/all/20261209/135165510/1", "date": "2026-12-09", "note": "米国11路線のオフシーズン平日往復基本運賃を5万〜35万ウォン引き上げ、ニューヨーク・ワシントンS 270万→305万ウォン（13.0%）、ニューヨークK 180万→205万ウォン（13.9%）、ロサンゼルス・サンフランシスコ・シアトルS 215万→240万ウォン（11.6%）、ピーク320万→355万ウォン、プレステージCは全11路線30万ウォン、4人家族で140万ウォン増、10月末に運賃制限終了、大韓航空の説明を引用。"},
        {"name": "ソウル新聞 — 大韓航空の米国路線運賃引き上げ", "url": "https://www.seoul.co.kr/news/economy/industry/2026/12/09/20261209500132", "date": "2026-12-09", "note": "米国11路線のエコノミー99予約クラスのうち52が上昇、40が同水準、7が下落、引き上げ幅5万〜35万ウォン、ホノルル185万→210万ウォン。"},
        {"name": "ウリ経済新聞 — 大韓航空、米国主要路線の運賃引き上げ…ニューヨーク35万ウォン上昇", "url": "https://woorieconomy.com/View.aspx?No=4350508", "date": "2026-12-09", "note": "燃油サーチャージと税金を含むニューヨークSクラスのオフシーズン平日往復が2025年2月306万3,200ウォンから2026年12月393万1,500ウォンへ28.3%上昇、燃油サーチャージ23万1,000→75万5,600ウォン、ロサンゼルス247万1,200→319万8,700ウォン（29.4%）、40路線の是正措置と34の構造的措置。"},
        {"name": "東亜日報 — 国際線26路線のうち20路線で大韓航空系シェア50%超", "url": "https://www.donga.com/news/Economy/article/all/20261011/134821457/2", "date": "2026-10-12", "note": "2022年の条件付き承認と構造的是正措置、26路線中20路線でシェア50%超、ニューヨーク100%、2026年10月時点で11路線が完了し運賃制限が解除。"},
        {"name": "フォーカスタイムズ — アシアナマイルは交換なしでも使える", "url": "https://focustimes.co.kr/View.aspx?No=4362442", "date": "2026-12-17", "note": "10年間の別管理、交換比率、公正取引委員会の承認条件（10年間の特典座席搭乗実績を2024年合算以上、長距離は2023年水準以上に維持）。"},
    ]


def factcheck(lang):
    if lang == "en":
        return {
            "title": "Fact check & sources",
            "note": "Checked against Korean Air's official newsroom release, same-day reports by Newsis and Yonhap, fare analyses by Dong-A Ilbo, Seoul Shinmun and Woori Economy, and Dong-A Ilbo's report on data submitted to the National Assembly. Verified: launch on Dec 17, 2026; six years and one month after the Nov 2020 decision; about 230 aircraft, about 28,100 employees, 126 cities in 41 countries; 66 Asiana aircraft flying under KE codes; six-character reservation numbers retained; Incheon Terminal 2 retained; Asiana website closed at 23:00 on Dec 16; Star Alliance exit at 23:59 on Dec 16; 10-year separate mileage management, 1-to-1 and 1-to-0.82 conversion, all-or-nothing and irreversible, no validity extension; 35,000 miles one-way Incheon-New York economy off-peak; 11 U.S. routes up 50,000-350,000 won; New York S 2.70m to 3.05m won; 1.4m won more for four people; 28.3% rise in total price; fare cap ended in late October 2026; affiliated carriers above 50% on 20 of 26 routes. Not verified: whether average fares now comply with the FTC remedies, since the cap applied to averages and ended in October; actual selling prices, which vary by booking time, discounts and surcharges; exceptions in the elite status mapping; the exact end time of the morning system freeze, reported as 10 a.m. by Chosun Ilbo. The photograph is an illustration generated to explain the story and is not a picture of the actual event or of any particular airline group.",
        }
    if lang == "zh":
        return {
            "title": "事实核查与来源",
            "note": "对照了大韩航空官方新闻室发布、纽西斯与韩联社当日报道、东亚日报·首尔新闻·我们经济新闻的票价分析，以及东亚日报对国会提交资料的报道。已确认：2026年12月17日启航；2020年11月决议后6年1个月；约230架飞机、约2.81万名员工、41国126城；韩亚66架飞机以KE航班号执飞；保留6位预订编号；仁川第2航站楼不变；韩亚网站16日23时关闭；16日23时59分退出星空联盟；里程10年单独管理、1比1与1比0.82转换、全额且不可撤回、不延长有效期；仁川至纽约经济舱单程淡季3.5万里程；美国11条航线上调5万至35万韩元；纽约S舱270万→305万韩元；四人多付140万韩元；总额上涨28.3%；票价限制于2026年10月底结束；26条航线中20条份额超过50%。未确认：平均票价目前是否符合公平交易委员会纠正措施（限制以平均票价为基准且已于10月底结束）、实际售价（随出票时间、折扣与燃油附加费变化）、会员等级承继的例外、17日上午系统限制的确切结束时间（朝鲜日报报道为10时）。文中照片为说明报道而生成的示意图，并非实际事件现场或特定航空公司的照片。",
        }
    return {
        "title": "ファクトチェックと出典",
        "note": "大韓航空の公式ニュースルーム発表、ニューシスと聯合ニュースの当日報道、東亜日報・ソウル新聞・ウリ経済新聞の運賃分析、国会提出資料を扱った東亜日報の報道と突き合わせた。確認した値：2026年12月17日の出発、2020年11月の決議から6年1か月、約230機・約2万8,100人・41か国126都市、アシアナ機66機がKE便名で運航、6桁予約番号の維持、仁川第2ターミナルの維持、アシアナのウェブが16日23時に終了、16日23時59分のスターアライアンス脱退、マイルの10年間別管理・搭乗1対1と提携1対0.82の交換・全額一括で取消不可・有効期限の延長なし、仁川〜ニューヨーク片道エコノミー3万5,000マイル（オフシーズン）、米国11路線で5万〜35万ウォンの引き上げ、ニューヨークS 270万→305万ウォン、4人で140万ウォン増、総額28.3%上昇、運賃制限が2026年10月末に終了、26路線中20路線でシェア50%超。確認できていないこと：現在の平均運賃が公正取引委員会の是正措置を守っているか（平均基準で10月末に制限が終了しており判断資料がない）、実際の販売価格（発券時点・割引・燃油サーチャージで変わる）、上級会員承継の例外、17日午前のシステム制限の正確な終了時刻（朝鮮日報報道では10時）。本文の写真は記事を説明するために生成したイメージで、実際の現場や特定航空会社の写真ではない。",
    }


doc = {
    "articleId": AID,
    "lang": ["en", "zh", "ja"],
    "sourceHash": HASH,
    "generatedAt": "2026-12-17T23:15:00+09:00",
    "note": "2026-12-17 23:15 커뮤니티 핫이슈 회차 — 통합 대한항공 출범 첫날(OZ→KE, 마일리지 10년, 미국 노선 운임 35만 원). en/zh/ja 직접 원고.",
    "en": {
        "title": "38 years, 10 years, 350,000 won — the three numbers left on the day OZ disappeared",
        "deck": "On December 17 Asiana's flight code OZ became KE. The six-character reservation number still works, Asiana miles are held separately for 10 years but their expiry is not extended, and round-trip fares to the United States rose by up to 350,000 won the same month. What passengers kept on day one was the ticket; what changed was the bill behind it.",
        "summary": [
            "Korean Air completed its merger with Asiana Airlines on December 17, 2026 and launched as the integrated carrier, six years and one month after the November 2020 acquisition decision. The two-full-service-carrier structure that began in 1988 ended after 38 years. The airline has about 230 aircraft, about 28,100 employees and 126 cities in 41 countries, and the 66 aircraft Asiana owned fly under Korean Air codes from that day.",
            "The six-character reservation number, seats and schedule stay the same. Asiana miles are managed separately for 10 years and can be used without conversion for award tickets, upgrades and mixed payments covering up to 40% of a fare on routes Korean Air operates. Validity is not extended, conversion is 1 to 1 for flight miles and 1 to 0.82 for partner miles, and only the whole balance can be converted, once, without reversal.",
            "Korean Air raised round-trip base fares on 11 U.S. routes by 50,000 to 350,000 won that month. New York economy S class went from 2.70 million to 3.05 million won, a family of four pays 1.4 million won more, and the total price including surcharges rose 28.3% in a year. The Fair Trade Commission's fare cap ended in late October 2026.",
        ],
        "tags": ["Korean Air", "Asiana Airlines", "Korean Air Asiana merger", "OZ KE", "SKYPASS", "Asiana miles",
                 "Star Alliance", "air fares", "Fair Trade Commission", "Incheon International Airport"],
        "body": EN_BODY,
        "sources": sources("en"),
        "factCheck": factcheck("en"),
        "author": "INSIGHT BRIEF Editorial Desk",
        "authorRole": "Economy & Finance Desk",
        "cover": {"label": "Korean Air-Asiana merger", "word": "38 yrs"},
        "readMinutes": 7,
    },
    "zh": {
        "title": "38年、10年、35万韩元 — OZ消失那天留下的三个数字",
        "deck": "12月17日，韩亚航空的航班号OZ变为KE。6位预订编号照旧使用；韩亚里程单独保管十年，但有效期不延长；同月美国航线往返票价最高上调35万韩元。启航首日，旅客留下的是那张机票，改变的是机票背后的价目表。",
        "summary": [
            "大韩航空于2026年12月17日完成与韩亚航空的合并程序，以统合大韩航空启航，距2020年11月的收购决议已过去6年1个月。1988年以来延续的两大大型航空公司双强格局在38年后落幕。公司拥有约230架飞机、约2.81万名员工，连接41国126城，韩亚持有的66架飞机从当天起以大韩航空航班号执飞。",
            "6位预订编号、座位和时刻表保持不变。韩亚里程单独管理十年，即使不转换，也可用于大韩航空自营航线的奖励机票、升舱，以及最高支付票价40%的混合结算。有效期不延长，转换比例为飞行累积1比1、合作累积1比0.82，且只能全额转换一次、不可撤回。",
            "同月大韩航空将美国11条航线的往返基础票价上调5万至35万韩元。纽约经济舱S舱从270万韩元涨至305万韩元，四口之家多付140万韩元，含附加费的总额一年上涨28.3%。公平交易委员会的票价上涨限制已于2026年10月底结束。",
        ],
        "tags": ["大韩航空", "韩亚航空", "统合大韩航空", "OZ KE", "SKYPASS", "韩亚里程",
                 "星空联盟", "航空票价", "公平交易委员会", "仁川国际机场"],
        "body": ZH_BODY,
        "sources": sources("zh"),
        "factCheck": factcheck("zh"),
        "author": "INSIGHT BRIEF 编辑部",
        "authorRole": "经济·金融组",
        "cover": {"label": "大韩航空·韩亚合并", "word": "38年"},
        "readMinutes": 7,
    },
    "ja": {
        "title": "38年、10年、35万ウォン — OZが消えた日に残った三つの数字",
        "deck": "12月17日、アシアナ航空の便名OZはKEになった。6桁の予約番号はそのまま使え、アシアナマイルは10年間別に保管されるが有効期限は延びない。同じ月、米国路線の往復運賃は最大35万ウォン上がった。統合初日に利用者に残ったのは航空券で、変わったのはその券の値札だった。",
        "summary": [
            "大韓航空は2026年12月17日、アシアナ航空との合併手続きを終え統合大韓航空として出発した。2020年11月の買収決議から6年1か月、1988年から続いた国内大手航空会社2強体制は38年で終わった。航空機約230機、従業員約2万8,100人、41か国126都市の規模で、アシアナが保有した機体66機はこの日から大韓航空の便名で運航する。",
            "6桁の予約番号、座席、時刻はそのまま。アシアナマイルは10年間別に管理され、交換しなくても大韓航空の自社運航路線の特典航空券、アップグレード、運賃の最大40%を支払う複合決済に使える。有効期限は延びず、交換比率は搭乗分1対1・提携分1対0.82で、全額を一度にしか交換できず取り消せない。",
            "同じ月、大韓航空は米国11路線の往復基本運賃を5万〜35万ウォン引き上げた。ニューヨークのエコノミーSは270万ウォンから305万ウォンになり、4人家族は140万ウォンを多く負担する。サーチャージを含む総額は1年で28.3%上がった。公正取引委員会の運賃引き上げ制限は2026年10月末に終わっている。",
        ],
        "tags": ["大韓航空", "アシアナ航空", "統合大韓航空", "OZ KE", "SKYPASS", "アシアナマイル",
                 "スターアライアンス", "航空運賃", "公正取引委員会", "仁川国際空港"],
        "body": JA_BODY,
        "sources": sources("ja"),
        "factCheck": factcheck("ja"),
        "author": "インサイトブリーフ編集部",
        "authorRole": "経済・金融班",
        "cover": {"label": "大韓航空・アシアナ統合", "word": "38年"},
        "readMinutes": 7,
    },
}

path = os.path.join(ROOT, "data", "i18n-articles", AID + ".json")
json.dump(doc, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("wrote", path, "sourceHash", HASH)
for lang in ("en", "zh", "ja"):
    print(lang, "body chars", len(doc[lang]["body"]))
