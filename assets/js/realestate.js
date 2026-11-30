/* =========================================================
   INSIGHT BRIEF — 부동산·토지 인사이트 (realestate.html)
   · 모드 A: 주택·아파트 투자·매수 분석 / 모드 B: 토지·기획부동산 사기 방어 진단
   · 계산·표·막대 차트·A4 인쇄 리포트를 이 파일 하나에서 그립니다.
   · 화면 문구는 STR 표에 언어별로 적어 두었습니다(기계번역 없음).
   · 입력값은 브라우저 안에서만 계산되며 어디로도 전송하지 않습니다.
   ========================================================= */
(function () {
"use strict";

/* ---------- 언어 ---------- */
var LANG = (document.documentElement.getAttribute("lang") || "ko").toLowerCase().slice(0, 2);
if (LANG !== "en" && LANG !== "zh" && LANG !== "ja") LANG = "ko";
var IS_KO = LANG === "ko";

var STR = {
  ko: {
    /* 공통 */
    noAddr: "주소 미입력",
    auto: "자동",
    won: "원", pyeong: "평", sqm: "㎡",
    /* 단위 표기 */
    uMan: "만원", uYear: "년", uMonth: "월", uTimes: "배",
    /* 모드 A — 결과 */
    aVerdictK: "매수 진단",
    aVTitleBuy: "{addr} · 매수 판단 요약",
    aVBuyOk: "자기자본으로 취득 부대비용까지 감당되고, 대출 한도 안에서 매수가 가능합니다.",
    aVBuyShort: "대출 한도까지 끌어도 {gap}이 부족합니다. 자기자본을 늘리거나 매매가·주택수를 다시 보세요.",
    aVJeonseHigh: "전세가율이 {r}%로 높습니다. 전세가가 5%만 내려도 갭이 {d}만큼 벌어지고, 역전세·보증금 반환 압력이 생깁니다.",
    aVJeonseLow: "전세가율 {r}%는 갭투자 부담이 큰 구간입니다. 월세 수요와 금리를 함께 보세요.",
    aVJeonseMid: "전세가율 {r}%는 이 지역에서 무난한 구간입니다.",
    aVScoreHigh: "입지 점수 {s}점으로 상위 구간입니다. 다만 점수는 입력한 조건만 반영합니다.",
    aVScoreLow: "입지 점수 {s}점으로 약한 편입니다. 역세권·학군·연식을 다시 확인하세요.",
    /* 모드 A — KPI */
    kJeonseRate: "전세가율", kJeonseRateSub: "전세가 ÷ 매매가",
    kGap: "갭투자 필요자금", kGapSub: "매매가 − 전세가 + 부대비용",
    kLoan: "추정 대출 한도", kLoanSub: "LTV·DSR 중 작은 값",
    kMonth: "월 상환액", kMonthSub: "원리금균등 · {y}년",
    kNeed: "매수 총 필요자금", kNeedSub: "매매가 + 취득·부대비용",
    kShort: "자기자본 부족액", kShortSub: "총 필요자금 − 자기자본 − 대출한도",
    kRent: "임대수익률", kRentSub: "월세 × 12 ÷ 매매가",
    kScore: "입지·미래가치", kScoreSub: "100점 만점",
    /* 모드 A — 표 1 부대비용 */
    t1Head: "취득 부대비용과 총 필요자금",
    t1Cap: "취득세율은 주택 수·가격으로 자동 계산한 참고값입니다. 다주택 중과·조정대상지역·감면 여부에 따라 달라지니 위택스나 지자체 안내로 확인하세요.",
    rPrice: "매매가", rJeonse: "전세가", rRent: "월세", rAcq: "취득세", rEdu: "지방교육세", rBroker: "중개보수", rReg: "등기·법무비", rCostSum: "부대비용 합계",
    rNeed: "매수 총 필요자금", rEquity: "자기자본", rLoanUse: "대출 실행액", rRemain: "남는 돈(예비비)",
    rShortRow: "부족액",
    rAcqNote: "취득세율 {r}% 적용",
    /* 모드 A — 표 2 대출 */
    t2Head: "대출 한도와 상환 계산",
    t2Cap: "LTV·DSR·스트레스 금리는 은행·지역·시점에 따라 달라집니다. 화면의 값을 직접 고쳐 쓰세요.",
    rLtvCap: "LTV 기준 한도", rDsrCap: "DSR 기준 한도", rCapLimit: "기관 총한도", rLoanFinal: "적용 대출 한도",
    rBind: "한도를 결정한 기준",
    rEqMonth: "원리금균등 월 상환액", rEqFirst: "원리금균등 첫 달", rEqTotal: "원리금균등 총 이자",
    rPrMonth: "원금균등 첫 달", rPrAvg: "원금균등 평균 월 상환", rPrTotal: "원금균등 총 이자",
    rRateApplied: "적용 금리(스트레스 포함)",
    bindLtv: "LTV", bindDsr: "DSR", bindCap: "기관 한도", bindNone: "—",
    /* 모드 A — 표 3 주거비 */
    t3Head: "매매 vs 전세 vs 월세 — 2년·5년·10년 총주거비",
    t3Cap: "사라지는 돈(비용)에서 자산으로 남는 돈을 뺀 ‘실질 주거비’입니다. 낮을수록 유리합니다. 시세 상승률·기회비용 금리는 가정값입니다.",
    cMove: "매매", cJeonse: "전세", cMonthly: "월세",
    cSpan: "기간", cCost: "총 비용", cAsset: "자산으로 남는 돈", cReal: "실질 주거비", cWin: "유리",
    cCostBuy: "부대비용+이자+보유세+기회비용",
    /* 모드 A — 표 4 수익률 */
    t4Head: "투자수익률",
    t4Cap: "월세가 0이면 임대수익률은 0%입니다. 시세 상승률을 넣으면 자본차익까지 반영한 자기자본수익률(ROE)이 나옵니다.",
    rYield: "임대수익률(매매가 기준)", rGapYield: "갭투자 수익률(필요자금 기준)", rRoe: "자기자본수익률(ROE·연)", rGain: "연 자본차익(가정)",
    /* 모드 A — 점수 */
    sTitle: "입지·교통·미래가치 점수",
    sTitleSub: "{s}점 / 100 · {g}",
    sStation: "역세권", sSchool: "학군", sRatio: "전세가율", sAge: "연식", sSize: "단지규모",
    gradeTop: "우수", gradeGood: "양호", gradeMid: "보통", gradeLow: "주의",
    sComment: "역세권 {w}, 학군 {sc}, 연식 {ag}, 단지 규모 {sz}, 전세가율 {jr}%를 반영했습니다. 점수는 시세·호가·정책 변수를 반영하지 않는 참고 지표입니다.",
    /* 모드 A — 링크 */
    aLinkT: "입력한 주소로 바로 확인하기",
    lkTrade: "국토부 실거래가 공개시스템", lkTradeS: "아파트·연립·단독 실거래 신고가를 계약일 기준으로 조회",
    lkMap: "카카오맵 · 지적편집도", lkMapS: "필지 경계·용도지역·도로 접면을 지도에서 확인",
    lkEum: "토지이음", lkEumS: "용도지역·규제·토지이용계획확인서 열람",
    lkIros: "인터넷등기소", lkIrosS: "등기부등본 열람 · 근저당·가압류 확인",
    lkWetax: "위택스", lkWetaxS: "취득세·재산세 모의계산과 신고",
    /* 모드 B — 입력 */
    bVerdictK: "토지 매수 진단",
    bTitle: "{addr} · 토지 매수 판단",
    bSafe: "현재 입력 기준으로 중대한 위험 신호가 잡히지 않았습니다. 그래도 계약 전 등기부·토지이용계획·현장 답사는 필수입니다.",
    bCaution: "주의 신호가 {n}건 잡혔습니다. 계약 전에 아래 항목을 하나씩 확인하고, 확인되지 않으면 계약금을 걸지 마세요.",
    bDanger: "🚨 구매 보류 · 계약 절대 주의 — 고위험 신호가 {n}건입니다. 맹지·지분 쪼개기·과도한 웃돈은 회수가 어렵습니다.",
    bLandlock: "🚨 맹지 판정 — 도로에 접하지 않아 건축허가가 나오지 않습니다",
    bLandlockBody: "건축법 제44조는 대지가 4m 이상 도로에 접할 것을 요구합니다. 접도 요건을 채우지 못하면 건축허가·개발행위허가가 사실상 불가능하고, 건축물대장·등기상 도로가 아니면 통행권도 보장되지 않습니다.",
    bShareWarn: "🚨 공유지분(지분 쪼개기) — 단독 소유로 바꾸려면 소송이 필요할 수 있습니다",
    bShareBody: "공유지분은 다른 지분권자의 동의 없이 분할·처분이 어렵고, 협의가 깨지면 민법 제268조 공유물분할청구 소송으로 가게 됩니다. 경매로 넘어가면 감정가 아래로 떨어지기 쉽습니다.",
    /* 모드 B — 위험도 */
    rTitle: "기획부동산 위험도",
    rScoreSub: "{s}점 / 100 · {g}",
    gSafe: "안전", gCaution: "주의", gDanger: "위험",
    rWhy: "판정 사유",
    rWhyRoadNone: "도로 미접면(맹지): 건축허가 불가, 통행권 미보장",
    rWhyRoadHyun: "현황도로만 존재: 건축법상 도로가 아니어서 사용승낙서·지역권이 필요할 수 있음",
    rWhyShare: "공유지분 매입: 공유물분할 소송·지분 경매 위험, 환금성 저하",
    rWhyZone: "용도지역 {z}: 개발행위에 별도 허가·전용 절차가 필요하고, 사실상 개발이 막힌 구역도 있음",
    rWhyJimok: "지목 {j}: 형질변경·전용허가 없이는 건축·임대 활용이 어려움",
    rWhyGap: "공시지가 대비 {x}배({p}%): 시세보다 크게 높은 제시가",
    rWhyFlag: "{n}",
    rOkRoad: "도로 접면 요건(4m 이상)을 갖춘 것으로 입력되었습니다.",
    rOkShare: "단독 소유 필지로 입력되었습니다.",
    rOkGap: "공시지가 대비 배수가 {x}배로 과도하지 않습니다.",
    /* 모드 B — 가격 비교 */
    pHead: "가격 3종 비교 — 공시지가 · 실거래 · 경매 vs 제시가",
    pCap: "모든 단가는 원/㎡ 기준이며 괄호 안은 원/평 환산값입니다. 1평 = 3.3058㎡.",
    pGong: "개별공시지가", pMarket: "인근 실거래 시세", pAuction: "법원 경매 낙찰가", pOffer: "매도인(기획부동산) 제시가",
    pFair: "보정 적정단가", pUpper: "매수 최대 상한선",
    pPerPyeong: "원/평", pTotal: "필지 총액",
    pGongEst: "공시지가 × {f}배로 추정",
    pAuctionEst: "시세 × 낙찰가율 {r}%로 추정",
    pBarNote: "막대 길이는 입력한 값 중 가장 큰 금액을 100으로 둔 상대값입니다.",
    /* 모드 B — 적정단가 */
    fTitle: "현재 매수 적정단가",
    fCap: "공시지가·실거래·낙찰가를 가중하고, 도로 접면·지분·용도지역 보정 계수를 곱해 계산했습니다. 감정평가가 아니므로 참고 범위로만 쓰세요.",
    fCons: "보수적 매수가", fConsSub: "경매 낙찰가와 공시지가 × 1.2 중 낮은 값",
    fFair2: "적정 매수단가", fFairSub: "공시지가·실거래·낙찰가 가중 후 보정",
    fUpper2: "매수 최대 상한선", fUpperSub: "위험 등급에 따라 상한을 낮춤",
    fDev: "제시가 대비", fDevSub: "제시가 ÷ 적정단가 − 1",
    fOver: "고평가", fUnder: "저평가", fProper: "적정",
    fvOver: "현재 제시가는 적정단가 대비 {p}% 고평가 — 매수 비추천",
    fvOverBody: "제시가 {o}는 매수 상한선 {u}를 넘습니다. 이 가격으로 사면 맹지·지분·규제 위험을 웃돈으로 떠안는 셈입니다.",
    fvProper: "제시가 {o}는 적정 범위({c} ~ {u}) 안에 있습니다",
    fvProperBody: "가격만 보면 과하지 않습니다. 다만 가격이 맞다는 것과 살 수 있다는 것은 다릅니다. 등기부·토지이용계획·현장을 확인한 뒤 계약하세요.",
    fvUnder: "제시가 {o}는 보수적 매수가 {c}보다 낮습니다 — 가격은 매력적입니다",
    fvUnderBody: "지나치게 싼 토지는 맹지·지분·사도·분묘·유치권 같은 숨은 부담이 있을 수 있습니다. 싼 이유를 먼저 확인하세요.",
    fCorr: "적용한 보정 계수",
    fCorrT: "항목", fCorrV: "계수", fCorrWhy: "이유",
    corrRoad: "도로 접면", corrShare: "소유 형태", corrZone: "용도지역",
    corrWhyOk: "4m 이상 도로 접면 · 건축 가능", corrWhyHyun: "현황도로만 · 사용승낙서·지역권 필요", corrWhyNone: "맹지 · 건축 불가",
    corrWhySole: "단독 소유 · 처분 자유", corrWhyShare: "공유지분 · 분할 소송 위험",
    corrAll: "합산 계수", corrAllNote: "세 계수를 모두 곱해 적정단가에 적용합니다.",
    /* 모드 B — 국토종합계획 */
    nTitle: "제5차 국토종합계획(2020~2040)과 이 필지",
    nCap: "국가는 20년 단위로 국토의 방향을 정하지만, 개별 필지의 개발 가능성은 도시·군기본계획과 용도지역, 개별 법령 허가로 결정됩니다. 계획에 이름이 있다는 것만으로 이 땅이 개발되는 것은 아닙니다.",
    nCmpTitle: "이 필지와 계획의 대조",
    nMatchYes: "권역 계획의 방향과 이 필지의 용도지역이 크게 어긋나지 않습니다. 다만 실제 개발은 도시·군관리계획과 인허가로 결정됩니다.",
    nMatchNo: "{zone}은(는) 계획상 개발 유보·보전 성격이 강한 구역입니다. 권역 개발계획을 근거로 ‘곧 개발된다’고 말한다면 그 근거를 문서로 요구하세요.",
    nMatchAsk: "‘{claim}’ 같은 구두 설명은 계획 문서에 근거가 없을 수 있습니다. 국토부 고시·지자체 고시 원문을 확인하세요.",
    nLinkNote: "아래 공식 사이트에서 권역 계획 원문과 이 필지의 용도지역·규제를 직접 확인하세요.",
    /* 링크(토지) */
    lkMolit: "국토교통부 국토종합계획", lkMolitS: "제5차 국토종합계획(2020~2040) 원문·권역별 발전 방향",
    lkNgii: "국토정보플랫폼", lkNgiiS: "연속지적도·지적편집도로 필지 모양과 도로 접면 확인",
    lkCourt: "법원경매정보", lkCourtS: "인근 필지 낙찰가·낙찰가율·유찰 이력 확인",
    lkForest: "산림청", lkForestS: "산지 구분(보전·준보전)과 산지전용 절차 확인",
    /* 공통 툴바 */
    tbPrint: "A4 PDF 리포트", tbCopy: "결과 복사", tbReset: "초기화",
    tbNote: "브라우저 인쇄 창에서 ‘PDF로 저장’을 고르면 A4 리포트가 저장됩니다.",
    toastCopy: "결과를 복사했습니다.",
    toastReset: "입력과 결과를 초기화했습니다.",
    toastPrint: "인쇄 창을 열었습니다. ‘PDF로 저장’을 고르세요.",
    /* 인쇄 리포트 */
    pKicker: "BRIEF REAL ESTATE & LAND REPORT",
    pTitle: "부동산·토지 인사이트 리포트",
    pMode: "분석 모드", pModeA: "A · 주택·아파트 투자·매수 분석", pModeB: "B · 토지·기획부동산 사기 방어 진단",
    pAddr: "대상", pNoAddr: "(주소 미입력)", pPrinted: "출력일",
    pS1: "1. 판정 요약", pS2: "2. 취득 부대비용", pS3: "3. 대출 한도·상환", pS4: "4. 주거비 비교",
    pS5: "5. 투자수익률", pS6: "6. 입지 점수", pS7: "7. 위험도 판정", pS8: "8. 가격 3종 비교",
    pS7A: "7. 입력 조건", pS9: "9. 매수 적정단가", pS10: "10. 국토종합계획 연계", pS11: "11. 입력 조건",
    pFoot: "이 리포트는 입력한 값으로 계산한 참고 자료이며 감정평가·법률·세무 자문이 아닙니다. 계약 전 등기부등본·토지이용계획확인서·현장 답사로 확인하세요. © INSIGHT BRIEF · insightbriefnews.com",
    pWarnHead: "확인 사항",
    /* 예시·프리셋 */
    presetNote: "프리셋은 계산 방법을 보여 주기 위한 가상의 예시 수치입니다. 실제 시세가 아닙니다.",
    /* 모드 B 입력 라벨(결과 안) */
    bInputArea: "필지 면적", bInputOffer: "제시가 총액",
    /* 표 머리 */
    hItem: "항목", hAmt: "금액(만원)", hNote: "비고",
    /* 기획부동산 10대 레드플래그 */
    flag_spec: "‘곧 개발제한 해제·신도시 편입·GTX 수혜’ 같은 구두 개발 호재",
    flag_split: "지분 쪼개기·공유지분 매입을 권유",
    flag_novisit: "현장 답사·지적도·사진 제공을 거부",
    flag_cash: "계약금 즉시·현금 요구, 법인이 아닌 개인 계좌",
    flag_registry: "등기부등본·토지이용계획확인서를 주지 않음",
    flag_agent: "소유자와 무관한 판매 대리인·법인과 계약",
    flag_urgent: "‘한정 수량·오늘 마감’ 식의 시간 압박",
    flag_permit: "토지거래허가·개발행위허가 필요성을 알리지 않음",
    flag_refund: "계약금 환불 불가·과도한 위약금 조건",
    flag_tax: "양도세·취득세 부담을 매수자에게 떠넘기거나 미고지",
    /* 기타 */
    reNo: "—"
  },

  en: {
    noAddr: "No address entered",
    auto: "auto",
    won: "KRW", pyeong: "pyeong", sqm: "m²",
    uMan: "10k KRW", uYear: "yr", uMonth: "mo", uTimes: "×",
    aVerdictK: "Purchase check",
    aVTitleBuy: "{addr} · purchase summary",
    aVBuyOk: "Equity covers the acquisition costs and the purchase fits inside the estimated loan limit.",
    aVBuyShort: "Even at the full loan limit you are short by {gap}. Raise equity or revisit price and the number of homes owned.",
    aVJeonseHigh: "The deposit-to-price ratio is {r}%. A 5% fall in jeonse widens the gap by {d} and raises reversal risk.",
    aVJeonseLow: "A {r}% ratio means a large gap investment. Check rental demand and rates together.",
    aVJeonseMid: "A {r}% ratio is ordinary for this area.",
    aVScoreHigh: "Location score {s} is in the upper band. The score reflects only the conditions you entered.",
    aVScoreLow: "Location score {s} is weak. Re-check transit, schools and building age.",
    kJeonseRate: "Deposit ratio", kJeonseRateSub: "jeonse ÷ price",
    kGap: "Gap investment cash", kGapSub: "price − jeonse + costs",
    kLoan: "Estimated loan limit", kLoanSub: "lower of LTV and DSR",
    kMonth: "Monthly payment", kMonthSub: "annuity · {y} yr",
    kNeed: "Total cash needed", kNeedSub: "price + acquisition costs",
    kShort: "Equity shortfall", kShortSub: "need − equity − loan limit",
    kRent: "Gross rental yield", kRentSub: "rent × 12 ÷ price",
    kScore: "Location & outlook", kScoreSub: "out of 100",
    t1Head: "Acquisition costs and total cash needed",
    t1Cap: "The acquisition tax rate is a reference value derived from price and number of homes. Surcharges, adjustment zones and reliefs change it — confirm with your local tax office.",
    rPrice: "Purchase price", rJeonse: "Jeonse deposit", rRent: "Monthly rent", rAcq: "Acquisition tax", rEdu: "Local education tax", rBroker: "Brokerage fee", rReg: "Registration & legal", rCostSum: "Total acquisition costs",
    rNeed: "Total cash needed", rEquity: "Equity", rLoanUse: "Loan drawn", rRemain: "Cash left (buffer)",
    rShortRow: "Shortfall",
    rAcqNote: "rate {r}% applied",
    t2Head: "Loan limit and repayment",
    t2Cap: "LTV, DSR and the stress add-on differ by lender, region and date. Overwrite the values on the screen.",
    rLtvCap: "LTV limit", rDsrCap: "DSR limit", rCapLimit: "Lender cap", rLoanFinal: "Loan limit applied",
    rBind: "Binding constraint",
    rEqMonth: "Annuity monthly payment", rEqFirst: "Annuity first payment", rEqTotal: "Annuity total interest",
    rPrMonth: "Equal-principal first payment", rPrAvg: "Equal-principal average", rPrTotal: "Equal-principal total interest",
    rRateApplied: "Rate applied (incl. stress)",
    bindLtv: "LTV", bindDsr: "DSR", bindCap: "Lender cap", bindNone: "—",
    t3Head: "Buy vs jeonse vs monthly rent — 2, 5 and 10 years",
    t3Cap: "This is the real housing cost: money that disappears minus what stays as an asset. Lower is better. Growth and opportunity-cost rates are assumptions.",
    cMove: "Buy", cJeonse: "Jeonse", cMonthly: "Monthly rent",
    cSpan: "Period", cCost: "Total cost", cAsset: "Kept as asset", cReal: "Real housing cost", cWin: "Better",
    cCostBuy: "costs + interest + holding tax + opportunity cost",
    t4Head: "Investment return",
    t4Cap: "With no rent the rental yield is 0%. Enter a growth rate to see return on equity including capital gains.",
    rYield: "Rental yield (on price)", rGapYield: "Gap investment yield (on cash)", rRoe: "Return on equity (annual)", rGain: "Annual capital gain (assumed)",
    sTitle: "Location, transit and outlook score",
    sTitleSub: "{s} / 100 · {g}",
    sStation: "Transit", sSchool: "Schools", sRatio: "Deposit ratio", sAge: "Building age", sSize: "Complex size",
    gradeTop: "Strong", gradeGood: "Good", gradeMid: "Fair", gradeLow: "Weak",
    sComment: "Transit {w}, schools {sc}, age {ag}, complex {sz} and deposit ratio {jr}% are reflected. Prices, listings and policy are not, so treat it as a guide.",
    aLinkT: "Check the address on official sites",
    lkTrade: "MOLIT real transaction prices", lkTradeS: "Reported apartment and house prices by contract date",
    lkMap: "Kakao Map · cadastral layer", lkMapS: "Parcel boundaries, zoning and road frontage on a map",
    lkEum: "Eum (Land Information)", lkEumS: "Zoning, restrictions and the land-use plan certificate",
    lkIros: "Supreme Court registry", lkIrosS: "Registry copy — mortgages and seizures",
    lkWetax: "WeTax", lkWetaxS: "Acquisition and property tax simulation",
    bVerdictK: "Land purchase check",
    bTitle: "{addr} · land purchase view",
    bSafe: "No major warning sign appeared with what you entered. A registry copy, land-use plan and site visit are still mandatory before signing.",
    bCaution: "{n} caution signals were found. Check each item below; do not pay a deposit until they are cleared.",
    bDanger: "🚨 Hold the purchase · contract at your peril — {n} high-risk signals. Landlocked parcels, split shares and heavy premiums are hard to recover.",
    bLandlock: "🚨 Landlocked — no road frontage, so no building permit",
    bLandlockBody: "Article 44 of the Building Act requires a site to touch a road of 4 m or more. Without it, a building permit or development permit is practically impossible, and a path that is not a road on the cadastre or registry gives no right of way.",
    bShareWarn: "🚨 Co-owned share (split sale) — becoming sole owner may need a lawsuit",
    bShareBody: "A share cannot be split or sold without the other owners, and if talks fail it ends in a partition suit under Article 268 of the Civil Act. Forced auction usually clears below appraisal value.",
    rTitle: "Speculative-sale risk",
    rScoreSub: "{s} / 100 · {g}",
    gSafe: "Low", gCaution: "Caution", gDanger: "High",
    rWhy: "Why this verdict",
    rWhyRoadNone: "No road frontage (landlocked): no building permit, no right of way",
    rWhyRoadHyun: "Only an existing track: not a road under the Building Act, so a neighbour's consent or an easement may be required",
    rWhyShare: "Buying a co-owned share: partition suit and share auction risk, poor liquidity",
    rWhyZone: "Zoning {z}: separate permits or conversion are required, and some zones are effectively frozen",
    rWhyJimok: "Land category {j}: building or leasing is difficult without a conversion permit",
    rWhyGap: "{x}× the official land price ({p}%): far above market",
    rWhyFlag: "{n}",
    rOkRoad: "Road frontage of 4 m or more is recorded.",
    rOkShare: "Recorded as a sole-ownership parcel.",
    rOkGap: "The multiple over the official price ({x}×) is not excessive.",
    pHead: "Three price references — official price · market · auction vs asking",
    pCap: "All unit prices are per m²; the figure in brackets is per pyeong (1 pyeong = 3.3058 m²).",
    pGong: "Official land price", pMarket: "Recent market price", pAuction: "Court auction price", pOffer: "Seller's asking price",
    pFair: "Adjusted fair price", pUpper: "Maximum bid",
    pPerPyeong: "KRW/pyeong", pTotal: "Parcel total",
    pGongEst: "estimated at {f}× the official price",
    pAuctionEst: "estimated at {r}% of market",
    pBarNote: "Bar length is relative to the largest amount entered (100).",
    fTitle: "Fair price to pay now",
    fCap: "Official, market and auction prices are weighted, then adjusted for road frontage, ownership share and zoning. This is not an appraisal — use it as a range.",
    fCons: "Conservative price", fConsSub: "lower of auction price and 1.2× official",
    fFair2: "Fair price", fFairSub: "weighted, then adjusted",
    fUpper2: "Maximum bid", fUpperSub: "lowered when risk is high",
    fDev: "Versus asking", fDevSub: "asking ÷ fair − 1",
    fOver: "Overpriced", fUnder: "Below fair", fProper: "Fair",
    fvOver: "The asking price is {p}% above the fair price — do not buy",
    fvOverBody: "The asking price {o} exceeds the maximum bid {u}. At this price you are paying a premium for road, share and zoning risk.",
    fvProper: "The asking price {o} sits inside the fair range ({c} – {u})",
    fvProperBody: "On price alone it is not excessive. But a fair price is not the same as a safe purchase. Check the registry, land-use plan and site first.",
    fvUnder: "The asking price {o} is below the conservative price {c} — attractive",
    fvUnderBody: "Land that cheap often hides a landlocked parcel, split share, private path, grave or lien. Find out why it is cheap.",
    fCorr: "Adjustment factors",
    fCorrT: "Item", fCorrV: "Factor", fCorrWhy: "Reason",
    corrRoad: "Road frontage", corrShare: "Ownership", corrZone: "Zoning",
    corrWhyOk: "4 m road frontage · buildable", corrWhyHyun: "Existing track only · consent or easement needed", corrWhyNone: "Landlocked · no building",
    corrWhySole: "Sole ownership · free to sell", corrWhyShare: "Co-owned share · partition risk",
    corrAll: "Combined factor", corrAllNote: "All three factors are multiplied into the fair price.",
    nTitle: "5th National Territorial Plan (2020–2040) and this parcel",
    nCap: "The state sets a 20-year direction, but what a single parcel can do is decided by the city master plan, its zoning and individual permits. A name in a plan does not develop the land.",
    nCmpTitle: "Parcel versus plan",
    nMatchYes: "The regional direction and this parcel's zoning do not conflict badly. Actual development still depends on the city management plan and permits.",
    nMatchNo: "{zone} is a zone kept for conservation or deferred development. If someone says the parcel will 'soon be developed' citing the regional plan, ask for that document.",
    nMatchAsk: "A verbal claim like ‘{claim}’ may have no basis in any plan document. Check the MOLIT or municipal gazette.",
    nLinkNote: "Read the plan and check this parcel's zoning and restrictions on the official sites below.",
    lkMolit: "MOLIT National Territorial Plan", lkMolitS: "5th plan (2020–2040) text and regional directions",
    lkNgii: "Korea National Geographic Information Institute", lkNgiiS: "Cadastral map to see parcel shape and road frontage",
    lkCourt: "Court auction information", lkCourtS: "Nearby winning bids, bid rates and failed auctions",
    lkForest: "Korea Forest Service", lkForestS: "Forest classification and conversion procedure",
    tbPrint: "A4 PDF report", tbCopy: "Copy result", tbReset: "Reset",
    tbNote: "Choose ‘Save as PDF’ in the browser print dialog to keep the A4 report.",
    toastCopy: "Result copied.",
    toastReset: "Inputs and results reset.",
    toastPrint: "Print dialog opened. Choose ‘Save as PDF’.",
    pKicker: "BRIEF REAL ESTATE & LAND REPORT",
    pTitle: "Real estate & land insight report",
    pMode: "Mode", pModeA: "A · Home and apartment purchase analysis", pModeB: "B · Land and speculative-sale defence",
    pAddr: "Subject", pNoAddr: "(no address)", pPrinted: "Printed",
    pS1: "1. Verdict", pS2: "2. Acquisition costs", pS3: "3. Loan and repayment", pS4: "4. Housing cost",
    pS5: "5. Investment return", pS6: "6. Location score", pS7: "7. Risk verdict", pS8: "8. Three price references",
    pS7A: "7. Inputs", pS9: "9. Fair price", pS10: "10. National plan check", pS11: "11. Inputs",
    pFoot: "This report is a reference calculated from the values you entered. It is not an appraisal or legal or tax advice. Verify with the registry, the land-use plan certificate and a site visit before signing. © INSIGHT BRIEF · insightbriefnews.com",
    pWarnHead: "Checks",
    presetNote: "Presets are illustrative numbers for showing how the calculation works — not real market prices.",
    bInputArea: "Parcel area", bInputOffer: "Asking price total",
    hItem: "Item", hAmt: "Amount (10k KRW)", hNote: "Note",
    flag_spec: "Verbal upside: ‘restriction will lift’, ‘new town’, ‘GTX benefit’",
    flag_split: "Pushed to buy a split share or co-owned share",
    flag_novisit: "Site visit, cadastral map or photos refused",
    flag_cash: "Deposit demanded at once in cash to a personal account",
    flag_registry: "Registry copy or land-use plan certificate not provided",
    flag_agent: "Contract signed with an agent or company unrelated to the owner",
    flag_urgent: "‘Limited plots, closes today’ time pressure",
    flag_permit: "Land transaction or development permit requirement not disclosed",
    flag_refund: "Deposit non-refundable, excessive penalty clause",
    flag_tax: "Transfer or acquisition tax pushed onto the buyer, undisclosed",
    reNo: "—"
  },

  zh: {
    noAddr: "未填写地址",
    auto: "自动",
    won: "韩元", pyeong: "坪", sqm: "㎡",
    uMan: "万韩元", uYear: "年", uMonth: "月", uTimes: "倍",
    aVerdictK: "购房判断",
    aVTitleBuy: "{addr} · 购房判断摘要",
    aVBuyOk: "自有资金足以覆盖取得税费，且在估算贷款额度内可以成交。",
    aVBuyShort: "即使贷满上限仍缺 {gap}。请提高自有资金，或重新考虑价格与住房套数。",
    aVJeonseHigh: "全租比率高达 {r}%。全租价下跌 5%，缺口就扩大 {d}，并出现押金返还压力。",
    aVJeonseLow: "全租比率 {r}% 属于缺口投资负担较大的区间。请同时看月租需求与利率。",
    aVJeonseMid: "全租比率 {r}% 在该区域属于常见水平。",
    aVScoreHigh: "区位得分 {s}，处于较高区间。得分只反映你填写的条件。",
    aVScoreLow: "区位得分 {s} 偏弱。请重新确认地铁、学区与楼龄。",
    kJeonseRate: "全租比率", kJeonseRateSub: "全租价 ÷ 房价",
    kGap: "缺口投资需资金", kGapSub: "房价 − 全租价 + 税费",
    kLoan: "估算贷款额度", kLoanSub: "LTV 与 DSR 取小",
    kMonth: "月供", kMonthSub: "等额本息 · {y} 年",
    kNeed: "购房总需资金", kNeedSub: "房价 + 取得税费",
    kShort: "自有资金缺口", kShortSub: "总需资金 − 自有资金 − 贷款额度",
    kRent: "租金收益率", kRentSub: "月租 × 12 ÷ 房价",
    kScore: "区位·前景", kScoreSub: "满分 100",
    t1Head: "取得税费与总需资金",
    t1Cap: "取得税率按房价与住房套数自动推算，仅供参考。多套房加成、调控地区、减免政策都会改变税率，请以地方税务部门为准。",
    rPrice: "房价", rJeonse: "全租价", rRent: "月租", rAcq: "取得税", rEdu: "地方教育税", rBroker: "中介费", rReg: "登记·法务费", rCostSum: "税费合计",
    rNeed: "购房总需资金", rEquity: "自有资金", rLoanUse: "实际贷款", rRemain: "剩余现金(备用)",
    rShortRow: "缺口",
    rAcqNote: "适用税率 {r}%",
    t2Head: "贷款额度与还款",
    t2Cap: "LTV、DSR 与压力加码因银行、地区、时点而异。请直接修改画面中的数值。",
    rLtvCap: "LTV 额度", rDsrCap: "DSR 额度", rCapLimit: "机构总额度", rLoanFinal: "适用贷款额度",
    rBind: "决定额度的条件",
    rEqMonth: "等额本息月供", rEqFirst: "等额本息首月", rEqTotal: "等额本息总利息",
    rPrMonth: "等额本金首月", rPrAvg: "等额本金平均月供", rPrTotal: "等额本金总利息",
    rRateApplied: "适用利率(含压力)",
    bindLtv: "LTV", bindDsr: "DSR", bindCap: "机构额度", bindNone: "—",
    t3Head: "买房 vs 全租 vs 月租 — 2 年·5 年·10 年总居住成本",
    t3Cap: "这是“消失的钱”减去“留下的资产”后的实际居住成本，越低越有利。涨幅与机会成本利率为假设值。",
    cMove: "买房", cJeonse: "全租", cMonthly: "月租",
    cSpan: "期间", cCost: "总成本", cAsset: "留下的资产", cReal: "实际居住成本", cWin: "较优",
    cCostBuy: "税费+利息+持有税+机会成本",
    t4Head: "投资收益率",
    t4Cap: "月租为 0 时租金收益率为 0%。填入涨幅后可算出含资本利得的自有资金收益率(ROE)。",
    rYield: "租金收益率(按房价)", rGapYield: "缺口投资收益率(按投入资金)", rRoe: "自有资金收益率(年)", rGain: "年资本利得(假设)",
    sTitle: "区位·交通·前景得分",
    sTitleSub: "{s} / 100 · {g}",
    sStation: "地铁", sSchool: "学区", sRatio: "全租比率", sAge: "楼龄", sSize: "小区规模",
    gradeTop: "优秀", gradeGood: "良好", gradeMid: "一般", gradeLow: "注意",
    sComment: "已计入地铁 {w}、学区 {sc}、楼龄 {ag}、小区规模 {sz}、全租比率 {jr}%。价格、挂牌与政策未计入，仅供参考。",
    aLinkT: "用该地址在官方站点核实",
    lkTrade: "国土部实际交易价系统", lkTradeS: "按合同日查询公寓·联排·单独住宅申报成交价",
    lkMap: "Kakao 地图 · 地籍图层", lkMapS: "在地图上查看地块界线、用途地区与临街情况",
    lkEum: "土地eum", lkEumS: "用途地区·限制与土地利用计划确认书",
    lkIros: "法院登记所", lkIrosS: "登记簿副本 · 抵押权与查封",
    lkWetax: "WeTax", lkWetaxS: "取得税·财产税试算与申报",
    bVerdictK: "土地买入判断",
    bTitle: "{addr} · 土地买入判断",
    bSafe: "按当前输入未发现重大风险信号。签约前仍须查阅登记簿、土地利用计划并实地查看。",
    bCaution: "发现 {n} 项注意信号。签约前请逐项核实，未确认前不要支付定金。",
    bDanger: "🚨 暂缓购买 · 签约极度谨慎 — 发现 {n} 项高风险信号。袋地、份额拆分与过高溢价很难收回。",
    bLandlock: "🚨 判定为袋地 — 不临道路，无法取得建筑许可",
    bLandlockBody: "《建筑法》第44条要求用地临 4 米以上道路。不满足临路条件时，建筑许可与开发行为许可实际上无法取得；若地籍或登记上不是道路，通行权也无保障。",
    bShareWarn: "🚨 共有份额(拆分销售) — 想变成单独所有可能需要诉讼",
    bShareBody: "共有份额未经其他共有人同意难以分割或处分，协商破裂就会走到《民法》第268条共有物分割诉讼。进入拍卖往往低于评估价成交。",
    rTitle: "投机销售风险度",
    rScoreSub: "{s} / 100 · {g}",
    gSafe: "安全", gCaution: "注意", gDanger: "危险",
    rWhy: "判定理由",
    rWhyRoadNone: "不临道路(袋地)：无法取得建筑许可，通行权无保障",
    rWhyRoadHyun: "仅有现状小路：不属于建筑法上的道路，可能需要邻地承诺书或地役权",
    rWhyShare: "买入共有份额：共有物分割诉讼与份额拍卖风险，流动性差",
    rWhyZone: "用途地区 {z}：需要另行许可或转用，部分区域实际上禁止开发",
    rWhyJimok: "地目 {j}：未办理地目变更或转用许可，难以建筑或出租",
    rWhyGap: "达公示地价的 {x} 倍({p}%)：报价远高于市价",
    rWhyFlag: "{n}",
    rOkRoad: "已记录为临 4 米以上道路。",
    rOkShare: "已记录为单独所有地块。",
    rOkGap: "相对公示地价的倍数({x} 倍)并不过高。",
    pHead: "三种价格比较 — 公示地价 · 实际交易 · 拍卖 vs 报价",
    pCap: "所有单价均为每平方米，括号内为每坪换算值(1 坪 = 3.3058 ㎡)。",
    pGong: "个别公示地价", pMarket: "邻近实际交易市价", pAuction: "法院拍卖成交价", pOffer: "卖方(投机销售)报价",
    pFair: "修正合理单价", pUpper: "买入上限",
    pPerPyeong: "韩元/坪", pTotal: "地块总额",
    pGongEst: "按公示地价 {f} 倍估算",
    pAuctionEst: "按市价 {r}% 估算",
    pBarNote: "条形长度以所填金额中的最大值为 100 的相对值。",
    fTitle: "当前买入合理单价",
    fCap: "将公示地价、实际交易与成交价加权后，再乘以临街·份额·用途地区修正系数。这不是评估价，请作为区间参考。",
    fCons: "保守买入价", fConsSub: "拍卖成交价与公示地价×1.2 中较低者",
    fFair2: "合理买入单价", fFairSub: "加权后修正",
    fUpper2: "买入上限", fUpperSub: "风险越高上限越低",
    fDev: "相对报价", fDevSub: "报价 ÷ 合理价 − 1",
    fOver: "高估", fUnder: "低估", fProper: "合理",
    fvOver: "当前报价比合理单价高 {p}% — 不建议买入",
    fvOverBody: "报价 {o} 已超过买入上限 {u}。以这个价格买入，等于用溢价承担临街、份额与管制风险。",
    fvProper: "报价 {o} 位于合理区间({c} – {u})之内",
    fvProperBody: "仅看价格并不过分。但价格合理不等于可以放心买入。请先核实登记簿、土地利用计划与现场。",
    fvUnder: "报价 {o} 低于保守买入价 {c} — 价格有吸引力",
    fvUnderBody: "过便宜的土地常隐藏袋地、份额、私道、坟墓或留置权等负担。请先弄清便宜的原因。",
    fCorr: "适用的修正系数",
    fCorrT: "项目", fCorrV: "系数", fCorrWhy: "理由",
    corrRoad: "临街", corrShare: "所有形态", corrZone: "用途地区",
    corrWhyOk: "临 4 米以上道路 · 可建筑", corrWhyHyun: "仅有现状小路 · 需承诺书或地役权", corrWhyNone: "袋地 · 不可建筑",
    corrWhySole: "单独所有 · 可自由处分", corrWhyShare: "共有份额 · 分割诉讼风险",
    corrAll: "合计系数", corrAllNote: "三个系数相乘后应用到合理单价。",
    nTitle: "第5次国土综合计划(2020~2040)与本宗地",
    nCap: "国家以 20 年为单位确定国土方向，但单宗地能否开发，取决于城市总体规划、用途地区与个别法令许可。计划里出现名字，并不等于这块地会被开发。",
    nCmpTitle: "本宗地与计划对照",
    nMatchYes: "区域计划方向与本宗地用途地区并无严重冲突。实际开发仍由城市管理计划与许可决定。",
    nMatchNo: "{zone} 属于以保全、开发保留为主的区域。若有人以区域开发计划为依据说‘很快会开发’，请要求出示该文件。",
    nMatchAsk: "像‘{claim}’这样的口头说明可能没有任何计划文件依据。请查阅国土部或地方政府的公告原文。",
    nLinkNote: "请在以下官方站点查阅计划原文，以及本宗地的用途地区与管制。",
    lkMolit: "国土交通部 国土综合计划", lkMolitS: "第5次计划(2020~2040)原文与区域发展方向",
    lkNgii: "国土信息平台", lkNgiiS: "连续地籍图查看地块形状与临街情况",
    lkCourt: "法院拍卖信息", lkCourtS: "邻近地块成交价、成交率与流拍记录",
    lkForest: "山林厅", lkForestS: "山地分类(保全·准保全)与转用程序",
    tbPrint: "A4 PDF 报告", tbCopy: "复制结果", tbReset: "重置",
    tbNote: "在浏览器打印窗口选择“另存为 PDF”，即可保存 A4 报告。",
    toastCopy: "已复制结果。",
    toastReset: "已重置输入与结果。",
    toastPrint: "已打开打印窗口，请选择“另存为 PDF”。",
    pKicker: "BRIEF REAL ESTATE & LAND REPORT",
    pTitle: "房地产·土地洞察报告",
    pMode: "分析模式", pModeA: "A · 住宅·公寓投资与买入分析", pModeB: "B · 土地与投机销售防御诊断",
    pAddr: "对象", pNoAddr: "(未填写地址)", pPrinted: "输出日",
    pS1: "1. 判定摘要", pS2: "2. 取得税费", pS3: "3. 贷款与还款", pS4: "4. 居住成本比较",
    pS5: "5. 投资收益率", pS6: "6. 区位得分", pS7: "7. 风险判定", pS8: "8. 三种价格比较",
    pS7A: "7. 输入条件", pS9: "9. 合理买入价", pS10: "10. 国土计划对照", pS11: "11. 输入条件",
    pFoot: "本报告依据所填数值计算，仅供参考，不构成评估或法律、税务意见。签约前请以登记簿副本、土地利用计划确认书与现场查看核实。© INSIGHT BRIEF · insightbriefnews.com",
    pWarnHead: "确认事项",
    presetNote: "预设数值仅为演示计算方法的假设示例，不是真实市价。",
    bInputArea: "地块面积", bInputOffer: "报价总额",
    hItem: "项目", hAmt: "金额(万韩元)", hNote: "备注",
    flag_spec: "口头宣称‘即将解除开发限制·纳入新城市·GTX 受益’",
    flag_split: "劝诱购买份额拆分或共有份额",
    flag_novisit: "拒绝现场查看、地籍图或照片",
    flag_cash: "要求立即支付定金、现金交易，收款方为个人账户",
    flag_registry: "不提供登记簿副本或土地利用计划确认书",
    flag_agent: "与所有人无关的销售代理或公司与您签约",
    flag_urgent: "‘数量有限、今日截止’式的时间压力",
    flag_permit: "未告知土地交易许可、开发行为许可的必要性",
    flag_refund: "定金不予退还、违约金过高的条款",
    flag_tax: "将转让税、取得税负担转嫁给买方或不予告知",
    reNo: "—"
  },

  ja: {
    noAddr: "住所未入力",
    auto: "自動",
    won: "ウォン", pyeong: "坪", sqm: "㎡",
    uMan: "万ウォン", uYear: "年", uMonth: "月", uTimes: "倍",
    aVerdictK: "購入判断",
    aVTitleBuy: "{addr} · 購入判断の要約",
    aVBuyOk: "自己資金で取得諸費用まで賄え、試算した借入上限の範囲内で購入できます。",
    aVBuyShort: "借入上限まで使っても {gap} 不足します。自己資金を増やすか、価格と保有戸数を見直してください。",
    aVJeonseHigh: "チョンセ比率が {r}% と高い水準です。チョンセが5%下がるだけでギャップが {d} 広がり、保証金返還の圧力が生まれます。",
    aVJeonseLow: "チョンセ比率 {r}% はギャップ投資の負担が大きい水準です。賃貸需要と金利を併せて見てください。",
    aVJeonseMid: "チョンセ比率 {r}% はこの地域では標準的な水準です。",
    aVScoreHigh: "立地スコア {s} は上位帯です。入力した条件だけを反映しています。",
    aVScoreLow: "立地スコア {s} は弱めです。駅・学区・築年数を再確認してください。",
    kJeonseRate: "チョンセ比率", kJeonseRateSub: "チョンセ ÷ 売買価格",
    kGap: "ギャップ投資の必要資金", kGapSub: "価格 − チョンセ + 諸費用",
    kLoan: "推定借入上限", kLoanSub: "LTV と DSR の小さい方",
    kMonth: "毎月返済額", kMonthSub: "元利均等 · {y} 年",
    kNeed: "購入に必要な総資金", kNeedSub: "価格 + 取得諸費用",
    kShort: "自己資金の不足額", kShortSub: "必要総額 − 自己資金 − 借入上限",
    kRent: "賃貸利回り", kRentSub: "家賃 × 12 ÷ 価格",
    kScore: "立地・将来性", kScoreSub: "100点満点",
    t1Head: "取得諸費用と必要総資金",
    t1Cap: "取得税率は価格と保有戸数から自動試算した参考値です。重課・調整対象地域・減免で変わります。地方税務当局で確認してください。",
    rPrice: "売買価格", rJeonse: "チョンセ価格", rRent: "家賃", rAcq: "取得税", rEdu: "地方教育税", rBroker: "仲介手数料", rReg: "登記・法務費", rCostSum: "諸費用合計",
    rNeed: "購入に必要な総資金", rEquity: "自己資金", rLoanUse: "実行借入額", rRemain: "残る現金(予備費)",
    rShortRow: "不足額",
    rAcqNote: "税率 {r}% を適用",
    t2Head: "借入上限と返済",
    t2Cap: "LTV・DSR・ストレス加算は金融機関・地域・時点で異なります。画面の値を直接書き換えてください。",
    rLtvCap: "LTV 上限", rDsrCap: "DSR 上限", rCapLimit: "金融機関の総枠", rLoanFinal: "適用される借入上限",
    rBind: "上限を決めた条件",
    rEqMonth: "元利均等の毎月返済", rEqFirst: "元利均等の初回", rEqTotal: "元利均等の利息総額",
    rPrMonth: "元金均等の初回", rPrAvg: "元金均等の平均", rPrTotal: "元金均等の利息総額",
    rRateApplied: "適用金利(ストレス込み)",
    bindLtv: "LTV", bindDsr: "DSR", bindCap: "総枠", bindNone: "—",
    t3Head: "購入 vs チョンセ vs 月極 — 2年・5年・10年の総住居費",
    t3Cap: "消えるお金から資産として残る分を引いた実質住居費です。低いほど有利。上昇率と機会費用金利は仮定値です。",
    cMove: "購入", cJeonse: "チョンセ", cMonthly: "月極",
    cSpan: "期間", cCost: "総費用", cAsset: "資産として残る分", cReal: "実質住居費", cWin: "有利",
    cCostBuy: "諸費用＋利息＋保有税＋機会費用",
    t4Head: "投資利回り",
    t4Cap: "家賃が0なら賃貸利回りは0%です。上昇率を入れると含み益込みの自己資本利益率(ROE)が出ます。",
    rYield: "賃貸利回り(価格ベース)", rGapYield: "ギャップ投資利回り(投下資金ベース)", rRoe: "自己資本利益率(年)", rGain: "年間の含み益(仮定)",
    sTitle: "立地・交通・将来性スコア",
    sTitleSub: "{s} / 100 · {g}",
    sStation: "駅距離", sSchool: "学区", sRatio: "チョンセ比率", sAge: "築年数", sSize: "団地規模",
    gradeTop: "優秀", gradeGood: "良好", gradeMid: "標準", gradeLow: "注意",
    sComment: "駅 {w}、学区 {sc}、築年数 {ag}、団地規模 {sz}、チョンセ比率 {jr}% を反映しました。価格・売出・政策は含まない目安です。",
    aLinkT: "入力した住所を公式サイトで確認",
    lkTrade: "国土部 実取引価格システム", lkTradeS: "契約日基準でマンション・住宅の届出価格を照会",
    lkMap: "Kakao マップ · 地籍レイヤー", lkMapS: "地図で筆界・用途地域・接道状況を確認",
    lkEum: "土地eum", lkEumS: "用途地域・規制・土地利用計画確認書",
    lkIros: "裁判所登記所", lkIrosS: "登記簿謄本 · 抵当権・差押え",
    lkWetax: "WeTax", lkWetaxS: "取得税・財産税の試算と申告",
    bVerdictK: "土地購入判断",
    bTitle: "{addr} · 土地購入の判断",
    bSafe: "入力条件では重大な危険信号は出ていません。契約前の登記簿・土地利用計画・現地確認は必須です。",
    bCaution: "注意信号が {n} 件あります。契約前に一つずつ確認し、確認できるまで手付金を払わないでください。",
    bDanger: "🚨 購入保留 · 契約は厳禁 — 高リスク信号が {n} 件。袋地・持分分割・過大な上乗せは回収が困難です。",
    bLandlock: "🚨 袋地判定 — 道路に接しておらず建築許可が下りません",
    bLandlockBody: "建築法第44条は敷地が4m以上の道路に接することを求めます。接道要件を満たさないと建築許可・開発行為許可は事実上不可能で、地籍や登記上「道路」でない通路には通行権も保証されません。",
    bShareWarn: "🚨 共有持分(持分分割販売) — 単独所有にするには訴訟が必要な場合があります",
    bShareBody: "共有持分は他の持分権者の同意なしに分割・処分が難しく、協議が決裂すると民法第268条の共有物分割訴訟になります。競売では評価額を下回りがちです。",
    rTitle: "悪質分譲のリスク度",
    rScoreSub: "{s} / 100 · {g}",
    gSafe: "安全", gCaution: "注意", gDanger: "危険",
    rWhy: "判定理由",
    rWhyRoadNone: "接道なし(袋地)：建築許可不可、通行権なし",
    rWhyRoadHyun: "現況道路のみ：建築法上の道路ではなく、隣地承諾書や地役権が必要な場合",
    rWhyShare: "共有持分の購入：共有物分割訴訟・持分競売のリスク、換金性が低い",
    rWhyZone: "用途地域 {z}：別途許可や転用が必要で、実質的に開発が止まっている区域もある",
    rWhyJimok: "地目 {j}：地目変更・転用許可なしでは建築や賃貸が難しい",
    rWhyGap: "公示地価の {x} 倍({p}%)：相場より大幅に高い提示額",
    rWhyFlag: "{n}",
    rOkRoad: "4m以上の接道が入力されています。",
    rOkShare: "単独所有の筆として入力されています。",
    rOkGap: "公示地価に対する倍率({x} 倍)は過大ではありません。",
    pHead: "3つの価格比較 — 公示地価 · 実勢 · 競売 vs 提示額",
    pCap: "単価はすべて1㎡あたり、括弧内は1坪換算(1坪 = 3.3058㎡)です。",
    pGong: "個別公示地価", pMarket: "近隣の実勢価格", pAuction: "裁判所競売の落札価格", pOffer: "売主(悪質分譲)の提示額",
    pFair: "補正後の適正単価", pUpper: "購入上限",
    pPerPyeong: "ウォン/坪", pTotal: "筆の総額",
    pGongEst: "公示地価の {f} 倍で推定",
    pAuctionEst: "実勢の {r}% で推定",
    pBarNote: "バーの長さは入力額の最大値を100とした相対値です。",
    fTitle: "現在の適正購入単価",
    fCap: "公示地価・実勢・落札価格を加重し、接道・持分・用途地域の補正係数を掛けています。鑑定評価ではないため参考範囲としてお使いください。",
    fCons: "保守的な購入価格", fConsSub: "落札価格と公示地価×1.2 の低い方",
    fFair2: "適正購入単価", fFairSub: "加重後に補正",
    fUpper2: "購入上限", fUpperSub: "リスクが高いほど上限を下げる",
    fDev: "提示額との差", fDevSub: "提示額 ÷ 適正価格 − 1",
    fOver: "割高", fUnder: "割安", fProper: "適正",
    fvOver: "現在の提示額は適正単価より {p}% 割高 — 購入非推奨",
    fvOverBody: "提示額 {o} は購入上限 {u} を超えています。この価格で買うと、接道・持分・規制リスクを上乗せで引き受けることになります。",
    fvProper: "提示額 {o} は適正範囲({c} – {u})内です",
    fvProperBody: "価格だけ見れば過大ではありません。ただし価格が適正なことと安全に買えることは別です。登記簿・土地利用計画・現地を確認してから契約してください。",
    fvUnder: "提示額 {o} は保守的な購入価格 {c} を下回ります — 価格は魅力的です",
    fvUnderBody: "安すぎる土地には袋地・持分・私道・墓・留置権などの隠れた負担があることがあります。安い理由を先に確認してください。",
    fCorr: "適用した補正係数",
    fCorrT: "項目", fCorrV: "係数", fCorrWhy: "理由",
    corrRoad: "接道", corrShare: "所有形態", corrZone: "用途地域",
    corrWhyOk: "4m以上の接道 · 建築可", corrWhyHyun: "現況道路のみ · 承諾書・地役権が必要", corrWhyNone: "袋地 · 建築不可",
    corrWhySole: "単独所有 · 自由に処分可", corrWhyShare: "共有持分 · 分割訴訟リスク",
    corrAll: "合算係数", corrAllNote: "3つの係数をすべて掛けて適正単価に反映します。",
    nTitle: "第5次国土総合計画(2020~2040)とこの筆",
    nCap: "国は20年単位で国土の方向を決めますが、個々の筆の開発可否は都市・郡基本計画、用途地域、個別法令の許可で決まります。計画に名前があるからといって、この土地が開発されるわけではありません。",
    nCmpTitle: "この筆と計画の対照",
    nMatchYes: "圏域計画の方向とこの筆の用途地域は大きく矛盾しません。実際の開発は都市管理計画と許認可で決まります。",
    nMatchNo: "{zone} は保全・開発保留の性格が強い区域です。圏域計画を根拠に「すぐ開発される」と言われたら、その文書の提示を求めてください。",
    nMatchAsk: "「{claim}」のような口頭説明には計画文書の根拠がないことがあります。国土部や自治体の告示原文を確認してください。",
    nLinkNote: "下の公式サイトで計画原文と、この筆の用途地域・規制を直接確認してください。",
    lkMolit: "国土交通部 国土総合計画", lkMolitS: "第5次計画(2020~2040)原文と圏域別の方向",
    lkNgii: "国土情報プラットフォーム", lkNgiiS: "連続地籍図で筆の形と接道を確認",
    lkCourt: "裁判所競売情報", lkCourtS: "近隣の落札価格・落札率・不落の履歴",
    lkForest: "山林庁", lkForestS: "山地の区分(保全・準保全)と転用手続",
    tbPrint: "A4 PDF レポート", tbCopy: "結果をコピー", tbReset: "リセット",
    tbNote: "ブラウザの印刷画面で「PDF として保存」を選ぶと A4 レポートが保存されます。",
    toastCopy: "結果をコピーしました。",
    toastReset: "入力と結果をリセットしました。",
    toastPrint: "印刷画面を開きました。「PDF として保存」を選んでください。",
    pKicker: "BRIEF REAL ESTATE & LAND REPORT",
    pTitle: "不動産・土地インサイト レポート",
    pMode: "分析モード", pModeA: "A · 住宅・マンション投資と購入分析", pModeB: "B · 土地と悪質分譲の防御診断",
    pAddr: "対象", pNoAddr: "(住所未入力)", pPrinted: "出力日",
    pS1: "1. 判定要約", pS2: "2. 取得諸費用", pS3: "3. 借入上限と返済", pS4: "4. 住居費比較",
    pS5: "5. 投資利回り", pS6: "6. 立地スコア", pS7: "7. リスク判定", pS8: "8. 3つの価格比較",
    pS7A: "7. 入力条件", pS9: "9. 適正購入価格", pS10: "10. 国土計画との対照", pS11: "11. 入力条件",
    pFoot: "本レポートは入力値から計算した参考資料であり、鑑定評価・法律・税務の助言ではありません。契約前に登記簿謄本・土地利用計画確認書・現地確認で裏付けてください。© INSIGHT BRIEF · insightbriefnews.com",
    pWarnHead: "確認事項",
    presetNote: "プリセットは計算方法を示すための仮の数値で、実際の相場ではありません。",
    bInputArea: "筆の面積", bInputOffer: "提示額の総額",
    hItem: "項目", hAmt: "金額(万ウォン)", hNote: "備考",
    flag_spec: "「まもなく開発制限が解除」「新都市に編入」「GTX の恩恵」といった口頭の好材料",
    flag_split: "持分分割・共有持分の購入を勧める",
    flag_novisit: "現地案内・地籍図・写真の提供を拒む",
    flag_cash: "手付金の即時・現金要求、法人ではなく個人口座",
    flag_registry: "登記簿謄本・土地利用計画確認書を渡さない",
    flag_agent: "所有者と無関係な販売代理人・法人と契約させる",
    flag_urgent: "「残りわずか・本日締切」式の時間的圧力",
    flag_permit: "土地取引許可・開発行為許可の必要性を告げない",
    flag_refund: "手付金返還不可・過大な違約金条項",
    flag_tax: "譲渡税・取得税の負担を買主に転嫁、または未告知",
    reNo: "—"
  }
};

var S = STR[LANG] || STR.ko;
function t(key, vars) {
  var s = (S[key] != null ? S[key] : (STR.ko[key] != null ? STR.ko[key] : key));
  if (vars) {
    for (var k in vars) {
      if (Object.prototype.hasOwnProperty.call(vars, k)) {
        s = s.split("{" + k + "}").join(vars[k]);
      }
    }
  }
  return s;
}

/* ---------- 숫자·금액 서식 ---------- */
function $(id) { return document.getElementById(id); }
function num(id, dflt) {
  var el = $(id);
  if (!el) return dflt || 0;
  var v = parseFloat(String(el.value).replace(/,/g, ""));
  return isFinite(v) ? v : (dflt || 0);
}
function comma(n) {
  return Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}
function trimZero(s) { return s.replace(/\.0+$/, "").replace(/(\.\d)0$/, "$1"); }
/* 만원 단위 입력 → 언어별 금액 표기 */
function money(man) {
  var n = Math.round(man);
  var abs = Math.abs(n);
  if (LANG === "ko") {
    if (abs >= 10000) {
      var eok = Math.floor(abs / 10000), rest = abs % 10000;
      var s = comma(eok) + "억";
      if (rest) s += " " + comma(rest) + "만원";
      else s += "원";
      return (n < 0 ? "−" : "") + s;
    }
    return (n < 0 ? "−" : "") + comma(abs) + "만원";
  }
  var won = n * 10000;
  if (LANG === "zh") {
    if (Math.abs(won) >= 1e8) return trimZero((won / 1e8).toFixed(2)) + "亿韩元";
    return comma(won / 1e4) + "万韩元";
  }
  if (LANG === "ja") {
    if (Math.abs(won) >= 1e8) return trimZero((won / 1e8).toFixed(2)) + "億ウォン";
    return comma(won / 1e4) + "万ウォン";
  }
  if (Math.abs(won) >= 1e9) return "₩" + trimZero((won / 1e9).toFixed(2)) + "bn";
  if (Math.abs(won) >= 1e6) return "₩" + trimZero((won / 1e6).toFixed(1)) + "M";
  return "₩" + comma(won);
}
/* 원 단위(토지 단가) */
function wonSqm(v, perPyeong) {
  var unit = perPyeong
    ? (LANG === "ko" ? "원/평" : LANG === "zh" ? "韩元/坪" : LANG === "ja" ? "ウォン/坪" : "KRW/pyeong")
    : (LANG === "ko" ? "원/㎡" : LANG === "zh" ? "韩元/㎡" : LANG === "ja" ? "ウォン/㎡" : "KRW/m²");
  return comma(v) + " " + unit;
}
function pct(v, d) {
  if (!isFinite(v)) return "—";
  return (d == null ? 1 : d) === 0 ? comma(v) + "%" : v.toFixed(d == null ? 1 : d) + "%";
}
function signPct(v) {
  if (!isFinite(v)) return "—";
  return (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v).toFixed(1) + "%";
}
function esc(s) {
  return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

/* 입력 주소를 카카오맵 링크에 붙입니다 */
function syncAddrLinks(addr) {
  var links = document.querySelectorAll('a[data-addr-link="map"]');
  var q = (addr || "").trim();
  for (var i = 0; i < links.length; i++) {
    links[i].href = q ? "https://map.kakao.com/?q=" + encodeURIComponent(q) : "https://map.kakao.com/";
  }
}

/* ---------- 모드 A 계산 ---------- */
var PYEONG = 3.305785;

/* 취득세율(참고): 무주택·1주택 6억 이하 1% / 6~9억 누진 1~3% / 9억 초과 3%, 2주택 8%, 3주택 이상 12% */
function acqRate(priceMan, houses) {
  if (houses >= 2) return houses >= 3 ? 12 : 8;
  var p = priceMan; // 만원
  if (p <= 60000) return 1;
  if (p <= 90000) return 1 + (p - 60000) / 30000 * 2;
  return 3;
}
/* 중개보수 상한 요율(매매, 참고) */
function brokerRate(priceMan) {
  if (priceMan < 50000) return 0.6;
  if (priceMan < 90000) return 0.5;
  if (priceMan < 120000) return 0.4;
  if (priceMan < 150000) return 0.5;
  return 0.6;
}

function readA() {
  return {
    addr: ($("a-addr") && $("a-addr").value.trim()) || "",
    price: num("a-price"),
    jeonse: num("a-jeonse"),
    deposit: num("a-deposit"),
    rent: num("a-rent"),
    equity: num("a-equity"),
    income: num("a-income"),
    rate: num("a-rate"),
    years: num("a-years", 30),
    ltv: num("a-ltv", 70),
    dsr: num("a-dsr", 40),
    stress: num("a-stress"),
    cap: num("a-cap"),
    acqIn: num("a-acq"),
    brokerIn: num("a-broker"),
    regIn: num("a-reg"),
    walk: ($("a-walk") && $("a-walk").value) || "",
    school: ($("a-school") && $("a-school").value) || "mid",
    size: ($("a-size") && $("a-size").value) || "mid",
    age: ($("a-age") && $("a-age").value) || "mid",
    holdTax: num("a-holdtax", 0.15),
    growth: num("a-growth"),
    alt: num("a-alt", 3),
    move: num("a-move", 200)
  };
}

function calcA(s) {
  var c = {};
  c.price = s.price;
  c.jeonse = Math.min(s.jeonse, s.price);
  c.jeonseRate = s.price > 0 ? s.jeonse / s.price * 100 : 0;

  /* 부대비용 */
  var rateAuto = acqRate(s.price, num("a-houses"));
  c.acqRate = s.acqIn > 0 ? s.acqIn : rateAuto;
  c.acqRateAuto = rateAuto;
  c.acq = s.price * c.acqRate / 100;
  c.edu = c.acq * 0.1;
  c.brokerRate = s.brokerIn > 0 ? s.brokerIn : brokerRate(s.price);
  c.broker = s.price * c.brokerRate / 100 * 1.1; /* 부가세 포함 */
  c.reg = s.regIn > 0 ? s.regIn : (s.price * 0.0012 + 40);
  c.costs = c.acq + c.edu + c.broker + c.reg;
  c.need = s.price + c.costs;

  /* 갭투자 필요자금: 매매가 - 전세가 + 부대비용 */
  c.gap = Math.max(0, s.price - c.jeonse) + c.costs;

  /* 대출 한도 */
  c.ltvCap = s.price * s.ltv / 100;
  var i = (s.rate + s.stress) / 100 / 12;
  var n = Math.max(12, s.years * 12);
  var annual = s.income * s.dsr / 100;     /* 만원/년 */
  var monthCap = annual / 12;              /* 만원/월 */
  c.monthCap = monthCap;
  c.dsrCap = i > 0 ? monthCap * (1 - Math.pow(1 + i, -n)) / i : monthCap * n;
  var caps = [["ltv", c.ltvCap], ["dsr", c.dsrCap]];
  if (s.cap > 0) caps.push(["cap", s.cap]);
  caps.sort(function (a, b) { return a[1] - b[1]; });
  c.loanMax = Math.max(0, caps[0][1]);
  c.bind = caps[0][0];

  c.needLoan = Math.max(0, c.need - s.equity);
  c.loan = Math.min(c.loanMax, c.needLoan);
  c.shortfall = Math.max(0, c.needLoan - c.loanMax);
  c.cashLeft = Math.max(0, s.equity - (c.need - c.loan));

  /* 상환 */
  var r = s.rate / 100 / 12;
  c.rateApplied = s.rate;
  c.monthEq = r > 0 ? c.loan * r / (1 - Math.pow(1 + r, -n)) : c.loan / n;
  c.totalEq = c.monthEq * n;
  c.intEq = c.totalEq - c.loan;
  c.firstPr = c.loan / n + c.loan * r;
  c.avgPr = c.loan / n + c.loan * r * (n + 1) / 2 / n;
  c.intPr = c.loan * r * (n + 1) / 2;

  /* 주거비 비교 */
  function buyCost(yrs) {
    var months = yrs * 12;
    var interest = r > 0 ? c.loan * r * months - c.loan * (1 - Math.pow(1 + r, -n)) / r * 0 - 0 : 0;
    /* 원리금균등 총이자(해당 기간): 납입액 - 원금잔액 감소분 */
    var paid = c.monthEq * months;
    var bal = r > 0 ? c.loan * Math.pow(1 + r, months) - c.monthEq * (Math.pow(1 + r, months) - 1) / r : c.loan - c.monthEq * months;
    var principalPaid = c.loan - bal;
    interest = paid - principalPaid;
    var hold = s.price * s.holdTax / 100 * yrs;
    var alt = s.equity * s.alt / 100 * yrs;
    var gain = s.price * s.growth / 100 * yrs;
    var cost = c.costs + interest + hold + alt;
    var asset = principalPaid + gain;
    return { cost: cost, asset: asset, real: cost - asset, interest: interest, principal: principalPaid, hold: hold, alt: alt, gain: gain };
  }
  function jeonseCost(yrs) {
    var dep = c.jeonse;
    var own = Math.min(dep, s.equity);
    var loan = Math.max(0, dep - own);
    var intJ = loan * s.rate / 100 * yrs;
    var alt = own * s.alt / 100 * yrs;
    var cost = intJ + alt + s.move;
    return { cost: cost, asset: 0, real: cost, interest: intJ, alt: alt, loan: loan };
  }
  function monthlyCost(yrs) {
    var rentTotal = s.rent * 12 * yrs;
    var alt = s.deposit * s.alt / 100 * yrs;
    var cost = rentTotal + alt + s.move;
    return { cost: cost, asset: 0, real: cost, rent: rentTotal, alt: alt };
  }
  c.cmp = [];
  [2, 5, 10].forEach(function (y) {
    var b = buyCost(y), j = jeonseCost(y), m = monthlyCost(y);
    c.cmp.push({ years: y, buy: b, jeonse: j, monthly: m });
  });

  /* 수익률 */
  c.rentYear = s.rent * 12;
  c.yield = s.price > 0 ? c.rentYear / s.price * 100 : 0;
  c.gapYield = c.gap > 0 ? c.rentYear / c.gap * 100 : 0;
  c.gainYear = s.price * s.growth / 100;
  var holdYear = s.price * s.holdTax / 100;
  var intYear = c.loan * s.rate / 100;
  c.roe = s.equity > 0 ? (c.rentYear + c.gainYear - intYear - holdYear) / s.equity * 100 : 0;
  c.netYear = c.rentYear + c.gainYear - intYear - holdYear;

  /* 입지 점수 */
  var walkMin = parseFloat(s.walk);
  var pWalk = isFinite(walkMin) ? (walkMin <= 5 ? 30 : walkMin <= 10 ? 26 : walkMin <= 15 ? 20 : walkMin <= 20 ? 14 : 8) : 15;
  var pSchool = s.school === "high" ? 25 : s.school === "low" ? 10 : 18;
  var jr = c.jeonseRate;
  var pRatio = jr >= 60 && jr <= 75 ? 15 : (jr > 50 && jr < 60) || (jr > 75 && jr <= 85) ? 12 : jr > 85 ? 6 : 8;
  var pAge = s.age === "new" ? 15 : s.age === "young" ? 12 : s.age === "old" ? 8 : 5;
  var pSize = s.size === "big" ? 15 : s.size === "small" ? 7 : 11;
  c.parts = [
    { key: "sStation", v: pWalk, max: 30 },
    { key: "sSchool", v: pSchool, max: 25 },
    { key: "sRatio", v: pRatio, max: 15 },
    { key: "sAge", v: pAge, max: 15 },
    { key: "sSize", v: pSize, max: 15 }
  ];
  c.score = pWalk + pSchool + pRatio + pAge + pSize;
  c.grade = c.score >= 85 ? "gradeTop" : c.score >= 70 ? "gradeGood" : c.score >= 55 ? "gradeMid" : "gradeLow";
  return c;
}

/* ---------- 모드 A 렌더 ---------- */
function kpi(label, value, sub, cls) {
  return '<dl class="re-kpi' + (cls ? " " + cls : "") + '"><dt>' + esc(label) + '</dt><dd>' + value +
    (sub ? "<small>" + esc(sub) + "</small>" : "") + "</dd></dl>";
}

function renderA() {
  var s = readA();
  var c = calcA(s);
  var rateAuto = acqRate(s.price, num("a-houses"));
  var addr = s.addr || t("noAddr");

  /* 판정 배너 */
  var vCls = "warn", vTitle = t("aVTitleBuy", { addr: addr }), vBody = "";
  if (c.shortfall > 0) { vCls = "bad"; vBody = t("aVBuyShort", { gap: money(c.shortfall) }); }
  else { vCls = "ok"; vBody = t("aVBuyOk"); }
  if (c.jeonseRate >= 80) vBody += " " + t("aVJeonseHigh", { r: c.jeonseRate.toFixed(1), d: money(s.price * 0.05) });
  else if (c.jeonseRate > 0 && c.jeonseRate < 55) vBody += " " + t("aVJeonseLow", { r: c.jeonseRate.toFixed(1) });
  else vBody += " " + t("aVJeonseMid", { r: c.jeonseRate.toFixed(1) });
  vBody += " " + (c.score >= 70 ? t("aVScoreHigh", { s: c.score }) : t("aVScoreLow", { s: c.score }));

  var h = '<div class="re-verdict ' + vCls + '"><span class="re-v-k">' + esc(t("aVerdictK")) + "</span><h3>" +
    esc(vTitle) + "</h3><p>" + esc(vBody) + "</p></div>";

  /* KPI */
  h += '<div class="re-kpis">';
  h += kpi(t("kJeonseRate"), pct(c.jeonseRate), t("kJeonseRateSub"), c.jeonseRate >= 85 ? "is-bad" : "");
  h += kpi(t("kGap"), money(c.gap), t("kGapSub"), "is-key");
  h += kpi(t("kLoan"), money(c.loanMax), t("kLoanSub"));
  h += kpi(t("kMonth"), money(c.monthEq), t("kMonthSub", { y: s.years }));
  h += kpi(t("kNeed"), money(c.need), t("kNeedSub"));
  h += kpi(t("kShort"), c.shortfall > 0 ? money(c.shortfall) : "0", t("kShortSub"), c.shortfall > 0 ? "is-bad" : "is-ok");
  h += kpi(t("kRent"), pct(c.yield), t("kRentSub"));
  h += kpi(t("kScore"), c.score + '<small>' + esc(t("kScoreSub")) + "</small>", "", "is-key");
  h += "</div>";

  /* 표 1 */
  h += '<div class="re-tbl-wrap"><table class="re-tbl"><caption>' + esc(t("t1Cap")) + "</caption>";
  h += '<thead><tr><th class="l">' + esc(t("hItem")) + "</th><th>" + esc(t("hAmt")) + "</th><th>" + esc(t("hNote")) + "</th></tr></thead><tbody>";
  h += '<tr><td class="l"><b>' + esc(t("rPrice")) + "</b></td><td class=\"n\">" + comma(s.price) + "</td><td class=\"n\">—</td></tr>";
  h += '<tr><td class="l"><b>' + esc(t("rAcq")) + '</b><span>' + esc(t("rAcqNote", { r: c.acqRate.toFixed(2) })) + "</span></td><td class=\"n\">" + comma(c.acq) + '</td><td class="n">' + comma(c.acq) + "</td></tr>";
  h += '<tr><td class="l"><b>' + esc(t("rEdu")) + '</b><span>10%</span></td><td class="n">' + comma(c.edu) + '</td><td class="n">' + comma(c.edu) + "</td></tr>";
  h += '<tr><td class="l"><b>' + esc(t("rBroker")) + "</b><span>" + c.brokerRate.toFixed(1) + '% + VAT</span></td><td class="n">' + comma(c.broker) + '</td><td class="n">' + comma(c.broker) + "</td></tr>";
  h += '<tr><td class="l"><b>' + esc(t("rReg")) + "</b></td><td class=\"n\">" + comma(c.reg) + '</td><td class="n">' + comma(c.reg) + "</td></tr>";
  h += '<tr class="sum"><td class="l">' + esc(t("rCostSum")) + '</td><td class="n">' + comma(c.costs) + '</td><td class="n"></td></tr>';
  h += '<tr class="sum"><td class="l">' + esc(t("rNeed")) + '</td><td class="n">' + comma(c.need) + '</td><td class="n"></td></tr>';
  h += '<tr><td class="l">' + esc(t("rEquity")) + '</td><td class="n">' + comma(s.equity) + '</td><td class="n"></td></tr>';
  h += '<tr><td class="l">' + esc(t("rLoanUse")) + '</td><td class="n">' + comma(c.loan) + '</td><td class="n"></td></tr>';
  if (c.shortfall > 0) h += '<tr class="hl"><td class="l">' + esc(t("rShortRow")) + '</td><td class="n">' + comma(c.shortfall) + '</td><td class="n"></td></tr>';
  else h += '<tr><td class="l">' + esc(t("rRemain")) + '</td><td class="n">' + comma(c.cashLeft) + '</td><td class="n"></td></tr>';
  h += "</tbody></table></div>";

  /* 표 2 대출 */
  h += '<div class="re-tbl-wrap" style="margin-top:10px"><table class="re-tbl"><caption>' + esc(t("t2Cap")) + "</caption>";
  h += '<thead><tr><th class="l">' + esc(t("hItem")) + "</th><th>" + esc(t("hAmt")) + "</th><th>" + esc(t("hNote")) + "</th></tr></thead><tbody>";
  h += '<tr><td class="l"><b>' + esc(t("rLtvCap")) + "</b><span>LTV " + s.ltv + "%</span></td><td class=\"n\">" + comma(c.ltvCap) + "</td><td class=\"n\">—</td></tr>";
  h += '<tr><td class="l"><b>' + esc(t("rDsrCap")) + "</b><span>DSR " + s.dsr + "% · " + s.years + t("uYear") + "</span></td><td class=\"n\">" + comma(c.dsrCap) + "</td><td class=\"n\">—</td></tr>";
  if (s.cap > 0) h += '<tr><td class="l">' + esc(t("rCapLimit")) + '</td><td class="n">' + comma(s.cap) + '</td><td class="n">—</td></tr>';
  h += '<tr class="sum"><td class="l">' + esc(t("rLoanFinal")) + '</td><td class="n">' + comma(c.loanMax) + '</td><td class="n">' + esc(t("rBind") + ": " + t("bind" + c.bind.charAt(0).toUpperCase() + c.bind.slice(1))) + "</td></tr>";
  h += '<tr><td class="l"><b>' + esc(t("rEqMonth")) + "</b></td><td class=\"n\">" + comma(c.monthEq) + '</td><td class="n"></td></tr>';
  h += '<tr><td class="l">' + esc(t("rEqTotal")) + '</td><td class="n">' + comma(c.intEq) + '</td><td class="n"></td></tr>';
  h += '<tr><td class="l"><b>' + esc(t("rPrMonth")) + "</b></td><td class=\"n\">" + comma(c.firstPr) + '</td><td class="n"></td></tr>';
  h += '<tr><td class="l">' + esc(t("rPrAvg")) + '</td><td class="n">' + comma(c.avgPr) + '</td><td class="n">' + esc(t("rPrTotal") + ": " + comma(c.intPr)) + "</td></tr>";
  h += '<tr><td class="l">' + esc(t("rRateApplied")) + '</td><td class="n">' + s.rate.toFixed(2) + '%</td><td class="n">' + (s.stress > 0 ? "+" + s.stress.toFixed(2) + "%p" : "—") + "</td></tr>";
  h += "</tbody></table></div>";

  /* 표 3 주거비 */
  h += '<div class="re-tbl-wrap" style="margin-top:10px"><table class="re-tbl"><caption>' + esc(t("t3Cap")) + "</caption>";
  h += '<thead><tr><th class="l">' + esc(t("cSpan")) + "</th><th>" + esc(t("cCost")) + "</th><th>" + esc(t("cAsset")) + "</th><th>" + esc(t("cReal")) + "</th><th>" + esc(t("cWin")) + "</th></tr></thead><tbody>";
  c.cmp.forEach(function (row) {
    var items = [
      { k: t("cMove"), o: row.buy },
      { k: t("cJeonse"), o: row.jeonse },
      { k: t("cMonthly"), o: row.monthly }
    ];
    var best = 0;
    items.forEach(function (it, idx) { if (it.o.real < items[best].o.real) best = idx; });
    items.forEach(function (it, idx) {
      h += '<tr' + (idx === best ? ' class="sum"' : "") + '><td class="l"><b>' + row.years + t("uYear") + " · " + esc(it.k) +
        '</b><span>' + esc(it.k === t("cMove") ? t("cCostBuy") : "") + "</span></td>" +
        '<td class="n">' + money(it.o.cost) + '</td><td class="n">' + (it.o.asset ? money(it.o.asset) : "—") +
        '</td><td class="n">' + money(it.o.real) + '</td><td class="n' + (idx === best ? " win" : "") + '">' +
        (idx === best ? "✓" : "") + "</td></tr>";
    });
  });
  h += "</tbody></table></div>";

  /* 표 4 수익률 */
  h += '<div class="re-tbl-wrap" style="margin-top:10px"><table class="re-tbl"><caption>' + esc(t("t4Cap")) + "</caption><tbody>";
  h += '<tr><td class="l"><b>' + esc(t("rYield")) + '</b></td><td class="n">' + pct(c.yield, 2) + "</td></tr>";
  h += '<tr><td class="l"><b>' + esc(t("rGapYield")) + '</b></td><td class="n">' + pct(c.gapYield, 2) + "</td></tr>";
  h += '<tr><td class="l"><b>' + esc(t("rGain")) + '</b></td><td class="n">' + money(c.gainYear) + "</td></tr>";
  h += '<tr class="sum"><td class="l">' + esc(t("rRoe")) + '</td><td class="n">' + pct(c.roe, 2) + "</td></tr>";
  h += "</tbody></table></div>";

  /* 점수 */
  h += '<div class="re-score" style="margin-top:12px">';
  var deg = Math.max(0, Math.min(100, c.score)) * 3.6;
  h += '<div class="re-dial" style="background:conic-gradient(var(--accent) 0deg ' + deg.toFixed(1) + 'deg, var(--paper-3) ' + deg.toFixed(1) + 'deg 360deg)"><b>' + c.score + "<small>" + esc(t("kScoreSub")) + "</small></b></div>";
  h += '<div class="re-score-body"><h3>' + esc(t("sTitle")) + " · " + esc(t(c.grade)) + "</h3><p>" +
    esc(t("sComment", { w: c.parts[0].v + "/30", sc: c.parts[1].v + "/25", ag: c.parts[3].v + "/15", sz: c.parts[4].v + "/15", jr: c.jeonseRate.toFixed(1) })) + "</p></div>";
  h += '<div class="re-score-parts">';
  c.parts.forEach(function (p) {
    h += '<div class="re-part"><span>' + esc(t(p.key)) + '</span><i><b style="width:' + (p.v / p.max * 100) + '%"></b></i><em>' + p.v + "/" + p.max + "</em></div>";
  });
  h += "</div></div>";

  $("a-out").innerHTML = h;

  /* 부대비용 자동 placeholder */
  var aq = $("a-acq"), br = $("a-broker"), rg = $("a-reg");
  if (aq) aq.setAttribute("placeholder", t("auto") + " " + rateAuto.toFixed(2));
  if (br) br.setAttribute("placeholder", t("auto") + " " + brokerRate(s.price).toFixed(1));
  if (rg) rg.setAttribute("placeholder", t("auto") + " " + comma(s.price * 0.0012 + 40));

  syncAddrLinks(s.addr);
  window.__reA = { s: s, c: c };
}

/* ---------- 모드 B 데이터 ---------- */
var B_ZONES = {
  jugeo: { ko: "주거지역", en: "Residential zone", zh: "居住地区", ja: "住居地域", f: 1.05, risk: 0 },
  sang: { ko: "상업지역", en: "Commercial zone", zh: "商业地区", ja: "商業地域", f: 1.10, risk: 0 },
  gyehoek: { ko: "계획관리지역", en: "Planned management zone", zh: "计划管理地区", ja: "計画管理地域", f: 1.00, risk: 0 },
  saengsan: { ko: "생산관리지역", en: "Production management zone", zh: "生产管理地区", ja: "生産管理地域", f: 0.90, risk: 5 },
  bojeon: { ko: "보전관리지역", en: "Conservation management zone", zh: "保全管理地区", ja: "保全管理地域", f: 0.75, risk: 10 },
  nongrim: { ko: "농림지역", en: "Agricultural and forest zone", zh: "农林地区", ja: "農林地域", f: 0.65, risk: 8 },
  jayeon: { ko: "자연환경보전지역", en: "Nature conservation zone", zh: "自然环境保全地区", ja: "自然環境保全地域", f: 0.60, risk: 15 },
  greenbelt: { ko: "개발제한구역", en: "Green belt (development restricted)", zh: "开发限制区域", ja: "開発制限区域", f: 0.55, risk: 20 },
  gongik: { ko: "공익용산지", en: "Public-interest mountain land", zh: "公益用山地", ja: "公益用山地", f: 0.50, risk: 12 }
};
var B_JIMOK = {
  daeji: { ko: "대지", en: "Building site", zh: "宅地", ja: "宅地", f: 1.00, risk: 0 },
  jeon: { ko: "전", en: "Dry field", zh: "田", ja: "田", f: 0.85, risk: 5 },
  dap: { ko: "답", en: "Paddy field", zh: "畓", ja: "畑(水田)", f: 0.85, risk: 5 },
  imya: { ko: "임야", en: "Forest", zh: "林地", ja: "山林", f: 0.70, risk: 10 },
  jabjong: { ko: "잡종지", en: "Miscellaneous land", zh: "杂种地", ja: "雑種地", f: 0.95, risk: 0 },
  road: { ko: "도로", en: "Road", zh: "道路", ja: "道路", f: 0.60, risk: 8 }
};
var B_ROADS = {
  ok: { f: 1.00, risk: 0 },
  hyun: { f: 0.85, risk: 12 },
  none: { f: 0.55, risk: 30 }
};
var B_SHARE = {
  sole: { f: 1.00, risk: 0 },
  share: { f: 0.75, risk: 18 }
};
/* 기획부동산 10대 레드플래그 */
var B_FLAGS = [
  { id: "spec", w: 12 },
  { id: "split", w: 8 },
  { id: "novisit", w: 10 },
  { id: "cash", w: 10 },
  { id: "registry", w: 10 },
  { id: "agent", w: 8 },
  { id: "urgent", w: 8 },
  { id: "permit", w: 6 },
  { id: "refund", w: 6 },
  { id: "tax", w: 5 }
];
/* 권역별 제5차 국토종합계획(2020~2040) 방향 */
var B_REGIONS = {
  sudogwon: {
    t: { ko: "수도권 — 3+1 다핵·30분 생활권", en: "Capital region — 3+1 polycentric, 30-minute living area", zh: "首都圈 — 3+1 多核·30分钟生活圈", ja: "首都圏 — 3+1 多核・30分生活圏" },
    lines: {
      ko: ["서울·인천·경기 남부·경기 북부 4개 축의 다핵 공간구조", "GTX-A·B·C와 광역급행철도망으로 30분 통근권 확대", "도심융합특구·3기 신도시 등 공공 주도 공급 축", "개발 가능지는 계획된 택지·역세권 중심, 외곽은 보전·유보"],
      en: ["Four-axis polycentric structure: Seoul, Incheon, south Gyeonggi, north Gyeonggi", "GTX-A/B/C and express rail widening the 30-minute commute", "Public-led supply: urban convergence districts and third-generation new towns", "Development is concentrated on planned districts and station areas; the fringe is kept"],
      zh: ["首尔·仁川·京畿南部·京畿北部四轴多核结构", "GTX-A·B·C 与广域急行铁路扩大30分钟通勤圈", "城市融合特区、第三期新城市等公共主导供给", "开发集中在既定宅地与车站圈，外围以保全为主"],
      ja: ["ソウル・仁川・京畿南部・京畿北部の4軸多核構造", "GTX-A·B·C と広域急行鉄道で30分通勤圏を拡大", "都心融合特区・第3期新都市など公共主導の供給", "開発は計画済み宅地と駅圏に集中し、外縁は保全"]
    }
  },
  chungcheong: {
    t: { ko: "충청권 — 행정수도·내륙축", en: "Chungcheong — administrative capital and inland axis", zh: "忠清圈 — 行政首都·内陆轴", ja: "忠清圏 — 行政首都・内陸軸" },
    lines: {
      ko: ["세종 행정수도 완성과 공공기관 이전", "충청권 광역철도·중부내륙선 등 내륙 연결망", "천안·청주 반도체·바이오 산업 축", "국제과학비즈니스벨트(대전) 연구개발 집적"],
      en: ["Completing Sejong as the administrative capital and relocating public bodies", "Inland links: Chungcheong metropolitan rail and the Jungbu inland line", "Cheonan and Cheongju as semiconductor and bio clusters", "Daejeon's international science and business belt"],
      zh: ["世宗行政首都完成与公共机构迁移", "忠清圈广域铁路、中部内陆线等内陆连接网", "天安·清州半导体与生物产业轴", "大田国际科学商务带的研究开发集聚"],
      ja: ["世宗の行政首都完成と公共機関の移転", "忠清圏広域鉄道・中部内陸線などの内陸ネットワーク", "天安・清州の半導体・バイオ産業軸", "大田の国際科学ビジネスベルト"]
    }
  },
  yeongnam: {
    t: { ko: "영남권 — 대구경북 신공항·남부 산업축", en: "Yeongnam — new airport and southern industrial belt", zh: "岭南圈 — 大邱庆北新机场·南部产业轴", ja: "嶺南圏 — 大邱慶北新空港・南部産業軸" },
    lines: {
      ko: ["대구경북 통합신공항과 배후 물류·산업단지", "부산·울산·경남 해양·제조 산업축과 가덕도신공항", "남부권 광역경제권과 산업은행 부산 이전", "신공항·국가산단 주변은 계획된 산업용지 중심"],
      en: ["The integrated Daegu-Gyeongbuk airport with logistics and industrial parks behind it", "Busan-Ulsan-Gyeongnam manufacturing and maritime belt, plus Gadeok island airport", "A southern mega-region and the relocation of the state policy bank to Busan", "Development sits on planned industrial land, not on speculative forest plots"],
      zh: ["大邱庆北统合新机场与后方物流·产业园区", "釜山·蔚山·庆南海洋·制造产业轴与加德岛新机场", "南部圈广域经济圈与产业银行迁至釜山", "开发集中在既定产业用地，而非投机林地"],
      ja: ["大邱慶北統合新空港と後背の物流・産業団地", "釜山・蔚山・慶南の海洋・製造業軸と加徳島新空港", "南部広域経済圏と産業銀行の釜山移転", "開発は計画済み産業用地が中心で、投機的な山林ではない"]
    }
  },
  honam: {
    t: { ko: "호남권 — 새만금·문화관광", en: "Honam — Saemangeum and culture tourism", zh: "湖南圈 — 新万金·文化旅游", ja: "湖南圏 — セマングム・文化観光" },
    lines: {
      ko: ["새만금 재생에너지·이차전지·수소 산업단지", "광주·전남 상생협력과 AI·문화콘텐츠", "서해안·남해안 관광·물류 축", "농지·간척지 전용은 별도 허가와 장기 절차"],
      en: ["Saemangeum as a renewable energy, battery and hydrogen cluster", "Gwangju-Jeonnam cooperation in AI and cultural content", "West and south coast tourism and logistics", "Converting farmland or reclaimed land needs separate permits and takes years"],
      zh: ["新万金再生能源·二次电池·氢能产业园区", "光州·全南共生合作与 AI·文化内容", "西海岸·南海岸观光与物流轴", "农地·填海地转用需另行审批，耗时较长"],
      ja: ["セマングムの再生可能エネルギー・二次電池・水素団地", "光州・全南の共生とAI・文化コンテンツ", "西海岸・南海岸の観光・物流軸", "農地・干拓地の転用は別途許可と長期手続きが必要"]
    }
  },
  gangwon: {
    t: { ko: "강원권 — 동해안 에너지·관광", en: "Gangwon — east coast energy and tourism", zh: "江原圈 — 东海岸能源·观光", ja: "江原圏 — 東海岸エネルギー・観光" },
    lines: {
      ko: ["동해안 에너지·관광·항만 벨트", "평창 동계올림픽 시설 활용과 산악 관광", "접경지역 평화경제·생태 보전", "산지 보전 비중이 높아 개발 가능지가 제한적"],
      en: ["East coast energy, tourism and port belt", "Pyeongchang Olympic legacy and mountain tourism", "Border-area peace economy and ecological conservation", "A large share is protected forest, so buildable land is limited"],
      zh: ["东海岸能源·观光·港口带", "平昌冬奥设施利用与山地观光", "接壤地区和平经济与生态保全", "山地保全比重高，可开发土地有限"],
      ja: ["東海岸のエネルギー・観光・港湾ベルト", "平昌冬季五輪施設の活用と山岳観光", "接壌地域の平和経済と生態系保全", "山地保全の比率が高く、開発可能地は限定的"]
    }
  },
  jeju: {
    t: { ko: "제주권 — 청정에너지·관광", en: "Jeju — clean energy and tourism", zh: "济州圈 — 清洁能源·观光", ja: "済州圏 — クリーンエネルギー・観光" },
    lines: {
      ko: ["2035 탄소 없는 섬(CFI) 청정에너지 전환", "관광·1차산업 융복합과 체류형 관광", "환경 보전 우선, 개발행위 허가 기준이 엄격", "농지·임야 전용과 경관 심의를 통과해야 함"],
      en: ["Carbon-free island by 2035 and the clean energy shift", "Tourism combined with primary industry and longer stays", "Conservation comes first; development permits are strict", "Farm and forest conversion plus landscape review are mandatory"],
      zh: ["2035 无碳岛(CFI)清洁能源转换", "观光与第一产业融合、停留型观光", "以环境保护为先，开发许可标准严格", "须通过农地·林地转用与景观审议"],
      ja: ["2035年カーボンフリー島(CFI)への転換", "観光と一次産業の融合、滞在型観光", "環境保全優先で開発許可の基準が厳しい", "農地・林地の転用と景観審議を通過する必要"]
    }
  }
};

function zoneName(z) { var o = B_ZONES[z] || B_ZONES.jugeo; return o[LANG] || o.ko; }
function jimokName(j) { var o = B_JIMOK[j] || B_JIMOK.daeji; return o[LANG] || o.ko; }
function regionName(r) { var o = B_REGIONS[r] || B_REGIONS.sudogwon; return o.t[LANG] || o.t.ko; }
function regionLines(r) { var o = B_REGIONS[r] || B_REGIONS.sudogwon; return o.lines[LANG] || o.lines.ko; }

function readB() {
  var flags = [];
  var boxes = document.querySelectorAll('input[name="b-flag"]');
  for (var i = 0; i < boxes.length; i++) if (boxes[i].checked) flags.push(boxes[i].value);
  var offerUnit = num("b-offer");
  var area = num("b-area");
  return {
    addr: ($("b-addr") && $("b-addr").value.trim()) || "",
    jimok: ($("b-jimok") && $("b-jimok").value) || "daeji",
    zone: ($("b-zone") && $("b-zone").value) || "jugeo",
    share: ($("b-share") && $("b-share").value) || "sole",
    road: ($("b-road") && $("b-road").value) || "ok",
    region: ($("b-region") && $("b-region").value) || "sudogwon",
    area: area,
    gong: num("b-gongsi"),
    market: num("b-market"),
    aucRate: num("b-aucrate", 70),
    auction: num("b-auction"),
    offerUnit: offerUnit,
    offerTotal: num("b-offertotal"),
    gfactor: num("b-gfactor", 1.7),
    flags: flags
  };
}

function calcB(s) {
  var c = {};
  var zone = B_ZONES[s.zone] || B_ZONES.jugeo;
  var jimok = B_JIMOK[s.jimok] || B_JIMOK.daeji;
  var road = B_ROADS[s.road] || B_ROADS.ok;
  var share = B_SHARE[s.share] || B_SHARE.sole;

  c.zoneName = zoneName(s.zone);
  c.jimokName = jimokName(s.jimok);
  c.regionName = regionName(s.region);

  /* 단가: 모두 원/㎡ */
  c.gong = Math.max(0, s.gong);
  c.market = s.market > 0 ? s.market : c.gong * s.gfactor;
  c.marketEst = !(s.market > 0);
  c.aucRate = s.aucRate > 0 ? s.aucRate : 70;
  c.auction = s.auction > 0 ? s.auction : c.market * c.aucRate / 100;
  c.auctionEst = !(s.auction > 0);
  c.offer = s.offerTotal > 0 && s.area > 0 ? s.offerTotal / s.area : Math.max(0, s.offerUnit);
  c.offerTotal = s.offerTotal > 0 ? s.offerTotal : c.offer * s.area;
  c.area = s.area;
  c.gongTotal = c.gong * s.area;

  /* 공시지가 배수 */
  c.gapTimes = c.gong > 0 ? c.offer / c.gong : 0;
  c.gapPct = c.gapTimes > 0 ? (c.gapTimes - 1) * 100 : 0;

  /* 위험도 */
  var risk = 0, reasons = [], oks = [];
  if (s.road === "none") { risk += road.risk; reasons.push({ k: "rWhyRoadNone", t: "" }); }
  else if (s.road === "hyun") { risk += road.risk; reasons.push({ k: "rWhyRoadHyun", t: "" }); }
  else { oks.push("rOkRoad"); }
  if (s.share === "share") { risk += share.risk; reasons.push({ k: "rWhyShare", t: "" }); }
  else { oks.push("rOkShare"); }
  if (zone.risk > 0) { risk += zone.risk; reasons.push({ k: "rWhyZone", t: c.zoneName }); }
  if (jimok.risk > 0) { risk += jimok.risk; reasons.push({ k: "rWhyJimok", t: c.jimokName }); }
  if (c.gapTimes >= 3) {
    risk += c.gapTimes >= 10 ? 25 : c.gapTimes >= 5 ? 20 : 14;
    reasons.push({ k: "rWhyGap", t: "", x: c.gapTimes.toFixed(1), p: c.gapPct.toFixed(0) });
  } else if (c.gapTimes > 0) {
    oks.push("rOkGap");
    if (c.gapTimes >= 2) risk += 8;
  }
  var flagLabels = [];
  B_FLAGS.forEach(function (f) {
    if (s.flags.indexOf(f.id) >= 0) {
      risk += f.w;
      flagLabels.push(t("flag_" + f.id));
    }
  });
  if (c.gapTimes >= 5) risk = Math.max(risk, 35);
  else if (c.gapTimes >= 3) risk = Math.max(risk, 28);
  if (s.road === "none") risk = Math.max(risk, 62);
  if (s.share === "share" && (s.jimok === "imya" || zone.risk >= 10)) risk = Math.max(risk, 60);
  c.risk = Math.max(0, Math.min(100, Math.round(risk)));
  c.grade = c.risk >= 60 ? "gDanger" : c.risk >= 25 ? "gCaution" : "gSafe";
  c.reasons = reasons;
  c.oks = oks;
  c.flagLabels = flagLabels;
  c.landlock = s.road === "none";
  c.shareRisk = s.share === "share";

  /* 적정단가 */
  var fairRaw = 0.20 * (c.gong * s.gfactor) + 0.45 * c.market + 0.35 * c.auction;
  c.fRoad = road.f; c.fShare = share.f; c.fZone = zone.f;
  c.fair = fairRaw * c.fRoad * c.fShare * c.fZone;
  c.cons = Math.min(c.auction * c.fRoad, c.gong * 1.2);
  var upperMul = c.risk >= 60 ? 0.95 : c.risk >= 25 ? 1.05 : 1.12;
  c.upper = c.fair * upperMul;
  c.dev = c.fair > 0 ? (c.offer / c.fair - 1) * 100 : 0;
  if (c.offer > c.upper) c.fVerdict = "over";
  else if (c.offer < c.cons) c.fVerdict = "under";
  else c.fVerdict = "proper";

  /* 막대 최대값 */
  var vals = [c.gong, c.market, c.auction, c.offer, c.fair, c.upper].filter(function (v) { return isFinite(v) && v > 0; });
  c.maxV = vals.length ? Math.max.apply(null, vals) : 1;

  /* 계획 대조 */
  var devZone = (s.zone === "jugeo" || s.zone === "sang" || s.zone === "gyehoek");
  c.planMatch = devZone;
  c.specClaim = s.flags.indexOf("spec") >= 0;
  return c;
}

function bar(label, v, cls) {
  var w = 0;
  try { w = Math.max(0, Math.min(100, v / (window.__reB.c.maxV) * 100)); } catch (e) { w = 0; }
  return '<div class="re-bar ' + cls + '"><div class="re-bar-l">' + esc(label) + '</div><div class="re-bar-t">' +
    '<div class="re-bar-f" style="width:' + w.toFixed(1) + '%"></div></div><div class="re-bar-v">' + comma(v) + "</div></div>";
}

function renderB() {
  var s = readB();
  var c = calcB(s);
  window.__reB = { s: s, c: c };
  var addr = s.addr || t("noAddr");
  syncAddrLinks(s.addr);

  var h = "";

  /* 맹지·지분 경고 */
  if (c.landlock) {
    h += '<div class="re-verdict bad"><span class="re-v-k">' + esc(t("bVerdictK")) + "</span><h3>" + esc(t("bLandlock")) +
      "</h3><p>" + esc(t("bLandlockBody")) + "</p></div>";
  } else if (c.shareRisk) {
    h += '<div class="re-verdict bad"><span class="re-v-k">' + esc(t("bVerdictK")) + "</span><h3>" + esc(t("bShareWarn")) +
      "</h3><p>" + esc(t("bShareBody")) + "</p></div>";
  }

  /* 판정 */
  var vCls = c.grade === "gDanger" ? "bad" : c.grade === "gCaution" ? "warn" : "ok";
  var nReasons = c.reasons.length + c.flagLabels.length;
  var vBody = c.grade === "gDanger" ? t("bDanger", { n: nReasons }) : c.grade === "gCaution" ? t("bCaution", { n: nReasons }) : t("bSafe");
  h += '<div class="re-verdict ' + vCls + '"><span class="re-v-k">' + esc(t("bVerdictK")) + "</span><h3>" +
    esc(t("bTitle", { addr: addr })) + "</h3><p>" + esc(vBody) + "</p></div>";

  /* 위험도 게이지 */
  var deg = c.risk * 3.6;
  var col = c.risk >= 60 ? "var(--accent)" : c.risk >= 25 ? "#b8791f" : "#1f7a4d";
  h += '<div class="re-score"><div class="re-dial" style="background:conic-gradient(' + col + ' 0deg ' + deg.toFixed(1) + 'deg, var(--paper-3) ' + deg.toFixed(1) + 'deg 360deg)"><b>' + c.risk +
    "<small>" + esc(t(c.grade)) + "</small></b></div>";
  h += '<div class="re-score-body"><h3>' + esc(t("rTitle")) + " · " + esc(t(c.grade)) + "</h3><p>" +
    esc(t("rScoreSub", { s: c.risk, g: t(c.grade) })) + "</p></div>";
  h += '<div class="re-score-parts">';
  h += '<div class="re-part"><span>' + esc(t("corrRoad")) + '</span><i><b style="width:' + (c.fRoad * 100) + '%;background:' + (c.fRoad < 0.7 ? "var(--accent)" : "var(--ink-3)") + '"></b></i><em>' + c.fRoad.toFixed(2) + "</em></div>";
  h += '<div class="re-part"><span>' + esc(t("corrShare")) + '</span><i><b style="width:' + (c.fShare * 100) + '%;background:' + (c.fShare < 0.8 ? "var(--accent)" : "var(--ink-3)") + '"></b></i><em>' + c.fShare.toFixed(2) + "</em></div>";
  h += '<div class="re-part"><span>' + esc(t("corrZone")) + '</span><i><b style="width:' + (c.fZone * 100) + '%;background:' + (c.fZone < 0.8 ? "var(--accent)" : "var(--ink-3)") + '"></b></i><em>' + c.fZone.toFixed(2) + "</em></div>";
  h += "</div></div>";

  /* 사유 */
  h += '<div class="re-risks"><h4>' + esc(t("rWhy")) + "</h4><ul>";
  c.reasons.forEach(function (r) {
    var txt;
    if (r.k === "rWhyGap") txt = t(r.k, { x: r.x, p: r.p });
    else if (r.t) txt = t(r.k, { z: r.t, j: r.t });
    else txt = t(r.k);
    h += "<li>" + esc(txt) + "</li>";
  });
  c.flagLabels.forEach(function (fl) {
    h += "<li>" + esc(t("rWhyFlag", { n: fl })) + "</li>";
  });
  c.oks.forEach(function (k) { h += '<li class="ok">' + esc(t(k, { x: c.gapTimes.toFixed(1) })) + "</li>"; });
  h += "</ul></div>";

  /* 가격 비교표 */
  h += '<div class="re-sec-head"><h2>' + esc(t("pHead")) + "</h2></div>";
  h += '<div class="re-bars"><h4>' + esc(t("pTitle")) + "</h4>";
  h += bar(t("pGong"), c.gong, "is-ref");
  h += bar(t("pMarket") + (c.marketEst ? " *" : ""), c.market, "is-market");
  h += bar(t("pAuction") + (c.auctionEst ? " *" : ""), c.auction, "is-auction");
  h += bar(t("pFair"), c.fair, "is-fair");
  h += bar(t("pUpper"), c.upper, "is-fair");
  h += bar(t("pOffer"), c.offer, "is-offer");
  h += '<p class="re-bar-note">' + esc(t("pBarNote")) + " " + (c.marketEst ? esc(t("pGongEst", { f: s.gfactor })) + " · " : "") +
    (c.auctionEst ? esc(t("pAuctionEst", { r: c.aucRate })) : "") + "</p></div>";

  h += '<div class="re-tbl-wrap"><table class="re-tbl"><caption>' + esc(t("pCap")) + "</caption>";
  h += '<thead><tr><th class="l">' + esc(t("hItem")) + "</th><th>" + esc(t("won")) + "/" + esc(t("sqm")) + "</th><th>" + esc(t("pPerPyeong")) + "</th><th>" + esc(t("pTotal")) + "</th></tr></thead><tbody>";
  var rows = [
    { k: t("pGong"), v: c.gong, note: "" },
    { k: t("pMarket"), v: c.market, note: c.marketEst ? t("pGongEst", { f: s.gfactor }) : "" },
    { k: t("pAuction"), v: c.auction, note: c.auctionEst ? t("pAuctionEst", { r: c.aucRate }) : "" },
    { k: t("pFair"), v: c.fair, note: "" },
    { k: t("pUpper"), v: c.upper, note: "" },
    { k: t("pOffer"), v: c.offer, note: "" }
  ];
  rows.forEach(function (r, idx) {
    var hl = idx === rows.length - 1 ? ' class="hl"' : "";
    h += "<tr" + hl + '><td class="l"><b>' + esc(r.k) + "</b>" + (r.note ? "<span>" + esc(r.note) + "</span>" : "") +
      '</td><td class="n">' + comma(r.v) + '</td><td class="n">' + comma(r.v * PYEONG) + "</td><td class=\"n\">" + money(r.v * c.area / 10000) + "</td></tr>";
  });
  h += "</tbody></table></div>";

  /* 적정단가 */
  h += '<div class="re-sec-head" style="margin-top:14px"><h2>' + esc(t("fTitle")) + "</h2></div>";
  var fCls = c.fVerdict === "over" ? "bad" : c.fVerdict === "under" ? "warn" : "ok";
  h += '<div class="re-verdict ' + fCls + '"><span class="re-v-k">' + esc(t("fTitle")) + "</span><h3>" +
    (c.fVerdict === "over" ? esc(t("fvOver", { p: Math.abs(c.dev).toFixed(0) })) :
      c.fVerdict === "under" ? esc(t("fvUnder", { o: wonSqm(c.offer), c: wonSqm(c.cons) })) :
        esc(t("fvProper", { o: wonSqm(c.offer), c: wonSqm(c.cons), u: wonSqm(c.upper) }))) + "</h3><p>" +
    esc(c.fVerdict === "over" ? t("fvOverBody", { o: wonSqm(c.offer), u: wonSqm(c.upper) }) :
      c.fVerdict === "under" ? t("fvUnderBody") : t("fvProperBody")) + "</p></div>";
  h += '<div class="re-kpis">';
  h += kpi(t("fCons"), wonSqm(c.cons), t("fConsSub"));
  h += kpi(t("fFair2"), wonSqm(c.fair), t("fFairSub"), "is-key");
  h += kpi(t("fUpper2"), wonSqm(c.upper), t("fUpperSub"));
  h += kpi(t("fDev"), signPct(c.dev), t("fDevSub"), c.dev > 0 ? "is-bad" : "is-ok");
  h += "</div>";

  /* 보정 계수 표 */
  h += '<div class="re-tbl-wrap"><table class="re-tbl"><caption>' + esc(t("fCorr")) + "</caption>";
  h += '<thead><tr><th class="l">' + esc(t("fCorrT")) + "</th><th>" + esc(t("fCorrV")) + "</th><th class=\"l\">" + esc(t("fCorrWhy")) + "</th></tr></thead><tbody>";
  h += '<tr><td class="l">' + esc(t("corrRoad")) + '</td><td class="n">' + c.fRoad.toFixed(2) + '</td><td class="l">' +
    esc(s.road === "ok" ? t("corrWhyOk") : s.road === "hyun" ? t("corrWhyHyun") : t("corrWhyNone")) + "</td></tr>";
  h += '<tr><td class="l">' + esc(t("corrShare")) + '</td><td class="n">' + c.fShare.toFixed(2) + '</td><td class="l">' +
    esc(s.share === "share" ? t("corrWhyShare") : t("corrWhySole")) + "</td></tr>";
  h += '<tr><td class="l">' + esc(t("corrZone")) + '</td><td class="n">' + c.fZone.toFixed(2) + '</td><td class="l">' +
    esc(c.zoneName + (s.area > 0 ? " · " + comma(c.area) + " " + t("sqm") : "")) + "</td></tr>";
  h += '<tr class="sum"><td class="l">' + esc(t("corrAll")) + '</td><td class="n">' + (c.fRoad * c.fShare * c.fZone).toFixed(3) + '</td><td class="l">' + esc(t("corrAllNote")) + "</td></tr>";
  h += "</tbody></table></div>";

  /* 국토종합계획 */
  h += '<div class="re-sec-head" style="margin-top:14px"><h2>' + esc(t("nTitle")) + "</h2></div>" +
    '<p class="re-hint" style="margin:-4px 0 10px;font-size:11px">' + esc(t("nCap")) + "</p>";
  h += '<div class="re-plan"><h4>' + esc(c.regionName) + "</h4><span class=\"re-plan-sub\">5TH NATIONAL TERRITORIAL PLAN · 2020–2040</span><ul>";
  regionLines(s.region).forEach(function (l) { h += "<li>" + esc(l) + "</li>"; });
  h += "</ul>";
  var cmp;
  if (!c.planMatch) cmp = t("nMatchNo", { zone: c.zoneName });
  else if (c.specClaim) cmp = t("nMatchYes") + " " + t("nMatchAsk", { claim: t("flag_spec") });
  else cmp = t("nMatchYes");
  h += '<div class="re-plan-cmp"><b>' + esc(t("nCmpTitle")) + "</b> — " +
    esc(cmp) + "</div></div>";

  $("b-out").innerHTML = h;
}

/* ---------- 인쇄 리포트 ---------- */
function pad2(n) { return n < 10 ? "0" + n : "" + n; }
function todayStr() {
  var d = new Date();
  return d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate());
}
function printA() {
  if (!window.__reA) return;
  var s = window.__reA.s, c = window.__reA.c;
  var addr = s.addr || t("pNoAddr");
  var h = "";
  h += '<div class="p-head"><div><span class="p-k">' + esc(t("pKicker")) + "</span><h1>" + esc(t("pTitle")) + "</h1></div>" +
    '<div class="p-meta">' + esc(t("pAddr")) + ": <b>" + esc(addr) + "</b><br>" + esc(t("pMode")) + ": " + esc(t("pModeA")) +
    "<br>" + esc(t("pPrinted")) + ": " + todayStr() + "</div></div>";
  h += '<div class="p-verdict">' + esc(c.shortfall > 0 ? t("aVBuyShort", { gap: money(c.shortfall) }) : t("aVBuyOk")) +
    " · " + esc(t("kJeonseRate")) + " " + pct(c.jeonseRate) + " · " + esc(t("kScore")) + " " + c.score + "/100</div>";

  h += '<div class="p-kpi">' +
    "<div><dt>" + esc(t("kJeonseRate")) + "</dt><dd>" + pct(c.jeonseRate) + "</dd></div>" +
    "<div><dt>" + esc(t("kGap")) + "</dt><dd>" + money(c.gap) + "</dd></div>" +
    "<div><dt>" + esc(t("kLoan")) + "</dt><dd>" + money(c.loanMax) + "</dd></div>" +
    "<div><dt>" + esc(t("kMonth")) + "</dt><dd>" + money(c.monthEq) + "</dd></div>" +
    "<div><dt>" + esc(t("kNeed")) + "</dt><dd>" + money(c.need) + "</dd></div>" +
    "<div><dt>" + esc(t("kShort")) + "</dt><dd>" + money(c.shortfall) + "</dd></div>" +
    "<div><dt>" + esc(t("kRent")) + "</dt><dd>" + pct(c.yield) + "</dd></div>" +
    "<div><dt>" + esc(t("kScore")) + "</dt><dd>" + c.score + "/100</dd></div>" +
    "</div>";

  h += "<h2>" + esc(t("pS2")) + "</h2><table><thead><tr><th class=\"l\">" + esc(t("hItem")) + "</th><th>" + esc(t("hAmt")) + "</th><th>" + esc(t("hNote")) + "</th></tr></thead><tbody>";
  [["rPrice", s.price], ["rAcq", c.acq], ["rEdu", c.edu], ["rBroker", c.broker], ["rReg", c.reg]].forEach(function (r) {
    h += '<tr><td class="l">' + esc(t(r[0])) + '</td><td class="n">' + comma(r[1]) + "</td><td></td></tr>";
  });
  h += '<tr class="sum"><td class="l">' + esc(t("rCostSum")) + '</td><td class="n">' + comma(c.costs) + "</td><td></td></tr>";
  h += '<tr class="sum"><td class="l">' + esc(t("rNeed")) + '</td><td class="n">' + comma(c.need) + "</td><td></td></tr>";
  h += '<tr><td class="l">' + esc(t("rEquity")) + " / " + esc(t("rLoanUse")) + '</td><td class="n">' + comma(s.equity) + " / " + comma(c.loan) + "</td><td></td></tr>";
  h += "</tbody></table>";

  h += "<h2>" + esc(t("pS3")) + "</h2><table><tbody>";
  [["rLtvCap", comma(c.ltvCap)], ["rDsrCap", comma(c.dsrCap)], ["rLoanFinal", comma(c.loanMax)],
   ["rEqMonth", comma(c.monthEq)], ["rEqTotal", comma(c.intEq)], ["rPrMonth", comma(c.firstPr)], ["rPrAvg", comma(c.avgPr)], ["rPrTotal", comma(c.intPr)]
  ].forEach(function (r) {
    h += '<tr><td class="l" style="width:44%">' + esc(t(r[0])) + '</td><td class="n">' + r[1] + "</td></tr>";
  });
  h += "</tbody></table>";

  h += "<h2>" + esc(t("pS4")) + "</h2><table><thead><tr><th class=\"l\">" + esc(t("cSpan")) + "</th><th>" + esc(t("cCost")) + "</th><th>" + esc(t("cAsset")) + "</th><th>" + esc(t("cReal")) + "</th></tr></thead><tbody>";
  c.cmp.forEach(function (row) {
    [[t("cMove"), row.buy], [t("cJeonse"), row.jeonse], [t("cMonthly"), row.monthly]].forEach(function (it) {
      h += '<tr><td class="l">' + row.years + t("uYear") + " · " + esc(it[0]) + '</td><td class="n">' + money(it[1].cost) +
        '</td><td class="n">' + (it[1].asset ? money(it[1].asset) : "—") + '</td><td class="n">' + money(it[1].real) + "</td></tr>";
    });
  });
  h += "</tbody></table>";

  h += '<div class="p-two"><div><h2>' + esc(t("pS5")) + "</h2><table><tbody>";
  [["rYield", pct(c.yield, 2)], ["rGapYield", pct(c.gapYield, 2)], ["rGain", money(c.gainYear)], ["rRoe", pct(c.roe, 2)]].forEach(function (r) {
    h += '<tr><td class="l">' + esc(t(r[0])) + '</td><td class="n">' + r[1] + "</td></tr>";
  });
  h += "</tbody></table></div><div><h2>" + esc(t("pS6")) + "</h2><table><tbody>";
  c.parts.forEach(function (p) {
    h += '<tr><td class="l">' + esc(t(p.key)) + '</td><td class="n">' + p.v + "/" + p.max + "</td></tr>";
  });
  h += '<tr class="sum"><td class="l">' + esc(t("kScore")) + '</td><td class="n">' + c.score + "/100 · " + esc(t(c.grade)) + "</td></tr>";
  h += "</tbody></table></div></div>";

  h += "<h2>" + esc(t("pS7A")) + "</h2><table><tbody>";
  [["rPrice", comma(s.price) + " " + t("uMan")], ["rJeonse", comma(s.jeonse) + " " + t("uMan")],
   ["rEquity", comma(s.equity) + " " + t("uMan")], ["rRent", comma(s.rent) + " / " + t("uMonth")],
   ["rRateApplied", s.rate + "% · DSR " + s.dsr + "% · LTV " + s.ltv + "% · " + s.years + t("uYear")],
   ["sStation", (s.walk || "-") + " · " + t("sSchool") + " " + s.school + " · " + t("sAge") + " " + s.age]
  ].forEach(function (r) {
    h += '<tr><td class="l" style="width:40%">' + esc(t(r[0])) + '</td><td class="n">' + esc(r[1]) + "</td></tr>";
  });
  h += "</tbody></table>";
  h += '<div class="p-foot">' + esc(t("pFoot")) + "</div>";
  $("re-print").innerHTML = h;
}

function printB() {
  if (!window.__reB) return;
  var s = window.__reB.s, c = window.__reB.c;
  var addr = s.addr || t("pNoAddr");
  var h = "";
  h += '<div class="p-head"><div><span class="p-k">' + esc(t("pKicker")) + "</span><h1>" + esc(t("pTitle")) + "</h1></div>" +
    '<div class="p-meta">' + esc(t("pAddr")) + ": <b>" + esc(addr) + "</b><br>" + esc(t("pMode")) + ": " + esc(t("pModeB")) +
    "<br>" + esc(t("pPrinted")) + ": " + todayStr() + "</div></div>";
  var vTxt = c.landlock ? t("bLandlock") : c.grade === "gDanger" ? t("bDanger", { n: c.reasons.length + c.flagLabels.length }) : c.grade === "gCaution" ? t("bCaution", { n: c.reasons.length + c.flagLabels.length }) : t("bSafe");
  h += '<div class="p-verdict">' + esc(t("rTitle")) + " " + c.risk + "/100 · " + esc(t(c.grade)) + " — " + esc(vTxt) + "</div>";

  h += '<div class="p-kpi">' +
    "<div><dt>" + esc(t("rTitle")) + "</dt><dd>" + c.risk + "/100</dd></div>" +
    "<div><dt>" + esc(t("pGong")) + "</dt><dd>" + comma(c.gong) + "</dd></div>" +
    "<div><dt>" + esc(t("fFair2")) + "</dt><dd>" + comma(Math.round(c.fair)) + "</dd></div>" +
    "<div><dt>" + esc(t("fDev")) + "</dt><dd>" + signPct(c.dev) + "</dd></div>" +
    "</div>";

  h += "<h2>" + esc(t("pS7")) + "</h2><table><tbody>";
  h += '<tr><td class="l" style="width:40%">' + esc(t("rTitle")) + '</td><td class="n">' + c.risk + "/100 · " + esc(t(c.grade)) + "</td></tr>";
  h += '<tr><td class="l">' + esc(t("corrRoad")) + '</td><td class="n">' + esc(s.road === "ok" ? t("corrWhyOk") : s.road === "hyun" ? t("corrWhyHyun") : t("corrWhyNone")) + "</td></tr>";
  h += '<tr><td class="l">' + esc(t("corrShare")) + '</td><td class="n">' + esc(s.share === "share" ? t("corrWhyShare") : t("corrWhySole")) + "</td></tr>";
  h += '<tr><td class="l">' + esc(t("corrZone")) + '</td><td class="n">' + esc(c.zoneName) + " · " + esc(c.jimokName) + "</td></tr>";
  h += "</tbody></table>";
  h += "<h2>" + esc(t("pWarnHead")) + '</h2><ul class="p-ul">';
  c.reasons.forEach(function (r) {
    var txt = r.k === "rWhyGap" ? t(r.k, { x: r.x, p: r.p }) : r.t ? t(r.k, { z: r.t, j: r.t }) : t(r.k);
    h += "<li>" + esc(txt) + "</li>";
  });
  c.flagLabels.forEach(function (fl) { h += "<li>" + esc(t("rWhyFlag", { n: fl })) + "</li>"; });
  c.oks.forEach(function (k) { h += "<li>" + esc(t(k, { x: c.gapTimes.toFixed(1) })) + "</li>"; });
  h += "</ul>";

  h += "<h2>" + esc(t("pS8")) + "</h2>";
  h += '<div class="p-bars">';
  [[t("pGong"), c.gong, ""], [t("pMarket"), c.market, ""], [t("pAuction"), c.auction, ""], [t("pFair"), c.fair, ""], [t("pUpper"), c.upper, ""], [t("pOffer"), c.offer, "hot"]].forEach(function (r) {
    var w = Math.max(0, Math.min(100, r[1] / c.maxV * 100));
    h += '<div class="p-bar"><span>' + esc(r[0]) + '</span><i><b class="' + r[2] + '" style="width:' + w.toFixed(1) + '%"></b></i><em>' + comma(r[1]) + "</em></div>";
  });
  h += "</div>";
  h += "<table><thead><tr><th class=\"l\">" + esc(t("fCorrT")) + "</th><th>" + esc(t("sqm")) + "</th><th>" + esc(t("pPerPyeong")) + "</th><th>" + esc(t("pTotal")) + "</th></tr></thead><tbody>";
  [[t("pGong"), c.gong], [t("pMarket"), c.market], [t("pAuction"), c.auction], [t("pFair"), c.fair], [t("pUpper"), c.upper], [t("pOffer"), c.offer]].forEach(function (r) {
    h += '<tr><td class="l">' + esc(r[0]) + '</td><td class="n">' + comma(r[1]) + '</td><td class="n">' + comma(r[1] * PYEONG) + '</td><td class="n">' + comma(r[1] * c.area) + "</td></tr>";
  });
  h += "</tbody></table>";

  h += "<h2>" + esc(t("pS9")) + "</h2><table><tbody>";
  h += '<tr><td class="l" style="width:34%">' + esc(t("fCons")) + '</td><td class="n">' + comma(c.cons) + " " + esc(t("won")) + "/" + esc(t("sqm")) + "</td></tr>";
  h += '<tr class="sum"><td class="l">' + esc(t("fFair2")) + '</td><td class="n">' + comma(c.fair) + " " + esc(t("won")) + "/" + esc(t("sqm")) + "</td></tr>";
  h += '<tr><td class="l">' + esc(t("fUpper2")) + '</td><td class="n">' + comma(c.upper) + " " + esc(t("won")) + "/" + esc(t("sqm")) + "</td></tr>";
  h += '<tr><td class="l">' + esc(t("fDev")) + '</td><td class="n">' + signPct(c.dev) + " · " + esc(c.fVerdict === "over" ? t("fOver") : c.fVerdict === "under" ? t("fUnder") : t("fProper")) + "</td></tr>";
  h += "</tbody></table>";
  h += '<p class="p-note">' + esc(c.fVerdict === "over" ? t("fvOver", { p: Math.abs(c.dev).toFixed(0) }) : c.fVerdict === "under" ? t("fvUnderBody") : t("fvProperBody")) + "</p>";

  h += "<h2>" + esc(t("pS10")) + '</h2><p class="p-note" style="margin:0 0 1.5mm">' + esc(c.regionName) + "</p><table><tbody>";
  regionLines(s.region).forEach(function (l) {
    h += '<tr><td class="l">' + esc(l) + "</td></tr>";
  });
  h += '<tr class="sum"><td class="l">' + esc(c.planMatch ? t("nMatchYes") : t("nMatchNo", { zone: c.zoneName })) + "</td></tr>";
  h += "</tbody></table>";

  h += "<h2>" + esc(t("pS11")) + "</h2><table><tbody>";
  [[t("bInputArea"), comma(s.area) + " " + t("sqm")], [t("pGong"), comma(c.gong) + " " + t("won") + "/" + t("sqm")],
   [t("pMarket"), comma(c.market)], [t("pAuction"), comma(c.auction) + " (" + c.aucRate + "%)"],
   [t("pOffer"), comma(c.offer) + " · " + money(c.offerTotal / 10000)], [t("fCorr"), t("corrRoad") + " " + c.fRoad.toFixed(2) + " · " + t("corrShare") + " " + c.fShare.toFixed(2) + " · " + t("corrZone") + " " + c.fZone.toFixed(2)]
  ].forEach(function (r) {
    h += '<tr><td class="l" style="width:34%">' + esc(r[0]) + '</td><td class="n">' + esc(r[1]) + "</td></tr>";
  });
  h += "</tbody></table>";
  h += '<div class="p-foot">' + esc(t("pFoot")) + "</div>";
  $("re-print").innerHTML = h;
}

function currentMode() {
  var btn = document.querySelector('.re-tab[aria-selected="true"]');
  return btn && btn.getAttribute("data-mode") === "land" ? "land" : "home";
}

function doPrint() {
  if (currentMode() === "land") { renderB(); printB(); } else { renderA(); printA(); }
  try { window.print(); } catch (e) { /* 무시 */ }
}

/* ---------- 복사 ---------- */
function copyResult() {
  var mode = currentMode();
  var txt = "";
  if (mode === "home" && window.__reA) {
    var s = window.__reA.s, c = window.__reA.c;
    txt = [t("pTitle"), (s.addr || t("noAddr")), "",
      t("kJeonseRate") + ": " + pct(c.jeonseRate),
      t("kGap") + ": " + money(c.gap),
      t("kLoan") + ": " + money(c.loanMax),
      t("kMonth") + ": " + money(c.monthEq),
      t("kNeed") + ": " + money(c.need),
      t("kShort") + ": " + money(c.shortfall),
      t("kRent") + ": " + pct(c.yield),
      t("kScore") + ": " + c.score + "/100",
      "", "insightbriefnews.com/realestate.html"].join("\n");
  } else if (window.__reB) {
    var sb = window.__reB.s, cb = window.__reB.c;
    txt = [t("pTitle"), (sb.addr || t("noAddr")), "",
      t("rTitle") + ": " + cb.risk + "/100 · " + t(cb.grade),
      t("pGong") + ": " + wonSqm(cb.gong),
      t("pMarket") + ": " + wonSqm(cb.market),
      t("pAuction") + ": " + wonSqm(cb.auction),
      t("pOffer") + ": " + wonSqm(cb.offer),
      t("fCons") + ": " + wonSqm(cb.cons),
      t("fFair2") + ": " + wonSqm(cb.fair),
      t("fUpper2") + ": " + wonSqm(cb.upper),
      t("fDev") + ": " + signPct(cb.dev),
      "", "insightbriefnews.com/realestate.html"].join("\n");
  }
  if (!txt) return;
  function fallback() {
    var ta = document.createElement("textarea");
    ta.value = txt; ta.style.position = "fixed"; ta.style.left = "-9999px";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); } catch (e) { /* 무시 */ }
    document.body.removeChild(ta);
    toast(t("toastCopy"));
  }
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(txt).then(function () { toast(t("toastCopy")); }, fallback);
  } else fallback();
}

