/* =========================================================
   INSIGHT BRIEF — 의료비 세액공제 계산기 (medical-credit)
   · 입력: 총급여, 칸별 의료비(일반 / 본인·6세 이하·65세 이상·장애인·중증 /
           미숙아·선천성이상아 / 난임시술), 실손보험금·본인부담상한제 환급금,
           안경·콘택트렌즈(1명당 50만 원), 산후조리원(출산 1회당 200만 원)
   · 계산 순서: 실손보험금 차감 → 총급여 3% 문턱(1호→2호→3호→4호) →
                 일반 부양가족 700만 원 한도 → 공제율(15/20/30%)
   · 근거: 소득세법 제59조의4 제2항, 시행령 제118조의5 제1항,
           국세청 연말정산 안내(의료비 세액공제)
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CAP_G1 = 7000000;    /* 일반 부양가족 공제 대상 금액 연 한도 */
  var CAP_GLASS = 500000;  /* 안경·콘택트렌즈 1명당 연 한도 */
  var CAP_POST = 2000000;  /* 산후조리원 출산 1회당 한도 */
  var STANDARD_CREDIT = 130000; /* 표준세액공제(근로소득자) */

  var RATE = { 1: 0.15, 2: 0.15, 3: 0.20, 4: 0.30 };

  function $(id) { return document.getElementById(id); }
  function num(id) {
    var el = $(id);
    if (!el) return 0;
    var v = parseFloat(String(el.value).replace(/[^0-9.\-]/g, ''));
    return isFinite(v) && v > 0 ? v : 0;
  }
  function won(n) {
    n = Math.round(n || 0);
    return n.toLocaleString('ko-KR') + '원';
  }
  function manwon(n) {
    var v = Math.round((n || 0) / 10000);
    return v.toLocaleString('ko-KR') + '만 원';
  }
  function pct(r) { return Math.round(r * 100) + '%'; }
  function setKpi(id, text) { var el = $(id); if (el) el.textContent = text; }
  function setSub(id, text) { var el = $(id); if (el) el.textContent = text || ''; }
  function chip(id, cls, value, desc) {
    var box = $(id);
    if (!box) return;
    box.className = 'mc-req' + (cls ? ' ' + cls : '');
    box.querySelector('.v').textContent = value;
    box.querySelector('.d').textContent = desc || '';
  }

  /* ---------- 실손보험금 배분 ---------- */
  function allocate(total, groups, order) {
    var left = total, out = { 1: 0, 2: 0, 3: 0, 4: 0 };
    order.forEach(function (k) {
      var take = Math.min(left, groups[k]);
      if (take > 0) { out[k] = take; left -= take; }
    });
    return { ded: out, left: Math.max(0, left) };
  }

  function calc() {
    var gross = num('mc-gross');
    var thr = Math.round(gross * 0.03);

    var g = { 1: num('mc-g1'), 2: num('mc-g2'), 3: num('mc-g3'), 4: num('mc-g4') };

    /* 안경·콘택트렌즈, 산후조리원 한도 적용 */
    var glN = Math.floor(num('mc-gl-n'));
    var glAllow = Math.max(0, Math.min(num('mc-gl-amt'), glN * CAP_GLASS));
    var poN = Math.floor(num('mc-po-n'));
    var poAllow = Math.max(0, Math.min(num('mc-po-amt'), poN * CAP_POST));
    var glWho = ($('mc-gl-who') || {}).value || 'g2';
    var poWho = ($('mc-po-who') || {}).value || 'g2';
    if (glWho === 'g1') g[1] += glAllow; else g[2] += glAllow;
    if (poWho === 'g1') g[1] += poAllow; else g[2] += poAllow;

    /* 실손보험금·상한제 환급금 차감 */
    var mode = ($('mc-split') || {}).value || 'first1';
    var ded = { 1: 0, 2: 0, 3: 0, 4: 0 };
    var silsonUse = 0, silsonLeft = 0;
    if (mode === 'manual') {
      ded[1] = Math.min(num('mc-silson1'), g[1]);
      ded[2] = Math.min(num('mc-silson2'), g[2]);
      silsonUse = ded[1] + ded[2];
    } else {
      var order = mode === 'first2' ? [2, 1, 3, 4] : [1, 2, 3, 4];
      var res = allocate(num('mc-silson'), g, order);
      ded = res.ded;
      silsonLeft = res.left;
      silsonUse = num('mc-silson') - res.left;
    }

    var n = {
      1: Math.max(0, g[1] - ded[1]),
      2: Math.max(0, g[2] - ded[2]),
      3: Math.max(0, g[3] - ded[3]),
      4: Math.max(0, g[4] - ded[4])
    };

    /* 3% 문턱은 1호 → 2호 → 3호 → 4호 순서로 배분 (소득세법 제59조의4 제2항 각 호 단서) */
    var leftT = thr, d = { 1: 0, 2: 0, 3: 0, 4: 0 };
    [1, 2, 3, 4].forEach(function (k) {
      d[k] = Math.min(n[k], leftT);
      leftT -= d[k];
    });

    /* 700만 원 한도는 3%를 뺀 뒤 1호에 한 번 적용 */
    var base = {
      1: Math.min(Math.max(0, n[1] - d[1]), CAP_G1),
      2: Math.max(0, n[2] - d[2]),
      3: Math.max(0, n[3] - d[3]),
      4: Math.max(0, n[4] - d[4])
    };
    var credit = {
      1: Math.round(base[1] * RATE[1]),
      2: Math.round(base[2] * RATE[2]),
      3: Math.round(base[3] * RATE[3]),
      4: Math.round(base[4] * RATE[4])
    };
    var creditSum = credit[1] + credit[2] + credit[3] + credit[4];
    var total = Math.round(creditSum * 1.1);
    var baseSum = base[1] + base[2] + base[3] + base[4];
    var medSum = g[1] + g[2] + g[3] + g[4];

    /* 총급여가 비어 있으면 계산하지 않은 것으로 봅니다(문턱 0 으로 전액 공제되는 것처럼 보이지 않게). */
    if (gross <= 0) {
      base = { 1: 0, 2: 0, 3: 0, 4: 0 };
      credit = { 1: 0, 2: 0, 3: 0, 4: 0 };
      creditSum = 0; baseSum = 0; total = 0;
    }

    /* ---------- KPI ---------- */
    setKpi('mc-k-credit', won(creditSum));
    setSub('mc-k-credit-sub', creditSum > 0 ? '산출세액 한도 안에서 실제로 깎이는 소득세' : '공제 대상 금액이 없습니다');
    setKpi('mc-k-total', won(total));
    setSub('mc-k-total-sub', '소득세액의 10% 지방소득세 포함');
    setKpi('mc-k-base', won(baseSum));
    setSub('mc-k-base-sub', '문턱·한도 적용 후');
    setKpi('mc-k-thr', won(thr));
    setSub('mc-k-thr-sub', '');

    /* ---------- 단계 칩 ---------- */
    chip('mc-st-silson', silsonUse > 0 ? 'is-check' : 'is-pass',
      won(n[1] + n[2] + n[3] + n[4]),
      silsonUse > 0 ? '실손·환급금 ' + won(silsonUse) + ' 차감' : '차감할 실손보험금 없음');

    chip('mc-st-thr', leftT > 0 ? 'is-fail' : 'is-pass',
      won(thr - leftT),
      leftT > 0 ? '문턱 ' + won(leftT) + '을 못 채움' : '총급여 3% 문턱을 모두 채움');

    var capUse = n[1] - d[1];
    chip('mc-st-limit', capUse >= CAP_G1 ? 'is-check' : 'is-pass',
      capUse >= CAP_G1 ? '한도 도달' : '여유 ' + won(CAP_G1 - capUse),
      capUse >= CAP_G1 ? '일반 몫 ' + won(capUse) + ' 중 700만 원만 인정'
                       : '일반 몫 ' + won(capUse) + ' / 700만 원');

    var usedRates = [];
    if (base[1] > 0) usedRates.push('15%');
    if (base[2] > 0) usedRates.push('15%');
    if (base[3] > 0) usedRates.push('20%');
    if (base[4] > 0) usedRates.push('30%');
    chip('mc-st-rate', 'is-pass',
      usedRates.length ? usedRates.filter(function (v, i, a) { return a.indexOf(v) === i; }).join(' · ') : '—',
      '과세표준이 아니라 산출세액에서 뺍니다');

    /* ---------- 표 ---------- */
    var tbody = $('mc-break');
    if (tbody) {
      var rows = [
        ['1', '일반 부양가족 (15%, 700만 한도)', g[1], n[1], d[1], base[1], credit[1]],
        ['2', '본인·6세 이하·65세 이상·장애인·중증 (15%)', g[2], n[2], d[2], base[2], credit[2]],
        ['3', '미숙아·선천성이상아 (20%)', g[3], n[3], d[3], base[3], credit[3]],
        ['4', '난임시술비 (30%)', g[4], n[4], d[4], base[4], credit[4]]
      ];
      var html = rows.map(function (r) {
        var cls = r[5] > 0 ? ' class="is-now"' : '';
        return '<tr' + cls + '><td>' + r[1] + '</td>' +
          '<td class="num">' + won(r[2]) + '</td>' +
          '<td class="num">' + won(r[3]) + '</td>' +
          '<td class="num">' + (r[4] > 0 ? '−' + won(r[4]) : '—') + '</td>' +
          '<td class="num"><b>' + won(r[5]) + '</b></td>' +
          '<td class="num">' + pct(RATE[r[0]]) + '</td>' +
          '<td class="num"><b>' + won(r[6]) + '</b></td></tr>';
      }).join('');
      tbody.innerHTML = html +
        '<tr><td>합계</td><td class="num">' + won(medSum) + '</td>' +
        '<td class="num">' + won(n[1] + n[2] + n[3] + n[4]) + '</td>' +
        '<td class="num">−' + won(thr - leftT) + '</td>' +
        '<td class="num"><b>' + won(baseSum) + '</b></td>' +
        '<td class="num">—</td>' +
        '<td class="num"><b>' + won(creditSum) + '</b></td></tr>';
    }

    /* ---------- 판정 ---------- */
    var vBox = $('mc-verdict'), vMsg = $('mc-verdict-msg');
    if (vBox && vMsg) {
      vBox.className = 'vw-verdict ' + (creditSum > 0 ? 'is-pass' : 'is-fail');
      if (gross <= 0) {
        vMsg.innerHTML = '총급여를 넣어 주세요. 총급여의 3%가 공제 문턱이 됩니다.';
      } else if (medSum <= 0) {
        vMsg.innerHTML = '의료비를 넣어 주세요. 병원·약국에 낸 금액을 실손보험금을 빼기 전 금액으로 넣습니다.';
      } else if (creditSum <= 0) {
        vMsg.innerHTML = '세액공제액이 <b>0원</b>입니다. ' +
          (leftT > 0
            ? '실손보험금을 빼고 남은 의료비 ' + won(n[1] + n[2] + n[3] + n[4]) + '이 총급여 3% 문턱 ' + won(thr) + '에 미치지 못했습니다.'
            : '문턱은 채웠지만 공제 대상 금액이 남지 않았습니다.');
      } else {
        vMsg.innerHTML = '의료비 세액공제 <b>' + won(creditSum) + '</b>, 지방소득세를 포함하면 <b>' + won(total) +
          '</b>만큼 세금이 줄어듭니다. 낸 의료비 ' + won(medSum) + ' 가운데 공제 대상이 된 금액은 ' + won(baseSum) +
          '이고, 문턱 ' + won(thr) + '과 700만 원 한도를 적용한 결과입니다.';
      }
    }

    /* ---------- 체크리스트 ---------- */
    var list = $('mc-checks');
    if (list) {
      var items = [];
      if (gross > 0) {
        items.push(['is-note', '문턱',
          '총급여 ' + won(gross) + '의 3%는 <b>' + won(thr) + '</b>입니다. ' +
          (leftT > 0 ? '이 중 ' + won(leftT) + '은 채우지 못해 공제에 쓰이지 않았습니다.' : '문턱은 모두 채웠습니다.')]);
      }
      if (silsonUse > 0) {
        items.push(['is-note', '실손',
          '실손보험금·환급금 <b>' + won(silsonUse) + '</b>을 의료비에서 뺐습니다' +
          (silsonLeft > 0 ? ' (의료비보다 많아 ' + won(silsonLeft) + '은 반영되지 않음)' : '') +
          '. 보험금이 보전한 의료비를 낸 해의 의료비에서 빼야 합니다.']);
      }
      if (capUse >= CAP_G1) {
        items.push(['is-no', '한도',
          '일반 부양가족 몫이 700만 원 한도에 닿았습니다. ' + won(capUse - CAP_G1) +
          '은 공제에서 빠졌으니, 본인·6세 이하·65세 이상·장애인 몫으로 옮길 수 있는 지출이 있는지 확인하세요.']);
      } else if (capUse > 0) {
        items.push(['is-ok', '한도',
          '일반 부양가족 몫 ' + won(capUse) + '은 700만 원 한도 안에 들어옵니다(여유 ' + won(CAP_G1 - capUse) + ').']);
      }
      if (glAllow > 0 || poAllow > 0) {
        var parts = [];
        if (glAllow > 0) parts.push('안경·콘택트 ' + won(glAllow) + '(' + glN + '명 × 50만 원 한도)');
        if (poAllow > 0) parts.push('산후조리원 ' + won(poAllow) + '(' + poN + '회 × 200만 원 한도)');
        var cut = (num('mc-gl-amt') - glAllow) + (num('mc-po-amt') - poAllow);
        items.push(['is-note', '한도', parts.join(', ') + '을 의료비에 더했습니다' +
          (cut > 0 ? '. 항목 한도를 넘는 ' + won(cut) + '은 잘라냈습니다.' : '.')]);
      }
      if (creditSum > 0 && creditSum < STANDARD_CREDIT) {
        items.push(['is-no', '표준',
          '계산한 공제액이 표준세액공제 13만 원보다 작습니다. 다른 특별세액공제(보험료·교육비·기부금)를 신청하지 않는다면 표준세액공제 13만 원이 더 유리할 수 있습니다.']);
      } else {
        items.push(['is-note', '표준',
          '의료비 세액공제를 신청하면 표준세액공제 13만 원은 적용되지 않습니다. 보험료·교육비·기부금 공제와 합쳐 13만 원을 넘는지 확인하세요.']);
      }
      items.push(['is-note', '산출세액',
        '공제액은 그해 근로소득 산출세액을 넘을 수 없습니다(소득세법 제61조). 넘는 금액은 사라지고 다음 해로 넘어가지 않습니다.']);
      list.innerHTML = items.map(function (it) {
        return '<li class="' + it[0] + '"><span class="m">' + it[1] + '</span><span>' + it[2] + '</span></li>';
      }).join('');
    }

    /* ---------- 한도 패널 ---------- */
    var panel = $('mc-extra-panel');
    if (panel) {
      if (glN > 0 || poN > 0) {
        panel.hidden = false;
        setKpi('mc-panel-gl', glN > 0 ? won(glAllow) + ' / ' + won(num('mc-gl-amt')) : '해당 없음');
        setKpi('mc-panel-po', poN > 0 ? won(poAllow) + ' / ' + won(num('mc-po-amt')) : '해당 없음');
      } else {
        panel.hidden = true;
      }
    }

    /* ---------- 직접 입력 칸 표시 ---------- */
    var manual = $('mc-split-manual');
    if (manual) manual.hidden = (mode !== 'manual');
  }

  function bind() {
    var ids = ['mc-gross', 'mc-g1', 'mc-g2', 'mc-g3', 'mc-g4', 'mc-silson',
      'mc-split', 'mc-silson1', 'mc-silson2', 'mc-gl-n', 'mc-gl-amt', 'mc-gl-who',
      'mc-po-n', 'mc-po-amt', 'mc-po-who'];
    ids.forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', calc);
      el.addEventListener('change', calc);
    });
    calc();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', bind);
  } else {
    bind();
  }
})();
