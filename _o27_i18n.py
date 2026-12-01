#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""market.html 「2027년 전망」 섹션 문구의 수동 번역을 data/i18n/overrides.json 에 넣습니다.

기계번역보다 정확한 표기를 쓰고, 외국어판에 한글이 남지 않게 합니다.
실행: python3 _o27_i18n.py   (여러 번 실행해도 안전)
"""
import json, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
OVR = os.path.join(ROOT, "data", "i18n", "overrides.json")
PAGE = os.path.join(ROOT, "market.html")

T = [
("2027년 환율·원자재 전망 — 국내외 21개 기관을 한 표에",
 "2027 FX and commodity outlooks — 21 institutions in one table",
 "2027年汇率与大宗商品展望——国内外21家机构汇总表",
 "2027年 為替・商品相場の見通し — 国内外21機関を一枚の表に"),
("2026년 10~11월에 공개된 2027년 전망만 모았습니다. 발표일과 전망 기준(연평균·연말·분기)을 그대로 적었고, 확인되지 않은 값은 넣지 않았습니다. 2027년 전망을 아직 내지 않은 기관은 '미발간'으로 표시했습니다. 기준일 2026년 12월 2일.",
 "Only 2027 outlooks published in October–November 2026 are collected here. Publication dates and the basis of each forecast (annual average, year-end, quarterly) are reproduced as published, and no unverified figure has been added. Institutions that have not yet published a 2027 outlook are marked \"not yet published.\" As of December 2, 2026.",
 "仅收录2026年10—11月公开发布的2027年展望。公布日期与预测口径（年均、年末、季度）均按原文标注，未加入未经核实的数字。尚未发布2027年展望的机构标注为“未发布”。基准日为2026年12月2日。",
 "2026年10～11月に公表された2027年見通しのみを集めています。発表日と予測の基準（年平均・年末・四半期）は原文どおりに記載し、確認できない数値は入れていません。2027年見通しをまだ出していない機関は「未公表」と表示しました。基準日は2026年12月2日です。"),
("기획 기사 전문 →",
 "Full feature article →",
 "查看专题全文 →",
 "特集記事の全文 →"),
("원/달러 · 2027년 연평균",
 "USD/KRW · 2027 annual average",
 "美元/韩元 · 2027年年均",
 "ドル/ウォン · 2027年平均"),
("1,280~1,400원",
 "1,280–1,400 won",
 "1,280~1,400韩元",
 "1,280～1,400ウォン"),
("연평균을 밝힌 8곳의 범위 · 중간값 1,323원 · 가장 많은 구간 1,300~1,330원",
 "Range of the 8 institutions that published an annual average · median 1,323 won · most common band 1,300–1,330 won",
 "公布年均值的8家机构区间 · 中位数1,323韩元 · 最集中区间1,300~1,330韩元",
 "年平均を公表した8機関の範囲 · 中央値1,323ウォン · 最も多いレンジ1,300～1,330ウォン"),
("브렌트 · 2027년 연평균",
 "Brent · 2027 annual average",
 "布伦特 · 2027年年均",
 "ブレント · 2027年平均"),
("79~88달러",
 "USD 79–88",
 "79~88美元",
 "79～88ドル"),
("4곳의 범위 · 중간값 83달러 · EIA는 1분기 94.90달러, 4분기 76.94달러",
 "Range of 4 institutions · median USD 83 · EIA sees USD 94.90 in Q1 and USD 76.94 in Q4",
 "4家机构区间 · 中位数83美元 · EIA预计一季度94.90美元、四季度76.94美元",
 "4機関の範囲 · 中央値83ドル · EIAは第1四半期94.90ドル、第4四半期76.94ドル"),
("구리 · 2027년",
 "Copper · 2027",
 "铜 · 2027年",
 "銅 · 2027年"),
("1만1,000~1만5,400달러",
 "USD 11,000–15,400",
 "1.1万~1.54万美元",
 "1万1,000～1万5,400ドル"),
("세계은행 1만3,000달러 중심 · JP모건 1만1,000달러 · 골드만삭스 1만5,400달러",
 "World Bank USD 13,000 at the centre · JPMorgan USD 11,000 · Goldman Sachs USD 15,400",
 "世界银行1.3万美元为中心 · 摩根大通1.1万美元 · 高盛1.54万美元",
 "世界銀行1万3,000ドルが中心 · JPモルガン1万1,000ドル · ゴールドマン・サックス1万5,400ドル"),
("금 · 2027년 연말",
 "Gold · end-2027",
 "黄金 · 2027年末",
 "金 · 2027年末"),
("4,250~5,250달러",
 "USD 4,250–5,250",
 "4,250~5,250美元",
 "4,250～5,250ドル"),
("세계은행 연평균 4,250달러 · JP모건 4분기 4,500달러 · 모건스탠리 4분기 5,250달러",
 "World Bank average USD 4,250 · JPMorgan Q4 USD 4,500 · Morgan Stanley Q4 USD 5,250",
 "世界银行年均4,250美元 · 摩根大通四季度4,500美元 · 摩根士丹利四季度5,250美元",
 "世界銀行年平均4,250ドル · JPモルガン第4四半期4,500ドル · モルガン・スタンレー第4四半期5,250ドル"),
("환율 — 2027년 원/달러",
 "Exchange rate — USD/KRW in 2027",
 "汇率 — 2027年美元/韩元",
 "為替 — 2027年ドル/ウォン"),
("기관", "Institution", "机构", "機関"),
("발표일", "Published", "发布日期", "発表日"),
("2027년 전망", "2027 outlook", "2027年展望", "2027年見通し"),
("경로·비고", "Path / notes", "路径·备注", "経路・備考"),
("KIET 산업연구원", "KIET (Korea Institute for Industrial Economics & Trade)", "KIET 产业研究院", "KIET 産業研究院"),
("연평균 1,325원", "Avg 1,325 won", "年均1,325韩元", "年平均1,325ウォン"),
("상반기 1,330 · 하반기 1,320원, 점진적 하향", "H1 1,330 · H2 1,320 won, gradual decline", "上半年1,330 · 下半年1,320韩元，逐步下行", "上期1,330 · 下期1,320ウォン、緩やかに下向き"),
("KB국민은행", "KB Kookmin Bank", "KB国民银行", "KB国民銀行"),
("연평균 1,320원", "Avg 1,320 won", "年均1,320韩元", "年平均1,320ウォン"),
("1,270~1,380원, 상고하저", "1,270–1,380 won, high then low", "1,270~1,380韩元，前高后低", "1,270～1,380ウォン、前高後低"),
("신한투자증권", "Shinhan Securities", "新韩投资证券", "新韓投資証券"),
("연평균 1,330원", "Avg 1,330 won", "年均1,330韩元", "年平均1,330ウォン"),
("1분기 1,300 → 4분기 1,370원, 연말 1,390원", "Q1 1,300 → Q4 1,370 won, 1,390 at year-end", "一季度1,300 → 四季度1,370韩元，年末1,390韩元", "第1四半期1,300 → 第4四半期1,370ウォン、年末1,390ウォン"),
("한화투자증권", "Hanwha Investment & Securities", "韩华投资证券", "ハンファ投資証券"),
("연평균 1,300원", "Avg 1,300 won", "年均1,300韩元", "年平均1,300ウォン"),
("1분기 1,350 → 4분기 1,270원", "Q1 1,350 → Q4 1,270 won", "一季度1,350 → 四季度1,270韩元", "第1四半期1,350 → 第4四半期1,270ウォン"),
("교보증권", "Kyobo Securities", "教保证券", "教保証券"),
("연평균 1,310원", "Avg 1,310 won", "年均1,310韩元", "年平均1,310ウォン"),
("2분기 1,280원 저점 → 4분기 1,340원", "Q2 low of 1,280 → Q4 1,340 won", "二季度低点1,280 → 四季度1,340韩元", "第2四半期1,280が底 → 第4四半期1,340ウォン"),
("iM증권", "iM Securities", "iM证券", "iM証券"),
("11월", "Nov", "11月", "11月"),
("연평균 1,280원", "Avg 1,280 won", "年均1,280韩元", "年平均1,280ウォン"),
("2분기 1,265원 저점 → 연말 1,290원", "Q2 low of 1,265 → 1,290 at year-end", "二季度低点1,265 → 年末1,290韩元", "第2四半期1,265が底 → 年末1,290ウォン"),
("흥국증권", "Heungkuk Securities", "兴国证券", "興国証券"),
("연평균 1,327원", "Avg 1,327 won", "年均1,327韩元", "年平均1,327ウォン"),
("1,300~1,360원, 연말 1,300원", "1,300–1,360 won, 1,300 at year-end", "1,300~1,360韩元，年末1,300韩元", "1,300～1,360ウォン、年末1,300ウォン"),
("상상인증권", "Sangsangin Securities", "Sangsangin证券", "Sangsangin証券"),
("연평균 1,400원", "Avg 1,400 won", "年均1,400韩元", "年平均1,400ウォン"),
("1분기 1,370 → 4분기 1,440원", "Q1 1,370 → Q4 1,440 won", "一季度1,370 → 四季度1,440韩元", "第1四半期1,370 → 第4四半期1,440ウォン"),
("골드만삭스", "Goldman Sachs", "高盛", "ゴールドマン・サックス"),
("2027년 말 1,280원", "1,280 won at end-2027", "2027年末1,280韩元", "2027年末1,280ウォン"),
("달러 약세 시 1,250원 이하 가능", "Below 1,250 if the dollar weakens", "美元走弱时可能跌破1,250韩元", "ドル安なら1,250ウォン割れも"),
("키움증권", "Kiwoom Securities", "Kiwoom证券", "キウム証券"),
("10월", "Oct", "10月", "10月"),
("연평균 미제시", "No annual average", "未给出年均值", "年平均は未提示"),
("연초 1,300원 하회 후 하반기 반등", "Dips below 1,300 early, rebounds in H2", "年初跌破1,300后下半年反弹", "年初に1,300割れ後、下期に反発"),
("한국은행", "Bank of Korea", "韩国银行", "韓国銀行"),
("환율 전망 미제시", "No FX forecast", "未给出汇率预测", "為替見通しは未提示"),
("2027년 성장 4.1% · 소비자물가 2.4%", "2027 growth 4.1% · CPI 2.4%", "2027年增长4.1% · 消费者物价2.4%", "2027年成長4.1% · 消費者物価2.4%"),
("두바이유 86달러 전제 · 성장 3.9%", "Assumes Dubai USD 86 · growth 3.9%", "假设迪拜油价86美元 · 增长3.9%", "ドバイ86ドル前提 · 成長3.9%"),
("현대경제연구원", "Hyundai Research Institute", "现代经济研究院", "現代経済研究院"),
("성장 2.4% · 환율 상승의 물가 파급 경고", "Growth 2.4% · warns of FX pass-through to prices", "增长2.4% · 警告汇率上涨推高物价", "成長2.4% · 為替上昇の物価波及を警告"),
("삼성글로벌리서치", "Samsung Global Research", "三星全球研究所", "サムスングローバルリサーチ"),
("2027년 전망 미발간", "2027 outlook not yet published", "2027年展望未发布", "2027年見通しは未公表"),
("공개된 2027년 경제전망을 확인하지 못함", "No public 2027 economic outlook found", "未查到公开的2027年经济展望", "公開された2027年経済見通しは確認できず"),
("LG경영연구원", "LG Business Research", "LG经营研究院", "LG経営研究院"),
("예년 12월 하순 발표, 최신판은 2025.12.22 2026년 전망", "Usually published in late December; latest is the 2026 outlook dated 2025-12-22", "往年12月下旬发布，最新为2025.12.22的2026年展望", "例年12月下旬に発表、最新は2025.12.22の2026年見通し"),
("유가·비철 — 2027년 브렌트·구리·금", "Oil and metals — Brent, copper, gold in 2027", "油价·有色金属 — 2027年布伦特、铜、黄金", "原油・非鉄 — 2027年ブレント・銅・金"),
("브렌트", "Brent", "布伦特", "ブレント"),
("구리", "Copper", "铜", "銅"),
("금", "Gold", "黄金", "金"),
("비고", "Notes", "备注", "備考"),
("미국 EIA", "US EIA", "美国EIA", "米EIA"),
("연평균 85.78달러", "Avg USD 85.78", "年均85.78美元", "年平均85.78ドル"),
("1분기 94.90 → 4분기 76.94달러, WTI 80.54달러", "Q1 94.90 → Q4 76.94, WTI 80.54", "一季度94.90 → 四季度76.94美元，WTI 80.54美元", "第1四半期94.90 → 第4四半期76.94ドル、WTI 80.54ドル"),
("연평균 88달러", "Avg USD 88", "年均88美元", "年平均88ドル"),
("1만5,400달러", "USD 15,400", "1.54万美元", "1万5,400ドル"),
("연말 4,650달러", "USD 4,650 at year-end", "年末4,650美元", "年末4,650ドル"),
("연말 브렌트 78달러, 구리 조정 시 1만4,500~4,600달러", "Brent USD 78 at year-end; copper USD 14,500–14,600 if positioning unwinds", "年末布伦特78美元，铜仓位调整时为1.45万~1.46万美元", "年末ブレント78ドル、銅はポジション調整なら1万4,500～4,600ドル"),
("모건스탠리", "Morgan Stanley", "摩根士丹利", "モルガン・スタンレー"),
("4분기 75달러", "Q4 USD 75", "四季度75美元", "第4四半期75ドル"),
("4분기 5,250달러", "Q4 USD 5,250", "四季度5,250美元", "第4四半期5,250ドル"),
("2분기 5,000달러 → 4분기 5,250달러", "Q2 USD 5,000 → Q4 USD 5,250", "二季度5,000 → 四季度5,250美元", "第2四半期5,000 → 第4四半期5,250ドル"),
("JP모건", "JPMorgan", "摩根大通", "JPモルガン"),
("상반기 70달러대 후반 → 하반기 60달러대 후반", "High USD 70s in H1 → high USD 60s in H2", "上半年70美元后段 → 下半年60美元后段", "上期70ドル台後半 → 下期60ドル台後半"),
("1만1,000달러", "USD 11,000", "1.1万美元", "1万1,000ドル"),
("4분기 4,500달러", "Q4 USD 4,500", "四季度4,500美元", "第4四半期4,500ドル"),
("아연 3,400달러 · 알루미늄 연말 2,500달러", "Zinc USD 3,400 · aluminium USD 2,500 at year-end", "锌3,400美元 · 铝年末2,500美元", "亜鉛3,400ドル · アルミ年末2,500ドル"),
("뱅크오브아메리카", "Bank of America", "美国银行", "バンク・オブ・アメリカ"),
("연평균 80달러", "Avg USD 80", "年均80美元", "年平均80ドル"),
("5,000달러 상회", "Above USD 5,000", "超过5,000美元", "5,000ドル超"),
("WTI 74달러 · 금은 연준 인상 종료 후", "WTI USD 74 · gold after the Fed ends hikes", "WTI 74美元 · 黄金待美联储加息结束后", "WTI 74ドル · 金はFRB利上げ終了後"),
("세계은행", "World Bank", "世界银行", "世界銀行"),
("연평균 79달러", "Avg USD 79", "年均79美元", "年平均79ドル"),
("1만3,000달러", "USD 13,000", "1.3万美元", "1万3,000ドル"),
("평균 4,250달러", "Avg USD 4,250", "年均4,250美元", "平均4,250ドル"),
("알루미늄 3,100달러 · 은 62달러 · 2028년 브렌트 70달러", "Aluminium USD 3,100 · silver USD 62 · Brent USD 70 in 2028", "铝3,100美元 · 银62美元 · 2028年布伦特70美元", "アルミ3,100ドル · 銀62ドル · 2028年ブレント70ドル"),
("두바이 86달러", "Dubai USD 86", "迪拜86美元", "ドバイ86ドル"),
("2026년 94달러보다 9% 낮은 전제", "9% below the 2026 assumption of USD 94", "较2026年94美元低9%的假设", "2026年94ドルより9%低い前提"),
("두바이 86.6달러", "Dubai USD 86.6", "迪拜86.6美元", "ドバイ86.6ドル"),
("2026년 94.1달러보다 7.9% 낮은 전제", "7.9% below the 2026 level of USD 94.1", "较2026年94.1美元低7.9%的假设", "2026年94.1ドルより7.9%低い前提"),
("수입·제조 실무자에게 남는 네 가지",
 "Four things left for import and manufacturing teams",
 "留给进口与制造实务者的四点",
 "輸入・製造の実務担当者に残る4つの点"),
("환율 1,300원 초반", "Exchange rate in the low 1,300s", "汇率1,300韩元出头", "為替は1,300ウォン台前半"),
("— 달러 결제 수입 단가에는 우호적입니다. 다만 1분기 고점·하반기 반등(신한·교보)과 연말 1,280원(골드만삭스)까지 갈리므로, 2027년 연간 계약은 1,270~1,400원 밴드로 환차 손익을 먼저 계산해 두는 편이 안전합니다.",
 "— This is favourable for dollar-denominated import costs. But forecasts split between a Q1 peak with an H2 rebound (Shinhan, Kyobo) and 1,280 won by year-end (Goldman Sachs), so for 2027 contracts it is safer to run the FX gain/loss first across a 1,270–1,400 won band.",
 "— 对美元计价进口成本有利。但预测从一季度高点后下半年反弹（新韩、教保）到年末1,280韩元（高盛）分歧较大，2027年长约宜先按1,270~1,400韩元区间测算汇兑损益。",
 "— ドル建て輸入コストには追い風です。ただし第1四半期的高値・下期反発（新韓・教保）から年末1,280ウォン（ゴールドマン・サックス）まで見方が割れるため、2027年の年間契約は1,270～1,400ウォンのレンジで為替差損益を先に計算しておくのが安全です。"),
("유가 80달러대", "Oil in the USD 80s", "油价80美元区间", "原油は80ドル台"),
("— 나프타·PP·PE 원가에는 하락 압력입니다. 그러나 EIA는 1분기 브렌트를 94.90달러로 봅니다. 상반기 매입은 나눠서 하고, 하반기 단가 인하 협상 여지를 남겨 두십시오.",
 "— This pushes naphtha, PP and PE costs down. But the EIA sees Brent at USD 94.90 in Q1. Split first-half purchases and keep room to negotiate lower prices in the second half.",
 "— 对石脑油、PP、PE成本构成下行压力。但EIA预计一季度布伦特为94.90美元。上半年采购宜分批进行，并为下半年降价谈判留出空间。",
 "— ナフサ・PP・PEのコストには下押し圧力です。ただしEIAは第1四半期のブレントを94.90ドルと見ています。上期の仕入れは分割し、下期の値下げ交渉の余地を残してください。"),
("구리 1만3,000달러 이상", "Copper above USD 13,000", "铜价1.3万美元以上", "銅は1万3,000ドル以上"),
("— 전선·부스바·금속 부품·포장재 원가는 내려오기 어렵습니다. 재생 PC·ABS 계열은 원료(벤젠·페놀·BPA) 하락과 AI 설비 수요가 맞서는 구간입니다.",
 "— Costs for cable, busbars, metal parts and packaging are unlikely to fall. Recycled PC and ABS sit between cheaper feedstock (benzene, phenol, BPA) and AI infrastructure demand.",
 "— 电线、母线、金属部件、包装材料成本难以回落。再生PC、ABS正处于原料（苯、苯酚、BPA）下跌与AI设备需求相互抵消的阶段。",
 "— 電線・ブスバー・金属部品・包装材のコストは下がりにくい状況です。再生PC・ABSは原料（ベンゼン・フェノール・BPA）下落とAI設備需要がせめぎ合う局面です。"),
("미발간 3곳", "Three institutions without a 2027 outlook", "三家未发布机构", "未公表の3機関"),
("— 삼성글로벌리서치·LG경영연구원·현대경제연구원의 2027년 전망은 확인되지 않았습니다(LG는 예년 12월 하순 발표). 나오면 이 표를 갱신하고, 그때까지는 확인된 21개 기관 수치만 인용합니다.",
 "— No 2027 outlook from Samsung Global Research, LG Business Research or Hyundai Research Institute has been found (LG usually publishes in late December). This table will be updated when they appear; until then only the 21 verified institutions are cited.",
 "— 三星全球研究所、LG经营研究院、现代经济研究院的2027年展望尚未查到（LG往年12月下旬发布）。发布后将更新此表，在此之前只引用已核实的21家机构数据。",
 "— サムスングローバルリサーチ・LG経営研究院・現代経済研究院の2027年見通しは確認できていません（LGは例年12月下旬に発表）。公表され次第この表を更新し、それまでは確認できた21機関の数値のみを引用します。"),
("출처: 한국은행 「경제전망보고서」 2026-11-26 · KDI 「경제전망」 2026-11-18 · KIET 「2027년 경제·산업 전망」 2026-11-23 · KB국민은행 자본시장사업그룹 2026-11-26 · 교보증권 2026-10-27 · 신한·한화·iM·흥국·상상인·키움 증권사 2027년 전망 · 골드만삭스 2026-11-15·11-24 · 모건스탠리 2027 글로벌 전망 · JP모건 2026-11-23 · 뱅크오브아메리카 2026-11-23 · 미국 EIA STEO 2026-11-10 · 세계은행 「Commodity Markets Outlook」 2026-10-28. 전망치는 각 기관이 밝힌 기준(연평균·연말·분기) 그대로이며, 기준이 다른 값을 평균 내지 않았습니다.",
 "Sources: Bank of Korea Economic Outlook, 2026-11-26 · KDI Economic Outlook, 2026-11-18 · KIET 2027 Economic and Industrial Outlook, 2026-11-23 · KB Kookmin Bank Capital Markets Group, 2026-11-26 · Kyobo Securities, 2026-10-27 · 2027 outlooks from Shinhan, Hanwha, iM, Heungkuk, Sangsangin and Kiwoom · Goldman Sachs, 2026-11-15 and 11-24 · Morgan Stanley 2027 Global Outlook · JPMorgan, 2026-11-23 · Bank of America, 2026-11-23 · US EIA STEO, 2026-11-10 · World Bank Commodity Markets Outlook, 2026-10-28. Figures are shown on each institution's own basis (annual average, year-end, quarterly); values on different bases were not averaged together.",
 "来源：韩国银行《经济展望报告》2026-11-26 · KDI《经济展望》2026-11-18 · KIET《2027年经济·产业展望》2026-11-23 · KB国民银行资本市场事业群2026-11-26 · 教保证券2026-10-27 · 新韩、韩华、iM、兴国、Sangsangin、Kiwoom证券2027年展望 · 高盛2026-11-15、11-24 · 摩根士丹利2027全球展望 · 摩根大通2026-11-23 · 美国银行2026-11-23 · 美国EIA STEO 2026-11-10 · 世界银行《Commodity Markets Outlook》2026-10-28。预测值均按各机构公布的口径（年均、年末、季度）标注，未对不同口径的数值求平均。",
 "出所：韓国銀行「経済展望報告書」2026-11-26 · KDI「経済展望」2026-11-18 · KIET「2027年経済・産業見通し」2026-11-23 · KB国民銀行资本市场事業グループ2026-11-26 · 教保証券2026-10-27 · 新韓・ハンファ・iM・興国・Sangsangin・キウム証券の2027年見通し · ゴールドマン・サックス2026-11-15・11-24 · モルガン・スタンレー2027グローバル見通し · JPモルガン2026-11-23 · バンク・オブ・アメリカ2026-11-23 · 米EIA STEO 2026-11-10 · 世界銀行「Commodity Markets Outlook」2026-10-28。予測値は各機関が示した基準（年平均・年末・四半期）のままであり、基準の異なる値を平均していません。"),
("기획 기사 전문 보기 →",
 "Read the full feature →",
 "阅读专题全文 →",
 "特集記事の全文を読む →"),
]


def fix_currency(t):
    # 사이트의 클라이언트 환산 스크립트(intl-core.js)가 '1,320 won/ウォン/韩元'을 달러·위안·엔으로
    # 바꿔 버립니다(환율 전망값이 $1이 되는 사고). 통화 코드 KRW로 적어 환산 대상에서 뺍니다.
    for a, b in ((" won", " KRW"), ("won", "KRW"), ("ウォン", "KRW"), ("韩元", "KRW")):
        t = t.replace(a, b)
    return t


def main():
    with open(OVR, encoding="utf-8") as f:
        ovr = json.load(f)
    strings = ovr["strings"]
    added = 0
    for ko, en, zh, ja in T:
        val = [fix_currency(x) for x in (en, zh, ja)]
        if strings.get(ko) != val:
            strings[ko] = val
            added += 1
    with open(OVR, "w", encoding="utf-8") as f:
        json.dump(ovr, f, ensure_ascii=False, indent=1)
    print("overrides updated:", added, "/", len(T))

    # 섹션 안의 한글 텍스트가 모두 번역표에 있는지 확인
    s = open(PAGE, encoding="utf-8").read()
    sec = re.search(r"<!-- OUTLOOK-2027:START -->(.*?)<!-- OUTLOOK-2027:END -->", s, re.S).group(1)
    txt = re.sub(r"<[^>]+>", "\n", sec)
    nodes = {re.sub(r"\s+", " ", l).strip() for l in txt.split("\n")}
    missing = sorted(n for n in nodes if n and re.search(r"[가-힣]", n) and n not in strings)
    print("missing:", len(missing))
    for m in missing:
        print("  -", m)


if __name__ == "__main__":
    main()
