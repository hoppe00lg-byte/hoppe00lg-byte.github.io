/* =========================================================
   INSIGHT BRIEF — 장기주택저당차입금 이자상환액 소득공제 계산기 (mortgage-interest)
   · 입력: 세대 주택 수(12/31 기준), 신청인(세대주·세대원), 차입 시기, 취득 당시 기준시가,
           등기일부터 3개월 이내 차입·채무자=소유자 여부, 상환기간(년), 고정금리 방식,
           비거치식 분할상환, 대출금액, 2026년 지급 이자상환액,
           주택청약종합저축 납입액, 주택임차차입금(전세대출) 원리금, 총급여, 한계세율,
           저당권 설정·차입 완료 시점(2026-12-31 이전 / 2027-01-01 이후)
   · 계산: 요건 판정 → 조건별 공제한도(600/800/1,000/1,500/1,800/2,000만 원)
           → 청약·전세대출 공제와 합산 한도 → 근로소득금액 한도 → 한계세율 절세액
   · 근거: 소득세법 제52조 제5항·제6항, 시행령 제112조 제8항·제9항·제10항,
           조세특례제한법 제87조 제2항·제5항, 소득세법 제47조·제55조,
           국세청 연말정산 안내(장기주택저당차입금 이자상환액 소득공제)
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var PRICE_CAP = {
    '2024': 600000000,  /* 2024.1.1 이후 차입 */
    '2019': 500000000,  /* 2019~2023 */
    '2014': 400000000,  /* 2014~2018 */
    '2013': 300000000,  /* 2013.12.31 이전 (국민주택규모) */
    '2011': 300000000   /* 2011.12.31 이전 차입 (국민주택규모, 종전 한도) */
  };
  var SAVE_PAY_CAP = 3000000;    /* 주택청약종합저축 공제 대상 납입 한도 (연 300만 원) */
  var SAVE_RATE = 0.4;           /* 납입액의 40% */
  var RENT_RATE = 0.4;           /* 주택임차차입금 원리금의 40% */
  var RENT_CAP = 4000000;        /* 제52조 제4항 + 조특법 제87조 제2항 합계 한도 400만 원 */
  var BASIC_DED = 1500000;       /* 본인 기본공제 (추정 과세표준 계산용) */
  var BRACKETS = [
    [14000000, 0.06], [50000000, 0.15], [88000000, 0.24], [150000000, 0.35],
    [300000000, 0.38], [500000000, 0.40], [1000000000, 0.42], [Infinity, 0.45]
  ];

  function $(id) { return document.getElementById(id); }
  function num(id) {
    var el = $(id);
    if (!el) return 0;
    var v = parseFloat(String(el.value).replace(/[^0-9.\-]/g, ''));
    return isFinite(v) && v > 0 ? v : 0;
  }
  function sel(id) { var el = $(id); return el ? el.value : ''; }
  function chk(id) { var el = $(id); return !!(el && el.checked); }
  function won(n) {
    n = Math.round(n || 0);
    return n.toLocaleString('ko-KR') + '원';
  }
  function man(n) {
    var v = Math.round((n || 0) / 10000);
    return v.toLocaleString('ko-KR') + '만 원';
  }
  function big(n) {
    n = Math.round(n || 0);
    var eok = Math.floor(n / 100000000), mw = Math.round((n % 100000000) / 10000);
    var out = '';
    if (eok > 0) out += eok.toLocaleString('ko-KR') + '억 ';
    if (mw > 0 || eok === 0) out += mw.toLocaleString('ko-KR') + '만 ';
    return out + '원';
  }
  function pct(r) { return Math.round(r * 100) + '%'; }
  function setKpi(id, text) { var el = $(id); if (el) el.textContent = text; }
  function setSub(id, text) { var el = $(id); if (el) el.textContent = text || ''; }
  function chip(id, cls, value, desc) {
    var box = $(id);
    if (!box) return;
    box.className = 'mi-req' + (cls ? ' ' + cls : '');
    box.querySelector('.v').textContent = value;
    box.querySelector('.d').textContent = desc || '';
  }

  /* ---------- 근로소득공제 (소득세법 제47조) ---------- */
  function earnedDeduction(g) {
    if (g <= 0) return 0;
    var d;
    if (g <= 5000000) d = g * 0.7;
    else if (g <= 15000000) d = 3500000 + (g - 5000000) * 0.4;
    else if (g <= 45000000) d = 7500000 + (g - 15000000) * 0.15;
    else if (g <= 100000000) d = 12000000 + (g - 45000000) * 0.05;
    else d = 14750000 + (g - 100000000) * 0.02;
    return Math.min(d, 20000000);
  }

  function bracketOf(taxable) {
    for (var i = 0; i < BRACKETS.length; i++) {
      if (taxable <= BRACKETS[i][0]) return BRACKETS[i][1];
    }
    return 0.45;
  }

  /* ---------- 조건별 공제한도 (소득세법 제52조 제5항 단서 · 제6항) ---------- */
  function allowance(when, term, fixed, nondef) {
    var res = { limit: 0, label: '', short: '' };

    if (when === '2011') {
      /* 2011.12.31 이전 차입 — 종전 규정과 개정 규정 중 유리한 것 (국세청 2025.1.20) */
      if (term >= 15) {
        if (fixed && nondef) {
          res.limit = 20000000; res.short = '고정금리+비거치식';
          res.label = '2011년 이전 차입 · 15년 이상 · 고정금리+비거치식 (2,000만 원)';
        } else if (fixed || nondef) {
          res.limit = 18000000; res.short = '고정금리 또는 비거치식';
          res.label = '2011년 이전 차입 · 15년 이상 · 고정금리 또는 비거치식 (1,800만 원)';
        } else if (term >= 30) {
          res.limit = 15000000; res.short = '종전 한도 30년 이상';
          res.label = '2011년 이전 차입 · 30년 이상 (종전 규정 1,500만 원 — 개정 800만 원보다 유리)';
        } else {
          res.limit = 10000000; res.short = '종전 한도 15~29년';
          res.label = '2011년 이전 차입 · 15년 이상 30년 미만 (종전 규정 1,000만 원 — 개정 800만 원보다 유리)';
        }
      } else if (term >= 10) {
        res.limit = 6000000; res.short = '종전 한도 15년 미만';
        res.label = '2011년 이전 차입 · 15년 미만 (종전 규정 600만 원)';
      } else {
        res.limit = 0; res.short = '10년 미만';
        res.label = '상환기간 10년 미만 — 장기주택저당차입금 요건에 해당하지 않아 공제 대상이 아닙니다';
      }
      return res;
    }

    /* 2012.1.1 이후 차입 — 2024.1.1 이후 지급 이자분 한도 */
    if (term >= 15) {
      if (fixed && nondef) {
        res.limit = 20000000; res.short = '고정금리+비거치식';
        res.label = '15년 이상 · 고정금리와 비거치식 분할상환 모두 해당 (제52조 제6항 제1호 — 2,000만 원)';
      } else if (fixed || nondef) {
        res.limit = 18000000; res.short = '고정금리 또는 비거치식';
        res.label = '15년 이상 · 고정금리 또는 비거치식 중 하나 (제52조 제6항 제2호 — 1,800만 원)';
      } else {
        res.limit = 8000000; res.short = '15년 이상 · 둘 다 아님';
        res.label = '15년 이상 · 고정금리·비거치식 모두 해당하지 않음 (제52조 제5항 단서 — 800만 원)';
      }
    } else if (term >= 10) {
      if (fixed || nondef) {
        res.limit = 6000000; res.short = '10~15년 미만 · 고정 또는 비거치';
        res.label = '10년 이상 15년 미만 · 고정금리 또는 비거치식 중 하나 (제52조 제6항 제3호 — 600만 원)';
      } else {
        res.limit = 0; res.short = '10~15년 미만 · 둘 다 아님';
        res.label = '10년 이상 15년 미만이면서 고정금리·비거치식 모두 해당하지 않음 — 해당 한도 규정이 없어 공제 대상이 아닙니다';
      }
    } else {
      res.limit = 0; res.short = '10년 미만';
      res.label = '상환기간 10년 미만 — 장기주택저당차입금 요건에 해당하지 않아 공제 대상이 아닙니다';
    }
    return res;
  }

  function calc() {
    var houses = sel('mi-houses') || '1';
    var who = sel('mi-who') || 'head';
    var livein = chk('mi-livein');
    var when = sel('mi-when') || '2024';
    var price = num('mi-price');
    var small = sel('mi-small') || 'yes';
    var within3m = chk('mi-3m');
    var owner = chk('mi-owner');
    var term = num('mi-term');
    var fixed = sel('mi-fixed') === 'yes';
    var nondef = sel('mi-nondef-sel') === 'yes';
    var loan = num('mi-loan');
    var interest = num('mi-int');
    var save = num('mi-save');
    var rent = num('mi-rent');
    var gross = num('mi-gross');
    var rateSel = sel('mi-rate') || 'auto';
    var legacy = sel('mi-legacy') || 'done';

    var priceCap = PRICE_CAP[when] || 600000000;
    var al = allowance(when, term, fixed, nondef);

    /* ---------- 요건 판정 ---------- */
    var fails = [];
    if (who === 'none') fails.push('근로소득이 있는 거주자(일용근로자 제외)만 받을 수 있습니다.');
    if (houses === '2') fails.push('12월 31일 현재 세대 구성원 보유 주택이 2주택 이상이면 공제하지 않습니다(제52조 제5항 제2호).');
    if (who === 'member' && !livein) fails.push('세대원은 세대원 본인 명의 주택에 실제 거주해야 공제받을 수 있습니다(제52조 제5항 제3호).');
    if (price > priceCap) fails.push('취득 당시 기준시가 ' + won(price) + '이 차입 시기별 한도 ' + won(priceCap) + '을 넘습니다.');
    if ((when === '2013' || when === '2011') && small === 'no') fails.push('2013년 이전 차입분은 국민주택규모(전용 85㎡ 이하, 읍·면 100㎡ 이하) 주택이어야 합니다.');
    if (!within3m) fails.push('소유권이전등기일(보존등기일)부터 3개월 이내에 차입해야 합니다(시행령 제112조 제8항 제2호). 다만 채무 인수는 이 요건을 적용하지 않습니다.');
    if (!owner) fails.push('대출 채무자가 그 저당권이 설정된 주택의 소유자여야 합니다(시행령 제112조 제8항 제3호).');
    if (al.limit === 0) fails.push(al.label);

    var eligible = fails.length === 0;

    /* ---------- 비거치식 연간 기준금액 ---------- */
    var nondefReq = 0;
    if (term > 0) nondefReq = loan * 0.7 / term; /* 상환월수 12개월 기준 */

    /* ---------- 합산 한도: 주택청약종합저축 · 주택임차차입금(전세대출) ---------- */
    var saveCredit = 0, saveWhy = '';
    if (save > 0) {
      if (!(houses === '0' && who === 'head' && gross > 0 && gross <= 70000000)) {
        saveWhy = '총급여 7,000만 원 이하·과세기간 중 무주택 세대주(또는 세대주의 배우자)만 대상이라 이 조건에서는 공제액 0원';
      } else {
        saveCredit = Math.round(Math.min(save, SAVE_PAY_CAP) * SAVE_RATE);
      }
    }
    var rentCredit = 0, rentWhy = '';
    if (rent > 0) {
      if (!(houses === '0' && who === 'head')) {
        rentWhy = '과세기간 종료일 현재 주택을 소유하지 않은 세대의 세대주(또는 공제를 받지 않는 경우 세대원)만 대상이라 이 조건에서는 공제액 0원';
      } else {
        rentCredit = Math.round(rent * RENT_RATE);
      }
    }
    var sum2 = Math.min(saveCredit + rentCredit, RENT_CAP); /* 제4항 + 제87조 제2항 합계 400만 원 한도 */
    if (saveCredit + rentCredit > RENT_CAP) {
      saveCredit = sum2 - Math.min(rentCredit, RENT_CAP);
      rentCredit = Math.min(rentCredit, RENT_CAP);
    }
    var remaining = Math.max(0, al.limit - sum2);

    /* ---------- 근로소득금액 · 한계세율 ---------- */
    var ework = earnedDeduction(gross);
    var eincome = Math.max(0, gross - ework);
    var taxable = Math.max(0, eincome - BASIC_DED);
    var rate = rateSel === 'auto' ? bracketOf(taxable) : (parseFloat(rateSel) / 100);
    if (gross <= 0 && rateSel === 'auto') rate = 0;

    /* ---------- 공제액 ---------- */
    var allowedByLimit = Math.min(interest, remaining);
    var allowed = eligible ? Math.min(allowedByLimit, eincome) : 0;
    var cutByIncome = eligible && allowedByLimit > eincome;
    var taxSave = Math.round(allowed * rate);
    var taxSaveTotal = taxSave + Math.round(taxSave * 0.1);

    /* ---------- KPI ---------- */
    setKpi('mi-k-limit', al.limit > 0 ? won(al.limit) : '0원');
    setSub('mi-k-limit-sub', al.limit > 0 ? al.short : '대출 조건상 한도 없음');
    setKpi('mi-k-ded', won(allowed));
    setSub('mi-k-ded-sub', eligible
      ? (interest > 0 ? '이자상환액 ' + won(interest) + ' 중 ' + Math.round(allowed / interest * 100) + '%' : '이자상환액을 넣어 주세요')
      : '요건 미충족 — 공제액 0원');
    setKpi('mi-k-tax', won(taxSave));
    setSub('mi-k-tax-sub', rate > 0 ? '한계세율 ' + pct(rate) + ' 적용' : '총급여 또는 세율을 넣어 주세요');
    setKpi('mi-k-total', won(taxSaveTotal));
    setSub('mi-k-total-sub', '소득세액의 10% 지방소득세 포함');

    /* ---------- 단계 칩 ---------- */
    var eligValue = eligible
      ? (houses === '0' ? '무주택 ' : '1주택 ') + (who === 'head' ? '세대주' : '세대원')
      : '요건 미충족';
    var eligDesc = eligible
      ? '기준시가 ' + big(price) + ' ≤ 한도 ' + big(priceCap) + ' · 3개월 내 차입 · 소유자 일치'
      : fails[0];
    chip('mi-st-elig', eligible ? 'is-pass' : 'is-fail', eligValue, eligDesc);

    chip('mi-st-limit', al.limit > 0 ? (eligible ? 'is-pass' : 'is-check') : 'is-fail',
      al.limit > 0 ? won(al.limit) : '공제 대상 아님',
      al.limit > 0 ? al.short : '조건별 한도 없음');

    chip('mi-st-combine',
      sum2 > 0 ? (remaining > 0 ? 'is-check' : 'is-fail') : 'is-pass',
      won(remaining),
      sum2 > 0
        ? '청약 ' + won(saveCredit) + ' + 전세대출 ' + won(rentCredit) + ' 차감 (합산 400만 한도)'
        : '합산해 차감할 청약·전세대출 공제 없음');

    chip('mi-st-rate', rate > 0 ? 'is-pass' : 'is-check',
      rate > 0 ? pct(rate) : '—',
      rate > 0 ? '추정 과세표준 ' + won(taxable) + ' · 근로소득공제 ' + won(ework) : '총급여를 넣어 주세요');

    /* ---------- 판정 문장 ---------- */
    var vBox = $('mi-verdict'), vMsg = $('mi-verdict-msg');
    if (vBox && vMsg) {
      vBox.className = 'vw-verdict ' + (eligible && allowed > 0 ? 'is-pass' : 'is-fail');
      if (!eligible) {
        vMsg.innerHTML = '<b>공제 대상이 아닙니다.</b> ' + fails.join(' ');
      } else if (interest <= 0) {
        vMsg.innerHTML = '요건은 모두 충족합니다. 2026년에 지급한 이자상환액을 넣으면 공제액과 절세액을 계산합니다.';
      } else if (remaining <= 0) {
        vMsg.innerHTML = '요건은 충족하지만, 같은 해에 받는 주택청약·전세대출 공제액이 합산 한도(' + won(al.limit) +
          ')를 모두 차지해 장기주택저당차입금 이자에서 공제에 쓸 수 있는 금액이 없습니다.';
      } else if (allowed <= 0) {
        vMsg.innerHTML = '근로소득금액이 공제액보다 작아 공제할 금액이 없습니다.';
      } else if (allowed < interest) {
        vMsg.innerHTML = '2026년 이자상환액 <b>' + won(interest) + '</b> 중 <b>' + won(allowed) +
          '</b>을 소득공제 합니다(한도 ' + won(al.limit) + (sum2 > 0 ? ' − 합산 차감 ' + won(sum2) : '') +
          (cutByIncome ? ', 근로소득금액 한도 적용' : '') + '). 한계세율 ' + pct(rate) + ' 기준으로 소득세 <b>' +
          won(taxSave) + '</b>, 지방소득세를 포함하면 <b>' + won(taxSaveTotal) + '</b>이 줄어듭니다.';
      } else {
        vMsg.innerHTML = '2026년 이자상환액 <b>' + won(interest) + '</b>을 그대로 소득공제 합니다(한도 ' + won(al.limit) + ' 안). ' +
          '한계세율 ' + pct(rate) + ' 기준으로 소득세 <b>' + won(taxSave) + '</b>, 지방소득세를 포함하면 <b>' +
          won(taxSaveTotal) + '</b>이 줄어듭니다.';
      }
    }

    /* ---------- 판정 내역 패널 ---------- */
    var pPrice = $('mi-panel-price');
    if (pPrice) {
      var priceOk = price > 0 && price <= priceCap;
      pPrice.textContent = big(price) + ' / 한도 ' + big(priceCap) + (priceOk ? ' — 통과' : (price > priceCap ? ' — 초과' : ' — 입력 필요'));
    }
    var pNondef = $('mi-panel-nondef');
    if (pNondef) {
      pNondef.textContent = !nondef
        ? '비거치식 미해당'
        : (nondefReq > 0
          ? won(nondefReq) + ' 이상 (대출 ' + big(loan) + ' × 70% ÷ ' + term + '년 × 12/12)'
          : '대출금액·상환기간을 넣으면 계산합니다');
    }
    var pSave = $('mi-panel-save');
    if (pSave) pSave.textContent = saveCredit > 0 ? won(saveCredit) + ' (납입액 × 40%, 납입 한도 300만 원)' : ('0원' + (saveWhy ? ' — ' + saveWhy : ''));
    var pRent = $('mi-panel-rent');
    if (pRent) pRent.textContent = rentCredit > 0 ? won(rentCredit) + ' (원리금 × 40%)' : ('0원' + (rentWhy ? ' — ' + rentWhy : ''));
    var pRemain = $('mi-panel-remain');
    if (pRemain) pRemain.textContent = won(remaining) + (sum2 > 0 ? ' (한도 ' + won(al.limit) + ' − 합산 ' + won(sum2) + ')' : '');
    var pBase = $('mi-panel-base');
    if (pBase) pBase.textContent = won(taxable) + ' (근로소득금액 ' + won(eincome) + ' − 150만 원)';
    var pLegacy = $('mi-panel-legacy');
    if (pLegacy) {
      pLegacy.innerHTML = legacy === 'done'
        ? '<b>2026년 12월 31일까지 저당권 설정·차입 완료</b> → 2027~2029년 과세기간에 지급한 이자는 종전 규정 적용(세대주는 거주 여부와 무관하게 공제). <b>2030년</b> 과세기간부터는 기존 대출에도 차입자 본인 실거주 요건이 적용됩니다.'
        : '<b>2027년 1월 1일 이후 저당권 설정·차입</b> → 2027년에 지급하는 이자부터 과세기간 종료일 현재 <b>차입자 본인이 해당 주택에 실제 거주</b>해야 공제됩니다(취학·질병의 요양·근무상 형편 등 대통령령으로 정하는 사유는 예외).';
    }

    /* ---------- 표 ---------- */
    var tbody = $('mi-break');
    if (tbody) {
      var eligCell = eligible ? '통과' : fails[0];
      var rows = [
        ['1. 공제 요건', (houses === '0' ? '무주택 ' : houses === '1' ? '1주택 ' : '2주택 ') + (who === 'head' ? '세대주' : who === 'member' ? '세대원' : '해당 없음') + ' · 기준시가 ' + big(price) + ' · 3개월 내 차입 ' + (within3m ? '예' : '아니오') + ' · 채무자=소유자 ' + (owner ? '예' : '아니오'), eligCell],
        ['2. 대출 조건', '상환기간 ' + term + '년 · 고정금리 ' + (fixed ? '해당' : '미해당') + ' · 비거치식 ' + (nondef ? '해당' : '미해당'), al.limit > 0 ? al.short : '한도 없음'],
        ['3. 적용 공제한도', al.label || '—', al.limit > 0 ? won(al.limit) : '0원'],
        ['4. 2026년 지급 이자상환액', '입력값', won(interest)],
        ['5. 합산 차감 (청약 + 전세대출 공제)', '청약 ' + won(saveCredit) + ' + 전세대출 ' + won(rentCredit) + ' (합계 400만 원 한도)', sum2 > 0 ? '−' + won(sum2) : '—'],
        ['6. 장기주택저당차입금에 남은 한도', '3 − 5', won(remaining)],
        ['7. 근로소득금액 한도', '총급여 ' + won(gross) + ' − 근로소득공제 ' + won(ework), won(eincome)],
        ['8. 올해 공제액', 'min(4, 6, 7) — 요건 미충족이면 0', '<b>' + won(allowed) + '</b>'],
        ['9. 한계세율', '추정 과세표준 ' + won(taxable) + (rateSel === 'auto' ? ' (자동)' : ' (직접 선택)'), rate > 0 ? pct(rate) : '—'],
        ['10. 절세액 (지방세 포함)', '소득세 ' + won(taxSave) + ' + 지방소득세 ' + won(taxSaveTotal - taxSave), '<b>' + won(taxSaveTotal) + '</b>']
      ];
      tbody.innerHTML = rows.map(function (r, i) {
        var cls = (i === 7 || i === 9) ? ' class="is-now"' : '';
        return '<tr' + cls + '><td>' + r[0] + '</td><td>' + r[1] + '</td><td class="num">' + r[2] + '</td></tr>';
      }).join('');
    }

    /* ---------- 체크리스트 ---------- */
    var list = $('mi-checks');
    if (list) {
      var items = [];
      if (!eligible) {
        items.push(['is-no', '요건', '공제 대상이 아닌 이유: ' + fails.join(' ')]);
      }
      if (eligible && who === 'member') {
        items.push(['is-note', '세대원', '세대원으로 공제를 받으려면 세대주가 근로소득이 없거나 주택임차차입금·장기주택저당·주택청약 공제를 받지 않아야 합니다. 세대원 본인 명의 주택에 실제 거주하는 경우만 가능합니다.']);
      }
      if (al.limit > 0 && term >= 15) {
        if (!(fixed && nondef)) {
          items.push(['is-note', '한도', '고정금리·비거치식 중 하나만 갖추면 1,800만 원, 둘 다 아니면 800만 원입니다. 대출 약정상 비중을 확인하고, 비거치식이면 매년 기준금액 ' + won(nondefReq) + ' 이상 원금을 갚아야 합니다.']);
        } else {
          items.push(['is-ok', '한도', '상환기간 15년 이상에 고정금리·비거치식 분할상환을 모두 갖춰 최대 한도 2,000만 원 구간입니다.']);
        }
      }
      if (eligible && interest > remaining && remaining > 0) {
        items.push(['is-check', '한도', '이자상환액 ' + won(interest) + '이 남은 한도 ' + won(remaining) + '을 넘어 ' + won(interest - remaining) + '은 공제되지 않습니다.']);
      }
      if (eligible && cutByIncome && allowedByLimit > eincome) {
        items.push(['is-no', '근로소득금액', '공제액은 근로소득금액 ' + won(eincome) + '을 넘을 수 없어(제52조 제8항) ' + won(allowedByLimit - eincome) + '은 잘렸습니다.']);
      }
      if (sum2 > 0) {
        items.push(['is-note', '합산 한도', '같은 해에 받는 청약 공제 ' + won(saveCredit) + '·전세대출 원리금 공제 ' + won(rentCredit) + '이 합산 한도에서 먼저 차감돼 장기주택저당차입금에 남은 한도는 ' + won(remaining) + '입니다.']);
      }
      if (eligible && rateSel === 'auto' && gross > 0) {
        items.push(['is-note', '세율', '한계세율 ' + pct(rate) + '는 총급여 ' + won(gross) + '에서 근로소득공제 ' + won(ework) + '과 본인 기본공제 150만 원만 뺀 추정 과세표준 ' + won(taxable) + '으로 계산했습니다. 다른 소득공제·세액공제가 있으면 실제 절세액은 달라집니다.']);
      }
      items.push(['is-' + (legacy === 'done' ? 'ok' : 'check'), '2027 실거주',
        legacy === 'done'
          ? '2026년 12월 31일까지 저당권 설정·차입을 마쳤다면 2027~2029년 지급 이자분은 종전 규정이 적용됩니다. 2030년 과세기간부터 기존 대출에도 실거주 요건이 적용됩니다.'
          : '2027년 1월 1일 이후 저당권 설정·차입이면 2027년 지급 이자부터 차입자 본인의 실거주가 요건입니다. 2026년 12월 31일 전에 저당권 설정과 차입을 모두 마치면 2027~2029년까지 종전 규정을 적용받습니다.']);
      items.push(['is-note', '신청', '연말정산 때 장기주택저당차입금 이자상환증명서(또는 간소화 자료 조회)·주민등록표등본·등기부등본 등을 제출합니다.']);
      list.innerHTML = items.map(function (it) {
        return '<li class="' + it[0] + '"><span class="m">' + it[1] + '</span><span>' + it[2] + '</span></li>';
      }).join('');
    }

    /* ---------- 조건부 입력 칸 표시 ---------- */
    var smallRow = $('mi-small-row');
    if (smallRow) smallRow.hidden = !(when === '2013' || when === '2011');
    var liveRow = $('mi-livein-row');
    if (liveRow) liveRow.hidden = (who !== 'member');
  }

  function bind() {
    var ids = ['mi-houses', 'mi-who', 'mi-livein', 'mi-when', 'mi-price', 'mi-small',
      'mi-3m', 'mi-owner', 'mi-term', 'mi-fixed', 'mi-nondef-sel', 'mi-loan', 'mi-int',
      'mi-save', 'mi-rent', 'mi-gross', 'mi-rate', 'mi-legacy'];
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
