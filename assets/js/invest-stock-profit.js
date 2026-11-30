/* =========================================================
   INVESTMENT LAB — 주식 수익률·손익분기점 (stock-profit.html)
   · 매수·매도 단가와 수량, 수수료율·세율로 세후 손익과 손익분기 매도가를 계산합니다.
   · 국내(코스피·코스닥·코넥스·비상장·ETF)와 해외주식(양도세 22%·250만원 공제)을 구분합니다.
   · 입력값은 브라우저 안에서만 계산하며 어디로도 전송하지 않습니다.
   ========================================================= */
(function () {
"use strict";
var I = IV, $ = I.$, t = I.t, num = I.num, won = I.won, nf = I.nf, pct = I.pct;
var last = null;

function v(id) { var n = $(id); return n ? n.value : ""; }
function nv(id) { return num(v(id)); }
function overseas() { return v("sp-market") === "overseas"; }
function name() { return (v("sp-name") || "").trim(); }

var TAX_BY_MARKET = { kospi: "0.20", kosdaq: "0.20", konex: "0.10", otc: "0.35", etf: "0", overseas: "0" };

function readInputs() {
  return {
    market: v("sp-market"),
    overseas: overseas(),
    buy: nv("sp-buy"),
    qty: nv("sp-qty"),
    sell: nv("sp-sell"),
    buyFee: nv("sp-buyFee") / 100,
    sellFee: nv("sp-sellFee") / 100,
    taxRate: nv("sp-tax") / 100,
    gainRate: nv("sp-otax") / 100,
    deduct: nv("sp-deduct"),
    other: nv("sp-other")
  };
}

/* 이 거래에 귀속되는 해외 양도세(한계세율 방식) */
function gainTax(gross, d) {
  if (!d.overseas) return 0;
  var before = Math.max(0, d.other - d.deduct);
  var after = Math.max(0, gross + d.other - d.deduct);
  return Math.max(0, (after - before) * d.gainRate);
}

function netAt(price, d) {
  var buyAmt = d.buy * d.qty;
  var buyFeeAmt = buyAmt * d.buyFee;
  var sellAmt = price * d.qty;
  var sellFeeAmt = sellAmt * d.sellFee;
  var taxAmt = d.overseas ? 0 : sellAmt * d.taxRate;
  var pre = sellAmt - buyAmt - buyFeeAmt - sellFeeAmt - taxAmt;
  var gt = gainTax(pre, d);
  return { net: pre - gt, pre: pre, gainTax: gt, sellAmt: sellAmt, sellFeeAmt: sellFeeAmt,
           taxAmt: taxAmt, buyAmt: buyAmt, buyFeeAmt: buyFeeAmt };
}

/* 세후 손익이 target 이 되는 매도가(수치해법) */
function priceFor(target, d) {
  var lo = 0, hi = Math.max(d.buy * 3, d.sell * 3, 1000);
  var guard = 0;
  while (netAt(hi, d).net < target && guard < 40) { hi *= 2; guard++; }
  for (var i = 0; i < 90; i++) {
    var mid = (lo + hi) / 2;
    if (netAt(mid, d).net < target) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}

function render() {
  var d = readInputs();
  var out = $("sp-out");
  if (!out) return;
  if (d.buy <= 0 || d.qty <= 0) {
    out.innerHTML = '<p class="iv-xlink">' + I.esc(t("jsNoResult")) + "</p>";
    return;
  }
  var r = netAt(d.sell, d);
  var invested = r.buyAmt + r.buyFeeAmt;
  var ret = invested > 0 ? r.net / invested * 100 : 0;
  var cost = r.buyFeeAmt + r.sellFeeAmt + r.taxAmt + r.gainTax;
  var bep = priceFor(0, d);
  var nameTxt = name();
  var subtitle = nameTxt
    ? t("resBody", { name: nameTxt, buy: won(d.buy), sell: won(d.sell), qty: nf(d.qty, 0) })
    : t("resBodyNoName", { buy: won(d.buy), sell: won(d.sell), qty: nf(d.qty, 0) });
  var tone = r.net > 0 ? "ok" : (r.net < 0 ? "bad" : "warn");

  var h = I.verdictHTML(tone, t("resVerdict"),
    (r.net >= 0 ? "+" : "") + won(r.net) + " · " + pct(ret),
    subtitle);

  h += I.kpisHTML([
    { k: t("kPnl"), v: (r.net >= 0 ? "+" : "") + won(r.net), sub: t("kPnlSub"), tone: r.net >= 0 ? "ok" : "bad", },
    { k: t("kRet"), v: pct(ret), sub: t("kRetSub"), tone: ret >= 0 ? "ok" : "bad" },
    { k: t("kBep"), v: won(bep), sub: t("kBepSub"), tone: "key" },
    { k: t("kCost"), v: won(cost), sub: t("kCostSub") },
    { k: t("kInvest"), v: won(invested), sub: t("kInvestSub") },
    { k: t("kProceeds"), v: won(r.sellAmt), sub: t("kProceedsSub") }
  ]);

  var rows = [
    { cells: [{ t: t("rBuyAmt"), cls: "l" }, { t: won(r.buyAmt), cls: "n" }] },
    { cells: [{ t: t("rBuyFee"), cls: "l" }, { t: won(r.buyFeeAmt), cls: "n" }] },
    { cells: [{ t: t("rSellAmt"), cls: "l" }, { t: won(r.sellAmt), cls: "n" }] },
    { cells: [{ t: t("rSellFee"), cls: "l" }, { t: won(r.sellFeeAmt), cls: "n" }] },
    { cells: [{ t: t("rTax"), cls: "l" }, { t: d.overseas ? "—" : won(r.taxAmt), cls: "n" }] }
  ];
  if (d.overseas) rows.push({ cells: [{ t: t("rGainTax"), cls: "l" }, { t: won(r.gainTax), cls: "n" }] });
  rows.push({ trCls: "sum", cells: [{ t: t("rCostSum"), cls: "l" }, { t: won(cost), cls: "n" }] });
  rows.push({ cells: [{ t: t("rPrePnl"), cls: "l" }, { t: (r.pre >= 0 ? "+" : "") + won(r.pre), cls: "n" }] });
  rows.push({ trCls: "sum", cells: [{ t: t("rPnl"), cls: "l" }, { t: (r.net >= 0 ? "+" : "") + won(r.net), cls: "n" }] });
  rows.push({ cells: [{ t: t("rInvest"), cls: "l" }, { t: won(invested), cls: "n" }] });
  rows.push({ cells: [{ t: t("rRet"), cls: "l" }, { t: pct(ret), cls: "n" }] });
  rows.push({ cells: [{ t: t("rPerShare"), cls: "l" }, { t: won(r.net / d.qty), cls: "n" }] });
  h += I.tableHTML({ caption: t("t1Cap"), rows: rows });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t1Note")) + "</p>";

  /* 목표 수익률별 필요 매도가 */
  var targets = [-10, -5, 0, 5, 10, 15, 20, 30];
  var trows = targets.map(function (tg) {
    var p = priceFor(invested * tg / 100, d);
    var rr = netAt(p, d);
    return { trCls: tg === 0 ? "sum" : "", cells: [
      { t: (tg > 0 ? "+" : "") + tg + "%", cls: "l" },
      { t: won(p), cls: "n" + (tg === 0 ? "" : "") },
      { t: won((p - d.buy)), cls: "n" },
      { t: (rr.net >= 0 ? "+" : "") + won(rr.net), cls: "n" },
      { t: won(p * d.qty), cls: "n" }
    ] };
  });
  h += I.tableHTML({
    caption: t("t2Cap"),
    head: [t("thTarget"), t("thNeed"), t("thGain"), t("thPnl"), t("thProceeds")],
    rows: trows
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t2Note")) + "</p>";

  /* 매도가 시나리오 */
  var srows = [-10, -5, 0, 5, 10].map(function (m) {
    var p = d.sell * (1 + m / 100);
    var rr = netAt(p, d);
    return { trCls: m === 0 ? "sum" : "", cells: [
      { t: (m > 0 ? "+" : "") + m + "%", cls: "l" },
      { t: won(p), cls: "n" },
      { t: (rr.net >= 0 ? "+" : "") + won(rr.net), cls: "n" },
      { t: pct(invested > 0 ? rr.net / invested * 100 : 0), cls: "n" }
    ] };
  });
  h += I.tableHTML({
    caption: t("t3Cap"),
    head: [t("thMove"), t("thPrice"), t("kPnl"), t("kRet")],
    rows: srows
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t3Note")) + "</p>";

  var barRows = [
    { label: t("chBuyFee"), value: r.buyFeeAmt, text: won(r.buyFeeAmt), cls: "ref" },
    { label: t("chSellFee"), value: r.sellFeeAmt, text: won(r.sellFeeAmt), cls: "market" },
    { label: t("chTax"), value: d.overseas ? 0 : r.taxAmt, text: d.overseas ? "—" : won(r.taxAmt), cls: "offer" }
  ];
  if (d.overseas) barRows.push({ label: t("chGainTax"), value: r.gainTax, text: won(r.gainTax), cls: "auction" });
  h += I.barsHTML(t("chTitle"), barRows, null, t("chNote"));

  out.innerHTML = h;
  last = { d: d, r: r, invested: invested, ret: ret, bep: bep, cost: cost, subtitle: subtitle };
}

function syncMarket() {
  var m = v("sp-market");
  var tax = $("sp-tax");
  if (tax && TAX_BY_MARKET[m] !== undefined) tax.value = TAX_BY_MARKET[m];
  document.querySelectorAll(".sp-ov").forEach(function (n) {
    n.style.display = (m === "overseas") ? "" : "none";
  });
  var fee = $("sp-buyFee");
  if (fee && m === "overseas" && num(fee.value) === 0.015) { fee.value = "0.25"; }
  if (fee && m !== "overseas" && num(fee.value) === 0.25) { fee.value = "0.015"; }
}

function printReport() {
  if (!last) return;
  var d = last.d, r = last.r;
  I.printReport({
    title: t("h1"),
    meta: [t("printDate") + " · " + I.today(), last.subtitle],
    verdict: { title: (r.net >= 0 ? "+" : "") + won(r.net) + " · " + pct(last.ret) },
    kpis: [
      { k: t("kPnl"), v: (r.net >= 0 ? "+" : "") + won(r.net) },
      { k: t("kRet"), v: pct(last.ret) },
      { k: t("kBep"), v: won(last.bep) },
      { k: t("kCost"), v: won(last.cost) }
    ],
    tables: [{
      caption: t("t1Cap"),
      head: [{ t: "", cls: "l" }, { t: t("jsSum"), cls: "" }],
      rows: [{ cells: [{ t: t("rBuyAmt"), cls: "l" }, { t: won(r.buyAmt), cls: "n" }] },
             { cells: [{ t: t("rSellAmt"), cls: "l" }, { t: won(r.sellAmt), cls: "n" }] },
             { cells: [{ t: t("rCostSum"), cls: "l" }, { t: won(last.cost), cls: "n" }] },
             { cells: [{ t: t("rPrePnl"), cls: "l" }, { t: won(r.pre), cls: "n" }] },
             { cells: [{ t: t("rPnl"), cls: "l" }, { t: won(r.net), cls: "n" }] },
             { cells: [{ t: t("rRet"), cls: "l" }, { t: pct(last.ret), cls: "n" }] }]
    }],
    inputs: [
      [t("lMarket"), $("sp-market").selectedOptions[0].textContent.trim()],
      [t("lBuy"), won(d.buy)], [t("lQty"), nf(d.qty, 0) + t("uShare")],
      [t("lSell"), won(d.sell)],
      [t("lBuyFee"), pct(d.buyFee * 100, 3)], [t("lSellFee"), pct(d.sellFee * 100, 3)],
      [t("lTaxRate"), pct(d.taxRate * 100, 2)]
    ]
  });
}

var ids = ["sp-name", "sp-buy", "sp-qty", "sp-sell", "sp-buyFee", "sp-sellFee", "sp-tax", "sp-otax", "sp-deduct", "sp-other"];
var run = I.bind(render, ids);
$("sp-market").addEventListener("change", function () { syncMarket(); run(); });
document.querySelectorAll(".iv-preset").forEach(function (b) {
  b.addEventListener("click", function () {
    document.querySelectorAll(".iv-preset").forEach(function (x) { x.classList.remove("is-on"); });
    b.classList.add("is-on");
    var ds = b.dataset;
    $("sp-market").value = ds.market || "kospi";
    if (ds.name !== undefined) $("sp-name").value = ds.name;
    if (ds.price) $("sp-buy").value = ds.price;
    if (ds.qty) $("sp-qty").value = ds.qty;
    if (ds.sell) $("sp-sell").value = ds.sell;
    $("sp-other").value = "0";
    syncMarket();
    render();
  });
});
$("iv-print-btn").addEventListener("click", function () { I.printPage(printReport); });
$("iv-copy-btn").addEventListener("click", function () { I.copyText(I.plainFrom($("sp-out")), t("jsCopied")); });
$("iv-reset-btn").addEventListener("click", function () {
  $("sp-name").value = ""; $("sp-buy").value = "78400"; $("sp-qty").value = "10"; $("sp-sell").value = "85000";
  $("sp-buyFee").value = "0.015"; $("sp-sellFee").value = "0.015"; $("sp-other").value = "0";
  $("sp-market").value = "kospi"; syncMarket(); render();
});
window.addEventListener("beforeprint", printReport);
syncMarket();
render();
if (last) printReport();
})();
