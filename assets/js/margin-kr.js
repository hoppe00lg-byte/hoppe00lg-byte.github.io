/* =========================================================
   INSIGHT BRIEF — 국내 쇼핑몰 마진·ROAS 손익분기 계산기
   · 입력: 판매가·매입원가·택배/포장·반품률·마켓 수수료·부가세·소득세·광고비
   · 출력: 개당 순이익·순마진율, 손익분기 ROAS, 목표 마진 판매가 역산,
           마켓 6종 순이익 비교
   · 모든 계산은 브라우저 안에서만. 서버로 아무것도 보내지 않습니다.
   · 화면 문구는 페이지 언어(html lang)에 맞춰 이 파일 안에서 고릅니다.
     (/en/ /zh/ /ja/ 페이지에서도 같은 계산기가 그 언어로 동작하도록)
   ========================================================= */
(function () {
  'use strict';

  var CODE = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2);
  if (!/^(ko|en|zh|ja)$/.test(CODE)) CODE = 'ko';

  var T = {
    ko: {
      locale: 'ko-KR', won: '원', cur: '₩', dash: '—',
      sales: '판매가', gross: '반품 반영 매출', cost: '매입 원가', ship: '택배·포장',
      fee: '마켓 수수료', ad: '광고비', vat: '부가세', inc: '종합소득세', net: '순이익', loss: '반품·CS 손실',
      colItem: '항목', colAmt: '금액', colShare: '비중',
      costLabel: '판매가에서 비용이 차지하는 비중',
      costNote: '비용 합계 {c} · 판매가의 {p}%',
      marginSub: '반품 반영 매출 대비 {m}',
      breakLead: '손익분기 ROAS는 {b}입니다. 광고 지출은 건당 {cap}까지 괜찮고, 이보다 낮은 ROAS는 쓸수록 적자입니다.',
      vOk: '지금 조건이면 한 건당 {n}이 남습니다. 광고비가 건당 {cap}을 넘으면 적자로 바뀝니다.',
      vNoAd: '광고를 쓰지 않는 조건에서 한 건당 {n}이 남습니다. 광고를 붙인다면 건당 {cap}까지는 손해가 아닙니다.',
      vLowRoas: '지금 ROAS {r}%는 손익분기 {b}%보다 낮습니다. 한 건마다 {n}씩 손해입니다. 광고비를 {cap} 아래로 줄이거나 판매가를 올리세요.',
      vStruct: '광고비를 0으로 둬도 한 건에 {n}이 모자랍니다. 원가·수수료·반품률을 먼저 손보세요.',
      broasNone: '달성 불가',
      broasSub: '건당 광고비 상한 {cap}',
      nowRoas: '—',
      nowRoasSub: '건당 광고비 {a}',
      goalUnreach: '달성 불가',
      goalSub: '현재 {p} 대비 {d}',
      goalNoteUp: '지금 판매가보다 {d} 올려야 목표 {t}%에 닿습니다. 수수료·부가세·광고비가 함께 오르는 것을 반영한 값입니다.',
      goalNoteDown: '이미 목표 {t}%를 넘습니다. {p}까지 내려도 목표를 지킬 수 있습니다.',
      goalNoteNow: '지금 판매가가 목표 {t}%와 거의 같습니다.',
      goalNoteFail: '수수료·부가세·광고비가 판매가를 거의 다 먹어 목표 {t}%에 닿지 않습니다. 광고비를 줄이거나 원가를 낮춰야 합니다.',
      goalNoteZero: '판매가를 아무리 올려도 목표에 닿지 않습니다. 고정비나 수수료 구조를 먼저 바꿔야 합니다.',
      win: '흑자', lose: '적자', even: '손익분기',
      thRoas: 'ROAS', thAd: '건당 광고비', thNet: '개당 순이익', thMargin: '순마진율', thJudge: '판정',
      diamond: '이 ROAS가 손익분기입니다.',
      cmpCurrent: '지금 조건', cmpBest: '최고',
      cmpSub: '{rate}',
      per1k: '1,000건 팔면 {v}',
      presets: {
        smart_basic: '스마트스토어 일반 유입·영세 등급입니다. 판매수수료 3%(VAT 포함) + 주문관리 1.947% = 4.95%. 2025년 6월 2일 개편으로 예전 네이버쇼핑 유입수수료 2%는 폐지됐습니다.',
        smart_mkt: '판매자 마케팅 링크·네이버 광고로 들어온 주문 기준입니다. 판매수수료 1%(VAT 포함) + 주문관리 1.947% = 2.95%.',
        smart_mid: '중소1 등급(연 매출 3억~5억) 기준입니다. 판매수수료 3% + 주문관리 2.563% = 5.56%.',
        coupang: '쿠팡 판매자배송·생활용품(10.8%)에 VAT를 더한 11.88%입니다. 카테고리에 따라 4.4~11.99%까지 갈립니다. 배송비를 뺀 월 매출이 100만 원을 넘으면 서비스 이용료 55,000원이 월 1회 따로 붙습니다.',
        rocket: '판매수수료 11.88% + 입출고·배송비 1,950원(극소형 프로모션 기준)입니다. 택배비를 셀러가 내지 않도록 아래 체크를 자동으로 껐습니다. 보관비와 반품 회수비는 따로 붙습니다.',
        st11: '11번가 대표 카테고리 13.2%(VAT 포함 기준)입니다. 선결제 배송비 3.3%와 외부 유입 제휴수수료 2%는 이 값에 들어 있지 않습니다.',
        gmarket: '지마켓·옥션 대분류 13%입니다(요율표에 VAT 표기가 없습니다). 선결제 배송비에는 3.3%가 따로 붙습니다.',
        custom: '수수료율과 건당 정액을 직접 넣으세요. 내 정산서에 찍힌 실제 수수료율이 가장 정확합니다.'
      },
      names: ['스마트스토어 일반·영세', '스마트스토어 마케팅·영세', '스마트스토어 일반·중소1', '쿠팡 판매자배송', '쿠팡 로켓그로스', '11번가', '지마켓·옥션']
    },
    en: {
      locale: 'en-US', won: ' KRW', cur: '₩', dash: '—',
      sales: 'Listing price', gross: 'Revenue after returns', cost: 'Purchase cost', ship: 'Courier & packing',
      fee: 'Marketplace fee', ad: 'Ad spend', vat: 'VAT', inc: 'Income tax', net: 'Net profit', loss: 'Return & CS loss',
      colItem: 'Item', colAmt: 'Amount', colShare: 'Share',
      costLabel: 'Share of the listing price taken by costs',
      costNote: 'Total costs {c} · {p}% of the price',
      marginSub: '{m} of revenue after returns',
      breakLead: 'The break-even ROAS is {b}. You can spend up to {cap} per unit on ads; anything below that ROAS loses money as you scale.',
      vOk: 'You keep {n} per unit at these settings. Above {cap} of ad spend per unit it turns into a loss.',
      vNoAd: 'With no ad spend you keep {n} per unit. If you do advertise, up to {cap} per unit is still profitable.',
      vLowRoas: 'Your ROAS of {r}% is below the break-even {b}%. Every unit loses {n}. Cut ad spend below {cap} or raise the price.',
      vStruct: 'Even with zero ad spend you are {n} short per unit. Fix cost, fees or the return rate first.',
      broasNone: 'Not reachable',
      broasSub: 'Ad cap per unit {cap}',
      nowRoas: '—',
      nowRoasSub: 'Ad spend per unit {a}',
      goalUnreach: 'Not reachable',
      goalSub: 'vs {p} now · {d}',
      goalNoteUp: 'Raise the price by {d} to reach a {t}% margin. Fees, VAT and ad spend rise with the price, so this is not a straight markup.',
      goalNoteDown: 'You are already above a {t}% margin. You could go down to {p} and still hold it.',
      goalNoteNow: 'The current price gives roughly a {t}% margin.',
      goalNoteFail: 'Fees, VAT and ad spend take nearly the whole price, so a {t}% margin is out of reach. Cut ad spend or lower the cost.',
      goalNoteZero: 'No price reaches that margin. Change the fixed costs or the fee structure first.',
      win: 'Profit', lose: 'Loss', even: 'Break-even',
      thRoas: 'ROAS', thAd: 'Ad per unit', thNet: 'Net profit', thMargin: 'Net margin', thJudge: 'Result',
      diamond: 'This ROAS is the break-even point.',
      cmpCurrent: 'Your settings', cmpBest: 'Best',
      cmpSub: '{rate}',
      per1k: '1,000 units → {v}',
      presets: {
        smart_basic: 'Smart Store, ordinary traffic, smallest-revenue grade: 3% sales fee (VAT included) + 1.947% order management = 4.95%. The old 2% Naver Shopping traffic fee ended on 2 June 2025.',
        smart_mkt: 'Orders arriving through your own marketing link or Naver ads: 1% sales fee (VAT included) + 1.947% order management = 2.95%.',
        smart_mid: 'Grade 2 (annual revenue 300–500 million KRW): 3% sales fee + 2.563% order management = 5.56%.',
        coupang: 'Coupang seller-fulfilled household goods: 10.8% plus VAT = 11.88%. Categories run from 4.4% to 11.99%. Above 1 million KRW of monthly sales excluding shipping, a 55,000 KRW service fee is billed once a month.',
        rocket: 'Rocket Growth: 11.88% sales fee + 1,950 KRW inbound and delivery (smallest-size promotional rate). The courier checkbox was switched off because Coupang ships it. Storage and return pickup fees are extra.',
        st11: '11st representative category: 13.2% (VAT included). Prepaid-shipping 3.3% and the 2% external-traffic fee are not in this figure.',
        gmarket: 'Gmarket and Auction: 13% for most top-level categories (the rate card does not state VAT). Prepaid shipping carries a separate 3.3%.',
        custom: 'Enter your own fee rate and flat fee. The rate printed on your settlement statement is the most accurate.'
      },
      names: ['Smart Store ordinary · low grade', 'Smart Store marketing · low grade', 'Smart Store ordinary · grade 2', 'Coupang seller-fulfilled', 'Coupang Rocket Growth', '11st', 'Gmarket · Auction']
    },
    zh: {
      locale: 'zh-CN', won: '韩元', cur: '₩', dash: '—',
      sales: '售价', gross: '扣除退货后销售额', cost: '进货成本', ship: '快递与包装',
      fee: '平台佣金', ad: '广告费', vat: '增值税', inc: '所得税', net: '净利润', loss: '退货·客服损失',
      colItem: '项目', colAmt: '金额', colShare: '占比',
      costLabel: '成本占售价的比重',
      costNote: '成本合计 {c} · 占售价 {p}%',
      marginSub: '占退货后销售额 {m}',
      breakLead: '保本 ROAS 为 {b}。单件广告费在 {cap} 以内可以承受，低于该 ROAS 越投越亏。',
      vOk: '按当前条件每件可留 {n}。单件广告费超过 {cap} 就会转为亏损。',
      vNoAd: '不投广告时每件可留 {n}。若要投广告，单件 {cap} 以内仍不亏。',
      vLowRoas: '当前 ROAS {r}% 低于保本点 {b}%，每件亏 {n}。请把单件广告费降到 {cap} 以下，或提高售价。',
      vStruct: '即使广告费为 0，每件仍差 {n}。先调整成本、佣金或退货率。',
      broasNone: '无法达到',
      broasSub: '单件广告费上限 {cap}',
      nowRoas: '—',
      nowRoasSub: '单件广告费 {a}',
      goalUnreach: '无法达到',
      goalSub: '较当前 {p} · {d}',
      goalNoteUp: '售价比现在高 {d} 才能达到 {t}% 的目标利润率。佣金、增值税与广告费会随售价上升，并非简单加价。',
      goalNoteDown: '目前已经超过 {t}% 的目标利润率，降到 {p} 仍可守住目标。',
      goalNoteNow: '当前售价对应的利润率大致就是 {t}%。',
      goalNoteFail: '佣金、增值税和广告费几乎吃掉全部售价，{t}% 的目标无法达到。请减少广告费或降低成本。',
      goalNoteZero: '无论售价多高都达不到该目标，需先改变固定成本或佣金结构。',
      win: '盈利', lose: '亏损', even: '持平',
      thRoas: 'ROAS', thAd: '单件广告费', thNet: '单件净利润', thMargin: '净利润率', thJudge: '判定',
      diamond: '这个 ROAS 就是保本点。',
      cmpCurrent: '当前条件', cmpBest: '最高',
      cmpSub: '{rate}',
      per1k: '卖 1,000 件 → {v}',
      presets: {
        smart_basic: 'Naver 智能商店普通流量、最低营收等级：销售佣金 3%（含税）+ 订单管理 1.947% = 4.95%。2025 年 6 月 2 日改版后，原有的 2% 引流佣金已取消。',
        smart_mkt: '通过卖家营销链接或 Naver 广告进入的订单：销售佣金 1%（含税）+ 订单管理 1.947% = 2.95%。',
        smart_mid: '中型 1 等级（年营收 3 亿~5 亿韩元）：销售佣金 3% + 订单管理 2.563% = 5.56%。',
        coupang: 'Coupang 卖家配送、生活用品：10.8% 加增值税 = 11.88%。各品类在 4.4%~11.99% 之间。除运费外月销售额超过 100 万韩元时，每月另收 55,000 韩元服务费。',
        rocket: '火箭增长：11.88% 佣金 + 1,950 韩元入出库与配送费（最小尺寸促销价）。由 Coupang 配送，故已自动取消快递费勾选。仓储费和退货回收费另计。',
        st11: '11st 代表品类 13.2%（含税）。预付运费 3.3% 与外部引流 2% 不含在此数值内。',
        gmarket: 'Gmarket·Auction 大部分一级品类 13%（费率表未标注是否含税）。预付运费另收 3.3%。',
        custom: '直接输入佣金率和单件固定费用。结算单上的实际费率为准。'
      },
      names: ['智能商店 普通·最低等级', '智能商店 营销·最低等级', '智能商店 普通·中型1', 'Coupang 卖家配送', 'Coupang 火箭增长', '11st', 'Gmarket·Auction']
    },
    ja: {
      locale: 'ja-JP', won: 'ウォン', cur: '₩', dash: '—',
      sales: '販売価格', gross: '返品控除後の売上', cost: '仕入原価', ship: '送料・梱包',
      fee: 'モール手数料', ad: '広告費', vat: '付加価値税', inc: '所得税', net: '純利益', loss: '返品・CS損失',
      colItem: '項目', colAmt: '金額', colShare: '比率',
      costLabel: '販売価格に占める費用の割合',
      costNote: '費用合計 {c} · 販売価格の {p}%',
      marginSub: '返品控除後の売上比 {m}',
      breakLead: '損益分岐ROASは {b} です。1個あたり広告費は {cap} まで許容でき、これより低いROASは出すほど赤字になります。',
      vOk: 'この条件なら1個あたり {n} 残ります。1個あたりの広告費が {cap} を超えると赤字です。',
      vNoAd: '広告なしなら1個あたり {n} 残ります。広告を出すなら1個 {cap} までは赤字になりません。',
      vLowRoas: '現在のROAS {r}% は損益分岐 {b}% を下回ります。1個ごとに {n} の赤字です。広告費を {cap} 以下に抑えるか、販売価格を上げてください。',
      vStruct: '広告費を0にしても1個あたり {n} 足りません。原価・手数料・返品率を先に見直してください。',
      broasNone: '達成不可',
      broasSub: '1個あたり広告費の上限 {cap}',
      nowRoas: '—',
      nowRoasSub: '1個あたり広告費 {a}',
      goalUnreach: '達成不可',
      goalSub: '現在 {p} に対して {d}',
      goalNoteUp: '現在より {d} 上げると目標 {t}% に届きます。手数料・付加価値税・広告費も一緒に上がることを反映した金額です。',
      goalNoteDown: 'すでに目標 {t}% を超えています。{p} まで下げても目標は守れます。',
      goalNoteNow: '現在の販売価格でほぼ目標 {t}% です。',
      goalNoteFail: '手数料・付加価値税・広告費が販売価格のほとんどを占め、目標 {t}% には届きません。広告費を削るか原価を下げてください。',
      goalNoteZero: '価格をいくら上げても目標に届きません。固定費か手数料の構造を先に変えてください。',
      win: '黒字', lose: '赤字', even: '損益分岐',
      thRoas: 'ROAS', thAd: '1個あたり広告費', thNet: '1個あたり純利益', thMargin: '純利益率', thJudge: '判定',
      diamond: 'このROASが損益分岐点です。',
      cmpCurrent: '現在の条件', cmpBest: '最高',
      cmpSub: '{rate}',
      per1k: '1,000個なら {v}',
      presets: {
        smart_basic: 'スマートストアの通常流入・最小売上区分：販売手数料3%（税込）+ 注文管理1.947% = 4.95%。2025年6月2日の改定で旧2%の流入手数料は廃止されました。',
        smart_mkt: '販売者マーケティングリンクやNAVER広告からの注文：販売手数料1%（税込）+ 注文管理1.947% = 2.95%。',
        smart_mid: '中小1区分（年商3億〜5億ウォン）：販売手数料3% + 注文管理2.563% = 5.56%。',
        coupang: 'Coupangの販売者配送・生活用品：10.8%に付加価値税を加えた11.88%。カテゴリにより4.4〜11.99%。送料を除く月商が100万ウォンを超えると月55,000ウォンのサービス利用料が別途かかります。',
        rocket: 'ロケットグロース：販売手数料11.88% + 入出庫・配送費1,950ウォン（最小サイズのプロモーション価格）。Coupangが配送するため送料のチェックを自動で外しました。保管料と返品回収費は別途です。',
        st11: '11stの代表カテゴリ13.2%（税込基準）。前払い送料3.3%と外部流入2%は含みません。',
        gmarket: 'Gmarket・Auctionの大部分の大分類13%（料率表に税の表示なし）。前払い送料には別途3.3%がかかります。',
        custom: '手数料率と1個あたり固定費を直接入力してください。精算書の実手数料率が最も正確です。'
      },
      names: ['スマートストア 通常・最小区分', 'スマートストア マーケティング・最小区分', 'スマートストア 通常・中小1', 'Coupang 販売者配送', 'Coupang ロケットグロース', '11st', 'Gmarket・Auction']
    }
  };

  var t = T[CODE] || T.ko;

  /* ---------------- 마켓 프리셋 ---------------- */
  var PRESETS = {
    smart_basic: { fee: 4.95, flat: 0, ship: true },
    smart_mkt: { fee: 2.95, flat: 0, ship: true },
    smart_mid: { fee: 5.56, flat: 0, ship: true },
    coupang: { fee: 11.88, flat: 0, ship: true },
    rocket: { fee: 11.88, flat: 1950, ship: false },
    st11: { fee: 13.2, flat: 0, ship: true },
    gmarket: { fee: 13.0, flat: 0, ship: true }
  };
  var CMP_KEYS = ['smart_basic', 'smart_mkt', 'smart_mid', 'coupang', 'rocket', 'st11', 'gmarket'];

  var ADMODE = 'roas';

  /* ---------------- DOM ---------------- */
  function $(id) { return document.getElementById(id); }
  function num(id) {
    var el = $(id);
    var v = el ? parseFloat(el.value) : 0;
    return isFinite(v) ? v : 0;
  }

  function fmt(n, decimals) {
    if (!isFinite(n)) return t.dash;
    var neg = n < 0;
    var v = Math.abs(n);
    var s = decimals
      ? v.toLocaleString(t.locale, { minimumFractionDigits: decimals, maximumFractionDigits: decimals })
      : v.toLocaleString(t.locale, { maximumFractionDigits: 0 });
    if (CODE === 'ko') return (neg ? '-' : '') + s + t.won;
    return (neg ? '-' : '') + t.cur + s;
  }
  function fmtPct(n, d) {
    if (!isFinite(n)) return t.dash;
    var v = n.toFixed(d == null ? 1 : d);
    if (v === '-0.0' || v === '-0') v = '0';
    return v + '%';
  }

  function readInputs() {
    return {
      price: Math.max(0, num('mg-price')),
      cost: Math.max(0, num('mg-cost')),
      ship: Math.max(0, num('mg-ship')),
      shipOn: $('mg-shipon').checked,
      ret: Math.min(100, Math.max(0, num('mg-ret'))) / 100,
      fee: Math.max(0, num('mg-fee')) / 100,
      flat: Math.max(0, num('mg-flat')),
      npayOn: $('mg-npayon').checked,
      vatMode: $('mg-vat').value,
      incRate: Math.max(0, num('mg-inc')) / 100,
      roas: Math.max(0, num('mg-roas')),
      cpa: Math.max(0, num('mg-cpa'))
    };
  }

  function adFor(P, inp) {
    if (ADMODE === 'cpa') return inp.cpa;
    if (!inp.roas) return 0;
    return P / (inp.roas / 100);
  }

  /* ---------------- 계산 한 벌 ----------------
     gross  : 반품을 뺀 결제액(부가세 포함)
     cost   : 반품분은 재판매한다고 보고 판매분만
     ship   : 반품 회수 1회를 더한 보수적 값
     fee    : 매출 × 수수료율 + 건당 정액(반품 회수분 포함)
     adCost : 광고 플랫폼이 보고하는 결제 1건당 광고비(취소·반품분 포함)
     vat    : 일반과세자 = 세전이익 × 10/110 (매입세액 전액 공제 가정)
              간이과세자 = 공급대가 × 1.5% − 매입 × 0.5%
     inc    : (세전이익 − 부가세) × 소득세율, 이익이 없으면 0
  --------------------------------------------- */
  function calc(inp, o) {
    o = o || {};
    var P = (o.price != null) ? o.price : inp.price;
    var r = inp.ret;
    var feePct = (o.fee != null ? o.fee : inp.fee * 100) + (o.fee != null ? 0 : (inp.npayOn ? 1.947 : 0));
    var flat = (o.flat != null) ? o.flat : inp.flat;
    var shipOn = (o.shipOn != null) ? o.shipOn : inp.shipOn;
    var ad = (o.ad != null) ? o.ad : adFor(P, inp);

    var gross = P * (1 - r);
    var cost = inp.cost * (1 - r);
    var ship = (shipOn ? inp.ship : 0) * (1 + r);
    var fee = gross * (feePct / 100) + flat * (1 + r);
    var adCost = ad;   /* 광고비는 광고 플랫폼이 보고하는 결제 1건당 값 — 취소·반품분의 광고비는 그 ROAS 안에 이미 들어 있습니다 */
    var preTax = gross - cost - ship - fee - adCost;

    var vat = 0;
    if (inp.vatMode === 'general') vat = preTax * 10 / 110;
    else if (inp.vatMode === 'simple') vat = Math.max(0, gross * 0.015 - cost * 0.005);

    var taxable = preTax - vat;
    var inc = taxable > 0 ? taxable * inp.incRate : 0;
    var net = preTax - vat - inc;
    var loss = (P - inp.cost) * r;
    var totalCost = cost + loss + ship + fee + adCost + vat + inc;

    return {
      P: P, gross: gross, cost: cost, loss: loss, ship: ship, fee: fee, adCost: adCost,
      ad: ad, vat: vat, inc: inc, preTax: preTax, net: net, totalCost: totalCost,
      margin: P > 0 ? net / P * 100 : 0,
      marginOfSales: gross > 0 ? net / gross * 100 : 0,
      feePct: feePct, flat: flat, shipOn: shipOn, r: r
    };
  }

  /* 순이익이 0이 되는 건당 광고비(결제 1건 기준) */
  function breakEvenAd(inp, o) {
    var base = calc(inp, Object.assign({}, o, { ad: 0 }));
    if (base.net <= 0) return 0;
    var lo = 0, hi = Math.max(base.gross * 1.5, 1000);
    for (var i = 0; i < 60; i++) {
      var mid = (lo + hi) / 2;
      var r = calc(inp, Object.assign({}, o, { ad: mid })).net;
      if (r > 0) lo = mid; else hi = mid;
    }
    return lo;
  }

  /* 목표 마진을 만드는 판매가 (이분법) */
  function goalPrice(inp, targetPct) {
    var target = targetPct / 100;
    var lo = 1, hi = 1e9;
    if (marginAt(hi) < target) return { price: null, reached: false };
    for (var i = 0; i < 80; i++) {
      var mid = (lo + hi) / 2;
      if (marginAt(mid) >= target) hi = mid; else lo = mid;
    }
    return { price: hi, reached: true };
    function marginAt(p) { return calc(inp, { price: p }).margin / 100; }
  }

  /* ---------------- 그리기 ---------------- */
  function render() {
    var inp = readInputs();
    var P = inp.price;
    var r = calc(inp);

    /* KPI */
    var netEl = $('mg-net');
    netEl.textContent = fmt(r.net);
    $('mg-net-sub').textContent = t.per1k.replace('{v}', fmt(r.net * 1000));
    var kpiNet = $('mg-kpi-net');
    kpiNet.className = 'mg-kpi ' + (r.net > 0 ? 'is-plus' : (r.net < 0 ? 'is-minus' : ''));

    $('mg-margin').textContent = fmtPct(r.margin);
    $('mg-margin-sub').textContent = t.marginSub.replace('{m}', fmtPct(r.marginOfSales));
    $('mg-kpi-margin').className = 'mg-kpi ' + (r.margin < 0 ? 'is-minus' : '');

    $('mg-feesum').textContent = fmt(r.fee);
    $('mg-feesum-sub').textContent = fmtPct(r.feePct, 2).replace('%', '') + '%' + (r.flat ? ' + ' + fmt(r.flat) : '');

    var cap = breakEvenAd(inp);
    $('mg-adcap').textContent = cap > 0 ? fmt(cap) : fmt(0);
    $('mg-adcap-sub').textContent = cap > 0
      ? t.cmpSub.replace('{rate}', fmtPct(P > 0 ? P / cap * 100 : 0, 0))
      : t.broasNone;

    /* 비용 분해표 */
    var loss = (P - inp.cost) * r.r;         /* 반품으로 잃은 마진 */
    var html = '';
    html += '<tr><td>' + t.sales + '</td><td class="num">' + fmt(P) + '</td><td class="num">100.0%</td></tr>';
    html += '<tr><td>' + t.cost + '</td><td class="num">−' + fmt(inp.cost) + '</td><td class="num">' + fmtPct(P > 0 ? inp.cost / P * 100 : 0) + '</td></tr>';
    if (r.r > 0) html += '<tr><td>' + t.loss + '<span class="pct">' + fmtPct(r.r * 100, 0) + '</span></td><td class="num">−' + fmt(loss) + '</td><td class="num">' + fmtPct(P > 0 ? loss / P * 100 : 0) + '</td></tr>';
    html += '<tr><td>' + t.ship + '</td><td class="num">−' + fmt(r.ship) + '</td><td class="num">' + fmtPct(P > 0 ? r.ship / P * 100 : 0) + '</td></tr>';
    html += '<tr><td>' + t.fee + '</td><td class="num">−' + fmt(r.fee) + '</td><td class="num">' + fmtPct(P > 0 ? r.fee / P * 100 : 0) + '</td></tr>';
    html += '<tr><td>' + t.ad + '</td><td class="num">−' + fmt(r.adCost) + '</td><td class="num">' + fmtPct(P > 0 ? r.adCost / P * 100 : 0) + '</td></tr>';
    if (r.vat) html += '<tr><td>' + t.vat + '</td><td class="num">' + (r.vat >= 0 ? '−' : '+') + fmt(Math.abs(r.vat)) + '</td><td class="num">' + fmtPct(P > 0 ? r.vat / P * 100 : 0) + '</td></tr>';
    if (r.inc) html += '<tr><td>' + t.inc + '</td><td class="num">−' + fmt(r.inc) + '</td><td class="num">' + fmtPct(P > 0 ? r.inc / P * 100 : 0) + '</td></tr>';
    html += '<tr class="total' + (r.net < 0 ? ' is-minus' : '') + '"><td>' + t.net + '</td><td class="num">' + fmt(r.net) + '</td><td class="num">' + fmtPct(r.margin) + '</td></tr>';
    $('mg-brk-body').innerHTML = html;

    /* 비용 게이지 */
    var pct = P > 0 ? Math.min(999, r.totalCost / P * 100) : 0;
    $('mg-cost-pct').textContent = fmtPct(pct, 0).replace('%', '') + '%';
    var bar = $('mg-cost-bar');
    bar.style.width = Math.min(100, Math.max(0, pct)) + '%';
    bar.className = pct > 100 ? 'is-short' : '';
    $('mg-cost-note').textContent = t.costNote.replace('{c}', fmt(r.totalCost)).replace('{p}', (pct.toFixed(0)));

    /* 진단 */
    var v = $('mg-verdict'), vt = $('mg-verdict-text'), cls = 'mg-verdict is-ok';
    if (r.net < 0 && cap <= 0) {
      vt.textContent = t.vStruct.replace('{n}', fmt(Math.abs(r.net)));
      cls = 'mg-verdict';
    } else if (ADMODE === 'cpa' && r.adCost === 0) {
      vt.textContent = t.vNoAd.replace('{n}', fmt(r.net)).replace('{cap}', fmt(cap));
    } else if (r.net < 0) {
      vt.textContent = t.vLowRoas.replace('{r}', num('mg-roas').toFixed(0)).replace('{b}', (cap > 0 ? (P / cap * 100).toFixed(0) : '—')).replace('{n}', fmt(Math.abs(r.net))).replace('{cap}', fmt(cap));
      cls = 'mg-verdict';
    } else {
      vt.textContent = t.vOk.replace('{n}', fmt(r.net)).replace('{cap}', fmt(cap));
    }
    v.className = cls;

    /* 손익분기 · 현재 ROAS */
    $('mg-broas').textContent = cap > 0 ? fmtPct(P / cap * 100, 0) : t.broasNone;
    $('mg-broas-sub').textContent = t.broasSub.replace('{cap}', fmt(cap));

    var curAd = adFor(P, inp);
    var curTotal = curAd;
    $('mg-nowroas').textContent = ADMODE === 'roas' && inp.roas ? fmtPct(inp.roas, 0) : (curTotal > 0 ? fmt(P / curTotal * 100, 0)+'%' : '0%');
    $('mg-nowroas-sub').textContent = t.nowRoasSub.replace('{a}', fmt(curTotal));

    /* ROAS 감도표 */
    var body = '';
    var bRoas = cap > 0 ? P / cap * 100 : null;
    [150, 200, 250, 300, 400, 500, 600, 800].forEach(function (ro) {
      var ad = P / (ro / 100);
      var x = calc(inp, { ad: ad });
      var judge = x.net > 0.5 ? t.win : (x.net < -0.5 ? t.lose : t.even);
      var cls2 = x.net > 0.5 ? 'pos' : (x.net < -0.5 ? 'neg' : '');
      var mark = '';
      if (ADMODE === 'roas' && Math.abs(num('mg-roas') - ro) < 0.5) mark = ' aria-current="true"';
      body += '<tr' + mark + '><td class="num">' + ro + '%</td><td class="num">' + fmt(ad) + '</td><td class="num ' + cls2 + '">' + fmt(x.net) + '</td><td class="num ' + cls2 + '">' + fmtPct(x.margin) + '</td><td class="' + cls2 + '">' + judge + '</td></tr>';
    });
    $('mg-roas-body').innerHTML = body;
    $('mg-break-lead').textContent = bRoas
      ? t.breakLead.replace('{b}', fmtPct(bRoas, 0)).replace('{cap}', fmt(cap))
      : t.vStruct.replace('{n}', fmt(Math.abs(calc(inp, { ad: 0 }).net)));

    /* 목표 마진 역산 */
    var target = Math.min(90, Math.max(0, num('mg-goal')));
    var g = goalPrice(inp, target);
    if (!g.reached) {
      $('mg-goalprice').textContent = t.goalUnreach;
      $('mg-goalprice-sub').textContent = t.goalNoteZero;
      $('mg-goal-out').textContent = t.goalUnreach;
      $('mg-goal-note').textContent = t.goalNoteFail.replace('{t}', target.toFixed(1).replace('.0', ''));
      $('mg-goalgap').textContent = t.goalUnreach;
      $('mg-goalgap-sub').textContent = '';
    } else {
      var diff = g.price - P;
      var gPct = P > 0 ? diff / P * 100 : 0;
      $('mg-goalprice').textContent = fmt(g.price);
      $('mg-goalprice-sub').textContent = t.goalSub.replace('{p}', fmt(P)).replace('{d}', (diff >= 0 ? '+' : '') + fmt(diff));
      $('mg-goal-out').textContent = fmt(g.price);
      $('mg-goalgap').textContent = (diff >= 0 ? '+' : '') + fmt(diff);
      $('mg-goalgap-sub').textContent = fmtPct(gPct);
      if (diff < -Math.max(50, P * 0.002)) {
        $('mg-goal-note').textContent = t.goalNoteDown.replace('{t}', target).replace('{p}', fmt(g.price));
      } else if (Math.abs(diff) <= Math.max(50, P * 0.002)) {
        $('mg-goal-note').textContent = t.goalNoteNow.replace('{t}', target);
      } else {
        $('mg-goal-note').textContent = t.goalNoteUp.replace('{d}', fmt(diff)).replace('{t}', target);
      }
    }

    /* 마켓 비교 */
    var curKey = $('mg-preset').value;
    var list = CMP_KEYS.map(function (k) {
      var p = PRESETS[k];
      var x = calc(inp, { fee: p.fee, flat: p.flat, shipOn: p.ship });
      var capK = breakEvenAd(inp, { fee: p.fee, flat: p.flat, shipOn: p.ship });
      return { key: k, r: x, cap: capK };
    });
    var best = list.reduce(function (a, b) { return (b.r.net > a.r.net) ? b : a; }, list[0]);
    var rowsHtml = '';
    list.forEach(function (item) {
      var p = PRESETS[item.key], x = item.r;
      var cls = [];
      if (item.key === best.key) cls.push('best');
      if (item.key === curKey) cls.push('is-me');
      var nm = t.names[CMP_KEYS.indexOf(item.key)];
      var rateTxt = (p.fee.toFixed(2).replace(/0$/, '') + '%') + (p.flat ? ' + ' + fmt(p.flat) : '');
      var tag = (item.key === curKey ? '<span class="sub">' + t.cmpCurrent + '</span>' : '') +
                (item.key === best.key ? '<span class="sub">' + t.cmpBest + '</span>' : '');
      rowsHtml += '<tr class="' + cls.join(' ') + '"><td><b>' + nm + '</b><span class="sub">' + rateTxt + '</span>' + tag + '</td>' +
        '<td class="num">' + fmt(x.fee) + '</td>' +
        '<td class="num ' + (x.net < 0 ? 'neg' : 'pos') + '">' + fmt(x.net) + '</td>' +
        '<td class="num ' + (x.net < 0 ? 'neg' : 'pos') + '">' + fmtPct(x.margin) + '</td>' +
        '<td class="num">' + (item.cap > 0 ? fmtPct(x.P / item.cap * 100, 0) : t.broasNone) + '</td></tr>';
    });
    $('mg-cmp-body').innerHTML = rowsHtml;

    /* 프리셋 설명 */
    var note = t.presets[curKey] || t.presets.custom;
    $('mg-preset-note').textContent = note;
  }

  /* ---------------- 이벤트 ---------------- */
  function applyPreset(key) {
    var p = PRESETS[key];
    if (!p) return;
    $('mg-fee').value = p.fee;
    $('mg-flat').value = p.flat;
    $('mg-shipon').checked = p.ship;
  }

  document.addEventListener('DOMContentLoaded', function () {
    var ids = ['mg-price', 'mg-cost', 'mg-ship', 'mg-ret', 'mg-fee', 'mg-flat', 'mg-goal', 'mg-roas', 'mg-cpa'];
    ids.forEach(function (id) {
      var el = $(id);
      if (el) el.addEventListener('input', function () { if (id === 'mg-fee' || id === 'mg-flat') $('mg-preset').value = 'custom'; render(); });
    });

    $('mg-preset').addEventListener('change', function () {
      applyPreset(this.value);
      render();
    });
    ['mg-shipon', 'mg-npayon'].forEach(function (id) {
      $(id).addEventListener('change', render);
    });
    ['mg-vat', 'mg-inc'].forEach(function (id) {
      $(id).addEventListener('change', render);
    });

    Array.prototype.forEach.call(document.querySelectorAll('[data-admode]'), function (btn) {
      btn.addEventListener('click', function () {
        ADMODE = btn.getAttribute('data-admode');
        Array.prototype.forEach.call(document.querySelectorAll('[data-admode]'), function (b) {
          b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
        });
        $('mg-roas-f').hidden = ADMODE !== 'roas';
        $('mg-cpa-f').hidden = ADMODE !== 'cpa';
        render();
      });
    });

    render();
  });
})();
