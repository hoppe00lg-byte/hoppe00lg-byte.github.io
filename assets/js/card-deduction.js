/* =========================================================
   INSIGHT BRIEF — 신용카드 등 사용금액 소득공제 계산기 (card-deduction)
   · 입력: 총급여, 자녀등 수, 결제수단별 사용액(신용 / 직불·현금영수증 /
           전통시장 / 대중교통 / 문화체육), 소득세율 구간
   · 출력: 최저사용금액(총급여 25%) 판정, 조특법 제126조의2 제2항 산식
           그대로의 공제액, 제10항 기본한도(자녀등 가산)·제11항 추가한도,
           지방소득세 포함 예상 절감 세액, 12월 남은 기간 결제 전략
   · 근거: 조세특례제한법 제126조의2(2026.1.1 시행분, 법률 제21223호
           2025.12.23 개정 반영) · 같은 법 시행령 제121조의2
           부칙(법률 제21223호) 제47조 — 2026.1.1 이후 사용분부터 자녀 가산
   · 모든 계산은 브라우저 안에서만 합니다. 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 법정 기준값 (2026년 귀속) ---------- */
  var LAW = {
    minRate: 0.25,          /* 최저사용금액 = 총급여의 25% (제1항) */
    credit: 0.15,           /* 신용카드사용분 (제2항 제5호) */
    debit: 0.30,            /* 직불카드등사용분 (제4호) */
    market: 0.40,           /* 전통시장사용분 (제1호) */
    transit: 0.40,          /* 대중교통이용분 (제2호) */
    culture: 0.30,          /* 문화체육사용분 (제3호) — 총급여 7천만원 이하만 */
    split: 70000000,        /* 총급여 7천만원 기준 */
    localTax: 1.1           /* 소득세 + 지방소득세 10% */
  };
  /* 제10항 기본한도: 총급여 7천만원 이하 300만 / 초과 250만, 자녀등 1명 350만·275만, 2명 이상 400만·300만 */
  function baseLimit(gross, kids) {
    if (gross <= LAW.split) return kids >= 2 ? 4000000 : (kids === 1 ? 3500000 : 3000000);
    return kids >= 2 ? 3000000 : (kids === 1 ? 2750000 : 2500000);
  }
  /* 제11항 추가한도: 전통시장·대중교통(+7천 이하 문화체육) 공제액 합계 상한 300만 / 200만 */
  function extraCap(gross) { return gross <= LAW.split ? 3000000 : 2000000; }
  /* 조특법 제126조의2 제2항 제6호 가~다목 — 최저사용금액은 공제율이 낮은 신용카드부터 채웁니다 */
  function thresholdDeduction(thr, credit, debit, culture) {
    if (thr <= credit) return thr * LAW.credit;
    if (thr <= credit + debit + culture) return credit * LAW.credit + (thr - credit) * LAW.debit;
    return credit * LAW.credit + (debit + culture) * LAW.debit +
      (thr - credit - debit - culture) * LAW.market;
  }

  var T = {
    ko: {
      won: '{v}원', man: '{v}만원', manDiv: 10000, dash: '—', pct: '{v}%',
      kThr: '최저사용금액 (문턱)', sThr: '총급여의 25%',
      kUsed: '공제 대상 사용액', sUsed: '국외 사용분 제외',
      kDed: '소득공제액', sDed: '근로소득에서 공제',
      kTax: '예상 절감 세액', sTax: '소득세 + 지방소득세 10%',
      thHead: ['단계', '금액', '계산·근거'],
      r1: '① 결제수단·사용처별 공제 합계',
      r1d: '전통시장 40% · 대중교통 40% · 문화체육 30% · 직불·현금영수증 30% · 신용카드 15%',
      r2: '② 최저사용금액 차감',
      r2a: '신용카드 사용분만으로 문턱을 넘어 문턱 × 15%를 뺍니다.',
      r2b: '신용카드로는 모자라 문턱의 나머지를 30%(직불·현금영수증)에서 뺍니다.',
      r2c: '신용카드·직불·현금영수증으로도 모자라 남은 문턱을 40%(전통시장·대중교통)에서 뺍니다.',
      r3: '③ 기본한도 적용',
      r3d: '기본한도 {cap} · 이 안에서 인정 {in}',
      r4: '④ 추가한도 적용',
      r4d: '기본한도를 넘은 {over} 중 추가한도 {add} 인정 (한도 {cap})',
      r4none: '기본한도를 넘지 않아 추가한도는 쓰이지 않았습니다.',
      rTotal: '최종 소득공제액',
      neg: '공제 없음', zero: '0원 — 최저사용금액을 넘지 못했습니다.',
      vNoThr: '<b>문턱 미달 — 소득공제 0원.</b> 2026년 사용액이 총급여의 25%({thr})를 넘지 못했습니다. {short} 더 써야 공제가 시작되고, 그 금액에는 공제가 붙지 않습니다.',
      vInBase: '<b>기본한도 안에서 전액 인정됩니다.</b> 기본한도 {cap} 가운데 {left} 남아 있습니다.',
      vFullBase: '<b>기본한도를 채웠고, 전통시장·대중교통·문화체육 공제로 추가한도 {add} 더 받았습니다.</b> 추가한도는 {left} 남았습니다.',
      vFullAll: '<b>기본한도와 추가한도가 모두 찼습니다.</b> 12월에 더 써도 공제는 늘지 않으니 카드 할인·적립이 남는 쪽으로 고르세요.',
      vCapOnly: '<b>기본한도를 채웠고 추가한도 일부만 인정됩니다.</b> 한도에 막혀 공제되지 못한 금액은 {lost}입니다.',
      taxNote: '소득공제는 세율만큼 세금이 줄어드는 구조입니다. 실제 환급액은 다른 공제·세액공제·기납부세액에 따라 달라집니다.',
      planHead: '12월 남은 기간 플래너',
      days: '2026년 12월 31일까지 <b>{d}일</b> 남았습니다',
      daysNone: '2026년 사용분은 마감되었습니다 — 정산은 2027년 초 연말정산입니다.',
      daysPre: '2026년 사용분 기간 전입니다.',
      pH1: '① 문턱', pH2: '② 기본한도', pH3: '③ 추가한도', pH4: '④ 결론',
      pThrOk: '넘었습니다 — 넘긴 금액 {v}에 결제수단별 공제율이 붙습니다.',
      pThrNo: '부족 {v} — 이 금액을 더 써도 공제는 0원입니다. 문턱을 넘긴 뒤부터 15~40%가 붙습니다.',
      pCreditShort: '문턱은 넘겼지만 신용카드만으로는 {v} 모자랍니다. 이 구간은 신용카드든 체크카드든 공제가 똑같이 늘어나므로, 남은 결제는 혜택 좋은 카드로 하세요.',
      pBaseLeft: '남은 공제 여유 {v}. 1만원을 더 쓸 때 공제는 신용카드 1,500원 · 체크·현금영수증 3,000원 · 전통시장·대중교통 4,000원 늘어납니다.',
      pNeedIntro: '기본한도를 채우려면', pNeedOut: '가운데 하나를 더 쓰면 됩니다.',
      pNeedCredit: '신용카드로 {v}',
      pNeedDebit: '체크·현금영수증으로 {v}',
      pNeedMarket: '전통시장·대중교통에서 {v}',
      pBaseFull: '기본한도는 이미 찼습니다.',
      pSpecLeft: '추가한도 {v} 남았습니다. 전통시장·대중교통 지출로만 채울 수 있고, 전통시장에서 {need} 더 쓰면 다 채웁니다.',
      pSpecFull: '추가한도까지 찼습니다. 더 써도 공제는 늘지 않습니다 — 카드 할인·적립·포인트가 더 남는 쪽을 고르세요.',
      pSpecNone: '기본한도를 넘지 않아 추가한도는 아직 쓰이지 않았습니다. 전통시장·대중교통에서 10만원을 쓰면 4만원이 공제됩니다.',
      pBeforeThr: '문턱을 먼저 넘겨야 기본한도가 쓰입니다.',
      cmpHead: '10만원을 더 쓸 때 (선택한 세율 {rate} 기준)',
      cmpCol: ['결제수단·사용처', '늘어나는 공제', '줄어드는 세금'],
      cmpCredit: '신용카드 (일반 가맹점)', cmpDebit: '체크·직불·현금영수증', cmpMarket: '전통시장 · 대중교통', cmpCulture: '문화체육 (총급여 7천만원 이하)',
      cmpNote: '문턱을 이미 신용카드로 넘겼고 한도가 남아 있을 때의 값입니다. 한도가 찼으면 어느 수단으로 써도 공제는 늘지 않습니다.',
      cultureOff: '총급여가 7천만원을 넘어 문화체육 30% 적용이 없습니다. 이 금액은 카드 종류에 따라 신용카드 15%(가정)로 계산했습니다.',
      manUnit: '만원'
    },
    en: {
      won: '₩{v}', man: '₩{v}', manDiv: 1, dash: '—', pct: '{v}%',
      kThr: 'Minimum spending (25%)', sThr: '25% of gross salary',
      kUsed: 'Eligible spending', sUsed: 'Overseas spending excluded',
      kDed: 'Income deduction', sDed: 'Deducted from wage income',
      kTax: 'Tax you save', sTax: 'Income tax + 10% local tax',
      thHead: ['Step', 'Amount', 'Basis'],
      r1: '① Deduction by payment type',
      r1d: 'Traditional market 40% · transit 40% · culture/sports 30% · debit & cash receipts 30% · credit card 15%',
      r2: '② Less the minimum spending amount',
      r2a: 'Credit card spending alone exceeds the threshold, so threshold × 15% is removed.',
      r2b: 'Credit card is not enough; the rest of the threshold is taken at 30% (debit, cash receipts).',
      r2c: 'Credit, debit and cash receipts are not enough; the remainder is taken at 40% (traditional market, transit).',
      r3: '③ Base limit applied',
      r3d: 'Base limit {cap} · recognised {in}',
      r4: '④ Extra limit applied',
      r4d: 'Of {over} above the base limit, {add} is added (cap {cap})',
      r4none: 'The base limit was not exceeded, so no extra limit was used.',
      rTotal: 'Final income deduction',
      neg: 'No deduction', zero: '0 — the minimum spending amount was not exceeded.',
      vNoThr: '<b>Below the threshold — no deduction.</b> 2026 spending did not pass 25% of gross salary ({thr}). {short} more is needed to start, and that amount earns no deduction.',
      vInBase: '<b>Fully recognised within the base limit.</b> {left} of the {cap} base limit is unused.',
      vFullBase: '<b>Base limit filled, plus {add} from the extra limit for traditional markets, transit and culture.</b> {left} of the extra limit remains.',
      vFullAll: '<b>Both the base and extra limits are full.</b> Spending more in December earns nothing extra — prefer card discounts and points.',
      vCapOnly: '<b>Base limit filled and only part of the extra limit is recognised.</b> {lost} is lost to the limit.',
      taxNote: 'A deduction cuts tax by your marginal rate. The actual refund depends on your other deductions, tax credits and tax already withheld.',
      planHead: 'December planner',
      days: '<b>{d} days</b> left until 31 December 2026',
      daysNone: 'The 2026 spending window has closed — it is settled in the early-2027 year-end settlement.',
      daysPre: 'The 2026 spending window has not started.',
      pH1: '① Threshold', pH2: '② Base limit', pH3: '③ Extra limit', pH4: '④ What to do',
      pThrOk: 'Passed — the {v} above it earns deduction rates.',
      pThrNo: 'Short by {v} — spending this earns nothing. Rates of 15–40% start only above the threshold.',
      pCreditShort: 'The threshold is passed but credit card spending alone is {v} short. In this range credit and debit earn the same, so use whichever card gives better benefits.',
      pBaseLeft: '{v} of deduction room left. Each extra ₩10,000 earns 1,500 (credit), 3,000 (debit/cash) or 4,000 (traditional market/transit).',
      pNeedIntro: 'To fill the base limit, add', pNeedOut: 'in any one of these.',
      pNeedCredit: '{v} by credit card',
      pNeedDebit: '{v} by debit card or cash receipt',
      pNeedMarket: '{v} at traditional markets or transit',
      pBaseFull: 'The base limit is already full.',
      pSpecLeft: '{v} of the extra limit remains. Only traditional market or transit spending fills it — {need} at traditional markets fills it completely.',
      pSpecFull: 'The extra limit is full too. More spending earns nothing — take card discounts, points or cashback instead.',
      pSpecNone: 'The base limit is not exceeded yet, so the extra limit is untapped. ₩100,000 at a traditional market earns ₩40,000 of deduction.',
      pBeforeThr: 'The base limit only applies once the threshold is passed.',
      cmpHead: 'Each extra ₩100,000 (at the {rate} rate you chose)',
      cmpCol: ['Payment type', 'Extra deduction', 'Less tax'],
      cmpCredit: 'Credit card (general merchant)', cmpDebit: 'Debit card / cash receipt', cmpMarket: 'Traditional market · transit', cmpCulture: 'Culture & sports (gross ≤ ₩70m)',
      cmpNote: 'Values assume the threshold is already passed on credit card and limit room remains. Once the limit is full, no payment type adds deduction.',
      cultureOff: 'Gross salary is over ₩70m, so culture/sports spending gets no 30% rate. It is counted at 15% as credit card spending.',
      manUnit: '만원'
    },
    zh: {
      won: '{v}韩元', man: '{v}万韩元', manDiv: 10000, dash: '—', pct: '{v}%',
      kThr: '最低使用金额（门槛）', sThr: '总工资的25%',
      kUsed: '可扣除使用额', sUsed: '境外消费除外',
      kDed: '所得扣除额', sDed: '从劳动所得中扣除',
      kTax: '预计节省税额', sTax: '所得税 + 地方所得税10%',
      thHead: ['阶段', '金额', '计算·依据'],
      r1: '① 各支付方式扣除合计',
      r1d: '传统市场40% · 公共交通40% · 文化体育30% · 借记卡·现金收据30% · 信用卡15%',
      r2: '② 减去最低使用金额',
      r2a: '仅信用卡消费已超过门槛，扣除门槛 × 15%。',
      r2b: '信用卡不足，门槛其余部分按30%（借记卡·现金收据）扣除。',
      r2c: '信用卡、借记卡·现金收据仍不足，剩余门槛按40%（传统市场·公共交通）扣除。',
      r3: '③ 适用基本限额',
      r3d: '基本限额 {cap} · 认定 {in}',
      r4: '④ 适用追加限额',
      r4d: '超出基本限额的 {over} 中认定 {add}（限额 {cap}）',
      r4none: '未超过基本限额，未使用追加限额。',
      rTotal: '最终所得扣除额',
      neg: '无扣除', zero: '0 — 未超过最低使用金额。',
      vNoThr: '<b>未达门槛 — 扣除0。</b>2026年使用额未超过总工资的25%（{thr}）。还需支出 {short} 才开始产生扣除，该部分本身不扣除。',
      vInBase: '<b>在基本限额内全额认定。</b>基本限额 {cap} 中尚余 {left}。',
      vFullBase: '<b>基本限额已满，并通过传统市场·公共交通·文化体育追加扣除 {add}。</b>追加限额尚余 {left}。',
      vFullAll: '<b>基本限额与追加限额均已满。</b>12月再消费也不会增加扣除，请选择折扣·积分更划算的方式。',
      vCapOnly: '<b>基本限额已满，追加限额仅部分认定。</b>因限额限制 {lost} 无法扣除。',
      taxNote: '所得扣除按适用税率减少税额。实际退税额取决于其他扣除、税额抵扣与已缴税额。',
      planHead: '12月剩余时间计划',
      days: '距2026年12月31日还有 <b>{d}天</b>',
      daysNone: '2026年使用期已结束 — 于2027年初汇算清缴时结算。',
      daysPre: '2026年使用期尚未开始。',
      pH1: '① 门槛', pH2: '② 基本限额', pH3: '③ 追加限额', pH4: '④ 结论',
      pThrOk: '已超过 — 超出部分 {v} 适用扣除率。',
      pThrNo: '还差 {v} — 再支出这部分仍不产生扣除，超过门槛后才按15~40%计算。',
      pCreditShort: '已超过门槛，但仅用信用卡还差 {v}。该区间信用卡与借记卡扣除增幅相同，可用优惠更好的卡。',
      pBaseLeft: '剩余扣除额度 {v}。每多支出1万韩元，扣除增加：信用卡1,500、借记卡·现金收据3,000、传统市场·公共交通4,000韩元。',
      pNeedIntro: '要填满基本限额，可在以下任一项再支出', pNeedOut: '。',
      pNeedCredit: '信用卡 {v}',
      pNeedDebit: '借记卡·现金收据 {v}',
      pNeedMarket: '传统市场·公共交通 {v}',
      pBaseFull: '基本限额已满。',
      pSpecLeft: '追加限额尚余 {v}，只有传统市场·公共交通消费才能填充 — 在传统市场再支出 {need} 即可填满。',
      pSpecFull: '追加限额也已满，再消费不增加扣除 — 请选择折扣·积分更划算的方式。',
      pSpecNone: '未超过基本限额，追加限额尚未使用。在传统市场支出10万韩元可扣除4万韩元。',
      pBeforeThr: '需先超过门槛才会用到基本限额。',
      cmpHead: '每多支出10万韩元（按所选税率 {rate}）',
      cmpCol: ['支付方式', '增加扣除', '减少税额'],
      cmpCredit: '信用卡（一般商户）', cmpDebit: '借记卡·现金收据', cmpMarket: '传统市场 · 公共交通', cmpCulture: '文化体育（总工资7千万以下）',
      cmpNote: '前提是门槛已由信用卡超过且限额尚有余量。限额已满时任何方式都不增加扣除。',
      cultureOff: '总工资超过7千万韩元，文化体育不适用30%。该金额按信用卡15%计算。',
      manUnit: '万韩元'
    },
    ja: {
      won: '{v}ウォン', man: '{v}万ウォン', manDiv: 10000, dash: '—', pct: '{v}%',
      kThr: '最低使用金額（しきい値）', sThr: '総給与の25%',
      kUsed: '控除対象使用額', sUsed: '海外利用分は除外',
      kDed: '所得控除額', sDed: '給与所得から控除',
      kTax: '節約できる税額', sTax: '所得税 + 地方所得税10%',
      thHead: ['段階', '金額', '計算・根拠'],
      r1: '① 支払手段別の控除合計',
      r1d: '伝統市場40% · 公共交通40% · 文化体育30% · デビット・現金領収書30% · クレジットカード15%',
      r2: '② 最低使用金額を差し引く',
      r2a: 'クレジットカード利用分だけでしきい値を超えるため、しきい値 × 15%を差し引きます。',
      r2b: 'クレジットカードでは足りず、しきい値の残りを30%（デビット・現金領収書）から差し引きます。',
      r2c: 'クレジット・デビット・現金領収書でも足りず、残りを40%（伝統市場・公共交通）から差し引きます。',
      r3: '③ 基本限度を適用',
      r3d: '基本限度 {cap} · 認定 {in}',
      r4: '④ 追加限度を適用',
      r4d: '基本限度を超えた {over} のうち {add} を加算（限度 {cap}）',
      r4none: '基本限度を超えていないため、追加限度は使われていません。',
      rTotal: '最終的な所得控除額',
      neg: '控除なし', zero: '0 — 最低使用金額を超えていません。',
      vNoThr: '<b>しきい値未達 — 控除0。</b>2026年の使用額が総給与の25%（{thr}）を超えていません。あと {short} 使うと控除が始まり、その部分には控除が付きません。',
      vInBase: '<b>基本限度内で全額認定されます。</b>基本限度 {cap} のうち {left} が残っています。',
      vFullBase: '<b>基本限度に達し、伝統市場・公共交通・文化体育の追加限度 {add} も受けました。</b>追加限度は {left} 残っています。',
      vFullAll: '<b>基本限度も追加限度も満額です。</b>12月に使っても控除は増えないため、カード割引・ポイントが残る方を選んでください。',
      vCapOnly: '<b>基本限度に達し、追加限度は一部のみ認定。</b>限度のため {lost} は控除されません。',
      taxNote: '所得控除は税率分だけ税額が減る仕組みです。実際の還付額は他の控除・税額控除・既納付税額で変わります。',
      planHead: '12月の残り期間プランナー',
      days: '2026年12月31日まで残り <b>{d}日</b>',
      daysNone: '2026年分の使用期間は終了しました — 2027年初の年末調整で精算されます。',
      daysPre: '2026年分の使用期間はまだ始まっていません。',
      pH1: '① しきい値', pH2: '② 基本限度', pH3: '③ 追加限度', pH4: '④ 結論',
      pThrOk: '超えています — 超過分 {v} に控除率が付きます。',
      pThrNo: '不足 {v} — この金額を使っても控除は0です。しきい値を超えてから15〜40%が付きます。',
      pCreditShort: 'しきい値は超えましたが、クレジットカードだけでは {v} 足りません。この範囲はクレジットでもデビットでも控除の増え方は同じです。',
      pBaseLeft: '控除の余り {v}。あと1万ウォン使うと控除はクレジット1,500・デビット/現金領収書3,000・伝統市場/公共交通4,000ウォン増えます。',
      pNeedIntro: '基本限度を埋めるには', pNeedOut: 'のいずれかを追加で使います。',
      pNeedCredit: 'クレジットカードで {v}',
      pNeedDebit: 'デビット・現金領収書で {v}',
      pNeedMarket: '伝統市場・公共交通で {v}',
      pBaseFull: '基本限度はすでに満額です。',
      pSpecLeft: '追加限度 {v} が残っています。伝統市場・公共交通の支出だけが対象で、伝統市場であと {need} 使うと満額になります。',
      pSpecFull: '追加限度も満額です。使っても控除は増えません — 割引・ポイントが残る方を選んでください。',
      pSpecNone: '基本限度を超えていないため追加限度は未使用です。伝統市場で10万ウォン使うと4万ウォンが控除されます。',
      pBeforeThr: 'まずしきい値を超えると基本限度が使われます。',
      cmpHead: 'あと10万ウォン使う場合（選択税率 {rate}）',
      cmpCol: ['支払手段・利用先', '増える控除', '減る税額'],
      cmpCredit: 'クレジットカード（一般加盟店）', cmpDebit: 'デビット・現金領収書', cmpMarket: '伝統市場 · 公共交通', cmpCulture: '文化体育（総給与7千万以下）',
      cmpNote: 'しきい値をクレジットカードですでに超え、限度に余りがある場合の値です。限度が満額ならどの手段でも控除は増えません。',
      cultureOff: '総給与が7千万ウォンを超えるため文化体育30%は適用されません。この金額はクレジットカード15%として計算しました。',
      manUnit: '万ウォン'
    }
  };
  var L = T[CODE];

  function fmt(s, o) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) { return (o && k in o) ? o[k] : m; });
  }
  function grp(n) {                      /* 1,234,567 — Intl 이 없는 환경에서도 쉼표 */
    var neg = n < 0, a = String(Math.abs(Math.round(n))), out = '';
    for (var i = 0; i < a.length; i++) {
      if (i && (a.length - i) % 3 === 0) out += ',';
      out += a.charAt(i);
    }
    return (neg ? '-' : '') + out;
  }
  function won(n) { return fmt(L.won, { v: grp(n) }); }
  function man(n) {
    var v = Math.round((n / (L.manDiv || 10000)) * 10) / 10;
    var s = String(v);
    var parts = s.split('.');
    return fmt(L.man, { v: grp(parts[0]) + (parts[1] ? '.' + parts[1] : '') });
  }
  function el(id) { return document.getElementById(id); }
  function val(id, def) {
    var node = el(id);
    if (!node) return def || 0;
    var n = parseFloat(String(node.value).replace(/[^0-9.\-]/g, ''));
    if (!isFinite(n) || n < 0) return def || 0;
    return n;
  }
  function pick(id) { var n = el(id); return n ? n.value : ''; }

  /* ---------- 계산 ---------- */
  function compute() {
    var gross = val('cd-gross', 0) * 10000;
    var kids = parseInt(pick('cd-kids'), 10) || 0;
    var creditIn = val('cd-credit', 0) * 10000;
    var debit = val('cd-debit', 0) * 10000;
    var market = val('cd-market', 0) * 10000;
    var transit = val('cd-transit', 0) * 10000;
    var cultureIn = val('cd-culture', 0) * 10000;
    var ratePct = parseFloat(pick('cd-rate')) || 15;
    var rate = ratePct / 100;

    var overSplit = gross > LAW.split;
    /* 총급여 7천만원 초과면 문화체육 30% 항목이 없어 카드 종류별 공제율로 계산됩니다(여기서는 신용 15% 가정). */
    var credit = creditIn + (overSplit ? cultureIn : 0);
    var culture = overSplit ? 0 : cultureIn;
    /* 전통시장·대중교통·문화체육은 제2항 후단에 따라 중복해서 세지 않습니다(하나만). */
    var total = creditIn + debit + market + transit + cultureIn;
    var thr = gross * LAW.minRate;
    var sum = market * LAW.market + transit * LAW.transit + culture * LAW.culture +
      debit * LAW.debit + credit * LAW.credit;
    var deduct = (total > thr) ? thresholdDeduction(thr, credit, debit, culture) : 0;
    var pre = Math.max(0, sum - deduct);
    if (total <= thr) pre = 0;
    var base = baseLimit(gross, kids);
    var inBase = Math.min(pre, base);
    var over = Math.max(0, pre - base);
    var cap = extraCap(gross);
    var specAll = market * LAW.market + transit * LAW.transit + culture * LAW.culture;
    var specAmt = Math.min(specAll, cap);
    var add = Math.min(over, specAmt);
    var ded = inBase + add;
    var tax = ded * rate * LAW.localTax;

    return {
      gross: gross, kids: kids, rate: rate, ratePct: ratePct, overSplit: overSplit,
      credit: credit, debit: debit, market: market, transit: transit, culture: culture,
      total: total, thr: thr, sum: sum, deduct: deduct, pre: pre,
      base: base, inBase: inBase, over: over, cap: cap, specAll: specAll, specAmt: specAmt,
      add: add, ded: ded, tax: tax,
      leftBase: Math.max(0, base - inBase),
      leftSpec: Math.max(0, cap - add),
      shortfall: Math.max(0, thr - total)
    };
  }

  /* ---------- 결과 렌더 ---------- */
  function renderSummary(r) {
    var box = el('cd-out');
    if (!box) return;
    var zero = r.total <= r.thr;
    var verdict, cls;
    if (zero) {
      verdict = fmt(L.vNoThr, { thr: man(r.thr), short: man(r.shortfall) });
      cls = 'is-fail';
    } else if (r.over > r.specAmt) {
      verdict = fmt(L.vCapOnly, { lost: man(r.over - r.specAmt) });
      cls = '';
    } else if (r.over > 0) {
      verdict = fmt(r.leftSpec > 0 ? L.vFullBase : L.vFullAll, { add: man(r.add), left: man(r.leftSpec) });
      cls = 'is-pass';
    } else {
      verdict = fmt(L.vInBase, { cap: man(r.base), left: man(r.leftBase) });
      cls = 'is-pass';
    }

    function nz(v) { return Math.round(v) === 0 ? L.dash : won(v); }
    function nzm(v) { return Math.round(v) === 0 ? L.dash : man(v); }
    var step2 = r.total <= r.thr ? L.dash :
      (r.thr <= r.credit ? L.r2a : (r.thr <= r.credit + r.debit + r.culture ? L.r2b : L.r2c));

    var html = '' +
      '<div class="vw-kpis">' +
        '<div class="vw-kpi"><span class="k">' + L.kThr + '</span><b>' + (r.gross ? man(r.thr) : L.dash) + '</b><i>' + L.sThr + '</i></div>' +
        '<div class="vw-kpi"><span class="k">' + L.kUsed + '</span><b>' + man(r.total) + '</b><i>' + L.sUsed + '</i></div>' +
        '<div class="vw-kpi is-key"><span class="k">' + L.kDed + '</span><b>' + won(r.ded) + '</b><i>' + L.sDed + '</i></div>' +
        '<div class="vw-kpi"><span class="k">' + L.kTax + '</span><b>' + won(r.tax) + '</b><i>' + L.sTax + ' · ' + r.ratePct + '%</i></div>' +
      '</div>' +
      '<div class="vw-verdict ' + cls + '"><span class="v-h">' + L.kDed + '</span><p>' + verdict + '</p></div>' +
      '<div class="vw-tbl-wrap"><table class="vw-tbl"><thead><tr>' +
        '<th>' + L.thHead[0] + '</th><th>' + L.thHead[1] + '</th><th>' + L.thHead[2] + '</th>' +
      '</tr></thead><tbody>' +
        '<tr><td>' + L.r1 + '<span class="sub">' + fmt(L.pct, { v: 40 }) + ' · ' + fmt(L.pct, { v: 30 }) + ' · ' + fmt(L.pct, { v: 15 }) + '</span></td>' +
          '<td class="num">' + (r.total <= r.thr ? L.dash : won(r.sum)) + '</td><td>' + L.r1d + '</td></tr>' +
        '<tr><td>' + L.r2 + '</td><td class="num neg">' + (Math.round(r.deduct) ? '−' + won(r.deduct) : L.dash) + '</td><td>' + step2 + '</td></tr>' +
        '<tr><td>' + L.r3 + '</td><td class="num">' + nz(r.inBase) + '</td><td>' + (r.total <= r.thr ? L.dash : fmt(L.r3d, { cap: man(r.base), in: nzm(r.inBase) })) + '</td></tr>' +
        '<tr><td>' + L.r4 + '</td><td class="num">' + nz(r.add) + '</td><td>' +
          (r.over > 0 ? fmt(L.r4d, { over: man(r.over), add: man(r.add), cap: man(r.cap) }) : L.r4none) + '</td></tr>' +
        '<tr class="is-total"><td>' + L.rTotal + '</td><td class="num">' + won(r.ded) + '</td><td>' + fmt(L.pct, { v: r.ratePct }) + ' × 1.1 → ' + won(r.tax) + '</td></tr>' +
      '</tbody></table></div>' +
      '<p class="vw-note">' + L.taxNote + '</p>' +
      (r.overSplit && val('cd-culture', 0) > 0 ? '<p class="cd-warn">' + L.cultureOff + '</p>' : '');
    box.innerHTML = html;
  }

  /* ---------- 12월 플래너 ---------- */
  function daysLeft() {
    var now = new Date();
    var deadline = new Date(2026, 11, 31);
    var today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
    if (today.getFullYear() > 2026) return -1;
    if (today.getFullYear() < 2026) return -2;
    return Math.max(0, Math.round((deadline - today) / 86400000));
  }

  function renderPlan(r) {
    var box = el('cd-plan');
    if (!box) return;
    var d = daysLeft();
    var dayLine = d === -1 ? L.daysNone : (d === -2 ? L.daysPre : fmt(L.days, { d: d }));

    var c1, c1v, c2, c2v = L.dash, c3, c3v = L.dash;

    /* ① 문턱 */
    if (r.total <= r.thr) {
      c1 = fmt(L.pThrNo, { v: man(r.shortfall) }); c1v = man(r.shortfall);
    } else {
      c1 = fmt(L.pThrOk, { v: man(r.total - r.thr) }); c1v = man(r.total - r.thr);
    }
    /* ② 기본한도 */
    if (r.total <= r.thr) {
      c2 = L.pBeforeThr; c2v = L.dash;
    } else if (r.leftBase > 0) {
      if (r.thr <= r.credit) {
        c2 = fmt(L.pBaseLeft, { v: man(r.leftBase) }) + ' ' + L.pNeedIntro + ' ' +
          [fmt(L.pNeedCredit, { v: man(r.leftBase / LAW.credit) }),
           fmt(L.pNeedDebit, { v: man(r.leftBase / LAW.debit) }),
           fmt(L.pNeedMarket, { v: man(r.leftBase / LAW.market) })].join(' · ') + ' ' + L.pNeedOut;
      } else {
        c2 = L.pCreditShort.replace('{v}', man(Math.max(0, r.thr - r.credit)));
      }
      c2v = man(r.leftBase);
    } else {
      c2 = L.pBaseFull; c2v = L.dash;
    }
    /* ③ 추가한도 */
    if (r.total <= r.thr) {
      c3 = L.pBeforeThr; c3v = L.dash;
    } else if (r.over > 0) {
      if (r.leftSpec > 0) {
        c3 = fmt(L.pSpecLeft, { v: man(r.leftSpec), need: man(r.leftSpec / LAW.market) });
        c3v = man(r.leftSpec);
      } else {
        c3 = L.pSpecFull; c3v = L.dash;
      }
    } else {
      c3 = L.pSpecNone; c3v = Math.round(r.specAmt) ? man(r.specAmt) : L.dash;
    }

    var rows = [
      { k: L.cmpCredit, rate: LAW.credit },
      { k: L.cmpDebit, rate: LAW.debit },
      { k: L.cmpMarket, rate: LAW.market }
    ];
    if (!r.overSplit) rows.push({ k: L.cmpCulture, rate: LAW.culture });

    var cmp = '<div class="vw-tbl-wrap"><table class="vw-tbl is-narrow"><thead><tr>' +
      '<th>' + L.cmpCol[0] + '</th><th>' + L.cmpCol[1] + '</th><th>' + L.cmpCol[2] + '</th></tr></thead><tbody>' +
      rows.map(function (x) {
        var inc = 100000 * x.rate;
        return '<tr><td>' + x.k + '<span class="sub">' + fmt(L.pct, { v: Math.round(x.rate * 100) }) + '</span></td>' +
          '<td class="num pos">+' + won(inc) + '</td><td class="num">' + won(inc * r.rate * LAW.localTax) + '</td></tr>';
      }).join('') + '</tbody></table></div>';

    box.innerHTML = '<span class="cd-days">' + dayLine + '</span>' +
      '<div class="cd-plan">' +
        '<div class="cd-plan-cell is-now"><span class="h">' + L.pH1 + '</span><div class="v">' + c1v + '</div><p>' + c1 + '</p></div>' +
        '<div class="cd-plan-cell"><span class="h">' + L.pH2 + '</span><div class="v">' + c2v + '</div><p>' + c2 + '</p></div>' +
        '<div class="cd-plan-cell"><span class="h">' + L.pH3 + '</span><div class="v">' + c3v + '</div><p>' + c3 + '</p></div>' +
      '</div>' +
      '<h3 class="ad-sub">' + fmt(L.cmpHead, { rate: fmt(L.pct, { v: r.ratePct }) }) + '</h3>' + cmp +
      '<p class="vw-note">' + L.cmpNote + '</p>';
  }

  function update() {
    var r = compute();
    renderSummary(r);
    renderPlan(r);
  }

  function init() {
    var form = el('cd-form');
    if (!form) return;
    /* 문화체육 30%는 총급여 7천만원 이하만 — 넘으면 입력칸을 닫습니다 */
    function syncCulture() {
      var gross = val('cd-gross', 0) * 10000;
      var f = el('cd-culture-f');
      var inp = el('cd-culture');
      if (!f || !inp) return;
      var off = gross > LAW.split;
      f.setAttribute('data-off', off ? '1' : '0');
      f.style.opacity = off ? '.55' : '';
      inp.disabled = off;
      if (off) inp.value = 0;
    }
    form.addEventListener('input', function () { syncCulture(); update(); });
    form.addEventListener('change', function () { syncCulture(); update(); });
    var reset = el('cd-reset');
    if (reset) reset.addEventListener('click', function (e) {
      e.preventDefault();
      el('cd-gross').value = 5000;
      el('cd-kids').value = '0';
      el('cd-credit').value = 2000;
      el('cd-debit').value = 600;
      el('cd-market').value = 100;
      el('cd-transit').value = 60;
      el('cd-culture').value = 40;
      el('cd-rate').value = '15';
      syncCulture(); update();
    });
    syncCulture();
    update();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();

  /* 테스트용(헤드리스 검증): window.IB_CARD_DEDUCTION.compute */
  window.IB_CARD_DEDUCTION = { compute: compute, update: update, LAW: LAW, baseLimit: baseLimit, extraCap: extraCap };
})();
