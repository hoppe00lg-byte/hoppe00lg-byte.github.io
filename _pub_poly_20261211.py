# -*- coding: utf-8 -*-
"""2026-12-11 07:00 주간 탐사보도 — 폴리실리콘 232조 최저수입가격 기사 삽입."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools"))
from _poly_1211_body import BODY

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__))))
AID = "polysilicon-mip-21-dollars-20261211"
IMG = f"assets/img/articles/{AID}.jpg"
body = BODY.replace("assets/img/articles/PENDING.jpg", IMG)

art = {
    "id": AID,
    "category": "trade",
    "title": "가격을 낮출수록 관세가 커진다 — 21달러와 4.71달러 사이",
    "deck": "미국은 12월 4일부터 폴리실리콘 1kg에 21달러, 태양광 모듈 1W에 0.38달러의 최저수입가격을 적용한다. 12월 9일 PV급 폴리실리콘 가격은 4.71달러, 12월 10일 중국 모듈 수출가는 0.105달러였다. 이 기사는 그 격차가 누구의 계산서로 넘어가는지 맞춰봤다.",
    "date": "2026-12-11",
    "sample": False,
    "author": "인사이트 브리프 편집실",
    "authorRole": "무역·원자재팀",
    "publishedAt": "2026-12-11T07:00:00+09:00",
    "readMinutes": 7,
    "tags": ["폴리실리콘", "태양광", "최저수입가격", "MIP", "무역확장법 232조", "한화큐셀", "OCI", "도쿠야마", "관세", "공급망"],
    "views": 0,
    "featured": True,
    "cover": {"label": "SOLAR FLOOR 01", "word": "$21"},
    "coverImage": IMG,
    "summary": [
        "미국은 12월 4일(미 동부시간) 포고령 11052에 따라 폴리실리콘 kg당 21달러, 잉곳·웨이퍼 100달러, 태양전지 0.22달러/W, 모듈 0.38달러/W의 최저수입가격을 적용했다. 신고가격이 바닥보다 낮으면 차액을, 증빙을 내지 않으면 바닥 전액을 관세로 낸다.",
        "12월 9일 PVinsights 기준 PV급 폴리실리콘은 4.71달러, 12월 10일 SMM 기준 중국 모듈 수출가는 0.103~0.108달러/W로 바닥의 3분의 1 수준이다. 바닥은 원산지를 가리지 않아 한국·일본산도 같은 금액을 맞는다.",
        "한국·일본·EU·대만·스위스는 232조와 최혜국 관세 합계가 15%로 묶였고 중국은 상한이 없다. 다만 미국 모듈 재고 60~70GW와 2027년 물량 장기계약으로 한국 기업 판가에 반영되는 시점은 2027년 2분기 말 이후로 보는 시각이 많다.",
    ],
    "body": body,
    "sources": [
        {"name": "White House — Proclamation 11052, Adjusting Imports of Polysilicon and Its Derivatives (2026-08-06, 91 FR 51975)", "url": "https://www.govinfo.gov/content/pkg/DCPD-202600522/html/DCPD-202600522.htm", "note": "MIP kg당 21·100달러, W당 0.22·0.38달러, 파생제품 15%, 한국·일본·EU·대만·스위스·리히텐슈타인 합계 15%·영국 10%, 온쇼어링 2029-01-20 착공, 2026년 2월 201조 만료 대체, 미국 생산능력 50%→2% 미만"},
        {"name": "Federal Register — Notice of clarifications to HTSUS for Proclamation 11052 (2026-12-07, effective 2026-12-04)", "url": "https://www.federalregister.gov/documents/2026/08/11/2026-16400/adjusting-imports-of-polysilicon-and-its-derivatives-into-the-united-states", "note": "잉곳 2804.61.00 재분류, 9903.45.40~53 신설, 301조 중복 면제 9903.05.90"},
        {"name": "CBP — CSMS #70580692, Guidance: Section 232 duties on polysilicon and derivatives (2026-12-03)", "url": "https://content.govdelivery.com/accounts/USDHSCBP/bulletins/434f9d4", "note": "MIP 계산식, 1,000W 200달러→관세 20달러 예시, 미증빙 시 바닥 전액, 9903.45.51 온쇼어링 0%, 모듈 미포함"},
        {"name": "BIS — Polysilicon onshoring application notice (2026-12-08, 2026-24863)", "url": "https://www.federalregister.gov/documents/full_text/html/2026/12/08/2026-24863.html", "note": "12월 8일 접수 개시, 반도체·태양광 겸용 계획 우선 심사, 반기 감사보고, 허위 시 영구 수입 금지"},
        {"name": "Troutman Pepper Locke — Here Comes the Sun — and the Paperwork (2026-12-09)", "url": "https://www.troutman.com/insights/here-comes-the-sun-and-the-paperwork-commerce-tightens-the-rules-for-polysilicon-section-232-tariffs/", "note": "kg당 15달러 신고 시 6달러/21달러, 100톤 60만·210만 달러, 비관련자 요건, FTA 특혜 불가, AD/CVD 유지"},
        {"name": "상하이메탈마켓(SMM) — 주간 리뷰 (2026-12-10)", "url": "https://news.metal.com/newscontent/RLSQ3LIL3UN3BPAR6BT6VDGIQO7CSZZ56G4CS2Y-polysilicon-weakness-persists-distributed-module-prices-continue-to-grind-lower-smm-weekly-review", "note": "폴리실리콘 지수 35.65위안/kg, 모듈 수출 FOB 182mm 0.10~0.106·210mm 0.104~0.108·210R 0.103~0.108달러/W"},
        {"name": "PVinsights — PV polysilicon weekly spot price (2026-12-09)", "url": "http://pvinsights.com/indexUS.php", "note": "PV급 평균 4.71달러/kg(고 23.00·저 3.90), 모듈 평균 0.079달러/W"},
        {"name": "TrendForce — PV price trends (2026-12-09)", "url": "https://www.trendforce.com/price/pv/polysilicon", "note": "중국 밖 폴리실리콘 평균 17.50달러/kg(13.10~22.00)"},
        {"name": "CSIS — Polysilicon and the Merits of Trade Measures as Industrial Policy (2026-09-08)", "url": "https://www.csis.org/analysis/polysilicon-and-merits-trade-measures-industrial-policy", "note": "IRENA 2026년 1월 세계 평균 5.27달러/kg, 전지 0.058달러/W, 모듈 0.07~0.25달러/W, 과거 무역조치 실패 평가"},
        {"name": "HKUST — Global Solar PV Supply Chain Report (2026-12)", "url": "https://ustlfsci.hkust.edu.hk/sites/default/files/2026-11/GSCR2026_Solar.pdf", "note": "2025년 세계 폴리실리콘 148만 5,000톤·중국 136만 7,000톤(92.1%), 상위 5개 사 70%, 일본·한국은 반도체용만 생산"},
        {"name": "PV Tech — China's PV prices remain stuck despite rebalancing (2026-12-08)", "url": "https://www.pv-tech.org/china-pv-supply-chain-prices-sluggish-december-2026/", "note": "11월 중국 생산 8만 8,100톤(-19.5% m/m), n형 로드 4만 3,000위안/톤"},
        {"name": "中央社 — 中國8家多晶矽大廠簽署反內捲倡議書 (2026-08-07)", "url": "https://www.cna.com.tw/news/acn/202608070173.aspx", "note": "8월 6일 8개 사 서명, 중국 유효 생산능력 90% 이상, 완전원가 이하 판매 금지"},
        {"name": "산업통상부 — 美 폴리실리콘 232조 관세·최저가격제 발표 참고자료 (2026-08-07)", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172093/view", "note": "2025년 대미 수출 폴리실리콘 약 220만 달러, 파생제품 약 4억 3,000만 달러"},
        {"name": "산업통상부 — 美 폴리실리콘 232조 민관합동 대책회의 (2026-08-11)", "url": "https://www.motir.go.kr/kor/article/ATCL3f49a5a8c/172098/view", "note": "삼성전자·한화큐셀·OCI·SK실트론·한국반도체산업협회 참석, 박정성 통상차관보 주재"},
        {"name": "PV Tech — US module prices surge ahead of Section 232 initiation, Anza (2026-11-20)", "url": "https://www.pv-tech.org/us-module-prices-surge-section-232/", "note": "10월 중간값 0.385달러/W(+35.1%), 수입 0.380달러(+43.4%), 미국산 셀 0.505달러, 국내 프리미엄 7.9→1.4센트"},
        {"name": "파이낸셜뉴스(뉴스1) — 美 태양광 최저가격제 시행…韓 기업에 새 기회 (2026-12-04)", "url": "https://www.fnnews.com/news/202612041457447999", "note": "카터스빌 잉곳·웨이퍼·셀 3.3GW, 3분기 가동률 97.8·93.0·98.3%(IBK), Anza 0.265→0.38달러"},
        {"name": "토요경제 — 한화큐셀·OCI홀딩스, 美 관세 면제 구체화 (2026-12-03)", "url": "https://sateconomy.co.kr/news/view/1065580858747063", "note": "9903.45.51 온쇼어링 코드, OCI테라서스·네오실리콘, 301조 중복 면제"},
        {"name": "한국경제TV — 중국산 태양광에 가격 족쇄…OCI·한화 (2026-12-01)", "url": "https://www.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612010091", "note": "미국 모듈 재고 60~70GW·생산능력 91GW·2027년 수요 42GW(업계 추정), OCI 장기계약 물량"},
        {"name": "연합뉴스 — 미국, 중국 폴리실리콘 수입 규제…국내 태양광 반사이익 기대 (2026-08-07)", "url": "https://www.yna.co.kr/view/AKR20260807112700003", "note": "박승덕 한화큐셀 대표 성명"},
        {"name": "도쿠야마 — 2024년도 사업설명회 자료·통합보고서 2026", "url": "https://www.tokuyama.co.jp/ir/pdf/202401_zigyo.pdf", "note": "반도체용 폴리실리콘 세계 점유율 20%(회사 추정), 도쿠야마 제조소 8,500톤/년"},
        {"name": "TECH+ — 回復基調の「高純度シリコン」最新動向まとめ (2026-04-03)", "url": "https://news.mynavi.jp/techplus/article/20260403-4291178/", "note": "신에쓰·SUMCO·글로벌웨이퍼스 웨이퍼 75% 이상, 2025년 단결정 생산 1만 1톤(+6%), 수출 비중 68%(신금속협회)"},
    ],
    "factCheck": {
        "title": "팩트체크와 출처",
        "note": "이 글은 2026년 12월 11일 07시까지 공개된 1차 자료로 씁니다. 확인한 것: 포고령 11052(2026-08-06 서명, 91 FR 51975)의 최저수입가격 kg당 21달러·잉곳·웨이퍼 100달러·전지 0.22달러/W·모듈 0.38달러/W, 파생제품 15%, 2026-12-04 00:01(ET) 발효, 한국·일본·대만·스위스·리히텐슈타인·EU 합계 15%·영국 10% 상한, 2026년 2월 201조 만료 대체, 온쇼어링 2029-01-20 착공 조건, 미국 생산능력 점유율 2005년 50%→2024년 2% 미만·웨이퍼 1990년 37%→2024년 10%, 반도체용 비중 2.4%, CBP CSMS #70580692의 계산식과 1,000W·200달러→20달러 예시, BIS 12월 8일 접수 개시, 트라우트먼의 100톤 60만·210만 달러 계산, SMM 폴리실리콘 지수 35.65위안·모듈 수출가 0.103~0.108달러, PVinsights 4.71달러, 트렌드포스 중국 밖 17.50달러, IRENA 1월 평균 5.27달러·전지 0.058달러, 중국 2025년 생산 136만 7,000톤(92.1%)·상위 5개 사 70%, 11월 중국 생산 8만 8,100톤(-19.5%), 8월 6일 8개 사 반내권 서약, 한국 2025년 대미 수출 220만·4억 3,000만 달러, 안자 10월 수입 모듈 0.380달러(+43.4%)·미국산 셀 0.505달러, 카터스빌 3.3GW·가동률 97.8·93.0·98.3%, 도쿠야마 점유율 20%. 추정으로 표기한 것: 미국 모듈 재고 60~70GW, 2027년 설치 수요 42GW, 미국 모듈 생산능력 91GW는 업계·증권가 추정이며 보도에 실린 값을 그대로 인용했습니다. 확인하지 못한 것: 기업별 온쇼어링 승인 여부와 물량, 12월 4일 이후 바닥 아래로 실제 체결된 거래 건수, 중국 8개 사 서약의 이행률, 한화큐셀·OCI의 개별 관세 부담액. 인과 해석(관세 효과가 2027년 2분기 말 이후 판가에 반영된다는 전망)은 증권사·업계 인용이며 사실로 단정하지 않았습니다."
    },
    "disclaimer": "이 글은 2026년 12월 11일 오전까지 공개된 1차 자료를 정리한 것이며 투자 권유가 아닙니다. 최저수입가격은 미 상무부가 시장 상황에 따라 조정할 수 있고, 온쇼어링 승인과 예외 계약 인정 여부에 따라 실제 관세 부담이 달라집니다. 수입·투자 판단은 계약서와 통관 서류를 직접 확인해 내리시기 바랍니다."
}

path = os.path.join(ROOT, "data", "articles.json")
arts = [a for a in json.load(open(path, encoding="utf-8")) if a["id"] != AID]
prev_featured = [a["id"] for a in arts if a.get("featured")]
for a in arts:
    a["featured"] = False
arts.insert(0, art)
with open(path, "w", encoding="utf-8") as f:
    json.dump(arts, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("inserted", AID, "total", len(arts), "prev featured:", prev_featured)
print("types:", {k: type(art[k]).__name__ for k in ("sample", "featured", "views", "readMinutes")})
# 타입 이상 점검
bad = [(a["id"], k, a[k]) for a in arts for k in ("sample", "featured") if not isinstance(a.get(k), bool)]
badi = [(a["id"], k, a[k]) for a in arts for k in ("views", "readMinutes") if k in a and not isinstance(a[k], int)]
print("bad bool:", bad[:5], "bad int:", badi[:5])
