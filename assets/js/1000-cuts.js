/* =========================================================
   INSIGHT BRIEF — 1000 CUTS (1000칼 썰기)
   무료 브라우저 썰기 게임 · Canvas 2D · 모바일 최우선
   - 원목 도마 위 물체(비누·점토·젤리·치즈)를 탭/스페이스바로 썰기
   - 10 → 25 → 50 → 100 → 250 → 500 → 1000컷 라운드
   - Web Audio 합성 효과음(음소거 토글), localStorage 최고 기록, 결과 공유
   - 화면 문구는 HTML의 data-msg-* / data-tpl-* 에서 읽습니다.
     (이 파일에는 한글·영문 문구를 넣지 않아 /en/ 판과 같은 엔진을 씁니다)
   ========================================================= */
(function () {
  'use strict';

  var app = document.getElementById('gcApp');
  if (!app) return;
  var D = app.dataset;

  var stage = document.getElementById('gcStage');
  var canvas = document.getElementById('gcCanvas');
  if (!stage || !canvas || !canvas.getContext) return;
  var ctx = canvas.getContext('2d');

  var LANG = (document.documentElement.getAttribute('lang') || 'ko').toLowerCase().indexOf('en') === 0 ? 'en' : 'ko';
  var LOC = LANG === 'en' ? 'en-US' : 'ko-KR';

  var ROUNDS = [10, 25, 50, 100, 250, 500, 1000];
  var TOTAL = 1000;
  var MAX_SLICES = 46;
  var COMBO_MS = 900;

  /* ---------------- 오브젝트 팔레트 ---------------- */
  var OBJ = {
    soap:   { top: '#f8eedb', front: '#f0e1c3', right: '#d9c29b', edge: '#c9ae84', crumb: '#f2e6cd',
              mark: '#bda37a', wob: 0.45, pitch: 1150, thick: 1.00, alpha: 1,
              thump: 150, thumpGain: 0.14, name: 'soap' },
    clay:   { top: '#cd7f61', front: '#bd6a4d', right: '#97523b', edge: '#7f4230', crumb: '#c97e64',
              mark: '#8f4a35', wob: 0.28, pitch: 720, thick: 1.04, alpha: 1,
              thump: 120, thumpGain: 0.2, name: 'clay' },
    jelly:  { top: '#ff93b6', front: '#ff6f9c', right: '#d64a76', edge: '#b93a63', crumb: '#ffa6c2',
              mark: '#c4446c', wob: 1.5, pitch: 1750, thick: 0.92, alpha: 0.94,
              thump: 90, thumpGain: 0.1, name: 'jelly' },
    cheese: { top: '#f9d475', front: '#f2c452', right: '#d5a232', edge: '#bb8b22', crumb: '#f6d47e',
              mark: '#c19a30', wob: 0.22, pitch: 880, thick: 1.02, alpha: 1,
              thump: 135, thumpGain: 0.16, name: 'cheese' }
  };
  var OBJ_KEYS = ['soap', 'clay', 'jelly', 'cheese'];

  /* ---------------- 상태 ---------------- */
  var S = {
    object: 'soap',
    cuts: 0,
    started: false,
    done: false,
    startMs: 0,
    endMs: 0,
    lastTapMs: 0,
    combo: 0,
    maxCombo: 0,
    tapTimes: [],
    slices: null,
    marks: [],
    chips: [],
    shavings: [],
    confetti: [],
    squash: 0,
    push: 0,
    wobPhase: 0,
    wobAmp: 0,
    knife: { t: 0, dur: 0, x: 0.5, on: false },
    flash: { t: 0, x: 0.5 },
    floaters: [],
    roundIdx: 0,
    muted: false
  };

  var store = loadStore();
  if (store.muted) S.muted = true;
  if (store.obj && OBJ[store.obj]) S.object = store.obj;

  /* ---------------- DOM ---------------- */
  var elTime = document.getElementById('gcTime');
  var elCuts = document.getElementById('gcCuts');
  var elCps = document.getElementById('gcCps');
  var elCombo = document.getElementById('gcCombo');
  var elBest = document.getElementById('gcBest');
  var elRoundTag = document.getElementById('gcRoundTag');
  var elBanner = document.getElementById('gcBanner');
  var elBannerMain = document.getElementById('gcBannerMain');
  var elBannerSub = document.getElementById('gcBannerSub');
  var btnSound = document.getElementById('gcSound');
  var elSegs = [].slice.call(document.querySelectorAll('.gc-seg'));
  var objBtns = [].slice.call(document.querySelectorAll('.gc-obj'));
  var btnRestart = document.getElementById('gcRestart');
  var btnShare = document.getElementById('gcShare');
  var btnClear = document.getElementById('gcClear');
  var result = document.getElementById('gcResult');
  var resBadge = document.getElementById('gcResBadge');
  var resTime = document.getElementById('gcResTime');
  var resCps = document.getElementById('gcResCps');
  var resCombo = document.getElementById('gcResCombo');
  var resObj = document.getElementById('gcResObj');
  var btnResAgain = document.getElementById('gcResAgain');
  var btnResShare = document.getElementById('gcResShare');
  var btnResClose = document.getElementById('gcResClose');
  var toastEl = document.getElementById('gcToast');

  var bannerTimer = 0, toastTimer = 0;

  /* ---------------- 유틸 ---------------- */
  function fmt(n) {
    try { return Number(n).toLocaleString(LOC); } catch (e) { return String(n); }
  }
  function pad(n) { return n < 10 ? '0' + n : '' + n; }
  function fmtTime(sec) {
    if (!isFinite(sec) || sec <= 0) return '0:00.0';
    var m = Math.floor(sec / 60);
    var s = sec - m * 60;
    return m + ':' + (s < 10 ? '0' : '') + s.toFixed(1);
  }
  function fmtCps(v) {
    if (!isFinite(v) || v <= 0) return '0.0';
    return v.toFixed(1);
  }
  function tpl(key, vars) {
    var s = (D[key] || '').replace(/\\n/g, '\n');
    return s.replace(/\{(\w+)\}/g, function (m, k) { return vars[k] != null ? vars[k] : m; });
  }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function hash(n) {
    var x = Math.sin(n * 127.1 + 311.7) * 43758.5453;
    return x - Math.floor(x);
  }

  /* ---------------- 저장 ---------------- */
  function loadStore() {
    try {
      var raw = localStorage.getItem('ib1000cuts.v1');
      var o = raw ? JSON.parse(raw) : null;
      return o && typeof o === 'object' ? o : {};
    } catch (e) { return {}; }
  }
  function saveStore() {
    store.obj = S.object;
    store.muted = S.muted;
    try { localStorage.setItem('ib1000cuts.v1', JSON.stringify(store)); } catch (e) { /* 사생활 모드 등 */ }
  }

  /* ---------------- 레이아웃 ---------------- */
  var L = null, cssW = 0, cssH = 0, dpr = 1;

  function measure() {
    var r = stage.getBoundingClientRect();
    cssW = Math.max(280, Math.round(r.width));
    cssH = Math.max(260, Math.round(r.height));
    dpr = Math.min(window.devicePixelRatio || 1, 2.5);
    canvas.width = Math.round(cssW * dpr);
    canvas.height = Math.round(cssH * dpr);
    canvas.style.width = cssW + 'px';
    canvas.style.height = cssH + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    L = computeLayout(cssW, cssH);
  }

  function computeLayout(W, H) {
    var bw = Math.min(W * 0.62, H * 1.12, 470);
    var bh = bw * 0.42 * OBJ[S.object].thick;
    var depth = bw * 0.22;
    var cx = W * 0.5;
    var boardW = Math.min(W * 0.94, bw * 1.95, 900);
    var boardTop = H * 0.60;
    var boardBottom = H * 0.945;
    var baseY = boardBottom - (boardBottom - boardTop) * 0.30;
    return {
      W: W, H: H, bw: bw, bh: bh, depth: depth, cx: cx,
      boardW: boardW, boardTop: boardTop, boardBottom: boardBottom,
      baseY: baseY, yTop: baseY - bh,
      x0: cx - bw / 2, x1: cx + bw / 2
    };
  }

  /* ---------------- 게임 흐름 ---------------- */
  function resetGame(announce) {
    S.cuts = 0; S.started = false; S.done = false; S.startMs = 0; S.endMs = 0;
    S.lastTapMs = 0; S.combo = 0; S.maxCombo = 0; S.tapTimes = [];
    S.marks = []; S.chips = []; S.shavings = []; S.confetti = [];
    S.squash = 0; S.push = 0; S.wobAmp = 0; S.roundIdx = 0;
    S.knife.on = false; S.flash.t = 0; S.floaters = [];
    S.slices = makeSlices();
    stage.classList.remove('is-started');
    hideResult();
    hideBanner();
    L = computeLayout(cssW, cssH);
    syncProgress();
    syncHud(true);
    updateRoundTag();
    if (announce) toast(announce);
  }

  function makeSlices() {
    return [{ a: 0, b: 1 }];
  }

  function tap(xNorm) {
    if (S.done) return;
    ensureAudio();
    var now = performance.now();
    if (!S.started) {
      S.started = true;
      S.startMs = now;
      stage.classList.add('is-started');
    }
    var p = clamp(xNorm == null ? rnd(0.28, 0.72) : xNorm, 0.02, 0.98);

    S.cuts += 1;
    S.tapTimes.push(now);
    if (S.tapTimes.length > 40) S.tapTimes.shift();

    if (now - S.lastTapMs <= COMBO_MS && S.lastTapMs) S.combo += 1; else S.combo = 1;
    S.lastTapMs = now;
    if (S.combo > S.maxCombo) S.maxCombo = S.combo;

    splitAt(p);
    S.marks.push({ x: p, j: rnd(-0.012, 0.012), a: rnd(0.10, 0.3) });
    if (S.marks.length > 120) S.marks.shift();

    S.squash = 1;
    S.push = 1;
    S.wobAmp = 1;
    S.knife.on = true; S.knife.t = 0; S.knife.dur = 0.17; S.knife.x = p;
    S.flash.t = 1; S.flash.x = p;

    spawnChips(p);
    sfxChop();

    if (S.combo === 10 || S.combo === 25 || S.combo === 50 || (S.combo > 50 && S.combo % 25 === 0)) {
      S.floaters.push({ x: p, y: L.yTop - 6, txt: tpl('tplCombo', { n: S.combo }), life: 1, vy: -44, size: 15 });
    }

    while (S.roundIdx < ROUNDS.length && S.cuts >= ROUNDS[S.roundIdx]) {
      var n = S.roundIdx + 1;
      var target = ROUNDS[S.roundIdx];
      S.roundIdx += 1;
      milestone(n, target);
      if (S.cuts >= TOTAL) { finish(); break; }
    }

    syncHud();
    syncProgress();
    updateRoundTag();
  }

  function splitAt(p) {
    var sl = S.slices;
    var i = 0;
    for (; i < sl.length; i++) { if (p >= sl[i].a && p <= sl[i].b) break; }
    if (i >= sl.length) i = sl.length - 1;
    var cur = sl[i];
    var w = cur.b - cur.a;
    if (w > 1 / (MAX_SLICES + 4)) {
      if (sl.length >= MAX_SLICES) {
        /* 가장 좁은 이웃 두 조각을 합쳐 밀도를 유지합니다 */
        var best = 0, bw = 1e9;
        for (var k = 0; k < sl.length - 1; k++) {
          var ww = sl[k].b - sl[k].a + sl[k + 1].b - sl[k + 1].a;
          if (ww < bw) { bw = ww; best = k; }
        }
        sl.splice(best, 2, { a: sl[best].a, b: sl[best + 1].b });
        for (i = 0; i < sl.length; i++) { if (p >= sl[i].a && p <= sl[i].b) break; }
        if (i >= sl.length) i = sl.length - 1;
        cur = sl[i];
      }
      sl.splice(i, 1, { a: cur.a, b: p }, { a: p, b: cur.b });
    }
  }

  function spawnChips(p) {
    var O = OBJ[S.object];
    var x = L.x0 + p * L.bw;
    var n = S.object === 'jelly' ? 5 : 4;
    for (var i = 0; i < n; i++) {
      S.chips.push({
        x: x + rnd(-6, 6),
        y: L.yTop + rnd(-4, L.bh * 0.55),
        vx: rnd(-95, 95),
        vy: rnd(-230, -70),
        vr: rnd(-9, 9),
        rot: rnd(0, 6.28),
        size: rnd(2.2, 5.4),
        color: O.crumb,
        life: 1.5
      });
    }
    if (S.chips.length > 90) S.chips.splice(0, S.chips.length - 90);
  }

  function milestone(n, target) {
    elBannerMain.textContent = target >= TOTAL
      ? tpl('tplFinalBanner', { cuts: fmt(TOTAL) })
      : tpl('tplRound', { n: n, cuts: fmt(target) });
    elBannerSub.textContent = tpl('tplRoundSub', { cps: fmtCps(liveCps()), combo: fmt(S.maxCombo) });
    showBanner();
    burstConfetti(target >= 500 ? 46 : 26);
    sfxMilestone(n);
  }

  function finish() {
    S.done = true;
    S.endMs = performance.now();
    var ms = S.endMs - S.startMs;
    var sec = ms / 1000;
    var cps = TOTAL / Math.max(sec, 0.1);
    var prev = store.best && store.best.ms ? store.best.ms : 0;
    var isNew = !prev || ms < prev;
    if (isNew) store.best = { ms: ms, cps: cps, combo: S.maxCombo, obj: S.object, at: Date.now() };
    store.plays = (store.plays || 0) + 1;
    if (!store.bestCombo || S.maxCombo > store.bestCombo) store.bestCombo = S.maxCombo;
    saveStore();

    resTime.textContent = fmtTime(sec);
    resCps.textContent = fmtCps(cps);
    resCombo.textContent = '×' + fmt(S.maxCombo);
    resObj.textContent = D['obj' + S.object.charAt(0).toUpperCase() + S.object.slice(1)] || S.object;
    resBadge.textContent = D.msgRecord || '';
    if (isNew) resBadge.classList.add('is-on'); else resBadge.classList.remove('is-on');

    burstConfetti(90);
    sfxComplete();
    syncHud(true);
    showResult();
  }

  function liveCps() {
    if (!S.started) return 0;
    var now = S.done ? S.endMs : performance.now();
    var span = now - S.startMs;
    var recent = 1000;
    var cnt = 0;
    for (var i = S.tapTimes.length - 1; i >= 0; i--) {
      if (now - S.tapTimes[i] <= recent) cnt++; else break;
    }
    if (span < 2000) return S.cuts / Math.max(span / 1000, 0.3);
    return cnt;
  }

  function avgCps() {
    var now = S.done ? S.endMs : performance.now();
    if (!S.started || now <= S.startMs) return 0;
    return S.cuts / Math.max((now - S.startMs) / 1000, 0.2);
  }

  /* ---------------- HUD ---------------- */
  var hudTick = 0;
  function syncHud(force) {
    elCuts.textContent = fmt(S.cuts);
    elCombo.textContent = '×' + fmt(S.combo || 0);
    if (S.started) {
      elTime.textContent = fmtTime(((S.done ? S.endMs : performance.now()) - S.startMs) / 1000);
      elCps.textContent = fmtCps(liveCps());
    } else {
      elTime.textContent = '0:00.0';
      elCps.textContent = '0.0';
    }
    if (store.best && store.best.ms) {
      elBest.textContent = fmtTime(store.best.ms / 1000);
    } else {
      elBest.textContent = D.msgNoRecord || '—';
    }
  }

  function syncProgress() {
    var prev = 0;
    for (var i = 0; i < elSegs.length; i++) {
      var seg = elSegs[i];
      var target = ROUNDS[i] != null ? ROUNDS[i] : TOTAL;
      var fill = seg.querySelector('i');
      var ratio;
      if (S.cuts >= target) ratio = 1;
      else if (S.cuts <= prev) ratio = 0;
      else ratio = (S.cuts - prev) / (target - prev);
      if (fill) fill.style.width = (ratio * 100).toFixed(1) + '%';
      seg.classList.toggle('is-done', S.cuts >= target);
      seg.classList.toggle('is-now', S.cuts < target && S.cuts >= prev);
      prev = target;
    }
  }

  function updateRoundTag() {
    if (S.done) {
      elRoundTag.textContent = tpl('tplFinal', { cuts: fmt(TOTAL) });
      return;
    }
    var target = ROUNDS[S.roundIdx] != null ? ROUNDS[S.roundIdx] : TOTAL;
    var n = Math.min(S.roundIdx + 1, ROUNDS.length);
    elRoundTag.textContent = tpl('tplRoundTag', { n: n, cuts: fmt(target) });
  }

  function showBanner() {
    elBanner.classList.add('is-on');
    clearTimeout(bannerTimer);
    bannerTimer = setTimeout(function () { elBanner.classList.remove('is-on'); }, 1700);
  }
  function hideBanner() { elBanner.classList.remove('is-on'); }

  function toast(msg) {
    if (!msg) return;
    toastEl.textContent = msg;
    toastEl.classList.add('is-on');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove('is-on'); }, 2100);
  }

  /* ---------------- 결과 패널 ---------------- */
  function showResult() {
    result.classList.add('is-on');
    result.removeAttribute('hidden');
    result.setAttribute('aria-hidden', 'false');
    if (btnResAgain) btnResAgain.focus({ preventScroll: true });
  }
  function hideResult() {
    result.classList.remove('is-on');
    result.setAttribute('aria-hidden', 'true');
  }

  /* ---------------- 공유 ---------------- */
  function shareText() {
    var sec = S.started && S.endMs ? (S.endMs - S.startMs) / 1000 : 0;
    var url = D.shareUrl || location.href;
    if (!S.done) {
      return tpl('tplShareLive', {
        cuts: fmt(S.cuts), time: fmtTime(sec), cps: fmtCps(avgCps()), combo: fmt(S.maxCombo), url: url
      });
    }
    return tpl('tplShare', {
      cuts: fmt(TOTAL), time: fmtTime(sec), cps: fmtCps(TOTAL / Math.max(sec, 0.1)),
      combo: fmt(S.maxCombo), url: url
    });
  }

  function copyShare() {
    var text = shareText();
    function ok() { toast(D.msgCopied); }
    function fail() { toast(D.msgCopyFail); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(ok, function () { legacyCopy(text) ? ok() : fail(); });
    } else {
      legacyCopy(text) ? ok() : fail();
    }
  }
  function legacyCopy(text) {
    try {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.top = '-1000px';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      var done = document.execCommand('copy');
      document.body.removeChild(ta);
      return done;
    } catch (e) { return false; }
  }

  /* ---------------- 사운드 (Web Audio 합성) ---------------- */
  var AC = null, master = null, noise = null;

  function ensureAudio() {
    if (S.muted) return null;
    try {
      if (!AC) {
        var Ctor = window.AudioContext || window.webkitAudioContext;
        if (!Ctor) return null;
        AC = new Ctor();
        master = AC.createGain();
        master.gain.value = 0.55;
        master.connect(AC.destination);
      }
      if (AC.state === 'suspended') AC.resume();
      return AC;
    } catch (e) { return null; }
  }

  function noiseBuffer(a) {
    if (noise && noise.sampleRate === a.sampleRate) return noise;
    var len = Math.floor(a.sampleRate * 0.22);
    noise = a.createBuffer(1, len, a.sampleRate);
    var d = noise.getChannelData(0);
    for (var i = 0; i < len; i++) d[i] = Math.random() * 2 - 1;
    return noise;
  }

  function sfxChop() {
    var a = ensureAudio();
    if (!a) return;
    var O = OBJ[S.object];
    var t = a.currentTime;
    var vol = 0.34 + Math.min(S.combo, 20) * 0.006;

    var src = a.createBufferSource();
    src.buffer = noiseBuffer(a);
    var bp = a.createBiquadFilter();
    bp.type = 'bandpass';
    bp.frequency.value = O.pitch * rnd(0.88, 1.18);
    bp.Q.value = S.object === 'clay' ? 0.55 : 1.0;
    var g = a.createGain();
    var dur = S.object === 'jelly' ? 0.13 : 0.085;
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(vol, t + 0.005);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    src.connect(bp); bp.connect(g); g.connect(master);
    src.start(t); src.stop(t + dur + 0.02);

    var o = a.createOscillator();
    o.type = S.object === 'jelly' ? 'triangle' : 'sine';
    o.frequency.setValueAtTime(O.thump * 1.6, t);
    o.frequency.exponentialRampToValueAtTime(O.thump * 0.7, t + 0.09);
    var og = a.createGain();
    og.gain.setValueAtTime(O.thumpGain, t);
    og.gain.exponentialRampToValueAtTime(0.0001, t + 0.11);
    o.connect(og); og.connect(master);
    o.start(t); o.stop(t + 0.12);
  }

  function chime(notes, t0, dur, gain) {
    var a = ensureAudio();
    if (!a) return;
    notes.forEach(function (f, i) {
      var t = a.currentTime + t0 + i * (dur * 0.72);
      var o = a.createOscillator();
      o.type = 'triangle';
      o.frequency.value = f;
      var g = a.createGain();
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(gain, t + 0.012);
      g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
      o.connect(g); g.connect(master);
      o.start(t); o.stop(t + dur + 0.02);
    });
  }

  function sfxMilestone(n) {
    if (S.muted) return;
    var base = 523.25 * Math.pow(2, Math.min(n, 7) / 12);
    chime([base, base * 1.25, base * 1.5, base * 2], 0, 0.26, 0.2);
  }

  function sfxComplete() {
    if (S.muted) return;
    chime([523.25, 659.25, 783.99, 1046.5, 1318.5, 1567.98], 0, 0.34, 0.22);
  }

  /* ---------------- 파티클 ---------------- */
  function burstConfetti(count) {
    var colors = ['#ffd489', '#ff8f6b', '#8fe3b2', '#8ec5ff', '#f4a7d4', '#fff2cf'];
    for (var i = 0; i < count; i++) {
      S.confetti.push({
        x: rnd(L.W * 0.15, L.W * 0.85),
        y: rnd(-40, L.H * 0.25),
        vx: rnd(-70, 70),
        vy: rnd(40, 220),
        w: rnd(4, 9),
        h: rnd(6, 13),
        rot: rnd(0, 6.28),
        vr: rnd(-7, 7),
        color: colors[(Math.random() * colors.length) | 0],
        life: rnd(1.1, 2.2)
      });
    }
    if (S.confetti.length > 220) S.confetti.splice(0, S.confetti.length - 220);
  }

  /* ---------------- 그리기 ---------------- */
  function frame(ts) {
    requestAnimationFrame(frame);
    if (!lastTs) lastTs = ts;
    var dt = Math.min(0.05, (ts - lastTs) / 1000) || 0.016;
    lastTs = ts;
    update(dt);
    draw();

    hudTick += dt;
    if (hudTick > 0.12) { hudTick = 0; syncHud(); }
  }
  var lastTs = 0;

  function update(dt) {
    S.squash *= Math.pow(0.0016, dt);
    S.push *= Math.pow(0.002, dt);
    S.wobAmp *= Math.pow(0.004, dt);
    S.wobPhase += dt * 34;
    if (S.knife.on) {
      S.knife.t += dt;
      if (S.knife.t >= S.knife.dur) S.knife.on = false;
    }
    if (S.flash.t > 0) S.flash.t = Math.max(0, S.flash.t - dt * 4.2);

    for (var i = S.chips.length - 1; i >= 0; i--) {
      var c = S.chips[i];
      c.vy += 1300 * dt;
      c.x += c.vx * dt;
      c.y += c.vy * dt;
      c.rot += c.vr * dt;
      c.life -= dt * 0.7;
      var floorY = L.baseY + rnd(0, 2);
      if (c.y >= floorY && c.vy > 0) {
        S.shavings.push({ x: c.x, y: floorY, w: c.size * 1.6, rot: c.rot, color: c.color });
        S.chips.splice(i, 1);
        if (S.shavings.length > 120) S.shavings.shift();
        continue;
      }
      if (c.life <= 0) S.chips.splice(i, 1);
    }

    for (var j = S.confetti.length - 1; j >= 0; j--) {
      var f = S.confetti[j];
      f.vy += 320 * dt;
      f.x += f.vx * dt;
      f.y += f.vy * dt;
      f.rot += f.vr * dt;
      f.life -= dt * 0.55;
      if (f.y > L.H + 30 || f.life <= 0) S.confetti.splice(j, 1);
    }

    for (var k = S.floaters.length - 1; k >= 0; k--) {
      var fl = S.floaters[k];
      fl.y += fl.vy * dt;
      fl.life -= dt * 1.1;
      if (fl.life <= 0) S.floaters.splice(k, 1);
    }
  }

  function draw() {
    var g = ctx;
    g.clearRect(0, 0, L.W, L.H);
    drawAmbient(g);
    drawBoard(g);
    drawShavings(g);
    drawBlock(g);
    drawChips(g);
    drawKnife(g);
    drawFloat(g);
    drawConfetti(g);
  }

  function drawAmbient(g) {
    var grd = g.createRadialGradient(L.W * 0.5, L.H * 0.16, 8, L.W * 0.5, L.H * 0.5, Math.max(L.W, L.H) * 0.95);
    grd.addColorStop(0, '#3b2c1e');
    grd.addColorStop(0.5, '#1e1610');
    grd.addColorStop(1, '#0d0906');
    g.fillStyle = grd;
    g.fillRect(0, 0, L.W, L.H);

    var sp = g.createRadialGradient(L.W * 0.5, L.H * 0.34, 4, L.W * 0.5, L.H * 0.4, Math.max(L.W * 0.62, 260));
    sp.addColorStop(0, 'rgba(255,215,150,.16)');
    sp.addColorStop(1, 'rgba(255,215,150,0)');
    g.fillStyle = sp;
    g.fillRect(0, 0, L.W, L.H);
  }

  function roundRect(g, x, y, w, h, r) {
    var rr = Math.min(r, w / 2, h / 2);
    g.beginPath();
    g.moveTo(x + rr, y);
    g.lineTo(x + w - rr, y);
    g.quadraticCurveTo(x + w, y, x + w, y + rr);
    g.lineTo(x + w, y + h - rr);
    g.quadraticCurveTo(x + w, y + h, x + w - rr, y + h);
    g.lineTo(x + rr, y + h);
    g.quadraticCurveTo(x, y + h, x, y + h - rr);
    g.lineTo(x, y + rr);
    g.quadraticCurveTo(x, y, x + rr, y);
    g.closePath();
  }

  function drawBoard(g) {
    var bx = L.cx - L.boardW / 2;
    var top = L.boardTop, bottom = L.boardBottom;
    var h = bottom - top;

    /* 도마 그림자 */
    g.save();
    g.globalAlpha = 0.5;
    roundRect(g, bx + 8, top + 16, L.boardW, h, 26);
    g.fillStyle = 'rgba(0,0,0,.45)';
    g.fill();
    g.restore();

    /* 나무 결 */
    var wood = g.createLinearGradient(0, top, 0, bottom);
    wood.addColorStop(0, '#c4905a');
    wood.addColorStop(0.35, '#b07b47');
    wood.addColorStop(1, '#8d5c33');
    roundRect(g, bx, top, L.boardW, h, 26);
    g.fillStyle = wood;
    g.fill();

    g.save();
    roundRect(g, bx, top, L.boardW, h, 26);
    g.clip();
    for (var i = 0; i < 9; i++) {
      var y0 = top + (i + 0.5) * (h / 9) + (hash(i * 3.7) - 0.5) * 8;
      g.beginPath();
      g.moveTo(bx - 10, y0);
      for (var x = 0; x <= L.boardW + 20; x += 46) {
        var yy = y0 + Math.sin((x / L.boardW) * Math.PI * 3.2 + i * 1.7) * (3 + hash(i) * 4);
        g.lineTo(bx + x - 10, yy);
      }
      g.strokeStyle = 'rgba(74,42,18,' + (0.05 + hash(i + 9) * 0.07).toFixed(3) + ')';
      g.lineWidth = 1 + hash(i + 21) * 1.6;
      g.stroke();
    }
    /* 결절 */
    for (var k = 0; k < 3; k++) {
      var kx = bx + L.boardW * (0.18 + hash(k + 4) * 0.64);
      var ky = top + h * (0.24 + hash(k + 8) * 0.55);
      g.beginPath();
      g.ellipse(kx, ky, 13 + hash(k) * 8, 6 + hash(k + 2) * 4, 0.2, 0, Math.PI * 2);
      g.strokeStyle = 'rgba(80,45,20,.13)';
      g.lineWidth = 1.4;
      g.stroke();
    }
    /* 상판 하이라이트 */
    var hi = g.createLinearGradient(0, top, 0, top + h * 0.3);
    hi.addColorStop(0, 'rgba(255,232,196,.32)');
    hi.addColorStop(1, 'rgba(255,232,196,0)');
    g.fillStyle = hi;
    g.fillRect(bx, top, L.boardW, h * 0.3);
    /* 손잡이 구멍 */
    g.beginPath();
    g.arc(bx + L.boardW - 34, top + h * 0.52, Math.max(6, h * 0.055), 0, Math.PI * 2);
    g.fillStyle = '#241812';
    g.fill();
    g.strokeStyle = 'rgba(255,225,185,.22)';
    g.lineWidth = 2;
    g.stroke();
    g.restore();

    /* 도마 앞면 두께 */
    g.beginPath();
    g.moveTo(bx + 12, bottom - 6);
    g.lineTo(bx + L.boardW - 12, bottom - 6);
    g.quadraticCurveTo(bx + L.boardW, bottom - 6, bx + L.boardW - 16, bottom + 9);
    g.lineTo(bx + 16, bottom + 9);
    g.quadraticCurveTo(bx, bottom - 6, bx + 12, bottom - 6);
    g.closePath();
    g.fillStyle = '#6d4526';
    g.fill();

    /* 외곽선 */
    roundRect(g, bx, top, L.boardW, h, 26);
    g.strokeStyle = 'rgba(255,226,184,.18)';
    g.lineWidth = 1.4;
    g.stroke();

    /* 물체 그림자 */
    var sh = g.createRadialGradient(L.cx + 6, L.baseY + 4, 4, L.cx + 6, L.baseY + 4, L.bw * 0.62);
    sh.addColorStop(0, 'rgba(0,0,0,.42)');
    sh.addColorStop(0.7, 'rgba(0,0,0,.18)');
    sh.addColorStop(1, 'rgba(0,0,0,0)');
    g.fillStyle = sh;
    g.beginPath();
    g.ellipse(L.cx + 6, L.baseY + 4, L.bw * 0.6, Math.max(8, L.bw * 0.09), 0, 0, Math.PI * 2);
    g.fill();
  }

  function drawShavings(g) {
    if (!S.shavings.length) return;
    for (var i = 0; i < S.shavings.length; i++) {
      var s = S.shavings[i];
      g.save();
      g.translate(s.x, s.y);
      g.rotate(s.rot);
      g.globalAlpha = 0.68;
      g.fillStyle = s.color;
      g.fillRect(-s.w / 2, -1.6, s.w, 3.2);
      g.restore();
    }
  }

  function drawBlock(g) {
    var O = OBJ[S.object];
    var d = L.depth;
    var dy = d * 0.52;
    var squash = S.squash;
    var wob = Math.sin(S.wobPhase) * S.wobAmp * O.wob;
    var yTop = L.yTop + squash * 4 + wob * 1.6;
    var baseY = L.baseY - squash * 1.2;
    var x0 = L.x0, x1 = L.x1, bw = L.bw;
    var gap = Math.max(0.9, Math.min(2.4, (bw / Math.max(S.slices.length, 1)) * 0.22));

    g.save();
    g.globalAlpha = O.alpha;

    /* 오른쪽 면 */
    g.beginPath();
    g.moveTo(x1, yTop);
    g.lineTo(x1 + d, yTop - dy);
    g.lineTo(x1 + d, baseY - dy);
    g.lineTo(x1, baseY);
    g.closePath();
    var rg = g.createLinearGradient(x1, yTop, x1 + d, baseY);
    rg.addColorStop(0, O.right);
    rg.addColorStop(1, '#000');
    g.fillStyle = O.right;
    g.fill();
    g.fillStyle = rg;
    g.globalAlpha = O.alpha * 0.35;
    g.fill();
    g.globalAlpha = O.alpha;

    /* 앞면(조각별) */
    for (var i = 0; i < S.slices.length; i++) {
      var sl = S.slices[i];
      var xa = x0 + sl.a * bw + gap / 2;
      var xb = x0 + sl.b * bw - gap / 2;
      var w = Math.max(0.8, xb - xa);
      var jitter = (hash(i * 5.1) - 0.5) * 1.6 + wob * (0.4 + hash(i) * 0.5);
      var fy = yTop + jitter * 0.4;
      drawSliceFront(g, xa, fy, w, baseY - fy, O, i);
      /* 조각 사이 그늘 */
      g.fillStyle = 'rgba(24,14,8,.4)';
      g.fillRect(xb, fy, Math.max(0.8, gap * 0.9), baseY - fy);
      g.fillStyle = 'rgba(255,245,225,.10)';
      g.fillRect(xa, fy, 0.9, baseY - fy);
    }

    /* 윗면 */
    g.beginPath();
    g.moveTo(x0, yTop);
    g.lineTo(x1, yTop);
    g.lineTo(x1 + d, yTop - dy);
    g.lineTo(x0 + d, yTop - dy);
    g.closePath();
    var tg = g.createLinearGradient(x0, yTop, x1 + d, yTop - dy);
    tg.addColorStop(0, O.top);
    tg.addColorStop(0.55, shade(O.top, 0.06));
    tg.addColorStop(1, shade(O.top, -0.10));
    g.fillStyle = tg;
    g.fill();
    g.strokeStyle = 'rgba(255,255,255,.16)';
    g.lineWidth = 1;
    g.stroke();

    /* 윗면 절단선 */
    g.save();
    g.beginPath();
    g.moveTo(x0, yTop); g.lineTo(x1, yTop); g.lineTo(x1 + d, yTop - dy); g.lineTo(x0 + d, yTop - dy);
    g.closePath();
    g.clip();
    for (var m = 0; m < S.marks.length; m++) {
      var mk = S.marks[m];
      var mx = x0 + (mk.x + mk.j) * bw;
      g.beginPath();
      g.moveTo(mx, yTop + 1);
      g.lineTo(mx + d * 0.98, yTop - dy + 1);
      g.strokeStyle = 'rgba(60,35,18,' + (mk.a * 0.75).toFixed(3) + ')';
      g.lineWidth = 1;
      g.stroke();
    }
    /* 윗면 텍스처 */
    if (S.object === 'cheese') {
      for (var c = 0; c < 3; c++) {
        g.beginPath();
        g.ellipse(x0 + bw * (0.2 + hash(c + 3) * 0.6) + d * 0.4, yTop - dy * 0.42, 7 + hash(c) * 5, 4 + hash(c + 1) * 3, 0, 0, Math.PI * 2);
        g.fillStyle = 'rgba(140,96,12,.34)';
        g.fill();
      }
    } else if (S.object === 'jelly') {
      g.beginPath();
      g.ellipse(x0 + bw * 0.3 + d * 0.4, yTop - dy * 0.45, bw * 0.16, dy * 0.5, -0.1, 0, Math.PI * 2);
      g.fillStyle = 'rgba(255,255,255,.28)';
      g.fill();
    } else if (S.object === 'soap') {
      g.beginPath();
      g.ellipse(x0 + bw * 0.5 + d * 0.45, yTop - dy * 0.46, bw * 0.13, dy * 0.42, 0, 0, Math.PI * 2);
      g.strokeStyle = 'rgba(150,120,76,.35)';
      g.lineWidth = 1.4;
      g.stroke();
    }
    g.restore();

    /* 모서리 하이라이트 */
    g.beginPath();
    g.moveTo(x0, yTop);
    g.lineTo(x1, yTop);
    g.strokeStyle = 'rgba(255,255,255,.22)';
    g.lineWidth = 1.2;
    g.stroke();

    g.restore();

    /* 방금 썬 자리 플래시 */
    if (S.flash.t > 0) {
      var fx = x0 + S.flash.x * bw;
      g.save();
      g.globalAlpha = S.flash.t * 0.85;
      var fg = g.createLinearGradient(fx, yTop, fx, baseY);
      fg.addColorStop(0, 'rgba(255,255,255,.9)');
      fg.addColorStop(0.4, 'rgba(255,240,210,.35)');
      fg.addColorStop(1, 'rgba(255,240,210,0)');
      g.strokeStyle = fg;
      g.lineWidth = 2.4;
      g.beginPath();
      g.moveTo(fx, yTop + 2);
      g.lineTo(fx, baseY - 2);
      g.stroke();
      g.restore();
    }
  }

  function drawSliceFront(g, x, y, w, h, O, idx) {
    if (h <= 0) return;
    var grad = g.createLinearGradient(x, y, x, y + h);
    grad.addColorStop(0, shade(O.front, 0.1));
    grad.addColorStop(0.45, O.front);
    grad.addColorStop(1, shade(O.front, -0.12));
    g.fillStyle = grad;
    g.fillRect(x, y, w, h);

    if (S.object === 'clay' && w > 3) {
      for (var s = 0; s < 3; s++) {
        var sx = x + hash(idx * 7 + s) * w;
        var sy = y + hash(idx * 11 + s) * h;
        g.fillStyle = 'rgba(70,30,18,.16)';
        g.fillRect(sx, sy, 1.3, 1.3);
      }
    } else if (S.object === 'jelly') {
      g.fillStyle = 'rgba(255,255,255,.22)';
      g.fillRect(x + w * 0.15, y + h * 0.14, Math.max(1, w * 0.5), Math.max(1, h * 0.08));
    } else if (S.object === 'cheese' && w > 7) {
      g.beginPath();
      g.arc(x + w * 0.5, y + h * 0.42, Math.min(w * 0.28, h * 0.16, 5), 0, Math.PI * 2);
      g.fillStyle = 'rgba(140,96,12,.35)';
      g.fill();
    } else if (S.object === 'soap' && w > 6) {
      g.fillStyle = 'rgba(255,255,255,.35)';
      g.fillRect(x + w * 0.2, y + h * 0.1, Math.max(1, w * 0.35), Math.max(1, h * 0.06));
    }
  }

  function drawChips(g) {
    for (var i = 0; i < S.chips.length; i++) {
      var c = S.chips[i];
      g.save();
      g.translate(c.x, c.y);
      g.rotate(c.rot);
      g.globalAlpha = Math.min(1, c.life);
      g.fillStyle = c.color;
      g.fillRect(-c.size / 2, -c.size / 2, c.size, c.size * 0.8);
      g.restore();
    }
  }

  function drawKnife(g) {
    var k = S.knife;
    var x = L.x0 + k.x * L.bw;
    var contactY = L.yTop + 6;
    var H0 = Math.max(58, L.bw * 0.2);
    var p = k.on ? k.t / k.dur : 1;
    var lift;
    if (p < 0.38) {
      var q = p / 0.38;
      lift = H0 * (1 - q) * (1 - q);
    } else {
      var q2 = (p - 0.38) / 0.62;
      lift = H0 * q2 * q2;
    }
    if (!k.on) lift = H0 * 1.15;

    var scale = clamp(L.bw / 420, 0.72, 1.05);
    var ang = -0.17 - 0.05 * Math.sin(p * Math.PI);

    g.save();
    g.translate(x, contactY - lift);
    g.rotate(ang);
    /* 좁은 화면에서 자루가 잘리지 않도록 칼 길이를 무대 폭에 맞춰 줄입니다 */
    var len = Math.min(262 * scale, L.W * 0.36);
    var hgt = Math.max(20, len / 4.8);

    g.shadowColor = 'rgba(0,0,0,.45)';
    g.shadowBlur = 16;
    g.shadowOffsetY = 8;

    /* 날 */
    var bg = g.createLinearGradient(0, -hgt, len, -hgt * 0.1);
    bg.addColorStop(0, '#fbfdff');
    bg.addColorStop(0.35, '#c8d2dc');
    bg.addColorStop(0.62, '#eef4f9');
    bg.addColorStop(1, '#8e99a6');
    g.beginPath();
    g.moveTo(0, 0);
    g.lineTo(len * 0.05, -hgt * 0.7);
    g.lineTo(len * 0.3, -hgt * 0.92);
    g.lineTo(len * 0.8, -hgt * 0.55);
    g.lineTo(len, -hgt * 0.2);
    g.lineTo(len * 0.9, -hgt * 0.05);
    g.lineTo(len * 0.08, -hgt * 0.08);
    g.closePath();
    g.fillStyle = bg;
    g.fill();

    g.shadowColor = 'transparent';
    /* 등 날 하이라이트 */
    g.beginPath();
    g.moveTo(len * 0.06, -hgt * 0.66);
    g.lineTo(len * 0.3, -hgt * 0.88);
    g.lineTo(len * 0.78, -hgt * 0.52);
    g.strokeStyle = 'rgba(255,255,255,.85)';
    g.lineWidth = Math.max(1, 1.8 * scale);
    g.stroke();

    /* 볼스터(날받이) */
    var bx0 = len * 0.92, bx1 = len * 1.0;
    g.beginPath();
    g.moveTo(bx0, -hgt * 0.10);
    g.lineTo(bx1, -hgt * 0.26);
    g.lineTo(bx1, -hgt * 0.84);
    g.lineTo(bx0, -hgt * 0.70);
    g.closePath();
    var bg2 = g.createLinearGradient(bx0, -hgt * 0.8, bx1, -hgt * 0.2);
    bg2.addColorStop(0, '#98a3ad');
    bg2.addColorStop(1, '#5d6771');
    g.fillStyle = bg2;
    g.fill();

    /* 자루 */
    var h1 = len * 0.99, h2 = len * 1.30;
    g.beginPath();
    g.moveTo(h1, -hgt * 0.16);
    g.lineTo(h2, -hgt * 0.40);
    g.quadraticCurveTo(h2 + 7 * scale, -hgt * 0.68, h2, -hgt * 0.96);
    g.lineTo(h1, -hgt * 0.72);
    g.closePath();
    var hg = g.createLinearGradient(h1, -hgt * 0.9, h2, -hgt * 0.2);
    hg.addColorStop(0, '#553a26');
    hg.addColorStop(0.45, '#352315');
    hg.addColorStop(1, '#1c120b');
    g.fillStyle = hg;
    g.fill();
    g.strokeStyle = 'rgba(255,222,176,.16)';
    g.lineWidth = 1;
    g.stroke();
    /* 금장 볼트 */
    g.fillStyle = 'rgba(226,190,124,.92)';
    for (var i = 0; i < 3; i++) {
      var tt = 0.18 + i * 0.30;
      g.beginPath();
      g.arc(h1 + (h2 - h1) * tt, -hgt * (0.44 + 0.24 * tt), 2.2 * scale, 0, Math.PI * 2);
      g.fill();
    }

    /* 날 끝 빛 */
    if (p > 0.2 && p < 0.55) {
      g.beginPath();
      g.arc(0, 0, 4.5 * scale, 0, Math.PI * 2);
      g.fillStyle = 'rgba(255,255,255,.5)';
      g.fill();
    }
    g.restore();
  }

  function drawFloat(g) {
    for (var i = 0; i < S.floaters.length; i++) {
      var f = S.floaters[i];
      g.save();
      g.globalAlpha = Math.max(0, f.life);
      g.font = '700 ' + f.size + 'px ui-monospace, Menlo, monospace';
      g.textAlign = 'center';
      g.fillStyle = '#ffd489';
      g.shadowColor = 'rgba(0,0,0,.5)';
      g.shadowBlur = 6;
      g.fillText(f.txt, L.x0 + 0.5 * L.bw, f.y);
      g.restore();
    }
  }

  function drawConfetti(g) {
    for (var i = 0; i < S.confetti.length; i++) {
      var f = S.confetti[i];
      g.save();
      g.translate(f.x, f.y);
      g.rotate(f.rot);
      g.globalAlpha = Math.min(1, f.life);
      g.fillStyle = f.color;
      g.fillRect(-f.w / 2, -f.h / 2, f.w, f.h);
      g.restore();
    }
  }

  function shade(hex, amt) {
    var m = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
    if (!m) return hex;
    var r = parseInt(m[1], 16), g2 = parseInt(m[2], 16), b = parseInt(m[3], 16);
    function f(v) { return clamp(Math.round(v + 255 * amt), 0, 255); }
    return 'rgb(' + f(r) + ',' + f(g2) + ',' + f(b) + ')';
  }

  /* ---------------- 입력 ---------------- */
  function stageCut(e) {
    if (S.done) return;
    var r = stage.getBoundingClientRect();
    var x = (e.clientX - r.left) / Math.max(1, r.width);
    tap(x);
  }

  stage.addEventListener('pointerdown', function (e) {
    if (e.target && e.target.closest && e.target.closest('button')) return;
    if (e.button != null && e.button > 0) return; /* 오른쪽·가운데 버튼 무시 */
    e.preventDefault();
    stageCut(e);
  }, { passive: false });

  /* 더블탭 확대·스크롤 튕김 방지 (탭 판정은 pointerdown이 담당) */
  stage.addEventListener('touchstart', function (e) {
    if (e.target && e.target.closest && e.target.closest('button')) return;
    if (e.cancelable) e.preventDefault();
    if (!window.PointerEvent && e.touches && e.touches.length) {
      var t = e.touches[0], r = stage.getBoundingClientRect();
      tap((t.clientX - r.left) / Math.max(1, r.width));
    }
  }, { passive: false });
  stage.addEventListener('dblclick', function (e) { e.preventDefault(); });

  document.addEventListener('keydown', function (e) {
    var tag = (e.target && e.target.tagName) || '';
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
    if (e.key === 'Escape' && result.classList.contains('is-on')) { hideResult(); return; }
    if (e.code === 'Space' || e.key === ' ' || e.key === 'Enter') {
      if (e.target && e.target.closest && e.target.closest('button')) return;
      e.preventDefault();
      if (result.classList.contains('is-on')) return;
      tap(rnd(0.3, 0.7));
    }
  });

  stage.setAttribute('tabindex', '0');

  /* ---------------- 버튼 ---------------- */
  objBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var o = btn.getAttribute('data-obj');
      if (!o || !OBJ[o]) return;
      if (o === S.object) return;
      S.object = o;
      saveStore();
      objBtns.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      resetGame(D.msgObject);
    });
  });

  if (btnRestart) btnRestart.addEventListener('click', function () { resetGame(D.msgRestart); });
  if (btnClear) btnClear.addEventListener('click', function () {
    store.best = null;
    store.bestCombo = 0;
    saveStore();
    syncHud(true);
    toast(D.msgRecordCleared);
  });
  if (btnShare) btnShare.addEventListener('click', copyShare);
  if (btnResShare) btnResShare.addEventListener('click', copyShare);
  if (btnResAgain) btnResAgain.addEventListener('click', function () { resetGame(D.msgRestart); });
  if (btnResClose) btnResClose.addEventListener('click', function () { hideResult(); });

  if (btnSound) {
    btnSound.addEventListener('click', function (e) {
      e.stopPropagation();
      S.muted = !S.muted;
      btnSound.setAttribute('aria-pressed', S.muted ? 'true' : 'false');
      btnSound.textContent = S.muted ? '🔇' : '🔊';
      btnSound.setAttribute('aria-label', S.muted ? (D.msgSoundOff || 'Sound off') : (D.msgSoundOn || 'Sound on'));
      saveStore();
      if (!S.muted) { ensureAudio(); sfxMilestone(1); }
    });
    btnSound.setAttribute('aria-pressed', S.muted ? 'true' : 'false');
    btnSound.textContent = S.muted ? '🔇' : '🔊';
  }

  /* ---------------- 광고 슬롯: 운영 도메인에서만 표시 ---------------- */
  (function ads() {
    if (!window.__ibAdsAllowed) return;
    var slots = document.querySelectorAll('.gc-ad');
    for (var i = 0; i < slots.length; i++) slots[i].classList.add('is-on');
  })();

  /* ---------------- 시작 ---------------- */
  if ('ResizeObserver' in window) {
    var ro = new ResizeObserver(function () { measure(); });
    ro.observe(stage);
  } else {
    window.addEventListener('resize', measure);
  }
  window.addEventListener('orientationchange', function () { setTimeout(measure, 250); });

  if (/[?&]qa=1/.test(location.search)) {
    window.__gcQA = {
      tap: function (n) { for (var i = 0; i < (n || 1); i++) tap(rnd(0.18, 0.82)); return S.cuts; },
      finish: function () { tap(TOTAL); return S.done; },
      state: function () { return { cuts: S.cuts, done: S.done, object: S.object }; }
    };
  }

  measure();
  resetGame(null);
  objBtns.forEach(function (b) {
    b.setAttribute('aria-pressed', b.getAttribute('data-obj') === S.object ? 'true' : 'false');
  });
  requestAnimationFrame(frame);
})();
