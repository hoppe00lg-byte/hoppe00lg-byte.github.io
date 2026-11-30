/* =========================================================
   INVESTMENT LAB — 통합 허브 (investment.html)
   · 투자금·기간·주식·채권 비중과 기대수익률로 기간 후 자산을 단순 복리로 가늠합니다.
   · 정확한 계산은 각 계산기 페이지에서 합니다.
   · 입력값은 브라우저 안에서만 계산합니다.
   ========================================================= */
(function () {
"use strict";
var I = IV, $ = I.$, t = I.t, num = I.num, won = I.won, nf = I.nf, pct = I.pct;
var last = null;

function v(id) { var n = $(id); return n ? n.value : ""; }
function nv(id) { return num(v(id)); }

function render() {
  var out = $("hq-out");
  if (!out) return;
  var amount = nv("hq-amount"), years = Math.max(1, Math.min(60, Math.round(nv("hq-years"))));
  var sw = Math.max(0, Math.min(100, nv("hq-stock")));
  var sr = nv("hq-sret"), br = nv("hq-bret");
  var wS = sw / 100, wB = 1 - wS;
  var r = (wS * sr + wB * br) / 100;
  var fvS = amount * wS * Math.pow(1 + sr / 100, years);
  var fvB = amount * wB * Math.pow(1 + br / 100, years);
  var fv = fvS + fvB;
  last = { amount: amount, years: years, r: r, fv: fv, wS: wS, sr: sr, br: br };

  var gain = fv - amount;
  var gainPct = amount > 0 ? gain / amount * 100 : 0;
  out.innerHTML = I.kpisHTML([
    { k: t("qKpiAsset", { y: nf(years, 0) }), v: won(fv), sub: t("qResultSub", { r: pct(r * 100, 2) }), tone: "key" },
    { k: t("qKpiGain"), v: (gain >= 0 ? "+" : "") + won(gain) + " (" + pct(gainPct) + ")", tone: gain >= 0 ? "ok" : "bad" },
    { k: t("qKpiStock"), v: won(fvS), sub: pct(wS * 100, 0) + " · " + t("qStockRet") },
    { k: t("qKpiBond"), v: won(fvB), sub: pct(wB * 100, 0) + " · " + t("qBondRet") }
  ]);
}

function printReport() {
  if (!last) return;
  I.printReport({
    title: $("main").querySelector("h1").textContent.trim(),
    meta: [t("printDate") + " · " + I.today()],
    verdict: { title: t("qResult", { y: nf(last.years, 0), v: won(last.fv) }) },
    kpis: [
      { k: t("qAmount"), v: won(last.amount) },
      { k: t("qYears"), v: nf(last.years, 0) },
      { k: t("qStock"), v: pct(last.wS * 100, 0) },
      { k: t("kExpRet"), v: pct(last.r * 100, 2) }
    ]
  });
}

var ids = ["hq-amount", "hq-years", "hq-stock", "hq-sret", "hq-bret"];
I.bind(render, ids);
var pb = $("iv-print-btn");
if (pb) pb.addEventListener("click", function () { I.printPage(printReport); });
var cb = $("iv-copy-btn");
if (cb) cb.addEventListener("click", function () { I.copyText(I.plainFrom($("hq-out")), t("jsCopied")); });
var rb = $("iv-reset-btn");
if (rb) rb.addEventListener("click", function () {
  $("hq-amount").value = "10000000"; $("hq-years").value = "10"; $("hq-stock").value = "60";
  $("hq-sret").value = "7.0"; $("hq-bret").value = "3.5"; render();
});
window.addEventListener("beforeprint", printReport);
render();
if (last) printReport();
})();