var toastTimer = null;
function toast(msg) {
  var el = $("re-toast");
  if (!el) return;
  el.textContent = msg;
  el.classList.add("is-on");
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(function () { el.classList.remove("is-on"); }, 2400);
}

/* ---------- 탭 ---------- */
function setMode(mode, push) {
  var tabs = document.querySelectorAll(".re-tab");
  for (var i = 0; i < tabs.length; i++) {
    var on = tabs[i].getAttribute("data-mode") === mode;
    tabs[i].setAttribute("aria-selected", on ? "true" : "false");
    tabs[i].setAttribute("tabindex", on ? "0" : "-1");
  }
  var panels = document.querySelectorAll(".re-panel");
  for (var j = 0; j < panels.length; j++) {
    panels[j].hidden = panels[j].getAttribute("data-panel-mode") !== mode;
  }
  if (push) {
    try { history.replaceState(null, "", mode === "land" ? "#land" : "#home"); } catch (e) { /* 무시 */ }
  }
  if (mode === "land") renderB(); else renderA();
}

/* ---------- 프리셋 ---------- */
var PRESETS = [
  { key: "mapo", addr: { ko: "서울 마포구 아현동", en: "Ahyeon-dong, Mapo-gu, Seoul", zh: "首尔麻浦区阿岘洞", ja: "ソウル麻浦区阿峴洞" },
    price: 112000, jeonse: 66000, deposit: 30000, rent: 145, equity: 45000, income: 7000, rate: 4.2, stress: 3.0, walk: 6, school: "high", size: "mid", age: "old" },
  { key: "daechi", addr: { ko: "서울 강남구 대치동", en: "Daechi-dong, Gangnam-gu, Seoul", zh: "首尔江南区大峙洞", ja: "ソウル江南区大峙洞" },
    price: 245000, jeonse: 120000, deposit: 50000, rent: 250, equity: 90000, income: 9000, rate: 4.2, stress: 3.0, walk: 9, school: "high", size: "big", age: "old" },
  { key: "bundang", addr: { ko: "경기 성남시 분당구 정자동", en: "Jeongja-dong, Bundang-gu, Seongnam", zh: "京畿城南市盆唐区亭子洞", ja: "京畿城南市盆唐区亭子洞" },
    price: 152000, jeonse: 82000, deposit: 40000, rent: 175, equity: 60000, income: 8000, rate: 4.2, stress: 3.0, walk: 7, school: "high", size: "big", age: "mid" },
  { key: "beomeo", addr: { ko: "대구 수성구 범어동", en: "Beomeo-dong, Suseong-gu, Daegu", zh: "大邱寿城区泛鱼洞", ja: "大邱寿城区泛魚洞" },
    price: 92000, jeonse: 48000, deposit: 20000, rent: 110, equity: 38000, income: 6000, rate: 4.2, stress: 0.75, walk: 8, school: "high", size: "mid", age: "young" },
  { key: "songdo", addr: { ko: "인천 연수구 송도동", en: "Songdo-dong, Yeonsu-gu, Incheon", zh: "仁川延寿区松岛洞", ja: "仁川延寿区松島洞" },
    price: 88000, jeonse: 45000, deposit: 20000, rent: 115, equity: 35000, income: 7000, rate: 4.2, stress: 3.0, walk: 10, school: "mid", size: "big", age: "new" },
  { key: "dunsan", addr: { ko: "대전 서구 둔산동", en: "Dunsan-dong, Seo-gu, Daejeon", zh: "大田西区屯山洞", ja: "大田西区屯山洞" },
    price: 76000, jeonse: 39000, deposit: 15000, rent: 95, equity: 30000, income: 5500, rate: 4.2, stress: 0.75, walk: 11, school: "mid", size: "mid", age: "old" }
];

