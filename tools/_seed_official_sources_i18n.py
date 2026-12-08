#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""market.html 의 '정부·공공 원자재 가격정보 5곳' 블록 문구의 en/zh/ja 고정 번역을
data/i18n/overrides.json 에 넣습니다.

  python3 tools/_seed_official_sources_i18n.py

· 기계번역 대신 손으로 쓴 문장을 씁니다(overrides 는 항상 우선).
· 이미 있는 키는 건너뛰므로 여러 번 실행해도 같습니다.
· 블록 문구를 고치면 여기에 한 줄 추가하고 다시 실행하세요. 페이지에 없는 문장이
  있으면(오타·문장 변경) 목록을 보여 주고 멈춥니다.
· 무료 시황 허브(12곳)의 이름·설명·머리글도 함께 넣습니다.
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OV = os.path.join(ROOT, "data", "i18n", "overrides.json")
PAGE = os.path.join(ROOT, "market.html")
HANGUL = re.compile(r"[가-힣]")

# (한국어, en, zh, ja)
T = [
    # ---- 머리글·안내 -----------------------------------------------------
    ("정부·공공 원자재 가격정보 5곳 — 무료 3곳은 값을, 유료 2곳은 확인 경로를",
     "Five government and public commodity price services — values from the three free ones, access routes for the two paid ones",
     "政府·公共原材料价格信息五个站点 — 三家免费站点给出价格，两家付费站点给出查询路径",
     "政府・公共の原材料価格情報5サイト — 無料3サイトは価格を、有料2サイトは確認経路を"),
    ("공정거래조정원 「원재료 가격정보 제공 사이트」 안내에 실린 곳 가운데 이 시황판에 없던 5곳을 직접 확인해 더했습니다. 산업통상부·KOMIS·페트로넷은 로그인 없이 열리는 공개 화면에서 값을 읽어 아래 표에 그대로 실었고, 유통물가·한국물가협회는 상세 시세가 회원제라 값을 추정하지 않고 확인 경로와 무료 공개분만 적었습니다.",
     "We added five services listed in the Korea Fair Trade Mediation Agency's guide to raw-material price sites that this board did not have, checking each one directly. For the Ministry of Trade, Industry and Resources, KOMIS and Petronet we read the figures from pages that open without a login and reproduced them in the table below; for Yutong Mulga and the Korea Price Research Center the detailed prices are members only, so we did not estimate them and give only the access route and what is published free.",
     "我们依据韩国公平交易调解院「原材料价格信息提供网站」指南，补充了本行情表此前没有的五个站点，并逐一直接确认。产业通商部、KOMIS、Petronet 的数值取自无需登录即可打开的公开页面，按原样列于下表；流通物价与韩国物价协会的详细行情为会员制，故未作推算，仅列出查询路径与免费公开部分。",
     "韓国公正取引調停院「原材料価格情報提供サイト」の案内に載るサイトのうち、本ページになかった5サイトを直接確認して加えました。産業通商部・KOMIS・ペトロネットはログイン不要の公開画面から値を読み、下の表にそのまま載せています。流通物価と韓国物価協会は詳細な相場が会員制のため、値を推計せず確認経路と無料公開分のみを記しています。"),
    # ---- 표 머리글 -------------------------------------------------------
    ("품목 · 기준", "Item · basis", "品种 · 基准", "品目・基準"),
    ("전기 대비", "Change", "环比", "前期比"),
    ("주기", "Frequency", "周期", "周期"),
    ("출처 · 기준일", "Source · date", "来源 · 基准日", "出所・基準日"),
    # ---- 묶음 이름 -------------------------------------------------------
    ("원유·에너지", "Crude and energy", "原油·能源", "原油・エネルギー"),
    ("철강", "Steel", "钢铁", "鉄鋼"),
    ("석유화학", "Petrochemicals", "石化", "石油化学"),
    ("비철금속", "Non-ferrous metals", "有色金属", "非鉄金属"),
    ("펄프·종이", "Pulp and paper", "纸浆·纸张", "パルプ・紙"),
    # ---- 품목 -----------------------------------------------------------
    ("두바이유 (싱가포르 FOB 현물)", "Dubai crude (Singapore FOB spot)",
     "迪拜原油（新加坡 FOB 现货）", "ドバイ原油（シンガポールFOB現物）"),
    ("브렌트 (ICE)", "Brent (ICE)", "布伦特（ICE）", "ブレント（ICE）"),
    ("액화천연가스 (한국 수입가 CIF)", "LNG (Korea import price, CIF)",
     "液化天然气（韩国进口价 CIF）", "液化天然ガス（韓国輸入価格CIF）"),
    ("전력용 연료탄 Global Coal Index (호주 뉴캐슬)", "Thermal coal, Global Coal Index (Newcastle, Australia)",
     "动力煤 Global Coal Index（澳洲纽卡斯尔）", "電力用一般炭 Global Coal Index（豪州ニューカッスル）"),
    ("열연코일 3.0x4x8mm (한국 도매가)", "Hot-rolled coil 3.0x4x8mm (Korea wholesale)",
     "热轧卷板 3.0x4x8mm（韩国批发价）", "熱延コイル 3.0x4x8mm（韓国卸売価格）"),
    ("고철 생철 (한국 서울 도매가)", "Steel scrap, pig-iron grade (Seoul wholesale)",
     "废钢 生铁（韩国首尔批发价）", "鉄スクラップ 生鉄（韓国ソウル卸売価格）"),
    ("철광석 61% (북중국 CFR)", "Iron ore 61% (north China CFR)", "铁矿石 61%（中国北方 CFR）", "鉄鉱石61%（中国北部CFR）"),
    ("제철용 원료탄 (호주 FOB)", "Coking coal (Australia FOB)", "炼焦煤（澳洲 FOB）", "製鉄用原料炭（豪州FOB）"),
    ("고철 스크랩 중량A 매입가 (한국, 전월 대비)", "Heavy scrap A, purchase price (Korea, month on month)",
     "废钢 重型A 收购价（韩国，环比）", "鉄スクラップ重量A 買取価格（韓国、前月比）"),
    ("나프타 (일본 CFR)", "Naphtha (Japan CFR)", "石脑油（日本 CFR）", "ナフサ（日本CFR）"),
    ("나프타 (싱가포르 FOB)", "Naphtha (Singapore FOB)", "石脑油（新加坡 FOB）", "ナフサ（シンガポールFOB）"),
    ("에틸렌 (한국 FOB)", "Ethylene (Korea FOB)", "乙烯（韩国 FOB）", "エチレン（韓国FOB）"),
    ("폴리프로필렌 PP 수지용 일반 (한국, 전월 대비)", "Polypropylene, general resin grade (Korea, month on month)",
     "聚丙烯 通用树脂级（韩国，环比）", "ポリプロピレン 汎用樹脂グレード（韓国、前月比）"),
    ("전기동 (LME 현물)", "Copper cathode (LME cash)", "电解铜（LME 现货）", "電気銅（LME現物）"),
    ("알루미늄 (LME 현물)", "Aluminium (LME cash)", "铝（LME 现货）", "アルミニウム（LME現物）"),
    ("니켈 (LME 현물)", "Nickel (LME cash)", "镍（LME 现货）", "ニッケル（LME現物）"),
    ("아연 (LME 현물)", "Zinc (LME cash)", "锌（LME 现货）", "亜鉛（LME現物）"),
    ("납 (LME 현물)", "Lead (LME cash)", "铅（LME 现货）", "鉛（LME現物）"),
    ("주석 (LME 현물)", "Tin (LME cash)", "锡（LME 现货）", "すず（LME現物）"),
    ("전기동 Cu 99.99% (한국 도매, 전월 대비)", "Copper cathode Cu 99.99% (Korea wholesale, month on month)",
     "电解铜 Cu 99.99%（韩国批发，环比）", "電気銅 Cu 99.99%（韓国卸売、前月比）"),
    ("펄프 SBHK (한국 고시가)", "Pulp SBHK (Korea list price)", "纸浆 SBHK（韩国公示价）", "パルプ SBHK（韓国公表価格）"),
    ("OCC 폐골판지 (한국 국내가)", "OCC old corrugated containers (Korea domestic price)",
     "OCC 废瓦楞纸（韩国国内价）", "OCC 古段ボール（韓国国内価格）"),
    # ---- 출처 표기 -------------------------------------------------------
    ("산업통상부·페트로넷", "MOTIR · Petronet", "产业通商部·Petronet", "産業通商部・ペトロネット"),
    ("페트로넷", "Petronet", "Petronet", "ペトロネット"),
    ("산업통상부", "MOTIR", "产业通商部", "産業通商部"),
    ("한국물가협회", "Korea Price Research Center", "韩国物价协会", "韓国物価協会"),
    ("산업통상부·KOMIS", "MOTIR · KOMIS", "产业通商部·KOMIS", "産業通商部・KOMIS"),
    # ---- 각주 -----------------------------------------------------------
    ("표의 값은 각 사이트가 공개한 화면 그대로이고, 계산하거나 추정한 값은 없습니다. 등락률을 표시하지 않은 품목은 —로 두었습니다.",
     "Every figure is exactly what each site publishes on screen; nothing was calculated or estimated. Items without a published change rate show —.",
     "表中数值均为各网站公开页面的原样，未经计算或推算。未公布涨跌幅的品种以 — 表示。",
     "表の値は各サイトが公開している画面のままです。計算・推計した値はありません。騰落率が示されていない品目は — としています。"),
    ("같은 품목이라도 기준이 다릅니다. 산업통상부 나프타는 일본 CFR(USD/ton), 페트로넷 나프타는 싱가포르 FOB(USD/bbl)이고, LME 값은 산업통상부·KOMIS 모두 현물 결제가입니다. 이 페이지의 중국 현물(SunSirs)·관세청 단가와도 기준이 다르니 계약·견적에는 어느 기준인지 확인하세요.",
     "The same item can be quoted on different bases. MOTIR's naphtha is Japan CFR (USD/ton) while Petronet's is Singapore FOB (USD/bbl), and the LME figures on both MOTIR and KOMIS are cash settlement prices. They also differ from the Chinese spot (SunSirs) and Korea Customs unit prices on this page, so check the basis before using them in a contract or quotation.",
     "同一品种的基准并不相同。产业通商部的石脑油为日本 CFR（USD/ton），Petronet 的石脑油为新加坡 FOB（USD/bbl），LME 数值在产业通商部与 KOMIS 均为现货结算价。这些与本页的中国现货（SunSirs）、关税厅单价基准也不同，签约或报价前请确认采用哪一基准。",
     "同じ品目でも基準が異なります。産業通商部のナフサは日本CFR（USD/ton）、ペトロネットのナフサはシンガポールFOB（USD/bbl）で、LMEの値は産業通商部・KOMISいずれも現物決済価格です。本ページの中国現物（SunSirs）や韓国関税庁の単価とも基準が違うため、契約・見積ではどの基準かをご確認ください。"),
    ("정부·공공 5곳은 공정거래조정원 하도급대금 연동 확산 지원본부의 「원재료 가격정보 제공 사이트」 안내를 기준으로 골랐습니다. 값은 영업일마다 갱신되고, 한국물가협회 주요품목은 매월 초에 바뀝니다. 조달청은 연도 이월 결산으로 2026.12.16~2027.1.12 비축물자 판매를 중지한다고 안내했습니다.",
     "The five public sources follow the guide to raw-material price sites published by the sub-contract price linkage support team of the Korea Fair Trade Mediation Agency. Values refresh each business day, and the Korea Price Research Center's key items change early each month. The Public Procurement Service says it will suspend sales of stockpiled materials from 16 December 2026 to 12 January 2027 for the fiscal year-end closing.",
     "这五家政府·公共站点依据韩国公平交易调解院转包价款联动扩散支援本部的「原材料价格信息提供网站」指南选定。价格按营业日更新，韩国物价协会主要品种每月初更新。调达厅公告因年度结转结算，2026.12.16~2027.1.12 暂停储备物资销售。",
     "政府・公共の5サイトは、韓国公正取引調停院 下請代金連動拡散支援本部の「原材料価格情報提供サイト」案内に基づいて選びました。値は営業日ごとに更新され、韓国物価協会の主要品目は毎月初めに変わります。調達庁は年度繰越決算のため2026.12.16～2027.1.12の備蓄物資販売を停止すると案内しています。"),
    # ---- 사이트 카드 -----------------------------------------------------
    ("산업통상부 원자재가격정보", "MOTIR commodity price information",
     "产业通商部 原材料价格信息", "産業通商部 原材料価格情報"),
    ("에너지·철강·석유화학·비철금속·펄프·종이 16종을 일간·주간·월간으로 공개합니다. 표에는 화면에 올라온 최신 기준일 값을 그대로 옮겼고, 새 값이 아직 없는 품목은 이전 기준일을 그대로 두었습니다(추정하지 않음). 경로는 정책·정보 → 통계정보 → 원자재가격정보이고, 기존 주소 motie.go.kr 은 산업통상부 개편 뒤 motir.go.kr 로 넘어갑니다.",
     "Publishes 16 items across energy, steel, petrochemicals, non-ferrous metals, and pulp and paper on daily, weekly and monthly cycles. The table carries the latest dated values shown on screen; items with no new figure yet keep their previous date. Nothing is estimated. Path: Policy and information → Statistics → Commodity prices; the old motie.go.kr address now redirects to motir.go.kr after the ministry's reorganisation.",
     "公开能源、钢铁、石化、有色金属、纸浆与纸张共 16 个品种的日、周、月价格。表中采用页面显示的最新基准日数值，尚无新数值的品种保留此前基准日（不作推算）。路径：政策·信息 → 统计信息 → 原材料价格信息；原地址 motie.go.kr 在产业通商部改编后跳转至 motir.go.kr。",
     "エネルギー・鉄鋼・石油化学・非鉄金属・パルプと紙の16品目を日次・週次・月次で公開しています。表には画面に表示された最新基準日の値をそのまま載せ、新しい値がまだない品目は前の基準日を残しています（推計はしません）。経路は政策・情報 → 統計情報 → 原材料価格情報で、旧アドレス motie.go.kr は産業通商部の改編後 motir.go.kr へ転送されます。"),
    ("한국자원정보서비스 KOMIS", "KOMIS (Korea resource information service)",
     "韩国资源信息服务 KOMIS", "韓国資源情報サービス KOMIS"),
    ("광물가격(비철 6종·희소금속)·광물종합지수·시장전망지표를 로그인 없이 공개합니다. 화면이 자바스크립트로 값을 그려 직접 읽지 못해, LME 공식 고시를 그대로 옮긴 웨스트메탈 표의 비철 6종 현물 결제가를 확인해 표에 넣었습니다. 경로는 광물자원가격 → 비철금속입니다.",
     "Mineral prices (six non-ferrous metals and rare metals), the composite mineral index and market outlook indicators are open without a login. The screen draws its values with JavaScript, so the table uses the six metals' cash settlement prices from the Westmetall table, which reproduces LME official quotes. Path: Mineral prices → Non-ferrous metals.",
     "无需登录即可查看矿物价格（六种有色金属与稀有金属）、矿物综合指数与市场展望指标。该页面以脚本绘制数值、无法直接读取，因此表中六种有色金属采用按 LME 官方报价原样转载的 Westmetall 表现货结算价。路径：矿物资源价格 → 有色金属。",
     "鉱物価格（非鉄6品目・レアメタル）・鉱物総合指数・市場見通し指標をログインなしで公開しています。画面はスクリプトで値を描画するため直接読めず、LME公式気配をそのまま転記したWestmetall表の非鉄6品目の現物決済価格を確認して表に載せています。経路は鉱物資源価格 → 非鉄金属です。"),
    ("한국석유공사 페트로넷", "Petronet (Korea National Oil Corporation)",
     "韩国石油公社 Petronet", "韓国石油公社 ペトロネット"),
    ("일부 무료", "Partly free", "部分免费", "一部無料"),
    ("국제원유(WTI·브렌트·두바이)·국제제품(휘발유·경유·등유·나프타)·국내 주유소·LPG 주간가격을 공개합니다. 국제유가 3종과 나프타(싱가포르 FOB)를 오피넷 국제가격 화면에서 확인해 표에 넣었습니다. 심층 분석 자료 일부는 유료입니다.",
     "Publishes international crude (WTI, Brent, Dubai), refined products (gasoline, diesel, kerosene, naphtha) and Korean pump and LPG weekly prices. The three crude benchmarks and naphtha (Singapore FOB) are taken from the Opinet international price screen. Some in-depth analysis is paid.",
     "公开国际原油（WTI、布伦特、迪拜）、国际油品（汽油、柴油、煤油、石脑油）以及韩国加油站与 LPG 周度价格。三种国际原油与石脑油（新加坡 FOB）取自已确认的 Opinet 国际价格页面。部分深度分析资料为付费。",
     "国際原油（WTI・ブレント・ドバイ）、国際製品（ガソリン・軽油・灯油・ナフサ）、韓国の給油所・LPG週次価格を公開しています。国際原油3種とナフサ（シンガポールFOB）はOpinetの国際価格画面で確認して表に載せています。一部の詳細分析は有料です。"),
    ("유통물가 (한국응용통계연구원)", "Yutong Mulga (Korea Applied Statistics Institute)",
     "流通物价（韩国应用统计研究院）", "流通物価（韓国応用統計研究院）"),
    ("유료", "Paid", "付费", "有料"),
    ("구리·알루미늄·아연 가격과 변동 추이를 회원에게 제공합니다. 메인 화면에도 구리·알루미늄·아연과 금 소매가가 보이지만 기준일이 적혀 있지 않고 최근 LME 값과 크게 달라(구리 11,703달러) 기준일을 확인할 수 없어 표에는 넣지 않았습니다.",
     "Provides copper, aluminium and zinc prices with trend charts to members. Its front page does show copper, aluminium, zinc and retail gold prices, but with no date stated and far from recent LME levels (copper 11,703 dollars), so the date could not be established and we left them out of the table.",
     "向会员提供铜、铝、锌价格与走势。首页虽显示铜、铝、锌和黄金零售价，但未标注基准日，且与近期 LME 价格相差很大（铜 11,703 美元），无法确认基准日，因此未列入表中。",
     "銅・アルミニウム・亜鉛の価格と推移を会員に提供しています。トップページにも銅・アルミ・亜鉛と金の小売価格が表示されますが、基準日の表示がなく直近のLME値と大きく異なる（銅 11,703ドル）ため基準日を確認できず、表には載せていません。"),
    ("물가자료 인터넷 회원제(연 27만 원)로 20만 품목을 제공합니다. 다만 메인 화면에 2026년 12월 주요품목 가격변동 현황을 무료로 보여 주므로 PP·전기동·고철 3종을 표에 넣었습니다.",
     "Its price database covers 200,000 items on a paid internet membership (270,000 won a year). Because the front page shows the December 2026 price changes for key items free of charge, we added PP, copper cathode and scrap to the table.",
     "以物价资料网络会员制（年 27 万韩元）提供 20 万个品种。由于首页免费显示 2026 年 12 月主要品种价格变动，表中加入了 PP、电解铜、废钢三个品种。",
     "物価資料のインターネット会員制（年27万ウォン）で20万品目を提供しています。ただしトップページに2026年12月の主要品目価格変動を無料で表示しているため、PP・電気銅・鉄スクラップの3品目を表に載せました。"),
    ("무료·유료 구분과 확인 경로는 공정거래조정원 안내를 따랐습니다.",
     "Free and paid categories and access routes follow the Fair Trade Mediation Agency's guide.",
     "免费·付费区分与查询路径依据公平交易调解院的指南。",
     "無料・有料の区分と確認経路は公正取引調停院の案内に従いました。"),
    # ---- 무료 시황 허브(12곳) -------------------------------------------
    ("KOMIS 한국자원정보서비스", "KOMIS (Korea resource information service)",
     "KOMIS 韩国资源信息服务", "KOMIS 韓国資源情報サービス"),
    ("에너지·철강·석유화학·비철 16종", "16 energy, steel, petrochemical and metal prices",
     "能源·钢铁·石化·有色 16 种", "エネルギー・鉄鋼・石化・非鉄16品目"),
    ("LME 비철 6종·희소금속·광물지수", "Six LME metals, rare metals and the mineral index",
     "LME 六种有色·稀有金属·矿物指数", "LME非鉄6品目・レアメタル・鉱物指数"),
    ("국제원유·제품·국내 주유소 가격", "Crude, products and Korean pump prices",
     "国际原油·油品·韩国加油站价格", "国際原油・製品・韓国給油所価格"),
    ("12곳 바로가기", "12 sources", "12 个站点", "12サイト"),
    ("무료 시황 바로가기 — 실무자가 매일 여는 12곳",
     "Free market shortcuts — twelve sites practitioners open daily",
     "免费行情入口 — 实务者每天打开的 12 个站点",
     "無料市況ハブ — 実務者が毎日開く12サイト"),
    # ---- 날짜 줄(정규식 패턴) -------------------------------------------
]

