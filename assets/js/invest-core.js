/* =========================================================
   INSIGHT BRIEF — INVESTMENT LAB 공통 엔진 (2026-11-30)
   · 8개 페이지(허브 + 계산기 7종)가 함께 쓰는 작은 도구 모음입니다.
   · 화면 문구는 각 페이지의 <script type="application/json" id="iv-str">에
     언어별로 들어 있습니다(기계번역 없음). 이 파일에는 사용자에게 보이는
     문장을 두지 않습니다.
   · 입력값은 브라우저 안에서만 계산되며 어디로도 전송하지 않습니다.
   ========================================================= */
(function (global) {
  "use strict";

  var LANG = (document.documentElement.getAttribute("lang") || "ko").toLowerCase();
  if (LANG.indexOf("zh") === 0) LANG = "zh";
  else LANG = LANG.slice(0, 2);
  if (LANG !== "en" && LANG !== "zh" && LANG !== "ja") LANG = "ko";

  var LOCALE = { ko: "ko-KR", en: "en-US", zh: "zh-CN", ja: "ja-JP" }[LANG];

  var STR = {};
  try {
    var node = document.getElementById("iv-str");
    if (node) STR = JSON.parse(node.textContent) || {};
  } catch (e) {
    STR = {};
  }

  /* ---------- 문자열 ---------- */
  function t(key, vars) {
    var s = STR[key];
    if (s === undefined || s === null) return key;
    if (!vars) return s;
    return String(s).replace(/\{(\w+)\}/g, function (m, k) {
      return vars[k] === undefined || vars[k] === null ? "" : String(vars[k]);
    });
  }
  function has(key) { return STR[key] !== undefined; }

  /* ---------- 숫자 ---------- */
  function nf(v, digits) {
    if (v === null || v === undefined || isNaN(v) || !isFinite(v)) return "—";
    var d = digits === undefined ? 0 : digits;
    return new Intl.NumberFormat(LOCALE, {
      minimumFractionDigits: d, maximumFractionDigits: d
    }).format(v);
  }
  function num(v, fallback) {
    if (v === null || v === undefined || v === "") return fallback === undefined ? 0 : fallback;
    var n = parseFloat(String(v).replace(/[,\s]/g, ""));
    return isNaN(n) ? (fallback === undefined ? 0 : fallback) : n;
  }
  function pct(v, digits) {
    if (v === null || v === undefined || isNaN(v) || !isFinite(v)) return "—";
    return nf(v, digits === undefined ? 2 : digits) + "%";
  }
  /* 원 단위 금액. ko 는 "1,234,000원", 그 밖의 언어는 "1,234,000 KRW". */
  function won(v, digits) {
    if (v === null || v === undefined || isNaN(v) || !isFinite(v)) return "—";
    var neg = v < 0;
    var body = nf(Math.abs(v), digits === undefined ? 0 : digits);
    return (neg ? "-" : "") + body + t("uWon");
  }
  function wonShort(v) {
    if (v === null || v === undefined || isNaN(v) || !isFinite(v)) return "—";
    var a = Math.abs(v), sign = v < 0 ? "-" : "";
    if (LANG === "en") {
      if (a >= 1e9) return sign + nf(a / 1e9, 1) + "B";
      if (a >= 1e6) return sign + nf(a / 1e6, 1) + "M";
      if (a >= 1e3) return sign + nf(a / 1e3, 0) + "K";
      return sign + nf(a, 0);
    }
    if (a >= 100000000) return sign + nf(a / 100000000, a >= 1000000000 ? 1 : 2) + t("uEok");
    if (a >= 10000) return sign + nf(a / 10000, a >= 1000000 ? 0 : 1) + t("uMan");
    return sign + nf(a, 0);
  }
  function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }

  /* ---------- DOM ---------- */
  function $(id) { return document.getElementById(id); }
  function el(tag, cls, html) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (html !== undefined) node.innerHTML = html;
    return node;
  }
  function esc(s) {
    return String(s === undefined || s === null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  /* ---------- 결과 조각 만들기 ---------- */
  /* kpis: [{k, v, sub, tone}] — tone: ok|bad|key */
  function kpisHTML(items) {
    if (!items || !items.length) return "";
    var h = '<dl class="iv-kpis">';
    items.forEach(function (it) {
      var cls = "iv-kpi" + (it.tone ? " is-" + it.tone : "");
      h += '<div class="' + cls + '"><dt>' + esc(it.k) + "</dt><dd>" + (it.raw || esc(it.v)) +
        (it.sub ? "<small>" + esc(it.sub) + "</small>" : "") + "</dd></div>";
    });
    return h + "</dl>";
  }

  /* table: {head:[{t, cls}], rows:[[{t, cls, raw}]], caption, foot} */
  function tableHTML(spec) {
    var h = '<div class="iv-tbl-wrap"><table class="iv-tbl">';
    if (spec.caption) h += "<caption>" + esc(spec.caption) + "</caption>";
    if (spec.head) {
      h += "<thead><tr>";
      spec.head.forEach(function (c) {
        var cc = typeof c === "string" ? { t: c } : c;
        h += '<th' + (cc.cls ? ' class="' + cc.cls + '"' : "") + ">" + esc(cc.t) + "</th>";
      });
      h += "</tr></thead>";
    }
    h += "<tbody>";
    (spec.rows || []).forEach(function (row) {
      var trc = row.trCls ? ' class="' + row.trCls + '"' : "";
      h += "<tr" + trc + ">";
      row.cells.forEach(function (c) {
        var cc = typeof c === "string" ? { t: c } : c;
        var cls = cc.cls ? ' class="' + cc.cls + '"' : "";
        h += "<td" + cls + ">" + (cc.raw || esc(cc.t)) + "</td>";
      });
      h += "</tr>";
    });
    return h + "</tbody></table></div>";
  }

  function verdictHTML(tone, kicker, title, body) {
    return '<div class="iv-verdict' + (tone ? " " + tone : "") + '">' +
      (kicker ? '<span class="iv-v-k">' + esc(kicker) + "</span>" : "") +
      "<h3>" + esc(title) + "</h3>" +
      (body ? "<p>" + esc(body) + "</p>" : "") + "</div>";
  }

  function notesHTML(title, items, cls) {
    if (!items || !items.length) return "";
    var h = '<div class="iv-risks' + (cls ? " " + cls : "") + '">' + (title ? "<h4>" + esc(title) + "</h4>" : "") + "<ul>";
    items.forEach(function (it) {
      if (typeof it === "string") h += "<li>" + esc(it) + "</li>";
      else h += '<li class="' + (it.cls || "") + '">' + (it.raw || esc(it.t)) + "</li>";
    });
    return h + "</ul></div>";
  }

  /* 막대 비교: rows [{label, value, text, cls}] — value 는 0보다 커야 합니다 */
  function barsHTML(title, rows, max, note) {
    if (!rows || !rows.length) return "";
    var top = max || Math.max.apply(null, rows.map(function (r) { return Math.abs(r.value); })) || 1;
    var h = '<div class="iv-bars">' + (title ? "<h4>" + esc(title) + "</h4>" : "");
    rows.forEach(function (r) {
      var w = clamp(Math.abs(r.value) / top * 100, 0, 100);
      h += '<div class="iv-bar' + (r.cls ? " is-" + r.cls : "") + '">' +
        '<span class="iv-bar-l">' + esc(r.label) + "</span>" +
        '<span class="iv-bar-t"><b class="iv-bar-f" style="width:' + w.toFixed(2) + '%"></b></span>' +
        '<span class="iv-bar-v">' + esc(r.text) + "</span></div>";
    });
    if (note) h += '<p class="iv-bar-note">' + esc(note) + "</p>";
    return h + "</div>";
  }

  /* 선 그래프: series [{name, color, points:[{x,y}]}] — SVG 로 그립니다(외부 라이브러리 없음) */
  function lineChart(spec) {
    var W = 720, H = spec.height || 240, P = { l: 62, r: 14, t: 14, b: 28 };
    var series = spec.series || [];
    var xs = [], ys = [];
    series.forEach(function (s) {
      s.points.forEach(function (p) { xs.push(p.x); ys.push(p.y); });
    });
    if (!xs.length) return "";
    var xMin = spec.xMin !== undefined ? spec.xMin : Math.min.apply(null, xs);
    var xMax = spec.xMax !== undefined ? spec.xMax : Math.max.apply(null, xs);
    var yMin = spec.yMin !== undefined ? spec.yMin : Math.min(0, Math.min.apply(null, ys));
    var yMax = spec.yMax !== undefined ? spec.yMax : Math.max.apply(null, ys);
    if (yMax === yMin) yMax = yMin + 1;
    var pad = (yMax - yMin) * 0.08;
    yMax += pad;
    var X = function (x) { return P.l + (x - xMin) / (xMax - xMin || 1) * (W - P.l - P.r); };
    var Y = function (y) { return H - P.b - (y - yMin) / (yMax - yMin) * (H - P.t - P.b); };
    var h = '<div class="iv-chart"><h4>' + esc(spec.title || "") +
      (spec.sub ? "<span>" + esc(spec.sub) + "</span>" : "") + "</h4>" +
      '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + esc(spec.title || "") + '">';
    /* 가로 눈금 4개 */
    for (var i = 0; i <= 4; i++) {
      var gy = yMin + (yMax - yMin) * i / 4;
      var yy = Y(gy);
      h += '<line x1="' + P.l + '" x2="' + (W - P.r) + '" y1="' + yy.toFixed(1) + '" y2="' + yy.toFixed(1) +
        '" stroke="#e6e7ea" stroke-width="1"></line>';
      h += '<text x="' + (P.l - 6) + '" y="' + (yy + 3).toFixed(1) + '" text-anchor="end" font-size="9" fill="#8b9098">' +
        esc(spec.fmtY ? spec.fmtY(gy) : nf(gy, 0)) + "</text>";
    }
    /* x 눈금 */
    (spec.xTicks || []).forEach(function (xv) {
      h += '<text x="' + X(xv).toFixed(1) + '" y="' + (H - P.b + 15) + '" text-anchor="middle" font-size="9" fill="#8b9098">' +
        esc(spec.fmtX ? spec.fmtX(xv) : nf(xv, 0)) + "</text>";
    });
    if (spec.vLine !== undefined) {
      h += '<line x1="' + X(spec.vLine).toFixed(1) + '" x2="' + X(spec.vLine).toFixed(1) + '" y1="' + P.t +
        '" y2="' + (H - P.b) + '" stroke="#b3261e" stroke-width="1" stroke-dasharray="3 3"></line>';
    }
    series.forEach(function (s) {
      var d = "";
      s.points.forEach(function (p, idx) {
        d += (idx ? "L" : "M") + X(p.x).toFixed(1) + " " + Y(p.y).toFixed(1) + " ";
      });
      if (s.area) {
        var da = d + "L" + X(s.points[s.points.length - 1].x).toFixed(1) + " " + Y(yMin).toFixed(1) +
          "L" + X(s.points[0].x).toFixed(1) + " " + Y(yMin).toFixed(1) + "Z";
        h += '<path d="' + da + '" fill="' + s.color + '" opacity="0.08"></path>';
      }
      h += '<path d="' + d + '" fill="none" stroke="' + s.color + '" stroke-width="' + (s.width || 2) +
        '" stroke-linejoin="round" stroke-linecap="round"' + (s.dash ? ' stroke-dasharray="5 4"' : "") + "></path>";
    });
    h += "</svg>";
    if (spec.legend) {
      h += '<div class="iv-leg">';
      series.forEach(function (s) {
        h += '<span><i style="background:' + s.color + '"></i>' + esc(s.name) + "</span>";
      });
      h += "</div>";
    }
    if (spec.note) h += '<p class="iv-chart-note">' + esc(spec.note) + "</p>";
    return h + "</div>";
  }

  /* ---------- 입력 바인딩 ---------- */
  /* bind(render, ids) — 입력이 바뀔 때마다 render() 를 부릅니다(과한 호출은 60ms 로 묶음). */
  function bind(render, ids) {
    var timer = null;
    function run() {
      clearTimeout(timer);
      timer = setTimeout(function () {
        try { render(); } catch (e) { if (global.console) console.error(e); }
      }, 60);
    }
    (ids || []).forEach(function (id) {
      var node = $(id);
      if (!node) return;
      node.addEventListener("input", run);
      node.addEventListener("change", run);
    });
    return run;
  }

  /* ---------- 토스트 ---------- */
  var toastTimer = null;
  function toast(msg) {
    var node = $("iv-toast");
    if (!node) return;
    node.textContent = msg;
    node.classList.add("is-on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { node.classList.remove("is-on"); }, 2400);
  }

  /* ---------- 인쇄·PDF·복사 ---------- */
  function printPage(build) {
    try {
      if (build) build();
      global.print();
    } catch (e) {
      if (global.console) console.error(e);
    }
  }
  function copyText(text, okMsg) {
    function done() { toast(okMsg || t("copied")); }
    if (global.navigator && navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    } else { fallback(); }
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); done(); } catch (e) { /* 무시 */ }
      document.body.removeChild(ta);
    }
  }
  /* 화면 결과 영역의 글자를 그대로 복사합니다(표 구조는 줄바꿈으로). */
  function plainFrom(node) {
    if (!node) return "";
    var out = [];
    node.querySelectorAll("h3,h4,dt,dd,th,td,li,p,caption").forEach(function (n) {
      var txt = (n.textContent || "").replace(/\s+/g, " ").trim();
      if (txt) out.push(txt);
    });
    return out.join("\n");
  }
  function resetFields(ids) {
    (ids || []).forEach(function (id) {
      var node = $(id);
      if (!node) return;
      if (node.tagName === "SELECT") node.selectedIndex = 0;
      else if (node.dataset && node.dataset.def !== undefined) node.value = node.dataset.def;
      else if (node.type === "range") node.value = node.dataset.def || node.min || 0;
      else node.value = "";
    });
  }

  /* 머리말용 오늘 날짜 */
  function today() {
    try {
      return new Intl.DateTimeFormat(LOCALE, { year: "numeric", month: "long", day: "numeric" }).format(new Date());
    } catch (e) { return ""; }
  }

  /* 인쇄 리포트 공통 머리 */
  function printHead(kicker, title, meta) {
    return '<div class="p-head"><div><span class="p-k">' + esc(kicker) + "</span><h1>" + esc(title) + "</h1></div>" +
      '<div class="p-meta">' + (meta || "") + "</div></div>";
  }

  /* 인쇄용 표(간단) */
  function printTable(head, rows, caption) {
    var h = "<table>";
    if (caption) h += "<caption>" + esc(caption) + "</caption>";
    h += "<thead><tr>";
    head.forEach(function (c) {
      var cc = typeof c === "string" ? { t: c } : c;
      h += '<th' + (cc.cls ? ' class="' + cc.cls + '"' : "") + ">" + esc(cc.t) + "</th>";
    });
    h += "</tr></thead><tbody>";
    rows.forEach(function (r) {
      var trc = r.trCls ? ' class="' + r.trCls + '"' : "";
      h += "<tr" + trc + ">";
      r.cells.forEach(function (c) {
        var cc = typeof c === "string" ? { t: c } : c;
        h += "<td" + (cc.cls ? ' class="' + cc.cls + '"' : "") + ">" + esc(cc.t) + "</td>";
      });
      h += "</tr>";
    });
    return h + "</tbody></table>";
  }

  /* ---------- 인쇄 리포트 조립 ---------- */
  /* spec: {title, meta:[..], verdict:{title,body}, kpis:[{k,v}], tables:[{caption,head,rows}],
            notes:[..], inputs:[[label,value]], extra:html } */
  function printReport(spec, intoId) {
    var node = $(intoId || "iv-print");
    if (!node) return;
    var kick = STR.printKicker || "BRIEF INVESTMENT LAB · A4 REPORT";
    var h = printHead(kick, spec.title,
      (spec.meta || []).map(function (m) { return esc(m); }).join("<br>"));
    if (spec.verdict) {
      h += '<div class="p-verdict">' + esc(spec.verdict.title) +
        (spec.verdict.body ? " — " + esc(spec.verdict.body) : "") + "</div>";
    }
    if (spec.kpis && spec.kpis.length) {
      h += '<div class="p-kpi">';
      spec.kpis.forEach(function (k) {
        h += "<div><dt>" + esc(k.k) + "</dt><dd>" + esc(k.v) + "</dd></div>";
      });
      h += "</div>";
    }
    (spec.tables || []).forEach(function (tb) {
      if (!tb || !tb.rows || !tb.rows.length) return;
      h += "<h2>" + esc(tb.caption || "") + "</h2>";
      h += printTable(tb.head, tb.rows, null);
    });
    if (spec.notes && spec.notes.length) {
      h += "<h2>" + esc(spec.notesTitle || STR.printInputs || "") + "</h2><ul class=\"p-ul\">";
      spec.notes.forEach(function (n) { h += "<li>" + esc(n) + "</li>"; });
      h += "</ul>";
    }
    if (spec.inputs && spec.inputs.length) {
      h += "<h2>" + esc(STR.printInputs || "") + "</h2>";
      h += printTable(["", ""], spec.inputs.map(function (r) {
        return { cells: [{ t: r[0], cls: "l" }, { t: r[1], cls: "n" }] };
      }), null);
    }
    if (spec.extra) h += spec.extra;
    h += '<p class="p-foot">' + esc(STR.printNote || "") + "<br>" + esc(STR.printDisclaimer || "") + "</p>";
    node.innerHTML = h;
  }

  global.IV = {
    lang: LANG, locale: LOCALE, t: t, has: has,
    nf: nf, num: num, pct: pct, won: won, wonShort: wonShort, clamp: clamp,
    $: $, el: el, esc: esc,
    kpisHTML: kpisHTML, tableHTML: tableHTML, verdictHTML: verdictHTML,
    notesHTML: notesHTML, barsHTML: barsHTML, lineChart: lineChart,
    bind: bind, toast: toast, printPage: printPage, copyText: copyText,
    plainFrom: plainFrom, resetFields: resetFields, today: today,
    printHead: printHead, printTable: printTable, printReport: printReport
  };
})(this);

/* ---- 제휴 카드 로더 (2026-12-02) --------------------------------------
   페이지 HTML이 일괄 재생성돼도 결과 하단 TradingView 제휴 카드가 유지되도록
   공통 엔진에서 invest-offer.js 를 불러옵니다. 이미 있으면 건너뜁니다. */
(function () {
  try {
    if (document.querySelector('script[src*="invest-offer.js"]')) return;
    var cur = document.currentScript;
    var base = cur && cur.src ? cur.src.replace(/invest-core\.js.*$/, "") : "assets/js/";
    var t = document.createElement("script");
    t.src = base + "invest-offer.js?v=20261202a";
    t.defer = true;
    (document.body || document.documentElement).appendChild(t);
  } catch (e) {}
})();
