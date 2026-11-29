#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-11-29: 외국어판(en·zh·ja)에 남아 있던 한국어 번역을 사전에 넣습니다.
   data/i18n/overrides.json(고정 번역·패턴) 과 data/i18n/blocks.json(요소 단위 번역).
   실행: python3 _apply_i18n_resell_links.py
"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
OVR = os.path.join(ROOT, "data", "i18n", "overrides.json")
BLK = os.path.join(ROOT, "data", "i18n", "blocks.json")

# ---------------------------------------------------------------- 고정 번역(ko → [en, zh, ja])
STRINGS = {
    # ---- resell.html (히어로·섹션 안내) ----
    "3개 실측 섹션": ["3 measured sections", "3 个实测板块", "実測3セクション"],
    "한국 시장 기준으로 계산합니다": ["Calculated on Korean market terms", "以韩国市场为基准计算", "韓国市場を基準に計算します"],
    "리셀 3개 섹션 바로가기": ["Jump to the three resale sections", "跳转到三个转售板块", "リセール3セクションへ移動"],
    "이 페이지의 계산 기준": ["How this page calculates", "本页的计算基准", "このページの計算基準"],

    # ---- links.html: 추천 상품 카드 ----
    "오지렌 미니 GaN 4포트 멀티 플러그 어댑터 (OJHHT205-20W)": [
        "Ojiren Mini GaN 4-Port Multi Plug Adapter (OJHHT205-20W)",
        "Ojiren 迷你 GaN 四口多功能插头转换器（OJHHT205-20W）",
        "Ojiren ミニ GaN 4ポート マルチプラグアダプター（OJHHT205-20W）"],
    "유럽·미국·영국·호주 슬라이드 플러그에 USB-A 2구·USB-C 2구. 앞면 만능 소켓에 한국 플러그를 그대로 꽂고 폰·보조배터리를 함께 충전, 전용 케이스 포함. 리뷰 5,726개·최고 86%.": [
        "Slide plugs for Europe, the US, the UK and Australia, plus two USB-A and two USB-C ports. The universal socket on the front takes a Korean plug as it is while a phone and a power bank charge together; carry case included. 5,726 reviews · up to 86% off.",
        "欧、美、英、澳滑动插头，另带 2 个 USB-A 和 2 个 USB-C 接口。正面万能插座可直接插入韩国插头，同时给手机和充电宝充电，附专用收纳包。5,726 条评价 · 最高 86%。",
        "欧州・米国・英国・豪州のスライドプラグに USB-A 2口・USB-C 2口。前面の万能ソケットに韓国のプラグをそのまま差し、スマホとモバイルバッテリーを同時に充電できます。専用ケース付き。レビュー 5,726 件・最大 86%。"],
    "와우 쿠폰 10,900원 · 19,800원 미만 배송비": [
        "WOW coupon 10,900 won · shipping fee applies below 19,800 won",
        "WOW 优惠券 10,900 韩元 · 未满 19,800 韩元 另收运费",
        "WOWクーポン 10,900ウォン・19,800ウォン未満は送料別"],
    "더독 2in1 풋 버블 클렌저 (130ml, 2개)": [
        "The Dog 2-in-1 Foot Bubble Cleanser (130 ml, 2-pack)",
        "The Dog 二合一足部泡沫清洁剂（130ml，2 个）",
        "The Dog 2in1 フットバブルクレンザー（130ml・2個）"],
    "흙·낙엽 산책 뒤 발가락 사이 냄새. 물 없이 거품 나오는 실리콘 브러시로 발만 문질러 닦는 클렌저, 동물용 의약외품. 리뷰 8,133개·평점 4.5.": [
        "For paws that smell between the toes after a walk over dirt and leaves. A silicone brush foams without water, so you only scrub the paw; a quasi-drug for animals. 8,133 reviews · 4.5 rating.",
        "散步踩过泥土落叶后，脚趾缝里的味道。免水起泡的硅胶刷，只搓洗脚掌即可，属动物用医药外品。8,133 条评价 · 评分 4.5。",
        "土や落ち葉の散歩のあと、足の指の間のニオイに。水なしで泡が出るシリコンブラシで足だけをこするクリーナー。動物用医薬部外品。レビュー 8,133 件・評価 4.5。"],
    "쿠폰 적용가 · 19,800원 미만 배송비": [
        "Coupon price · shipping fee applies below 19,800 won",
        "优惠价 · 未满 19,800 韩元 另收运费",
        "クーポン適用価格・19,800ウォン未満は送料別"],
    "무한시온 12V 차량용 열선시트 (1분속열, 블랙·브라운)": [
        "Muhan Sion 12V Car Heated Seat (heats within a minute, black · brown)",
        "Muhan Sion 12V 车载加热坐垫（1 分钟速热，黑·棕）",
        "Muhan Sion 12V 車載ヒーターシート（1分で速熱・ブラック／ブラウン）"],
    "시동 걸고 히터 바람 나오기 전 5분. 시거잭에 꽂아 쓰는 등판+방석 열선, HI/LO 2단 조절. 리뷰 260개·최고 85%.": [
        "For the five minutes after you start the car, before the heater blows warm. Backrest and seat heating that plugs into the cigarette socket, HI/LO two-step control. 260 reviews · up to 85% off.",
        "启动后、暖风吹出来之前的那 5 分钟。插点烟器使用的靠背＋坐垫加热，HI/LO 两档调节。260 条评价 · 最高 85%。",
        "エンジンをかけてヒーターの温風が出るまでの5分間に。シガーソケットに差して使う背もたれ＋座面ヒーター、HI/LO 2段階調整。レビュー 260 件・最大 85%。"],
    "무료배송 · 와우 쿠폰 12,300원": [
        "Free shipping · WOW coupon 12,300 won",
        "包邮 · WOW 优惠券 12,300 韩元",
        "送料無料・WOWクーポン 12,300ウォン"],
    "코멧 펫 강아지 통돌이 노즈워크 장난감": [
        "Comet Pet Rolling Nosework Dog Toy",
        "Comet Pet 狗狗滚动嗅闻玩具",
        "Comet Pet わんちゃん転がしノーズワークトイ"],
    "산책 다녀와도 집에서 심심할 때. 코로 굴리면 간식이 한 알씩 떨어지는 통돌이 구조, 소형·중형견용. 리뷰 2,964개·최고 71%.": [
        "For when the walk is over and the dog is bored at home. A rolling toy that drops a treat one piece at a time as the nose pushes it; for small and medium dogs. 2,964 reviews · up to 71% off.",
        "散步回来在家无聊时。用鼻子滚动，零食会一粒一粒掉出的滚筒结构，适合小型、中型犬。2,964 条评价 · 最高 71%。",
        "散歩から帰って家で退屈なときに。鼻で転がすとおやつが一粒ずつ出るローラー構造、小型・中型犬向け。レビュー 2,964 件・最大 71%。"],
    "로켓배송 · 와우 쿠폰 7,960원": [
        "Rocket Delivery · WOW coupon 7,960 won",
        "火箭配送 · WOW 优惠券 7,960 韩元",
        "ロケット配送・WOWクーポン 7,960ウォン"],

    # ---- adsense.html: 다음 단계 안내 ----
    "블로그·쇼츠 파이프라인과 애드센스 승인용 글 구조는 이 브리프의 무료 도구에서 직접 만들어 볼 수 있습니다. 새 리포트와 시황은 이메일로, 또는 지금 쓰는 메신저로 받아 보세요.": [
        "You can build the blog and Shorts pipeline, and the article structure AdSense approval looks for, in this brief's free tools. Get new reports and market updates by email, or on the messenger you already use.",
        "博客·短视频的制作流程，以及符合 AdSense 审核要求的文章结构，都能在本刊的免费工具里直接做出来。最新报道与行情可通过邮件，或你正在使用的通讯软件获取。",
        "ブログ・ショート動画の制作フローと、AdSense 審査に通る記事構成は、このブリーフの無料ツールでそのまま作れます。新しいレポートと市況はメールで、またはお使いのメッセンジャーで受け取れます。"],

    # ---- freight.html ----
    "출발항과 도착항을 먼저 고르고, 선사 서너 곳에서 받은 견적을 그대로 넣으면, 해상운임(O/F)부터 유류·통화할증료, 도착지 부대비용, 국내 내륙운송·통관수수료까지 더한 총 수입물류비를 원화와 달러로 나란히 보여 줍니다. 최저가 선사와 1위 대비 차액, 톤·kg당 단가까지 자동으로 계산합니다.": [
        "Choose the port of loading and the port of discharge, then enter the quotes you received from three or four carriers as they are. The page adds ocean freight (O/F), bunker and currency surcharges, destination charges, inland haulage and customs fees, and shows the total import logistics cost in both KRW and USD. It also works out the cheapest carrier, the gap to the leader, and the cost per tonne and per kg.",
        "先选起运港与目的港，再把三四家船公司报来的费用照原样填入，本页就会把海运费（O/F）、燃油与货币附加费、目的港杂费、国内内陆运输与报关费相加，用韩元和美元并列显示总进口物流成本，并自动算出最低价船公司、与第一名的差额以及每吨·每公斤单价。",
        "積出港と仕向港を選び、船社3〜4社から受け取った見積をそのまま入れると、海上運賃（O/F）から燃油・通貨サーチャージ、仕向地費用、国内内陸輸送・通関手数料までを足した総輸入物流費をウォンとドルで並べて表示します。最安の船社と1位との差額、トン・kg当たりの単価まで自動で計算します。"],
    "출발항 → 도착항 구간": ["Origin → destination", "起运港 → 目的港 航线", "積出港 → 仕向港 区間"],
    "공통 조건": ["Shared terms", "共同条件", "共通条件"],
    "출발항(POL)·도착항(POD)과 컨테이너 규격, 환율·중량은 모든 선사에 같은 값으로 적용됩니다.": [
        "The ports (POL/POD), container size, exchange rate and weight are applied at the same value to every carrier.",
        "起运港（POL）·目的港（POD）、集装箱规格、汇率与重量对所有船公司统一适用。",
        "積出港（POL）・仕向港（POD）とコンテナ規格、為替・重量はすべての船社に同じ値で適用されます。"],
    "비교 결과": ["Comparison result", "比较结果", "比較結果"],

    # ---- global.html: 출장 허브 ----
    "검색 첫 화면으로 연결 · 일부 제휴 링크": [
        "Opens the first search page · some affiliate links",
        "跳转到搜索首页 · 部分为联盟链接",
        "検索の最初の画面に移動・一部アフィリエイトリンク"],
    "공항 이동·eSIM": ["Airport transfers & eSIM", "机场交通·eSIM", "空港送迎・eSIM"],
    "도착해서 바로 쓰는 것": ["Ready to use on arrival", "落地即用", "到着後すぐ使えるもの"],
    "공항 픽업·샌딩과 eSIM은 클룩 제휴 링크로 연결됩니다. 같은 상품이면 예약 금액은 달라지지 않습니다.": [
        "Airport pickup and drop-off and eSIM go through Klook affiliate links. Booking through them does not change the price of the same product.",
        "机场接送与 eSIM 通过 Klook 联盟链接进入。同一商品无论是否经由链接，预订金额不变。",
        "空港送迎と eSIM は Klook のアフィリエイトリンクにつながります。同じ商品なら予約金額は変わりません。"],
    "이 화면의 항공·호텔·공항 이동 링크 가운데 일부는 제휴 링크입니다. 이 링크로 예약해도 요금은 같고, 예약이 완료되면 이 사이트 운영에 소정의 수수료가 돌아옵니다.": [
        "Some of the flight, hotel and airport-transfer links on this page are affiliate links. Booking through them costs the same, and once the booking is complete a small commission goes to running this site.",
        "本页的航班、酒店、机场交通链接中，有一部分是联盟链接。经由这些链接预订价格不变，预订完成后会有少量佣金用于本网站运营。",
        "この画面の航空券・ホテル・空港送迎のリンクの一部はアフィリエイトリンクです。このリンクから予約しても料金は同じで、予約が完了すると当サイトの運営に少額の手数料が入ります。"],

    # ---- music.html: 다른 도구 안내 조각 ----
    "(글 HTML·쇼츠 영상·바로 업로드) ·": [
        "(post HTML · Shorts video · direct upload) ·",
        "（文章 HTML·短视频·直接上传）·",
        "（記事HTML・ショート動画・直接アップ）・"],

    # ---- review-reply.html: JavaScript 안내 ----
    "이 도구는 JavaScript로 동작합니다. 브라우저에서 JavaScript를 켜면 답글을 만들 수 있습니다.": [
        "This tool runs on JavaScript. Turn JavaScript on in your browser to generate replies.",
        "本工具依赖 JavaScript 运行。在浏览器中启用 JavaScript 即可生成回复。",
        "このツールは JavaScript で動きます。ブラウザで JavaScript を有効にすると返信を作成できます。"],

    # ---- visa-work.html: 잘못 들어가 있던 고정 번역(한 글자만 출력되던 값) 교정 ----
    "동결. 2023년 1월 1일부터 10인 미만 사업장도 당연가입": [
        "Frozen. Since 1 January 2023, workplaces with fewer than 10 employees must also join.",
        "已冻结。自 2023 年 1 月 1 日起，员工未满 10 人的工作场所也须强制参保。",
        "据え置き。2023年1月1日から従業員10人未満の事業場も当然加入。"],
    "150인 미만 사업장 0.25%": [
        "0.25% for workplaces under 150 employees",
        "员工未满 150 人的工作场所为 0.25%",
        "従業員150人未満の事業場は0.25%"],

    # ---- visa-work.html: 한국어 원문이 갱신되어 번역이 비어 있던 두 문단 ----
    "최저임금 수준(연 2,588만 원)에서 19%를 고르면 한 달에 40만 원 넘게 더 내고, E-7-1 최저선(연 3,112만 원)에서는 45만 원 안팎을 더 냅니다. 이 돈은 돌려받지 못합니다. 반대로 연봉이 1억 5천만 원을 넘어가면 누진세율이 35% 구간에 들어가면서 단일세율이 유리해집니다.": [
        "At the minimum-wage level (KRW 25.88 million a year) the 19% flat rate costs more than KRW 400,000 extra a month, and at the E-7-1 floor (KRW 31.12 million) about KRW 450,000. That money does not come back. Above a salary of KRW 150 million, by contrast, the progressive rate moves into the 35% bracket and the flat rate becomes the better choice.",
        "在最低工资水平（年薪 2,588 万韩元）选择 19%，每月要多缴 40 万韩元以上；在 E-7-1 最低线（年薪 3,112 万韩元）每月多缴约 45 万韩元。这笔钱无法退回。反过来，年薪超过 1.5 亿韩元后，累进税率进入 35% 区间，单一税率反而更有利。",
        "最低賃金水準（年2,588万ウォン）で19%を選ぶと月40万ウォン以上、E-7-1の最低線（年3,112万ウォン）では月45万ウォン前後を多く納めます。このお金は戻りません。逆に年収が1億5,000万ウォンを超えると累進税率が35%区分に入り、一律税率が有利になります。"],
    "19% 단일세율은 세율이 낮아 보이지만, 비과세·소득공제·세액공제를 함께 포기하는 선택입니다. 연봉 3,000만 원대에서는 근로소득공제와 기본공제만으로도 과세표준이 크게 줄어 실제 부담률이 1~3%에 그칩니다. 여기에 20.9%를 적용하면 오히려 몇 배를 더 내게 됩니다. 반대로 연봉이 1억 5천만 원을 넘으면 누진세율이 35% 구간에 들어가 단일세율이 유리해집니다.": [
        "A flat 19% looks low, but it means giving up tax-free allowances, income deductions and tax credits at the same time. In the KRW 30 million range the earned income deduction and the basic deduction alone cut the tax base so far that the real burden stays at 1–3%, so applying 20.9% means paying several times more. Above a salary of KRW 150 million, by contrast, the progressive rate moves into the 35% bracket and the flat rate becomes the better choice.",
        "19% 单一税率看似不高，但意味着同时放弃免税、所得扣除与税额扣除。年薪 3,000 万韩元段，仅劳动所得扣除与基本扣除就使课税标准大幅下降，实际负担率只有 1~3%，此时适用 20.9% 反而要多缴数倍。反之年薪超过 1.5 亿韩元后，累进税率进入 35% 区间，单一税率转为有利。",
        "19%の一律税率は低く見えますが、非課税・所得控除・税額控除を同時に手放す選択です。年収3,000万ウォン台では勤労所得控除と基礎控除だけで課税標準が大きく下がり、実際の負担率は1〜3%にとどまります。そこに20.9%を適用すると数倍多く払うことになります。逆に年収が1億5,000万ウォンを超えると累進税率が35%区分に入り、一律税率が有利になります。"],
}

