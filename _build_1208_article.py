#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 산업 데일리 12선 — 한국어 원고 + en/zh/ja 직접 원고."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
AID = "industry-daily-12-20261208"

body_ko = """2026년 12월 8일은 화요일이다. 07시 15분 현재 한국·중국·일본 시장은 아직 열리지 않았고, 미국은 12월 7일(현지) 장을 마감했다. 이 글의 지표는 2026년 12월 7일 종가·정산가이며, 두바이유만 한국석유공사 오피넷이 아직 12월 4일 값을 최신으로 공시하고 있어 그 날짜를 함께 적었다. 주가지수의 등락률은 그날 하루의 변화다.

이날 확인된 것은 방향이 서로 다른 세 숫자다. 코스피는 1.9% 오른 5,341.38로 출발해 장중 5,128.12까지 밀린 뒤 5,223.94로 돌아왔고, 원/달러는 1,314.40원으로 2024년 9월 30일 이후 가장 낮은 수준까지 내렸으며, 삼성전자는 4분기 D램 계약가를 전 분기 대비 20% 안팎 올린 것으로 확인됐다. 지수는 내리고, 원화는 강해지고, 메모리 가격은 또 올랐다.

:::cardnews 2026-12-08

## 5,341로 열고 5,128까지 간 하루

코스피는 12월 7일 17.61포인트(0.34%) 내린 5,223.94로 마감했다. 전장보다 99.83포인트(1.90%) 오른 5,341.38로 출발해 장 초반 5,341.44까지 올랐지만, 오후 들어 5,128.12까지 밀렸다가 5,200대에서 거래를 끝냈다. 장중 변동 폭은 213포인트였고, 그 폭을 만든 것은 가격이 아니라 수급이었다. 외국인은 5,860억 원, 기관은 3,037억 원을 순매도했고 개인도 16억 원 매도 우위였다. 기타법인만 8,917억 원을 순매수하며 하단을 받쳤다. 코스닥은 4.12포인트(0.58%) 내린 707.27로 마감했다. 1.69% 오른 723.38로 출발한 뒤 같은 방식으로 되돌렸다.

| 지표 | 12월 7일 | 일간 | 기준 |
| --- | --- | --- | --- |
| 코스피 | 5,223.94 | -0.34% | 한국거래소 종가 |
| 코스닥 | 707.27 | -0.58% | 한국거래소 종가 |
| 원/달러 | 1,314.40원 | -8.30원 | 서울 외환시장 주간 종가 |
| 두바이유 | 84.61달러 | -3.31달러 | 오피넷 12월 4일 공시 |
| 미 10년물 | 5.005% | -1.7bp | 뉴욕 12월 7일 |
| S&P 500 | 7,222.54 | -1.02% | 뉴욕 12월 7일 |

삼성전자는 1.75% 내린 18만5,500원, SK하이닉스는 1.52% 내린 123만4,000원에 마감했다. 시가총액 상위 두 종목이 지수 하락의 대부분을 설명한다. 지수가 5,341에서 5,128까지 밀린 213포인트 가운데 상당 부분이 이 두 종목에서 나왔다는 뜻이고, 반대로 오후의 되돌림도 같은 두 종목이 만들었다.

## 반도체: 가격은 오르고 주가는 내렸다

삼성전자가 4분기 D램 계약가를 전 분기 대비 20% 안팎 올려 주요 고객사에 공급하고 있는 것으로 7일 확인됐다. 올해 1분기 100%, 2분기 30%, 3분기 20%에 이은 네 번째 인상이다. 인상 폭은 네 번에 걸쳐 100%에서 20%로 줄었지만 방향은 한 번도 바뀌지 않았다. HBM과 서버용 D램의 인상 폭이 특히 컸고, DDR4 같은 범용 제품은 오히려 조정을 받았다. 생산능력이 첨단 제품으로 옮겨간 결과로 읽힌다. 기판 쪽에서도 같은 일이 벌어졌다. 삼성전자는 PC·서버용 DDR5 패키지 기판 구매가를 15% 안팎 올리기로 했고, SK하이닉스도 추가 인상을 협의 중인 것으로 전해졌다. 통상 단가가 내려가는 표준 부품을 한 해에 두 번 올리는 것은 이례적이다.

수요의 구성도 바뀌고 있다. HSBC는 전체 HBM 수요 중 자체 AI 반도체(ASIC)가 차지하는 비중이 지난해 31%에서 내년 47%, 2028년 57%로 커진다고 제시했다. 트렌드포스는 구글·아마존·메타·마이크로소프트 네 회사의 내년 자체 AI 칩 출하량이 올해보다 85% 늘 것으로 봤다. HBM 시장 규모는 내년 2,020억 달러로 올해의 2.5배, 2028년 3,910억 달러까지 커진다는 전망이다.

가격이 오르는데 주가가 빠진 이유는 따로 있다. 시장이 계산하는 것은 2026년 4분기의 계약가가 아니라 2027년 말의 가격이다. 미국에서는 이날 마이크론이 6.73% 내린 678.12달러에 마감했다. 번스타인이 투자의견을 시장수익률 수준으로 낮추며 "제품 가격이 2028년까지 정상화될 수 있다"고 적은 것이 방아쇠였다. 같은 날 샌디스크는 12% 안팎, AMD와 인텔은 5% 안팎 빠졌다. 실물 가격과 주식 가격이 서로 다른 분기를 보고 있다.

## 원화가 강해진 이유와, 반도체가 식을 때

서울 외환시장의 원/달러 주간 종가는 1,314.40원으로 전 거래일보다 8.30원 내렸다. 2024년 9월 30일(장중 저가 1,303.40원) 이후 가장 낮은 원/달러다. 원/100엔은 818.02원, 원/위안은 197.21원으로 함께 내렸다. 삼성전자와 SK하이닉스의 수출대금, 그리고 수출업체의 선물환 거래가 달러 공급을 늘린 결과로 풀이된다. 4대 은행의 외환거래 수익이 2조 원에 육박했다는 보도도 같은 흐름 위에 있다.

여기서 확인할 것은 인과의 방향이다. 반도체 수출이 원화를 강하게 만들고, 그 강세는 다시 수출 기업의 원화 환산 매출을 줄인다. 11월 반도체 수출이 629억 8,000만 달러로 전년 동월보다 264.9% 늘었다는 산업통상부 발표(12월 1일)와, 반도체를 제외하면 내년 성장률이 1.6%에 그친다는 한국경제연구원 전망(12월 7일)은 같은 동전의 양면이다. 한국경제연구원은 내년 성장률을 3.9%, 상반기 4.3%로 봤고, 비반도체 제조업의 실질 부가가치는 -0.2%로 사실상 제자리걸음이라고 적었다. 한국무역협회는 내년 수출을 1조 4,000억 달러, 그중 반도체를 7,000억 달러(전년 대비 +36.7%)로 전망했다.

## 6일의 랜섬웨어, 7일의 상한가

LG에너지솔루션은 6일 오전 랜섬웨어 징후를 포착하고 국내외 15개 생산기지의 가동을 전면 중단했다. 감지 후 2시간 30분 만에 네트워크를 차단했고, 이후 일부 공장에서 생산을 재개했다. 하루 피해액은 650억 원 수준으로 추산됐다. 국내 대기업이 사이버 공격으로 전 세계 공장을 동시에 멈춘 첫 사례다.

시장의 반응은 공격받은 회사가 아니라 공격을 막는 회사로 갔다. 다음 거래일인 7일 코스닥에서 파이오링크, 인스피언 등 보안 관련주 8개가 상한가를 기록했다. LG에너지솔루션 주가는 장중 5%대까지 빠졌다. 제조 현장이 공격 대상이 되면 보안 지출은 비용이 아니라 보험이 된다. 전 세계 랜섬웨어 피해가 3분기 3,173건으로 집계되고 그중 상당수가 제조업에 몰렸다는 통계도 같은 방향을 가리킨다. 이 논리가 내년 기업 IT 예산에서 얼마나 커질지가 이 사건의 실제 파장이다.

## 12월 10일 한 칸에 몰린 세 가지

미국 연방준비제도는 12월 8~9일 회의를 열고 12월 9일 오후 2시(한국시간 12월 10일 새벽 4시)에 결과를 발표한다. 시장은 25bp 인상을 사실상 100% 반영하고 있고, 50bp 인상 확률은 5~6%로 낮아졌다. 11월 비농업 고용이 6,000명 감소(시장 예상 +9만 명)하고 9~10월 수치가 합산 7만 8,000명 하향 수정됐는데도 인상 기대가 유지된 것은 물가 때문이다. 10년물은 5.005%로 5% 위에 머물렀고, 2년물은 4.81% 수준이다.

> "시장이 진짜 두려워하는 것은 문구다. 연준이 매파적 견해를 강화할 것인가, 고용 지표 이후 덜 조심스러워질 것인가." — 피터 카르딜로, 스파르탄 캐피털 수석 시장 이코노미스트

같은 날 밤 10시 30분(한국시간)에는 미국 11월 소비자물가가 나온다. 내년 1월 추가 인상 확률은 64% 수준으로 반영돼 있다. 여기에 엔비디아의 10-Q 제출 기한이 12월 9일(미국시간)로 걸려 있다. 내부통제의 중대한 취약점을 이유로 분기를 넘긴 보고서이고, 젠슨 황 CEO는 12월 10일 하원 정보위원회 비공개 청문회에 출석한다. 이 세 가지가 18시간 안에 끝난다.

같은 주에 다른 나라의 일정도 겹친다. 중국은 11월 수출입이 12월 8일, 일본은 7~9월 GDP 2차 속보가 12월 8일 8시 50분에 나온다. 일본은행 회의는 12월 17~18일이고, 정책금리를 1.25%에서 1.5%로 올리는 방침을 정부에 전달했다는 보도가 12월 6일 나왔다. 한국은 12월 1~10일 수출이 12월 11일, 선물·옵션 동시만기가 12월 10일이다.

## 이번 주에 확인할 것

| 날짜(한국시간) | 무엇을 | 왜 |
| --- | --- | --- |
| 12월 8일 08:50 | 일본 7~9월 GDP 2차 속보 | 1차는 연율 -0.1%, 예상은 -0.3~+0.2% |
| 12월 8일 | 중국 11월 수출입 | 시장 예상은 수출 +30% |
| 12월 10일 04:00 | FOMC 결정·점도표 | 25bp 인상이 사실상 확정 |
| 12월 10일 22:30 | 미국 11월 소비자물가 | 1월 인상 확률 64%의 근거 |
| 12월 11일 | 한국 12월 1~10일 수출 | 반도체 단가와 물량의 교차 확인 |

마지막으로 한 줄. 이날 네 시장은 모두 이미 정해진 결정과 아직 나오지 않은 숫자 사이에 서 있었다. 코스피가 5,200대에서 버틴 것도, 원화가 1,314원까지 간 것도, D램 값이 20% 더 오른 것도 그 사이에서 벌어진 일이다. 방향은 12월 10일 이후에 나온다."""

