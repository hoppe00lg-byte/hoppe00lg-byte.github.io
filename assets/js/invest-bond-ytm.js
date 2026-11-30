/* =========================================================
   INVESTMENT LAB — 채권 만기수익률(YTM)·세후 이자 (bond-ytm.html)
   · 결제일부터 만기까지의 현금흐름을 할인해 YTM 을 이분법(수치해법)으로 풉니다.
   · 이자 과세와 (선택) 매매차익 과세를 반영한 세후 YTM 도 함께 계산합니다.
   · 입력값은 브라우저 안에서만 계산합니다.
   ========================================================= */
(function () {
"use strict";
var I = IV, $ = I.$, t = I.t, num = I.num, won = I.won, nf = I.nf, pct = I.pct;
var last = null;

function v(id) { var n = $(id); return n ? n.value : ""; }
function nv(id) { return num(v(id)); }

var RATE_BY_TYPE = { interest: "15.4", free: "0", low: "9.9" };

function readInputs() {
  return {
    face: nv("by-face"), price: nv("by-price"), coupon: nv("by-coupon") / 100,
    years: Math.max(0.08, nv("by-years")), freq: Math.max(1, nv("by-freq")),
    type: v("by-taxtype"), rate: nv("by-taxrate") / 100,
    gainTax: v("by-gain") === "1"
  };
}

function irr(flows) {
  /* flows[0] 는 음수(매입), 이후 양수. 주기 수익률을 이분법으로 풉니다. */
  function npv(r) {
    var s = 0;
    for (var i = 0; i < flows.length; i++) s += flows[i] / Math.pow(1 + r, i);
    return s;
  }
  var lo = -0.99, hi = 2;
  for (var i = 0; i < 200; i++) {
    var mid = (lo + hi) / 2;
    if (npv(mid) > 0) lo = mid; else hi = mid;
  }
  return (lo + hi) / 2;
}

function schedule(d) {
  var n = Math.max(1, Math.round(d.years * d.freq));
  var C = d.face * d.coupon / d.freq;
  var gain = Math.max(0, d.face - d.price);
  var gainTaxAmt = d.gainTax ? gain * d.rate : 0;
  var rows = [], flowsPre = [-d.price], flowsNet = [-d.price];
  var cum = 0, grossSum = 0, netSum = 0;
  for (var i = 1; i <= n; i++) {
    var lastOne = i === n;
    var c = C;
    var tax = c * d.rate;
    if (lastOne) { tax += gainTaxAmt; }
    var net = c - tax;
    flowsPre.push(lastOne ? c + d.face : c);
    flowsNet.push(lastOne ? net + d.face : net);
    grossSum += c;
    netSum += net;
    cum += net;
    rows.push({ i: i, when: i / d.freq, coupon: c, tax: tax, net: net, cum: cum, face: lastOne ? d.face : 0 });
  }
  var rPre = irr(flowsPre), rNet = irr(flowsNet);
  return {
    n: n, C: C, rows: rows, gross: grossSum, net: netSum,
    ytmPre: (Math.pow(1 + rPre, d.freq) - 1) * 100,
    ytmNet: (Math.pow(1 + rNet, d.freq) - 1) * 100,
    gainTaxAmt: gainTaxAmt
  };
}

/* 표시용: 지급 횟수가 많으면 연 단위로 묶습니다 */
function displayRows(s, freq) {
  if (s.rows.length <= 24) return s.rows.map(function (r) {
    return { y: r.when, coupon: r.coupon, tax: r.tax, net: r.net, cum: r.cum, face: r.face };
  });
  var out = [], acc = {};
  s.rows.forEach(function (r) {
    var y = Math.ceil(r.i / freq);
    if (!acc[y]) acc[y] = { y: y, coupon: 0, tax: 0, net: 0, cum: 0, face: 0 };
    acc[y].coupon += r.coupon; acc[y].tax += r.tax; acc[y].net += r.net; acc[y].cum = r.cum; acc[y].face += r.face;
  });
  Object.keys(acc).forEach(function (k) { out.push(acc[k]); });
  return out;
}

function render() {
  var out = $("by-out");
  if (!out) return;
  var d = readInputs();
  if (d.face <= 0 || d.price <= 0) {
    out.innerHTML = '<p class="iv-xlink">' + I.esc(t("jsNoResult")) + "</p>";
    return;
  }
  var s = schedule(d);
  var current = d.face * d.coupon / d.price * 100;
  var gap = s.ytmPre - d.coupon * 100;
  var totalReturn = s.net + (d.face - d.price) - s.gainTaxAmt;
  var totalRate = totalReturn / d.price * 100;

  var h = I.verdictHTML(s.ytmNet > s.ytmPre - 0.0001 ? "ok" : "warn", t("resV"), pct(s.ytmNet, 3),
    t("resVBody", { p: won(d.price), f: won(d.face), c: pct(d.coupon * 100, 3),
                    y: nf(d.years, 1), i: nf(d.freq, 0) + t("uTimes") }));

  h += I.kpisHTML([
    { k: t("kYtm"), v: pct(s.ytmPre, 3), sub: t("kYtmSub") },
    { k: t("kYtmNet"), v: pct(s.ytmNet, 3), sub: t("kYtmNetSub"), tone: "key" },
    { k: t("kCurrent"), v: pct(current, 3), sub: t("kCurrentSub") },
    { k: t("kGap"), v: (gap >= 0 ? "+" : "") + pct(gap, 3), sub: t("kGapSub"), tone: gap >= 0 ? "ok" : "bad" },
    { k: t("kInterest"), v: won(s.gross), sub: t("kInterestSub", { v: won(s.C * d.freq) }) },
    { k: t("kInterestNet"), v: won(s.net), sub: t("kInterestNetSub") },
    { k: t("kRedemption"), v: won(d.face), sub: t("kRedemptionSub") },
    { k: t("kTotal"), v: won(totalReturn), sub: t("kTotalSub") },
    { k: t("kTotalRate"), v: pct(totalRate, 2), sub: t("kTotalRateSub") }
  ]);

  var rows = displayRows(s, d.freq).map(function (r) {
    return { cells: [
      { t: nf(r.y, r.y % 1 ? 2 : 0) + t("uYear"), cls: "l" },
      { t: won(r.coupon), cls: "n" }, { t: won(r.tax), cls: "n" },
      { t: won(r.net), cls: "n" }, { t: won(r.cum), cls: "n" },
      { t: r.face ? won(r.face) : "—", cls: "n" }
    ] };
  });
  rows.push({ trCls: "sum", cells: [
    { t: t("maturityRow"), cls: "l" }, { t: won(s.gross), cls: "n" },
    { t: won(s.gross - s.net), cls: "n" }, { t: won(s.net), cls: "n" }, { t: "—", cls: "n" },
    { t: won(d.face), cls: "n" }
  ] });
  h += I.tableHTML({
    caption: t("t1Cap"),
    head: [t("thWhen"), t("thCoupon"), t("thTax"), t("thNet"), t("thCum"), t("thFace")],
    rows: rows
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t1Note")) + "</p>";

  var diffPerYear = (d.face - d.price) / Math.max(0.01, d.years);
  h += I.tableHTML({
    caption: t("t2Cap"),
    rows: [
      { cells: [{ t: t("rCouponPart"), cls: "l" }, { t: won(s.C * d.freq), cls: "n" }] },
      { cells: [{ t: t("rPricePart"), cls: "l" }, { t: (diffPerYear >= 0 ? "+" : "") + won(diffPerYear), cls: "n" }] },
      { trCls: "sum", cells: [{ t: t("rTotalPart"), cls: "l" }, { t: won(s.ytmPre / 100 * d.price), cls: "n" }] }
    ]
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t2Note")) + "</p>";

  h += I.barsHTML(t("kYtm"), [
    { label: t("kYtm"), value: Math.max(0, s.ytmPre), text: pct(s.ytmPre, 2), cls: "ref" },
    { label: t("kYtmNet"), value: Math.max(0, s.ytmNet), text: pct(s.ytmNet, 2), cls: "fair" },
    { label: t("kCurrent"), value: Math.max(0, current), text: pct(current, 2), cls: "market" },
    { label: t("lCoupon"), value: Math.max(0, d.coupon * 100), text: pct(d.coupon * 100, 2), cls: "offer" }
  ], null, "");

  out.innerHTML = h;
  last = { d: d, s: s, current: current, gap: gap, totalReturn: totalReturn, totalRate: totalRate };
}

function syncTax() {
  var type = v("by-taxtype");
  if (RATE_BY_TYPE[type] !== undefined) $("by-taxrate").value = RATE_BY_TYPE[type];
}

function printReport() {
  if (!last) return;
  var d = last.d, s = last.s;
  I.printReport({
    title: t("h1"),
    meta: [t("printDate") + " · " + I.today(),
      t("resVBody", { p: won(d.price), f: won(d.face), c: pct(d.coupon * 100, 3),
                      y: nf(d.years, 1), i: nf(d.freq, 0) + t("uTimes") })],
    verdict: { title: t("kYtmNet") + " " + pct(s.ytmNet, 3), body: t("kYtm") + " " + pct(s.ytmPre, 3) },
    kpis: [
      { k: t("kYtm"), v: pct(s.ytmPre, 3) },
      { k: t("kYtmNet"), v: pct(s.ytmNet, 3) },
      { k: t("kCurrent"), v: pct(last.current, 3) },
      { k: t("kInterestNet"), v: won(s.net) },
      { k: t("kTotal"), v: won(last.totalReturn) },
      { k: t("kTotalRate"), v: pct(last.totalRate, 2) }
    ],
    tables: [{
      caption: t("t1Cap"),
      head: [t("thWhen"), t("thCoupon"), t("thTax"), t("thNet"), t("thCum")],
      rows: displayRows(s, d.freq).map(function (r) {
        return { cells: [{ t: nf(r.y, r.y % 1 ? 2 : 0) + t("uYear"), cls: "l" },
                         { t: won(r.coupon), cls: "n" }, { t: won(r.tax), cls: "n" },
                         { t: won(r.net), cls: "n" }, { t: won(r.cum), cls: "n" }] };
      })
    }],
    inputs: [[t("lFace"), won(d.face)], [t("lPrice"), won(d.price)],
             [t("lCoupon"), pct(d.coupon * 100, 3)], [t("lYears"), nf(d.years, 1)],
             [t("lFreq"), nf(d.freq, 0)], [t("lTaxRate"), pct(d.rate * 100, 1)],
             [t("lGainTax"), d.gainTax ? t("gainTaxOn") : t("gainTaxOff")]]
  });
}

var ids = ["by-face", "by-price", "by-coupon", "by-years", "by-freq", "by-taxrate"];
var run = I.bind(render, ids);
$("by-taxtype").addEventListener("change", function () { syncTax(); render(); });
$("by-gain").addEventListener("change", render);
document.querySelectorAll(".iv-preset").forEach(function (b) {
  b.addEventListener("click", function () {
    document.querySelectorAll(".iv-preset").forEach(function (x) { x.classList.remove("is-on"); });
    b.classList.add("is-on");
    var ds = b.dataset;
    $("by-face").value = ds.face || "10000";
    $("by-price").value = ds.price || "9800";
    $("by-coupon").value = ds.coupon || "3";
    $("by-years").value = ds.years || "3";
    $("by-freq").value = ds.freq || "2";
    $("by-taxtype").value = ds.taxtype || "interest";
    syncTax(); render();
  });
});
$("iv-print-btn").addEventListener("click", function () { I.printPage(printReport); });
$("iv-copy-btn").addEventListener("click", function () { I.copyText(I.plainFrom($("by-out")), t("jsCopied")); });
$("iv-reset-btn").addEventListener("click", function () {
  $("by-face").value = "10000"; $("by-price").value = "9820"; $("by-coupon").value = "3.0";
  $("by-years").value = "3"; $("by-freq").value = "2"; $("by-taxtype").value = "interest";
  $("by-gain").value = "0"; syncTax(); render();
});
window.addEventListener("beforeprint", printReport);
syncTax();
render();
if (last) printReport();
})();
