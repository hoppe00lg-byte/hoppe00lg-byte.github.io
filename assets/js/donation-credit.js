/* =========================================================
   INSIGHT BRIEF — 기부금 세액공제 계산기 (donation-credit)
   · 입력: 소득 기준(총급여/근로소득금액), 2026년 기부금 6종
           (특례·우리사주·일반 종교 외·일반 종교·정치자금·고향사랑),
           이월 기부금(2021~2022년·2024년·그 외), (선택) 남은 소득세
   · 출력: 종류별 한도·인정액·이월액, 세액공제액(15%/30% 등),
           지방소득세 포함 절감액, 이월로 넘어가는 금액
   · 근거: 소득세법 제59조의4 제4항·제8항·제9항, 제61조 제2항,
           시행령 제81조 제4항·제118조의7 (시행 2026.12.3)
           조세특례제한법 제58조·제76조·제88조의4 제13항
           국세청 연말정산 종합 안내, 서면-2026-소득-2221
   · 모든 계산은 브라우저 안에서만 합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 법정 기준값 (2026년 귀속) ---------- */
  var LAW = {
    threshold: 10000000,        /* 15%/30% 구간: 1,000만 원 */
    threshold24: 30000000,      /* 2024년 기부분 40% 구간: 3,000만 원 */
    rate15: 0.15, rate30: 0.30,
    rate20: 0.20, rate35: 0.35, rate40: 0.40,
    polLow: 100000, polLowFactor: 100 / 110,
    pol15: 0.15, pol25: 0.25, pol30m: 30000000,
    homCap: 20000000,           /* 고향사랑 연 2,000만 원 */
    hom40: 0.40, hom15: 0.15, hom30: 0.30,
    ourCap: 0.30,               /* 우리사주조합기부금 한도 30% */
    genCap: 0.30, relCap: 0.10, relExtra: 0.20,
    local: 0.10,                /* 지방소득세 10% */
    deadline: Date.UTC(2026, 11, 31),
    maxWorkDed: 20000000
  };

  function $(id) { return document.getElementById(id); }
  function num(id) {
    var el = $(id);
    if (!el) return 0;
    var v = parseFloat(String(el.value).replace(/[^0-9.]/g, ''));
    return isFinite(v) && v > 0 ? Math.floor(v) : 0;
  }
  function fmtNum(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function todayKst() {
    var now = new Date();
    var kst = new Date(now.getTime() + (9 * 60 + now.getTimezoneOffset()) * 60000);
    return Date.UTC(kst.getFullYear(), kst.getMonth(), kst.getDate());
  }
  function daysLeft() { return Math.round((LAW.deadline - todayKst()) / 86400000); }

  /* ---------- 근로소득공제 (소득세법 제47조) ---------- */
  function workDeduction(g) {
    var d;
    if (g <= 5000000) d = g * 0.70;
    else if (g <= 15000000) d = 3500000 + (g - 5000000) * 0.40;
    else if (g <= 45000000) d = 7500000 + (g - 15000000) * 0.15;
    else if (g <= 100000000) d = 12000000 + (g - 45000000) * 0.05;
    else d = 14750000 + (g - 100000000) * 0.02;
    return Math.min(LAW.maxWorkDed, Math.floor(d));
  }

  /* ---------- 공제율 적용 ---------- */
  function rate2(amount, r1, r2, th) {
    var a = Math.max(0, Math.floor(amount));
    var low = Math.min(a, th);
    var high = Math.max(0, a - th);
    return Math.floor(low * r1 + high * r2);
  }
  function rate2024(amount) {
    var a = Math.max(0, Math.floor(amount));
    var c1 = Math.min(a, LAW.threshold) * LAW.rate15;
    var c2 = Math.max(0, Math.min(a, LAW.threshold24) - LAW.threshold) * LAW.rate30;
    var c3 = Math.max(0, a - LAW.threshold24) * LAW.rate40;
    return Math.floor(c1 + c2 + c3);
  }
  function politicalCredit(d) {
    var low = Math.min(d, LAW.polLow) * LAW.polLowFactor;
    var mid = Math.max(0, Math.min(d, LAW.pol30m) - LAW.polLow) * LAW.pol15;
    var high = Math.max(0, d - LAW.pol30m) * LAW.pol25;
    return Math.floor(low + mid + high);
  }
  function hometownCredit(d, disaster) {
    var low = Math.min(d, LAW.polLow) * LAW.polLowFactor;
    var mid = Math.max(0, Math.min(d, 200000) - 100000) * LAW.hom40;
    var high = Math.max(0, d - 200000) * (disaster ? LAW.hom30 : LAW.hom15);
    return Math.floor(low + mid + high);
  }

  var T = {
    ko: {
      won: '{v}원', dash: '—',
      labelGross: '총급여액 (연, 비과세 제외 · 원)', labelNet: '근로소득금액 (원천징수영수증 · 원)',
      noteNet: '추정 근로소득금액 {net} (근로소득공제 {ded}) · 종교단체 기부가 없을 때 일반기부금 한도 {lim}',
      noteNetDirect: '직접 입력한 근로소득금액 {net} · 종교단체 기부가 없을 때 일반기부금 한도 {lim}',
      kCreditSub: '공제대상 {q} · {r}', kSaveSub: '소득세 공제액의 10% (지방소득세)',
      kEligibleSub: '낸 기부금 {d} 중', kCarrySub: '한도 초과분 · 특례·일반만 10년 이월',
      stLimitOk: '한도 내', stLimitCut: '한도 초과 {v}', stLimitD: '근로소득금액 {net}',
      stRateOk: '15% / 30%', stRateOkD: '1,000만 원까지 15%, 초과분 30%',
      stRateCarry: '이월 공제율', stRateCarryD: '2021~22년 20/35% · 2024년 15/30/40%',
      stRateNone: '–', stRateNoneD: '기부금 없음',
      stHomOn: '{v}', stHomOnD: '지방세 포함 {s} · 답례품 최대 {g}',
      stHomOff: '없음', stHomOffD: '20만 원이면 130,909원(지방세 포함 144,000원)',
      stHomCap: '2,000만 원 초과', stHomCapD: '연 2,000만 원까지만 인정',
      stTaxNoCap: '한도 없음', stTaxNoCapD: '낼 세금이 충분하다고 가정',
      stTaxOk: '모두 반영', stTaxOkD: '남은 소득세 {tax} 이내',
      stTaxCut: '{v} 잘림', stTaxCutD: '남은 소득세 {tax} 초과',
      stDday: 'D-{n}', stDdayToday: '오늘 마감', stDdayPass: '마감 지남', stDdayD: '2026년 12월 31일(목) 지급분까지',
      vZero: '낸 기부금이 없어 세액공제는 0원입니다. 총급여 5,000만 원에 일반기부금 100만 원이면 150,000원(지방세 포함 165,000원), 고향사랑 20만 원이면 130,909원(지방세 포함 144,000원)이 줄어듭니다. 2026년 12월 31일까지 지급분이 대상입니다.',
      vOk: '공제대상 기부금 {q} → 세액공제 <b>{c}</b>, 지방소득세 포함 <b>{s}</b>이 줄어듭니다. 2026년 기부금 몫 {c26}, 이월분 몫 {ccar}입니다.',
      vTaxCut: '남은 소득세 {tax}에 막혀 실제 반영은 <b>{c}</b>(지방세 포함 {s})이고 <b>{cut}</b>은 잘립니다. 잘린 금액에 특례·일반기부금이 있으면 10년 이월공제됩니다(제61조 제2항).',
      vTaxZero: '남은 소득세가 0원이라 지금은 돌아오는 세금이 없습니다. 특례·일반기부금은 10년 이월되지만 정치자금·고향사랑기부금은 이월되지 않고 그해에 사라집니다.',
      vCarry: ' 한도 초과 <b>{v}</b>은 다음 해부터 10년 이월공제됩니다.',
      vHom: ' 고향사랑기부금 {h}은 10만 원까지 100/110, 10만~20만 원 40%, 초과분 15%{d}가 적용돼 <b>{c}</b>(지방세 포함 {s})입니다.',
      vHomDis: '(특별재난지역 30%)',
      cLimitOk: '<b>한도 안</b> — 특례·우리사주·일반기부금이 올해 한도 안에 들어왔습니다.',
      cLimitCut: '<b>한도 초과 {v}</b> — 특례·일반기부금은 다음 해부터 10년 이월공제됩니다(제61조 제2항).',
      cRate15: '<b>15% 구간</b> — 1,000만 원까지 15%, 초과분 30%(지방세 포함 16.5%·33%).',
      cRateCarry: '<b>이월 공제율</b> — 2021~2022년 기부분 20%/35%, 2024년 기부분은 3,000만 원 초과분 40%.',
      cNoReligion: '<b>종교단체 기부 없음</b> — 일반기부금 한도는 기준소득금액의 30%인 {lim}입니다.',
      cHasReligion: '<b>종교단체 기부 있음</b> — 한도 = 기준×10% + min(기준×20%, 종교 외 기부금 {other}) = {lim}.',
      cTaxCut: '<b>남은 소득세 부족</b> — {cut}이 잘립니다. 특례·일반기부금은 이월되지만 정치자금·고향사랑은 사라집니다.',
      cTaxOk: '<b>남은 소득세 {tax}</b> — 세액공제 {c}이 모두 반영됩니다.',
      cTaxUnknown: '<b>남은 소득세 미입력</b> — 0으로 두면 낼 세금이 충분한 것으로 가정합니다. 홈택스 미리보기로 확인하세요.',
      cHomOk: '<b>고향사랑 {h}</b> — 10만 원까지 100/110, 10만~20만 원 40%, 20만 원 초과분 15%{d}. 답례품은 최대 {g}(30%).',
      cHomCap: '<b>고향사랑 2,000만 원 초과</b> — 연 2,000만 원까지만 인정되고 초과분은 이월되지 않습니다.',
      cHomZero: '<b>고향사랑기부금</b> — 20만 원을 내면 144,000원(지방세 포함) + 답례품 최대 6만 원. 12월 31일 접수분까지 2026년 귀속입니다.',
      cDday: '<b>12월 31일(목) 마감</b> — 오늘 D-{n}. 간소화 서비스는 2027년 1월에 열립니다.',
      cDdayToday: '<b>12월 31일(목) 마감</b> — 오늘이 마감일입니다. 고향사랑e음·계좌이체 접수 마감 시각을 확인하세요.',
      cDdayPass: '<b>12월 31일 마감</b> — 2026년 귀속 기한이 지났습니다. 지금 낸 기부금은 2027년 귀속으로 계산됩니다.',
      cStd: '<b>표준세액공제 13만 원</b> — 기부금 세액공제를 신청하면 표준세액공제는 받지 못합니다(제59조의4 제9항).',
      cCarry2016: '<b>2016년 이월분이 있으면 지금이 마지막</b> — 2016년 기부분은 2026년 귀속까지가 이월 가능 기간입니다.',
      cDis: '<b>특별재난지역 우대</b> — 고향사랑 20만 원 초과분에 15% 대신 30%를 적용했습니다.',
      rPolitical: '정치자금기부금', rHometown: '고향사랑기부금', rSpecial: '특례기부금', rOurstock: '우리사주조합기부금',
      rGeneral: '일반기부금 — 종교단체 외', rReligion: '일반기부금 — 종교단체',
      rPool2026: '2026년 기부금 세액공제 (15% / 30%)', rPool21: '이월 2021~2022년 세액공제 (20% / 35%)',
      rPool24: '이월 2024년 세액공제 (15% / 30% / 40%)', rPoolOther: '이월 그 외 세액공제 (15% / 30%)',
      rTotal: '소득세 공제 합계', rCap: '남은 소득세 한도 반영', rLocal: '지방소득세 (10%)',
      rSave: '절감 세액 합계', rCarryNext: '내년으로 이월 (특례·일반)',
      nHang: '근로소득금액 한도', nCarryNo: '이월 불가', nCarryYes: '한도 초과 {v} 이월',
      nPool: '1,000만 원까지 15% · 초과분 30%', nPool21: '1,000만 원까지 20% · 초과분 35%',
      nPool24: '1,000만 원까지 15% · 1,000~3,000만 원 30% · 초과 40%', nPoolOther: '1,000만 원까지 15% · 초과분 30%',
      nTaxCapCut: '남은 소득세 {tax} — {cut} 잘림', nTaxCapOk: '남은 소득세 {tax} 이내',
      nTaxNoCap: '남은 소득세 미입력 — 한도 없이 계산', nLocal: '소득세 공제액의 10%',
      nSave: '소득세 공제 + 지방소득세', nCarryNext: '한도 초과분 · 10년 이월', nNone: '인정 금액 없음',
      nSum: '합산 공제율 적용', nCredit: '세액공제 {c}', nPoolNote: '이월분·올해분 합산',
      nPolitCap: '한도 초과분은 이월 불가', nRelLimit: '종교단체 한도식 적용',
      nOk: '확인', nNo: '주의', nNote: '참고', pct: '{v}%'
    },
    en: {
      won: '₩{v}', dash: '—',
      labelGross: 'Gross salary (annual, excl. non-taxable · KRW)', labelNet: 'Earned income (from withholding receipt · KRW)',
      noteNet: 'Estimated earned income {net} (employee deduction {ded}) · general donation limit {lim} with no religious giving',
      noteNetDirect: 'Earned income entered {net} · general donation limit {lim} with no religious giving',
      kCreditSub: 'Qualifying {q} · {r}', kSaveSub: '10% local income tax on the income tax credit',
      kEligibleSub: 'of {d} donated', kCarrySub: 'Over-the-cap amount · special & general only, 10 years',
      stLimitOk: 'Within cap', stLimitCut: 'Over cap {v}', stLimitD: 'Earned income {net}',
      stRateOk: '15% / 30%', stRateOkD: '15% up to ₩10m, 30% above',
      stRateCarry: 'Carryover rate', stRateCarryD: '2021–22: 20/35% · 2024: 15/30/40%',
      stRateNone: '–', stRateNoneD: 'No donation entered',
      stHomOn: '{v}', stHomOnD: 'incl. local tax {s} · gift up to {g}',
      stHomOff: 'None', stHomOffD: '₩200k gives a ₩130,909 credit (₩144,000 incl. local)',
      stHomCap: 'Over ₩20m', stHomCapD: 'Only ₩20m a year is recognized',
      stTaxNoCap: 'No cap', stTaxNoCapD: 'Assumes enough tax to offset',
      stTaxOk: 'Fully applied', stTaxOkD: 'Within remaining tax {tax}',
      stTaxCut: '{v} cut', stTaxCutD: 'Above remaining tax {tax}',
      stDday: 'D-{n}', stDdayToday: 'Due today', stDdayPass: 'Past deadline', stDdayD: 'Donations paid by Thu, Dec 31, 2026',
      vZero: 'No donation entered, so the credit is ₩0. With ₩50m gross salary, a ₩1m general donation saves ₩150,000 (₩165,000 incl. local tax) and a ₩200,000 Hometown Love donation saves ₩130,909 (₩144,000 incl. local tax). Only donations paid by December 31, 2026 count.',
      vOk: 'Qualifying donations {q} → income tax credit <b>{c}</b>, or <b>{s}</b> with local income tax. Of this, {c26} is for 2026 donations and {ccar} for carried-over donations.',
      vTaxCut: 'Capped by the remaining tax of {tax}: the applied credit is <b>{c}</b> ({s} incl. local tax) and <b>{cut}</b> is cut. Special and general donations in the cut part carry forward for 10 years (Art. 61(2)).',
      vTaxZero: 'Remaining tax is ₩0, so nothing is saved this year. Special and general donations carry forward for 10 years, but political funds and Hometown Love donations do not and expire this year.',
      vCarry: ' The <b>{v}</b> over the cap carries forward for up to 10 years.',
      vHom: ' The Hometown Love donation of {h} gives 100/110 up to ₩100k, 40% from ₩100k–200k and 15%{d} above, a credit of <b>{c}</b> ({s} incl. local tax).',
      vHomDis: ' (30% for special disaster areas)',
      cLimitOk: '<b>Within the cap</b> — special, employee-stock and general donations fit this year\'s limit.',
      cLimitCut: '<b>Over the cap by {v}</b> — special and general donations carry forward for 10 years (Art. 61(2)).',
      cRate15: '<b>15% band</b> — 15% up to ₩10m, 30% above (16.5%·33% incl. local tax).',
      cRateCarry: '<b>Carryover rates</b> — 2021–2022 gifts 20%/35%, 2024 gifts 40% above ₩30m.',
      cNoReligion: '<b>No religious giving</b> — the general donation limit is 30% of base income, {lim}.',
      cHasReligion: '<b>Religious giving present</b> — limit = base×10% + min(base×20%, non-religious {other}) = {lim}.',
      cTaxCut: '<b>Not enough remaining tax</b> — {cut} is cut. Special and general donations carry forward, political and Hometown Love donations expire.',
      cTaxOk: '<b>Remaining tax {tax}</b> — the credit of {c} is fully applied.',
      cTaxUnknown: '<b>Remaining tax not entered</b> — ₩0 assumes enough tax to offset. Check with the Hometax preview.',
      cHomOk: '<b>Hometown Love {h}</b> — 100/110 to ₩100k, 40% from ₩100k–200k, 15% above ₩200k{d}. Gift up to {g} (30%).',
      cHomCap: '<b>Hometown Love over ₩20m</b> — only ₩20m a year is recognized and the excess does not carry forward.',
      cHomZero: '<b>Hometown Love donation</b> — ₩200,000 gives a ₩144,000 credit (incl. local tax) plus a gift worth up to ₩60,000. Paid by Dec 31 counts for 2026.',
      cDday: '<b>December 31 (Thu) deadline</b> — D-{n} today. The simplified receipt service opens in January 2027.',
      cDdayToday: '<b>December 31 (Thu) deadline</b> — today is the last day. Check the cut-off time for Hometown Love and bank transfers.',
      cDdayPass: '<b>December 31 deadline passed</b> — the 2026 tax year has closed. Donations made now count for 2027.',
      cStd: '<b>Standard tax credit ₩130,000</b> — claiming the donation credit forfeits the standard credit (Art. 59-4(9)).',
      cCarry2016: '<b>2016 carryover expires now</b> — 2016 donations can only be carried into the 2026 tax year.',
      cDis: '<b>Special disaster area</b> — 30% instead of 15% applied to the Hometown Love amount over ₩200,000.',
      rPolitical: 'Political fund donation', rHometown: 'Hometown Love donation', rSpecial: 'Special donation', rOurstock: 'Employee stock association donation',
      rGeneral: 'General donation — non-religious', rReligion: 'General donation — religious body',
      rPool2026: '2026 donation credit (15% / 30%)', rPool21: 'Carryover 2021–2022 credit (20% / 35%)',
      rPool24: 'Carryover 2024 credit (15% / 30% / 40%)', rPoolOther: 'Carryover other years credit (15% / 30%)',
      rTotal: 'Total income tax credit', rCap: 'After remaining-tax cap', rLocal: 'Local income tax (10%)',
      rSave: 'Total saving', rCarryNext: 'Carry forward to next year (special·general)',
      nHang: 'Earned income limit', nCarryNo: 'No carryover', nCarryYes: '{v} over cap carried forward',
      nPool: '15% up to ₩10m · 30% above', nPool21: '20% up to ₩10m · 35% above',
      nPool24: '15% to ₩10m · 30% ₩10–30m · 40% above ₩30m', nPoolOther: '15% up to ₩10m · 30% above',
      nTaxCapCut: 'Remaining tax {tax} — {cut} cut', nTaxCapOk: 'Within remaining tax {tax}',
      nTaxNoCap: 'Remaining tax not entered — no cap applied', nLocal: '10% of the income tax credit',
      nSave: 'Income tax credit + local income tax', nCarryNext: 'Over the cap · carries forward 10 years', nNone: 'Not recognized',
      nSum: 'Combined rate applied', nCredit: 'Credit {c}', nPoolNote: 'Carryover + current year',
      nPolitCap: 'Excess does not carry over', nRelLimit: 'Religious limit formula applied',
      nOk: 'OK', nNo: 'Check', nNote: 'Note', pct: '{v}%'
    },
    zh: {
      won: '₩{v}', dash: '—',
      labelGross: '总年薪（年，不含非课税 · 韩元）', labelNet: '劳动所得金额（源泉扣缴凭证 · 韩元）',
      noteNet: '推算劳动所得 {net}（劳动所得扣除 {ded}）· 无宗教团体捐赠时一般捐赠限额 {lim}',
      noteNetDirect: '输入的劳动所得 {net} · 无宗教团体捐赠时一般捐赠限额 {lim}',
      kCreditSub: '扣除对象 {q} · {r}', kSaveSub: '所得税扣除额的10%（地方所得税）',
      kEligibleSub: '所捐 {d} 中', kCarrySub: '超过限额部分 · 仅特例·一般可结转10年',
      stLimitOk: '限额内', stLimitCut: '超限 {v}', stLimitD: '劳动所得 {net}',
      stRateOk: '15% / 30%', stRateOkD: '1,000万韩元以下15%，超过30%',
      stRateCarry: '结转扣除率', stRateCarryD: '2021~22年 20/35% · 2024年 15/30/40%',
      stRateNone: '–', stRateNoneD: '无捐赠',
      stHomOn: '{v}', stHomOnD: '含地方税 {s} · 回礼最多 {g}',
      stHomOff: '无', stHomOffD: '捐20万韩元可得130,909韩元（含地方税144,000韩元）',
      stHomCap: '超过2,000万韩元', stHomCapD: '每年仅认可2,000万韩元',
      stTaxNoCap: '无上限', stTaxNoCapD: '假设有足够税额可抵',
      stTaxOk: '全部适用', stTaxOkD: '在剩余所得税 {tax} 以内',
      stTaxCut: '{v} 被截断', stTaxCutD: '超过剩余所得税 {tax}',
      stDday: 'D-{n}', stDdayToday: '今日截止', stDdayPass: '已过截止日', stDdayD: '截至2026年12月31日（周四）支付',
      vZero: '尚未输入捐赠，税额扣除为0韩元。总年薪5,000万韩元时，一般捐赠100万韩元可节省150,000韩元（含地方税165,000韩元），故乡爱心捐赠20万韩元可节省130,909韩元（含地方税144,000韩元）。仅2026年12月31日前支付的部分适用。',
      vOk: '扣除对象捐赠 {q} → 所得税扣除 <b>{c}</b>，含地方所得税共节省 <b>{s}</b>。其中2026年捐赠部分 {c26}，结转部分 {ccar}。',
      vTaxCut: '受剩余所得税 {tax} 限制，实际适用 <b>{c}</b>（含地方税 {s}），<b>{cut}</b> 被截断。被截断部分中的特例·一般捐赠可结转10年（第61条第2款）。',
      vTaxZero: '剩余所得税为0，今年无可退税额。特例·一般捐赠可结转10年，但政治资金·故乡爱心捐赠不能结转，当年失效。',
      vCarry: ' 超过限额的 <b>{v}</b> 可从下一年起10年内结转扣除。',
      vHom: ' 故乡爱心捐赠 {h}：10万韩元以下100/110，10万~20万韩元40%，超过部分15%{d}，扣除 <b>{c}</b>（含地方税 {s}）。',
      vHomDis: '（特别灾难地区30%）',
      cLimitOk: '<b>限额内</b> — 特例·员工持股·一般捐赠均在今年的限额内。',
      cLimitCut: '<b>超限 {v}</b> — 特例·一般捐赠可从下一年起10年内结转扣除（第61条第2款）。',
      cRate15: '<b>15%区间</b> — 1,000万韩元以下15%，超过部分30%（含地方税16.5%·33%）。',
      cRateCarry: '<b>结转扣除率</b> — 2021~2022年捐赠20%/35%，2024年捐赠超过3,000万韩元部分40%。',
      cNoReligion: '<b>无宗教团体捐赠</b> — 一般捐赠限额为基准所得的30%，即 {lim}。',
      cHasReligion: '<b>有宗教团体捐赠</b> — 限额 = 基准×10% + min(基准×20%, 非宗教捐赠 {other}) = {lim}。',
      cTaxCut: '<b>剩余所得税不足</b> — {cut} 被截断。特例·一般捐赠可结转，政治资金·故乡爱心捐赠失效。',
      cTaxOk: '<b>剩余所得税 {tax}</b> — 税额扣除 {c} 全部适用。',
      cTaxUnknown: '<b>未输入剩余所得税</b> — 输入0时假设有足够税额可抵。请在Hometax预览中确认。',
      cHomOk: '<b>故乡爱心 {h}</b> — 10万韩元以下100/110，10万~20万韩元40%，20万韩元以上15%{d}。回礼最多 {g}（30%）。',
      cHomCap: '<b>故乡爱心超过2,000万韩元</b> — 每年仅认可2,000万韩元，超额部分不能结转。',
      cHomZero: '<b>故乡爱心捐赠</b> — 捐20万韩元可得144,000韩元扣除（含地方税）+回礼最多6万韩元。12月31日前受理计入2026年。',
      cDday: '<b>12月31日（周四）截止</b> — 今天D-{n}。简易扣除服务将于2027年1月开放。',
      cDdayToday: '<b>12月31日（周四）截止</b> — 今天为截止日。请确认故乡爱心e음·转账受理截止时间。',
      cDdayPass: '<b>12月31日截止</b> — 2026年归属期已过。现在捐赠计入2027年。',
      cStd: '<b>标准税额扣除13万韩元</b> — 申请捐赠税额扣除后不能再享受标准税额扣除（第59条之4第9款）。',
      cCarry2016: '<b>2016年结转分今年是最后一年</b> — 2016年捐赠只能结转到2026年归属期。',
      cDis: '<b>特别灾难地区优待</b> — 故乡爱心捐赠超过20万韩元部分适用30%而非15%。',
      rPolitical: '政治资金捐赠', rHometown: '故乡爱心捐赠', rSpecial: '特例捐赠', rOurstock: '员工持股组合捐赠',
      rGeneral: '一般捐赠 — 非宗教团体', rReligion: '一般捐赠 — 宗教团体',
      rPool2026: '2026年捐赠税额扣除（15% / 30%）', rPool21: '结转2021~2022年税额扣除（20% / 35%）',
      rPool24: '结转2024年税额扣除（15% / 30% / 40%）', rPoolOther: '结转其他年度税额扣除（15% / 30%）',
      rTotal: '所得税扣除合计', rCap: '剩余所得税限额适用', rLocal: '地方所得税（10%）',
      rSave: '节省税额合计', rCarryNext: '结转至下一年（特例·一般）',
      nHang: '劳动所得限额', nCarryNo: '不可结转', nCarryYes: '超限 {v} 结转',
      nPool: '1,000万韩元以下15% · 超过30%', nPool21: '1,000万韩元以下20% · 超过35%',
      nPool24: '1,000万以下15% · 1,000~3,000万30% · 超过40%', nPoolOther: '1,000万韩元以下15% · 超过30%',
      nTaxCapCut: '剩余所得税 {tax} — {cut} 被截断', nTaxCapOk: '在剩余所得税 {tax} 以内',
      nTaxNoCap: '未输入剩余所得税 — 不限额计算', nLocal: '所得税扣除额的10%',
      nSave: '所得税扣除 + 地方所得税', nCarryNext: '超过限额部分 · 结转10年', nNone: '无认可金额',
      nSum: '适用合算扣除率', nCredit: '税额扣除 {c}', nPoolNote: '结转分+当年分合算',
      nPolitCap: '超出限额部分不可结转', nRelLimit: '适用宗教团体限额算式',
      nOk: '确认', nNo: '注意', nNote: '参考', pct: '{v}%'
    },
    ja: {
      won: '₩{v}', dash: '—',
      labelGross: '総給与（年、非課税を除く · ウォン）', labelNet: '勤労所得金額（源泉徴収票 · ウォン）',
      noteNet: '推定勤労所得 {net}（勤労所得控除 {ded}）· 宗教団体への寄付がない場合の一般寄付限度 {lim}',
      noteNetDirect: '入力した勤労所得 {net} · 宗教団体への寄付がない場合の一般寄付限度 {lim}',
      kCreditSub: '控除対象 {q} · {r}', kSaveSub: '所得税控除額の10%（地方所得税）',
      kEligibleSub: '寄付 {d} のうち', kCarrySub: '限度超過分 · 特例・一般のみ10年繰越',
      stLimitOk: '限度内', stLimitCut: '限度超過 {v}', stLimitD: '勤労所得 {net}',
      stRateOk: '15% / 30%', stRateOkD: '1,000万ウォンまで15%、超過分30%',
      stRateCarry: '繰越控除率', stRateCarryD: '2021~22年 20/35% · 2024年 15/30/40%',
      stRateNone: '–', stRateNoneD: '寄付なし',
      stHomOn: '{v}', stHomOnD: '地方税込み {s} · 返礼品最大 {g}',
      stHomOff: 'なし', stHomOffD: '20万ウォンで130,909ウォン（地方税込み144,000ウォン）',
      stHomCap: '2,000万ウォン超過', stHomCapD: '年2,000万ウォンまで認定',
      stTaxNoCap: '限度なし', stTaxNoCapD: '納める税が十分と仮定',
      stTaxOk: '全額反映', stTaxOkD: '残余所得税 {tax} 以内',
      stTaxCut: '{v} 切捨て', stTaxCutD: '残余所得税 {tax} 超過',
      stDday: 'D-{n}', stDdayToday: '本日締切', stDdayPass: '締切経過', stDdayD: '2026年12月31日（木）支払分まで',
      vZero: '寄付がないため税額控除は0ウォンです。総給与5,000万ウォンで一般寄付100万ウォンなら150,000ウォン（地方税込み165,000ウォン）、故郷愛寄付20万ウォンなら130,909ウォン（地方税込み144,000ウォン）が減ります。2026年12月31日までの支払分が対象です。',
      vOk: '控除対象寄付 {q} → 所得税控除 <b>{c}</b>、地方所得税込み <b>{s}</b> が減ります。うち2026年寄付分 {c26}、繰越分 {ccar} です。',
      vTaxCut: '残余所得税 {tax} に制限され、実際の反映は <b>{c}</b>（地方税込み {s}）、<b>{cut}</b> は切捨てです。切捨て分の特例・一般寄付は10年繰越控除されます（第61条第2項）。',
      vTaxZero: '残余所得税が0のため、今年戻る税はありません。特例・一般寄付は10年繰越されますが、政治資金・故郷愛寄付は繰越されずその年に消えます。',
      vCarry: ' 限度超過 <b>{v}</b> は翌年から10年繰越控除されます。',
      vHom: ' 故郷愛寄付 {h} は10万ウォンまで100/110、10万~20万ウォン40%、超過分15%{d}が適用され <b>{c}</b>（地方税込み {s}）です。',
      vHomDis: '（特別災害地域30%）',
      cLimitOk: '<b>限度内</b> — 特例・従業員持株・一般寄付が今年の限度内に収まりました。',
      cLimitCut: '<b>限度超過 {v}</b> — 特例・一般寄付は翌年から10年繰越控除されます（第61条第2項）。',
      cRate15: '<b>15%区間</b> — 1,000万ウォンまで15%、超過分30%（地方税込み16.5%・33%）。',
      cRateCarry: '<b>繰越控除率</b> — 2021~2022年寄付分20%/35%、2024年寄付分は3,000万ウォン超過分40%。',
      cNoReligion: '<b>宗教団体寄付なし</b> — 一般寄付限度は基準所得の30%で {lim} です。',
      cHasReligion: '<b>宗教団体寄付あり</b> — 限度 = 基準×10% + min(基準×20%, 宗教以外の寄付 {other}) = {lim}。',
      cTaxCut: '<b>残余所得税不足</b> — {cut} が切捨てです。特例・一般寄付は繰越されますが、政治資金・故郷愛寄付は消えます。',
      cTaxOk: '<b>残余所得税 {tax}</b> — 税額控除 {c} が全て反映されます。',
      cTaxUnknown: '<b>残余所得税未入力</b> — 0なら納める税が十分と仮定します。Hometaxプレビューで確認してください。',
      cHomOk: '<b>故郷愛 {h}</b> — 10万ウォンまで100/110、10万~20万ウォン40%、20万ウォン超過分15%{d}。返礼品は最大 {g}（30%）。',
      cHomCap: '<b>故郷愛2,000万ウォン超過</b> — 年2,000万ウォンまでしか認定されず、超過分は繰越されません。',
      cHomZero: '<b>故郷愛寄付</b> — 20万ウォンで144,000ウォン（地方税込み）+返礼品最大6万ウォン。12月31日受付分まで2026年帰属です。',
      cDday: '<b>12月31日（木）締切</b> — 今日D-{n}。簡易控除サービスは2027年1月に開きます。',
      cDdayToday: '<b>12月31日（木）締切</b> — 今日が締切日です。故郷愛e음・振込の受付締切時刻を確認してください。',
      cDdayPass: '<b>12月31日締切</b> — 2026年帰属期限を過ぎました。今の寄付は2027年帰属です。',
      cStd: '<b>標準税額控除13万ウォン</b> — 寄付金税額控除を申請すると標準税額控除は受けられません（第59条の4第9項）。',
      cCarry2016: '<b>2016年繰越分があると今が最後</b> — 2016年寄付分は2026年帰属までが繰越可能期間です。',
      cDis: '<b>特別災害地域優遇</b> — 故郷愛20万ウォン超過分に15%ではなく30%を適用しました。',
      rPolitical: '政治資金寄付', rHometown: '故郷愛寄付', rSpecial: '特例寄付', rOurstock: '従業員持株組合寄付',
      rGeneral: '一般寄付 — 宗教団体以外', rReligion: '一般寄付 — 宗教団体',
      rPool2026: '2026年寄付の税額控除（15% / 30%）', rPool21: '繰越2021~2022年の税額控除（20% / 35%）',
      rPool24: '繰越2024年の税額控除（15% / 30% / 40%）', rPoolOther: '繰越その他の税額控除（15% / 30%）',
      rTotal: '所得税控除合計', rCap: '残余所得税限度の反映', rLocal: '地方所得税（10%）',
      rSave: '節税額合計', rCarryNext: '翌年への繰越（特例・一般）',
      nHang: '勤労所得限度', nCarryNo: '繰越不可', nCarryYes: '限度超過 {v} 繰越',
      nPool: '1,000万ウォンまで15% · 超過分30%', nPool21: '1,000万ウォンまで20% · 超過分35%',
      nPool24: '1,000万まで15% · 1,000~3,000万30% · 超過40%', nPoolOther: '1,000万ウォンまで15% · 超過分30%',
      nTaxCapCut: '残余所得税 {tax} — {cut} 切捨て', nTaxCapOk: '残余所得税 {tax} 以内',
      nTaxNoCap: '残余所得税未入力 — 限度なしで計算', nLocal: '所得税控除額の10%',
      nSave: '所得税控除 + 地方所得税', nCarryNext: '限度超過分 · 10年繰越', nNone: '認定額なし',
      nSum: '合算控除率を適用', nCredit: '税額控除 {c}', nPoolNote: '繰越分+今年分合算',
      nPolitCap: '限度超過分は繰越不可', nRelLimit: '宗教団体限度式を適用',
      nOk: '確認', nNo: '注意', nNote: '参考', pct: '{v}%'
    }
  };

  var L = T[CODE] || T.ko;

  function tpl(s, o) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return o && o[k] !== undefined ? o[k] : m;
    });
  }
  function fmtWon(n) { return tpl(L.won, { v: fmtNum(n) }); }
  function fmtPct(n) { return tpl(L.pct, { v: n }); }
  function pctOf(part, total) { return total > 0 ? Math.round((part / total) * 1000) / 10 : 0; }

  function calc() {
    var basisEl = $('dc-basis');
    var basis = basisEl ? basisEl.value : 'gross';
    var incomeIn = num('dc-income');
    var workDed = 0, netIncome = 0;
    if (basis === 'net') { netIncome = incomeIn; }
    else { workDed = workDeduction(incomeIn); netIncome = Math.max(0, incomeIn - workDed); }

    /* 2026년 기부금 */
    var special = num('dc-special');
    var ourstock = num('dc-ourstock');
    var general = num('dc-general');
    var religion = num('dc-religion');
    var political = num('dc-political');
    var hometown = num('dc-hometown');
    var disaster = $('dc-disaster') && $('dc-disaster').checked;

    /* 이월 기부금 */
    var c21Sp = num('dc-c21-special'), c21Ge = num('dc-c21-general'), c21Re = num('dc-c21-religion');
    var c24Sp = num('dc-c24-special'), c24Ge = num('dc-c24-general'), c24Re = num('dc-c24-religion');
    var coSp = num('dc-co-special'), coGe = num('dc-co-general'), coRe = num('dc-co-religion');

    var totalPaid = special + ourstock + general + religion + political + hometown +
      c21Sp + c21Ge + c21Re + c24Sp + c24Ge + c24Re + coSp + coGe + coRe;

    /* ① 정치자금 */
    var polElig = Math.min(political, netIncome);
    var polCredit = politicalCredit(polElig);
    var baseAfterPol = Math.max(0, netIncome - polElig);

    /* ② 고향사랑 */
    var homCapAmt = Math.min(hometown, LAW.homCap);
    var homElig = Math.min(homCapAmt, baseAfterPol);
    var homCredit = hometownCredit(homElig, disaster);
    var homLocal = Math.round(homCredit * LAW.local);
    var homGift = Math.floor(homElig * 0.30);
    var baseAfterHom = Math.max(0, baseAfterPol - homElig);

    /* ③ 특례 (이월 + 당해), 이월 먼저 */
    var specCarry = coSp + c21Sp + c24Sp;
    var specTotal = specCarry + special;
    var specLimit = baseAfterHom;
    var specEligTotal = Math.min(specTotal, specLimit);
    var specLeft = specEligTotal;
    var coSpE = Math.min(coSp, specLeft); specLeft -= coSpE;
    var c21SpE = Math.min(c21Sp, specLeft); specLeft -= c21SpE;
    var c24SpE = Math.min(c24Sp, specLeft); specLeft -= c24SpE;
    var sp26E = Math.min(special, specLeft); specLeft -= sp26E;

    /* ④ 우리사주 */
    var oursLimit = Math.floor(Math.max(0, baseAfterHom - specEligTotal) * LAW.ourCap);
    var oursElig = Math.min(ourstock, oursLimit);
    var baseForGen = Math.max(0, baseAfterHom - specEligTotal - oursElig);

    /* ⑤ 일반 (종교 외 + 종교) */
    var geCarry = coGe + c21Ge + c24Ge;
    var reCarry = coRe + c21Re + c24Re;
    var genOtherTotal = general + geCarry;
    var genRelTotal = religion + reCarry;
    var hasReligion = genRelTotal > 0;
    var genLimit = hasReligion
      ? Math.floor(baseForGen * LAW.relCap + Math.min(baseForGen * LAW.relExtra, genOtherTotal))
      : Math.floor(baseForGen * LAW.genCap);
    var genTotal = genOtherTotal + genRelTotal;
    var genEligTotal = Math.min(genTotal, genLimit);
    var genLeft = genEligTotal;
    /* 순서: 이월 종교 외 → 당해 종교 외 → 이월 종교 → 당해 종교 */
    var coGeE = Math.min(coGe, genLeft); genLeft -= coGeE;
    var c21GeE = Math.min(c21Ge, genLeft); genLeft -= c21GeE;
    var c24GeE = Math.min(c24Ge, genLeft); genLeft -= c24GeE;
    var ge26E = Math.min(general, genLeft); genLeft -= ge26E;
    var coReE = Math.min(coRe, genLeft); genLeft -= coReE;
    var c21ReE = Math.min(c21Re, genLeft); genLeft -= c21ReE;
    var c24ReE = Math.min(c24Re, genLeft); genLeft -= c24ReE;
    var re26E = Math.min(religion, genLeft); genLeft -= re26E;

    /* ⑥ 세액공제 풀 */
    var poolA = sp26E + oursElig + ge26E + re26E;          /* 2026년: 15% / 30% */
    var poolB = c21SpE + c21GeE + c21ReE;                   /* 2021~22년: 20% / 35% */
    var poolC = c24SpE + c24GeE + c24ReE;                   /* 2024년: 15% / 30% / 40% */
    var poolD = coSpE + coGeE + coReE;                      /* 그 외: 15% / 30% */
    var creditA = rate2(poolA, LAW.rate15, LAW.rate30, LAW.threshold);
    var creditB = rate2(poolB, LAW.rate20, LAW.rate35, LAW.threshold);
    var creditC = rate2024(poolC);
    var creditD = rate2(poolD, LAW.rate15, LAW.rate30, LAW.threshold);
    var creditOther = polCredit + homCredit;
    var credit26Total = creditA + creditOther;
    var creditCarryTotal = creditB + creditC + creditD;
    var creditRaw = credit26Total + creditCarryTotal;

    var taxCap = num('dc-tax');
    var appliedCredit = taxCap > 0 ? Math.min(creditRaw, taxCap) : creditRaw;
    var taxCut = taxCap > 0 ? Math.max(0, creditRaw - taxCap) : 0;
    var localTax = Math.round(appliedCredit * LAW.local);
    var save = appliedCredit + localTax;

    var eligibleTotal = polElig + homElig + specEligTotal + oursElig + genEligTotal;
    var carrySpec = specTotal - specEligTotal;
    var carryGen = genTotal - genEligTotal;
    var carryNext = carrySpec + carryGen;
    var carry21 = (c21Sp + c21Ge + c21Re) - (c21SpE + c21GeE + c21ReE);
    var carry24 = (c24Sp + c24Ge + c24Re) - (c24SpE + c24GeE + c24ReE);
    var carryCo = (coSp + coGe + coRe) - (coSpE + coGeE + coReE);
    var carryLimit = carrySpec + carryGen;

    var effective = pctOf(creditRaw, eligibleTotal);
    var dLeft = daysLeft();

    /* ---------- KPI ---------- */
    var el;
    if ((el = $('dc-k-credit'))) el.textContent = fmtWon(appliedCredit);
    if ((el = $('dc-k-credit-sub'))) el.textContent = eligibleTotal > 0 ? tpl(L.kCreditSub, { q: fmtWon(eligibleTotal), r: fmtPct(effective) }) : L.dash;
    if ((el = $('dc-k-save'))) el.textContent = fmtWon(save);
    if ((el = $('dc-k-save-sub'))) el.textContent = L.kSaveSub;
    if ((el = $('dc-k-eligible'))) el.textContent = eligibleTotal > 0 ? fmtWon(eligibleTotal) : L.dash;
    if ((el = $('dc-k-eligible-sub'))) el.textContent = tpl(L.kEligibleSub, { d: fmtWon(totalPaid) });
    if ((el = $('dc-k-carry'))) el.textContent = carryLimit > 0 ? fmtWon(carryLimit) : L.dash;
    if ((el = $('dc-k-carry-sub'))) el.textContent = carryLimit > 0 ? L.kCarrySub : L.dash;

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
    setStep('dc-st-limit', carryLimit > 0 ? 'is-fail' : 'is-pass',
      carryLimit > 0 ? tpl(L.stLimitCut, { v: fmtWon(carryLimit) }) : L.stLimitOk,
      tpl(L.stLimitD, { net: fmtWon(netIncome) }));
    if (poolA + poolB + poolC + poolD > 0) {
      setStep('dc-st-rate', 'is-pass', L.stRateOk, L.stRateOkD);
    } else if (polElig + homElig > 0) {
      setStep('dc-st-rate', 'is-pass', L.stRateOk, L.stRateOkD);
    } else {
      setStep('dc-st-rate', '', L.stRateNone, L.stRateNoneD);
    }
    if (carryLimit > 0 && (poolB + poolC + poolD) > 0) {
      setStep('dc-st-rate', 'is-pass', L.stRateCarry, L.stRateCarryD);
    }
    if (hometown > 0) {
      if (hometown > LAW.homCap) {
        setStep('dc-st-hometown', 'is-check', L.stHomCap, L.stHomCapD);
      } else {
        setStep('dc-st-hometown', 'is-pass', fmtWon(homElig), tpl(L.stHomOnD, { s: fmtWon(homCredit + homLocal), g: fmtWon(homGift) }));
      }
    } else {
      setStep('dc-st-hometown', '', L.stHomOff, L.stHomOffD);
    }
    if (taxCap > 0) {
      if (taxCut > 0) setStep('dc-st-tax', 'is-fail', tpl(L.stTaxCut, { v: fmtWon(taxCut) }), tpl(L.stTaxCutD, { tax: fmtWon(taxCap) }));
      else setStep('dc-st-tax', 'is-pass', L.stTaxOk, tpl(L.stTaxOkD, { tax: fmtWon(taxCap) }));
    } else {
      setStep('dc-st-tax', 'is-check', L.stTaxNoCap, L.stTaxNoCapD);
    }
    setStep('dc-st-dday', dLeft < 0 ? 'is-fail' : (dLeft === 0 ? 'is-check' : ''),
      dLeft > 0 ? tpl(L.stDday, { n: dLeft }) : (dLeft === 0 ? L.stDdayToday : L.stDdayPass), L.stDdayD);

    /* ---------- 판정 문장 ---------- */
    var v = $('dc-verdict');
    if (v) {
      var cls = '', html = '';
      if (totalPaid <= 0) {
        cls = 'is-note'; html = L.vZero;
      } else if (taxCap > 0 && appliedCredit <= 0) {
        cls = 'is-fail'; html = L.vTaxZero;
      } else if (taxCut > 0) {
        cls = 'is-fail';
        html = tpl(L.vTaxCut, { tax: fmtWon(taxCap), c: fmtWon(appliedCredit), s: fmtWon(save), cut: fmtWon(taxCut) });
      } else {
        cls = 'is-pass';
        html = tpl(L.vOk, { q: fmtWon(eligibleTotal), c: fmtWon(appliedCredit), s: fmtWon(save), c26: fmtWon(credit26Total), ccar: fmtWon(creditCarryTotal) });
      }
      if (homElig > 0) {
        html += tpl(L.vHom, { h: fmtWon(hometown), c: fmtWon(homCredit), s: fmtWon(homCredit + homLocal), d: disaster ? L.vHomDis : '' });
      }
      if (carryLimit > 0) html += tpl(L.vCarry, { v: fmtWon(carryLimit) });
      v.classList.remove('is-pass', 'is-fail', 'is-note');
      if (cls) v.classList.add(cls);
      var vp = v.querySelector('p');
      if (vp) vp.innerHTML = html;
    }

    /* ---------- 계산 내역표 ---------- */
    var body = $('dc-detail');
    if (body) {
      var rows = [];
      function trow(name, paid, elig, credit, note, cls2) {
        rows.push('<tr' + (cls2 ? ' class="' + cls2 + '"' : '') + '><td>' + name + '</td><td class="num">' + (paid === null ? L.dash : fmtWon(paid)) +
          '</td><td class="num">' + (elig === null ? L.dash : fmtWon(elig)) + '</td><td class="num">' + (credit === null ? L.dash : fmtWon(credit)) +
          '</td><td>' + (note || '') + '</td></tr>');
      }
      trow(L.rPolitical, political, polElig, polCredit,
        polElig > 0 ? L.nHang + (political > polElig ? ' · ' + L.nPolitCap : ' · ' + L.nCarryNo) : L.nCarryNo);
      trow(L.rHometown, hometown, homElig, homCredit,
        homElig > 0 ? L.nCredit.replace('{c}', fmtWon(homCredit)) + ' · ' + L.nCarryNo : (hometown > LAW.homCap ? L.stHomCapD : L.nCarryNo));
      trow(L.rSpecial, special + specCarry, specEligTotal, null, L.nSum + (carrySpec > 0 ? ' · ' + tpl(L.nCarryYes, { v: fmtWon(carrySpec) }) : ''));
      trow(L.rOurstock, ourstock, oursElig, null, L.nSum + ' · ' + L.nCarryNo);
      trow(L.rGeneral, general + geCarry, ge26E + coGeE + c21GeE + c24GeE, null,
        L.nSum + (hasReligion ? ' · ' + L.nRelLimit : ''));
      trow(L.rReligion, religion + reCarry, re26E + coReE + c21ReE + c24ReE, null, L.nSum + (hasReligion ? '' : ' · ' + L.nCarryNo));

      if (poolA > 0) trow(L.rPool2026, null, poolA, creditA, L.nPool);
      if (poolB > 0) trow(L.rPool21, null, poolB, creditB, L.nPool21);
      if (poolC > 0) trow(L.rPool24, null, poolC, creditC, L.nPool24);
      if (poolD > 0) trow(L.rPoolOther, null, poolD, creditD, L.nPoolOther);
      trow(L.rTotal, null, eligibleTotal, creditRaw, L.nPoolNote, 'is-now');
      if (taxCap > 0) {
        trow(L.rCap, null, null, appliedCredit,
          taxCut > 0 ? tpl(L.nTaxCapCut, { tax: fmtWon(taxCap), cut: fmtWon(taxCut) }) : tpl(L.nTaxCapOk, { tax: fmtWon(taxCap) }));
      } else {
        trow(L.rCap, null, null, appliedCredit, L.nTaxNoCap);
      }
      trow(L.rLocal, null, null, localTax, L.nLocal);
      trow(L.rSave, null, null, save, L.nSave, 'is-now');
      trow(L.rCarryNext, null, carryLimit, null, L.nCarryNext + (carryLimit > 0 ? ' (' + fmtWon(carryLimit) + ')' : ''));
      body.innerHTML = rows.join('');
    }

    /* ---------- 체크리스트 ---------- */
    var checks = $('dc-checks');
    if (checks) {
      var items = [];
      if (carryLimit > 0) items.push(['no', L.nNo, tpl(L.cLimitCut, { v: fmtWon(carryLimit) })]);
      else items.push(['ok', L.nOk, L.cLimitOk]);
      if (poolA > 0) items.push(['ok', L.nOk, L.cRate15]);
      if (poolB + poolC + poolD > 0) items.push(['note', L.nNote, L.cRateCarry]);
      if (hasReligion) items.push(['note', L.nNote, tpl(L.cHasReligion, { other: fmtWon(genOtherTotal), lim: fmtWon(genLimit) })]);
      else items.push(['note', L.nNote, tpl(L.cNoReligion, { lim: fmtWon(genLimit) })]);
      if (hometown > LAW.homCap) items.push(['no', L.nNo, L.cHomCap]);
      else if (homElig > 0) items.push(['ok', L.nOk, tpl(L.cHomOk, { h: fmtWon(homElig), g: fmtWon(homGift), d: disaster ? L.vHomDis : '' })]);
      else items.push(['note', L.nNote, L.cHomZero]);
      if (disaster && homElig > 0) items.push(['note', L.nNote, L.cDis]);
      if (taxCap > 0 && taxCut > 0) items.push(['no', L.nNo, tpl(L.cTaxCut, { cut: fmtWon(taxCut) })]);
      else if (taxCap > 0) items.push(['ok', L.nOk, tpl(L.cTaxOk, { tax: fmtWon(taxCap), c: fmtWon(appliedCredit) })]);
      else items.push(['note', L.nNote, L.cTaxUnknown]);
      if (dLeft < 0) items.push(['note', L.nNote, L.cDdayPass]);
      else if (dLeft === 0) items.push(['no', L.nNo, L.cDdayToday]);
      else items.push(['note', L.nNote, tpl(L.cDday, { n: dLeft })]);
      if (carryCo > 0) items.push(['note', L.nNote, L.cCarry2016]);
      items.push(['note', L.nNote, L.cStd]);
      checks.innerHTML = items.map(function (it) {
        return '<li class="is-' + it[0] + '"><span class="m">' + it[1] + '</span><span>' + it[2] + '</span></li>';
      }).join('');
    }

    /* ---------- 소득 기준 한 줄 ---------- */
    if ((el = $('dc-rate-note'))) {
      if (basis === 'net') el.textContent = tpl(L.noteNetDirect, { net: fmtWon(netIncome), lim: fmtWon(Math.floor(netIncome * LAW.genCap)) });
      else el.textContent = tpl(L.noteNet, { net: fmtWon(netIncome), ded: fmtWon(workDed), lim: fmtWon(Math.floor(netIncome * LAW.genCap)) });
    }
    var lab = $('dc-income-label');
    if (lab) lab.textContent = (basis === 'net') ? L.labelNet : L.labelGross;
  }

  function bind() {
    var ids = ['dc-basis', 'dc-income', 'dc-special', 'dc-ourstock', 'dc-general', 'dc-religion', 'dc-political', 'dc-hometown',
      'dc-disaster', 'dc-c21-special', 'dc-c21-general', 'dc-c21-religion', 'dc-c24-special', 'dc-c24-general', 'dc-c24-religion',
      'dc-co-special', 'dc-co-general', 'dc-co-religion', 'dc-tax'];
    ids.forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', calc);
      el.addEventListener('change', calc);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { bind(); calc(); });
  else { bind(); calc(); }
  window.IBDonationCredit = { calc: calc };
})();