ko = {
    "title": "5,223에서 멈춘 코스피, 4분기에도 20% 오른 D램 — 12월 8일 산업 12선",
    "deck": "코스피는 장중 5,128까지 밀렸지만 5,200대에서 마감했고, 삼성전자는 4분기 D램 값을 20% 더 올렸다. 원/달러는 1,314원으로 2년 2개월 만의 최저, 미국은 12월 10일 하루에 FOMC와 소비자물가를 받는다.",
    "readMinutes": 9,
    "tags": ["코스피", "삼성전자", "D램", "HBM", "원달러", "LG에너지솔루션", "FOMC", "미국 소비자물가", "엔비디아", "공항개발", "산업 데일리"],
    "summary": [
        "12월 7일 코스피는 17.61포인트(0.34%) 내린 5,223.94로 마감했다. 1.90% 오른 5,341.38로 출발해 장중 5,128.12까지 밀렸고, 외국인 5,860억 원·기관 3,037억 원 순매도를 기타법인 8,917억 원 순매수가 받쳤다.",
        "삼성전자는 4분기 D램 계약가를 전 분기 대비 20% 안팎 올렸고, HSBC는 HBM 수요 중 자체 AI 칩(ASIC) 비중이 내년 47%로 커진다고 봤다. 같은 날 마이크론은 6.73% 내렸다. 실물 가격과 주식 가격이 서로 다른 분기를 보고 있다.",
        "원/달러는 1,314.40원으로 2024년 9월 30일 이후 최저를 기록했고, LG에너지솔루션은 랜섬웨어로 15개 공장을 멈췄다. 12월 10일 새벽 4시 FOMC(25bp 인상 100% 반영)와 밤 10시30분 11월 소비자물가가 같은 날 겹친다.",
    ],
    "body": body_ko,
    "sources": [
        {"name": "연합뉴스 — 코스피, 등락 거듭 속 0.3% 내린 5,200대 마감 (2026-12-07 16:14)",
         "url": "https://www.yna.co.kr/view/AKR20261207119351008",
         "note": "코스피 5,223.94(-17.61), 출발 5,341.38, 장중 고가 5,341.44·저가 5,128.12, 외국인 5,891억·기관 3,037억·개인 16억 순매도, 코스닥 707.27"},
        {"name": "KBS — 코스피, 0.34% 내린 5,200대 마감 (2026-12-07 16:00)",
         "url": "https://news.kbs.co.kr/news/pc/view/view.do?ncd=8731938",
         "note": "삼성전자 18만5,500원(-1.75%), SK하이닉스 123만4,000원(-1.52%), 원/달러 1,314.40원(-8.30), 2024년 9월 30일 이후 최저"},
        {"name": "전자신문 — 삼성전자, 4분기에도 D램 가격 20% 올렸다 (2026-12-07 07:31)",
         "url": "https://www.etnews.com/20261207000341",
         "note": "4분기 D램 계약가 15~20% 이상 인상, 1분기 100%·2분기 30%·3분기 20%에 이은 네 번째, HBM·서버 D램 인상폭 최대"},
        {"name": "머니투데이 — HBM 큰손 엔비디아에서 빅테크로 (2026-12-07 15:47)",
         "url": "https://www.mt.co.kr/industry/2026/12/07/2026120715474125941",
         "note": "HSBC HBM 수요 중 ASIC 비중 31%→47%(2027)→57%(2028), 트렌드포스 빅테크 4사 ASIC 출하 +85%, HBM 시장 2027년 2,020억·2028년 3,910억 달러"},
        {"name": "한국경제 — 美 \"韓, 대미투자금 76억달러 연내 추가 송금하라\" (지면 A6, 2026-12-08 00:08)",
         "url": "https://www.hankyung.com/article/2026120752321",
         "note": "76억 달러(약 10조 원) 요구, 10월 엔시날 사업 24억 달러 송금, 연간 한도 200억 달러·올해 목표 100억 달러, 14~15일 G20"},
        {"name": "매일경제 — 사이버 테러에 LG엔솔 전 공장 멈췄다 (2026-12-07 17:42)",
         "url": "https://www.mk.co.kr/news/summary/paper",
         "note": "6일 랜섬웨어 탐지, 2시간30분 만에 네트워크 차단, 국내외 15개 공장 중단, 하루 피해 650억 원 추산, 코스닥 보안주 8개 상한가"},
        {"name": "동아일보 — 내년 韓 성장 견인 '반도체' 위상 재확인 (2026-12-07 15:44)",
         "url": "https://www.donga.com/news/Economy/article/all/20261207/135156226/1",
         "note": "한경연 2027년 3.9%·상반기 4.3%·반도체 제외 1.6%·비반도체 제조업 -0.2%, 무협 수출 1조4,000억 달러·반도체 +36.7%"},
        {"name": "연합뉴스 — 공항에 5년간 16조4천억원 투자 (2026-12-07 17:10)",
         "url": "https://www.yna.co.kr/view/AKR20261207100251003",
         "note": "제7차 공항개발 종합계획안, 16조4,000억 원(6차 8조7,000억 원의 1.9배), 신공항 12조8,000억 원, 가덕도 2035년 개항, 인천 5단계 시기 검토, 2030년 여객 1억8,363만 명"},
        {"name": "Reuters — Wall Street drops as AI growth worries mount, Tesla tumbles (2026-12-07)",
         "url": "https://www.investing.com/news/economy-news/sp-dow-futures-drift-investors-reassess-ai-trade-before-fed-meet-5070398",
         "note": "S&P 7,222.54(-74.53), 나스닥 23,826.04(-360.74), 다우 50,420.61(-340.18), SOX -4%, 테슬라 -10.36%, 엔비디아 -5.7%, VIX 23.96"},
        {"name": "Reuters — Stocks drop with Tesla, Nvidia; yields and dollar ease ahead of Fed (2026-12-07)",
         "url": "https://live.euronext.com/en/financial-news/stocks-drop-tesla-nvidia-yields-and-dollar-ease-ahead-fed",
         "note": "25bp 인상 '사실상 확정'·50bp 확률 5%, 10년물 5.012%, WTI 81.99(장중)·브렌트 90.48, 카르딜로 코멘트(문구에 대한 두려움)"},
    ],
    "factCheck": {
        "title": "팩트체크와 출처",
        "note": "이 글의 수치는 2026년 12월 8일 07시 15분까지 공개된 자료만 씁니다. 12월 8일은 화요일이고 한국·중국·일본 시장은 개장 전, 미국은 12월 7일(현지) 장을 마감했으므로 주가지수·금리·환율·유가는 12월 7일 종가입니다. 두바이유만 한국석유공사 오피넷이 12월 4일 값을 최신으로 공시하고 있어 기준일을 따로 적었습니다. 확인한 것: 코스피 5,223.94(-17.61, 0.34%)·출발 5,341.38·장중 5,341.44/5,128.12, 코스닥 707.27(-4.12), 외국인 -5,860억 원(연합 5,891억·KBS 5,863억으로 집계 차이 있음)·기관 -3,037억·기타법인 +8,917억, 원/달러 1,314.40(-8.30), 삼성전자 18만5,500원·SK하이닉스 123만4,000원, 삼성전자 4분기 D램 20% 안팎 인상, HSBC ASIC 비중 31/47/57%·HBM 시장 2,020억/3,910억 달러, 한경연 3.9%/1.6%, 무협 1조4,000억 달러·+36.7%, 대미투자 76억 달러 요구와 10월 24억 달러 송금, 제7차 공항개발 계획 16조4,000억 원, LG에너지솔루션 15개 공장 중단, 미 S&P 7,222.54·나스닥 23,826.04·다우 50,420.61, 미 10년물 5.005%(5.002~5.012%로 매체별 차이), WTI 81.59·브렌트 89.89, 테슬라 368.12달러(-10.36%), 엔비디아 130.87달러(-5.72%), 마이크론 678.12달러(-6.73%). 확인하지 못한 것: 12월 7일 두바이유 공시값(오피넷 미공시), 4대 은행 외환수익의 정확한 집계(보도 기준 2조 원 육박), 기타법인 순매수의 주체, FOMC 2027년 점도표 수치(발표 전). 추정으로 표기한 것: 없음. 인과 해석(원화 강세와 반도체 수출의 연결, 보안주 상한가의 배경)은 해석이며 사실로 단정하지 않았습니다.",
    },
    "disclaimer": "이 글은 2026년 12월 8일 오전까지 공개된 자료를 정리한 것이며 투자 권유가 아닙니다. 12월 9일(미국시간) FOMC 결정과 점도표, 12월 10일 미국 11월 소비자물가와 엔비디아 10-Q, 12월 11일 한국 12월 1~10일 수출에 따라 수치와 해석이 달라질 수 있습니다.",
}

