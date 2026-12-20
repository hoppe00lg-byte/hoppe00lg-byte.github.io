/* =========================================================
   INSIGHT BRIEF — 월세 세액공제 계산기 (rent-credit)
   · 입력: 총급여·근로 외 종합소득, 신청 유형(세대주·세대원·배우자),
           주택 요건, 무주택·전입·계약 명의, 월세액·계약기간·전입신고일,
           (선택) 배우자 월세액, 청년 여부
   · 출력: 소득·주택·세대·주소 요건 판정, 2026년 임차일수 일할 월세,
           한도(2026년 1,000만 원) 적용 공제대상 월세, 공제율 17%/15%,
           세액공제·지방소득세 포함 절감액, 2027년 지급분 개정안(1,400만 원) 비교
   · 근거: 조세특례제한법 제95조의2(현행 시행 2026.9.18, 법률 제21467호)
           같은 법 시행령 제95조(시행 2026.12.3, 대통령령 제36902호)
           2026.12.2 국회 본회의 통과 개정안(의안 2223419, 2027.1.1 시행 예정·공포 전)
           국세청 연말정산 종합 안내(월세액 세액공제)
   · 모든 계산은 브라우저 안에서만 합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 법정 기준값 ---------- */
  var LAW = {
    maxGross: 80000000,       /* 총급여 8,000만 원 이하 */
    maxTotal: 70000000,       /* 종합소득금액 7,000만 원 이하 */
    hiGross: 55000000,        /* 17% 우대: 총급여 5,500만 원 이하 */
    hiTotal: 45000000,        /* 17% 우대: 종합소득금액 4,500만 원 이하 */
    rateHi: 0.17,
    rateLo: 0.15,
    cap2026: 10000000,        /* 2026년 귀속 한도 1,000만 원 (제95조의2 제1항 단서) */
    cap2027: 14000000,        /* 2027.1.1 지급분부터 1,400만 원 (12.2 통과안) */
    local: 0.10,              /* 지방소득세 10% */
    yearStart: Date.UTC(2026, 0, 1),
    yearEnd: Date.UTC(2026, 11, 31)
  };

  /* ---------- 근로소득공제 (소득세법 제47조 제1항) ---------- */
  function laborDeduction(g) {
    if (g <= 0) return 0;
    var d;
    if (g <= 5000000) d = g * 0.70;
    else if (g <= 15000000) d = 3500000 + (g - 5000000) * 0.40;
    else if (g <= 45000000) d = 7500000 + (g - 15000000) * 0.15;
    else if (g <= 100000000) d = 12000000 + (g - 45000000) * 0.05;
    else d = 14750000 + (g - 100000000) * 0.02;
    if (d > 20000000) d = 20000000;
    return Math.floor(d);
  }

  /* ---------- 날짜 ---------- */
  function parseDate(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || '').trim());
    if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]);
    return isNaN(t) ? null : t;
  }
  function addDays(t, n) { return t + n * 86400000; }
  function daysInclusive(a, b) { return b >= a ? Math.round((b - a) / 86400000) + 1 : 0; }

  var T = {
    ko: {
      won: '{v}원', pct: '{v}%', dash: '—',
      kRent: '공제대상 월세액', sRent: '한도 적용 후',
      kCredit: '세액공제액 (소득세)', sCredit: '종합소득산출세액에서 공제',
      kSave: '절감 세액', sSave: '지방소득세 10% 포함',
      kRate: '적용 공제율', sRate: '총급여·종합소득 기준',
      sRateHi: '총급여 5,500만 원 이하 · 종합소득금액 4,500만 원 이하',
      sRateLo: '총급여 8,000만 원 이하 · 종합소득금액 7,000만 원 이하',
      sRateNone: '소득 요건 초과 — 대상 아님',
      stIncome: '① 소득 요건', stHouse: '② 주택 요건', stFamily: '③ 무주택·세대 요건',
      stAddr: '④ 주소·계약 요건', stDays: '⑤ 임차일수 일할',
      pass: '충족', fail: '미충족', check: '확인 필요',
      dIncomeHi: '총급여 {g} · 종합소득금액 {t} → 17%',
      dIncomeLo: '총급여 {g} · 종합소득금액 {t} → 15%',
      dIncomeNo: '총급여 {g} · 종합소득금액 {t} — 기준 초과',
      dHouseOk: '국민주택규모(85㎡) 또는 기준시가 4억 원 이하',
      dHouseKids: '자녀·손자녀 3명 이상 — 100㎡ 이하 또는 4억 원 이하',
      dHouseNo: '면적·기준시가 요건 미충족',
      dFamilyHead: '12월 31일 기준 무주택 세대주',
      dFamilyMember: '세대주가 주택 공제를 받지 않는 무주택 세대원',
      dFamilySpouse: '무주택 세대주의 배우자 — 주소지 다른 시·군·구',
      dFamilyNo: '12월 31일 기준 무주택 요건 미충족',
      dAddrOk: '전입신고 주소 = 계약서 주소 · 본인(기본공제대상자) 명의',
      dAddrNo: '주소 일치 또는 계약 명의 요건 미충족',
      dSpouseNo: '배우자 주소지 요건(다른 시·군·구, 같은 주소 직계존비속 무주택) 미충족',
      dDays: '{d}일 임차 — 올해 월세 {v}',
      dDaysZero: '2026년 임차일수 0일 — 계산할 월세가 없습니다',
      dDaysClamp: '계약기간·전입신고일을 2026년(1.1~12.31)과 겹치는 날만 셉니다.',
      dSpouseNote: '배우자 월세 별도 반영',
      thHead: ['단계', '금액', '계산·근거'],
      r1: '① 올해 월세 (연 환산 후 임차일수 일할)',
      r1d: '월세 {m} × 12 × {d}일 ÷ 365 = {v}',
      r2: '② 공제대상 월세 (2026년 한도 1,000만 원)',
      r2d: '한도 이내 {v}',
      r2cut: '한도 초과 {cut}은 공제 계산에서 제외',
      rSpouse: '③ 배우자 몫 공제대상 월세 (세대주와 합산 1,000만 원 한도)',
      rSpouseD: '배우자 월세 {m} 가운데 합산 한도 안에서 인정 {v}',
      rRate: '④ 적용 공제율',
      rRateD: '총급여 {g} · 종합소득금액 {t}',
      rCredit: '⑤ 세액공제액 (소득세)',
      rCreditD: '공제대상 월세 {b} × {r}%',
      rLocal: '⑥ 지방소득세 (소득세 공제액의 10%)',
      rLocalD: '소득세 공제액 × 10%',
      rTotal: '⑦ 합계 절감액 (지방소득세 포함)',
      rTotalD: '연말정산 때 줄어드는 세금',
      rNext: '참고 — 2027년 지급분 개정안 (한도 1,400만 원)',
      rNextD: '한도 {cap} 기준 공제대상 {b} · 세액공제 {c} ({r}%)',
      rNextNote: '2026.12.2 국회 본회의 통과안 · 2027.1.1 시행 예정(공포 전)',
      rZero: '공제 없음',
      vNoIncome: '<b>소득 요건을 넘어 대상이 아닙니다.</b> 총급여 {g}, 종합소득금액 {t}입니다. 기준은 총급여 8,000만 원(종합소득금액 7,000만 원) 이하입니다. 총급여가 기준을 넘어도 다른 소득이 없으면 종합소득금액은 근로소득금액(총급여 − 근로소득공제)으로 계산합니다.',
      vNoHouse: '<b>주택 요건을 넘어 대상이 아닙니다.</b> 국민주택규모(전용 85㎡ 이하, 수도권 외 읍·면 100㎡ 이하)이거나 기준시가 4억 원 이하 주택이어야 합니다. 사글세·오피스텔·고시원도 요건을 갖추면 포함됩니다.',
      vNoOwn: '<b>무주택 요건이 맞지 않습니다.</b> 과세기간 종료일(2026년 12월 31일) 기준 주택을 소유한 세대는 월세 세액공제를 받을 수 없습니다.',
      vNoAddr: '<b>주소·계약 요건을 확인하세요.</b> 임대차계약서 주소지와 주민등록표 등본 주소지(전입신고)가 같아야 하고, 계약은 본인 또는 기본공제대상자 명의여야 합니다. 전입신고를 늦게 했다면 전입한 날부터의 월세만 공제됩니다.',
      vNoSpouse: '<b>배우자 공제 요건이 빠졌습니다.</b> 세대주 주소지와 배우자 주소지가 다른 시·군·자치구여야 하고, 배우자와 같은 주소지에 사는 직계존비속·형제자매가 주택을 소유하지 않아야 합니다(시행령 제95조 제5항).',
      vNoDays: '<b>임차일수가 없습니다.</b> 계약기간과 전입신고일이 2026년과 겹치지 않아 공제대상 월세가 0원입니다. 날짜를 다시 확인하세요.',
      vOk: '<b>공제 가능합니다.</b> 공제대상 월세 {b}(한도 적용 후)에 공제율 {r}%를 곱해 소득세 {c}을 뺍니다. 지방소득세 10%까지 더하면 <b>{s}</b>이 줄어듭니다.',
      vCut: ' 한도(1,000만 원)를 넘는 {cut}은 공제 계산에서 빠졌습니다.',
      vSpouseNote: ' 세대주 몫 {o}, 배우자 몫 {sp}을 합산 한도 안에서 계산했습니다.',
      vZeroTax: ' 다만 낼 세금(산출세액)보다 공제액이 크면 낼 세금까지만 공제됩니다.',
      vNext: '2027년 1월 1일 이후 지급하는 월세부터 한도가 1,400만 원으로 오릅니다(2026.12.2 국회 통과안). 같은 조건이면 2027년 지급분 세액공제는 {c}, 지방소득세 포함 {s}입니다.',
      vNextYouth: ' 청년(2027~2029년 지급분)은 소득 구간과 관계없이 17%가 적용됩니다(개정안 — 청년 범위는 시행령에서 정하며 정부안 설명은 만 15~34세).',
      vNextSame: ' 2027년 개정안에서도 같은 한도·공제율이면 공제액은 같습니다.',
      loanNote: '총급여 {g} → 근로소득공제 {d} → 근로소득금액 {l} · 근로 외 종합소득 {o} 합계 {t}',
      dateBad: '날짜 형식을 확인하세요(연-월-일).'
    },
    en: {
      won: '₩{v}', pct: '{v}%', dash: '—',
      kRent: 'Qualifying monthly rent', sRent: 'After the annual cap',
      kCredit: 'Tax credit (income tax)', sCredit: 'Deducted from income tax',
      kSave: 'Tax saved', sSave: 'Including 10% local income tax',
      kRate: 'Credit rate', sRate: 'Based on gross salary and total income',
      sRateHi: 'Gross salary ≤ ₩55m · total income ≤ ₩45m',
      sRateLo: 'Gross salary ≤ ₩80m · total income ≤ ₩70m',
      sRateNone: 'Income above the limit — not eligible',
      stIncome: '① Income test', stHouse: '② Home test', stFamily: '③ Homeownership & household',
      stAddr: '④ Address & contract', stDays: '⑤ Pro-rated rental days',
      pass: 'Met', fail: 'Not met', check: 'Check',
      dIncomeHi: 'Gross {g} · total income {t} → 17%',
      dIncomeLo: 'Gross {g} · total income {t} → 15%',
      dIncomeNo: 'Gross {g} · total income {t} — above the limit',
      dHouseOk: 'National housing size (≤85㎡) or official value ≤ ₩400m',
      dHouseKids: '3+ children/grandchildren — ≤100㎡ or ≤ ₩400m',
      dHouseNo: 'Size / official value test not met',
      dFamilyHead: 'Head of a household owning no home on Dec 31',
      dFamilyMember: 'Household member when the head claims no housing deduction',
      dFamilySpouse: 'Spouse of the head — lives in another city/county/district',
      dFamilyNo: 'No-home requirement not met on Dec 31',
      dAddrOk: 'Registered address = contract address · in your (dependant’s) name',
      dAddrNo: 'Address match or contract name not met',
      dSpouseNo: 'Spouse address test not met (other city/county/district, relatives there own no home)',
      dDays: '{d} days rented — rent {v} this year',
      dDaysZero: '0 rental days in 2026 — no rent to count',
      dDaysClamp: 'Only days overlapping 2026 (Jan 1–Dec 31) are counted.',
      dSpouseNote: 'Spouse rent included separately',
      thHead: ['Step', 'Amount', 'Basis'],
      r1: '① This year’s rent (annualised, then pro-rated by days)',
      r1d: 'Rent {m} × 12 × {d} days ÷ 365 = {v}',
      r2: '② Qualifying rent (2026 cap ₩10,000,000)',
      r2d: 'Within the cap: {v}',
      r2cut: '{cut} above the cap is excluded',
      rSpouse: '③ Spouse’s qualifying rent (combined ₩10m cap with the head)',
      rSpouseD: 'Of the spouse’s rent {m}, {v} fits inside the combined cap',
      rRate: '④ Credit rate',
      rRateD: 'Gross {g} · total income {t}',
      rCredit: '⑤ Tax credit (income tax)',
      rCreditD: 'Qualifying rent {b} × {r}%',
      rLocal: '⑥ Local income tax (10% of the credit)',
      rLocalD: 'Income tax credit × 10%',
      rTotal: '⑦ Total tax saved (incl. local tax)',
      rTotalD: 'Lower tax bill in the year-end settlement',
      rNext: 'For reference — 2027 payments under the amendment (₩14m cap)',
      rNextD: 'Cap {cap}: qualifying rent {b} · credit {c} ({r}%)',
      rNextNote: 'Passed by the National Assembly on Dec 2, 2026 · effective Jan 1, 2027 (not yet promulgated)',
      rZero: 'No credit',
      vNoIncome: '<b>Above the income limit — not eligible.</b> Gross salary {g}, total income {t}. The limits are gross salary ₩80m (total income ₩70m). Total income is wage income (gross minus the wage income deduction) plus other income.',
      vNoHouse: '<b>Home test not met.</b> The home must be national housing size (≤85㎡; ≤100㎡ in rural eup/myeon) or have an official value of ₩400m or less. Officetels, gosiwon and monthly-payment rooms count if they meet the test.',
      vNoOwn: '<b>No-home requirement not met.</b> A household that owns a home on Dec 31 of the tax year cannot claim the monthly rent tax credit.',
      vNoAddr: '<b>Check the address and contract requirements.</b> The lease address and the resident-registration address must match, and the contract must be in your name or that of a basic-deduction dependant. If you registered late, only rent paid after registration counts.',
      vNoSpouse: '<b>The spouse’s requirements are not met.</b> The spouse must live in a different city/county/district from the household head, and relatives living with the spouse must own no home (Enforcement Decree Art. 95(5)).',
      vNoDays: '<b>No rental days.</b> The contract period and registration date do not overlap 2026, so qualifying rent is ₩0. Check the dates.',
      vOk: '<b>You can claim the credit.</b> Qualifying rent {b} (after the cap) × {r}% gives an income tax credit of {c}. With the 10% local income tax, <b>{s}</b> is saved.',
      vCut: ' {cut} above the ₩10m cap was excluded.',
      vSpouseNote: ' Head’s share {o} and spouse’s share {sp} were counted within the combined cap.',
      vZeroTax: ' If the credit exceeds your income tax, only the tax due is credited.',
      vNext: 'For rent paid from Jan 1, 2027, the cap rises to ₩14m (bill passed Dec 2, 2026). Under the same conditions the 2027 credit would be {c}, or {s} including local tax.',
      vNextYouth: ' For young workers (2027–2029 payments), 17% applies regardless of income bracket (amendment; age range to be set by decree, government draft 15–34).',
      vNextSame: ' Under the 2027 amendment the credit is the same if the cap and rate do not change.',
      loanNote: 'Gross {g} → wage deduction {d} → wage income {l} · other income {o} → total {t}',
      dateBad: 'Check the date format (YYYY-MM-DD).'
    },
    zh: {
      won: '{v}韩元', pct: '{v}%', dash: '—',
      kRent: '可扣除月租额', sRent: '适用上限后',
      kCredit: '税额扣除（所得税）', sCredit: '从综合所得税额中扣除',
      kSave: '节税额', sSave: '含地方所得税10%',
      kRate: '适用扣除率', sRate: '按总年薪·综合所得',
      sRateHi: '总年薪 ≤ 5,500万 · 综合所得 ≤ 4,500万',
      sRateLo: '总年薪 ≤ 8,000万 · 综合所得 ≤ 7,000万',
      sRateNone: '超过所得标准 — 不适用',
      stIncome: '① 所得条件', stHouse: '② 住房条件', stFamily: '③ 无房·家庭条件',
      stAddr: '④ 地址·合同条件', stDays: '⑤ 租住天数折算',
      pass: '满足', fail: '不满足', check: '需确认',
      dIncomeHi: '总年薪 {g} · 综合所得 {t} → 17%',
      dIncomeLo: '总年薪 {g} · 综合所得 {t} → 15%',
      dIncomeNo: '总年薪 {g} · 综合所得 {t} — 超过标准',
      dHouseOk: '国民住宅规模（85㎡以下）或公告价4亿韩元以下',
      dHouseKids: '子女·孙子女3人以上 — 100㎡以下或4亿韩元以下',
      dHouseNo: '面积·公告价条件不满足',
      dFamilyHead: '12月31日基准无住房户主',
      dFamilyMember: '户主不享受住房相关扣除的无房家庭成员',
      dFamilySpouse: '无房户主的配偶 — 居住在其他市·郡·区',
      dFamilyNo: '12月31日基准无房条件不满足',
      dAddrOk: '迁入登记地址 = 合同地址 · 本人（基本扣除对象）名义',
      dAddrNo: '地址一致或合同名义条件不满足',
      dSpouseNo: '配偶地址条件不满足（不同市·郡·区，同址直系尊卑属无房）',
      dDays: '租住 {d}天 — 今年月租 {v}',
      dDaysZero: '2026年租住天数0天 — 无可计算月租',
      dDaysClamp: '仅计算与2026年（1月1日–12月31日）重叠的天数。',
      dSpouseNote: '另行计入配偶月租',
      thHead: ['步骤', '金额', '计算·依据'],
      r1: '① 今年月租（年化后按租住天数折算）',
      r1d: '月租 {m} × 12 × {d}天 ÷ 365 = {v}',
      r2: '② 可扣除月租（2026年上限1,000万韩元）',
      r2d: '上限以内 {v}',
      r2cut: '超过上限的 {cut} 不计入扣除',
      rSpouse: '③ 配偶部分可扣除月租（与户主合计1,000万韩元上限）',
      rSpouseD: '配偶月租 {m} 中在合计上限内认可 {v}',
      rRate: '④ 适用扣除率',
      rRateD: '总年薪 {g} · 综合所得 {t}',
      rCredit: '⑤ 税额扣除（所得税）',
      rCreditD: '可扣除月租 {b} × {r}%',
      rLocal: '⑥ 地方所得税（所得税扣除额的10%）',
      rLocalD: '所得税扣除额 × 10%',
      rTotal: '⑦ 合计节税额（含地方所得税）',
      rTotalD: '年末汇算时减少的税额',
      rNext: '参考 — 2027年支付部分修订案（上限1,400万韩元）',
      rNextD: '上限 {cap} 基准可扣除 {b} · 税额扣除 {c}（{r}%）',
      rNextNote: '2026年12月2日国会全体会议通过案 · 2027年1月1日施行预定（尚未公布）',
      rZero: '无扣除',
      vNoIncome: '<b>超过所得标准，不适用。</b> 总年薪 {g}，综合所得 {t}。标准为总年薪8,000万韩元（综合所得7,000万韩元）以下。综合所得 = 工资所得（总年薪 − 工资所得扣除）+ 其他所得。',
      vNoHouse: '<b>超过住房条件，不适用。</b> 须为国民住宅规模（专用85㎡以下，首都圈外邑·面100㎡以下）或公告价4亿韩元以下住房。写字楼、考试院等符合条件亦包含在内。',
      vNoOwn: '<b>无房条件不符。</b> 课税期间结束日（12月31日）拥有住房的家庭不能享受月租税额扣除。',
      vNoAddr: '<b>请确认地址·合同条件。</b> 租赁合同地址与居民登记地址（迁入登记）须一致，合同须以本人或基本扣除对象名义签订。迁入登记滞后的，仅从迁入日起的月租可扣除。',
      vNoSpouse: '<b>缺少配偶扣除条件。</b> 户主与配偶住址须属于不同市·郡·自治区，且与配偶同住的直系尊卑属·兄弟姐妹不得拥有住房（施行令第95条第5项）。',
      vNoDays: '<b>没有租住天数。</b> 合同期间与迁入登记日未与2026年重叠，可扣除月租为0韩元。请重新确认日期。',
      vOk: '<b>可以扣除。</b> 可扣除月租 {b}（适用上限后）× 扣除率 {r}%，可减所得税 {c}。加上地方所得税10%，共减少 <b>{s}</b>。',
      vCut: ' 超过上限（1,000万韩元）的 {cut} 不计入扣除。',
      vSpouseNote: ' 户主部分 {o}、配偶部分 {sp} 已在合计上限内计算。',
      vZeroTax: ' 但扣除额大于应纳税额（算出税额）时，仅扣除至应纳税额。',
      vNext: '从2027年1月1日以后支付的月租起，上限提高至1,400万韩元（2026.12.2国会通过案）。相同条件下2027年支付部分的税额扣除为 {c}，含地方所得税为 {s}。',
      vNextYouth: ' 青年（2027~2029年支付部分）不论所得区间均适用17%（修订案 — 青年范围由施行令规定，政府案说明为15~34岁）。',
      vNextSame: ' 2027年修订案若上限·扣除率不变，则扣除额相同。',
      loanNote: '总年薪 {g} → 工资所得扣除 {d} → 工资所得 {l} · 其他所得 {o} 合计 {t}',
      dateBad: '请确认日期格式（年-月-日）。'
    },
    ja: {
      won: '{v}ウォン', pct: '{v}%', dash: '—',
      kRent: '控除対象の家賃', sRent: '上限適用後',
      kCredit: '税額控除（所得税）', sCredit: '総合所得税額から控除',
      kSave: '節税額', sSave: '住民所得税10%を含む',
      kRate: '適用控除率', sRate: '総給与·総合所得基準',
      sRateHi: '総給与 ≤ 5,500万 · 総合所得 ≤ 4,500万',
      sRateLo: '総給与 ≤ 8,000万 · 総合所得 ≤ 7,000万',
      sRateNone: '所得基準超え — 対象外',
      stIncome: '① 所得要件', stHouse: '② 住宅要件', stFamily: '③ 無住宅·世帯要件',
      stAddr: '④ 住所·契約要件', stDays: '⑤ 入居日数按分',
      pass: '満たす', fail: '満たさない', check: '要確認',
      dIncomeHi: '総給与 {g} · 総合所得 {t} → 17%',
      dIncomeLo: '総給与 {g} · 総合所得 {t} → 15%',
      dIncomeNo: '総給与 {g} · 総合所得 {t} — 基準超え',
      dHouseOk: '国民住宅規模（85㎡以下）または公示価格4億ウォン以下',
      dHouseKids: '子·孫3人以上 — 100㎡以下または4億ウォン以下',
      dHouseNo: '面積·公示価格の要件を満たさない',
      dFamilyHead: '12月31日時点の無住宅世帯主',
      dFamilyMember: '世帯主が住宅控除を受けない無住宅世帯員',
      dFamilySpouse: '無住宅世帯主の配偶者 — 住所が別の市·郡·区',
      dFamilyNo: '12月31日時点の無住宅要件を満たさない',
      dAddrOk: '転入届住所 = 契約書住所 · 本人（基礎控除対象者）名義',
      dAddrNo: '住所一致または契約名義の要件を満たさない',
      dSpouseNo: '配偶者の住所要件（別市·郡·区、同居の直系尊卑属は無住宅）を満たさない',
      dDays: '{d}日入居 — 今年の家賃 {v}',
      dDaysZero: '2026年の入居日数0日 — 計算する家賃なし',
      dDaysClamp: '2026年（1月1日〜12月31日）と重なる日数のみを数えます。',
      dSpouseNote: '配偶者の家賃を別途反映',
      thHead: ['段階', '金額', '計算·根拠'],
      r1: '① 今年の家賃（年換算後、入居日数で按分）',
      r1d: '家賃 {m} × 12 × {d}日 ÷ 365 = {v}',
      r2: '② 控除対象の家賃（2026年上限1,000万ウォン）',
      r2d: '上限以内 {v}',
      r2cut: '上限を超える {cut} は控除計算から除外',
      rSpouse: '③ 配偶者分の控除対象家賃（世帯主と合算1,000万ウォン上限）',
      rSpouseD: '配偶者の家賃 {m} のうち合算上限内で認められる {v}',
      rRate: '④ 適用控除率',
      rRateD: '総給与 {g} · 総合所得 {t}',
      rCredit: '⑤ 税額控除（所得税）',
      rCreditD: '控除対象家賃 {b} × {r}%',
      rLocal: '⑥ 住民所得税（所得税控除額の10%）',
      rLocalD: '所得税控除額 × 10%',
      rTotal: '⑦ 合計節税額（住民所得税を含む）',
      rTotalD: '年末調整で減る税額',
      rNext: '参考 — 2027年支給分の改正案（上限1,400万ウォン）',
      rNextD: '上限 {cap} 基準の控除対象 {b} · 税額控除 {c}（{r}%）',
      rNextNote: '2026.12.2 国会本会議通過案 · 2027.1.1 施行予定（公布前）',
      rZero: '控除なし',
      vNoIncome: '<b>所得基準を超え対象外です。</b> 総給与 {g}、総合所得 {t}。基準は総給与8,000万ウォン（総合所得7,000万ウォン）以下です。総合所得は勤労所得（総給与 − 勤労所得控除）にその他所得を足した額です。',
      vNoHouse: '<b>住宅要件を超え対象外です。</b> 国民住宅規模（専用85㎡以下、首都圏外の邑·面100㎡以下）または公示価格4億ウォン以下でなければなりません。オフィステル・考試院なども要件を満たせば含まれます。',
      vNoOwn: '<b>無住宅要件が合いません。</b> 課税期間終了日（12月31日）に住宅を所有する世帯は家賃税額控除を受けられません。',
      vNoAddr: '<b>住所·契約要件を確認してください。</b> 賃貸借契約書の住所と住民登録の住所（転入届）が一致し、契約は本人または基礎控除対象者の名義でなければなりません。転入届が遅れた場合は転入日以降の家賃のみ控除されます。',
      vNoSpouse: '<b>配偶者の控除要件が欠けています。</b> 世帯主と配偶者の住所が異なる市·郡·自治区で、配偶者と同居する直系尊卑属·兄弟姉妹が住宅を所有していない必要があります（施行令第95条第5項）。',
      vNoDays: '<b>入居日数がありません。</b> 契約期間と転入届日が2026年と重ならないため控除対象の家賃は0ウォンです。日付を確認してください。',
      vOk: '<b>控除可能です。</b> 控除対象家賃 {b}（上限適用後）に控除率 {r}%を掛け、所得税 {c} を控除します。住民所得税10%を含めると <b>{s}</b> が減ります。',
      vCut: ' 上限（1,000万ウォン）を超える {cut} は控除計算から外れました。',
      vSpouseNote: ' 世帯主分 {o}、配偶者分 {sp} を合算上限内で計算しました。',
      vZeroTax: ' ただし控除額が納付税額（算出税額）を超える場合は納付税額までです。',
      vNext: '2027年1月1日以降に支払う家賃から上限が1,400万ウォンに上がります（2026.12.2 国会通過案）。同じ条件なら2027年支給分の税額控除は {c}、住民所得税込みで {s} です。',
      vNextYouth: ' 青年（2027〜2029年支給分）は所得区分にかかわらず17%が適用されます（改正案 — 青年の範囲は施行令で定め、政府案の説明は満15〜34歳）。',
      vNextSame: ' 2027年改正案でも上限·控除率が同じなら控除額は同じです。',
      loanNote: '総給与 {g} → 勤労所得控除 {d} → 勤労所得 {l} · 勤労以外の総合所得 {o} 合計 {t}',
      dateBad: '日付の形式を確認してください（年-月-日）。'
    }
  };

  var L = T[CODE] || T.ko;
  var $ = function (id) { return document.getElementById(id); };
  function comma(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function fmtWon(n) { return L.won.replace('{v}', comma(n)); }
  function fmtPct(n) { return L.pct.replace('{v}', String(n)); }
  function tpl(s, map) { return String(s).replace(/\{(\w+)\}/g, function (m, k) { return map[k] !== undefined ? map[k] : m; }); }
  function numVal(id) { var el = $(id); if (!el) return 0; var v = parseFloat(String(el.value).replace(/,/g, '')); return isFinite(v) && v > 0 ? v : 0; }

  function setStep(el, cls) {
    if (!el) return;
    el.classList.remove('is-pass', 'is-fail', 'is-check');
    if (cls) el.classList.add(cls);
  }

  function calc() {
    var gross = numVal('rc-gross');
    var other = numVal('rc-other');
    var wDed = laborDeduction(gross);
    var wageIncome = Math.max(0, gross - wDed);
    var totalIncome = wageIncome + other;

    var incomeOk = gross > 0 && gross <= LAW.maxGross && totalIncome <= LAW.maxTotal;
    var rate = 0;
    if (incomeOk) rate = (gross <= LAW.hiGross && totalIncome <= LAW.hiTotal) ? LAW.rateHi : LAW.rateLo;

    var role = ($('rc-role') && $('rc-role').value) || 'head';
    var noOwn = $('rc-noown') ? $('rc-noown').checked : false;
    var house = ($('rc-house') && $('rc-house').value) || 'size';
    var houseOk = house !== 'none';
    var regOk = $('rc-reg') ? $('rc-reg').checked : false;
    var nameOk = $('rc-name') ? $('rc-name').checked : false;
    var diffOk = $('rc-diff') ? $('rc-diff').checked : false;
    var famOk = $('rc-fam') ? $('rc-fam').checked : false;
    var spOnly = document.querySelectorAll('.rc-spouse-only');
    for (var si = 0; si < spOnly.length; si++) spOnly[si].hidden = (role !== 'spouse');

    var familyOk, spouseReqOk = true;
    if (role === 'spouse') { spouseReqOk = diffOk && famOk; familyOk = noOwn && spouseReqOk; }
    else familyOk = noOwn;

    var rent = numVal('rc-rent');
    var rentS = (role === 'spouse') ? numVal('rc-rent-spouse') : 0;
    var start = parseDate($('rc-start') ? $('rc-start').value : '');
    var end = parseDate($('rc-end') ? $('rc-end').value : '');
    var movein = parseDate($('rc-movein') ? $('rc-movein').value : '');
    var datesOk = !!(start && end && movein);
    var from = null, to = null, days = 0;
    if (datesOk) {
      from = Math.max(start, movein, LAW.yearStart);
      to = Math.min(end, LAW.yearEnd);
      days = daysInclusive(from, to);
    }
    var yearRent = days > 0 ? Math.round(rent * 12 * days / 365) : 0;
    var yearRentS = days > 0 ? Math.round(rentS * 12 * days / 365) : 0;

    /* 한도 적용: 세대주 먼저, 배우자는 합산 한도 안에서 */
    var ownEligible = Math.min(yearRent, LAW.cap2026);
    var spouseEligible = 0;
    if (role === 'spouse') spouseEligible = Math.min(yearRentS, Math.max(0, LAW.cap2026 - ownEligible));
    var base = ownEligible + spouseEligible;
    var baseRaw = yearRent + yearRentS;
    var cut = Math.max(0, baseRaw - base);
    var credit = Math.floor(base * rate);
    var local = Math.floor(credit * LAW.local);
    var save = credit + local;

    /* 2027년 지급분 개정안 비교 (같은 임차일수·월세 가정) */
    var youth = $('rc-youth') ? $('rc-youth').checked : false;
    var rate2027 = rate;
    if (incomeOk && youth) rate2027 = LAW.rateHi;
    var ownE2027 = Math.min(yearRent, LAW.cap2027);
    var spE2027 = (role === 'spouse') ? Math.min(yearRentS, Math.max(0, LAW.cap2027 - ownE2027)) : 0;
    var base2027 = ownE2027 + spE2027;
    var credit2027 = Math.floor(base2027 * rate2027);
    var save2027 = credit2027 + Math.floor(credit2027 * LAW.local);

    /* --- 요건 칩 --- */
    var allOk = incomeOk && houseOk && familyOk && regOk && nameOk && (role !== 'spouse' || spouseReqOk) && datesOk && days > 0;

    var elIncome = $('rc-st-income');
    setStep(elIncome, incomeOk ? 'is-pass' : 'is-fail');
    if (elIncome) {
      elIncome.querySelector('.v').textContent = incomeOk ? (rate === LAW.rateHi ? '17%' : '15%') : L.fail;
      elIncome.querySelector('.d').textContent = !gross ? L.dash :
        tpl(rate === LAW.rateHi ? L.dIncomeHi : (incomeOk ? L.dIncomeLo : L.dIncomeNo), { g: fmtWon(gross), t: fmtWon(totalIncome), r: fmtPct(17) });
    }
    var elHouse = $('rc-st-house');
    setStep(elHouse, houseOk ? 'is-pass' : 'is-fail');
    if (elHouse) {
      elHouse.querySelector('.v').textContent = houseOk ? L.pass : L.fail;
      elHouse.querySelector('.d').textContent = houseOk ? (house === 'kids3' ? L.dHouseKids : L.dHouseOk) : L.dHouseNo;
    }
    var elFamily = $('rc-st-family');
    setStep(elFamily, familyOk ? 'is-pass' : 'is-fail');
    if (elFamily) {
      elFamily.querySelector('.v').textContent = familyOk ? L.pass : L.fail;
      var famDesc = !noOwn ? L.dFamilyNo : (role === 'head' ? L.dFamilyHead : (role === 'member' ? L.dFamilyMember : (spouseReqOk ? L.dFamilySpouse : L.dSpouseNo)));
      elFamily.querySelector('.d').textContent = famDesc;
    }
    var elAddr = $('rc-st-addr');
    setStep(elAddr, (regOk && nameOk) ? 'is-pass' : 'is-fail');
    if (elAddr) {
      elAddr.querySelector('.v').textContent = (regOk && nameOk) ? L.pass : L.fail;
      elAddr.querySelector('.d').textContent = (regOk && nameOk) ? L.dAddrOk : L.dAddrNo;
    }
    var elDays = $('rc-st-days');
    setStep(elDays, datesOk ? (days > 0 ? 'is-pass' : 'is-fail') : 'is-check');
    if (elDays) {
      elDays.querySelector('.v').textContent = !datesOk ? L.check : (days > 0 ? days + (CODE === 'ko' ? '일' : (CODE === 'zh' ? '天' : (CODE === 'ja' ? '日' : ' d'))) : '0');
      elDays.querySelector('.d').textContent = !datesOk ? L.dateBad :
        (days > 0 ? tpl(L.dDays, { d: days, v: fmtWon(yearRent) }) + (role === 'spouse' ? ' · ' + L.dSpouseNote : '') : L.dDaysZero);
    }

    /* --- KPI --- */
    var creditOk = allOk && rate > 0 && base > 0;
    $('rc-k-rent').textContent = allOk && base > 0 ? fmtWon(base) : L.dash;
    $('rc-k-rent-sub').textContent = allOk && base > 0 ? (cut > 0 ? tpl(L.r2cut, { cut: fmtWon(cut) }) : L.sRent) : L.dash;
    $('rc-k-credit').textContent = creditOk ? fmtWon(credit) : L.dash;
    $('rc-k-save').textContent = creditOk ? fmtWon(save) : L.dash;
    $('rc-k-rate').textContent = creditOk ? fmtPct(Math.round(rate * 100)) : L.dash;
    $('rc-k-rate-sub').textContent = creditOk ? (rate === LAW.rateHi ? L.sRateHi : L.sRateLo) : L.sRateNone;

    /* --- 판정 문구 --- */
    var v = $('rc-verdict');
    var html = '';
    var cls = 'is-fail';
    if (!gross) {
      html = L.dash;
    } else if (!incomeOk) {
      html = tpl(L.vNoIncome, { g: fmtWon(gross), t: fmtWon(totalIncome) });
    } else if (!houseOk) {
      html = L.vNoHouse;
    } else if (!noOwn || (role === 'spouse' && !spouseReqOk)) {
      html = role === 'spouse' && noOwn && !spouseReqOk ? L.vNoSpouse : L.vNoOwn;
    } else if (!regOk || !nameOk) {
      html = L.vNoAddr;
    } else if (!datesOk || days <= 0) {
      html = !datesOk ? L.dateBad : L.vNoDays;
    } else {
      cls = 'is-pass';
      html = tpl(L.vOk, { b: fmtWon(base), r: fmtPct(Math.round(rate * 100)), c: fmtWon(credit), s: fmtWon(save) });
      if (cut > 0) html += tpl(L.vCut, { cut: fmtWon(cut) });
      if (role === 'spouse' && spouseEligible > 0) html += tpl(L.vSpouseNote, { o: fmtWon(ownEligible), sp: fmtWon(spouseEligible) });
      html += L.vZeroTax;
      if (Math.abs(credit2027 - credit) >= 1 || rate2027 !== rate) {
        html += ' ' + tpl(L.vNext, { c: fmtWon(credit2027), s: fmtWon(save2027) }) + (youth ? L.vNextYouth : '');
      } else {
        html += L.vNextSame;
      }
    }
    if (v) { v.classList.remove('is-pass', 'is-fail'); v.classList.add(cls); v.querySelector('p').innerHTML = html; }

    /* --- 계산 내역표 --- */
    var body = $('rc-detail');
    if (body) {
      var rows = [];
      rows.push('<tr><td>' + L.r1 + '</td><td class="num">' + fmtWon(yearRent + yearRentS) + '</td><td>' + tpl(L.r1d, { m: fmtWon(rent + rentS), d: days, v: fmtWon(yearRent + yearRentS) }) + '</td></tr>');
      if (allOk) {
        rows.push('<tr><td>' + L.r2 + '</td><td class="num"><b>' + fmtWon(ownEligible) + '</b></td><td>' + tpl(L.r2d, { v: fmtWon(ownEligible) }) + (cut > 0 && role !== 'spouse' ? ' · ' + tpl(L.r2cut, { cut: fmtWon(yearRent - ownEligible) }) : '') + '</td></tr>');
        if (role === 'spouse') {
          rows.push('<tr><td>' + L.rSpouse + '</td><td class="num"><b>' + fmtWon(spouseEligible) + '</b></td><td>' + tpl(L.rSpouseD, { m: fmtWon(yearRentS), v: fmtWon(spouseEligible) }) + '</td></tr>');
        }
        rows.push('<tr><td>' + L.rRate + '</td><td class="num"><b>' + fmtPct(Math.round(rate * 100)) + '</b></td><td>' + tpl(L.rRateD, { g: fmtWon(gross), t: fmtWon(totalIncome) }) + '</td></tr>');
        rows.push('<tr><td>' + L.rCredit + '</td><td class="num"><b>' + fmtWon(credit) + '</b></td><td>' + tpl(L.rCreditD, { b: fmtWon(base), r: Math.round(rate * 100) }) + '</td></tr>');
        rows.push('<tr><td>' + L.rLocal + '</td><td class="num">' + fmtWon(local) + '</td><td>' + L.rLocalD + '</td></tr>');
        rows.push('<tr class="is-now"><td>' + L.rTotal + '</td><td class="num"><b>' + fmtWon(save) + '</b></td><td>' + L.rTotalD + '</td></tr>');
        rows.push('<tr><td>' + L.rNext + '</td><td class="num">' + fmtWon(credit2027) + '</td><td>' + tpl(L.rNextD, { cap: fmtWon(LAW.cap2027), b: fmtWon(base2027), c: fmtWon(credit2027), r: Math.round(rate2027 * 100) }) + ' · ' + L.rNextNote + '</td></tr>');
      } else {
        rows.push('<tr><td>' + L.rTotal + '</td><td class="num">' + L.rZero + '</td><td>' + L.rNextNote + '</td></tr>');
      }
      body.innerHTML = rows.join('');
    }

    var lo = $('rc-loan-note');
    if (lo) lo.textContent = gross ? tpl(L.loanNote, { g: fmtWon(gross), d: fmtWon(wDed), l: fmtWon(wageIncome), o: fmtWon(other), t: fmtWon(totalIncome) }) : '';
  }

  function bind() {
    var ids = ['rc-gross', 'rc-other', 'rc-role', 'rc-noown', 'rc-house', 'rc-reg', 'rc-name', 'rc-diff', 'rc-fam',
      'rc-rent', 'rc-rent-spouse', 'rc-start', 'rc-end', 'rc-movein', 'rc-youth'];
    ids.forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', calc);
      el.addEventListener('change', calc);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { bind(); calc(); });
  else { bind(); calc(); }
  window.IBRentCredit = { calc: calc };
})();
