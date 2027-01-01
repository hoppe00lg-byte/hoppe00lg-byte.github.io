/* =========================================================
   INSIGHT BRIEF — 국민연금 보험료 계산기 2027 (national-pension)
   · 입력: 가입 유형(사업장가입자 / 지역·임의·임의계속), 연도, 월 소득,
           저소득 지역가입자 지원 체크, 청년 생애 첫 지원 체크
   · 계산: 기준소득월액 = 신고 소득월액에서 천원 미만 버림 → 하한 410,000 ~ 상한 6,590,000
           (보건복지부고시 제2026-31호, 2026.7.1.~2027.6.30.)
           2027년 보험료율 10% (사업장 기여금·부담금 각 5%, 지역·임의·임의계속 10%)
           2026년 9.5% (사업장 각 4.75%, 지역 9.5%)
           연금보험료 10원 미만 절사 (국민연금법 제117조 · 국고금관리법 준용)
           저소득 지역가입자(기준소득월액 100만 원 미만) 50% 지원, 생애 최대 12개월
           청년 생애 첫 연금보험료 지원 1개월분(2027년 상반기 41,000원)
   · 근거: 국민연금법 제88조·부칙 제4조(법률 제20903호, 2025.4.2.),
           같은 법 시행령 제5조, 법 제100조의4·제100조의5(법률 제21689호),
           제18조·제19조(법률 제22096호), 제117조, 소득세법 제51조의3
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  /* 2026.7.1.~2027.6.30. 기준소득월액 하한·상한 (고시 제2026-31호) */
  var LO = 410000;
  var HI = 6590000;
  var LOW_INCOME_LIMIT = 1000000;   /* 저소득 지역가입자 지원: 기준소득월액 100만 원 미만 */

  /* 요율: 만분율(bp of 10,000). 2027년 10% = 1,000, 사업장 한쪽 5% = 500 */
  var RATES = {
    2027: { total: 1000, side: 500, region: 1000, pctTotal: 10, pctSide: 5 },
    2026: { total: 950, side: 475, region: 950, pctTotal: 9.5, pctSide: 4.75 }
  };

  var TYPE_NAMES = {
    employee: '사업장가입자 (근로자)',
    region: '지역가입자·임의·임의계속가입자'
  };

  function $(id) { return document.getElementById(id); }
  function val(id) { var el = $(id); return el ? String(el.value === undefined || el.value === null ? '' : el.value).trim() : ''; }
  function checked(id) { var el = $(id); return !!(el && el.checked); }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function chip(id, cls, value, desc) {
    var box = $(id);
    if (!box) return;
    box.className = 'np-req' + (cls ? ' ' + cls : '');
    var v = box.querySelector('.v'); if (v) v.textContent = value;
    var d = box.querySelector('.d'); if (d) d.textContent = desc || '';
  }

  /* ---------- 숫자 · 금액 표기 ---------- */
  function parseNum(s) {
    var t = String(s === undefined || s === null ? '' : s).replace(/,/g, '').trim();
    if (t === '') return null;
    var v = Number(t);
    if (!isFinite(v)) return null;
    return v;
  }
  function won(n) {
    n = Math.round(Number(n) || 0);
    var sign = n < 0 ? '-' : '';
    var s = String(Math.abs(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return sign + s + '원';
  }
  function won0(n) { return won(n).replace(/원$/, '') + ' 원'; }
  function pct(v) {
    var t = (Math.round(v * 100) / 100).toString();
    return t + '%';
  }

  /* ---------- 10원 미만 절사 (국민연금법 제117조) ---------- */
  function floor10(x) {
    return Math.floor(x / 10) * 10;
  }

  /* 월 소득 → 기준소득월액: 천원 미만 버림 후 하한·상한 적용 (시행령 제5조) */
  function baseIncome(income) {
    var inc = Math.max(0, Math.round(Number(income) || 0));
    var floored = Math.floor(inc / 1000) * 1000;
    var base = floored;
    var hitLow = false, hitHigh = false;
    if (base < LO) { base = LO; hitLow = true; }
    if (base > HI) { base = HI; hitHigh = true; }
    return { income: inc, floored: floored, base: base, hitLow: hitLow, hitHigh: hitHigh };
  }

  /* 기준소득월액 × bp/10000 → 10원 미만 절사 (정수 연산) */
  function premium(base, bp) {
    return Math.floor((base * bp) / 100000) * 10;
  }

  /* ---------- 보험료 계산 (순수 함수) ---------- */
  function compute(input) {
    var type = input.type === 'region' ? 'region' : 'employee';
    var year = Number(input.year) === 2026 ? 2026 : 2027;
    var bi = baseIncome(input.income);
    var base = bi.base;

    var r2027 = RATES[2027], r2026 = RATES[2026];
    var cur = year === 2026 ? r2026 : r2027;

    /* 선택 연도의 월 보험료 */
    var monthly, mine, employer;
    if (type === 'employee') {
      var side = premium(base, cur.side);
      mine = side; employer = side; monthly = side * 2;
    } else {
      mine = premium(base, cur.region); employer = 0; monthly = mine;
    }

    /* 2026년·2027년 같은 기준소득월액 비교 */
    var mine2026 = type === 'employee' ? premium(base, r2026.side) : premium(base, r2026.region);
    var mine2027 = type === 'employee' ? premium(base, r2027.side) : premium(base, r2027.region);
    var total2026 = type === 'employee' ? mine2026 * 2 : mine2026;
    var total2027 = type === 'employee' ? mine2027 * 2 : mine2027;
    var diffMine = mine2027 - mine2026;
    var diffYear = diffMine * 12;

    /* 저소득 지역가입자 50% 지원 (기준소득월액 100만 원 미만) */
    var lowChecked = !!input.low;
    var lowEligible = type === 'region' && base < LOW_INCOME_LIMIT;
    var lowSupport = 0, lowNet = mine;
    if (lowChecked && lowEligible) {
      lowSupport = floor10(mine * 0.5);
      lowNet = mine - lowSupport;
    }

    /* 청년 생애 첫 연금보험료 지원 (1회, 1개월분) */
    var youthChecked = !!input.youth;
    var youthAmount = premium(LO, r2027.region); /* 하한 410,000 × 10% = 41,000 */

    return {
      type: type, year: year, ratePct: cur.pctTotal, sidePct: cur.pctSide,
      income: bi.income, floored: bi.floored, base: base,
      hitLow: bi.hitLow, hitHigh: bi.hitHigh, lo: LO, hi: HI,
      monthly: monthly, mine: mine, employer: employer,
      mine2026: mine2026, mine2027: mine2027, total2026: total2026, total2027: total2027,
      diffMine: diffMine, diffYear: diffYear,
      annualMine: mine * 12, annualMine2027: mine2027 * 12,
      lowChecked: lowChecked, lowEligible: lowEligible, lowSupport: lowSupport, lowNet: lowNet,
      youthChecked: youthChecked, youthAmount: youthAmount
    };
  }

  function readInputs() {
    var inc = parseNum(val('np-income'));
    return {
      year: val('np-year') || '2027',
      type: val('np-type') || 'employee',
      income: inc === null || inc < 0 ? 0 : inc,
      low: checked('np-low'),
      youth: checked('np-youth')
    };
  }

  /* ---------- 화면 갱신 ---------- */
  function render() {
    var box = $('np-calc');
    if (!box) return;

    var inp = readInputs();
    var r = compute(inp);

    /* KPI 1 — 월 보험료 합계 */
    setText('np-k-total', won(r.monthly));
    if (r.type === 'employee') {
      setText('np-k-total-sub', '본인 ' + won(r.mine) + ' + 사업주 ' + won(r.employer));
    } else {
      setText('np-k-total-sub', '전액 본인이 부담 (사업주 부담 없음)');
    }

    /* KPI 2 — 본인 부담 (월) */
    setText('np-k-mine', won(r.mine));
    setText('np-k-mine-sub', r.year + '년 ' + pct(r.type === 'employee' ? r.sidePct : r.ratePct) + ' 기준 · 연 ' + won(r.annualMine));

    /* KPI 3 — 2026년 대비 인상 (2027 vs 2026, 같은 기준소득월액) */
    if (r.diffMine > 0) {
      setText('np-k-diff', '+' + won(r.diffMine) + ' / 월');
      setText('np-k-diff-sub', '연 +' + won(r.diffYear) + ' · 2026년 ' + won(r.mine2026) + ' → 2027년 ' + won(r.mine2027));
    } else if (r.diffMine === 0) {
      setText('np-k-diff', '0원');
      setText('np-k-diff-sub', '2026년과 같음');
    } else {
      setText('np-k-diff', '−' + won(Math.abs(r.diffMine)) + ' / 월');
      setText('np-k-diff-sub', '2026년 ' + won(r.mine2026) + ' → 2027년 ' + won(r.mine2027));
    }

    /* KPI 4 — 적용 보험료율 */
    setText('np-k-rate', pct(r.ratePct));
    setText('np-k-rate-sub', r.year === 2027
      ? '2027.1.1. 시행 · ' + (r.type === 'employee' ? '본인 5% + 사업주 5%' : '지역가입자 전액 10%')
      : '2026년(9.5%) · 2027년 10%로 인상');

    /* 단계 칩 4개 */
    if (r.hitHigh) {
      chip('np-st-base', 'is-check', won(r.base), '상한 6,590,000원 적용 · 입력 소득 ' + won(r.income));
    } else if (r.hitLow) {
      chip('np-st-base', 'is-check', won(r.base), '하한 410,000원 적용 · 입력 소득 ' + won(r.income));
    } else {
      chip('np-st-base', 'is-pass', won(r.base), '천원 미만 절사 · 하한 410,000 ~ 상한 6,590,000');
    }
    chip('np-st-rate', 'is-pass', pct(r.ratePct),
      (r.year === 2027 ? '2027년 10%' : '2026년 9.5%') + (r.type === 'employee' ? ' · 본인 5% + 사업주 5%' : ' · 지역가입자 전액'));
    chip('np-st-month', 'is-pass', won(r.monthly),
      r.type === 'employee' ? ('본인 ' + won(r.mine) + ' · 사업주 ' + won(r.employer)) : ('본인 전액 ' + won(r.mine)));
    if (r.diffMine > 0) {
      chip('np-st-diff', 'is-check', '+' + won(r.diffMine) + '/월', '2026년 대비 · 연 +' + won(r.diffYear));
    } else {
      chip('np-st-diff', '', '0원', '2026년과 동일');
    }

    /* 판정 문장 */
    var msg;
    if (r.type === 'employee') {
      msg = '월 소득 ' + won(r.income) + ' 사업장가입자는 기준소득월액이 <b>' + won(r.base) + '</b>으로 정해져, ' +
        r.year + '년 국민연금 보험료가 <b>월 ' + won(r.monthly) + '</b>(본인 ' + won(r.mine) + ' + 사업주 ' + won(r.employer) + ')입니다. ' +
        '2026년(9.5%) 본인 부담 ' + won(r.mine2026) + '보다 <b>월 ' + won(r.diffMine) + '(연 ' + won(r.diffYear) + ')</b> 늘어납니다.';
    } else {
      msg = '월 소득 ' + won(r.income) + ' 지역가입자는 기준소득월액이 <b>' + won(r.base) + '</b>으로 정해져, ' +
        r.year + '년 국민연금 보험료가 <b>월 ' + won(r.monthly) + '</b>입니다(전액 본인 부담). ' +
        '2026년(9.5%) ' + won(r.mine2026) + '보다 <b>월 ' + won(r.diffMine) + '(연 ' + won(r.diffYear) + ')</b> 늘어납니다.';
      if (r.lowChecked && r.lowEligible) {
        msg += ' 저소득 지역가입자 50% 지원을 받으면 월 지원액 <b>' + won(r.lowSupport) + '</b>, 본인 납부액은 <b>' + won(r.lowNet) + '</b>입니다(생애 최대 12개월).';
      } else if (r.lowChecked && !r.lowEligible) {
        msg += ' 다만 기준소득월액이 100만 원 이상이면 저소득 지역가입자 지원 대상이 아닙니다.';
      }
    }
    var vBox = $('np-verdict');
    if (vBox) vBox.className = 'vw-verdict is-pass';
    var vm = $('np-verdict-msg');
    if (vm) vm.innerHTML = msg;

    /* 산정 내역 패널 */
    setText('np-p-income', won(r.income));
    setText('np-p-floor', won(r.floored));
    setText('np-p-base', won(r.base) + (r.hitHigh ? ' (상한 적용)' : (r.hitLow ? ' (하한 적용)' : '')));
    setText('np-p-rate', r.year + '년 ' + pct(r.ratePct) + (r.type === 'employee' ? ' (본인 5% + 사업주 5%)' : ' (전액 본인)'));
    setText('np-p-total', won(r.monthly));
    setText('np-p-mine', won(r.mine));
    setText('np-p-employer', r.type === 'employee' ? won(r.employer) : '0원 (지역가입자)');
    setText('np-p-old', won(r.mine2026) + ' (9.5%)');
    setText('np-p-diff', (r.diffMine >= 0 ? '+' : '−') + won(Math.abs(r.diffMine)));
    setText('np-p-diffy', (r.diffYear >= 0 ? '+' : '−') + won(Math.abs(r.diffYear)));
    setText('np-p-year', won(r.annualMine));
    setText('np-p-note', '연금보험료는 10원 미만 단수를 버립니다(국민연금법 제117조). 2026년 비교는 같은 기준소득월액에 9.5%(사업장 각 4.75%)를 적용한 값입니다. ' +
      '상·하한(410,000~6,590,000원)은 2026.7.~2027.6. 적용 고시이며, 2027년 7월부터 적용할 상·하한은 2027년 3월 말까지 새로 고시됩니다.');

    var lowRow = $('np-p-lowrow'), lowPayRow = $('np-p-lowpayrow');
    if (lowRow && lowPayRow) {
      if (r.lowChecked && r.lowEligible) {
        lowRow.hidden = false; lowPayRow.hidden = false;
        setText('np-p-low', '−' + won(r.lowSupport) + ' (50%)');
        setText('np-p-lowpay', won(r.lowNet));
      } else {
        lowRow.hidden = true; lowPayRow.hidden = true;
      }
    }
    var youthRow = $('np-p-youthrow');
    if (youthRow) {
      if (r.youthChecked) { youthRow.hidden = false; setText('np-p-youth', won(r.youthAmount) + ' (1회)'); }
      else youthRow.hidden = true;
    }

    /* 체크리스트 */
    var checks = [];
    function check(k, text) { checks.push({ k: k, text: text }); }

    if (r.hitHigh) {
      check('note', '입력한 소득 ' + won(r.income) + '이 상한 6,590,000원을 넘어, <b>상한액 6,590,000원</b>을 기준소득월액으로 적용했습니다(시행령 제5조 제5항). 소득이 더 늘어도 보험료는 늘지 않습니다.');
    } else if (r.hitLow) {
      check('note', '입력한 소득 ' + won(r.income) + '이 하한 410,000원보다 낮아, <b>하한액 410,000원</b>을 기준소득월액으로 적용했습니다(시행령 제5조 제5항).');
    } else {
      check('ok', '월 소득에서 천원 미만을 버린 <b>' + won(r.base) + '</b>이 기준소득월액입니다(하한 410,000원 ~ 상한 6,590,000원 범위).');
    }

    if (r.year === 2027) {
      check('ok', '2027년 1월 1일부터 보험료율이 <b>10%</b>로 오릅니다. ' + (r.type === 'employee'
        ? '사업장가입자는 기여금(본인) 5%와 사용자 부담금 5%를 절반씩 냅니다(국민연금법 부칙 제4조, 법률 제20903호).'
        : '지역가입자·임의가입자·임의계속가입자는 전액 본인이 10%를 냅니다(국민연금법 부칙 제4조, 법률 제20903호).'));
    } else {
      check('note', '2026년 보험료율은 <b>9.5%</b>(사업장 각 4.75%)입니다. 2027년 1월 1일부터 10%로 오릅니다.');
    }

    check('note', '현재 상·하한(410,000~6,590,000원)은 <b>2026.7.1.~2027.6.30.</b> 적용분입니다(보건복지부고시 제2026-31호). 2027년 7월부터 적용할 상·하한은 2027년 3월 말까지 새로 고시됩니다(시행령 제5조 제3·4항).');

    if (r.type === 'region') {
      if (r.lowChecked && r.lowEligible) {
        check('ok', '저소득 지역가입자 보험료 50% 지원(기준소득월액 100만 원 미만, 재산세 과세표준 6억 원 미만, 사업소득 1,200만 원 미만, 이자·배당 등 370만 원 미만)을 반영해 월 지원액 <b>' + won(r.lowSupport) + '</b>, 본인 납부액 <b>' + won(r.lowNet) + '</b>으로 계산했습니다. 생애 최대 12개월까지 지원됩니다(보건복지부고시 제2026-313호).');
      } else if (r.lowChecked && !r.lowEligible) {
        check('no', '저소득 지역가입자 지원은 <b>기준소득월액 100만 원 미만</b>인 지역가입자가 대상입니다. 지금 입력값(기준소득월액 ' + won(r.base) + ')은 대상이 아닙니다.');
      } else if (r.base < LOW_INCOME_LIMIT) {
        check('note', '기준소득월액이 100만 원 미만입니다. 재산·소득 요건을 갖추면 <b>저소득 지역가입자 보험료 50% 지원</b>을 신청할 수 있습니다 — 왼쪽 체크를 켜면 지원 후 납부액을 계산합니다.');
      } else {
        check('note', '저소득 지역가입자 보험료 50% 지원은 기준소득월액 100만 원 미만이고 재산·소득 요건을 갖춘 지역가입자가 대상입니다(고시 제2026-313호).');
      }
    } else {
      check('note', '사업장가입자는 본인 부담분(5%)만 소득공제 대상이고, 사업주 부담분(5%)은 근로자 소득공제 대상이 아닙니다.');
    }

    if (r.youthChecked) {
      check('ok', '청년 생애 첫 연금보험료 지원 — 2027년 1월 1일부터 18세가 되는 2009년생부터 1회 한정으로 신청일이 속한 달의 기준소득월액 하한액(410,000원)에 대한 보험료 <b>' + won(r.youthAmount) + '</b>를 국가가 지원합니다. 납부 이력이 있으면 1개월을 가입기간에 추가 산입합니다(국민연금법 제100조의5). 18~26세 사이 본인·부모·후견인이 신청할 수 있습니다.');
    } else {
      check('note', '2009년생 이후 18세가 되는 청년은 18~26세 사이에 신청하면 생애 첫 1개월분 연금보험료(2027년 상반기 기준 41,000원)를 1회 지원받습니다(국민연금법 제100조의5, 2026.10.1.부터 사전신청).');
    }

    check('ok', '본인 부담 연 <b>' + won(r.annualMine) + '</b>은 해당 과세기간 종합소득금액에서 전액 소득공제(연금보험료공제)됩니다(소득세법 제51조의3). 배우자·부양가족 명의의 보험료는 공제되지 않습니다.');
    check('note', '보험료율은 매년 1월 1일에 오릅니다 — 2028년 10.5%, 2029년 11% … 2033년 13%(사업장 각 6.5%). 사업장가입자 적용 여부(월 소정근로시간 등)는 국민연금공단(1355)에 확인하세요.');

    var ul = $('np-checks');
    if (ul) {
      ul.innerHTML = checks.map(function (c) {
        var mark = c.k === 'ok' ? '확인' : (c.k === 'no' ? '제외' : '주의');
        return '<li class="is-' + c.k + '"><span class="m">' + mark + '</span><span>' + c.text + '</span></li>';
      }).join('');
    }
  }

  /* ---------- 초기화·복사 ---------- */
  var DEFAULTS = null;
  function snapshotDefaults() {
    DEFAULTS = {};
    var ids = ['np-year', 'np-type', 'np-income'];
    for (var i = 0; i < ids.length; i++) { var el = $(ids[i]); if (el) DEFAULTS[ids[i]] = el.value; }
    DEFAULTS['np-low'] = checked('np-low');
    DEFAULTS['np-youth'] = checked('np-youth');
  }
  function resetAll() {
    if (!DEFAULTS) return;
    var ids = ['np-year', 'np-type', 'np-income'];
    for (var i = 0; i < ids.length; i++) { var el = $(ids[i]); if (el) el.value = DEFAULTS[ids[i]]; }
    var c1 = $('np-low'); if (c1) c1.checked = !!DEFAULTS['np-low'];
    var c2 = $('np-youth'); if (c2) c2.checked = !!DEFAULTS['np-youth'];
    render();
  }
  function copyResult() {
    var inp = readInputs();
    var r = compute(inp);
    var lines = [];
    lines.push('[국민연금 보험료 계산 — ' + r.year + '년]');
    lines.push('가입 유형: ' + TYPE_NAMES[r.type]);
    lines.push('월 소득: ' + won(r.income) + ' → 기준소득월액: ' + won(r.base) + (r.hitHigh ? ' (상한 적용)' : (r.hitLow ? ' (하한 적용)' : '')));
    lines.push('적용 보험료율: ' + pct(r.ratePct) + (r.type === 'employee' ? ' (본인 5% + 사업주 5%)' : ' (전액 본인)'));
    lines.push('월 보험료 합계: ' + won(r.monthly) + ' (본인 ' + won(r.mine) + (r.type === 'employee' ? ' + 사업주 ' + won(r.employer) : '') + ')');
    lines.push('2026년(9.5%) 본인 부담: ' + won(r.mine2026) + ' → 2027년: ' + won(r.mine2027) + ' (' + (r.diffMine >= 0 ? '+' : '−') + won(Math.abs(r.diffMine)) + '/월, ' + (r.diffYear >= 0 ? '+' : '−') + won(Math.abs(r.diffYear)) + '/년)');
    lines.push('연간 본인 부담(12개월): ' + won(r.annualMine));
    if (r.lowChecked && r.lowEligible) {
      lines.push('저소득 지역가입자 50% 지원: −' + won(r.lowSupport) + ' → 본인 납부 ' + won(r.lowNet));
    }
    if (r.youthChecked) {
      lines.push('청년 생애 첫 연금보험료 지원(1회): ' + won(r.youthAmount));
    }
    lines.push('※ 예상 참고용 · 화면 안에서만 계산 · 근거: 국민연금법 제88조·부칙 제4조(법률 제20903호), 시행령 제5조, 고시 제2026-31호');
    var txt = lines.join('\n');
    var msg = $('np-copy-msg');
    function done(ok) { if (msg) msg.textContent = ok ? '복사했습니다.' : '복사에 실패했습니다 — 결과를 길게 눌러 선택해 복사하세요.'; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(function () { done(true); }, function () { fallback(); });
    } else { fallback(); }
    function fallback() {
      try {
        var ta = document.createElement('textarea');
        ta.value = txt; ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        var ok = document.execCommand('copy');
        document.body.removeChild(ta); done(!!ok);
      } catch (e) { done(false); }
    }
  }

  /* ---------- 초기화 ---------- */
  function init() {
    snapshotDefaults();
    var ids = ['np-year', 'np-type', 'np-income', 'np-low', 'np-youth'];
    for (var k = 0; k < ids.length; k++) {
      var el = $(ids[k]); if (!el) continue;
      el.addEventListener('input', render);
      el.addEventListener('change', render);
    }
    var cb = $('np-copy'); if (cb) cb.addEventListener('click', copyResult);
    var rb = $('np-reset'); if (rb) rb.addEventListener('click', resetAll);
    render();
  }

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
    else init();
  }

  /* QA 하네스용 (브라우저에서는 전역 오염 없음) */
  if (typeof window !== 'undefined') {
    window.__np = { compute: compute, baseIncome: baseIncome, premium: premium, floor10: floor10, won: won, parseNum: parseNum, readInputs: readInputs, render: render, RATES: RATES, LO: LO, HI: HI };
  }
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { compute: compute, baseIncome: baseIncome, premium: premium, floor10: floor10, won: won };
  }
})();
