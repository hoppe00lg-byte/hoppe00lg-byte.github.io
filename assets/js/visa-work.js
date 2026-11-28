/* =========================================================
   INSIGHT BRIEF — 외국인 한국 취업 비자·급여 계산기 (visa-work.js)
   · 모듈 A  F-2-7 점수제(법무부고시 제2025-408호) · E-7 임금요건(법무부 공고 제2025-406호)
   · 모듈 B  2026년 4대보험·소득세·퇴직금, 단일세율 19% vs 누진세 비교
   · 모든 계산은 브라우저 안에서만. 서버로 아무것도 보내지 않습니다.
   · 화면 문구는 페이지 언어(html lang)에 맞춰 이 파일 안에서 고릅니다.
   기준일 2026-11-29 · 요율·배점이 개정되면 아래 DATA 만 고치면 됩니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* =====================================================================
     1. 기준값 (DATA) — 근거·기준일을 함께 적습니다.
     ===================================================================== */
  var DATA = {
    asOf: '2026-11-29',

    score: {
      source: '법무부고시 제2025-408호 (2025-10-24 시행)',
      pass: 80,
      max: 170,
      /* 나이: [상한(만), 점수] — 마지막은 51세 이상 */
      age: [[24, 23], [29, 25], [34, 23], [39, 20], [44, 12], [50, 8], [999, 3]],
      /* 학력: [이공계·복수학위, 그 외] */
      edu: { phd: [25, 20], ms: [20, 17], ba: [17, 15], col: [15, 10], none: [0, 0] },
      lang: { l5: 20, l4: 15, l3: 10, l2: 5, l1: 3, none: 0 },
      /* 연간소득(소득금액증명 기준): [하한, 점수] — 큰 값부터 */
      income: [[100000000, 60], [90000000, 58], [80000000, 56], [70000000, 53],
               [60000000, 50], [50000000, 45], [40000000, 40], [30000000, 30],
               [25882560, 10], [0, 0]],
      minWageAnnual: 25882560,
      bonusCap: 40
    },

    e7: {
      source: '법무부 공고 제2025-406호 (2026-02-01~12-31 적용)',
      year: 2026,
      wage: { e71: 31120000, e72: 25890000, e73: 25890000, e74: 26000000 },
      minHour: 10320,
      minMonth: 2156880
    },

    pay: {
      2026: {
        minHour: 10320, minMonth: 2156880, minAnnual: 25882560,
        pension: 4.75,          /* 국민연금 근로자 부담 (총 9.5%) */
        health: 3.595,          /* 건강보험 근로자 부담 (총 7.19%) */
        ltcRatio: 0.1314,       /* 장기요양 = 건강보험료 × 13.14% */
        employ: 0.9,            /* 고용보험(실업급여) 근로자 부담 */
        pensionBase: [410000, 6590000],
        single: 19,
        label: '2026'
      },
      2027: {
        minHour: 10700, minMonth: 2236300, minAnnual: 26835600,
        pension: 5.0,           /* 2027년 10% (근로자 5%) — 법 개정 일정 */
        health: 3.595,          /* 동결 */
        ltcRatio: 0.1390,       /* 건강보험료의 13.90% (위원회 의결) */
        employ: 0.9,
        pensionBase: [410000, 6590000],
        single: 19,
        label: '2027'
      }
    }
  };

  /* 소득세 과세표준 구간 (2026년 기준, 2027년 개정 미반영) */
  var TAX_BRACKETS = [[14000000, 0.06], [50000000, 0.15], [88000000, 0.24],
                      [150000000, 0.35], [300000000, 0.38], [500000000, 0.40],
                      [1000000000, 0.42], [Infinity, 0.45]];

  /* =====================================================================
     2. 화면 문구 (4개국어)
     ===================================================================== */
  var T = {
    ko: {
      locale: 'ko-KR', won: '원', pt: '점', cur: '₩', dash: '—', yearUnit: '년',
      /* F-2-7 */
      sTotal: '합계 점수', sTotalSub: '만점 {max}점 · 가점 {cap}점까지',
      sVerdict: '합격선 대비', sPass: '충족', sFail: '부족',
      sGap: '남은 점수', sGapOk: '{n}점 넘었습니다', sGapNo: '{n}점 부족합니다', sGapZero: '합격선과 정확히 같습니다',
      sAge: '나이', sEdu: '학력', sLang: '한국어', sIncome: '연간소득',
      sBonus: '가점', sPenalty: '감점', sSum: '합계',
      sColItem: '항목', sColPt: '배점', sColNow: '지금 조건',
      sBarNote: '80점 선을 넘으면 F-2-7 자격 기준을 채운 것으로 봅니다. 점수 산정과 자격 판단은 관할 출입국·외국인청이 합니다.',
      sVPass: '합격선 80점을 {n}점 넘었습니다. 점수는 참고값이며, 최종 판단은 관할 출입국·외국인청이 서류로 확인합니다.',
      sVEven: '합격선 80점과 정확히 같습니다. 점수는 참고값이므로 서류 준비로 넘어가세요.',
      sVFail: '합격선 80점까지 {n}점 부족합니다. 아래 순서대로 메우면 대부분 80점을 넘길 수 있습니다.',
      sVNoAge: '만 18세 미만은 이 점수제 대상이 아닙니다. 나이를 다시 확인해 주세요.',
      sFixH: '부족한 점수를 메우는 순서',
      sFixLang: 'TOPIK·KIIP {a} → {b}',
      sFixLangSub: '한국어 시험 한 번으로 {d}점이 붙습니다. TOPIK 5급과 KIIP 5단계가 같은 20점입니다.',
      sFixIncome: '연간소득 {a} → {b}',
      sFixIncomeSub: '{d}점이 올라갑니다. 소득은 계약서 연봉이 아니라 세무서 발급 소득금액증명의 과세대상 소득입니다.',
      sFixStem: '이공계 또는 학위 2개 이상 인정',
      sFixStemSub: '지금 학위에서 {d}점이 더 붙습니다. 학위증으로 확인되며 수료는 인정되지 않습니다.',
      sFixBonus: '가점 “{a}” 확보',
      sFixBonusSub: '증빙 서류가 갖춰지면 {d}점이 붙습니다. 가점은 합계 {cap}점까지만 반영됩니다.',
      sFixVolunteer: '사회봉사 점수 추가',
      sFixVolunteerSub: '남은 구간에서 최대 {d}점까지 받을 수 있습니다. 봉사활동 확인서가 필요합니다.',
      sFixNone: '지금 조건으로 이미 80점을 넘습니다. 서류 준비로 넘어가세요.',
      sFixAge: '나이는 바꿀 수 없으므로 소득·어학·가점에서 확보해야 합니다.',
      sFixEmpty: '결과가 나오면 여기에 보완 방법이 정리됩니다.',
      /* E-7 */
      evHourSub: '학력·경력 요건이 미달입니다', evHourSub2: '시급·월 환산이 최저임금에 못 미칩니다',
      eStandard: '기준 연봉', eMine: '내 연봉(총급여)', eJudge: '요건 판정', eHourly: '시급 환산',
      ePass: '충족', eFail: '미달', eShort: '{n} 부족',
      eVPass: '임금·학력 요건을 채웠습니다. 다만 심사는 서류와 실제 수행 업무로 이뤄지며, 이 계산은 요건 충족 여부만 봅니다.',
      eVFail: '기준을 채우지 못한 항목이 있습니다. 아래 목록의 빨간 항목부터 확인하세요.',
      eT1: '연봉(총급여) 기준 {a} 이상',
      eT1sub: '기준 {a} · 내 연봉 {b}',
      eT2: '시급 환산 {a} ≥ 최저임금 {b}',
      eT2sub: '주 {h}시간 기준으로 환산했습니다',
      eT3: '월 환산 {a} ≥ 최저임금 월 {b}',
      eT3sub: '월 환산 = 연봉 ÷ 12',
      eT4: '학력·경력 요건',
      eT4ok: '관련 학위·경력 요건을 채웠습니다',
      eT4no: '관련 석사 이상, 관련 학사+1년, 관련 5년 경력 중 하나가 필요합니다',
      eT4dom: '국내 대학 학사 이상은 경력 1년이 면제됩니다',
      /* Pay */
      pMonthly: '월 실수령', pYearly: '연 실수령', pDeduct: '월 공제 합계', pRate: '실효 공제율',
      pPension: '국민연금', pHealth: '건강보험', pLtc: '장기요양보험', pEmp: '고용보험',
      pTax: '소득세', pLocal: '지방소득세', pSum: '공제 합계', pGross: '세전 월급',
      pBase: '과세 대상 월급', pExempt: '비과세 식대', pNet: '실수령',
      pPensionOn: '국민연금 적용', pPensionOff: '국민연금 적용 제외',
      pPensionUnknown: '국적 미확인 — 원칙 적용(가입)으로 계산했습니다',
      pPensionBase: '기준소득월액 상한 적용',
      pTaxMode: '세제', pModeProg: '누진세', pMode19: '단일세율 19%', pMode21: '단일 21%(개정안)',
      pCmp19: '같은 조건, 단일세율 19%를 골랐다면',
      pCmp19Mo: '월 {a}', pCmp19Diff: '지금보다 월 {a} {dir}',
      pCmpMore: '많습니다', pCmpLess: '적습니다', pCmpSame: '같습니다',
      pNoteIns: '산재보험은 사업주가 전액 부담하므로 근로자 공제액에 넣지 않았습니다.',
      pNoteTax: '소득세는 근로소득공제·기본공제 1인·표준세액공제만 반영한 추정치입니다. 부양가족·연금계좌·월세 공제는 빠져 있어 실제 연말정산과 다를 수 있습니다.',
      pNoteBase: '국민연금은 기준소득월액 상·하한({a}~{b})이 적용됩니다.',
      /* 비교표 */
      cH1: '연봉(총급여)', cH2: '누진세 실수령(월)', cH3: '단일 19% 실수령(월)', cH4: '차이(월)', cH5: '판정',
      cWin: '단일세율 유리', cLose: '누진세 유리', cEven: '비슷함',
      cCross: '이 계산 기준 교차점은 연봉 약 {a}입니다. 그 아래에서는 단일세율을 고르면 매달 손해를 봅니다.',
      cNow: '지금 조건',
      /* 퇴직금 */
      rAvg: '평균임금(1일)', rYears: '근속연수', rPay: '퇴직금', rEligible: '지급 요건',
      rShort: '1년 미만', rOk: '1년 이상', rShortNote: '계속 근로 1년 미만이면 법정 퇴직금 지급 대상이 아니므로 0원으로 계산했습니다.',
      rDays: '최근 3개월 {d}일 기준',
      /* 복사 */
      copyScore: '점수 결과 복사', copyPay: '급여 결과 복사', copied: '복사되었습니다',
      copyFail: '복사할 수 없는 브라우저입니다. 화면의 숫자를 직접 옮겨 주세요.'
    },

    en: {
      locale: 'en-US', won: ' KRW', pt: ' pts', cur: '₩', dash: '—', yearUnit: ' years',
      sTotal: 'Total score', sTotalSub: 'max {max} · bonus capped at {cap}',
      sVerdict: 'Against the 80-point pass mark', sPass: 'Pass', sFail: 'Short',
      sGap: 'Points to go', sGapOk: '{n} above', sGapNo: '{n} short', sGapZero: 'exactly on the pass mark',
      sAge: 'Age', sEdu: 'Education', sLang: 'Korean', sIncome: 'Annual income',
      sBonus: 'Bonus', sPenalty: 'Deductions', sSum: 'Total',
      sColItem: 'Item', sColPt: 'Max', sColNow: 'Your case',
      sBarNote: 'Crossing 80 points means you meet the published F-2-7 scoring threshold. Scoring and eligibility are decided by the immigration office that handles your case.',
      sVPass: 'You are {n} points above the 80-point mark. The score is a reference figure; the immigration office decides from your documents.',
      sVEven: 'You are exactly on the 80-point mark. The score is a reference figure, so move on to preparing documents.',
      sVFail: 'You are {n} points short of 80. Working through the list below usually closes the gap.',
      sVNoAge: 'This points system does not apply to people under 18. Please check the age you entered.',
      sFixH: 'Ways to close the gap',
      sFixLang: 'TOPIK level {a} → {b}',
      sFixLangSub: 'One Korean test is worth {d} points. TOPIK level 5 and KIIP stage 5 both score 20.',
      sFixIncome: 'Annual income {a} → {b}',
      sFixIncomeSub: 'Adds {d} points. Income means taxable income on the certificate of income issued by the tax office, not the salary on your contract.',
      sFixStem: 'Recognise STEM or a second degree',
      sFixStemSub: 'Worth {d} more points on your current degree. A degree certificate is required; course completion does not count.',
      sFixBonus: 'Claim the “{a}” bonus',
      sFixBonusSub: 'Worth {d} points with the supporting documents. Bonus points are capped at {cap} in total.',
      sFixVolunteer: 'Add volunteer service points',
      sFixVolunteerSub: 'Up to {d} more points are available here. A volunteer service certificate is required.',
      sFixNone: 'You already clear 80 points. Move on to preparing documents.',
      sFixAge: 'Age cannot be changed, so the remaining points have to come from income, Korean ability and bonuses.',
      sFixEmpty: 'Improvement options appear here once the result is calculated.',
      evHourSub: 'Education or career requirement not met', evHourSub2: 'Hourly or monthly pay below the minimum wage',
      eStandard: 'Required salary', eMine: 'Your salary (total)', eJudge: 'Requirement check', eHourly: 'Hourly equivalent',
      ePass: 'Met', eFail: 'Not met', eShort: '{n} short',
      eVPass: 'You meet the salary and education requirements. The review still depends on documents and the actual work performed; this page only checks the published thresholds.',
      eVFail: 'Some requirements are not met. Start with the red items in the list below.',
      eT1: 'Total salary of at least {a}',
      eT1sub: 'Threshold {a} · your salary {b}',
      eT2: 'Hourly equivalent {a} ≥ minimum wage {b}',
      eT2sub: 'Converted at {h} hours per week',
      eT3: 'Monthly equivalent {a} ≥ monthly minimum wage {b}',
      eT3sub: 'Monthly equivalent = annual salary ÷ 12',
      eT4: 'Education and career requirement',
      eT4ok: 'Your degree and career meet the requirement',
      eT4no: 'You need one of: a related master’s degree, a related bachelor’s plus 1 year, or 5 years of related experience',
      eT4dom: 'A bachelor’s degree from a Korean university waives the 1-year career requirement',
      pMonthly: 'Monthly take-home', pYearly: 'Annual take-home', pDeduct: 'Monthly deductions', pRate: 'Effective deduction rate',
      pPension: 'National pension', pHealth: 'Health insurance', pLtc: 'Long-term care', pEmp: 'Employment insurance',
      pTax: 'Income tax', pLocal: 'Local income tax', pSum: 'Total deductions', pGross: 'Gross monthly pay',
      pBase: 'Taxable monthly pay', pExempt: 'Tax-free meal allowance', pNet: 'Take-home',
      pPensionOn: 'Pension applies', pPensionOff: 'Pension excluded',
      pPensionUnknown: 'Nationality unknown — calculated as covered (the default rule)',
      pPensionBase: 'Monthly contribution capped at the pension ceiling',
      pTaxMode: 'Tax method', pModeProg: 'Progressive', pMode19: 'Flat 19%', pMode21: 'Flat 21% (bill)',
      pCmp19: 'Same pay under the 19% flat rate',
      pCmp19Mo: '{a} per month', pCmp19Diff: '{a} a month {dir} than now',
      pCmpMore: 'more', pCmpLess: 'less', pCmpSame: 'the same',
      pNoteIns: 'Industrial accident insurance is paid entirely by the employer, so it is not deducted from the worker.',
      pNoteTax: 'This income tax estimate reflects only the earned income deduction, the basic deduction for one person and the standard tax credit. Dependants, pension accounts and rent credits are not included, so your year-end settlement may differ.',
      pNoteBase: 'The national pension uses monthly income floors and ceilings ({a}–{b}).',
      cH1: 'Annual salary (total)', cH2: 'Progressive, monthly net', cH3: 'Flat 19%, monthly net', cH4: 'Difference (monthly)', cH5: 'Result',
      cWin: 'Flat rate wins', cLose: 'Progressive wins', cEven: 'About equal',
      cCross: 'On these assumptions the break-even point is around {a} a year. Below that, choosing the flat rate costs you money every month.',
      cNow: 'Your input',
      rAvg: 'Average daily wage', rYears: 'Years of service', rPay: 'Severance pay', rEligible: 'Eligibility',
      rShort: 'Under 1 year', rOk: '1 year or more', rShortNote: 'Under one year of continuous service there is no statutory severance, so the result is 0.',
      rDays: 'Based on {d} days in the last three months',
      copyScore: 'Copy score result', copyPay: 'Copy pay result', copied: 'Copied',
      copyFail: 'This browser cannot copy. Please note the figures from the screen.'
    },

    zh: {
      locale: 'zh-CN', won: '韩元', pt: '分', cur: '₩', dash: '—', yearUnit: '年',
      sTotal: '合计得分', sTotalSub: '满分 {max} 分 · 加分上限 {cap} 分',
      sVerdict: '对照 80 分合格线', sPass: '达标', sFail: '不足',
      sGap: '还差多少分', sGapOk: '超出 {n} 分', sGapNo: '还差 {n} 分', sGapZero: '与合格线完全相同',
      sAge: '年龄', sEdu: '学历', sLang: '韩国语', sIncome: '年收入',
      sBonus: '加分', sPenalty: '减分', sSum: '合计',
      sColItem: '项目', sColPt: '满分', sColNow: '当前条件',
      sBarNote: '超过 80 分即视为达到 F-2-7 公告的评分标准。具体计分与资格由管辖出入境机关根据材料判定。',
      sVPass: '已超过 80 分合格线 {n} 分。该分数仅供参考，最终由管辖出入境机关审核材料决定。',
      sVEven: '正好达到 80 分合格线。该分数仅供参考，请开始准备材料。',
      sVFail: '距离 80 分还差 {n} 分。按下面顺序补足，多数情况可以达到。',
      sVNoAge: '未满 18 岁不适用该积分制，请重新确认年龄。',
      sFixH: '补足分数的顺序',
      sFixLang: 'TOPIK {a} → {b}',
      sFixLangSub: '一次韩国语考试即可增加 {d} 分。TOPIK 5 级与 KIIP 5 阶段同为 20 分。',
      sFixIncome: '年收入 {a} → {b}',
      sFixIncomeSub: '可提高 {d} 分。收入以税务机关出具的所得金额证明上的课税收入为准，而非合同年薪。',
      sFixStem: '认定理工科或两个以上学位',
      sFixStemSub: '在现有学历上再加 {d} 分。需学位证，修业证明不予认可。',
      sFixBonus: '争取加分项“{a}”',
      sFixBonusSub: '备齐证明材料可加 {d} 分，加分合计最多 {cap} 分。',
      sFixVolunteer: '追加社会服务分',
      sFixVolunteerSub: '该区间最多还可加 {d} 分，需要志愿服务确认书。',
      sFixNone: '当前条件已超过 80 分，可以开始准备材料。',
      sFixAge: '年龄无法改变，剩余分数需从收入、语言和加分项中获取。',
      sFixEmpty: '出结果后，这里会列出补足方法。',
      evHourSub: '学历·经历条件未达标', evHourSub2: '折算时薪·月额低于最低工资',
      eStandard: '基准年薪', eMine: '本人年薪（总薪酬）', eJudge: '条件判定', eHourly: '折算时薪',
      ePass: '达标', eFail: '未达标', eShort: '差 {n}',
      eVPass: '工资与学历条件已满足。但审查仍依据材料和实际从事的业务，本页仅核对公告基准。',
      eVFail: '有未达标的项目，请先查看下面标红的条目。',
      eT1: '总薪酬年薪 {a} 以上',
      eT1sub: '基准 {a} · 本人年薪 {b}',
      eT2: '折算时薪 {a} ≥ 最低工资 {b}',
      eT2sub: '按每周 {h} 小时折算',
      eT3: '折算月薪 {a} ≥ 最低工资月额 {b}',
      eT3sub: '折算月薪 = 年薪 ÷ 12',
      eT4: '学历·经历条件',
      eT4ok: '学历与经历条件已满足',
      eT4no: '需满足其一：相关硕士以上、相关学士加 1 年经历、相关 5 年经历',
      eT4dom: '韩国大学学士以上可免除 1 年经历要求',
      pMonthly: '月实收', pYearly: '年实收', pDeduct: '每月扣款合计', pRate: '实际扣款率',
      pPension: '国民年金', pHealth: '健康保险', pLtc: '长期疗养保险', pEmp: '雇用保险',
      pTax: '所得税', pLocal: '地方所得税', pSum: '扣款合计', pGross: '税前月薪',
      pBase: '课税月薪', pExempt: '免税餐费', pNet: '实收',
      pPensionOn: '适用国民年金', pPensionOff: '不适用国民年金',
      pPensionUnknown: '国籍未确认 — 按原则（参保）计算',
      pPensionBase: '已适用基准所得月额上限',
      pTaxMode: '税制', pModeProg: '累进税率', pMode19: '单一税率 19%', pMode21: '单一 21%（修正案）',
      pCmp19: '同一条件若选择 19% 单一税率',
      pCmp19Mo: '每月 {a}', pCmp19Diff: '比现在每月{dir} {a}',
      pCmpMore: '多', pCmpLess: '少', pCmpSame: '相同',
      pNoteIns: '工伤保险由雇主全额负担，不计入劳动者扣款。',
      pNoteTax: '所得税仅反映劳动所得扣除、本人基本扣除与标准税额扣除的估算值。未包含抚养家属、年金账户、月租等扣除，实际年末结算可能不同。',
      pNoteBase: '国民年金适用基准所得月额上下限（{a}~{b}）。',
      cH1: '年薪（总薪酬）', cH2: '累进税实收（月）', cH3: '单一 19% 实收（月）', cH4: '差额（月）', cH5: '判定',
      cWin: '单一税率更有利', cLose: '累进税率更有利', cEven: '相近',
      cCross: '按本计算假设，交叉点约为年薪 {a}。低于该水平时选择单一税率每月都会亏损。',
      cNow: '当前条件',
      rAvg: '平均工资（日）', rYears: '工作年限', rPay: '退职金', rEligible: '支付条件',
      rShort: '未满 1 年', rOk: '1 年以上', rShortNote: '连续工作未满 1 年不属于法定退职金支付对象，因此计算为 0。',
      rDays: '按最近 3 个月 {d} 天计算',
      copyScore: '复制分数结果', copyPay: '复制工资结果', copied: '已复制',
      copyFail: '此浏览器无法复制，请手动记录屏幕上的数字。'
    },

    ja: {
      locale: 'ja-JP', won: 'ウォン', pt: '点', cur: '₩', dash: '—', yearUnit: '年',
      sTotal: '合計点数', sTotalSub: '満点 {max}点 · 加算は {cap}点まで',
      sVerdict: '80点の合格ラインに対して', sPass: '充足', sFail: '不足',
      sGap: 'あと何点', sGapOk: '{n}点上回る', sGapNo: '{n}点不足', sGapZero: '合格ラインと同じ',
      sAge: '年齢', sEdu: '学歴', sLang: '韓国語', sIncome: '年間所得',
      sBonus: '加算', sPenalty: '減点', sSum: '合計',
      sColItem: '項目', sColPt: '配点', sColNow: '現在の条件',
      sBarNote: '80点を超えれば F-2-7 告示の採点基準を満たしたとみなします。点数算定と資格判断は管轄の出入国機関が行います。',
      sVPass: '合格ライン80点を{n}点上回っています。点数は参考値で、最終判断は管轄の出入国機関が書類で行います。',
      sVEven: '合格ライン80点ちょうどです。点数は参考値なので、書類準備に進んでください。',
      sVFail: '合格ライン80点まで{n}点不足しています。下の順に埋めれば多くの場合届きます。',
      sVNoAge: '18歳未満はこの点数制の対象外です。年齢をご確認ください。',
      sFixH: '不足を埋める順番',
      sFixLang: 'TOPIK {a} → {b}',
      sFixLangSub: '韓国語試験1回で{d}点増えます。TOPIK5級とKIIP5段階は同じ20点です。',
      sFixIncome: '年間所得 {a} → {b}',
      sFixIncomeSub: '{d}点上がります。所得は契約書の年収ではなく、税務署発行の所得金額証明の課税所得です。',
      sFixStem: '理工系または学位2つ以上として認定',
      sFixStemSub: '現在の学位で{d}点増えます。学位証で確認され、修了は認められません。',
      sFixBonus: '加算項目「{a}」の確保',
      sFixBonusSub: '証明書類がそろえば{d}点。加算は合計{cap}点までです。',
      sFixVolunteer: '社会奉仕の点を追加',
      sFixVolunteerSub: 'この区分で最大{d}点まで取得できます。ボランティア活動確認書が必要です。',
      sFixNone: '現在の条件で既に80点を超えています。書類準備に進んでください。',
      sFixAge: '年齢は変えられないため、所得・語学・加算で確保する必要があります。',
      sFixEmpty: '結果が出ると、ここに補強方法が表示されます。',
      evHourSub: '学歴・経歴の要件が未達', evHourSub2: '時給・月額が最低賃金に届いていません',
      eStandard: '基準年収', eMine: '本人の年収（総給与）', eJudge: '要件判定', eHourly: '時給換算',
      ePass: '充足', eFail: '未達', eShort: '{n}不足',
      eVPass: '賃金・学歴の要件を満たしています。ただし審査は書類と実際の業務内容で行われ、このページは告示の基準だけを確認します。',
      eVFail: '満たしていない項目があります。下の一覧の赤い項目から確認してください。',
      eT1: '総給与の年収 {a} 以上',
      eT1sub: '基準 {a} · 本人 {b}',
      eT2: '時給換算 {a} ≥ 最低賃金 {b}',
      eT2sub: '週 {h}時間で換算しました',
      eT3: '月額換算 {a} ≥ 最低賃金月額 {b}',
      eT3sub: '月額換算 = 年収 ÷ 12',
      eT4: '学歴・経歴の要件',
      eT4ok: '学歴と経歴の要件を満たしています',
      eT4no: '関連修士以上、関連学士＋1年、関連5年のいずれかが必要です',
      eT4dom: '韓国の大学の学士以上は経歴1年が免除されます',
      pMonthly: '月の手取り', pYearly: '年の手取り', pDeduct: '毎月の控除合計', pRate: '実効控除率',
      pPension: '国民年金', pHealth: '健康保険', pLtc: '介護保険', pEmp: '雇用保険',
      pTax: '所得税', pLocal: '地方所得税', pSum: '控除合計', pGross: '税込月給',
      pBase: '課税対象の月給', pExempt: '非課税の食事代', pNet: '手取り',
      pPensionOn: '国民年金を適用', pPensionOff: '国民年金を適用しない',
      pPensionUnknown: '国籍未確認 — 原則どおり加入として計算しました',
      pPensionBase: '標準所得月額の上限を適用',
      pTaxMode: '税制', pModeProg: '累進課税', pMode19: '一律19%', pMode21: '一律21%（改正案）',
      pCmp19: '同じ条件で一律19%を選んだ場合',
      pCmp19Mo: '月 {a}', pCmp19Diff: '現在より月 {a} {dir}',
      pCmpMore: '多い', pCmpLess: '少ない', pCmpSame: '同じ',
      pNoteIns: '労災保険は事業主が全額負担するため、労働者の控除には入れていません。',
      pNoteTax: '所得税は勤労所得控除・本人の基礎控除・標準税額控除のみを反映した推計です。扶養家族・年金口座・家賃の控除は含まないため、年末精算とは異なる場合があります。',
      pNoteBase: '国民年金は標準所得月額の上下限（{a}〜{b}）が適用されます。',
      cH1: '年収（総給与）', cH2: '累進課税の手取り（月）', cH3: '一律19%の手取り（月）', cH4: '差額（月）', cH5: '判定',
      cWin: '一律が有利', cLose: '累進が有利', cEven: 'ほぼ同じ',
      cCross: 'この計算の前提では、分岐点は年収約{a}です。それ以下では一律税率を選ぶと毎月損をします。',
      cNow: '現在の条件',
      rAvg: '平均賃金（日額）', rYears: '勤続年数', rPay: '退職金', rEligible: '支給要件',
      rShort: '1年未満', rOk: '1年以上', rShortNote: '継続勤務1年未満は法定退職金の支給対象ではないため、0と計算しました。',
      rDays: '直近3か月の{d}日で計算',
      copyScore: '点数結果をコピー', copyPay: '給与結果をコピー', copied: 'コピーしました',
      copyFail: 'このブラウザではコピーできません。画面の数字を控えてください。'
    }
  };

  var t = T[CODE] || T.ko;

  /* =====================================================================
     3. 도우미
     ===================================================================== */
  function $(id) { return document.getElementById(id); }
  function num(id, def) {
    var el = $(id);
    if (!el) return def || 0;
    var v = parseFloat(String(el.value).replace(/[,\s]/g, ''));
    return isFinite(v) ? v : (def || 0);
  }
  function str(id, def) { var el = $(id); return el ? el.value : (def || ''); }
  function chk(id) { var el = $(id); return !!(el && el.checked); }
  function fmt(n) {
    if (!isFinite(n)) return t.dash;
    return Math.round(n).toLocaleString(t.locale);
  }
  function fmt1(n) {
    if (!isFinite(n)) return t.dash;
    return n.toLocaleString(t.locale, { maximumFractionDigits: 1, minimumFractionDigits: 1 });
  }
  function money(n) { return fmt(n) + t.won; }
  function pct(n, d) { return (isFinite(n) ? n.toFixed(d == null ? 1 : d) : t.dash) + '%'; }
  function fill(tpl, vals) {
    return String(tpl).replace(/\{(\w+)\}/g, function (m, k) {
      return vals && vals[k] !== undefined ? vals[k] : m;
    });
  }
  function setText(id, v) { var el = $(id); if (el) el.textContent = v; }
  function setHTML(id, v) { var el = $(id); if (el) el.innerHTML = v; }

  /* =====================================================================
     4. 모듈 A — F-2-7 점수제
     ===================================================================== */
  var S = DATA.score;

  function agePoints(age) {
    if (!isFinite(age) || age < 18) return null;
    for (var i = 0; i < S.age.length; i++) {
      if (age <= S.age[i][0]) return S.age[i][1];
    }
    return 3;
  }
  function eduPoints(deg, stem) {
    var row = S.edu[deg] || S.edu.none;
    return stem ? row[0] : row[1];
  }
  function incomePoints(v) {
    for (var i = 0; i < S.income.length; i++) {
      if (v >= S.income[i][0]) return S.income[i][1];
    }
    return 0;
  }
  function incomeBandLabel(v) {
    if (v >= 100000000) return '1억 원 이상';
    for (var i = 0; i < S.income.length - 1; i++) {
      var lo = S.income[i + 1][0], hi = S.income[i][0];
      if (v >= lo && v < hi) {
        if (lo === 0) return '최저임금 연환산 미만';
        return money(lo) + ' ~ ' + money(hi);
      }
    }
    return money(v);
  }
  function nextIncomeBand(v) {
    /* 지금 구간의 바로 위 구간 하한을 돌려줍니다(없으면 null). */
    for (var i = S.income.length - 1; i >= 0; i--) {
      var lo = S.income[i][0];
      if (v < lo) return lo;
    }
    return null;
  }
  function langPoints(lv) { return S.lang[lv] != null ? S.lang[lv] : 0; }

  var LANG_ORDER = ['none', 'l1', 'l2', 'l3', 'l4', 'l5'];
  var LANG_LABEL = {
    ko: { none: '없음', l1: '1급', l2: '2급', l3: '3급', l4: '4급', l5: '5급 이상' },
    en: { none: 'none', l1: 'level 1', l2: 'level 2', l3: 'level 3', l4: 'level 4', l5: 'level 5 or above' },
    zh: { none: '无', l1: '1 级', l2: '2 级', l3: '3 级', l4: '4 级', l5: '5 级以上' },
    ja: { none: 'なし', l1: '1級', l2: '2級', l3: '3級', l4: '4級', l5: '5級以上' }
  };
  var LAN = LANG_LABEL[CODE] || LANG_LABEL.ko;
  var DEG_LABEL = {
    ko: { phd: '박사', ms: '석사', ba: '학사', col: '전문학사', none: '없음' },
    en: { phd: 'PhD', ms: "Master's", ba: "Bachelor's", col: 'Associate', none: 'None' },
    zh: { phd: '博士', ms: '硕士', ba: '学士', col: '专科', none: '无' },
    ja: { phd: '博士', ms: '修士', ba: '学士', col: '短期大学士', none: 'なし' }
  };
  var DEG = DEG_LABEL[CODE] || DEG_LABEL.ko;

  var BONUS_ROWS = [
    { id: 'sc-war', pt: 20, label: { ko: '한국전 참전국 우수인재', en: 'Outstanding talent from a Korean War allied country', zh: '参战国优秀人才（韩国战争）', ja: '韓国戦争参戦国の優秀人材' } },
    { id: 'sc-rec', pt: 20, label: { ko: '중앙행정기관 추천서', en: 'Recommendation from a central government agency', zh: '中央行政机关推荐书', ja: '中央行政機関の推薦書' } },
    { id: 'sc-kiip', pt: 10, label: { ko: 'KIIP 5단계 이수', en: 'KIIP stage 5 completed', zh: 'KIIP 5 阶段结业', ja: 'KIIP5段階修了' } },
    { id: 'sc-dphd', pt: 10, label: { ko: '국내 대학 박사', en: 'PhD from a Korean university', zh: '韩国大学博士', ja: '韓国の大学の博士' } },
    { id: 'sc-dms', pt: 7, label: { ko: '국내 대학 석사', en: "Master's from a Korean university", zh: '韩国大学硕士', ja: '韓国の大学の修士' } },
    { id: 'sc-dba', pt: 5, label: { ko: '국내 대학 학사', en: "Bachelor's from a Korean university", zh: '韩国大学学士', ja: '韓国の大学の学士' } },
    { id: 'sc-tphd', pt: 30, label: { ko: '우수대학 박사', en: 'PhD from a top-ranked university', zh: '优秀大学博士', ja: '優秀大学の博士' } },
    { id: 'sc-tms', pt: 20, label: { ko: '우수대학 석사', en: "Master's from a top-ranked university", zh: '优秀大学硕士', ja: '優秀大学の修士' } },
    { id: 'sc-tba', pt: 15, label: { ko: '우수대학 학사', en: "Bachelor's from a top-ranked university", zh: '优秀大学学士', ja: '優秀大学の学士' } }
  ];

  function scoreState() {
    var age = num('sc-age', 29);
    var deg = str('sc-deg', 'ba');
    var stem = chk('sc-stem');
    var lv = str('sc-lang', 'l3');
    var inc = num('sc-income', 30000000);
    var a = agePoints(age);
    var e = eduPoints(deg, stem);
    var l = langPoints(lv);
    var i = incomePoints(inc);
    var bonus = 0, bonusOn = [];
    BONUS_ROWS.forEach(function (r) {
      if (chk(r.id)) { bonus += r.pt; bonusOn.push(r); }
    });
    var vol = Math.max(0, Math.min(7, num('sc-vol', 0)));
    bonus += vol;
    var bonusRaw = bonus;
    if (bonus > S.bonusCap) bonus = S.bonusCap;
    var pen = 0;
    pen += num('sc-fine', 0);       /* 0 / -10 / -20 / -30 */
    if (chk('sc-deport')) pen -= 30;
    pen += num('sc-crime', 0);      /* 0 / -20 / -30 / -40 */
    var total = (a || 0) + e + l + i + bonus + pen;
    return {
      age: age, agePt: a, deg: deg, stem: stem, eduPt: e,
      lang: lv, langPt: l, income: inc, incomePt: i,
      bonus: bonus, bonusRaw: bonusRaw, bonusOn: bonusOn, vol: vol,
      pen: pen, total: total, under18: (a === null)
    };
  }

  function renderScore() {
    var s = scoreState();
    var rows = [
      { k: t.sAge, max: 25, pt: s.agePt === null ? 0 : s.agePt },
      { k: t.sEdu, max: 25, pt: s.eduPt },
      { k: t.sLang, max: 20, pt: s.langPt },
      { k: t.sIncome, max: 60, pt: s.incomePt },
      { k: t.sBonus, max: S.bonusCap, pt: s.bonus },
      { k: t.sPenalty, max: 0, pt: s.pen }
    ];
    var body = '';
    rows.forEach(function (r) {
      var w = r.max > 0 ? Math.max(0, Math.min(100, r.pt / r.max * 100)) : 0;
      body += '<tr class="' + (r.pt < 0 ? 'is-minus' : '') + '"><td>' + r.k +
        (r.max > 0 ? '<span class="bar"><i class="' + (r.k === t.sIncome ? 'is-key' : '') +
          '" style="width:' + w + '%"></i></span>' : '') +
        '</td><td class="num">' + (r.max > 0 ? r.max : t.dash) + '</td><td class="num"><b>' +
        (r.pt > 0 ? '+' : '') + r.pt + '</b></td></tr>';
    });
    body += '<tr><td><b>' + t.sSum + '</b></td><td class="num">' + S.max + '</td><td class="num"><b>' + s.total + '</b></td></tr>';
    setHTML('sc-body', body);

    setText('sc-total', s.total + t.pt);
    setText('sc-total-sub', fill(t.sTotalSub, { max: S.max, cap: S.bonusCap }));

    var diff = s.total - S.pass;
    if (diff === 0) {
      setText('sc-gap', '±0' + t.pt);
      setText('sc-gap-sub', t.sGapZero);
    } else {
      setText('sc-gap', diff > 0 ? '+' + diff + t.pt : diff + t.pt);
      setText('sc-gap-sub', diff > 0 ? fill(t.sGapOk, { n: diff }) : fill(t.sGapNo, { n: Math.abs(diff) }));
    }

    var kpi = $('sc-kpi-total');
    if (kpi) { kpi.className = 'vw-kpi ' + (diff >= 0 ? 'is-pass' : 'is-fail'); }
    var g = $('sc-gauge');
    if (g) g.className = 'vw-gauge ' + (diff >= 0 ? '' : 'is-fail');
    var bar = $('sc-bar');
    if (bar) {
      bar.style.width = Math.max(0, Math.min(100, s.total / S.max * 100)) + '%';
      bar.className = diff >= 0 ? 'is-pass' : '';
    }
    setText('sc-gauge-v', s.total + ' / ' + S.max + t.pt);
    setText('sc-gauge-note', t.sBarNote);

    var vt = $('sc-verdict');
    if (vt) vt.className = 'vw-verdict ' + (diff >= 0 ? 'is-pass' : '');
    if (s.under18) {
      setHTML('sc-verdict-text', '<b>' + t.sVNoAge + '</b>');
    } else if (diff === 0) {
      setHTML('sc-verdict-text', t.sVEven);
    } else if (diff > 0) {
      setHTML('sc-verdict-text', fill(t.sVPass, { n: diff }));
    } else {
      setHTML('sc-verdict-text', fill(t.sVFail, { n: Math.abs(diff) }));
    }

    /* 보완 방법 — 80점 미달일 때만 계산합니다.
       가점 항목은 증빙이 필요하고 현실성이 낮으므로 어학·소득·전공을 먼저 보여 줍니다. */
    var fix = [];
    if (!s.under18 && diff < 0) {
      /* 1) 한국어 다음 급수 */
      var li = LANG_ORDER.indexOf(s.lang);
      if (li >= 0 && li < LANG_ORDER.length - 1) {
        var nx = LANG_ORDER[li + 1];
        var d = langPoints(nx) - s.langPt;
        if (d > 0) fix.push({ rank: 1, pt: d, h: fill(t.sFixLang, { a: LAN[s.lang], b: LAN[nx] }), s: fill(t.sFixLangSub, { d: d }) });
      }
      /* 2) 소득 다음 구간 */
      var nb = nextIncomeBand(s.income);
      if (nb !== null) {
        var di = incomePoints(nb) - s.incomePt;
        if (di > 0) fix.push({ rank: 2, pt: di, h: fill(t.sFixIncome, { a: money(s.income), b: money(nb) }), s: fill(t.sFixIncomeSub, { d: di }) });
      }
      /* 3) 이공계·복수학위 */
      if (!s.stem && s.deg !== 'none') {
        var ds = eduPoints(s.deg, true) - eduPoints(s.deg, false);
        if (ds > 0) fix.push({ rank: 3, pt: ds, h: t.sFixStem, s: fill(t.sFixStemSub, { d: ds }) });
      }
      /* 4) 사회봉사 */
      if (s.vol < 7) {
        fix.push({ rank: 4, pt: 7 - s.vol, h: t.sFixVolunteer, s: fill(t.sFixVolunteerSub, { d: 7 - s.vol }) });
      }
      /* 5) 남은 가점 항목(증빙 필요) */
      BONUS_ROWS.forEach(function (r) {
        if (chk(r.id)) return;
        var lab = r.label[CODE] || r.label.ko;
        fix.push({ rank: 5, pt: r.pt, h: fill(t.sFixBonus, { a: lab }), s: fill(t.sFixBonusSub, { d: r.pt, cap: S.bonusCap }) });
      });
      fix.sort(function (a, b) { return (a.rank - b.rank) || (b.pt - a.pt); });
      fix = fix.slice(0, 3);
    }
    var fh = '';
    if (fix.length) {
      fh = '<ul class="vw-fix">';
      fix.forEach(function (f, i) {
        fh += '<li><span class="n">0' + (i + 1) + '</span><div><b>' + f.h + '</b><span>' + f.s + '</span></div><span class="pt">+' + f.pt + t.pt + '</span></li>';
      });
      fh += '</ul>';
      fh += '<p class="vw-note">' + t.sFixAge + '</p>';
    } else if (!s.under18 && diff >= 0) {
      fh = '<p class="vw-note">' + t.sFixNone + '</p>';
    } else {
      fh = '<p class="vw-note">' + t.sFixEmpty + '</p>';
    }
    setHTML('sc-fix', fh);
    return s;
  }

  /* =====================================================================
     5. 모듈 A-2 — E-7 임금요건
     ===================================================================== */
  function e7State() {
    var type = str('ev-type', 'e71');
    var annual = num('ev-annual', 31120000);
    var hours = Math.max(1, num('ev-hours', 40));
    var deg = str('ev-deg', 'ba');
    var career = num('ev-career', 0);
    var dom = chk('ev-domestic');
    var jobOk = chk('ev-job');
    var threshold = DATA.e7.wage[type] != null ? DATA.e7.wage[type] : DATA.e7.wage.e71;
    var monthly = annual / 12;
    var hourly = monthly / (hours * 4.345);
    var okWage = annual >= threshold;
    var okHour = hourly >= DATA.e7.minHour;
    var okMonth = monthly >= DATA.e7.minMonth;
    var okEdu;
    if (type === 'e71') {
      okEdu = (deg === 'phd' || deg === 'ms') ||
              (deg === 'ba' && (career >= 1 || dom)) ||
              (deg === 'col' && career >= 5) ||
              (deg === 'none' && career >= 5) ||
              (career >= 5);
    } else {
      okEdu = true; /* E-7-2·3·4 는 별도 요건 — 학력·경력 표는 안내 문구로 처리 */
    }
    return {
      type: type, annual: annual, hours: hours, threshold: threshold,
      monthly: monthly, hourly: hourly, okWage: okWage, okHour: okHour,
      okMonth: okMonth, okEdu: okEdu, dom: dom, career: career, deg: deg,
      jobOk: type === 'e71' ? jobOk : true
    };
  }

  function renderE7() {
    var s = e7State();
    setText('ev-std', money(s.threshold));
    setText('ev-mine', money(s.annual));
    setText('ev-hourly', money(s.hourly) + '/h');
    setText('ev-hourly-sub', fill(t.eT2sub, { h: s.hours }));
    var pass = s.okWage && s.okHour && s.okMonth && s.okEdu;
    var j = $('ev-kpi-judge');
    setText('ev-judge', pass ? t.ePass : t.eFail);
    if (j) j.className = 'vw-kpi ' + (pass ? 'is-pass' : 'is-fail');
    setText('ev-judge-sub', pass ? t.ePass
      : (!s.okWage ? fill(t.eShort, { n: money(s.threshold - s.annual) })
      : (!s.okEdu ? t.evHourSub : t.evHourSub2)));

    var rows = [];
    rows.push({ ok: s.okWage, h: fill(t.eT1, { a: money(s.threshold) }), s: fill(t.eT1sub, { a: money(s.threshold), b: money(s.annual) }) });
    rows.push({ ok: s.okHour, h: fill(t.eT2, { a: money(s.hourly), b: money(DATA.e7.minHour) }), s: fill(t.eT2sub, { h: s.hours }) });
    rows.push({ ok: s.okMonth, h: fill(t.eT3, { a: money(s.monthly), b: money(DATA.e7.minMonth) }), s: t.eT3sub });
    if (s.type === 'e71') {
      rows.push({ ok: s.okEdu, h: t.eT4, s: s.okEdu ? t.eT4ok : t.eT4no });
      if (s.dom) rows.push({ ok: true, h: t.eT4dom, s: '' });
    }
    var h = '<ul class="vw-list">';
    rows.forEach(function (r) {
      h += '<li class="' + (r.ok ? 'is-ok' : 'is-no') + '"><span class="m">' + (r.ok ? 'OK' : 'NG') + '</span><div><b>' + r.h + '</b>' + (r.s ? '<br>' + r.s : '') + '</div></li>';
    });
    h += '</ul>';
    setHTML('ev-list', h);

    var vt = $('ev-verdict');
    if (vt) vt.className = 'vw-verdict ' + (pass ? 'is-pass' : '');
    setHTML('ev-verdict-text', pass ? t.eVPass : t.eVFail);
    return s;
  }

  /* =====================================================================
     6. 모듈 B — 세금·4대보험
     ===================================================================== */
  function earnedIncomeDeduction(gross) {
    if (gross <= 5000000) return gross * 0.7;
    if (gross <= 15000000) return 3500000 + (gross - 5000000) * 0.4;
    if (gross <= 45000000) return 7500000 + (gross - 15000000) * 0.15;
    if (gross <= 100000000) return 12000000 + (gross - 45000000) * 0.05;
    return 14750000 + (gross - 100000000) * 0.02;
  }
  function bracketTax(base) {
    if (base <= 0) return 0;
    var prev = 0, tax = 0;
    for (var i = 0; i < TAX_BRACKETS.length; i++) {
      var cap = TAX_BRACKETS[i][0], rate = TAX_BRACKETS[i][1];
      if (base > prev) {
        tax += (Math.min(base, cap) - prev) * rate;
        prev = cap;
      } else break;
    }
    return tax;
  }
  function laborCredit(tax) {
    if (tax <= 0) return 0;
    if (tax <= 1300000) return tax * 0.55;
    return Math.max(660000, 715000 - (tax - 1300000) * 0.5);
  }
  /* 누진세 총부담(소득세+지방소득세) — 연간 */
  function progressiveTax(gross) {
    var taxable = Math.max(0, gross - earnedIncomeDeduction(gross) - 1500000);
    var tax = bracketTax(taxable);
    tax = Math.max(0, tax - laborCredit(tax) - 130000);
    return tax * 1.1;
  }
  /* 단일세율 총부담(19% 또는 21% + 지방소득세 10%) */
  function flatTax(gross, rate) {
    return gross * (rate / 100) * 1.1;
  }

  function insuranceMonthly(taxableMonthly, opt) {
    var y = opt.year;
    var pensionBase = Math.min(Math.max(taxableMonthly, y.pensionBase[0]), y.pensionBase[1]);
    var pension = opt.pension ? pensionBase * (y.pension / 100) : 0;
    var health = taxableMonthly * (y.health / 100);
    var ltc = health * y.ltcRatio;
    var emp = taxableMonthly * (y.employ / 100);
    return {
      pension: pension, health: health, ltc: ltc, emp: emp,
      total: pension + health + ltc + emp, capped: taxableMonthly > y.pensionBase[1]
    };
  }

  function payState() {
    var kind = str('pw-kind', 'annual');
    var amount = num('pw-amount', 40000000);
    var hours = Math.max(1, num('pw-hours', 40));
    var yearKey = str('pw-year', '2026');
    var y = DATA.pay[yearKey] || DATA.pay['2026'];
    var mode = str('pw-mode', 'prog');
    var meal = chk('pw-meal') ? 200000 : 0;
    var penSel = str('pw-nationality', '1');

    var grossAnnual;
    if (kind === 'annual') grossAnnual = amount;
    else if (kind === 'monthly') grossAnnual = amount * 12;
    else grossAnnual = amount * hours * 4.345 * 12;

    var exemptAnnual = meal * 12;
    if (exemptAnnual > grossAnnual) exemptAnnual = grossAnnual;
    var taxableAnnual = grossAnnual - exemptAnnual;
    var grossMonthly = grossAnnual / 12;
    var taxableMonthly = taxableAnnual / 12;

    var pension = penSel !== '0';
    var ins = insuranceMonthly(taxableMonthly, { year: y, pension: pension });

    var taxTotal, taxModeLabel;
    if (mode === 'flat19') {
      taxTotal = flatTax(taxableAnnual, 19);
      taxModeLabel = t.pMode19;
    } else if (mode === 'flat21') {
      taxTotal = flatTax(taxableAnnual, 21);
      taxModeLabel = t.pMode21;
    } else {
      taxTotal = progressiveTax(taxableAnnual);
      taxModeLabel = t.pModeProg;
    }
    var taxMonthly = taxTotal / 12;
    /* 소득세와 지방소득세를 10:1 로 나눠 표시 */
    var incomeTaxMo = taxMonthly / 1.1;
    var localTaxMo = taxMonthly - incomeTaxMo;

    var deductTotal = ins.total + taxMonthly;
    var netMonthly = grossMonthly - deductTotal;
    var netAnnual = netMonthly * 12;
    var rate = grossMonthly > 0 ? deductTotal / grossMonthly * 100 : 0;

    /* 19% 비교 */
    var flat19Total = flatTax(taxableAnnual, 19);
    var flat19NetMo = grossMonthly - ins.total - flat19Total / 12;
    var cmpDiff = flat19NetMo - netMonthly;

    /* 교차점: 누진 총부담 = 20.9% 가 되는 연소득 */
    var cross = crossover();

    return {
      kind: kind, amount: amount, hours: hours, yearKey: yearKey, y: y, mode: mode,
      modeLabel: taxModeLabel, meal: meal, pension: pension, ins: ins,
      grossAnnual: grossAnnual, grossMonthly: grossMonthly,
      taxableAnnual: taxableAnnual, taxableMonthly: taxableMonthly,
      exemptAnnual: exemptAnnual, taxTotal: taxTotal, taxMonthly: taxMonthly,
      incomeTaxMo: incomeTaxMo, localTaxMo: localTaxMo,
      deductTotal: deductTotal, netMonthly: netMonthly, netAnnual: netAnnual, rate: rate,
      flat19NetMo: flat19NetMo, flat19Total: flat19Total, cmpDiff: cmpDiff, cross: cross
    };
  }

  function crossover() {
    var lo = 10000000, hi = 600000000;
    for (var k = 0; k < 60; k++) {
      var mid = (lo + hi) / 2;
      if (progressiveTax(mid) < flatTax(mid, 19)) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }

  function renderPay() {
    var s = payState();
    setText('pw-net', money(s.netMonthly));
    setText('pw-net-sub', fill(t.pMonthly));
    setText('pw-year-net', money(s.netAnnual));
    setText('pw-deduct', money(s.deductTotal));
    setText('pw-rate', pct(s.rate, 1));
    setText('pw-rate-sub', t.pRate);

    var rows = [
      [t.pGross, s.grossMonthly],
      [t.pPension, -s.ins.pension],
      [t.pHealth, -s.ins.health],
      [t.pLtc, -s.ins.ltc],
      [t.pEmp, -s.ins.emp],
      [t.pTax, -s.incomeTaxMo],
      [t.pLocal, -s.localTaxMo],
      [t.pSum, -s.deductTotal]
    ];
    var h = '';
    rows.forEach(function (r, idx) {
      var last = idx === rows.length - 1;
      h += '<tr' + (last ? ' class="is-now"' : '') + '><td>' + (last ? '<b>' + r[0] + '</b>' : r[0]) +
        '</td><td class="num"><b>' + (r[1] < 0 ? '−' : '') + money(Math.abs(r[1])) + '</b></td><td>' +
        (idx === 0 ? t.pBase : (idx === 1 && !s.pension ? t.pPensionOff : '')) + '</td></tr>';
    });
    setHTML('pw-rows', h);

    var penText = s.pension ? t.pPensionOn : t.pPensionOff;
    if (str('pw-nationality', '1') === '?') penText = t.pPensionUnknown;
    if (s.ins.capped) penText += ' · ' + fill(t.pPensionBase, {});
    setText('pw-pension-note', penText);

    setText('pw-cmp-h', t.pCmp19);
    setText('pw-cmp-mo', fill(t.pCmp19Mo, { a: money(s.flat19NetMo) }));
    var dir = s.cmpDiff > 500 ? t.pCmpMore : (s.cmpDiff < -500 ? t.pCmpLess : t.pCmpSame);
    setText('pw-cmp-diff', Math.abs(s.cmpDiff) <= 500 ? t.pCmpSame : fill(t.pCmp19Diff, { a: money(Math.abs(s.cmpDiff)), dir: dir }));

    setText('pw-note-base', fill(t.pNoteBase, { a: money(s.y.pensionBase[0]), b: money(s.y.pensionBase[1]) }));

    renderCompare(s);
    return s;
  }

  /* 04 단일세율 vs 누진 비교표 */
  function renderCompare(cur) {
    var base = cur || payState();
    var list = [25882560, 31120000, 42000000, 50000000, 60000000, 80000000, 100000000, 130000000, 150000000, 200000000, 300000000];
    /* 지금 입력한 연봉이 표에 없으면 넣어 '지금 조건' 줄을 표시합니다. */
    var has = list.some(function (g) { return Math.abs(g - base.taxableAnnual) < 100000; });
    if (!has && base.taxableAnnual >= base.y.minAnnual) {
      list.push(Math.round(base.taxableAnnual));
      list.sort(function (a, b) { return a - b; });
    }
    var h = '';
    list.forEach(function (g) {
      if (g < base.y.minAnnual) return;
      var exempt = Math.min(base.exemptAnnual, g);
      var taxable = g - exempt;
      var mo = g / 12;
      var ins = insuranceMonthly(taxable / 12, { year: base.y, pension: base.pension });
      var prog = mo - ins.total - progressiveTax(taxable) / 12;
      var flat = mo - ins.total - flatTax(taxable, 19) / 12;
      var d = flat - prog;
      var cls = '';
      if (Math.abs(g - base.taxableAnnual) < 100000) cls = ' is-now';
      else if (d > 0) cls = ' is-win';
      h += '<tr class="' + cls + '"><td>' + money(g) + (cls.indexOf('is-now') >= 0 ? ' <span class="mono">(' + t.cNow + ')</span>' : '') +
        '</td><td class="num">' + money(prog) + '</td><td class="num">' + money(flat) + '</td><td class="num ' +
        (d > 500 ? 'pos' : (d < -500 ? 'neg' : '')) + '">' + (d > 0 ? '+' : (d < 0 ? '−' : '')) + money(Math.abs(d)) +
        '</td><td class="' + (d > 500 ? 'pos' : (d < -500 ? 'neg' : '')) + '">' + (d > 500 ? t.cWin : (d < -500 ? t.cLose : t.cEven)) + '</td></tr>';
    });
    setHTML('cw-rows', h);
    setText('cw-cross', fill(t.cCross, { a: money(Math.round(base.cross / 10000) * 10000) }));
  }

  /* =====================================================================
     7. 퇴직금
     ===================================================================== */
  function renderSeverance() {
    var hire = str('sv-hire', '');
    var leave = str('sv-leave', '');
    var last3 = num('sv-last3', 0);
    var bonus = num('sv-bonus', 0);
    var annual = num('sv-annual', 0);
    var out = { days: 0, years: 0, avg: 0, pay: 0, ok: false, short: false };
    if (hire && leave) {
      var hd = new Date(hire + 'T00:00:00');
      var ld = new Date(leave + 'T00:00:00');
      if (!isNaN(hd) && !isNaN(ld) && ld > hd) {
        var ms = ld - hd;
        out.years = ms / 86400000 / 365;
        var start = new Date(ld.getTime());
        start.setMonth(start.getMonth() - 3);
        out.days = Math.round((ld - start) / 86400000);
        var total3 = last3 + bonus * 3 / 12 + annual * 3 / 12;
        out.avg = out.days > 0 ? total3 / out.days : 0;
        out.short = out.years < 1;
        out.ok = out.years >= 1;
        out.pay = out.ok ? out.avg * 30 * out.years : 0;
      }
    }
    setText('sv-avg', out.avg > 0 ? money(out.avg) : t.dash);
    setText('sv-days', out.days ? fill(t.rDays, { d: out.days }) : '');
    setText('sv-years', out.years > 0 ? fmt1(out.years) + t.yearUnit : t.dash);
    setText('sv-pay', out.avg > 0 ? money(out.pay) : t.dash);
    var j = $('sv-kpi-elig');
    if (j) j.className = 'vw-kpi ' + (out.ok ? 'is-pass' : 'is-fail');
    setText('sv-elig', out.avg > 0 ? (out.ok ? t.rOk : t.rShort) : t.dash);
    setText('sv-short-note', out.short && out.avg > 0 ? t.rShortNote : '');
    return out;
  }

  /* =====================================================================
     8. 결과 복사
     ===================================================================== */
  function copyText(text, btn) {
    var done = function () {
      if (!btn) return;
      var old = btn.getAttribute('data-old') || btn.textContent;
      btn.setAttribute('data-old', old);
      btn.textContent = t.copied;
      btn.className = 'ok';
      setTimeout(function () { btn.textContent = old; btn.className = ''; }, 1800);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(text, done); });
    } else fallback(text, done);
  }
  function fallback(text, done) {
    try {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.left = '-9999px';
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      document.body.removeChild(ta);
      done();
    } catch (e) {
      window.alert(t.copyFail);
    }
  }

  function scoreText() {
    var s = scoreState();
    var lines = [];
    lines.push('INSIGHT BRIEF — F-2-7 ' + t.sTotal + ': ' + s.total + t.pt + ' / ' + S.pass);
    lines.push(t.sAge + ': ' + s.agePt + ' · ' + t.sEdu + ': ' + s.eduPt + ' · ' + t.sLang + ': ' + s.langPt + ' · ' + t.sIncome + ': ' + s.incomePt + ' · ' + t.sBonus + ': ' + s.bonus + ' · ' + t.sPenalty + ': ' + s.pen);
    lines.push(t.sIncome + ': ' + money(s.income) + ' · ' + t.sLang + ': ' + LAN[s.lang] + ' · ' + t.sEdu + ': ' + DEG[s.deg]);
    lines.push('as of ' + DATA.asOf + ' · source: ' + S.source);
    return lines.join('\n');
  }
  function payText() {
    var s = payState();
    var lines = [];
    lines.push('INSIGHT BRIEF — ' + t.pGross + ': ' + money(s.grossMonthly) + ' (' + s.y.label + ')');
    lines.push(t.pNet + ': ' + money(s.netMonthly) + ' / ' + t.pYearly + ': ' + money(s.netAnnual));
    lines.push(t.pPension + ' ' + money(s.ins.pension) + ' · ' + t.pHealth + ' ' + money(s.ins.health) +
      ' · ' + t.pLtc + ' ' + money(s.ins.ltc) + ' · ' + t.pEmp + ' ' + money(s.ins.emp));
    lines.push(t.pTax + ' ' + money(s.incomeTaxMo) + ' · ' + t.pLocal + ' ' + money(s.localTaxMo) + ' · ' + t.pSum + ' ' + money(s.deductTotal));
    lines.push(t.pCmp19 + ': ' + money(s.flat19NetMo));
    lines.push('as of ' + DATA.asOf);
    return lines.join('\n');
  }

  /* =====================================================================
     9. 연결
     ===================================================================== */
  var ids = ['sc-age', 'sc-deg', 'sc-stem', 'sc-lang', 'sc-income', 'sc-vol',
             'sc-fine', 'sc-deport', 'sc-crime'].concat(BONUS_ROWS.map(function (r) { return r.id; }));
  ids.forEach(function (id) {
    var el = $(id);
    if (!el) return;
    el.addEventListener('input', renderScore);
    el.addEventListener('change', renderScore);
  });

  ['ev-type', 'ev-annual', 'ev-hours', 'ev-deg', 'ev-career', 'ev-domestic', 'ev-job'].forEach(function (id) {
    var el = $(id);
    if (!el) return;
    el.addEventListener('input', renderE7);
    el.addEventListener('change', renderE7);
  });

  ['pw-kind', 'pw-amount', 'pw-hours', 'pw-year', 'pw-mode', 'pw-meal', 'pw-nationality'].forEach(function (id) {
    var el = $(id);
    if (!el) return;
    el.addEventListener('input', renderPay);
    el.addEventListener('change', renderPay);
  });

  ['sv-hire', 'sv-leave', 'sv-last3', 'sv-bonus', 'sv-annual'].forEach(function (id) {
    var el = $(id);
    if (!el) return;
    el.addEventListener('input', renderSeverance);
    el.addEventListener('change', renderSeverance);
  });

  var b1 = $('sc-copy');
  if (b1) b1.addEventListener('click', function () { copyText(scoreText(), b1); });
  var b2 = $('pw-copy');
  if (b2) b2.addEventListener('click', function () { copyText(payText(), b2); });

  function renderAll() {
    try { renderScore(); } catch (e) { if (window.console) console.error(e); }
    try { renderE7(); } catch (e) { if (window.console) console.error(e); }
    try { renderPay(); } catch (e) { if (window.console) console.error(e); }
    try { renderSeverance(); } catch (e) { if (window.console) console.error(e); }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', renderAll);
  } else {
    renderAll();
  }

  /* 다른 스크립트(사이트 공통)가 늦게 값을 바꾸는 경우를 대비 */
  window.addEventListener('load', renderAll, { once: true });

  /* 개발·검증용: 숫자만 확인하고 싶을 때 */
  window.VISA_WORK = { data: DATA, score: scoreState, e7: e7State, pay: payState, crossover: crossover, progressiveTax: progressiveTax, flatTax: flatTax };
})();
