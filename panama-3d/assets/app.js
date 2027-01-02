/* =====================================================================
   INSIGHT BRIEF — 파나마 운하 3D 인터랙티브 기사
   · MapLibre GL JS 5.24.2 (BSD-3-Clause)  : 3D 지형
   · OpenFreeMap / OpenMapTiles (OSM ODbL)  : 벡터 타일
   · AWS Open Data Terrain Tiles (Terrarium): DEM
   · 종단 단면: 같은 DEM에서 운하 중심선 고도를 뽑아 SVG로 그림 (assets/profile.js)
   ===================================================================== */
(function () {
  'use strict';

  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  var lerp = function (a, b, t) { return a + (b - a) * t; };
  var ease = function (t) { return 1 - Math.pow(1 - t, 3); };

  /* ------------------------------------------------------------------
     GEO DATA
     ------------------------------------------------------------------ */
  var PROFILE = window.PANAMA_PROFILE;
  var L = PROFILE.key.L;                       // km, Atlantic → Pacific along the canal route
  var STEPS = PROFILE.steps;                   // [[sEnd, level], …] water-level staircase (km, m)
  var LAKE_I = 0;
  for (var si = 0; si < STEPS.length; si++) if (STEPS[si][1] === 26) LAKE_I = si;
  var LAKE_S0 = STEPS[LAKE_I - 1][0], LAKE_S1 = STEPS[LAKE_I][0];
  var LAKE_NORMAL = 26.0, LAKE_DRY = 24.4;     // 85 ft → 80 ft

  var ROUTE = [[9.392, -79.928], [9.360, -79.921], [9.330, -79.923], [9.300, -79.924], [9.272, -79.922],
    [9.250, -79.913], [9.220, -79.900], [9.190, -79.875], [9.160, -79.835], [9.130, -79.775],
    [9.118, -79.715], [9.118, -79.699], [9.095, -79.682], [9.070, -79.660], [9.045, -79.640],
    [9.020, -79.622], [9.007, -79.607], [8.995, -79.593], [8.978, -79.580], [8.955, -79.568],
    [8.930, -79.560], [8.900, -79.545]];
  var ROUTE_LL = ROUTE.map(function (p) { return [p[1], p[0]]; });

  var R_EARTH = 6371008.8;
  function geoDist(a, b) {
    var toR = Math.PI / 180, dLat = (b[1] - a[1]) * toR, dLon = (b[0] - a[0]) * toR;
    var s = Math.sin(dLat / 2) * Math.sin(dLat / 2) + Math.cos(a[1] * toR) * Math.cos(b[1] * toR) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return 2 * R_EARTH * Math.asin(Math.min(1, Math.sqrt(s)));
  }
  var R_CUM = [0];
  for (var ri = 1; ri < ROUTE_LL.length; ri++) R_CUM.push(R_CUM[ri - 1] + geoDist(ROUTE_LL[ri - 1], ROUTE_LL[ri]));
  var R_TOTAL = R_CUM[R_CUM.length - 1];

  function routeAtKm(s) {
    var d = clamp(s / L, 0, 1) * R_TOTAL;
    var i = 0;
    while (i < ROUTE_LL.length - 2 && R_CUM[i + 1] < d) i++;
    var seg = Math.max(1e-9, R_CUM[i + 1] - R_CUM[i]);
    var f = clamp((d - R_CUM[i]) / seg, 0, 1);
    var a = ROUTE_LL[i], b = ROUTE_LL[i + 1];
    var lon = lerp(a[0], b[0], f), lat = lerp(a[1], b[1], f);
    var brg = Math.atan2(Math.sin((b[0] - a[0]) * Math.PI / 180) * Math.cos(b[1] * Math.PI / 180),
      Math.cos(lat * Math.PI / 180) * Math.sin(b[1] * Math.PI / 180) - Math.sin(lat * Math.PI / 180) * Math.cos(b[1] * Math.PI / 180) * Math.cos((b[0] - a[0]) * Math.PI / 180)) * 180 / Math.PI;
    return { lon: lon, lat: lat, brg: (brg + 360) % 360 };
  }
  function routeSliceGeo(t) {
    // GeoJSON Feature<LineString> from the Atlantic to fraction t of the route
    t = clamp(t, 0, 1);
    var d = t * R_TOTAL, out = [ROUTE_LL[0]];
    for (var i = 1; i < ROUTE_LL.length; i++) {
      if (R_CUM[i] <= d) { out.push(ROUTE_LL[i]); }
      else {
        var seg = Math.max(1e-9, R_CUM[i] - R_CUM[i - 1]);
        var f = clamp((d - R_CUM[i - 1]) / seg, 0, 1);
        out.push([lerp(ROUTE_LL[i - 1][0], ROUTE_LL[i][0], f), lerp(ROUTE_LL[i - 1][1], ROUTE_LL[i][1], f)]);
        break;
      }
    }
    if (out.length < 2) out = [ROUTE_LL[0], ROUTE_LL[0]];
    return { type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates: out } };
  }

  /* ------------------------------------------------------------------
     STAGE DATA
     ------------------------------------------------------------------ */
  var STAGE_S = [PROFILE.key.st1, PROFILE.key.st2, PROFILE.key.st3, PROFILE.key.st4, PROFILE.key.st5];
  var STAGE_LL = [
    [9.392, -79.928],   // 1 Atlantic entrance (Limon Bay / Colón)
    [9.2715, -79.9225], // 2 Gatun Locks
    null,               // 3 Gatun Lake (computed on route)
    [9.045, -79.640],   // 4 Culebra Cut
    [8.900, -79.545]    // 5 Pacific exit (Balboa)
  ];
  (function () { var p = routeAtKm(STAGE_S[2]); STAGE_LL[2] = [p.lat, p.lon]; })();

  var I18N = window.IB_I18N || {};
  var LANG = (function () {
    var l = (document.documentElement.lang || 'ko').toLowerCase();
    if (l.indexOf('zh') === 0) return 'zh';
    if (l.indexOf('ja') === 0) return 'ja';
    if (l.indexOf('en') === 0) return 'en';
    return 'ko';
  })();
  var BASE = (function () {
    var el = document.querySelector('script[src$="assets/app.js"]');
    if (!el) return '';
    var src = el.getAttribute('src') || '';
    return src.replace(/assets\/app\.js.*$/, '');
  })();
  var STAGE_TXT = {};
  STAGE_TXT[LANG] = I18N[LANG].stages;
  var SIML = {};
  SIML[LANG] = I18N[LANG].siml;
  var UI = I18N[LANG].ui;

  // camera per stage (MapLibre): center [lon, lat], zoom, pitch, bearing
  var CAMS = [
    { center: [-79.922, 9.360], zoom: 12.0, pitch: 56, bearing: 148 },
    { center: [-79.9225, 9.2660], zoom: 13.2, pitch: 60, bearing: 150 },
    { center: [-79.815, 9.128], zoom: 11.1, pitch: 55, bearing: 148 },
    { center: [-79.652, 9.036], zoom: 12.6, pitch: 64, bearing: 150 },
    { center: [-79.590, 8.972], zoom: 12.4, pitch: 60, bearing: 155 }
  ];

  /* ------------------------------------------------------------------
     STATE
     ------------------------------------------------------------------ */
  var state = { stage: 0, k: 0, s: 0, drought: false, lang: LANG, mapReady: false };
  var map = null, mapShipPos = { lon: ROUTE_LL[0][0], lat: ROUTE_LL[0][1], brg: 148 };

  /* ------------------------------------------------------------------
     SIMULATOR (SVG cross-section)
     ------------------------------------------------------------------ */
  var SIM = { W: 1000, H: 300, x0: 26, x1: 982, Y0: 252, BOT: 297 };
  function X(s) { return SIM.x0 + (clamp(s, 0, L) / L) * (SIM.x1 - SIM.x0); }
  function yElev(e) { e = Math.max(0, e); return e <= 30 ? SIM.Y0 - e * 4.0 : SIM.Y0 - 120 - (e - 30) * 1.28; }
  function stepLevel(s) {
    for (var i = 0; i < STEPS.length; i++) if (s < STEPS[i][0]) return STEPS[i][1];
    return 0;
  }
  function waterAt(s, dry) {
    var lvl = stepLevel(s);
    if (dry && lvl === 26) lvl = LAKE_DRY;
    return lvl;
  }
  var NS = 'http://www.w3.org/2000/svg';
  function svgEl(tag, attrs) {
    var el = document.createElementNS(NS, tag);
    if (attrs) for (var k in attrs) el.setAttribute(k, attrs[k]);
    return el;
  }
  var simShip = null, hydroG = null, simLabelEls = {};

  function buildSim() {
    var svg = $('#sim');
    svg.innerHTML = '';
    var defs = svgEl('defs');
    defs.innerHTML =
      '<linearGradient id="gEarth" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0" stop-color="#27435a"/><stop offset="0.55" stop-color="#152739"/><stop offset="1" stop-color="#0a1522"/></linearGradient>' +
      '<linearGradient id="gWater" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0" stop-color="#b8f4ff"/><stop offset="0.45" stop-color="#45d4f7"/><stop offset="1" stop-color="#1291c9"/></linearGradient>' +
      '<linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1">' +
      '<stop offset="0" stop-color="#0a1a2c" stop-opacity="0"/><stop offset="1" stop-color="#0a1a2c" stop-opacity="0.55"/></linearGradient>' +
      '<filter id="fGlow" x="-20%" y="-200%" width="140%" height="500%"><feGaussianBlur stdDeviation="3.2"/></filter>';
    svg.appendChild(defs);

    // hairlines (26 m reference + sea level)
    var gl = svgEl('g', { opacity: '0.8' });
    gl.appendChild(svgEl('line', { x1: SIM.x0, y1: SIM.Y0, x2: SIM.x1, y2: SIM.Y0, stroke: 'rgba(255,255,255,.18)', 'stroke-width': 1, 'stroke-dasharray': '2 5' }));
    svg.appendChild(gl);

    // earth silhouette from the real DEM profile
    var d = 'M' + SIM.x0 + ',' + yElev(0).toFixed(1);
    var line = 'M' + SIM.x0 + ',' + yElev(0).toFixed(1);
    for (var i = 0; i < PROFILE.terr.length; i++) {
      var p = PROFILE.terr[i];
      var px = X(p[0]).toFixed(1), py = yElev(p[1]).toFixed(1);
      d += 'L' + px + ',' + py;
      line += 'L' + px + ',' + py;
    }
    d += 'L' + SIM.x1 + ',' + yElev(0).toFixed(1) + 'L' + SIM.x1 + ',' + SIM.BOT + 'L' + SIM.x0 + ',' + SIM.BOT + 'Z';
    svg.appendChild(svgEl('path', { d: d, fill: 'url(#gEarth)', stroke: 'none' }));
    svg.appendChild(svgEl('path', { d: line, fill: 'none', stroke: '#6f9dbb', 'stroke-width': 1.5, 'stroke-linejoin': 'round', opacity: '0.95' }));

    hydroG = svgEl('g', { id: 'hydro' });
    svg.appendChild(hydroG);

    // queue of waiting ships (drought only)
    var q = svgEl('g', { id: 'queue', opacity: '0' });
    for (var j = 0; j < 8; j++) {
      var qx = X(2.2 + (j % 4) * 2.9), qy = SIM.Y0 - 5 - Math.floor(j / 4) * 9;
      q.appendChild(svgEl('path', { d: 'M' + (qx - 6) + ',' + qy + ' h9 l4,3.4 h-13 z', fill: '#ffd166', opacity: '0.9' }));
    }
    svg.appendChild(q);
    simLabelEls.queue = q;

    // ship
    simShip = svgEl('g', { id: 'simShip' });
    simShip.innerHTML =
      '<ellipse cx="1" cy="2.5" rx="24" ry="2.4" fill="#38e8ff" opacity="0.28"/>' +
      '<path d="M-24,-13 H13 L26,0 H-24 Z" fill="#f1e6cd" stroke="#0b1622" stroke-width="1.4"/>' +
      '<rect x="-23.5" y="-23" width="7" height="10" fill="#dbe6f0" stroke="#0b1622" stroke-width="1"/>' +
      '<rect x="-15" y="-19.5" width="6" height="6.5" fill="#ffd166"/><rect x="-8" y="-19.5" width="6" height="6.5" fill="#e0503f"/>' +
      '<rect x="-1" y="-19.5" width="6" height="6.5" fill="#38e8ff"/><rect x="6" y="-19.5" width="6" height="6.5" fill="#f1e6cd"/>' +
      '<rect x="-15" y="-13" width="27" height="1.5" fill="#0b1622" opacity="0.5"/>';
    svg.appendChild(simShip);
  }

  function drawHydro() {
    if (!hydroG) return;
    var g = hydroG;
    g.innerHTML = '';
    var dry = state.drought, lakeLvl = dry ? LAKE_DRY : LAKE_NORMAL;
    // water bands per step segment
    var prevEnd = 0;
    for (var i = 0; i < STEPS.length; i++) {
      var sEnd = STEPS[i][0], lvl = STEPS[i][1];
      var x0 = X(prevEnd), x1 = X(sEnd);
      if (lvl === 26 && dry) lvl = LAKE_DRY;
      if (lvl > 0) {
        var y = yElev(lvl);
        g.appendChild(svgEl('rect', { x: x0, y: y - 4, width: Math.max(0.5, x1 - x0), height: 12, fill: '#38e8ff', opacity: '0.28', filter: 'url(#fGlow)' }));
        g.appendChild(svgEl('rect', { x: x0, y: y, width: Math.max(0.5, x1 - x0), height: 6.5, fill: 'url(#gWater)', rx: 1.2 }));
      }
      prevEnd = sEnd;
    }
    // lock gates at every water-level step
    for (var gi = 1; gi < STEPS.length; gi++) {
      var sb = STEPS[gi - 1][0], lo = STEPS[gi - 1][1], hi = STEPS[gi][1];
      if (lo === 26 && dry) lo = LAKE_DRY;
      if (hi === 26 && dry) hi = LAKE_DRY;
      if (Math.abs(hi - lo) < 0.01) continue;
      var gyTop = yElev(Math.max(lo, hi)), gyBot = yElev(Math.min(lo, hi));
      g.appendChild(svgEl('rect', { x: X(sb) - 1.3, y: gyTop, width: 2.6, height: Math.max(1, gyBot - gyTop), fill: '#ffd166', opacity: '0.95' }));
    }
    // normal lake level line in drought
    if (dry) {
      var lx0 = X(LAKE_S0), lx1 = X(LAKE_S1), ly0 = yElev(LAKE_NORMAL), ly1 = yElev(LAKE_DRY);
      g.appendChild(svgEl('rect', { x: lx0, y: ly0, width: lx1 - lx0, height: Math.max(0.5, ly1 - ly0), fill: '#e0503f', opacity: '0.5' }));
      g.appendChild(svgEl('line', { x1: lx0, y1: ly0, x2: lx1, y2: ly0, stroke: '#ffb9a8', 'stroke-width': 1.4, 'stroke-dasharray': '5 4' }));
    }
    if (simLabelEls.queue) simLabelEls.queue.setAttribute('opacity', dry ? '1' : '0');
    // ship position
    updateSimShip();
  }

  function updateSimShip() {
    if (!simShip) return;
    var x = X(state.s), lvl = waterAt(state.s, state.drought), y = yElev(lvl);
    simShip.setAttribute('transform', 'translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ')');
    var se = $('#simElev');
    if (se) se.textContent = (lvl % 1 === 0 ? String(lvl) : lvl.toFixed(1)) + ' m';
  }

  function buildSimLabels() {
    var box = $('#simLabels');
    box.innerHTML = '';
    function mk(id, cls, html, leftPct, topPct) {
      var el = document.createElement('div');
      el.className = 'sl ' + cls; el.id = id; el.innerHTML = html;
      el.style.left = leftPct.toFixed(2) + '%';
      el.style.top = topPct.toFixed(2) + '%';
      box.appendChild(el);
      simLabelEls[id] = el;
      return el;
    }
    var pctX = function (s) { return X(s) / SIM.W * 100; };
    var pctY = function (e) { return yElev(e) / SIM.H * 100; };
    mk('slAtl', 'sl-low sl-edge-l', '', pctX(0), pctY(0) + 2.5);
    mk('slPac', 'sl-low sl-edge-r', '', pctX(L), pctY(0) + 2.5);
    mk('slLocks', '', '', pctX(11.0), pctY(26) - 9.0);
    mk('slLake', '', '', pctX(33.5), pctY(26) - 6.0);
    mk('slCut', '', '', pctX(48.0), pctY(26) - 6.0);
    mk('slQueue', 'sl-low sl-drought', '', pctX(7.2), pctY(0) - 6.5);
    simLabelEls.slQueue.style.transform = 'translate(-50%,-100%)';
    updateSimLabelText();
  }
  function updateSimLabelText() {
    var t = SIML[state.lang];
    var dry = state.drought;
    if (simLabelEls.slAtl) simLabelEls.slAtl.textContent = t.atl + ' 0 m';
    if (simLabelEls.slPac) simLabelEls.slPac.textContent = t.pac + ' 0 m';
    if (simLabelEls.slLocks) simLabelEls.slLocks.innerHTML = '<b>+26 m</b>' + t.locks;
    if (simLabelEls.slLake) simLabelEls.slLake.innerHTML = '<b>' + (dry ? '24.4 m ▼' : '26 m') + '</b>' + t.lake + (dry ? '<i>' + t.dry + '</i>' : '');
    if (simLabelEls.slCut) simLabelEls.slCut.innerHTML = '<b>12.6 km</b>' + t.cut;
    if (simLabelEls.slQueue) { simLabelEls.slQueue.style.display = dry ? 'block' : 'none'; simLabelEls.slQueue.textContent = t.q; }
  }

  /* ------------------------------------------------------------------
     MAPLIBRE
     ------------------------------------------------------------------ */
  var RAMPS = {
    normal: [0, '#08161f', 30, '#0e2a33', 90, '#17444c', 200, '#2a636b', 400, '#4f8a8b', 700, '#84a79d', 1100, '#c3c9b4'],
    drought: [0, '#1d150c', 30, '#2f2113', 90, '#452f16', 200, '#63451f', 400, '#8a622d', 700, '#b48a4a', 1100, '#e0c288']
  };
  var WCOL = { normal: '#0b3550', drought: '#1a3442' };

  function clone(o) { return JSON.parse(JSON.stringify(o)); }
  function patchPaint(layer, patch) { layer.paint = Object.assign({}, layer.paint || {}, patch); return layer; }

  function buildStyle(base) {
    var byId = {};
    base.layers.forEach(function (l) { byId[l.id] = l; });
    var out = [];
    out.push({ id: 'background', type: 'background', paint: { 'background-color': '#050c16' } });
    out.push({ id: 'm3d-colorrelief', type: 'color-relief', source: 'm3d-dem-aux',
      paint: { 'color-relief-opacity': 0.94, 'color-relief-color': ['interpolate', ['linear'], ['elevation']].concat(RAMPS.normal) } });
    out.push({ id: 'm3d-hillshade', type: 'hillshade', source: 'm3d-dem-aux',
      paint: { 'hillshade-exaggeration': 0.82, 'hillshade-illumination-direction': 315, 'hillshade-illumination-anchor': 'viewport',
        'hillshade-shadow-color': 'rgba(2, 6, 18, 0.9)', 'hillshade-highlight-color': 'rgba(255, 214, 150, 0.72)', 'hillshade-accent-color': 'rgba(80, 150, 255, 0.32)' } });
    if (byId.water) out.push(patchPaint(clone(byId.water), { 'fill-color': WCOL.normal, 'fill-antialias': false }));
    if (byId.waterway) out.push(patchPaint(clone(byId.waterway), { 'line-color': '#1d4d6a', 'line-opacity': 0.85 }));
    var roadPatch = {
      highway_path: { 'line-color': '#6f86a3', 'line-opacity': 0.45 },
      highway_minor: { 'line-color': '#7f93ad', 'line-opacity': 0.5 },
      highway_major_casing: { 'line-color': 'rgba(26,14,4,0.9)' },
      highway_major_inner: { 'line-color': '#ffb347' },
      highway_major_subtle: { 'line-color': '#3a4c63' },
      highway_motorway_casing: { 'line-color': 'rgba(26,12,2,0.95)' },
      highway_motorway_inner: { 'line-color': '#ffd27a' },
      highway_motorway_subtle: { 'line-color': '#4a5c73' }
    };
    ['highway_path', 'highway_minor', 'highway_major_casing', 'highway_major_subtle', 'highway_major_inner',
      'highway_motorway_casing', 'highway_motorway_subtle', 'highway_motorway_inner'].forEach(function (id) {
      if (!byId[id]) return;
      var l = clone(byId[id]); patchPaint(l, roadPatch[id]);
      if (id === 'highway_major_inner') l.paint['line-width'] = ['interpolate', ['exponential', 1.3], ['zoom'], 10, 1.6, 13, 3.6, 20, 16];
      if (id === 'highway_motorway_inner') l.paint['line-width'] = ['interpolate', ['exponential', 1.4], ['zoom'], 6, 1, 10, 2.2, 14, 5, 20, 20];
      if (id === 'highway_minor') l.paint['line-width'] = ['interpolate', ['exponential', 1.55], ['zoom'], 11, 1, 14, 2, 20, 12];
      out.push(l);
    });
    ['boundary_state', 'boundary_country_z0-4', 'boundary_country_z5-'].forEach(function (id) {
      if (byId[id]) out.push(patchPaint(clone(byId[id]), { 'line-color': '#33506e', 'line-opacity': 0.5 }));
    });
    out.push({ id: 'm3d-label-place', type: 'symbol', source: 'openmaptiles', 'source-layer': 'place',
      filter: ['all', ['match', ['geometry-type'], ['MultiPoint', 'Point'], true, false],
        ['match', ['get', 'class'], ['town', 'city', 'village'], true, false],
        ['<=', ['to-number', ['get', 'rank']], 8]],
      layout: { 'text-field': ['coalesce', ['get', 'name:latin'], ['get', 'name']], 'text-font': ['Noto Sans Regular'],
        'text-size': ['interpolate', ['linear'], ['zoom'], 8, 9, 11, 11, 14, 14], 'text-transform': 'uppercase',
        'text-letter-spacing': 0.12, 'text-max-width': 8, 'text-padding': 10 },
      paint: { 'text-color': '#d6e8f6', 'text-halo-color': 'rgba(3,10,20,.92)', 'text-halo-width': 1.8, 'text-halo-blur': 0.4, 'text-opacity': 0.82 } });

    // route layers
    out.push({ id: 'route-glow', type: 'line', source: 'route',
      layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: { 'line-color': '#22d3ee', 'line-width': ['interpolate', ['linear'], ['zoom'], 9, 9, 12, 12, 15, 16], 'line-opacity': 0.36, 'line-blur': 10 } });
    out.push({ id: 'route-casing', type: 'line', source: 'route',
      layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: { 'line-color': '#02060c', 'line-width': ['interpolate', ['linear'], ['zoom'], 9, 5.2, 12, 7.4, 15, 10], 'line-opacity': 0.9 } });
    out.push({ id: 'route-core', type: 'line', source: 'route',
      layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: { 'line-color': '#38e8ff', 'line-width': ['interpolate', ['linear'], ['zoom'], 9, 3.2, 12, 4.6, 15, 6.4], 'line-opacity': 1 } });
    out.push({ id: 'route-hi', type: 'line', source: 'route',
      layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: { 'line-color': '#ffffff', 'line-width': 1.2, 'line-opacity': 0.85, 'line-blur': 0.6 } });
    out.push({ id: 'route-done-glow', type: 'line', source: 'routeDone',
      layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: { 'line-color': '#ffb347', 'line-width': ['interpolate', ['linear'], ['zoom'], 9, 12, 12, 15, 15, 20], 'line-opacity': 0.34, 'line-blur': 9 } });
    out.push({ id: 'route-done', type: 'line', source: 'routeDone',
      layout: { 'line-cap': 'round', 'line-join': 'round' },
      paint: { 'line-color': '#ffd166', 'line-width': ['interpolate', ['linear'], ['zoom'], 9, 3.4, 12, 4.8, 15, 6.6], 'line-opacity': 1 } });
    base.layers = out;
    return base;
  }

  function initMap() {
    if (!window.maplibregl) throw new Error('maplibre missing');
    return fetch(BASE + 'vendor/ofm-styles/dark.json').then(function (r) { return r.json(); }).then(function (base) {
      var style = buildStyle(base);
      style.name = 'ib-panama-3d';
      style.sources['openmaptiles'] = style.sources['openmaptiles'] || { type: 'vector', url: 'https://tiles.openfreemap.org/planet' };
      style.glyphs = style.glyphs || 'https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf';
      style.sources['m3d-dem'] = { type: 'raster-dem', encoding: 'terrarium', tileSize: 256, maxzoom: 15,
        tiles: ['https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'], attribution: 'Terrain Tiles (Mapzen/AWS)' };
      style.sources['m3d-dem-aux'] = { type: 'raster-dem', encoding: 'terrarium', tileSize: 256, maxzoom: 15,
        tiles: ['https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'], attribution: 'Terrain Tiles (Mapzen/AWS)' };
      style.sources['route'] = { type: 'geojson', data: { type: 'Feature', properties: {}, geometry: { type: 'LineString', coordinates: ROUTE_LL } } };
      style.sources['routeDone'] = { type: 'geojson', data: { type: 'FeatureCollection', features: [] } };
      style.sky = { 'sky-color': '#06101f', 'horizon-color': '#ff9a52', 'fog-color': '#0b1524',
        'sky-horizon-blend': 0.5, 'horizon-fog-blend': 0.7, 'fog-ground-blend': 0.3, 'atmosphere-blend': 0.5 };
      style.light = { anchor: 'map', intensity: 0.42, color: '#ffe2b8', position: [1.2, 300, 40] };

      var c0 = CAMS[0];
      map = new maplibregl.Map({
        container: 'map', style: style, center: c0.center, zoom: c0.zoom, pitch: c0.pitch, bearing: c0.bearing,
        maxPitch: 75, antialias: true, fadeDuration: 0, attributionControl: false, maxTileCacheSize: 120,
        dragRotate: true, touchPitch: true, validateStyle: false
      });
      map.addControl(new maplibregl.AttributionControl({ compact: true, customAttribution: '© OpenFreeMap © OpenMapTiles © OpenStreetMap contributors · Terrain Tiles (Mapzen/AWS)' }), 'bottom-left');

      return new Promise(function (resolve, reject) {
        var done = false;
        var guard = setTimeout(function () { if (!done) reject(new Error('map load timeout')); }, 45000);
        map.once('load', function () {
          clearTimeout(guard);
          done = true;
          try { map.setTerrain({ source: 'm3d-dem', exaggeration: 1.5 }); } catch (e) {}
          state.mapReady = true;
          window.__map = map;
          updateMarkers();
          updateMapShip();
          updateDoneRoute();
          resolve();
        });
        map.on('error', function (e) { if (!done && e && e.error && /WebGL/i.test(String(e.error))) reject(e.error); });
      });
    });
  }

  function flyToStage(i, immediate) {
    if (!map || !state.mapReady) return;
    var c = CAMS[i];
    try {
      map.easeTo({ center: c.center, zoom: c.zoom, pitch: c.pitch, bearing: c.bearing, duration: immediate ? 0 : 1600, easing: function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; } });
    } catch (e) {}
  }

  function setDroughtPaints() {
    if (!map || !state.mapReady) return;
    var r = state.drought ? RAMPS.drought : RAMPS.normal;
    map.setPaintProperty('m3d-colorrelief', 'color-relief-color', ['interpolate', ['linear'], ['elevation']].concat(r));
    map.setPaintProperty('water', 'fill-color', state.drought ? WCOL.drought : WCOL.normal);
  }

  /* ---------- HTML overlay markers + ship ---------- */
  var markerEls = [];
  function buildMarkers() {
    var box = $('#markers');
    box.innerHTML = '';
    markerEls = [];
    STAGES_KEYS.forEach(function (_, i) {
      var el = document.createElement('div');
      el.className = 'mk';
      el.innerHTML = '<div class="mk-lab"></div><button type="button" class="mk-dot" aria-label="STAGE ' + (i + 1) + '">' + (i + 1) + '</button>';
      el.querySelector('.mk-dot').addEventListener('click', function (ev) { ev.stopPropagation(); setStage(i, false); });
      box.appendChild(el);
      markerEls.push(el);
    });
    // ship overlay
    var ship = document.createElement('div');
    ship.className = 'mk mk-ship';
    ship.style.pointerEvents = 'none';
    ship.innerHTML = '<div class="mk-ship-rot" style="position:absolute;left:0;top:0">' +
      '<svg width="30" height="30" viewBox="-15 -15 30 30" style="position:absolute;left:-15px;top:-15px;display:block">' +
      '<circle r="11" fill="rgba(255,209,102,.22)"/>' +
      '<path d="M0,-11 L4.4,-2 L4.4,8.6 L-4.4,8.6 L-4.4,-2 Z" fill="#ffd166" stroke="#0b1622" stroke-width="1.2"/>' +
      '<rect x="-2.4" y="-2.4" width="4.8" height="3.6" fill="#0b1622" opacity=".55"/></svg></div>';
    box.appendChild(ship);
    markerEls.ship = ship;
  }
  var STAGES_KEYS = [0, 1, 2, 3, 4];

  var rafPending = false;
  function scheduleOverlay() {
    if (rafPending) return;
    rafPending = true;
    requestAnimationFrame(function () { rafPending = false; updateMarkers(); updateMapShip(); });
  }
  function updateMarkers() {
    if (!map || !state.mapReady) return;
    for (var i = 0; i < 5; i++) {
      var p = map.project([STAGE_LL[i][1], STAGE_LL[i][0]]);
      markerEls[i].style.transform = 'translate(' + p.x.toFixed(1) + 'px,' + p.y.toFixed(1) + 'px)';
    }
  }
  function updateMapShip() {
    if (!map || !state.mapReady || !markerEls.ship) return;
    var pt = routeAtKm(state.s);
    var p = map.project([pt.lon, pt.lat]);
    markerEls.ship.style.transform = 'translate(' + p.x.toFixed(1) + 'px,' + p.y.toFixed(1) + 'px)';
    var rot = pt.brg - map.getBearing();
    var r = markerEls.ship.firstChild;
    r.style.transform = 'rotate(' + rot.toFixed(1) + 'deg)';
    mapShipPos = pt;
  }
  function updateDoneRoute() {
    if (!map || !state.mapReady) return;
    var src = map.getSource('routeDone');
    if (src && src.setData) {
      var t = clamp(state.s / L, 0.004, 1);
      src.setData(t >= 0.999 ? { type: 'FeatureCollection', features: [routeSliceGeo(1)] } : { type: 'FeatureCollection', features: [routeSliceGeo(t)] });
    }
  }

  /* ------------------------------------------------------------------
     UI: chips, slider, stage card, drought
     ------------------------------------------------------------------ */
  var animId = 0;
  function animateShipTo(sFrom, sTarget, dur, done) {
    cancelAnimationFrame(animId);
    var t0 = performance.now();
    if (dur <= 0) { state.s = sTarget; updateSimShip(); updateMapShip(); updateHud(); if (done) done(); return; }
    function step(now) {
      var t = clamp((now - t0) / dur, 0, 1), e = ease(t);
      state.s = lerp(sFrom, sTarget, e);
      updateSimShip(); updateMapShip(); updateHud();
      if (t < 1) animId = requestAnimationFrame(step);
      else { state.s = sTarget; updateSimShip(); updateMapShip(); updateHud(); updateDoneRoute(); if (done) done(); }
    }
    animId = requestAnimationFrame(step);
  }

  function buildChips() {
    var box = $('#stageBtns');
    box.innerHTML = '';
    var arr = STAGE_TXT[state.lang];
    for (var i = 0; i < 5; i++) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'chip' + (i === state.stage ? ' on' : '');
      b.setAttribute('role', 'tab'); b.setAttribute('aria-selected', i === state.stage ? 'true' : 'false');
      b.dataset.i = i;
      b.innerHTML = '<span class="n">' + (i + 1) + '</span><span>' + arr[i].chip + '</span>';
      box.appendChild(b);
    }
    markerEls.slice(0, 5).forEach(function (m, i) {
      var lab = m.querySelector('.mk-lab'); if (lab) lab.textContent = arr[i].chip;
    });
  }

  function elevOf(stage, dry) {
    if (stage === 0 || stage === 4) return 0;
    return dry ? 24.4 : 26;
  }

  function updateHud() {
    var t = STAGE_TXT[state.lang][state.stage];
    var s = SIML[state.lang];
    var k = state.k, near = Math.abs(k - Math.round(k)) < 0.06;
    $('#hudStep').textContent = (near ? s.step + ' ' + (state.stage + 1) : s.step + ' ' + (Math.floor(k) + 1) + '→' + (Math.floor(k) + 2)) + ' / 5';
    $('#hudName').textContent = near ? t.name : UI.underway;
    var e = state.drought ? elevOf(state.stage, true) : elevOf(state.stage, false);
    if (!near) e = waterAt(state.s, state.drought);
    var eTxt = (e % 1 === 0 ? String(e) : e.toFixed(1));
    $('#hudElev').textContent = state.s.toFixed(1) + ' km · ' + UI.elev + (state.stage === 1 && near ? '+' : '') + eTxt + ' m';
    $('#droughtFlag').hidden = !state.drought;
    $('#droughtFlag').textContent = UI.droughtFlag;
  }

  function renderStageCard() {
    var t = STAGE_TXT[state.lang][state.stage];
    var s = SIML[state.lang];
    var card = $('#stageCard');
    card.classList.remove('swap'); void card.offsetWidth; card.classList.add('swap');
    $('#scPos').textContent = UI.scPos.replace('{n}', String(state.stage + 1)).replace('{km}', STAGE_S[state.stage].toFixed(1));
    $('#scTitle').textContent = t.title;
    $('#scText').textContent = t.text;
    var nums = $('#scNums'); nums.innerHTML = '';
    t.nums.forEach(function (n) {
      var d = document.createElement('div');
      d.innerHTML = '<dt>' + n[0] + '</dt><dd>' + n[1] + '</dd>';
      nums.appendChild(d);
    });
    $('#scFr').textContent = t.fr;
    var dn = $('#scDrought');
    dn.hidden = !state.drought;
    dn.textContent = UI.droughtNote;
    // sim elevation readout + lake label
    updateSimLabelText();
    updateSimShip();
    // chips + slider
    $$('#stageBtns .chip').forEach(function (c, i) {
      c.classList.toggle('on', i === state.stage);
      c.setAttribute('aria-selected', i === state.stage ? 'true' : 'false');
    });
    var onChip = $('#stageBtns .chip.on');
    if (onChip && onChip.scrollIntoView) { try { onChip.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' }); } catch (e) {} }
    $$('#markers .mk').forEach(function (m, i) { if (m.classList && !m.classList.contains('mk-ship')) m.classList.toggle('on', i === state.stage); });
    var sl = $('#progress'); if (sl && document.activeElement !== sl) sl.value = String(state.stage * 100);
  }

  function setStage(i, immediate) {
    i = clamp(i, 0, 4);
    var from = state.s;
    state.stage = i; state.k = i;
    var target = STAGE_S[i];
    renderStageCard();
    flyToStage(i, immediate);
    animateShipTo(from, target, immediate ? 0 : 1000, function () { updateDoneRoute(); });
  }

  function setDrought(on) {
    state.drought = !!on;
    $$('#droughtSeg button').forEach(function (b) {
      var isOn = (b.dataset.d === '1') === state.drought;
      b.classList.toggle('on', isOn); b.setAttribute('aria-pressed', isOn ? 'true' : 'false');
    });
    $('#droughtStats').hidden = !state.drought;
    $('#scDrought').hidden = !state.drought;
    setDroughtPaints();
    drawHydro();
    updateSimLabelText();
    updateHud();
    $('#scDrought').textContent = UI.droughtNote;
    // stage 2..4 numbers: lake level label inside card updates via text only
    if (state.mapReady) {
      // when the map is in drought, briefly bump terrain to draw the eye
    }
  }

  function initAds() {
    if (!window.__ibAdsAllowed) return;
    $$('.adsbygoogle').forEach(function () {
      try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
    });
  }

  /* ------------------------------------------------------------------
     BOOT
     ------------------------------------------------------------------ */
  function boot() {
    buildSim();
    buildSimLabels();
    drawHydro();
    buildMarkers();
    buildChips();
    if (window.IB_CHARTS) window.IB_CHARTS.init();

    // chip clicks (delegated)
    $('#stageBtns').addEventListener('click', function (ev) {
      var c = ev.target.closest ? ev.target.closest('.chip') : null;
      if (c) setStage(parseInt(c.dataset.i, 10), false);
    });
    // slider
    var sl = $('#progress');
    sl.addEventListener('input', function () {
      cancelAnimationFrame(animId);
      var k = clamp(parseInt(sl.value, 10) / 100, 0, 4);
      state.k = k;
      var i = Math.min(3, Math.floor(k)), f = k - i;
      state.s = STAGE_S[i] + (STAGE_S[i + 1] - STAGE_S[i]) * f;
      updateSimShip(); updateMapShip(); updateHud();
      var r = Math.round(k);
      if (Math.abs(k - r) < 0.06 && r !== state.stage) {
        state.stage = r; renderStageCard(); flyToStage(r, false);
      }
      updateDoneRoute();
    });
    sl.addEventListener('change', function () {
      var r = Math.round(clamp(parseInt(sl.value, 10) / 100, 0, 4));
      setStage(r, false);
    });
    // drought toggle
    $('#droughtSeg').addEventListener('click', function (ev) {
      var b = ev.target.closest ? ev.target.closest('button') : null;
      if (!b) return;
      setDrought(b.dataset.d === '1');
    });
    // touch hint
    var hint = $('#touchHint');
    var hideHint = function () { hint.classList.add('hide'); };
    ['pointerdown', 'touchstart', 'wheel'].forEach(function (evName) {
      var m = document.getElementById('map');
      if (m) m.addEventListener(evName, hideHint, { passive: true, once: true });
    });
    setTimeout(hideHint, 14000);

    // initial state
    state.stage = 0; state.k = 0; state.s = STAGE_S[0];
    renderStageCard();
    updateHud();
    updateSimShip();
    initAds();

    // map (async, failure-safe)
    Promise.resolve().then(initMap).then(function () {
      window.__READY = true;
      updateMarkers(); updateMapShip(); updateDoneRoute();
      ['move', 'zoom', 'rotate', 'pitch', 'resize'].forEach(function (ev) { map.on(ev, scheduleOverlay); });
      map.on('dragstart', hideHint);
    }).catch(function (err) {
      window.__MAP_ERROR = String(err && err.stack || err);
      var fb = $('#mapFallback'); if (fb) fb.hidden = false;
      var mk = $('#markers'); if (mk) mk.style.display = 'none';
      var h = $('#touchHint'); if (h) h.style.display = 'none';
      window.__READY = true;
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

})();