function applyPreset(p) {
  var set = function (id, v) { var el = $(id); if (el) el.value = v; };
  set("a-addr", p.addr[LANG] || p.addr.ko);
  set("a-price", p.price);
  set("a-jeonse", p.jeonse);
  set("a-deposit", p.deposit);
  set("a-rent", p.rent);
  set("a-equity", p.equity);
  set("a-income", p.income);
  set("a-rate", p.rate);
  set("a-stress", p.stress);
  set("a-walk", p.walk);
  set("a-school", p.school);
  set("a-size", p.size);
  set("a-age", p.age);
  var btns = document.querySelectorAll(".re-preset");
  for (var i = 0; i < btns.length; i++) btns[i].classList.toggle("is-on", btns[i].getAttribute("data-preset") === p.key);
  renderA();
}

/* ---------- 토지 예시 ---------- */
var LAND_EXAMPLE_ADDR = {
  ko: "경기 ○○시 ○○읍 ○○리 123-4",
  en: "123-4, ○○-ri, ○○-eup, ○○-si, Gyeonggi",
  zh: "京畿 ○○市 ○○邑 ○○里 123-4",
  ja: "京畿 ○○市 ○○邑 ○○里 123-4"
};

function applyLandExample() {
  var set = function (id, v) { var el = $(id); if (el) el.value = v; };
  set("b-addr", LAND_EXAMPLE_ADDR[LANG] || LAND_EXAMPLE_ADDR.ko);
  set("b-jimok", "imya");
  set("b-zone", "gyehoek");
  set("b-share", "sole");
  set("b-road", "ok");
  set("b-region", "sudogwon");
  set("b-area", 1650);
  set("b-gongsi", 45000);
  set("b-market", "");
  set("b-aucrate", 70);
  set("b-auction", "");
  set("b-offer", 220000);
  set("b-offertotal", "");
  set("b-gfactor", 1.7);
}

