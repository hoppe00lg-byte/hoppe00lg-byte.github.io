/* =====================================================================
   INSIGHT BRIEF — Submarine Cables 3D interactive article (KO/EN/ZH/JA)
   · MapLibre GL JS 5.24.2 (BSD-3-Clause)   : dark ocean basemap
   · deck.gl 9.3.12 (MIT) / MapboxOverlay   : ArcLayer (great-circle arcs) · ScatterplotLayer
   · OpenFreeMap / OpenMapTiles (OSM ODbL)  : vector tiles · glyphs
   · Landing-point coordinates & cable specs: TeleGeography Submarine Cable Map API v3 (CC BY-SA 4.0)
   ===================================================================== */
(function () {
  'use strict';

  var DATA = window.SUB_DATA;
  if (!DATA) return;
  var $ = function (s) { return document.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };

  var state = { tab: 'all', sim: false, ready: false, spinning: false, spinTimer: null };

  var RUST = [255, 104, 88];
  var DIM = [150, 128, 104];

  /* ------------------------------------------------------------------
     MAPLIBRE STYLE (dark ocean, subtle borders, muted country labels)
     ------------------------------------------------------------------ */
  var STYLE = {
    version: 8,
    sources: {
      ofm: { type: 'vector', url: 'https://tiles.openfreemap.org/planet' }
    },
    glyphs: 'https://tiles.openfreemap.org/fonts/{fontstack}/{range}.pbf',
    layers: [
      { id: 'bg', type: 'background', paint: { 'background-color': '#0e2033' } },
      { id: 'water', type: 'fill', source: 'ofm', 'source-layer': 'water',
        paint: { 'fill-color': '#04182c', 'fill-antialias': false } },
      { id: 'border', type: 'line', source: 'ofm', 'source-layer': 'boundary',
        filter: ['==', ['get', 'admin_level'], 2],
        paint: {
          'line-color': '#6c9cc4',
          'line-opacity': ['interpolate', ['linear'], ['zoom'], 0, 0.22, 2, 0.36, 4, 0.5],
          'line-width': ['interpolate', ['linear'], ['zoom'], 0, 0.45, 2, 0.7, 4, 1.1, 6, 1.5]
        } },
      { id: 'country-labels', type: 'symbol', source: 'ofm', 'source-layer': 'place',
        filter: ['all', ['==', ['get', 'class'], 'country'], ['has', 'iso_a2'], ['>=', ['get', 'rank'], 1]],
        layout: {
          'text-field': ['coalesce', ['get', 'name:en'], ['get', 'name']],
          'text-font': ['Noto Sans Regular'],
          'text-size': ['interpolate', ['linear'], ['zoom'], 0, 8.5, 2, 10, 4, 12.5],
          'text-transform': 'uppercase',
          'text-letter-spacing': 0.14,
          'text-max-width': 7,
          'text-padding': 6
        },
        paint: {
          'text-color': '#54799c',
          'text-halo-color': 'rgba(4,16,30,0.9)',
          'text-halo-width': 1.2,
          'text-opacity': 0.9
        } }
    ]
  };

  var map = null, overlay = null;

  /* ------------------------------------------------------------------
     MAP INIT
     ------------------------------------------------------------------ */
  function showFallback() {
    var f = $('#mapFallback'); if (f) f.hidden = false;
    window.__MAP_ERROR = window.__MAP_ERROR || 'init';
  }

  function initMap() {
    if (!window.maplibregl || !window.deck) { showFallback(); return; }
    var cam = DATA.tabs[0].cam;
    try {
      map = new maplibregl.Map({
        container: 'map', style: STYLE,
        center: cam.center, zoom: cam.zoom, pitch: cam.pitch, bearing: cam.bearing,
        minZoom: -0.6, maxZoom: 7.5, maxPitch: 64,
        attributionControl: false, fadeDuration: 0, maxTileCacheSize: 120,
        dragRotate: true, touchPitch: true, validateStyle: false, antialias: true,
        renderWorldCopies: true
      });
    } catch (e) { showFallback(); return; }

    map.on('error', function (e) {
      if (!state.ready && e && e.error && /webgl|context/i.test(String(e.error))) {
        window.__MAP_ERROR = String(e.error);
        showFallback();
      }
    });
    map.once('load', onMapLoad);
    map.on('dragstart', hideHint); map.on('touchstart', hideHint); map.on('zoomstart', hideHint);
  }

  function onMapLoad() {
    state.ready = true;
    window.__map = map;

    map.addSource('sub-labels', { type: 'geojson', data: emptyFC() });
    map.addLayer({
      id: 'sub-labels', type: 'symbol', source: 'sub-labels',
      layout: {
        'text-field': ['get', 't'],
        'text-font': ['Noto Sans Regular'],
        'text-size': ['get', 'size'],
        'text-variable-anchor': ['top', 'bottom', 'left', 'right'],
        'text-radial-offset': 0.85,
        'text-justify': 'auto',
        'text-padding': 5,
        'text-allow-overlap': false,
        'text-ignore-placement': false
      },
      paint: {
        'text-color': ['get', 'color'],
        'text-halo-color': 'rgba(2,10,20,0.94)',
        'text-halo-width': 1.6,
        'text-halo-blur': 0.2
      }
    });

    overlay = new deck.MapboxOverlay({ interleaved: false, layers: [] });
    map.addControl(overlay);

    applyState(false);
    window.__READY = true;
  }

  function emptyFC() { return { type: 'FeatureCollection', features: [] }; }

  /* ------------------------------------------------------------------
     DECK.GL LAYERS
     ------------------------------------------------------------------ */
  var LABEL_COLOR = { kr: '#d7f7ff', choke: '#ffd166', city: '#e3eef9', dom: '#9dbad2' };
  var LABEL_SIZE = { kr: 12, choke: 11.5, city: 11, dom: 10 };

  function labelsFC(ids) {
    var feats = [];
    DATA.labels.forEach(function (l) {
      if (ids.indexOf(l.id) === -1) return;
      feats.push({
        type: 'Feature', geometry: { type: 'Point', coordinates: l.p },
        properties: { t: l.t, kind: l.kind, color: LABEL_COLOR[l.kind] || '#e3eef9', size: LABEL_SIZE[l.kind] || 11 }
      });
    });
    return { type: 'FeatureCollection', features: feats };
  }

  function buildLayers() {
    var t = state.tab, sim = state.sim;
    var glow = [], core = [];
    DATA.corridors.forEach(function (c) {
      if (c.tabs.indexOf(t) === -1) return;
      var simCut = sim && t === 'redsea' && c.id === 'aae1';
      c.segs.forEach(function (sg) {
        var isCut = simCut && sg.seg === 'redsea';
        var beyond = simCut && sg.seg === 'med';
        var col = isCut ? RUST : (beyond ? DIM : c.color);
        var alpha = isCut ? 95 : (beyond ? 70 : 235);
        var w = (isCut || beyond) ? 2.4 : c.w;
        glow.push({ s: sg.s, t: sg.t, c: col, a: Math.round(alpha * 0.24), w: w * 3.2 });
        core.push({ s: sg.s, t: sg.t, c: col, a: alpha, w: w });
      });
    });
    if (sim && t === 'redsea') {
      DATA.reroute.segs.forEach(function (sg) {
        glow.push({ s: sg.s, t: sg.t, c: DATA.reroute.color, a: 74, w: DATA.reroute.w * 3.2 });
        core.push({ s: sg.s, t: sg.t, c: DATA.reroute.color, a: 240, w: DATA.reroute.w });
      });
    }

    var arcProps = {
      greatCircle: true,
      data: null,
      getSourcePosition: function (d) { return d.s; },
      getTargetPosition: function (d) { return d.t; },
      getSourceColor: function (d) { return [d.c[0], d.c[1], d.c[2], d.a]; },
      getTargetColor: function (d) { return [d.c[0], d.c[1], d.c[2], d.a]; },
      getWidth: function (d) { return d.w; },
      getHeight: 0.5,
      pickable: false
    };

    var layers = [];
    layers.push(new deck.ArcLayer(Object.assign({}, arcProps, { id: 'arc-glow', data: glow, getHeight: 0.42 })));
    layers.push(new deck.ArcLayer(Object.assign({}, arcProps, { id: 'arc-core', data: core })));

    var isKr = t === 'kr';
    var intl = [], dom = [];
    DATA.krPoints.forEach(function (p) { (p.intl ? intl : dom).push(p); });

    layers.push(new deck.ScatterplotLayer({
      id: 'kr-intl', data: intl,
      getPosition: function (d) { return d.p; },
      getFillColor: isKr ? [255, 209, 102, 255] : [150, 236, 255, 235],
      getLineColor: [4, 20, 36, 230], lineWidthUnits: 'pixels', getLineWidth: 1.2,
      stroked: true, filled: true,
      radiusUnits: 'meters', getRadius: 9000,
      radiusMinPixels: isKr ? 5.5 : 3.4, radiusMaxPixels: 9,
      pickable: false
    }));
    layers.push(new deck.ScatterplotLayer({
      id: 'kr-dom', data: dom, visible: isKr,
      getPosition: function (d) { return d.p; },
      getFillColor: [140, 190, 230, 225],
      getLineColor: [4, 20, 36, 230], lineWidthUnits: 'pixels', getLineWidth: 0.9,
      stroked: true, filled: true,
      radiusUnits: 'meters', getRadius: 9000,
      radiusMinPixels: 3.4, radiusMaxPixels: 7,
      pickable: false
    }));

    var chokes = [
      { p: [43.35, 12.6], hot: true },   // Bab el-Mandeb
      { p: [32.53, 29.97], hot: false }, // Suez
      { p: [100.6, 2.9], hot: false },   // Malacca
      { p: [-5.35, 35.95], hot: false }  // Gibraltar
    ];
    var showChokes = (t === 'eu' || t === 'redsea');
    layers.push(new deck.ScatterplotLayer({
      id: 'chokes', data: showChokes ? chokes : [], visible: showChokes,
      getPosition: function (d) { return d.p; },
      getFillColor: [255, 209, 102, 26],
      stroked: true, filled: true,
      getLineColor: [255, 209, 102, 220],
      lineWidthUnits: 'pixels', getLineWidth: 1.4,
      radiusUnits: 'meters', getRadius: 10000,
      radiusMinPixels: 5, radiusMaxPixels: 24, pickable: false
    }));
    if (showChokes) {
      var hotChoke = [{ p: [43.35, 12.6] }];
      layers.push(new deck.ScatterplotLayer({
        id: 'choke-hot', data: hotChoke,
        getPosition: function (d) { return d.p; },
        getFillColor: sim ? [255, 104, 88, 70] : [255, 209, 102, 46],
        stroked: true, filled: true,
        getLineColor: sim ? [255, 140, 100, 255] : [255, 209, 102, 240],
        lineWidthUnits: 'pixels', getLineWidth: sim ? 2.2 : 1.6,
        radiusUnits: 'pixels', getRadius: sim ? 22 : 12, pickable: false
      }));
    }
    return layers;
  }

  /* ------------------------------------------------------------------
     UI STATE
     ------------------------------------------------------------------ */
  function buildTabs() {
    var host = $('#tabBtns');
    host.innerHTML = '';
    DATA.tabs.forEach(function (t, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'chip'; b.setAttribute('role', 'tab');
      b.setAttribute('data-i', String(i)); b.setAttribute('aria-selected', 'false');
      b.innerHTML = '<span class="k">' + ('0' + (i + 1)) + '</span>' + t.chip;
      b.addEventListener('click', function () {
        state.tab = t.id;
        state.sim = (t.id === 'redsea');
        applyState(true);
      });
      host.appendChild(b);
    });
    $$('#simSeg button').forEach(function (b) {
      b.addEventListener('click', function () {
        var on = b.getAttribute('data-s') === '1';
        state.sim = on;
        if (on && state.tab !== 'redsea') state.tab = 'redsea';
        applyState(true);
      });
    });
  }

  function setCard(tab) {
    var c = tab.card;
    $('#scPos').textContent = c.pos;
    $('#scTitle').textContent = c.title;
    $('#scText').textContent = c.text;
    var dl = $('#scNums');
    dl.innerHTML = '';
    c.nums.forEach(function (n) {
      var d = document.createElement('div');
      var dt = document.createElement('dt'); dt.textContent = n[0];
      var dd = document.createElement('dd'); dd.textContent = n[1];
      d.appendChild(dt); d.appendChild(dd); dl.appendChild(d);
    });
    $('#scFr').textContent = c.fr;
    var simEl = $('#scSim');
    if (state.sim && c.simNote) { simEl.textContent = c.simNote; simEl.hidden = false; }
    else { simEl.hidden = true; simEl.textContent = ''; }
    var card = $('#stageCard');
    card.classList.remove('swap'); void card.offsetWidth; card.classList.add('swap');
  }

  function applyState(fly) {
    var tab = null, idx = 0;
    DATA.tabs.forEach(function (t, i) { if (t.id === state.tab) { tab = t; idx = i; } });
    if (!tab) { tab = DATA.tabs[0]; state.tab = 'all'; idx = 0; }
    if (state.sim && state.tab !== 'redsea') state.sim = false;

    // chips
    $$('#tabBtns .chip').forEach(function (b) {
      var on = b.getAttribute('data-i') === String(idx);
      b.classList.toggle('on', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    // sim segmented control
    $$('#simSeg button').forEach(function (b) {
      var on = (b.getAttribute('data-s') === '1') === !!state.sim;
      b.classList.toggle('on', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    // hud
    $('#hudStep').textContent = tab.card.pos.split(' · ')[0];
    $('#hudName').textContent = tab.hud.name;
    $('#hudVal').textContent = tab.hud.val;
    var flag = $('#simFlag');
    flag.hidden = !state.sim;
    // sim stats + hint
    var stats = $('#simStats');
    if (state.sim && tab.card.simStats) {
      stats.innerHTML = '';
      tab.card.simStats.forEach(function (s) {
        var d = document.createElement('div');
        d.innerHTML = '<span></span><b></b>';
        d.querySelector('span').textContent = s[0];
        d.querySelector('b').textContent = s[1];
        stats.appendChild(d);
      });
      stats.hidden = false;
    } else { stats.hidden = true; stats.innerHTML = ''; }
    var ui = DATA.ui || {};
    $('#segHint').textContent = state.sim
      ? (ui.segOn || 'Red Sea leg cut — the orange arc is the detour')
      : (ui.segOff || 'Turn on to cut the Red Sea leg and light up the detour');

    setCard(tab);

    if (state.ready) {
      try {
        var fc = labelsFC(tab.labels || []);
        map.getSource('sub-labels').setData(fc);
        window.__LABELS = fc.features.length;
        var L = buildLayers();
        overlay.setProps({ layers: L });
        window.__LAYER_IDS = L.map(function (l) { return l.id; });
      } catch (e) { /* keep UI alive */ }
      if (fly) {
        var cam = tab.cam;
        try {
          map.easeTo({
            center: cam.center, zoom: cam.zoom, pitch: cam.pitch, bearing: cam.bearing,
            duration: 1500, easing: function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
          });
        } catch (e2) {}
      }
    }
  }

  function hideHint() {
    var h = $('#touchHint'); if (h) h.classList.add('hide');
    stopSpin();
  }

  /* ------------------------------------------------------------------
     AUTO-ROTATE (optional)
     ------------------------------------------------------------------ */
  function stopSpin() {
    if (state.spinning) {
      state.spinning = false;
      if (state.spinTimer) { clearInterval(state.spinTimer); state.spinTimer = null; }
      var b = $('#spinBtn'); if (b) { b.classList.remove('on'); b.setAttribute('aria-pressed', 'false'); }
    }
  }
  function toggleSpin() {
    var btn = $('#spinBtn');
    if (state.spinning) { stopSpin(); return; }
    if (!state.ready) return;
    state.spinning = true;
    btn.classList.add('on'); btn.setAttribute('aria-pressed', 'true');
    state.spinTimer = setInterval(function () {
      if (!map) return;
      map.setBearing((map.getBearing() + 0.35) % 360);
    }, 50);
  }

  /* ------------------------------------------------------------------
     BOOT
     ------------------------------------------------------------------ */
  function boot() {
    if ($('#adSlot') && !window.__ibAdsAllowed) $('#adSlot').classList.add('is-local');
    buildTabs();
    applyState(false);
    var sb = $('#spinBtn'); if (sb) sb.addEventListener('click', toggleSpin);
    initMap();
    // expose for QA harness
    window.__SUB = {
      state: state,
      setTab: function (id) {
        state.tab = id; state.sim = (id === 'redsea'); applyState(true);
      },
      setSim: function (on) {
        state.sim = !!on; if (on) state.tab = 'redsea'; applyState(true);
      }
    };
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
