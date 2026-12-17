/* =========================================================
   INSIGHT BRIEF — 전세보증보험 보증료·가입한도 계산기 (jeonse-guarantee)
   · 입력: 지역(수도권/그 외), 주택 유형, 집값 입력 방식(시세/공시가격), 집값,
           전세보증금, 월세, 선순위 채권, 계약기간(일),
           무주택 여부, 부동산 전자계약, HF 전세자금보증 이용, HUG 사회배려 할인
   · 출력: HUG·HF·SGI 가입 가능 여부와 보증한도·부채비율(LTV)·적용 요율·보증료
   · 근거: HUG 전세반환보증 상품안내(보증료율 2025.3.31 신청분부터, 담보인정비율 90%,
           공시가격 140%, 선순위채권 주택가액의 60%·단독다가구 80%, 할인 60/40%·전자계약 3%·
           선순위 50% 초과 10% 할증, 전월세전환율 6.5% 2026.7.1~),
           HF 일반전세지킴보증(LTV별 0.04/0.11/0.18%, 주택가격 12억 이하),
           SGI 전세금보장신용보험(아파트 0.229%, 기타 0.260%, LTV 할인·할증 30/20/0/20/30%)
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  /* ---------- 기준값 (2026-12-17) ---------- */
  var LIMIT = { metro: 700000000, nonmetro: 500000000 };
  var HUG_LTV = 0.90;
  var HF_PRICE_CAP = 1200000000;
  var SGI_ETC_CAP = 1000000000;
  var CONV_RATE = 0.065;
  /* HUG 연 보증료율(%) [주택유형][보증금 구간][부채비율 구간] */
  var HUG_TABLE = {
    apt: [[0.097, 0.117, 0.137], [0.102, 0.124, 0.146], [0.107, 0.131, 0.154], [0.113, 0.138, 0.164]],
    etc: [[0.111, 0.142, 0.172], [0.117, 0.151, 0.184], [0.124, 0.161, 0.197], [0.132, 0.172, 0.211]]
  };
  var HF_RATES = [[0.70, 0.04], [0.80, 0.11], [0.90, 0.18]];
  var SGI_BASE = { apt: 0.229, etc: 0.260 };
  var SGI_ADJ = [[0.50, -0.30], [0.60, -0.20], [0.80, 0], [0.90, 0.20], [1.00, 0.30]];

  var T = {
    ko: {
      dash: '—',
      subHug: '연 {r} · 부채비율 {d}%',
      subLtv: '연 {r} · LTV {l}%',
      subHfOff: 'HF 전세자금보증 이용자만 대상',
      subFail: '가입 조건 미달',
      limitSub: '보증금 {d} · 한도 {c}',
      pass: '가입 가능', fail: '가입 불가', off: '대상 아님',
      vHugPass: '<b>HUG 가입 가능</b> — 부채비율 {d}%, 연 {r}, {days}일 기준 보증료 <b>{fee}</b>입니다.',
      vHugFail: '<b>HUG 가입 불가</b> — {reasons}.',
      vHfOff: '<b>HF 일반전세지킴보증</b>은 HF 전세자금보증 이용자(또는 동시 신청자)만 가입할 수 있어 자격 체크를 켜지 않으면 대상에서 빠집니다. 같은 조건이면 LTV {l}% 기준 연 {r}, 보증료 {fee}입니다.',
      vHfPass: '<b>HF 가입 가능</b> — LTV {l}%, 연 {r}, 보증료 <b>{fee}</b>입니다. 우대요율(0.01~0.03%p)은 반영하지 않았습니다.',
      vHfFail: '<b>HF 가입 불가</b> — {reasons}.',
      vSgiPass: '<b>SGI 가입 가능</b> — LTV {l}%, 기본요율 {b}%에 LTV 조정 {adj}, 연 {r}, 보증료 <b>{fee}</b>입니다.',
      vSgiFail: '<b>SGI 가입 불가</b> — {reasons}.',
      sep: ' / ',
      r90: '보증금과 선순위 채권의 합 {s}이 주택가격×90%({h})를 넘습니다',
      rSenior: '선순위 채권 {s}이 주택가액의 60%({c})를 넘습니다',
      rCap: '보증금 {d}이 지역 보증금 한도 {c}을 넘습니다',
      rHfPrice: '주택가격 {p}이 12억 원을 넘습니다',
      rSgi10: '기타 주택 보증금 {d}이 10억 원을 넘습니다',
      rSgiLtv: 'LTV {l}%로 신규가입 한도 90%를 넘습니다',
      rSgi100: '보증금과 선순위 채권의 합 {s}이 주택가격 {h}을 넘습니다',
      reqPass: '통과', reqOver: '초과', reqNa: '해당 없음',
      d90: '보증금+선순위 {s} ≤ {h}',
      dSenior: '선순위 {s} ≤ {c}',
      dCap: '보증금 {d} ≤ {c}',
      d126: '공시가 {o} × 140% × 90% = {c}',
      d126Na: '시세 입력 — 공시가격을 고르면 자동 판정',
      convH: '보증부 월세 환산보증금',
      convRow: '보증금 {d} + (월세 {m} × 12 ÷ 6.5%)',
      rowPrice: '인정 주택가격',
      rowLimit: '보증한도 (×90% − 선순위)',
      rowDebt: '부채비율(HUG) · LTV(HF·SGI)',
      rowRate: '적용 연 보증료율',
      rowBase: '기본 보증료 ({days}일)',
      rowDisc: 'HUG 할인 · 할증',
      rowFinal: '최종 보증료',
      rowVerdict: '가입 판정',
      discountText: '할인 {v}%',
      addText: '할증 +10%',
      none: '—',
      chkHugOk: 'HUG: 부채비율 {d}%(주택가액 기준) → 연 {r} 요율이 적용됩니다. {days}일 보증료 {fee}.',
      chkHugNo: 'HUG: {reasons}.',
      chkHfOff: 'HF: HF 전세자금보증 이용자만 가입할 수 있습니다. 이용한다면 LTV {l}% 기준 연 {r}, {days}일 보증료 {fee}입니다.',
      chkHfOk: 'HF: LTV {l}% → 연 {r} 요율, {days}일 보증료 {fee}. 우대요율(0.01~0.03%p)은 미반영입니다.',
      chkHfNo: 'HF: {reasons}.',
      chkSgiOk: 'SGI: LTV {l}% → 기본 {b}%에 LTV 조정 {adj} → 연 {r} 요율, {days}일 보증료 {fee}.',
      chkSgiNo: 'SGI: {reasons}.',
      chkDisc: 'HUG 할인: {d}. 할인은 무주택 임차인에게만 적용되고 사회배려계층 할인은 하나만 받습니다.',
      chkDiscNa: '무주택 임차인이 아니어서 HUG 할인을 적용하지 않았습니다.',
      chkAddOn: '선순위 채권이 주택가액의 50%를 넘어 HUG 보증료 10%가 할증되었습니다.',
      chkAddOff: '선순위 채권이 주택가액의 50% 이하라 할증이 없습니다.',
      chkConv: '보증부 월세는 전월세전환율 6.5%로 환산한 보증금 {c}으로 판정합니다.',
      chkNote: '기준일 2026-12-17. HUG 2026.10.30 신청분부터 전액만 보증하며, 실제 가입과 보증료는 기관 심사로 확정됩니다.',
      priceLabelMarket: '주택가격 · 시세 (만원)',
      priceLabelOfficial: '공시가격 (만원)'
    },
    en: {
      dash: '—',
      subHug: '{r} a year · debt ratio {d}%',
      subLtv: '{r} a year · LTV {l}%',
      subHfOff: 'Only for HF jeonse loan users',
      subFail: 'Does not meet the conditions',
      limitSub: 'Deposit {d} · limit {c}',
      pass: 'Eligible', fail: 'Not eligible', off: 'Not qualified',
      vHugPass: '<b>HUG: eligible</b> — debt ratio {d}%, {r} a year, {days}-day premium <b>{fee}</b>.',
      vHugFail: '<b>HUG: not eligible</b> — {reasons}.',
      vHfOff: '<b>HF general jeonse protection guarantee</b> is open only to borrowers of an HF jeonse loan (or applying for one together). On the same terms with that loan: LTV {l}%, {r} a year, premium {fee}.',
      vHfPass: '<b>HF: eligible</b> — LTV {l}%, {r} a year, premium <b>{fee}</b>. Preferential rates (0.01–0.03%p) are not applied.',
      vHfFail: '<b>HF: not eligible</b> — {reasons}.',
      vSgiPass: '<b>SGI: eligible</b> — LTV {l}%, base {b}% adjusted by {adj}, {r} a year, premium <b>{fee}</b>.',
      vSgiFail: '<b>SGI: not eligible</b> — {reasons}.',
      sep: ' / ',
      r90: 'Deposit plus senior claims ({s}) exceed 90% of the recognized house price ({h})',
      rSenior: 'Senior claims ({s}) exceed 60% of the house value ({c})',
      rCap: 'Deposit ({d}) exceeds the regional cap ({c})',
      rHfPrice: 'The house price ({p}) exceeds ₩1.2 billion',
      rSgi10: 'For non-apartments, the deposit ({d}) exceeds ₩1 billion',
      rSgiLtv: 'LTV {l}% exceeds the 90% limit for new cover',
      rSgi100: 'Deposit plus senior claims ({s}) exceed the house price ({h})',
      reqPass: 'Pass', reqOver: 'Over', reqNa: 'Not applicable',
      d90: 'Deposit + senior {s} ≤ {h}',
      dSenior: 'Senior {s} ≤ {c}',
      dCap: 'Deposit {d} ≤ {c}',
      d126: 'Official value {o} × 140% × 90% = {c}',
      d126Na: 'Market price — choose the official value to test it',
      convH: 'Deposit converted from monthly rent',
      convRow: 'Deposit {d} + (rent {m} × 12 ÷ 6.5%)',
      rowPrice: 'Recognized house price',
      rowLimit: 'Guarantee limit (×90% − senior claims)',
      rowDebt: 'Debt ratio (HUG) · LTV (HF·SGI)',
      rowRate: 'Annual premium rate',
      rowBase: 'Base premium ({days} days)',
      rowDisc: 'HUG discount · surcharge',
      rowFinal: 'Final premium',
      rowVerdict: 'Eligibility',
      discountText: 'discount {v}%',
      addText: 'surcharge +10%',
      none: '—',
      chkHugOk: 'HUG: debt ratio {d}% (of house value) → {r} a year. {days}-day premium {fee}.',
      chkHugNo: 'HUG: {reasons}.',
      chkHfOff: 'HF: only HF jeonse loan borrowers can apply. With that loan: LTV {l}%, {r} a year, {days}-day premium {fee}.',
      chkHfOk: 'HF: LTV {l}% → {r} a year, {days}-day premium {fee}. Preferential rates (0.01–0.03%p) are not applied.',
      chkHfNo: 'HF: {reasons}.',
      chkSgiOk: 'SGI: LTV {l}% → base {b}% adjusted by {adj} → {r} a year, {days}-day premium {fee}.',
      chkSgiNo: 'SGI: {reasons}.',
      chkDisc: 'HUG discount: {d}. Discounts apply only to a tenant with no home of their own, and only one social discount can be used.',
      chkDiscNa: 'No home-ownership means the HUG discount was not applied.',
      chkAddOn: 'Senior claims exceed 50% of the house value, so the HUG premium is surcharged by 10%.',
      chkAddOff: 'Senior claims are within 50% of the house value, so there is no surcharge.',
      chkConv: 'A deposit with monthly rent is assessed on the converted deposit {c} at the 6.5% conversion rate.',
      chkNote: 'Data as of 17 Dec 2026. HUG covers only the full deposit for applications from 30 Oct 2026; actual eligibility and premiums are decided by each institution.',
      priceLabelMarket: 'House price · market (₩10,000)',
      priceLabelOfficial: 'Official assessed value (₩10,000)'
    },
    zh: {
      dash: '—',
      subHug: '年 {r} · 负债率 {d}%',
      subLtv: '年 {r} · LTV {l}%',
      subHfOff: '仅限 HF 全租贷款使用者',
      subFail: '不满足条件',
      limitSub: '保证金 {d} · 限额 {c}',
      pass: '可加入', fail: '不可加入', off: '非对象',
      vHugPass: '<b>HUG 可加入</b> — 负债率 {d}%，年 {r}，{days} 天保险费 <b>{fee}</b>。',
      vHugFail: '<b>HUG 不可加入</b> — {reasons}。',
      vHfOff: '<b>HF 一般全租保护保证</b>仅限 HF 全租资金保证使用者（或同时申请者）。同条件下 LTV {l}%，年 {r}，保险费 {fee}。',
      vHfPass: '<b>HF 可加入</b> — LTV {l}%，年 {r}，保险费 <b>{fee}</b>。未反映优惠费率（0.01~0.03%p）。',
      vHfFail: '<b>HF 不可加入</b> — {reasons}。',
      vSgiPass: '<b>SGI 可加入</b> — LTV {l}%，基础 {b}% 经 LTV 调整 {adj}，年 {r}，保险费 <b>{fee}</b>。',
      vSgiFail: '<b>SGI 不可加入</b> — {reasons}。',
      sep: ' / ',
      r90: '保证金与优先债权合计 {s} 超过房价的 90%（{h}）',
      rSenior: '优先债权 {s} 超过住宅价值的 60%（{c}）',
      rCap: '保证金 {d} 超过地区限额 {c}',
      rHfPrice: '房价 {p} 超过 12 亿韩元',
      rSgi10: '非公寓保证金 {d} 超过 10 亿韩元',
      rSgiLtv: 'LTV {l}% 超过新加入上限 90%',
      rSgi100: '保证金与优先债权合计 {s} 超过房价 {h}',
      reqPass: '通过', reqOver: '超出', reqNa: '不适用',
      d90: '保证金+优先 {s} ≤ {h}',
      dSenior: '优先 {s} ≤ {c}',
      dCap: '保证金 {d} ≤ {c}',
      d126: '公示价 {o} × 140% × 90% = {c}',
      d126Na: '市价输入 — 选择公示价后自动判定',
      convH: '带月租的折算保证金',
      convRow: '保证金 {d} + (月租 {m} × 12 ÷ 6.5%)',
      rowPrice: '认定房价',
      rowLimit: '保证限额（×90% − 优先债权）',
      rowDebt: '负债率(HUG) · LTV(HF·SGI)',
      rowRate: '适用年保险费率',
      rowBase: '基本保险费（{days}天）',
      rowDisc: 'HUG 折扣 · 加收',
      rowFinal: '最终保险费',
      rowVerdict: '加入判定',
      discountText: '折扣 {v}%',
      addText: '加收 +10%',
      none: '—',
      chkHugOk: 'HUG：负债率 {d}%（住宅价值基准）→ 年 {r} 费率。{days} 天保险费 {fee}。',
      chkHugNo: 'HUG：{reasons}。',
      chkHfOff: 'HF：仅限 HF 全租资金保证使用者加入。若使用，则 LTV {l}% 基准年 {r}，{days} 天保险费 {fee}。',
      chkHfOk: 'HF：LTV {l}% → 年 {r} 费率，{days} 天保险费 {fee}。未反映优惠费率（0.01~0.03%p）。',
      chkHfNo: 'HF：{reasons}。',
      chkSgiOk: 'SGI：LTV {l}% → 基础 {b}% 经 LTV 调整 {adj} → 年 {r} 费率，{days} 天保险费 {fee}。',
      chkSgiNo: 'SGI：{reasons}。',
      chkDisc: 'HUG 折扣：{d}。折扣仅适用于无住宅承租人，社会关怀阶层折扣只能选一项。',
      chkDiscNa: '承租人名下有住宅，未适用 HUG 折扣。',
      chkAddOn: '优先债权超过住宅价值的 50%，HUG 保险费加收 10%。',
      chkAddOff: '优先债权在住宅价值的 50% 以下，无加收。',
      chkConv: '带月租的合同按 6.5% 转换率折算的保证金 {c} 判定。',
      chkNote: '基准日 2026-12-17。HUG 自 2026-10-30 申请起仅全额保证，实际加入与保险费由机构审核确定。',
      priceLabelMarket: '房价 · 市价（万韩元）',
      priceLabelOfficial: '公示价格（万韩元）'
    },
    ja: {
      dash: '—',
      subHug: '年 {r} · 負債比率 {d}%',
      subLtv: '年 {r} · LTV {l}%',
      subHfOff: 'HF チョンセ資金保証の利用者のみ',
      subFail: '加入条件を満たしません',
      limitSub: '保証金 {d} · 限度 {c}',
      pass: '加入可', fail: '加入不可', off: '対象外',
      vHugPass: '<b>HUG 加入可</b> — 負債比率 {d}%、年 {r}、{days} 日分の保証料 <b>{fee}</b>。',
      vHugFail: '<b>HUG 加入不可</b> — {reasons}。',
      vHfOff: '<b>HF 一般チョンセ保護保証</b>は HF チョンセ資金保証の利用者（または同時申込者）のみ対象です。同条件なら LTV {l}%、年 {r}、保証料 {fee}。',
      vHfPass: '<b>HF 加入可</b> — LTV {l}%、年 {r}、保証料 <b>{fee}</b>。優遇料率（0.01〜0.03%p）は未反映。',
      vHfFail: '<b>HF 加入不可</b> — {reasons}。',
      vSgiPass: '<b>SGI 加入可</b> — LTV {l}%、基本 {b}% に LTV 調整 {adj}、年 {r}、保証料 <b>{fee}</b>。',
      vSgiFail: '<b>SGI 加入不可</b> — {reasons}。',
      sep: ' / ',
      r90: '保証金と先順位債権の合計 {s} が住宅価格の 90%（{h}）を超えます',
      rSenior: '先順位債権 {s} が住宅価額の 60%（{c}）を超えます',
      rCap: '保証金 {d} が地域の保証金上限 {c} を超えます',
      rHfPrice: '住宅価格 {p} が 12 億ウォンを超えます',
      rSgi10: 'アパート以外の保証金 {d} が 10 億ウォンを超えます',
      rSgiLtv: 'LTV {l}% が新規加入の上限 90% を超えます',
      rSgi100: '保証金と先順位債権の合計 {s} が住宅価格 {h} を超えます',
      reqPass: '通過', reqOver: '超過', reqNa: '該当なし',
      d90: '保証金+先順位 {s} ≤ {h}',
      dSenior: '先順位 {s} ≤ {c}',
      dCap: '保証金 {d} ≤ {c}',
      d126: '公示価格 {o} × 140% × 90% = {c}',
      d126Na: '市価入力 — 公示価格を選ぶと自動判定',
      convH: '月額家賃付きの換算保証金',
      convRow: '保証金 {d} + (家賃 {m} × 12 ÷ 6.5%)',
      rowPrice: '認定住宅価格',
      rowLimit: '保証限度（×90% − 先順位債権）',
      rowDebt: '負債比率(HUG) · LTV(HF·SGI)',
      rowRate: '適用年保証料率',
      rowBase: '基本保証料（{days}日）',
      rowDisc: 'HUG 割引 · 割増',
      rowFinal: '最終保証料',
      rowVerdict: '加入判定',
      discountText: '割引 {v}%',
      addText: '割増 +10%',
      none: '—',
      chkHugOk: 'HUG：負債比率 {d}%（住宅価額基準）→ 年 {r}。{days} 日分の保証料 {fee}。',
      chkHugNo: 'HUG：{reasons}。',
      chkHfOff: 'HF：HF チョンセ資金保証の利用者のみ加入できます。利用する場合 LTV {l}%、年 {r}、{days} 日分の保証料 {fee}。',
      chkHfOk: 'HF：LTV {l}% → 年 {r}、{days} 日分の保証料 {fee}。優遇料率（0.01〜0.03%p）は未反映。',
      chkHfNo: 'HF：{reasons}。',
      chkSgiOk: 'SGI：LTV {l}% → 基本 {b}% に LTV 調整 {adj} → 年 {r}、{days} 日分の保証料 {fee}。',
      chkSgiNo: 'SGI：{reasons}。',
      chkDisc: 'HUG 割引：{d}。割引は無住宅の借主にのみ適用され、社会配慮層の割引は一つだけです。',
      chkDiscNa: '無住宅の借主ではないため、HUG の割引は適用しませんでした。',
      chkAddOn: '先順位債権が住宅価額の 50% を超えるため、HUG 保証料を 10% 割増しました。',
      chkAddOff: '先順位債権が住宅価額の 50% 以下なので割増はありません。',
      chkConv: '月額家賃付きの契約は転貸率 6.5% で換算した保証金 {c} で判定します。',
      chkNote: '基準日 2026-12-17。HUG は 2026-10-30 申込分から全額のみ保証し、実際の加入と保証料は機関の審査で確定します。',
      priceLabelMarket: '住宅価格 · 市価（万ウォン）',
      priceLabelOfficial: '公示価格（万ウォン）'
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
  function amount(id) { var v = num(id); return v > 0 ? v : 0; }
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
  function fmt(s, o) {
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return o[k] === undefined ? m : o[k];
    });
  }
  function rateText(r) { return (Math.round(r * 1000) / 1000).toFixed(3).replace(/0$/, '') + '%'; }
  function pct1(r) { return (Math.round(r * 1000) / 10).toFixed(1); }
  function pct0(r) { return (Math.round(r * 1000) / 10).toString(); }

  function setKpi(id, text, sub) {
    var b = $(id); if (b) b.textContent = text;
    var s = $(id + '-sub'); if (s) s.innerHTML = sub || '';
  }
  function setReq(id, state, text, desc) {
    var el = $(id); if (!el) return;
    el.className = 'cd-req' + (state ? ' is-' + state : '');
    var v = el.querySelector('.v'); if (v) v.textContent = text;
    var d = el.querySelector('.d'); if (d) d.innerHTML = desc || '';
  }

  /* ---------- 계산 ---------- */
  function run() {
    var region = val('jg-region') || 'metro';
    var type = val('jg-type') || 'apt';
    var mode = val('jg-pricemode') || 'market';
    var priceInput = amount('jg-price') * 10000;
    var depBase = amount('jg-deposit') * 10000;
    var rent = amount('jg-rent') * 10000;
    var senior = amount('jg-senior') * 10000;
    var days = intv('jg-days', 730);
    var nohouse = $('jg-nohouse') ? $('jg-nohouse').checked : true;
    var econtract = $('jg-econtract') ? $('jg-econtract').checked : false;
    var hfloan = $('jg-hfloan') ? $('jg-hfloan').checked : false;
    var social = Math.max(0, Math.min(100, parseFloat(val('jg-discount') || '0') || 0)) / 100;

    var isApt = (type === 'apt');
    var isDagagu = (type === 'house');
    var limit = LIMIT[region] || LIMIT.metro;

    var priceLabel = $('jg-price-label');
    if (priceLabel) priceLabel.textContent = mode === 'official' ? L.priceLabelOfficial : L.priceLabelMarket;

    /* 주택가격: HUG·HF는 공시가×140%, SGI는 공시가×130% */
    var hugPrice = mode === 'official' ? Math.round(priceInput * 1.4) : priceInput;
    var sgiPrice = mode === 'official' ? Math.round(priceInput * 1.3) : priceInput;

    /* 보증부 월세 환산 */
    var dep = depBase;
    var conv = rent > 0 ? depBase + rent * 12 / CONV_RATE : 0;
    if (rent > 0) dep = conv;
    var convPanel = $('jg-conv');
    if (convPanel) {
      convPanel.hidden = !(rent > 0);
      var ca = $('jg-conv-amt');
      if (ca) ca.textContent = won(Math.round(conv));
    }

    var valid = hugPrice > 0 && dep > 0;
    if (!valid) {
      ['jg-k-hug', 'jg-k-hf', 'jg-k-sgi', 'jg-k-limit'].forEach(function (id) { setKpi(id, L.dash, ''); });
      var vm0 = $('jg-verdict-msg'); if (vm0) vm0.textContent = L.chkNote;
      return;
    }

    var hv = hugPrice * HUG_LTV;          /* 주택가액 (HUG·HF) */
    var debtRatio = (senior + dep) / hv;
    var ltv = (senior + dep) / hugPrice;   /* HF·SGI LTV */
    var ltvSgi = (senior + dep) / sgiPrice;

    /* HUG */
    var depTier = dep <= 100000000 ? 0 : (dep <= 200000000 ? 1 : (dep <= 500000000 ? 2 : 3));
    var debtTier = debtRatio <= 0.70 ? 0 : (debtRatio <= 0.80 ? 1 : 2);
    var hugRate = HUG_TABLE[isApt ? 'apt' : 'etc'][depTier][debtTier];
    var hugLimit = Math.max(0, hv - senior);
    var hugReasons = [];
    if (dep + senior > hv) hugReasons.push(fmt(L.r90, { s: won(dep + senior), h: won(hv) }));
    var seniorCap = hv * (isDagagu ? 0.80 : 0.60);
    if (senior > seniorCap) hugReasons.push(fmt(L.rSenior, { s: won(senior), c: won(seniorCap) }));
    if (dep > limit) hugReasons.push(fmt(L.rCap, { d: won(dep), c: won(limit) }));
    var hugOk = hugReasons.length === 0;

    var hugBase = dep * (hugRate / 100) * days / 365;
    var hugAppliedSocial = nohouse ? social : 0;
    var hugEcon = (nohouse && econtract) ? 0.03 : 0;
    var hugAdd = senior > hv * 0.5 ? 0.10 : 0;
    var hugFinal = hugBase * (1 - hugAppliedSocial) * (1 - hugEcon) * (1 + hugAdd);

    /* HF */
    var hfRate = null;
    for (var i = 0; i < HF_RATES.length; i++) {
      if (ltv <= HF_RATES[i][0] + 1e-12) { hfRate = HF_RATES[i][1]; break; }
    }
    if (hfRate === null) hfRate = HF_RATES[HF_RATES.length - 1][1];
    var hfReasons = [];
    if (!hfloan) hfReasons.push(L.off);
    if (hugPrice > HF_PRICE_CAP) hfReasons.push(fmt(L.rHfPrice, { p: won(hugPrice) }));
    if (ltv > 0.90 + 1e-12) hfReasons.push(fmt(L.r90, { s: won(dep + senior), h: won(hv) }));
    if (senior > seniorCap) hfReasons.push(fmt(L.rSenior, { s: won(senior), c: won(seniorCap) }));
    if (dep > limit) hfReasons.push(fmt(L.rCap, { d: won(dep), c: won(limit) }));
    var hfOk = hfReasons.length === 0;
    var hfFinal = dep * (hfRate / 100) * days / 365;

    /* SGI */
    var sgiBaseRate = SGI_BASE[isApt ? 'apt' : 'etc'];
    var sgiAdj = 0;
    for (var j = 0; j < SGI_ADJ.length; j++) {
      if (ltvSgi <= SGI_ADJ[j][0] + 1e-12) { sgiAdj = SGI_ADJ[j][1]; break; }
    }
    var sgiRate = sgiBaseRate * (1 + sgiAdj);
    var sgiReasons = [];
    if (!isApt && dep > SGI_ETC_CAP) sgiReasons.push(fmt(L.rSgi10, { d: won(dep) }));
    if (ltvSgi > 1.0 + 1e-12) sgiReasons.push(fmt(L.rSgi100, { s: won(dep + senior), h: won(sgiPrice) }));
    else if (ltvSgi > 0.90 + 1e-12) sgiReasons.push(fmt(L.rSgiLtv, { l: pct1(ltvSgi) }));
    var sgiOk = sgiReasons.length === 0;
    var sgiFinal = dep * (sgiRate / 100) * days / 365;

    /* ---------- KPI ---------- */
    setKpi('jg-k-hug', hugOk ? won(Math.round(hugFinal)) : L.fail,
      hugOk ? fmt(L.subHug, { r: rateText(hugRate), d: pct1(debtRatio) }) : fmt(L.subFail, {}));
    if (hfloan) {
      setKpi('jg-k-hf', hfOk ? won(Math.round(hfFinal)) : L.fail,
        hfOk ? fmt(L.subLtv, { r: rateText(hfRate), l: pct1(ltv) }) : fmt(L.subFail, {}));
    } else {
      setKpi('jg-k-hf', L.off, fmt(L.subHfOff, {}));
    }
    setKpi('jg-k-sgi', sgiOk ? won(Math.round(sgiFinal)) : L.fail,
      sgiOk ? fmt(L.subLtv, { r: rateText(sgiRate), l: pct1(ltvSgi) }) : fmt(L.subFail, {}));
    setKpi('jg-k-limit', won(Math.round(hugLimit)),
      fmt(L.limitSub, { d: won(dep), c: won(limit) }));

    /* ---------- 요건 카드 ---------- */
    var reg90 = dep + senior <= hv + 1;
    setReq('jg-req-90', reg90 ? 'pass' : 'fail', reg90 ? L.reqPass : L.reqOver,
      fmt(L.d90, { s: won(dep + senior), h: won(hv) }));
    var regSenior = senior <= seniorCap + 1;
    setReq('jg-req-senior', regSenior ? 'pass' : 'fail', regSenior ? L.reqPass : L.reqOver,
      fmt(L.dSenior, { s: won(senior), c: won(seniorCap) }));
    var regCap = dep <= limit + 1;
    setReq('jg-req-cap', regCap ? 'pass' : 'fail', regCap ? L.reqPass : L.reqOver,
      fmt(L.dCap, { d: won(dep), c: won(limit) }));
    if (mode === 'official') {
      var cap126 = priceInput * 1.4 * 0.9;
      var ok126 = dep + senior <= cap126 + 1;
      setReq('jg-req-126', ok126 ? 'pass' : 'fail', ok126 ? L.reqPass : L.reqOver,
        fmt(L.d126, { o: won(priceInput), c: won(cap126) }));
    } else {
      setReq('jg-req-126', '', L.reqNa, L.d126Na);
    }

    /* ---------- 판정 문구 ---------- */
    var aimed;
    if (hugOk) {
      aimed = fmt(L.vHugPass, { d: pct1(debtRatio), r: rateText(hugRate), days: days, fee: won(Math.round(hugFinal)) });
    } else {
      aimed = fmt(L.vHugFail, { reasons: hugReasons.join(L.sep) });
    }
    if (hfloan) {
      aimed += ' ' + (hfOk
        ? fmt(L.vHfPass, { l: pct1(ltv), r: rateText(hfRate), fee: won(Math.round(hfFinal)) })
        : fmt(L.vHfFail, { reasons: hfReasons.join(L.sep) }));
    } else {
      aimed += ' ' + fmt(L.vHfOff, { l: pct1(ltv), r: rateText(hfRate), fee: won(Math.round(hfFinal)) });
    }
    aimed += ' ' + (sgiOk
      ? fmt(L.vSgiPass, { l: pct1(ltvSgi), b: comma(sgiBaseRate, 3), adj: (sgiAdj === 0 ? '0%' : (sgiAdj > 0 ? '+' : '') + Math.round(sgiAdj * 100) + '%'), r: rateText(sgiRate), fee: won(Math.round(sgiFinal)) })
      : fmt(L.vSgiFail, { reasons: sgiReasons.join(L.sep) }));
    var vm = $('jg-verdict-msg');
    if (vm) vm.innerHTML = aimed;
    var vd = $('jg-verdict');
    if (vd) vd.className = 'vw-verdict' + (hugOk ? ' is-pass' : ' is-fail');

    /* ---------- 비교 표 ---------- */
    var discBadge = (hugAppliedSocial > 0 || hugEcon > 0)
      ? [hugAppliedSocial > 0 ? fmt(L.discountText, { v: Math.round(hugAppliedSocial * 100) }) : '',
         hugEcon > 0 ? fmt(L.discountText, { v: Math.round(hugEcon * 100) }) : ''].filter(Boolean).join(' · ')
      : L.none;
    var rows = [
      [L.rowPrice, won(hugPrice), won(hugPrice), won(sgiPrice)],
      [L.rowLimit, won(Math.round(hugLimit)), won(Math.round(hugLimit)), '≤ ' + won(sgiPrice)],
      [L.rowDebt, '부채비율 ' + pct1(debtRatio) + '%', 'LTV ' + pct1(ltv) + '%', 'LTV ' + pct1(ltvSgi) + '%'],
      [L.rowRate, rateText(hugRate), rateText(hfRate), rateText(sgiRate) + (sgiAdj ? ' (' + comma(sgiBaseRate, 3) + '% ' + (sgiAdj > 0 ? '+' : '−') + Math.round(Math.abs(sgiAdj) * 100) + '%)' : '')],
      [fmt(L.rowBase, { days: days }), won(Math.round(hugBase)), won(Math.round(hfFinal)), won(Math.round(sgiFinal))],
      [L.rowDisc, discBadge + (hugAdd > 0 ? ' · ' + L.addText : ''), L.none, L.none],
      [L.rowFinal, '<b>' + (hugOk ? won(Math.round(hugFinal)) : L.fail) + '</b>',
        '<b>' + (hfloan ? (hfOk ? won(Math.round(hfFinal)) : L.fail) : L.off) + '</b>',
        '<b>' + (sgiOk ? won(Math.round(sgiFinal)) : L.fail) + '</b>'],
      [L.rowVerdict,
        hugOk ? L.pass : L.fail,
        hfloan ? (hfOk ? L.pass : L.fail) : L.off,
        sgiOk ? L.pass : L.fail]
    ];
    var tb = $('jg-break');
    if (tb) {
      tb.innerHTML = rows.map(function (r) {
        return '<tr><td>' + r[0] + '</td><td class="num">' + r[1] + '</td><td class="num">' + r[2] + '</td><td class="num">' + r[3] + '</td></tr>';
      }).join('');
    }

    /* ---------- 체크리스트 ---------- */
    var checks = [];
    checks.push([hugOk ? 'is-ok' : 'is-no', hugOk
      ? fmt(L.chkHugOk, { d: pct1(debtRatio), r: rateText(hugRate), days: days, fee: won(Math.round(hugFinal)) })
      : fmt(L.chkHugNo, { reasons: hugReasons.join(L.sep) })]);
    checks.push([hfloan ? (hfOk ? 'is-ok' : 'is-no') : 'is-note', hfloan
      ? (hfOk ? fmt(L.chkHfOk, { l: pct1(ltv), r: rateText(hfRate), days: days, fee: won(Math.round(hfFinal)) })
              : fmt(L.chkHfNo, { reasons: hfReasons.join(L.sep) }))
      : fmt(L.chkHfOff, { l: pct1(ltv), r: rateText(hfRate), days: days, fee: won(Math.round(hfFinal)) })]);
    checks.push([sgiOk ? 'is-ok' : 'is-no', sgiOk
      ? fmt(L.chkSgiOk, { l: pct1(ltvSgi), b: comma(sgiBaseRate, 3), adj: (sgiAdj === 0 ? '0%' : (sgiAdj > 0 ? '+' : '') + Math.round(sgiAdj * 100) + '%'), r: rateText(sgiRate), days: days, fee: won(Math.round(sgiFinal)) })
      : fmt(L.chkSgiNo, { reasons: sgiReasons.join(L.sep) })]);
    if (!nohouse) checks.push(['is-note', L.chkDiscNa]);
    else checks.push(['', fmt(L.chkDisc, { d: (social > 0 ? Math.round(social * 100) + '%' + (hugEcon ? ' + ' + Math.round(hugEcon * 100) + '%' : '') : (hugEcon ? Math.round(hugEcon * 100) + '%' : '0%')) })]);
    checks.push([hugAdd > 0 ? 'is-note' : '', hugAdd > 0 ? L.chkAddOn : L.chkAddOff]);
    if (rent > 0) checks.push(['is-note', fmt(L.chkConv, { c: won(Math.round(conv)) })]);
    checks.push(['', L.chkNote]);

    var ul = $('jg-checks');
    if (ul) {
      ul.innerHTML = checks.map(function (c) {
        var mark = c[0] === 'is-no' ? '!' : (c[0] === 'is-ok' ? '✓' : '·');
        return '<li class="' + c[0] + '"><span class="m">' + mark + '</span><span>' + c[1] + '</span></li>';
      }).join('');
    }
  }

  /* ---------- 연결 ---------- */
  var IDS = ['jg-region', 'jg-type', 'jg-pricemode', 'jg-price', 'jg-deposit', 'jg-rent',
    'jg-senior', 'jg-days', 'jg-nohouse', 'jg-econtract', 'jg-hfloan', 'jg-discount'];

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

  /* 테스트용(노드·quickjs에서 로직 검증) */
  window.__JG_CALC__ = function (o) {
    o = o || {};
    var isApt = o.type === 'apt';
    var isDagagu = o.type === 'house';
    var limit = o.region === 'nonmetro' ? LIMIT.nonmetro : LIMIT.metro;
    var price = o.price || 0;
    var hugPrice = o.mode === 'official' ? Math.round(price * 1.4) : price;
    var sgiPrice = o.mode === 'official' ? Math.round(price * 1.3) : price;
    var dep = o.deposit || 0;
    if (o.rent) dep = dep + o.rent * 12 / CONV_RATE;
    var senior = o.senior || 0;
    var days = o.days || 730;
    var hv = hugPrice * HUG_LTV;
    var debtRatio = (senior + dep) / hv;
    var ltv = (senior + dep) / hugPrice;
    var ltvSgi = (senior + dep) / sgiPrice;
    var depTier = dep <= 100000000 ? 0 : (dep <= 200000000 ? 1 : (dep <= 500000000 ? 2 : 3));
    var debtTier = debtRatio <= 0.70 ? 0 : (debtRatio <= 0.80 ? 1 : 2);
    var hugRate = HUG_TABLE[isApt ? 'apt' : 'etc'][depTier][debtTier];
    var seniorCap = hv * (isDagagu ? 0.80 : 0.60);
    var hugOk = !(dep + senior > hv + 1 || senior > seniorCap + 1 || dep > limit + 1);
    var hugBase = dep * (hugRate / 100) * days / 365;
    var social = (o.nohouse === false) ? 0 : (o.social || 0);
    var econ = ((o.nohouse === false) ? 0 : (o.econtract ? 0.03 : 0));
    var add = senior > hv * 0.5 ? 0.10 : 0;
    var hugFinal = hugBase * (1 - social) * (1 - econ) * (1 + add);
    var hfRate = HF_RATES[HF_RATES.length - 1][1];
    for (var i = 0; i < HF_RATES.length; i++) if (ltv <= HF_RATES[i][0] + 1e-12) { hfRate = HF_RATES[i][1]; break; }
    var hfOk = !!o.hfloan && hugPrice <= HF_PRICE_CAP && ltv <= 0.90 + 1e-12 && senior <= seniorCap + 1 && dep <= limit + 1;
    var hfFinal = dep * (hfRate / 100) * days / 365;
    var sgiBase = SGI_BASE[isApt ? 'apt' : 'etc'];
    var sgiAdj = 0;
    for (var j = 0; j < SGI_ADJ.length; j++) if (ltvSgi <= SGI_ADJ[j][0] + 1e-12) { sgiAdj = SGI_ADJ[j][1]; break; }
    var sgiRate = sgiBase * (1 + sgiAdj);
    var sgiOk = (isApt || dep <= SGI_ETC_CAP) && ltvSgi <= 0.90 + 1e-12;
    var sgiFinal = dep * (sgiRate / 100) * days / 365;
    return {
      hugPrice: hugPrice, sgiPrice: sgiPrice, dep: dep, debtRatio: debtRatio, ltv: ltv, ltvSgi: ltvSgi,
      hugRate: hugRate, hugOk: hugOk, hugBase: hugBase, hugFinal: hugFinal,
      hfRate: hfRate, hfOk: hfOk, hfFinal: hfFinal,
      sgiRate: sgiRate, sgiAdj: sgiAdj, sgiOk: sgiOk, sgiFinal: sgiFinal,
      hugLimit: Math.max(0, hv - senior)
    };
  };
})();
