/* =====================================================================
   INSIGHT BRIEF — 작은 인터랙티브 차트 2종 (본문용, 밝은 테마)
   1) 2023~24 가뭄: 가툰 호수 수위 + 하루 통항 척수 (시점 스크러버)
   2) 1881 → 1914 타임라인: 프랑스 vs 미국 (연도 슬라이더)
   숫자 출처는 기사 하단 '출처와 라이선스' 참고.
   ===================================================================== */
(function () {
  'use strict';
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  var lerp = function (a, b, t) { return a + (b - a) * t; };
  function lang() {
    var l = (document.documentElement.lang || 'ko').toLowerCase();
    if (l.indexOf('zh') === 0) return 'zh';
    if (l.indexOf('ja') === 0) return 'ja';
    if (l.indexOf('en') === 0) return 'en';
    return 'ko';
  }
  function I18() { return (window.IB_I18N || {})[lang()] || {}; }

  /* ------------------------------------------------------------------
     Chart 1 — 2023–24 drought
     ------------------------------------------------------------------ */
  function tOf(y, m, d) { return (y - 2022) * 12 + (m - 1) - 11 + ((d || 1) - 1) / 30; }
  var C1 = {
    domain: 22, lakeMin: 76, lakeMax: 90, trMin: 14, trMax: 40,
    lakeRef: 87, trRef: 36,
    lake: [[tOf(2022, 12, 15), 88], [tOf(2023, 6, 15), 79], [tOf(2023, 12, 31), 81.6], [tOf(2024, 2, 1), 81.2], [tOf(2024, 7, 31), 84]],
    tr: [[0, 36], [tOf(2023, 7, 30), 32], [tOf(2023, 11, 3), 25], [tOf(2023, 11, 7), 24], [tOf(2023, 12, 1), 22], [tOf(2024, 1, 16), 24], [tOf(2024, 5, 16), 32], [tOf(2024, 7, 11), 33], [tOf(2024, 7, 22), 34], [tOf(2024, 8, 5), 35], [tOf(2024, 9, 1), 36]],
    scenes: [
      { t: tOf(2022, 12, 15), note: { ko: '2022년 12월 — 우기 끝 가툰 호수 88 ft, 하루 36척. 아직 정상이었다.', en: 'Dec 2022 — Gatun Lake ends the rains at 88 ft; 36 transits a day. Still normal.' } },
      { t: tOf(2023, 6, 15), note: { ko: '2023년 6월 — 엘니뇨 가뭄으로 호수가 79 ft까지 내려갔다. 통항은 아직 36척.', en: 'Jun 2023 — El Niño drought pulls the lake down to 79 ft; transits still 36 a day.' } },
      { t: tOf(2023, 7, 30), note: { ko: '7월 30일 — ACP가 하루 32척으로 통항을 줄였다.', en: '30 Jul 2023 — ACP cuts transits to 32 a day.' } },
      { t: tOf(2023, 11, 7), note: { ko: '11월 7일 — 24척으로 축소. 10월은 관측 사상 가장 건조한 달이었다.', en: '7 Nov 2023 — down to 24 a day. October was the driest month on record.' } },
      { t: tOf(2023, 12, 1), note: { ko: '12월 — 하루 22척. 이 가뭄의 최저치였고, 당초 2월엔 18척까지 줄일 계획이었다.', en: 'Dec 2023 — 22 a day, the low point; the plan had been to go as low as 18 in February.' } },
      { t: tOf(2023, 12, 31), note: { ko: '12월 31일 — 우기가 끝난 뒤 호수는 81.6 ft. 설계 목표(87 ft)에 5 ft 넘게 모자랐다.', en: '31 Dec 2023 — the lake ends the rains at 81.6 ft, more than 5 ft short of the 87 ft design level.' } },
      { t: tOf(2024, 1, 16), note: { ko: '2024년 1월 16일 — 예정했던 18척 대신 24척으로 늘렸다. 비가 예상보다 왔기 때문이다.', en: '16 Jan 2024 — transits rise to 24 instead of the planned 18, thanks to better rain.' } },
      { t: tOf(2024, 2, 1), note: { ko: '2월 초 — 호수 81.2 ft, 1965년 이후 최저 기록.', en: 'Early Feb 2024 — 81.2 ft, the lowest level on record since 1965.' } },
      { t: tOf(2024, 5, 16), note: { ko: '5월 16일 — 24척에서 32척으로 증편.', en: '16 May 2024 — raised from 24 to 32 a day.' } },
      { t: tOf(2024, 7, 31), note: { ko: '7월 말 — 하루 34척, 호수는 84 ft까지 회복.', en: 'Late Jul 2024 — 34 a day, and the lake back up to 84 ft.' } },
      { t: tOf(2024, 8, 5), note: { ko: '8월 5일 — 35척.', en: '5 Aug 2024 — 35 a day.' } },
      { t: tOf(2024, 9, 1), note: { ko: '2024년 9월 — 하루 36척, 정상 운항으로 회복했다.', en: 'Sep 2024 — 36 a day: normal service restored.' } }
    ],
    idx: 0
  };
  function c1Labels() { return I18().c1l; }
  var C1G = { W: 360, H: 252, L: 34, R: 10, LakeY0: 26, LakeY1: 118, TrY0: 152, TrY1: 226 };
  function c1X(t) { return C1G.L + (clamp(t, 0, C1.domain) / C1.domain) * (C1G.W - C1G.L - C1G.R); }
  function c1YL(v) { return C1G.LakeY1 - (clamp(v, C1.lakeMin, C1.lakeMax) - C1.lakeMin) / (C1.lakeMax - C1.lakeMin) * (C1G.LakeY1 - C1G.LakeY0); }
  function c1YT(v) { return C1G.TrY1 - (clamp(v, C1.trMin, C1.trMax) - C1.trMin) / (C1.trMax - C1.trMin) * (C1G.TrY1 - C1G.TrY0); }
  function c1TrAt(t) { var v = C1.tr[0][1]; for (var i = 0; i < C1.tr.length; i++) if (C1.tr[i][0] <= t + 1e-6) v = C1.tr[i][1]; return v; }
  function c1LakeAt(t) {
    var a = C1.lake, i;
    if (t <= a[0][0]) return { v: a[0][1], anchored: Math.abs(t - a[0][0]) < 0.06 };
    for (i = 1; i < a.length; i++) {
      if (t <= a[i][0]) {
        var f = (t - a[i - 1][0]) / Math.max(1e-9, a[i][0] - a[i - 1][0]);
        return { v: lerp(a[i - 1][1], a[i][1], f), anchored: Math.abs(t - a[i][0]) < 0.06 };
      }
    }
    return { v: a[a.length - 1][1], anchored: Math.abs(t - a[a.length - 1][0]) < 0.06 };
  }
  function c1DateLabel(t, lg) {
    var m = Math.floor(t + 11), y = 2022 + Math.floor(m / 12), mo = m % 12 + 1;
    if (lg === 'en') { var nm = I18().months || ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']; return nm[mo - 1] + ' ' + y; }
    if (lg === 'ko') return y + '년 ' + mo + '월';
    return y + '年' + mo + '月';
  }
  function renderDroughtChart() {
    var svg = document.getElementById('c1svg'); if (!svg) return;
    var lg = lang(), L = c1Labels();
    var s = '';
    s += '<text class="c-ptitle" x="' + C1G.L + '" y="15">' + L.lakeT + '</text>';
    [78, 84, 90].forEach(function (v) {
      var y = c1YL(v).toFixed(1);
      s += '<line class="c-grid" x1="' + C1G.L + '" x2="' + (C1G.W - C1G.R) + '" y1="' + y + '" y2="' + y + '"/>';
      s += '<text class="c-axis" x="' + (C1G.L - 4) + '" y="' + (c1YL(v) + 2.8).toFixed(1) + '" text-anchor="end">' + v + '</text>';
    });
    var ry = c1YL(C1.lakeRef).toFixed(1);
    s += '<line class="c-ref-line" x1="' + C1G.L + '" x2="' + (C1G.W - C1G.R) + '" y1="' + ry + '" y2="' + ry + '"/>';
    s += '<text class="c-ref" x="' + (C1G.W - C1G.R) + '" y="' + (c1YL(C1.lakeRef) - 3).toFixed(1) + '" text-anchor="end">' + L.lakeRef + '</text>';
    var pts = C1.lake.map(function (p) { return c1X(p[0]).toFixed(1) + ',' + c1YL(p[1]).toFixed(1); }).join(' ');
    s += '<polyline class="c-lake" points="' + pts + '"/>';
    C1.lake.forEach(function (p) { s += '<circle class="c-lake-dot" cx="' + c1X(p[0]).toFixed(1) + '" cy="' + c1YL(p[1]).toFixed(1) + '" r="3"/>'; });

    s += '<text class="c-ptitle" x="' + C1G.L + '" y="143">' + L.trT + '</text>';
    [20, 30, 40].forEach(function (v) {
      var y = c1YT(v).toFixed(1);
      s += '<line class="c-grid" x1="' + C1G.L + '" x2="' + (C1G.W - C1G.R) + '" y1="' + y + '" y2="' + y + '"/>';
      s += '<text class="c-axis" x="' + (C1G.L - 4) + '" y="' + (c1YT(v) + 2.8).toFixed(1) + '" text-anchor="end">' + v + '</text>';
    });
    var ty = c1YT(C1.trRef).toFixed(1);
    s += '<line class="c-ref-line" x1="' + C1G.L + '" x2="' + (C1G.W - C1G.R) + '" y1="' + ty + '" y2="' + ty + '"/>';
    s += '<text class="c-ref" x="' + (C1G.W - C1G.R) + '" y="' + (c1YT(C1.trRef) - 3).toFixed(1) + '" text-anchor="end">' + L.trRef + '</text>';
    var d = 'M' + c1X(0).toFixed(1) + ',' + c1YT(C1.tr[0][1]).toFixed(1);
    for (var i = 1; i < C1.tr.length; i++) {
      d += 'H' + c1X(C1.tr[i][0]).toFixed(1) + 'V' + c1YT(C1.tr[i][1]).toFixed(1);
    }
    d += 'H' + c1X(C1.domain).toFixed(1);
    s += '<path class="c-tr-area" d="' + d + 'V' + C1G.TrY1 + 'H' + c1X(0).toFixed(1) + 'Z"/>';
    s += '<path class="c-tr" d="' + d + '"/>';
    [1, 7, 13, 19].forEach(function (t, k) {
      s += '<text class="c-axis" x="' + c1X(t).toFixed(1) + '" y="' + (C1G.TrY1 + 14) + '" text-anchor="middle">' + L.xl[k] + '</text>';
    });
    C1.scenes.forEach(function (sc) { s += '<circle cx="' + c1X(sc.t).toFixed(1) + '" cy="' + (C1G.TrY1 + 4) + '" r="1.5" fill="#9aa1a9"/>'; });
    s += '<g id="c1cur">' +
      '<line id="c1curL" class="c-cur" x1="0" x2="0" y1="' + (C1G.LakeY0 - 4) + '" y2="' + (C1G.TrY1 + 4) + '"/>' +
      '<circle id="c1curLk" cx="0" cy="0" r="4.6" fill="none" stroke="#15171a" stroke-width="1.4"/>' +
      '<circle id="c1curTr" cx="0" cy="0" r="4.6" fill="none" stroke="#15171a" stroke-width="1.4"/>' +
      '</g>';
    s += '<rect id="c1hit" class="c-hit" x="' + C1G.L + '" y="4" width="' + (C1G.W - C1G.L - C1G.R) + '" height="' + (C1G.TrY1 + 20) + '"/>';
    svg.innerHTML = s;
    selectScene(C1.idx);
  }
  function selectScene(i) {
    i = clamp(i, 0, C1.scenes.length - 1);
    C1.idx = i;
    var lg = lang();
    var sc = C1.scenes[i];
    var L = c1Labels();
    var lake = c1LakeAt(sc.t), tr = c1TrAt(sc.t);
    var x = c1X(sc.t), yl = c1YL(lake.v), yt = c1YT(tr);
    var ln = document.getElementById('c1curL'); if (!ln) return;
    ln.setAttribute('x1', x.toFixed(1)); ln.setAttribute('x2', x.toFixed(1));
    var a = document.getElementById('c1curLk'); a.setAttribute('cx', x.toFixed(1)); a.setAttribute('cy', yl.toFixed(1));
    var b = document.getElementById('c1curTr'); b.setAttribute('cx', x.toFixed(1)); b.setAttribute('cy', yt.toFixed(1));
    document.getElementById('c1Date').textContent = c1DateLabel(sc.t, lg);
    var lv = lake.anchored ? (lake.v % 1 === 0 ? String(lake.v) : lake.v.toFixed(1)) : '≈' + lake.v.toFixed(1);
    document.getElementById('c1Lake').textContent = lv + ' ft';
    document.getElementById('c1Tr').textContent = tr + (L.perDay || '/day');
    document.getElementById('c1Note').textContent = (I18().c1notes || [])[i] || sc.note[lg];
  }
  function c1SceneFromEvent(ev) {
    var svg = document.getElementById('c1svg'); if (!svg) return;
    var r = svg.getBoundingClientRect();
    var px = (ev.clientX - r.left) / r.width * C1G.W;
    var t = (px - C1G.L) / (C1G.W - C1G.L - C1G.R) * C1.domain;
    var best = 0, bd = 1e9;
    C1.scenes.forEach(function (sc, i) { var dd = Math.abs(sc.t - t); if (dd < bd) { bd = dd; best = i; } });
    if (best !== C1.idx) selectScene(best);
  }

  /* ------------------------------------------------------------------
     Chart 2 — 1881 → 1914 timeline
     ------------------------------------------------------------------ */
  var C2 = {
    y0: 1881, y1: 1914, frEnd: 1889.55, usStart: 1904.3, year: 1881,
    events: [
      { y: 1881, note: { ko: '1881년 — 프랑스가 수에즈처럼 수면 높이로 곧장 파는 수로식으로 착공했다.', en: '1881 — France starts a sea-level cut, as at Suez.' } },
      { y: 1889, note: { ko: '1889년 — 산사태·차그레스강 홍수·황열을 버티지 못하고 회사가 파산했다. 사망자는 2만 명을 넘었다.', en: '1889 — landslides, Chagres floods and yellow fever beat the company: bankruptcy, and more than 20,000 dead.' } },
      { y: 1894, note: { ko: '1894년 — 새 프랑스 회사가 공사를 재개했지만 자금과 산사태로 제자리걸음이었다.', en: '1894 — a new French company resumes work, but money and landslides keep it in place.' } },
      { y: 1904, note: { ko: '1904년 — 미국이 프랑스 회사의 자산과 공사권을 4,000만 달러에 사들였다.', en: '1904 — the United States buys the French company’s assets and concession for $40 million.' } },
      { y: 1906, note: { ko: '1906년 — 수로식을 버리고 갑문·호수식으로 확정했다. “산을 깎지 말고 호수로 덮자.”', en: '1906 — the sea-level plan is dropped for locks and a lake: “don’t cut the mountain, cover it with a lake.”' } },
      { y: 1913, note: { ko: '1913년 — 가툰 댐이 완성되고 쿨레브라 컷이 뚫렸다.', en: '1913 — Gatun Dam is finished and the Culebra Cut is opened.' } },
      { y: 1914, note: { ko: '1914년 8월 15일 — 파나마 운하가 공식 개통했다.', en: '15 Aug 1914 — the Panama Canal officially opens.' } }
    ]
  };
  function c2Labels() { return I18().c2l; }
  var C2G = { W: 360, H: 122, L: 12, R: 12, barY: 46, barH: 18 };
  function c2x(y) { return C2G.L + (clamp(y, C2.y0, C2.y1) - C2.y0) / (C2.y1 - C2.y0) * (C2G.W - C2G.L - C2G.R); }
  function c2Phase(y) { return y <= 1889 ? 'fr' : (y >= 1904 ? 'us' : 'gap'); }
  function renderTimeline() {
    var svg = document.getElementById('c2svg'); if (!svg) return;
    var lg = lang(), L = c2Labels();
    var W = C2G.W, x1 = W - C2G.R, by = C2G.barY, bh = C2G.barH;
    var s = '';
    var xFr = c2x(1881), xFrEnd = c2x(C2.frEnd), xUs0 = c2x(C2.usStart), xUs1 = x1;
    s += '<rect class="c-seg-fr" x="' + xFr + '" y="' + by + '" width="' + (xFrEnd - xFr).toFixed(1) + '" height="' + bh + '" rx="2"/>';
    s += '<rect class="c-seg-gap" x="' + xFrEnd.toFixed(1) + '" y="' + by + '" width="' + (xUs0 - xFrEnd).toFixed(1) + '" height="' + bh + '" rx="2"/>';
    s += '<rect class="c-seg-us" x="' + xUs0.toFixed(1) + '" y="' + by + '" width="' + (xUs1 - xUs0).toFixed(1) + '" height="' + bh + '" rx="2"/>';
    s += '<text class="c-seg-lab" x="' + ((xFr + xFrEnd) / 2).toFixed(1) + '" y="' + (by - 5) + '" text-anchor="middle">' + L.frSeg + '</text>';
    s += '<text class="c-seg-lab c-seg-lab-d" x="' + ((xFrEnd + xUs0) / 2).toFixed(1) + '" y="' + (by - 5) + '" text-anchor="middle">' + L.gapSeg + '</text>';
    s += '<text class="c-seg-lab c-seg-lab-u" x="' + ((xUs0 + xUs1) / 2).toFixed(1) + '" y="' + (by - 5) + '" text-anchor="middle">' + L.usSeg + '</text>';
    C2.events.forEach(function (e) {
      var x = c2x(e.y).toFixed(1);
      s += '<line class="c-grid" x1="' + x + '" x2="' + x + '" y1="' + (by + bh) + '" y2="' + (by + bh + 4) + '"/>';
      s += '<circle cx="' + x + '" cy="' + (by + bh + 6) + '" r="1.6" fill="#6f747b"/>';
    });
    [1881, 1889, 1904, 1914].forEach(function (y) {
      var x = c2x(y), anch = (y === 1881) ? 'start' : (y === 1914 ? 'end' : 'middle');
      s += '<text class="c-yr" x="' + x.toFixed(1) + '" y="' + (by + bh + 17) + '" text-anchor="' + anch + '">' + y + '</text>';
    });
    s += '<g id="c2mk"><line class="c-marker" x1="0" x2="0" y1="' + (by - 4) + '" y2="' + (by + bh + 4) + '"/>' +
      '<path class="c-marker-g" d="M-4,' + (by - 9) + ' L4,' + (by - 9) + ' L0,' + (by - 3) + ' Z"/>' +
      '<circle cx="0" cy="' + (by + bh / 2) + '" r="4.4" fill="#fff" stroke="#b3261e" stroke-width="1.8"/></g>';
    s += '<rect id="c2hit" class="c-hit" x="0" y="0" width="' + W + '" height="' + C2G.H + '"/>';
    svg.innerHTML = s;
    updateTimeline();
  }
  function updateTimeline() {
    var lg = lang(), L = c2Labels(), y = C2.year, ph = c2Phase(y);
    var mk = document.getElementById('c2mk'); if (!mk) return;
    mk.setAttribute('transform', 'translate(' + c2x(y).toFixed(1) + ',0)');
    document.getElementById('c2Year').textContent = String(y);
    var pill = document.getElementById('c2Phase');
    pill.textContent = L.phaseNames[ph];
    pill.className = 'ch-phase' + (ph === 'gap' ? ' is-gap' : (ph === 'us' ? ' is-us' : ''));
    document.getElementById('c2Method').textContent = ph === 'fr' ? L.mFr : (ph === 'gap' ? L.mGap : L.mUs);
    document.getElementById('c2Deaths').textContent = ph === 'fr' ? L.dFr : (ph === 'gap' ? L.dGap : L.dUs);
    var start = ph === 'fr' ? 1881 : (ph === 'us' ? 1904 : 1890);
    var el = y - start + 1;
    document.getElementById('c2Years').textContent = (I18().yearFmt || 'year {n}').replace('{n}', String(el));
    var note = '';
    var notes = I18().c2notes || [];
    C2.events.forEach(function (e, ei) { if (e.y <= y) note = notes[ei] || e.note[lg]; });
    document.getElementById('c2Note').textContent = note;
  }

  /* ------------------------------------------------------------------
     init / render
     ------------------------------------------------------------------ */
  function init() {
    var svg1 = document.getElementById('c1svg');
    if (svg1) {
      var dragging = false;
      svg1.addEventListener('pointerdown', function (ev) { dragging = true; try { svg1.setPointerCapture(ev.pointerId); } catch (e) {} c1SceneFromEvent(ev); });
      svg1.addEventListener('pointermove', function (ev) { if (dragging) c1SceneFromEvent(ev); });
      var endDrag = function () { dragging = false; };
      svg1.addEventListener('pointerup', endDrag); svg1.addEventListener('pointercancel', endDrag);
      var pv = document.getElementById('c1Prev'), nx = document.getElementById('c1Next');
      if (pv) pv.addEventListener('click', function () { selectScene(C1.idx - 1); });
      if (nx) nx.addEventListener('click', function () { selectScene(C1.idx + 1); });
    }
    var rng = document.getElementById('c2range');
    if (rng) {
      rng.addEventListener('input', function () { C2.year = parseInt(rng.value, 10); updateTimeline(); });
      var svg2 = document.getElementById('c2svg');
      if (svg2) svg2.addEventListener('click', function (ev) {
        var r = svg2.getBoundingClientRect();
        var px = (ev.clientX - r.left) / r.width * C2G.W;
        var y = Math.round(C2.y0 + (px - C2G.L) / (C2G.W - C2G.L - C2G.R) * (C2.y1 - C2.y0));
        C2.year = clamp(y, C2.y0, C2.y1); rng.value = String(C2.year); updateTimeline();
      });
    }
    render();
  }
  function render() { renderDroughtChart(); renderTimeline(); }

  window.IB_CHARTS = { init: init, render: render, C1: C1, C2: C2, selectScene: selectScene };
})();
