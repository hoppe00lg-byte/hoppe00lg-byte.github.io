/* =========================================================
   INSIGHT BRIEF — 중소기업 취업자 소득세 감면 계산기 2027 (sme-tax-relief)
   · 입력: 과세연도, 근로자 유형, 근무지(시도·시군구 → 지방우대 권역), 취업일,
           생년월일·병역 기간(청년 판정), 총급여, 소득공제, 감면 대상 급여
   · 계산: 2026년 귀속 종전 기준(청년 90%·5년, 그 외 70%·3년),
           2027년 1월 1일 이후 소득부터 지방우대 권역별
            청년 90%·1권역 5년 / 2권역 6년 / 3권역 7년 / 4권역 10년,
            청년 외 3년·1권역 70% / 2권역 75% / 3권역 80% / 4권역 90%,
            과세기간별 200만 원 한도
            감면세액 = 종합소득산출세액 × (근로소득금액/종합소득금액) × (중소기업 급여/총급여) × 감면율
            (근로소득만 있으면 B/C = 1)
            근로소득세액공제 = 제59조 공제액 × [1 − 감면세액/산출세액] (시행령 제27조 제9항)
            표준세액공제 13만 원, 지방소득세 10%
   · 근거: 조세특례제한법 제30조(시행 2027.1.1., 법률 제22152호, 2026.12.22. 공포)
           부칙 제12조(적용례, 기존 취업자)
           조세특례제한법 시행령 제27조(제1~5항·제8항·제9항)
           소득세법 제47조(근로소득공제)·제55조(세율)·제59조(근로소득세액공제)·제59조의4 제9항(표준세액공제)
           행정안전부 고시 제2026-66호(지방우대지수 운영 및 관리 규정, 2026.11.3. 시행) 별표
           지방세법 제103조의13(개인지방소득세 10%)
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var NEW_START = '2027-01-01';
  var OLD_BASE = '2025-12-31';
  var CAP = 2000000;          /* 과세기간별 감면 한도 200만 원 (조특법 제30조 제1항) */
  var BASIC = 1500000;        /* 본인 기본공제 (소득세법 제50조) */
  var STD = 130000;           /* 표준세액공제 (제59조의4 제9항) */
  var PEN_RATE = 0.05;        /* 국민연금 근로자 5.0% (2027년, 10.0%의 절반) */
  var HI_RATE = 0.03595;      /* 건강보험 근로자 3.595% (2027년 7.19%의 절반) */

  /* 2027년 지방우대 권역별 감면 (조세특례제한법 제30조 제1항, 법률 제22152호) */
  var RATE_NON = [0.70, 0.75, 0.80, 0.90];   /* 청년 외 — 1~4권역 */
  var TERM_YOUTH = [5, 6, 7, 10];            /* 청년 감면기간(년) — 1~4권역 */
  var TERM_NON = 3;                          /* 청년 외 감면기간(년) */
  var RATE_YOUTH = 0.90;
  var OLD_RATE_YOUTH = 0.90, OLD_RATE_NON = 0.70, OLD_TERM_YOUTH = 5, OLD_TERM_NON = 3;

  /* 소득세율 (소득세법 제55조, 2026.7.1. 시행 법률 제21221호 — 2027년도 같음) */
  var BRACKETS = [
    [14000000, 0.06], [50000000, 0.15], [88000000, 0.24], [150000000, 0.35],
    [300000000, 0.38], [500000000, 0.40], [1000000000, 0.42], [Infinity, 0.45]
  ];

  /* 지방우대 권역 (행정안전부 고시 제2026-66호 별표, 2026.11.3. 시행 — 229개 자치단체) */
  var REGIONS = {
    "서울특별시":[["도봉구",1],["노원구",1],["강북구",1],["은평구",1],["성북구",1],["중랑구",1],["동대문구",1],["종로구",1],["서대문구",1],["중구",1],["마포구",1],["강서구",1],["성동구",1],["광진구",1],["강동구",1],["용산구",1],["양천구",1],["영등포구",1],["송파구",1],["강남구",1],["동작구",1],["구로구",1],["서초구",1],["관악구",1],["금천구",1]],
    "부산광역시":[["중구",2],["부산진구",2],["동래구",2],["남구",2],["북구",2],["해운대구",2],["사하구",2],["강서구",2],["연제구",2],["수영구",2],["사상구",2],["서구",3],["동구",3],["영도구",3],["금정구",3],["기장군",3]],
    "대구광역시":[["중구",2],["동구",2],["북구",2],["수성구",2],["달서구",2],["서구",3],["남구",3],["달성군",3],["군위군",4]],
    "인천광역시":[["제물포구",1],["영종구",1],["연수구",1],["남동구",1],["부평구",1],["계양구",1],["서해구",1],["검단구",1],["미추홀구",1],["강화군",3],["옹진군",3]],
    "대전광역시":[["동구",2],["중구",2],["서구",2],["유성구",2],["대덕구",2]],
    "울산광역시":[["중구",2],["남구",2],["동구",2],["북구",2],["울주군",3]],
    "세종특별자치시":[["세종특별자치시",2]],
    "경기도":[["수원시",1],["성남시",1],["의정부시",1],["안양시",1],["부천시",1],["광명시",1],["평택시",1],["안산시",1],["고양시",1],["과천시",1],["구리시",1],["남양주시",1],["오산시",1],["시흥시",1],["군포시",1],["의왕시",1],["하남시",1],["용인시",1],["파주시",1],["이천시",1],["김포시",1],["화성시",1],["광주시",1],["양주시",1],["안성시",2],["포천시",2],["여주시",2],["양평군",2],["동두천시",3],["연천군",3],["가평군",3]],
    "강원특별자치도":[["춘천시",2],["원주시",2],["강릉시",2],["속초시",2],["인제군",2],["동해시",3],["홍천군",3],["횡성군",3],["영월군",3],["평창군",3],["철원군",3],["화천군",3],["양구군",3],["태백시",4],["삼척시",4],["정선군",4],["고성군",4],["양양군",4]],
    "충청북도":[["충주시",2],["청주시",2],["진천군",2],["음성군",2],["증평군",2],["제천시",3],["보은군",3],["옥천군",3],["괴산군",3],["단양군",3],["영동군",4]],
    "충청남도":[["천안시",2],["아산시",2],["서산시",2],["계룡시",2],["당진시",2],["홍성군",2],["공주시",3],["보령시",3],["논산시",3],["청양군",3],["예산군",3],["태안군",3],["부여군",3],["금산군",4],["서천군",4]],
    "전북특별자치도":[["전주시",2],["군산시",2],["익산시",2],["완주군",3],["정읍시",4],["남원시",4],["김제시",4],["진안군",4],["무주군",4],["장수군",4],["임실군",4],["순창군",4],["고창군",4],["부안군",4]],
    "전남·광주":[["동구",2],["서구",2],["남구",2],["북구",2],["광산구",2],["목포시",3],["여수시",3],["순천시",3],["나주시",3],["광양시",3],["무안군",3],["담양군",4],["곡성군",4],["구례군",4],["고흥군",4],["보성군",4],["화순군",4],["장흥군",4],["강진군",4],["해남군",4],["영암군",4],["함평군",4],["영광군",4],["장성군",4],["완도군",4],["진도군",4],["신안군",4]],
    "경상북도":[["구미시",2],["포항시",3],["경주시",3],["김천시",3],["경산시",3],["칠곡군",3],["예천군",3],["영주시",3],["안동시",4],["영천시",4],["상주시",4],["문경시",4],["의성군",4],["청송군",4],["영양군",4],["영덕군",4],["청도군",4],["고령군",4],["성주군",4],["봉화군",4],["울진군",4],["울릉군",4]],
    "경상남도":[["진주시",3],["사천시",3],["김해시",3],["거제시",3],["양산시",3],["창원시",3],["통영시",4],["밀양시",4],["의령군",4],["함안군",4],["창녕군",4],["고성군",4],["남해군",4],["하동군",4],["산청군",4],["함양군",4],["거창군",4],["합천군",4]],
    "제주특별자치도":[["제주특별자치도",3]]
  };
  var SIDO_ORDER = ["서울특별시","부산광역시","대구광역시","인천광역시","대전광역시","울산광역시","세종특별자치시","경기도","강원특별자치도","충청북도","충청남도","전북특별자치도","전남·광주","경상북도","경상남도","제주특별자치도"];
  var ZONE_NAMES = ['', '1권역', '2권역', '3권역', '4권역'];

  function $(id) { return document.getElementById(id); }
  function val(id) { var el = $(id); return el ? String(el.value === undefined || el.value === null ? '' : el.value).trim() : ''; }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function chip(id, cls, value, desc) {
    var box = $(id);
    if (!box) return;
    box.className = 'sme-req' + (cls ? ' ' + cls : '');
    box.querySelector('.v').textContent = value;
    box.querySelector('.d').textContent = desc || '';
  }

  /* ---------- 숫자 · 날짜 · 금액 ---------- */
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
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function parseYMD(s) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(s || '')) return null;
    var p = s.split('-'), y = +p[0], m = +p[1], d = +p[2];
    if (m < 1 || m > 12 || d < 1 || d > 31) return null;
    return { y: y, m: m, d: d, s: s };
  }
  function daysInMonth(y, m) { return new Date(Date.UTC(y, m, 0)).getUTCDate(); }
  function addYearsStr(s, n) {
    var p = parseYMD(s);
    if (!p) return '';
    var y = p.y + n, d = Math.min(p.d, daysInMonth(y, p.m));
    return y + '-' + pad2(p.m) + '-' + pad2(d);
  }
  function endOfMonthStr(s) {
    var p = parseYMD(s);
    if (!p) return '';
    return p.y + '-' + pad2(p.m) + '-' + pad2(daysInMonth(p.y, p.m));
  }
  function fullYears(fromStr, toStr) {
    var a = parseYMD(fromStr), b = parseYMD(toStr);
    if (!a || !b) return null;
    var y = b.y - a.y;
    if (b.m < a.m || (b.m === a.m && b.d < a.d)) y -= 1;
    return y;
  }
  function monthsInYear(year, hired, endStr) {
    var h = parseYMD(hired), e = parseYMD(endStr);
    if (!h || !e) return 0;
    if (year < h.y || year > e.y) return 0;
    var sm = (year === h.y) ? h.m : 1;
    var em = (year === e.y) ? e.m : 12;
    if (em < sm) return 0;
    return em - sm + 1;
  }

  /* ---------- 세금 계산 (순수 함수) ---------- */
  /* 근로소득공제 (소득세법 제47조) */
  function earnedDeduction(g) {
    if (g <= 0) return 0;
    var d;
    if (g <= 5000000) d = g * 0.7;
    else if (g <= 15000000) d = 3500000 + (g - 5000000) * 0.4;
    else if (g <= 45000000) d = 7500000 + (g - 15000000) * 0.15;
    else if (g <= 100000000) d = 12000000 + (g - 45000000) * 0.05;
    else d = 14750000 + (g - 100000000) * 0.02;
    return Math.floor(Math.min(d, 20000000));
  }
  /* 종합소득산출세액 (소득세법 제55조) — 원 미만 절사 */
  function outputTax(taxable) {
    if (taxable <= 0) return 0;
    var prev = 0, tax = 0;
    for (var i = 0; i < BRACKETS.length; i++) {
      var up = BRACKETS[i][0], r = BRACKETS[i][1];
      if (taxable > prev) tax += (Math.min(taxable, up) - prev) * r;
      if (taxable <= up) break;
      prev = up;
    }
    return Math.floor(tax);
  }
  /* 근로소득세액공제 (소득세법 제59조 제1항) */
  function creditBefore(ot) {
    if (ot <= 0) return 0;
    if (ot <= 1300000) return Math.floor(ot * 0.55);
    return Math.floor(715000 + (ot - 1300000) * 0.30);
  }
  /* 근로소득세액공제 한도 (소득세법 제59조 제2항) */
  function creditCap(gross) {
    if (gross <= 33000000) return 740000;
    if (gross <= 70000000) return Math.max(660000, 740000 - Math.floor((gross - 33000000) * 0.008));
    if (gross <= 120000000) return Math.max(500000, 660000 - Math.floor((gross - 70000000) * 0.5));
    return Math.max(200000, 500000 - Math.floor((gross - 120000000) * 0.5));
  }

  /* ---------- 핵심 계산 ---------- */
  function compute(inp) {
    var yr = inp.year === 2026 ? 2026 : 2027;
    var type = inp.type || 'youth';
    var isYouth = type === 'youth';
    var reg = Math.min(4, Math.max(1, inp.region || 1));
    var gross = Math.max(0, Math.round(inp.gross || 0));

    var oldTerm = isYouth ? OLD_TERM_YOUTH : OLD_TERM_NON;
    var oldRate = isYouth ? OLD_RATE_YOUTH : OLD_RATE_NON;
    var newTerm = isYouth ? TERM_YOUTH[reg - 1] : TERM_NON;
    var newRate = isYouth ? RATE_YOUTH : RATE_NON[reg - 1];
    var rate = yr === 2026 ? oldRate : newRate;
    var term = yr === 2026 ? oldTerm : newTerm;

    var hOk = !!parseYMD(inp.hired);
    var minHired = (type === 'senior' || type === 'disabled') ? '2014-01-01' : '2012-01-01';
    var maxHired = yr === 2026 ? '2026-12-31' : '2029-12-31';
    var deadlineOk = hOk && inp.hired >= minHired && inp.hired <= maxHired;

    /* 청년 나이 (계약체결일 현재 15~34세, 병역 최대 6년 차감) */
    var adjAge = null, ageOk = true, ageChecked = false;
    if (isYouth && hOk && parseYMD(inp.birth)) {
      var fy = fullYears(inp.birth, inp.hired);
      if (fy !== null) {
        var mil = Math.min(72, Math.max(0, Math.round(inp.milMonths || 0)));
        adjAge = fy - mil / 12;
        ageChecked = true;
        ageOk = (adjAge >= 15 && adjAge < 35);
      }
    }

    /* 부칙 제12조 제2항 — 2027.1.1. 전 취업자 */
    var preRule = 'na', oldEndLast = '';
    if (hOk && yr === 2027 && inp.hired < NEW_START) {
      oldEndLast = endOfMonthStr(addYearsStr(inp.hired, oldTerm));
      preRule = (oldEndLast > OLD_BASE) ? 'apply' : 'ended';
    }

    /* 감면기간 종료일 */
    var endStr = '';
    if (hOk) {
      if (yr === 2026) endStr = addYearsStr(inp.hired, oldTerm);
      else if (inp.hired >= NEW_START) endStr = addYearsStr(inp.hired, newTerm);
      else if (preRule === 'apply') endStr = addYearsStr(inp.hired, newTerm);
      else endStr = addYearsStr(inp.hired, oldTerm);
    }
    var endLast = endStr ? endOfMonthStr(endStr) : '';
    var months = (hOk && deadlineOk) ? monthsInYear(yr, inp.hired, endStr) : 0;
    var inPeriod = months > 0;
    var eligible = hOk && deadlineOk && ageOk && inPeriod && !(yr === 2027 && preRule === 'ended');

    /* 세금 */
    var edexp = earnedDeduction(gross);
    var einc = Math.max(0, gross - edexp);
    var deds, dedsMode;
    if (inp.deds !== null && isFinite(inp.deds) && inp.deds >= 0) {
      deds = Math.round(inp.deds); dedsMode = 'manual';
    } else if (inp.auto4) {
      deds = Math.round(BASIC + gross * PEN_RATE + gross * HI_RATE); dedsMode = 'auto';
    } else {
      deds = BASIC; dedsMode = 'basic';
    }
    if (deds > einc) deds = einc;
    var taxable = Math.max(0, einc - deds);
    var ot = outputTax(taxable);

    var eligPay = gross;
    if (inp.eligPay !== null && isFinite(inp.eligPay) && inp.eligPay >= 0) eligPay = Math.min(gross, Math.round(inp.eligPay));
    var ratio = gross > 0 ? eligPay / gross : 0;

    var rawCredit = eligible ? Math.floor(ot * ratio * rate) : 0;
    var credit = Math.min(rawCredit, CAP, ot);
    var capHit = eligible && rawCredit > CAP;

    var A_raw = creditBefore(ot);
    var A_cap = creditCap(gross);
    var A = Math.min(A_raw, A_cap);
    var A_after = ot > 0 ? Math.max(0, Math.floor(A * (ot - credit) / ot)) : 0;
    var adjLoss = A - A_after;

    var detBefore = Math.max(0, ot - A - STD);
    var detAfter = Math.max(0, ot - credit - A_after - STD);
    var saveTax = detBefore - detAfter;
    var saveLocal = Math.round(saveTax * 0.1);
    var saveAll = saveTax + saveLocal;

    /* 이번 과세연도 감면 대상 월 범위 */
    var mFrom = 0, mTo = 0;
    if (inPeriod) {
      var hp = parseYMD(inp.hired);
      mFrom = (yr === hp.y) ? hp.m : 1;
      var ep = parseYMD(endStr);
      mTo = (yr === ep.y) ? ep.m : 12;
    }

    return {
      year: yr, type: type, isYouth: isYouth, region: reg, gross: gross,
      rate: rate, term: term, oldRate: oldRate, oldTerm: oldTerm, newRate: newRate, newTerm: newTerm,
      hired: hOk ? inp.hired : '', hiredOk: hOk, deadlineOk: deadlineOk, minHired: minHired, maxHired: maxHired,
      ageChecked: ageChecked, adjAge: adjAge, ageOk: ageOk, ageOkChecked: ageOk,
      preRule: preRule, oldEndLast: oldEndLast,
      endStr: endStr, endLast: endLast, months: months, mFrom: mFrom, mTo: mTo,
      inPeriod: inPeriod, eligible: eligible,
      edexp: edexp, einc: einc, deds: deds, dedsMode: dedsMode, taxable: taxable, ot: ot,
      eligPay: eligPay, ratio: ratio, rawCredit: rawCredit, credit: credit, capHit: capHit,
      A_raw: A_raw, A_cap: A_cap, A: A, A_after: A_after, adjLoss: adjLoss,
      detBefore: detBefore, detAfter: detAfter, saveTax: saveTax, saveLocal: saveLocal, saveAll: saveAll
    };
  }

  /* ---------- 입력 읽기 ---------- */
  function readInputs() {
    var sid = val('sme-sido');
    var sgg = val('sme-sgg');
    var autoReg = 1;
    if (REGIONS[sid]) {
      for (var i = 0; i < REGIONS[sid].length; i++) {
        if (REGIONS[sid][i][0] === sgg) { autoReg = REGIONS[sid][i][1]; break; }
      }
    }
    var regSel = val('sme-region');
    var region = (regSel && regSel !== 'auto') ? parseInt(regSel, 10) : autoReg;
    var g = parseNum(val('sme-gross'));
    var d = parseNum(val('sme-deds'));
    var e = parseNum(val('sme-elig'));
    return {
      year: parseInt(val('sme-year'), 10) === 2026 ? 2026 : 2027,
      type: val('sme-type') || 'youth',
      birth: val('sme-birth'),
      milMonths: parseNum(val('sme-mil')) || 0,
      sid: sid, sgg: sgg, autoRegion: autoReg, region: region,
      hired: val('sme-hired'),
      gross: (g === null || g < 0) ? 0 : g,
      deds: (d === null || d < 0) ? null : d,
      eligPay: (e === null || e < 0) ? null : e,
      auto4: !!( $('sme-auto4') && $('sme-auto4').checked )
    };
  }

  var TYPE_NAMES = { youth: '청년', senior: '60세 이상', disabled: '장애인', career: '경력단절 근로자' };

  function periodLabel(r) {
    if (r.isYouth) return '청년 90% · ' + r.term + '년';
    return '청년 외 ' + Math.round(r.rate * 100) + '% · ' + r.term + '년';
  }

  /* ---------- 화면 갱신 ---------- */
  function render() {
    var box = $('sme-calc');
    if (!box) return;
    var inp = readInputs();
    var r = compute(inp);

    /* KPI */
    if (r.eligible) {
      setText('sme-k-rate', Math.round(r.rate * 100) + '% · ' + r.term + '년');
      setText('sme-k-rate-sub', (r.year === 2026 ? '2026년 귀속(종전 기준)' : '지방우대 ' + r.region + '권역') + ' · ' + TYPE_NAMES[r.type]);
      setText('sme-k-credit', won(r.credit));
      setText('sme-k-credit-sub', r.capHit ? '한도 200만 원 적용 (산정 ' + won(r.rawCredit) + ')' : '산출세액 ' + won(r.ot) + ' × ' + Math.round(r.rate * 100) + '%' + (r.ratio < 1 ? ' × ' + Math.round(r.ratio * 1000) / 10 + '%' : ''));
      setText('sme-k-save', won(r.saveAll));
      setText('sme-k-save-sub', '소득세 ' + won(r.saveTax) + ' + 지방소득세 ' + won(r.saveLocal));
      setText('sme-k-end', r.endLast ? r.endLast.slice(0, 7).replace('-', '.') : '—');
      setText('sme-k-end-sub', r.endLast ? r.endLast + '까지 받는 급여' : '취업일을 넣어 주세요');
    } else {
      setText('sme-k-rate', '0%');
      setText('sme-k-rate-sub', '감면 대상 아님');
      setText('sme-k-credit', '0원');
      setText('sme-k-credit-sub', '감면 대상이 아니거나 기간이 지났습니다');
      setText('sme-k-save', '0원');
      setText('sme-k-save-sub', '—');
      setText('sme-k-end', r.endLast ? r.endLast.slice(0, 7).replace('-', '.') : '—');
      setText('sme-k-end-sub', r.endLast ? '감면기간 종료 ' + r.endLast : '취업일을 넣어 주세요');
    }

    /* 단계 칩 4개 */
    chip('sme-st-base', r.year === 2026 ? 'is-check' : 'is-pass',
      r.year === 2026 ? '2026년 귀속' : ('2027 · ' + r.region + '권역'),
      r.year === 2026 ? '종전 기준(지역 무관) 청년 90%·5년 / 그 외 70%·3년' : ('지방우대 ' + r.region + '권역 · ' + TYPE_NAMES[r.type]));

    chip('sme-st-period', r.eligible ? 'is-pass' : 'is-fail',
      r.eligible ? (r.months + '개월') : (r.hiredOk ? '대상 아님' : '—'),
      r.inPeriod ? (r.mFrom + '~' + r.mTo + '월 감면 대상 · 종료 ' + r.endLast) : '이 과세연도에 감면기간이 없습니다');

    chip('sme-st-credit', r.credit > 0 ? 'is-pass' : '',
      won(r.credit),
      r.capHit ? '과세기간 한도 200만 원' : '산출세액 ' + won(r.ot) + ' × ' + Math.round(r.rate * 100) + '% × 급여비율');

    chip('sme-st-adj', r.adjLoss > 0 ? 'is-check' : '',
      '−' + won(r.adjLoss),
      '감면으로 줄어드는 근로소득세액공제 (시행령 제27조 제9항)');

    /* 판정 문장 */
    var vb = $('sme-verdict'), vm = $('sme-verdict-msg');
    if (vb) vb.className = 'vw-verdict' + (r.eligible ? ' is-pass' : ' is-fail');
    if (vm) {
      if (!r.hiredOk) {
        vm.innerHTML = '취업일(근로계약 체결일)을 입력하면 2027년 권역별 감면기간과 종료일, 감면세액을 계산합니다.';
      } else if (r.gross <= 0) {
        vm.innerHTML = '총급여를 입력하면 산출세액과 감면세액, 실제로 줄어드는 세금을 계산합니다.';
      } else if (r.eligible) {
        var msg = (r.year === 2026 ? '2026년 귀속은 종전 기준(지역 무관) ' : '2027년 지방우대 ' + r.region + '권역 기준 ') +
          TYPE_NAMES[r.type] + ' <b>' + Math.round(r.rate * 100) + '% · ' + r.term + '년</b> — ' +
          r.hired + ' 취업, 감면 종료 <b>' + r.endLast + '</b>. ' +
          r.year + '년 감면 대상 ' + r.months + '개월. 총급여 ' + won(r.gross) + ' 기준 산출세액 <b>' + won(r.ot) + '</b> → 감면세액 <b>' + won(r.credit) + '</b>' +
          (r.capHit ? '(연 200만 원 한도 적용)' : '') + '. ' +
          '감면으로 근로소득세액공제가 ' + won(r.A) + '에서 ' + won(r.A_after) + '으로 줄어, 실제로 줄어드는 세금은 소득세 <b>' + won(r.saveTax) + '</b>(지방소득세 포함 <b>' + won(r.saveAll) + '</b>)입니다.';
        vm.innerHTML = msg;
      } else {
        var why = '';
        if (!r.deadlineOk) why = '취업기한(' + r.minHired + '~' + r.maxHired + ')을 벗어났습니다.';
        else if (!r.ageOk) why = '청년 요건(계약체결일 만 15~34세, 병역 최대 6년 차감)에 해당하지 않습니다.';
        else if (r.year === 2027 && r.preRule === 'ended') why = '2025년 12월 31일 기준으로 종전 감면기간이 이미 끝나(종료 ' + r.oldEndLast + ') 2027년 소득부터는 새 감면을 받지 못합니다(부칙 제12조 제2항).';
        else if (!r.inPeriod) why = '이 과세연도(' + r.year + ')에는 감면기간이 없습니다. 감면기간은 ' + r.hired + '부터 ' + r.endLast + '까지입니다.';
        if (!why) why = '입력한 조건으로는 감면 대상이 아닙니다.';
        vm.innerHTML = '<b>감면 대상이 아닙니다.</b> ' + why;
      }
    }

    /* 산정 내역 패널 */
    setText('sme-p-gross', won(r.gross));
    setText('sme-p-edexp', '−' + won(r.edexp));
    setText('sme-p-einc', won(r.einc));
    setText('sme-p-ded', '−' + won(r.deds) + (r.dedsMode === 'auto' ? ' (본인 150만 + 국민연금 5% + 건강보험 3.595% 간이)' : (r.dedsMode === 'basic' ? ' (본인 기본공제만)' : ' (직접 입력)')));
    setText('sme-p-taxable', won(r.taxable));
    setText('sme-p-tax', won(r.ot));
    setText('sme-p-rate', Math.round(r.rate * 100) + '% · ' + r.term + '년 (' + (r.year === 2026 ? '종전 기준' : '지방우대 ' + r.region + '권역') + ')');
    setText('sme-p-ratio', r.ratio >= 1 ? '100% (총급여 전액)' : (Math.round(r.ratio * 1000) / 10) + '% (' + won(r.eligPay) + ' / ' + won(r.gross) + ')');
    setText('sme-p-raw', r.capHit ? (won(r.rawCredit) + ' → 한도 200만 원 적용') : won(r.rawCredit));
    setText('sme-p-credit', won(r.credit));
    setText('sme-p-abefore', won(r.A) + ' (제59조 계산 ' + won(r.A_raw) + ', 한도 ' + won(r.A_cap) + ')');
    setText('sme-p-aafter', won(r.A_after) + ' (감소 ' + won(r.adjLoss) + ')');
    setText('sme-p-std', '−' + won(STD));
    setText('sme-p-detb', won(r.detBefore));
    setText('sme-p-deta', won(r.detAfter));
    setText('sme-p-save', won(r.saveTax));
    setText('sme-p-local', won(r.saveLocal) + ' (소득세 절세액의 10%)');
    setText('sme-p-saveall', won(r.saveAll));
    setText('sme-p-note',
      '소득세·지방소득세는 원 미만 절사, 지방소득세는 소득세 절세액의 10%로 반올림했습니다. 근로소득만 있고(근로소득금액 = 종합소득금액) 감면 대상 급여 비율을 반영한 계산입니다. ' +
      '결정세액은 특별세액공제가 없다고 보고 표준세액공제 13만 원을 반영했습니다. ' +
      (r.dedsMode === 'auto' ? '소득공제 자동값은 본인 기본공제 150만 원 + 국민연금 근로자 5.0% + 건강보험 근로자 3.595%(2027년 요율)로 추정했으며, 기준소득월액 상한·정산·부양가족 공제는 반영하지 않았습니다. ' : '') +
      (r.eligible && r.months < 12 && r.months > 0 ? '올해는 감면기간이 ' + r.mFrom + '~' + r.mTo + '월(' + r.months + '개월)뿐입니다. 감면 대상 급여 칸에 그 기간에 받은 급여만 넣으면 비율(D/E)이 자동 반영됩니다. ' : ''));

    /* 판정 근거·체크리스트 */
    var cl = $('sme-checks');
    if (cl) {
      var items = [];
      function push(cls, mark, text) { items.push('<li class="' + cls + '"><span class="m">' + mark + '</span><span>' + text + '</span></li>'); }

      if (r.isYouth) {
        if (r.ageChecked) {
          push(r.ageOk ? 'is-ok' : 'is-no', r.ageOk ? '✓' : '✕',
            '청년 나이 — 근로계약일(' + r.hired + ') 만 ' + fullYears(inp.birth, r.hired) + '세' +
            (inp.milMonths > 0 ? ', 병역 ' + Math.min(72, Math.round(inp.milMonths)) + '개월 차감 → ' + (Math.round(r.adjAge * 10) / 10) + '세' : '') +
            '. 요건 15~34세 ' + (r.ageOk ? '충족' : '<b>미충족</b>') + ' (시행령 제27조 제1항 제1호).');
        } else {
          push('is-note', '!', '청년 나이 — 생년월일을 넣으면 계약체결일 현재 나이(병역 최대 6년 차감)가 15~34세인지 자동 판정합니다.');
        }
      } else {
        push('is-note', '!', TYPE_NAMES[r.type] + ' — 요건은 근로계약 체결일 기준입니다' + (r.type === 'senior' ? ' (만 60세 이상)' : (r.type === 'career' ? ' (1년 이상 근무 후 결혼·임신·출산·육아·자녀교육·가족돌봄 퇴직, 2~15년 뒤 동종업종 취업 등)' : ' (장애인복지법 적용 장애인·국가유공자 상이자 등)')) + '.');
      }

      push(r.deadlineOk ? 'is-ok' : 'is-no', r.deadlineOk ? '✓' : '✕',
        '취업기한 — ' + (r.hired || '미입력') + ', ' + r.minHired + '~' + r.maxHired + ' 취업 ' + (r.deadlineOk ? '충족' : '<b>미충족</b>') +
        ' (법 제30조 제1항, 2026.12.22. 개정으로 2029.12.31.까지 연장).');

      if (r.year === 2027 && r.preRule === 'apply') {
        push('is-ok', '✓', '기존 취업자(부칙 제12조 제2항) — 2025.12.31. 기준 종전 감면기간(‘' + r.hired + ' 취업, 종료 ' + r.oldEndLast + '’)이 끝나지 않아, 2027.1.1. 이후 소득부터 <b>' + r.region + '권역 새 기준(' + Math.round(r.newRate * 100) + '%·' + r.newTerm + '년)</b>이 적용됩니다.');
      } else if (r.year === 2027 && r.preRule === 'ended') {
        push('is-no', '✕', '기존 취업자(부칙 제12조 제2항) — 종전 감면기간이 2025.12.31. 이전(' + r.oldEndLast + ')에 끝나 2027년 이후 소득에는 개정 규정이 적용되지 않습니다.');
      } else if (r.year === 2026 && r.hiredOk && r.hired < NEW_START) {
        push('is-note', '·', '2026년 귀속은 2026.12.31.까지 취업한 사람에게 종전 기준(지역 무관)을 적용합니다. 2027년 소득부터 권역별 기준이 적용됩니다.');
      }

      if (r.inPeriod) {
        push('is-ok', '✓', '감면기간 — ' + r.hired + ' 취업 → <b>' + r.endLast + '</b>까지(취업일부터 ' + r.term + '년이 되는 날이 속한 달의 말일). ' + r.year + '년은 ' + r.mFrom + '~' + r.mTo + '월, ' + r.months + '개월이 감면 대상입니다.');
      } else if (r.hiredOk) {
        push('is-no', '✕', '감면기간 — ' + r.year + '년에는 감면 대상 급여가 없습니다(기간 ' + r.hired + '~' + r.endLast + ').');
      }

      if (r.eligible) {
        push(r.capHit ? 'is-note' : 'is-ok', r.capHit ? '!' : '✓',
          '감면세액 한도 — 산정 ' + won(r.rawCredit) + (r.capHit ? ' → 과세기간별 한도 <b>200만 원</b>으로 축소' : ', 한도 200만 원 이내') + '.');
        push(r.adjLoss > 0 ? 'is-note' : 'is-ok', r.adjLoss > 0 ? '!' : '✓',
          '근로소득세액공제 조정(시행령 제27조 제9항) — 공제액이 ' + won(r.A) + ' → ' + won(r.A_after) + '으로 ' + won(r.adjLoss) + ' 줄어, 실제 절세는 감면세액보다 ' + won(r.credit - r.saveTax) + ' 적습니다(지방세 포함 절세 ' + won(r.saveAll) + ').');
      }

      push('is-note', '?', '직접 확인 — ① 회사의 <b>주된 업종</b>이 시행령 제27조 제3항의 24개 업종(제조업·도매·소매업·정보통신업 등)에 해당하는지 ② 임원·최대주주(최대출자자)와 그 배우자·직계존비속·친족, 일용근로자가 아닌지 ③ 국민연금·건강보험(직장가입자) 납부 사실이 확인되는지 ④ 공공기관·지방공기업이 아닌지.');
      push('is-note', '·', '신청 — 취업일이 속하는 달의 <b>다음 달 말일</b>까지 회사에 ‘중소기업 취업자 소득세 감면 신청서’(청년은 병역 증명서 첨부)를 내야 합니다(시행령 제27조 제5항). 놓쳤다면 연말정산·홈택스 경정청구(5년)로 확인하세요.');

      cl.innerHTML = items.join('');
    }

    renderYearTable(inp, r);
    renderRegionTable(inp, r);
    renderGrossTable(inp, r);
  }

  /* ---------- 연차별 감면기간 표 ---------- */
  function renderYearTable(inp, r) {
    var tb = $('sme-years');
    if (!tb) return;
    if (!r.hiredOk) {
      tb.innerHTML = '<tr><td>취업일을 넣으면 연도별 감면율·기간이 나옵니다.</td><td class="num">—</td><td class="num">—</td><td>—</td></tr>';
      return;
    }
    var hp = parseYMD(r.hired);
    var lastEnd = '';
    var rows = [];
    for (var y = 2026; y <= 2040; y++) {
      if (y < hp.y) continue;
      var rateY, termY, endY, basisY;
      if (y === 2026) {
        rateY = r.oldRate; termY = r.oldTerm; endY = addYearsStr(r.hired, r.oldTerm); basisY = '종전 기준(지역 무관)';
      } else {
        rateY = r.newRate; termY = r.newTerm; endY = addYearsStr(r.hired, r.newTerm); basisY = '지방우대 ' + r.region + '권역';
        if (r.hired < NEW_START && r.preRule === 'ended') { rateY = 0; termY = r.oldTerm; endY = addYearsStr(r.hired, r.oldTerm); basisY = '감면 종료'; }
      }
      var m = (rateY > 0 && y >= 2026) ? monthsInYear(y, r.hired, endY) : 0;
      if (m <= 0) { if (y > 2030 && rows.length) break; continue; }
      lastEnd = endY;
      rows.push('<tr' + (y === r.year ? ' class="is-now"' : '') + '><td>' + y + '년</td><td class="num">' +
        (rateY > 0 ? Math.round(rateY * 100) + '%' : '—') + '</td><td class="num">' + m + '개월</td><td>' + basisY +
        (y >= 2027 && r.hired < NEW_START ? ' · 부칙 제12조 제2항' : '') + '</td></tr>');
      if (y >= 2027 && addYearsStr(r.hired, r.newTerm) < y + '-01-01' && rows.length) break;
    }
    tb.innerHTML = rows.length ? rows.join('') : '<tr><td>감면 대상 연도가 없습니다.</td><td class="num">—</td><td class="num">—</td><td>—</td></tr>';
  }

  /* ---------- 권역별 비교 표 ---------- */
  function renderRegionTable(inp, r) {
    var tb = $('sme-regions');
    if (!tb) return;
    if (!r.hiredOk || r.gross <= 0) {
      tb.innerHTML = '<tr><td>취업일과 총급여를 넣으면 권역별 비교가 나옵니다.</td><td class="num">—</td><td class="num">—</td><td class="num">—</td><td class="num">—</td></tr>';
      return;
    }
    var out = [];
    for (var z = 1; z <= 4; z++) {
      var c = compute({
        year: r.year, type: inp.type, region: z, birth: inp.birth, milMonths: inp.milMonths,
        hired: inp.hired, gross: inp.gross, deds: inp.deds, eligPay: inp.eligPay, auto4: inp.auto4
      });
      out.push('<tr' + (z === r.region && r.year === 2027 ? ' class="is-now"' : '') + '>' +
        '<td>' + z + '권역' + (z === r.region && r.year === 2027 ? ' (선택)' : '') + '</td>' +
        '<td class="num">' + (c.eligible ? Math.round(c.rate * 100) + '%' : '—') + '</td>' +
        '<td class="num">' + (r.isYouth ? c.term + '년' : '3년') + '</td>' +
        '<td class="num">' + (c.endLast || '—') + '</td>' +
        '<td class="num">' + (c.eligible ? won(c.credit) : '0원') + '</td>' +
        '<td class="num' + (c.eligible ? ' pos' : '') + '">' + (c.eligible ? won(c.saveAll) : '0원') + '</td></tr>');
    }
    tb.innerHTML = out.join('');
  }

  /* ---------- 총급여별 절세액 표 ---------- */
  function renderGrossTable(inp, r) {
    var tb = $('sme-grosses');
    if (!tb) return;
    if (!r.hiredOk) {
      tb.innerHTML = '<tr><td>취업일을 넣으면 총급여별 절세액이 나옵니다.</td><td class="num">—</td><td class="num">—</td><td class="num">—</td><td class="num">—</td></tr>';
      return;
    }
    var list = [24000000, 30000000, 36000000, 42000000, 50000000, 60000000, 70000000, 84000000];
    var out = [];
    for (var i = 0; i < list.length; i++) {
      var g = list[i];
      var c = compute({
        year: r.year, type: inp.type, region: r.region, birth: inp.birth, milMonths: inp.milMonths,
        hired: inp.hired, gross: g, deds: null, eligPay: null, auto4: inp.auto4
      });
      out.push('<tr' + (g === r.gross ? ' class="is-now"' : '') + '><td class="num">' + won(g) + '</td>' +
        '<td class="num">' + won(c.ot) + '</td>' +
        '<td class="num">' + (c.eligible ? won(c.credit) : '0원') + '</td>' +
        '<td class="num">' + (c.eligible ? '−' + won(c.adjLoss) : '—') + '</td>' +
        '<td class="num' + (c.eligible ? ' pos' : '') + '"><b>' + (c.eligible ? won(c.saveAll) : '0원') + '</b></td></tr>');
    }
    tb.innerHTML = out.join('');
  }

  /* ---------- 시군구 선택지 ---------- */
  function fillSgg(sid, keep) {
    var sel = $('sme-sgg');
    if (!sel) return;
    var list = REGIONS[sid] || [];
    var old = keep ? sel.value : '';
    var html = '';
    for (var i = 0; i < list.length; i++) {
      html += '<option value="' + list[i][0] + '" data-zone="' + list[i][1] + '">' + list[i][0] + ' (' + list[i][1] + '권역)</option>';
    }
    sel.innerHTML = html;
    if (old) {
      for (var j = 0; j < list.length; j++) if (list[j][0] === old) { sel.value = old; break; }
    }
    if (!sel.value && list.length) sel.value = list[0][0];
  }

  function syncRegionHint() {
    var inp = readInputs();
    var h = $('sme-region-hint');
    if (!h) return;
    var manual = val('sme-region') && val('sme-region') !== 'auto';
    h.innerHTML = manual
      ? '권역을 직접 <b>' + inp.region + '권역</b>으로 지정했습니다. 지방우대 고시 기준은 ' + inp.autoRegion + '권역(' + inp.sid + ' ' + inp.sgg + ')입니다.'
      : inp.sid + ' ' + inp.sgg + ' → 지방우대 <b>' + inp.autoRegion + '권역</b> (행정안전부 고시 제2026-66호 별표)';
  }

  /* ---------- 초기화·복사 ---------- */
  var DEFAULTS = null;
  function snapshotDefaults() {
    DEFAULTS = {};
    var ids = ['sme-year', 'sme-type', 'sme-birth', 'sme-mil', 'sme-sido', 'sme-sgg', 'sme-region', 'sme-hired', 'sme-gross', 'sme-deds', 'sme-elig'];
    for (var i = 0; i < ids.length; i++) { var el = $(ids[i]); if (el) DEFAULTS[ids[i]] = el.value; }
    var cb = $('sme-auto4'); if (cb) DEFAULTS['sme-auto4'] = cb.checked;
  }
  function resetAll() {
    if (!DEFAULTS) return;
    var ids = ['sme-year', 'sme-type', 'sme-birth', 'sme-mil', 'sme-sido', 'sme-region', 'sme-hired', 'sme-gross', 'sme-deds', 'sme-elig'];
    for (var i = 0; i < ids.length; i++) { var el = $(ids[i]); if (el) el.value = DEFAULTS[ids[i]]; }
    var cb = $('sme-auto4'); if (cb) cb.checked = !!DEFAULTS['sme-auto4'];
    fillSgg(val('sme-sido'), false);
    var sg = $('sme-sgg'); if (sg) sg.value = DEFAULTS['sme-sgg'];
    syncRegionHint();
    render();
  }
  function copyResult() {
    var inp = readInputs();
    var r = compute(inp);
    var lines = [];
    lines.push('[중소기업 취업자 소득세 감면 계산 — ' + r.year + '년 귀속]');
    lines.push('유형: ' + TYPE_NAMES[r.type] + (r.isYouth && r.ageChecked ? (' (계약일 만 ' + fullYears(inp.birth, r.hired) + '세' + (inp.milMonths > 0 ? ', 병역 ' + Math.min(72, Math.round(inp.milMonths)) + '개월 차감' : '') + ')') : ''));
    lines.push('근무지: ' + inp.sid + ' ' + inp.sgg + ' — 지방우대 ' + r.region + '권역');
    lines.push('취업일: ' + (r.hired || '미입력') + ' / 감면 종료: ' + (r.endLast || '—'));
    lines.push('적용: ' + (r.eligible ? (Math.round(r.rate * 100) + '% · ' + r.term + '년 / ' + r.year + '년 감면 ' + r.months + '개월') : '감면 대상 아님'));
    lines.push('총급여: ' + won(r.gross) + ' / 과세표준: ' + won(r.taxable) + ' / 산출세액: ' + won(r.ot));
    lines.push('감면세액(소득세): ' + won(r.credit) + (r.capHit ? ' (한도 200만 원 적용)' : ''));
    lines.push('근로소득세액공제: ' + won(r.A) + ' → ' + won(r.A_after) + ' (감소 ' + won(r.adjLoss) + ')');
    lines.push('실제 절세: 소득세 ' + won(r.saveTax) + ' + 지방소득세 ' + won(r.saveLocal) + ' = ' + won(r.saveAll));
    lines.push('※ 예상 참고용 추정치 · 화면 안에서만 계산 · 근거: 조세특례제한법 제30조(법률 제22152호), 시행령 제27조, 행안부 고시 제2026-66호');
    var txt = lines.join('\n');
    var msg = $('sme-copy-msg');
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
    var sid = $('sme-sido');
    if (sid) {
      var h = '';
      for (var i = 0; i < SIDO_ORDER.length; i++) h += '<option value="' + SIDO_ORDER[i] + '">' + SIDO_ORDER[i] + '</option>';
      sid.innerHTML = h;
      sid.value = '서울특별시';
    }
    fillSgg(sid ? sid.value : '서울특별시', false);
    var sg = $('sme-sgg'); if (sg) sg.value = '중구';
    snapshotDefaults();

    var ids = ['sme-year', 'sme-type', 'sme-birth', 'sme-mil', 'sme-sido', 'sme-sgg', 'sme-region', 'sme-hired', 'sme-gross', 'sme-deds', 'sme-elig', 'sme-auto4'];
    for (var k = 0; k < ids.length; k++) {
      var el = $(ids[k]); if (!el) continue;
      el.addEventListener('input', function () { syncRegionHint(); render(); });
      el.addEventListener('change', function () { syncRegionHint(); render(); });
    }
    if (sid) sid.addEventListener('change', function () { fillSgg(sid.value, false); syncRegionHint(); render(); });
    var br = $('sme-region');
    if (br) br.addEventListener('change', function () { syncRegionHint(); render(); });
    var cb = $('sme-copy'); if (cb) cb.addEventListener('click', copyResult);
    var rb = $('sme-reset'); if (rb) rb.addEventListener('click', resetAll);

    syncRegionHint();
    render();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();

  /* 테스트용 노출 (브라우저에서는 window가 없으면 무시) */
  if (typeof window !== 'undefined') {
    window.__sme = { compute: compute, earnedDeduction: earnedDeduction, outputTax: outputTax, creditBefore: creditBefore, creditCap: creditCap, monthsInYear: monthsInYear, addYearsStr: addYearsStr, endOfMonthStr: endOfMonthStr, REGIONS: REGIONS };
  }
})();
