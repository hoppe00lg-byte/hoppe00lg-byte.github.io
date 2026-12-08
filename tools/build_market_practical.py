#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""market.html 4개국어에 '실무 지표 4종' 섹션을 주입합니다.

  python3 tools/build_market_practical.py

data/market-practical.json 의 실제 조회값으로
  ① 관세청 HS별 수출입 단가  ② 중국 엔지니어링 플라스틱 현물
  ③ 유가 시차 매입·관망 시그널  ④ 나프타·BDI
와 #market-sources 상단의 무료 시황 허브를 만듭니다.
마커(<!-- PRACTICAL:START --> 등) 사이만 다시 쓰므로 여러 번 실행해도 안전합니다.
"""
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DATA = json.load(open(os.path.join(ROOT, "data", "market-practical.json"), encoding="utf-8"))

PAGES = [("market.html", "", "ko"), ("en/market.html", "../", "en"),
         ("zh/market.html", "../", "zh"), ("ja/market.html", "../", "ja")]

NAMES = {
    "pc": {"ko": "폴리카보네이트 (PC)", "en": "Polycarbonate (PC)", "zh": "聚碳酸酯（PC）", "ja": "ポリカーボネート（PC）"},
    "pp": {"ko": "폴리프로필렌 (PP)", "en": "Polypropylene (PP)", "zh": "聚丙烯（PP）", "ja": "ポリプロピレン（PP）"},
    "pe": {"ko": "에틸렌 중합체 (PE)", "en": "Polymers of ethylene (PE)", "zh": "乙烯聚合物（PE）", "ja": "エチレン重合体（PE）"},
    "abs": {"ko": "ABS 수지", "en": "ABS resin", "zh": "ABS 树脂", "ja": "ABS樹脂"},
    "pet": {"ko": "PET (점도 78ml/g 이상)", "en": "PET (viscosity ≥78 ml/g)", "zh": "PET（黏度≥78ml/g）", "ja": "PET（粘度78ml/g以上）"},
    "pa6": {"ko": "폴리아미드6 (PA6)", "en": "Polyamide 6 (PA6)", "zh": "聚酰胺6（PA6）", "ja": "ポリアミド6（PA6）"},
    "pa66": {"ko": "폴리아미드66 (PA66)", "en": "Polyamide 66 (PA66)", "zh": "聚酰胺66（PA66）", "ja": "ポリアミド66（PA66）"},
    "pom": {"ko": "폴리아세탈 (POM)", "en": "Polyacetal (POM)", "zh": "聚甲醛（POM）", "ja": "ポリアセタール（POM）"},
    "pbt": {"ko": "PBT 수지", "en": "PBT resin", "zh": "PBT 树脂", "ja": "PBT樹脂"},
}

T = {
 "ko": {
  "top_label": "실무 지표 바로가기",
  "top": [("HS별 수출입 단가", "관세청 2026.10"), ("중국 EP 현물", "@SUN@"),
          ("중국 8대 산업", "@PPI@"),
          ("매입·관망 시그널", "유가 시차 2~4주"), ("나프타·BDI", "@FR@"),
          ("무료 시황 허브", "12곳 바로가기")],
  "back": "시황표로 ↑",
  "hs_kicker": "CUSTOMS UNIT PRICE",
  "hs_title": "관세청 HS코드별 수출입 단가 — 재생 PC 포함 플라스틱 수지 5종",
  "hs_sub": "관세청 수출입무역통계에서 직접 조회한 2026년 1~10월 월별 중량·금액으로 계산한 kg당 달러 단가입니다. 품목별 최신 확정월은 2026년 10월(수리일 기준)이고, 추정·보간한 값은 넣지 않았습니다.",
  "hs_note": "단가는 월별 금액(천 달러)을 중량(kg)으로 나눠 계산했습니다. 같은 HS라도 등급·원산지·계약조건이 달라 수출 단가와 수입 단가가 다릅니다. 재생 PC는 별도 HS가 없어 신재와 같은 3907.40에 함께 집계됩니다.",
  "hs_src": "출처: 관세청 수출입무역통계 (품목별 · 월별 · 2026.01~2026.10 · 수리일 · Kg)",
  "hs_nov": "2026년 11월 잠정치는 품목별 확정 공표 전이라 넣지 않았습니다.",
  "l_x": "수출", "l_m": "수입", "l_mom": "전월", "l_spread": "수입−수출",
  "l_avg3": "3개월 평균 (8~10월)", "l_avg10": "10개월 평균",
  "l_table": "월별 10개월 표", "l_month": "월", "l_xw": "수출 중량(kg)",
  "l_xu": "수출 단가(USD/kg)", "l_mw": "수입 중량(kg)", "l_mu": "수입 단가(USD/kg)",
  "bas_pbt": "华东 중저점도 PBT 수지",
  "bas_pom": "华东 现货",
  "src_sunsirs": "SunSirs 100대 원자재 현물 (일반 등급)",
  "src_abs": "SunSirs 현물 + 100ppi ABS 기준가",
  "src_pom": "隆众资讯(MySteel) POM 주간·월간",
  "src_pbt": "隆众资讯 PBT 주간 + 월보(광전통신)",
  "mb_abs": "11/1 12,850 대비",
  "mb_pbt": "10/9~11/19 누적",
  "src_naphtha": "SunSirs 나프타·에틸렌 스프레드",
  "src_bdi": "발틱해운거래소(Reuters 인용)",
  "l_source": "출처", "l_ppi": "100ppi 상세",
  "su_kicker": "CHINA ENGINEERING PLASTICS",
  "su_title": "중국 엔지니어링 플라스틱 현물 추세 — PC·ABS·PA6·PA66·POM·PBT",
  "su_sub": "SunSirs(生意社)가 공개하는 중국 현물 기준가(RMB/t)와 일간·주간·월간 변동률입니다. PC·ABS·PA6·PA66는 SunSirs 100대 원자재 표, POM·PBT는 SunSirs가 지수로 공표하지 않아 隆众资讯(MySteel) 공개 시세를 썼습니다.",
  "su_note": "SunSirs 기준가는 일반 등급·대량 거래 기준입니다. 실제 계약가는 등급·결제조건·물류비에 따라 다릅니다. PBT 주간 변동률은 원문이 수치를 공개하지 않아 방향(하락)만 적었습니다.",
  "l_day": "일", "l_week": "주", "l_monthchg": "월", "l_basis": "기준",
  "l_fallback": "기준값", "l_live": "실시간",
  "sg_kicker": "LEAD–LAG SIGNAL",
  "sg_title": "유가↔플라스틱 시차 2~4주 — 오늘의 매입·관망 시그널",
  "sg_sub": "원유·나프타가 움직인 뒤 아시아 수지 CIF 견적과 국내 도착원가에 반영되기까지 통상 2~4주가 걸립니다. 그래서 유가(선행) → 중국 선물·현물(동행) → 관세청 수입단가(후행) 순서로 읽습니다. 아래 카드는 이 페이지의 WTI·원/달러·DCE PP/LLDPE 값을 60초마다 다시 읽어 점수를 계산합니다.",
  "sg_in_oil": "유가 (WTI)", "sg_in_fx": "환율 (USD/KRW)", "sg_in_cn": "중국 선물 (DCE PP·LLDPE)",
  "sg_label": "오늘의 판단",
  "sg_buy": "매입 검토 — 원가 상승 압력", "sg_mid": "중립 · 분할 매입", "sg_wait": "관망 — 원가 하락 압력",
  "sg_rules": "점수 계산 규칙 (참고용)",
  "sg_rules_rows": [
    "유가 WTI 일간 +1% 이상 → +1.0 · 0~+1% → +0.5 · 0~−1% → −0.5 · −1% 이하 → −1.0",
    "중국 선물 DCE PP·LLDPE 일간 평균도 같은 기준 → 최대 ±1.0",
    "원/달러 +0.3% 이상(원화 약세) → +0.5 · −0.3% 이하(원화 강세) → −0.5",
    "합계 +1.0 이상 매입 검토 · −1.0 이하 관망 · 그 사이는 중립(분할 매입)",
    "공개 시세로 만든 참고 지표입니다. 최종 발주 판단과 책임은 실무자에게 있습니다.",
  ],
  "sg_routine": "5분 시황 체크 루틴",
  "sg_steps": [
    ("0:00", "유가부터", "WTI·브렌트의 전일 종가와 방향을 봅니다. ±3% 급등락이면 원인(공급 차질·수요 지표)을 한 줄로 적어 둡니다."),
    ("1:00", "원/달러", "같은 날 환율이 0.3% 이상 움직였는지 확인합니다. 원화 약세는 수입 원가를 바로 올립니다."),
    ("2:00", "중국 선물", "DCE PP·LLDPE 주력 계약의 일간 변동을 봅니다. 중국 내수 수요의 선행 신호입니다."),
    ("3:00", "중국 현물", "SunSirs PC·ABS·PA6 가격과 주간 변동률을 봅니다. 선물과 현물이 같은 방향이면 추세로 읽습니다."),
    ("4:00", "판단·기록", "시그널과 재고·계약 일정을 맞춰 발주/관망을 정하고 근거를 한 줄 남깁니다. 주 1회는 위 관세청 단가표로 실제 통관 단가를 확인합니다."),
  ],
  "sg_note": "실시간 조회에 실패하면 이 페이지 시황표의 기준값(전일 종가)으로 계산합니다.",
  "fr_kicker": "NAPHTHA & FREIGHT",
  "fr_title": "나프타(CFR Japan)·BDI(발틱운임지수) — 원료와 운임",
  "fr_sub": "플라스틱 원가의 출발점인 나프타 CFR Japan과, 원료·제품을 실어 나르는 건화물 운임의 기준인 BDI입니다. 둘 다 공개 보도·공시로 확인된 최신 실측값입니다.",
  "fr_nap": "나프타 CFR Japan (MOPJ)", "fr_spread": "에틸렌−나프타 스프레드",
  "fr_prev": "전일 대비", "fr_prevmonth": "전월 대비",
  "fr_bdi": "BDI (발틱운임지수)", "fr_m1": "1개월", "fr_y1": "1년",
  "fr_cape": "케이프사이즈", "fr_pana": "파나막스", "fr_supra": "수프라막스",
  "fr_note": "나프타는 SunSirs가 공표한 2026-12-02 일본 CFR 평가치(837.50달러·에틸렌-나프타 스프레드 92.50달러)이고, BDI는 2026-12-04(금) 종가입니다. 나프타는 일일 평가, BDI는 영업일 1회 공표라 이 페이지의 실시간 카드와 갱신 주기가 다르며, 위 시황표의 나프타(로이터 12/4 M1 821.75달러)와는 평가기관·기준일이 다릅니다.",
  "hub_title": "무료 시황 바로가기 — 실무자가 매일 여는 12곳",
  "hub_sub": "로그인 없이 열리는 공개 페이지만 골랐습니다. 매일 쓰는 곳에서 주간·월간 순서로 배치했습니다.",
 },
 "en": {
  "top_label": "Practical indicators",
  "top": [("HS unit prices", "Customs, Oct 2026"), ("China EP spot", "@SUN@"),
          ("China 8 sectors", "@PPI@"),
          ("Buy-or-wait signal", "2–4 week lag"), ("Naphtha & BDI", "@FR@"),
          ("Free market hub", "12 sites")],
  "back": "To the table ↑",
  "hs_kicker": "CUSTOMS UNIT PRICE",
  "hs_title": "Korea Customs unit prices by HS code — five plastic resins including recycled PC",
  "hs_sub": "US dollars per kilogram, calculated from the monthly weight and value Korea Customs publishes for January–October 2026. October 2026 is the latest confirmed month for item-level data (by acceptance date); no estimates or interpolations are included.",
  "hs_note": "Unit price = monthly value (thousand USD) ÷ weight (kg). The same HS code can carry different grades, origins and contract terms, so export and import unit prices differ. Recycled PC has no separate HS code and is counted inside 3907.40 together with virgin resin.",
  "hs_src": "Source: Korea Customs Service trade statistics (by item · monthly · 2026.01–2026.10 · acceptance date · kg)",
  "hs_nov": "November 2026 provisional figures are not included because item-level data is not yet confirmed.",
  "l_x": "Export", "l_m": "Import", "l_mom": "MoM", "l_spread": "Import−export",
  "l_avg3": "3-month avg (Aug–Oct)", "l_avg10": "10-month avg",
  "l_table": "Monthly table (10 months)", "l_month": "Month", "l_xw": "Export weight (kg)",
  "l_xu": "Export USD/kg", "l_mw": "Import weight (kg)", "l_mu": "Import USD/kg",
  "bas_pbt": "East China mid-low viscosity PBT",
  "bas_pom": "East China spot",
  "src_sunsirs": "SunSirs top-100 spot (general grade)",
  "src_abs": "SunSirs spot + 100ppi ABS benchmark",
  "src_pom": "Longzhong (MySteel) POM weekly and monthly",
  "src_pbt": "Longzhong PBT weekly + monthly (OFEC)",
  "mb_abs": "vs 12,850 on 11/1",
  "mb_pbt": "cumulative 10/9–11/19",
  "src_naphtha": "SunSirs naphtha–ethylene spread",
  "src_bdi": "Baltic Exchange (via Reuters)",
  "l_source": "Source", "l_ppi": "100ppi detail",
  "su_kicker": "CHINA ENGINEERING PLASTICS",
  "su_title": "China engineering plastics spot — PC, ABS, PA6, PA66, POM, PBT",
  "su_sub": "China spot benchmarks in CNY/t published by SunSirs, with daily, weekly and monthly changes. PC, ABS, PA6 and PA66 come from the SunSirs top-100 spot table; SunSirs does not publish POM or PBT as an index, so their spot prices are taken from public Longzhong (MySteel) reports.",
  "su_note": "SunSirs benchmarks refer to general grade, large-lot trade. Actual contract prices vary by grade, payment terms and logistics. For PBT the weekly report discloses no percentage, so only the direction (down) is shown.",
  "l_day": "Day", "l_week": "Week", "l_monthchg": "Month", "l_basis": "Basis",
  "l_fallback": "reference", "l_live": "live",
  "sg_kicker": "LEAD–LAG SIGNAL",
  "sg_title": "Oil-to-plastics lag of 2–4 weeks — today's buy-or-wait signal",
  "sg_sub": "After crude and naphtha move, it usually takes 2–4 weeks before Asian resin CIF quotes and Korean landed costs reflect it. Read the chain in order: crude (leading) → China futures and spot (coincident) → Korea Customs unit prices (lagging). The card below recalculates a score every 60 seconds from this page's WTI, USD/KRW and DCE PP/LLDPE values.",
  "sg_in_oil": "Crude (WTI)", "sg_in_fx": "FX (USD/KRW)", "sg_in_cn": "China futures (DCE PP·LLDPE)",
  "sg_label": "Today's call",
  "sg_buy": "Buy review — upward cost pressure", "sg_mid": "Neutral · split purchases", "sg_wait": "Wait — downward cost pressure",
  "sg_rules": "Scoring rules (reference)",
  "sg_rules_rows": [
    "WTI daily +1% or more → +1.0 · 0 to +1% → +0.5 · 0 to −1% → −0.5 · −1% or less → −1.0",
    "Average daily change of DCE PP and LLDPE uses the same scale → up to ±1.0",
    "USD/KRW +0.3% or more (weaker KRW) → +0.5 · −0.3% or less (stronger KRW) → −0.5",
    "Total +1.0 or more: buy review · −1.0 or less: wait · in between: neutral (split purchases)",
    "A reference gauge built from public quotes. The final purchasing decision and its responsibility stay with the practitioner.",
  ],
  "sg_routine": "Five-minute market check",
  "sg_steps": [
    ("0:00", "Start with crude", "Check WTI and Brent against the previous close. If they moved ±3% or more, note the cause (supply disruption, demand data) in one line."),
    ("1:00", "USD/KRW", "See whether the won moved 0.3% or more that day. A weaker won raises import cost immediately."),
    ("2:00", "China futures", "Check the daily move of the front DCE PP and LLDPE contracts. It is a leading signal for Chinese domestic demand."),
    ("3:00", "China spot", "Look at SunSirs PC, ABS and PA6 prices and their weekly change. When futures and spot point the same way, treat it as a trend."),
    ("4:00", "Decide and log", "Match the signal against inventory and contract schedules, decide to buy or wait, and write down the reason in one line. Once a week, verify actual customs unit prices in the table above."),
  ],
  "sg_note": "If live quotes fail, the card uses the closing values already on this page.",
  "fr_kicker": "NAPHTHA & FREIGHT",
  "fr_title": "Naphtha (CFR Japan) and the Baltic Dry Index — feedstock and freight",
  "fr_sub": "Naphtha CFR Japan is where plastics cost starts; the BDI is the benchmark for the dry-bulk freight that carries raw materials and products. Both are the latest measured values confirmed in public reports and disclosures.",
  "fr_nap": "Naphtha CFR Japan (MOPJ)", "fr_spread": "Ethylene–naphtha spread",
  "fr_prev": "vs previous day", "fr_prevmonth": "vs previous month",
  "fr_bdi": "BDI (Baltic Dry Index)", "fr_m1": "1 month", "fr_y1": "1 year",
  "fr_cape": "Capesize", "fr_pana": "Panamax", "fr_supra": "Supramax",
  "fr_note": "Naphtha is SunSirs\u2019 2 Dec 2026 CFR Japan assessment (USD 837.50/t, ethylene-naphtha spread USD 92.50/t); the BDI is the 4 Dec 2026 (Fri) close. Naphtha is assessed daily and the BDI is published once per business day, so they do not update with the live cards above, and the naphtha in the board above (Reuters 4 Dec M1, USD 821.75/t) comes from a different assessor and date.",
  "hub_title": "Free market shortcuts — twelve sites practitioners open daily",
  "hub_sub": "Only public pages that open without a login, ordered from daily to weekly use.",
 },
 "zh": {
  "top_label": "实务指标",
  "top": [("HS 编码单价", "关税厅 2026.10"), ("中国工程塑料现货", "@SUN@"),
          ("中国八大行业", "@PPI@"),
          ("采购/观望信号", "油价时差 2~4 周"), ("石脑油·BDI", "@FR@"),
          ("免费行情入口", "12 个站点")],
  "back": "返回行情表 ↑",
  "hs_kicker": "CUSTOMS UNIT PRICE",
  "hs_title": "韩国关税厅 HS 编码进出口单价 — 含再生 PC 的五种塑料树脂",
  "hs_sub": "按韩国关税厅公布的 2026 年 1~10 月逐月重量与金额计算的每公斤美元单价。品目级最新确定月份为 2026 年 10 月（按受理日），未加入任何估算或插值。",
  "hs_note": "单价 = 月度金额（千美元）÷ 重量（kg）。同一 HS 编码下等级、原产地、合同条件不同，出口与进口单价会有差异。再生 PC 没有单独 HS 编码，与原生料一同计入 3907.40。",
  "hs_src": "来源：韩国关税厅进出口贸易统计（品目别 · 月度 · 2026.01–2026.10 · 受理日 · kg）",
  "hs_nov": "2026 年 11 月暂定值因品目级数据尚未确定，未予列入。",
  "l_x": "出口", "l_m": "进口", "l_mom": "环比", "l_spread": "进口−出口",
  "l_avg3": "3 个月平均（8~10 月）", "l_avg10": "10 个月平均",
  "l_table": "逐月表（10 个月）", "l_month": "月份", "l_xw": "出口重量(kg)",
  "l_xu": "出口单价(USD/kg)", "l_mw": "进口重量(kg)", "l_mu": "进口单价(USD/kg)",
  "bas_pbt": "华东中低黏度 PBT 树脂",
  "bas_pom": "华东现货",
  "src_sunsirs": "SunSirs 100 种大宗商品现货（通用等级）",
  "src_abs": "SunSirs 现货 + 100ppi ABS 基准价",
  "src_pom": "隆众资讯（MySteel）POM 周报·月报",
  "src_pbt": "隆众资讯 PBT 周报 + 月报（光电通信）",
  "mb_abs": "较 11/1 的 12,850",
  "mb_pbt": "10/9~11/19 累计",
  "src_naphtha": "SunSirs 石脑油·乙烯价差",
  "src_bdi": "波罗的海交易所（路透社引用）",
  "l_source": "来源", "l_ppi": "100ppi 详情",
  "su_kicker": "CHINA ENGINEERING PLASTICS",
  "su_title": "中国工程塑料现货走势 — PC、ABS、PA6、PA66、POM、PBT",
  "su_sub": "SunSirs（生意社）公布的中国现货基准价（元/吨）及日、周、月涨跌幅。PC、ABS、PA6、PA66 取自 SunSirs 100 种大宗商品现货表；POM、PBT 未被 SunSirs 列为指数品种，采用隆众资讯（MySteel）公开报价。",
  "su_note": "SunSirs 基准价为通用等级、大批量交易参考价，实际合同价因等级、付款条件与物流费用而异。PBT 周报未公布具体百分比，仅标注方向（下跌）。",
  "l_day": "日", "l_week": "周", "l_monthchg": "月", "l_basis": "基准",
  "l_fallback": "基准值", "l_live": "实时",
  "sg_kicker": "LEAD–LAG SIGNAL",
  "sg_title": "油价与塑料的 2~4 周时差 — 今日采购/观望信号",
  "sg_sub": "原油和石脑油变动后，通常需要 2~4 周才反映到亚洲树脂 CIF 报价和韩国到岸成本。因此按原油（领先）→ 中国期货·现货（同步）→ 关税厅进口单价（滞后）的顺序阅读。下方卡片每 60 秒重新读取本页的 WTI、美元/韩元和 DCE PP/LLDPE 数值计算分数。",
  "sg_in_oil": "原油（WTI）", "sg_in_fx": "汇率（USD/KRW）", "sg_in_cn": "中国期货（DCE PP·LLDPE）",
  "sg_label": "今日判断",
  "sg_buy": "建议采购 — 成本上行压力", "sg_mid": "中性 · 分批采购", "sg_wait": "观望 — 成本下行压力",
  "sg_rules": "评分规则（仅供参考）",
  "sg_rules_rows": [
    "WTI 日涨跌幅 +1% 以上 → +1.0 · 0~+1% → +0.5 · 0~−1% → −0.5 · −1% 以下 → −1.0",
    "DCE PP 与 LLDPE 日涨跌幅平均值同样计算 → 最高 ±1.0",
    "美元/韩元 +0.3% 以上（韩元走弱）→ +0.5 · −0.3% 以下（韩元走强）→ −0.5",
    "合计 +1.0 以上建议采购 · −1.0 以下观望 · 其间为中性（分批采购）",
    "本指标由公开行情计算，仅供参考。最终采购判断与责任在实务者本人。",
  ],
  "sg_routine": "5 分钟行情检查流程",
  "sg_steps": [
    ("0:00", "先看原油", "查看 WTI、布伦特相对前一交易日的收盘与方向。若波动 ±3% 以上，用一句话记下原因（供应中断、需求数据）。"),
    ("1:00", "美元/韩元", "确认当日汇率是否变动 0.3% 以上。韩元走弱会立刻抬高进口成本。"),
    ("2:00", "中国期货", "查看 DCE PP、LLDPE 主力合约的日变动，这是中国内需的领先信号。"),
    ("3:00", "中国现货", "查看 SunSirs 的 PC、ABS、PA6 价格与周涨跌幅。期货与现货同向时视为趋势。"),
    ("4:00", "判断与记录", "将信号与库存、合同日程对照，决定采购或观望，并写下一行依据。每周一次用上方关税厅单价表核对实际通关单价。"),
  ],
  "sg_note": "实时数据获取失败时，使用本页行情表的基准值（前一日收盘）计算。",
  "fr_kicker": "NAPHTHA & FREIGHT",
  "fr_title": "石脑油（CFR Japan）与 BDI（波罗的海干散货指数）— 原料与运价",
  "fr_sub": "石脑油 CFR Japan 是塑料成本的起点；BDI 是运输原料与产品的干散货运价基准。两者均为公开报道与公告确认的最新实测值。",
  "fr_nap": "石脑油 CFR Japan（MOPJ）", "fr_spread": "乙烯−石脑油价差",
  "fr_prev": "较前一日", "fr_prevmonth": "较上月",
  "fr_bdi": "BDI（波罗的海干散货指数）", "fr_m1": "1 个月", "fr_y1": "1 年",
  "fr_cape": "海岬型", "fr_pana": "巴拿马型", "fr_supra": "超灵便型",
  "fr_note": "石脑油为 SunSirs 公布的 2026-12-02 日本 CFR 评估值（837.50 美元/吨，乙烯-石脑油价差 92.50 美元/吨），BDI 为 2026-12-04（周五）收盘值。石脑油每日评估、BDI 每营业日公布一次，更新周期与上方实时卡片不同；与上方报价表中的石脑油（路透 12/4 M1，821.75 美元/吨）评估机构和日期不同。",
  "hub_title": "免费行情入口 — 实务者每天打开的 12 个站点",
  "hub_sub": "只选无需登录即可打开的公开页面，按每日到每周的使用频率排列。",
 },
 "ja": {
  "top_label": "実務指標",
  "top": [("HS別 単価", "関税庁 2026.10"), ("中国EP現物", "@SUN@"),
          ("中国8業種", "@PPI@"),
          ("仕入れ・様子見", "原油の遅れ2〜4週"), ("ナフサ・BDI", "@FR@"),
          ("無料市況ハブ", "12サイト")],
  "back": "市況表へ ↑",
  "hs_kicker": "CUSTOMS UNIT PRICE",
  "hs_title": "韓国関税庁 HSコード別 輸出入単価 — 再生PCを含むプラスチック樹脂5種",
  "hs_sub": "韓国関税庁が公表する2026年1〜10月の月別重量・金額から算出した1kgあたりの米ドル単価です。品目別の最新確定月は2026年10月（受付日基準）で、推計・補間した値は入れていません。",
  "hs_note": "単価＝月別金額（千ドル）÷重量（kg）。同じHSコードでもグレード・原産地・契約条件が異なるため、輸出単価と輸入単価は一致しません。再生PCは独立したHSコードがなく、バージン材と同じ3907.40に含まれます。",
  "hs_src": "出所：韓国関税庁 輸出入貿易統計（品目別・月別・2026.01〜2026.10・受付日・kg）",
  "hs_nov": "2026年11月の暫定値は品目別の確定公表前のため掲載していません。",
  "l_x": "輸出", "l_m": "輸入", "l_mom": "前月比", "l_spread": "輸入−輸出",
  "l_avg3": "3か月平均（8〜10月）", "l_avg10": "10か月平均",
  "l_table": "月別表（10か月）", "l_month": "月", "l_xw": "輸出重量(kg)",
  "l_xu": "輸出単価(USD/kg)", "l_mw": "輸入重量(kg)", "l_mu": "輸入単価(USD/kg)",
  "bas_pbt": "華東 中低粘度 PBT樹脂",
  "bas_pom": "華東 現物",
  "src_sunsirs": "SunSirs 主要100品目 現物（汎用グレード）",
  "src_abs": "SunSirs 現物 + 100ppi ABS 基準価格",
  "src_pom": "隆衆資訊（MySteel）POM 週報・月報",
  "src_pbt": "隆衆資訊 PBT 週報 + 月報（光電通信）",
  "mb_abs": "11/1 の 12,850 比",
  "mb_pbt": "10/9〜11/19 累計",
  "src_naphtha": "SunSirs ナフサ・エチレン・スプレッド",
  "src_bdi": "バルチック海運取引所（Reuters 引用）",
  "l_source": "出所", "l_ppi": "100ppi 詳細",
  "su_kicker": "CHINA ENGINEERING PLASTICS",
  "su_title": "中国エンジニアリングプラスチック現物 — PC・ABS・PA6・PA66・POM・PBT",
  "su_sub": "SunSirs（生意社）が公表する中国現物基準価格（元/トン）と日・週・月の変動率です。PC・ABS・PA6・PA66はSunSirsの主要100品目現物表、POM・PBTはSunSirsが指数として公表していないため、隆衆資訊（MySteel）の公開市況を使いました。",
  "su_note": "SunSirs基準価格は汎用グレード・大口取引の参考値です。実際の契約価格はグレード・決済条件・物流費で変わります。PBTの週次変動率は原典が数値を公表していないため、方向（下落）のみ記載しました。",
  "l_day": "日", "l_week": "週", "l_monthchg": "月", "l_basis": "基準",
  "l_fallback": "基準値", "l_live": "リアルタイム",
  "sg_kicker": "LEAD–LAG SIGNAL",
  "sg_title": "原油からプラスチックへの2〜4週間の遅れ — 本日の仕入れ・様子見シグナル",
  "sg_sub": "原油・ナフサが動いてからアジア樹脂のCIF見積と韓国の着地コストに反映されるまで、通常2〜4週間かかります。原油（先行）→中国先物・現物（同時）→関税庁輸入単価（遅行）の順に読みます。下のカードは本ページのWTI・USD/KRW・DCE PP/LLDPEを60秒ごとに読み直してスコアを計算します。",
  "sg_in_oil": "原油（WTI）", "sg_in_fx": "為替（USD/KRW）", "sg_in_cn": "中国先物（DCE PP・LLDPE）",
  "sg_label": "本日の判断",
  "sg_buy": "仕入れ検討 — コスト上昇圧力", "sg_mid": "中立・分割仕入れ", "sg_wait": "様子見 — コスト下落圧力",
  "sg_rules": "スコア計算ルール（参考）",
  "sg_rules_rows": [
    "WTIの日次変化 +1%以上 → +1.0 · 0〜+1% → +0.5 · 0〜−1% → −0.5 · −1%以下 → −1.0",
    "DCE PP・LLDPEの日次変化平均も同じ基準 → 最大±1.0",
    "USD/KRW +0.3%以上（ウォン安）→ +0.5 · −0.3%以下（ウォン高）→ −0.5",
    "合計 +1.0以上は仕入れ検討 · −1.0以下は様子見 · その間は中立（分割仕入れ）",
    "公開市況から作った参考指標です。最終的な発注判断と責任は実務者にあります。",
  ],
  "sg_routine": "5分間の市況チェック",
  "sg_steps": [
    ("0:00", "まず原油", "WTI・ブレントの前日終値と方向を確認します。±3%以上の急変なら原因（供給障害・需要指標）を一行で記録します。"),
    ("1:00", "USD/KRW", "同日に為替が0.3%以上動いたかを見ます。ウォン安は輸入コストをすぐに押し上げます。"),
    ("2:00", "中国先物", "DCE PP・LLDPE主力の日次変化を確認します。中国内需の先行シグナルです。"),
    ("3:00", "中国現物", "SunSirsのPC・ABS・PA6価格と週次変化を見ます。先物と現物が同方向ならトレンドと読ます。"),
    ("4:00", "判断と記録", "シグナルと在庫・契約日程を照らして発注か様子見を決め、根拠を一行残します。週1回は上の関税庁単価表で実際の通関単価を確認します。"),
  ],
  "sg_note": "リアルタイム取得に失敗した場合は、本ページ市況表の基準値（前日終値）で計算します。",
  "fr_kicker": "NAPHTHA & FREIGHT",
  "fr_title": "ナフサ（CFR Japan）とBDI（バルチック海運指数）— 原料と運賃",
  "fr_sub": "プラスチックコストの出発点であるナフサCFR Japanと、原料・製品を運ぶドライバルク運賃の基準であるBDIです。いずれも公開報道・開示で確認した最新の実測値です。",
  "fr_nap": "ナフサ CFR Japan（MOPJ）", "fr_spread": "エチレン−ナフサ・スプレッド",
  "fr_prev": "前日比", "fr_prevmonth": "前月比",
  "fr_bdi": "BDI（バルチック海運指数）", "fr_m1": "1か月", "fr_y1": "1年",
  "fr_cape": "ケープサイズ", "fr_pana": "パナマックス", "fr_supra": "スープラマックス",
  "fr_note": "ナフサはSunSirsが公表した2026-12-02の日本CFR評価値（837.50ドル／エチレン-ナフサ・スプレッド92.50ドル）、BDIは2026-12-04（金）の終値です。ナフサは毎日評価、BDIは営業日1回の公表のため、上のリアルタイムカードとは更新周期が異なり、上の市況表のナフサ（ロイター12/4 M1、821.75ドル）とは評価機関・基準日が異なります。",
  "hub_title": "無料市況ハブ — 実務者が毎日開く12サイト",
  "hub_sub": "ログイン不要で開ける公開ページのみ。毎日使う順から週次へ並べています。",
 },
}

HUB_NAMES = {
    "sunsirs": {"ko": "SunSirs (生意社)", "en": "SunSirs (生意社)", "zh": "SunSirs（生意社）", "ja": "SunSirs（生意社）"},
    "te": {"ko": "Trading Economics", "en": "Trading Economics", "zh": "Trading Economics", "ja": "Trading Economics"},
    "inv": {"ko": "Investing.com", "en": "Investing.com", "zh": "Investing.com", "ja": "Investing.com"},
    "dce": {"ko": "DCE 대련상품거래소", "en": "DCE (Dalian Commodity Exchange)", "zh": "DCE 大连商品交易所", "ja": "DCE 大連商品取引所"},
    "shfe": {"ko": "SHFE 상해선물거래소", "en": "SHFE (Shanghai Futures Exchange)", "zh": "SHFE 上海期货交易所", "ja": "SHFE 上海先物取引所"},
    "zce": {"ko": "ZCE 정저우상품거래소", "en": "ZCE (Zhengzhou Commodity Exchange)", "zh": "ZCE 郑州商品交易所", "ja": "ZCE 鄭州商品取引所"},
    "kita": {"ko": "KITA 무역통계", "en": "KITA trade statistics", "zh": "KITA 贸易统计", "ja": "KITA 貿易統計"},
    "customs": {"ko": "관세청 수출입무역통계", "en": "Korea Customs trade statistics", "zh": "韩国关税厅贸易统计", "ja": "韓国関税庁 貿易統計"},
    "sse": {"ko": "SSE 상하이해운거래소", "en": "SSE (Shanghai Shipping Exchange)", "zh": "SSE 上海航运交易所", "ja": "SSE 上海海運取引所"},
    "motie": {"ko": "산업통상부 원자재가격정보", "en": "MOTIR commodity prices", "zh": "韩国产业通商部 原材料价格", "ja": "韓国産業通商部 原材料価格"},
    "komis": {"ko": "KOMIS 한국자원정보서비스", "en": "KOMIS resource prices", "zh": "KOMIS 资源价格", "ja": "KOMIS 資源価格"},
    "petronet": {"ko": "한국석유공사 페트로넷", "en": "Petronet (KNOC)", "zh": "Petronet（韩国石油公社）", "ja": "ペトロネット（韓国石油公社）"},
}

HUBS = [
    ("sunsirs", "https://www.sunsirs.com/uk/sdetail.html", "daily",
     "중국 100대 원자재 현물·주간 코멘트", "China top-100 spot and weekly comment", "中国100种大宗商品现货与周评", "中国主要100品目の現物と週評"),
    ("te", "https://tradingeconomics.com/commodities", "daily",
     "원자재·지수·환율 시계열", "Commodity, index and FX series", "大宗商品·指数·汇率序列", "商品・指数・為替の時系列"),
    ("inv", "https://www.investing.com/commodities", "daily",
     "원유·금속·해운 관련 시세", "Oil, metals and shipping quotes", "原油·金属·航运行情", "原油・金属・海運の相場"),
    ("dce", "http://www.dce.com.cn/dalianshangpin/sspz/index.html", "daily",
     "PP·LLDPE·EG·V 선물 시세", "PP, LLDPE, EG and V futures", "PP·LLDPE·EG·V 期货行情", "PP・LLDPE・EG・V先物"),
    ("shfe", "https://www.shfe.com.cn/", "daily",
     "구리·알루미늄 등 비철 선물", "Copper, aluminium and other metals", "铜·铝等有色金属期货", "銅・アルミなどの非鉄先物"),
    ("zce", "http://www.czce.com.cn/", "daily",
     "PTA·메탄올·PP 계열", "PTA, methanol and PP chain", "PTA·甲醇·PP 相关", "PTA・メタノール・PP系"),
    ("motie", "https://www.motir.go.kr/kor/contents/103", "daily",
     "에너지·철강·석유화학·비철 16종", "16 energy, steel, petrochemical and metal prices", "能源·钢铁·石化·有色 16 种", "エネルギー・鉄鋼・石化・非鉄16品目"),
    ("komis", "https://www.komis.or.kr/Komis/RsrcPrice/BaseMetals", "daily",
     "LME 비철 6종·희소금속·광물지수", "Six LME metals, rare metals and mineral index", "LME 六种有色·稀有金属·矿物指数", "LME非鉄6品目・レアメタル・鉱物指数"),
    ("petronet", "https://www.petronet.co.kr/v3/index.jsp", "daily",
     "국제원유·제품·국내 주유소 가격", "Crude, refined products and Korean pump prices", "国际原油·油品·韩国加油站价格", "国際原油・製品・韓国給油所価格"),
    ("kita", "https://stat.kita.net/", "daily",
     "HS별 수출입 실적·단가", "Trade by HS code and unit value", "按 HS 编码的进出口实绩与单价", "HS別の輸出入実績・単価"),
    ("customs", "https://tradedata.go.kr/cts/index.do", "monthly",
     "확정 HS 단가·물량", "Confirmed HS unit prices and volume", "确定的 HS 单价与数量", "確定HS単価・数量"),
    ("sse", "https://en.sse.net.cn/", "weekly",
     "SCFI·CCFI 컨테이너 운임", "SCFI and CCFI container rates", "SCFI·CCFI 集装箱运价", "SCFI・CCFIコンテナ運賃"),
]
HUB_LABEL = {"daily": {"ko": "매일", "en": "Daily", "zh": "每日", "ja": "毎日"},
             "weekly": {"ko": "매주", "en": "Weekly", "zh": "每周", "ja": "毎週"},
             "monthly": {"ko": "매월", "en": "Monthly", "zh": "每月", "ja": "毎月"}}


def fnum(v, dec=2):
    return f"{v:,.{dec}f}"


def unit_prices(item):
    out = []
    for m, xw, xv, mw, mv in item["months"]:
        out.append({"m": m, "xw": xw, "xv": xv, "mw": mw, "mv": mv,
                    "xu": xv * 1000 / xw, "mu": mv * 1000 / mw})
    return out


def pct(cur, prev):
    return (cur / prev - 1) * 100


def chip(v, label, lang):
    if v is None:
        return f'<span class="pr-chip is-flat">{label} —</span>'
    if abs(v) < 0.005:
        return f'<span class="pr-chip is-flat">{label} 0.00%</span>'
    cls = "pr-up" if v > 0 else "pr-down"
    arrow = "▲" if v > 0 else "▼"
    return f'<span class="pr-chip {cls}">{label} {arrow}{abs(v):.2f}%</span>'


# ---------------------------------------------------------------- 100ppi 8대 산업
SECTOR = {
    "能源": {"ko": "에너지", "en": "Energy", "zh": "能源", "ja": "エネルギー"},
    "化工": {"ko": "화공", "en": "Chemicals", "zh": "化工", "ja": "化工"},
    "橡塑": {"ko": "고무·플라스틱", "en": "Rubber & plastics", "zh": "橡塑", "ja": "ゴム・プラスチック"},
    "纺织": {"ko": "섬유", "en": "Textiles", "zh": "纺织", "ja": "繊維"},
    "有色": {"ko": "비철금속", "en": "Non-ferrous metals", "zh": "有色", "ja": "非鉄金属"},
    "钢铁": {"ko": "철강", "en": "Steel", "zh": "钢铁", "ja": "鉄鋼"},
    "建材": {"ko": "건자재", "en": "Building materials", "zh": "建材", "ja": "建材"},
    "农副": {"ko": "농축산", "en": "Agriculture", "zh": "农副", "ja": "農産物"},
}

IND_NAME = {
    "液化气": ("액화석유가스(LPG)", "LPG", "LPG"),
    "动力煤": ("발전용 유연탄", "Thermal coal", "一般炭"),
    "燃料油380CST": ("연료유 380CST", "Fuel oil 380CST", "燃料油380CST"),
    "燃料油": ("연료유", "Fuel oil", "燃料油"),
    "柴油": ("경유", "Diesel", "軽油"),
    "汽油": ("휘발유", "Gasoline", "ガソリン"),
    "四氯乙烯": ("테트라클로로에틸렌", "Perchloroethylene", "パークロロエチレン"),
    "十二烷基苯磺酸钠": ("도데실벤젠술폰산나트륨", "Sodium dodecylbenzenesulfonate", "ドデシルベンゼンスルホン酸ナトリウム"),
    "小苏打": ("탄산수소나트륨", "Baking soda", "重曹"),
    "甲酸钾": ("포름산칼륨", "Potassium formate", "ギ酸カリウム"),
    "苯胺": ("아닐린", "Aniline", "アニリン"),
    "丙酮": ("아세톤", "Acetone", "アセトン"),
    "炭黑": ("카본블랙", "Carbon black", "カーボンブラック"),
    "硫酸": ("황산", "Sulfuric acid", "硫酸"),
    "PET": ("PET 수지", "PET resin", "PET樹脂"),
    "天然橡胶": ("천연고무", "Natural rubber", "天然ゴム"),
    "EPS": ("EPS", "EPS", "EPS"),
    "丁苯橡胶": ("스티렌부타디엔고무(SBR)", "Styrene-butadiene rubber (SBR)", "スチレンブタジエンゴム(SBR)"),
    "PS": ("PS 수지", "PS resin", "PS樹脂"),
    "皮棉": ("정면(皮棉)", "Ginned cotton", "繰綿"),
    "涤纶短纤": ("폴리에스터 단섬유", "Polyester staple fiber", "ポリエステル短繊維"),
    "丙烯腈": ("아크릴로니트릴", "Acrylonitrile", "アクリロニトリル"),
    "生丝": ("생사", "Raw silk", "生糸"),
    "涤纶DTY": ("폴리에스터 DTY", "Polyester DTY", "ポリエステルDTY"),
    "锗": ("게르마늄", "Germanium", "ゲルマニウム"),
    "锑": ("안티모니", "Antimony", "アンチモン"),
    "镁": ("마그네슘", "Magnesium", "マグネシウム"),
    "三氯化铁": ("염화제이철", "Ferric chloride", "塩化第二鉄"),
    "钴": ("코발트", "Cobalt", "コバルト"),
    "电解锰": ("전해망간", "Electrolytic manganese", "電解マンガン"),
    "中厚板": ("후판", "Steel plate", "厚板"),
    "线材": ("선재", "Wire rod", "線材"),
    "热轧板卷": ("열연코일", "Hot-rolled coil", "熱延コイル"),
    "螺纹钢": ("철근", "Rebar", "鉄筋"),
    "硅铁": ("페로실리콘", "Ferrosilicon", "フェロシリコン"),
    "铁矿石(澳)": ("철광석(호주)", "Iron ore (Australia)", "鉄鉱石(豪州)"),
    "锰硅": ("실리콘망간", "Silicomanganese", "シリコマンガン"),
    "阔叶木浆": ("활엽수 펄프", "Hardwood pulp", "広葉樹パルプ"),
    "废纸": ("폐지", "Waste paper", "古紙"),
    "沥青": ("아스팔트", "Asphalt", "アスファルト"),
    "针叶木浆": ("침엽수 펄프", "Softwood pulp", "針葉樹パルプ"),
    "菜籽粕": ("채종박", "Rapeseed meal", "菜種粕"),
    "豆粕": ("대두박", "Soybean meal", "大豆粕"),
    "白糖": ("백설탕", "White sugar", "白糖"),
    "菜籽油": ("채종유", "Rapeseed oil", "菜種油"),
    "棕榈油": ("팜유", "Palm oil", "パーム油"),
    "大豆油": ("대두유", "Soybean oil", "大豆油"),
    "鸡蛋": ("계란", "Eggs", "鶏卵"),
    "玉米淀粉": ("옥수수 전분", "Corn starch", "コーンスターチ"),
    # 시황판에 이미 있는 품목(보강 목록)
    "PC": ("폴리카보네이트 (PC)", "Polycarbonate (PC)", "ポリカーボネート（PC）"),
    "ABS": ("ABS 수지", "ABS resin", "ABS樹脂"),
    "PA6": ("폴리아미드6 (PA6)", "Polyamide 6 (PA6)", "ポリアミド6（PA6）"),
    "PA66": ("폴리아미드66 (PA66)", "Polyamide 66 (PA66)", "ポリアミド66（PA66）"),
    "PMMA": ("아크릴 (PMMA)", "PMMA", "PMMA"),
    "PP(拉丝)": ("PP (라피아)", "PP (raffia)", "PP（ラフィア）"),
    "PP(纤维)": ("PP (섬유)", "PP (fiber)", "PP（繊維）"),
    "LLDPE": ("LLDPE", "LLDPE", "LLDPE"),
    "LDPE": ("LDPE", "LDPE", "LDPE"),
    "HDPE": ("HDPE", "HDPE", "HDPE"),
    "PVC": ("폴리염화비닐 (PVC)", "PVC", "ポリ塩化ビニル（PVC）"),
    "石脑油": ("나프타", "Naphtha", "ナフサ"),
    "乙烯": ("에틸렌", "Ethylene", "エチレン"),
    "丙烯": ("프로필렌", "Propylene", "プロピレン"),
    "苯乙烯": ("스티렌모노머", "Styrene monomer", "スチレンモノマー"),
    "纯苯": ("벤젠", "Benzene", "ベンゼン"),
    "甲苯": ("톨루엔", "Toluene", "トルエン"),
    "甲醇": ("메탄올", "Methanol", "メタノール"),
    "乙二醇": ("모노에틸렌글리콜 (EG)", "MEG (EG)", "エチレングリコール（EG）"),
    "PTA": ("PTA", "PTA", "PTA"),
    "铜": ("구리", "Copper", "銅"),
    "铝": ("알루미늄", "Aluminum", "アルミニウム"),
    "锌": ("아연", "Zinc", "亜鉛"),
    "铅": ("납", "Lead", "鉛"),
    "镍": ("니켈", "Nickel", "ニッケル"),
    "锡": ("주석", "Tin", "すず"),
    "黄金": ("금", "Gold", "金"),
    "白银": ("은", "Silver", "銀"),
    "WTI原油": ("WTI 원유", "WTI crude", "WTI原油"),
    "Brent原油": ("브렌트유", "Brent crude", "ブレント原油"),
    "液化天然气": ("액화천연가스 (LNG)", "LNG", "液化天然ガス（LNG）"),
    "玉米": ("옥수수", "Corn", "とうもろこし"),
    "小麦": ("소맥(밀)", "Wheat", "小麦"),
    "大豆": ("대두", "Soybeans", "大豆"),
}

IND = {
 "ko": {
  "kicker": "CHINA 8 SECTORS · 100PPI",
  "title": "중국 8대 산업 원자재 일일 등락률 — 이 시황판에 없던 품목만",
  "sub": "100ppi(生意社)가 매일 발표하는 8대 산업(에너지·화공·고무·플라스틱·섬유·비철·철강·건자재·농축산) 등락률 표에서, 이 시황판이 이미 다루는 품목(PC·ABS·PP·LLDPE·PVC·나프타·원유 등)은 뺐습니다. 품목 이름을 누르면 100ppi 상세(일간 추이·호가·관련 뉴스)가 새 탭으로 열립니다.",
  "up": "상승", "down": "하락", "u_items": "종", "avg": "평균",
  "all_tail": " 전체 {n}종 100ppi에서 보기 →",
  "none_up": "오늘 상승 품목 없음", "none_dn": "오늘 하락 품목 없음",
  "ov_title": "이미 시황판에 있는 품목 — 100ppi 원본으로 보강",
  "ov_sub": "겹치는 품목은 표에서 지우지 않고, 100ppi 당일 등락률과 상세 링크만 여기 모았습니다. 품목을 누르면 100ppi 상세로 바로 갑니다.",
  "pc": "PC 브랜드·그레이드별 실물 호가 (롯데·코베스트로·사빅 등) → pc.100ppi.com",
  "note": "출처: 100ppi 生意社 「상품 등락표」 산업별 일일 상세 (기준일 {date}, 상하이 장 마감 무렵 발표). 100ppi 기준가는 중국 현물·평가 기준이라 위 시황표의 선물·LME·수출입 단가와 기준이 다르고, 원유·금속은 국제 종가보다 하루 늦게 반영될 수 있습니다. 산업별 상승·하락 수는 업종 전체 기준이며, 표에는 중복 품목을 뺀 상승·하락 상위만 실었습니다. 수집에 실패한 산업은 이전 확정값을 그대로 두고 추정하지 않습니다.",
 },
 "en": {
  "kicker": "CHINA 8 SECTORS · 100PPI",
  "title": "China's eight sectors — daily commodity moves not already on this board",
  "sub": "From the daily ranking 100ppi (SunSirs) publishes for eight sectors (energy, chemicals, rubber and plastics, textiles, non-ferrous metals, steel, building materials, agriculture), we left out products this board already covers (PC, ABS, PP, LLDPE, PVC, naphtha, crude and others). Tap a product name to open its 100ppi detail page (daily trend, quotes, news) in a new tab.",
  "up": "Up", "down": "Down", "u_items": " items", "avg": "avg",
  "all_tail": " — all {n} items on 100ppi →",
  "none_up": "No gainers today", "none_dn": "No losers today",
  "ov_title": "Already on this board — upgraded with the 100ppi original",
  "ov_sub": "Instead of dropping overlapping products, their 100ppi daily change and detail links are gathered here. Tap one to open the 100ppi page.",
  "pc": "PC spot quotes by brand and grade (Lotte, Covestro, SABIC and others) → pc.100ppi.com",
  "note": "Source: 100ppi (SunSirs) daily sector tables of the commodity change list (as of {date}, published around the Shanghai close). 100ppi benchmarks are Chinese spot assessments, so their basis differs from the futures, LME and customs unit prices above, and crude and metals may lag the international close by a day. The up and down counts cover the whole sector; the lists show only the top movers after overlapping products are removed. A sector that fails to load keeps its last confirmed values; nothing is estimated.",
 },
 "zh": {
  "kicker": "CHINA 8 SECTORS · 100PPI",
  "title": "中国八大行业大宗商品日涨跌 — 本行情表未收录的品种",
  "sub": "取自 100ppi（生意社）每日发布的八大行业（能源、化工、橡塑、纺织、有色、钢铁、建材、农副）涨跌榜，已剔除本行情表已有的品种（PC、ABS、PP、LLDPE、PVC、石脑油、原油等）。点击品种名称可在新标签页打开 100ppi 详情（日走势、报价、相关资讯）。",
  "up": "上涨", "down": "下跌", "u_items": "种", "avg": "均值",
  "all_tail": "全部 {n} 种 →",
  "none_up": "今日无上涨品种", "none_dn": "今日无下跌品种",
  "ov_title": "本行情表已有品种 — 以 100ppi 原始数据补充",
  "ov_sub": "重叠品种不作删除，在此汇集 100ppi 当日涨跌幅与详情链接，点击即进入 100ppi 详情页。",
  "pc": "PC 各品牌·牌号现货报价（乐天、科思创、沙比克等）→ pc.100ppi.com",
  "note": "来源：100ppi 生意社 大宗商品涨跌榜 各行业日榜（基准日 {date}，上海收盘前后发布）。100ppi 基准价为国内现货评估价，与上表期货、LME、进出口单价口径不同，原油、金属可能比国际收盘晚一天反映。行业涨跌数为全行业口径，表中仅列剔除重复品种后的涨跌前列。采集失败的行业保留上次确认值，不做估算。",
 },
 "ja": {
  "kicker": "CHINA 8 SECTORS · 100PPI",
  "title": "中国8大業種 商品の日次騰落 — 本ページ未掲載の品目",
  "sub": "100ppi（生意社）が毎日公表する8業種（エネルギー・化工・ゴム・プラスチック・繊維・非鉄・鉄鋼・建材・農産物）の騰落表から、本ページが既に扱う品目（PC・ABS・PP・LLDPE・PVC・ナフサ・原油など）を除きました。品目名を押すと100ppiの詳細（日次推移・相場・関連ニュース）が新しいタブで開きます。",
  "up": "上昇", "down": "下落", "u_items": "品目", "avg": "平均",
  "all_tail": " 全{n}品目を100ppiで見る →",
  "none_up": "本日の上昇品目なし", "none_dn": "本日の下落品目なし",
  "ov_title": "本ページ既載の品目 — 100ppi原本で補強",
  "ov_sub": "重複する品目は削除せず、100ppiの当日騰落率と詳細リンクをここにまとめました。押すと100ppi詳細へ移動します。",
  "pc": "PC ブランド・グレード別の現物相場（ロッテ・コベストロ・SABICなど）→ pc.100ppi.com",
  "note": "出所：100ppi 生意社「大宗商品漲跌榜」業種別日榜（基準日 {date}、上海市場の引け前後に公表）。100ppiの基準価格は中国国内の現物評価価格で、上表の先物・LME・輸出入単価とは基準が異なり、原油・金属は国際市場の終値より1日遅れることがあります。業種の騰落数は業種全体の数で、表には重複品目を除いた騰落上位のみを載せています。取得に失敗した業種は前回の確定値を維持し、推計はしません。",
 },
}


def ind_name(zh, lang):
    row = IND_NAME.get(zh)
    if not row:
        return zh
    return zh if lang == "zh" else row[{"ko": 0, "en": 1, "ja": 2}[lang]]


def _md(iso):
    """'2026-12-07' -> '12.07' (바로가기 칩의 기준일 표기)."""
    try:
        _, m, dd = str(iso).split("-")
        return f"{int(m):02d}.{int(dd):02d}"
    except Exception:
        return str(iso)


def build_top(t):
    # 칩의 기준일은 data/market-practical.json 의 실제 기준일에서 만듭니다(손으로 고치지 않음).
    nap_d = (DATA.get("freight", {}).get("naphtha") or {}).get("date")
    bdi_d = (DATA.get("freight", {}).get("bdi") or {}).get("date")
    subs = {
        "@SUN@": _md(DATA.get("china", {}).get("asOf", "")),
        "@PPI@": _md(DATA.get("chinaIndustry", {}).get("asOf", "")),
        "@FR@": f'{_md(nap_d)} / {_md(bdi_d)}' if nap_d and bdi_d else "",
    }
    chips = "".join(
        f'<a href="#{anchor}"><b>{b}</b><span>{subs.get(s, s) if s in subs else s}</span></a>'
        for (b, s), anchor in zip(t["top"], ["practical-hs", "practical-sunsirs", "practical-industry", "practical-signal", "practical-freight", "market-sources"]))
    return ('<!-- PRACTICAL-TOP:START -->\n'
            f'<div class="container"><nav class="pr-top" id="practical-top" aria-label="{t["top_label"]}">'
            f'{chips}</nav></div>\n<!-- PRACTICAL-TOP:END -->')


def build_hs(t, lang):
    c = DATA["customs"]
    cards = []
    for item in c["items"]:
        ups = unit_prices(item)
        last, prev = ups[-1], ups[-2]
        mom_x = pct(last["xu"], prev["xu"])
        mom_m = pct(last["mu"], prev["mu"])
        spread = last["mu"] - last["xu"]
        avg3x = sum(u["xu"] for u in ups[-3:]) / 3
        avg3m = sum(u["mu"] for u in ups[-3:]) / 3
        avg10x = sum(u["xu"] for u in ups) / len(ups)
        avg10m = sum(u["mu"] for u in ups) / len(ups)

        def arrow(v):
            cls = "pr-up" if v > 0 else ("pr-down" if v < 0 else "is-flat")
            a = "▲" if v > 0 else ("▼" if v < 0 else "–")
            return f'<i class="{cls}">{a}{abs(v):.1f}%</i>'

        rows = "".join(
            f'<tr><td>{u["m"].replace("-", ".")}</td><td>{u["xw"]:,}</td><td>{u["xu"]:.3f}</td>'
            f'<td>{u["mw"]:,}</td><td>{u["mu"]:.3f}</td></tr>' for u in ups)
        cards.append(
            '<article class="pr-card">'
            f'<span class="pr-hs">HS {item["hs"]}</span>'
            f'<h3>{NAMES[item["id"]][lang]}</h3>'
            f'<div class="pr-row"><span>{t["l_x"]} · {c["basisMonth"].replace("-", ".")}</span>'
            f'<b>{last["xu"]:.3f} <em>USD/kg</em> {arrow(mom_x)}</b></div>'
            f'<div class="pr-row"><span>{t["l_m"]} · {c["basisMonth"].replace("-", ".")}</span>'
            f'<b>{last["mu"]:.3f} <em>USD/kg</em> {arrow(mom_m)}</b></div>'
            f'<div class="pr-row"><span>{t["l_spread"]}</span><b>{spread:+.3f}</b></div>'
            f'<div class="pr-row"><span>{t["l_avg3"]}</span><b>{avg3x:.3f} / {avg3m:.3f}</b></div>'
            f'<div class="pr-row"><span>{t["l_avg10"]}</span><b>{avg10x:.3f} / {avg10m:.3f}</b></div>'
            f'<details class="pr-details"><summary>{t["l_table"]}</summary><div class="pr-scroll"><table class="pr-table">'
            f'<thead><tr><th>{t["l_month"]}</th><th>{t["l_xw"]}</th><th>{t["l_xu"]}</th><th>{t["l_mw"]}</th><th>{t["l_mu"]}</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></details>'
            '</article>')
    return f'''<!-- PRACTICAL:START -->
<section class="pr-section" id="practical-hs" aria-labelledby="pr-hs-title">
  <div class="gl-head">
    <div class="gl-head-main">
      <span class="kicker">{t["hs_kicker"]}</span>
      <h2 id="pr-hs-title">{t["hs_title"]}</h2>
      <p class="gl-sub">{t["hs_sub"]}</p>
    </div>
    <div class="gl-head-side"><a class="mk-back" href="#market-quotes">{t["back"]}</a></div>
  </div>
  <div class="pr-grid">{''.join(cards)}</div>
  <p class="pr-note">{t["hs_note"]}<br>{t["hs_nov"]} {t["hs_src"]} — <a href="{c["sourceUrl"]}" target="_blank" rel="noopener noreferrer">tradedata.go.kr</a></p>
</section>'''


def build_sunsirs(t, lang):
    ovmap = {o["name"]: o["url"] for o in (DATA.get("chinaIndustry") or {}).get("overlaps", [])}
    ppi_key = {"pc": "PC", "abs": "ABS", "pa6": "PA6", "pa66": "PA66"}
    cards = []
    for item in DATA["china"]["items"]:
        basis = None
        if item["id"] == "abs": basis = t["mb_abs"]
        elif item["id"] == "pbt": basis = t["mb_pbt"]
        srcname = {"pc": t["src_sunsirs"], "pa6": t["src_sunsirs"], "pa66": t["src_sunsirs"],
                   "abs": t["src_abs"], "pom": t["src_pom"], "pbt": t["src_pbt"]}[item["id"]]
        mlabel = t["l_monthchg"] + (f" ({basis})" if basis else "")
        week = item.get("week")
        if week is None and item.get("weekDir") == "down":
            wchip = f'<span class="pr-chip pr-down">{t["l_week"]} ▼</span>'
        else:
            wchip = chip(week, t["l_week"], lang)
        cards.append(
            '<article class="pr-card">'
            f'<span class="pr-hs">{item["date"]}</span>'
            f'<h3>{NAMES[item["id"]][lang]}</h3>'
            f'<div class="pr-price">{item["price"]} <em>CNY/t</em></div>'
            '<div class="pr-chips">'
            f'{chip(item.get("day"), t["l_day"], lang)}{wchip}{chip(item.get("month"), mlabel, lang)}</div>'
            f'<p class="pr-note">{(t["bas_pbt"] if item["id"] == "pbt" else t["bas_pom"] if item["id"] == "pom" else "") + " · " if item["id"] in ("pbt", "pom") else ""}{srcname} — '
            f'<a href="{item["url"]}" target="_blank" rel="noopener noreferrer">{t["l_source"]}</a>'
            + (f' · <a href="{ovmap[ppi_key[item["id"]]]}" target="_blank" rel="noopener noreferrer">{t["l_ppi"]}</a>'
               if item["id"] in ppi_key and ppi_key[item["id"]] in ovmap else "")
            + '</p>'
            '</article>')
    return f'''<section class="pr-section" id="practical-sunsirs" aria-labelledby="pr-su-title">
  <div class="gl-head">
    <div class="gl-head-main">
      <span class="kicker">{t["su_kicker"]}</span>
      <h2 id="pr-su-title">{t["su_title"]}</h2>
      <p class="gl-sub">{t["su_sub"]}</p>
    </div>
    <div class="gl-head-side"><a class="mk-back" href="#market-quotes">{t["back"]}</a></div>
  </div>
  <div class="pr-grid">{''.join(cards)}</div>
  <p class="pr-note">{t["su_note"]}</p>
</section>'''


def build_industry(t, lang):
    """100ppi 8대 산업 일일 등락률 — 기존 시황판에 없는 품목만 + 겹치는 품목 보강."""
    ci = DATA.get("chinaIndustry") or {}
    inds = ci.get("industries") or []
    if not inds:
        return ""
    I = IND[lang]

    def pct(v):
        if v is None:
            return '<i class="is-flat">–</i>'
        if abs(v) < 0.005:
            return '<i class="is-flat">0.00%</i>'
        cls = "pr-up" if v > 0 else "pr-down"
        arrow = "▲" if v > 0 else "▼"
        return f'<i class="{cls}">{arrow}{abs(v):.2f}%</i>'

    def rows(items, empty):
        if not items:
            return f'<tr><td class="pr-ind-none" colspan="3">{empty}</td></tr>'
        return "".join(
            f'<tr><td class="pr-ind-n"><a href="{it["url"]}" target="_blank" rel="noopener noreferrer">'
            f'{ind_name(it["name"], lang)}</a></td>'
            f'<td class="pr-ind-p">{it["price"]} <em>{it["unit"]}</em></td>'
            f'<td class="pr-ind-c">{pct(it["day"])}</td></tr>' for it in items)

    cards = []
    for ind in inds:
        name = SECTOR.get(ind["zh"], {}).get(lang, ind["zh"])
        meta = (f'{ind["total"]}{I["u_items"]} · {I["up"]} {ind["up"]} · {I["down"]} {ind["down"]}'
                f' · {I["avg"]} {pct(ind["avg"])}') if ind.get("total") else I["none_up"]
        pc = (f'<p class="pr-ind-pc"><a href="https://pc.100ppi.com/" target="_blank" rel="noopener noreferrer">'
              f'{I["pc"]}</a></p>') if ind["zh"] == "橡塑" else ""
        cards.append(
            '<article class="pr-ind-card">'
            f'<header><h3><a href="{ind["dailyUrl"]}" target="_blank" rel="noopener noreferrer">{name}</a></h3>'
            f'<span class="pr-ind-meta">{meta}</span></header>'
            f'<table class="pr-ind-tbl"><caption>{I["up"]}</caption><tbody>{rows(ind.get("gainers") or [], I["none_up"])}</tbody></table>'
            f'<table class="pr-ind-tbl"><caption>{I["down"]}</caption><tbody>{rows(ind.get("losers") or [], I["none_dn"])}</tbody></table>'
            f'{pc}'
            f'<a class="pr-ind-all" href="{ind["dailyUrl"]}" target="_blank" rel="noopener noreferrer">'
            f'<span>{name}</span>{I["all_tail"].format(n=ind.get("total") or "")}</a>'
            '</article>')

    ov = ci.get("overlaps") or []
    ovlis = "".join(
        f'<li><a href="{o["url"]}" target="_blank" rel="noopener noreferrer">{ind_name(o["name"], lang)}</a>'
        f'{pct(o["day"])}</li>' for o in ov)
    ovblock = (f'<div class="pr-ind-ov"><h3>{I["ov_title"]}</h3><p>{I["ov_sub"]}</p>'
               f'<ul class="pr-ind-ov-list">{ovlis}</ul></div>') if ov else ""

    d = ci.get("asOf") or "—"
    pre, post = I["note"].split("{date}")
    note = f'{pre}<time datetime="{d}">{d}</time>{post}'
    return f'''<section class="pr-section" id="practical-industry" aria-labelledby="pr-ind-title">
  <div class="gl-head">
    <div class="gl-head-main">
      <span class="kicker">{I["kicker"]}</span>
      <h2 id="pr-ind-title">{I["title"]}</h2>
      <p class="gl-sub">{I["sub"]}</p>
    </div>
    <div class="gl-head-side"><a class="mk-back" href="#market-quotes">{t["back"]}</a></div>
  </div>
  <div class="pr-ind-grid">{''.join(cards)}</div>
  {ovblock}
  <p class="pr-note">{note} <a href="{ci["sourceUrl"]}" target="_blank" rel="noopener noreferrer">100ppi.com/ppi ↗</a></p>
</section>'''


def build_signal(t):
    d = DATA["signalDefaults"]
    def sig(code, label, price, dec, pctv, unit):
        return (f'<div class="pr-sig-item" data-code="{code}" data-price="{price}" data-pct="{pctv}">'
                f'<span>{label}</span><b>{fnum(price, dec)}<em>{unit}</em></b>'
                f'<i class="{"pr-up" if pctv > 0 else ("pr-down" if pctv < 0 else "is-flat")}">'
                f'{"▲" if pctv > 0 else ("▼" if pctv < 0 else "–")}{abs(pctv):.2f}%</i></div>')
    inputs = (
        sig("WTI", t["sg_in_oil"], d["wti"]["price"], 2, d["wti"]["pct"], "") +
        sig("USD/KRW", t["sg_in_fx"], d["usdkrw"]["price"], 2, d["usdkrw"]["pct"], "") +
        sig("DCE", t["sg_in_cn"], d["dcePP"]["price"], 0,
            (d["dcePP"]["pct"] + d["dceL"]["pct"]) / 2, "")
    )
    rules = "".join(f"<li>{r}</li>" for r in t["sg_rules_rows"])
    steps = "".join(
        f'<li><b>{tm}</b><div><strong>{ti}</strong><p>{de}</p></div></li>' for tm, ti, de in t["sg_steps"])
    return f'''<section class="pr-section" id="practical-signal" aria-labelledby="pr-sg-title">
  <div class="gl-head">
    <div class="gl-head-main">
      <span class="kicker">{t["sg_kicker"]}</span>
      <h2 id="pr-sg-title">{t["sg_title"]}</h2>
      <p class="gl-sub">{t["sg_sub"]}</p>
    </div>
    <div class="gl-head-side"><a class="mk-back" href="#market-quotes">{t["back"]}</a></div>
  </div>
  <div class="pr-sig" id="pr-signal-card" data-live="{t["l_live"]}" data-ref="{t["l_fallback"]}"
       data-buy="{t["sg_buy"]}" data-mid="{t["sg_mid"]}" data-wait="{t["sg_wait"]}">
    <div class="pr-sig-inputs">{inputs}</div>
    <div class="pr-verdict">
      <span class="pr-v-label">{t["sg_label"]} <em id="pr-sig-state">{t["l_fallback"]}</em></span>
      <strong id="pr-verdict">{t["sg_mid"]}</strong>
      <div class="pr-meter" role="img" aria-label="signal score"><i id="pr-meter-fill"></i><u></u></div>
      <p id="pr-verdict-why">{t["sg_note"]}</p>
    </div>
  </div>
  <details class="pr-details pr-rules"><summary>{t["sg_rules"]}</summary><ul>{rules}</ul></details>
  <div class="pr-routine">
    <h3>{t["sg_routine"]}</h3>
    <ol>{steps}</ol>
  </div>
  <p class="pr-note">{t["sg_note"]}</p>
</section>'''


def build_freight(t):
    n, b = DATA["freight"]["naphtha"], DATA["freight"]["bdi"]
    return f'''<section class="pr-section" id="practical-freight" aria-labelledby="pr-fr-title">
  <div class="gl-head">
    <div class="gl-head-main">
      <span class="kicker">{t["fr_kicker"]}</span>
      <h2 id="pr-fr-title">{t["fr_title"]}</h2>
      <p class="gl-sub">{t["fr_sub"]}</p>
    </div>
    <div class="gl-head-side"><a class="mk-back" href="#market-quotes">{t["back"]}</a></div>
  </div>
  <div class="pr-grid pr-grid-3">
    <article class="pr-card">
      <span class="pr-hs">{n["date"]}</span>
      <h3>{t["fr_nap"]}</h3>
      <div class="pr-price">{n["price"]} <em>{n["unit"]}</em></div>
      <div class="pr-chips">{chip(n["changePct"], t["fr_prev"], None)}</div>
      <p class="pr-note">{t["src_naphtha"]} — <a href="{n["url"]}" target="_blank" rel="noopener noreferrer">{t["l_source"]}</a></p>
    </article>
    <article class="pr-card">
      <span class="pr-hs">{n["date"]}</span>
      <h3>{t["fr_spread"]}</h3>
      <div class="pr-price">{n["spread"]} <em>{n["unit"]}</em></div>
      <div class="pr-chips">{chip(n["spreadChange"], t["fr_prevmonth"], None)}</div>
      <p class="pr-note">{t["src_naphtha"]} — <a href="{n["url"]}" target="_blank" rel="noopener noreferrer">{t["l_source"]}</a></p>
    </article>
    <article class="pr-card">
      <span class="pr-hs">{b["date"]}</span>
      <h3>{t["fr_bdi"]}</h3>
      <div class="pr-price">{b["value"]} <em>pt</em></div>
      <div class="pr-chips">{chip(b["changePct"], t["fr_prev"], None)}{chip(b["monthPct"], t["fr_m1"], None)}{chip(b["yearPct"], t["fr_y1"], None)}</div>
      <div class="pr-row"><span>{t["fr_cape"]}</span><b>{b["capesize"]} <i class="{"pr-up" if b["capesizePct"] >= 0 else "pr-down"}">{"▲" if b["capesizePct"] >= 0 else "▼"}{abs(b["capesizePct"]):.1f}%</i></b></div>
      <div class="pr-row"><span>{t["fr_pana"]}</span><b>{b["panamax"]}</b></div>
      <div class="pr-row"><span>{t["fr_supra"]}</span><b>{b["supramax"]}</b></div>
      <p class="pr-note">{t["src_bdi"]} — <a href="{b["url"]}" target="_blank" rel="noopener noreferrer">{t["l_source"]}</a></p>
    </article>
  </div>
  <p class="pr-note">{t["fr_note"]}</p>
</section>
<!-- PRACTICAL:END -->'''


def build_hub(t, lang):
    cards = []
    for key, url, freq, ko, en, zh, ja in HUBS:
        desc = {"ko": ko, "en": en, "zh": zh, "ja": ja}[lang]
        name = HUB_NAMES[key][lang]
        cards.append(
            f'<div class="pr-hub-item"><b><a href="{url}" target="_blank" rel="noopener noreferrer">{name}</a>'
            f'<em>{HUB_LABEL[freq][lang]}</em></b><span>{desc}</span></div>')
    return f'''<!-- PRHUB:START -->
<div class="msrc-block pr-hub">
  <h3>{t["hub_title"]}</h3>
  <div class="pr-hub-grid">{''.join(cards)}</div>
  <p class="msrc-note">{t["hub_sub"]}</p>
</div>
<!-- PRHUB:END -->'''


def inject(path, text, start, end, block, after=None):
    if start in text and end in text:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), block, text, flags=re.S)
    if after and after in text:
        return text.replace(after, after + "\n" + block, 1)
    raise SystemExit(f"marker not found in {path}")


for fname, prefix, lang in PAGES:
    p = os.path.join(ROOT, fname)
    s = open(p, encoding="utf-8").read()
    t = T[lang]

    top = build_top(t)
    if "<!-- PRACTICAL-TOP:START -->" in s:
        s = re.sub(r"<!-- PRACTICAL-TOP:START -->.*?<!-- PRACTICAL-TOP:END -->", top, s, flags=re.S)
    else:
        s = s.replace('<main id="main">', '<main id="main">\n' + top, 1)

    sections = "\n".join([build_hs(t, lang), build_sunsirs(t, lang), build_industry(t, lang),
                          build_signal(t), build_freight(t)])
    if "<!-- PRACTICAL:START -->" in s:
        s = re.sub(r"<!-- PRACTICAL:START -->.*?<!-- PRACTICAL:END -->", sections, s, flags=re.S)
    else:
        s = s.replace("    <!-- PC-FLOW:START -->", sections + "\n\n    <!-- PC-FLOW:START -->", 1)

    hub = build_hub(t, lang)
    s = re.sub(r"<!-- PRHUB:START -->.*?<!-- PRHUB:END -->\n?", "", s, flags=re.S)
    msec = re.search(r'(<section class="msrc-section" id="market-sources"[^>]*>)(.*?)(</section>)', s, flags=re.S)
    if not msec:
        raise SystemExit("sources section not found in " + fname)
    inner = msec.group(2)
    pos = inner.find('<div class="msrc-block">')
    inner = (inner[:pos] + hub + "\n" + inner[pos:]) if pos >= 0 else (hub + "\n" + inner)
    s = s[:msec.start()] + msec.group(1) + inner + msec.group(3) + s[msec.end():]

    css = f'<link rel="stylesheet" href="{prefix}assets/css/practical.css?v=20261203a">'
    if "<!-- IB:PRACTICAL-CSS -->" not in s:
        s = s.replace("</head>", "<!-- IB:PRACTICAL-CSS -->\n" + css + "\n</head>", 1)
    js = f'<script src="{prefix}assets/js/market-signal.js?v=20261202a" defer></script>'
    if "<!-- IB:PRACTICAL-JS -->" not in s:
        s = s.replace("</body>", "<!-- IB:PRACTICAL-JS -->\n" + js + "\n</body>", 1)

    open(p, "w", encoding="utf-8").write(s)
    print("updated", fname, len(s))
