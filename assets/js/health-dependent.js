/* =========================================================
   INSIGHT BRIEF — 건강보험 피부양자 자격 계산기 (health-dependent)
   · 입력: 가입자와의 관계·동거, 소득(이자·배당/사업/근로/연금/기타),
           사업자등록·주택임대소득·장애인 등록, 혼인·배우자 소득,
           재산세 과세표준 합, 관계별 부양요건 추가 질문
   · 출력: 소득·재산·부양요건 판정과 종합 판정, 걸린 조항, 탈락 시
           지역가입자 소득분 보험료(참고)
   · 근거: 국민건강보험법 제5조, 같은 법 시행령 제41조·제42조,
           시행규칙 제2조·별표 1(부양요건)·별표 1의2(소득·재산요건),
           2026년 보험료율 7.19%·장기요양 0.9448%·재산점수당 211.5원
   · 모든 판정은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 2026년 기준값 ---------- */
  var L_ = {
    income: 20000000,        /* 소득 합계 연 2,000만원 */
    bizNoReg: 5000000,       /* 사업자등록 없음·장애인 등: 사업소득 연 500만원 */
    tierIncome: 10000000,    /* 재산 5.4억 초과~9억 이하 구간의 소득 1,000만원 */
    asset: 540000000,        /* 재산세 과세표준 5.4억 */
    assetHigh: 900000000,    /* 9억 */
    assetSib: 180000000,     /* 형제·자매 1.8억 */
    rate: 0.0719,            /* 2026년 건강보험료율 */
    ltc: 0.009448,           /* 2026년 장기요양보험료율 */
    floor: 20160,            /* 지역가입자 월 보험료 하한 */
    cap: 4591740             /* 지역가입자 월 보험료 상한 */
  };

  var T = {
    ko: {
      won: '{v}원', dash: '—',
      pass: '충족', fail: '탈락', check: '확인 필요',
      reqIncome: '소득요건', reqAsset: '재산요건', reqSupport: '부양요건',
      msgPass: '소득·재산·부양요건을 모두 충족합니다. 피부양자 자격이 인정될 가능성이 높습니다 — 최종 판정은 공단이 가족관계·소득·재산 자료로 합니다.',
      msgFail: '<b>{req}에서 탈락합니다.</b> 요건을 하나라도 충족하지 못하면 피부양자가 될 수 없고 지역가입자로 전환되어 소득·재산에 따른 보험료가 부과됩니다.',
      msgCheck: '<b>{req}은 이 계산기에 넣지 않은 사실이 있어 공단 확인이 필요합니다.</b> 나머지 요건은 충족합니다.',
      msgEmpty: '값을 넣으면 세 요건 판정이 여기에 나옵니다.',
      dIncome: '합계 {v}',
      dAsset: '과표 {v}',
      dTotalPass: '세 요건 충족', dTotalFail: '요건 미충족', dTotalCheck: '공단 확인',
      rowIncome: '소득 합계', rowBiz: '사업소득', rowAsset: '재산세 과세표준 합', rowSupport: '부양요건',
      colReq: '요건', colVal: '판정', colWhy: '계산·근거',
      stdInc: '연 2,000만원 이하', stdAssetLow: '5.4억 이하', stdTier: '5.4억 초과~9억 이하 · 소득 1,000만원 이하', stdAssetHigh: '9억 초과 — 소득과 무관하게 탈락', stdSib: '형제·자매 1.8억 이하',
      stdBizReg: '사업자등록 있음 — 사업소득이 없어야', stdBizNoReg: '사업자등록 없음 — 500만원 이하', stdBizDis: '장애인·상이자 — 500만원 이하', stdRent: '주택임대소득 있음 — 예외 없음',
      chkIncOk: '소득 합계 <b>{v}</b> — 연 2,000만원 이하로 소득요건을 넘습니다.',
      chkIncOver: '소득 합계 <b>{v}</b> — 기준 2,000만원을 {o} 넘었습니다.',
      chkBizOk: '사업소득 <b>{v}</b> — {why} 조건 안에 들어옵니다.',
      chkBizOver: '사업소득 <b>{v}</b> — {why} 조건을 넘었습니다.',
      chkBizRegAny: '사업자등록이 있으면 사업소득이 1원이라도 잡히는 순간 사업소득 요건에서 탈락합니다.',
      chkRent: '주택임대소득이 있으면 사업자등록이 없고 500만원 이하라도 피부양자에서 제외됩니다(시행규칙 별표 1의2 제1호나목 단서).',
      chkAssetLow: '재산 과표 <b>{v}</b> — 5.4억원 이하라 재산요건을 넘습니다.',
      chkAssetTier: '재산 과표 <b>{v}</b> — 5.4억원 초과~9억원 이하 구간이라 소득 1,000만원 이하일 때만 인정됩니다.',
      chkAssetHigh: '재산 과표 <b>{v}</b> — 9억원을 넘어 소득과 관계없이 재산요건에서 탈락합니다.',
      chkAssetSib: '재산 과표 <b>{v}</b> — 형제·자매는 1.8억원 이하만 인정됩니다(별표 1의2 제2호나목).',
      chkBasis: '지금 판정에 쓰는 자료는 2026년 11월 이후 반영분입니다 — 2025년 소득과 2026년 6월 1일 기준 재산세 과세표준입니다.',
      chkCoupleOk: '기혼자 부부 판정 — 배우자 소득 합계 {v}로 부부 모두 2,000만원 이하입니다.',
      chkCoupleOver: '기혼자 부부 판정 — 배우자 소득 합계 {v}가 2,000만원을 넘어 <b>부부 모두</b> 자격을 잃습니다.',
      chkPremium: '탈락 시 지역가입자로 바뀌면 이 소득만으로도 소득분 보험료가 월 <b>{v}</b> 정도입니다(재산분 별도).',
      chkCheck: '부양요건은 가족관계·동거·부양 사실을 공단이 종합해 판정합니다.',
      supportDetail: '판정 근거',
      premMonth: '월 소득분 보험료', premYear: '1년 (12개월)', premNote: '연소득 ÷ 12 × 7.19%로 계산한 소득분만입니다. 지역가입자 보험료는 여기에 재산 점수 × 211.5원이 더해지고, 세대원 전체 소득·재산을 합쳐 매깁니다. 월 하한 20,160원·상한 4,591,740원을 적용했습니다. 정확한 금액은 공단 지역보험료 모의계산으로 확인하세요.',
      dSpouse: '배우자 — 동거·비동거 모두 부양 인정',
      dLive: '동거 — 부양 인정',
      dSibOk: '부모와 동거하는 형제자매가 없거나 소득이 없어 부양 인정',
      dSibInc: '부모와 동거하는 형제자매에게 소득이 있어 부양 불인정',
      dDescOk: '함께 사는 직계비속이 없거나 소득이 없어 부양 인정',
      dDescInc: '함께 사는 직계비속에게 소득이 있어 부양 불인정',
      dSingle: '미혼(이혼·사별 포함)이라 부양 인정',
      dMarried: '기혼이라 비동거 직계비속은 부양 불인정',
      dDivChild: '이혼·사별 후 자녀에게 소득이 있어 부양 불인정',
      dNonLive: '직계비속의 배우자·배우자의 직계비속은 비동거 시 부양 불인정',
      dAge: '30세 미만·65세 이상·장애인·상이자에 해당하지 않아 부양 불인정',
      dSibParentInc: '부모에게 소득이 있어 부양 불인정',
      dGcParentInc: '부모에게 소득이 있어 부양 불인정',
      dGcNonLive: '비동거 손·외손은 부모가 없고 미혼이어야 부양 인정',
      dSibOther: '비동거 형제자매는 다른 형제자매에게 소득이 없어야 부양 인정',
      dCheck: '관계·동거 조건에 따라 달라 공단 확인이 필요합니다'
    },
    en: {
      won: '₩{v}', dash: '—',
      pass: 'Met', fail: 'Not met', check: 'Needs check',
      reqIncome: 'income test', reqAsset: 'asset test', reqSupport: 'support test',
      msgPass: 'All three tests are met, so dependent status is likely — the NHIS makes the final decision from family, income and property records.',
      msgFail: '<b>The {req} is not met.</b> Failing any one test ends dependent status and the person moves to regional membership, with premiums based on income and property.',
      msgCheck: '<b>The {req} needs an NHIS check</b> because it depends on facts this calculator does not ask for. The other tests are met.',
      msgEmpty: 'Enter the figures to see the three tests.',
      dIncome: 'total {v}',
      dAsset: 'base {v}',
      dTotalPass: 'all three met', dTotalFail: 'a test failed', dTotalCheck: 'NHIS check',
      rowIncome: 'Total income', rowBiz: 'Business income', rowAsset: 'Property tax base', rowSupport: 'Support test',
      colReq: 'Test', colVal: 'Result', colWhy: 'Basis',
      stdInc: '₩20m or less a year', stdAssetLow: '₩540m or less', stdTier: 'over ₩540m to ₩900m · income ₩10m or less', stdAssetHigh: 'over ₩900m — fails regardless of income', stdSib: 'siblings: ₩180m or less',
      stdBizReg: 'registered business — no business income allowed', stdBizNoReg: 'no registration — up to ₩5m', stdBizDis: 'registered disabled or veteran — up to ₩5m', stdRent: 'rental income — no exception',
      chkIncOk: 'Total income <b>{v}</b> — within the ₩20m limit.',
      chkIncOver: 'Total income <b>{v}</b> — over the ₩20m limit by {o}.',
      chkBizOk: 'Business income <b>{v}</b> — inside the limit for {why}.',
      chkBizOver: 'Business income <b>{v}</b> — over the limit for {why}.',
      chkBizRegAny: 'With a registered business, any business income at all fails the business income test.',
      chkRent: 'Rental income excludes a person even without a business registration and under ₩5m (Rule Schedule 1-2 (1) na).',
      chkAssetLow: 'Property tax base <b>{v}</b> — at or below ₩540m, so the asset test is met.',
      chkAssetTier: 'Property tax base <b>{v}</b> — the ₩540m-₩900m band, allowed only with income of ₩10m or less.',
      chkAssetHigh: 'Property tax base <b>{v}</b> — above ₩900m, so the asset test fails regardless of income.',
      chkAssetSib: 'Property tax base <b>{v}</b> — siblings are allowed only up to ₩180m (Schedule 1-2 (2) na).',
      chkBasis: 'The figures used are those applied from November 2026: 2025 income and the property tax base as of 1 June 2026.',
      chkCoupleOk: 'Married couple test — spouse income {v}, both within ₩20m.',
      chkCoupleOver: 'Married couple test — spouse income {v} is over ₩20m, so <b>both</b> lose dependent status.',
      chkPremium: 'If dependent status ends, this income alone would cost about <b>{v}</b> a month in income-based regional premium (property part extra).',
      chkCheck: 'The NHIS decides the support test from family relationship, household and actual support.',
      supportDetail: 'Basis',
      premMonth: 'Monthly income part', premYear: '12 months', premNote: 'Income part only: annual income ÷ 12 × 7.19%. A regional premium adds property points × ₩211.5 and pools the income and property of the whole household. Floor ₩20,160 and cap ₩4,591,740 applied. Check the exact figure with the NHIS regional premium simulator.',
      dSpouse: 'Spouse — supported whether living together or not',
      dLive: 'Living together — supported',
      dSibOk: 'No sibling lives with the parent, or the sibling has no income — supported',
      dSibInc: 'A sibling living with the parent has income — not supported',
      dDescOk: 'No descendant lives with them, or the descendant has no income — supported',
      dDescInc: 'A descendant living with them has income — not supported',
      dSingle: 'Unmarried (including divorced or widowed) — supported',
      dMarried: 'Married — a descendant living elsewhere is not supported',
      dDivChild: 'Divorced or widowed with a child who has income — not supported',
      dNonLive: "A child's spouse or a spouse's descendant is not supported when living elsewhere",
      dAge: 'Not under 30, not 65 or over, not registered disabled or a veteran — not supported',
      dSibParentInc: 'The parent has income — not supported',
      dGcParentInc: 'The parent has income — not supported',
      dGcNonLive: 'A grandchild living elsewhere needs no parent and to be unmarried — not supported',
      dSibOther: 'A sibling living elsewhere needs the other siblings to have no income — not supported',
      dCheck: 'It depends on the relationship and household — the NHIS must confirm'
    },
    zh: {
      won: '{v}韩元', dash: '—',
      pass: '满足', fail: '不满足', check: '需确认',
      reqIncome: '收入条件', reqAsset: '财产条件', reqSupport: '抚养条件',
      msgPass: '收入、财产、抚养三项条件全部满足，被抚养人资格很可能被认可 — 最终由公团根据家庭关系、收入与财产资料判定。',
      msgFail: '<b>{req}不满足。</b>任一项不满足就不能成为被抚养人，将转为地区参保人，按收入和财产征收保险费。',
      msgCheck: '<b>{req}需要公团确认</b>，因为取决于本计算器未询问的事实。其余条件已满足。',
      msgEmpty: '输入数值后，这里显示三项条件的判定。',
      dIncome: '合计 {v}',
      dAsset: '课税标准 {v}',
      dTotalPass: '三项均满足', dTotalFail: '有未满足项', dTotalCheck: '需公团确认',
      rowIncome: '收入合计', rowBiz: '事业收入', rowAsset: '财产税课税标准合计', rowSupport: '抚养条件',
      colReq: '条件', colVal: '判定', colWhy: '依据',
      stdInc: '年 2,000万韩元以下', stdAssetLow: '5.4亿以下', stdTier: '5.4亿以上~9亿以下 · 收入1,000万以下', stdAssetHigh: '超过9亿 — 无论收入均不合格', stdSib: '兄弟姐妹 1.8亿以下',
      stdBizReg: '有营业登记 — 不得有事业收入', stdBizNoReg: '无营业登记 — 500万以下', stdBizDis: '残疾人·报勋对象 — 500万以下', stdRent: '有住房租赁收入 — 无例外',
      chkIncOk: '收入合计 <b>{v}</b> — 在年2,000万韩元以下，通过收入条件。',
      chkIncOver: '收入合计 <b>{v}</b> — 超出2,000万韩元基准 {o}。',
      chkBizOk: '事业收入 <b>{v}</b> — 属于{why}范围。',
      chkBizOver: '事业收入 <b>{v}</b> — 超出{why}范围。',
      chkBizRegAny: '若有营业登记，只要有一点事业收入，事业收入条件即不合格。',
      chkRent: '若有住房租赁收入，即使无营业登记且收入在500万以下也被排除（施行规则附表1-2第1号나目但书）。',
      chkAssetLow: '财产课税标准 <b>{v}</b> — 在5.4亿韩元以下，通过财产条件。',
      chkAssetTier: '财产课税标准 <b>{v}</b> — 属5.4亿以上至9亿以下区间，仅收入1,000万韩元以下才获认可。',
      chkAssetHigh: '财产课税标准 <b>{v}</b> — 超过9亿韩元，无论收入多少财产条件均不合格。',
      chkAssetSib: '财产课税标准 <b>{v}</b> — 兄弟姐妹仅限1.8亿韩元以下（附表1-2第2号나目）。',
      chkBasis: '目前判定使用2026年11月以后适用的资料：2025年收入与2026年6月1日基准财产税课税标准。',
      chkCoupleOk: '已婚夫妇判定 — 配偶收入 {v}，夫妇均在2,000万韩元以下。',
      chkCoupleOver: '已婚夫妇判定 — 配偶收入 {v} 超过2,000万韩元，<b>夫妇双方</b>均失去资格。',
      chkPremium: '若失去资格转为地区参保人，仅此项收入对应的收入部分保险费约为每月 <b>{v}</b>（财产部分另计）。',
      chkCheck: '抚养条件由公团综合家庭关系、同居与抚养事实判定。',
      supportDetail: '依据',
      premMonth: '每月收入部分保险费', premYear: '12个月', premNote: '仅按年收入÷12×7.19%计算的收入部分。地区保险费另加财产分数×211.5韩元，并按户合并全部成员的所得与财产。已适用每月下限20,160韩元、上限4,591,740韩元。准确金额请在公团地区保险费模拟计算中确认。',
      dSpouse: '配偶 — 同居与否均认定抚养',
      dLive: '同居 — 认定抚养',
      dSibOk: '与父母同居的兄弟姐妹不存在或无收入 — 认定抚养',
      dSibInc: '与父母同居的兄弟姐妹有收入 — 不认定抚养',
      dDescOk: '同居的直系卑亲属不存在或无收入 — 认定抚养',
      dDescInc: '同居的直系卑亲属有收入 — 不认定抚养',
      dSingle: '未婚（含离婚、丧偶）— 认定抚养',
      dMarried: '已婚 — 非同居的直系卑亲属不认定抚养',
      dDivChild: '离婚或丧偶后子女有收入 — 不认定抚养',
      dNonLive: '直系卑亲属的配偶、配偶的直系卑亲属非同居住时不予认定',
      dAge: '不属于未满30岁、65岁以上、残疾人或报勋对象 — 不认定抚养',
      dSibParentInc: '父母有收入 — 不认定抚养',
      dGcParentInc: '父母有收入 — 不认定抚养',
      dGcNonLive: '非同居的孙子女须无父母且未婚 — 不认定抚养',
      dSibOther: '非同居兄弟姐妹须其他兄弟姐妹无收入 — 不认定抚养',
      dCheck: '取决于关系与同居条件，需公团确认'
    },
    ja: {
      won: '{v}ウォン', dash: '—',
      pass: '充足', fail: '不充足', check: '要確認',
      reqIncome: '所得要件', reqAsset: '財産要件', reqSupport: '扶養要件',
      msgPass: '所得・財産・扶養の三要件をすべて満たします。被扶養者と認められる可能性が高いです — 最終判断は公団が家族関係・所得・財産資料で行います。',
      msgFail: '<b>{req}で不充足です。</b>一つでも満たさないと被扶養者になれず、地域加入者に切り替わり所得・財産に応じた保険料が課されます。',
      msgCheck: '<b>{req}は公団の確認が必要です</b>。この計算機で尋ねていない事実によるためです。ほかの要件は満たしています。',
      msgEmpty: '数値を入れると三要件の判定がここに出ます。',
      dIncome: '合計 {v}',
      dAsset: '課税標準 {v}',
      dTotalPass: '三要件充足', dTotalFail: '未充足あり', dTotalCheck: '公団確認',
      rowIncome: '所得合計', rowBiz: '事業所得', rowAsset: '財産税課税標準の合計', rowSupport: '扶養要件',
      colReq: '要件', colVal: '判定', colWhy: '根拠',
      stdInc: '年2,000万ウォン以下', stdAssetLow: '5.4億以下', stdTier: '5.4億超~9億以下 · 所得1,000万以下', stdAssetHigh: '9億超 — 所得に関係なく不充足', stdSib: '兄弟姉妹 1.8億以下',
      stdBizReg: '事業者登録あり — 事業所得が無いこと', stdBizNoReg: '登録なし — 500万以下', stdBizDis: '障害者・報勲対象 — 500万以下', stdRent: '住宅賃貸所得あり — 例外なし',
      chkIncOk: '所得合計 <b>{v}</b> — 年2,000万ウォン以下で所得要件を満たします。',
      chkIncOver: '所得合計 <b>{v}</b> — 基準2,000万ウォンを{o}超えています。',
      chkBizOk: '事業所得 <b>{v}</b> — {why}の範囲内です。',
      chkBizOver: '事業所得 <b>{v}</b> — {why}の範囲を超えています。',
      chkBizRegAny: '事業者登録があると、事業所得が1ウォンでも出た時点で事業所得要件は不充足です。',
      chkRent: '住宅賃貸所得があると、事業者登録がなく500万以下でも除外されます（施行規則別表1の2第1号나目ただし書）。',
      chkAssetLow: '財産課税標準 <b>{v}</b> — 5.4億ウォン以下で財産要件を満たします。',
      chkAssetTier: '財産課税標準 <b>{v}</b> — 5.4億超~9億以下の区分で、所得1,000万ウォン以下のときだけ認められます。',
      chkAssetHigh: '財産課税標準 <b>{v}</b> — 9億超のため所得に関係なく財産要件は不充足です。',
      chkAssetSib: '財産課税標準 <b>{v}</b> — 兄弟姉妹は1.8億ウォン以下のみ（別表1の2第2号나目）。',
      chkBasis: '現在の判定に使う資料は2026年11月以降の反映分です — 2025年所得と2026年6月1日基準の財産税課税標準です。',
      chkCoupleOk: '既婚の夫婦判定 — 配偶者の所得 {v} で夫婦とも2,000万ウォン以下です。',
      chkCoupleOver: '既婚の夫婦判定 — 配偶者の所得 {v} が2,000万ウォンを超え、<b>夫婦とも</b>資格を失います。',
      chkPremium: '資格を失い地域加入者になると、この所得だけでも所得分保険料は月 <b>{v}</b> 程度です（財産分は別）。',
      chkCheck: '扶養要件は家族関係・同居・扶養の事実を公団が総合して判定します。',
      supportDetail: '根拠',
      premMonth: '月の所得分保険料', premYear: '12か月', premNote: '年所得÷12×7.19%で計算した所得分のみです。地域保険料はこれに財産点数×211.5ウォンが加わり、世帯全員の所得・財産を合算します。月の下限20,160ウォン・上限4,591,740ウォンを適用しました。正確な額は公団の地域保険料模擬計算で確認してください。',
      dSpouse: '配偶者 — 同居・別居とも扶養認定',
      dLive: '同居 — 扶養認定',
      dSibOk: '父母と同居する兄弟姉妹がいないか所得がない — 扶養認定',
      dSibInc: '父母と同居する兄弟姉妹に所得がある — 扶養不認定',
      dDescOk: '同居する直系卑属がいないか所得がない — 扶養認定',
      dDescInc: '同居する直系卑属に所得がある — 扶養不認定',
      dSingle: '未婚（離婚・死別含む）— 扶養認定',
      dMarried: '既婚 — 別居の直系卑属は扶養不認定',
      dDivChild: '離婚・死別後、子に所得がある — 扶養不認定',
      dNonLive: '直系卑属の配偶者・配偶者の直系卑属は別居の場合に不認定',
      dAge: '30歳未満・65歳以上・障害者・報勲対象のいずれでもない — 扶養不認定',
      dSibParentInc: '父母に所得がある — 扶養不認定',
      dGcParentInc: '父母に所得がある — 扶養不認定',
      dGcNonLive: '別居の孫は父母がおらず未婚である必要 — 扶養不認定',
      dSibOther: '別居の兄弟姉妹は他の兄弟姉妹に所得がない必要 — 扶養不認定',
      dCheck: '関係・同居の条件により変わるため公団の確認が必要です'
    }
  };
  var L = T[CODE];

  var $ = function (id) { return document.getElementById(id); };
  function num(n) {
    var v = String(Math.round(Number(n) || 0));
    return v.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  }
  function won(n) { return L.won.replace('{v}', num(n)); }
  function fmt(str, map) {
    return String(str).replace(/\{(\w+)\}/g, function (m, k) {
      return map[k] !== undefined ? map[k] : m;
    });
  }
  function val(id) { var el = $(id); return el ? el.value : ''; }
  function amount(id) {
    var v = parseFloat(val(id));
    if (!isFinite(v) || v < 0) return 0;
    return Math.round(v);
  }
  function wonText(n) { return won(n); }

  /* ---------- 관계별 추가 질문 블록 ----------
     비동거일 때만 의미가 있는 질문은 동거를 고르면 접어 둡니다. */
  function showExtras(rel, live) {
    var together = live === 'yes';
    var show = {
      'hd-x-parent': rel === 'parent' && !together,
      'hd-x-gp': rel === 'grandparent' && !together,
      'hd-x-child': rel === 'child' && !together,
      'hd-x-gc': rel === 'grandchild',
      'hd-x-marital': (rel === 'grandchild' && !together) || (rel === 'spousechild' && together),
      'hd-x-spsib': rel === 'spouseparent' && !together,
      'hd-x-sib': rel === 'sibling'
    };
    Object.keys(show).forEach(function (id) {
      var el = $(id);
      if (el) el.hidden = !show[id];
    });
  }

  /* ---------- 소득요건 ---------- */
  function incomeTest(total, biz, bizreg, rent, disabled) {
    var bizLimit = (bizreg === 'yes' && disabled !== 'yes') ? 0 : L_.bizNoReg;
    var ok = (total <= L_.income) && (biz <= bizLimit) && !(rent === 'yes');
    var why = rent === 'yes' ? L.stdRent
      : (disabled === 'yes' ? L.stdBizDis : (bizreg === 'yes' ? L.stdBizReg : L.stdBizNoReg));
    return { ok: ok, bizLimit: bizLimit, why: why };
  }

  /* ---------- 재산요건 ---------- */
  function assetTest(rel, asset, total) {
    if (rel === 'sibling') {
      return { ok: asset <= L_.assetSib, state: asset <= L_.assetSib ? 'low' : 'sib', why: L.stdSib };
    }
    if (asset <= L_.asset) return { ok: true, state: 'low', why: L.stdAssetLow };
    if (asset <= L_.assetHigh) {
      var ok = total <= L_.tierIncome;
      return { ok: ok, state: 'tier', why: L.stdTier };
    }
    return { ok: false, state: 'high', why: L.stdAssetHigh };
  }

  /* ---------- 부양요건 ---------- */
  function supportTest(rel, live) {
    var together = live === 'yes';
    if (rel === 'spouse') return { s: 'pass', d: L.dSpouse };

    if (rel === 'parent') {
      if (together) return { s: 'pass', d: L.dLive };
      var ps = val('hd-parent-sib');
      if (ps === 'none' || ps === 'noinc') return { s: 'pass', d: L.dSibOk };
      return { s: 'fail', d: L.dSibInc };
    }

    if (rel === 'grandparent') {
      if (together) return { s: 'pass', d: L.dLive };
      var gd = val('hd-gp-desc');
      if (gd === 'none' || gd === 'noinc') return { s: 'pass', d: L.dDescOk };
      return { s: 'fail', d: L.dDescInc };
    }

    if (rel === 'child') {
      if (together) return { s: 'pass', d: L.dLive };
      var cm = val('hd-child-marital');
      if (cm === 'single' || cm === 'div-nochild') return { s: 'pass', d: L.dSingle };
      if (cm === 'div-child') return { s: 'fail', d: L.dDivChild };
      return { s: 'fail', d: L.dMarried };
    }

    if (rel === 'grandchild') {
      var gm = val('hd-gc-marital');
      var gp = val('hd-gc-parent');
      if (together) {
        if (gp === 'none' || gp === 'noinc') return { s: 'pass', d: L.dDescOk };
        return { s: 'fail', d: L.dGcParentInc };
      }
      if (gm === 'single' && gp === 'none') return { s: 'pass', d: L.dSingle };
      if (gp === 'inc') return { s: 'fail', d: L.dGcParentInc };
      return { s: 'fail', d: L.dGcNonLive };
    }

    if (rel === 'childspouse') {
      return together ? { s: 'pass', d: L.dLive } : { s: 'fail', d: L.dNonLive };
    }

    if (rel === 'spouseparent') {
      if (together) return { s: 'pass', d: L.dLive };
      var ss = val('hd-sp-sib');
      if (ss === 'none' || ss === 'noinc') return { s: 'pass', d: L.dSibOk };
      return { s: 'fail', d: L.dSibInc };
    }

    if (rel === 'spousechild') {
      if (!together) return { s: 'fail', d: L.dNonLive };
      var sm = val('hd-gc-marital');
      if (sm === 'single') return { s: 'pass', d: L.dSingle };
      return { s: 'fail', d: L.dMarried };
    }

    /* 형제·자매 */
    var age = val('hd-sib-age');
    var dis = val('hd-dis');
    var ageOk = (age === 'under30' || age === 'over65' || dis === 'yes');
    if (!ageOk) return { s: 'fail', d: L.dAge };
    var bm = val('hd-sib-marital');
    if (bm === 'married') return { s: 'fail', d: L.dMarried };
    if (bm === 'div-child') return { s: 'fail', d: L.dDivChild };
    if (val('hd-sib-parent') === 'no') return { s: 'fail', d: L.dSibParentInc };
    if (!together && val('hd-sib-other') === 'no') return { s: 'fail', d: L.dSibOther };
    return { s: 'pass', d: L.dSingle };
  }

  function setReq(base, state, label, detail) {
    var box = $(base);
    if (!box) return;
    box.className = 'hd-req' + (state === 'pass' ? ' is-pass' : state === 'fail' ? ' is-fail' : ' is-check');
    var v = box.querySelector('.v');
    var d = box.querySelector('.d');
    if (v) v.textContent = label;
    if (d) d.textContent = detail || '';
  }

  function calc() {
    var rel = val('hd-rel');
    var live = val('hd-live');
    var intr = amount('hd-intr'), div = amount('hd-div'), biz = amount('hd-biz'),
        work = amount('hd-work'), pen = amount('hd-pen'), etc = amount('hd-etc');
    var total = intr + div + biz + work + pen + etc;
    var bizreg = val('hd-bizreg'), rent = val('hd-rent'), disabled = val('hd-dis');
    var married = val('hd-married');
    var spincome = married === 'yes' ? amount('hd-spincome') : 0;
    var asset = amount('hd-asset');

    /* 혼인·배우자 소득 블록 */
    var spBlock = $('hd-x-spouse');
    if (spBlock) spBlock.hidden = (married !== 'yes');

    showExtras(rel, live);

    var inc = incomeTest(total, biz, bizreg, rent, disabled);
    var incOk = inc.ok && !(married === 'yes' && spincome > L_.income);
    var ast = assetTest(rel, asset, total);
    var sup = supportTest(rel, live);

    /* --- KPI 칩 --- */
    setReq('hd-req-inc', incOk ? 'pass' : 'fail',
      incOk ? L.pass : L.fail, fmt(L.dIncome, { v: won(total) }));
    setReq('hd-req-asset', ast.ok ? 'pass' : 'fail',
      ast.ok ? L.pass : L.fail, fmt(L.dAsset, { v: won(asset) }));
    setReq('hd-req-sup', sup.s, sup.s === 'pass' ? L.pass : (sup.s === 'fail' ? L.fail : L.check), sup.d);

    var failReq = [];
    if (!incOk) failReq.push(L.reqIncome);
    if (!ast.ok) failReq.push(L.reqAsset);
    if (sup.s === 'fail') failReq.push(L.reqSupport);

    var totalState = failReq.length ? 'fail' : (sup.s === 'check' ? 'check' : 'pass');
    setReq('hd-req-total', totalState,
      totalState === 'pass' ? L.pass : (totalState === 'fail' ? L.fail : L.check),
      totalState === 'pass' ? L.dTotalPass : (totalState === 'fail' ? L.dTotalFail : L.dTotalCheck));

    /* --- 요약 문장 --- */
    var vb = $('hd-verdict');
    var msg;
    if (totalState === 'fail') {
      msg = fmt(L.msgFail, { req: failReq.join(' · ') });
    } else if (totalState === 'check') {
      msg = fmt(L.msgCheck, { req: L.reqSupport });
    } else {
      msg = L.msgPass;
    }
    if (vb) {
      vb.className = 'vw-verdict' + (totalState === 'pass' ? ' is-pass' : totalState === 'fail' ? ' is-fail' : '');
      var m = $('hd-verdict-msg');
      if (m) m.innerHTML = msg;
    }

    /* --- 체크리스트 --- */
    var checks = [];
    if (total <= L_.income) checks.push(['is-ok', fmt(L.chkIncOk, { v: wonText(total) })]);
    else checks.push(['is-no', fmt(L.chkIncOver, { v: wonText(total), o: wonText(total - L_.income) })]);

    if (inc.bizLimit === 0) {
      if (biz > 0) checks.push(['is-no', fmt(L.chkBizOver, { v: wonText(biz), why: inc.why }) + ' ' + L.chkBizRegAny]);
      else checks.push(['is-ok', fmt(L.chkBizOk, { v: wonText(biz), why: inc.why })]);
    } else {
      if (biz > inc.bizLimit) checks.push(['is-no', fmt(L.chkBizOver, { v: wonText(biz), why: inc.why })]);
      else checks.push(['', fmt(L.chkBizOk, { v: wonText(biz), why: inc.why })]);
    }
    if (rent === 'yes') checks.push(['is-no', L.chkRent]);

    if (ast.state === 'low') {
      checks.push(['is-ok', (rel === 'sibling' ? fmt(L.chkAssetSib, { v: wonText(asset) }) : fmt(L.chkAssetLow, { v: wonText(asset) }))]);
    } else if (ast.state === 'tier') {
      checks.push([ast.ok ? 'is-ok' : 'is-no', fmt(L.chkAssetTier, { v: wonText(asset) })]);
    } else if (ast.state === 'sib') {
      checks.push(['is-no', fmt(L.chkAssetSib, { v: wonText(asset) })]);
    } else {
      checks.push(['is-no', fmt(L.chkAssetHigh, { v: wonText(asset) })]);
    }

    if (married === 'yes') {
      if (spincome > L_.income) checks.push(['is-no', fmt(L.chkCoupleOver, { v: wonText(spincome) })]);
      else checks.push(['is-ok', fmt(L.chkCoupleOk, { v: wonText(spincome) })]);
    }

    if (sup.s === 'pass') checks.push(['is-ok', '<b>' + L.reqSupport + '</b> — ' + sup.d]);
    else if (sup.s === 'fail') checks.push(['is-no', '<b>' + L.reqSupport + '</b> — ' + sup.d]);
    else checks.push(['', '<b>' + L.reqSupport + '</b> — ' + sup.d]);

    if (totalState !== 'pass') {
      var prem = premium(total);
      checks.push(['is-no', fmt(L.chkPremium, { v: wonText(prem.month) })]);
    }
    checks.push(['', L.chkBasis]);

    var ul = $('hd-checks');
    if (ul) {
      ul.innerHTML = checks.map(function (c) {
        var mark = c[0] === 'is-no' ? '!' : (c[0] === 'is-ok' ? '✓' : '·');
        return '<li class="' + c[0] + '"><span class="m">' + mark + '</span><span>' + c[1] + '</span></li>';
      }).join('');
    }

    /* --- 분해 표 --- */
    var rows = [];
    rows.push([L.rowIncome, wonText(total), L.stdInc, total <= L_.income ? L.pass : L.fail]);
    rows.push([L.rowBiz, wonText(biz), inc.why, biz <= inc.bizLimit && rent !== 'yes' ? L.pass : L.fail]);
    rows.push([L.rowAsset, wonText(asset), ast.why, ast.ok ? L.pass : L.fail]);
    rows.push([L.rowSupport, relationshipLabel(rel) + ' · ' + liveLabel(), sup.d, sup.s === 'pass' ? L.pass : (sup.s === 'fail' ? L.fail : L.check)]);
    var tb = $('hd-break');
    if (tb) {
      tb.innerHTML = rows.map(function (r) {
        return '<tr><td>' + r[0] + '</td><td class="num">' + r[1] + '</td><td class="mono">' + r[2] + '</td><td class="num"><b>' + r[3] + '</b></td></tr>';
      }).join('');
    }

    /* --- 지역가입자 소득분 보험료 --- */
    var pw = $('hd-prem');
    if (pw) {
      if (totalState !== 'pass') {
        var p = premium(total);
        pw.hidden = false;
        var pm = $('hd-prem-month'), py = $('hd-prem-year');
        if (pm) pm.textContent = wonText(p.month);
        if (py) py.textContent = wonText(p.year);
      } else {
        pw.hidden = true;
      }
    }
  }

  function premium(total) {
    var health = Math.floor(total / 12 * L_.rate);
    var ltc = Math.floor(health * L_.ltc / L_.rate);
    var month = health + ltc;
    if (month < L_.floor) month = L_.floor;
    if (month > L_.cap) month = L_.cap;
    return { month: month, year: month * 12 };
  }

  function relationshipLabel(rel) {
    var sel = $('hd-rel');
    if (!sel) return '';
    var opt = sel.options[sel.selectedIndex];
    return opt ? opt.textContent : '';
  }
  function liveLabel() {
    var s = $('hd-live');
    var o = s && s.options[s.selectedIndex];
    return o ? o.textContent : '';
  }

  function init() {
    ['hd-rel', 'hd-live', 'hd-intr', 'hd-div', 'hd-biz', 'hd-work', 'hd-pen', 'hd-etc',
     'hd-bizreg', 'hd-rent', 'hd-dis', 'hd-married', 'hd-spincome', 'hd-asset',
     'hd-parent-sib', 'hd-gp-desc', 'hd-child-marital', 'hd-gc-marital', 'hd-gc-parent',
     'hd-sp-sib', 'hd-sib-age', 'hd-sib-marital', 'hd-sib-parent', 'hd-sib-other'
    ].forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', calc);
      el.addEventListener('change', calc);
    });
    calc();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