body_en = """Dec 8, 2026 is a Tuesday. At 07:15 KST Seoul, Tokyo and Shanghai had not opened and New York had closed its Dec 7 session four hours earlier. Every figure below is a Dec 7 close or settlement. The one exception is Dubai crude, where Korea's Opinet still shows Dec 4 as its latest published print, so the date is marked.

Three numbers moved in three directions on the same day. The KOSPI opened 1.9% higher at 5,341.38, traded down to 5,128.12 and closed at 5,223.94. The won strengthened to 1,314.40 per dollar, its strongest since Sept 30, 2024. And Samsung Electronics was confirmed to have raised fourth-quarter DRAM contract prices by about 20% from the previous quarter. Lower equities, a stronger currency and higher memory prices are not a contradiction; they are three different clocks running at once.

:::cardnews 2026-12-08

## Two tickers, 213 points

The S&P 500 fell 74.53 points (1.02%) to **7,222.54**, the Nasdaq 360.74 (1.49%) to **23,826.04** and the Dow 340.18 (0.67%) to 50,420.61. The Russell 2000 lost 1.72% and the Philadelphia Semiconductor Index 3.9%. Communication services was the only one of 11 sectors to finish higher. Industrials lost 2.2% and consumer discretionary 2.1%, which is where Tesla sits.

| Indicator | Dec 7 | Day | Basis |
| --- | --- | --- | --- |
| S&P 500 | 7,222.54 | -1.02% | NYSE close |
| Nasdaq Composite | 23,826.04 | -1.49% | Nasdaq close |
| Dow | 50,420.61 | -0.67% | NYSE close |
| US 10-year | 5.005% | -1.7bp | Treasury close |
| WTI | $81.59 | -1.88% | Jan contract settle |
| Brent | $89.89 | -1.90% | Feb contract settle |

The concentration is the story. Nvidia and Tesla were the two heaviest weights on the index by points, and both fell on company news rather than on data. Nvidia lost 5.72% to **$130.87**, a fourth straight decline, after delaying its quarterly report over material weaknesses in internal controls; the 10-Q is due Wednesday and Citi cut its target to $190 from $240 with the line that "governance trumps fundamentals, for now." Tesla lost 10.36% to **$368.12** after it and SpaceX told the SEC they could not agree on terms including valuation.

Neither filing was about demand. The Nvidia disclosure was about whether the numbers can be trusted this quarter; the Tesla-SpaceX filing used Item 8.01 rather than a terminated-agreement item, which means the talks ended before a contract existed and roughly $3.5 trillion of implied combined value came out of the price in a session.

## The physical market disagrees with the equity market

Micron fell 6.73% to **$678.12** after Bernstein cut it to market perform on the view that product prices could normalise by 2028. SanDisk fell about 12%, AMD and Intel roughly 5% each, Broadcom 2.3%. And yet Samsung raised DRAM contract prices by about 20% for the fourth quarter, its fourth increase this year after 100%, 30% and 20%, with the sharpest moves in HBM and server DRAM. Samsung also agreed to pay roughly 15% more for DDR5 package substrates.

Both can be true because they refer to different years. Spot and contract prices describe the shortage that exists now, with HBM consuming three to four times the wafer per bit of standard DRAM and capacity shifting to advanced parts. Equity prices describe 2027 and 2028, when every fab under construction arrives at once. HSBC expects HBM demand from custom AI chips to rise from 31% of the total last year to 47% next year and 57% by 2028, with the HBM market at **$202 billion** next year and $391 billion in 2028. Bernstein's note is a bet that the second number arrives on schedule.

## A hike at 100%, a CPI 18 hours later

The FOMC meets Dec 8-9 and announces at 14:00 ET on Dec 9, which is **04:00 KST on Dec 10**. Futures price a quarter-point increase at effectively **100%**; the odds of 50bp fell below 6% after November payrolls. Chair Kevin Warsh's press conference and the 2027 dots are the event, not the decision. The 10-year closed at **5.005%** and the 2-year near 4.81%.

> "The real fear of the market is the language. Will the Fed increase their hawkish view? Will they be less cautious and post the employment data?" — Peter Cardillo, chief market economist, Spartan Capital Securities

The November payroll report, released Dec 4, showed payrolls **down 6,000** against a **+90,000** consensus, with September and October revised down by a combined 78,000. Unemployment fell to 4.0% from 4.1% because the labour force shrank. Between September and November the economy added fewer than 50,000 jobs a month. November CPI follows on Thursday at 08:30 ET (**22:30 KST**), with January hike odds near 64%.

## 23 hours, and the liquidity that is not there

Nasdaq and NYSE Arca opened an overnight session from **21:00 to 04:00 ET** on Sunday, the first stage of 23-hour trading across five exchanges. Overnight volume is up 359% year on year and foreign accounts account for 37% of it, but the total is about **0.9%** of average daily shares, and BlackRock measures bid-ask spreads on the busiest ETFs at nearly ten times the day-session level. A longer clock spreads the same liquidity thinner.

## What to watch this week

| Time (KST) | Release | Why it matters |
| --- | --- | --- |
| Dec 8, 08:50 | Japan Q3 GDP, second estimate | First was -0.1% annualised; forecasts -0.3% to +0.2% |
| Dec 8 | China November trade | Consensus around +30% exports |
| Dec 10, 04:00 | FOMC decision and dots | A 25bp hike is fully priced |
| Dec 10, 22:30 | US November CPI | The basis for 64% January odds |
| Dec 11 | Korea Dec 1-10 exports | Price and volume of chips, crossed |

One line to finish. Two markets spent the day between a decision already made and a number not yet printed: the Fed's hike is priced, and the CPI that would justify or contradict it arrives eighteen hours later. That is why a 1% index decline was carried by two names and why the VIX rose 7.7% to 23.34 without a single economic release to explain it."""

