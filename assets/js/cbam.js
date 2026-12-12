/* =========================================================
   INSIGHT BRIEF — EU CBAM 인증서 비용 계산기 (cbam-calculator)
   · 입력: 원산지·품목(기본값·벤치마크 프리셋), 물량, 수입 연도,
           배출량 경로(기본값/실측), 인증서 가격, 환율, 검증비
   · 출력: 톤당 인증서·비용, 연간 총비용, 항목 분해, 기본값 vs 실측
           손익분기, 2026~2034 연도별 추이, 50톤 면제 판정
   · 근거: 규정 (EU) 2023/956 제6조·제9조·제21조·제31조,
           지침 2003/87/EC 제10a조 제1a항, 이행규정 (EU) 2025/2621·
           (EU) 2026/1740(기본값·마크업), (EU) 2025/2620(벤치마크·SEFA),
           규정 (EU) 2025/2083(50톤 면제)
   · 모든 계산은 브라우저 안에서만. 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* 연도별 CBAM 계수(무상할당 유지 비율)와 기본값 마크업 */
  var YEARS = {
    2026: { factor: 0.975, markup: 0.10 },
    2027: { factor: 0.95, markup: 0.20 },
    2028: { factor: 0.90, markup: 0.30 },
    2029: { factor: 0.775, markup: 0.30 },
    2030: { factor: 0.515, markup: 0.30 },
    2031: { factor: 0.39, markup: 0.30 },
    2032: { factor: 0.265, markup: 0.30 },
    2033: { factor: 0.14, markup: 0.30 },
    2034: { factor: 0, markup: 0.30 }
  };
  var YEAR_LIST = [2026, 2027, 2028, 2029, 2030, 2031, 2032, 2033, 2034];
  var CSCF = 1;               /* 2026~2030년 100% */
  var EXEMPT_TONNES = 50;     /* 수입자 연간 합계 기준 */

  var PRESETS = {
    kr7208: { def: 2.118, bench: 1.370 },
    cn7208: { def: 3.187, bench: 1.370 },
    tr7207: { def: 2.310, bench: 1.364 }
  };

  var T = {
    ko: {
      locale: 'ko-KR',
      won: '원', eur: '유로',
      none: '—',
      certPer: '{c} tCO₂e',
      costPer: '€{e}',
      wonPer: '약 {w}원',
      totalCert: '{n}개',
      totalEur: '€{e}',
      totalWon: '{w}원',
      verdict: '{y}년 · {p} 기준으로 인증서는 톤당 {c} tCO₂e, 톤당 비용은 €{e}({w}원)입니다. {t}톤이면 인증서 {n}개, 연간 €{T}({W}원)입니다.',
      verdictZero: '이 조건에서는 인증서 의무가 0입니다. 배출량이 벤치마크의 무상할당 조정치 이하입니다.',
      checkExempt50: '연간 {t}톤 — 50톤 이하입니다. 수입자의 연간 합계가 50톤 이하면 신고·인증서 의무가 없습니다(수소·전력 제외).',
      checkOver50: '연간 {t}톤 — 50톤을 넘습니다. 50톤은 선적 한 건이 아니라 수입자의 연간 합계 기준입니다.',
      checkDefault: '기본값 경로 — {d} × (1 + {m}%) = {see} tCO₂e/톤',
      checkActual: '실측 경로 — 검증받은 {see} tCO₂e/톤',
      checkSefa: '무상할당 조정 {sefa} tCO₂e/톤 ({b} × {f}%) — 이 값을 넘는 배출량이 전액 대상입니다.',
      rowSee: '고유 내재배출량(SEE)',
      rowSefa: '고유 내재무상할당량(SEFA)',
      rowPaid: '원산지 탄소가격 차감',
      rowNet: '톤당 인증서',
      rowPrice: '인증서 가격',
      rowCostT: '톤당 비용',
      rowCostTWon: '톤당 비용(원화)',
      rowCerts: '연간 인증서 수량',
      rowTotal: '연간 총비용',
      calcSee: '{d} × (1 + {m}%)',
      calcActual: '검증 실측값',
      calcSefa: '{b} × {f}% × CSCF {c}%',
      calcPaid: '{p} € ÷ €{price}',
      calcNet: '{see} − {sefa} − {paid}',
      calcPrice: '2026년 분기 평균 또는 직접 입력',
      calcCostT: '{c} × €{price}',
      calcCerts: '{c}/톤 × {t}톤',
      calcTotal: '{c} × €{price}',
      tPer: '톤당',
      saveT: '€{s}',
      saveYear: '€{y}({w}원)',
      beTonnes: '{b}톤',
      beNone: '해당 없음',
      cmpSaveGood: '실측이 기본값보다 톤당 €{s} 낮습니다. 연간 {t}톤이면 €{y}({w}원)이 줄어듭니다. 검증비 €{v}는 약 {b}톤에서 회수되므로, 이 물량이면 검증이 이득입니다.',
      cmpSaveBad: '실측이 기본값보다 톤당 €{s} 낮지만, 검증비 €{v}를 회수하려면 {b}톤이 필요합니다. 연간 {t}톤으로는 검증비가 더 큽니다.',
      cmpNoSave: '실측 {a} tCO₂e/톤이 기본값(마크업 포함 {d})보다 낮지 않아 검증으로 줄일 금액이 없습니다. 기본값을 낮추려면 실측을 그 아래로 관리해야 합니다.',
      rowDefault: '기본값 경로',
      rowActual: '실측 경로',
      exemptYes: '연간 {t}톤으로 50톤 이하입니다. 수입자 전체 CBAM 물품 합계가 50톤 이하면 이 물품은 신고·인증서 대상이 아닙니다(수소·전력 제외).',
      exemptNo: '연간 {t}톤으로 50톤을 넘습니다. 이 선적 하나가 아니라 수입자의 연간 합계가 기준이므로, 고객의 다른 CBAM 물품까지 확인해야 합니다.',
      copy: '참고용'
    },
    en: {
      locale: 'en-US',
      won: 'KRW', eur: 'EUR',
      none: '—',
      certPer: '{c} tCO₂e',
      costPer: '€{e}',
      wonPer: '≈ KRW {w}',
      totalCert: '{n}',
      totalEur: '€{e}',
      totalWon: 'KRW {w}',
      verdict: '{y} · {p}: {c} tCO₂e of certificates per tonne and €{e} (KRW {w}) per tonne. At {t} tonnes that is {n} certificates and €{T} (KRW {W}) a year.',
      verdictZero: 'Under these inputs no certificate is due: emissions are at or below the free-allocation adjustment for the benchmark.',
      checkExempt50: '{t} tonnes a year - at or below the 50-tonne threshold. An importer whose total CBAM goods stay at or below 50 tonnes a year is exempt (hydrogen and electricity excluded).',
      checkOver50: '{t} tonnes a year - above the 50-tonne threshold. The threshold counts the importer\u2019s annual total, not one shipment.',
      checkDefault: 'Default-value route - {d} × (1 + {m}%) = {see} tCO₂e/t',
      checkActual: 'Actual-value route - verified {see} tCO₂e/t',
      checkSefa: 'Free-allocation adjustment {sefa} tCO₂e/t ({b} × {f}%) - emissions above this are charged in full.',
      rowSee: 'Specific embedded emissions (SEE)',
      rowSefa: 'Specific embedded free allocation (SEFA)',
      rowPaid: 'Carbon price paid deduction',
      rowNet: 'Certificates per tonne',
      rowPrice: 'Certificate price',
      rowCostT: 'Cost per tonne',
      rowCostTWon: 'Cost per tonne in won',
      rowCerts: 'Certificates a year',
      rowTotal: 'Total cost a year',
      calcSee: '{d} × (1 + {m}%)',
      calcActual: 'verified actual value',
      calcSefa: '{b} × {f}% × CSCF {c}%',
      calcPaid: '{p} € ÷ €{price}',
      calcNet: '{see} − {sefa} − {paid}',
      calcPrice: '2026 quarterly or entered',
      calcCostT: '{c} × €{price}',
      calcCerts: '{c}/t × {t} t',
      calcTotal: '{c} × €{price}',
      tPer: 'per tonne',
      saveT: '€{s}',
      saveYear: '€{y} (KRW {w})',
      beTonnes: '{b} t',
      beNone: 'not applicable',
      cmpSaveGood: 'Actual emissions are €{s} a tonne lower than the default. At {t} tonnes a year the saving is €{y} (KRW {w}). Verification at €{v} pays back after about {b} tonnes, so at this volume it is worth it.',
      cmpSaveBad: 'Actual emissions are €{s} a tonne lower, but recovering the €{v} verification cost needs {b} tonnes. At {t} tonnes a year the verification costs more than it saves.',
      cmpNoSave: 'Actual emissions of {a} tCO₂e/t are not below the default ({d} with mark-up), so verification would not cut the bill. Actual emissions must be lower than the default for verification to pay.',
      rowDefault: 'Default route',
      rowActual: 'Actual route',
      exemptYes: '{t} tonnes a year is at or below 50 tonnes. If the importer\u2019s total CBAM goods stay at or below 50 tonnes a year, these goods need no declaration or certificates (hydrogen and electricity excluded).',
      exemptNo: '{t} tonnes a year is above 50 tonnes. The threshold counts the importer\u2019s annual total rather than one shipment, so check the buyer\u2019s other CBAM goods too.',
      copy: 'estimate'
    },
    zh: {
      locale: 'zh-CN',
      won: '韩元', eur: '欧元',
      none: '—',
      certPer: '{c} tCO₂e',
      costPer: '€{e}',
      wonPer: '约 {w} 韩元',
      totalCert: '{n} 个',
      totalEur: '€{e}',
      totalWon: '{w} 韩元',
      verdict: '{y}年、{p} 条件下每吨需 {c} tCO₂e 证书，每吨成本 €{e}（{w} 韩元）。{t} 吨则为 {n} 个证书，全年 €{T}（{W} 韩元）。',
      verdictZero: '该条件下证书义务为 0：排放量不高于基准的免费配额调整量。',
      checkExempt50: '全年 {t} 吨 — 未超过 50 吨。进口商全年 CBAM 货物合计不超过 50 吨时免于申报与提交证书（氢、电力除外）。',
      checkOver50: '全年 {t} 吨 — 超过 50 吨。50 吨按进口商全年合计而非单次装运计算。',
      checkDefault: '默认值路径 — {d} × (1 + {m}%) = {see} tCO₂e/吨',
      checkActual: '实测路径 — 经核查的 {see} tCO₂e/吨',
      checkSefa: '免费配额调整 {sefa} tCO₂e/吨（{b} × {f}%）— 超出部分全额计费。',
      rowSee: '单位内含排放量(SEE)',
      rowSefa: '单位内含免费配额(SEFA)',
      rowPaid: '原产国碳价扣减',
      rowNet: '每吨证书数量',
      rowPrice: '证书价格',
      rowCostT: '每吨成本',
      rowCostTWon: '每吨成本（韩元）',
      rowCerts: '全年证书数量',
      rowTotal: '全年总成本',
      calcSee: '{d} × (1 + {m}%)',
      calcActual: '核查实测值',
      calcSefa: '{b} × {f}% × CSCF {c}%',
      calcPaid: '{p} € ÷ €{price}',
      calcNet: '{see} − {sefa} − {paid}',
      calcPrice: '2026 年季度均价或直接输入',
      calcCostT: '{c} × €{price}',
      calcCerts: '{c}/吨 × {t} 吨',
      calcTotal: '{c} × €{price}',
      tPer: '每吨',
      saveT: '€{s}',
      saveYear: '€{y}（{w} 韩元）',
      beTonnes: '{b} 吨',
      beNone: '不适用',
      cmpSaveGood: '实测比默认值每吨低 €{s}。全年 {t} 吨可省 €{y}（{w} 韩元）。核查费 €{v} 约在 {b} 吨时收回，此产量下核查有利。',
      cmpSaveBad: '实测每吨低 €{s}，但收回 €{v} 核查费需要 {b} 吨。全年 {t} 吨时核查费更高。',
      cmpNoSave: '实测 {a} tCO₂e/吨并不低于默认值（含加成 {d}），核查无法减少账单。实测须低于默认值才有意义。',
      rowDefault: '默认值路径',
      rowActual: '实测路径',
      exemptYes: '全年 {t} 吨，未超过 50 吨。进口商全年 CBAM 货物合计不超过 50 吨时无需申报与证书（氢、电力除外）。',
      exemptNo: '全年 {t} 吨，超过 50 吨。该门槛按进口商全年合计计算，需一并确认客户的其它 CBAM 货物。',
      copy: '参考'
    },
    ja: {
      locale: 'ja-JP',
      won: 'ウォン', eur: 'ユーロ',
      none: '—',
      certPer: '{c} tCO₂e',
      costPer: '€{e}',
      wonPer: '約 {w}ウォン',
      totalCert: '{n}個',
      totalEur: '€{e}',
      totalWon: '{w}ウォン',
      verdict: '{y}年・{p}の条件では、証明書は1トンあたり {c} tCO₂e、費用は1トン €{e}（{w}ウォン）です。{t}トンなら証明書 {n}個、年間 €{T}（{W}ウォン）です。',
      verdictZero: 'この条件では証明書の義務は0です。排出量がベンチマークの無償割当調整値以下です。',
      checkExempt50: '年間 {t}トン — 50トン以下です。輸入者の年間合計が50トン以下なら申告・証明書の義務はありません（水素・電力除く）。',
      checkOver50: '年間 {t}トン — 50トンを超えます。50トンは1回の船積みではなく輸入者の年間合計で判定します。',
      checkDefault: 'デフォルト値ルート — {d} × (1 + {m}%) = {see} tCO₂e/t',
      checkActual: '実測ルート — 検証済み {see} tCO₂e/t',
      checkSefa: '無償割当調整 {sefa} tCO₂e/t（{b} × {f}%）— これを超える排出量は全額が対象です。',
      rowSee: '固有内包排出量(SEE)',
      rowSefa: '固有内包無償割当(SEFA)',
      rowPaid: '原産国の炭素価格控除',
      rowNet: '1トンあたり証明書',
      rowPrice: '証明書価格',
      rowCostT: '1トンあたり費用',
      rowCostTWon: '1トンあたり費用（ウォン）',
      rowCerts: '年間証明書数',
      rowTotal: '年間総費用',
      calcSee: '{d} × (1 + {m}%)',
      calcActual: '検証済み実測値',
      calcSefa: '{b} × {f}% × CSCF {c}%',
      calcPaid: '{p} € ÷ €{price}',
      calcNet: '{see} − {sefa} − {paid}',
      calcPrice: '2026年は四半期平均または入力値',
      calcCostT: '{c} × €{price}',
      calcCerts: '{c}/t × {t}t',
      calcTotal: '{c} × €{price}',
      tPer: '1トンあたり',
      saveT: '€{s}',
      saveYear: '€{y}（{w}ウォン）',
      beTonnes: '{b}トン',
      beNone: '該当なし',
      cmpSaveGood: '実測はデフォルト値より1トン €{s} 低くなります。年間 {t}トンなら €{y}（{w}ウォン）の削減です。検証費 €{v} は約 {b}トンで回収できるため、この数量なら検証が有利です。',
      cmpSaveBad: '実測は1トン €{s} 低くなりますが、検証費 €{v} の回収には {b}トンが必要です。年間 {t}トンでは検証費のほうが大きくなります。',
      cmpNoSave: '実測 {a} tCO₂e/t はデフォルト値（加算込み {d}）を下回らないため、検証しても削減できません。デフォルト値を下回る実測管理が必要です。',
      rowDefault: 'デフォルト値ルート',
      rowActual: '実測ルート',
      exemptYes: '年間 {t}トンで50トン以下です。輸入者の年間CBAM貨物合計が50トン以下なら申告・証明書の対象外です（水素・電力除く）。',
      exemptNo: '年間 {t}トンで50トンを超えます。1回の船積みではなく輸入者の年間合計が基準なので、顧客の他のCBAM貨物も確認が必要です。',
      copy: '参考値'
    }
  };

  var t = T[CODE] || T.ko;

  function $(id) { return document.getElementById(id); }
  function num(v) { var n = parseFloat(v); return isFinite(n) ? n : 0; }

  var nfCache = {};
  function fmt(v, dec) {
    var key = t.locale + '|' + dec;
    if (!nfCache[key]) {
      nfCache[key] = new Intl.NumberFormat(t.locale, {
        minimumFractionDigits: dec, maximumFractionDigits: dec
      });
    }
    return nfCache[key].format(v);
  }
  function eur(v, dec) { return '€' + fmt(v, dec == null ? 2 : dec); }
  function won(v) { return t.locale === 'ko' ? '₩' + fmt(Math.round(v), 0) : fmt(Math.round(v), 0); }
  function fill(str, map) {
    return String(str).replace(/\{(\w+)\}/g, function (m, k) {
      return Object.prototype.hasOwnProperty.call(map, k) ? map[k] : m;
    });
  }

  function readInputs() {
    var productKey = $('cb-product').value;
    var preset = PRESETS[productKey] || null;
    var mode = document.querySelector('input[name="cb-mode"]:checked');
    return {
      preset: preset,
      productKey: productKey,
      tonnes: Math.max(0, num($('cb-tonnes').value)),
      year: parseInt($('cb-year').value, 10) || 2026,
      mode: mode ? mode.value : 'default',
      defVal: Math.max(0, num($('cb-default-v').value)),
      actual: Math.max(0, num($('cb-actual-v').value)),
      bench: Math.max(0, num($('cb-bench').value)),
      price: Math.max(0, num($('cb-price-v').value)),
      fx: Math.max(0, num($('cb-fx').value)),
      verify: Math.max(0, num($('cb-verify-cost').value)),
      paid: Math.max(0, num($('cb-paid').value))
    };
  }

  function calcRoute(see, bench, factor, price, tonnes, paid) {
    var sefa = factor * CSCF * bench;
    var paidCerts = price > 0 ? paid / price : 0;
    var net = Math.max(0, see - sefa - paidCerts);
    var certs = net * tonnes;
    return {
      sefa: sefa, paidCerts: paidCerts, net: net, certs: certs,
      costPerT: net * price, total: certs * price
    };
  }

  function render() {
    var f = readInputs();
    var y = YEARS[f.year] || YEARS[2026];
    var markup = f.mode === 'default' ? y.markup : 0;
    var see = f.mode === 'default' ? f.defVal * (1 + markup) : f.actual;
    var r = calcRoute(see, f.bench, y.factor, f.price, f.tonnes, f.paid);
    var label = f.mode === 'default' ? 'default' : 'actual';

    /* 01 KPI */
    $('cb-k-cert').textContent = fill(t.certPer, { c: fmt(r.net, 5) });
    $('cb-k-cert-sub').textContent = fill(t.calcNet, {
      see: fmt(see, 4), sefa: fmt(r.sefa, 5), paid: fmt(r.paidCerts, 4)
    });
    $('cb-k-pert').textContent = eur(r.costPerT);
    $('cb-k-pert-sub').textContent = fill(t.wonPer, { w: won(r.costPerT * f.fx) });
    $('cb-k-certs').textContent = fill(t.totalCert, { n: fmt(r.certs, 2) });
    $('cb-k-certs-sub').textContent = fill(t.calcCerts, { c: fmt(r.net, 5), t: fmt(f.tonnes, 0) });
    $('cb-k-total').textContent = eur(r.total);
    $('cb-k-total-sub').textContent = fill(t.totalWon, { w: won(r.total * f.fx) });

    /* 청구서 문장 */
    var v = $('cb-verdict'), vm = $('cb-verdict-msg');
    if (r.net <= 0) {
      v.className = 'vw-verdict is-pass';
      vm.textContent = t.verdictZero;
    } else {
      v.className = 'vw-verdict';
      vm.textContent = fill(t.verdict, {
        y: f.year, p: label === 'default' ? t.rowDefault : t.rowActual,
        c: fmt(r.net, 5), e: fmt(r.costPerT, 2), w: fmt(Math.round(r.costPerT * f.fx), 0),
        t: fmt(f.tonnes, 0), n: fmt(r.certs, 2), T: fmt(r.total, 2),
        W: fmt(Math.round(r.total * f.fx), 0)
      });
    }

    /* 체크 목록 */
    var items = [];
    items.push({
      ok: f.tonnes <= EXEMPT_TONNES,
      text: f.tonnes <= EXEMPT_TONNES
        ? fill(t.checkExempt50, { t: fmt(f.tonnes, 0) })
        : fill(t.checkOver50, { t: fmt(f.tonnes, 0) })
    });
    items.push({
      ok: true,
      text: label === 'default'
        ? fill(t.checkDefault, { d: fmt(f.defVal, 3), m: fmt(markup * 100, 0), see: fmt(see, 4) })
        : fill(t.checkActual, { see: fmt(see, 4) })
    });
    items.push({
      ok: true,
      text: fill(t.checkSefa, { sefa: fmt(r.sefa, 5), b: fmt(f.bench, 3), f: fmt(y.factor * 100, 1) })
    });
    var list = $('cb-checks');
    list.innerHTML = items.map(function (it) {
      return '<li class="' + (it.ok ? 'is-ok' : 'is-no') + '"><span class="m">' +
        (it.ok ? 'OK' : '!') + '</span><span>' + it.text + '</span></li>';
    }).join('');

    /* 분해 표 */
    var rows = [
      [t.rowSee, fmt(see, 4), label === 'default'
        ? fill(t.calcSee, { d: fmt(f.defVal, 3), m: fmt(markup * 100, 0) })
        : t.calcActual],
      [t.rowSefa, '−' + fmt(r.sefa, 5), fill(t.calcSefa, { b: fmt(f.bench, 3), f: fmt(y.factor * 100, 1), c: fmt(CSCF * 100, 0) })],
      [t.rowPaid, '−' + fmt(r.paidCerts, 4), fill(t.calcPaid, { p: fmt(f.paid, 2), price: fmt(f.price, 2) })],
      [t.rowNet, fmt(r.net, 5), fill(t.calcNet, { see: fmt(see, 4), sefa: fmt(r.sefa, 5), paid: fmt(r.paidCerts, 4) })],
      [t.rowPrice, eur(f.price), t.calcPrice],
      [t.rowCostT, eur(r.costPerT), fill(t.calcCostT, { c: fmt(r.net, 5), price: fmt(f.price, 2) })],
      [t.rowCerts, fmt(r.certs, 2), fill(t.calcCerts, { c: fmt(r.net, 5), t: fmt(f.tonnes, 0) })],
      [t.rowTotal, eur(r.total), fill(t.calcTotal, { c: fmt(r.net, 5), price: fmt(f.price, 2) })]
    ];
    $('cb-break').innerHTML = rows.map(function (row, i) {
      return '<tr' + (i === 3 ? ' class="is-now"' : '') + '><td>' + row[0] +
        '</td><td class="num">' + row[1] + '</td><td class="mono">' + row[2] + '</td></tr>';
    }).join('');

    /* 02 기본값 vs 실측 */
    var seeDefault = f.defVal * (1 + y.markup);
    var rd = calcRoute(seeDefault, f.bench, y.factor, f.price, f.tonnes, f.paid);
    var ra = calcRoute(f.actual, f.bench, y.factor, f.price, f.tonnes, f.paid);
    var saveT = rd.costPerT - ra.costPerT;
    var saveYear = saveT * f.tonnes;
    var beTonnes = saveT > 0 ? f.verify / saveT : null;

    $('cb-k-save').textContent = eur(Math.max(0, saveT));
    $('cb-k-save-sub').textContent = t.tPer;
    $('cb-k-saveyear').textContent = eur(Math.max(0, saveYear));
    $('cb-k-saveyear-sub').textContent = won(Math.max(0, saveYear) * f.fx);
    $('cb-k-be').textContent = beTonnes === null ? t.beNone : fill(t.beTonnes, { b: fmt(beTonnes, 0) });
    $('cb-k-be-sub').textContent = f.verify > 0 ? eur(f.verify) : t.beNone;

    var cv = $('cb-cmp-verdict'), cm = $('cb-cmp-msg');
    if (saveT <= 0) {
      cv.className = 'vw-verdict is-fail';
      cm.textContent = fill(t.cmpNoSave, { a: fmt(f.actual, 3), d: fmt(seeDefault, 4) });
    } else if (beTonnes !== null && beTonnes <= f.tonnes) {
      cv.className = 'vw-verdict is-pass';
      cm.textContent = fill(t.cmpSaveGood, {
        s: fmt(saveT, 2), t: fmt(f.tonnes, 0), y: fmt(saveYear, 2),
        w: fmt(Math.round(saveYear * f.fx), 0), v: fmt(f.verify, 0), b: fmt(beTonnes, 0)
      });
    } else {
      cv.className = 'vw-verdict is-fail';
      cm.textContent = fill(t.cmpSaveBad, {
        s: fmt(saveT, 2), v: fmt(f.verify, 0),
        b: beTonnes === null ? t.beNone : fmt(beTonnes, 0), t: fmt(f.tonnes, 0)
      });
    }

    $('cb-cmp-rows').innerHTML = [
      [t.rowDefault, rd],
      [t.rowActual, ra]
    ].map(function (pair, i) {
      var row = pair[1];
      return '<tr' + (i === 0 ? ' class="is-now"' : '') + '><td>' + pair[0] +
        '</td><td class="num">' + fmt(row.net, 5) + '</td><td class="num">' + eur(row.costPerT) +
        '</td><td class="num">' + eur(row.total) + '</td></tr>';
    }).join('');

    /* 03 연도별 */
    $('cb-year-rows').innerHTML = YEAR_LIST.map(function (yr) {
      var yy = YEARS[yr];
      var markupY = f.mode === 'default' ? yy.markup : 0;
      var seeY = f.mode === 'default' ? f.defVal * (1 + markupY) : f.actual;
      var ry = calcRoute(seeY, f.bench, yy.factor, f.price, f.tonnes, f.paid);
      return '<tr' + (yr === f.year ? ' class="is-now"' : '') + '><td>' + yr + '</td>' +
        '<td class="num">' + fmt(yy.factor * 100, 1) + '%</td>' +
        '<td class="num">' + (f.mode === 'default' ? fmt(yy.markup * 100, 0) + '%' : t.none) + '</td>' +
        '<td class="num">' + fmt(ry.net, 4) + '</td>' +
        '<td class="num">' + eur(ry.costPerT) + '</td>' +
        '<td class="num">' + eur(ry.total) + '</td></tr>';
    }).join('');

    /* 04 50톤 */
    var ev = $('cb-exempt'), em = $('cb-exempt-msg');
    if (f.tonnes <= EXEMPT_TONNES) {
      ev.className = 'vw-verdict is-pass';
      em.textContent = fill(t.exemptYes, { t: fmt(f.tonnes, 0) });
    } else {
      ev.className = 'vw-verdict is-fail';
      em.textContent = fill(t.exemptNo, { t: fmt(f.tonnes, 0) });
    }
  }

  /* 프리셋 → 기본값·벤치마크 채우기 */
  function applyPreset() {
    var key = $('cb-product').value;
    var p = PRESETS[key];
    if (!p) return;
    $('cb-default-v').value = p.def;
    $('cb-bench').value = p.bench;
  }

  function bind() {
    var ids = ['cb-tonnes', 'cb-year', 'cb-default-v', 'cb-actual-v', 'cb-bench',
      'cb-price-v', 'cb-fx', 'cb-verify-cost', 'cb-paid'];
    ids.forEach(function (id) {
      var el = $(id);
      if (el) {
        el.addEventListener('input', render);
        el.addEventListener('change', render);
      }
    });
    Array.prototype.forEach.call(document.querySelectorAll('input[name="cb-mode"]'), function (el) {
      el.addEventListener('change', render);
    });
    $('cb-product').addEventListener('change', function () {
      applyPreset();
      render();
    });
    $('cb-price-sel').addEventListener('change', function () {
      var v = $('cb-price-sel').value;
      if (v !== 'custom') $('cb-price-v').value = v;
      render();
    });
    $('cb-price-v').addEventListener('input', function () {
      var sel = $('cb-price-sel');
      var match = Array.prototype.filter.call(sel.options, function (o) {
        return o.value !== 'custom' && Math.abs(parseFloat(o.value) - num($('cb-price-v').value)) < 0.005;
      })[0];
      sel.value = match ? match.value : 'custom';
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { bind(); render(); });
  } else {
    bind();
    render();
  }
})();
