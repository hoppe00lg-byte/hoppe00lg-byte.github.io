/* =========================================================
   INVESTMENT LAB — 주식 평단가·물타기 (stock-avg.html)
   · 기존 보유 + 추가 매수(최대 6건) → 새 평단가·총 투자금·회복 상승률
   · 첫 번째 추가 매수 줄과 슬라이더를 양방향으로 연결합니다.
   · 입력값은 브라우저 안에서만 계산합니다.
   ========================================================= */
(function () {
"use strict";
var I = IV, $ = I.$, t = I.t, num = I.num, won = I.won, nf = I.nf, pct = I.pct;
var last = null;

function v(id) { var n = $(id); return n ? n.value : ""; }
function nv(id) { return num(v(id)); }

function rows() {
  var out = [];
  document.querySelectorAll("#av-rows .iv-row").forEach(function (row) {
    var p = row.querySelector("input[id^='av-p']");
    var q = row.querySelector("input[id^='av-q']");
    if (!p || !q) return;
    out.push({ p: num(p.value), q: num(q.value), el: row });
  });
  return out;
}

function readInputs() {
  return {
    avg: nv("av-avg"),
    hold: nv("av-hold"),
    now: nv("av-now"),
    tavg: nv("av-tavg"),
    tprice: nv("av-tprice"),
    rows: rows().filter(function (r) { return r.p > 0 && r.q > 0; })
  };
}

function render() {
  var out = $("av-out");
  if (!out) return;
  var d = readInputs();
  if (d.avg <= 0 || d.hold <= 0) {
    out.innerHTML = '<p class="iv-xlink">' + I.esc(t("jsNoResult")) + "</p>";
    return;
  }
  var baseCost = d.avg * d.hold;
  var accQty = d.hold, accCost = baseCost, accAvg = d.avg;
  var steps = [{ label: t("rowBase"), p: d.avg, q: d.hold, added: 0, qty: accQty, avg: accAvg }];
  d.rows.forEach(function (r, i) {
    accQty += r.q; accCost += r.p * r.q; accAvg = accCost / accQty;
    steps.push({ label: t("rowExtra", { n: i + 1 }), p: r.p, q: r.q, added: r.p * r.q, qty: accQty, avg: accAvg });
  });
  var addedCost = accCost - baseCost;
  var delta = accAvg - d.avg;
  var deltaPct = d.avg > 0 ? delta / d.avg * 100 : 0;
  var recover = (d.now > 0 && accAvg > d.now) ? (accAvg / d.now - 1) * 100 : 0;
  var pnl = d.now > 0 ? (d.now - accAvg) * accQty : 0;

  var tone = d.rows.length === 0 ? "warn" : (delta < 0 ? "ok" : "warn");
  var head = d.rows.length === 0 ? t("resSame")
    : t(delta < 0 ? "resDown" : "resUp", { v: won(Math.abs(delta)) });

  var h = I.verdictHTML(tone, t("resV"), head,
    t("resBody", { h: nf(d.hold, 0), a: nf(accQty - d.hold, 0), t: nf(accQty, 0), i: won(accCost) }));

  h += I.kpisHTML([
    { k: t("kNewAvg"), v: won(accAvg), sub: t("kNewAvgSub"), tone: "key" },
    { k: t("kChange"), v: (delta >= 0 ? "+" : "") + won(delta) + " (" + pct(deltaPct) + ")", sub: t("kChangeSub", { v: won(d.avg) }), tone: delta < 0 ? "ok" : "" },
    { k: t("kTotalQty"), v: nf(accQty, 0) + t("uShare"), sub: t("kTotalQtySub") },
    { k: t("kInvest"), v: won(accCost), sub: t("kInvestSub", { a: won(baseCost), b: won(addedCost) }) },
    { k: t("kRecover"), v: d.now > 0 ? pct(recover) : "—", sub: t("kRecoverSub", { p: won(d.now) }) },
    { k: t("kPnl"), v: d.now > 0 ? (pnl >= 0 ? "+" : "") + won(pnl) : "—", sub: t("kPnlSub"), tone: pnl >= 0 ? "ok" : "bad" }
  ]);

  h += I.tableHTML({
    caption: t("t1Cap"),
    head: [t("thStep"), t("thPrice"), t("thQty"), t("thAdded"), t("thAvg"), t("thTotal")],
    rows: steps.map(function (s, i) {
      return { trCls: i === steps.length - 1 && steps.length > 1 ? "sum" : "", cells: [
        { t: s.label, cls: "l" }, { t: won(s.p), cls: "n" }, { t: nf(s.q, 0), cls: "n" },
        { t: s.added ? won(s.added) : "—", cls: "n" }, { t: won(s.avg), cls: "n" }, { t: nf(s.qty, 0), cls: "n" }
      ] };
    })
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t1Note")) + "</p>";

  /* 목표 평단가 필요 수량 */
  var needQ = 0, needAmt = 0, reachable = false;
  if (d.tavg > 0 && d.tprice > 0 && d.tavg < accAvg && d.tprice < d.tavg) {
    needQ = accQty * (accAvg - d.tavg) / (d.tavg - d.tprice);
    needAmt = needQ * d.tprice;
    reachable = true;
  }
  h += I.tableHTML({
    caption: t("t2Cap"),
    rows: [
      { cells: [{ t: t("lTargetAvg"), cls: "l" }, { t: won(d.tavg), cls: "n" }] },
      { cells: [{ t: t("lTargetPrice"), cls: "l" }, { t: won(d.tprice), cls: "n" }] },
      { trCls: "sum", cells: [{ t: t("thNeedQty"), cls: "l" }, { t: reachable ? nf(Math.ceil(needQ), 0) + t("uShare") : "—", cls: "n" }] },
      { cells: [{ t: t("thNeedAmt"), cls: "l" }, { t: reachable ? won(needAmt) : "—", cls: "n" }] }
    ]
  });
  h += '<p class="iv-hint" style="margin:6px 0 14px">' + I.esc(t("t2Note")) + "</p>";

  h += I.barsHTML(t("chTitle"), steps.map(function (s, i) {
    return { label: s.label, value: s.avg, text: won(s.avg), cls: i === 0 ? "ref" : (i === steps.length - 1 ? "fair" : "") };
  }), Math.max.apply(null, steps.map(function (s) { return s.avg; })), t("chNote"));

  out.innerHTML = h;
  last = { d: d, avg: accAvg, qty: accQty, cost: accCost, delta: delta, deltaPct: deltaPct,
           recover: recover, pnl: pnl, steps: steps, needQ: needQ, needAmt: needAmt, reachable: reachable };
}

/* 슬라이더 ↔ 1번째 줄 */
function syncSliderToRow() {
  var avg = nv("av-avg") || 1;
  var hold = nv("av-hold") || 1;
  var sp = $("av-sl-price"), sq = $("av-sl-qty");
  if (sp) {
    sp.min = String(Math.round(avg * 0.7));
    sp.max = String(Math.round(avg * 1.3));
    sp.step = String(Math.max(1, Math.round(avg / 1000)));
  }
  if (sq) {
    sq.min = String(Math.max(1, Math.round(hold * 0.1)));
    sq.max = String(Math.max(2, Math.round(hold * 3)));
    sq.step = "1";
  }
  var p1 = $("av-p1"), q1 = $("av-q1");
  if (sp && p1 && +p1.value > 0) sp.value = p1.value;
  if (sq && q1 && +q1.value > 0) sq.value = q1.value;
  var po = $("av-sl-price-out"), qo = $("av-sl-qty-out");
  if (po) po.textContent = won(num(sp ? sp.value : (p1 ? p1.value : 0)));
  if (qo) qo.textContent = nf(num(sq ? sq.value : (q1 ? q1.value : 0)), 0) + t("uShare");
}

function addRow() {
  var box = $("av-rows");
  var count = box.querySelectorAll(".iv-row").length;
  if (count >= 6) return;
  var html = '<div class="iv-row"><span class="iv-row-n">' + (count + 1) + "</span>" +
    '<div class="iv-inw"><input type="number" id="av-p' + (count + 1) + '" step="1" min="0" inputmode="numeric" placeholder="' +
    I.esc(t("rowPrice")) + '" aria-label="' + I.esc(t("rowPrice")) + '" autocomplete="off"></div>' +
    '<div class="iv-inw"><input type="number" id="av-q' + (count + 1) + '" step="1" min="0" inputmode="numeric" placeholder="' +
    I.esc(t("rowQty")) + '" aria-label="' + I.esc(t("rowQty")) + '" autocomplete="off"></div>' +
    '<button class="iv-row-del" type="button" aria-label="' + I.esc(t("delRow")) + '">×</button></div>';
  box.insertAdjacentHTML("beforeend", html);
  bindRow(box.lastElementChild);
  if (count + 1 >= 6) $("av-add").disabled = true;
}

function bindRow(row) {
  row.querySelectorAll("input").forEach(function (inp) {
    inp.addEventListener("input", function () {
      if (inp.id === "av-p1" || inp.id === "av-q1") syncSliderToRow();
      render();
    });
  });
  var del = row.querySelector(".iv-row-del");
  if (del) del.addEventListener("click", function () {
    var box = $("av-rows");
    if (box.querySelectorAll(".iv-row").length <= 1) { row.querySelectorAll("input").forEach(function (i) { i.value = ""; }); }
    else row.remove();
    $("av-add").disabled = false;
    renumber();
    render();
  });
}

function renumber() {
  var i = 1;
  document.querySelectorAll("#av-rows .iv-row").forEach(function (row) {
    var p = row.querySelector("input[id^='av-p']"), q = row.querySelector("input[id^='av-q']");
    if (p) p.id = "av-p" + i;
    if (q) q.id = "av-q" + i;
    row.querySelector(".iv-row-n").textContent = i;
    i++;
  });
}

function printReport() {
  if (!last) return;
  var d = last.d;
  I.printReport({
    title: t("h1"),
    meta: [t("printDate") + " · " + I.today(),
      t("lAvg") + " " + won(d.avg) + " · " + t("lHold") + " " + nf(d.hold, 0)],
    verdict: { title: t("kNewAvg") + " " + won(last.avg), body: t("resBody", {
      h: nf(d.hold, 0), a: nf(last.qty - d.hold, 0), t: nf(last.qty, 0), i: won(last.cost) }) },
    kpis: [
      { k: t("kNewAvg"), v: won(last.avg) },
      { k: t("kChange"), v: (last.delta >= 0 ? "+" : "") + won(last.delta) },
      { k: t("kInvest"), v: won(last.cost) },
      { k: t("kRecover"), v: d.now > 0 ? pct(last.recover) : "—" }
    ],
    tables: [{
      caption: t("t1Cap"),
      head: [t("thStep"), t("thPrice"), t("thQty"), t("thAvg")],
      rows: last.steps.map(function (s) {
        return { cells: [{ t: s.label, cls: "l" }, { t: won(s.p), cls: "n" },
                         { t: nf(s.q, 0), cls: "n" }, { t: won(s.avg), cls: "n" }] };
      })
    }],
    inputs: [[t("lAvg"), won(d.avg)], [t("lHold"), nf(d.hold, 0)],
             [t("lPriceNow"), d.now ? won(d.now) : "—"],
             [t("lTargetAvg"), won(d.tavg)], [t("lTargetPrice"), won(d.tprice)]]
  });
}

document.querySelectorAll("#av-rows .iv-row").forEach(bindRow);
var run = I.bind(function () { syncSliderToRow(); render(); },
  ["av-avg", "av-hold", "av-now", "av-tavg", "av-tprice"]);
$("av-sl-price").addEventListener("input", function () {
  if ($("av-p1")) $("av-p1").value = this.value;
  syncSliderToRow(); render();
});
$("av-sl-qty").addEventListener("input", function () {
  if ($("av-q1")) $("av-q1").value = this.value;
  syncSliderToRow(); render();
});
$("av-add").addEventListener("click", addRow);
$("iv-print-btn").addEventListener("click", function () { I.printPage(printReport); });
$("iv-copy-btn").addEventListener("click", function () { I.copyText(I.plainFrom($("av-out")), t("jsCopied")); });
$("iv-reset-btn").addEventListener("click", function () {
  $("av-avg").value = "100000"; $("av-hold").value = "100"; $("av-now").value = "80000";
  $("av-tavg").value = "90000"; $("av-tprice").value = "70000";
  var box = $("av-rows");
  box.querySelectorAll(".iv-row").forEach(function (row, i) {
    var p = row.querySelector("input[id^='av-p']"), q = row.querySelector("input[id^='av-q']");
    if (p) p.value = i === 0 ? "80000" : "";
    if (q) q.value = i === 0 ? "100" : "";
  });
  syncSliderToRow(); render();
});
window.addEventListener("beforeprint", printReport);
syncSliderToRow();
render();
if (last) printReport();
})();
