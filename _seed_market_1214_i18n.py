#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 시장 갱신에서 새로 쓴 한국어 문장의 en/ja/zh 고정 번역을 캐시에 넣습니다.

기계번역이 긴 문단에서 숫자와 문장을 흘려(예: '2014년', '2020년', '精算家') 사실이
틀어지므로, 새로 쓴 문장만 사람이 직접 옮겨 캐시에 고정합니다.
"""
import json, os

ROOT = os.path.abspath(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "tools", "i18n_cache.json")

KO = {}

KO["asOfNote"] = json.load(open(os.path.join(ROOT, "data", "market.json"), encoding="utf-8"))["asOfNote"]
_m = json.load(open(os.path.join(ROOT, "data", "market.json"), encoding="utf-8"))
KO["summary"] = _m["periods"]["daily"]["summary"]
for r in _m["oilFx"]:
    if r["code"] in ("BTC", "ETH", "USD/KRW", "JPY/KRW", "CNY/KRW"):
        KO["note:" + r["code"]] = r["note"]

TR = {}

TR["en"] = {
"asOfNote": "As of 11:20 a.m. on Monday, December 14 (KST). No new settlement prices were published over the weekend, so oil (12/11 settlement), base metals (12/11 official prices), precious metals (12/11 New York close), Chinese spot prices (12/11), shipping and grains keep their 12/11 (Friday) values; only crypto, which trades 24 hours a day, was updated to CoinGecko prices at 11:20 on 12/14 — bitcoin $47,391 (down 1.07% in 24 hours) and ether $1,467.69 (up 0.02%). Since 12/12 the FX reference is Hana Bank's final quoted base rate for the day, so the 12/11 21:10 quote stands (USD/KRW 1,327.50, JPY100/KRW 822.67, CNY/KRW 198.54). The 12/14 quote is not final yet (that comes after 21:00), so the table does not carry it. During the 12/14 session, however, Hana Bank's quote fell to 1,320.40 won per dollar at 11:16 (160th quote of the day), 7.10 won below the 12/11 final, and the Seoul FX market opened at 1,328.50 won and traded in the 1,323 range — year-end exporter selling, a softer dollar after the oil slump and recovering risk appetite all pulled it lower (dollar index 105.51). Oil rebounded from four-month lows in Asian electronic trading on 12/14, with Brent February at $85.42 (+0.8%) and WTI January at $77.71 (+0.7%): Yemen's Houthis said they attacked Saudi Arabia's Jeddah port and a pumping station on the east-west oil pipeline, reviving supply concerns, and the IEA's cut of its 2027 surplus forecast to 2.5 million barrels a day helped the rebound as well (the table holds settlement prices, so these intraday moves are not shown). Gold, silver, copper, aluminium and grains also keep their 12/11 closes. SunSirs Chinese spot prices and the 100ppi eight-industry daily moves are latest for 12/11. PPS release prices (12/11 notice), KOMIS (12/11), Petronet (12/11) and the 16 items from the Ministry of Trade, Industry and Energy (12/3–12/11) had no new publication, so earlier values and their reference dates stand.",
"summary": "Monday, December 14. With no new settlement prices over the weekend, oil, base metals, precious metals, grains and shipping are still based on Friday 12/11 closes. In Asian trading on 12/14 oil rebounded from four-month lows — Brent February at $85.42 (+0.8%), WTI January at $77.71 (+0.7%) — on Houthi attacks on Saudi Arabia's Jeddah port and a pipeline pumping station and on the IEA's smaller 2027 surplus forecast. The won kept strengthening: Hana Bank's intraday quote fell to 1,320.40 won per dollar (11:16, 160th quote) and the Seoul market opened at 1,328.50 won before trading in the 1,323 range (the table's FX is the 12/11 final quote of 1,327.50 until the 12/14 final is published). On 12/11 closes, Brent was $84.77 (−6.00%), WTI $77.20 (−5.75%) and Dubai $79.10 (−4.71%), the lowest since early August; gold rose to $3,731.87 (+1.31%) and silver to $43.8317 (+1.57%) as the oil slump eased inflation worries, while growth concerns pushed every LME metal lower (copper 3-month $12,055.50, −1.9%; aluminium $2,757, −2.0%). Bitcoin was $47,391 (−1.07% in 24 hours) and ether $1,467.69 (+0.02%). Shipping: BDI 3,247 (−0.8%), capesize 5,072 (−0.9%), supramax 1,950 (+0.4%); SCFI 3,715.63 (+3.0%) and CCFI 1,917.29 (+1.7%). Chinese spot: PP 10,150 yuan (+0.3%), PC 13,550 (flat), LDPE 10,666.67 (−1.2%), PMMA 14,500 (−1.6%).",
"note:USD/KRW": "Hana Bank's 1,307th final quote of 12/11 (21:10) put the base rate at 1,327.50 won per dollar, down 4.00 won (−0.30%) from the previous final quote of 1,331.50 won (12/10). That day the quote opened at 1,319.60 won, rose to 1,335.20 won during the session and finished at 1,327.50. It differs from the Export-Import Bank of Korea quote (1,319.60 won on 12/11) because the reference points differ — Hana Bank's final quote reflects that day's Seoul close, while the Eximbank 12/11 quote reflects the 12/10 close. On Monday 12/14 Hana Bank's quote fell to 1,320.40 won at the 160th quote (11:16), 7.10 won (−0.53%) below the 12/11 final. The Seoul FX market opened at 1,328.50 won and fell to 1,323.60 won by 9:20 and 1,322.90 won by 9:25. The table's value will move to the 12/14 final quote once it is published after 21:00.",
"note:JPY/KRW": "Per 100 yen, Hana Bank's 1,307th final quote of 12/11 (21:10) put the base rate at 822.67 won, down 1.13 won (−0.14%) from the previous quote of 823.80 won. That day the quote opened at 816.53 won, rose to 826.42 won and finished at 822.67. It differs from the Export-Import Bank of Korea quote (816.53 won on 12/11) because the reference points differ. On Monday 12/14 the 159th quote (11:12) was 818.27 won, 4.40 won below the 12/11 final.",
"note:CNY/KRW": "Hana Bank's 1,307th final quote of 12/11 (21:10) put the base rate at 198.54 won per yuan, down 0.68 won (−0.34%) from the previous quote of 199.22 won. That day the quote opened at 197.73 won, rose to 199.80 won and finished at 198.54. It differs from the Export-Import Bank of Korea quote (197.73 won on 12/11) because the reference points differ. On Monday 12/14 the 159th quote (11:12) was 197.57 won, 0.97 won below the 12/11 final.",
"note:BTC": "CoinGecko spot was $47,391 (−1.07% in 24 hours). At the same time CoinGecko's won conversion was 62,570,888 won and Upbit's won market was 64,000,000 won, 2.3% above the overseas price (kimchi premium). That is almost unchanged from the 12/12 reading ($47,386) and slightly lower than 24 hours earlier (around $47,900). It moved in a narrow $47,000–47,600 band over the weekend and is flat in Asian trading on 12/14 as well. Caution over further Fed hikes is running against recovering risk appetite in tech shares.",
"note:ETH": "CoinGecko spot was $1,467.69 (+0.02% in 24 hours). At the same time CoinGecko's won conversion was 1,937,794 won and Upbit's won market was 1,981,000 won (kimchi premium 2.2%). That is $13.44 (0.9%) above the 12/12 reading of $1,454.25 but flat over 24 hours. Ether is holding up relatively well while bitcoin corrected over the weekend.",
}

TR["ja"] = {
"asOfNote": "12月14日（月）午前11時20分（韓国時間）時点です。週末に新しい清算値が出ていないため、原油（12/11清算）・非鉄（12/11公式値）・貴金属（12/11ニューヨーク終値）・中国現物（12/11）・海運・穀物は12/11（金）の値をそのまま残し、24時間取引される暗号資産のみ12/14 11時20分のCoinGecko価格に更新しました — ビットコイン47,391ドル（24時間−1.07%）・イーサリアム1,467.69ドル（+0.02%）。為替は12/12からハナ銀行の1日最終公示レートを基準にしており、12/11 21時10分公示（ウォン・ドル1,327.50ウォン、100円=822.67ウォン、ウォン・元198.54ウォン）を据え置いています。12/14の公示はまだ最終前（夜21時以降）のため表には入れていません。ただし12/14の取引中、ハナ銀行の公示は11時16分の第160回で1ドル1,320.40ウォンまで下がり（12/11最終公示より7.10ウォン安）、ソウル外国為替市場も1,328.50ウォンで寄り付いたあと1,323ウォン台まで下げました — 輸出企業の年末ネゴと原油急落によるドル安、リスク選好の回復が重なりました（ドル指数105.51）。原油は12/14のアジア電子取引で4カ月ぶり安値から反発し、ブレント2月物85.42ドル（+0.8%）・WTI1月物77.71ドル（+0.7%）となりました — イエメンのフーシ派がサウジのジッダ港と東西石油パイプラインのポンプ施設を攻撃したと発表して供給懸念が再び強まったうえ、IEAが2027年の供給過剰見通しを日量250万バレルと3分の1以上引き下げたことも反発を支えました（清算前のため表には入れていません）。金・銀・銅・アルミ・穀物も12/11終値を維持し、SunSirsの中国現物と100ppi8大産業の日次騰落は12/11が最新です。調達庁の放出価格（12/11公示）・KOMIS（12/11）・Petronet（12/11）・産業通商資源部の16品目（12/3〜12/11）は新しい公表を確認できず、以前の基準日の値のままです。",
"summary": "12月14日（月）。週末に新しい清算値がなかったため、原油・非鉄・貴金属・穀物・海運は12/11（金）終値基準です。12/14のアジア市場で原油は4カ月ぶり安値から反発し、ブレント2月物85.42ドル（+0.8%）・WTI1月物77.71ドル（+0.7%）となりました（イエメンのフーシ派によるサウジ・ジッダ港と送油管ポンプ施設への攻撃、IEAの2027年供給過剰見通しの下方修正）。ウォンは一段と強くなり、ハナ銀行の公示は1ドル1,320.40ウォンまで下がり（11:16の第160回）、ソウル市場は1,328.50ウォンで寄り付いて1,323ウォン台で取引されました（表の為替は12/14最終公示前のため12/11最終公示1,327.50ウォン）。12/11終値ではブレント84.77ドル（−6.00%）・WTI77.20ドル（−5.75%）・ドバイ79.10ドル（−4.71%）で8月初旬以来の安値、原油急落で金3,731.87ドル（+1.31%）・銀43.8317ドル（+1.57%）は反発したものの、景気懸念からLME非鉄はそろって下げました（銅3カ月12,055.50 −1.9%、アルミ2,757 −2.0%）。ビットコイン47,391ドル（24時間−1.07%）・イーサリアム1,467.69ドル（+0.02%）は横ばい圏です。海運はBDI 3,247（−0.8%）・ケープサイズ5,072（−0.9%）・スープラマックス1,950（+0.4%）、SCFI 3,715.63（+3.0%）・CCFI 1,917.29（+1.7%）、中国現物はPP 10,150元（+0.3%）・PC 13,550（横ばい）・LDPE 10,666.67（−1.2%）・PMMA 14,500（−1.6%）です。",
"note:USD/KRW": "12/11のハナ銀行最終公示（第1,307回、21:10）の基準レートは1ドル1,327.50ウォンで、直前の公示（12/10最終）1,331.50ウォンから4.00ウォン（−0.30%）下がりました。同日の公示は1,319.60ウォンで始まり、取引中に1,335.20ウォンまで上がったあと1,327.50ウォンで終えました。韓国輸出入銀行の公示（12/11 1,319.60ウォン）と値が違うのは基準時点の違いによるものです — ハナ銀行の最終公示はその日のソウル市場の引けを反映し、輸出入銀行の12/11公示は12/10終値を反映します。12/14（月）はハナ銀行の公示が11時16分の第160回で1,320.40ウォンまで下がりました（12/11最終公示より7.10ウォン安・0.53%）。ソウル外国為替市場も1,328.50ウォンで寄り付き、午前9時20分に1,323.60ウォン、9時25分に1,322.90ウォンまで下げました。表の値は12/14の最終公示（夜21時以降）が出た時点で次の回に差し替えます。",
"note:JPY/KRW": "100円あたり、12/11のハナ銀行最終公示（第1,307回、21:10）の基準レートは822.67ウォンで、直前の公示823.80ウォンから1.13ウォン（−0.14%）下がりました。同日の公示は816.53ウォンで始まり、826.42ウォンまで上がったあと822.67ウォンで終えました。韓国輸出入銀行の公示（12/11 816.53ウォン）とは基準時点が違うため値が異なります。12/14（月）の第159回（11:12）公示は818.27ウォンで、12/11最終公示より4.40ウォン下がりました。",
"note:CNY/KRW": "12/11のハナ銀行最終公示（第1,307回、21:10）の基準レートは1元198.54ウォンで、直前の公示199.22ウォンから0.68ウォン（−0.34%）下がりました。同日の公示は197.73ウォンで始まり、199.80ウォンまで上がったあと198.54ウォンで終えました。韓国輸出入銀行の公示（12/11 197.73ウォン）とは基準時点が違うため値が異なります。12/14（月）の第159回（11:12）公示は197.57ウォンで、12/11最終公示より0.97ウォン下がりました。",
"note:BTC": "CoinGeckoのドル現物は47,391ドル（24時間−1.07%）。同じ時刻のCoinGeckoのウォン換算は62,570,888ウォン、Upbitのウォン市場は64,000,000ウォンで海外相場より2.3%高い水準です（キムチプレミアム）。12/12の記録値（47,386ドル）と比べるとほぼ同じで、24時間前（4万7,900ドル前後）よりは小幅に下がりました。週末は4万7,000〜4万7,600ドル台で狭く動き、12/14のアジア時間も横ばい圏です。米連邦準備制度の追加利上げへの警戒と、ハイテク株中心のリスク選好回復がせめぎ合う局面です。",
"note:ETH": "CoinGeckoのドル現物は1,467.69ドル（24時間+0.02%）。同じ時刻のCoinGeckoのウォン換算は1,937,794ウォン、Upbitのウォン市場は1,981,000ウォン（キムチプレミアム2.2%）です。12/12の記録値（1,454.25ドル）よりは13.44ドル（0.9%）高いものの、24時間基準では横ばいです。ビットコインが週末に調整するなか、イーサリアムは相対的に持ちこたえています。",
}

TR["zh"] = {
"asOfNote": "截至12月14日（周一）上午11:20（韩国时间）。周末没有新的结算价，油价（12/11结算）、有色金属（12/11官方价）、贵金属（12/11纽约收盘）、中国现货（12/11）、海运和谷物仍沿用12/11（周五）的价格；只有24小时交易的加密货币更新为12/14 11:20的CoinGecko价格——比特币47,391美元（24小时−1.07%）、以太坊1,467.69美元（+0.02%）。汇率自12/12起以韩亚银行每日最终公示的基准汇率为准，因此保留12/11 21:10的公示值（韩元/美元1,327.50、韩元/100日元822.67、韩元/人民币198.54）。12/14的公示尚未最终确定（最终值在晚上21时之后），未列入表中。不过12/14盘中韩亚银行的公示在第160次（11:16）降至1美元兑1,320.40韩元，比12/11最终公示低7.10韩元；首尔外汇市场以1,328.50韩元开盘后在1,323韩元区间交易——出口企业年末结汇、油价暴跌带来的美元走软以及风险偏好回升共同推动（美元指数105.51）。12/14亚洲电子盘中油价自四个月低点反弹，布伦特2月合约85.42美元（+0.8%）、WTI 1月合约77.71美元（+0.7%）——也门胡塞武装称袭击了沙特吉达港和东西输油管道的泵站，供应担忧重现；IEA将2027年供应过剩预测下调至每日250万桶也助推了反弹（结算前，故未列入表中）。金、银、铜、铝和谷物同样维持12/11收盘价，SunSirs中国现货与100ppi八大行业的日涨跌以12/11为最新。调达厅投放价（12/11公告）、KOMIS（12/11）、Petronet（12/11）以及产业通商资源部16个品种（12/3至12/11）未确认到新的发布，维持此前基准日的数值。",
"summary": "12月14日（周一）。周末没有新的结算价，油价、有色金属、贵金属、谷物和海运仍以12/11（周五）收盘价为准。12/14亚洲盘中油价自四个月低点反弹，布伦特2月合约85.42美元（+0.8%）、WTI 1月合约77.71美元（+0.7%）——胡塞武装袭击沙特吉达港和输油管泵站，加之IEA下调2027年供应过剩预测。韩元继续走强，韩亚银行公示在11:16的第160次降至1美元兑1,320.40韩元，首尔市场以1,328.50韩元开盘后在1,323韩元区间交易（表中的汇率为12/14最终公示之前的12/11最终公示1,327.50韩元）。以12/11收盘价计，布伦特84.77美元（−6.00%）、WTI 77.20美元（−5.75%）、迪拜79.10美元（−4.71%），为8月初以来最低；油价暴跌使通胀担忧缓解，金3,731.87美元（+1.31%）、银43.8317美元（+1.57%）反弹，但经济担忧使LME有色金属全线下跌（铜3个月12,055.50，−1.9%；铝2,757，−2.0%）。比特币47,391美元（24小时−1.07%）、以太坊1,467.69美元（+0.02%）处于持平区间。海运：BDI 3,247（−0.8%）、海岬型5,072（−0.9%）、超灵便型1,950（+0.4%）；SCFI 3,715.63（+3.0%）、CCFI 1,917.29（+1.7%）。中国现货：PP 10,150元（+0.3%）、PC 13,550（持平）、LDPE 10,666.67（−1.2%）、PMMA 14,500（−1.6%）。",
"note:USD/KRW": "12/11韩亚银行最终公示（第1,307次，21:10）的基准汇率为1美元兑1,327.50韩元，比上一次公示（12/10最终）1,331.50韩元下跌4.00韩元（−0.30%）。当天公示以1,319.60韩元开盘，盘中升至1,335.20韩元后收于1,327.50韩元。与韩国进出口银行的公示（12/11为1,319.60韩元）不同，是基准时点不同所致——韩亚银行最终公示反映当天首尔市场收盘，进出口银行12/11公示反映12/10收盘。12/14（周一）韩亚银行公示在11:16的第160次降至1,320.40韩元（比12/11最终公示低7.10韩元、0.53%）。首尔外汇市场也以1,328.50韩元开盘，上午9:20降至1,323.60韩元、9:25降至1,322.90韩元。表中的数值将在12/14最终公示（晚上21时之后）公布后于下一次更新时替换。",
"note:JPY/KRW": "以100日元计，12/11韩亚银行最终公示（第1,307次，21:10）的基准汇率为822.67韩元，比上一次公示823.80韩元下跌1.13韩元（−0.14%）。当天公示以816.53韩元开盘，升至826.42韩元后收于822.67韩元。与韩国进出口银行的公示（12/11为816.53韩元）因基准时点不同而有差异。12/14（周一）第159次（11:12）公示为818.27韩元，比12/11最终公示低4.40韩元。",
"note:CNY/KRW": "12/11韩亚银行最终公示（第1,307次，21:10）的基准汇率为1元兑198.54韩元，比上一次公示199.22韩元下跌0.68韩元（−0.34%）。当天公示以197.73韩元开盘，升至199.80韩元后收于198.54韩元。与韩国进出口银行的公示（12/11为197.73韩元）因基准时点不同而有差异。12/14（周一）第159次（11:12）公示为197.57韩元，比12/11最终公示低0.97韩元。",
"note:BTC": "CoinGecko美元现货为47,391美元（24小时−1.07%）。同一时刻CoinGecko的韩元换算为62,570,888韩元，Upbit韩元市场为64,000,000韩元，比海外价格高2.3%（泡菜溢价）。与12/12的记录值（47,386美元）相比几乎持平，比24小时前（约4万7,900美元）小幅下跌。周末在4万7,000至4万7,600美元区间窄幅波动，12/14亚洲时段也处于持平区间。对美联储进一步加息的警惕与科技股带动的风险偏好回升相互僵持。",
"note:ETH": "CoinGecko美元现货为1,467.69美元（24小时+0.02%）。同一时刻CoinGecko的韩元换算为1,937,794韩元，Upbit韩元市场为1,981,000韩元（泡菜溢价2.2%）。比12/12的记录值（1,454.25美元）高13.44美元（0.9%），但以24小时计为持平。比特币周末调整之际，以太坊相对坚挺。",
}

cache = json.load(open(CACHE, encoding="utf-8"))
added = 0
for lang, table in TR.items():
    store = cache.setdefault(lang, {})
    for key, ko in KO.items():
        tr = table.get(key)
        if not tr:
            continue
        if ko in cache[lang] and cache[lang][ko] != tr:
            added += 1
        if ko not in cache[lang]:
            added += 1
        store[ko] = tr

with open(CACHE, "w", encoding="utf-8") as f:
    json.dump(cache, f, ensure_ascii=False, indent=1)
print(f"캐시 고정 번역 {added}건 반영 (언어 {len(TR)}, 문장 {len(KO)})")
