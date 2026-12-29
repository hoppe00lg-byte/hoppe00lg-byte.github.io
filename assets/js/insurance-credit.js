/* =========================================================
   INSIGHT BRIEF — 보험료 세액공제 계산기 (insurance-credit)
   · 입력: 일반 보장성보험료 연간 합계, 장애인전용 보장성보험료 연간 합계
           (또는 월 납입액 × 납입 개월), 공제 요건 체크 6개,
           선택: 남은 산출세액, 다른 특별세액공제 합계
   · 계산: 일반 min(보험료, 1,000,000) × 12% + 장애인전용 min(보험료, 1,000,000) × 15%
           산출세액 한도(소득세법 제61조 제1항), 지방소득세 10% 포함 절감액,
           한도까지 남은 보험료와 추가 절세액, 표준세액공제 13만 원 비교
   · 근거: 소득세법 제59조의4 제1항(시행 2026.1.1., 법률 제21221호)·제50조·제61조,
           소득세법 시행령 제118조의4, 소득세법 시행규칙 제61조의3,
           국세청 연말정산 종합 안내, 국세상담센터 Q&A 37·41
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var LIMIT = 1000000;        /* 보험료별 연 한도 (일반·장애인전용 각각) */
  var RATE_GEN = 0.12;        /* 일반 보장성보험료 세액공제율 */
  var RATE_DIS = 0.15;        /* 장애인전용 보장성보험료 세액공제율 */
  var STD_CREDIT = 130000;    /* 근로소득자 표준세액공제 (소득세법 제59조의4 제9항) */
  var LOCAL_RATE = 0.10;      /* 지방소득세 = 소득세액의 10% (지방세법 제92조) */

  function $(id) { return document.getElementById(id); }
  function val(id) { var el = $(id); return el ? String(el.value === undefined || el.value === null ? '' : el.value).trim() : ''; }
  function chk(id) { var el = $(id); return !!(el && el.checked); }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function chip(id, cls, value, desc) {
    var box = $(id);
    if (!box) return;
    box.className = 'ic-req' + (cls ? ' ' + cls : '');
    box.querySelector('.v').textContent = value;
    box.querySelector('.d').textContent = desc || '';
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
  function manwonShort(n) {
    if (n >= 100000000) return (n / 100000000) + '억 원';
    if (n >= 10000 && n % 10000 === 0) return (n / 10000) + '만 원';
    return won(n);
  }
  function clampInt(v, lo, hi) {
    if (v === null || !isFinite(v)) return lo;
    v = Math.round(v);
    if (v < lo) return lo;
    if (v > hi) return hi;
    return v;
  }

  /* ---------- 한도·세액 계산 (순수 함수) ---------- */
  function calcCredit(input) {
    var gen = Math.max(0, Math.round(Number(input.gen) || 0));
    var dis = Math.max(0, Math.round(Number(input.dis) || 0));
    var basicOk = !!(input.ok1 && input.ok2 && input.ok3 && input.ok4 && input.ok5);
    var disOk = !!input.okd;

    var genCap = basicOk ? Math.min(gen, LIMIT) : 0;
    var genOver = basicOk ? Math.max(0, gen - LIMIT) : gen;
    var disCap = disOk ? Math.min(dis, LIMIT) : 0;
    var disOver = disOk ? Math.max(0, dis - LIMIT) : dis;

    var genCredit = Math.floor(genCap * 12 / 100);   /* 원 미만 버림, 정수 연산 */
    var disCredit = Math.floor(disCap * 15 / 100);
    var sum = genCredit + disCredit;

    /* 남은 산출세액(제61조 제1항) — 입력하지 않으면 한도 가정 안 함(null) */
    var tax = (input.tax === null || input.tax === undefined) ? null : Math.max(0, Math.round(input.tax));
    var cut = 0;
    if (tax !== null && sum > tax) cut = sum - tax;
    var applied = sum - cut;

    /* 지방소득세: 소득세 공제액의 10% 반올림 (지방세법 제92조) */
    var local = Math.round(applied / 10);
    var save = applied + local;

    /* 한도까지 남은 보험료와 추가 절세액 (실제 낸 보험료 기준)
       장애인전용 한도는 이미 장애인전용 보험료를 내고 있을 때만 '남은 한도'로 안내합니다. */
    var genLeft = basicOk ? Math.max(0, LIMIT - gen) : 0;
    var disLeft = (disOk && dis > 0) ? Math.max(0, LIMIT - dis) : 0;
    var addGen = Math.floor(genLeft * 12 / 100);
    var addDis = Math.floor(disLeft * 15 / 100);
    var addTotal = addGen + addDis;
    var leftBase = genLeft + disLeft;

    /* 표준세액공제 13만 원 비교 */
    var other = Math.max(0, Math.round(Number(input.other) || 0));
    var specialTotal = sum + other;
    var stdWins = specialTotal < STD_CREDIT;
    var stdGap = STD_CREDIT - specialTotal;

    return {
      gen: gen, dis: dis,
      basicOk: basicOk, disOk: disOk,
      genCap: genCap, genOver: genOver, disCap: disCap, disOver: disOver,
      genCredit: genCredit, disCredit: disCredit, sum: sum,
      tax: tax, cut: cut, applied: applied, local: local, save: save,
      genLeft: genLeft, disLeft: disLeft, addGen: addGen, addDis: addDis, addTotal: addTotal, leftBase: leftBase,
      other: other, specialTotal: specialTotal, stdWins: stdWins, stdGap: stdGap
    };
  }

  function readInputs() {
    var monthly = chk('ic-monthly');
    var gen = 0, dis = 0;
    if (monthly) {
      var mg = parseNum(val('ic-m-gen')) || 0;
      var md = parseNum(val('ic-m-dis')) || 0;
      var mm = clampInt(parseNum(val('ic-m-months')), 0, 12);
      gen = Math.max(0, mg) * mm;
      dis = Math.max(0, md) * mm;
    } else {
      gen = parseNum(val('ic-gen')) || 0;
      dis = parseNum(val('ic-dis')) || 0;
    }
    var tax = parseNum(val('ic-tax'));
    var other = parseNum(val('ic-other'));
    return {
      gen: gen, dis: dis,
      ok1: chk('ic-c1'), ok2: chk('ic-c2'), ok3: chk('ic-c3'), ok4: chk('ic-c4'), ok5: chk('ic-c5'), okd: chk('ic-cd'),
      tax: tax === null || tax < 0 ? null : tax,
      other: other === null || other < 0 ? 0 : other
    };
  }

  /* ---------- 화면 갱신 ---------- */
  function render() {
    var box = $('ic-calc');
    if (!box) return;

    var monthly = chk('ic-monthly');
    var af = $('ic-annual-fields'), mf = $('ic-monthly-fields');
    if (af && mf) {
      af.hidden = monthly;
      mf.hidden = !monthly;
    }

    var r = calcCredit(readInputs());

    /* KPI */
    setText('ic-k-total', won(r.applied));
    setText('ic-k-total-sub', r.cut > 0 ? ('산출세액 한도로 ' + won(r.cut) + ' 잘림') : '일반 12% + 장애인전용 15%');
    setText('ic-k-save', won(r.save));
    setText('ic-k-save-sub', '소득세 공제액의 10%(지방소득세) 포함');
    setText('ic-k-base', won(r.genCap + r.disCap));
    setText('ic-k-base-sub', '한도 초과 ' + won(r.genOver + r.disOver) + ' 제외');
    setText('ic-k-left', r.addTotal > 0 ? won(r.addTotal) : '0원');
    setText('ic-k-left-sub', r.leftBase > 0 ? ('한도까지 남은 보험료 ' + won(r.leftBase)) : '한도 모두 채움');

    /* 단계 칩 4개 */
    if (!r.basicOk) {
      chip('ic-st-gen', 'is-fail', r.sum > 0 ? won(r.genCredit) : '0원', '요건 체크에서 빠진 항목이 있음');
    } else if (r.genCredit > 0) {
      chip('ic-st-gen', r.genOver > 0 ? 'is-check' : 'is-pass', won(r.genCredit),
        manwonShort(r.genCap) + ' × 12%' + (r.genOver > 0 ? ' · 한도 초과 ' + won(r.genOver) : ''));
    } else if (r.genLeft > 0) {
      chip('ic-st-gen', 'is-check', '0원', '한도까지 ' + won(r.genLeft) + ' 남음');
    } else {
      chip('ic-st-gen', '', '0원', '일반 보장성보험료 입력 없음');
    }

    if (!r.disOk) {
      chip('ic-st-dis', 'is-fail', r.dis > 0 ? '0원' : '0원', r.dis > 0 ? '장애인전용 요건 체크 필요' : '장애인전용 보험료 없음');
    } else if (r.disCredit > 0) {
      chip('ic-st-dis', r.disOver > 0 ? 'is-check' : 'is-pass', won(r.disCredit),
        manwonShort(r.disCap) + ' × 15%' + (r.disOver > 0 ? ' · 한도 초과 ' + won(r.disOver) : ''));
    } else if (r.disLeft > 0) {
      chip('ic-st-dis', 'is-check', '0원', '한도까지 ' + won(r.disLeft) + ' 남음');
    } else {
      chip('ic-st-dis', '', '0원', '장애인전용 보험료 입력 없음');
    }

    if (r.tax === null) {
      chip('ic-st-cap', 'is-check', '미입력', '남은 산출세액을 넣으면 제61조 한도를 반영');
    } else if (r.cut > 0) {
      chip('ic-st-cap', 'is-fail', '-' + won(r.cut), '산출세액 ' + won(r.tax) + '을 넘어 초과분 공제 불가');
    } else {
      chip('ic-st-cap', 'is-pass', '제한 없음', '남은 산출세액 ' + won(r.tax) + ' 이내');
    }

    if (r.stdWins) {
      chip('ic-st-std', 'is-check', '표준세액공제 유리', '특별세액공제 합계 ' + won(r.specialTotal) + ' < 130,000원');
    } else if (r.stdGap === 0) {
      chip('ic-st-std', '', '동일', '특별세액공제 합계 130,000원');
    } else {
      chip('ic-st-std', 'is-pass', '특별세액공제 유리', '특별세액공제 합계 ' + won(r.specialTotal) + ' ≥ 130,000원');
    }

    /* 판정 문장 */
    var vbox = $('ic-verdict'), vmsg = $('ic-verdict-msg');
    if (vbox) vbox.className = 'vw-verdict' + (r.applied > 0 ? ' is-pass' : (r.sum === 0 ? ' is-fail' : ''));
    if (vmsg) {
      if (!r.basicOk && r.gen > 0) {
        vmsg.innerHTML = '요건 체크에서 빠진 항목이 있어 <b>일반 보장성보험료 세액공제는 0원</b>으로 계산했습니다. 빠진 요건을 확인하면 다시 계산합니다.';
      } else if (r.sum === 0) {
        vmsg.innerHTML = '입력한 보험료가 없거나 요건을 충족하지 않아 <b>보험료 세액공제는 0원</b>입니다. 다른 특별세액공제가 없다면 <b>표준세액공제 130,000원</b>이 적용될 수 있습니다.';
      } else {
        var msg = '일반 보장성 ' + won(r.genCap) + ' × 12% = <b>' + won(r.genCredit) + '</b>, 장애인전용 ' + won(r.disCap) + ' × 15% = <b>' + won(r.disCredit) + '</b> → 소득세 세액공제 <b>' + won(r.applied) + '</b>, 지방소득세 포함 <b>' + won(r.save) + '</b>.';
        if (r.cut > 0) msg += ' 산출세액 한도로 ' + won(r.cut) + '이 공제되지 않습니다.';
        if (r.leftBase > 0) msg += ' 한도까지 남은 보험료는 ' + won(r.leftBase) + '(추가 절세 최대 ' + won(r.addTotal) + ', 2026-12-31까지 납부분).';
        vmsg.innerHTML = msg;
      }
    }

    /* 산정 내역 패널 */
    setText('ic-p-gen', won(r.gen));
    setText('ic-p-gen-cap', won(r.genCap));
    setText('ic-p-gen-over', won(r.genOver));
    setText('ic-p-gen-credit', won(r.genCredit));
    setText('ic-p-dis', won(r.dis));
    setText('ic-p-dis-cap', won(r.disCap));
    setText('ic-p-dis-credit', won(r.disCredit));
    setText('ic-p-sum', won(r.sum));
    setText('ic-p-save', won(r.save));
    setText('ic-p-cut', r.tax === null ? '미입력 (한도 없음 가정)' : (r.cut > 0 ? '-' + won(r.cut) : '0원'));
    setText('ic-p-std', r.stdWins ? ('표준세액공제 유리 (+' + won(r.stdGap) + ')') : (r.stdGap === 0 ? '동일' : '특별세액공제 유리 (+' + won(r.specialTotal - STD_CREDIT) + ')'));
    setText('ic-p-note', '지방소득세는 소득세 공제액의 10%로 어림했습니다(지자체 감면 미반영). ' +
      (r.tax === null ? '남은 산출세액을 입력하지 않아 제61조 한도는 적용하지 않았습니다. ' : '') +
      '표준세액공제 비교는 특별소득공제(건강보험료 등)·월세액 세액공제를 받지 않는다는 전제의 단순 비교입니다.');

    /* 내역 표 */
    var tb = $('ic-break');
    if (tb) {
      if (r.gen === 0 && r.dis === 0) {
        tb.innerHTML = '<tr><td>—</td><td>—</td><td>—</td><td>—</td><td class="num">—</td></tr>';
      } else {
        var rows = '';
        rows += '<tr><td>일반 보장성보험료</td><td class="num">' + won(r.gen) + '</td><td class="num">' + won(r.genCap) + '</td><td class="num">12%</td><td class="num">' + won(r.genCredit) + '</td></tr>';
        rows += '<tr><td>장애인전용 보장성보험료</td><td class="num">' + won(r.dis) + '</td><td class="num">' + won(r.disCap) + '</td><td class="num">15%</td><td class="num">' + won(r.disCredit) + '</td></tr>';
        if (r.cut > 0) rows += '<tr><td>산출세액 한도 차감</td><td class="num">—</td><td class="num">—</td><td class="num">—</td><td class="num neg">-' + won(r.cut) + '</td></tr>';
        rows += '<tr class="is-now"><td>소득세 세액공제 합계</td><td class="num">' + won(r.gen + r.dis) + '</td><td class="num">' + won(r.genCap + r.disCap) + '</td><td class="num">—</td><td class="num"><b>' + won(r.applied) + '</b></td></tr>';
        rows += '<tr><td>지방소득세 포함 절감액</td><td class="num">—</td><td class="num">—</td><td class="num">+10%</td><td class="num"><b>' + won(r.save) + '</b></td></tr>';
        tb.innerHTML = rows;
      }
    }

    /* 체크리스트 */
    var checks = [];
    function check(k, text) { checks.push({ k: k, text: text }); }

    if (!r.basicOk) {
      var miss = [];
      if (!readInputs().ok1) miss.push('근로소득자 여부');
      if (!readInputs().ok2) miss.push('피보험자=본인·기본공제대상자');
      if (!readInputs().ok3) miss.push('만기환급금 조건');
      if (!readInputs().ok4) miss.push('공제대상 표시');
      if (!readInputs().ok5) miss.push('실질 부담');
      check('no', '요건 체크에서 빠진 항목(' + miss.join(', ') + ')이 있어 일반 보장성보험료 세액공제를 0원으로 계산했습니다. 「소득세법」 제59조의4 제1항.');
    } else if (r.gen > 0) {
      if (r.genOver > 0) check('note', '일반 보장성보험료 ' + won(r.gen) + ' 중 연 100만 원 한도를 넘는 ' + won(r.genOver) + '은(는) 공제 대상에서 빠집니다. 최대 세액공제는 120,000원입니다.');
      else check('ok', '일반 보장성보험료 ' + won(r.gen) + ' × 12% = ' + won(r.genCredit) + '. 연 100만 원 한도 이내입니다.');
      if (r.genLeft > 0) check('note', '일반 한도까지 ' + won(r.genLeft) + ' 남았습니다. 2026-12-31까지 더 내면 최대 ' + won(r.addGen) + '을 더 줄일 수 있습니다(12%).');
      else check('note', '일반 보장성 한도(연 100만 원)를 채웠습니다. 보험료를 더 내도 공제액은 늘지 않습니다.');
    } else {
      check('note', '일반 보장성보험료 합계가 0원입니다. 실손·자동차·암·생명보험료 중 낸 금액을 넣어 보세요.');
    }

    if (r.dis > 0) {
      if (!r.disOk) check('no', '장애인전용 보험 요건 체크가 빠져 장애인전용 보장성보험료 ' + won(r.dis) + '을(를) 0원으로 계산했습니다.');
      else {
        if (r.disOver > 0) check('note', '장애인전용 보험료 ' + won(r.dis) + ' 중 한도 초과분 ' + won(r.disOver) + '은(는) 제외됩니다(별도 한도 연 100만 원·15%).');
        else check('ok', '장애인전용 보장성보험료 ' + won(r.dis) + ' × 15% = ' + won(r.disCredit) + '. 일반 한도와 별도로 연 100만 원까지 적용됩니다.');
        if (r.disLeft > 0) check('note', '장애인전용 한도까지 ' + won(r.disLeft) + ' 남아 있습니다(추가 절세 최대 ' + won(r.addDis) + ').');
      }
    } else {
      check('note', '장애인전용 보장성보험은 기본공제대상자 중 장애인을 피보험자·수익자로 하고 계약·납입영수증에 \'장애인전용 보험\'으로 표시된 계약만 해당합니다.');
    }

    if (r.cut > 0) check('no', '세액공제 합계 ' + won(r.sum) + '이 남은 산출세액 ' + won(r.tax) + '을 넘어 초과분 ' + won(r.cut) + '은(는) 공제되지 않고 사라집니다(제61조 제1항).');
    else if (r.tax !== null && r.sum > 0) check('ok', '세액공제 합계 ' + won(r.sum) + '이 남은 산출세액 ' + won(r.tax) + ' 이내라 전액 공제됩니다.');

    if (r.stdWins) check('note', '보험료 세액공제 + 다른 특별세액공제(' + won(r.specialTotal) + ')가 표준세액공제 130,000원보다 적습니다. 표준세액공제는 특별소득공제(건강보험료 등)·월세액 세액공제를 신청하지 않을 때 적용됩니다.');
    else check('ok', '보험료 세액공제 + 다른 특별세액공제(' + won(r.specialTotal) + ')가 표준세액공제 130,000원보다 유리합니다.');

    check('note', '보험료는 실제 납부한 날이 속하는 연도에 공제합니다. 2026년 몫은 2026-12-31까지 납부해야 하며, 12월분을 2027년 1월에 내면 2027년 귀속입니다.');
    check('note', '홈택스 연말정산 간소화 서비스는 2027-01-15 개통 예정입니다. 간소화 자료에 없는 보험료는 보험사에서 보험료납입증명서(공제대상 표시)를 발급받아 회사에 제출하세요.');

    var ul = $('ic-checks');
    if (ul) {
      ul.innerHTML = checks.map(function (c) {
        var mark = c.k === 'ok' ? '확인' : (c.k === 'no' ? '제외' : '주의');
        return '<li class="is-' + c.k + '"><span class="m">' + mark + '</span><span>' + c.text + '</span></li>';
      }).join('');
    }
  }

  function bind() {
    var box = $('ic-calc');
    if (!box) return;
    var els = box.querySelectorAll('input, select');
    for (var i = 0; i < els.length; i++) {
      els[i].addEventListener('input', render);
      els[i].addEventListener('change', render);
    }
    render();
  }

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
    else bind();
  }

  /* QA 하네스용 (브라우저에서는 전역 오염 없음) */
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
      LIMIT: LIMIT, RATE_GEN: RATE_GEN, RATE_DIS: RATE_DIS, STD_CREDIT: STD_CREDIT,
      calcCredit: calcCredit, won: won, parseNum: parseNum
    };
  }
})();