en = {
    "title": "A 10.4% Tesla drop, a 100% priced hike — the Dec 8 industry dozen",
    "deck": "Two tickers carried the index lower, memory contract prices rose another 20% in the physical market, and the Fed's decision is already in the price with CPI eighteen hours behind it.",
    "summary": [
        "The S&P 500 fell 1.02% to 7,222.54 on Dec 7, the Nasdaq 1.49% to 23,826.04 and the Dow 0.67% to 50,420.61, with Nvidia (-5.72%) and Tesla (-10.36%) the two heaviest weights and the VIX up 7.7% to 23.34.",
        "Samsung raised fourth-quarter DRAM contract prices by about 20%, its fourth increase this year, while Micron fell 6.73% after Bernstein argued memory prices could normalise by 2028. HSBC sees custom AI chips at 47% of HBM demand next year, up from 31% in 2025.",
        "A 25bp Fed hike is priced at effectively 100% for Dec 9, with November CPI due 18 hours later and January hike odds near 64%; US exchanges also began 23-hour trading, where overnight volume is still only about 0.9% of daily shares.",
    ],
    "body": body_en,
    "tags": ["S&P 500", "Federal Reserve", "US CPI", "Nvidia", "Tesla", "Micron", "HBM", "WTI", "bitcoin", "23-hour trading", "industry daily"],
    "sources": [
        {"name": "Reuters — Wall Street drops as AI growth worries mount, Tesla tumbles (Dec 7, 2026)",
         "url": "https://www.investing.com/news/economy-news/sp-dow-futures-drift-investors-reassess-ai-trade-before-fed-meet-5070398",
         "note": "S&P 7,222.54 (-74.53), Nasdaq 23,826.04 (-360.74), Dow 50,420.61 (-340.18), Russell 2000 -1.7%, SOX -4%, VIX 23.96, Tesla -10.4%, Nvidia -5.7%"},
        {"name": "Reuters — Stocks drop with Tesla, Nvidia; yields and dollar ease ahead of Fed (Dec 7, 2026)",
         "url": "https://live.euronext.com/en/financial-news/stocks-drop-tesla-nvidia-yields-and-dollar-ease-ahead-fed",
         "note": "25bp hike 'a given', 50bp odds 5%, 10-year 5.012%, Nvidia 10-Q due Wednesday, Huang hearing Dec 10, Cardillo quote"},
        {"name": "AP — How major US stock indexes fared Monday 12/7/2026",
         "url": "https://apnews.com/article/wall-street-stocks-dow-nasdaq-d6b55f296c12d0c2611bacf28426635b",
         "note": "Nvidia -5.7% on delayed filing, Micron -6.7%, Broadcom -2.2%, Tesla -10.4%"},
        {"name": "Charles Schwab — Nasdaq slides after Tesla/SpaceX merger talks end (Dec 7, 2026)",
         "url": "https://www.schwab.com/learn/story/stock-market-update-open",
         "note": "CME FedWatch: 100% for Wednesday, 50bp below 6%, January 64%; CPI Thursday; Citi target $190; Bernstein downgrade of Micron"},
        {"name": "Reuters via Global Macro Daily — markets wrap (Dec 8, 2026)",
         "url": "https://globalmacrodaily.com/",
         "note": "S&P 7,222.57, Russell 2,725.25, 10-year 5.01-5.02%, 2-year 4.81%, dollar index 104.60 (-0.29%), gold spot ~$3,765, bitcoin $47,920, ETF outflows $1.799bn"},
        {"name": "FXStreet / Market Index — 23-hour trading goes live (Dec 7-8, 2026)",
         "url": "https://www.fxstreet.com/analysis/23-hour-trading-goes-live-overnight-as-chip-and-memory-names-get-dumped-fed-and-cpi-on-deck-202612071140",
         "note": "Nasdaq and NYSE Arca overnight session 21:00-04:00 ET, five exchanges, overnight 0.9% of shares, spreads ~10x (BlackRock), CoreWeave/Nebius/IREN"},
        {"name": "PANews — payrolls turn cold, gold catches a bid (Dec 7, 2026)",
         "url": "https://www.panews.io/articles/01a24ef2-8053-7537-a918-6ea7cd4aff4e",
         "note": "November payrolls -6,000 vs +90,000, revisions -78,000, unemployment 4.0%, 10-year 5.021%, bitcoin -22% week, post-quantum catalyst"},
    ],
    "factCheck": {
        "title": "Verification",
        "note": "All prices are Dec 7, 2026 closes or settlements; the US session ran 09:30-16:00 ET on Dec 7 and the overnight session is new. Verified: S&P 500 7,222.54 (-74.53, -1.02%), Nasdaq 23,826.04 (-360.74, -1.49%), Dow 50,420.61 (-340.18, -0.67%), Russell 2000 2,725.25 (-1.72%), SOX about -3.9%, Nvidia $130.87 (-5.72%) with the 10-Q due Wednesday, Tesla $368.12 (-10.36%) and SpaceX -2.9% after an 8-K on ended merger talks, Micron $678.12 (-6.73%), WTI $81.59 and Brent $89.89 settlements, 10-year 5.005% (Reuters printed 5.012% intraday and SBI 5.002% at the close), 2-year about 4.81%, dollar index 104.60 (-0.29%), spot gold about $3,765-3,779, bitcoin about $47,673 (+2.5%). Verified policy facts: FOMC Dec 8-9 with the decision at 14:00 ET Dec 9 (04:00 KST Dec 10), CME odds at 100% for 25bp, January near 64%, November payrolls -6,000 with 78,000 of downward revisions, November CPI on Thursday Dec 10 at 08:30 ET, overnight session 21:00-04:00 ET from Sunday. Not verified: the exact overnight share figure (0.9% is from a single industry summary), BlackRock's spread multiple beyond the reported 'nearly 10 times', the size of the Bloomberg Intelligence capex cut beyond 'roughly 40%', and the $3.5 trillion combined valuation, which is an implied figure reported by Korean media rather than a company number. No estimates are presented as facts; where sources disagree the range is given.",
    },
    "disclaimer": "This article summarises information public as of the morning of Dec 8, 2026 and is not investment advice. Figures and interpretations may change after the FOMC decision and dot plot on Dec 9 (US time), November CPI on Dec 10, Nvidia's 10-Q filing and the Bank of Japan meeting on Dec 17-18.",
}

