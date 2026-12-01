/* =========================================================
   INSIGHT BRIEF — 경쟁사 가격·수수료·마진 시뮬레이터 (seller-margin.html)
   서버 없이 브라우저에서 계산합니다.
   · 부가세 포함 판매가 → 공급가(÷1.1) · 매입가도 매입세액 공제
   · 플랫폼 수수료는 결제액 기준 · 광고비는 판매가 비율
   · 출력: 경쟁사 원가 상한 / 목표 마진별 권장가 / 손익분기 ROAS / 할인율별 순수익
   ========================================================= */
(function () {
  "use strict";

  var LANG = (function () {
    var l = (document.documentElement.getAttribute("lang") || "ko").toLowerCase();
    if (l.indexOf("zh") === 0) return "zh";
    if (l.indexOf("ja") === 0) return "ja";
    if (l.indexOf("en") === 0) return "en";
    return "ko";
  })();

  var T = {
    ko: {
      need: "경쟁사 판매가와 매입가를 넣어 주세요.",
      sum: function (d) { return "판매가 " + d.price + " · 수수료 " + d.fee + (d.flat ? " + " + d.flat : "") + " · 광고 " + d.ad + "%"; },
      feeLabel: "수수료",
      flatNone: "건당 정액 없음",
      flatLabel: "건당 정액",
      basis: function (d) {
        return d.price + " 기준으로 같은 매입가·배송비·광고비를 쓰면 한 개에 " + d.net + "(" + d.margin + ")이 남습니다. 경쟁사 매입가가 " + d.ceiling + "을 넘으면 그 가격에서는 손해입니다.";
      },
      targetHead: ["목표 마진", "필요 판매가", "경쟁사가 대비", "그 가격의 순이익"],
      discountHead: ["할인율", "판매가", "한 개 순이익", "마진율", "필요 판매량"],
      matchRow: "최저가 대응",
      impossible: "불가",
      higher: "높음",
      lower: "낮음",
      same: "같음",
      times: "배",
      roasNote: function (d) {
        if (!d.breakEven) return "지금 조건에서는 광고비를 0으로 둬도 한 개당 이익이 없습니다. 원가·수수료·배송비를 먼저 손봐야 합니다.";
        if (!d.nowRoas) return "광고비율이 0이면 ROAS를 따로 볼 필요가 없습니다. 손익분기 ROAS는 " + d.breakEven + "배입니다.";
        if (d.nowRoas > d.breakEven) {
          return "지금 광고비율 " + d.ad + "%는 ROAS " + d.nowRoas + "배로, 손익분기 " + d.breakEven + "배보다 여유가 있습니다. 건당 광고비를 " + d.adCap + "까지 써도 본전이고, 지금은 " + d.adSpend + "을 쓰고 있습니다.";
        }
        if (Math.abs(d.nowRoas - d.breakEven) < 0.05) {
          return "지금 광고비율 " + d.ad + "%는 ROAS " + d.nowRoas + "배로 손익분기와 거의 같습니다. 광고로 남는 것이 없는 상태입니다.";
        }
        return "지금 광고비율 " + d.ad + "%는 ROAS " + d.nowRoas + "배로 손익분기 " + d.breakEven + "배보다 낮습니다. 이 상태로는 광고로 팔수록 손해입니다. 건당 광고비를 " + d.adCap + " 아래로 줄이거나 판매가를 올려야 합니다.";
      },
      discMore: function (m) { return m === null ? "불가" : m + "배"; },
      noteDisc: "필요 판매량은 같은 이익을 내는 데 필요한 판매량 배수입니다. 2배면 두 배를 팔아야 지금과 같은 이익이 남습니다."
    },

    en: {
      need: "Enter the competitor price and your cost first.",
      sum: function (d) { return "Price " + d.price + " · Fee " + d.fee + (d.flat ? " + " + d.flat : "") + " · Ads " + d.ad + "%"; },
      feeLabel: "Fee",
      flatNone: "no flat fee",
      flatLabel: "flat fee",
      basis: function (d) {
        return "At " + d.price + ", with the same cost, shipping and ad rate, you keep " + d.net + " per unit (" + d.margin + "). A competitor paying more than " + d.ceiling + " for the goods loses money at this price.";
      },
      targetHead: ["Target margin", "Price needed", "vs competitor", "Profit there"],
      discountHead: ["Discount", "Price", "Profit per unit", "Margin", "Units needed"],
      matchRow: "Match lowest",
      impossible: "not reachable",
      higher: "higher",
      lower: "lower",
      same: "same",
      times: "×",
      roasNote: function (d) {
        if (!d.breakEven) return "On these numbers there is no profit per unit even with zero ad spend. Fix cost, fees or shipping first.";
        if (!d.nowRoas) return "With no ad spend there is nothing to break even. Break-even ROAS is " + d.breakEven + "×.";
        if (d.nowRoas > d.breakEven) {
          return "Your " + d.ad + "% ad rate equals a ROAS of " + d.nowRoas + "×, above the " + d.breakEven + "× break-even. You can spend up to " + d.adCap + " per order on ads and still break even; you are spending " + d.adSpend + ".";
        }
        if (Math.abs(d.nowRoas - d.breakEven) < 0.05) {
          return "Your " + d.ad + "% ad rate equals a ROAS of " + d.nowRoas + "×, right at break-even. Ads add nothing here.";
        }
        return "Your " + d.ad + "% ad rate equals a ROAS of " + d.nowRoas + "×, below the " + d.breakEven + "× break-even. Every ad-driven sale loses money. Cut ad cost per order below " + d.adCap + " or raise the price.";
      },
      discMore: function (m) { return m === null ? "not reachable" : m + "×"; },
      noteDisc: "Units needed is the multiple you must sell to earn the same profit. At 2× you have to sell twice as many for the same money."
    },

    zh: {
      need: "请先填写竞争价与进货价。",
      sum: function (d) { return "售价 " + d.price + " · 佣金 " + d.fee + (d.flat ? " + " + d.flat : "") + " · 广告 " + d.ad + "%"; },
      feeLabel: "佣金",
      flatNone: "无固定费用",
      flatLabel: "固定费用",
      basis: function (d) {
        return "以 " + d.price + " 出售，按同样的进货价、运费和广告比例，每件剩 " + d.net + "（" + d.margin + "）。竞争者进货价若高于 " + d.ceiling + "，在这个价格就是亏损。";
      },
      targetHead: ["目标利润率", "所需售价", "与竞争者比较", "该价利润"],
      discountHead: ["折扣", "售价", "单件利润", "利润率", "所需销量"],
      matchRow: "对标最低价",
      impossible: "无法达到",
      higher: "更高",
      lower: "更低",
      same: "相同",
      times: "倍",
      roasNote: function (d) {
        if (!d.breakEven) return "当前条件下即使广告费为零，每件也没有利润。先调整成本、佣金或运费。";
        if (!d.nowRoas) return "广告比例为 0 时无需单独看 ROAS。保本 ROAS 为 " + d.breakEven + " 倍。";
        if (d.nowRoas > d.breakEven) {
          return "当前广告比例 " + d.ad + "% 相当于 ROAS " + d.nowRoas + " 倍，高于保本 " + d.breakEven + " 倍，仍有空间。每单广告费可用到 " + d.adCap + "，目前为 " + d.adSpend + "。";
        }
        if (Math.abs(d.nowRoas - d.breakEven) < 0.05) {
          return "当前广告比例 " + d.ad + "% 相当于 ROAS " + d.nowRoas + " 倍，正好在保本点，广告没有带来利润。";
        }
        return "当前广告比例 " + d.ad + "% 相当于 ROAS " + d.nowRoas + " 倍，低于保本 " + d.breakEven + " 倍。这样投广告，卖得越多亏得越多。请把每单广告费降到 " + d.adCap + " 以内，或提高售价。";
      },
      discMore: function (m) { return m === null ? "无法达到" : m + " 倍"; },
      noteDisc: "所需销量是拿到同样利润需要卖出的倍数。2 倍意味着要多卖一倍才能维持现在的利润。"
    },

    ja: {
      need: "競合価格と仕入価格を入力してください。",
      sum: function (d) { return "販売価格 " + d.price + " · 手数料 " + d.fee + (d.flat ? " + " + d.flat : "") + " · 広告 " + d.ad + "%"; },
      feeLabel: "手数料",
      flatNone: "定額なし",
      flatLabel: "定額",
      basis: function (d) {
        return d.price + "で売ると、同じ仕入価格・送料・広告費率なら1個あたり" + d.net + "（" + d.margin + "）が残ります。競合の仕入価格が" + d.ceiling + "を超えると、この価格では赤字です。";
      },
      targetHead: ["目標粗利率", "必要な販売価格", "競合との差", "その価格の利益"],
      discountHead: ["割引", "販売価格", "1個の利益", "粗利率", "必要販売数"],
      matchRow: "最安値に対抗",
      impossible: "不可",
      higher: "高い",
      lower: "低い",
      same: "同じ",
      times: "倍",
      roasNote: function (d) {
        if (!d.breakEven) return "この条件では広告費ゼロでも1個あたりの利益がありません。原価・手数料・送料を先に見直してください。";
        if (!d.nowRoas) return "広告費率が0ならROASを別に見る必要はありません。損益分岐ROASは" + d.breakEven + "倍です。";
        if (d.nowRoas > d.breakEven) {
          return "現在の広告費率" + d.ad + "%はROAS " + d.nowRoas + "倍で、損益分岐の" + d.breakEven + "倍を上回り余裕があります。1件あたり広告費は" + d.adCap + "まで使っても損益分岐で、今は" + d.adSpend + "を使っています。";
        }
        if (Math.abs(d.nowRoas - d.breakEven) < 0.05) {
          return "現在の広告費率" + d.ad + "%はROAS " + d.nowRoas + "倍で、ほぼ損益分岐です。広告で残るものはありません。";
        }
        return "現在の広告費率" + d.ad + "%はROAS " + d.nowRoas + "倍で、損益分岐の" + d.breakEven + "倍を下回っています。このままでは売るほど赤字です。1件あたり広告費を" + d.adCap + "以下に下げるか、販売価格を上げてください。";
      },
      discMore: function (m) { return m === null ? "不可" : m + "倍"; },
      noteDisc: "必要販売数は同じ利益を得るのに必要な販売数の倍数です。2倍なら今の利益を保つには倍売る必要があります。"
    }
  };

  var t = T[LANG] || T.ko;
  var PRESETS = {
    smart_basic: { fee: 4.95, flat: 0 },
    smart_mkt: { fee: 2.95, flat: 0 },
    coupang: { fee: 11.88, flat: 0 },
    rocket: { fee: 11.88, flat: 1950 },
    st11: { fee: 13.2, flat: 0 },
    custom: null
  };
  var VAT = 1.1;

  function $(id) { return document.getElementById(id); }
  function num(id, def) {
    var v = parseFloat(String($(id).value || "").replace(/,/g, ""));
    return isFinite(v) ? v : (def || 0);
  }
  function money(v) {
    var n = Math.round(v);
    var s = String(Math.abs(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    s = (n < 0 ? "-" : "") + s;
    if (LANG === "ko") return s + "원";
    if (LANG === "zh") return s + "韩元";
    if (LANG === "ja") return s + "ウォン";
    return "KRW " + s;
  }
  function pct(v, digits) {
    var d = digits == null ? 1 : digits;
    return (Math.round(v * Math.pow(10, d)) / Math.pow(10, d)).toFixed(d) + "%";
  }
  function toast(msg) {
    var el = $("mu-toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.add("is-on");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.classList.remove("is-on"); }, 2000);
  }

  function preset() {
    var b = document.querySelector('[data-group="mgplatform"] button[aria-pressed="true"]');
    return b ? b.getAttribute("data-value") : "smart_basic";
  }

  function feeRates() {
    var p = preset();
    if (p !== "custom") {
      var cfg = PRESETS[p];
      return { rate: cfg.fee / 100, flat: cfg.flat };
    }
    return { rate: Math.max(0, num("mg-fee")) / 100, flat: Math.max(0, num("mg-flat")) };
  }

  /* ---------------- 계산 ---------------- */
  function calc(price, cost, ship, adRate, f) {
    var supply = price / VAT;
    var costNet = cost / VAT;
    var fee = price * f.rate + f.flat;
    var ad = price * adRate;
    var net = supply - costNet - ship - fee - ad;
    return {
      price: price, supply: supply, costNet: costNet, fee: fee, ad: ad, net: net,
      margin: price > 0 ? net / price * 100 : 0
    };
  }

  /* 목표 마진을 만드는 판매가 */
  function priceFor(target, cost, ship, adRate, f) {
    var denom = 1 / VAT - f.rate - adRate - target / 100;
    if (denom <= 0.0001) return null;
    var p = (cost / VAT + ship) / denom;
    return p > 0 ? p : null;
  }

  function render() {
    var price = num("mg-price");
    var cost = num("mg-cost");
    var ship = num("mg-ship");
    var adRate = Math.max(0, num("mg-ad")) / 100;
    if (!price) { toast(t.need); $("mg-price").focus(); return; }
    if ($("mg-cost").value === "") { toast(t.need); $("mg-cost").focus(); return; }

    var f = feeRates();
    var base = calc(price, cost, ship, adRate, f);
    var zero = calc(price, cost, ship, 0, f);   /* 광고비 0 */

    $("mg-empty").hidden = true;
    $("mg-result").hidden = false;

    /* 요약 */
    var feePctText = pct(f.rate * 100, 2);
    $("mg-sum").textContent = t.sum({
      price: money(price),
      fee: feePctText + (f.flat ? " + " + money(f.flat) : ""),
      ad: Math.round(adRate * 1000) / 10
    });
    $("mg-basis").textContent = t.feeLabel + " " + feePctText + (f.flat ? " + " + money(f.flat) : " · " + t.flatNone);

    /* KPI */
    var kNet = $("mg-kpi-net"), kMarg = $("mg-kpi-margin"), kCost = $("mg-kpi-cost");
    kNet.querySelector(".v").textContent = money(base.net);
    kNet.className = "stt-kpi " + (base.net > 0 ? "good" : "bad");
    kMarg.querySelector(".v").textContent = pct(base.margin);
    kMarg.className = "stt-kpi " + (base.margin > 0 ? "good" : "bad");
    var ceiling = (base.supply - ship - base.fee - base.ad) * VAT;
    kCost.querySelector(".v").textContent = money(Math.max(0, ceiling));
    kCost.className = "stt-kpi " + (ceiling > 0 ? "" : "bad");

    $("mg-basis-note").textContent = t.basis({
      price: money(price), net: money(base.net), margin: pct(base.margin), ceiling: money(Math.max(0, ceiling))
    });

    /* 목표 마진별 권장 판매가 */
    var targets = [10, 15, 20, 25, 30];
    var rows = [];
    var matchPrice = Math.max(0, price - 100);
    var matchNet = calc(matchPrice, cost, ship, adRate, f);
    rows.push(rowHtml(t.matchRow + " (" + money(matchPrice) + ")", matchPrice, price, matchNet, true));
    targets.forEach(function (m) {
      var p = priceFor(m, cost, ship, adRate, f);
      if (p === null) {
        rows.push('<tr><td>' + m + '%</td><td colspan="3">' + t.impossible + "</td></tr>");
        return;
      }
      rows.push(rowHtml(m + "%", p, price, calc(p, cost, ship, adRate, f), false));
    });
    $("mg-target-table").querySelector("tbody").innerHTML = rows.join("");
    var th = $("mg-target-table").querySelectorAll("thead th");
    t.targetHead.forEach(function (label, i) { if (th[i]) th[i].textContent = label; });

    /* 손익분기 ROAS */
    var allowed = zero.supply - zero.costNet - ship - zero.fee;   /* 광고에 쓸 수 있는 돈 */
    var breakEven = allowed > 0 ? price / allowed : 0;
    var nowRoas = adRate > 0 ? 1 / adRate : 0;
    var kRoas = $("mg-kpi-roas"), kNow = $("mg-kpi-now"), kAdMax = $("mg-kpi-admax");
    kRoas.querySelector(".v").textContent = breakEven ? breakEven.toFixed(1) + t.times : "—";
    kRoas.className = "stt-kpi " + (breakEven ? "" : "bad");
    kNow.querySelector(".v").textContent = nowRoas ? nowRoas.toFixed(1) + t.times : "—";
    kNow.className = "stt-kpi " + (nowRoas && breakEven && nowRoas < breakEven ? "bad" : "good");
    kAdMax.querySelector(".v").textContent = money(Math.max(0, allowed));
    $("mg-roas-note").textContent = t.roasNote({
      breakEven: breakEven ? Math.round(breakEven * 10) / 10 : 0,
      nowRoas: nowRoas ? Math.round(nowRoas * 10) / 10 : 0,
      ad: Math.round(adRate * 1000) / 10,
      adCap: money(Math.max(0, allowed)),
      adSpend: money(price * adRate)
    });

    /* 할인율별 순수익 */
    var discs = [0, 5, 10, 15, 20, 30];
    var dRows = discs.map(function (d) {
      var p = price * (1 - d / 100);
      var r = calc(p, cost, ship, adRate, f);
      var need = r.net > 0 ? base.net / r.net : null;
      var cls = r.net > 0 ? "pos" : "neg";
      return "<tr><td>" + d + "%</td><td>" + money(p) + '</td><td class="' + cls + '">' + money(r.net) +
        "</td><td>" + pct(r.margin) + "</td><td>" + t.discMore(need === null ? null : Math.round(need * 10) / 10) + "</td></tr>";
    });
    $("mg-discount-table").querySelector("tbody").innerHTML = dRows.join("");
    var dth = $("mg-discount-table").querySelectorAll("thead th");
    t.discountHead.forEach(function (label, i) { if (dth[i]) dth[i].textContent = label; });

    function rowHtml(label, p, ref, r, isMatch) {
      var diff = (p - ref) / ref * 100;
      var diffText = Math.abs(diff) < 0.05 ? t.same : (diff > 0 ? "+" : "−") + pct(Math.abs(diff));
      var cls = r.net > 0 ? "pos" : "neg";
      return "<tr" + (isMatch ? ' class="hit"' : "") + "><td>" + label + "</td><td>" + money(p) + "</td><td>" +
        diffText + ' <span style="color:var(--muted);font-size:10px">' + (diff > 0 ? t.higher : diff < 0 ? t.lower : "") +
        '</span></td><td class="' + cls + '">' + money(r.net) + "</td></tr>";
    }
  }

  function bind() {
    var g = document.querySelector('[data-group="mgplatform"]');
    if (!g) return;
    g.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-value]");
      if (!b) return;
      Array.prototype.forEach.call(g.querySelectorAll("button"), function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      $("mg-custom").hidden = b.getAttribute("data-value") !== "custom";
      if ($("mg-price").value && $("mg-cost").value !== "") render();
    });
    ["mg-price", "mg-cost", "mg-ship", "mg-ad", "mg-fee", "mg-flat"].forEach(function (id) {
      $(id).addEventListener("input", function () { if ($("mg-price").value && $("mg-cost").value !== "") render(); });
    });
    $("mg-calc").addEventListener("click", render);
    $("mg-reset").addEventListener("click", function () {
      ["mg-price", "mg-cost"].forEach(function (id) { $(id).value = ""; });
      $("mg-ship").value = "3000";
      $("mg-ad").value = "8";
      $("mg-fee").value = "";
      $("mg-flat").value = "";
      $("mg-result").hidden = true;
      $("mg-empty").hidden = false;
      $("mg-sum").textContent = "";
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bind);
  } else {
    bind();
  }
})();
