#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-11-29: 외국어판 head 메타(검색·공유 카드)에 남아 있던 한국어를 번역합니다.
   ko 원문의 meta content 를 그대로 읽어 사전 키로 쓰므로 오타 없이 맞습니다.
   실행: python3 _apply_i18n_meta.py
"""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
OVR = os.path.join(ROOT, "data", "i18n", "overrides.json")

# (파일, meta 속성 표시, 번역 [en, zh, ja])
JOBS = [
    ("freight.html", 'name="description"', [
        "Compare total import logistics cost in KRW and USD by entering the port of loading and discharge and each carrier's ocean freight (O/F), bunker and currency surcharges (BAF/CAF), destination charges, inland haulage and customs fees. The cheapest carrier, the gap to it and the cost per tonne and kg come out automatically. Direct links to official quotes and schedules from HMM, KMTC, Sinokor, Heung-A, Namsung, SM Line, Evergreen, Yang Ming and Wan Hai.",
        "输入起运港（POL）、目的港（POD）以及各船公司的海运费（O/F）、燃油与货币附加费（BAF/CAF）、目的港杂费、内陆运输与报关费，即可用韩元和美元比较总进口物流成本。自动算出最低价船公司、与其差额以及每吨·每公斤单价。附 HMM、KMTC、长锦商船、兴亚海运、南星海运、SM商船、长荣、阳明、万海等主要船公司的官方报价与船期链接。",
        "積出港（POL）・仕向港（POD）と船社ごとの海上運賃（O/F）・燃油・通貨サーチャージ（BAF/CAF）・仕向地費用・内陸輸送・通関手数料を入れると、総輸入物流費をウォンとドルで比較できます。最安の船社とその差額、トン・kg当たりの単価まで自動計算。HMM・KMTC・長錦商船・興亜海運・南星海運・SM商船・エバーグリーン・陽明・萬海の公式見積・スケジュールへのリンク付き。",
    ]),
    ("freight.html", 'property="og:title"', [
        "Sea freight & import logistics cost comparison — three or four carriers at a glance",
        "海运费·进口物流成本比较计算器 — 三四家船公司一目了然",
        "海上運賃・輸入物流費 比較計算機 — 船社3〜4社をひと目で",
    ]),
    ("freight.html", 'property="og:description"', [
        "Pick the ports (POL/POD), add O/F, BAF, destination charges, inland haulage and customs fees, and each carrier's total cost, the gap to the cheapest and the cost per tonne line up side by side. Includes a hub for Korean and Taiwanese carrier quotes.",
        "选好起运港·目的港（POL·POD），填入 O/F、BAF、目的港杂费、内陆运输与报关费，即可并列比较各船公司的总物流费、与最低价的差额和每吨单价。附韩国系·台湾系船公司报价入口。",
        "積出港・仕向港（POL・POD）を選び、O/F・BAF・仕向地費用・内陸輸送・通関手数料を入れると、船社ごとの総物流費と最安との差額、トン当たり単価を並べて比較できます。韓国系・台湾系船社の見積ハブ付き。",
    ]),
    ("freight.html", 'name="twitter:title"', [
        "Sea freight & import logistics cost comparison calculator",
        "海运费·进口物流成本比较计算器",
        "海上運賃・輸入物流費 比較計算機",
    ]),
    ("freight.html", 'name="twitter:description"', [
        "Compare the total import logistics cost of three or four carriers in KRW and USD. The cheapest option, the gap and the cost per tonne are calculated for you.",
        "三四家船公司的总进口物流成本，用韩元与美元并列比较。自动算出最低价、差额与每吨单价。",
        "船社3〜4社の総輸入物流費をウォンとドルで並べて比較。最安・差額・トン当たり単価を自動計算。",
    ]),
    ("resell.html", 'name="description"', [
        "Work out the expected payout, net profit, ROI and break-even purchase price in real time when you resell goods bought overseas or second-hand in Korea on KREAM, Bunjang, Naver Smart Store, Danggeun or Musinsa Used. Duty and VAT (13% for shoes and clothing, 8% for tech, accessories and bags, plus 10% VAT), platform fees and domestic courier costs are reflected. Margin rankings for overseas and luxury items, costed from brand stores and multi-brand shops, are included. Nothing you type leaves the browser.",
        "在 KREAM、Bunjang、Naver Smart Store、Danggeun、Musinsa Used 转卖海淘或韩国二手商品时，实时算出预计结算金额、净利润、利润率（ROI）与保本进价。计算包含关税与增值税（鞋类·服装 13%，数码·杂货·包袋 8%，另加 10% 增值税）、平台手续费与国内快递费。还提供按品牌官网与买手店实价计算的海外直购、奢侈品利润排行。输入的数字只在浏览器内计算。",
        "海外購入や韓国の中古で買った品を KREAM・Bunjang・Naver Smart Store・Danggeun・Musinsa Used で売るときの見込み受取額・純利益・利益率（ROI）・損益分岐の仕入価格をリアルタイムで計算します。関税・付加価値税（靴・衣類 13%、テック・雑貨・バッグ 8%、付加価値税 10%）、プラットフォーム手数料、国内配送料を反映。ブランド公式ストアやセレクトショップの実売価格で計算した海外購入・高級品のマージン順位も掲載。入力値はブラウザ内だけで計算します。",
    ]),
    ("insurance.html", 'name="keywords"', [
        "5th-generation indemnity insurance switch, 4th-generation indemnity switch, indemnity insurance calculator, non-covered surcharge, 50% non-covered for mild cases, indemnity claim documents, itemised medical bill, medical certificate, own-damage deductible, at-fault surcharge basis, three-year claim limitation",
        "第五代实损保险转换, 第四代实损转换, 实损保险计算器, 非医保加算, 非重症非医保 50%, 实损保险理赔材料, 诊疗费明细, 诊断书, 自车免赔额, 物损事故加算标准, 保险金请求时效 3 年",
        "第5世代実損保険への切替, 第4世代実損への切替, 実損保険計算機, 非保険診療の割増, 非重症非保険50%, 実損保険の請求書類, 診療費明細書, 診断書, 自車の自己負担金, 物損事故の割増基準, 保険金請求の時効3年",
    ]),
]

META_RE = r'<meta\s+%s\s+content="([^"]*)"'


def main():
    ov = json.load(open(OVR, encoding="utf-8"))
    strings = ov["strings"]
    n = 0
    for fname, attr, tr in JOBS:
        src = open(os.path.join(ROOT, fname), encoding="utf-8").read()
        m = re.search(META_RE % re.escape(attr), src)
        if not m:
            raise SystemExit(f"{fname}: {attr} 를 찾지 못했습니다.")
        key = m.group(1).replace("&amp;", "&").replace("&quot;", '"')
        strings[key] = tr
        n += 1
        print(f"  {fname} {attr}: {key[:60]}…")
    with open(OVR, "w", encoding="utf-8") as f:
        json.dump(ov, f, ensure_ascii=False, indent=0, sort_keys=True)
        f.write("\n")
    print(f"메타 번역 {n}건 반영")


if __name__ == "__main__":
    main()
