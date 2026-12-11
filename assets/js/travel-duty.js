/* =========================================================
   INSIGHT BRIEF — 해외여행 귀국 휴대품 관세 계산기 (travel-duty)
   · 입력: 여행자·미성년·입국장 국산품, 술·담배·향수 한도,
           품목별 수량·개당가·간이세율, 적용 환율
   · 출력: 800달러 면세 판정, 초과분 과세가격, 간이세율 세액,
           자진신고 감면(30%·20만 원 한도), 미신고 가산세(40·60%)
   · 근거: 관세법 제96조·제241조, 시행령 제96조·별표2·제247조,
           시행규칙 제48조, 여행자 및 승무원 휴대품 통관에 관한 고시
   · 모든 계산은 브라우저 안에서만. 서버로 아무것도 보내지 않습니다.
   · 화면 문구는 페이지 언어(html lang)에 맞춰 이 파일 안에서 고릅니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  var T = {
    ko: {
      locale: 'ko-KR',
      won: '원', usd: '달러',
      ok: '한도 안', over: '한도 초과', none: '해당 없음',
      room: '면세 여력', excess: '초과',
      perPerson: '1인 800달러 × {n}명',
      lessDomestic: '입국장 국산품 {d} 차감',
      minorNote: '19세 미만 {m}명은 술·담배 면세범위가 없습니다.',
      listTitle: '일반물품',
      listGeneralOk: '일반물품 합계는 {t}이고, 면세범위 {r} 안이라 일반물품에는 세금이 붙지 않습니다.',
      listGeneralOver: '면세범위를 넘는 금액은 {e}입니다(일반물품 {t} − 면세범위 {r}). 이 금액이 과세 대상입니다.',
      listAlcOk: '술 {l}L / {u} — 한도(성인 {a}명 기준 {al}L / {au}) 안입니다.',
      listAlcOver: '술이 한도를 넘었습니다(성인 {a}명 기준 {al}L / {au}). 넘은 술은 간이세율이 아니라 관세·주세·교육세·부가세를 세목별로 계산합니다.',
      listCigOk: '담배 {c}개비 — 한도 {cl}개비 안입니다.',
      listCigOver: '담배가 한도 {cl}개비를 넘었습니다. 담배는 간이세율 대상이 아니어서 세관이 세목별로 계산합니다.',
      listPerfOk: '향수 {p}mL — 한도 {pl}mL 안입니다.',
      listPerfOver: '향수 {p}mL가 한도 {pl}mL를 넘었습니다. 넘는 분은 세관이 병 단위로 판정합니다(간이세율 15%).',
      singleItem: '800달러를 넘는 물품이 있습니다. 한 품목(1개·1세트)은 여행자 1명의 면세범위로만 처리되므로 실제 공제액이 이 계산보다 적을 수 있습니다.',
      taxNone: '과세 대상 금액이 없어 예상 세액은 0원입니다.',
      taxSome: '과세가격 {b}에 간이세율을 적용한 산출세액은 {t}입니다. 자진신고하면 {d}을 감면받아 {p}을 냅니다. 총 취득가 대비 실효세율은 {e}%입니다.',
      taxNoAllow: '입국장 면세점 국산품이 기본면세범위를 모두 채워 일반물품 전액이 과세 대상입니다.',
      totalSub: '일반물품 합계 {u}',
      dedSub: '면세범위 {r}',
      baseSub: '총 취득가의 {p}%',
      paySub: '자진신고 후',
      flat45: '정액+초과분 45%',
      repSelf: '산출세액의 30% 감면',
      repPenal: '납부세액의 40% 가산',
      repPenal2: '납부세액의 60% 가산',
      repNote: '자진신고 {p} · 미신고 적발 {q} · 차이 {g}. 같은 물건이라도 신고 여부로 {g}이 갈립니다.',
      repNoteZero: '현재 조건에서는 세액이 0원이라 신고 여부에 따른 차이가 없습니다. 다만 술·담배 한도를 넘었다면 세관 계산이 따로 붙습니다.',
      copy: '면세범위 {r} · 총 취득가 {t} · 과세가격 {b} · 예상세액 {p}(자진신고 후) · 미신고 적발 시 {q}',
      dash: '—'
    },
    en: {
      locale: 'en-US',
      won: 'KRW', usd: 'USD',
      ok: 'Within limit', over: 'Over limit', none: 'None',
      room: 'duty-free room', excess: 'over',
      perPerson: 'USD 800 × {n} traveller(s)',
      lessDomestic: 'less {d} bought at arrival duty-free',
      minorNote: '{m} traveller(s) under 19 have no alcohol or tobacco allowance.',
      listTitle: 'General goods',
      listGeneralOk: 'General goods total {t}, within the {r} allowance, so no duty is charged on them.',
      listGeneralOver: 'The amount above the allowance is {e} ({t} of goods minus the {r} allowance). That amount is taxable.',
      listAlcOk: 'Alcohol {l}L costing {u} - within the allowance ({al}L and {au} for {a} adult(s)).',
      listAlcOver: 'Alcohol is over the allowance ({al}L and {au} for {a} adult(s)). Excess alcohol is not taxed at the simplified rate: customs applies duty, liquor tax, education tax and VAT separately.',
      listCigOk: 'Cigarettes {c} sticks - within the {cl}-stick allowance.',
      listCigOver: 'Cigarettes exceed the {cl}-stick allowance. Tobacco is outside the simplified rate and customs taxes it item by item.',
      listPerfOk: 'Perfume {p}mL - within the {pl}mL allowance.',
      listPerfOver: 'Perfume {p}mL exceeds the {pl}mL allowance. Customs decides per bottle (15% simplified rate).',
      singleItem: 'One item is worth more than USD 800. A single item or set is treated as brought in by one traveller, so the deduction actually applied can be smaller than this calculation.',
      taxNone: 'There is no taxable amount, so the expected duty is 0.',
      taxSome: 'The simplified rate on a taxable value of {b} gives {t}. Declaring it yourself cuts {d}, so you pay {p}. That is {e}% of the total purchase value.',
      taxNoAllow: 'Goods bought at the arrival duty-free shop use up the whole allowance, so all general goods are taxable.',
      totalSub: 'General goods total {u}',
      dedSub: 'Allowance {r}',
      baseSub: '{p}% of the purchase value',
      paySub: 'after self-declaration',
      flat45: 'flat + 45% of excess',
      repSelf: '30% off the computed duty',
      repPenal: '40% added to the duty',
      repPenal2: '60% added to the duty',
      repNote: 'Self-declaration {p} · caught undeclared {q} · difference {g}. The same goods cost {g} more if you do not declare them.',
      repNoteZero: 'With no duty in this case there is no difference between declaring and not. If alcohol or tobacco is over its allowance, customs adds that separately.',
      copy: 'Allowance {r} · purchase {t} · taxable value {b} · expected duty {p} (self-declared) · if caught undeclared {q}',
      dash: '—'
    },
    zh: {
      locale: 'zh-CN',
      won: '韩元', usd: '美元',
      ok: '在限额内', over: '超出限额', none: '无',
      room: '免税额度', excess: '超出',
      perPerson: '每人 800 美元 × {n}人',
      lessDomestic: '扣除入境免税店国产商品 {d}',
      minorNote: '未满 19 岁的 {m} 人没有酒类、烟草免税额度。',
      listTitle: '一般物品',
      listGeneralOk: '一般物品合计 {t}，在 {r} 免税额度内，不征收关税。',
      listGeneralOver: '超出免税额度的金额为 {e}（一般物品 {t} − 免税额度 {r}），该金额需缴税。',
      listAlcOk: '酒类 {l}L、{u} — 在限额内（成人 {a} 名可带 {al}L、{au}）。',
      listAlcOver: '酒类超过限额（成人 {a} 名可带 {al}L、{au}）。超出的酒不适用简易税率，关税、酒税、教育税、增值税分别计算。',
      listCigOk: '香烟 {c} 支 — 在 {cl} 支限额内。',
      listCigOver: '香烟超过 {cl} 支限额。烟草不适用简易税率，由海关按税目计算。',
      listPerfOk: '香水 {p}mL — 在 {pl}mL 限额内。',
      listPerfOver: '香水 {p}mL 超过 {pl}mL 限额。超出部分由海关按瓶判定（简易税率 15%）。',
      singleItem: '有单件价格超过 800 美元的物品。单件（1个·1套）只按 1 名旅客的免税额度处理，实际扣除额可能小于此计算。',
      taxNone: '没有应纳税金额，预计税额为 0。',
      taxSome: '对应税价格 {b} 适用简易税率，税额为 {t}。主动申报可减免 {d}，实缴 {p}，占总购置金额的 {e}%。',
      taxNoAllow: '入境免税店购买的国产商品已占满基本免税额度，一般物品全额需缴税。',
      totalSub: '一般物品合计 {u}',
      dedSub: '免税额度 {r}',
      baseSub: '占购置金额的 {p}%',
      paySub: '主动申报后',
      flat45: '定额+超出部分45%',
      repSelf: '税额减免30%',
      repPenal: '税额加征40%',
      repPenal2: '税额加征60%',
      repNote: '主动申报 {p} · 未申报被查 {q} · 差额 {g}。同样物品，是否申报差 {g}。',
      repNoteZero: '当前条件下税额为 0，申报与否没有差额。若酒类、烟草超限，海关会另行计算。',
      copy: '免税额度 {r} · 购置金额 {t} · 应税价格 {b} · 预计税额 {p}（主动申报后）· 未申报被查 {q}',
      dash: '—'
    },
    ja: {
      locale: 'ja-JP',
      won: 'ウォン', usd: 'ドル',
      ok: '範囲内', over: '超過', none: 'なし',
      room: '免税枠', excess: '超過',
      perPerson: '1人800ドル × {n}人',
      lessDomestic: '入国免税店の国産品 {d} を差し引き',
      minorNote: '19歳未満の{m}人は酒・たばこの免税枠がありません。',
      listTitle: '一般物品',
      listGeneralOk: '一般物品の合計は {t} で、免税枠 {r} の範囲内のため関税はかかりません。',
      listGeneralOver: '免税枠を超える金額は {e} です（一般物品 {t} − 免税枠 {r}）。この金額が課税対象です。',
      listAlcOk: '酒 {l}L / {u} — 枠内です（成人{a}人で {al}L / {au}）。',
      listAlcOver: '酒が枠を超えています（成人{a}人で {al}L / {au}）。超えた酒は簡易税率ではなく、関税・酒税・教育税・付加価値を個別に計算します。',
      listCigOk: 'たばこ {c}本 — {cl}本の枠内です。',
      listCigOver: 'たばこが {cl}本の枠を超えています。たばこは簡易税率の対象外で、税目ごとに計算されます。',
      listPerfOk: '香水 {p}mL — {pl}mL の枠内です。',
      listPerfOver: '香水 {p}mL が {pl}mL の枠を超えています。超えた分は税関が瓶単位で判定します（簡易税率15%）。',
      singleItem: '800ドルを超える物品があります。1個・1セットの物品は旅行者1人の免税枠でしか処理されないため、実際の控除額はこの計算より少なくなることがあります。',
      taxNone: '課税対象額がないため、予想税額は0です。',
      taxSome: '課税価格 {b} に簡易税率を適用した税額は {t} です。自己申告で {d} が減額され、{p} を納めます。購入額に対する実効税率は {e}% です。',
      taxNoAllow: '入国免税店の国産品が免税枠をすべて使うため、一般物品は全額が課税対象です。',
      totalSub: '一般物品の合計 {u}',
      dedSub: '免税枠 {r}',
      baseSub: '購入額の {p}%',
      paySub: '自己申告後',
      flat45: '定額+超過分45%',
      repSelf: '税額の30%減',
      repPenal: '税額の40%加算',
      repPenal2: '税額の60%加算',
      repNote: '自己申告 {p} · 未申告で発覚 {q} · 差額 {g}。同じ物品でも申告の有無で {g} 変わります。',
      repNoteZero: 'この条件では税額が0のため、申告の有無で差はありません。酒・たばこが枠を超えていれば税関が別に計算します。',
      copy: '免税枠 {r} · 購入額 {t} · 課税価格 {b} · 予想税額 {p}（自己申告後）· 未申告で発覚 {q}',
      dash: '—'
    }
  };
  var t = T[CODE];

  var SPECIAL = {
    watch: { flat: 288450, threshold: 1923000 },
    bag: { flat: 288450, threshold: 1923000 },
    jewel: { flat: 721200, threshold: 4808000 }
  };
  var RATE = { general: 15, apparel: 18, fur: 19, antler: 21, gamble: 47 };

  var $ = function (id) { return document.getElementById(id); };
  var nf = new Intl.NumberFormat(t.locale, { maximumFractionDigits: 0 });
  var nf1 = new Intl.NumberFormat(t.locale, { maximumFractionDigits: 1 });

  function num(el, def) {
    if (!el) return def;
    var v = parseFloat(el.value);
    return isFinite(v) ? v : def;
  }
  function krw(v) { return '₩' + nf.format(Math.round(v)); }
  function usd(v) { return '$' + nf.format(Math.round(v)); }
  function pct(v) { return nf1.format(v) + '%'; }
  function fill(str, map) {
    return str.replace(/\{(\w+)\}/g, function (m, k) {
      return map[k] !== undefined ? map[k] : m;
    });
  }
  function floor10(v) { return Math.floor(v / 10) * 10; }

  // 품목 한 줄의 세율 가중치(공제 순서 결정용)와 실제 세액
  function weight(cat, rate) {
    if (SPECIAL[cat]) return 45;
    if (cat === 'custom') return isFinite(rate) ? rate : 0;
    return RATE[cat] || 15;
  }
  function taxOf(cat, base, rate) {
    if (base <= 0) return 0;
    if (SPECIAL[cat]) {
      var s = SPECIAL[cat];
      return base > s.threshold ? s.flat + (base - s.threshold) * 0.45 : base * 0.15;
    }
    if (cat === 'custom') return base * (isFinite(rate) ? rate : 0) / 100;
    return base * (RATE[cat] || 15) / 100;
  }
  function rateLabel(cat, base, rate) {
    if (SPECIAL[cat]) return base > SPECIAL[cat].threshold ? t.flat45 : '15%';
    if (cat === 'custom') return nf1.format(isFinite(rate) ? rate : 0) + '%';
    return (RATE[cat] || 15) + '%';
  }

  function rows() {
    return Array.prototype.slice.call(document.querySelectorAll('#dt-items .dt-item')).map(function (row) {
      var cat = row.querySelector('.dt-cat').value;
      var rate = parseFloat(row.querySelector('.dt-rate').value);
      return {
        row: row,
        cat: cat,
        rate: rate,
        name: (row.querySelector('.dt-name').value || '').trim(),
        qty: Math.max(0, num(row.querySelector('.dt-qty'), 1)),
        unit: Math.max(0, num(row.querySelector('.dt-unit'), 0))
      };
    });
  }

  function recalc() {
    var travelers = Math.max(1, Math.round(num($('dt-travelers'), 1)));
    var minors = Math.min(travelers, Math.max(0, Math.round(num($('dt-minors'), 0))));
    var adults = travelers - minors;
    var domestic = Math.max(0, num($('dt-domestic'), 0));
    var fx = Math.max(1, num($('dt-fx'), 1320));
    var alcL = Math.max(0, num($('dt-alc-l'), 0));
    var alcUsd = Math.max(0, num($('dt-alc-usd'), 0));
    var cig = Math.max(0, num($('dt-cig'), 0));
    var perf = Math.max(0, num($('dt-perfume'), 0));

    // 1) 일반물품 면세범위
    var allowanceUsd = Math.max(0, 800 * travelers - domestic);
    var list = rows();
    var totalUsd = list.reduce(function (s, r) { return s + r.qty * r.unit; }, 0);
    var overUsd = Math.max(0, totalUsd - allowanceUsd);

    $('dt-room').textContent = usd(allowanceUsd);
    $('dt-room-sub').textContent = fill(t.perPerson, { n: travelers }) +
      (domestic > 0 ? ' · ' + fill(t.lessDomestic, { d: usd(domestic) }) : '');

    // 2) 술·담배·향수 한도
    var alcLimitL = 2 * adults, alcLimitUsd = 400 * adults;
    var cigLimit = 200 * adults, perfLimit = 100 * travelers;
    var alcOver = (alcL > 0 || alcUsd > 0) && (alcL > alcLimitL || alcUsd > alcLimitUsd || adults === 0);
    var cigOver = cig > cigLimit || adults === 0 && cig > 0;
    var perfOver = perf > perfLimit;
    var hasAlc = alcL > 0 || alcUsd > 0;

    function setKpi(id, value, sub, over) {
      var box = $(id), b = box.querySelector('b'), i = box.querySelector('i');
      b.textContent = value;
      i.textContent = sub;
      box.classList.remove('is-pass', 'is-fail');
      if (over === true) box.classList.add('is-fail');
      if (over === false) box.classList.add('is-pass');
    }
    setKpi('dt-kpi-alc', hasAlc ? (alcOver ? t.over : t.ok) : t.none,
      alcLimitL > 0 ? nf1.format(alcLimitL) + 'L · ' + usd(alcLimitUsd) : t.none, hasAlc ? alcOver : null);
    setKpi('dt-kpi-cig', cig > 0 ? (cigOver ? t.over : t.ok) : t.none,
      nf.format(cigLimit) + (CODE === 'ko' ? '개비' : CODE === 'ja' ? '本' : CODE === 'zh' ? '支' : ' sticks'),
      cig > 0 ? cigOver : null);
    setKpi('dt-kpi-perf', perf > 0 ? (perfOver ? t.over : t.ok) : t.none,
      nf1.format(perfLimit) + 'mL', perf > 0 ? perfOver : null);

    // 3) 한도 체크 목록
    var ul = $('dt-limit-list');
    var items = [];
    items.push({
      ok: overUsd <= 0,
      text: overUsd <= 0
        ? fill(t.listGeneralOk, { t: usd(totalUsd), r: usd(allowanceUsd) })
        : fill(t.listGeneralOver, { t: usd(totalUsd), r: usd(allowanceUsd), e: usd(overUsd) })
    });
    items.push({
      ok: !alcOver,
      text: hasAlc
        ? fill(alcOver ? t.listAlcOver : t.listAlcOk, {
            l: nf1.format(alcL), u: usd(alcUsd), a: adults,
            al: nf1.format(alcLimitL), au: usd(alcLimitUsd)
          })
        : (CODE === 'ko' ? '술은 입력하지 않았습니다.' : CODE === 'ja' ? '酒は入力していません。' : CODE === 'zh' ? '未填写酒类。' : 'No alcohol entered.')
    });
    items.push({
      ok: !cigOver,
      text: cig > 0
        ? fill(cigOver ? t.listCigOver : t.listCigOk, { c: nf.format(cig), cl: nf.format(cigLimit) })
        : (CODE === 'ko' ? '담배는 입력하지 않았습니다.' : CODE === 'ja' ? 'たばこは入力していません。' : CODE === 'zh' ? '未填写烟草。' : 'No tobacco entered.')
    });
    items.push({
      ok: !perfOver,
      text: perf > 0
        ? fill(perfOver ? t.listPerfOver : t.listPerfOk, { p: nf1.format(perf), pl: nf1.format(perfLimit) })
        : (CODE === 'ko' ? '향수는 입력하지 않았습니다.' : CODE === 'ja' ? '香水は入力していません。' : CODE === 'zh' ? '未填写香水。' : 'No perfume entered.')
    });
    if (minors > 0) items.push({ ok: false, text: fill(t.minorNote, { m: minors }) });
    if (list.some(function (r) { return r.qty * r.unit > 800; })) {
      items.push({ ok: false, text: t.singleItem });
    }

    ul.innerHTML = items.map(function (it) {
      return '<li class="' + (it.ok ? 'is-ok' : 'is-no') + '"><span class="m">' + (it.ok ? 'OK' : '!') +
        '</span><span>' + it.text + '</span></li>';
    }).join('');

    // 4) 공제 배분 — 세율이 높은 품목부터
    var work = list.map(function (r, i) {
      return { i: i, w: weight(r.cat, r.rate), value: r.qty * r.unit * fx };
    });
    var order = work.slice().sort(function (a, b) { return b.w - a.w; });
    var left = allowanceUsd * fx;
    work.forEach(function (r) { r.ded = 0; });
    order.forEach(function (r) {
      if (left <= 0) return;
      var ded = Math.min(left, r.value);
      r.ded = ded;
      left -= ded;
    });

    var totalWon = totalUsd * fx;
    var taxSum = 0;
    var baseSum = 0;
    var tbody = [];
    list.forEach(function (r, i) {
      var w = work[i];
      var base = Math.max(0, w.value - w.ded);
      var tax = floor10(taxOf(r.cat, base, r.rate));
      taxSum += tax;
      baseSum += base;
      var label = r.row.querySelector('.dt-cat').selectedOptions[0].textContent;
      tbody.push('<tr>' +
        '<td>' + (r.name || t.dash) + '</td>' +
        '<td>' + label + '</td>' +
        '<td class="num">' + krw(w.value) + '</td>' +
        '<td class="num">' + krw(base) + '</td>' +
        '<td class="num">' + rateLabel(r.cat, base, r.rate) + '</td>' +
        '<td class="num">' + (tax > 0 ? krw(tax) : t.dash) + '</td>' +
        '</tr>');
    });
    $('dt-rows').innerHTML = tbody.join('');

    // 5) 결과 카드
    $('dt-total').textContent = krw(totalWon);
    $('dt-total-sub').textContent = fill(t.totalSub, { u: usd(totalUsd) });
    $('dt-ded').textContent = krw(Math.min(totalWon, allowanceUsd * fx));
    $('dt-ded-sub').textContent = fill(t.dedSub, { r: usd(allowanceUsd) });
    $('dt-base').textContent = krw(baseSum);
    $('dt-base-sub').textContent = totalWon > 0 ? fill(t.baseSub, { p: nf1.format(baseSum / totalWon * 100) }) : t.dash;

    var cut = Math.min(taxSum * 0.3, 200000);
    var pay = taxSum - cut;
    var penalRate = $('dt-repeat').checked ? 0.6 : 0.4;
    var penal = taxSum * (1 + penalRate);
    var eff = totalWon > 0 ? pay / totalWon * 100 : 0;

    $('dt-pay').textContent = krw(pay);
    $('dt-pay-sub').textContent = t.paySub;

    // 6) 판정 문장
    var vbox = $('dt-verdict'), vtext = $('dt-verdict-text');
    vbox.classList.remove('is-pass');
    if (taxSum <= 0) {
      vbox.classList.add('is-pass');
      vtext.innerHTML = overUsd > 0 && allowanceUsd <= 0 ? t.taxNoAllow : t.taxNone;
    } else {
      vtext.innerHTML = fill(t.taxSome, {
        b: krw(baseSum), t: krw(taxSum), d: krw(cut), p: krw(pay), e: nf1.format(eff)
      });
    }

    // 7) 신고 비교
    $('dt-rep-self').textContent = krw(pay);
    $('dt-rep-self-sub').textContent = t.repSelf;
    $('dt-rep-cut').textContent = krw(cut);
    $('dt-rep-penal').textContent = krw(floor10(penal));
    $('dt-rep-penal-sub').textContent = $('dt-repeat').checked ? t.repPenal2 : t.repPenal;
    $('dt-rep-gap').textContent = krw(floor10(penal) - pay);
    $('dt-rep-note').textContent = taxSum <= 0
      ? t.repNoteZero
      : fill(t.repNote, { p: krw(pay), q: krw(floor10(penal)), g: krw(floor10(penal) - pay) });

    // 복사 버튼이 읽을 값
    window.__dtSummary = fill(t.copy, {
      r: usd(allowanceUsd), t: krw(totalWon), b: krw(baseSum), p: krw(pay), q: krw(floor10(penal))
    });
  }

  function syncRateWrap(row) {
    var wrap = row.querySelector('.dt-rate-wrap');
    var isCustom = row.querySelector('.dt-cat').value === 'custom';
    if (wrap) wrap.hidden = !isCustom;
  }

  function bindRow(row) {
    Array.prototype.forEach.call(row.querySelectorAll('input, select'), function (el) {
      el.addEventListener('input', recalc);
      el.addEventListener('change', function () {
        if (el.classList.contains('dt-cat')) syncRateWrap(row);
        recalc();
      });
    });
    var del = row.querySelector('.dt-del');
    if (del) del.addEventListener('click', function () {
      var all = document.querySelectorAll('#dt-items .dt-item');
      if (all.length <= 1) return;
      row.parentNode.removeChild(row);
      recalc();
    });
    syncRateWrap(row);
  }

  document.addEventListener('DOMContentLoaded', function () {
    Array.prototype.forEach.call(document.querySelectorAll('#dt-items .dt-item'), bindRow);

    $('dt-add').addEventListener('click', function () {
      var all = document.querySelectorAll('#dt-items .dt-item');
      var clone = all[all.length - 1].cloneNode(true);
      clone.querySelector('.dt-name').value = '';
      clone.querySelector('.dt-cat').value = 'general';
      clone.querySelector('.dt-qty').value = '1';
      clone.querySelector('.dt-unit').value = '';
      clone.querySelector('.dt-rate').value = '15';
      $('dt-items').appendChild(clone);
      bindRow(clone);
      recalc();
    });

    $('dt-repeat').addEventListener('change', recalc);

    $('dt-copy').addEventListener('click', function () {
      var text = window.__dtSummary || '';
      if (!text) return;
      var btn = $('dt-copy');
      function done() { btn.textContent = CODE === 'ko' ? '복사했습니다' : CODE === 'ja' ? 'コピーしました' : CODE === 'zh' ? '已复制' : 'Copied'; setTimeout(function () { btn.textContent = CODE === 'ko' ? '결과 복사' : CODE === 'ja' ? '結果をコピー' : CODE === 'zh' ? '复制结果' : 'Copy result'; }, 1600); }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () { window.prompt('', text); });
      } else {
        window.prompt('', text);
      }
    });

    recalc();
  });
})();