/* ---------- 초기화 ---------- */
function resetAll() {
  var ids = ["a-addr", "a-price", "a-jeonse", "a-deposit", "a-rent", "a-equity", "a-income",
    "a-rate", "a-stress", "a-cap", "a-acq", "a-broker", "a-reg", "a-walk", "a-growth",
    "b-addr", "b-gongsi", "b-market", "b-auction", "b-offer", "b-offertotal", "b-area"];
  ids.forEach(function (id) { var el = $(id); if (el) el.value = ""; });
  var sel = ["a-years", "a-houses", "a-ltv", "a-dsr", "a-school", "a-size", "a-age",
    "b-jimok", "b-zone", "b-share", "b-road", "b-region", "b-aucrate", "b-gfactor", "a-holdtax", "a-alt", "a-move"];
  var defaults = { "a-years": "30", "a-houses": "0", "a-ltv": "70", "a-dsr": "40", "a-school": "mid", "a-size": "mid", "a-age": "mid",
    "b-jimok": "daeji", "b-zone": "jugeo", "b-share": "sole", "b-road": "ok", "b-region": "sudogwon", "b-aucrate": "70", "b-gfactor": "1.7",
    "a-holdtax": "0.15", "a-alt": "3", "a-move": "200" };
  sel.forEach(function (id) { var el = $(id); if (el) el.value = defaults[id] || ""; });
  var boxes = document.querySelectorAll('input[name="b-flag"]');
  for (var i = 0; i < boxes.length; i++) {
    boxes[i].checked = false;
    var lab = boxes[i].closest(".re-check");
    if (lab) lab.classList.remove("is-on");
  }
  var btns = document.querySelectorAll(".re-preset");
  for (var j = 0; j < btns.length; j++) btns[j].classList.remove("is-on");
  renderA(); renderB();
  toast(t("toastReset"));
}

