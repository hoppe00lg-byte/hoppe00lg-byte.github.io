/* =========================================================
   INVESTMENT LAB — 배당금·재투자 복리 (stock-dividend.html)
   · 세전·세후 연 배당, 월 평균, N년 뒤 배당과 누적 배당, 재투자 자산 추이를 계산합니다.
   · 입력값은 브라우저 안에서만 계산합니다.
   ========================================================= */
(function () {
"use strict";
var I = IV, $ = I.$, t = I.t, num = I.num, won = I.won, nf = I.nf, pct = I.pct;
var last = null;

function v(id) { var n = $(id); return n ? n.value : ""; }
function nv(id) { return num(v(id)); }

function readInputs() {
  return {
    amount: nv("dv-amount"), price: nv("dv-price"), yieldPct: nv("dv-yield"),
    freq: Math.max(1, nv("dv-freq")), growth: nv("dv-growth") / 100,
    years: Math.max(1, Math.min(50, Math.round(nv("dv-years")))),
    pgrow: nv("dv-pgrow") / 100, reinvest: v("dv-reinvest") === "1",
    tax: nv("dv-tax") / 100, other: nv("dv-other")
  };
}

function project(d) {
  var price0 = d.price > 0 ? d.price : 1;
  var shares = d.price > 0 ? d.amount / d.price : 0;
  var sharesRef = shares;
  var annual0 = d.amount * d.yieldPct / 100;
  var cash = 0, rows = [];
  var ptsR = [{ x: 0, y: d.amount }], ptsC = [{ x: 0, y: d.amount }];
  var cum = 0, lastNet = 0, lastGross = 0;
  for (var y = 1; y <= d.years; y++) {
    var gross = annual0 * Math.pow(1 + d.growth, y - 1);
    var net = gross * (1 - d.tax);
    var buyPrice = price0 * Math.pow(1 + d.pgrow, y - 1);
    cash += net;
    if (d.reinvest && buyPrice > 0) shares += net / buyPrice;
    cum += net;
    var endPrice = price0 * Math.pow(1 + d.pgrow, y);
    var assetR = shares * endPrice;
    var assetC = sharesRef * endPrice + cash;
    ptsR.push({ x: y, y: assetR });
    ptsC.push({ x: y, y: assetC });
    rows.push({ y: y, gross: gross, net: net, cum: cum, asset: assetR, assetC: assetC,
                shown: d.reinvest ? assetR : assetC });
    lastNet = net; lastGross = gross;
  }
  return { rows: rows, annual0: annual0, cum: cum, lastNet: lastNet, lastGross: lastGross,
           asset: rows.length ? rows[rows.length - 1].shown : d.amount,
           assetC: rows.length ? rows[rows.length - 1].assetC : d.amount,
           shares: shares, shares0: sharesRef, ptsR: ptsR, ptsC: ptsC };
}

function render() {
  var out = $("dv-out");
  if (!out) return;
  var d = readInputs();
  if (d.amount <= 0 || d.yieldPct <= 0) {
    out.innerHTML = '<p class="iv-xlink">' + I.esc(t("jsNoResult")) + "</p>";
    return;
  }
  var p = project(d);
  var net0 = p.annual0 * (1 - d.tax);
  var yieldNet = d.amount > 0 ? net0 / d.amount * 100 : 0;
  var snow = p.asset - p.assetC;
  var over = (net0 + d.other) > 20000000;

  var h = I.verdictHTML(snow > 0 ? "ok" : "warn", t("resV"), won(net0) + " / " + nf(d.years, 0) + t("uYear"),
    t("resVBody", { amt: won(d.amount), y: pct(d.yieldPct, 2), freq: nf(d.freq, 0) + t("uTimes"), yrs: nf(d.years, 0) }));

  h += I.kpisHTML([
    { k: t("kGross"), v: won(p.annual0), sub: t("kGrossSub", { v: won(p.annual0 / 12) }) },
    { k: t("kNet"), v: won(net0), sub: t("kNetSub", { v: won(net0 / 12) }), tone: "key" },
    { k: t("kYieldNet"), v: pct(yieldNet), sub: t("kYieldNetSub") },
    { k: t("kFuture", { y: nf(d.years, 0) }), v: won(p.lastNet), sub: t("kFutureSub", { g: pct(d.growth * 100, 1) }) },
    { k: t("kCum", { y: nf(d.years, 0) }), v: won(p.cum), sub: t("kCumSub") },
    { k: t("kAsset", { y: nf(d.years, 0) }), v: won(p.asset), sub: t("kAssetSub") },
    { k: t("kSnowball"), v: (snow >= 0 ? "+" : "") + won(snow), sub: t("kSnowballSub"), tone: snow >= 0 ? "ok" : "bad" }
  ]);

  if (over) h += I.notesHTML(t("lOtherFin"), [t("overNote")]);

  h += I.lineChart({
    title: t("chTitle"),
    sub: nf(d.years, 0) + t("uYear"),
    series: [
      { name: t("chReinvest"), color: "#b3261e", points: p.ptsR },
      { name: t("chCash"), color: "#4a4f57", points: p.ptsC, dash: true }
    ],
    legend: true,
    fmtY: function (y) { return I.wonShort(y); },
    fmtX: function (x) { return nf(x, 0); },
    xTicks: (function () {
      var ticks = [], step = Math.max(1, Math.ceil(d.years / 6));
      for (var i = 0; i <= d.years; i += step) ticks.push(i);
      return ticks;
    })(),
    note: t("chNote")
  });

  h += I.barsHTML(t("chDivTitle"), p.rows.slice(0, 12).map(function (r) {
    return { label: nf(r.y, 0) + t("uYear"), value: r.net, text: won(r.net), cls: "fair" };
  }), Math.max.apply(null, p.rows.map(function (r) { return r.net; })), t("chDivNote"));

  h += I.tableHTML({
    caption: t("t1Cap"),
    head: [t("thYear"), t("thGross"), t("thNet"), t("thCum"), t("thAsset")],
    rows: p.rows.map(function (r) {
      return { cells: [
        { t: nf(r.y, 0), cls: "l" }, { t: won(r.gross), cls: "n" }, { t: won(r.net), cls: "n" },
        { t: won(r.cum), cls: "n" }, { t: won(r.shown), cls: "n" }
      ] };
    })
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t1Note")) + "</p>";

  out.innerHTML = h;
  last = { d: d, p: p, net0: net0, yieldNet: yieldNet, snow: snow, over: over };
}

function printReport() {
  if (!last) return;
  var d = last.d, p = last.p;
  I.printReport({
    title: t("h1"),
    meta: [t("printDate") + " · " + I.today(),
      t("resVBody", { amt: won(d.amount), y: pct(d.yieldPct, 2), freq: nf(d.freq, 0) + t("uTimes"), yrs: nf(d.years, 0) })],
    verdict: { title: t("kNet") + " " + won(last.net0), body: t("kSnowball") + " " + won(last.snow) },
    kpis: [
      { k: t("kGross"), v: won(p.annual0) },
      { k: t("kNet"), v: won(last.net0) },
      { k: t("kYieldNet"), v: pct(last.yieldNet) },
      { k: t("kFuture", { y: nf(d.years, 0) }), v: won(p.lastNet) },
      { k: t("kCum", { y: nf(d.years, 0) }), v: won(p.cum) },
      { k: t("kAsset", { y: nf(d.years, 0) }), v: won(p.asset) }
    ],
    tables: [{
      caption: t("t1Cap"),
      head: [t("thYear"), t("thGross"), t("thNet"), t("thCum"), t("thAsset")],
      rows: p.rows.map(function (r) {
        return { cells: [{ t: nf(r.y, 0), cls: "l" }, { t: won(r.gross), cls: "n" },
                         { t: won(r.net), cls: "n" }, { t: won(r.cum), cls: "n" },
                         { t: won(r.asset), cls: "n" }] };
      })
    }],
    inputs: [[t("lAmount"), won(d.amount)], [t("lPrice"), won(d.price)],
             [t("lYield"), pct(d.yieldPct, 2)], [t("lGrowth"), pct(d.growth * 100, 1)],
             [t("lYears"), nf(d.years, 0)], [t("lTax"), pct(d.tax * 100, 1)],
             [t("lReinvest"), d.reinvest ? t("reinvestOn") : t("reinvestOff")]]
  });
}

var ids = ["dv-amount", "dv-price", "dv-yield", "dv-freq", "dv-growth", "dv-years", "dv-pgrow", "dv-reinvest", "dv-tax", "dv-other"];
I.bind(render, ids);
["dv-freq", "dv-reinvest"].forEach(function (id) { $(id).addEventListener("change", render); });
$("iv-print-btn").addEventListener("click", function () { I.printPage(printReport); });
$("iv-copy-btn").addEventListener("click", function () { I.copyText(I.plainFrom($("dv-out")), t("jsCopied")); });
$("iv-reset-btn").addEventListener("click", function () {
  $("dv-amount").value = "10000000"; $("dv-price").value = "10000"; $("dv-yield").value = "3.0";
  $("dv-freq").value = "1"; $("dv-growth").value = "0"; $("dv-years").value = "10";
  $("dv-pgrow").value = "3"; $("dv-reinvest").value = "1"; $("dv-tax").value = "15.4"; $("dv-other").value = "0";
  render();
});
window.addEventListener("beforeprint", printReport);
render();
if (last) printReport();
})();