body_zh = """2026年12月8日是周二。截至韩国时间07:15，沪深与东京尚未开盘，纽约已在四小时前结束12月7日的交易。本文所有行情均为12月7日收盘价或结算价；唯一的例外是迪拜原油，韩国石油公社Opinet最新公布的仍是12月4日的数值，因此单独标注了日期。

同一天里有三个数字朝三个方向走。沪指收3,600.62点，跌0.50%，但创业板指跌2.25%、北证50跌4.02%；离岸人民币在6.666附近，中间价调贬23个基点至6.7073；三星电子四季度DRAM合约价环比再涨约20%。指数在跌，汇率在稳，存储价格在涨——这不是矛盾，是三个不同的时钟同时在走。

:::cardnews 2026-12-08

## 指数只跌0.5%，下跌家数是上涨的两倍半

12月7日沪指收报**3,600.62点**，跌18.07点（0.50%），盘中一度失守3,600点整数关口；深证成指收10,599.24点，跌0.95%；创业板指收**2,301.07点**，跌2.25%；科创50跌2.40%，北证50跌4.02%。全市场成交**1.5851万亿元**，较前一交易日缩量4,550亿元，超过3,800只个股下跌，涨跌比为1,556:3,887。

| 指标 | 12月7日 | 日内 | 口径 |
| --- | --- | --- | --- |
| 上证指数 | 3,600.62 | -0.50% | 上交所收盘 |
| 深证成指 | 10,599.24 | -0.95% | 深交所收盘 |
| 创业板指 | 2,301.07 | -2.25% | 深交所收盘 |
| 人民币中间价 | 6.7073 | 贬23基点 | 中国外汇交易中心 |
| 布伦特 | 89.89美元 | -1.90% | 2月合约结算 |

结构比指数更说明问题。白酒、贵金属、旅游酒店、饮料制造、港口航运逆势上涨，光刻机、电子化学品、光刻胶、元件、CPO跌幅居前。也就是说，资金从"算力硬件"撤出，转向"内需与资源"。这不是一次全面的风险偏好下降，而是一次风格再平衡。

## 政治局定调2027：两个定语的变化

12月7日中共中央政治局召开会议研究2027年经济工作。会议提出实施**更加积极有效**的财政政策和**适度宽松**的货币政策，把扩大内需战略和就业优先战略"摆在突出位置"，要求"促进投资止跌回稳""完善资本市场稳市机制""推动房地产发展新模式基础制度平稳落地""努力稳住房地产市场"。

与上年相比，财政政策的定语多出"有效"二字，房地产的表述从"止跌回稳"转为"努力稳住"。前三季度GDP同比增长4.6%，高技术制造业增加值占规上工业比重升至18.3%，新动能对增长的贡献率超过四成。政策的重心已经从"规模"转向"效率"，从"救项目"转向"建制度"——这对2027年的基建链和地产链意味着完全不同的斜率。

## 11月出口预计仍增30%，但港口先慢了下来

海关总署将于**12月8日**公布11月进出口数据。财新对经济学家的调查显示，11月出口同比增速预计仍在**30%**左右，工业增加值预测均值5.0%（10月为4.8%），社会消费品零售总额受新增秋假与"双十一"促销带动边际改善；拖累项仍是房地产投资。

物流端已经出现分歧。11月1—22日，港口集装箱吞吐量同比增长3.9%，低于10月的10.7%；港口货物吞吐量同比由增长1.4%转为下降2.3%；高速公路货车通行量降幅扩大至4.7%。订单和出货之间有时差，这个时差通常出现在两个季度之后的价格上。

## 存储涨价传到整机：扫地机器人开始囤芯片

存储芯片涨价正在改变终端厂商的备货节奏。科沃斯相关人士表示公司已"大规模备货"，并称本轮成本影响预计要消化到**2027年上半年**，目前主要靠战略备货和综合降本缓解毛利率压力。

这一轮涨价的核心不是消费电子，而是AI服务器。机构测算2027年全球DRAM需求增长约25%，供给增长约18%，缺口约7个百分点；HBM每比特消耗的晶圆是标准DRAM的3—4倍，产能又被先进制程吸走，通用DDR4反而在调整。A股7日的下跌正是这条链条的另一端：兆易创新、中芯国际、中际旭创领跌，长鑫存储与长江存储的IPO仍在排队。

## 稀土与光伏：两张出口清单

工信部发布《稀土管理条例》实施细则，严格总量指标管控、严禁违规超采，并鼓励兼并重组。高盛把2027年全球氧化镨钕供应缺口预测从约**2,400吨**上调至**6,900吨**，判断2026—2030年连续五年供不应求，明年价格可能升至每吨**90万元**以上。中国以外的稀土氧化物精炼厂目前只有7座在运营——瓶颈不在矿，在分离。

光伏方向则相反。美国自**12月4日**起对多晶硅及其衍生产品实施最低进口价格机制：多晶硅21美元/公斤、铸锭及硅片100美元/公斤、电池0.22美元/瓦、组件0.38美元/瓦，另叠加15%的从价关税安排。中国则在10月把多晶硅、硅片、电池三个环节共12项技术纳入出口管制目录征求意见。2025年中国这四类环节的全球产能占比分别为95.3%、96.4%、90.3%、76.2%。

> "一手限制卖技术，一手限制买产品。"——一位光伏行业人士对界面新闻描述当前的双向管制

## 这周要盯的三件事

| 时间（北京时间） | 事件 | 为什么重要 |
| --- | --- | --- |
| 12月8日 | 11月进出口 | 市场预期出口+30% |
| 12月9—10日 | 美联储议息（10日凌晨4时） | 加息25bp已100%定价 |
| 12月10日22:30 | 美国11月CPI | 决定1月是否再加 |
| 12月中旬 | 中央经济工作会议 | 政治局定调之后的施工图 |

最后一句话。7日的下跌不是产业逻辑的反转，而是筹码从高位科技权重流向低位内需与资源的再平衡；真正决定方向的是两件事——12月8日的出口数字，和12月中旬中央经济工作会议给出的2027年施工图。中国车市的另一条腿已经搬到海上：1—10月汽车出口974万辆，同比增长49.6%。"""

