/* =========================================================
   INSIGHT BRIEF — 프리랜서 원천징수 계산기 2027 (freelance-withholding)
   · 입력: 지급액, 대금 지급일, 소득 유형
   · 계산: 2027.1.1 이후 지급분 원칙 2%(지방세 포함 2.2%),
           의료보건 용역·보험모집인·방문판매·후원방문판매·음료품 계약배달 3%(3.3%),
           외국인 직업운동가 20%(22%), 기타소득(제21조 제1항 제19호) 지급액의 8.8%
           2026.12.31 이전 지급분은 종전 3%(3.3%) 등
   · 근거: 소득세법 제129조 제1항 제3호(시행 2027.1.1., 법률 제22151호, 2026.12.22. 공포),
           부칙 제16조(시행 이후 지급분부터), 제127조·제128조·제164조·제164조의3·제86조,
           소득세법 시행령 제184조, 지방세법 제103조의13(소득세의 10%)
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var NEW_FROM = '2027-01-01';
  var LOCAL_DIV = 10;   /* 지방소득세 = 원천징수 소득세의 10% (지방세법 제103조의13) */

  /* 소득 유형별 원천징수세율 (basis point, 100bp = 1%) */
  var TYPES = {
    general:   { old: 300,  neo: 200,  pctOld: 3,  pctNew: 2,  name: '일반 인적용역 사업소득', keep: false, base: 100 },
    medical:   { old: 300,  neo: 300,  pctOld: 3,  pctNew: 3,  name: '의료보건 용역',        keep: true,  base: 100 },
    insurance: { old: 300,  neo: 300,  pctOld: 3,  pctNew: 3,  name: '보험모집인 모집수당',  keep: true,  base: 100 },
    visit:     { old: 300,  neo: 300,  pctOld: 3,  pctNew: 3,  name: '방문판매·후원방문판매 수당', keep: true, base: 100 },
    beverage:  { old: 300,  neo: 300,  pctOld: 3,  pctNew: 3,  name: '음료품 계약배달 판매수당', keep: true, base: 100 },
    athlete:   { old: 2000, neo: 2000, pctOld: 20, pctNew: 20, name: '외국인 직업운동가',    keep: true,  base: 100 },
    other:     { old: 2000, neo: 2000, pctOld: 20, pctNew: 20, name: '기타소득 (일시적 인적용역)', keep: true, base: 40 }
  };

  function $(id) { return document.getElementById(id); }
  function val(id) { var el = $(id); return el ? String(el.value === undefined || el.value === null ? '' : el.value).trim() : ''; }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function chip(id, cls, value, desc) {
    var box = $(id);
    if (!box) return;
    box.className = 'fw-req' + (cls ? ' ' + cls : '');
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
  function pct(v) {
    var t = (Math.round(v * 100) / 100).toString();
    return t + '%';
  }
  function isNewDate(d) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(d || '')) return null;
    return d >= NEW_FROM;
  }

  /* ---------- 원천징수 계산 (순수 함수) ---------- */
  function calcOne(amount, typeKey, newRule) {
    var t = TYPES[typeKey] || TYPES.general;
    var bp = newRule ? t.neo : t.old;
    var base = t.base === 100 ? amount : Math.floor(amount * t.base / 100); /* 기타소득: 소득금액 40% */
    var tax = Math.floor(base * bp / 10000);
    var local = Math.floor(tax / LOCAL_DIV);
    var total = tax + local;
    var net = amount - total;
    return { bp: bp, base: base, tax: tax, local: local, total: total, net: net };
  }

  function calc(input) {
    var amount = Math.max(0, Math.round(Number(input.amount) || 0));
    var typeKey = TYPES[input.type] ? input.type : 'general';
    var t = TYPES[typeKey];
    var nd = isNewDate(input.date);
    var newRule = nd === null ? true : nd;
    var cur = calcOne(amount, typeKey, newRule);
    var old = calcOne(amount, typeKey, false);
    var diff = old.total - cur.total;
    var effRate = amount > 0 ? cur.total / amount * 100 : 0;
    var pctRate = newRule ? t.pctNew : t.pctOld;
    return {
      amount: amount, typeKey: typeKey, type: t,
      date: input.date || '', dateValid: nd !== null, newRule: newRule,
      pctRate: pctRate, bp: cur.bp, base: cur.base,
      tax: cur.tax, local: cur.local, total: cur.total, net: cur.net,
      oldTax: old.tax, oldLocal: old.local, oldTotal: old.total, oldNet: old.net,
      diff: diff, effRate: effRate
    };
  }

  function readInputs() {
    var amt = parseNum(val('fw-amount'));
    return { amount: amt === null || amt < 0 ? 0 : amt, date: val('fw-paydate'), type: val('fw-type') || 'general' };
  }

  /* ---------- 화면 갱신 ---------- */
  function render() {
    var box = $('fw-calc');
    if (!box) return;

    var r = calc(readInputs());

    /* KPI */
    setText('fw-k-total', won(r.total));
    setText('fw-k-total-sub', '소득세 ' + won(r.tax) + ' + 지방소득세 ' + won(r.local));
    setText('fw-k-net', won(r.net));
    setText('fw-k-net-sub', '지급액 ' + won(r.amount) + ' − 원천징수 ' + won(r.total));
    if (r.diff > 0) {
      setText('fw-k-diff', '+' + won(r.diff));
      setText('fw-k-diff-sub', '2026년(' + won(r.oldTotal) + ')보다 덜 뗌');
    } else if (r.diff === 0 && r.newRule && r.typeKey === 'general') {
      setText('fw-k-diff', '0원');
      setText('fw-k-diff-sub', '2026년 세율과 같음');
    } else {
      setText('fw-k-diff', '0원');
      setText('fw-k-diff-sub', r.newRule ? '세율이 바뀌지 않는 소득' : '2026년 세율 적용 중');
    }
    setText('fw-k-eff', pct(r.effRate));
    setText('fw-k-eff-sub', '소득세 ' + r.pctRate + '% + 지방소득세 10%');

    /* 단계 칩 4개 */
    if (r.typeKey === 'other') {
      chip('fw-st-rate', '', '소득금액 20%', '지급액의 40% 기준 · 개정 없음 (제21조 제1항 제19호)');
    } else if (r.typeKey === 'athlete') {
      chip('fw-st-rate', '', '20%', '외국인 직업운동가 · 개정 없음 (다목)');
    } else if (!r.newRule) {
      chip('fw-st-rate', 'is-check', '3%', '지급일이 2026년 12월 31일 이전 · 종전 세율');
    } else if (r.type.keep) {
      chip('fw-st-rate', 'is-check', '3% 유지', '제129조 제1항 제3호 가목·나목 · 2027년에도 3%');
    } else {
      chip('fw-st-rate', 'is-pass', '2%', '제129조 제1항 제3호 본문 · 3%에서 인하');
    }

    chip('fw-st-tax', r.tax > 0 ? 'is-pass' : '', won(r.tax),
      r.typeKey === 'other' ? ('소득금액 ' + won(r.base) + ' × 20%') : ('지급액 ' + won(r.amount) + ' × ' + r.pctRate + '%'));

    chip('fw-st-local', r.local > 0 ? 'is-pass' : '', won(r.local),
      '소득세의 10% (지방세법 제103조의13)');

    if (!r.dateValid) {
      chip('fw-st-date', 'is-check', '미입력', '지급일을 넣으면 2026/2027 세율을 가립니다 (2027년 기준으로 계산)');
    } else if (r.newRule) {
      chip('fw-st-date', 'is-pass', '2027년 지급', r.date + ' · 2027.1.1. 이후 → 새 세율');
    } else {
      chip('fw-st-date', 'is-check', '2026년 지급', r.date + ' · 2026.12.31. 이전 → 종전 세율');
    }

    /* 판정 문장 */
    var vbox = $('fw-verdict'), vmsg = $('fw-verdict-msg');
    if (vbox) vbox.className = 'vw-verdict' + (r.amount > 0 ? (r.diff > 0 ? ' is-pass' : '') : ' is-fail');
    if (vmsg) {
      if (r.amount <= 0) {
        vmsg.innerHTML = '지급액을 입력하면 원천징수세액과 실수령액을 계산합니다.';
      } else {
        var msg = (r.dateValid ? (r.date + ' 지급 ') : '') + won(r.amount) + ' (' + r.type.name + ') → 소득세 <b>' + won(r.tax) + '</b>' +
          (r.typeKey === 'other' ? ' (소득금액 ' + won(r.base) + ' × 20%)' : ' (' + r.pctRate + '%)') +
          ' + 지방소득세 <b>' + won(r.local) + '</b> = 원천징수 <b>' + won(r.total) + '</b>, 실수령 <b>' + won(r.net) + '</b>.';
        if (r.diff > 0) msg += ' 2026년 지급 기준(' + won(r.oldTotal) + ')보다 <b>' + won(r.diff) + ' 덜 뗍니다</b>.';
        else if (r.newRule && r.type.keep) msg += ' 이 소득은 2027년에도 세율이 그대로입니다.';
        else if (!r.newRule) msg += ' 2027년 1월 1일 이후 지급하면 2.2%(일반 인적용역)가 적용됩니다.';
        msg += ' 원천징수는 미리 내는 세금이며 최종 세액은 종합소득세 신고에서 정산합니다.';
        vmsg.innerHTML = msg;
      }
    }

    /* 산정 내역 패널 */
    setText('fw-p-amount', won(r.amount));
    setText('fw-p-date', r.dateValid ? r.date : '미입력');
    setText('fw-p-type', r.type.name);
    setText('fw-p-rate', r.typeKey === 'other' ? ('소득금액 20% · 지급액 기준 ' + pct(r.effRate)) : (r.pctRate + '% (지방세 포함 ' + pct(r.effRate) + ')'));
    setText('fw-p-tax', won(r.tax));
    setText('fw-p-local', won(r.local));
    setText('fw-p-total', won(r.total));
    setText('fw-p-net', won(r.net));
    setText('fw-p-old', won(r.oldTotal) + ' (2026년 세율)');
    setText('fw-p-diff', r.diff > 0 ? ('-' + won(r.diff) + ' (덜 뗌)') : '0원 (세율 동일)');
    setText('fw-p-note', '소득세·지방소득세 모두 원 미만 절사했습니다. 2026년 기준은 같은 지급액·같은 유형에 종전 세율(일반 3%)을 적용한 값입니다. ' +
      (r.dateValid ? '' : '지급일이 비어 있어 2027년 세율로 계산했습니다. '));

    /* 내역 표 — 2026 vs 2027 (일반 인적용역 기준) */
    var tb = $('fw-break');
    if (tb) {
      if (r.typeKey !== 'general' || r.amount <= 0) {
        tb.innerHTML = '<tr><td>' + (r.typeKey === 'general' ? '—' : r.type.name + ' — 일반 인적용역 비교표') + '</td><td class="num">—</td><td class="num">—</td><td class="num">—</td></tr>';
      } else {
        var gOldTax = Math.floor(r.amount * 300 / 10000), gOldLocal = Math.floor(gOldTax / 10), gOldTotal = gOldTax + gOldLocal;
        var gNewTax = Math.floor(r.amount * 200 / 10000), gNewLocal = Math.floor(gNewTax / 10), gNewTotal = gNewTax + gNewLocal;
        var rows = '';
        rows += '<tr><td>소득세</td><td class="num">' + won(gOldTax) + ' (3%)</td><td class="num">' + won(gNewTax) + ' (2%)</td><td class="num pos">' + won(gOldTax - gNewTax) + '</td></tr>';
        rows += '<tr><td>지방소득세 (소득세의 10%)</td><td class="num">' + won(gOldLocal) + '</td><td class="num">' + won(gNewLocal) + '</td><td class="num pos">' + won(gOldLocal - gNewLocal) + '</td></tr>';
        rows += '<tr class="is-now"><td>원천징수 합계</td><td class="num"><b>' + won(gOldTotal) + '</b></td><td class="num"><b>' + won(gNewTotal) + '</b></td><td class="num pos"><b>' + won(gOldTotal - gNewTotal) + '</b></td></tr>';
        rows += '<tr><td>프리랜서 실수령액</td><td class="num">' + won(r.amount - gOldTotal) + '</td><td class="num">' + won(r.amount - gNewTotal) + '</td><td class="num">+' + won(gOldTotal - gNewTotal) + '</td></tr>';
        tb.innerHTML = rows;
      }
    }

    /* 체크리스트 */
    var checks = [];
    function check(k, text) { checks.push({ k: k, text: text }); }

    if (!r.dateValid) {
      check('note', '지급일이 비어 있어 2027년 세율로 계산했습니다. 지급일을 넣으면 2026년/2027년 세율을 자동으로 가립니다.');
    } else if (r.newRule) {
      check('ok', '지급일 ' + r.date + '은 2027년 1월 1일 이후입니다. 소득세법 부칙 제16조에 따라 시행 이후 지급분부터 새 세율이 적용됩니다.');
    } else {
      check('note', '지급일 ' + r.date + '은 2026년 12월 31일 이전입니다. 종전 세율 3%(지방세 포함 3.3%)가 적용됩니다. 2027년 1월 1일 이후 지급하면 일반 인적용역은 2.2%입니다.');
    }

    if (r.typeKey === 'general') {
      if (r.newRule) check('ok', '일반 인적용역 사업소득 — 소득세 2%(지방소득세 0.2% 포함 2.2%)가 적용됩니다(소득세법 제129조 제1항 제3호 본문).');
      else check('ok', '일반 인적용역 사업소득 — 2026년 지급분은 소득세 3%(지방세 포함 3.3%)입니다.');
    } else if (r.typeKey === 'other') {
      check('note', '기타소득(일시적 인적용역)은 소득금액의 20%, 필요경비 60%를 인정하면 지급액의 8.8%입니다. 이번 개정은 원천징수대상 사업소득만 바꿨으므로 기타소득 세율은 그대로입니다(제129조 제1항 제6호 라목).');
    } else if (r.typeKey === 'athlete') {
      check('note', '외국인 직업운동가가 프로스포츠구단과 계약해 받는 소득은 20%(지방세 포함 22%) 그대로입니다(다목).');
    } else if (r.typeKey === 'medical') {
      check('note', '의료보건 용역은 3%가 유지됩니다(가목). 구체적 범위는 대통령령에 위임돼 있고, 2026-12-30 기준 시행 2027.1.1. 시행령 개정본은 확인되지 않아 의료기관 계약 프리랜서 의료인은 3%가 안전합니다.');
    } else {
      check('note', '3%가 유지되는 소득입니다(제129조 제1항 제3호 나목 — 보험모집인·방문판매·후원방문판매·음료품 계약배달). 2027년 지급분에도 3.3%입니다.');
    }

    if (r.tax > 0 && r.tax < 1000) {
      check('note', '소득세가 1,000원 미만입니다. 소액부징수(제86조) 대상 여부는 소득 종류에 따라 다르므로 지급 전 세무서(126) 확인이 안전합니다.');
    }

    if (r.amount > 0 && r.diff > 0) {
      check('ok', '같은 ' + won(r.amount) + '을 2026년에 지급하면 ' + won(r.oldTotal) + '을 뗐지만, 2027년 지급분은 ' + won(r.total) + '만 뗍니다(' + won(r.diff) + ' 차이).');
    }

    check('note', '원천징수는 기납부세액입니다. 2027년 지급분은 2028년 5월 종합소득세 신고 때 실제 소득·경비로 정산하므로, 덜 뗀 만큼 추가 납부가 늘거나 환급이 줄 수 있습니다.');
    check('note', '지급한 사업자는 지급일이 속하는 달의 다음 달 10일까지 원천세·지방소득세를 신고·납부합니다(제128조, 지방세법 제103조의13 제2항). 2027년 1월 지급분은 2027년 2월 10일까지입니다.');
    check('note', '간이지급명세서는 지급일이 속하는 달의 다음 달 말일까지 제출합니다(제164조의3). 2027년 1월 지급분은 2027년 2월 말일까지입니다.');

    var ul = $('fw-checks');
    if (ul) {
      ul.innerHTML = checks.map(function (c) {
        var mark = c.k === 'ok' ? '확인' : (c.k === 'no' ? '제외' : '주의');
        return '<li class="is-' + c.k + '"><span class="m">' + mark + '</span><span>' + c.text + '</span></li>';
      }).join('');
    }
  }

  function bind() {
    var box = $('fw-calc');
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
    module.exports = { TYPES: TYPES, calc: calc, calcOne: calcOne, won: won, parseNum: parseNum, isNewDate: isNewDate };
  }
})();
