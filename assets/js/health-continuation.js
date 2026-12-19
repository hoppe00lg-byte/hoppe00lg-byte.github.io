/* =========================================================
   INSIGHT BRIEF — 건강보험 임의계속가입 보험료 계산기 (health-continuation)
   · 입력: 최근 12개월 평균 보수월액, 퇴직일(사용관계가 끝난 날),
           첫 지역보험료 고지서 납부기한, 첫 지역보험료 월 합계,
           퇴직 전 18개월 중 직장가입 기간(365일 이상) 충족 여부,
           보수 외 소득(사업·기타, 이자·배당, 연금, 근로, 분리과세 주택임대)
   · 계산: 전액 보수월액보험료 = 평균 보수월액 × 7.19% (상한 9,183,480·하한 20,160)
           → 50% 경감(경감고시 제9조) → 건강보험료
           → 장기요양보험료 = 건강보험료 × 0.9448% ÷ 7.19% (2026)
                              건강보험료 × 0.9994% ÷ 7.19% (2027)
           → 보수 외 소득월액보험료 = (연 보수외소득 − 2,000만 원) ÷ 12 × 평가율 × 7.19% (상한 월 4,591,740)
           → 자격 유지 종료일 = 퇴직일 + 36개월, 신청 마감일 = 첫 고지서 납부기한 + 2개월
   · 근거: 국민건강보험법 제110조, 시행령 제77조·제44조, 시행규칙 제62조·제63조,
           보험료 경감고시(보건복지부고시 제2025-221호),
           월별 건강보험료액의 상한과 하한에 관한 고시(제2025-222호),
           2026년 보험료율 7.19%·장기요양 0.9448%, 2027년 7.19%·0.9994%
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 기준값 (2026-12-19) ---------- */
  var RATE_HEALTH = 0.0719;           /* 2026·2027년 직장가입자 보험료율 7.19% */
  var RATE_LTC_2026 = 0.9448 / 100;   /* 2026년 장기요양보험료율 0.9448% */
  var RATE_LTC_2027 = 0.9994 / 100;   /* 2027년 장기요양보험료율 0.9994% */
  var CAP_FULL = 9183480;             /* 직장가입자 보수월액보험료 월 상한 (2026년 고시) */
  var FLOOR_FULL = 20160;             /* 직장가입자 보수월액보험료 월 하한 (2026년 고시) */
  var CAP_OTHER = 4591740;            /* 직장가입자 소득월액보험료 월 상한 (2026년 고시) */
  var MIN_AFTER = 2000;               /* 경감 후 보험료가 2,000원 미만이면 2,000원 */
  var TH_OTHER = 20000000;            /* 보수 외 소득 연 2,000만 원 초과 시 부과 */
  var TH_FIN = 10000000;              /* 이자·배당 합계 1,000만 원 이하 합산 제외 */
  var EMP_RATE = 0.03595;             /* 재직 중 본인부담 3.595% (역산·비교용) */
  var TABLE_AVGS = [2500000, 3000000, 3500000, 4000000, 4500000, 5000000, 6000000, 7000000, 8000000, 10000000];

  var T = {
    ko: {
      dash: '—',
      subTotal: '2026년 요율 기준 · 보수 외 소득 포함',
      subNext: '2027년 1월부터 {v}',
      subHealth: '전액 {full}의 50% 경감',
      subHealthNo: '50% 경감 후',
      subLtc: '건강보험료의 13.14% · 2027년 13.90%',
      subLtcNo: '건강보험료의 13.14%',
      subDiscount: '전액 {full} 대비',
      subDiscountNo: '50% 경감액',
      revOut: '보수월액 {v}',
      revNeed: '건강보험료를 넣으세요.',
      eligVOk: '통과', eligVFail: '자격 없음',
      eligDOk: '퇴직 전 18개월 중 통산 365일 이상',
      eligDFail: '18개월 중 365일 미만 — 신청할 수 없습니다',
      dlVNone: '미입력', dlDNone: '첫 지역보험료 납부기한을 넣으면 마감일을 계산합니다',
      dlV: '{date}',
      dlD: '납부기한 {due} + 2개월 · {dday}',
      dlDday: '오늘부터 D-{n}', dlPast: '기한 지남',
      pdVNone: '미입력', pdDNone: '퇴직일을 넣으면 36개월 종료일을 계산합니다',
      pdD: '{retire} 퇴직 · {start}부터 기산 36개월',
      yrVNone: '—',
      vNeed: '평균 보수월액을 넣으면 월 보험료와 판정이 여기에 나옵니다.',
      vMain: '평균 보수월액 {avg}이면 임의계속가입 월 보험료는 {total}입니다(2026년 요율 · 건강보험료 {health} + 장기요양보험료 {ltc}).',
      vNext: ' 2027년 1월부터는 장기요양보험료율 0.9994%가 적용되어 월 {total27}입니다.',
      vOther: ' 보수 외 소득월액보험료 {other}이 더해집니다.',
      vEmp: ' 재직 중 본인부담(3.595%)은 월 {emp}원입니다.',
      vEmpSame: ' 임의계속 월 합계와 사실상 같습니다.',
      vEmpHigher: ' 임의계속 월 합계가 {diff} 더 큽니다.',
      vEmpLower: ' 임의계속 월 합계가 {diff} 더 작습니다.',
      good: '저렴', bad: '비쌈',
      subYear: '2027년 1월부터 · 7.19% + 0.9994%',
      vRegionCheaper: ' 첫 지역보험료 {region}보다 임의계속가입이 월 {diff} 저렴합니다. 36개월 단순 차이는 {diff36}입니다.',
      vRegionDearer: ' 첫 지역보험료 {region}보다 임의계속가입이 월 {diff} 비쌉니다. 이 금액이면 지역가입이 유리할 수 있습니다. 36개월 단순 차이는 {diff36}입니다.',
      vNoElig: ' 다만 퇴직 전 18개월 중 직장가입 기간이 통산 1년(365일)에 못 미치면 신청할 수 없습니다(시행규칙 제62조). 다른 직장 기간을 합쳐 365일이 넘으면 가능합니다.',
      vPast: ' 신청 마감일({date})이 지났습니다. 첫 지역보험료 고지서의 납부기한을 확인하세요.',
      vCap: ' 평균 보수월액이 상한을 넘어 전액 보험료가 월 상한 {cap}으로 제한됩니다.',
      vFloor: ' 평균 보수월액이 낮아 하한이 적용되어 전액 보험료가 {floor}이 됩니다.',
      rAvg: '평균 보수월액', rAvgF: '최근 12개월(퇴직 월 포함) 평균',
      rFull: '전액 보수월액보험료', rFullF: '평균 × 7.19%',
      rAdj: '상한·하한 적용', rAdjF: '상한 9,183,480원 · 하한 20,160원', rCap: '상한 적용', rFloor: '하한 적용', rNone: '범위 안',
      rDisc: '50% 경감', rDiscF: '× 50% (경감고시 제9조)',
      rHealth: '건강보험료', rHealthF: '전액 − 경감 (본인부담)',
      rLtc: '장기요양보험료 (2026년)', rLtcF: '× 0.9448% ÷ 7.19%',
      rMonth: '월 합계 (2026년)', rMonthF: '건강보험료 + 장기요양보험료',
      rLtc27: '장기요양보험료 (2027년)', rLtc27F: '× 0.9994% ÷ 7.19%',
      rMonth27: '월 합계 (2027년 1월부터)', rMonth27F: '건강보험료 + 장기요양보험료',
      rTotal36: '36개월 단순 합계', rTotal36F: '월 합계(2026년) × 36',
      rOther: '보수 외 소득월액보험료 (2026년)', rOtherF: '초과분 {excess} ÷ 12 × 평가율 {wr} × 7.19%',
      rGrand: '월 총 납부액 (2026년)', rGrandF: '월 합계 + 소득월액보험료',
      cmpNote: '차이 = 지역보험료 − 임의계속가입. 지역보험료가 더 크면 임의계속가입이 유리합니다.',
      cmpNoteNo: '첫 지역보험료를 넣으면 차이를 비교합니다.',
      cmpCheaper: '임의계속이 월 {diff} 저렴 · 36개월 {diff36} 절약',
      cmpDearer: '임의계속이 월 {diff} 비쌈 · 36개월 {diff36} 더 부담',
      cEligK: '자격', cEligOk: '퇴직 전 18개월 중 통산 365일 이상 직장가입자 (시행규칙 제62조)',
      cEligNo: '퇴직 전 18개월 중 직장가입 기간이 통산 365일에 못 미칩니다 — 신청 자격이 없습니다 (시행규칙 제62조)',
      cDeadK: '신청 기한', cDeadOk: '첫 지역보험료 납부기한 {due} + 2개월 = {date} (법 제110조 제1항)',
      cDeadNone: '첫 지역보험료 고지서의 납부기한을 넣으면 신청 마감일을 계산합니다 (법 제110조 제1항)',
      cDeadPast: '신청 마감일 {date}이 지났습니다 — 공단(1577-1000)에 확인하세요',
      cPeriodK: '자격 유지', cPeriodOk: '{retire} 퇴직 → 다음 날 {start}부터 기산해 {end}까지 36개월 (시행령 제77조)',
      cPayK: '첫 보험료', cPayT: '신청 뒤 처음 고지된 보험료를 납부기한부터 2개월이 지난 날까지 내지 않으면 자격이 소급 상실됩니다 (법 제110조 제2항 단서)',
      cReempK: '재취업·가족', cReempT: '다시 취업해 직장가입자가 되면 그날 임의계속가입은 끝나고, 임의계속가입 중에도 직장가입자처럼 가족을 피부양자로 등재할 수 있습니다',
      cRateK: '요율 변동', cRateT: '2027년 1월부터 장기요양보험료율이 0.9448% → 0.9994%(건강보험료의 13.90%)로 오릅니다. 건강보험료율 7.19%는 동결입니다'
    },
    en: {
      dash: '—',
      subTotal: '2026 rates · non-wage income included',
      subNext: 'from Jan 2027: {v}',
      subHealth: '50% of the full {full}',
      subHealthNo: 'after the 50% reduction',
      subLtc: '13.14% of health premium · 13.90% in 2027',
      subLtcNo: '13.14% of health premium',
      subDiscount: 'against the full {full}',
      subDiscountNo: '50% reduction',
      revOut: 'Monthly remuneration {v}',
      revNeed: 'Enter the health insurance premium.',
      eligVOk: 'Eligible', eligVFail: 'Not eligible',
      eligDOk: '365 days or more in the 18 months before retirement',
      eligDFail: 'Less than 365 days in 18 months — cannot apply',
      dlVNone: 'Not entered', dlDNone: 'Enter the first regional bill due date to get the deadline',
      dlV: '{date}',
      dlD: 'Due {due} + 2 months · {dday}',
      dlDday: 'D-{n} from today', dlPast: 'deadline passed',
      pdVNone: 'Not entered', pdDNone: 'Enter the retirement date to get the 36-month end date',
      pdD: 'Retired {retire} · 36 months from {start}',
      yrVNone: '—',
      vNeed: 'Enter the average monthly remuneration to see the premium and verdict.',
      vMain: 'With average monthly remuneration of {avg}, the voluntary continued premium is {total} a month (2026 rates · health {health} + long-term care {ltc}).',
      vNext: ' From January 2027 the long-term care rate rises to 0.9994%, making it {total27} a month.',
      vOther: ' A non-wage income premium of {other} is added.',
      vEmp: ' Your employee share while working (3.595%) was {emp} a month.',
      vEmpSame: ' This is practically the same as the continued total.',
      vEmpHigher: ' The continued total is {diff} higher.',
      vEmpLower: ' The continued total is {diff} lower.',
      good: 'cheaper', bad: 'dearer',
      subYear: 'from Jan 2027 · 7.19% + 0.9994%',
      vRegionCheaper: ' Compared with the first regional bill of {region}, continued coverage is {diff} a month cheaper. The 36-month difference is {diff36}.',
      vRegionDearer: ' Compared with the first regional bill of {region}, continued coverage is {diff} a month more expensive. At this level the regional plan may suit you better. The 36-month difference is {diff36}.',
      vNoElig: ' However, you cannot apply if your workplace-insured periods total less than 365 days in the 18 months before retirement (Enforcement Rule Art. 62). Periods at other employers count together.',
      vPast: ' The application deadline ({date}) has passed. Check the due date on your first regional bill.',
      vCap: ' Your average remuneration is above the cap, so the full premium is limited to {cap} a month.',
      vFloor: ' Your average remuneration is low, so the floor applies and the full premium is {floor}.',
      rAvg: 'Average monthly remuneration', rAvgF: 'Average of the last 12 months (retirement month included)',
      rFull: 'Full monthly remuneration premium', rFullF: 'average × 7.19%',
      rAdj: 'Cap and floor applied', rAdjF: 'cap ₩9,183,480 · floor ₩20,160', rCap: 'cap applied', rFloor: 'floor applied', rNone: 'within range',
      rDisc: '50% reduction', rDiscF: '× 50% (Reduction Notice Art. 9)',
      rHealth: 'Health insurance premium', rHealthF: 'full − reduction (your share)',
      rLtc: 'Long-term care premium (2026)', rLtcF: '× 0.9448% ÷ 7.19%',
      rMonth: 'Monthly total (2026)', rMonthF: 'health + long-term care premium',
      rLtc27: 'Long-term care premium (2027)', rLtc27F: '× 0.9994% ÷ 7.19%',
      rMonth27: 'Monthly total (from Jan 2027)', rMonth27F: 'health + long-term care premium',
      rTotal36: 'Simple 36-month total', rTotal36F: 'monthly total (2026) × 36',
      rOther: 'Non-wage income monthly premium (2026)', rOtherF: 'excess {excess} ÷ 12 × weight {wr} × 7.19%',
      rGrand: 'Total monthly payment (2026)', rGrandF: 'monthly total + income monthly premium',
      cmpNote: 'Difference = regional bill − continued coverage. If the regional bill is higher, continued coverage is cheaper.',
      cmpNoteNo: 'Enter the first regional bill to compare the difference.',
      cmpCheaper: 'Continued is {diff} a month cheaper · {diff36} saved over 36 months',
      cmpDearer: 'Continued is {diff} a month dearer · {diff36} more over 36 months',
      cEligK: 'Eligibility', cEligOk: '365 days or more insured as an employee in the 18 months before retirement (Enforcement Rule Art. 62)',
      cEligNo: 'Less than 365 days insured in the 18 months before retirement — not eligible (Enforcement Rule Art. 62)',
      cDeadK: 'Application deadline', cDeadOk: 'First regional bill due date {due} + 2 months = {date} (Act Art. 110(1))',
      cDeadNone: 'Enter the due date of the first regional bill to get the application deadline (Act Art. 110(1))',
      cDeadPast: 'The application deadline {date} has passed — ask NHIS (1577-1000)',
      cPeriodK: 'Coverage period', cPeriodOk: 'Retired {retire} → from {start} to {end}, 36 months (Decree Art. 77)',
      cPayK: 'First payment', cPayT: 'If the first continued premium is not paid by two months after its due date, coverage lapses retroactively (Act Art. 110(2))',
      cReempK: 'Re-employment · family', cReempT: 'If you are re-employed as an employee, coverage ends that day. While on continued coverage you can register family members as dependents, as an employee can',
      cRateK: 'Rate change', cRateT: 'From January 2027 the long-term care rate rises from 0.9448% to 0.9994% (13.90% of the health premium). The health insurance rate stays at 7.19%'
    },
    zh: {
      dash: '—',
      subTotal: '2026年费率 · 含薪酬外收入',
      subNext: '2027年1月起 {v}',
      subHealth: '全额 {full} 的50%',
      subHealthNo: '50%减免后',
      subLtc: '健康保险费的13.14% · 2027年13.90%',
      subLtcNo: '健康保险费的13.14%',
      subDiscount: '对比全额 {full}',
      subDiscountNo: '50%减免额',
      revOut: '月薪酬 {v}',
      revNeed: '请输入健康保险费。',
      eligVOk: '符合', eligVFail: '不符合',
      eligDOk: '退休前18个月内累计满365天',
      eligDFail: '18个月内不满365天 — 无法申请',
      dlVNone: '未输入', dlDNone: '输入第一张地区保险费账单的缴纳期限即可计算申请截止日',
      dlV: '{date}',
      dlD: '缴纳期限 {due} + 2个月 · {dday}',
      dlDday: '今天起 D-{n}', dlPast: '已过期限',
      pdVNone: '未输入', pdDNone: '输入退休日即可计算36个月期满日',
      pdD: '{retire} 退休 · 自 {start} 起36个月',
      yrVNone: '—',
      vNeed: '输入平均月薪酬后，这里显示月保险费和判定结果。',
      vMain: '平均月薪酬为 {avg} 时，自愿继续参保的月保险费为 {total}（2026年费率 · 健康保险费 {health} + 长期护理保险费 {ltc}）。',
      vNext: ' 2027年1月起长期护理保险费率升至0.9994%，月保险费为 {total27}。',
      vOther: ' 另加薪酬外收入月额保险费 {other}。',
      vEmp: ' 在职时本人负担（3.595%）为每月 {emp}。',
      vEmpSame: ' 与自愿继续参保月合计实际相同。',
      vEmpHigher: ' 自愿继续参保月合计多 {diff}。',
      vEmpLower: ' 自愿继续参保月合计少 {diff}。',
      good: '便宜', bad: '贵',
      subYear: '2027年1月起 · 7.19% + 0.9994%',
      vRegionCheaper: ' 与第一张地区保险费 {region} 相比，自愿继续参保每月便宜 {diff}。36个月差额为 {diff36}。',
      vRegionDearer: ' 与第一张地区保险费 {region} 相比，自愿继续参保每月贵 {diff}。按此金额，地区参保可能更有利。36个月差额为 {diff36}。',
      vNoElig: ' 但退休前18个月内职工参保期间累计不满365天则不能申请（施行规则第62条）。其他单位的期间可以合并计算。',
      vPast: ' 申请截止日（{date}）已过，请确认第一张地区保险费账单的缴纳期限。',
      vCap: ' 平均月薪酬超过上限，全额保险费按月上限 {cap} 计算。',
      vFloor: ' 平均月薪酬较低，适用下限，全额保险费为 {floor}。',
      rAvg: '平均月薪酬', rAvgF: '最近12个月（含退休月）平均',
      rFull: '全额月薪酬保险费', rFullF: '平均 × 7.19%',
      rAdj: '上限·下限适用', rAdjF: '上限 9,183,480韩元 · 下限 20,160韩元', rCap: '适用上限', rFloor: '适用下限', rNone: '范围内',
      rDisc: '50%减免', rDiscF: '× 50%（减免告示第9条）',
      rHealth: '健康保险费', rHealthF: '全额 − 减免（本人负担）',
      rLtc: '长期护理保险费（2026年）', rLtcF: '× 0.9448% ÷ 7.19%',
      rMonth: '月合计（2026年）', rMonthF: '健康保险费 + 长期护理保险费',
      rLtc27: '长期护理保险费（2027年）', rLtc27F: '× 0.9994% ÷ 7.19%',
      rMonth27: '月合计（2027年1月起）', rMonth27F: '健康保险费 + 长期护理保险费',
      rTotal36: '36个月简单合计', rTotal36F: '月合计（2026年）× 36',
      rOther: '薪酬外收入月额保险费（2026年）', rOtherF: '超出额 {excess} ÷ 12 × 评估率 {wr} × 7.19%',
      rGrand: '月总缴费额（2026年）', rGrandF: '月合计 + 所得月额保险费',
      cmpNote: '差额 = 地区保险费 − 自愿继续参保。地区保险费更高时，自愿继续参保更有利。',
      cmpNoteNo: '输入第一张地区保险费即可比较差额。',
      cmpCheaper: '自愿继续每月便宜 {diff} · 36个月节省 {diff36}',
      cmpDearer: '自愿继续每月贵 {diff} · 36个月多负担 {diff36}',
      cEligK: '资格', cEligOk: '退休前18个月内累计满365天职工参保人（施行规则第62条）',
      cEligNo: '退休前18个月内职工参保期间累计不满365天 — 不具备申请资格（施行规则第62条）',
      cDeadK: '申请期限', cDeadOk: '第一张地区保险费缴纳期限 {due} + 2个月 = {date}（法第110条第1款）',
      cDeadNone: '输入第一张地区保险费账单的缴纳期限即可计算申请截止日（法第110条第1款）',
      cDeadPast: '申请截止日 {date} 已过 — 请咨询公团（1577-1000）',
      cPeriodK: '资格维持', cPeriodOk: '{retire} 退休 → 次日起 {start} 起算至 {end}，36个月（施行令第77条）',
      cPayK: '首次保险费', cPayT: '申请后首次告知的保险费在缴纳期限起2个月届满日之前未缴，资格将追溯丧失（法第110条第2款但书）',
      cReempK: '再就业·家属', cReempT: '再次就业成为职工参保人时，自愿继续参保当日结束；期间可像职工参保人一样将家属登记为被扶养人',
      cRateK: '费率变动', cRateT: '2027年1月起长期护理保险费率由0.9448%升至0.9994%（健康保险费的13.90%）。健康保险费率7.19%冻结'
    },
    ja: {
      dash: '—',
      subTotal: '2026年料率 · 報酬外所得を含む',
      subNext: '2027年1月から {v}',
      subHealth: '全額 {full} の50%',
      subHealthNo: '50%軽減後',
      subLtc: '健康保険料の13.14% · 2027年13.90%',
      subLtcNo: '健康保険料の13.14%',
      subDiscount: '全額 {full} に対して',
      subDiscountNo: '50%軽減額',
      revOut: '報酬月額 {v}',
      revNeed: '健康保険料を入力してください。',
      eligVOk: '対象', eligVFail: '対象外',
      eligDOk: '退職前18か月間に通算365日以上',
      eligDFail: '18か月間で365日未満 — 申請できません',
      dlVNone: '未入力', dlDNone: '初回の地域保険料の納期限を入れると申請期限を計算します',
      dlV: '{date}',
      dlD: '納期限 {due} + 2か月 · {dday}',
      dlDday: '本日から D-{n}', dlPast: '期限経過',
      pdVNone: '未入力', pdDNone: '退職日を入れると36か月の終了日を計算します',
      pdD: '{retire} 退職 · {start} から起算して36か月',
      yrVNone: '—',
      vNeed: '平均報酬月額を入れると、月額保険料と判定がここに表示されます。',
      vMain: '平均報酬月額が {avg} の場合、任意継続の月額保険料は {total} です（2026年料率 · 健康保険料 {health} + 介護保険料 {ltc}）。',
      vNext: ' 2027年1月からは介護保険料率が0.9994%となり、月額 {total27} です。',
      vOther: ' 報酬外所得月額保険料 {other} が加算されます。',
      vEmp: ' 在職時の本人負担（3.595%）は月額 {emp} でした。',
      vEmpSame: ' 任意継続の月合計と実質同じです。',
      vEmpHigher: ' 任意継続の月合計が {diff} 高いです。',
      vEmpLower: ' 任意継続の月合計が {diff} 安いです。',
      good: '安い', bad: '高い',
      subYear: '2027年1月から · 7.19% + 0.9994%',
      vRegionCheaper: ' 初回の地域保険料 {region} と比べると、任意継続のほうが月額 {diff} 安いです。36か月の単純差は {diff36} です。',
      vRegionDearer: ' 初回の地域保険料 {region} と比べると、任意継続のほうが月額 {diff} 高いです。この金額なら地域加入のほうが有利かもしれません。36か月の単純差は {diff36} です。',
      vNoElig: ' ただし、退職前18か月間の健康保険の被保険者期間が通算1年（365日）に満たない場合は申請できません（施行規則第62条）。他の事業所の期間は合算できます。',
      vPast: ' 申請期限（{date}）を過ぎています。初回の地域保険料の納期限を確認してください。',
      vCap: ' 平均報酬月額が上限を超えるため、全額保険料は月額上限 {cap} となります。',
      vFloor: ' 平均報酬月額が低いため下限が適用され、全額保険料は {floor} となります。',
      rAvg: '平均報酬月額', rAvgF: '直近12か月（退職月を含む）の平均',
      rFull: '全額の報酬月額保険料', rFullF: '平均 × 7.19%',
      rAdj: '上限・下限の適用', rAdjF: '上限 9,183,480ウォン · 下限 20,160ウォン', rCap: '上限適用', rFloor: '下限適用', rNone: '範囲内',
      rDisc: '50%軽減', rDiscF: '× 50%（軽減告示第9条）',
      rHealth: '健康保険料', rHealthF: '全額 − 軽減（本人負担）',
      rLtc: '介護保険料（2026年）', rLtcF: '× 0.9448% ÷ 7.19%',
      rMonth: '月合計（2026年）', rMonthF: '健康保険料 + 介護保険料',
      rLtc27: '介護保険料（2027年）', rLtc27F: '× 0.9994% ÷ 7.19%',
      rMonth27: '月合計（2027年1月から）', rMonth27F: '健康保険料 + 介護保険料',
      rTotal36: '36か月の単純合計', rTotal36F: '月合計（2026年）× 36',
      rOther: '報酬外所得月額保険料（2026年）', rOtherF: '超過分 {excess} ÷ 12 × 評価率 {wr} × 7.19%',
      rGrand: '月の総納付額（2026年）', rGrandF: '月合計 + 所得月額保険料',
      cmpNote: '差額 = 地域保険料 − 任意継続。地域保険料のほうが高ければ任意継続が有利です。',
      cmpNoteNo: '初回の地域保険料を入れると差額を比較します。',
      cmpCheaper: '任意継続は月額 {diff} 安い · 36か月で {diff36} 節約',
      cmpDearer: '任意継続は月額 {diff} 高い · 36か月で {diff36} 多く負担',
      cEligK: '資格', cEligOk: '退職前18か月間に通算365日以上被保険者（施行規則第62条）',
      cEligNo: '退職前18か月間の被保険者期間が通算365日未満 — 申請資格がありません（施行規則第62条）',
      cDeadK: '申請期限', cDeadOk: '初回の地域保険料の納期限 {due} + 2か月 = {date}（法第110条第1項）',
      cDeadNone: '初回の地域保険料の納期限を入れると申請期限を計算します（法第110条第1項）',
      cDeadPast: '申請期限 {date} を過ぎています — 公団（1577-1000）に確認してください',
      cPeriodK: '資格維持', cPeriodOk: '{retire} 退職 → 翌日 {start} から起算して {end} まで36か月（施行令第77条）',
      cPayK: '初回保険料', cPayT: '申請後、初めて通知された保険料を納期限から2か月を過ぎた日までに納めないと資格が遡って喪失します（法第110条第2項ただし書）',
      cReempK: '再就職・家族', cReempT: '再就職して被保険者になるとその日で任意継続は終了し、期間中も被保険者と同様に家族を被扶養者に登録できます',
      cRateK: '料率の変更', cRateT: '2027年1月から介護保険料率が0.9448%から0.9994%（健康保険料の13.90%）に上がります。健康保険料率7.19%は据え置きです'
    }
  };
  var L = T[CODE] || T.ko;

  /* ---------- 유틸 ---------- */
  function $(id) { return document.getElementById(id); }
  function val(id) { var e = $(id); return e ? String(e.value || '') : ''; }
  function num(id) {
    var v = parseFloat(String(val(id)).replace(/,/g, ''));
    return isFinite(v) && v > 0 ? v : 0;
  }
  function comma(n) {
    var s = String(Math.round(n));
    return s.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  }
  function won(n) { return CODE === 'ko' ? comma(n) + '원' : '₩' + comma(n); }
  function fmt(s, o) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return o[k] === undefined ? m : o[k];
    });
  }
  function floor10(x) { return Math.floor(x / 10) * 10; }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function parseDate(s) {
    if (!s) return null;
    var p = String(s).split('-');
    if (p.length !== 3) return null;
    var y = parseInt(p[0], 10), m = parseInt(p[1], 10), d = parseInt(p[2], 10);
    if (!y || !m || !d) return null;
    var dt = new Date(y, m - 1, d);
    if (isNaN(dt.getTime())) return null;
    return dt;
  }
  function fmtDate(d) {
    if (!d) return '';
    return d.getFullYear() + '-' + pad2(d.getMonth() + 1) + '-' + pad2(d.getDate());
  }
  function addDays(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function addMonths(d, m) {
    var y = d.getFullYear(), mo = d.getMonth() + m, day = d.getDate();
    var last = new Date(y, mo + 1, 0).getDate();
    if (day > last) day = last;
    return new Date(y, mo, day);
  }
  function todayMidnight() {
    var n = new Date();
    return new Date(n.getFullYear(), n.getMonth(), n.getDate());
  }
  function daysBetween(a, b) {
    return Math.round((b.getTime() - a.getTime()) / 86400000);
  }

  /* ---------- 계산 (순수 함수 — QA용으로 window.HC.calc 로도 노출) ---------- */
  function calc(o) {
    o = o || {};
    var avg = Math.max(0, o.avg || 0);
    var full = floor10(avg * RATE_HEALTH);
    var fullAdj = full, capState = '';
    if (avg > 0) {
      if (full > CAP_FULL) { fullAdj = CAP_FULL; capState = 'cap'; }
      else if (full < FLOOR_FULL) { fullAdj = FLOOR_FULL; capState = 'floor'; }
    }
    var health = floor10(fullAdj * 0.5);
    if (avg > 0 && health < MIN_AFTER) health = MIN_AFTER;
    var discount = fullAdj - health;
    var ltc26 = floor10(health * RATE_LTC_2026 / RATE_HEALTH);
    var ltc27 = floor10(health * RATE_LTC_2027 / RATE_HEALTH);
    var month26 = health + ltc26;
    var month27 = health + ltc27;

    /* 보수 외 소득 — 연 2,000만 원 초과분에 소득평가율(사업·기타·이자·배당 100%, 연금·근로 50%, 분리과세 임대 장기 80%·단기 40%) */
    var biz = Math.max(0, o.biz || 0), fin = Math.max(0, o.fin || 0), pen = Math.max(0, o.pen || 0);
    var wage = Math.max(0, o.wage || 0), rent = Math.max(0, o.rent || 0);
    var rentRate = o.rentRate === 'short' ? 0.4 : 0.8;
    var finInc = (fin > TH_FIN) ? fin : 0;      /* 이자·배당 합계 1,000만 원 이하이면 합산 제외 */
    var rentAdj = rent * rentRate;
    var otherTotal = biz + finInc + pen + wage + rentAdj;
    var excess = Math.max(0, otherTotal - TH_OTHER);
    var weight = 0;
    if (otherTotal > 0) weight = (biz + finInc + rentAdj + 0.5 * (pen + wage)) / otherTotal;
    var otherMonthly = excess / 12 * weight;
    var otherHealth = floor10(Math.min(otherMonthly * RATE_HEALTH, CAP_OTHER));
    var otherLtc26 = floor10(otherHealth * RATE_LTC_2026 / RATE_HEALTH);
    var otherLtc27 = floor10(otherHealth * RATE_LTC_2027 / RATE_HEALTH);
    var other26 = otherHealth + otherLtc26;
    var other27 = otherHealth + otherLtc27;

    /* 날짜 */
    var retire = o.retire || null, due = o.due || null;
    var start = retire ? addDays(retire, 1) : null;
    var end = retire ? addMonths(retire, 36) : null;
    var deadline = due ? addMonths(due, 2) : null;
    var dday = deadline ? daysBetween(todayMidnight(), deadline) : null;

    return {
      avg: avg,
      full: full, fullAdj: fullAdj, capState: capState, discount: discount,
      health: health, ltc26: ltc26, ltc27: ltc27, month26: month26, month27: month27,
      total36: month26 * 36,
      otherTotal: otherTotal, excess: excess, weight: weight,
      otherMonthly: otherMonthly, otherHealth: otherHealth,
      otherLtc26: otherLtc26, otherLtc27: otherLtc27, other26: other26, other27: other27,
      total26: month26 + other26, total27: month27 + other27,
      empShare: floor10(avg * EMP_RATE),
      retire: retire, start: start, end: end, due: due, deadline: deadline, dday: dday
    };
  }

  /* ---------- 화면 ---------- */
  function setKpi(id, text, sub) {
    var b = $(id); if (b) b.textContent = text;
    var s = $(id + '-sub'); if (s) s.innerHTML = sub || '';
  }
  function setReq(id, state, value, desc) {
    var el = $(id); if (!el) return;
    el.className = 'hc-req' + (state ? ' is-' + state : '');
    var v = el.querySelector('.v'); if (v) v.textContent = value;
    var d = el.querySelector('.d'); if (d) d.innerHTML = desc || '';
  }
  function row(cells, cls) {
    return '<tr' + (cls ? ' class="' + cls + '"' : '') + '>' + cells + '</tr>';
  }

  function render() {
    var avg = num('hc-avg');
    var r = calc({
      avg: avg,
      biz: num('hc-other-biz'), fin: num('hc-other-fin'), pen: num('hc-other-pen'),
      wage: num('hc-other-wage'), rent: num('hc-other-rent'),
      rentRate: val('hc-rent-type') === 'short' ? 'short' : 'long',
      retire: parseDate(val('hc-retire')) || parseDate('2026-12-31'),
      due: parseDate(val('hc-due'))
    });
    var elig = $('hc-elig') ? $('hc-elig').checked : true;
    var region = num('hc-region');

    if (avg <= 0) {
      ['hc-k-total', 'hc-k-health', 'hc-k-ltc', 'hc-k-discount'].forEach(function (id) {
        setKpi(id, L.dash, '');
      });
      var vm0 = $('hc-verdict-msg'); if (vm0) vm0.textContent = L.vNeed;
      var vd0 = $('hc-verdict'); if (vd0) vd0.className = 'vw-verdict';
      return;
    }

    /* KPI */
    setKpi('hc-k-total', won(r.total26), r.other26 > 0 ? fmt(L.subNext, { v: won(r.total27) }) : fmt(L.subNext, { v: won(r.total27) }));
    setKpi('hc-k-health', won(r.health), fmt(L.subHealth, { full: won(r.fullAdj) }));
    setKpi('hc-k-ltc', won(r.ltc26), L.subLtc);
    setKpi('hc-k-discount', won(r.discount), fmt(L.subDiscount, { full: won(r.fullAdj) }));

    /* 요건·기간 카드 */
    setReq('hc-st-elig', elig ? 'pass' : 'fail', elig ? L.eligVOk : L.eligVFail, elig ? L.eligDOk : L.eligDFail);

    if (r.deadline) {
      var dd = r.dday >= 0 ? fmt(L.dlDday, { n: r.dday }) : L.dlPast;
      setReq('hc-st-deadline', r.dday >= 0 ? 'pass' : 'fail', fmt(L.dlV, { date: fmtDate(r.deadline) }),
        fmt(L.dlD, { due: fmtDate(r.due), dday: dd }));
    } else {
      setReq('hc-st-deadline', 'check', L.dlVNone, L.dlDNone);
    }

    if (r.end) {
      setReq('hc-st-period', 'pass', fmtDate(r.end), fmt(L.pdD, { retire: fmtDate(r.retire), start: fmtDate(r.start) }));
    } else {
      setReq('hc-st-period', 'check', L.pdVNone, L.pdDNone);
    }
    setReq('hc-st-year', 'pass', won(r.total27), L.subYear);

    /* 판정 */
    var parts = [];
    parts.push(fmt(L.vMain, { avg: won(r.avg), total: won(r.total26), health: won(r.health), ltc: won(r.ltc26) }));
    parts.push(fmt(L.vNext, { total27: won(r.total27) }));
    if (r.other26 > 0) parts.push(fmt(L.vOther, { other: won(r.other26) }));
    parts.push(fmt(L.vEmp, { emp: comma(r.empShare) }));
    var cmp = r.month26 - r.empShare;
    if (Math.abs(cmp) <= 100) parts.push(L.vEmpSame);
    else if (cmp > 0) parts.push(fmt(L.vEmpHigher, { diff: won(cmp) }));
    else parts.push(fmt(L.vEmpLower, { diff: won(-cmp) }));

    var vClass = 'vw-verdict';
    if (region > 0) {
      var diff = region - r.total26;
      if (diff >= 0) {
        parts.push(fmt(L.vRegionCheaper, { region: won(region), diff: won(diff), diff36: won(diff * 36) }));
        vClass = 'vw-verdict is-pass';
      } else {
        parts.push(fmt(L.vRegionDearer, { region: won(region), diff: won(-diff), diff36: won(-diff * 36) }));
        vClass = 'vw-verdict is-fail';
      }
    }
    if (!elig) { parts.push(L.vNoElig); vClass = 'vw-verdict is-fail'; }
    if (r.deadline && r.dday < 0) { parts.push(fmt(L.vPast, { date: fmtDate(r.deadline) })); vClass = 'vw-verdict is-fail'; }
    if (r.capState === 'cap') parts.push(fmt(L.vCap, { cap: won(CAP_FULL) }));
    if (r.capState === 'floor') parts.push(fmt(L.vFloor, { floor: won(FLOOR_FULL) }));

    var vd = $('hc-verdict'); if (vd) vd.className = vClass;
    var vm = $('hc-verdict-msg'); if (vm) vm.innerHTML = parts.join('');

    /* 지역보험료 비교 패널 */
    var panel = $('hc-region-panel');
    if (panel) {
      if (region > 0) {
        panel.hidden = false;
        var d = region - r.total26;
        var c = $('hc-cmp-cont'); if (c) c.textContent = won(r.total26);
        var c2 = $('hc-cmp-region'); if (c2) c2.textContent = won(region);
        var c3 = $('hc-cmp-diff'); if (c3) c3.textContent = (d >= 0 ? '' : '+') + won(Math.abs(d)) + ' ' + (d >= 0 ? L.good : L.bad);
        var c4 = $('hc-cmp-diff36'); if (c4) c4.textContent = won(Math.abs(d) * 36);
        var cn = $('hc-cmp-note'); if (cn) cn.textContent = L.cmpNote;
      } else {
        panel.hidden = true;
      }
    }

    /* 계산 내역 표 */
    var tb = $('hc-break');
    if (tb) {
      var rows = [];
      rows.push(row('<td>' + L.rAvg + '</td><td>' + L.rAvgF + '</td><td class="num">' + won(r.avg) + '</td>'));
      rows.push(row('<td>' + L.rFull + '</td><td>' + L.rFullF + '</td><td class="num">' + won(r.full) + '</td>'));
      var adjNote = r.capState === 'cap' ? L.rCap : (r.capState === 'floor' ? L.rFloor : L.rNone);
      rows.push(row('<td>' + L.rAdj + '</td><td>' + L.rAdjF + ' · ' + adjNote + '</td><td class="num">' + won(r.fullAdj) + '</td>'));
      rows.push(row('<td>' + L.rDisc + '</td><td>' + L.rDiscF + '</td><td class="num">−' + won(r.discount) + '</td>'));
      rows.push(row('<td><b>' + L.rHealth + '</b></td><td>' + L.rHealthF + '</td><td class="num"><b>' + won(r.health) + '</b></td>', 'is-now'));
      rows.push(row('<td>' + L.rLtc + '</td><td>' + L.rLtcF + '</td><td class="num">' + won(r.ltc26) + '</td>'));
      rows.push(row('<td><b>' + L.rMonth + '</b></td><td>' + L.rMonthF + '</td><td class="num"><b>' + won(r.month26) + '</b></td>', 'is-now'));
      rows.push(row('<td>' + L.rLtc27 + '</td><td>' + L.rLtc27F + '</td><td class="num">' + won(r.ltc27) + '</td>'));
      rows.push(row('<td>' + L.rMonth27 + '</td><td>' + L.rMonth27F + '</td><td class="num">' + won(r.month27) + '</td>'));
      rows.push(row('<td>' + L.rTotal36 + '</td><td>' + L.rTotal36F + '</td><td class="num">' + won(r.total36) + '</td>'));
      if (r.other26 > 0) {
        rows.push(row('<td>' + L.rOther + '</td><td>' + fmt(L.rOtherF, { excess: won(r.excess), wr: Math.round(r.weight * 100) + '%' }) + '</td><td class="num">' + won(r.other26) + '</td>'));
        rows.push(row('<td><b>' + L.rGrand + '</b></td><td>' + L.rGrandF + '</td><td class="num"><b>' + won(r.total26) + '</b></td>', 'is-now'));
      }
      tb.innerHTML = rows.join('');
    }

    /* 확인 목록 */
    var ul = $('hc-checks');
    if (ul) {
      var items = [];
      if (elig) items.push(['is-ok', '✓', L.cEligK, L.cEligOk]);
      else items.push(['is-no', '!', L.cEligK, L.cEligNo]);
      if (r.deadline) {
        if (r.dday >= 0) items.push(['is-ok', '✓', L.cDeadK, fmt(L.cDeadOk, { due: fmtDate(r.due), date: fmtDate(r.deadline) })]);
        else items.push(['is-no', '!', L.cDeadK, fmt(L.cDeadPast, { date: fmtDate(r.deadline) })]);
      } else {
        items.push(['is-note', '·', L.cDeadK, L.cDeadNone]);
      }
      if (r.end) items.push(['is-ok', '✓', L.cPeriodK, fmt(L.cPeriodOk, { retire: fmtDate(r.retire), start: fmtDate(r.start), end: fmtDate(r.end) })]);
      items.push(['is-note', '·', L.cPayK, L.cPayT]);
      items.push(['is-note', '·', L.cReempK, L.cReempT]);
      items.push(['is-note', '·', L.cRateK, L.cRateT]);
      ul.innerHTML = items.map(function (it) {
        return '<li class="' + it[0] + '"><span class="m">' + it[1] + '</span><span><b>' + it[2] + '</b> — ' + it[3] + '</span></li>';
      }).join('');
    }
  }

  /* 평균 보수월액별 표 */
  function renderTable() {
    var tb = $('hc-table-body');
    if (!tb) return;
    var rows = [];
    for (var i = 0; i < TABLE_AVGS.length; i++) {
      var a = TABLE_AVGS[i];
      var r = calc({ avg: a });
      rows.push(row(
        '<td>' + won(a) + '</td>' +
        '<td class="num">' + won(r.health) + '</td>' +
        '<td class="num">' + won(r.ltc26) + '</td>' +
        '<td class="num"><b>' + won(r.month26) + '</b></td>' +
        '<td class="num">' + won(r.total36) + '</td>' +
        '<td class="num">' + won(r.month27) + '</td>'
      ));
    }
    tb.innerHTML = rows.join('');
  }

  /* 역산 도우미 */
  function reverse() {
    var prem = num('hc-prem');
    var out = $('hc-rev-out');
    if (!prem) { if (out) out.textContent = L.revNeed; return; }
    var avg = Math.round(prem / EMP_RATE / 10) * 10;
    var el = $('hc-avg');
    if (el) el.value = avg;
    if (out) out.textContent = fmt(L.revOut, { v: won(avg) });
    render();
  }

  function init() {
    var ids = ['hc-avg', 'hc-retire', 'hc-due', 'hc-region', 'hc-elig', 'hc-rent-type',
      'hc-other-biz', 'hc-other-fin', 'hc-other-pen', 'hc-other-wage', 'hc-other-rent'];
    ids.forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', render);
      el.addEventListener('change', render);
    });
    var btn = $('hc-rev-btn');
    if (btn) btn.addEventListener('click', reverse);
    var prem = $('hc-prem');
    if (prem) prem.addEventListener('input', function () {
      var p = num('hc-prem');
      var out = $('hc-rev-out');
      if (!out) return;
      out.textContent = p ? fmt(L.revOut, { v: won(Math.round(p / EMP_RATE / 10) * 10) }) : L.revNeed;
    });
    renderTable();
    render();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  /* QA·테스트용 */
  if (typeof window !== 'undefined') {
    window.HC = { calc: calc, RATE_HEALTH: RATE_HEALTH, CAP_FULL: CAP_FULL, FLOOR_FULL: FLOOR_FULL, CAP_OTHER: CAP_OTHER };
  }
})();
