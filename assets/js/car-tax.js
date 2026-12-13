/* =========================================================
   INSIGHT BRIEF — 자동차세 계산기 (car-tax)
   · 입력: 과세연도, 차종(일반/전기), 배기량, 최초 등록 연월, 연납 시기
   · 출력: 12월 제2기분·1년치 총액·차령 경감·연납 절감액, 항목 분해,
          10만 원 이하 판정, 연납 시 납부액
   · 근거: 지방세법 제127조(세율·차령 경감)·제128조(납기·연납·10만 원
          이하 전액 부과)·제129조·제130조·제151조(지방교육세 30%),
          지방세법 시행령 제122조(차령)·제125조(연납 이자율 5%)
   · 모든 계산은 정수 원 단위로 하고 원 미만은 버립니다.
   · 브라우저 안에서만 계산하며 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  var T = {
    ko: {
      locale: 'ko-KR',
      won: '{v}원', dash: '—',
      yearUnit: '{n}년',
      agePair: '{a}년 / {b}년',
      kDecSub: '본세 {m} + 교육세 {e}',
      kYearSub: '본세 {m} + 교육세 {e}',
      kAgeSub: '1기분 / 2기분',
      saveNone: '연납을 고르지 않음',
      saveSub: '{m}월 연납 기준',
      verdict: '{y}년 제2기분(7~12월분)은 본세 {a}원에 지방교육세 {b}원을 더해 <b>{c}원</b>입니다. 1년치는 {yTot}원이고, 차령은 제1기분 {ag1}년·제2기분 {ag2}년입니다.',
      tagDec: '제2기분(7~12월분)',
      tagYear: '1년치',
      rowBase: '연세액 본세 (경감 전)',
      rowP1: '제1기분 본세',
      rowP2: '제2기분 본세',
      rowEdu1: '제1기분 지방교육세',
      rowEdu2: '제2기분 지방교육세',
      rowYear: '1년치 합계 (본세+교육세)',
      rowDed: '연납 공제 (본세)',
      rowPrepay: '연납 시 1년치 납부액',
      calcBase: '배기량 {cc} × {r}원',
      calcBaseEv: '전기·태양열·알코올 승용 정액',
      calcP1: '÷2 − {half}×{p}%',
      calcP2: '÷2 − {half}×{p}%',
      calcEdu: '본세 × 30%',
      calcYear: '1기분 + 2기분',
      calcDed: '연세액 × {d}/{base} × 5%',
      calcDedJun: '제2기분 × 5%',
      calcPrepay: '본세 − 공제 + 교육세',
      chkLow: '<b>연세액 본세 {a}원</b> — 10만 원 이하입니다. 6월에 전액 부과된 경우 12월 정기분은 나오지 않습니다.',
      chkOver: '<b>연세액 본세 {a}원</b> — 10만 원을 넘어 6월과 12월로 나눠 부과됩니다.',
      chkAgeNo: '<b>차령 {n}년</b> — 2년 이하라 차령 경감이 없습니다.',
      chkAgeYes: '<b>차령 {n}년</b> — 경감률 {p}%가 이미 반영돼 있습니다.',
      chkEv: '<b>전기·태양열·알코올 승용</b> — 연 10만 원 정액이라 차령 경감이 적용되지 않습니다.',
      chkH2: '<b>하반기 등록</b> — 제1기분 차령 {a}년, 제2기분 차령 {b}년으로 금액이 다릅니다.',
      chkThisYear: '<b>올해 등록</b> — 등록한 기분의 세액은 일할계산되므로 이 계산(1년 보유 기준)보다 적습니다.',
      chkPrepayNone: '<b>연납 안 함</b> — 1월·3월·6월·9월을 고르면 연납으로 아끼는 금액을 계산합니다.',
      chkPrepay: '<b>{m}월 연납</b> — 본세 공제 {d}원. 자동차세 {a}원에 지방교육세 {e}원을 더해 <b>{t}원</b>을 한 번에 냅니다.',
      chkPrepayJun: '<b>6월 연납</b> — 제1기분은 그대로 내고 제2기분에서 {d}원을 뺍니다. 1기분 공제는 소급되지 않습니다.',
      chkPrepay9: '<b>9월 연납</b> — 제2기분 10~12월분의 5%인 {d}원만 줄어듭니다.'
    },
    en: {
      locale: 'en-US',
      won: '₩{v}', dash: '—',
      yearUnit: 'year {n}',
      agePair: '{a} / {b} yr',
      kDecSub: 'tax {m} + education tax {e}',
      kYearSub: 'tax {m} + education tax {e}',
      kAgeSub: 'period 1 / period 2',
      saveNone: 'Prepayment not selected',
      saveSub: 'January prepayment',
      verdict: 'For {y} period 2 (July-December) the tax is {a} plus local education tax {b}, total <b>{c}</b>. The full year is {yTot}, and vehicle age is {ag1} years for period 1 and {ag2} years for period 2.',
      tagDec: 'period 2 (July-December)',
      tagYear: 'the full year',
      rowBase: 'Annual tax before age reduction',
      rowP1: 'Period 1 tax',
      rowP2: 'Period 2 tax',
      rowEdu1: 'Period 1 education tax',
      rowEdu2: 'Period 2 education tax',
      rowYear: 'Full year (tax + education tax)',
      rowDed: 'Prepayment deduction (tax)',
      rowPrepay: 'Full-year payment with prepayment',
      calcBase: '{cc} cc × ₩{r}',
      calcBaseEv: 'Flat rate for electric, solar or alcohol cars',
      calcP1: '÷2 − {half}×{p}%',
      calcP2: '÷2 − {half}×{p}%',
      calcEdu: 'tax × 30%',
      calcYear: 'period 1 + period 2',
      calcDed: 'annual tax × {d}/{base} × 5%',
      calcDedJun: 'period 2 × 5%',
      calcPrepay: 'tax − deduction + education tax',
      chkLow: '<b>Annual tax {a}</b> — ₩100,000 or less. If the full year was billed in June, no December bill is issued.',
      chkOver: '<b>Annual tax {a}</b> — above ₩100,000, so it is billed in June and December.',
      chkAgeNo: '<b>Age {n} years</b> — no age reduction applies below 3 years.',
      chkAgeYes: '<b>Age {n} years</b> — the {p}% reduction is already applied.',
      chkEv: '<b>Electric, solar or alcohol car</b> — taxed at a flat ₩100,000 a year, so no age reduction applies.',
      chkH2: '<b>Registered in the second half</b> — period 1 is {a} years and period 2 is {b} years, so the amounts differ.',
      chkThisYear: '<b>Registered this year</b> — the period of registration is charged pro rata, so the real bill is lower than this full-year figure.',
      chkPrepayNone: '<b>No prepayment</b> — choose January, March, June or September to see the saving.',
      chkPrepay: '<b>{m} prepayment</b> — tax deduction {d}. You pay <b>{t}</b> at once ({a} tax plus {e} education tax).',
      chkPrepayJun: '<b>June prepayment</b> — period 1 is paid in full and {d} is deducted from period 2. The deduction is not applied retroactively to period 1.',
      chkPrepay9: '<b>September prepayment</b> — only {d}, 5% of the October-December part of period 2, is deducted.'
    },
    zh: {
      locale: 'zh-CN',
      won: '{v}韩元', dash: '—',
      yearUnit: '{n}年',
      agePair: '{a}年 / {b}年',
      kDecSub: '本税 {m} + 教育税 {e}',
      kYearSub: '本税 {m} + 教育税 {e}',
      kAgeSub: '第一期 / 第二期',
      saveNone: '未选择年缴',
      saveSub: '按1月年缴',
      verdict: '{y}年第二期（7~12月）：本税 {a} 韩元加地方教育税 {b} 韩元，合计 <b>{c}</b>。全年 {yTot}，车龄第一期 {ag1} 年、第二期 {ag2} 年。',
      tagDec: '第二期（7~12月）',
      tagYear: '全年',
      rowBase: '年税额本金（减免前）',
      rowP1: '第一期本税',
      rowP2: '第二期本税',
      rowEdu1: '第一期地方教育税',
      rowEdu2: '第二期地方教育税',
      rowYear: '全年合计（本税+教育税）',
      rowDed: '年缴扣除（本税）',
      rowPrepay: '年缴时全年缴纳额',
      calcBase: '{cc}cc × {r}韩元',
      calcBaseEv: '电动·太阳能·酒精车定额',
      calcP1: '÷2 − {half}×{p}%',
      calcP2: '÷2 − {half}×{p}%',
      calcEdu: '本税 × 30%',
      calcYear: '第一期 + 第二期',
      calcDed: '年税额 × {d}/{base} × 5%',
      calcDedJun: '第二期 × 5%',
      calcPrepay: '本税 − 扣除 + 教育税',
      chkLow: '<b>年税额 {a}</b> — 10万韩元以下。若6月已一次性征收，12月不再出单。',
      chkOver: '<b>年税额 {a}</b> — 超过10万韩元，分6月、12月两次征收。',
      chkAgeNo: '<b>车龄 {n} 年</b> — 2年以下无车龄减免。',
      chkAgeYes: '<b>车龄 {n} 年</b> — 已反映 {p}% 减免。',
      chkEv: '<b>电动·太阳能·酒精车</b> — 每年定额10万韩元，不适用车龄减免。',
      chkH2: '<b>下半年登记</b> — 第一期车龄 {a} 年、第二期 {b} 年，金额不同。',
      chkThisYear: '<b>今年登记</b> — 登记当期按日计算，实际金额低于此全年数字。',
      chkPrepayNone: '<b>不含年缴</b> — 选择1月、3月、6月或9月可看到年缴节省额。',
      chkPrepay: '<b>{m}月年缴</b> — 本税扣除 {d}。一次缴纳 <b>{t}</b>（本税 {a} + 教育税 {e}）。',
      chkPrepayJun: '<b>6月年缴</b> — 第一期照常缴纳，从第二期中扣除 {d}。第一期的扣除不追溯。',
      chkPrepay9: '<b>9月年缴</b> — 仅第二期10~12月部分的5%，即 {d} 被扣除。'
    },
    ja: {
      locale: 'ja-JP',
      won: '{v}ウォン', dash: '—',
      yearUnit: '{n}年',
      agePair: '{a}年 / {b}年',
      kDecSub: '本税 {m} + 教育税 {e}',
      kYearSub: '本税 {m} + 教育税 {e}',
      kAgeSub: '第1期 / 第2期',
      saveNone: '年納を選択していません',
      saveSub: '1月年納ベース',
      verdict: '{y}年の第2期（7〜12月分）は本税 {a} に地方教育税 {b} を加えて <b>{c}</b> です。年間では {yTot}、車齢は第1期 {ag1} 年・第2期 {ag2} 年です。',
      tagDec: '第2期（7〜12月分）',
      tagYear: '年間',
      rowBase: '年間本税（減免前）',
      rowP1: '第1期 本税',
      rowP2: '第2期 本税',
      rowEdu1: '第1期 地方教育税',
      rowEdu2: '第2期 地方教育税',
      rowYear: '年間合計（本税＋教育税）',
      rowDed: '年納の控除（本税）',
      rowPrepay: '年納した場合の年間納付額',
      calcBase: '{cc}cc × {r}ウォン',
      calcBaseEv: '電気・太陽熱・アルコール車の定額',
      calcP1: '÷2 − {half}×{p}%',
      calcP2: '÷2 − {half}×{p}%',
      calcEdu: '本税 × 30%',
      calcYear: '第1期 + 第2期',
      calcDed: '年間税額 × {d}/{base} × 5%',
      calcDedJun: '第2期 × 5%',
      calcPrepay: '本税 − 控除 + 教育税',
      chkLow: '<b>年間本税 {a}</b> — 10万ウォン以下です。6月に全額課税された場合、12月の定期分は出ません。',
      chkOver: '<b>年間本税 {a}</b> — 10万ウォンを超えるため6月と12月に分けて課税されます。',
      chkAgeNo: '<b>車齢 {n} 年</b> — 2年以下は車齢減免がありません。',
      chkAgeYes: '<b>車齢 {n} 年</b> — 減免率 {p}% が反映されています。',
      chkEv: '<b>電気・太陽熱・アルコール車</b> — 年10万ウォンの定額のため車齢減免はありません。',
      chkH2: '<b>下期登録</b> — 第1期 {a} 年・第2期 {b} 年で金額が異なります。',
      chkThisYear: '<b>今年登録</b> — 登録した期は日割り計算のため、この年間額より少なくなります。',
      chkPrepayNone: '<b>年納なし</b> — 1月・3月・6月・9月を選ぶと年納の節約額を計算します。',
      chkPrepay: '<b>{m}月 年納</b> — 本税控除 {d}。本税 {a} に地方教育税 {e} を加えた <b>{t}</b> を一度に納めます。',
      chkPrepayJun: '<b>6月 年納</b> — 第1期はそのまま納め、第2期から {d} を控除します。第1期への遡及控除はありません。',
      chkPrepay9: '<b>9月 年納</b> — 第2期の10〜12月分の5%、{d} だけが減ります。'
    }
  };
  var L = T[CODE];

  var $ = function (id) { return document.getElementById(id); };
  function num(n) {
    var v = String(Math.round(Number(n) || 0));
    return v.replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  }
  function won(n) { return L.won.replace('{v}', num(n)); }
  function dash() { return L.dash; }
  function floorWon(x) { return Math.floor(x + 1e-6); }
  function fmt(str, map) {
    return String(str).replace(/\{(\w+)\}/g, function (m, k) {
      return map[k] !== undefined ? map[k] : m;
    });
  }

  /* --- 지방세법 제127조 제1항 세율 --- */
  function ccRate(cc) {
    if (cc <= 1000) return 80;
    if (cc <= 1600) return 140;
    return 200;
  }
  /* --- 차령 경감률: 3년부터 5%씩, 12년에서 50% --- */
  function reliefPct(age) {
    var a = Math.min(age, 12);
    return a >= 3 ? 5 * (a - 2) : 0;
  }
  function periodTax(base, age, type) {
    var half = Math.floor(base / 2);
    if (type === 'electric') return half;   /* 정액 차량은 차령 경감 없음 */
    var rel = Math.floor(half * reliefPct(age) / 100);
    return half - rel;
  }
  function edu(tax) { return Math.floor(tax * 3 / 10); }

  function isLeap(y) { return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0; }
  function daysLeft(year, fromMonth) {
    // fromMonth월 1일부터 12월 31일까지의 일수
    var ms = Date.UTC(year, 11, 31) - Date.UTC(year, fromMonth - 1, 1);
    return Math.round(ms / 86400000) + 1;
  }

  /* --- 등록 연월 드롭다운 --- */
  function fillSelects() {
    var ysel = $('ct-regy'), msel = $('ct-regm');
    if (!ysel || !msel) return;
    var nowY = 2026;
    for (var y = nowY; y >= 1990; y--) {
      var o = document.createElement('option');
      o.value = String(y); o.textContent = String(y);
      ysel.appendChild(o);
    }
    ysel.value = '2021';
    for (var m = 1; m <= 12; m++) {
      var om = document.createElement('option');
      om.value = String(m); om.textContent = String(m);
      msel.appendChild(om);
    }
    msel.value = '3';
  }

  function calc() {
    var year = parseInt($('ct-year').value, 10);
    var type = $('ct-type').value;
    var cc = parseFloat($('ct-cc').value);
    var regY = parseInt($('ct-regy').value, 10);
    var regM = parseInt($('ct-regm').value, 10);
    var prepay = $('ct-prepay').value;

    if (!isFinite(cc) || cc < 0) cc = 0;
    if (!isFinite(regY)) regY = year;
    if (!isFinite(regM)) regM = 1;

    var base;
    if (type === 'electric') {
      base = 100000;
      $('ct-cc').setAttribute('disabled', 'disabled');
    } else {
      $('ct-cc').removeAttribute('disabled');
      base = Math.round(cc * ccRate(cc));
    }

    /* 차령: 1~6월 등록이면 과세연도−등록연도+1, 7~12월 등록이면 1기분은 그대로, 2기분은 +1 */
    var a1, a2;
    if (regM <= 6) { a1 = year - regY + 1; a2 = a1; }
    else { a1 = year - regY; a2 = year - regY + 1; }
    if (a1 < 0) a1 = 0;
    if (a2 < 0) a2 = 0;

    var t1 = a1 >= 1 ? periodTax(base, a1, type) : 0;
    var t2 = periodTax(base, a2, type);
    var e1 = edu(t1), e2 = edu(t2);
    var ann = t1 + t2, annEdu = e1 + e2;
    var dec = t2 + e2;

    /* 연납 */
    var ded = 0, payMotor = ann, payEdu = annEdu, prepayTotal = ann + annEdu;
    var dedNote = '';
    if (prepay === '1' || prepay === '3') {
      var fromM = prepay === '1' ? 2 : 4;
      var d = daysLeft(year, fromM);
      var denom = isLeap(year) ? 366 : 365;
      ded = floorWon(ann * 5 * d / (denom * 100));
      payMotor = ann - ded;
      payEdu = edu(payMotor);
      prepayTotal = payMotor + payEdu;
      dedNote = fmt(L.calcDed, { d: num(d), base: num(denom) });
    } else if (prepay === '6') {
      ded = floorWon(t2 * 5 / 100);
      payMotor = ann - ded;
      payEdu = edu(payMotor);
      prepayTotal = payMotor + payEdu;
      dedNote = L.calcDedJun;
    } else if (prepay === '9') {
      var d9 = daysLeft(year, 10);
      ded = floorWon(t2 * 5 * d9 / (184 * 100));
      payMotor = ann - ded;
      payEdu = edu(payMotor);
      prepayTotal = payMotor + payEdu;
      dedNote = fmt(L.calcDed, { d: num(d9), base: '184' });
    }

    /* KPI */
    $('ct-k-dec').textContent = won(dec);
    $('ct-k-dec-sub').textContent = fmt(L.kDecSub, { m: won(t2), e: won(e2) });
    $('ct-k-year').textContent = won(ann + annEdu);
    $('ct-k-year-sub').textContent = fmt(L.kYearSub, { m: won(ann), e: won(annEdu) });
    $('ct-k-age').textContent = fmt(L.agePair, { a: a1, b: a2 });
    $('ct-k-age-sub').textContent = L.kAgeSub;
    if (prepay === 'none') {
      $('ct-k-save').textContent = dash();
      $('ct-k-save-sub').textContent = L.saveNone;
    } else {
      $('ct-k-save').textContent = won((ann + annEdu) - prepayTotal);
      $('ct-k-save-sub').textContent = fmt(L.saveSub, { m: prepay });
    }

    /* 요약 문장 */
    var msg = fmt(L.verdict, {
      y: year, a: num(t2), b: num(e2), c: won(dec),
      yTot: won(ann + annEdu), ag1: a1, ag2: a2
    });
    $('ct-verdict-msg').innerHTML = msg;

    /* 체크리스트 */
    var checks = [];
    if (ann <= 100000) checks.push(['is-no', fmt(L.chkLow, { a: won(ann) })]);
    else checks.push(['is-ok', fmt(L.chkOver, { a: won(ann) })]);
    if (type === 'electric') checks.push(['', L.chkEv]);
    else if (a2 < 3) checks.push(['', fmt(L.chkAgeNo, { n: a2 })]);
    else checks.push(['', fmt(L.chkAgeYes, { n: a2, p: reliefPct(a2) })]);
    if (regM >= 7 && a1 !== a2) checks.push(['', fmt(L.chkH2, { a: a1, b: a2 })]);
    if (regM >= 7 && a1 < 1) checks.push(['', L.chkThisYear]);
    if (prepay === 'none') checks.push(['', L.chkPrepayNone]);
    else if (prepay === '6') checks.push(['is-ok', fmt(L.chkPrepayJun, { d: won(ded) })]);
    else if (prepay === '9') checks.push(['is-ok', fmt(L.chkPrepay9, { d: won(ded) })]);
    else checks.push(['is-ok', fmt(L.chkPrepay, { m: prepay, d: won(ded), a: won(payMotor), e: won(payEdu), t: won(prepayTotal) })]);

    var ul = $('ct-checks');
    ul.innerHTML = checks.map(function (c) {
      return '<li class="' + c[0] + '"><span class="m">' + (c[0] === 'is-no' ? '!' : (c[0] === 'is-ok' ? '✓' : '·')) + '</span><span>' + c[1] + '</span></li>';
    }).join('');

    /* 분해 표 */
    var rows = [
      [L.rowBase, won(base), type === 'electric' ? L.calcBaseEv : fmt(L.calcBase, { cc: num(cc), r: num(ccRate(cc)) })],
      [L.rowP1, won(t1), a1 >= 1 ? fmt(L.calcP1, { half: num(Math.floor(base / 2)), p: reliefPct(a1) }) : dash()],
      [L.rowP2, won(t2), fmt(L.calcP2, { half: num(Math.floor(base / 2)), p: reliefPct(a2) })],
      [L.rowEdu1, won(e1), L.calcEdu],
      [L.rowEdu2, won(e2), L.calcEdu],
      [L.rowYear, won(ann + annEdu), L.calcYear]
    ];
    if (prepay !== 'none') {
      rows.push([L.rowDed, '−' + won(ded), dedNote]);
      rows.push([L.rowPrepay, won(prepayTotal), L.calcPrepay]);
    }
    $('ct-break').innerHTML = rows.map(function (r) {
      return '<tr><td>' + r[0] + '</td><td class="num">' + r[1] + '</td><td class="mono">' + r[2] + '</td></tr>';
    }).join('');
  }

  function init() {
    fillSelects();
    ['ct-year', 'ct-type', 'ct-cc', 'ct-regy', 'ct-regm', 'ct-prepay'].forEach(function (id) {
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