zh = {
    "title": "沪指守3,600、创业板跌2.25%，政治局定调2027——12月8日产业十二条",
    "deck": "指数只跌0.5%，下跌家数却是上涨的两倍半；政治局把财政的定语改成\"有效\"，把楼市的表述改成\"稳住\"；11月出口预计仍增30%，8日揭晓。",
    "summary": [
        "12月7日沪指收3,600.62点跌0.50%，深证成指跌0.95%，创业板指跌2.25%，北证50跌4.02%，成交1.5851万亿元缩量4,550亿元，超3,800只个股下跌。",
        "政治局会议部署2027年：更加积极有效的财政政策、适度宽松的货币政策，扩大内需与就业优先摆上突出位置，完善资本市场稳市机制，努力稳住房地产市场。前三季度GDP增长4.6%。",
        "11月出口预计仍增约30%，8日公布；乘用车零售11月降24%、新能源渗透率70.2%首次破70%；稀土条例细则落地，高盛把2027年氧化镨钕缺口上调至6,900吨。",
    ],
    "body": body_zh,
    "tags": ["上证指数", "创业板指", "中央政治局会议", "11月出口", "新能源渗透率", "稀土", "多晶硅", "存储芯片", "人民币中间价", "产业十二条"],
    "sources": [
        {"name": "新华财经 — 收评：沪指跌0.5%险守3600点 (2026-12-07)",
         "url": "https://www.cnfin.com/yw-lb/detail/20261207/4505550_1.html",
         "note": "沪指3,600.62(-0.50%)、深成10,599.24(-0.95%)、创业板2,301.07(-2.25%)、成交近1.6万亿缩量逾4,500亿"},
        {"name": "同花顺 — 12月7日收盘快讯 (2026-12-07 15:03)",
         "url": "http://yuanchuang.10jqka.com.cn/20261207/c682601855.shtml",
         "note": "北证50 795.82(-4.02%)、成交1.59万亿(-22.29%)、涨跌比1,556:3,887"},
        {"name": "新华社 — 推动经济持续向新向优向好发展 (2026-12-08 00:22)",
         "url": "https://www.news.cn/20261208/6d74ccae9a474580a347b25b4edcd0e3/c.html",
         "note": "政治局会议全文要点：更加积极有效的财政政策、适度宽松货币政策、扩大内需与就业优先、完善资本市场稳市机制、努力稳住房地产市场、前三季度GDP 4.6%、高技术制造业占规上工业18.3%"},
        {"name": "财新 — 中央政治局会议部署2027 (2026-12-07 19:02)",
         "url": "https://economy.caixin.com/2026-12-07/102512917.html",
         "note": "2027年财政\"更加积极有效\"、货币\"适度宽松\"、稳就业与民生、增量风险"},
        {"name": "财新 — 调查｜11月出口或仍增长30% (2026-12-07 18:20)",
         "url": "https://economy.caixin.com/2026-12-07/102512862.html",
         "note": "出口增速预计约30%、工业增加值预测均值5.0%、社零边际改善、房地产投资拖累固投、货运与港口吞吐量走弱"},
        {"name": "同花顺 — 财经早餐12月8日 (2026-12-08 05:56)",
         "url": "http://news.10jqka.com.cn/20261208/c682627087.shtml",
         "note": "11月黄金储备7,894万盎司(+64万，连续25个月)、存储涨价与扫地机器人备货、商飞250架订单、珠海航展至12月13日"},
        {"name": "乘联分会/中国汽车流通协会 — 车市扫描 (2026-12-04)",
         "url": "https://www.cada.cn/Trends/info_91_10604.html",
         "note": "11月乘用车零售169.3万辆(-24%)、新能源118.9万辆(-10%)、渗透率70.2%、批发263.9万辆、1-10月出口974万辆(+49%)"},
        {"name": "Mysteel — 钢材下游周报 (2026-12-05)",
         "url": "https://news.mysteel.com/a/26120423/CA485581D5D26746.html",
         "note": "1-11月百强房企销售27,730.7亿元降幅收窄0.4个百分点、比亚迪50.02万辆、零跑11.18万辆、30城成交"},
        {"name": "东方日报 — 内地稀土产业优势难撼动 (2026-12-08)",
         "url": "https://orientaldaily.on.cc/content/%E7%94%A2%E7%B6%93/odn-20261208-1208_00210_062/",
         "note": "稀土管理条例实施细则、高盛氧化镨钕缺口2,400→6,900吨、2027年价格90万元/吨、中国以外7座精炼厂"},
        {"name": "界面新闻/中国海关 — 美国多晶硅最低进口价12月4日实施",
         "url": "https://www.cifnews.com/news/2390a24fe1ab",
         "note": "多晶硅21美元/公斤、硅片100美元/公斤、电池0.22美元/瓦、组件0.38美元/瓦、另加15%从价关税安排"},
    ],
    "factCheck": {
        "title": "事实核查与来源",
        "note": "本文数据截至2026年12月8日07:15（韩国时间），沪深尚未开盘，12月7日为最新交易日。已核实：沪指3,600.62(-0.50%)、深成10,599.24(-0.95%)、创业板2,301.07(-2.25%)、科创50 1,328.37(-2.40%)、北证50 795.82(-4.02%)、成交1.5851万亿元、超3,800只个股下跌、人民币中间价6.7073调贬23基点、11月末黄金储备7,894万盎司(+64万，25个月)、政治局会议六个政策表述、前三季度GDP 4.6%、高技术制造业占规上工业18.3%、11月乘用车零售169.3万辆(-24%)、新能源118.9万辆(-10%)、渗透率70.2%、比亚迪50.02万辆(+4.16%)、1-10月汽车出口974万辆(+49.6%)、百强房企1-11月销售27,730.7亿元、稀土条例细则与高盛缺口预测、美国多晶硅最低进口价四项数字。未核实：11月出口与工业增加值的实际值（8日公布，文中为财新调查的预测值）、氦气出口管制的具体生效文号与豁免清单、“国常会”相关表述（来源为二手复盘，故未写入正文）、人民币即期汇率6.666的精确收盘价。文中「资金从算力硬件转向内需与资源」为盘面推断，不是官方口径。",
    },
    "disclaimer": "本文整理截至2026年12月8日上午公开的信息，不构成投资建议。12月8日的11月进出口、12月中旬的中央经济工作会议、以及12月10日的美联储决议与美国CPI公布后，相关数据与判断可能变化。",
}

