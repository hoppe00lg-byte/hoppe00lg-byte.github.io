/* =====================================================================
   INSIGHT BRIEF — Submarine Cables 3D article: two lightweight interactive charts
   (1) #tlChart : 1989 to 2026 timeline slider of cables in service
   (2) #rpChart : time to repair start, log bars + phase breakdown
   Plain HTML/SVG/JS — no library. All text comes from window.SUB_DATA (ui/lang).
   ===================================================================== */
(function () {
  'use strict';
  var D = window.SUB_DATA;
  if (!D) return;
  var U = D.ui || {};
  function fmtNum(v) { return Number(v).toLocaleString(U.loc || 'en-US') + (U.sep || '') + (U.unit || ''); }

  /* ------------------------------------------------------------------
     ① TIMELINE
     ------------------------------------------------------------------ */
  var TL = D.timeline;
  var anchors = TL.anchors;      // [year, count, note]
  var events = TL.events;        // [year, text]
  var Y0 = 1989, Y1 = 2026;
  var MAXV = 650;
  var PX0 = 30, PX1 = 352, PY0 = 14, PY1 = 118;

  function xOf(year) { return PX0 + (year - Y0) / (Y1 - Y0) * (PX1 - PX0); }
  function yOf(v) { return PY1 - (v / MAXV) * (PY1 - PY0); }

  function countAt(year) {
    year = Math.max(Y0, Math.min(Y1, year));
    if (year <= anchors[0][0]) return anchors[0][1];
    for (var i = 1; i < anchors.length; i++) {
      if (year <= anchors[i][0]) {
        var a = anchors[i - 1], b = anchors[i];
        var f = (year - a[0]) / (b[0] - a[0]);
        return a[1] + (b[1] - a[1]) * f;
      }
    }
    return anchors[anchors.length - 1][1];
  }
  function noteAt(year) {
    for (var i = 0; i < anchors.length; i++) {
      if (anchors[i][0] === year) return anchors[i][2];
    }
    for (var k = 1; k < anchors.length; k++) {
      if (year < anchors[k][0]) {
        var a = anchors[k - 1], b = anchors[k];
        var tpl = U.interp || '{y}: provisional (interpolated between {ay} {ac} and {by} {bc}).';
        return tpl.replace('{y}', year).replace('{ay}', a[0]).replace('{ac}', fmtNum(a[1])).replace('{by}', b[0]).replace('{bc}', fmtNum(b[1]));
      }
    }
    return anchors[anchors.length - 1][2];
  }
  function eventAt(year) {
    var out = events[0];
    for (var i = 0; i < events.length; i++) if (events[i][0] <= year) out = events[i];
    return out;
  }

  function buildTimeline() {
    var svg = document.getElementById('tlSvg');
    if (!svg) return;
    var s = '';
    // horizontal grid + y labels
    [0, 300, 600].forEach(function (v) {
      var y = yOf(v);
      s += '<line class="c-grid" x1="' + PX0 + '" y1="' + y + '" x2="' + PX1 + '" y2="' + y + '"/>';
      s += '<text class="c-axis" x="' + (PX0 - 4) + '" y="' + (y + 3) + '" text-anchor="end">' + v + '</text>';
    });
    // x labels (the last one is right-aligned to the plot edge so "2026" is never clipped)
    [1990, 2000, 2010, 2020, 2026].forEach(function (yr) {
      var edge = (yr === Y1);
      s += '<text class="c-axis' + (edge ? ' c-axis-end' : '') + '" x="' + (edge ? PX1 : xOf(yr)) + '" y="' + (PY1 + 13) + '" text-anchor="' + (edge ? 'end' : 'middle') + '"' + (edge ? ' data-edge="1"' : '') + '>' + yr + '</text>';
    });
    // area + line (sampled every 0.5 yr)
    var line = '', area = '', first = true;
    for (var yr = Y0; yr <= Y1 + 0.001; yr += 0.5) {
      var x = xOf(yr).toFixed(2), y = yOf(countAt(yr)).toFixed(2);
      line += (first ? 'M' : 'L') + x + ' ' + y;
      area += (first ? 'M' : 'L') + x + ' ' + y;
      first = false;
    }
    area += 'L' + xOf(Y1) + ' ' + PY1 + 'L' + xOf(Y0) + ' ' + PY1 + 'Z';
    s += '<path class="c-area" d="' + area + '"/>';
    s += '<path class="c-line" d="' + line + '"/>';
    // anchor dots
    anchors.forEach(function (a) {
      s += '<circle class="c-dot" cx="' + xOf(a[0]).toFixed(1) + '" cy="' + yOf(a[1]).toFixed(1) + '" r="2.2"/>';
    });
    // cursor
    s += '<line id="tlCur" class="c-cur" x1="0" y1="' + PY0 + '" x2="0" y2="' + PY1 + '"/>';
    s += '<circle id="tlDot" class="c-dot-hi" cx="0" cy="0" r="4.2"/>';
    // value callout near the cursor
    s += '<text id="tlTag" class="c-lbl" x="0" y="0" text-anchor="middle"></text>';
    svg.innerHTML = s;

    var range = document.getElementById('tlRange');
    range.addEventListener('input', function () { updateTimeline(parseInt(range.value, 10)); });
    updateTimeline(parseInt(range.value, 10));
  }

  function updateTimeline(year) {
    var v = Math.round(countAt(year));
    var x = xOf(year), y = yOf(countAt(year));
    var cur = document.getElementById('tlCur'), dot = document.getElementById('tlDot'), tag = document.getElementById('tlTag');
    if (cur) { cur.setAttribute('x1', x); cur.setAttribute('x2', x); }
    if (dot) { dot.setAttribute('cx', x); dot.setAttribute('cy', y); }
    if (tag) {
      var tx = Math.max(PX0 + 22, Math.min(PX1 - 26, x));
      var ty = Math.max(PY0 + 9, y - 8);
      tag.setAttribute('x', tx); tag.setAttribute('y', ty);
      tag.textContent = fmtNum(v);
    }
    var ye = document.getElementById('tlYear'); if (ye) ye.textContent = year + (U.yr || '');
    var ce = document.getElementById('tlCount'); if (ce) ce.textContent = v.toLocaleString(U.loc || 'en-US');
    var ne = document.getElementById('tlNote'); if (ne) ne.textContent = noteAt(year);
    var ee = document.getElementById('tlEvent');
    if (ee) {
      var ev = eventAt(year);
      ee.textContent = ev[0] + ' · ' + ev[1];
    }
  }

  /* ------------------------------------------------------------------
     ② REPAIR WAIT CHART (log bars)
     ------------------------------------------------------------------ */
  var RP = D.repair;
  var BARS = RP.bars;
  var RX0 = 10, RPLOT = 284, RROW = 46, RTOP = 6;
  var RCOL = ['#8fa3b5', '#1f5c8b', '#b3261e', '#16202f'];
  var rpSel = 2;

  function rLen(days) {
    var l = Math.log10(days);
    return Math.max(6, Math.min(1, (l - 1) / 2) * RPLOT);
  }
  function rX(days) { return RX0 + rLen(days); }

  function buildRepair() {
    var svg = document.getElementById('rpSvg');
    if (!svg) return;
    var s = '';
    // grid ticks (log)
    var tickLabels = RP.ticks || ['10', '30', '100', '300', '1,000'];
    [[10, 0], [30, 1], [100, 2], [300, 3], [1000, 4]].forEach(function (t) {
      var x = rX(t[0]);
      var lab = tickLabels[t[1]];
      var lastTick = (t[0] === 1000);
      s += '<line class="c-grid-d" x1="' + x.toFixed(1) + '" y1="' + (RTOP - 2) + '" x2="' + x.toFixed(1) + '" y2="' + (RTOP + BARS.length * RROW - 10) + '"/>';
      s += '<text class="c-axis" x="' + (lastTick ? x.toFixed(1) - 1 : x.toFixed(1)) + '" y="' + (RTOP + BARS.length * RROW + 4) + '" text-anchor="' + (lastTick ? 'end' : 'middle') + '">' + lab + '</text>';
    });
    BARS.forEach(function (b, i) {
      var top = RTOP + i * RROW;
      var len = rLen(b.days);
      var col = RCOL[i % RCOL.length];
      s += '<g class="rp-bar" data-i="' + i + '" role="button" tabindex="0" aria-label="' + b.label + ' ' + b.disp + '">';
      s += '<rect class="rp-hit" x="0" y="' + (top - 2) + '" width="360" height="' + (RROW - 4) + '"/>';
      s += '<text class="rp-lab" x="' + RX0 + '" y="' + (top + 10) + '">' + b.label + '</text>';
      s += '<rect class="rp-track" x="' + RX0 + '" y="' + (top + 15) + '" width="' + RPLOT + '" height="15" rx="3"/>';
      s += '<rect class="rp-fill" data-i="' + i + '" x="' + RX0 + '" y="' + (top + 15) + '" width="' + len.toFixed(1) + '" height="15" rx="3" fill="' + col + '"/>';
      s += '<text class="rp-val" x="' + (RX0 + len + 5).toFixed(1) + '" y="' + (top + 26.5) + '">' + b.disp + '</text>';
      s += '</g>';
    });
    svg.innerHTML = s;

    svg.addEventListener('click', function (e) {
      var g = e.target.closest ? e.target.closest('.rp-bar') : null;
      if (g) selectBar(parseInt(g.getAttribute('data-i'), 10));
    });
    svg.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      var g = e.target.closest ? e.target.closest('.rp-bar') : null;
      if (g) { e.preventDefault(); selectBar(parseInt(g.getAttribute('data-i'), 10)); }
    });

    // phases strip
    var ph = document.getElementById('rpPhases');
    if (ph) {
      ph.innerHTML = '';
      RP.phases.forEach(function (p) {
        var d = document.createElement('div');
        d.innerHTML = '<span></span><b></b><i></i>';
        d.querySelector('span').textContent = p.label;
        d.querySelector('b').textContent = p.disp;
        d.querySelector('i').textContent = p.sub;
        ph.appendChild(d);
      });
    }
    var fl = document.getElementById('rpFleet'); if (fl) fl.textContent = RP.fleet;
    var sr = document.getElementById('rpSrc'); if (sr) sr.textContent = RP.source;

    selectBar(rpSel);
  }

  function selectBar(i) {
    rpSel = i;
    var b = BARS[i];
    var svg = document.getElementById('rpSvg');
    if (svg) {
      Array.prototype.forEach.call(svg.querySelectorAll('.rp-fill'), function (el) {
        var on = el.getAttribute('data-i') === String(i);
        el.setAttribute('stroke', on ? '#15171a' : 'none');
        el.setAttribute('stroke-width', on ? '1.5' : '0');
        el.setAttribute('opacity', on ? '1' : '0.78');
      });
      Array.prototype.forEach.call(svg.querySelectorAll('.rp-lab'), function (el, k) {
        el.setAttribute('fill', k === i ? '#15171a' : '#4f545b');
      });
    }
    var v = document.getElementById('rpVal'); if (v) v.textContent = b.disp;
    var l = document.getElementById('rpLabel'); if (l) l.textContent = b.label;
    var n = document.getElementById('rpNote'); if (n) n.textContent = b.note;
  }

  function boot() {
    try { buildTimeline(); } catch (e) {}
    try { buildRepair(); } catch (e2) {}
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