PATTERN = {"ko": r"^기준일 (\d{4}-\d{2}-\d{2}) · 확인 (.+)$",
           "en": "As of $1 · checked $2",
           "zh": "基准日 $1 · 核实 $2",
           "ja": "基準日 $1 · 確認 $2"}


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.out = set()

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if self.skip:
            return
        t = re.sub(r"\s+", " ", data).strip()
        if t and HANGUL.search(t):
            self.out.add(t)


def main():
    with open(PAGE, encoding="utf-8") as f:
        page = f.read()
    c = Collector()
    c.feed(page)
    present = c.out

    missing = [ko for ko, _, _, _ in T if ko not in present]
    # 허브 문구는 market.html 안에 있으므로 위 목록에 포함됩니다. 없으면 오타·문장 변경.
    if missing:
        print("market.html 에 없는 문장이 있습니다(오타·문장 변경 확인):")
        for m in missing:
            print("  ·", m)
        sys.exit(1)

    with open(OV, encoding="utf-8") as f:
        ov = json.load(f)
    strings = ov.setdefault("strings", {})
    added = skipped = 0
    for ko, en, zh, ja in T:
        if ko in strings:
            skipped += 1
            continue
        strings[ko] = [en, zh, ja]
        added += 1
    pats = ov.setdefault("patterns", [])
    if not any(p.get("ko") == PATTERN["ko"] for p in pats):
        pats.append(dict(PATTERN))
        print("patterns: 기준일 줄 패턴을 추가했습니다.")
    with open(OV, "w", encoding="utf-8") as f:
        json.dump(ov, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"overrides.json: {added}개 추가 · {skipped}개 이미 있음 · 총 {len(strings)}개")


if __name__ == "__main__":
    main()
