/* =========================================================
   INVESTMENT LAB — 채권 가격·금리 변동·듀레이션 (bond-price.html)
   · 시장수익률로 이론가격을 계산하고, 맥컬리·수정 듀레이션·DV01·볼록성을 구합니다.
   · 금리 ±0.25%p ~ ±2.0%p 충격의 가격 변화를 표와 곡선으로 보여 줍니다.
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
    face: nv("bp-face"), coupon: nv("bp-coupon") / 100,
    years: Math.max(0.08, nv("bp-years")), freq: Math.max(1, nv("bp-freq")),
    y: nv("bp-yield") / 100
  };
}

function bond(y, d) {
  var m = d.freq, n = Math.max(1, Math.round(d.years * m));
  var C = d.face * d.coupon / m, r = y / m;
  var p = 0, wt = 0, cx = 0;
  for (var i = 1; i <= n; i++) {
    var cf = C + (i === n ? d.face : 0);
    var pv = cf / Math.pow(1 + r, i);
    p += pv; wt += (i / m) * pv; cx += i * (i + 1) / (m * m) * pv;
  }
  var mac = p > 0 ? wt / p : 0;
  return { price: p, mac: mac, mod: mac / (1 + r), convex: p > 0 ? cx / p : 0,
           totalCoupon: C * n, dv01: mac / (1 + r) * p * 0.0001 };
}

function render() {
  var out = $("bp-out");
  if (!out) return;
  var d = readInputs();
  if (d.face <= 0) {
    out.innerHTML = '<p class="iv-xlink">' + I.esc(t("jsNoResult")) + "</p>";
    return;
  }
  var b = bond(d.y, d);
  var rel = b.price / d.face * 100;
  var current = d.face * d.coupon / b.price * 100;

  var h = I.verdictHTML(rel >= 100 ? "ok" : "warn", t("resV"), won(b.price, 2),
    t("resVBody", { f: won(d.face), c: pct(d.coupon * 100, 2), y: nf(d.years, 1), m: pct(d.y * 100, 2) }));

  h += I.kpisHTML([
    { k: t("kPrice"), v: won(b.price, 2), sub: t("kPriceSub", { v: pct(rel, 2) }), tone: "key" },
    { k: t("kMac"), v: nf(b.mac, 2), sub: t("kMacSub", { v: nf(b.mac, 2) }) },
    { k: t("kMod"), v: nf(b.mod, 2), sub: t("kModSub", { v: nf(b.mod, 2) }) },
    { k: t("kDv01"), v: won(b.dv01, 2), sub: t("kDv01Sub") },
    { k: t("kCurrent"), v: pct(current, 3), sub: t("kCurrentSub") },
    { k: t("kConvex"), v: nf(b.convex, 2), sub: t("kConvexSub") },
    { k: t("kTotalCoupon"), v: won(b.totalCoupon), sub: t("kTotalCouponSub") }
  ]);

  var deltas = [-2, -1.5, -1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1, 1.5, 2];
  var rows = deltas.map(function (delta) {
    var y2 = Math.max(0.0001, d.y + delta / 100);
    var p2 = bond(y2, d).price;
    var dec = delta / 100;
    var approx = (-b.mod * dec + 0.5 * b.convex * dec * dec) * 100;
    return { trCls: delta === 0 ? "sum" : "", cells: [
      { t: delta === 0 ? t("rowNow") : (delta > 0 ? "+" : "") + nf(delta, 2) + "%p", cls: "l" },
      { t: pct(y2 * 100, 3), cls: "n" },
      { t: won(p2, 2), cls: "n" },
      { t: (p2 - b.price >= 0 ? "+" : "") + won(p2 - b.price, 2), cls: "n" },
      { t: pct((p2 / b.price - 1) * 100, 2), cls: "n" },
      { t: pct(approx, 2), cls: "n" }
    ] };
  });
  h += I.tableHTML({
    caption: t("t1Cap"),
    head: [t("thShock"), t("thYield"), t("thPrice"), t("thChange"), t("thChangePct"), t("thApprox")],
    rows: rows
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t1Note")) + "</p>";

  /* 가격-금리 곡선 */
  var lo = Math.max(0.0005, d.y - 0.03), hi = d.y + 0.03;
  var pts = [];
  for (var i = 0; i <= 40; i++) {
    var yy = lo + (hi - lo) * i / 40;
    pts.push({ x: yy * 100, y: bond(yy, d).price });
  }
  var ticks = [];
  for (var k = -3; k <= 3; k++) {
    var tk = (d.y * 100 + k);
    if (tk > 0) ticks.push(tk);
  }
  h += I.lineChart({
    title: t("chTitle"),
    sub: t("chX") + " " + pct(d.y * 100, 2) + " · " + t("kPrice") + " " + won(b.price, 2),
    series: [{ name: t("chY"), color: "#b3261e", points: pts, area: true }],
    vLine: d.y * 100,
    xTicks: ticks,
    fmtX: function (x) { return nf(x, 1) + "%"; },
    fmtY: function (y) { return nf(y, 0); },
    note: t("chNote"),
    height: 230
  });

  out.innerHTML = h;
  last = { d: d, b: b, rel: rel, current: current };
}

