/* =========================================================
   INSIGHT BRIEF — 자녀·출산·입양 세액공제 계산기 (child-tax-credit)
   · 입력: 자녀별 출생연도 · 2026년 출산·입양 신고 · 출산·입양 순서 ·
           장애인 여부 · 소득금액 100만 원 초과 여부,
           (선택) 2026년 혼인신고 여부, 남은 산출세액
   · 출력: 자녀세액공제 대상(9세 이상, 2016.12.31 이전 출생 · 2017년생 제외)
           자녀 수 공제(25만·55만·95만·135만·175만),
           출산·입양 세액공제(첫째 30만·둘째 50만·셋째 이상 70만 — 2026년 한정),
           혼인세액공제 50만 원(조특법 제92조 — 2026.12.31 신고분까지),
           남은 산출세액 한도(소득세법 제61조 제2항), 지방소득세 10%
   · 근거: 소득세법 제59조의2(시행 2026.1.1, 법률 제21221호;
           2026.4.21 개정 법률 제21548호 · 부칙 제2조),
           제50조, 제53조 제5항, 제61조 제2항,
           소득세법(법률 제22151호, 2026.12.22) 부칙 제21조,
           조세특례제한법 제92조, 국세청 연말정산 안내
   · 모든 계산은 브라우저 안에서만 합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 법정 기준값 (2026년 귀속) ---------- */
  var LAW = {
    year: 2026,
    local: 0.10,               /* 지방소득세 10% (지방세특례제한법 제167조의2) */
    count1: 250000,            /* 자녀 1명: 연 25만 원 */
    count2: 550000,            /* 자녀 2명: 연 55만 원 */
    count3: 550000,            /* 3명 이상: 55만 원 + */
    extra: 400000,             /* 2명 초과 1명당 40만 원 */
    birth: [300000, 500000, 700000],  /* 출산·입양: 첫째 30 / 둘째 50 / 셋째 이상 70만 원 */
    marriage: 500000,          /* 혼인세액공제 1인 50만 원 (조특법 제92조) */
    eligibleMaxYear: 2016,     /* 2026년 귀속: 9세 이상 = 2016.12.31 이전 출생 */
    excludedYear: 2017,        /* 2017년생: 부칙 제2조 제3항으로 제외 */
    basicMinYear: 2006         /* 기본공제 20세 이하 = 2006.1.1 이후 출생 */
  };

  /* 기본 예시: 2016년생(대상) · 2017년생(제외) · 2026년생(셋째 출산 → 70만 원) — 국세청 예시 조합 */
  var DEFAULTS = [
    { year: 2016, born: false, dis: false, over: false, order: 0 },
    { year: 2017, born: false, dis: false, over: false, order: 0 },
    { year: 2026, born: true, dis: false, over: false, order: 0 }
  ];
  var kids = DEFAULTS.map(function (k) { return { year: k.year, born: k.born, dis: k.dis, over: k.over, order: k.order }; });

  function $(id) { return document.getElementById(id); }
  function numEl(el) {
    if (!el) return 0;
    var v = parseFloat(String(el.value).replace(/[^0-9.]/g, ''));
    return isFinite(v) && v > 0 ? Math.floor(v) : 0;
  }
  function num(id) { return numEl($(id)); }
  function fmtNum(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function esc(s) { return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }

  var T = {
    ko: {
      won: '{v}원', dash: '—', won0: '0원',
      kidN: '자녀 {n}', del: '삭제', delN: '자녀 {n} 삭제',
      kidEmpty: '자녀가 없습니다. 아래 “자녀 추가”로 자녀를 넣으세요.',
      fYear: '출생연도 (예: 2016)', fOrder: '출산·입양 순서 (2026년 신고 시)',
      orderAuto: '자동 (출생연도 순)', order1: '첫째', order2: '둘째', order3: '셋째 이상',
      chkBorn: '2026년 출산·입양 신고', chkDis: '장애인 (20세 상한 없음)', chkOver: '소득금액 100만 원 초과',
      yearAria: '자녀 {n} 출생연도', orderAria: '자녀 {n} 출산·입양 순서',
      rNoYear: '출생연도를 넣으세요.',
      rOk: '자녀세액공제 대상 · {y}년생 ({age}세)',
      rOkDis: '자녀세액공제 대상 · {y}년생 ({age}세 · 장애인, 나이 상한 없음)',
      rEx2017: '제외 — 2017년생 (아동수당 수급 · 2029년 귀속까지 제외)',
      rYoung: '제외 — {y}년생 ({age}세, 9세 미만) · 자녀 수 공제 대상 아님',
      rOld: '제외 — {y}년생 ({age}세, 20세 초과 · 기본공제 대상 아님)',
      rIncome: '제외 — 소득금액 100만 원 초과 (기본공제 대상 아님)',
      rBirthAdd: ' · 출산·입양 {ord} {won}',
      rBirthNone: ' · 출산·입양 공제 대상 아님 (기본공제 대상자만)',
      ord1: '첫째', ord2: '둘째', ord3: '셋째 이상',
      kCount: '자녀 수 공제', kCountSub: '공제대상 {n}명', kCountSubZero: '공제대상 자녀 없음',
      kBirth: '출산·입양 공제', kBirthSub: '첫째 30·둘째 50·셋째 70만', kBirthSubZero: '2026년 출산·입양 신고 없음',
      kTotal: '세액공제 합계 (소득세)', kTotalSub: '자녀 수 + 출산·입양 + 혼인', kTotalSubCut: '남은 산출세액 한도 적용',
      kSave: '절감 세액', kSaveSub: '지방소득세 10% 포함',
      stEligK: '공제대상 자녀', stEligV: '{n}명', stEligD: '9세 이상 · 2016년 이전 출생', stEligD0: '9세 이상 자녀 없음',
      stCountK: '자녀 수 공제', stCountD0: '공제대상 자녀 없음', stCountD1: '1명 · 연 25만 원', stCountD2: '2명 · 연 55만 원', stCountD3: '3명 이상 · 55만+40만×{x}',
      stBirthK: '출산·입양 공제', stBirthD: '2026년 출산·입양 {ord}', stBirthDnone: '신고한 자녀 없음', stBirthDlast: '{ord} · 2026년이 마지막',
      stMarrK: '혼인세액공제', stMarrV0: '0원', stMarrD0: '2026년 혼인신고 없음', stMarrD1: '2026년 혼인신고 · 1인 50만 원',
      stTaxK: '남은 산출세액 한도', stTaxNoCap: '한도 없음', stTaxNoCapD: '남은 산출세액을 넣지 않음',
      stTaxOk: '모두 반영', stTaxOkD: '남은 산출세액 {tax} 이내', stTaxCut: '{v} 잘림', stTaxCutD: '남은 산출세액 {tax} 초과', stTaxZero: '0원', stTaxZeroD: '남은 산출세액 없음',
      stExclK: '제외된 자녀', stExclV: '{n}명', stExclV0: '0명', stExclD0: '모두 대상', stExclD: '{n}명 — 사유는 아래 체크리스트',
      vZero: '자녀를 넣으면 자녀세액공제를 계산합니다. 2016년생 1명이면 <b>250,000원</b>(지방세 포함 275,000원), 2026년생 셋째 출산이면 <b>700,000원</b>이 더해집니다.',
      vOk: '자녀 수 공제 <b>{c}</b> + 출산·입양 <b>{b}</b> + 혼인 <b>{m}</b> = 세액공제 <b>{t}</b>, 지방소득세 포함 <b>{s}</b>이 줄어듭니다.',
      vTaxCut: '남은 산출세액 {tax}에 막혀 실제 반영은 세액공제 <b>{c}</b>(지방세 포함 {s})이고, <b>{cut}</b>은 공제되지 않습니다(소득세법 제61조 제2항).',
      vTaxZero: '남은 산출세액이 0원이라 지금은 줄어드는 세금이 없습니다. 다른 세액공제를 반영한 뒤 남은 산출세액을 다시 넣어 보세요.',
      vEx2017: ' 2017년생 {n}명은 아동수당 수급으로 2026년 귀속에서 제외됩니다.',
      vLast: ' 출산·입양 세액공제와 혼인세액공제는 2026년이 마지막입니다.',
      vStdOk: ' 자녀세액공제·혼인세액공제는 표준세액공제 13만 원과 중복으로 받을 수 있습니다.',
      rCountHead: '공제대상 자녀 (2016년 이전 출생)', rCountD: '{n}명 — 9세 이상, 2016년 12월 31일 이전 출생', rCountNone: '해당 없음',
      rCountCredit: '자녀 수 공제', rCountCreditD: '{n}명 → {won} (1명 25만·2명 55만·3명 이상 55만+40만×(n−2))',
      rBirthHead: '출산·입양 신고 자녀', rBirthHeadD: '{n}명 — 2026년 출산·입양 신고(공제대상자녀)', rBirthHeadD0: '없음',
      rBirthCredit: '출산·입양 세액공제', rBirthCreditD: '첫째 30만·둘째 50만·셋째 이상 70만 원', rBirthCreditD0: '신고한 자녀 없음',
      rMarr: '혼인세액공제', rMarrD: '2026년 혼인신고 1회 · 1인 500,000원 (조특법 제92조)', rMarrD0: '2026년 혼인신고 없음',
      rTotal: '세액공제 합계 (소득세)', rTotalD: '자녀 수 + 출산·입양 + 혼인',
      rTax: '남은 산출세액 한도 반영', rTaxOkD: '남은 산출세액 {tax} — 모두 반영', rTaxCutD: '남은 산출세액 {tax} — 초과 {cut} 잘림 (제61조 제2항)', rTaxSkipD: '남은 산출세액을 넣지 않아 한도 없이 계산',
      rLocal: '지방소득세', rLocalD: '소득세 공제액의 10%', rSave: '절감 세액 합계', rSaveD: '소득세 공제액 + 지방소득세',
      nOk: '확인', nNo: '주의', nNote: '참고',
      cCountOk: '<b>자녀세액공제 대상 {n}명</b> — 자녀 수 공제 {won}을 받습니다.',
      cCountNone: '<b>자녀세액공제 대상 없음</b> — 9세 이상(2016년 이전 출생) 기본공제대상 자녀가 없습니다.',
      cEx2017: '<b>2017년생 {n}명 제외</b> — 2017년 1~12월 출생은 아동수당을 계속 받아 2026~2029년 귀속에서 빠지고 2030년 귀속부터 다시 대상입니다(소득세법 부칙 제2조 제3항). 기본공제 150만 원은 그대로 받습니다.',
      cYoung: '<b>9세 미만 {n}명</b> — 2018년 이후 출생은 자녀 수 공제 대상이 아닙니다. 2026년 출산·입양 자녀는 출산·입양 공제로 따로 계산합니다.',
      cOld: '<b>20세 초과 {n}명</b> — 2006년 1월 1일 이전 출생은 기본공제대상자가 아니어서 제외했습니다(장애인은 나이 상한 없음).',
      cIncome: '<b>소득금액 100만 원 초과 {n}명</b> — 기본공제대상자가 아니어서 자녀세액공제·출산·입양 공제 대상에서 빠집니다(근로소득만 있으면 총급여 500만 원 기준).',
      cBirth: '<b>출산·입양 세액공제 {won}</b> — 2026년 출산·입양 신고 {n}명. 2026년 12월 31일까지 출산·입양 신고분이 마지막입니다(법률 제22151호 부칙 제21조).',
      cMarr: '<b>혼인세액공제 500,000원</b> — 2024~2026년 혼인신고 1인 50만 원. 2026.12.31 신고분이 마지막입니다(조특법 제92조).',
      cMarrNo: '<b>혼인세액공제</b> — 2026년 12월 31일 이전에 혼인신고 했다면 1인 50만 원을 더 받을 수 있습니다(올해가 마지막).',
      cTaxCut: '<b>남은 산출세액 부족</b> — {cut}이 잘립니다. 남은 산출세액 {tax}까지만 반영됩니다(제61조 제2항).',
      cTaxOk: '<b>남은 산출세액 {tax}</b> — 세액공제 {c}이 모두 반영됩니다.',
      cTaxUnknown: '<b>남은 산출세액</b> — 0으로 두면 낼 세금이 충분한 것으로 가정합니다. 홈택스 연말정산 미리보기에서 결정세액을 확인하세요.',
      cStd: '<b>표준세액공제 13만 원과 중복 가능</b> — 자녀세액공제·혼인세액공제는 특별세액공제와 별개라 표준세액공제(제59조의4 제9항)를 받아도 그대로 받습니다.',
      cBasic: '<b>기본공제 별도</b> — 기본공제대상 자녀는 1명당 연 150만 원의 소득공제를 자녀세액공제와 따로 받습니다.'
    },
    en: {
      won: '₩{v}', dash: '—', won0: '₩0',
      kidN: 'Child {n}', del: 'Remove', delN: 'Remove child {n}',
      kidEmpty: 'No children. Use "Add child" below to enter a child.',
      fYear: 'Birth year (e.g. 2016)', fOrder: 'Birth/adoption order (if born or adopted in 2026)',
      orderAuto: 'Auto (by birth year)', order1: 'First', order2: 'Second', order3: 'Third or later',
      chkBorn: 'Born or adopted in 2026', chkDis: 'Disabled (no age ceiling)', chkOver: 'Income over ₩1m',
      yearAria: 'Child {n} birth year', orderAria: 'Child {n} birth or adoption order',
      rNoYear: 'Enter the birth year.',
      rOk: 'Child tax credit eligible · born {y} (age {age})',
      rOkDis: 'Child tax credit eligible · born {y} (age {age} · disabled, no age ceiling)',
      rEx2017: 'Excluded — born 2017 (receives child allowance · excluded through 2029)',
      rYoung: 'Excluded — born {y} (age {age}, under 9) · not counted for the per-child credit',
      rOld: 'Excluded — born {y} (age {age}, over 20 · not a basic-deduction dependent)',
      rIncome: 'Excluded — income over ₩1m (not a basic-deduction dependent)',
      rBirthAdd: ' · birth/adoption {ord} {won}',
      rBirthNone: ' · not eligible for the birth/adoption credit (basic-deduction dependent only)',
      ord1: 'first child', ord2: 'second child', ord3: 'third or later',
      kCount: 'Per-child credit', kCountSub: '{n} eligible', kCountSubZero: 'No eligible child',
      kBirth: 'Birth/adoption credit', kBirthSub: '1st ₩300k·2nd ₩500k·3rd ₩700k', kBirthSubZero: 'No birth/adoption in 2026',
      kTotal: 'Total tax credit (income tax)', kTotalSub: 'Per-child + birth/adoption + marriage', kTotalSubCut: 'Capped by remaining tax',
      kSave: 'Total savings', kSaveSub: 'Including 10% local income tax',
      stEligK: 'Eligible children', stEligV: '{n}', stEligD: 'Age 9 or older · born by 2016', stEligD0: 'No child aged 9 or older',
      stCountK: 'Per-child credit', stCountD0: 'No eligible child', stCountD1: '1 child · ₩250,000/yr', stCountD2: '2 children · ₩550,000/yr', stCountD3: '3+ · ₩550k + ₩400k×{x}',
      stBirthK: 'Birth/adoption credit', stBirthD: '2026 birth/adoption · {ord}', stBirthDnone: 'No childborn or adopted', stBirthDlast: '{ord} · last year 2026',
      stMarrK: 'Marriage credit', stMarrV0: '₩0', stMarrD0: 'No marriage registration in 2026', stMarrD1: 'Registered in 2026 · ₩500,000 per person',
      stTaxK: 'Remaining tax cap', stTaxNoCap: 'No cap', stTaxNoCapD: 'No remaining tax entered',
      stTaxOk: 'All applied', stTaxOkD: 'Within remaining tax {tax}', stTaxCut: '{v} cut', stTaxCutD: 'Exceeds remaining tax {tax}', stTaxZero: '₩0', stTaxZeroD: 'No remaining tax',
      stExclK: 'Excluded children', stExclV: '{n}', stExclV0: '0', stExclD0: 'All eligible', stExclD: '{n} — see the checklist below',
      vZero: 'Add a child to calculate the child tax credit. One child born in 2016 gives <b>₩250,000</b> (₩275,000 with local tax); a third child born in 2026 adds <b>₩700,000</b>.',
      vOk: 'Per-child <b>{c}</b> + birth/adoption <b>{b}</b> + marriage <b>{m}</b> = tax credit <b>{t}</b>, or <b>{s}</b> including local income tax.',
      vTaxCut: 'Limited by the remaining tax {tax}, the applied credit is <b>{c}</b> (with local tax {s}) and <b>{cut}</b> is not credited (Income Tax Act Art. 61(2)).',
      vTaxZero: 'Remaining tax is ₩0, so nothing is saved right now. Enter the tax left after other credits and check again.',
      vEx2017: ' {n} child(ren) born in 2017 are excluded because they still receive the child allowance.',
      vLast: ' The birth/adoption credit and the marriage credit end with the 2026 tax year.',
      vStdOk: ' The child tax credit and marriage credit can be claimed together with the ₩130,000 standard credit.',
      rCountHead: 'Eligible children (born by 2016)', rCountD: '{n} — age 9 or older, born on or before 2016-12-31', rCountNone: 'None',
      rCountCredit: 'Per-child credit', rCountCreditD: '{n} → {won} (1: ₩250k, 2: ₩550k, 3+: ₩550k + ₩400k×(n−2))',
      rBirthHead: 'Children born or adopted in 2026', rBirthHeadD: '{n} — born/adopted in 2026 (basic-deduction child)', rBirthHeadD0: 'None',
      rBirthCredit: 'Birth/adoption credit', rBirthCreditD: '1st ₩300k · 2nd ₩500k · 3rd ₩700k', rBirthCreditD0: 'No child born or adopted',
      rMarr: 'Marriage credit', rMarrD: 'Marriage registered in 2026, once · ₩500,000 per person (Restriction of Special Taxation Act Art. 92)', rMarrD0: 'No marriage registration in 2026',
      rTotal: 'Total tax credit (income tax)', rTotalD: 'Per-child + birth/adoption + marriage',
      rTax: 'Remaining-tax cap applied', rTaxOkD: 'Remaining tax {tax} — all applied', rTaxCutD: 'Remaining tax {tax} — {cut} cut (Art. 61(2))', rTaxSkipD: 'No remaining tax entered — calculated without a cap',
      rLocal: 'Local income tax', rLocalD: '10% of the income tax credit', rSave: 'Total savings', rSaveD: 'Income tax credit + local income tax',
      nOk: 'OK', nNo: 'Note', nNote: 'Info',
      cCountOk: '<b>{n} eligible child(ren)</b> — per-child credit {won}.',
      cCountNone: '<b>No eligible child</b> — no basic-deduction child aged 9 or older (born by 2016).',
      cEx2017: '<b>{n} born in 2017 excluded</b> — children born in 2017 still receive the child allowance, so they are out for 2026~2029 and return in 2030 (Income Tax Act Addenda Art. 2(3)). The ₩1.5m basic deduction still applies.',
      cYoung: '<b>{n} under 9</b> — children born in 2018 or later are not counted for the per-child credit. A child born or adopted in 2026 is covered by the birth/adoption credit instead.',
      cOld: '<b>{n} over 20</b> — born before 2006-01-01, so not a basic-deduction dependent (no age ceiling for a disabled child).',
      cIncome: '<b>{n} with income over ₩1m</b> — not a basic-deduction dependent, so excluded from the child tax credit and the birth/adoption credit (gross salary ₩5m if only earned income).',
      cBirth: '<b>Birth/adoption credit {won}</b> — {n} child(ren) born or adopted in 2026. The last year is 2026 (Act No. 22151, Addenda Art. 21).',
      cMarr: '<b>Marriage credit ₩500,000</b> — one person ₩500,000 for a marriage registered in 2024~2026. 2026-12-31 is the last date (Special Taxation Act Art. 92).',
      cMarrNo: '<b>Marriage credit</b> — if you registered your marriage by 2026-12-31, you can add ₩500,000 per person (this year is the last).',
      cTaxCut: '<b>Remaining tax too small</b> — {cut} is cut. Only up to the remaining tax {tax} is applied (Art. 61(2)).',
      cTaxOk: '<b>Remaining tax {tax}</b> — the full credit {c} is applied.',
      cTaxUnknown: '<b>Remaining tax</b> — leaving it at 0 assumes enough tax due. Check the decision tax in the Hometax year-end preview.',
      cStd: '<b>Stacks with the ₩130,000 standard credit</b> — the child tax credit and marriage credit are separate from the special tax credits, so the standard credit (Art. 59-4(9)) still applies.',
      cBasic: '<b>Basic deduction is separate</b> — a basic-deduction child also gives ₩1.5m a year of income deduction.'
    },
    zh: {
      won: '₩{v}', dash: '—', won0: '₩0',
      kidN: '子女 {n}', del: '删除', delN: '删除子女 {n}',
      kidEmpty: '没有子女。请用下方“添加子女”录入。',
      fYear: '出生年份（例：2016）', fOrder: '出生/收养顺序（2026年申报时）',
      orderAuto: '自动（按出生年份）', order1: '第一胎', order2: '第二胎', order3: '第三胎及以上',
      chkBorn: '2026年出生·收养申报', chkDis: '残疾人（无20岁上限）', chkOver: '所得金额超过100万韩元',
      yearAria: '子女 {n} 出生年份', orderAria: '子女 {n} 出生·收养顺序',
      rNoYear: '请输入出生年份。',
      rOk: '子女税额扣除对象 · {y}年生（{age}岁）',
      rOkDis: '子女税额扣除对象 · {y}年生（{age}岁 · 残疾人，无年龄上限）',
      rEx2017: '除外 — 2017年生（领取儿童津贴 · 至2029年归属年度除外）',
      rYoung: '除外 — {y}年生（{age}岁，未满9岁）· 不属于子女人数扣除对象',
      rOld: '除外 — {y}年生（{age}岁，超过20岁 · 不属于基本扣除对象）',
      rIncome: '除外 — 所得金额超过100万韩元（不属于基本扣除对象）',
      rBirthAdd: ' · 出生·收养 {ord} {won}',
      rBirthNone: ' · 不属于出生·收养扣除对象（仅限基本扣除对象）',
      ord1: '第一胎', ord2: '第二胎', ord3: '第三胎及以上',
      kCount: '子女人数扣除', kCountSub: '扣除对象 {n}名', kCountSubZero: '无扣除对象子女',
      kBirth: '出生·收养扣除', kBirthSub: '第一胎30万·第二胎50万·第三胎70万', kBirthSubZero: '2026年无出生·收养申报',
      kTotal: '税额扣除合计（所得税）', kTotalSub: '子女人数 + 出生·收养 + 结婚', kTotalSubCut: '适用剩余应纳税额上限',
      kSave: '节税金额', kSaveSub: '含地方所得税10%',
      stEligK: '扣除对象子女', stEligV: '{n}名', stEligD: '9岁以上 · 2016年以前出生', stEligD0: '无9岁以上子女',
      stCountK: '子女人数扣除', stCountD0: '无扣除对象子女', stCountD1: '1名 · 每年25万韩元', stCountD2: '2名 · 每年55万韩元', stCountD3: '3名以上 · 55万+40万×{x}',
      stBirthK: '出生·收养扣除', stBirthD: '2026年出生·收养 {ord}', stBirthDnone: '无申报子女', stBirthDlast: '{ord} · 2026年为最后一年',
      stMarrK: '结婚税额扣除', stMarrV0: '₩0', stMarrD0: '2026年无结婚登记', stMarrD1: '2026年结婚登记 · 每人50万韩元',
      stTaxK: '剩余应纳税额上限', stTaxNoCap: '无上限', stTaxNoCapD: '未填写剩余应纳税额',
      stTaxOk: '全部适用', stTaxOkD: '在剩余应纳税额 {tax} 以内', stTaxCut: '{v} 被截断', stTaxCutD: '超过剩余应纳税额 {tax}', stTaxZero: '₩0', stTaxZeroD: '无剩余应纳税额',
      stExclK: '除外子女', stExclV: '{n}名', stExclV0: '0名', stExclD0: '全部为对象', stExclD: '{n}名 — 原因见下方清单',
      vZero: '录入子女即可计算子女税额扣除。2016年生1名可得 <b>250,000韩元</b>（含地方税275,000韩元），2026年生第三胎另加 <b>700,000韩元</b>。',
      vOk: '子女人数扣除 <b>{c}</b> + 出生·收养 <b>{b}</b> + 结婚 <b>{m}</b> = 税额扣除 <b>{t}</b>，含地方所得税共节税 <b>{s}</b>。',
      vTaxCut: '受剩余应纳税额 {tax} 限制，实际适用税额扣除 <b>{c}</b>（含地方税 {s}），<b>{cut}</b> 未获扣除（所得税法第61条第2款）。',
      vTaxZero: '剩余应纳税额为0，目前没有可减的税。请在计入其他税额扣除后重新填写剩余应纳税额。',
      vEx2017: ' 2017年出生的 {n} 名因领取儿童津贴，在2026年归属年度被排除。',
      vLast: ' 出生·收养税额扣除和结婚税额扣除将在2026年结束。',
      vStdOk: ' 子女税额扣除、结婚税额扣除可与130,000韩元标准税额扣除同时享受。',
      rCountHead: '扣除对象子女（2016年以前出生）', rCountD: '{n}名 — 9岁以上，2016年12月31日以前出生', rCountNone: '无',
      rCountCredit: '子女人数扣除', rCountCreditD: '{n}名 → {won}（1名25万·2名55万·3名以上55万+40万×(n−2)）',
      rBirthHead: '出生·收养申报子女', rBirthHeadD: '{n}名 — 2026年出生·收养申报（基本扣除对象子女）', rBirthHeadD0: '无',
      rBirthCredit: '出生·收养税额扣除', rBirthCreditD: '第一胎30万·第二胎50万·第三胎及以上70万韩元', rBirthCreditD0: '无申报子女',
      rMarr: '结婚税额扣除', rMarrD: '2026年结婚登记1次 · 每人500,000韩元（特例限税法第92条）', rMarrD0: '2026年无结婚登记',
      rTotal: '税额扣除合计（所得税）', rTotalD: '子女人数 + 出生·收养 + 结婚',
      rTax: '适用剩余应纳税额上限', rTaxOkD: '剩余应纳税额 {tax} — 全部适用', rTaxCutD: '剩余应纳税额 {tax} — 超出 {cut} 被截断（第61条第2款）', rTaxSkipD: '未填写剩余应纳税额，按无上限计算',
      rLocal: '地方所得税', rLocalD: '所得税扣除额的10%', rSave: '节税金额合计', rSaveD: '所得税扣除额 + 地方所得税',
      nOk: '确认', nNo: '注意', nNote: '参考',
      cCountOk: '<b>子女税额扣除对象 {n}名</b> — 可获子女人数扣除 {won}。',
      cCountNone: '<b>无子女税额扣除对象</b> — 没有9岁以上（2016年以前出生）的基本扣除对象子女。',
      cEx2017: '<b>2017年出生 {n}名除外</b> — 2017年1~12月出生者继续领取儿童津贴，2026~2029年归属年度被排除，2030年归属年度起重新成为对象（所得税法附则第2条第3款）。基本扣除150万韩元照常享受。',
      cYoung: '<b>未满9岁 {n}名</b> — 2018年以后出生者不属于子女人数扣除对象。2026年出生·收养的子女按出生·收养扣除另行计算。',
      cOld: '<b>超过20岁 {n}名</b> — 2006年1月1日以前出生者不属于基本扣除对象，已排除（残疾人无年龄上限）。',
      cIncome: '<b>所得金额超过100万韩元 {n}名</b> — 不属于基本扣除对象，因此排除在子女税额扣除·出生·收养扣除之外（仅有劳动所得时以总薪资500万韩元为准）。',
      cBirth: '<b>出生·收养税额扣除 {won}</b> — 2026年出生·收养申报 {n}名。2026年12月31日以前申报的为最后一次（法律第22151号附则第21条）。',
      cMarr: '<b>结婚税额扣除 500,000韩元</b> — 2024~2026年结婚登记每人50万韩元。2026.12.31登记为最后一次（特例限税法第92条）。',
      cMarrNo: '<b>结婚税额扣除</b> — 若在2026年12月31日以前登记结婚，可另得每人50万韩元（今年为最后一年）。',
      cTaxCut: '<b>剩余应纳税额不足</b> — {cut} 被截断。仅适用至剩余应纳税额 {tax}（第61条第2款）。',
      cTaxOk: '<b>剩余应纳税额 {tax}</b> — 税额扣除 {c} 全部适用。',
      cTaxUnknown: '<b>剩余应纳税额</b> — 填0视为应纳税额充足。请在Hometax年末结算预览中确认决定税额。',
      cStd: '<b>可与130,000韩元标准税额扣除同时享受</b> — 子女税额扣除、结婚税额扣除与特别税额扣除相互独立，领取标准税额扣除（第59条之4第9款）时仍可享受。',
      cBasic: '<b>基本扣除另行享受</b> — 基本扣除对象子女每人每年另有150万韩元的所得扣除。'
    },
    ja: {
      won: '₩{v}', dash: '—', won0: '₩0',
      kidN: '子 {n}', del: '削除', delN: '子 {n} を削除',
      kidEmpty: '子がいません。下の「子を追加」で入力してください。',
      fYear: '出生年（例：2016）', fOrder: '出生・養子縁組の順番（2026年申告時）',
      orderAuto: '自動（出生年の順）', order1: '第1子', order2: '第2子', order3: '第3子以上',
      chkBorn: '2026年に出生・養子縁組届', chkDis: '障害者（20歳の上限なし）', chkOver: '所得金額100万ウォン超',
      yearAria: '子 {n} の出生年', orderAria: '子 {n} の出生・養子縁組の順番',
      rNoYear: '出生年を入力してください。',
      rOk: '子の税額控除の対象 · {y}年生（{age}歳）',
      rOkDis: '子の税額控除の対象 · {y}年生（{age}歳 · 障害者は年齢上限なし）',
      rEx2017: '除外 — 2017年生（児童手当を受給 · 2029年帰属分まで除外）',
      rYoung: '除外 — {y}年生（{age}歳、9歳未満）· 子の人数控除の対象外',
      rOld: '除外 — {y}年生（{age}歳、20歳超 · 基礎控除の対象外）',
      rIncome: '除外 — 所得金額100万ウォン超（基礎控除の対象外）',
      rBirthAdd: ' · 出生・養子縁組 {ord} {won}',
      rBirthNone: ' · 出生・養子縁組控除の対象外（基礎控除対象者のみ）',
      ord1: '第1子', ord2: '第2子', ord3: '第3子以上',
      kCount: '子の人数控除', kCountSub: '対象 {n}人', kCountSubZero: '対象の子なし',
      kBirth: '出生・養子縁組控除', kBirthSub: '第1子30万・第2子50万・第3子70万', kBirthSubZero: '2026年の出生・養子縁組届なし',
      kTotal: '税額控除合計（所得税）', kTotalSub: '子の人数 + 出生・養子縁組 + 婚姻', kTotalSubCut: '残りの算出税額の上限を適用',
      kSave: '節税額', kSaveSub: '地方所得税10%込み',
      stEligK: '控除対象の子', stEligV: '{n}人', stEligD: '9歳以上 · 2016年以前の出生', stEligD0: '9歳以上の子なし',
      stCountK: '子の人数控除', stCountD0: '控除対象の子なし', stCountD1: '1人 · 年25万ウォン', stCountD2: '2人 · 年55万ウォン', stCountD3: '3人以上 · 55万+40万×{x}',
      stBirthK: '出生・養子縁組控除', stBirthD: '2026年の出生・養子縁組 {ord}', stBirthDnone: '届出なし', stBirthDlast: '{ord} · 2026年が最後',
      stMarrK: '婚姻税額控除', stMarrV0: '₩0', stMarrD0: '2026年の婚姻届なし', stMarrD1: '2026年婚姻届 · 1人50万ウォン',
      stTaxK: '残りの算出税額の上限', stTaxNoCap: '上限なし', stTaxNoCapD: '残りの算出税額を未入力',
      stTaxOk: '全額反映', stTaxOkD: '残りの算出税額 {tax} 以内', stTaxCut: '{v} 切り捨て', stTaxCutD: '残りの算出税額 {tax} を超過', stTaxZero: '₩0', stTaxZeroD: '残りの算出税額なし',
      stExclK: '除外された子', stExclV: '{n}人', stExclV0: '0人', stExclD0: '全員対象', stExclD: '{n}人 — 理由は下のチェックリスト',
      vZero: '子を入力すると子の税額控除を計算します。2016年生1人なら <b>250,000ウォン</b>（地方税込み275,000ウォン）、2026年生の第3子なら <b>700,000ウォン</b>が加算されます。',
      vOk: '子の人数控除 <b>{c}</b> + 出生・養子縁組 <b>{b}</b> + 婚姻 <b>{m}</b> = 税額控除 <b>{t}</b>、地方所得税込みで <b>{s}</b> が減ります。',
      vTaxCut: '残りの算出税額 {tax} に制限され、実際の反映は税額控除 <b>{c}</b>（地方税込み {s}）で、<b>{cut}</b> は控除されません（所得税法第61条第2項）。',
      vTaxZero: '残りの算出税額が0のため、今は減る税金がありません。他の税額控除を反映した後の残りの算出税額でもう一度確認してください。',
      vEx2017: ' 2017年生の {n} 人は児童手当を受給するため2026年帰属分で除外されます。',
      vLast: ' 出生・養子縁組税額控除と婚姻税額控除は2026年が最後です。',
      vStdOk: ' 子の税額控除・婚姻税額控除は13万ウォンの標準税額控除と併せて受けられます。',
      rCountHead: '控除対象の子（2016年以前の出生）', rCountD: '{n}人 — 9歳以上、2016年12月31日以前の出生', rCountNone: '該当なし',
      rCountCredit: '子の人数控除', rCountCreditD: '{n}人 → {won}（1人25万・2人55万・3人以上55万+40万×(n−2)）',
      rBirthHead: '2026年に出生・養子縁組届の子', rBirthHeadD: '{n}人 — 2026年の出生・養子縁組届（基礎控除対象の子）', rBirthHeadD0: 'なし',
      rBirthCredit: '出生・養子縁組税額控除', rBirthCreditD: '第1子30万・第2子50万・第3子以上70万ウォン', rBirthCreditD0: '届出なし',
      rMarr: '婚姻税額控除', rMarrD: '2026年の婚姻届1回 · 1人500,000ウォン（特例制限法第92条）', rMarrD0: '2026年の婚姻届なし',
      rTotal: '税額控除合計（所得税）', rTotalD: '子の人数 + 出生・養子縁組 + 婚姻',
      rTax: '残りの算出税額の上限を反映', rTaxOkD: '残りの算出税額 {tax} — 全額反映', rTaxCutD: '残りの算出税額 {tax} — 超過 {cut} を切り捨て（第61条第2項）', rTaxSkipD: '残りの算出税額が未入力のため上限なしで計算',
      rLocal: '地方所得税', rLocalD: '所得税控除額の10%', rSave: '節税額合計', rSaveD: '所得税控除額 + 地方所得税',
      nOk: '確認', nNo: '注意', nNote: '参考',
      cCountOk: '<b>子の税額控除の対象 {n}人</b> — 子の人数控除 {won} を受けられます。',
      cCountNone: '<b>子の税額控除の対象なし</b> — 9歳以上（2016年以前の出生）の基礎控除対象の子がいません。',
      cEx2017: '<b>2017年生 {n}人を除外</b> — 2017年1〜12月生まれは児童手当を引き続き受給するため2026〜2029年帰属分から外れ、2030年帰属分から再び対象になります（所得税法附則第2条第3項）。基礎控除150万ウォンはそのまま受けられます。',
      cYoung: '<b>9歳未満 {n}人</b> — 2018年以降の出生は子の人数控除の対象外です。2026年に出生・養子縁組した子は出生・養子縁組控除で別に計算します。',
      cOld: '<b>20歳超 {n}人</b> — 2006年1月1日以前の出生は基礎控除対象者でないため除外しました（障害者は年齢上限なし）。',
      cIncome: '<b>所得金額100万ウォン超 {n}人</b> — 基礎控除対象者でないため、子の税額控除・出生・養子縁組控除の対象から外れます（給与所得のみなら総給与500万ウォン基準）。',
      cBirth: '<b>出生・養子縁組税額控除 {won}</b> — 2026年の出生・養子縁組届 {n}人。2026年12月31日までの届出分が最後です（法律第22151号附則第21条）。',
      cMarr: '<b>婚姻税額控除 500,000ウォン</b> — 2024〜2026年の婚姻届で1人50万ウォン。2026.12.31の届出分が最後です（特例制限法第92条）。',
      cMarrNo: '<b>婚姻税額控除</b> — 2026年12月31日までに婚姻届を出していれば1人50万ウォンを追加で受けられます（今年が最後）。',
      cTaxCut: '<b>残りの算出税額が不足</b> — {cut} が切り捨てられます。残りの算出税額 {tax} までのみ反映されます（第61条第2項）。',
      cTaxOk: '<b>残りの算出税額 {tax}</b> — 税額控除 {c} が全額反映されます。',
      cTaxUnknown: '<b>残りの算出税額</b> — 0とすると納める税が足りると仮定します。ホームタックス年末精算プレビューで決定税額を確認してください。',
      cStd: '<b>13万ウォンの標準税額控除と併用可</b> — 子の税額控除・婚姻税額控除は特別税額控除とは別枠なので、標準税額控除（第59条の4第9項）を受けてもそのまま受けられます。',
      cBasic: '<b>基礎控除は別枠</b> — 基礎控除対象の子は1人あたり年150万ウォンの所得控除を子の税額控除と別に受けられます。'
    }
  };

  var L = T[CODE] || T.ko;

  function tpl(s, o) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return o && o[k] !== undefined ? o[k] : m;
    });
  }
  function fmtWon(n) { return tpl(L.won, { v: fmtNum(n) }); }

  /* ---------- 행 렌더 ---------- */
  function kidRow(k, i) {
    var n = i + 1;
    var ordOpts = [[0, L.orderAuto], [1, L.order1], [2, L.order2], [3, L.order3]].map(function (o) {
      return '<option value="' + o[0] + '"' + (Number(k.order) === o[0] ? ' selected' : '') + '>' + esc(o[1]) + '</option>';
    }).join('');
    function chk(cls, key, val) {
      return '<label><input type="checkbox" class="' + cls + '"' + (val ? ' checked' : '') + '> <span>' + esc(L[key]) + '</span></label>';
    }
    var yid = 'ctc-k' + i + '-year', oid = 'ctc-k' + i + '-order';
    return '<div class="ctc-kid" data-i="' + i + '">' +
      '<div class="ctc-kid-head">' +
        '<span class="ctc-kid-n">' + esc(tpl(L.kidN, { n: n })) + '</span>' +
        '<button type="button" class="ctc-del" aria-label="' + esc(tpl(L.delN, { n: n })) + '">' + esc(L.del) + '</button>' +
      '</div>' +
      '<div class="ctc-kid-grid">' +
        '<div class="ad-f"><label for="' + yid + '">' + esc(L.fYear) + '</label>' +
          '<input id="' + yid + '" class="ctc-year" type="number" inputmode="numeric" min="1950" max="2026" step="1" value="' + (k.year || '') + '" aria-label="' + esc(tpl(L.yearAria, { n: n })) + '"></div>' +
        '<div class="ad-f"><label for="' + oid + '">' + esc(L.fOrder) + '</label>' +
          '<select id="' + oid + '" class="ctc-order" aria-label="' + esc(tpl(L.orderAria, { n: n })) + '">' + ordOpts + '</select></div>' +
      '</div>' +
      '<div class="ctc-kid-chks">' +
        chk('ctc-born', 'chkBorn', k.born) +
        chk('ctc-dis', 'chkDis', k.dis) +
        chk('ctc-over', 'chkOver', k.over) +
      '</div>' +
      '<p class="ctc-kid-cap">—</p>' +
    '</div>';
  }

  function renderKids() {
    var box = $('ctc-kid-list');
    if (!box) return;
    if (!kids.length) {
      box.innerHTML = '<p class="ctc-empty">' + esc(L.kidEmpty) + '</p>';
      return;
    }
    box.innerHTML = kids.map(kidRow).join('');
  }

  function syncKids() {
    var box = $('ctc-kid-list');
    if (!box) return;
    var rows = box.querySelectorAll('.ctc-kid');
    for (var i = 0; i < rows.length && i < kids.length; i++) {
      var r = rows[i];
      var y = numEl(r.querySelector('.ctc-year'));
      kids[i].year = y > 0 ? y : 0;
      var o = r.querySelector('.ctc-order');
      kids[i].order = o ? parseInt(o.value, 10) || 0 : 0;
      var b = r.querySelector('.ctc-born');
      var d = r.querySelector('.ctc-dis');
      var v = r.querySelector('.ctc-over');
      kids[i].born = b ? !!b.checked : false;
      kids[i].dis = d ? !!d.checked : false;
      kids[i].over = v ? !!v.checked : false;
    }
  }

  function readKids() {
    var box = $('ctc-kid-list');
    var out = [];
    if (!box) return out;
    var rows = box.querySelectorAll('.ctc-kid');
    for (var i = 0; i < rows.length; i++) {
      var row = rows[i];
      out.push({
        el: row,
        year: numEl(row.querySelector('.ctc-year')),
        order: (function () { var o = row.querySelector('.ctc-order'); return o ? parseInt(o.value, 10) || 0 : 0; })(),
        born: (function () { var b = row.querySelector('.ctc-born'); return b ? !!b.checked : false; })(),
        dis: (function () { var d = row.querySelector('.ctc-dis'); return d ? !!d.checked : false; })(),
        over: (function () { var v = row.querySelector('.ctc-over'); return v ? !!v.checked : false; })()
      });
    }
    return out;
  }

  /* ---------- 순수 계산 모델 (DOM 없이 테스트 가능) ---------- */
  function computeModel(inp) {
    inp = inp || {};
    var rowsIn = inp.kids || [];
    var married = !!inp.married;
    var tax = inp.tax || 0;
    var out = {
      rows: [], eligibleCount: 0, countCredit: 0, birthCredit: 0, birthCount: 0,
      marriageCredit: 0, total: 0, applied: 0, taxCut: 0, localTax: 0, save: 0,
      ex2017: 0, young: 0, old: 0, income: 0, excludedCount: 0, birthLabels: []
    };

    /* 자동 순위: 유효한 출생연도를 가진 자녀를 출생연도 순(같은 연도는 입력 순)으로 줄 세움 */
    var valid = [];
    for (var i = 0; i < rowsIn.length; i++) {
      var r0 = rowsIn[i];
      if (r0 && r0.year > 0) valid.push({ i: i, y: r0.year });
    }
    valid.sort(function (a, b) { return a.y - b.y || a.i - b.i; });
    var autoRank = {};
    for (var v = 0; v < valid.length; v++) autoRank[valid[v].i] = v + 1;

    for (var k = 0; k < rowsIn.length; k++) {
      var r = rowsIn[k] || {};
      var y = r.year || 0;
      var dis = !!r.dis, over = !!r.over, born = !!r.born;
      var res = { year: y, age: y > 0 ? LAW.year - y : 0, reason: '', eligible: false, basic: false, born: born, birthAmt: 0, birthRank: 0, orderLabel: '' };
      if (y > 0) {
        res.basic = !over && (dis || y >= LAW.basicMinYear);
        if (over) res.reason = 'income';
        else if (y === LAW.excludedYear) res.reason = 'ex2017';
        else if (y > LAW.eligibleMaxYear) res.reason = 'young';
        else if (y < LAW.basicMinYear && !dis) res.reason = 'old';
        else res.reason = 'ok';
        res.eligible = res.reason === 'ok';

        if (born) {
          var rank = r.order > 0 ? r.order : (autoRank[k] || 1);
          res.birthRank = rank;
          if (res.basic) {
            res.birthAmt = LAW.birth[Math.min(rank, 3) - 1];
            res.orderLabel = rank >= 3 ? L.ord3 : (rank === 2 ? L.ord2 : L.ord1);
          }
        }
        if (res.eligible) out.eligibleCount++;
        if (res.reason === 'ex2017') out.ex2017++;
        else if (res.reason === 'young') out.young++;
        else if (res.reason === 'old') out.old++;
        else if (res.reason === 'income') out.income++;
        out.birthCredit += res.birthAmt;
        if (res.birthAmt > 0) { out.birthCount++; out.birthLabels.push(res.orderLabel); }
      }
      out.rows.push(res);
    }

    var n = out.eligibleCount;
    out.countCredit = n <= 0 ? 0 : (n === 1 ? LAW.count1 : (n === 2 ? LAW.count2 : LAW.count3 + (n - 2) * LAW.extra));
    out.excludedCount = out.ex2017 + out.young + out.old + out.income;
    out.marriageCredit = married ? LAW.marriage : 0;
    out.total = out.countCredit + out.birthCredit + out.marriageCredit;
    out.applied = tax > 0 ? Math.min(out.total, tax) : out.total;
    out.taxCut = tax > 0 ? Math.max(0, out.total - tax) : 0;
    out.localTax = Math.round(out.applied * LAW.local);
    out.save = out.applied + out.localTax;
    return out;
  }

  function calc() {
    var rows = readKids();
    var inp = {
      kids: rows.map(function (r) { return { year: r.year, order: r.order, born: r.born, dis: r.dis, over: r.over }; }),
      married: $('ctc-married') ? !!$('ctc-married').checked : false,
      tax: num('ctc-tax')
    };
    var m = computeModel(inp);
    var married = inp.married, tax = inp.tax;

    /* 행별 요약 */
    for (var i = 0; i < rows.length; i++) {
      var rr = m.rows[i] || { year: 0, reason: '', birthAmt: 0, orderLabel: '' };
      var capEl = rows[i].el.querySelector('.ctc-kid-cap');
      if (!capEl) continue;
      var line = '', cls = '';
      if (!rr.year) {
        line = L.rNoYear;
      } else {
        if (rr.reason === 'ok') { line = tpl(rr.year < LAW.basicMinYear ? L.rOkDis : L.rOk, { y: rr.year, age: rr.age }); cls = 'is-ok'; }
        else if (rr.reason === 'ex2017') line = L.rEx2017;
        else if (rr.reason === 'young') line = tpl(L.rYoung, { y: rr.year, age: rr.age });
        else if (rr.reason === 'old') line = tpl(L.rOld, { y: rr.year, age: rr.age });
        else if (rr.reason === 'income') line = L.rIncome;
        if (rr.birthAmt > 0) line += tpl(L.rBirthAdd, { ord: rr.orderLabel, won: fmtWon(rr.birthAmt) });
        else if (rr.born && !rr.basic) line += L.rBirthNone;
        if (rr.reason !== 'ok' && rr.birthAmt > 0) cls = 'is-ok';
        if (rr.reason !== 'ok' && rr.birthAmt <= 0) cls = 'is-cut';
      }
      capEl.textContent = line;
      capEl.classList.remove('is-ok', 'is-cut');
      if (cls) capEl.classList.add(cls);
    }

    var n = m.eligibleCount, countCredit = m.countCredit, birthCredit = m.birthCredit, marriageCredit = m.marriageCredit;
    var total = m.total, applied = m.applied, taxCut = m.taxCut, localTax = m.localTax, save = m.save;

    /* ---------- KPI ---------- */
    var el;
    if ((el = $('ctc-k-count'))) el.textContent = fmtWon(countCredit);
    if ((el = $('ctc-k-count-sub'))) el.textContent = n > 0 ? tpl(L.kCountSub, { n: n }) : L.kCountSubZero;
    if ((el = $('ctc-k-birth'))) el.textContent = fmtWon(birthCredit);
    if ((el = $('ctc-k-birth-sub'))) el.textContent = m.birthCount > 0 ? L.kBirthSub : L.kBirthSubZero;
    if ((el = $('ctc-k-total'))) el.textContent = fmtWon(applied);
    if ((el = $('ctc-k-total-sub'))) el.textContent = taxCut > 0 ? L.kTotalSubCut : L.kTotalSub;
    if ((el = $('ctc-k-save'))) el.textContent = fmtWon(save);

    /* ---------- 단계 칩 ---------- */
    function setStep(id, cls, v, d) {
      var box = $(id);
      if (!box) return;
      box.classList.remove('is-pass', 'is-fail', 'is-check');
      if (cls) box.classList.add(cls);
      var vv = box.querySelector('.v'), dd = box.querySelector('.d');
      if (vv) vv.textContent = v;
      if (dd) dd.textContent = d;
    }
    setStep('ctc-st-elig', n > 0 ? 'is-pass' : '', tpl(L.stEligV, { n: n }), n > 0 ? L.stEligD : L.stEligD0);
    setStep('ctc-st-count', n > 0 ? 'is-pass' : '', fmtWon(countCredit),
      n === 0 ? L.stCountD0 : (n === 1 ? L.stCountD1 : (n === 2 ? L.stCountD2 : tpl(L.stCountD3, { x: n - 2 }))));
    if (m.birthCount > 0) setStep('ctc-st-birth', 'is-pass', fmtWon(birthCredit), tpl(L.stBirthDlast, { ord: m.birthLabels.join(' + ') }));
    else setStep('ctc-st-birth', '', fmtWon(0), L.stBirthDnone);
    if (married) setStep('ctc-st-marr', 'is-pass', fmtWon(marriageCredit), L.stMarrD1);
    else setStep('ctc-st-marr', '', L.stMarrV0, L.stMarrD0);
    if (tax > 0) {
      if (applied <= 0) setStep('ctc-st-tax', 'is-fail', L.stTaxZero, tpl(L.stTaxCutD, { tax: fmtWon(tax) }));
      else if (taxCut > 0) setStep('ctc-st-tax', 'is-fail', tpl(L.stTaxCut, { v: fmtWon(taxCut) }), tpl(L.stTaxCutD, { tax: fmtWon(tax) }));
      else setStep('ctc-st-tax', 'is-pass', L.stTaxOk, tpl(L.stTaxOkD, { tax: fmtWon(tax) }));
    } else setStep('ctc-st-tax', 'is-check', L.stTaxNoCap, L.stTaxNoCapD);
    setStep('ctc-st-excl', m.excludedCount > 0 ? 'is-check' : '', m.excludedCount > 0 ? tpl(L.stExclV, { n: m.excludedCount }) : L.stExclV0,
      m.excludedCount > 0 ? tpl(L.stExclD, { n: m.excludedCount }) : L.stExclD0);

    /* ---------- 판정 문장 ---------- */
    var vbox = $('ctc-verdict');
    if (vbox) {
      var vcls = '', vhtml = '';
      if (total <= 0 && n <= 0 && m.birthCount <= 0) {
        vcls = 'is-note'; vhtml = L.vZero;
      } else if (tax > 0 && applied <= 0) {
        vcls = 'is-fail'; vhtml = L.vTaxZero;
      } else if (taxCut > 0) {
        vcls = 'is-fail'; vhtml = tpl(L.vTaxCut, { tax: fmtWon(tax), c: fmtWon(applied), s: fmtWon(save), cut: fmtWon(taxCut) });
      } else {
        vcls = 'is-pass'; vhtml = tpl(L.vOk, { c: fmtWon(countCredit), b: fmtWon(birthCredit), m: fmtWon(marriageCredit), t: fmtWon(total), s: fmtWon(save) });
      }
      if (m.ex2017 > 0) vhtml += tpl(L.vEx2017, { n: m.ex2017 });
      if (total > 0) vhtml += L.vLast + L.vStdOk;
      vbox.classList.remove('is-pass', 'is-fail', 'is-note');
      if (vcls) vbox.classList.add(vcls);
      var vp = vbox.querySelector('p');
      if (vp) vp.innerHTML = vhtml;
    }

    /* ---------- 계산 내역표 ---------- */
    var body = $('ctc-detail');
    if (body) {
      var out = [];
      out.push('<tr><td>' + L.rCountHead + '</td><td class="num">' + (n > 0 ? tpl(L.rCountD, { n: n }) : L.rCountNone) + '</td><td>' + L.stEligD + '</td></tr>');
      out.push('<tr><td>' + L.rCountCredit + '</td><td class="num"><b>' + fmtWon(countCredit) + '</b></td><td>' +
        tpl(L.rCountCreditD, { n: n, won: fmtWon(countCredit) }) + '</td></tr>');
      out.push('<tr><td>' + L.rBirthHead + '</td><td class="num">' + (m.birthCount > 0 ? tpl(L.rBirthHeadD, { n: m.birthCount }) : L.rBirthHeadD0) + '</td><td>' +
        (m.birthCount > 0 ? m.birthLabels.join(', ') : L.rBirthHeadD0) + '</td></tr>');
      out.push('<tr><td>' + L.rBirthCredit + '</td><td class="num">' + fmtWon(birthCredit) + '</td><td>' +
        (m.birthCount > 0 ? L.rBirthCreditD : L.rBirthCreditD0) + '</td></tr>');
      out.push('<tr><td>' + L.rMarr + '</td><td class="num">' + fmtWon(marriageCredit) + '</td><td>' + (married ? L.rMarrD : L.rMarrD0) + '</td></tr>');
      out.push('<tr class="is-now"><td>' + L.rTotal + '</td><td class="num"><b>' + fmtWon(total) + '</b></td><td>' + L.rTotalD + '</td></tr>');
      out.push('<tr><td>' + L.rTax + '</td><td class="num">' + fmtWon(applied) + '</td><td>' +
        (tax > 0 ? (taxCut > 0 ? tpl(L.rTaxCutD, { tax: fmtWon(tax), cut: fmtWon(taxCut) }) : tpl(L.rTaxOkD, { tax: fmtWon(tax) })) : L.rTaxSkipD) + '</td></tr>');
      out.push('<tr><td>' + L.rLocal + '</td><td class="num">' + fmtWon(localTax) + '</td><td>' + L.rLocalD + '</td></tr>');
      out.push('<tr><td>' + L.rSave + '</td><td class="num"><b>' + fmtWon(save) + '</b></td><td>' + L.rSaveD + '</td></tr>');
      body.innerHTML = out.join('');
    }

    /* ---------- 체크리스트 ---------- */
    var checks = $('ctc-checks');
    if (checks) {
      var items = [];
      if (n > 0) items.push(['ok', L.nOk, tpl(L.cCountOk, { n: n, won: fmtWon(countCredit) })]);
      else items.push(['note', L.nNote, L.cCountNone]);
      if (m.ex2017 > 0) items.push(['no', L.nNo, tpl(L.cEx2017, { n: m.ex2017 })]);
      if (m.young > 0) items.push(['note', L.nNote, tpl(L.cYoung, { n: m.young })]);
      if (m.old > 0) items.push(['no', L.nNo, tpl(L.cOld, { n: m.old })]);
      if (m.income > 0) items.push(['no', L.nNo, tpl(L.cIncome, { n: m.income })]);
      if (m.birthCount > 0) items.push(['ok', L.nOk, tpl(L.cBirth, { won: fmtWon(birthCredit), n: m.birthCount })]);
      if (married) items.push(['ok', L.nOk, L.cMarr]);
      else items.push(['note', L.nNote, L.cMarrNo]);
      if (tax > 0 && taxCut > 0) items.push(['no', L.nNo, tpl(L.cTaxCut, { cut: fmtWon(taxCut), tax: fmtWon(tax) })]);
      else if (tax > 0) items.push(['ok', L.nOk, tpl(L.cTaxOk, { tax: fmtWon(tax), c: fmtWon(applied) })]);
      else items.push(['note', L.nNote, L.cTaxUnknown]);
      items.push(['note', L.nNote, L.cStd]);
      items.push(['note', L.nNote, L.cBasic]);
      checks.innerHTML = items.map(function (it) {
        return '<li class="is-' + it[0] + '"><span class="m">' + it[1] + '</span><span>' + it[2] + '</span></li>';
      }).join('');
    }
  }

  function bind() {
    var ids = ['ctc-married', 'ctc-tax'];
    ids.forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', calc);
      el.addEventListener('change', calc);
    });
    var list = $('ctc-kid-list');
    if (list) {
      list.addEventListener('input', calc);
      list.addEventListener('change', calc);
      list.addEventListener('click', function (e) {
        var btn = e.target && e.target.closest ? e.target.closest('.ctc-del') : null;
        if (!btn) return;
        var row = btn.closest('.ctc-kid');
        var idx = row ? parseInt(row.getAttribute('data-i'), 10) : -1;
        if (idx >= 0 && idx < kids.length) {
          syncKids();
          kids.splice(idx, 1);
          renderKids();
          calc();
        }
      });
    }
    var add = $('ctc-add');
    if (add) add.addEventListener('click', function () {
      syncKids();
      kids.push({ year: 0, born: false, dis: false, over: false, order: 0 });
      renderKids();
      calc();
      var rows = list ? list.querySelectorAll('.ctc-kid') : [];
      var last = rows[rows.length - 1];
      if (last) {
        var inp = last.querySelector('.ctc-year');
        if (inp && inp.focus) inp.focus();
      }
    });
  }

  function init() { renderKids(); bind(); calc(); }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
  window.IBChildTaxCredit = { calc: calc, render: renderKids, compute: computeModel, T: T };
})();