function boot() {
  if (!$("a-out") || !$("b-out")) return;

  /* 탭 */
  var tabs = document.querySelectorAll(".re-tab");
  for (var i = 0; i < tabs.length; i++) {
    tabs[i].addEventListener("click", function () { setMode(this.getAttribute("data-mode"), true); });
    tabs[i].addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        e.preventDefault();
        var next = this.getAttribute("data-mode") === "home" ? "land" : "home";
        setMode(next, true);
        var tb = document.querySelector('.re-tab[data-mode="' + next + '"]');
        if (tb) tb.focus();
      }
    });
  }

  /* 프리셋 */
  var pb = document.querySelectorAll(".re-preset");
  for (var k = 0; k < pb.length; k++) {
    pb[k].addEventListener("click", function () {
      var key = this.getAttribute("data-preset");
      for (var m = 0; m < PRESETS.length; m++) if (PRESETS[m].key === key) applyPreset(PRESETS[m]);
    });
  }

  /* 입력 → 재계산 */
  var aIds = ["a-addr", "a-price", "a-jeonse", "a-deposit", "a-rent", "a-equity", "a-income",
    "a-rate", "a-years", "a-houses", "a-ltv", "a-dsr", "a-stress", "a-cap", "a-acq", "a-broker", "a-reg",
    "a-walk", "a-school", "a-size", "a-age", "a-holdtax", "a-growth", "a-alt", "a-move"];
  aIds.forEach(function (id) {
    var el = $(id);
    if (!el) return;
    el.addEventListener("input", function () { renderA(); });
    el.addEventListener("change", function () { renderA(); });
  });
  var bIds = ["b-addr", "b-jimok", "b-zone", "b-share", "b-road", "b-region", "b-area",
    "b-gongsi", "b-market", "b-aucrate", "b-auction", "b-offer", "b-offertotal", "b-gfactor"];
  bIds.forEach(function (id) {
    var el = $(id);
    if (!el) return;
    el.addEventListener("input", function () { renderB(); });
    el.addEventListener("change", function () { renderB(); });
  });
  var boxes = document.querySelectorAll('input[name="b-flag"]');
  for (var q = 0; q < boxes.length; q++) {
    boxes[q].addEventListener("change", function () {
      var lab = this.closest(".re-check");
      if (lab) lab.classList.toggle("is-on", this.checked);
      renderB();
    });
  }

  /* 버튼 */
  var pr = $("re-print-btn"), cp = $("re-copy-btn"), rs = $("re-reset-btn");
  if (pr) pr.addEventListener("click", doPrint);
  if (cp) cp.addEventListener("click", copyResult);
  if (rs) rs.addEventListener("click", resetAll);

  /* 인쇄 직전 리포트 갱신 */
  window.addEventListener("beforeprint", function () {
    if (currentMode() === "land") { renderB(); printB(); } else { renderA(); printA(); }
  });

  /* 시작: 해시에 따라 모드 선택 */
  var mode = (location.hash === "#land") ? "land" : "home";
  applyLandExample();
  if (mode === "home") {
    /* 예시 값으로 바로 결과가 보이도록 아현동 프리셋을 채웁니다 */
    applyPreset(PRESETS[0]);
  } else {
    renderA(); renderB();
  }
  setMode(mode, false);
  renderB();
  printA(); printB();
}

if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
else boot();
})();