# ---------------------------------------------------------------- 패턴(날짜가 바뀌는 문구)
PATTERN_COUPANG = {
    "ko": "^쿠팡 · (\\d{4})\\.(\\d{1,2})\\.(\\d{1,2}) 기준$",
    "en": "Coupang · $1-$2-$3",
    "zh": "Coupang · $1-$2-$3",
    "ja": "Coupang · $1-$2-$3",
}

PATTERN_KRW_AMOUNT = {
    "ko": "^([\\d,]+)원$",
    "en": "$1 won",
    "zh": "$1 韩元",
    "ja": "$1ウォン",
}

# ---------------------------------------------------------------- 요소 단위 번역(blocks.json)
BLOCKS = {
    "resell.dek": {
        "ko": "사서 다시 파는 일은 “얼마에 팔리나”보다 “내 손에 얼마가 남나”로 갈립니다. 매입가와 배송비, 관부가세, 플랫폼 수수료, 국내 택배비를 넣으면 예상 정산액과 순수익, 마진율(ROI), 손익분기 매입가가 바로 나옵니다. 이 페이지는 한국 기준 — 면세 한도 $150(미국 발송 $200), 부가세 10%, 크림·번개장터·스마트스토어·무신사 유즈드 수수료 — 으로 계산하고, 아래에 <b>상품 54종 · 명품 50종 · 기념카드(포켓몬·원피스·유희왕)</b> 실측 목록을 함께 둡니다.",
        "en": "Buying in order to sell again turns on not “what will it go for” but “what do I keep”. Enter the purchase price, shipping, duty and VAT, platform fees and domestic delivery, and the expected payout, net profit, ROI and break-even purchase price come out on the spot. This page works on Korean market terms — a $150 duty-free limit ($200 for goods sent from the US), 10% VAT, and the fees of KREAM, Bunjang, Naver Smart Store and Musinsa Used — and lists <b>54 goods · 50 luxury pieces · collectible cards (Pokémon, One Piece, Yu-Gi-Oh!)</b> that we priced ourselves.",
        "zh": "买来再卖，关键不是“能卖多少钱”，而是“到我手里还剩多少”。输入进价、运费、关税与增值税、平台手续费、国内快递费，就能立刻算出预计结算金额、净利润、利润率（ROI）和保本进价。本页以韩国市场为基准——免税额度 150 美元（美国寄出物品 200 美元）、增值税 10%、KREAM·Bunjang·Naver Smart Store·Musinsa Used 的手续费——并在下方附上<b>商品 54 种 · 奢侈品 50 种 · 纪念卡（宝可梦·海贼王·游戏王）</b>的实测清单。",
        "ja": "仕入れて売る商売は「いくらで売れるか」より「手元にいくら残るか」で決まります。仕入価格と送料、関税・付加価値税、プラットフォーム手数料、国内配送料を入れると、見込み受取額・純利益・利益率（ROI）・損益分岐の仕入価格がその場で出ます。このページは韓国基準 — 免税限度 150 ドル（米国発送は 200 ドル）、付加価値税 10%、KREAM・Bunjang・Naver Smart Store・Musinsa Used の手数料 — で計算し、下に<b>商品 54 種・高級品 50 種・記念カード（ポケモン・ワンピース・遊戯王）</b>の実測リストを置いています。",
    },
    "resell.secnav": {
        "ko": "<a href=\"#rs-goods\" class=\"is-on\"><b>01</b> 상품 <i>GOODS</i></a>\n      <a href=\"#rs-lux\"><b>02</b> 명품 <i>LUXURY</i></a>\n      <a href=\"#rs-cards\"><b>03</b> 기념카드 <i>CARDS</i></a>\n      <a href=\"#rs-calc\" class=\"is-calc\"><b>04</b> 계산기 <i>CALC</i></a>",
        "en": "<a href=\"#rs-goods\" class=\"is-on\"><b>01</b> Goods</a>\n      <a href=\"#rs-lux\"><b>02</b> Luxury</a>\n      <a href=\"#rs-cards\"><b>03</b> Trading cards</a>\n      <a href=\"#rs-calc\" class=\"is-calc\"><b>04</b> Calculator</a>",
        "zh": "<a href=\"#rs-goods\" class=\"is-on\"><b>01</b> 商品 <i>GOODS</i></a>\n      <a href=\"#rs-lux\"><b>02</b> 奢侈品 <i>LUXURY</i></a>\n      <a href=\"#rs-cards\"><b>03</b> 纪念卡 <i>CARDS</i></a>\n      <a href=\"#rs-calc\" class=\"is-calc\"><b>04</b> 计算器 <i>CALC</i></a>",
        "ja": "<a href=\"#rs-goods\" class=\"is-on\"><b>01</b> 商品 <i>GOODS</i></a>\n      <a href=\"#rs-lux\"><b>02</b> 高級品 <i>LUXURY</i></a>\n      <a href=\"#rs-cards\"><b>03</b> 記念カード <i>CARDS</i></a>\n      <a href=\"#rs-calc\" class=\"is-calc\"><b>04</b> 計算機 <i>CALC</i></a>",
    },
    "resell.basis": {
        "ko": "<li><b>통화</b> 원화(KRW). 매입은 달러·엔·유로·파운드·위안으로 넣습니다.</li>\n        <li><b>관부가세</b> 목록통관 면세 한도 $150(미국에서 보낸 물품 $200) · 부가세 10% · 통관수수료 4,000원</li>\n        <li><b>판매 수수료</b> 크림 6.6% + 2,750원 · 번개장터 6% · 네이버 스마트스토어 4.95% · 무신사 유즈드 15% + 7,000원 · 당근 0%</li>",
        "en": "<li><b>Currency</b> Korean won (KRW). Enter purchases in USD, JPY, EUR, GBP or CNY.</li>\n        <li><b>Customs and VAT</b> Duty-free limit $150 ($200 for goods sent from the US) · VAT 10% · clearance fee KRW 4,000</li>\n        <li><b>Platform fees</b> KREAM 6.6% + KRW 2,750 · Bunjang 6% · Naver Smart Store 4.95% · Musinsa Used 15% + KRW 7,000 · Danggeun 0%</li>",
        "zh": "<li><b>货币</b> 韩元（KRW）。进价可用美元、日元、欧元、英镑、人民币输入。</li>\n        <li><b>关税与增值税</b> 简易通关免税额度 150 美元（美国寄出物品 200 美元）· 增值税 10% · 通关手续费 4,000 韩元</li>\n        <li><b>平台手续费</b> KREAM 6.6% + 2,750 韩元 · Bunjang 6% · Naver Smart Store 4.95% · Musinsa Used 15% + 7,000 韩元 · Danggeun 0%</li>",
        "ja": "<li><b>通貨</b> 韓国ウォン（KRW）。仕入れはドル・円・ユーロ・ポンド・元で入力します。</li>\n        <li><b>関税・付加価値税</b> 簡易通関の免税限度 150 ドル（米国から送られた物品は 200 ドル）・付加価値税 10%・通関手数料 4,000ウォン</li>\n        <li><b>販売手数料</b> KREAM 6.6% + 2,750ウォン・Bunjang 6%・Naver Smart Store 4.95%・Musinsa Used 15% + 7,000ウォン・Danggeun 0%</li>",
    },
    "resell.foreign": {
        "ko": "달러·유로·파운드·엔·위안으로 산 물건을 배대지로 받아 국내에서 되팔 때 씁니다. 목록통관 면세 한도(미국에서 보낸 물품 200달러, 그 밖 150달러)를 넘으면 품목별 관세와 부가세가 붙습니다. (가방·시계가 200만 원을 넘을 때 붙는 개별소비세 20%·교육세 30%는 이 계산기에는 아직 없고, 위 실측 마진 목록에는 반영돼 있습니다.) 되팔 목적이면 자가사용 면세가 적용되지 않으니 아래 ‘판매용’을 체크하세요.",
        "en": "Use this when you buy in USD, EUR, GBP, JPY or CNY, take delivery through a forwarding address and resell inside Korea. Above the simplified-clearance duty-free limit ($200 for goods sent from the US, $150 otherwise) duty and VAT apply item by item. (The 20% individual consumption tax and 30% education tax that apply when a bag or watch goes over 2 million won are not in this calculator yet, though the measured margin list above does include them.) For resale the personal-use allowance does not apply, so tick “Importing for resale” below.",
        "zh": "适用于用美元、欧元、英镑、日元、人民币买入、经转运仓收货后在韩国转卖的情形。超过简易通关免税额度（美国寄出物品 200 美元，其余 150 美元）时，会按品类加征关税和增值税。（包袋、手表超过 200 万韩元时适用的个别消费税 20%、教育税 30% 尚未纳入本计算器，但上方实测利润清单已将其计入。）以转卖为目的不适用自用免税，请在下方勾选“以转售用途进口”。",
        "ja": "ドル・ユーロ・ポンド・円・元で買った品を転送サービスで受け取り、韓国内で売るときに使います。簡易通関の免税限度（米国から送られた物品は 200 ドル、それ以外は 150 ドル）を超えると、品目ごとに関税と付加価値税がかかります。（バッグ・時計が 200 万ウォンを超えるときの個別消費税 20%・教育税 30% はこの計算機にはまだ入っておらず、上の実測マージン一覧には反映されています。）転売目的では自己使用の免税が使えないので、下の「転売用に輸入する」にチェックしてください。",
    },
}


