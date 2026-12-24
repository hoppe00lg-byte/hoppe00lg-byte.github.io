/* =========================================================
   INSIGHT BRIEF — 교육비 세액공제 계산기 (education-credit)
   · 입력: 본인 대학·대학원 등록금 / 직업능력개발훈련 수강료 /
           본인 학자금대출 원리금 상환액, 부양가족(학생별 유형·교육비·
           예능학원·체육시설·교복·현장체험학습), 장애인 특수교육비,
           (선택) 남은 소득세, 표준세액공제 비교 여부
   · 출력: 학생 1명당 한도(취학전·초중고 300만, 대학생 900만) 적용
           공제 대상 교육비, 교복 50만·현장체험학습 30만 한도,
           세액공제액 15% (지방소득세 포함 16.5%), 남은 소득세 한도,
           표준세액공제 13만 원과의 비교
   · 근거: 소득세법 제59조의4 제3항(시행 2026.1.1, 법률 제21221호) · 제61조
           소득세법 시행령 제118조의6(시행 2026.12.3, 대통령령 제36878호)
           국세청 연말정산 안내
   · 모든 계산은 브라우저 안에서만 합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 법정 기준값 (2026년 귀속) ---------- */
  var LAW = {
    rate: 0.15,               /* 제59조의4 제3항 — 15% */
    local: 0.10,              /* 지방소득세 10% */
    capYoung: 3000000,        /* 취학 전·초·중·고 1명당 연 300만 원 */
    capUniv: 9000000,         /* 대학생 1명당 연 900만 원 */
    capUniform: 500000,       /* 교복(중·고) 1명당 연 50만 원 */
    capTrip: 300000,          /* 현장체험학습(초·중·고) 1명당 연 30만 원 */
    standard: 130000          /* 표준세액공제 연 13만 원 (제59조의4 제9항) */
  };

  var TYPES = {
    pre:    { cap: LAW.capYoung, art: true,  uni: false, trip: false },
    elem:   { cap: LAW.capYoung, art: true,  uni: false, trip: true  },
    school: { cap: LAW.capYoung, art: false, uni: true,  trip: true  },
    univ:   { cap: LAW.capUniv,  art: false, uni: false, trip: false }
  };
  var TYPE_ORDER = ['pre', 'elem', 'school', 'univ'];

  /* 기본 예시: 초등 저학년 1명(수업료 260만 + 예능 40만 = 한도 300만) + 대학생 1명(800만) */
  var DEFAULTS = [
    { type: 'elem', base: 2600000, art: 400000, uni: 0, trip: 0 },
    { type: 'univ', base: 8000000, art: 0, uni: 0, trip: 0 }
  ];
  var students = DEFAULTS.map(function (s) { return { type: s.type, base: s.base, art: s.art, uni: s.uni, trip: s.trip }; });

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
      stuN: '학생 {n}', del: '삭제', delN: '학생 {n} 삭제', stuEmpty: '학생이 없습니다. 아래 “학생 추가”로 자녀 교육비를 넣으세요.',
      type_pre: '취학 전 아동 (어린이집·유치원)',
      type_elem: '초등 저학년 (9세 미만 또는 초등 2학년 이하)',
      type_school: '그 외 초·중·고등학생',
      type_univ: '대학생',
      typeAria: '학생 {n} 유형',
      fBase: '수업료·보육료·입학금·급식비·교과서 등 (원)',
      fArt: '예능학원·체육시설 수강료 (취학전·초저학년만 · 원)',
      fUni: '교복 (중·고, 최대 50만 · 원)',
      fTrip: '현장체험학습 (초·중·고, 최대 30만 · 원)',
      capOk: '인정 {q}', capCut: '인정 {q} · 한도 초과 {cut}', capExcl: ' · 유형에 맞지 않아 제외 {ex}',
      kBaseSub: '한도 적용 후', kBaseSubZero: '교육비를 입력하세요',
      kCreditSub: '공제 대상 × 15%', kCreditSubCut: '남은 소득세 한도 적용',
      kStdSub: '표준세액공제 13만 원 기준', kStdSubWin: '교육비 공제가 유리', kStdSubLose: '표준세액공제가 유리', kStdSubSame: '같음', kStdSubSkip: '다른 공제 있음 → 비교 안 함',
      stSelfD: '본인 {a} + 장애인 {b}', stSelfNone: '한도 없음',
      stPreNone: '해당 없음', stPreD: '{n}명 · 한도 내', stPreCutD: '{n}명 · 한도 초과 {v}',
      stUnivNone: '해당 없음', stUnivD: '{n}명 · 한도 내', stUnivCutD: '{n}명 · 한도 초과 {v}',
      stCutOk: '0원', stCutOkD: '한도 내', stCutD: '한도·유형으로 제외',
      stStdNone: '—', stStdSkipD: '다른 특별세액공제가 있음', stStdWinV: '+{v}', stStdWinD: '표준세액공제 13만 원보다 유리', stStdLoseV: '−{v}', stStdLoseD: '표준세액공제가 유리', stStdSameV: '같음', stStdSameD: '표준세액공제 130,000원과 같음',
      stTaxNoCap: '한도 없음', stTaxNoCapD: '남은 소득세를 넣지 않음',
      stTaxOk: '모두 반영', stTaxOkD: '남은 소득세 {tax} 이내',
      stTaxCut: '{v} 잘림', stTaxCutD: '남은 소득세 {tax} 초과', stTaxZero: '0원', stTaxZeroD: '남은 소득세 없음',
      vZero: '교육비가 입력되지 않아 세액공제는 0원입니다. 자녀 교육비를 넣으면 15%(지방세 포함 16.5%)를 계산합니다. 초등 자녀 300만 원이면 <b>450,000원</b>(지방세 포함 495,000원)입니다.',
      vOk: '공제 대상 교육비 {base} × 15% = 세액공제 <b>{c}</b>, 지방소득세 포함 <b>{s}</b>이 줄어듭니다.',
      vTaxCut: '남은 소득세 {tax}에 막혀 실제 반영은 세액공제 <b>{c}</b>(지방세 포함 {s})이고, <b>{cut}</b>은 공제되지 않습니다(소득세법 제61조 제1항).',
      vTaxZero: '남은 소득세가 0원이라 지금은 줄어드는 세금이 없습니다. 다른 세액공제를 반영한 뒤 남은 소득세를 다시 넣어 보세요.',
      vCut: ' 한도·유형으로 <b>{cut}</b>은 공제 대상에서 빠졌습니다.',
      vStdWin: ' 표준세액공제 13만 원보다 <b>{v}</b> 유리합니다.',
      vStdLose: ' 표준세액공제 13만 원이 <b>{v}</b> 더 큽니다 — 다른 특별세액공제가 없다면 표준세액공제가 유리합니다.',
      vStdSame: ' 표준세액공제 13만 원과 같습니다.',
      vStdSkip: ' (다른 특별세액공제가 있어 표준세액공제 비교는 생략했습니다.)',
      rSelf: '본인 교육비 (한도 없음)', rSelfD: '대학·대학원 {u} + 직업훈련 {v} + 학자금대출 {l}',
      rDis: '장애인 특수교육비 (한도 없음)', rDisD: '직계존속 포함 · 한도 없음',
      rPre: '취학전·초·중·고등학생 {n}명', rPreNone: '취학전·초·중·고등학생', rPreD: '입력 {in} · 1명당 300만 원 한도', rPreCut: ' (한도·유형 제외 {cut})',
      rUniv: '대학생 {n}명', rUnivNone: '대학생', rUnivD: '입력 {in} · 1명당 900만 원 한도', rUnivCut: ' (한도·유형 제외 {cut})',
      rSum: '공제 대상 교육비 합계', rSumD: '위 항목 합산',
      rRate: '공제율', rRateV: '15%', rRateD: '소득세법 제59조의4 제3항',
      rCredit: '세액공제액 (소득세)', rCreditD: '{q} × 15% (원 미만 버림)',
      rTax: '남은 소득세 한도 반영', rTaxOkD: '남은 소득세 {tax} — 모두 반영', rTaxCutD: '남은 소득세 {tax} — 초과 {cut} 잘림 (제61조 제1항)', rTaxSkipD: '남은 소득세를 넣지 않아 한도 없이 계산',
      rLocal: '지방소득세', rLocalD: '소득세 공제액의 10%',
      rSave: '절감 세액 합계', rSaveD: '소득세 공제액 + 지방소득세',
      nOk: '확인', nNo: '주의', nNote: '참고',
      cCapOk: '<b>한도</b> — 모든 학생이 1명당 한도(취학전·초중고 300만, 대학생 900만 원) 안입니다.',
      cCapCut: '<b>한도 초과 {v}</b> — 학생 1명당 한도를 넘은 금액은 공제되지 않고 다음 해로 이월되지 않습니다.',
      cExcl: '<b>유형에 맞지 않는 항목 {v}</b> — 예능학원·체육시설 수강료는 취학 전·초등 저학년만, 교복은 중·고만, 현장체험학습은 초·중·고만 대상입니다.',
      cUniformCut: '<b>교복 50만 원 한도</b> — {v}은 50만 원을 넘어 제외했습니다.',
      cTripCut: '<b>현장체험학습 30만 원 한도</b> — {v}은 30만 원을 넘어 제외했습니다.',
      cStdWin: '<b>표준세액공제 13만 원 대비</b> — 교육비 공제가 {v} 유리합니다.',
      cStdLose: '<b>표준세액공제 13만 원이 유리</b> — 교육비 공제액 {c}이 13만 원보다 {v} 적습니다. 다른 특별세액공제가 없다면 표준세액공제를 선택하세요.',
      cStdSame: '<b>표준세액공제와 같음</b> — 어느 쪽을 택해도 130,000원입니다.',
      cStdSkip: '<b>표준세액공제 비교 생략</b> — 다른 특별세액공제(의료비·보험료·기부금)나 월세·주택자금 소득공제가 있으면 표준세액공제는 이미 받을 수 없습니다.',
      cTaxOk: '<b>남은 소득세 {tax}</b> — 세액공제 {c}이 모두 반영됩니다.',
      cTaxCut: '<b>남은 소득세 부족</b> — {cut}이 잘립니다. 남은 소득세 {tax}까지만 반영됩니다(제61조 제1항).',
      cTaxUnknown: '<b>남은 소득세</b> — 0으로 두면 낼 세금이 충분한 것으로 가정합니다. 홈택스 연말정산 미리보기에서 결정세액을 확인하세요.',
      cSoloNote: '<b>2026년 소득요건 폐지</b> — 대상 가족(배우자·직계비속·형제자매·입양자·위탁아동)의 소득·나이와 관계없이 공제 대상입니다. 대학원생과 직계존속 일반 교육비는 제외입니다.',
      cLoanNote: '<b>학자금대출</b> — 본인 명의 등록금 대출의 원리금 상환액만 공제됩니다. 자녀 대출은 자녀가 상환할 때 자녀가 공제받습니다.'
    },
    en: {
      won: '₩{v}', dash: '—', won0: '₩0',
      stuN: 'Student {n}', del: 'Remove', delN: 'Remove student {n}', stuEmpty: 'No students. Use "Add student" below to enter a child\'s education costs.',
      type_pre: 'Pre-school (daycare, kindergarten)',
      type_elem: 'Lower elementary (under 9 or grade 1–2)',
      type_school: 'Other elementary, middle, high school',
      type_univ: 'University student',
      typeAria: 'Student {n} type',
      fBase: 'Tuition, care, admission, meals, textbooks (KRW)',
      fArt: 'Arts academy / sports facility fees (pre-school & lower elementary only · KRW)',
      fUni: 'School uniform (middle/high school, max ₩500k · KRW)',
      fTrip: 'Field trips (elementary/middle/high, max ₩300k · KRW)',
      capOk: 'Recognized {q}', capCut: 'Recognized {q} · over cap {cut}', capExcl: ' · excluded by type {ex}',
      kBaseSub: 'After per-student caps', kBaseSubZero: 'Enter education costs',
      kCreditSub: 'Eligible × 15%', kCreditSubCut: 'Capped by remaining tax',
      kStdSub: 'vs standard credit ₩130,000', kStdSubWin: 'Education credit is better', kStdSubLose: 'Standard credit is better', kStdSubSame: 'Same', kStdSubSkip: 'Other credits → not compared',
      stSelfD: 'Self {a} + disability {b}', stSelfNone: 'No cap',
      stPreNone: 'None', stPreD: '{n} student(s) · within cap', stPreCutD: '{n} student(s) · over cap {v}',
      stUnivNone: 'None', stUnivD: '{n} student(s) · within cap', stUnivCutD: '{n} student(s) · over cap {v}',
      stCutOk: '₩0', stCutOkD: 'Within caps', stCutD: 'excluded by cap or type',
      stStdNone: '—', stStdSkipD: 'Other special credits claimed', stStdWinV: '+{v}', stStdWinD: 'Better than standard credit ₩130,000', stStdLoseV: '−{v}', stStdLoseD: 'Standard credit is better', stStdSameV: 'Same', stStdSameD: 'Equals standard credit ₩130,000',
      stTaxNoCap: 'No cap', stTaxNoCapD: 'No remaining tax entered',
      stTaxOk: 'All applied', stTaxOkD: 'Within remaining tax {tax}',
      stTaxCut: '{v} cut', stTaxCutD: 'Exceeds remaining tax {tax}', stTaxZero: '₩0', stTaxZeroD: 'No remaining tax',
      vZero: 'No education costs entered, so the tax credit is ₩0. Enter a child\'s costs to calculate 15% (16.5% with local tax). ₩3,000,000 for an elementary child gives <b>₩450,000</b> (₩495,000 with local tax).',
      vOk: 'Eligible education costs {base} × 15% = tax credit <b>{c}</b>, or <b>{s}</b> with local income tax.',
      vTaxCut: 'Limited by the remaining tax {tax}, the applied credit is <b>{c}</b> (with local tax {s}) and <b>{cut}</b> is not credited (Income Tax Act Art. 61(1)).',
      vTaxZero: 'Remaining tax is ₩0, so nothing is saved right now. Enter the tax left after other credits and check again.',
      vCut: ' <b>{cut}</b> was excluded by caps or student type.',
      vStdWin: ' That is <b>{v}</b> better than the ₩130,000 standard credit.',
      vStdLose: ' The ₩130,000 standard credit is <b>{v}</b> larger — choose it if you claim no other special credit.',
      vStdSame: ' Equal to the ₩130,000 standard credit.',
      vStdSkip: ' (Standard-credit comparison skipped because another special credit is claimed.)',
      rSelf: 'Own education costs (no cap)', rSelfD: 'College/grad {u} + vocational {v} + student loan {l}',
      rDis: 'Special education for a disabled dependent (no cap)', rDisD: 'Including parents · no cap',
      rPre: 'Pre-school/elementary/middle/high: {n}', rPreNone: 'Pre-school/elementary/middle/high', rPreD: 'Entered {in} · cap ₩3m per student', rPreCut: ' (excluded {cut})',
      rUniv: 'University students: {n}', rUnivNone: 'University students', rUnivD: 'Entered {in} · cap ₩9m per student', rUnivCut: ' (excluded {cut})',
      rSum: 'Total eligible education costs', rSumD: 'Sum of the items above',
      rRate: 'Credit rate', rRateV: '15%', rRateD: 'Income Tax Act Art. 59-4(3)',
      rCredit: 'Tax credit (income tax)', rCreditD: '{q} × 15% (rounded down to the won)',
      rTax: 'Remaining-tax cap applied', rTaxOkD: 'Remaining tax {tax} — all applied', rTaxCutD: 'Remaining tax {tax} — {cut} cut (Art. 61(1))', rTaxSkipD: 'No remaining tax entered — calculated without a cap',
      rLocal: 'Local income tax', rLocalD: '10% of the income tax credit',
      rSave: 'Total savings', rSaveD: 'Income tax credit + local income tax',
      nOk: 'OK', nNo: 'Check', nNote: 'Note',
      cCapOk: '<b>Caps</b> — every student is within the per-student cap (₩3m pre-school/elementary/middle/high, ₩9m university).',
      cCapCut: '<b>Over cap {v}</b> — amounts above the per-student cap are not credited and do not carry over.',
      cExcl: '<b>Items not matching the student type {v}</b> — arts/sports fees apply only to pre-school and lower elementary; uniforms only to middle/high school; field trips to elementary/middle/high school.',
      cUniformCut: '<b>Uniform cap ₩500,000</b> — {v} above the cap was excluded.',
      cTripCut: '<b>Field-trip cap ₩300,000</b> — {v} above the cap was excluded.',
      cStdWin: '<b>vs standard credit ₩130,000</b> — the education credit is {v} better.',
      cStdLose: '<b>The ₩130,000 standard credit is better</b> — the education credit {c} is {v} smaller. Choose the standard credit if you claim no other special credit.',
      cStdSame: '<b>Equal to the standard credit</b> — either way gives ₩130,000.',
      cStdSkip: '<b>Standard-credit comparison skipped</b> — if you claim another special credit (medical, insurance, donations) or the rent/housing-fund deduction, you cannot take the standard credit anyway.',
      cTaxOk: '<b>Remaining tax {tax}</b> — the full credit {c} is applied.',
      cTaxCut: '<b>Not enough remaining tax</b> — {cut} is cut; only up to the remaining tax {tax} applies (Art. 61(1)).',
      cTaxUnknown: '<b>Remaining tax</b> — left at 0, the calculator assumes you have enough tax. Check your determined tax in the Hometax year-end preview.',
      cSoloNote: '<b>2026 income requirement removed</b> — family members (spouse, descendants, siblings, adopted/ foster children) qualify regardless of income or age. Graduate students and parents\' general education costs are excluded.',
      cLoanNote: '<b>Student loans</b> — only principal and interest payments on your own tuition loan qualify. A child\'s loan is credited to the child when they repay it.'
    },
    zh: {
      won: '₩{v}', dash: '—', won0: '₩0',
      stuN: '学生 {n}', del: '删除', delN: '删除学生 {n}', stuEmpty: '没有学生。请用下方“添加学生”输入子女教育费。',
      type_pre: '学龄前儿童（托儿所·幼儿园）',
      type_elem: '小学低年级（未满9岁或小学1~2年级）',
      type_school: '其他小学·初中·高中生',
      type_univ: '大学生',
      typeAria: '学生 {n} 类型',
      fBase: '学费·保育费·入学金·餐费·教科书等（韩元）',
      fArt: '艺术学院·体育设施学费（仅学龄前·小学低年级 · 韩元）',
      fUni: '校服（初中·高中，最多50万 · 韩元）',
      fTrip: '现场体验学习（小学·初中·高中，最多30万 · 韩元）',
      capOk: '认定 {q}', capCut: '认定 {q} · 超限 {cut}', capExcl: ' · 类型不符剔除 {ex}',
      kBaseSub: '适用限额后', kBaseSubZero: '请输入教育费',
      kCreditSub: '扣除对象 × 15%', kCreditSubCut: '适用剩余所得税限额',
      kStdSub: '对比标准税额扣除13万韩元', kStdSubWin: '教育费扣除更有利', kStdSubLose: '标准税额扣除更有利', kStdSubSame: '相同', kStdSubSkip: '有其他扣除 → 不比较',
      stSelfD: '本人 {a} + 残疾人 {b}', stSelfNone: '无上限',
      stPreNone: '不适用', stPreD: '{n}名 · 限额内', stPreCutD: '{n}名 · 超限 {v}',
      stUnivNone: '不适用', stUnivD: '{n}名 · 限额内', stUnivCutD: '{n}名 · 超限 {v}',
      stCutOk: '₩0', stCutOkD: '限额内', stCutD: '因限额·类型剔除',
      stStdNone: '—', stStdSkipD: '有其他特别税额扣除', stStdWinV: '+{v}', stStdWinD: '比标准税额扣除13万韩元更有利', stStdLoseV: '−{v}', stStdLoseD: '标准税额扣除更有利', stStdSameV: '相同', stStdSameD: '与标准税额扣除130,000韩元相同',
      stTaxNoCap: '无上限', stTaxNoCapD: '未填剩余所得税',
      stTaxOk: '全额适用', stTaxOkD: '在剩余所得税 {tax} 以内',
      stTaxCut: '{v} 被截断', stTaxCutD: '超过剩余所得税 {tax}', stTaxZero: '₩0', stTaxZeroD: '无剩余所得税',
      vZero: '未输入教育费，税额扣除为0韩元。输入子女教育费即可计算15%（含地方税16.5%）。小学子女300万韩元为<b>450,000韩元</b>（含地方税495,000韩元）。',
      vOk: '扣除对象教育费 {base} × 15% = 税额扣除<b>{c}</b>，含地方所得税<b>{s}</b>。',
      vTaxCut: '受剩余所得税 {tax} 限制，实际适用税额扣除<b>{c}</b>（含地方税 {s}），<b>{cut}</b> 无法扣除（所得税法第61条第1项）。',
      vTaxZero: '剩余所得税为0韩元，目前没有可节税额。请填写反映其他税额扣除后的剩余所得税再试。',
      vCut: ' 因限额或类型，<b>{cut}</b> 被排除在扣除对象之外。',
      vStdWin: ' 比标准税额扣除13万韩元多<b>{v}</b> 有利。',
      vStdLose: ' 标准税额扣除13万韩元比教育费扣除多<b>{v}</b> — 若没有其他特别税额扣除，选标准税额扣除更有利。',
      vStdSame: ' 与标准税额扣除13万韩元相同。',
      vStdSkip: ' （有其他特别税额扣除，省略标准税额扣除比较。）',
      rSelf: '本人教育费（无上限）', rSelfD: '大学·研究生 {u} + 职业培训 {v} + 助学贷款 {l}',
      rDis: '残疾人特殊教育费（无上限）', rDisD: '含直系尊亲属 · 无上限',
      rPre: '学龄前·小学·初中·高中 {n}名', rPreNone: '学龄前·小学·初中·高中', rPreD: '输入 {in} · 每人300万韩元限额', rPreCut: '（限额·类型剔除 {cut}）',
      rUniv: '大学生 {n}名', rUnivNone: '大学生', rUnivD: '输入 {in} · 每人900万韩元限额', rUnivCut: '（限额·类型剔除 {cut}）',
      rSum: '扣除对象教育费合计', rSumD: '以上项目合计',
      rRate: '扣除率', rRateV: '15%', rRateD: '所得税法第59条之4第3项',
      rCredit: '税额扣除（所得税）', rCreditD: '{q} × 15%（舍去韩元以下）',
      rTax: '适用剩余所得税限额后', rTaxOkD: '剩余所得税 {tax} — 全额适用', rTaxCutD: '剩余所得税 {tax} — 超出 {cut} 被截断（第61条第1项）', rTaxSkipD: '未填剩余所得税，按无上限计算',
      rLocal: '地方所得税', rLocalD: '所得税扣除额的10%',
      rSave: '节税合计', rSaveD: '所得税扣除额 + 地方所得税',
      nOk: '确认', nNo: '注意', nNote: '参考',
      cCapOk: '<b>限额</b> — 所有学生均在每人限额（学龄前·中小学300万、大学生900万韩元）以内。',
      cCapCut: '<b>超限 {v}</b> — 超过每名学生限额的部分不能扣除，也不结转下年。',
      cExcl: '<b>类型不符项目 {v}</b> — 艺术·体育设施学费仅限学龄前·小学低年级，校服仅限初中·高中，现场体验学习仅限小学·初中·高中。',
      cUniformCut: '<b>校服50万韩元限额</b> — 超过50万韩元的 {v} 已剔除。',
      cTripCut: '<b>现场体验学习30万韩元限额</b> — 超过30万韩元的 {v} 已剔除。',
      cStdWin: '<b>对比标准税额扣除13万韩元</b> — 教育费扣除多 {v} 有利。',
      cStdLose: '<b>标准税额扣除13万韩元更有利</b> — 教育费扣除额 {c} 比13万韩元少 {v}。若没有其他特别税额扣除，请选择标准税额扣除。',
      cStdSame: '<b>与标准税额扣除相同</b> — 任选其一均为130,000韩元。',
      cStdSkip: '<b>省略标准税额扣除比较</b> — 若有其他特别税额扣除（医疗费·保险费·捐赠）或月租·住房资金所得扣除，本来就不能享受标准税额扣除。',
      cTaxOk: '<b>剩余所得税 {tax}</b> — 税额扣除 {c} 全额反映。',
      cTaxCut: '<b>剩余所得税不足</b> — {cut} 被截断，仅反映至剩余所得税 {tax}（第61条第1项）。',
      cTaxUnknown: '<b>剩余所得税</b> — 填0时假定应缴税额充足。请在Hometax年末结算预览中确认决定税额。',
      cSoloNote: '<b>2026年所得要件废除</b> — 对象家属（配偶·直系卑亲属·兄弟姐妹·养子女·受托儿童）无论所得与年龄均可扣除。研究生和直系尊亲属的一般教育费除外。',
      cLoanNote: '<b>助学贷款</b> — 仅限本人名下学费贷款的还本付息额。子女的贷款在子女偿还时由子女扣除。'
    },
    ja: {
      won: '₩{v}', dash: '—', won0: '₩0',
      stuN: '学生 {n}', del: '削除', delN: '学生 {n} を削除', stuEmpty: '学生がいません。下の「学生を追加」から子の教育費を入力してください。',
      type_pre: '就学前児童（保育園・幼稚園）',
      type_elem: '小学校低学年（9歳未満または小学1〜2年生）',
      type_school: 'その他の小・中・高校生',
      type_univ: '大学生',
      typeAria: '学生 {n} の区分',
      fBase: '授業料・保育料・入学金・給食費・教科書など（ウォン）',
      fArt: '芸能学院・体育施設の受講料（就学前・小学低学年のみ · ウォン）',
      fUni: '制服（中・高、最大50万 · ウォン）',
      fTrip: '現場体験学習（小・中・高、最大30万 · ウォン）',
      capOk: '認定 {q}', capCut: '認定 {q} · 限度超過 {cut}', capExcl: ' · 区分不一致で除外 {ex}',
      kBaseSub: '限度適用後', kBaseSubZero: '教育費を入力してください',
      kCreditSub: '控除対象 × 15%', kCreditSubCut: '残余所得税の限度を適用',
      kStdSub: '標準税額控除13万ウォン基準', kStdSubWin: '教育費控除が有利', kStdSubLose: '標準税額控除が有利', kStdSubSame: '同じ', kStdSubSkip: '他の控除あり → 比較しない',
      stSelfD: '本人 {a} + 障害者 {b}', stSelfNone: '限度なし',
      stPreNone: '対象なし', stPreD: '{n}名 · 限度内', stPreCutD: '{n}名 · 限度超過 {v}',
      stUnivNone: '対象なし', stUnivD: '{n}名 · 限度内', stUnivCutD: '{n}名 · 限度超過 {v}',
      stCutOk: '₩0', stCutOkD: '限度内', stCutD: '限度・区分で除外',
      stStdNone: '—', stStdSkipD: '他の特別税額控除あり', stStdWinV: '+{v}', stStdWinD: '標準税額控除13万ウォンより有利', stStdLoseV: '−{v}', stStdLoseD: '標準税額控除が有利', stStdSameV: '同じ', stStdSameD: '標準税額控除130,000ウォンと同じ',
      stTaxNoCap: '限度なし', stTaxNoCapD: '残余所得税の入力なし',
      stTaxOk: '全額反映', stTaxOkD: '残余所得税 {tax} 以内',
      stTaxCut: '{v} 切捨て', stTaxCutD: '残余所得税 {tax} 超過', stTaxZero: '₩0', stTaxZeroD: '残余所得税なし',
      vZero: '教育費の入力がないため税額控除は0ウォンです。子の教育費を入力すると15%（地方税込み16.5%）を計算します。小学生の子300万ウォンなら<b>450,000ウォン</b>（地方税込み495,000ウォン）です。',
      vOk: '控除対象教育費 {base} × 15% = 税額控除<b>{c}</b>、地方所得税込み<b>{s}</b>が減ります。',
      vTaxCut: '残余所得税 {tax} に制限され、実際の反映は税額控除<b>{c}</b>（地方税込み {s}）、<b>{cut}</b> は控除されません（所得税法第61条第1項）。',
      vTaxZero: '残余所得税が0ウォンのため、今は減る税がありません。他の税額控除を反映した残余所得税を入れてみてください。',
      vCut: ' 限度・区分により<b>{cut}</b> は控除対象から外れました。',
      vStdWin: ' 標準税額控除13万ウォンより<b>{v}</b> 有利です。',
      vStdLose: ' 標準税額控除13万ウォンの方が<b>{v}</b> 大きい — 他の特別税額控除がなければ標準税額控除が有利です。',
      vStdSame: ' 標準税額控除13万ウォンと同じです。',
      vStdSkip: ' （他の特別税額控除があるため標準税額控除の比較は省略しました。）',
      rSelf: '本人の教育費（限度なし）', rSelfD: '大学・大学院 {u} + 職業訓練 {v} + 学資ローン {l}',
      rDis: '障害者特別教育費（限度なし）', rDisD: '直系尊属を含む · 限度なし',
      rPre: '就学前・小・中・高 {n}名', rPreNone: '就学前・小・中・高', rPreD: '入力 {in} · 1名300万ウォン限度', rPreCut: '（限度・区分除外 {cut}）',
      rUniv: '大学生 {n}名', rUnivNone: '大学生', rUnivD: '入力 {in} · 1名900万ウォン限度', rUnivCut: '（限度・区分除外 {cut}）',
      rSum: '控除対象教育費合計', rSumD: '上記項目の合計',
      rRate: '控除率', rRateV: '15%', rRateD: '所得税法第59条の4第3項',
      rCredit: '税額控除（所得税）', rCreditD: '{q} × 15%（ウォン未満切捨て）',
      rTax: '残余所得税の限度反映後', rTaxOkD: '残余所得税 {tax} — 全額反映', rTaxCutD: '残余所得税 {tax} — 超過 {cut} 切捨て（第61条第1項）', rTaxSkipD: '残余所得税の入力なし — 限度なしで計算',
      rLocal: '地方所得税', rLocalD: '所得税控除額の10%',
      rSave: '節税合計', rSaveD: '所得税控除額 + 地方所得税',
      nOk: '確認', nNo: '注意', nNote: '参考',
      cCapOk: '<b>限度</b> — すべての学生が1名限度（就学前・小中高300万、大学生900万ウォン）内です。',
      cCapCut: '<b>限度超過 {v}</b> — 1名限度を超えた金額は控除されず、翌年への繰越もありません。',
      cExcl: '<b>区分に合わない項目 {v}</b> — 芸能学院・体育施設の受講料は就学前・小学低学年のみ、制服は中・高のみ、現場体験学習は小・中・高のみ対象です。',
      cUniformCut: '<b>制服50万ウォン限度</b> — 50万ウォンを超えた {v} は除外しました。',
      cTripCut: '<b>現場体験学習30万ウォン限度</b> — 30万ウォンを超えた {v} は除外しました。',
      cStdWin: '<b>標準税額控除13万ウォンとの比較</b> — 教育費控除が {v} 有利です。',
      cStdLose: '<b>標準税額控除13万ウォンが有利</b> — 教育費控除額 {c} は13万ウォンより {v} 少ないです。他の特別税額控除がなければ標準税額控除を選んでください。',
      cStdSame: '<b>標準税額控除と同じ</b> — どちらでも130,000ウォンです。',
      cStdSkip: '<b>標準税額控除の比較を省略</b> — 他の特別税額控除（医療費・保険料・寄付金）や家賃・住宅資金の所得控除があると、標準税額控除はもともと受けられません。',
      cTaxOk: '<b>残余所得税 {tax}</b> — 税額控除 {c} が全額反映されます。',
      cTaxCut: '<b>残余所得税が不足</b> — {cut} が切捨てられます。残余所得税 {tax} までしか反映されません（第61条第1項）。',
      cTaxUnknown: '<b>残余所得税</b> — 0なら納める税が十分と仮定します。ホームタックスの年末調整プレビューで決定税額を確認してください。',
      cSoloNote: '<b>2026年所得要件の廃止</b> — 対象家族（配偶者・直系卑属・兄弟姉妹・養子・委託児童）は所得・年齢に関係なく控除対象です。大学院生と直系尊属の一般教育費は対象外です。',
      cLoanNote: '<b>学資ローン</b> — 本人名義の学費ローンの元利金返済額のみ控除されます。子のローンは子が返済するときに子が控除を受けます。'
    }
  };

  var L = T[CODE] || T.ko;

  function tpl(s, o) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return o && o[k] !== undefined ? o[k] : m;
    });
  }
  function fmtWon(n) { return tpl(L.won, { v: fmtNum(n) }); }

  function typeInfo(type) { return TYPES[type] || TYPES.elem; }

  function studentRow(st, i) {
    var n = i + 1;
    var opts = TYPE_ORDER.map(function (k) {
      return '<option value="' + k + '"' + (k === st.type ? ' selected' : '') + '>' + esc(L['type_' + k]) + '</option>';
    }).join('');
    function field(cls, key, val) {
      var fid = 'ec-s' + i + '-' + cls;
      return '<div class="ad-f"><label for="' + fid + '">' + esc(L[key]) + '</label>' +
        '<input id="' + fid + '" class="' + cls + '" type="number" inputmode="numeric" min="0" step="100000" value="' + (val || 0) + '"></div>';
    }
    return '<div class="ec-stu" data-i="' + i + '">' +
      '<div class="ec-stu-head">' +
        '<span class="ec-stu-n">' + esc(tpl(L.stuN, { n: n })) + '</span>' +
        '<select class="ec-type" aria-label="' + esc(tpl(L.typeAria, { n: n })) + '">' + opts + '</select>' +
        '<button type="button" class="ec-del" aria-label="' + esc(tpl(L.delN, { n: n })) + '">' + esc(L.del) + '</button>' +
      '</div>' +
      '<div class="ec-stu-grid">' +
        field('ec-amt', 'fBase', st.base) +
        field('ec-art', 'fArt', st.art) +
        field('ec-uni', 'fUni', st.uni) +
        field('ec-trip', 'fTrip', st.trip) +
      '</div>' +
      '<p class="ec-stu-cap">—</p>' +
    '</div>';
  }

  function renderStudents() {
    var box = $('ec-stu-list');
    if (!box) return;
    if (!students.length) {
      box.innerHTML = '<p class="ec-empty">' + esc(L.stuEmpty) + '</p>';
      return;
    }
    box.innerHTML = students.map(studentRow).join('');
  }

  function syncStudents() {
    var box = $('ec-stu-list');
    if (!box) return;
    var rows = box.querySelectorAll('.ec-stu');
    for (var i = 0; i < rows.length && i < students.length; i++) {
      var r = rows[i];
      var t = r.querySelector('.ec-type');
      if (t && TYPES[t.value]) students[i].type = t.value;
      students[i].base = numEl(r.querySelector('.ec-amt'));
      students[i].art = numEl(r.querySelector('.ec-art'));
      students[i].uni = numEl(r.querySelector('.ec-uni'));
      students[i].trip = numEl(r.querySelector('.ec-trip'));
    }
  }

  function readStudents() {
    var box = $('ec-stu-list');
    var out = [];
    if (!box) return out;
    var rows = box.querySelectorAll('.ec-stu');
    for (var i = 0; i < rows.length; i++) {
      var row = rows[i];
      var typeEl = row.querySelector('.ec-type');
      var type = typeEl ? typeEl.value : 'elem';
      if (!TYPES[type]) type = 'elem';
      out.push({
        el: row,
        type: type,
        base: numEl(row.querySelector('.ec-amt')),
        art: numEl(row.querySelector('.ec-art')),
        uni: numEl(row.querySelector('.ec-uni')),
        trip: numEl(row.querySelector('.ec-trip'))
      });
    }
    return out;
  }

  /* ---------- 순수 계산 모델 (DOM 없이 테스트 가능) ---------- */
  function computeModel(inp) {
    inp = inp || {};
    var out = {
      selfUniv: inp.selfUniv || 0, selfVoc: inp.selfVoc || 0, selfLoan: inp.selfLoan || 0,
      selfTotal: 0, disabled: inp.disabled || 0, tax: inp.tax || 0, noOther: inp.noOther !== false,
      rows: [], youngCount: 0, youngIn: 0, youngElig: 0, youngCut: 0, youngTypeEx: 0,
      univCount: 0, univIn: 0, univElig: 0, univCut: 0, univTypeEx: 0,
      uniOverAll: 0, tripOverAll: 0, capCutAll: 0, typeExAll: 0, cutAll: 0,
      base: 0, creditRaw: 0, applied: 0, taxCut: 0, localTax: 0, save: 0, stdDiff: 0
    };
    out.selfTotal = out.selfUniv + out.selfVoc + out.selfLoan;
    var rowsIn = inp.rows || [];
    for (var i = 0; i < rowsIn.length; i++) {
      var r = rowsIn[i];
      var type = r.type && TYPES[r.type] ? r.type : 'elem';
      var ti = TYPES[type];
      var base = r.base || 0, art = r.art || 0, uni = r.uni || 0, trip = r.trip || 0;
      var artIn = ti.art ? art : 0;
      var uniIn = ti.uni ? uni : 0;
      var tripIn = ti.trip ? trip : 0;
      var typeEx = (ti.art ? 0 : art) + (ti.uni ? 0 : uni) + (ti.trip ? 0 : trip);
      var uniOver = ti.uni ? Math.max(0, uni - LAW.capUniform) : 0;
      var tripOver = ti.trip ? Math.max(0, trip - LAW.capTrip) : 0;
      var raw = base + artIn + Math.min(uniIn, LAW.capUniform) + Math.min(tripIn, LAW.capTrip);
      var elig = Math.min(ti.cap, raw);
      var capCut = Math.max(0, raw - elig);
      var totalIn = base + art + uni + trip;
      var excluded = typeEx + uniOver + tripOver;
      out.rows.push({ type: type, cap: ti.cap, base: base, art: art, uni: uni, trip: trip, totalIn: totalIn, elig: elig, capCut: capCut, typeEx: typeEx, uniOver: uniOver, tripOver: tripOver, excluded: excluded });
      out.uniOverAll += uniOver;
      out.tripOverAll += tripOver;
      if (type === 'univ') {
        out.univCount++; out.univIn += totalIn; out.univElig += elig; out.univCut += capCut; out.univTypeEx += typeEx;
      } else {
        out.youngCount++; out.youngIn += totalIn; out.youngElig += elig; out.youngCut += capCut; out.youngTypeEx += typeEx;
      }
    }
    out.capCutAll = out.youngCut + out.univCut;
    out.typeExAll = out.youngTypeEx + out.univTypeEx;
    out.cutAll = out.capCutAll + out.typeExAll + out.uniOverAll + out.tripOverAll;
    out.base = out.selfTotal + out.disabled + out.youngElig + out.univElig;
    out.creditRaw = Math.floor(out.base * LAW.rate);
    out.applied = (out.tax > 0) ? Math.min(out.creditRaw, out.tax) : out.creditRaw;
    out.taxCut = (out.tax > 0) ? Math.max(0, out.creditRaw - out.tax) : 0;
    out.localTax = Math.round(out.applied * LAW.local);
    out.save = out.applied + out.localTax;
    out.stdDiff = out.applied - LAW.standard;
    return out;
  }

  function calc() {
    var rows = readStudents();
    var inp = {
      selfUniv: num('ec-self-univ'), selfVoc: num('ec-self-voc'), selfLoan: num('ec-self-loan'),
      disabled: num('ec-disabled'), tax: num('ec-tax'),
      noOther: ($('ec-noother') ? !!$('ec-noother').checked : true),
      rows: rows.map(function (r) { return { type: r.type, base: r.base, art: r.art, uni: r.uni, trip: r.trip }; })
    };
    var m = computeModel(inp);

    /* 행별 요약 */
    for (var i = 0; i < rows.length; i++) {
      var rr = m.rows[i];
      var capEl = rows[i].el.querySelector('.ec-stu-cap');
      if (capEl) {
        var line = tpl(L.capOk, { q: fmtWon(rr.elig) });
        if (rr.capCut > 0) line = tpl(L.capCut, { q: fmtWon(rr.elig), cut: fmtWon(rr.capCut) });
        if (rr.excluded > 0) line += tpl(L.capExcl, { ex: fmtWon(rr.excluded) });
        capEl.textContent = line;
        if (rr.capCut > 0 || rr.excluded > 0) capEl.classList.add('is-cut');
        else capEl.classList.remove('is-cut');
      }
    }

    var selfUniv = m.selfUniv, selfVoc = m.selfVoc, selfLoan = m.selfLoan, selfTotal = m.selfTotal;
    var disabled = m.disabled, tax = m.tax, noOther = m.noOther;
    var youngCount = m.youngCount, youngIn = m.youngIn, youngElig = m.youngElig, youngCut = m.youngCut, youngTypeEx = m.youngTypeEx;
    var univCount = m.univCount, univIn = m.univIn, univElig = m.univElig, univCut = m.univCut, univTypeEx = m.univTypeEx;
    var capCutAll = m.capCutAll, typeExAll = m.typeExAll, cutAll = m.cutAll;
    var uniOverAll = m.uniOverAll, tripOverAll = m.tripOverAll;
    var base = m.base, creditRaw = m.creditRaw, applied = m.applied, taxCut = m.taxCut, localTax = m.localTax, save = m.save, stdDiff = m.stdDiff;

    /* ---------- KPI ---------- */
    var el;
    if ((el = $('ec-k-base'))) el.textContent = fmtWon(base);
    if ((el = $('ec-k-base-sub'))) el.textContent = base <= 0 ? L.kBaseSubZero : L.kBaseSub;
    if ((el = $('ec-k-credit'))) el.textContent = fmtWon(applied);
    if ((el = $('ec-k-credit-sub'))) el.textContent = taxCut > 0 ? L.kCreditSubCut : L.kCreditSub;
    if ((el = $('ec-k-save'))) el.textContent = fmtWon(save);
    if ((el = $('ec-k-std'))) {
      if (!noOther) el.textContent = L.dash;
      else if (stdDiff > 0) el.textContent = tpl(L.stStdWinV, { v: fmtWon(stdDiff) });
      else if (stdDiff < 0) el.textContent = tpl(L.stStdLoseV, { v: fmtWon(-stdDiff) });
      else el.textContent = L.stStdSameV;
    }
    if ((el = $('ec-k-std-sub'))) {
      el.textContent = !noOther ? L.kStdSubSkip : (stdDiff > 0 ? L.kStdSubWin : (stdDiff < 0 ? L.kStdSubLose : L.kStdSubSame));
    }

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
    setStep('ec-st-self', selfTotal + disabled > 0 ? 'is-pass' : '', fmtWon(selfTotal + disabled),
      tpl(L.stSelfD, { a: fmtWon(selfTotal), b: fmtWon(disabled) }));
    if (youngCount > 0) {
      setStep('ec-st-pre', youngCut > 0 ? 'is-fail' : 'is-pass', fmtWon(youngElig),
        youngCut > 0 ? tpl(L.stPreCutD, { n: youngCount, v: fmtWon(youngCut) }) : tpl(L.stPreD, { n: youngCount }));
    } else setStep('ec-st-pre', '', L.dash, L.stPreNone);
    if (univCount > 0) {
      setStep('ec-st-univ', univCut > 0 ? 'is-fail' : 'is-pass', fmtWon(univElig),
        univCut > 0 ? tpl(L.stUnivCutD, { n: univCount, v: fmtWon(univCut) }) : tpl(L.stUnivD, { n: univCount }));
    } else setStep('ec-st-univ', '', L.dash, L.stUnivNone);
    setStep('ec-st-cut', cutAll > 0 ? 'is-fail' : 'is-pass', cutAll > 0 ? fmtWon(cutAll) : L.stCutOk,
      cutAll > 0 ? L.stCutD : L.stCutOkD);
    if (!noOther) setStep('ec-st-std', '', L.stStdNone, L.stStdSkipD);
    else if (stdDiff > 0) setStep('ec-st-std', 'is-pass', tpl(L.stStdWinV, { v: fmtWon(stdDiff) }), L.stStdWinD);
    else if (stdDiff < 0) setStep('ec-st-std', 'is-fail', tpl(L.stStdLoseV, { v: fmtWon(-stdDiff) }), L.stStdLoseD);
    else setStep('ec-st-std', 'is-pass', L.stStdSameV, L.stStdSameD);
    if (tax > 0) {
      if (applied <= 0) setStep('ec-st-tax', 'is-fail', L.stTaxZero, tpl(L.stTaxCutD, { tax: fmtWon(tax) }));
      else if (taxCut > 0) setStep('ec-st-tax', 'is-fail', tpl(L.stTaxCut, { v: fmtWon(taxCut) }), tpl(L.stTaxCutD, { tax: fmtWon(tax) }));
      else setStep('ec-st-tax', 'is-pass', L.stTaxOk, tpl(L.stTaxOkD, { tax: fmtWon(tax) }));
    } else setStep('ec-st-tax', 'is-check', L.stTaxNoCap, L.stTaxNoCapD);

    /* ---------- 판정 문장 ---------- */
    var vbox = $('ec-verdict');
    if (vbox) {
      var cls = '', html = '';
      if (base <= 0) {
        cls = 'is-note';
        html = L.vZero;
      } else if (tax > 0 && applied <= 0) {
        cls = 'is-fail';
        html = L.vTaxZero;
      } else if (taxCut > 0) {
        cls = 'is-fail';
        html = tpl(L.vTaxCut, { tax: fmtWon(tax), c: fmtWon(applied), s: fmtWon(save), cut: fmtWon(taxCut) });
      } else {
        cls = 'is-pass';
        html = tpl(L.vOk, { base: fmtWon(base), c: fmtWon(applied), s: fmtWon(save) });
      }
      if (cutAll > 0) html += tpl(L.vCut, { cut: fmtWon(cutAll) });
      if (!noOther) html += L.vStdSkip;
      else if (stdDiff > 0) html += tpl(L.vStdWin, { v: fmtWon(stdDiff) });
      else if (stdDiff < 0) html += tpl(L.vStdLose, { v: fmtWon(-stdDiff) });
      else html += L.vStdSame;
      vbox.classList.remove('is-pass', 'is-fail', 'is-note');
      if (cls) vbox.classList.add(cls);
      var vp = vbox.querySelector('p');
      if (vp) vp.innerHTML = html;
    }

    /* ---------- 계산 내역표 ---------- */
    var body = $('ec-detail');
    if (body) {
      var out = [];
      out.push('<tr><td>' + L.rSelf + '</td><td class="num">' + fmtWon(selfTotal) + '</td><td>' +
        tpl(L.rSelfD, { u: fmtWon(selfUniv), v: fmtWon(selfVoc), l: fmtWon(selfLoan) }) + '</td></tr>');
      out.push('<tr><td>' + L.rDis + '</td><td class="num">' + fmtWon(disabled) + '</td><td>' + L.rDisD + '</td></tr>');
      if (youngCount > 0) {
        var yCutAll = youngCut + youngTypeEx;
        out.push('<tr><td>' + tpl(L.rPre, { n: youngCount }) + '</td><td class="num">' + fmtWon(youngElig) + '</td><td>' +
          tpl(L.rPreD, { in: fmtWon(youngIn) }) + (yCutAll > 0 ? tpl(L.rPreCut, { cut: fmtWon(yCutAll) }) : '') + '</td></tr>');
      } else {
        out.push('<tr><td>' + L.rPreNone + '</td><td class="num">' + fmtWon(0) + '</td><td>' + L.stPreNone + '</td></tr>');
      }
      if (univCount > 0) {
        var uCutAll = univCut + univTypeEx;
        out.push('<tr><td>' + tpl(L.rUniv, { n: univCount }) + '</td><td class="num">' + fmtWon(univElig) + '</td><td>' +
          tpl(L.rUnivD, { in: fmtWon(univIn) }) + (uCutAll > 0 ? tpl(L.rUnivCut, { cut: fmtWon(uCutAll) }) : '') + '</td></tr>');
      } else {
        out.push('<tr><td>' + L.rUnivNone + '</td><td class="num">' + fmtWon(0) + '</td><td>' + L.stUnivNone + '</td></tr>');
      }
      out.push('<tr class="is-now"><td>' + L.rSum + '</td><td class="num"><b>' + fmtWon(base) + '</b></td><td>' + L.rSumD + '</td></tr>');
      out.push('<tr><td>' + L.rRate + '</td><td class="num"><b>' + L.rRateV + '</b></td><td>' + L.rRateD + '</td></tr>');
      out.push('<tr><td>' + L.rCredit + '</td><td class="num">' + fmtWon(creditRaw) + '</td><td>' +
        tpl(L.rCreditD, { q: fmtWon(base) }) + '</td></tr>');
      if (tax > 0) {
        out.push('<tr><td>' + L.rTax + '</td><td class="num">' + fmtWon(applied) + '</td><td>' +
          (taxCut > 0 ? tpl(L.rTaxCutD, { tax: fmtWon(tax), cut: fmtWon(taxCut) }) : tpl(L.rTaxOkD, { tax: fmtWon(tax) })) + '</td></tr>');
      } else {
        out.push('<tr><td>' + L.rTax + '</td><td class="num">' + fmtWon(applied) + '</td><td>' + L.rTaxSkipD + '</td></tr>');
      }
      out.push('<tr><td>' + L.rLocal + '</td><td class="num">' + fmtWon(localTax) + '</td><td>' + L.rLocalD + '</td></tr>');
      out.push('<tr><td>' + L.rSave + '</td><td class="num"><b>' + fmtWon(save) + '</b></td><td>' + L.rSaveD + '</td></tr>');
      body.innerHTML = out.join('');
    }

    /* ---------- 체크리스트 ---------- */
    var checks = $('ec-checks');
    if (checks) {
      var items = [];
      if (capCutAll > 0) items.push(['no', L.nNo, tpl(L.cCapCut, { v: fmtWon(capCutAll) })]);
      if (typeExAll > 0) items.push(['no', L.nNo, tpl(L.cExcl, { v: fmtWon(typeExAll) })]);
      if (uniOverAll > 0) items.push(['no', L.nNo, tpl(L.cUniformCut, { v: fmtWon(uniOverAll) })]);
      if (tripOverAll > 0) items.push(['no', L.nNo, tpl(L.cTripCut, { v: fmtWon(tripOverAll) })]);
      if (cutAll === 0) items.push(['ok', L.nOk, L.cCapOk]);
      if (!noOther) items.push(['note', L.nNote, L.cStdSkip]);
      else if (stdDiff > 0) items.push(['ok', L.nOk, tpl(L.cStdWin, { v: fmtWon(stdDiff) })]);
      else if (stdDiff < 0) items.push(['no', L.nNo, tpl(L.cStdLose, { c: fmtWon(applied), v: fmtWon(-stdDiff) })]);
      else items.push(['ok', L.nOk, L.cStdSame]);
      if (tax > 0 && taxCut > 0) items.push(['no', L.nNo, tpl(L.cTaxCut, { cut: fmtWon(taxCut), tax: fmtWon(tax) })]);
      else if (tax > 0) items.push(['ok', L.nOk, tpl(L.cTaxOk, { tax: fmtWon(tax), c: fmtWon(applied) })]);
      else items.push(['note', L.nNote, L.cTaxUnknown]);
      items.push(['note', L.nNote, L.cSoloNote]);
      if (selfLoan > 0) items.push(['note', L.nNote, L.cLoanNote]);
      checks.innerHTML = items.map(function (it) {
        return '<li class="is-' + it[0] + '"><span class="m">' + it[1] + '</span><span>' + it[2] + '</span></li>';
      }).join('');
    }
  }


  function bind() {
    var ids = ['ec-self-univ', 'ec-self-voc', 'ec-self-loan', 'ec-disabled', 'ec-tax', 'ec-noother'];
    ids.forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', calc);
      el.addEventListener('change', calc);
    });
    var list = $('ec-stu-list');
    if (list) {
      list.addEventListener('input', calc);
      list.addEventListener('change', function (e) {
        if (e && e.target && e.target.classList && e.target.classList.contains('ec-type')) {
          /* 유형 변경 시 해당 항목의 기본값 표시만 갱신 (값은 유지) */
          calc();
        } else calc();
      });
      list.addEventListener('click', function (e) {
        var btn = e.target && e.target.closest ? e.target.closest('.ec-del') : null;
        if (!btn) return;
        var row = btn.closest('.ec-stu');
        var idx = row ? parseInt(row.getAttribute('data-i'), 10) : -1;
        if (idx >= 0 && idx < students.length) {
          syncStudents();
          students.splice(idx, 1);
          renderStudents();
          calc();
        }
      });
    }
    var add = $('ec-add');
    if (add) add.addEventListener('click', function () {
      syncStudents();
      students.push({ type: 'elem', base: 0, art: 0, uni: 0, trip: 0 });
      renderStudents();
      calc();
      var rows = list ? list.querySelectorAll('.ec-stu') : [];
      var last = rows[rows.length - 1];
      if (last) {
        var inp = last.querySelector('.ec-amt');
        if (inp && inp.focus) inp.focus();
      }
    });
  }

  function init() { renderStudents(); bind(); calc(); }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
  window.IBEducationCredit = { calc: calc, render: renderStudents, compute: computeModel, T: T };
})();
