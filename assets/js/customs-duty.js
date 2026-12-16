/* =========================================================
   INSIGHT BRIEF — 해외직구 관부가세 계산기 (customs-duty)
   · 입력: 품목(기본세율·목록통관 배제 여부·개별소비세 기준가격), 발송국,
           물품가격·국제 배송비·보험료(USD), 함께 통관되는 물품가격,
           과세환율, 자가사용 여부, 수량
   · 출력: 통관 방식(목록통관·간이수입신고·일반수입신고), 면세/과세,
           관세 + 부가세 (+ 개별소비세·교육세), 총 지출, 판정 근거
   · 근거: 관세법 제30조·제94조, 시행규칙 제45조 제2항 제1호(150달러),
           「특송물품 수입통관 사무처리에 관한 고시」 제9조·별표 1·2,
           「수입통관 사무처리에 관한 고시」 제67조·제68조(합산과세),
           부가가치세법 제29조 제2항·제30조(10%),
           개별소비세법 제1조 제2항 제2호·제8조·시행령 제4조
   · 모든 판정은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 기준값 ---------- */
  var L_ = {
    free: 150,          /* 수입신고 시 면세 기준 (물품가격, USD) */
    listUs: 200,        /* 미국 발송 목록통관 한도 (한·미 FTA 특례) */
    listOther: 150,     /* 그 외 목록통관 한도 */
    simple: 2000,       /* 간이수입신고 상한 */
    vat: 0.10,          /* 부가가치세율 */
    excise: 0.20,       /* 개별소비세율 (기준가격 초과분) */
    edu: 0.30,          /* 교육세 (개별소비세의 30%) */
    fx: 1317.78         /* 2026-12-13~19 관세청 고시환율 */
  };

  /* 품목: r=기본세율, excl=목록통관 배제, ex=개별소비세 기준가격(원), nocalc=계산 제외 */
  var ITEMS = {
    clothing:  { r: 0.13 },
    shoes:     { r: 0.13 },
    bag:       { r: 0.08, ex: 2000000 },
    watch:     { r: 0.08, ex: 2000000 },
    jewel:     { r: 0.08, ex: 5000000 },
    cosmetics: { r: 0.08 },
    toy:       { r: 0.08 },
    accessory: { r: 0.08 },
    phone:     { r: 0.00 },
    elec:      { r: 0.08 },
    sports:    { r: 0.08 },
    health:    { r: 0.08, excl: 1 },
    food:      { r: 0.08, excl: 1 },
    funccos:   { r: 0.08, excl: 1 },
    alcohol:   { r: 0, excl: 1, nocalc: 1 },
    custom:    {}
  };

  var T = {
    ko: {
      dash: '—',
      routeList: '목록통관', routeSimple: '간이수입신고', routeGeneral: '일반수입신고',
      dRouteList: '수입신고 없이 통과 · 비과세',
      dRouteSimple: '한도 초과 ~ $2,000 이하',
      dRouteGeneral: '배제 품목 또는 $2,000 초과',
      kFree: '면세', kTaxed: '과세', kNoCalc: '계산 제외',
      dTaxFree: '관세 · 부가세 0원',
      dTaxNoCalc: '주류·담배는 세목이 달라 제외',
      dTaxSub: '관세 {d} + 부가세 {v}',
      dTaxSubEx: '관세 {d} + 개별소비세 등 {e} + 부가세 {v}',
      dSpendSub: '실효세율 {v}',
      dSpendSubFree: '세금 없음',
      cFree: '면세 기준 150달러',
      cList: '목록통관 한도',
      cExcl: '목록통관 배제',
      cSelf: '자가사용',
      dFreeIn: '{v} 이하', dFreeOver: '{v} — {o} 초과',
      dListIn: '{l} 이하', dListOver: '{l} 초과',
      dExclNo: '배제 아님', dExclYes: '배제 품목',
      dSelfIn: '자가사용', dSelfNo: '판매·사업용',
      vList: '<b>목록통관</b>으로 통관됩니다. 물품가격 {v}이 한도 {l} 이하이고 배제 품목이 아니어서 수입신고 없이 통과하며 <b>관세·부가세가 없습니다</b>. 국제 배송비 {s}를 포함해도 결과는 같습니다.',
      vFree: '<b>수입신고</b>로 통관되지만 물품가격 {v}이 150달러 이하이고 자가사용으로 인정되어 <b>관세·부가세가 면세</b>입니다. 다만 {why}',
      vWhyExcl: '목록통관 배제 품목이라 수입신고를 거쳐야 합니다.',
      vWhySale: '판매·사업용 물품이라 수입신고를 거쳐야 합니다.',
      vTaxed: '<b>{route}</b>로 통관되고 <b>과세 대상</b>입니다. 과세가격 {b} 기준으로 관세 {d}, 부가세 {v}, 합계 <b>{t}</b>입니다. 물품가격이 150달러를 넘으면 넘는 부분만이 아니라 총과세가격 전체에 과세됩니다.',
      vNoCalc: '주류·담배는 주세·개별소비세·담배소비세가 따로 붙어 이 계산기에서 세액을 계산하지 않습니다. 목록통관 배제 품목이라 수입신고 대상이라는 점만 확인하세요.',
      vSale: '판매·사업용 물품은 목록통관 대상이 아니고 면세도 받을 수 없습니다. 일반수입신고로 통관해야 하며, 면세로 들여온 물품을 되팔면 밀수입·관세포탈로 처벌받을 수 있습니다.',
      rowPrice: '물품가격', rowShip: '국제 배송비·보험료', rowBase: '과세가격',
      rowDuty: '관세', rowExcise: '개별소비세', rowEdu: '교육세', rowVat: '부가세', rowTotal: '낼 세금 합계',
      rowFreeNote: '목록통관 대상 — 비과세', rowNoCalcNote: '계산 제외',
      noteQty: '× {n}개', noteRate: '기본세율 {r}', noteExcise: '({b} − {t}) × 20%', noteVat: '({b} + {d}) × 10%',
      chkBase: '물품가격 {u} + 배송 {s} → 과세가격 <b>{b}</b>',
      chkBaseFree: '물품가격 {u} (면세 판정은 물품가격 기준)',
      chkFreeOk: '면세 기준 <b>150달러</b> — 물품가격 {u}이 이하여서 면세 요건을 넘습니다.',
      chkFreeOver: '면세 기준 <b>150달러</b> — 물품가격 {u}이 {o} 넘어 면세를 받지 못합니다.',
      chkListOk: '목록통관 한도 <b>{l}</b> — 물품가격 {u}이 이하입니다.',
      chkListOver: '목록통관 한도 <b>{l}</b> — 물품가격 {u}이 넘어 목록통관이 되지 않습니다.',
      chkExclOk: '목록통관 배제 품목이 아닙니다.',
      chkExclNo: '<b>{v}</b>은(는) 목록통관 배제 품목이라 금액과 무관하게 수입신고로 갑니다.',
      chkSelfOk: '자가사용 물품 — 목록통관·면세 요건을 봅니다.',
      chkSelfNo: '판매·사업용 물품은 목록통관 대상이 아니고 면세도 받을 수 없습니다.',
      chkCombineOn: '함께 통관되는 물품 {u}를 더해 판정했습니다 — 같은 해외공급자·같은 날 구매이거나 같은 운송장이면 합산 대상입니다.',
      chkCombineOff: '같은 판매자에게 같은 날 결제한 다른 주문이 있으면 그 금액도 더해야 합니다(합산과세). 배대지에서 한 상자로 묶으면 상자 전체가 한 건입니다.',
      chkExciseOn: '개별소비세 — 1개 {v}이 기준가격 {t}을 넘어 초과분에 20%, 교육세 30%가 붙었습니다.',
      chkExciseOff: '가방·시계는 1개 200만원, 보석·귀금속은 500만원(과세가격+관세)을 넘으면 개별소비세 20%와 교육세가 붙습니다. 지금 금액은 기준 이하입니다.',
      chkExciseItem: '가방·시계는 1개 200만원, 보석·귀금속은 500만원(과세가격+관세)을 넘으면 개별소비세 20%와 교육세가 붙습니다.',
      chkFta: '한·미 FTA 같은 협정세율은 원산지증명을 갖출 때 기본세율보다 먼저 적용됩니다. 개인 직구에서는 증빙이 없어 대개 기본세율로 과세됩니다.',
      chkPrep: '개인통관고유부호를 준비하세요 — 2026년 이후 신규 발급은 유효기간 1년, 2026년 이전 발급자는 2027년 본인 생일이 만료일입니다. 2026년 8월 28일 이후 발급·정보변경자는 주문할 때 일회용 인증번호를 입력해야 합니다.',
      chkFx: '과세환율 {v}원/달러를 적용했습니다(2026-12-13~12-19 관세청 고시환율). 실제 세액은 수입신고일이 속한 주의 환율로 다시 계산됩니다.'
    },
    en: {
      dash: '—',
      routeList: 'List clearance', routeSimple: 'Simplified declaration', routeGeneral: 'General import declaration',
      dRouteList: 'No import declaration · duty free',
      dRouteSimple: 'Above the limit, up to $2,000',
      dRouteGeneral: 'Excluded item or over $2,000',
      kFree: 'Duty free', kTaxed: 'Taxed', kNoCalc: 'Not calculated',
      dTaxFree: 'No duty or VAT',
      dTaxNoCalc: 'Alcohol and tobacco use other taxes',
      dTaxSub: 'Duty {d} + VAT {v}',
      dTaxSubEx: 'Duty {d} + excise {e} + VAT {v}',
      dSpendSub: 'Effective rate {v}',
      dSpendSubFree: 'No tax',
      cFree: 'Duty-free limit $150',
      cList: 'List clearance limit',
      cExcl: 'List clearance exclusion',
      cSelf: 'Personal use',
      dFreeIn: '{v} or less', dFreeOver: '{v} — over by {o}',
      dListIn: 'up to {l}', dListOver: 'over {l}',
      dExclNo: 'Not excluded', dExclYes: 'Excluded item',
      dSelfIn: 'Personal use', dSelfNo: 'Resale or business',
      vList: 'This goes through <b>list clearance</b>. The goods value {v} is within {l} and the item is not excluded, so it clears without an import declaration and <b>no duty or VAT</b> applies — the {s} shipping does not change that.',
      vFree: 'This needs an <b>import declaration</b>, but the goods value {v} is within $150 and personal use is accepted, so <b>duty and VAT are waived</b>. {why}',
      vWhyExcl: 'The item is excluded from list clearance, so an import declaration is required.',
      vWhySale: 'Goods for resale or business need an import declaration.',
      vTaxed: 'This clears as a <b>{route}</b> and is <b>taxable</b>. Duty {d} and VAT {v} on a customs value of {b} come to <b>{t}</b>. Once the goods value passes $150 the whole customs value is taxed, not just the excess.',
      vNoCalc: 'Alcohol and tobacco carry liquor tax, excise and tobacco consumption tax, so this calculator does not compute them. What it does confirm is that they are excluded from list clearance and need an import declaration.',
      vSale: 'Goods for resale or business cannot use list clearance and cannot claim the exemption. They need a general import declaration, and reselling goods imported duty free can be punished as smuggling or duty evasion.',
      rowPrice: 'Goods value', rowShip: 'International shipping & insurance', rowBase: 'Customs value',
      rowDuty: 'Duty', rowExcise: 'Excise tax', rowEdu: 'Education tax', rowVat: 'VAT', rowTotal: 'Total tax',
      rowFreeNote: 'List clearance — not taxed', rowNoCalcNote: 'Not calculated',
      noteQty: '× {n} pcs', noteRate: 'base rate {r}', noteExcise: '({b} − {t}) × 20%', noteVat: '({b} + {d}) × 10%',
      chkBase: 'Goods value {u} + shipping {s} → customs value <b>{b}</b>',
      chkBaseFree: 'Goods value {u} (the exemption is judged on the goods value)',
      chkFreeOk: 'Duty-free limit <b>$150</b> — goods value {u} is within it.',
      chkFreeOver: 'Duty-free limit <b>$150</b> — goods value {u} is over by {o}, so the exemption is lost.',
      chkListOk: 'List clearance limit <b>{l}</b> — goods value {u} is within it.',
      chkListOver: 'List clearance limit <b>{l}</b> — goods value {u} exceeds it, so list clearance is not available.',
      chkExclOk: 'This item is not excluded from list clearance.',
      chkExclNo: '<b>{v}</b> is excluded from list clearance, so an import declaration is required whatever the amount.',
      chkSelfOk: 'Personal use — the list clearance and exemption tests apply.',
      chkSelfNo: 'Goods for resale or business cannot use list clearance or the exemption.',
      chkCombineOn: 'The other goods cleared together ({u}) were added — the same overseas supplier on the same day, or the same waybill, brings them under combined taxation.',
      chkCombineOff: 'If you ordered again from the same seller on the same day, that amount must be added too (combined taxation). Consolidating parcels at a forwarder makes the whole box one shipment.',
      chkExciseOn: 'Excise tax — one unit at {v} exceeds the {t} threshold, so 20% applies to the excess plus 30% education tax.',
      chkExciseOff: 'Bags and watches over ₩2m per unit and jewellery over ₩5m (customs value plus duty) carry 20% excise and education tax. This amount is below the threshold.',
      chkExciseItem: 'Bags and watches over ₩2m per unit and jewellery over ₩5m (customs value plus duty) carry 20% excise and education tax.',
      chkFta: 'Preferential rates such as KORUS FTA apply before the base rate only with origin documentation. Individual purchases rarely have it, so the base rate is usually applied.',
      chkPrep: 'Have your personal customs clearance code ready — codes issued from 2026 are valid for one year, and codes issued earlier expire on your birthday in 2027. Anyone who received or changed a code after 28 August 2026 must also enter a one-time verification number at checkout.',
      chkFx: 'Applied the customs exchange rate of {v} won per dollar (Korea Customs weekly rate, 13–19 December 2026). The final amount uses the rate for the week of declaration.'
    },
    zh: {
      dash: '—',
      routeList: '目录通关', routeSimple: '简易进口申报', routeGeneral: '一般进口申报',
      dRouteList: '无需进口申报 · 免税',
      dRouteSimple: '超过限额外至 2,000 美元',
      dRouteGeneral: '排除品目或超过 2,000 美元',
      kFree: '免税', kTaxed: '征税', kNoCalc: '不计算',
      dTaxFree: '关税·增值税 0 元',
      dTaxNoCalc: '酒类·烟草税目不同',
      dTaxSub: '关税 {d} + 增值税 {v}',
      dTaxSubEx: '关税 {d} + 消费税等 {e} + 增值税 {v}',
      dSpendSub: '实际税率 {v}',
      dSpendSubFree: '无税额',
      cFree: '免税标准 150 美元',
      cList: '目录通关限额',
      cExcl: '目录通关排除',
      cSelf: '自用',
      dFreeIn: '{v} 以下', dFreeOver: '{v} — 超出 {o}',
      dListIn: '{l} 以下', dListOver: '超过 {l}',
      dExclNo: '非排除品目', dExclYes: '排除品目',
      dSelfIn: '自用', dSelfNo: '销售·营业用',
      vList: '按<b>目录通关</b>办理。物品价格 {v} 在限额 {l} 以内且不属于排除品目，无需进口申报即可通关，<b>不征收关税和增值税</b>。国际运费 {s} 不影响结果。',
      vFree: '需要<b>进口申报</b>，但物品价格 {v} 在 150 美元以内且认定为自用，<b>关税与增值税免税</b>。{why}',
      vWhyExcl: '因属于目录通关排除品目，须办理进口申报。',
      vWhySale: '因属于销售·营业用物品，须办理进口申报。',
      vTaxed: '按<b>{route}</b>通关，属于<b>征税对象</b>。课税价格 {b} 的关税 {d} 与增值税 {v} 合计 <b>{t}</b>。物品价格超过 150 美元时，对全部课税价格征税，而非仅对超出部分。',
      vNoCalc: '酒类和烟草另征酒税、消费税、烟草消费税，本计算器不计算其税额。可确认的是：它们属于目录通关排除品目，需办理进口申报。',
      vSale: '销售·营业用物品不适用目录通关，也不能免税，必须办理一般进口申报。免税进口的物品若转售，可能构成走私或偷逃关税。',
      rowPrice: '物品价格', rowShip: '国际运费·保险', rowBase: '课税价格',
      rowDuty: '关税', rowExcise: '消费税', rowEdu: '教育税', rowVat: '增值税', rowTotal: '税额合计',
      rowFreeNote: '目录通关 — 免税', rowNoCalcNote: '不计算',
      noteQty: '× {n} 个', noteRate: '基本税率 {r}', noteExcise: '({b} − {t}) × 20%', noteVat: '({b} + {d}) × 10%',
      chkBase: '物品价格 {u} + 运费 {s} → 课税价格 <b>{b}</b>',
      chkBaseFree: '物品价格 {u}（免税以物品价格判定）',
      chkFreeOk: '免税标准 <b>150 美元</b> — 物品价格 {u} 在其以内。',
      chkFreeOver: '免税标准 <b>150 美元</b> — 物品价格 {u} 超出 {o}，不能免税。',
      chkListOk: '目录通关限额 <b>{l}</b> — 物品价格 {u} 在其以内。',
      chkListOver: '目录通关限额 <b>{l}</b> — 物品价格 {u} 超过，不能适用目录通关。',
      chkExclOk: '不属于目录通关排除品目。',
      chkExclNo: '<b>{v}</b>属于目录通关排除品目，无论金额多少都需进口申报。',
      chkSelfOk: '自用物品 — 适用目录通关与免税条件。',
      chkSelfNo: '销售·营业用物品不适用目录通关，也不能免税。',
      chkCombineOn: '已把一同通关的物品 {u} 合并判定 — 同一海外供应商同一天购买或同一运单时属于合并课税对象。',
      chkCombineOff: '若在同一天向同一卖家下了其他订单，该金额也要合并（合并课税）。在转运仓合并成一个箱子时，整箱视为一票。',
      chkExciseOn: '消费税 — 单个 {v} 超过基准价 {t}，超出部分征 20%，另加 30% 教育税。',
      chkExciseOff: '箱包、手表单个超过 200 万韩元，珠宝首饰超过 500 万韩元（课税价格加关税）时，加征 20% 消费税和教育税。当前金额在基准以下。',
      chkExciseItem: '箱包、手表单个超过 200 万韩元，珠宝首饰超过 500 万韩元（课税价格加关税）时，加征 20% 消费税和教育税。',
      chkFta: '韩美 FTA 等协定税率须有原产地证明才优先于基本税率适用。个人海淘通常没有证明，按基本税率课税。',
      chkPrep: '请准备个人通关固有号码 — 2026 年以后新发号码有效期 1 年，此前发放的号码以 2027 年本人生日为到期日。2026 年 8 月 28 日以后新发或变更信息的，下单时须输入一次性验证码。',
      chkFx: '适用关税厅汇率 {v} 韩元/美元（2026-12-13~12-19）。实际税额按申报所在周的汇率重新计算。'
    },
    ja: {
      dash: '—',
      routeList: 'リスト通関', routeSimple: '簡易輸入申告', routeGeneral: '一般輸入申告',
      dRouteList: '輸入申告なし · 免税',
      dRouteSimple: '限度額超え〜2,000ドル以下',
      dRouteGeneral: '除外品目または2,000ドル超',
      kFree: '免税', kTaxed: '課税', kNoCalc: '計算対象外',
      dTaxFree: '関税・付加価値税 0円',
      dTaxNoCalc: '酒類・たばこは別税目',
      dTaxSub: '関税 {d} + 付加価値税 {v}',
      dTaxSubEx: '関税 {d} + 個別消費税等 {e} + 付加価値税 {v}',
      dSpendSub: '実効税率 {v}',
      dSpendSubFree: '税額なし',
      cFree: '免税基準 150ドル',
      cList: 'リスト通関の限度',
      cExcl: 'リスト通関の除外',
      cSelf: '自己使用',
      dFreeIn: '{v} 以下', dFreeOver: '{v} — {o} 超過',
      dListIn: '{l} 以下', dListOver: '{l} 超過',
      dExclNo: '除外ではない', dExclYes: '除外品目',
      dSelfIn: '自己使用', dSelfNo: '販売・事業用',
      vList: '<b>リスト通関</b>で通関します。物品価格 {v} が限度 {l} 以下で除外品目でもないため、輸入申告なしで通過し<b>関税・付加価値税はかかりません</b>。国際送料 {s} を含めても結果は同じです。',
      vFree: '<b>輸入申告</b>になりますが、物品価格 {v} が150ドル以下で自己使用と認められれば<b>関税・付加価値税は免税</b>です。{why}',
      vWhyExcl: 'リスト通関の除外品目であるため、輸入申告が必要です。',
      vWhySale: '販売・事業用の物品であるため、輸入申告が必要です。',
      vTaxed: '<b>{route}</b>で通関し、<b>課税対象</b>です。課税価格 {b} に対する関税 {d} と付加価値税 {v} を合わせて <b>{t}</b> を納めます。物品価格が150ドルを超えると、超過分ではなく課税価格の全体に課税されます。',
      vNoCalc: '酒類・たばこは酒税・個別消費税・たばこ消費税が別にかかるため、この計算機では税額を計算しません。リスト通関の除外品目で輸入申告が必要という点だけ確認してください。',
      vSale: '販売・事業用の物品はリスト通関の対象ではなく、免税も受けられません。一般輸入申告が必要で、免税で持ち込んだ物品を転売すると密輸入や関税脱税として処罰されることがあります。',
      rowPrice: '物品価格', rowShip: '国際送料・保険', rowBase: '課税価格',
      rowDuty: '関税', rowExcise: '個別消費税', rowEdu: '教育税', rowVat: '付加価値税', rowTotal: '税額合計',
      rowFreeNote: 'リスト通関 — 非課税', rowNoCalcNote: '計算対象外',
      noteQty: '× {n} 個', noteRate: '基本税率 {r}', noteExcise: '({b} − {t}) × 20%', noteVat: '({b} + {d}) × 10%',
      chkBase: '物品価格 {u} + 送料 {s} → 課税価格 <b>{b}</b>',
      chkBaseFree: '物品価格 {u}（免税は物品価格で判定）',
      chkFreeOk: '免税基準 <b>150ドル</b> — 物品価格 {u} は以下です。',
      chkFreeOver: '免税基準 <b>150ドル</b> — 物品価格 {u} が {o} 超過し、免税を受けられません。',
      chkListOk: 'リスト通関の限度 <b>{l}</b> — 物品価格 {u} は以下です。',
      chkListOver: 'リスト通関の限度 <b>{l}</b> — 物品価格 {u} を超えるためリスト通関はできません。',
      chkExclOk: 'リスト通関の除外品目ではありません。',
      chkExclNo: '<b>{v}</b>はリスト通関の除外品目のため、金額にかかわらず輸入申告になります。',
      chkSelfOk: '自己使用の物品 — リスト通関・免税の要件を確認します。',
      chkSelfNo: '販売・事業用の物品はリスト通関の対象ではなく、免税も受けられません。',
      chkCombineOn: '同時に通関する物品 {u} を合算して判定しました — 同一海外供給者から同日購入、または同一運送状なら合算対象です。',
      chkCombineOff: '同じ販売者に同じ日に注文した分があれば、その金額も合算されます（合算課税）。転送業者で一つの箱にまとめると、箱全体が1件になります。',
      chkExciseOn: '個別消費税 — 1個 {v} が基準価格 {t} を超え、超過分に20%、教育税30%がかかりました。',
      chkExciseOff: 'バッグ・時計は1個200万ウォン、宝飾品は500万ウォン（課税価格＋関税）を超えると個別消費税20%と教育税がかかります。現在の金額は基準以下です。',
      chkExciseItem: 'バッグ・時計は1個200万ウォン、宝飾品は500万ウォン（課税価格＋関税）を超えると個別消費税20%と教育税がかかります。',
      chkFta: '韓米FTAなどの協定税率は原産地証明がある場合に限り基本税率より先に適用されます。個人の直輸入では証明がなく、通常は基本税率で課税されます。',
      chkPrep: '個人通関固有番号を用意してください — 2026年以降の新規発行は有効期間1年、それ以前の発行分は2027年の誕生日が満了日です。2026年8月28日以降に発行・情報変更した人は、注文時にワンタイム認証番号の入力が必要です。',
      chkFx: '関税庁の適用為替レート {v} ウォン/ドル（2026-12-13〜12-19）を用いました。実際の税額は申告日の属する週のレートで再計算されます。'
    }
  };

  var L = T[CODE] || T.ko;

  /* ---------- 유틸 ---------- */
  function $(id) { return document.getElementById(id); }
  function val(id) { var e = $(id); return e ? String(e.value || '') : ''; }
  function num(id) {
    var v = parseFloat(String(val(id)).replace(/,/g, ''));
    return isFinite(v) ? v : 0;
  }
  function amount(id) {
    var v = num(id);
    return v > 0 ? v : 0;
  }
  function intv(id, dflt) {
    var v = Math.round(num(id));
    return v > 0 ? v : dflt;
  }
  function comma(n, d) {
    var s = (d === undefined ? Math.round(n) : Number(n).toFixed(d)).toString();
    var parts = s.split('.');
    parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',');
    return parts.join('.');
  }
  function won(n) { return (CODE === 'ko' ? comma(n) + '원' : '₩' + comma(n)); }
  function wonText(n) { return won(n); }
  function usd(n) {
    var d = Math.abs(n - Math.round(n)) < 0.005 ? 0 : 2;
    return '$' + comma(n, d);
  }
  function fmt(s, o) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return o[k] === undefined ? m : o[k];
    });
  }
  function pct(r) { return (Math.round(r * 1000) / 10) + '%'; }

  function setKpi(id, text, sub) {
    var b = $(id);
    if (b) b.textContent = text;
    var s = $(id + '-sub');
    if (s) s.innerHTML = sub || '';
  }
  function setReq(id, state, text, desc) {
    var el = $(id);
    if (!el) return;
    el.className = 'cd-req' + (state ? ' is-' + state : '');
    var v = el.querySelector('.v'); if (v) v.textContent = text;
    var d = el.querySelector('.d'); if (d) d.innerHTML = desc || '';
  }

  function itemInfo() {
    var key = val('cd-item') || 'clothing';
    var base = ITEMS[key] || {};
    var o = { key: key, r: base.r || 0, excl: !!base.excl, ex: base.ex || 0, nocalc: !!base.nocalc };
    if (key === 'custom') {
      o.r = Math.max(0, Math.min(100, num('cd-rate-in'))) / 100;
      o.excl = val('cd-excl') === 'yes';
      o.ex = 0;
    }
    return o;
  }

  /* 품목 이름 — 배제 품목 안내에 쓴다 */
  function itemLabel() {
    var sel = $('cd-item');
    if (!sel) return '';
    var opt = sel.options[sel.selectedIndex];
    return opt ? String(opt.textContent || '').replace(/\s*\(.*$/, '') : '';
  }

  /* ---------- 계산 ---------- */
  function run() {
    var price = amount('cd-price');
    var add = amount('cd-add');
    var ship = amount('cd-ship');
    var fx = num('cd-fx') > 0 ? num('cd-fx') : L_.fx;
    var count = intv('cd-count', 1);
    var us = val('cd-origin') === 'us';
    var selfUse = val('cd-self') !== 'no';
    var it = itemInfo();

    var xb = $('cd-x-excl');
    if (xb) xb.hidden = (val('cd-item') !== 'custom');

    var bound = price + add;                       /* 물품가격 합계 (면세·목록통관 판정) */
    var listLimit = us ? L_.listUs : L_.listOther;
    var freeOk = selfUse && bound <= L_.free;
    var listOk = !it.excl && bound <= listLimit;

    var route;
    if (!selfUse) route = 'general';
    else if (it.excl) route = 'general';
    else if (bound <= listLimit) route = 'list';
    else if (bound <= L_.simple) route = 'simple';
    else route = 'general';

    var routeName = route === 'list' ? L.routeList : (route === 'simple' ? L.routeSimple : L.routeGeneral);
    var routeDesc = route === 'list' ? L.dRouteList : (route === 'simple' ? L.dRouteSimple : L.dRouteGeneral);

    /* 세액 */
    var base = Math.round((price + add + ship) * fx);
    var duty = 0, excise = 0, edu = 0, vat = 0, tax = 0;
    var taxed = false;
    if (!it.nocalc && route !== 'list' && !freeOk) {
      taxed = true;
      duty = Math.round(base * it.r);
      if (it.ex) {
        var perUnit = (base + duty) / count;
        if (perUnit > it.ex) {
          excise = Math.round((perUnit - it.ex) * L_.excise) * count;
          edu = Math.round(excise * L_.edu);
        }
      }
      vat = Math.round((base + duty + excise + edu) * L_.vat);
      tax = duty + vat + excise + edu;
    }
    var spend = base + tax;

    /* --- KPI --- */
    setKpi('cd-k-route', routeName, routeDesc);
    if (it.nocalc) {
      setKpi('cd-k-tax', L.kNoCalc, L.dTaxNoCalc);
    } else if (taxed) {
      setKpi('cd-k-tax', L.kTaxed, fmt(excise ? L.dTaxSubEx : L.dTaxSub, {
        d: wonText(duty), v: wonText(vat), e: wonText(excise + edu)
      }));
    } else {
      setKpi('cd-k-tax', L.kFree, L.dTaxFree);
    }
    setKpi('cd-k-total', it.nocalc ? L.dash : wonText(tax), '');
    setKpi('cd-k-spend', wonText(spend), taxed ? fmt(L.dSpendSub, { v: pct(base ? tax / base : 0) }) : L.dSpendSubFree);

    /* --- 판정 칩 --- */
    setReq('cd-req-free', freeOk ? 'pass' : 'fail', freeOk ? '≤ $150' : '> $150',
      freeOk ? fmt(L.dFreeIn, { v: usd(bound) }) : fmt(L.dFreeOver, { v: usd(bound), o: usd(bound - L_.free) }));
    setReq('cd-req-list', listOk ? 'pass' : 'fail', listOk ? '≤ ' + usd(listLimit) : '> ' + usd(listLimit),
      listOk ? fmt(L.dListIn, { l: usd(listLimit) }) : fmt(L.dListOver, { l: usd(listLimit) }));
    setReq('cd-req-excl', it.excl ? 'fail' : 'pass', it.excl ? L.dExclYes : L.dExclNo, it.excl ? itemLabel() : '');
    setReq('cd-req-self', selfUse ? 'pass' : 'fail', selfUse ? L.dSelfIn : L.dSelfNo, '');

    /* --- 요약 --- */
    var vb = $('cd-verdict');
    var msg;
    if (it.nocalc) {
      msg = L.vNoCalc;
    } else if (!selfUse) {
      msg = L.vSale;
    } else if (route === 'list') {
      msg = fmt(L.vList, { v: usd(bound), l: usd(listLimit), s: usd(ship) });
    } else if (!taxed) {
      msg = fmt(L.vFree, { v: usd(bound), why: it.excl ? L.vWhyExcl : L.vWhySale });
    } else {
      msg = fmt(L.vTaxed, {
        route: routeName, b: wonText(base), d: wonText(duty), v: wonText(vat), t: wonText(tax)
      });
    }
    if (vb) {
      vb.className = 'vw-verdict' + (taxed ? ' is-fail' : (it.nocalc || !selfUse ? '' : ' is-pass'));
      var m = $('cd-verdict-msg');
      if (m) m.innerHTML = msg;
    }

    /* --- 세액 표 --- */
    var rows = [];
    rows.push([L.rowPrice, wonText(Math.round(price * fx)), usd(price) + (add ? ' + ' + usd(add) : '')]);
    rows.push([L.rowShip, wonText(Math.round(ship * fx)), usd(ship)]);
    rows.push([L.rowBase, wonText(base), fmt(L.noteRate, { r: pct(it.r) })]);
    if (it.nocalc) {
      rows.push([L.rowTotal, L.dash, L.rowNoCalcNote]);
    } else if (route === 'list') {
      rows.push([L.rowTotal, wonText(0), L.rowFreeNote]);
    } else if (!taxed) {
      rows.push([L.rowTotal, wonText(0), L.rowFreeNote]);
    } else {
      rows.push([L.rowDuty, wonText(duty), fmt(L.noteRate, { r: pct(it.r) })]);
      if (excise) {
        rows.push([L.rowExcise, wonText(excise), fmt(L.noteExcise, { b: wonText(base + duty), t: wonText(it.ex * count) })]);
        rows.push([L.rowEdu, wonText(edu), pct(L_.edu)]);
      }
      rows.push([L.rowVat, wonText(vat), fmt(L.noteVat, { b: wonText(base), d: wonText(duty + excise + edu) })]);
      rows.push([L.rowTotal, '<b>' + wonText(tax) + '</b>', '']);
    }
    var tb = $('cd-break');
    if (tb) {
      tb.innerHTML = rows.map(function (r) {
        return '<tr><td>' + r[0] + '</td><td class="num">' + r[1] + '</td><td class="mono">' + (r[2] || '') + '</td></tr>';
      }).join('');
    }

    /* --- 체크리스트 --- */
    var checks = [];
    checks.push(['', taxed || route !== 'list' ? fmt(L.chkBase, {
      u: usd(bound), s: usd(ship), b: wonText(base)
    }) : fmt(L.chkBaseFree, { u: usd(bound) })]);

    checks.push([freeOk ? 'is-ok' : 'is-no', freeOk
      ? fmt(L.chkFreeOk, { u: usd(bound) })
      : fmt(L.chkFreeOver, { u: usd(bound), o: usd(bound - L_.free) })]);

    checks.push([listOk ? 'is-ok' : 'is-no', listOk
      ? fmt(L.chkListOk, { u: usd(bound), l: usd(listLimit) })
      : fmt(L.chkListOver, { u: usd(bound), l: usd(listLimit) })]);

    checks.push([it.excl ? 'is-no' : 'is-ok', it.excl
      ? fmt(L.chkExclNo, { v: itemLabel() })
      : L.chkExclOk]);

    checks.push([selfUse ? 'is-ok' : 'is-no', selfUse ? L.chkSelfOk : L.chkSelfNo]);

    checks.push(['', add > 0 ? fmt(L.chkCombineOn, { u: usd(add) }) : L.chkCombineOff]);

    if (it.ex) {
      if (excise) checks.push(['is-no', fmt(L.chkExciseOn, {
        v: wonText(Math.round((base + duty) / count)), t: wonText(it.ex)
      })]);
      else checks.push(['is-ok', L.chkExciseOff]);
    } else if (!it.nocalc) {
      checks.push(['', L.chkExciseItem]);
    }

    checks.push(['', L.chkFta]);
    checks.push(['', L.chkPrep]);
    checks.push(['', fmt(L.chkFx, { v: comma(fx, 2) })]);

    var ul = $('cd-checks');
    if (ul) {
      ul.innerHTML = checks.map(function (c) {
        var mark = c[0] === 'is-no' ? '!' : (c[0] === 'is-ok' ? '✓' : '·');
        return '<li class="' + c[0] + '"><span class="m">' + mark + '</span><span>' + c[1] + '</span></li>';
      }).join('');
    }
  }

  /* ---------- 연결 ---------- */
  var IDS = ['cd-item', 'cd-origin', 'cd-count', 'cd-rate-in', 'cd-excl',
    'cd-price', 'cd-ship', 'cd-add', 'cd-fx', 'cd-self'];

  function boot() {
    IDS.forEach(function (id) {
      var el = $(id);
      if (!el) return;
      el.addEventListener('input', run);
      el.addEventListener('change', run);
    });
    run();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