def main():
    ov = json.load(open(OVR, encoding="utf-8"))
    strings = ov["strings"]
    added = 0
    for k, v in STRINGS.items():
        assert isinstance(v, list) and len(v) == 3, k
        if strings.get(k) != v:
            strings[k] = v
            added += 1
    pats = ov["patterns"]
    if not any(p.get("ko") == PATTERN_KRW_AMOUNT["ko"] for p in pats):
        pats.insert(0, dict(PATTERN_KRW_AMOUNT))
        added += 1
    if not any(p.get("ko") == PATTERN_COUPANG["ko"] for p in pats):
        # '^(.+) 기준$' 패턴보다 먼저 걸려야 '쿠팡 · 날짜'까지 한 번에 바뀝니다.
        idx = next((i for i, p in enumerate(pats) if p.get("ko") == "^(.+) 기준$"), len(pats))
        pats.insert(idx, dict(PATTERN_COUPANG))
        added += 1
    with open(OVR, "w", encoding="utf-8") as f:
        json.dump(ov, f, ensure_ascii=False, indent=0, sort_keys=True)
        f.write("\n")

    blk = json.load(open(BLK, encoding="utf-8"))
    n_blk = 0
    for k, v in BLOCKS.items():
        if blk.get(k) != v:
            blk[k] = v
            n_blk += 1
    with open(BLK, "w", encoding="utf-8") as f:
        json.dump(blk, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    print(f"overrides: {added}개 갱신 · blocks: {n_blk}개 갱신")


if __name__ == "__main__":
    main()