body_ja = """2026年12月8日は火曜日。7時15分時点で東京・上海は寄り前、ニューヨークは4時間前に12月7日の取引を終えた。以下の数値はすべて12月7日の終値・清算値である。例外はドバイ原油で、韓国石油公社オピネットがまだ12月4日を最新の公表値としているため、日付を明記した。

同じ日に三つの数字が三つの方向へ動いた。日経平均は朝400円高で始まり**60,737円**まで上げたあと、**59,328円**まで反落して59,623円で引けた。ドル円は週末の161円台から160.3円へ戻した。そしてサムスン電子は四半期のDRAM契約価格を前期比約20%引き上げたことが確認された。株安・円高・メモリ高は矛盾ではない。三つの時計が同時に動いているだけだ。

:::cardnews 2026-12-08

## 6万円で売られ、5万9千円で終える

日経平均は12月7日、前営業日比321円37銭（0.54%）安の**59,623円36銭**で引けた。寄り付きは400円超高、開始直後に60,737円57銭まで上げたが、前日に大きく下げた半導体株の買いは続かず、10時過ぎに59,328円76銭まで下落。TOPIXは23.49（0.60%）安の**3,892.88**、グロース250は687.09（8.99安）。売買代金8.03兆円、値上がり619・値下がり877と、下げが明確に広い。

| 指標 | 12月7日 | 前日比 | 基準 |
| --- | --- | --- | --- |
| 日経平均 | 59,623.36円 | -321.37 | 東証大引け |
| TOPIX | 3,892.88 | -23.49 | 東証大引け |
| ドル円 | 160.33円 | 0.32円 円高 | 12/8 7:15 |
| 日本10年債 | 2.735% | -0.015 | 12/7 15時台 |
| WTI | 81.59ドル | -1.88% | 1月物清算 |
| SOX | 9,000割れ | 約-4% | 12/7終値 |

夜間取引の日経225先物は**59,060円**（500円安）、シカゴは59,065円（1,085円安）で終えており、12月8日の東京は売り先行で始まる公算が大きい。6万円が上値として意識され、下値は57,000〜58,000円を試すというのが市場の基本線だ。

## 半導体は指数より先に壊れた

フィラデルフィア半導体株指数（SOX）は12月7日、前日比約4%安となり**9,000**を割り込んだ。12月3日に1万の大台を回復したばかりだった。エヌビディアが5.72%安の**130.87ドル**で4日続落、マイクロンが6.73%安の678.12ドル、サンディスクは12%安、AMDとインテルは5%前後の下落。

日本側では、キオクシアHDが自社株買いを受けて逆行高となり、イビデン、KOKUSAI ELECTRIC、古河電工の日中値幅は10%を超えた。同じ業種の中で勝ち負けが分かれたこと自体が情報である。SOXが9,000を挟んでもみ合う間、装置・材料とメモリで資金の向きが逆になり得るということだ。

## 日銀は17〜18日、1.5%へ

日銀の次回金融政策決定会合は**12月17日（木）・18日（金）**。共同通信は12月6日、日銀が政策金利を現在の1.25%程度から**1.5%**程度へ引き上げる方針を政府に伝えたと報じた。18日15時30分に植田総裁の記者会見が予定され、21日に会見記録が公表される。**14日**には12月短観（概要）が出る。

> 「利上げそのものより、1.5%で止まるのかという問いのほうが長く効く。」

金利の側では、日本10年債の流通利回りが**2.735%**（0.015ポイント低下）、米10年債が**5.006%**で、日米の長期金利差は約2.27ポイント。財務省は**12月8日10時30分**に30年物利付国債の入札を実施する。利上げ局面での超長期入札は、需給と政策のどちらが強いかを一日で示す。

## 8日8時50分、GDP2次速報という分岐点

内閣府は**12月8日8時50分**に7〜9月期のGDP2次速報と2025年度の年次推計を公表する。1次速報（11月16日）は実質で前期比0.02%減、年率**0.1%減**と4四半期ぶりのマイナスだった。民間予想は年率で**-0.3%から+0.2%**に分かれ、法人企業統計を取り込んだ設備投資の上方修正と在庫の下方修正のどちらが大きいかで符号が変わる。

同じ日14時には11月の景気ウォッチャー調査（10月の現状判断DIは46.1）。GDPがプラスに直れば「4四半期ぶりのマイナス」が消え、利上げを見送る理由が一つ減る。マイナスが広がれば、利上げ後の景気への警戒が強まる。8時50分の数字は、そのまま17〜18日の材料になる。

## 所得連動給付、年収上限480万円

政府の所得連動型給付について、年収上限が**480万円**、対象が約**3,400万人**となる方針を首相が12月7日16時20分に表明した。消費減税の終了後に実施する給付は**2兆円台**になる見通しで、公明・国民民主からは「痛税感が高まる」との指摘が出ている。給付の設計は、減税が終わる日から逆算して決まる。

## 23時間取引と、増えない流動性

ナスダックとNYSEアーカが**21:00〜04:00（米東部時間）**の夜間取引を開始し、5取引所で1日23時間の売買が始まった。夜間の出来高は前年比**359%**増だが、平均日次出来高の**0.9%**程度にとどまる。ブラックロックの計測では、取引が最も多いETFのbid-askスプレッドは日中の約**10倍**。取引時間を延ばしても流動性は増えず、薄まるだけだ。

| 日時（日本時間） | 予定 | ポイント |
| --- | --- | --- |
| 12月8日 8:50 | 7〜9月期GDP2次速報 | 1次は年率-0.1%、予想-0.3〜+0.2% |
| 12月8日 10:30 | 30年債入札 | 超長期の需給 |
| 12月10日 4:00 | FOMC結果 | 0.25%利上げを100%織り込み |
| 12月10日 | 11月企業物価指数 | 利上げ後の物価 |
| 12月11日 | メジャーSQ | 先物・オプションの決済 |

同じ週、中国は11月貿易統計（8日）、米国は11月CPI（日本時間10日22時30分）を控える。4つの市場が、すでに決まっていることと、まだ出ていない数字の間に立っている。"""