function printReport() {
  if (!last) return;
  var d = last.d, b = last.b;
  I.printReport({
    title: t("h1"),
    meta: [t("printDate") + " · " + I.today(),
      t("resVBody", { f: won(d.face), c: pct(d.coupon * 100, 2), y: nf(d.years, 1), m: pct(d.y * 100, 2) })],
    verdict: { title: t("kPrice") + " " + won(b.price, 2), body: t("kPriceSub", { v: pct(last.rel, 2) }) },
    kpis: [
      { k: t("kPrice"), v: won(b.price, 2) },
      { k: t("kMac"), v: nf(b.mac, 2) },
      { k: t("kMod"), v: nf(b.mod, 2) },
      { k: t("kDv01"), v: won(b.dv01, 2) },
      { k: t("kConvex"), v: nf(b.convex, 2) },
      { k: t("kCurrent"), v: pct(last.current, 3) }
    ],
    tables: [{
      caption: t("t1Cap"),
      head: [t("thShock"), t("thYield"), t("thPrice"), t("thChangePct")],
      rows: [-2, -1, -0.5, 0, 0.5, 1, 2].map(function (delta) {
        var y2 = Math.max(0.0001, d.y + delta / 100);
        var p2 = bond(y2, d).price;
        return { cells: [
          { t: delta === 0 ? t("rowNow") : (delta > 0 ? "+" : "") + nf(delta, 2) + "%p", cls: "l" },
          { t: pct(y2 * 100, 3), cls: "n" }, { t: won(p2, 2), cls: "n" },
          { t: pct((p2 / b.price - 1) * 100, 2), cls: "n" }] };
      })
    }],
    inputs: [[t("lFace"), won(d.face)], [t("lCoupon"), pct(d.coupon * 100, 3)],
             [t("lYears"), nf(d.years, 1)], [t("lFreq"), nf(d.freq, 0)],
             [t("lYield"), pct(d.y * 100, 3)]]
  });
}

var ids = ["bp-face", "bp-coupon", "bp-years", "bp-freq", "bp-yield"];
I.bind(render, ids);
$("bp-freq").addEventListener("change", render);
document.querySelectorAll(".iv-preset").forEach(function (b) {
  b.addEventListener("click", function () {
    document.querySelectorAll(".iv-preset").forEach(function (x) { x.classList.remove("is-on"); });
    b.classList.add("is-on");
    var ds = b.dataset;
    $("bp-face").value = ds.face || "10000";
    $("bp-coupon").value = ds.coupon || "3";
    $("bp-years").value = ds.years || "10";
    $("bp-freq").value = ds.freq || "2";
    $("bp-yield").value = ds.yield || "3";
    render();
  });
});
$("iv-print-btn").addEventListener("click", function () { I.printPage(printReport); });
$("iv-copy-btn").addEventListener("click", function () { I.copyText(I.plainFrom($("bp-out")), t("jsCopied")); });
$("iv-reset-btn").addEventListener("click", function () {
  $("bp-face").value = "10000"; $("bp-coupon").value = "3.0"; $("bp-years").value = "10";
  $("bp-freq").value = "2"; $("bp-yield").value = "3.0"; render();
});
window.addEventListener("beforeprint", printReport);
render();
if (last) printReport();
})();
