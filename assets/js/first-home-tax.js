/* =========================================================
   INSIGHT BRIEF — 생애최초 취득세 감면 계산기 2027 (first-home-tax)
   · 근거: 지방세특례제한법 제36조의3(생애최초 주택 등 구입에 대한 취득세 감면,
           법률 제22178호, 2026.12.31. 공포 · 2027.1.1. 시행),
           지방세법 제11조 제1항 제7호 나목(오피스텔 4%)·제8호(주택 1~3% 누진),
           지방세법 제151조(지방교육세 10%), 농어촌특별세법 제4조·제5조
   · 계산: ① 취득세 산출세액 = 취득당시가액 × 세율(주택 1~3% 누진 / 오피스텔 4%)
           ② 감면 한도 = 300만 원(40세 미만·인구감소지역·전용 60㎡ 이하 3억(수도권 6억) 이하
              연립·다세대·도시형·다가구·오피스텔) 또는 200만 원(그 밖의 12억 원 이하 주택등)
           ③ 산출세액 ≤ 한도 → 면제, 초과 → 한도만큼 공제
           ④ 지방교육세 = 산출세액의 10%(면제 시 0, 공제 시 감면 전 기준)
           ⑤ 농어촌특별세 = 서민주택(주택 85㎡ 이하, 비수도권 읍·면 100㎡ 이하) 비과세,
              그 밖에는 취득가액의 0.2% + 감면세액의 20%
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var LIMIT_HIGH = 3000000;
  var LIMIT_BASE = 2000000;
  var PRICE_CAP = 1200000000;       /* 취득당시가액 12억 원 이하 */
  var SMALL_AREA = 60;              /* 전용면적 60제곱미터 이하 */
  var SMALL_PRICE_CAPITAL = 600000000;  /* 수도권 6억 원 이하 */
  var SMALL_PRICE_LOCAL = 300000000;    /* 비수도권 3억 원 이하 */
  var YOUTH_AGE = 40;               /* 40세 미만 */
  var ADULT_AGE = 19;               /* 미성년자 제외 */

  var TYPES = {
    apt: '아파트',
    condo: '연립·다세대 등 아파트 외 공동주택',
    urban: '도시형 생활주택',
    multi: '다가구주택(호수별 전용면적 기재)',
    detached: '단독주택(다가구 제외)',
    officetel: '주거용 오피스텔'
  };

  var REGIONS = {
    capital: '수도권(서울·인천·경기)',
    noncap_city: '비수도권 도시지역',
    noncap_rural: '비수도권 읍·면 지역'
  };

  function $(id) { return document.getElementById(id); }
  function val(id) { var el = $(id); return el ? String(el.value === undefined || el.value === null ? '' : el.value).trim() : ''; }
  function checked(id) { var el = $(id); return !!(el && el.checked); }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function chip(id, cls, value, desc) {
    var box = $(id);
    if (!box) return;
    box.className = 'fh-req' + (cls ? ' ' + cls : '');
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
  function pct(v) {
    var t = (Math.round(v * 10000) / 10000).toString();
    return t + '%';
  }
  function manwon(n) {
    var eok = 0, man = 0;
    n = Math.round(Number(n) || 0);
    if (n >= 100000000) {
      eok = Math.floor(n / 100000000);
      man = Math.round((n % 100000000) / 10000);
    } else {
      man = Math.round(n / 10000);
    }
    var s = '';
    if (eok > 0) s += eok + '억';
    if (man > 0 || eok === 0) s += (eok > 0 ? ' ' : '') + String(man).replace(/\B(?=(\d{3})+(?!\d))/g, ',') + '만';
    return s + ' 원';
  }

  /* ---------- 주택 취득세율 (지방세법 제11조 제1항 제8호) ---------- */
  function houseRate(price) {
    if (price <= 600000000) return 0.01;
    if (price <= 900000000) return (price * 2 / 300000000 - 3) / 100;
    return 0.03;
  }
  function houseTax(price) {
    if (price <= 600000000) return Math.floor(price / 100);
    if (price <= 900000000) return Math.floor(price * (price * 2 / 300000000 - 3) / 100);
    return Math.floor(price * 3 / 100);
  }

  /* ---------- 생애최초 취득세 감면 계산 (순수 함수) ---------- */
  function compute(input) {
    var type = TYPES[input.type] ? input.type : 'apt';
    var region = REGIONS[input.region] ? input.region : 'capital';
    var isCapital = region === 'capital';
    var isRural = region === 'noncap_rural';
    var price = Math.max(0, Math.round(Number(input.price) || 0));
    var area = Math.max(0, Number(input.area) || 0);
    var age = Math.max(0, Math.floor(Number(input.age) || 0));
    var depop = !!input.depop;

    var noHouse = !!input.noHouse;
    var ownerUse = !!input.ownerUse;
    var after2027 = !!input.after2027;
    var noResale = !!input.noResale;
    var isAdult = age >= ADULT_AGE;
    var isYouth = age < YOUTH_AGE;
    var isHousing = type !== 'officetel';

    /* 세율·산출세액 (원 미만 절사) */
    var rate = isHousing ? houseRate(price) : 0.04;
    var taxBefore = isHousing ? houseTax(price) : Math.floor(price * 4 / 100);

    /* 요건 */
    var baseElig = noHouse && ownerUse && after2027 && isAdult && price > 0;
    var under12 = price > 0 && price <= PRICE_CAP;
    var qualified = baseElig && under12;

    /* 소형 300만 원 요건: 전용 60㎡ 이하 + 3억(수도권 6억) 이하 */
    var smallPriceCap = isCapital ? SMALL_PRICE_CAPITAL : SMALL_PRICE_LOCAL;
    var smallType = (type === 'condo' || type === 'urban' || type === 'multi' || type === 'officetel');
    var small = area > 0 && area <= SMALL_AREA && price > 0 && price <= smallPriceCap && smallType;

    /* 감면 한도 (지방세특례제한법 제36조의3 제1항) */
    var limit = 0;
    var limitReason = '';
    if (!after2027) {
      limitReason = '2027년 1월 1일 이후 취득분만 해당합니다(취득일은 잔금일·등기 접수일 중 빠른 날).';
    } else if (!isAdult) {
      limitReason = '미성년자는 생애최초 취득세 감면 대상이 아닙니다(제36조의3 제1항 단서).';
    } else if (!noHouse) {
      limitReason = '본인 또는 배우자가 주택·오피스텔을 소유한 적이 있어야 합니다(제36조의3 제1항·제3항).';
    } else if (!ownerUse) {
      limitReason = '본인이 거주할 목적(임대·사무실 용도 아님)이어야 합니다.';
    } else if (!(price > 0)) {
      limitReason = '취득가액을 입력하세요.';
    } else if (!under12) {
      limitReason = '취득당시가액이 12억 원을 넘어 감면 대상이 아닙니다.';
    } else if (depop) {
      limit = LIMIT_HIGH;
      limitReason = '인구감소지역 소재 주택등 — 나이·면적과 관계없이 300만 원(제1호 마목)';
    } else if (isYouth) {
      limit = LIMIT_HIGH;
      limitReason = '40세 미만(취득일 기준 만 ' + age + '세) — 주택등 종류와 관계없이 300만 원(제1호 바목)';
    } else if (small) {
      limit = LIMIT_HIGH;
      limitReason = '전용 60㎡ 이하 · ' + (isCapital ? '수도권 6억' : '비수도권 3억') + ' 원 이하 ' +
        (type === 'officetel' ? '오피스텔' : (type === 'condo' ? '아파트 외 공동주택' : (type === 'urban' ? '도시형 생활주택' : '다가구주택'))) +
        ' — 나이와 관계없이 300만 원';
    } else {
      limit = LIMIT_BASE;
      limitReason = (isHousing && type === 'apt' && area <= SMALL_AREA && price <= smallPriceCap)
        ? '아파트는 소형(60㎡·3억/6억) 300만 원 요건에서 빠져 200만 원(제2호)'
        : '그 밖의 12억 원 이하 주택등 — 200만 원(제2호)';
    }

    /* 감면액: 산출세액 ≤ 한도 → 면제, 초과 → 한도만큼 공제 */
    var exempt = false;
    var grant = 0;
    if (limit > 0) {
      if (taxBefore <= limit) { grant = taxBefore; exempt = true; }
      else { grant = limit; }
    }
    var taxAfter = taxBefore - grant;

    /* 지방교육세: 산출세액의 10%. 취득세가 전액 면제되면 함께 면제,
       한도만 공제하는 경우에는 감면 전 산출세액 기준 */
    var eduBefore = Math.floor(taxBefore / 10);
    var eduAfter = exempt ? 0 : eduBefore;

    /* 농어촌특별세: 서민주택(주택 85㎡ 이하, 비수도권 읍·면 100㎡ 이하)은 비과세.
       그 밖에는 ① 취득가액의 0.2%(표준세율 2% × 10%) + ② 감면세액의 20% */
    var seominArea = isCapital || !isRural ? 85 : 100;
    var seomin = isHousing && area > 0 && area <= seominArea;
    var ruralBaseBefore = seomin ? 0 : Math.floor(price * 2 / 1000);
    var ruralGrant = seomin ? 0 : Math.floor(grant / 5);
    var ruralAfter = ruralBaseBefore + ruralGrant;

    /* 총 납부액: 취득세 + 지방교육세 + 농어촌특별세 */
    var totalBefore = taxBefore + eduBefore + ruralBaseBefore;
    var totalAfter = taxAfter + eduAfter + ruralAfter;
    var saved = totalBefore - totalAfter;

    /* 2026년(종전) 규정이면: 40세 미만·오피스텔 300만 원 없음(200만 원·오피스텔 제외) */
    var limitOld = 0;
    if (after2027 === false) {
      limitOld = 0;
    } else if (noHouse && ownerUse && isAdult && price > 0 && price <= PRICE_CAP) {
      if (!isHousing) limitOld = 0;
      else if (depop) limitOld = LIMIT_HIGH;
      else if ((type === 'condo' || type === 'urban' || type === 'multi') && area > 0 && area <= SMALL_AREA && price <= smallPriceCap) limitOld = LIMIT_HIGH;
      else limitOld = LIMIT_BASE;
    }
    var grantOld = limitOld > 0 ? Math.min(taxBefore, limitOld) : 0;
    var taxOldAfter = taxBefore - grantOld;
    var extraSaved = taxOldAfter - taxAfter;

    return {
      type: type, typeName: TYPES[type], region: region, regionName: REGIONS[region],
      isCapital: isCapital, isRural: isRural, depop: depop, age: age,
      isAdult: isAdult, isYouth: isYouth, isHousing: isHousing,
      price: price, area: area,
      rate: rate, ratePct: rate * 100, taxBefore: taxBefore,
      noHouse: noHouse, ownerUse: ownerUse, after2027: after2027, noResale: noResale,
      baseElig: baseElig, under12: under12, qualified: qualified,
      small: small, smallPriceCap: smallPriceCap,
      limit: limit, limitReason: limitReason, grant: grant, exempt: exempt, taxAfter: taxAfter,
      eduBefore: eduBefore, eduAfter: eduAfter,
      seomin: seomin, seominArea: seominArea,
      ruralBaseBefore: ruralBaseBefore, ruralGrant: ruralGrant, ruralAfter: ruralAfter,
      totalBefore: totalBefore, totalAfter: totalAfter, saved: saved,
      limitOld: limitOld, grantOld: grantOld, taxOldAfter: taxOldAfter, extraSaved: extraSaved
    };
  }

  function readInputs() {
    var price = parseNum(val('fh-price'));
    var area = parseNum(val('fh-area'));
    var age = parseNum(val('fh-age'));
    return {
      type: val('fh-type') || 'apt',
      region: val('fh-region') || 'capital',
      price: price === null || price < 0 ? 0 : price,
      area: area === null || area < 0 ? 0 : area,
      age: age === null || age < 0 ? 0 : age,
      depop: checked('fh-depop'),
      noHouse: checked('fh-nohouse'),
      ownerUse: checked('fh-owneruse'),
      after2027: checked('fh-after2027'),
      noResale: checked('fh-noresale')
    };
  }

  /* ---------- 화면 갱신 ---------- */
  function render() {
    var box = $('fh-calc');
    if (!box) return;

    var inp = readInputs();
    var r = compute(inp);

    /* KPI 1 — 적용 감면 한도 */
    if (r.limit > 0) {
      setText('fh-k-limit', manwon(r.limit));
      setText('fh-k-limit-sub', r.limitReason);
      var lk = $('fh-k-limit'); if (lk && lk.parentNode) lk.parentNode.className = 'vw-kpi is-key';
    } else {
      setText('fh-k-limit', '대상 아님');
      setText('fh-k-limit-sub', r.limitReason);
      var lk2 = $('fh-k-limit'); if (lk2 && lk2.parentNode) lk2.parentNode.className = 'vw-kpi is-fail';
    }

    /* KPI 2 — 취득세 감면액 */
    setText('fh-k-grant', won(r.grant));
    if (r.grant === 0) {
      setText('fh-k-grant-sub', '감면 없음 — 산출세액 ' + won(r.taxBefore));
    } else if (r.exempt) {
      setText('fh-k-grant-sub', '산출세액 ' + won(r.taxBefore) + ' ≤ 한도 → 전액 면제');
    } else {
      setText('fh-k-grant-sub', '산출세액 ' + won(r.taxBefore) + ' − 한도 ' + won(r.grant));
    }

    /* KPI 3 — 감면 후 취득세 (본세) */
    setText('fh-k-tax', won(r.taxAfter));
    setText('fh-k-tax-sub', r.taxAfter === 0 ? '취득세 본세 0원' : '취득세 본세 · 지방교육세 ' + won(r.eduAfter) + ' 별도');

    /* KPI 4 — 총 납부액(참고) */
    setText('fh-k-total', won(r.totalAfter));
    if (r.saved > 0) setText('fh-k-total-sub', '지방교육세·농특세 포함 · 감면 전 ' + won(r.totalBefore) + ' 대비 −' + won(r.saved));
    else setText('fh-k-total-sub', '지방교육세·농특세 포함 · 감면 전 ' + won(r.totalBefore));

    /* 단계 칩 4개 */
    if (r.price > 0) {
      chip('fh-st-rate', 'is-pass', pct(r.ratePct),
        r.isHousing
          ? (r.price <= 600000000 ? '주택 6억 원 이하 1%' : (r.price <= 900000000 ? '주택 6~9억 원 누진(취득세법 제11조 제1항 제8호)' : '주택 9억 원 초과 3%'))
          : '주거용 오피스텔은 업무시설 세율 4%(지방세법 제11조 제1항 제7호 나목)');
    } else {
      chip('fh-st-rate', '', '—', '취득가액을 입력하세요');
    }
    if (r.limit > 0) {
      chip('fh-st-limit', 'is-pass', manwon(r.limit), r.limitReason);
    } else {
      chip('fh-st-limit', 'is-fail', '대상 아님', r.limitReason);
    }
    if (r.grant > 0) {
      chip('fh-st-grant', 'is-pass', won(r.grant), r.exempt ? '한도 이하 — 전액 면제' : '한도 ' + won(r.limit) + ' 공제');
    } else {
      chip('fh-st-grant', '', '0원', '감면 없음');
    }
    if (r.taxAfter === 0) {
      chip('fh-st-tax', 'is-pass', '0원', '취득세 본세 면제' + (r.eduAfter === 0 ? ' · 지방교육세도 0원' : ''));
    } else {
      chip('fh-st-tax', '', won(r.taxAfter), '지방교육세 ' + won(r.eduAfter) + ' · 농특세 ' + won(r.ruralAfter) + ' 별도');
    }

    /* 판정 문장 */
    var msg;
    var desc = r.typeName + ' · ' + r.regionName + ' · 취득가액 ' + won(r.price) +
      (r.area > 0 ? ' · 전용 ' + r.area + '㎡' : '') + ' · 만 ' + r.age + '세';
    if (r.limit > 0) {
      msg = '<b>' + desc + '</b> 조건은 <b>생애최초 취득세 감면 한도 ' + manwon(r.limit) + '</b> 대상입니다(' + r.limitReason + '). ' +
        '취득세율 ' + pct(r.ratePct) + '로 산출한 취득세 ' + won(r.taxBefore) + '에서 <b>' + won(r.grant) + '</b>을 ' +
        (r.exempt ? '전액 면제받아' : '공제받아') + ' <b>취득세 ' + won(r.taxAfter) + '</b>' +
        (r.eduAfter > 0 ? ', 지방교육세 ' + won(r.eduAfter) : ', 지방교육세 0원') +
        (r.ruralAfter > 0 ? ', 농어촌특별세 ' + won(r.ruralAfter) : ', 농어촌특별세 0원') +
        '으로 <b>총 ' + won(r.totalAfter) + '</b>을 냅니다.';
      if (r.extraSaved > 0) {
        msg += r.limitOld > 0
          ? ' 2026년까지 종전 규정(한도 ' + manwon(r.limitOld) + ')이었다면 취득세를 ' + won(r.taxOldAfter) + ' 냈으므로, 2027년 개정으로 <b>' + won(r.extraSaved) + '</b>이 더 줄었습니다.'
          : ' 2026년까지는 오피스텔이 감면 대상이 아니어서 취득세 ' + won(r.taxOldAfter) + '을 전액 냈으므로, 2027년 개정으로 <b>' + won(r.extraSaved) + '</b>이 줄었습니다.';
      }
    } else {
      msg = '<b>' + desc + '</b> 조건은 생애최초 취득세 감면 대상이 아닙니다 — ' + r.limitReason +
        ' 취득세는 ' + pct(r.ratePct) + ' 기준 <b>' + won(r.taxBefore) + '</b>' +
        (r.eduAfter > 0 ? ' + 지방교육세 ' + won(r.eduAfter) : '') +
        (r.ruralAfter > 0 ? ' + 농어촌특별세 ' + won(r.ruralAfter) : '') +
        '으로 총 <b>' + won(r.totalAfter) + '</b>입니다.';
    }
    var vBox = $('fh-verdict');
    if (vBox) vBox.className = 'vw-verdict ' + (r.limit > 0 ? 'is-pass' : 'is-fail');
    var vm = $('fh-verdict-msg');
    if (vm) vm.innerHTML = msg;

    /* 산정 내역 패널 */
    setText('fh-p-type', r.typeName);
    setText('fh-p-price', won(r.price));
    setText('fh-p-area', r.area > 0 ? r.area + '㎡' : '—');
    setText('fh-p-region', r.regionName + (r.depop ? ' · 인구감소지역' : ''));
    setText('fh-p-age', '만 ' + r.age + '세' + (r.isYouth ? ' (40세 미만)' : '') + (r.isAdult ? '' : ' (미성년)'));
    setText('fh-p-rate', pct(r.ratePct) + (r.isHousing ? ' (주택 표준세율)' : ' (오피스텔 4%)'));
    setText('fh-p-before', won(r.taxBefore));
    setText('fh-p-reason', r.limitReason);
    setText('fh-p-limit', r.limit > 0 ? manwon(r.limit) : '대상 아님');
    setText('fh-p-grant', r.exempt ? '−' + won(r.grant) + ' (전액 면제)' : (r.grant > 0 ? '−' + won(r.grant) + ' (한도 공제)' : '0원'));
    setText('fh-p-taxafter', won(r.taxAfter));
    setText('fh-p-edu', won(r.eduAfter) + (r.exempt ? ' (면제)' : (r.eduBefore > 0 ? ' (산출세액의 10%)' : '')));
    setText('fh-p-ruralbase', won(r.ruralBaseBefore) + (r.seomin ? ' (서민주택 비과세)' : ' (취득가액 0.2%)'));
    setText('fh-p-ruralgrant', r.seomin ? '0원 (서민주택 비과세)' : (r.grant > 0 ? won(r.ruralGrant) + ' (감면세액의 20%)' : '0원'));
    setText('fh-p-rural', won(r.ruralAfter));
    setText('fh-p-total', won(r.totalAfter));
    setText('fh-p-totalbefore', won(r.totalBefore));
    setText('fh-p-saved', r.saved > 0 ? '−' + won(r.saved) : '0원');
    setText('fh-p-prev', r.limitOld > 0
      ? '한도 ' + manwon(r.limitOld) + ' → 감면 후 취득세 ' + won(r.taxOldAfter) + (r.extraSaved > 0 ? ' (2027년 개정으로 ' + won(r.extraSaved) + ' 추가 절감)' : ' (변동 없음)')
      : '감면 없음 (오피스텔은 2026년까지 감면 대상이 아니었습니다)');
    setText('fh-p-note', '취득세 산출세액은 원 미만을 버렸습니다. 지방교육세는 산출세액의 10%로 계산하고, 취득세가 전액 면제되면 함께 면제·한도만 공제하면 감면 전 기준으로 두었습니다. ' +
      '농어촌특별세는 서민주택(주택 85㎡ 이하, 비수도권 읍·면 100㎡ 이하)은 비과세, 그 밖에는 취득가액의 0.2%와 감면세액의 20%를 더했습니다. 실제 세액은 위택스와 관할 시·군·구에서 확인하세요.');

    var ruralRow = $('fh-p-ruralrow');
    if (ruralRow) ruralRow.hidden = false;

    /* 체크리스트 */
    var checks = [];
    function check(k, text) { checks.push({ k: k, text: text }); }

    if (r.price <= 0) {
      check('no', '취득가액을 입력하면 계산합니다.');
    } else {
      if (r.price <= PRICE_CAP) {
        check('ok', '취득당시가액 ' + won(r.price) + '은 <b>12억 원 이하</b>입니다(취득당시가액 = 실거래가액, 지방세특례제한법 제36조의3 제1항).');
      } else {
        check('no', '취득당시가액 ' + won(r.price) + '이 <b>12억 원을 넘어</b> 생애최초 취득세 감면 대상이 아닙니다.');
      }
      if (r.after2027) {
        check('ok', '취득일이 <b>2027년 1월 1일 이후</b>입니다. 취득일은 잔금 납부일과 등기 접수일 가운데 빠른 날입니다(지방세법 시행령 제20조). 2028년 12월 31일까지 취득분이 대상입니다.');
      } else {
        check('no', '2027년 1월 1일 전 취득분은 종전 규정(한도 200만 원·오피스텔 제외)이 적용됩니다. 2027년 취득분부터 새 기준을 적용합니다.');
      }
      if (r.isYouth) {
        check('ok', '취득일 기준 만 ' + r.age + '세로 <b>40세 미만</b>입니다. 주택·오피스텔 종류와 면적에 관계없이 <b>300만 원</b> 한도가 적용됩니다(제1호 바목).');
      } else {
        check('note', '취득일 기준 만 ' + r.age + '세로 40세 이상입니다. 40세 미만 300만 원 한도(제1호 바목)는 적용되지 않습니다.');
      }
      if (r.depop) {
        check('ok', '<b>인구감소지역</b> 소재 주택등은 나이·면적과 관계없이 300만 원 한도입니다(제1호 마목).');
      } else if (r.small) {
        check('ok', '전용 ' + r.area + '㎡(60㎡ 이하) · ' + won(r.price) + ' (' + (r.isCapital ? '수도권 6억' : '비수도권 3억') + ' 원 이하) ' + r.typeName + '으로 나이와 관계없이 <b>300만 원</b> 한도입니다(제1호 가~라목).');
      } else if (r.isYouth) {
        check('note', '전용 60㎡ 이하·3억 원(수도권 6억 원) 이하 소형 요건에는 해당하지 않지만, 40세 미만이라 <b>300만 원</b> 한도(제1호 바목)가 적용됩니다.');
      } else if (r.isHousing) {
        check('note', '300만 원 한도 요건(전용 60㎡ 이하·3억 원[수도권 6억 원] 이하 연립·다세대·도시형·다가구·오피스텔, 인구감소지역, 40세 미만)에 해당하지 않아 <b>200만 원</b> 한도가 적용됩니다. 아파트는 소형이어도 300만 원 요건에서 빠집니다.');
      } else {
        check('note', '오피스텔은 2027년 1월 1일 이후 취득분부터 감면 대상입니다. 전용 60㎡ 이하·3억 원(수도권 6억 원) 이하이거나 40세 미만이면 300만 원, 그 밖에는 200만 원 한도입니다.');
      }
      if (!r.noHouse) {
        check('no', '본인 또는 배우자가 주택·오피스텔을 소유한 적이 있으면 감면받을 수 없습니다. 다만 2027년 1월 1일 전에 취득한 오피스텔은 보유·처분 이력이 있어도 주택을 가진 것으로 보지 않습니다(제3항 제7호).');
      } else {
        check('ok', '본인과 배우자가 주택등을 소유한 사실이 없는 경우로 계산했습니다. 2027년 1월 1일 이후 취득한 오피스텔은 주택처럼 세어, 나중에 아파트를 살 때 생애최초 감면이 막힙니다.');
      }
      if (!r.ownerUse) {
        check('no', '본인이 거주할 목적이 아니면(임대·사무실 등) 감면받을 수 없습니다.');
      } else {
        check('ok', '본인이 거주할 목적으로 취득하는 것으로 계산했습니다. 사무실 용도·부가가치세 환급 목적·월세 목적은 감면 요건에 맞지 않습니다.');
      }
      if (r.exempt) {
        check('ok', '산출세액 ' + won(r.taxBefore) + '이 한도 ' + won(r.limit) + ' 이하라 <b>취득세 전액 면제</b>입니다(지방교육세도 함께 0원으로 계산).');
      } else if (r.grant > 0) {
        check('ok', '산출세액 ' + won(r.taxBefore) + '에서 한도 <b>' + won(r.grant) + '</b>을 공제해 취득세 ' + won(r.taxAfter) + '을 냅니다.');
      }
      if (r.ruralAfter > 0) {
        check('note', '농어촌특별세 ' + won(r.ruralAfter) + '이 별도로 붙습니다 — 취득가액의 0.2%(' + won(r.ruralBaseBefore) + ')' +
          (r.ruralGrant > 0 ? ' + 감면세액의 20%(' + won(r.ruralGrant) + ')' : '') +
          '. 서민주택(주택 85㎡ 이하, 수도권 외 읍·면 100㎡ 이하)은 비과세, 오피스텔은 주택이 아니라 비과세가 없습니다.');
      } else {
        check('ok', '농어촌특별세는 0원입니다 — 전용 ' + (r.area || 0) + '㎡ 주택으로 서민주택(국민주택 규모 이하)에 해당해 취득세 감면분까지 비과세입니다(농어촌특별세법 제4조).');
      }
      if (!r.noResale) {
        check('note', '취득일부터 3년 안에 매각·증여·임대 등 다른 용도로 쓰면 감면받은 취득세를 이자와 함께 추징합니다(제36조의3 제4항).');
      } else {
        check('ok', '취득일부터 3년 안에 매각·증여·임대 계획이 없으면 감면이 유지됩니다. 3년 안에 팔거나 세를 놓으면 감면세액을 이자와 함께 추징합니다(배우자 지분 이전은 예외).');
      }
      check('note', '취득세는 취득일부터 60일 안에 신고·납부하면서 감면신청서를 함께 냅니다(등기를 먼저 하면 등기 접수일까지). 위택스·관할 구청 세무과에서 신고합니다.');
      if (r.extraSaved > 0) {
        check('ok', r.limitOld > 0
          ? '2026년까지 종전 규정이었다면 한도 ' + manwon(r.limitOld) + '으로 취득세 ' + won(r.taxOldAfter) + '을 냈습니다. 2027년 개정으로 <b>' + won(r.extraSaved) + '</b>이 더 줄었습니다.'
          : '2026년까지는 오피스텔이 감면 대상이 아니어서 취득세 ' + won(r.taxOldAfter) + '을 전액 냈습니다. 2027년 개정으로 <b>' + won(r.extraSaved) + '</b>이 줄었습니다.');
      }
    }

    var ul = $('fh-checks');
    if (ul) {
      ul.innerHTML = checks.map(function (c) {
        var mark = c.k === 'ok' ? '확인' : (c.k === 'no' ? '제외' : '주의');
        return '<li class="is-' + c.k + '"><span class="m">' + mark + '</span><span>' + c.text + '</span></li>';
      }).join('');
    }
  }

  /* ---------- 초기화·복사 ---------- */
  var DEFAULTS = null;
  var CHECK_IDS = ['fh-depop', 'fh-nohouse', 'fh-owneruse', 'fh-after2027', 'fh-noresale'];
  var VALUE_IDS = ['fh-type', 'fh-region', 'fh-price', 'fh-area', 'fh-age'];
  function snapshotDefaults() {
    DEFAULTS = {};
    for (var i = 0; i < VALUE_IDS.length; i++) { var el = $(VALUE_IDS[i]); if (el) DEFAULTS[VALUE_IDS[i]] = el.value; }
    for (var j = 0; j < CHECK_IDS.length; j++) DEFAULTS[CHECK_IDS[j]] = checked(CHECK_IDS[j]);
  }
  function resetAll() {
    if (!DEFAULTS) return;
    for (var i = 0; i < VALUE_IDS.length; i++) { var el = $(VALUE_IDS[i]); if (el) el.value = DEFAULTS[VALUE_IDS[i]]; }
    for (var j = 0; j < CHECK_IDS.length; j++) { var c = $(CHECK_IDS[j]); if (c) c.checked = !!DEFAULTS[CHECK_IDS[j]]; }
    render();
  }
  function copyResult() {
    var inp = readInputs();
    var r = compute(inp);
    var lines = [];
    lines.push('[생애최초 취득세 감면 계산 — 2027년]');
    lines.push('물건: ' + r.typeName + ' · 취득가액 ' + won(r.price) + (r.area > 0 ? ' · 전용 ' + r.area + '㎡' : '') + ' · ' + r.regionName + (r.depop ? ' · 인구감소지역' : ''));
    lines.push('취득일 기준 만 나이: ' + r.age + '세' + (r.isYouth ? ' (40세 미만)' : ''));
    lines.push('취득세율: ' + pct(r.ratePct) + ' → 산출세액(감면 전 취득세): ' + won(r.taxBefore));
    lines.push('감면 한도: ' + (r.limit > 0 ? manwon(r.limit) + ' (' + r.limitReason + ')' : '대상 아님 — ' + r.limitReason));
    lines.push('감면액: ' + won(r.grant) + (r.exempt ? ' (전액 면제)' : ''));
    lines.push('감면 후 취득세: ' + won(r.taxAfter));
    lines.push('지방교육세: ' + won(r.eduAfter) + ' / 농어촌특별세: ' + won(r.ruralAfter));
    lines.push('총 납부액(취득세+지방교육세+농특세): ' + won(r.totalAfter) + ' (감면 전 ' + won(r.totalBefore) + ', −' + won(r.saved) + ')');
    lines.push('2026년 종전 규정이면: ' + (r.limitOld > 0 ? '한도 ' + manwon(r.limitOld) + ' → 취득세 ' + won(r.taxOldAfter) : '감면 없음'));
    lines.push('※ 예상 참고용 · 화면 안에서만 계산 · 근거: 지방세특례제한법 제36조의3(법률 제22178호, 2027.1.1. 시행), 지방세법 제11조·제151조, 농어촌특별세법 제4조·제5조');
    var txt = lines.join('\n');
    var msg = $('fh-copy-msg');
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
    var ids = VALUE_IDS.concat(CHECK_IDS);
    for (var k = 0; k < ids.length; k++) {
      var el = $(ids[k]); if (!el) continue;
      el.addEventListener('input', render);
      el.addEventListener('change', render);
    }
    var cb = $('fh-copy'); if (cb) cb.addEventListener('click', copyResult);
    var rb = $('fh-reset'); if (rb) rb.addEventListener('click', resetAll);
    render();
  }

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
    else init();
  }

  /* QA 하네스용 (브라우저에서는 전역 오염 없음) */
  if (typeof window !== 'undefined') {
    window.__fh = { compute: compute, houseRate: houseRate, houseTax: houseTax, won: won, manwon: manwon, parseNum: parseNum, readInputs: readInputs, render: render, TYPES: TYPES, REGIONS: REGIONS, LIMIT_HIGH: LIMIT_HIGH, LIMIT_BASE: LIMIT_BASE, PRICE_CAP: PRICE_CAP };
  }
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { compute: compute, houseRate: houseRate, houseTax: houseTax, won: won, manwon: manwon };
  }
})();