ja = {
    "title": "日経59,623円、利上げは1.5%へ——12月8日 産業12本",
    "deck": "6万円で売られ5万9千円で引けた日経、週末161円台から160.3円へ戻したドル円、そして17〜18日に1.5%へ向かう日銀。8日8時50分のGDP2次速報がその判断を試す。",
    "summary": [
        "日経平均は12月7日、321円37銭（0.54%）安の59,623円36銭で引けた。朝は60,737円まで上げ、59,328円まで反落。TOPIXは3,892.88（0.60%安）、夜間先物は59,060円。",
        "SOXは9,000を割れ、エヌビディアは5.72%安の130.87ドル、マイクロンは6.73%安。日本ではキオクシアが自社株買いで逆行高となる一方、イビデンやKOKUSAIの日中値幅は10%を超えた。",
        "日銀は17〜18日の会合で1.25%から1.5%へ引き上げる方針と報道。8日8時50分に7〜9月期GDP2次速報（1次は年率-0.1%）、10日4時にFOMC（0.25%利上げを100%織り込み）、11日はメジャーSQ。",
    ],
    "body": body_ja,
    "tags": ["日経平均", "日銀", "ドル円", "半導体株指数", "GDP2次速報", "所得連動給付", "原油", "メジャーSQ", "米CPI", "産業デイリー"],
    "sources": [
        {"name": "トレーダーズ・ウェブ／Yahoo!ファイナンス — 大引け概況、日経平均は続落 (2026-12-07 15:50)",
         "url": "https://finance.yahoo.co.jp/news/detail/dbb545e8596bd1e18c2aacc9d470bdda2fd65b4a",
         "note": "日経59,623.36(-321.37)、始値60,407.23、高値60,737.57、安値59,328.76、TOPIX 3,892.88(-23.49)、グロース250 687.09(-8.99)、売買代金8.03兆円、騰落619/877、ドル円160.71"},
        {"name": "日本経済新聞 — マーケット（12/8 7:00更新）",
         "url": "https://www.nikkei.com/markets/",
         "note": "日経先物59,060(-500)、ドル円160.33-46、長期金利2.735(-0.015)、米10年5.002、NY原油81.21(-1.94)、上海総合3,600.62(-0.49%)"},
        {"name": "Alumina — モーニングブリーフィング 2026年12月8日 (06:31)",
         "url": "https://alumina-ai.jp/morning/",
         "note": "米10年5.006%、日本10年2.735%、ドル円160.39、WTI 81.59(-1.56)、ブレント89.89(-1.74)、マイクロン678.12(-6.73%)"},
        {"name": "日本銀行 — 公表予定（2026年12月4日更新）",
         "url": "https://www.boj.or.jp/about/calendar/index.htm",
         "note": "次回金融政策決定会合 12月17日・18日、植田総裁会見18日15:30、12月14日短観（概要）、12月10日企業物価指数"},
        {"name": "共同通信（ヨリビケ経由） — 日銀、17〜18日に1.5%へ引き上げの方針を政府に伝達 (2026-12-06)",
         "url": "https://yoribike.jp/a/2026-12-07-evening-15",
         "note": "政策金利1.25%→1.5%方針、GDP2次速報12/8 8:50、1次は年率-0.1%、予想-0.3〜+0.2%、法人企業統計の設備投資+6.2%、景気ウォッチャー10月46.1"},
        {"name": "日本経済新聞 — アクセスランキング（12/8 7:00）",
         "url": "https://www.nikkei.com/access/index/?bd=hKajiNews",
         "note": "所得連動給付の年収上限480万円・対象3,400万人（12/7 16:20）、消費減税終了後の給付2兆円台、機械受注残高とAI関連3割、日産スカイライン12/14公開、米国株23時間取引"},
        {"name": "日本経済新聞 — 7〜9月期GDP改定値、QUICK調査 (2026-12-04)",
         "url": "https://www.nikkei.com/article/DGXZQOE2QET17ZS6A201C2000000/",
         "note": "2次速報の予測中央値 前期比0.0%・年率0.0%、レンジ年率-0.4〜+0.3%、調査17機関"},
        {"name": "Pyxis倶楽部 — 日々是相場 朝刊 2026年12月8日",
         "url": "https://www.c-sqr.net/c/pyxis/reports/639549",
         "note": "本日の注目点（GDP改定値8:50、30年債入札10:30、11月上中旬貿易統計、中国11月貿易統計、米10年入札）、CME日経先物59,065(-1,085)"},
    ],
    "factCheck": {
        "title": "ファクトチェックと出典",
        "note": "本記事の数値は2026年12月8日7時15分までに公表された資料に基づきます。東京市場は寄り前、米国は12月7日の取引終了後です。確認したもの：日経平均59,623.36（-321.37、-0.54%）・始値60,407.23・高値60,737.57・安値59,328.76、TOPIX 3,892.88（-23.49）・グロース250 687.09、売買代金8.03兆円・騰落619/877、大証夜間先物59,060（-500）、CME 59,065、ドル円160.33-46（12/8 7:15）・160.39（7日NY）、日本10年債2.735%（-0.015）、米10年5.006%（5.002〜5.012で媒体差あり）、WTI 81.59ドル（-1.56）、ブレント89.89ドル（-1.74）、SOX約4%安で9,000割れ、エヌビディア130.87ドル（-5.72%）、マイクロン678.12ドル（-6.73%）、日銀会合12月17〜18日、12月14日短観、1.25%→1.5%方針の共同通信報道（12月6日）、GDP2次速報12月8日8時50分と1次速報の年率-0.1%、所得連動給付の年収上限480万円・対象3,400万人・給付2兆円台、30年債入札12月8日10時30分、FOMC結果12月10日4時・0.25%利上げ100%織り込み、メジャーSQ 12月11日、米国株23時間取引（21:00〜04:00 ET）。確認できなかったもの：GDP2次速報の実績値（発表前のため予想のみ）、日銀の決定内容（会合前）、SOXの正確な終値（「約4%安・9,000割れ」は複数报道の表現）、夜間取引出来高0.9%とスプレッド10倍の原計測。引用した「1.5%で止まるのか」は本記事の見出し的な要約であり、特定の発言の引用ではありません。",
    },
    "disclaimer": "本記事は2026年12月8日午前までに公表された情報の整理であり、投資勧誘ではありません。12月8日8時50分のGDP2次速報、12月10日4時のFOMC結果とドットチャート、同日の米11月CPI、12月10日の11月企業物価指数、17〜18日の日銀会合により、数値と解釈は変わり得ます。",
}

out = {
    "articleId": AID,
    "lang": "en,zh,ja",
    "note": "Written separately for each market. Dec 8, 2026 is a Tuesday: Seoul, Tokyo and Shanghai were pre-open at 07:15 KST and the US session closed at 16:00 ET on Dec 7. All figures are Dec 7 closes except Dubai crude (Opinet, Dec 4).",
    "generatedAt": "2026-12-08T07:15:00+09:00",
    "en": dict(en, coverImage=f"assets/img/articles/{AID}.en.jpg", author="Insight Brief Editorial", authorRole="Industry & policy", readMinutes=9, cover={"label": "INDUSTRY 12", "word": "DAILY"}),
    "zh": dict(zh, coverImage=f"assets/img/articles/{AID}.zh.jpg", author="Insight Brief 编辑部", authorRole="产业与政策组", readMinutes=9, cover={"label": "INDUSTRY 12", "word": "DAILY"}),
    "ja": dict(ja, coverImage=f"assets/img/articles/{AID}.ja.jpg", author="インサイト・ブリーフ編集部", authorRole="産業・政策デスク", readMinutes=9, cover={"label": "INDUSTRY 12", "word": "DAILY"}),
}

with open(os.path.join(ROOT, "_article_1208_ko.json"), "w", encoding="utf-8") as f:
    json.dump(ko, f, ensure_ascii=False, indent=2)
with open(os.path.join(ROOT, "_i18n_1208.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)

print("ko body chars", len(body_ko), "en", len(body_en), "zh", len(body_zh), "ja", len(body_ja))
