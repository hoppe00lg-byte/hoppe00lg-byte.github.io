/* =========================================================
   INSIGHT BRIEF — 연금저축·IRP 세액공제 계산기 (pension-credit)
   · 입력: 소득 유형(근로소득만/근로 외 종합소득), 소득금액,
           연금저축 납입액, IRP·DC 본인 추가납입액,
           ISA 만기 전환금액·전환 계좌, (선택) 남은 소득세, 청년 여부
   · 출력: 공제 대상 납입액(연금저축 600만·합산 900만·ISA 추가 300만),
           공제율 15%/12%(지방세 포함 16.5%/13.2%), 세액공제·절감액,
           최후순위 공제(제61조 제3항)로 잘리는 금액,
           12월 31일까지 남은 한도와 추가 절감액
   · 근거: 소득세법 제59조의3(시행 2026.7.1, 법률 제21221호) · 제61조
           소득세법 시행령 제118조의2·제118조의3·제40조의2(시행 2026.12.3, 대통령령 제36878호)
           조세특례제한법 제91조의18(ISA)
           2026.12.2 국회 본회의 통과 개정안(의안 2223414, 2027.1.1 시행 예정·공포 전)
   · 모든 계산은 브라우저 안에서만 합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 법정 기준값 (2026년 귀속) ---------- */
  var LAW = {
    hiTotal: 45000000,        /* 종합소득금액 4,500만 원 이하 → 15% */
    hiGross: 55000000,        /* 근로소득만 있는 경우 총급여 5,500만 원 이하 → 15% */
    rateHi: 0.15,
    rateLo: 0.12,
    pensionCap: 6000000,      /* 연금저축 연 600만 원 (제59조의3 제1항 단서) */
    totalCap: 9000000,        /* 연금저축 + 퇴직연금 합산 연 900만 원 */
    isaRate: 0.10,            /* ISA 만기 전환금액의 10% (제59조의3 제4항) */
    isaCap: 3000000,          /* 최대 300만 원 */
    local: 0.10,              /* 지방소득세 10% */
    deadline: Date.UTC(2026, 11, 31)
  };

  function $(id) { return document.getElementById(id); }
  function num(id) {
    var el = $(id);
    if (!el) return 0;
    var v = parseFloat(String(el.value).replace(/[^0-9.]/g, ''));
    return isFinite(v) && v > 0 ? Math.floor(v) : 0;
  }
  function fmtNum(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function pad(n) { return n < 10 ? '0' + n : '' + n; }

  /* 오늘 날짜(한국 시간 기준) */
  function todayKst() {
    var now = new Date();
    var kst = new Date(now.getTime() + (9 * 60 + now.getTimezoneOffset()) * 60000);
    return Date.UTC(kst.getFullYear(), kst.getMonth(), kst.getDate());
  }
  function daysLeft() {
    return Math.round((LAW.deadline - todayKst()) / 86400000);
  }

  var T = {
    ko: {
      won: '{v}원', pct: '{v}%', dash: '—',
      labelGross: '총급여액 (연, 비과세 제외 · 원)', labelTotal: '종합소득금액 (연 · 원)',
      kQualSub: '공제율 {r}% 적용', kLeftSub: '채우면 {v} 추가',
      r1: '연금저축계좌 납입액', r1d: '연 600만 원 한도 — 이번 인정 {q}', r1cut: ' · 입력 중 {v}은 600만 원 한도 초과',
      r2: '퇴직연금계좌(IRP·DC) 본인 납입액', r2d: '합산 900만 원 한도 — 이번 인정 {q}',
      r3: '기본 한도 인정액 (600·900만)', r3d: '연금저축 {p} + 퇴직연금 {i}',
      r4: 'ISA 만기 전환 추가 인정', r4d: '전환금액 {isa} × 10% = 한도 {cap} · 이번 인정 {q}',
      r5: '공제 대상 납입액', r5d: '기본 한도 {b} + ISA 추가 {a}', r5cut: ' (한도 초과 {cut} 제외)',
      r6: '공제율 (소득세)', r6d: '{basis} → {r}%',
      r7: '세액공제액 (소득세)', r7d: '{q} × {r}% (원 미만 버림)',
      r8: '남은 소득세 한도 반영', r8d: '남은 소득세 {tax} — 모두 반영', r8cut: '남은 소득세 {tax} — 초과 {cut} 잘림 (제61조 제3항)',
      r8skip: '남은 소득세 한도 반영', r8skipd: '남은 소득세를 넣지 않아 한도 없이 계산',
      r9: '지방소득세', r9d: '소득세 공제액의 10%',
      r10: '절감 세액 합계', r10d: '소득세 공제액 + 지방소득세',
      r11: '12월 31일까지 남은 한도', r11d: '한도 {cap}까지 — 채우면 추가 절감 {add}',
      r11zero: '12월 31일까지 남은 한도', r11zerod: '한도를 다 채웠습니다',
      hiBasisWork: '근로소득만 · 총급여 {v} 이하', loBasisWork: '근로소득만 · 총급여 {v} 초과',
      hiBasisOther: '종합소득금액 {v} 이하', loBasisOther: '종합소득금액 {v} 초과',
      rateNoteHi: '판정: {basis} → 공제율 15%(지방소득세 포함 16.5%).', rateNoteLo: '판정: {basis} → 공제율 12%(지방소득세 포함 13.2%).',
      stLimitOk: '한도 내', stLimitCut: '한도 초과 {v}', stLimitD: '연금저축 600만 · 합산 900만 · ISA +{isa}',
      stRateHi: '15% · 16.5%', stRateLo: '12% · 13.2%', stRateHiD: '총급여 5,500만 원 이하', stRateLoD: '총급여 5,500만 원 초과',
      stIsaOn: '+{v}', stIsaOnD: '전환금액의 10% (최대 300만)', stIsaOff: '없음', stIsaOffD: 'ISA 만기 60일 이내 전환 시 최대 300만',
      stTaxNoCap: '한도 없음', stTaxNoCapD: '낼 세금이 충분하다고 가정', stTaxOk: '모두 반영', stTaxOkD: '남은 소득세 {tax} 이내',
      stTaxCut: '{v} 잘림', stTaxCutD: '남은 소득세 {tax} 초과 (최후순위)', stTaxZero: '0원', stTaxZeroD: '남은 소득세가 없습니다',
      stDday: 'D-{n}', stDdayToday: '오늘 마감', stDdayPass: '마감 지남', stDdayD: '2026년 12월 31일(목) 입금분까지',
      vZero: '납입액이 없어 세액공제는 0원입니다. 12월 31일까지 <b>연금저축 600만 원 + IRP 300만 원</b>을 채우면 16.5% 구간에서 <b>1,485,000원</b>(지방세 포함)이 줄어듭니다.',
      vOk: '공제 대상 {q} × {r}% = 세액공제 <b>{c}</b>, 지방소득세 포함 <b>{s}</b>이 줄어듭니다. 12월 31일까지 <b>{left}</b> 더 넣으면 <b>{add}</b>을 더 줄일 수 있습니다.',
      vOkFull: '공제 대상 {q} × {r}% = 세액공제 <b>{c}</b>, 지방소득세 포함 <b>{s}</b>이 줄어듭니다. 올해 한도는 모두 채웠습니다.',
      vTaxCut: '남은 소득세 {tax}에 막혀 실제 반영은 세액공제 <b>{c}</b>(지방세 포함 {s})이고, <b>{cut}</b>은 공제되지 않습니다. 연금계좌세액공제는 최후순위(제61조 제3항)입니다.',
      vTaxZero: '남은 소득세가 0원이라 지금은 돌아오는 세금이 없습니다. 더 넣어도 올해 공제받을 세금이 없으니, 내년 소득을 보고 납입을 정하세요.',
      vCut: ' 다만 한도 초과로 <b>{cut}</b>은 공제 대상에서 빠졌습니다 — 과세제외금액으로 인출할 때 세금이 붙지 않습니다.',
      vYoung: ' 청년이면 2027년 1월 1일 이후 IRP·DC 납입분부터 15%(지방세 포함 16.5%)입니다(공포 전). 2026년 한도가 남아 있지 않다면 1월 이후 납입과 비교해 보세요.',
      cLimitOk: '<b>공제 한도</b> — 연금저축 600만·합산 900만 원 한도 안입니다.',
      cLimitCut: '<b>공제 한도 초과 {v}</b> — 한도를 넘긴 원금은 과세제외금액으로 인출 때 비과세됩니다.',
      cRateHi: '<b>15% 구간</b> — 총급여 5,500만 원 이하(종합소득금액 4,500만 원 이하), 지방세 포함 16.5%.',
      cRateLo: '<b>12% 구간</b> — 총급여 5,500만 원 초과(종합소득금액 4,500만 원 초과), 지방세 포함 13.2%.',
      cTaxOk: '<b>남은 소득세 {tax}</b> — 세액공제 {c}이 모두 반영됩니다.',
      cTaxCut: '<b>남은 소득세 부족</b> — {cut}이 잘립니다. 남은 소득세 {tax} ÷ {r}% = {limit}까지만 유효합니다.',
      cTaxZero: '<b>남은 소득세가 0원</b> — 더 넣어도 올해 돌아오는 세금이 없습니다.',
      cTaxUnknown: '<b>남은 소득세</b> — 0으로 두면 낼 세금이 충분한 것으로 가정합니다. 홈택스 연말정산 미리보기에서 결정세액을 확인하세요.',
      cIsaOn: '<b>ISA 만기 전환</b> — 전환금액 {isa}의 10% = {cap} 추가 한도(최대 300만 원)가 적용됩니다.',
      cIsaOff: '<b>ISA 만기 전환</b> — 만기(3년 경과 후 해지 포함) 후 60일 이내 연금계좌로 옮기면 전환금액의 10%(최대 300만 원) 한도가 더해집니다.',
      cDday: '<b>12월 31일(목) 마감</b> — 오늘 D-{n}. 금융사별 입금 마감 시각이 다르니 30일까지 넣는 게 안전합니다.',
      cDdayToday: '<b>12월 31일(목) 마감</b> — 오늘이 마감일입니다. 금융사 입금 마감 시각을 확인하세요.',
      cDdayPass: '<b>12월 31일 마감</b> — 2026년 귀속 기한이 지났습니다. 지금 넣는 돈은 2027년 귀속으로 계산됩니다.',
      cPensionCut: '<b>연금저축 600만 원 초과</b> — 입력 중 {v}은 연금저축 기본 한도에서 빠집니다. ISA 추가 한도(최대 300만 원)와 IRP로 나눠 넣으면 더 인정됩니다.',
      cHold: '<b>당장 쓸 돈은 넣지 마세요</b> — 55세 전 중도해지 시 기타소득세 16.5%(지방세 포함). 13.2% 구간은 3.3%p 손해입니다.',
      cCarry: '<b>공제 못 받은 납입액</b> — 다음 연도에 금융회사에 납입연도 전환을 신청하면 그해 한도 안에서 공제받을 수 있습니다(시행령 제118조의3).',
      pLeft: '남은 공제 대상 한도', pAdd: '채우면 늘어나는 절감액 (지방세 포함)', pHow: '넣는 방법 (연금저축 → IRP 순서)', pDeadline: '올해 마감',
      deadline: '2026년 12월 31일(목)', planHow: '연금저축 {a} + IRP {b}', planHowFull: '이미 한도 채움',
      planNote: '금융회사별 연말 입금 마감 시각이 다릅니다. 12월 30일까지 넣어 두는 것이 안전합니다.',
      planNoteTaxRoom: ' 남은 소득세 {tax} 한도까지 반영했습니다.', planNoteTaxCut: ' 남은 소득세가 이미 모두 반영되어 추가 절감은 0원입니다.',
      planNoteDone: ' 올해 한도는 모두 채웠습니다.',
      nOk: '확인', nNo: '주의', nNote: '참고'
    },
    en: {
      won: '₩{v}', pct: '{v}%', dash: '—',
      labelGross: 'Gross salary (annual, excl. non-taxable · KRW)', labelTotal: 'Total income (annual · KRW)',
      kQualSub: 'At {r}% credit rate', kLeftSub: '+{v} if filled',
      r1: 'Pension savings account contributions', r1d: '₩6m a year cap — recognized {q}', r1cut: ' · ₩{v} of it is over the ₩6m cap',
      r2: 'Retirement account (IRP·DC) own contributions', r2d: '₩9m combined cap — recognized {q}',
      r3: 'Recognized under the base cap (₩6m·₩9m)', r3d: 'Pension savings {p} + retirement {i}',
      r4: 'ISA maturity transfer extra allowance', r4d: 'Transfer {isa} × 10% = allowance {cap} · recognized {q}',
      r5: 'Qualifying contributions', r5d: 'Base {b} + ISA extra {a}', r5cut: ' (excludes {cut} over the cap)',
      r6: 'Credit rate (income tax)', r6d: '{basis} → {r}%',
      r7: 'Tax credit (income tax)', r7d: '{q} × {r}% (rounded down)',
      r8: 'Applied after the remaining tax cap', r8d: 'Remaining tax {tax} — fully applied', r8cut: 'Remaining tax {tax} — ₩{cut} cut (Art. 61(3), last in line)',
      r8skip: 'Applied after the remaining tax cap', r8skipd: 'No remaining tax entered — calculated without a cap',
      r9: 'Local income tax', r9d: '10% of the income tax credit',
      r10: 'Total saving', r10d: 'Income tax credit + local income tax',
      r11: 'Room left until December 31', r11d: 'Up to {cap} — filling it saves {add} more',
      r11zero: 'Room left until December 31', r11zerod: 'The cap is fully used',
      hiBasisWork: 'Salary only · gross pay up to {v}', loBasisWork: 'Salary only · gross pay above {v}',
      hiBasisOther: 'Total income up to {v}', loBasisOther: 'Total income above {v}',
      rateNoteHi: 'Rate: {basis} → 15% (16.5% with local tax).', rateNoteLo: 'Rate: {basis} → 12% (13.2% with local tax).',
      stLimitOk: 'Within cap', stLimitCut: '₩{v} over cap', stLimitD: '₩6m pension · ₩9m combined · ISA +{isa}',
      stRateHi: '15% · 16.5%', stRateLo: '12% · 13.2%', stRateHiD: 'Gross pay ₩55m or less', stRateLoD: 'Gross pay above ₩55m',
      stIsaOn: '+{v}', stIsaOnD: '10% of the transfer (max ₩3m)', stIsaOff: 'None', stIsaOffD: 'Up to ₩3m if transferred within 60 days of ISA maturity',
      stTaxNoCap: 'No cap', stTaxNoCapD: 'Assumes enough tax to offset', stTaxOk: 'Fully applied', stTaxOkD: 'Within remaining tax {tax}',
      stTaxCut: '₩{v} cut', stTaxCutD: 'Above remaining tax {tax} (last in line)', stTaxZero: '₩0', stTaxZeroD: 'No remaining tax',
      stDday: 'D-{n}', stDdayToday: 'Due today', stDdayPass: 'Past deadline', stDdayD: 'Contributions deposited by Thu, Dec 31, 2026',
      vZero: 'No contributions yet, so the credit is ₩0. Filling ₩6m in pension savings + ₩3m in IRP by December 31 saves <b>₩1,485,000</b> (incl. local tax) in the 16.5% band.',
      vOk: 'Qualifying {q} × {r}% = tax credit <b>{c}</b>, or <b>{s}</b> with local income tax. Adding <b>{left}</b> by December 31 saves <b>{add}</b> more.',
      vOkFull: 'Qualifying {q} × {r}% = tax credit <b>{c}</b>, or <b>{s}</b> with local income tax. The 2026 cap is fully used.',
      vTaxCut: 'The remaining tax of {tax} limits the credit to <b>{c}</b> ({s} with local tax); <b>{cut}</b> is not credited. The pension account credit is applied last (Income Tax Act Art. 61(3)).',
      vTaxZero: 'Your remaining tax is ₩0, so nothing comes back this year. Plan 2027 contributions around next year\'s tax.',
      vCut: ' However <b>{cut}</b> exceeded the cap and was excluded — excess principal is a tax-excluded amount, untaxed when withdrawn.',
      vYoung: ' For young adults, retirement account (IRP·DC) contributions from Jan 1, 2027 earn 15% (16.5% with local tax, bill pending promulgation). If your 2026 cap is used up, compare waiting until January.',
      cLimitOk: '<b>Contribution cap</b> — within ₩6m pension and ₩9m combined.',
      cLimitCut: '<b>₩{v} over the cap</b> — excess principal is tax-excluded and not taxed when withdrawn.',
      cRateHi: '<b>15% band</b> — gross pay ₩55m or less (total income ₩45m or less); 16.5% including local tax.',
      cRateLo: '<b>12% band</b> — gross pay above ₩55m (total income above ₩45m); 13.2% including local tax.',
      cTaxOk: '<b>Remaining tax {tax}</b> — the full credit of {c} is applied.',
      cTaxCut: '<b>Not enough remaining tax</b> — ₩{cut} is cut. Remaining tax {tax} ÷ {r}% = {limit} is the effective limit.',
      cTaxZero: '<b>Remaining tax is ₩0</b> — further contributions bring no credit this year.',
      cTaxUnknown: '<b>Remaining tax</b> — left at 0, the calculator assumes enough tax. Check your expected tax in the Hometax year-end preview.',
      cIsaOn: '<b>ISA maturity transfer</b> — 10% of the ₩{isa} transfer = {cap} extra allowance (max ₩3m) applied.',
      cIsaOff: '<b>ISA maturity transfer</b> — transferring the balance to a pension account within 60 days of maturity (including after 3 years) adds 10% of the transfer, up to ₩3m.',
      cDday: '<b>December 31 (Thu) deadline</b> — D-{n} today. Cut-off times vary by provider; deposit by December 30 to be safe.',
      cDdayToday: '<b>December 31 (Thu) deadline</b> — today is the last day. Check your provider\'s deposit cut-off time.',
      cDdayPass: '<b>December 31 deadline passed</b> — contributions now count for 2027.',
      cPensionCut: '<b>Over the ₩6m pension cap</b> — ₩{v} of your input falls outside the pension account\'s base cap. An ISA extra allowance (up to ₩3m) and IRP contributions can still qualify.',
      cHold: '<b>Do not lock up money you may need</b> — withdrawing before age 55 brings 16.5% other income tax. In the 13.2% band you lose 3.3%p.',
      cCarry: '<b>Uncredited contributions</b> — ask your provider next year to convert them into that year\'s contributions to use the cap then (Decree Art. 118-3).',
      pLeft: 'Qualifying room left', pAdd: 'Extra saving if filled (incl. local tax)', pHow: 'Where to put it (pension → IRP)', pDeadline: 'Deadline',
      deadline: 'December 31, 2026 (Thu)', planHow: 'Pension {a} + IRP {b}', planHowFull: 'Cap already full',
      planNote: 'Deposit cut-off times differ by provider near year-end. Deposit by December 30 to be safe.',
      planNoteTaxRoom: ' Accounts for the remaining tax limit of {tax}.', planNoteTaxCut: ' The remaining tax is already fully used, so extra saving is ₩0.',
      planNoteDone: ' The 2026 cap is fully used.',
      nOk: 'OK', nNo: 'Check', nNote: 'Note'
    },
    zh: {
      won: '₩{v}', pct: '{v}%', dash: '—',
      labelGross: '总年薪（年，不含非课税 · 韩元）', labelTotal: '综合所得金额（年 · 韩元）',
      kQualSub: '适用扣除率 {r}%', kLeftSub: '补足后 +{v}',
      r1: '养老储蓄账户缴款', r1d: '年上限600万韩元 — 本次认定 {q}', r1cut: ' · 其中 {v} 超过600万韩元上限',
      r2: '退职年金账户(IRP·DC)本人追加缴款', r2d: '合计900万韩元上限 — 本次认定 {q}',
      r3: '基本限额认定额(600·900万)', r3d: '养老储蓄 {p} + 退职年金 {i}',
      r4: 'ISA到期转换追加认定', r4d: '转换额 {isa} × 10% = 限额 {cap} · 本次认定 {q}',
      r5: '可扣除缴款额', r5d: '基本限额 {b} + ISA追加 {a}', r5cut: ' (剔除超限 {cut})',
      r6: '扣除率(所得税)', r6d: '{basis} → {r}%',
      r7: '税额扣除(所得税)', r7d: '{q} × {r}%(舍去韩元以下)',
      r8: '适用剩余所得税限额后', r8d: '剩余所得税 {tax} — 全额适用', r8cut: '剩余所得税 {tax} — 超出 {cut} 被截断(第61条第3项，最末顺位)',
      r8skip: '适用剩余所得税限额后', r8skipd: '未填剩余所得税，按无上限计算',
      r9: '地方所得税', r9d: '所得税扣除额的10%',
      r10: '节税合计', r10d: '所得税扣除额 + 地方所得税',
      r11: '至12月31日剩余限额', r11d: '至限额 {cap} — 补足后额外节税 {add}',
      r11zero: '至12月31日剩余限额', r11zerod: '限额已用满',
      hiBasisWork: '仅工资所得 · 总年薪 {v} 以下', loBasisWork: '仅工资所得 · 总年薪超过 {v}',
      hiBasisOther: '综合所得金额 {v} 以下', loBasisOther: '综合所得金额超过 {v}',
      rateNoteHi: '判定：{basis} → 扣除率15%(含地方税16.5%)。', rateNoteLo: '判定：{basis} → 扣除率12%(含地方税13.2%)。',
      stLimitOk: '限额内', stLimitCut: '超限 {v}', stLimitD: '养老储蓄600万 · 合计900万 · ISA +{isa}',
      stRateHi: '15% · 16.5%', stRateLo: '12% · 13.2%', stRateHiD: '总年薪5,500万韩元以下', stRateLoD: '总年薪超过5,500万韩元',
      stIsaOn: '+{v}', stIsaOnD: '转换额的10%(最多300万)', stIsaOff: '无', stIsaOffD: 'ISA到期后60日内转换最多300万',
      stTaxNoCap: '无上限', stTaxNoCapD: '假定应缴税额充足', stTaxOk: '全额适用', stTaxOkD: '在剩余所得税 {tax} 以内',
      stTaxCut: '{v} 被截断', stTaxCutD: '超过剩余所得税 {tax}(最末顺位)', stTaxZero: '0韩元', stTaxZeroD: '无剩余所得税',
      stDday: 'D-{n}', stDdayToday: '今日截止', stDdayPass: '已过截止', stDdayD: '截至2026年12月31日(周四)入账',
      vZero: '尚无缴款，税额扣除为0韩元。12月31日前补足<b>养老储蓄600万韩元 + IRP 300万韩元</b>，在16.5%区间可节税<b>1,485,000韩元</b>(含地方税)。',
      vOk: '可扣除 {q} × {r}% = 税额扣除<b>{c}</b>，含地方所得税<b>{s}</b>。12月31日前再缴<b>{left}</b>，可再节税<b>{add}</b>。',
      vOkFull: '可扣除 {q} × {r}% = 税额扣除<b>{c}</b>，含地方所得税<b>{s}</b>。2026年限额已用满。',
      vTaxCut: '受剩余所得税 {tax} 限制，实际适用税额扣除<b>{c}</b>(含地方税 {s})，<b>{cut}</b> 无法扣除。年金账户税额扣除为最末顺位(第61条第3项)。',
      vTaxZero: '剩余所得税为0韩元，今年没有可退税额。再缴也不会增加扣除，请按明年所得安排缴款。',
      vCut: ' 但超限的 <b>{cut}</b> 被剔除 — 属课税排除金额，取出时不课税。',
      vYoung: ' 青年自2027年1月1日起向IRP·DC缴款可享15%(含地方税16.5%，尚未公布)。若2026年限额已用完，可比较1月以后再缴。',
      cLimitOk: '<b>缴款限额</b> — 在养老储蓄600万·合计900万韩元以内。',
      cLimitCut: '<b>超过限额 {v}</b> — 超限本金为课税排除金额，取出时不课税。',
      cRateHi: '<b>15%区间</b> — 总年薪5,500万韩元以下(综合所得4,500万以下)，含地方税16.5%。',
      cRateLo: '<b>12%区间</b> — 总年薪超过5,500万韩元(综合所得超过4,500万)，含地方税13.2%。',
      cTaxOk: '<b>剩余所得税 {tax}</b> — 税额扣除 {c} 全额适用。',
      cTaxCut: '<b>剩余所得税不足</b> — {cut} 被截断。剩余所得税 {tax} ÷ {r}% = {limit} 为有效上限。',
      cTaxZero: '<b>剩余所得税为0韩元</b> — 再缴今年也无节税。',
      cTaxUnknown: '<b>剩余所得税</b> — 填0时假定应缴税额充足。请在Hometax年末结算预览中确认决定税额。',
      cIsaOn: '<b>ISA到期转换</b> — 转换额 {isa} 的10% = {cap} 追加限额(最多300万韩元)已适用。',
      cIsaOff: '<b>ISA到期转换</b> — 到期(含满3年后解约)后60日内转入年金账户，可增加转换额10%(最多300万韩元)限额。',
      cDday: '<b>12月31日(周四)截止</b> — 今天D-{n}。各金融机构入账截止时间不同，建议30日前缴款。',
      cDdayToday: '<b>12月31日(周四)截止</b> — 今天是最后一天。请确认金融机构入账截止时间。',
      cDdayPass: '<b>12月31日已过</b> — 现在缴款计入2027年归属。',
      cPensionCut: '<b>超过养老储蓄600万韩元</b> — 其中 {v} 不在养老储蓄基本限额内。ISA追加限额(最多300万韩元)与IRP可再认定。',
      cHold: '<b>不要存入近期要用的钱</b> — 55岁前中途解约会课16.5%其他所得税。13.2%区间会损失3.3%p。',
      cCarry: '<b>未扣除的缴款</b> — 明年可向金融机构申请缴款年度转换，在当年限额内扣除(施行令第118条之3)。',
      pLeft: '剩余可扣除限额', pAdd: '补足后额外节税(含地方税)', pHow: '缴款方式(养老储蓄 → IRP)', pDeadline: '今年截止',
      deadline: '2026年12月31日(周四)', planHow: '养老储蓄 {a} + IRP {b}', planHowFull: '限额已满',
      planNote: '各金融机构年末入账截止时间不同。建议12月30日前缴款。',
      planNoteTaxRoom: ' 已按剩余所得税 {tax} 限额计算。', planNoteTaxCut: ' 剩余所得税已全部适用，额外节税为0韩元。',
      planNoteDone: ' 2026年限额已用满。',
      nOk: '确认', nNo: '注意', nNote: '参考'
    },
    ja: {
      won: '₩{v}', pct: '{v}%', dash: '—',
      labelGross: '総給与（年、非課税を除く · ウォン）', labelTotal: '総合所得金額（年 · ウォン）',
      kQualSub: '控除率 {r}% 適用', kLeftSub: '埋めると +{v}',
      r1: '年金貯蓄口座の拠出額', r1d: '年600万ウォン上限 — 今回認定 {q}', r1cut: ' · うち {v} は600万ウォン上限超',
      r2: '退職年金口座（IRP·DC）本人追加拠出額', r2d: '合算900万ウォン上限 — 今回認定 {q}',
      r3: '基本限度の認定額（600·900万）', r3d: '年金貯蓄 {p} + 退職年金 {i}',
      r4: 'ISA満期転換の追加認定', r4d: '転換額 {isa} × 10% = 限度 {cap} · 今回認定 {q}',
      r5: '控除対象拠出額', r5d: '基本限度 {b} + ISA追加 {a}', r5cut: '（限度超過 {cut} を除く）',
      r6: '控除率（所得税）', r6d: '{basis} → {r}%',
      r7: '税額控除（所得税）', r7d: '{q} × {r}%（ウォン未満切捨て）',
      r8: '残余所得税の限度反映後', r8d: '残余所得税 {tax} — 全額反映', r8cut: '残余所得税 {tax} — 超過 {cut} は切捨て（第61条第3項、最下位）',
      r8skip: '残余所得税の限度反映後', r8skipd: '残余所得税の入力なし — 限度なしで計算',
      r9: '地方所得税', r9d: '所得税控除額の10%',
      r10: '節税合計', r10d: '所得税控除額 + 地方所得税',
      r11: '12月31日までの残り限度', r11d: '限度 {cap}まで — 埋めると追加節税 {add}',
      r11zero: '12月31日までの残り限度', r11zerod: '限度はすべて埋まりました',
      hiBasisWork: '給与所得のみ · 総給与 {v} 以下', loBasisWork: '給与所得のみ · 総給与 {v} 超',
      hiBasisOther: '総合所得金額 {v} 以下', loBasisOther: '総合所得金額 {v} 超',
      rateNoteHi: '判定：{basis} → 控除率15%（地方税込み16.5%）。', rateNoteLo: '判定：{basis} → 控除率12%（地方税込み13.2%）。',
      stLimitOk: '限度内', stLimitCut: '超過 {v}', stLimitD: '年金貯蓄600万 · 合算900万 · ISA +{isa}',
      stRateHi: '15% · 16.5%', stRateLo: '12% · 13.2%', stRateHiD: '総給与5,500万ウォン以下', stRateLoD: '総給与5,500万ウォン超',
      stIsaOn: '+{v}', stIsaOnD: '転換額の10%（最大300万）', stIsaOff: 'なし', stIsaOffD: 'ISA満期60日以内の転換で最大300万',
      stTaxNoCap: '限度なし', stTaxNoCapD: '納める税が十分と仮定', stTaxOk: '全額反映', stTaxOkD: '残余所得税 {tax} 以内',
      stTaxCut: '{v} 切捨て', stTaxCutD: '残余所得税 {tax} 超（最下位）', stTaxZero: '0ウォン', stTaxZeroD: '残余所得税なし',
      stDday: 'D-{n}', stDdayToday: '本日締切', stDdayPass: '期限切れ', stDdayD: '2026年12月31日（木）入金分まで',
      vZero: '拠出額がないため税額控除は0ウォンです。12月31日までに<b>年金貯蓄600万ウォン + IRP 300万ウォン</b>を埋めると16.5%帯で<b>1,485,000ウォン</b>（地方税込み）の節税になります。',
      vOk: '控除対象 {q} × {r}% = 税額控除<b>{c}</b>、地方所得税込み<b>{s}</b>の節税です。12月31日までに<b>{left}</b>を追加すると<b>{add}</b>さらに節税できます。',
      vOkFull: '控除対象 {q} × {r}% = 税額控除<b>{c}</b>、地方所得税込み<b>{s}</b>の節税です。2026年の限度はすべて埋まりました。',
      vTaxCut: '残余所得税 {tax} に制限され、実際の反映は税額控除<b>{c}</b>（地方税込み {s}）、<b>{cut}</b>は控除されません。年金口座税額控除は最下位（第61条第3項）です。',
      vTaxZero: '残余所得税が0ウォンのため今年の節税はありません。追加拠出しても控除できないので来年の所得で判断してください。',
      vCut: ' ただし限度超過で<b>{cut}</b>は控除対象から外れました — 課税排除金額として取り出し時に非課税です。',
      vYoung: ' 青年なら2027年1月1日以降のIRP·DC拠出分から15%（地方税込み16.5%、公布前）です。2026年の限度が残っていなければ1月以降の拠出と比べてみてください。',
      cLimitOk: '<b>拠出限度</b> — 年金貯蓄600万·合算900万ウォンの範囲内です。',
      cLimitCut: '<b>限度超過 {v}</b> — 超過元本は課税排除金額となり取り出し時は非課税です。',
      cRateHi: '<b>15%帯</b> — 総給与5,500万ウォン以下（総合所得4,500万以下）、地方税込み16.5%。',
      cRateLo: '<b>12%帯</b> — 総給与5,500万ウォン超（総合所得4,500万超）、地方税込み13.2%。',
      cTaxOk: '<b>残余所得税 {tax}</b> — 税額控除 {c} が全額反映されます。',
      cTaxCut: '<b>残余所得税が不足</b> — {cut} が切捨てられます。残余所得税 {tax} ÷ {r}% = {limit} が有効上限です。',
      cTaxZero: '<b>残余所得税が0ウォン</b> — 追加拠出しても今年の節税はありません。',
      cTaxUnknown: '<b>残余所得税</b> — 0なら納める税が十分と仮定します。ホームタックスの年末調整プレビューで決定税額を確認してください。',
      cIsaOn: '<b>ISA満期転換</b> — 転換額 {isa} の10% = {cap} の追加限度（最大300万ウォン）が適用されます。',
      cIsaOff: '<b>ISA満期転換</b> — 満期（3年経過後の解約を含む）から60日以内に年金口座へ移すと、転換額の10%（最大300万ウォン）の限度が加わります。',
      cDday: '<b>12月31日（木）締切</b> — 今日はD-{n}。金融機関ごとに入金締切時刻が違うので30日までに入金するのが安全です。',
      cDdayToday: '<b>12月31日（木）締切</b> — 今日が最終日です。金融機関の入金締切時刻を確認してください。',
      cDdayPass: '<b>12月31日締切を経過</b> — 今入れると2027年帰属になります。',
      cPensionCut: '<b>年金貯蓄600万ウォン超</b> — うち {v} は年金貯蓄の基本限度外です。ISA追加限度（最大300万ウォン）やIRPへ分けると認定されます。',
      cHold: '<b>すぐ使うお金は入れないで</b> — 55歳前の中途解約はその他所得税16.5%（地方税込み）。13.2%帯は3.3%p損になります。',
      cCarry: '<b>控除を受けられなかった拠出額</b> — 翌年に金融機関へ拠出年度の転換を申請すると、その年の限度内で控除できます（施行令第118条の3）。',
      pLeft: '残りの控除対象限度', pAdd: '埋めた場合の追加節税（地方税込み）', pHow: '入れる方法（年金貯蓄 → IRP の順）', pDeadline: '今年の締切',
      deadline: '2026年12月31日（木）', planHow: '年金貯蓄 {a} + IRP {b}', planHowFull: '限度はすでに満額',
      planNote: '金融機関ごとに年末の入金締切時刻が違います。12月30日までに入金しておくのが安全です。',
      planNoteTaxRoom: ' 残余所得税 {tax} の限度まで反映しました。', planNoteTaxCut: ' 残余所得税はすでに全額反映され、追加節税は0ウォンです。',
      planNoteDone: ' 2026年の限度はすべて埋まりました。',
      nOk: '確認', nNo: '注意', nNote: '参考'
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

  function calc() {
    var typeEl = $('pc-type');
    var type = typeEl ? typeEl.value : 'work';
    var income = num('pc-income');
    var pensionIn = num('pc-pension');
    var irpIn = num('pc-irp');
    var isaIn = num('pc-isa');
    var isaAcctEl = $('pc-isa-acct');
    var isaToPension = isaAcctEl ? isaAcctEl.value === 'pension' : false;
    var taxCap = num('pc-tax');
    var youngEl = $('pc-young');
    var young = youngEl ? !!youngEl.checked : false;

    /* 소득 판정 */
    var hi = type === 'work' ? (income <= LAW.hiGross) : (income <= LAW.hiTotal);
    var rate = hi ? LAW.rateHi : LAW.rateLo;
    var ratePct = Math.round(rate * 100);
    var effPct = Math.round(rate * 100 * 1.1 * 10) / 10; /* 지방세 포함 16.5 / 13.2 */
    var basisAmt = type === 'work' ? fmtWon(LAW.hiGross) : fmtWon(LAW.hiTotal);
    var basis = hi
      ? tpl(type === 'work' ? L.hiBasisWork : L.hiBasisOther, { v: basisAmt })
      : tpl(type === 'work' ? L.loBasisWork : L.loBasisOther, { v: basisAmt });

    /* 입력 총액 */
    var pensionTotal = pensionIn + (isaToPension ? isaIn : 0);
    var irpTotal = irpIn + (!isaToPension ? isaIn : 0);
    var totalPaid = pensionTotal + irpTotal;

    /* 한도 적용: 연금저축 600만 → 합산 900만 → ISA 추가 min(전환×10%, 300만) */
    var qPension = Math.min(pensionTotal, LAW.pensionCap);
    var basePension = qPension;
    var baseIrp = Math.min(irpTotal, Math.max(0, LAW.totalCap - qPension));
    var baseQual = basePension + baseIrp;
    var isaAddCap = Math.min(Math.floor(isaIn * LAW.isaRate), LAW.isaCap);
    var isaQual = Math.min(Math.max(0, totalPaid - baseQual), isaAddCap);
    var qualified = baseQual + isaQual;
    var cutPension = Math.max(0, pensionTotal - LAW.pensionCap);
    var cutTotal = Math.max(0, totalPaid - qualified);

    /* 세액공제 */
    var creditRaw = Math.floor(qualified * rate);
    var appliedCredit = taxCap > 0 ? Math.min(creditRaw, taxCap) : creditRaw;
    var taxCut = taxCap > 0 ? Math.max(0, creditRaw - taxCap) : 0;
    var localTax = Math.floor(appliedCredit * LAW.local);
    var save = appliedCredit + localTax;

    /* 남은 한도 */
    var left = Math.max(0, LAW.totalCap + isaAddCap - qualified);
    var taxRoom = taxCap > 0 ? Math.max(0, taxCap - appliedCredit) : null;
    var addCredit = (taxRoom === null) ? Math.floor(left * rate) : Math.min(Math.floor(left * rate), taxRoom);
    var addSave = addCredit + Math.floor(addCredit * LAW.local);
    var dLeft = daysLeft();

    /* ---------- KPI ---------- */
    var el;
    if ((el = $('pc-k-qual'))) el.textContent = fmtWon(qualified);
    if ((el = $('pc-k-qual-sub'))) el.textContent = tpl(L.kQualSub, { r: ratePct });
    if ((el = $('pc-k-credit'))) el.textContent = fmtWon(appliedCredit);
    if ((el = $('pc-k-save'))) el.textContent = fmtWon(save);
    if ((el = $('pc-k-left'))) el.textContent = left > 0 ? fmtWon(left) : L.dash;
    if ((el = $('pc-k-left-sub'))) el.textContent = left > 0 ? tpl(L.kLeftSub, { v: fmtWon(addSave) }) : (dLeft >= 0 ? L.stLimitOk : L.dash);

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
    setStep('pc-st-limit', cutTotal > 0 ? 'is-fail' : 'is-pass',
      cutTotal > 0 ? tpl(L.stLimitCut, { v: fmtNum(cutTotal) }) : L.stLimitOk,
      tpl(L.stLimitD, { isa: fmtNum(isaAddCap) }));
    setStep('pc-st-rate', hi ? 'is-pass' : '',
      hi ? L.stRateHi : L.stRateLo, hi ? L.stRateHiD : L.stRateLoD);
    setStep('pc-st-isa', isaAddCap > 0 ? 'is-pass' : '',
      isaAddCap > 0 ? tpl(L.stIsaOn, { v: fmtNum(isaAddCap) }) : L.stIsaOff,
      isaAddCap > 0 ? L.stIsaOnD : L.stIsaOffD);
    if (taxCap > 0) {
      if (taxCut > 0) setStep('pc-st-tax', 'is-fail', tpl(L.stTaxCut, { v: fmtNum(taxCut) }), tpl(L.stTaxCutD, { tax: fmtNum(taxCap) }));
      else setStep('pc-st-tax', 'is-pass', L.stTaxOk, tpl(L.stTaxOkD, { tax: fmtNum(taxCap) }));
    } else {
      setStep('pc-st-tax', 'is-check', L.stTaxNoCap, L.stTaxNoCapD);
    }
    setStep('pc-st-dday', dLeft < 0 ? 'is-fail' : (dLeft === 0 ? 'is-check' : ''),
      dLeft > 0 ? tpl(L.stDday, { n: dLeft }) : (dLeft === 0 ? L.stDdayToday : L.stDdayPass), L.stDdayD);

    /* ---------- 판정 문장 ---------- */
    var v = $('pc-verdict');
    if (v) {
      var cls = '', html = '';
      if (qualified <= 0) {
        cls = 'is-note';
        html = L.vZero;
      } else if (taxCap > 0 && appliedCredit <= 0) {
        cls = 'is-fail';
        html = L.vTaxZero;
      } else if (taxCut > 0) {
        cls = 'is-fail';
        html = tpl(L.vTaxCut, { tax: fmtWon(taxCap), c: fmtWon(appliedCredit), s: fmtWon(save), cut: fmtWon(taxCut) });
      } else {
        cls = 'is-pass';
        html = left > 0
          ? tpl(L.vOk, { q: fmtWon(qualified), r: ratePct, c: fmtWon(appliedCredit), s: fmtWon(save), left: fmtWon(left), add: fmtWon(addSave) })
          : tpl(L.vOkFull, { q: fmtWon(qualified), r: ratePct, c: fmtWon(appliedCredit), s: fmtWon(save) });
      }
      if (cutTotal > 0) html += tpl(L.vCut, { cut: fmtWon(cutTotal) });
      if (young && !hi) html += L.vYoung;
      v.classList.remove('is-pass', 'is-fail', 'is-note');
      if (cls) v.classList.add(cls);
      var vp = v.querySelector('p');
      if (vp) vp.innerHTML = html;
    }

    /* ---------- 계산 내역표 ---------- */
    var body = $('pc-detail');
    if (body) {
      var rows = [];
      rows.push('<tr><td>' + L.r1 + '</td><td class="num">' + fmtWon(pensionTotal) + '</td><td>' +
        tpl(L.r1d, { q: fmtWon(qPension) }) + (cutPension > 0 ? tpl(L.r1cut, { v: fmtWon(cutPension) }) : '') + '</td></tr>');
      rows.push('<tr><td>' + L.r2 + '</td><td class="num">' + fmtWon(irpTotal) + '</td><td>' +
        tpl(L.r2d, { q: fmtWon(baseIrp) }) + '</td></tr>');
      rows.push('<tr><td>' + L.r3 + '</td><td class="num"><b>' + fmtWon(baseQual) + '</b></td><td>' +
        tpl(L.r3d, { p: fmtWon(basePension), i: fmtWon(baseIrp) }) + '</td></tr>');
      rows.push('<tr><td>' + L.r4 + '</td><td class="num">' + fmtWon(isaQual) + '</td><td>' +
        tpl(L.r4d, { isa: fmtWon(isaIn), cap: fmtWon(isaAddCap), q: fmtWon(isaQual) }) + '</td></tr>');
      rows.push('<tr class="is-now"><td>' + L.r5 + '</td><td class="num"><b>' + fmtWon(qualified) + '</b></td><td>' +
        tpl(L.r5d, { b: fmtWon(baseQual), a: fmtWon(isaQual) }) + (cutTotal > 0 ? tpl(L.r5cut, { cut: fmtWon(cutTotal) }) : '') + '</td></tr>');
      rows.push('<tr><td>' + L.r6 + '</td><td class="num"><b>' + fmtPct(ratePct) + '</b></td><td>' +
        tpl(L.r6d, { basis: basis, r: ratePct }) + '</td></tr>');
      rows.push('<tr><td>' + L.r7 + '</td><td class="num">' + fmtWon(creditRaw) + '</td><td>' +
        tpl(L.r7d, { q: fmtWon(qualified), r: ratePct }) + '</td></tr>');
      if (taxCap > 0) {
        rows.push('<tr><td>' + L.r8 + '</td><td class="num">' + fmtWon(appliedCredit) + '</td><td>' +
          (taxCut > 0 ? tpl(L.r8cut, { tax: fmtWon(taxCap), cut: fmtWon(taxCut) }) : tpl(L.r8d, { tax: fmtWon(taxCap) })) + '</td></tr>');
      } else {
        rows.push('<tr><td>' + L.r8 + '</td><td class="num">' + fmtWon(appliedCredit) + '</td><td>' + L.r8skipd + '</td></tr>');
      }
      rows.push('<tr><td>' + L.r9 + '</td><td class="num">' + fmtWon(localTax) + '</td><td>' + L.r9d + '</td></tr>');
      rows.push('<tr><td>' + L.r10 + '</td><td class="num"><b>' + fmtWon(save) + '</b></td><td>' + L.r10d + '</td></tr>');
      if (left > 0) {
        rows.push('<tr><td>' + L.r11 + '</td><td class="num"><b>' + fmtWon(left) + '</b></td><td>' +
          tpl(L.r11d, { cap: fmtWon(LAW.totalCap + isaAddCap), add: fmtWon(addSave) }) + '</td></tr>');
      } else {
        rows.push('<tr><td>' + L.r11zero + '</td><td class="num">' + fmtWon(0) + '</td><td>' + L.r11zerod + '</td></tr>');
      }
      body.innerHTML = rows.join('');
    }

    /* ---------- 한도 채우기 패널 ---------- */
    if ((el = $('pc-plan-left'))) el.textContent = fmtWon(left);
    if ((el = $('pc-plan-add'))) el.textContent = fmtWon(addSave);
    if ((el = $('pc-plan-how'))) {
      if (left <= 0) el.textContent = L.planHowFull;
      else {
        var pensionRoom = Math.max(0, LAW.pensionCap - pensionTotal);
        var toPension = Math.min(left, pensionRoom);
        var toIrp = left - toPension;
        el.textContent = tpl(L.planHow, { a: fmtWon(toPension), b: fmtWon(toIrp) });
      }
    }
    if ((el = $('pc-plan-deadline'))) el.textContent = L.deadline;
    if ((el = $('pc-plan-note'))) {
      var note = L.planNote;
      if (left <= 0) note += L.planNoteDone;
      else if (taxCap > 0 && taxRoom === 0) note += L.planNoteTaxCut;
      else if (taxCap > 0) note += tpl(L.planNoteTaxRoom, { tax: fmtWon(taxCap) });
      el.textContent = note;
    }

    /* ---------- 체크리스트 ---------- */
    var checks = $('pc-checks');
    if (checks) {
      var items = [];
      if (cutTotal > 0) items.push(['no', L.nNo, tpl(L.cLimitCut, { v: fmtWon(cutTotal) })]);
      else items.push(['ok', L.nOk, L.cLimitOk]);
      items.push([hi ? 'ok' : 'note', hi ? L.nOk : L.nNote, hi ? L.cRateHi : L.cRateLo]);
      if (taxCap > 0 && taxCut > 0) {
        var limit = Math.floor(taxCap / rate);
        items.push(['no', L.nNo, tpl(L.cTaxCut, { cut: fmtWon(taxCut), tax: fmtWon(taxCap), r: ratePct, limit: fmtWon(limit) })]);
      } else if (taxCap > 0) items.push(['ok', L.nOk, tpl(L.cTaxOk, { tax: fmtWon(taxCap), c: fmtWon(appliedCredit) })]);
      else items.push(['note', L.nNote, L.cTaxUnknown]);
      if (isaAddCap > 0) items.push(['ok', L.nOk, tpl(L.cIsaOn, { isa: fmtWon(isaIn), cap: fmtWon(isaAddCap) })]);
      else items.push(['note', L.nNote, L.cIsaOff]);
      if (dLeft < 0) items.push(['note', L.nNote, L.cDdayPass]);
      else if (dLeft === 0) items.push(['no', L.nNo, L.cDdayToday]);
      else items.push(['note', L.nNote, tpl(L.cDday, { n: dLeft })]);
      if (cutPension > 0) items.push(['no', L.nNo, tpl(L.cPensionCut, { v: fmtWon(cutPension) })]);
      items.push(['note', L.nNote, L.cHold]);
      items.push(['note', L.nNote, L.cCarry]);
      checks.innerHTML = items.map(function (it) {
        return '<li class="is-' + it[0] + '"><span class="m">' + it[1] + '</span><span>' + it[2] + '</span></li>';
      }).join('');
    }

    /* ---------- 소득 판정 한 줄 ---------- */
    if ((el = $('pc-rate-note'))) {
      el.textContent = tpl(hi ? L.rateNoteHi : L.rateNoteLo, { basis: basis });
    }
    var lab = $('pc-income-label');
    if (lab) {
      var key = type === 'work' ? 'labelGross' : 'labelTotal';
      if (L[key]) lab.textContent = L[key];
    }
  }

  function bind() {
    var ids = ['pc-type', 'pc-income', 'pc-pension', 'pc-irp', 'pc-isa', 'pc-isa-acct', 'pc-tax', 'pc-young'];
    ids.forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', calc);
      el.addEventListener('change', calc);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { bind(); calc(); });
  else { bind(); calc(); }
  window.IBPensionCredit = { calc: calc };
})();
