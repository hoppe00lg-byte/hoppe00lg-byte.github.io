/* =========================================================
   INVESTMENT LAB — 주식·채권·현금 자산배분 (portfolio.html)
   · 비중·월 적립·기간·기대수익률·변동성으로 기대수익과 위험, 3가지 시나리오,
     -30% 충격 스트레스 테스트, 리밸런싱 금액을 계산합니다.
   · 입력값은 브라우저 안에서만 계산합니다.
   ========================================================= */
(function () {
"use strict";
var I = IV, $ = I.$, t = I.t, num = I.num, won = I.won, nf = I.nf, pct = I.pct;
var last = null;

function v(id) { var n = $(id); return n ? n.value : ""; }
function nv(id) { return num(v(id)); }

function readInputs() {
  var s = nv("pf-sw"), b = nv("pf-bw"), c = nv("pf-cw");
  var sum = s + b + c;
  if (sum <= 0) { s = 60; b = 30; c = 10; sum = 100; }
  return {
    amount: nv("pf-amount"), monthly: nv("pf-monthly"),
    years: Math.max(1, Math.min(50, Math.round(nv("pf-years")))),
    wS: s / sum, wB: b / sum, wC: c / sum,
    expS: nv("pf-exps") / 100, expB: nv("pf-expb") / 100, expC: nv("pf-expc") / 100,
    volS: nv("pf-vols") / 100, volB: nv("pf-volb") / 100, volC: nv("pf-volc") / 100,
    nowS: nv("pf-nows"), nowB: nv("pf-nowb"), nowC: nv("pf-nowc")
  };
}

function path(amount, monthly, years, r) {
  var bal = amount, pts = [{ x: 0, y: amount }], rows = [];
  for (var y = 1; y <= years; y++) {
    bal = (bal + monthly * 12) * (1 + r);
    pts.push({ x: y, y: bal });
    rows.push({ y: y, paid: amount + monthly * 12 * y, bal: bal });
  }
  return { pts: pts, rows: rows, final: bal };
}

function render() {
  var out = $("pf-out");
  if (!out) return;
  var d = readInputs();
  if (d.amount < 0 || d.years < 1) {
    out.innerHTML = '<p class="iv-xlink">' + I.esc(t("jsNoResult")) + "</p>";
    return;
  }
  var exp = d.wS * d.expS + d.wB * d.expB + d.wC * d.expC;
  var vol = Math.sqrt(Math.pow(d.wS * d.volS, 2) + Math.pow(d.wB * d.volB, 2) + Math.pow(d.wC * d.volC, 2));
  var ratio = vol > 0 ? exp / vol : 0;
  var rUp = exp + vol * 0.5, rDown = exp - vol * 0.5;
  var base = path(d.amount, d.monthly, d.years, exp);
  var up = path(d.amount, d.monthly, d.years, rUp);
  var down = path(d.amount, d.monthly, d.years, rDown);
  var paid = d.amount + d.monthly * 12 * d.years;

  var h = I.verdictHTML(exp > 0 ? "ok" : "warn", t("resV", { y: nf(d.years, 0) }), won(base.final),
    t("resVBody", { amt: won(d.amount), m: won(d.monthly),
                    s: pct(d.wS * 100, 0), b: pct(d.wB * 100, 0), c: pct(d.wC * 100, 0) }));

  h += I.kpisHTML([
    { k: t("kExpRet"), v: pct(exp * 100, 2), sub: t("kExpRetSub"), tone: "key" },
    { k: t("kVol"), v: pct(vol * 100, 2), sub: t("kVolSub") },
    { k: t("kRatio"), v: nf(ratio, 2), sub: t("kRatioSub") },
    { k: t("kUp", { y: nf(d.years, 0) }), v: won(up.final), sub: t("kUpSub"), tone: "ok" },
    { k: t("kBase", { y: nf(d.years, 0) }), v: won(base.final), sub: t("kBaseSub") },
    { k: t("kDown", { y: nf(d.years, 0) }), v: won(down.final), sub: t("kDownSub"), tone: "bad" },
    { k: t("kPaid"), v: won(paid), sub: t("kPaidSub") },
    { k: t("kGain"), v: won(base.final - paid), sub: t("kGainSub"), tone: base.final >= paid ? "ok" : "bad" }
  ]);

  h += I.lineChart({
    title: t("chTitle"),
    sub: t("kExpRet") + " " + pct(exp * 100, 2) + " · " + t("kVol") + " " + pct(vol * 100, 2),
    series: [
      { name: t("chUp"), color: "#1f7a4d", points: up.pts, width: 1.6, dash: true },
      { name: t("chBase"), color: "#b3261e", points: base.pts, width: 2.4 },
      { name: t("chDown"), color: "#4a4f57", points: down.pts, width: 1.6, dash: true }
    ],
    legend: true,
    fmtY: function (y) { return I.wonShort(y); },
    fmtX: function (x) { return nf(x, 0); },
    xTicks: (function () {
      var ticks = [], step = Math.max(1, Math.ceil(d.years / 6));
      for (var i = 0; i <= d.years; i += step) ticks.push(i);
      return ticks;
    })(),
    note: t("chNote"),
    height: 250
  });

  h += I.tableHTML({
    caption: t("t1Cap"),
    head: [t("thYear"), t("thPaid"), t("thDown"), t("thBase"), t("thUp")],
    rows: base.rows.map(function (r, i) {
      return { cells: [
        { t: nf(r.y, 0), cls: "l" }, { t: won(r.paid), cls: "n" },
        { t: won(down.rows[i].bal), cls: "n" }, { t: won(r.bal), cls: "n" }, { t: won(up.rows[i].bal), cls: "n" }
      ] };
    })
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t1Note")) + "</p>";

  /* 스트레스 테스트: 첫해 주식 -30%, 채권 -5%, 현금 0% */
  var rShock = d.wS * (-0.30) + d.wB * (-0.05) + d.wC * 0;
  var preShock = d.amount + d.monthly * 12;
  var postShock = preShock * (1 + rShock);
  var loss = preShock - postShock;
  var recoverNeed = postShock > 0 ? (preShock / postShock - 1) * 100 : 0;
  var recoverYears = null;
  if (exp > 0 && postShock > 0) recoverYears = Math.log(preShock / postShock) / Math.log(1 + exp);
  var after5Stress = postShock, after5Base = preShock;
  for (var y = 2; y <= 5; y++) {
    after5Stress = (after5Stress + d.monthly * 12) * (1 + exp);
    after5Base = (after5Base + d.monthly * 12) * (1 + exp);
  }
  var srows = [
    { cells: [{ t: t("rShockValue"), cls: "l" }, { t: won(postShock), cls: "n" }] },
    { cells: [{ t: t("rShockLoss"), cls: "l" }, { t: "−" + won(loss), cls: "n" }] },
    { cells: [{ t: t("rRecoverNeed"), cls: "l" }, { t: pct(recoverNeed), cls: "n" }] },
    { cells: [{ t: t("rRecoverYears"), cls: "l" },
              { t: recoverYears === null ? t("rNever") : nf(recoverYears, 1) + t("uYear"), cls: "n" }] },
    { cells: [{ t: t("rAfter5"), cls: "l" }, { t: won(after5Stress), cls: "n" }] },
    { cells: [{ t: t("rAfter5Base"), cls: "l" }, { t: won(after5Base), cls: "n" }] },
    { trCls: "hl", cells: [{ t: t("rGap"), cls: "l" }, { t: won(after5Base - after5Stress), cls: "n" }] }
  ];
  h += I.tableHTML({ caption: t("t2Cap"), head: ["", t("jsSum")], rows: srows.map(function (r) {
    return { trCls: r.trCls, cells: [r.cells[0], { t: r.cells[1].t, cls: "n" }] };
  }) });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t2Note")) + "</p>";

  /* 리밸런싱 */
  var rebal = null;
  var totalNow = d.nowS + d.nowB + d.nowC;
  if (totalNow > 0) {
    var tgt = [totalNow * d.wS, totalNow * d.wB, totalNow * d.wC];
    var now = [d.nowS, d.nowB, d.nowC];
    var names = [t("aStock"), t("aBond"), t("aCash")];
    rebal = names.map(function (n, i) { return { name: n, now: now[i], target: tgt[i], trade: tgt[i] - now[i] }; });
    h += I.tableHTML({
      caption: t("t3Cap"),
      head: [t("thAsset"), t("thNow"), t("thTarget"), t("thTrade")],
      rows: rebal.map(function (r) {
        return { cells: [
          { t: r.name, cls: "l" }, { t: won(r.now), cls: "n" }, { t: won(r.target), cls: "n" },
          { t: (r.trade >= 0 ? "+" : "") + won(r.trade), cls: "n" }
        ] };
      })
    });
    h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t3Note")) + "</p>";
  }

  out.innerHTML = h;
  last = { d: d, exp: exp, vol: vol, ratio: ratio, base: base, up: up, down: down, paid: paid,
           rShock: rShock, preShock: preShock, postShock: postShock, loss: loss,
           recoverNeed: recoverNeed, recoverYears: recoverYears,
           after5Stress: after5Stress, after5Base: after5Base, rebal: rebal };
}

function printReport() {
  if (!last) return;
  var d = last.d;
  I.printReport({
    title: t("h1"),
    meta: [t("printDate") + " · " + I.today(),
      t("resVBody", { amt: won(d.amount), m: won(d.monthly),
                      s: pct(d.wS * 100, 0), b: pct(d.wB * 100, 0), c: pct(d.wC * 100, 0) })],
    verdict: { title: t("kBase", { y: nf(d.years, 0) }) + " " + won(last.base.final),
               body: t("kExpRet") + " " + pct(last.exp * 100, 2) + " · " + t("kVol") + " " + pct(last.vol * 100, 2) },
    kpis: [
      { k: t("kExpRet"), v: pct(last.exp * 100, 2) },
      { k: t("kVol"), v: pct(last.vol * 100, 2) },
      { k: t("kUp", { y: nf(d.years, 0) }), v: won(last.up.final) },
      { k: t("kBase", { y: nf(d.years, 0) }), v: won(last.base.final) },
      { k: t("kDown", { y: nf(d.years, 0) }), v: won(last.down.final) },
      { k: t("kPaid"), v: won(last.paid) }
    ],
    tables: [{
      caption: t("t1Cap"),
      head: [t("thYear"), t("thPaid"), t("thDown"), t("thBase"), t("thUp")],
      rows: last.base.rows.map(function (r, i) {
        return { cells: [{ t: nf(r.y, 0), cls: "l" }, { t: won(r.paid), cls: "n" },
                         { t: won(last.down.rows[i].bal), cls: "n" }, { t: won(r.bal), cls: "n" },
                         { t: won(last.up.rows[i].bal), cls: "n" }] };
      })
    }, {
      caption: t("t2Cap"),
      head: [t("thAsset"), t("jsSum")],
      rows: [
        { cells: [{ t: t("rShockValue"), cls: "l" }, { t: won(last.postShock), cls: "n" }] },
        { cells: [{ t: t("rShockLoss"), cls: "l" }, { t: won(last.loss), cls: "n" }] },
        { cells: [{ t: t("rRecoverNeed"), cls: "l" }, { t: pct(last.recoverNeed), cls: "n" }] },
        { cells: [{ t: t("rRecoverYears"), cls: "l" },
                  { t: last.recoverYears === null ? t("rNever") : nf(last.recoverYears, 1) + t("uYear"), cls: "n" }] }
      ]
    }],
    inputs: [[t("lAmount"), won(d.amount)], [t("lMonthly"), won(d.monthly)],
             [t("lYears"), nf(d.years, 0)],
             [t("lStockW"), pct(d.wS * 100, 0)], [t("lBondW"), pct(d.wB * 100, 0)],
             [t("lCashW"), pct(d.wC * 100, 0)],
             [t("lExpStock"), pct(d.expS * 100, 1)], [t("lExpBond"), pct(d.expB * 100, 1)],
             [t("lVolStock"), pct(d.volS * 100, 1)], [t("lVolBond"), pct(d.volB * 100, 1)]]
  });
}

var ids = ["pf-amount", "pf-monthly", "pf-years", "pf-sw", "pf-bw", "pf-cw",
           "pf-exps", "pf-expb", "pf-expc", "pf-vols", "pf-volb", "pf-volc",
           "pf-nows", "pf-nowb", "pf-nowc"];
I.bind(render, ids);
$("iv-print-btn").addEventListener("click", function () { I.printPage(printReport); });
$("iv-copy-btn").addEventListener("click", function () { I.copyText(I.plainFrom($("pf-out")), t("jsCopied")); });
$("iv-reset-btn").addEventListener("click", function () {
  $("pf-amount").value = "10000000"; $("pf-monthly").value = "300000"; $("pf-years").value = "10";
  $("pf-sw").value = "60"; $("pf-bw").value = "30"; $("pf-cw").value = "10";
  $("pf-exps").value = "7.0"; $("pf-expb").value = "3.5"; $("pf-expc").value = "2.5";
  $("pf-vols").value = "18"; $("pf-volb").value = "5"; $("pf-volc").value = "0.5";
  $("pf-nows").value = ""; $("pf-nowb").value = ""; $("pf-nowc").value = "";
  render();
});
window.addEventListener("beforeprint", printReport);
render();
if (last) printReport();
})();
