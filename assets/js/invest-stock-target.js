/* =========================================================
   INVESTMENT LAB — 목표주가·목표수익률 (stock-target.html)
   · 목표 수익률(또는 목표 금액)에서 수수료·거래세·양도세를 역산해 필요 매도가를 구합니다.
   · 입력값은 브라우저 안에서만 계산합니다.
   ========================================================= */
(function () {
"use strict";
var I = IV, $ = I.$, t = I.t, num = I.num, won = I.won, nf = I.nf, pct = I.pct;
var last = null;

function v(id) { var n = $(id); return n ? n.value : ""; }
function nv(id) { return num(v(id)); }
function isOverseas() { return v("tg-market") === "overseas"; }

function readInputs() {
  return {
    avg: nv("tg-avg"), qty: nv("tg-qty"), now: nv("tg-now"),
    overseas: isOverseas(), mode: v("tg-mode"),
    ret: nv("tg-ret"), amt: nv("tg-amt"),
    fee: nv("tg-fee") / 100, tax: nv("tg-tax") / 100,
    gtax: nv("tg-gtax") / 100, deduct: nv("tg-deduct")
  };
}

function netAt(price, d) {
  var buyAmt = d.avg * d.qty;
  var cost = buyAmt + buyAmt * d.fee;
  var sellAmt = price * d.qty;
  var sellFee = sellAmt * d.fee;
  var tax = d.overseas ? 0 : sellAmt * d.tax;
  var pre = sellAmt - buyAmt - buyAmt * d.fee - sellFee - tax;
  var gt = d.overseas ? Math.max(0, pre - d.deduct) * d.gtax : 0;
  return { net: pre - gt, pre: pre, cost: buyAmt * d.fee + sellFee + tax + gt,
           sellAmt: sellAmt, sellFee: sellFee, tax: tax, gt: gt, invested: cost };
}

function priceFor(target, d) {
  var lo = 0, hi = Math.max(d.avg * 4, d.now * 4, 1000), guard = 0;
  while (netAt(hi, d).net < target && guard < 40) { hi *= 2; guard++; }
  for (var i = 0; i < 90; i++) {
    var mid = (lo + hi) / 2;
    if (netAt(mid, d).net < target) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}

function render() {
  var out = $("tg-out");
  if (!out) return;
  var d = readInputs();
  if (d.avg <= 0 || d.qty <= 0) {
    out.innerHTML = '<p class="iv-xlink">' + I.esc(t("jsNoResult")) + "</p>";
    return;
  }
  var invested = d.avg * d.qty;
  var targetProfit = d.mode === "amt" ? d.amt : invested * d.ret / 100;
  var price = priceFor(targetProfit, d);
  var r = netAt(price, d);
  var upside = d.now > 0 ? (price / d.now - 1) * 100 : null;
  var nowRet = d.now > 0 ? (d.now - d.avg) / d.avg * 100 : null;
  var tone = targetProfit > 0 ? "ok" : "warn";

  var h = I.verdictHTML(tone, t("resV"), won(price),
    t("resVBody", {
      avg: won(d.avg), qty: nf(d.qty, 0),
      t: d.mode === "amt" ? won(d.amt) : pct(d.ret, 1), c: won(r.cost)
    }));

  h += I.kpisHTML([
    { k: t("kTarget"), v: won(price), sub: t("kTargetSub"), tone: "key" },
    { k: t("kUpside"), v: upside === null ? "—" : pct(upside), sub: t("kUpsideSub", { p: won(d.now) }), tone: (upside !== null && upside <= 0) ? "ok" : "" },
    { k: t("kNowRet"), v: nowRet === null ? "—" : pct(nowRet), sub: t("kNowRetSub"), tone: (nowRet || 0) >= 0 ? "ok" : "bad" },
    { k: t("kPerShare"), v: won(targetProfit / d.qty), sub: t("kPerShareSub") },
    { k: t("kPnl"), v: (r.net >= 0 ? "+" : "") + won(r.net), sub: t("kPnlSub"), tone: r.net >= 0 ? "ok" : "bad" },
    { k: t("kCost"), v: won(r.cost), sub: t("kCostSub") }
  ]);

  var rows = [5, 10, 15, 20, 30, 50].map(function (tg) {
    var p = priceFor(invested * tg / 100, d);
    var rr = netAt(p, d);
    return { cells: [
      { t: pct(tg, 0), cls: "l" },
      { t: won(p), cls: "n" },
      { t: d.now > 0 ? pct((p / d.now - 1) * 100) : "—", cls: "n" },
      { t: (rr.net >= 0 ? "+" : "") + won(rr.net), cls: "n" }
    ] };
  });
  h += I.tableHTML({
    caption: t("t1Cap"),
    head: [t("thTarget"), t("thNeed"), t("thUp"), t("thPnl")],
    rows: rows
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t1Note")) + "</p>";

  var amounts = [1000000, 3000000, 5000000, 10000000];
  h += I.tableHTML({
    caption: t("t2Cap"),
    head: [t("thAmt"), t("thNeed"), t("thUp"), t("thProceeds")],
    rows: amounts.map(function (a) {
      var p = priceFor(a, d);
      return { cells: [
        { t: won(a), cls: "l" }, { t: won(p), cls: "n" },
        { t: d.now > 0 ? pct((p / d.now - 1) * 100) : "—", cls: "n" },
        { t: won(p * d.qty), cls: "n" }
      ] };
    })
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t2Note")) + "</p>";

  h += I.barsHTML(t("kTarget"), [
    { label: t("thTarget") + " " + (d.mode === "amt" ? won(d.amt) : pct(d.ret, 0)), value: price, text: won(price), cls: "fair" },
    { label: t("kNowRet") + " " + t("thUp"), value: d.now, text: won(d.now), cls: "ref" }
  ], Math.max(price, d.now), "");

  out.innerHTML = h;
  last = { d: d, price: price, r: r, targetProfit: targetProfit, upside: upside,
           nowRet: nowRet, invested: invested };
}

function syncMode() {
  var mode = v("tg-mode");
  document.querySelectorAll(".tg-ret-only").forEach(function (n) { n.style.display = mode === "ret" ? "" : "none"; });
  document.querySelectorAll(".tg-amt-only").forEach(function (n) { n.style.display = mode === "amt" ? "" : "none"; });
  var ov = isOverseas();
  document.querySelectorAll(".tg-dom-only").forEach(function (n) { n.style.display = ov ? "none" : ""; });
  document.querySelectorAll(".tg-ovs-only").forEach(function (n) { n.style.display = ov ? "" : "none"; });
}

function printReport() {
  if (!last) return;
  var d = last.d, r = last.r;
  I.printReport({
    title: t("h1"),
    meta: [t("printDate") + " · " + I.today(),
      t("lAvg") + " " + won(d.avg) + " · " + t("lQty") + " " + nf(d.qty, 0) + " · " + t("lNow") + " " + won(d.now)],
    verdict: { title: t("kTarget") + " " + won(last.price), body: t("resVBody", {
      avg: won(d.avg), qty: nf(d.qty, 0),
      t: d.mode === "amt" ? won(d.amt) : pct(d.ret, 1), c: won(r.cost) }) },
    kpis: [
      { k: t("kTarget"), v: won(last.price) },
      { k: t("kUpside"), v: last.upside === null ? "—" : pct(last.upside) },
      { k: t("kPnl"), v: won(r.net) },
      { k: t("kCost"), v: won(r.cost) }
    ],
    tables: [{
      caption: t("t1Cap"),
      head: [t("thTarget"), t("thNeed"), t("thUp"), t("thPnl")],
      rows: [5, 10, 15, 20, 30, 50].map(function (tg) {
        var p = priceFor(last.invested * tg / 100, d), rr = netAt(p, d);
        return { cells: [{ t: pct(tg, 0), cls: "l" }, { t: won(p), cls: "n" },
                         { t: d.now > 0 ? pct((p / d.now - 1) * 100) : "—", cls: "n" },
                         { t: won(rr.net), cls: "n" }] };
      })
    }],
    inputs: [[t("lMarket"), $("tg-market").selectedOptions[0].textContent.trim()],
             [t("lMode"), $("tg-mode").selectedOptions[0].textContent.trim()],
             [t("lTargetRet"), pct(d.ret, 1)], [t("lTargetAmt"), won(d.amt)],
             [t("lFee"), pct(d.fee * 100, 3)], [t("lTax"), pct(d.tax * 100, 2)]]
  });
}

var ids = ["tg-avg", "tg-qty", "tg-now", "tg-ret", "tg-amt", "tg-fee", "tg-tax", "tg-gtax", "tg-deduct"];
var run = I.bind(render, ids);
$("tg-mode").addEventListener("change", function () { syncMode(); render(); });
$("tg-market").addEventListener("change", function () { syncMode(); render(); });
$("iv-print-btn").addEventListener("click", function () { I.printPage(printReport); });
$("iv-copy-btn").addEventListener("click", function () { I.copyText(I.plainFrom($("tg-out")), t("jsCopied")); });
$("iv-reset-btn").addEventListener("click", function () {
  $("tg-avg").value = "50000"; $("tg-qty").value = "100"; $("tg-now").value = "60000";
  $("tg-mode").value = "ret"; $("tg-ret").value = "20"; $("tg-amt").value = "1000000";
  $("tg-fee").value = "0.015"; $("tg-tax").value = "0.20"; $("tg-gtax").value = "22";
  $("tg-deduct").value = "2500000"; $("tg-market").value = "domestic";
  syncMode(); render();
});
window.addEventListener("beforeprint", printReport);
syncMode();
render();
if (last) printReport();
})();
