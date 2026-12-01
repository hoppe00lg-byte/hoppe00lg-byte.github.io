/* =========================================================
   INSIGHT BRIEF — 상권·소비 타깃 마케팅 리포트 (area-marketing.html)
   2026-12-01 · 계산은 브라우저 안에서만 하고 서버로 보내지 않습니다.
   · 데이터: #am-data  (서울시 상권분석서비스 2025년 집계)
   · 문구:   #am-str   (언어별 UI 문자열·문장 틀)
   ========================================================= */
(function () {
  'use strict';

  var D = null, S = null;
  try { D = JSON.parse(document.getElementById('am-data').textContent); } catch (e) { D = null; }
  try { S = JSON.parse(document.getElementById('am-str').textContent); } catch (e) { S = null; }
  if (!D || !S) return;

  var $ = function (id) { return document.getElementById(id); };
  var ui = S.ui;
  var INTL = ui.mode !== 'ko';

  /* ---------- 숫자 ---------- */
  function num(n) { return Math.round(n).toLocaleString('en-US'); }
  function won(n) {
    if (!INTL) {
      if (n >= 100000000) return (Math.round(n / 1000000) / 100).toLocaleString('en-US') + ui.u_eok;
      if (n >= 10000) return num(Math.round(n / 10000)) + ui.u_man;
      return num(n) + ui.u_won;
    }
    if (n >= 1000000) return (Math.round(n / 100000) / 10).toLocaleString('en-US') + ui.u_eok;
    if (n >= 1000) return (Math.round(n / 100) / 10).toLocaleString('en-US') + ui.u_man;
    return num(n) + ui.u_won;
  }
  function pct(n) { return (n || 0).toFixed(0) + '%'; }

  /* ---------- 상태 ---------- */
  var NIND = D.a.length, NGU = D.d.length, NTY = D.t.length;
  var state = { gu: 'SEOUL', ind: 4, ty: 1, aov: -1, goal: 'new' };
  var AGE_KEYS = ['10', '20', '30', '40', '50', '60'];
  var FOODFLAG = S.food || [];

  function guIdx(gu) { return (typeof gu === 'string' && gu.charAt(0) === 'g') ? parseInt(gu.slice(1), 10) : -1; }
  function isGu(gu) { var i = guIdx(gu); return i >= 0 && i < NGU; }
  function isExt(gu) { return typeof gu === 'string' && gu.charAt(0) === 'x'; }
  function regionLabel() {
    if (state.gu === 'SEOUL') return ui.r_seoul;
    var i = guIdx(state.gu);
    if (i >= 0) return S.gu[i];
    return S.ext[parseInt(state.gu.slice(1), 10)] || state.gu;
  }
  function entryOf(gu, ind) {
    var i = guIdx(gu);
    return (i >= 0) ? D.d[i][ind] : D.a[ind];
  }
  function typeOf(ty, ind) {
    if (ty == null || ty < 0 || ty >= NTY) return null;
    return D.t[ty][ind];
  }

  /* ---------- 혼합 ---------- */
  function mix(a, b, w) {
    var out = [];
    for (var i = 0; i < a.length; i++) out.push(a[i] * w + (b ? b[i] : a[i]) * (1 - w));
    return out;
  }
  function norm(arr) {
    var s = 0, i;
    for (i = 0; i < arr.length; i++) s += arr[i];
    if (!s) return arr.map(function () { return 0; });
    return arr.map(function (v) { return v * 100 / s; });
  }

  /* ---------- 채널 ---------- */
  function channelScores(c) {
    var a = c.ages, g = c.gender;
    var y = a[1] + a[2], m = a[3] + a[4], s = a[5], f = g[1];
    var out = [];
    out.push({ key: 'naver', score: 34 + m * 0.55 + s * 0.45 + (c.goal === 'new' ? 8 : 2), why: (m + s >= 45) ? 'r_naver_mid' : 'r_naver_base' });
    out.push({ key: 'insta', score: 26 + y * 0.85 + f * 0.22 + (c.ty === 1 ? 9 : 0), why: y >= 42 ? 'r_insta_y' : 'r_insta_base' });
    out.push({ key: 'dangn', score: 22 + (a[2] + a[3]) * 0.42 + (c.ty === 0 ? 12 : 0) + (c.goal === 'repeat' ? 10 : 0), why: c.ty === 0 ? 'r_dangn_golmok' : 'r_dangn_base' });
    out.push({ key: 'blog', score: 16 + m * 0.5 + s * 0.25, why: 'r_blog' });
    out.push({ key: 'kakao', score: 12 + (c.goal === 'repeat' ? 16 : 0) + (a[4] + a[5]) * 0.35, why: c.goal === 'repeat' ? 'r_kakao_repeat' : 'r_kakao_base' });
    out.push({ key: 'gmap', score: 8 + (c.ty === 2 ? 22 : 0) + (c.ty === 1 ? 6 : 0), why: c.ty === 2 ? 'r_gmap_tour' : 'r_gmap_base' });
    if (c.food) out.push({ key: 'delivery', score: 14 + c.hours[4] * 0.3 + c.hours[5] * 0.5, why: c.hours[5] >= 12 ? 'r_dlv_late' : 'r_dlv_base' });
    out.sort(function (x, y2) { return y2.score - x.score; });
    return out;
  }

  /* ---------- 계산 ---------- */
  function compute() {
    var ind = state.ind, gu = state.gu, ty = state.ty;
    var base = entryOf(gu, ind);
    var tp = typeOf(ty, ind);
    var w = tp ? 0.65 : 1;
    var ages = norm(mix(base[10], tp && tp[10], w));
    var gender = norm(mix(base[9], tp && tp[9], w));
    var hours = norm(mix(base[8], tp && tp[8], w));
    var days = norm(mix(base[7], tp && tp[7], w));

    var mMan = base[0];
    var monthWon = mMan * 10000;
    var stores = base[3];
    var perStore = stores ? monthWon / stores : 0;
    var seoul = D.a[ind];
    var share = (isGu(gu) || gu === 'SEOUL') && seoul[0] ? (mMan / seoul[0] * 100) : null;

    var rank = 0;
    if (isGu(gu)) {
      var gidx = guIdx(gu);
      var list = D.d.map(function (row) { return row[ind][0]; }).sort(function (a, b) { return b - a; });
      rank = list.indexOf(D.d[gidx][ind][0]) + 1;
    }

    var agesTop = ages.map(function (v, i) { return [i, v]; }).sort(function (a, b) { return b[1] - a[1]; });
    var daysTop = days.map(function (v, i) { return [i, v]; }).sort(function (a, b) { return b[1] - a[1]; });
    var hoursTop = hours.map(function (v, i) { return [i, v]; }).sort(function (a, b) { return b[1] - a[1]; });

    var aov = base[2];
    var targetAov = state.aov >= 0 ? state.aov : null;
    var gapPct = targetAov ? (targetAov - aov) / aov * 100 : 0;

    var typeShare = 0;
    if (tp) {
      var sum = 0;
      for (var k = 0; k < NTY; k++) sum += D.t[k][ind][0];
      typeShare = sum ? tp[0] / sum * 100 : 0;
    }

    return {
      ind: ind, gu: gu, ty: ty, base: base, tname: (tp ? S.ty[ty] : ''),
      ages: ages, gender: gender, hours: hours, days: days,
      monthWon: monthWon, stores: stores, perStore: perStore, share: share, rank: rank,
      agesTop: agesTop, daysTop: daysTop, hoursTop: hoursTop,
      aov: aov, targetAov: targetAov, gapPct: gapPct, typeShare: typeShare,
      op: base[4], cl: base[5], fr: base[6],
      food: !!FOODFLAG[ind], goal: state.goal, ext: isExt(gu)
    };
  }

  /* ---------- 조각 ---------- */
  function bar(label, v, max, peak) {
    var w = max > 0 ? Math.max(1.2, v / max * 100) : 0;
    return '<div class="am-bar' + (peak ? ' am-peak' : '') + '"><span class="am-bl">' + label +
      '</span><span class="am-bt"><i style="width:' + w.toFixed(1) + '%"></i></span><span class="am-bv">' +
      v.toFixed(0) + '%</span></div>';
  }
  function barsBlock(title, sub, labels, vals, peakIdx) {
    var max = Math.max.apply(null, vals);
    return '<div class="am-ch"><h5>' + title + '<span>' + sub + '</span></h5><div class="am-bars">' +
      vals.map(function (v, i) { return bar(labels[i], v, max, i === peakIdx); }).join('') + '</div></div>';
  }
  function donutBlock(c) {
    var male = c.gender[0], female = c.gender[1];
    var r = 34, C = 2 * Math.PI * r, len1 = C * male / 100;
    var svg = '<svg viewBox="0 0 88 88" role="img" aria-label="' + ui.c_gender + '">' +
      '<circle cx="44" cy="44" r="34" fill="none" stroke="#e7e4dc" stroke-width="14"></circle>' +
      '<circle cx="44" cy="44" r="34" fill="none" stroke="#17140f" stroke-width="14" stroke-dasharray="' + len1.toFixed(1) + ' ' + C.toFixed(1) + '" transform="rotate(-90 44 44)"></circle>' +
      '<circle cx="44" cy="44" r="34" fill="none" stroke="#b3261e" stroke-width="14" stroke-dasharray="' + (C - len1).toFixed(1) + ' ' + C.toFixed(1) + '" stroke-dashoffset="' + (-len1).toFixed(1) + '" transform="rotate(-90 44 44)"></circle>' +
      '<text x="44" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="#17140f" font-family="sans-serif">' + female.toFixed(0) + '%</text>' +
      '<text x="44" y="55" text-anchor="middle" font-size="7" fill="#6b655c" font-family="sans-serif">' + ui.l_female + '</text></svg>';
    var li = '<li><i style="background:#17140f"></i>' + ui.l_male + '<b>' + male.toFixed(0) + '%</b></li>' +
      '<li><i style="background:#b3261e"></i>' + ui.l_female + '<b>' + female.toFixed(0) + '%</b></li>';
    return '<div class="am-ch"><h5>' + ui.c_gender + '<span>' + ui.c_gender_sub + '</span></h5>' +
      '<div class="am-donut">' + svg + '<ul>' + li + '</ul></div></div>';
  }
  function kpi(title, value, sub, accent) {
    return '<div' + (accent ? ' class="am-kpi-a"' : '') + '><dt>' + title + '</dt><dd>' + value +
      (sub ? '<small>' + sub + '</small>' : '') + '</dd></div>';
  }

  /* ---------- 문구 ---------- */
  function items(ind) { return S.items[ind] || []; }
  function tpl(key, map) {
    var s = S.copy[key] || '';
    return s.replace(/\{(\w+)\}/g, function (m, k) { return (map[k] != null ? map[k] : ''); });
  }
  var GOAL_KEY = { new: 'goal_new', repeat: 'goal_repeat', ticket: 'goal_ticket' };

  function trendKeywords(c) {
    var out = [], a = c.ages, h = c.hours;
    if (a[5] >= 25) out.push('kw_senior');
    if (a[1] + a[2] >= 45) out.push('kw_young');
    if (a[3] + a[4] >= 45) out.push('kw_family');
    if (h[2] >= 32) out.push('kw_lunch');
    if (h[4] >= 34) out.push('kw_dinner');
    if (h[5] >= 15) out.push('kw_late');
    if (h[1] >= 12) out.push('kw_morning');
    if (c.fr <= 12) out.push('kw_local');
    if (c.fr >= 30) out.push('kw_brand');
    if (c.op > c.cl) out.push('kw_growth');
    if (c.cl > c.op + 1) out.push('kw_careful');
    if (c.ty === 3) out.push('kw_market');
    if (c.ty === 2) out.push('kw_tour');
    return out.slice(0, 5);
  }

  var CH = [];
  function snsKey() {
    for (var i = 0; i < CH.length; i++) {
      if (CH[i].key === 'insta' || CH[i].key === 'dangn') return CH[i].key;
    }
    return 'insta';
  }
  function copyBlocks(c) {
    var it = items(c.ind);
    var m = {
      gu: regionLabel(), ind: S.ind[c.ind] || c.ind,
      item1: it[0] || '', item2: it[1] || '', item3: it[2] || '',
      age: S.ages[c.agesTop[0][0]], age2: S.ages[c.agesTop[1][0]],
      day: S.daysLong[c.daysTop[0][0]], hour: S.hoursLong[c.hoursTop[0][0]],
      aov: num(c.aov) + ui.u_won,
      ch1: S.channels[CH[0].key], ch2: S.channels[CH[1].key],
      female: c.gender[1].toFixed(0), pct1: c.agesTop[0][1].toFixed(0),
      stores: num(c.stores), goal: S.goals[GOAL_KEY[c.goal]]
    };
    function ht(v) {
      return String(v || '').replace(/\([^)]*\)/g, '').replace(/[\s·・.,\/#]+/g, '');
    }
    m.tag1 = ht(regionLabel());
    m.tag2 = ht(it[0] || '');
    m.tag3 = ht(it[1] || '');
    m.tag4 = ht(ui.tag_local || '');
    var place = '<b>' + tpl('placeTitle', m) + '</b>\n' + tpl('placeIntro', m) + '\n' + tpl('placeCta', m);
    var insta = tpl('instaHook', m) + '\n' + tpl('instaBody', m) + '\n' + tpl('instaTags', m);
    var dangn = tpl('dangnBody', m);
    return copyBox('naver', ui.cp_naver, place) + copyBox('insta', ui.cp_insta, insta) + copyBox('dangn', ui.cp_dangn, dangn);
  }
  function copyBox(key, title, body) {
    return '<div class="am-copy"><div class="am-copy-h"><b>' + title + '</b><span>' + ui.cp_hint +
      '</span><button type="button" data-copy="' + key + '">' + ui.btn_copy + '</button></div>' +
      '<p data-cp="' + key + '">' + body + '</p></div>';
  }

  /* ---------- 캘린더 ---------- */
  function calendar(c) {
    var max = Math.max.apply(null, c.days);
    var order = c.daysTop.map(function (x) { return x[0]; });
    var rankOf = {};
    order.forEach(function (d, i) { rankOf[d] = i; });
    var last = order[order.length - 1];
    var rows = c.days.map(function (v, i) {
      var a;
      if (rankOf[i] === 0) a = tpl('day_main', { day: S.daysLong[i], hour: S.hoursLong[c.hoursTop[0][0]] });
      else if (rankOf[i] === 1) a = tpl('day_second', { day: S.daysLong[i] });
      else if (i === last) a = tpl('day_low', { day: S.daysLong[i] });
      else a = tpl('day_flat', { day: S.daysLong[i] });
      return '<div class="am-cal-row' + (rankOf[i] === 0 ? ' am-cal-hi' : '') + '">' +
        '<span class="am-cal-d"><b>' + S.daysLong[i] + '</b><span>' + (rankOf[i] + 1) + ui.rank_suffix + '</span></span>' +
        '<span class="am-cal-g"><i style="width:' + (max ? Math.max(6, v / max * 100) : 0).toFixed(0) + '%"></i></span>' +
        '<span class="am-cal-a">' + a + '</span></div>';
    }).join('');
    var hi = c.hoursTop[0][0], second = c.hoursTop[1][0];
    var slots = c.hours.map(function (v, i) {
      var txt = i === hi ? tpl('slot_peak', {}) :
        (i === second ? tpl('slot_second', {}) : (v < 8 ? tpl('slot_off', {}) : tpl('slot_mid', {})));
      return '<dl class="am-slot' + (i === hi ? ' am-slot-hi' : '') + '"><dt>' + S.hoursLong[i] + ' · ' + v.toFixed(0) + '%</dt><dd>' + txt + '</dd></dl>';
    }).join('');
    return '<div class="am-cal">' + rows + '</div><div class="am-slots">' + slots + '</div>';
  }

  function checklist(c) {
    var keys = ['ck1', 'ck2', 'ck3', 'ck4', 'ck5', 'ck6', 'ck7', 'ck8'];
    var map = {
      hour: S.hoursLong[c.hoursTop[0][0]], day: S.daysLong[c.daysTop[0][0]],
      age: S.ages[c.agesTop[0][0]], ch1: S.channels.naver, ch2: S.channels[snsKey()],
      item1: (items(c.ind)[0] || ''), aov: num(c.aov) + ui.u_won, ind: S.ind[c.ind] || c.ind
    };
    return '<ul class="am-chk">' + keys.map(function (k, i) {
      return '<li><i></i><div><em>' + (i + 1) + '</em>' + tpl(k, map) + '</div></li>';
    }).join('') + '</ul>';
  }

  /* ---------- 리포트 ---------- */
  function render() {
    var c = compute();
    CH = channelScores(c);
    var it = items(c.ind);
    var out = [];

    out.push('<div class="am-rh"><span class="am-k">' + ui.rep_kicker + '</span>' +
      '<h3>' + regionLabel() + ' · ' + S.ind[c.ind] +
      (c.ty >= 0 ? '<em> — ' + S.ty[c.ty] + '</em>' : '') + '</h3>' +
      '<p class="am-meta">' + tpl('repMeta', { period: D.meta.q, src: ui.src_short, goal: S.goals[GOAL_KEY[c.goal]] }) +
      (c.ext ? ' · <b>' + ui.ext_note + '</b>' : '') + '</p></div>');

    if (c.ext) out.push('<p class="am-note am-ext">' + ui.ext_banner + '</p>');
    out.push('<dl class="am-kpi">' +
      kpi(ui.k_age, S.ages[c.agesTop[0][0]] + ' · ' + S.ages[c.agesTop[1][0]],
        c.agesTop[0][1].toFixed(0) + '% / ' + c.agesTop[1][1].toFixed(0) + '% · ' + ui.k_age_sub, true) +
      kpi(ui.k_peak, S.daysLong[c.daysTop[0][0]] + ' ' + S.hoursLong[c.hoursTop[0][0]],
        c.daysTop[0][1].toFixed(0) + '% / ' + c.hoursTop[0][1].toFixed(0) + '% · ' + ui.k_peak_sub, true) +
      kpi(ui.k_ch, S.channels[CH[0].key] + ' · ' + S.channels[CH[1].key], tpl(CH[0].why, {}), true) +
      kpi(ui.k_aov, num(c.aov) + ui.u_won,
        c.targetAov ? (ui.k_aov_target + ' ' + num(c.targetAov) + ui.u_won + ' (' + (c.gapPct >= 0 ? '+' : '') + c.gapPct.toFixed(0) + '%)') : ui.k_aov_sub) +
      kpi(ui.k_store, won(c.perStore), ui.k_store_sub.replace('{n}', num(c.stores))) +
      '</dl>');

    /* 01 */
    out.push('<section class="am-sec"><h4><span class="am-n">01</span>' + ui.s1_t + '<small>' + ui.s1_s + '</small></h4>');
    out.push('<p class="am-lead">' + tpl('s1_lead', {
      age: S.ages[c.agesTop[0][0]], agePct: c.agesTop[0][1].toFixed(0),
      female: c.gender[1].toFixed(0), day: S.daysLong[c.daysTop[0][0]], hour: S.hoursLong[c.hoursTop[0][0]],
      ind: S.ind[c.ind] || c.ind, region: regionLabel()
    }) + '</p>');
    out.push('<div class="am-charts">' + barsBlock(ui.c_age, ui.c_age_sub, S.ages, c.ages, c.agesTop[0][0]) +
      donutBlock(c) + barsBlock(ui.c_hour, ui.c_hour_sub, S.hoursShort, c.hours, c.hoursTop[0][0]) +
      barsBlock(ui.c_day, ui.c_day_sub, S.daysShort, c.days, c.daysTop[0][0]) + '</div></section>');

    /* 02 */
    out.push('<section class="am-sec"><h4><span class="am-n">02</span>' + ui.s2_t + '<small>' + ui.s2_s + '</small></h4>');
    var s2map = {
      ind: S.ind[c.ind], region: regionLabel(), stores: num(c.stores),
      op: c.op.toFixed(1), cl: c.cl.toFixed(1), fr: c.fr.toFixed(0),
      share: c.share != null ? c.share.toFixed(1) : '', rank: c.rank,
      typeShare: c.typeShare.toFixed(0), ty: c.ty >= 0 ? S.ty[c.ty] : ''
    };
    var s2lead = tpl(c.ext ? 's2_base_ext' : ((c.cl > c.op + 0.5) ? 's2_risk' : 's2_base'), s2map);
    if (c.rank) s2lead += ' ' + tpl('seg_share', s2map);
    else if (c.gu === 'SEOUL') s2lead += ' ' + tpl('seg_city', s2map);
    if (c.ty >= 0) s2lead += ' ' + tpl('seg_type', s2map);
    out.push('<p class="am-lead">' + s2lead + '</p>');
    var rows = [
      [ui.r_stores, num(c.stores) + ui.u_gae, ui.r_stores_s],
      [ui.r_perstore, won(c.perStore) + ' / ' + ui.u_month, ui.r_perstore_s],
      [ui.r_op, c.op.toFixed(1) + '%', ui.r_op_s],
      [ui.r_cl, c.cl.toFixed(1) + '%', ui.r_cl_s],
      [ui.r_fr, c.fr.toFixed(0) + '%', ui.r_fr_s],
      [ui.r_share, (c.share != null ? c.share.toFixed(1) + '%' : '—') + (c.rank ? ' · ' + c.rank + ui.rank_of + '25' : ''), ui.r_share_s],
      [ui.r_type, c.ty >= 0 ? c.typeShare.toFixed(0) + '%' : '—', ui.r_type_s]
    ];
    out.push('<table class="am-tbl"><thead><tr><th class="l">' + ui.th_item + '</th><th>' + ui.th_val +
      '</th><th class="l">' + ui.th_mean + '</th></tr></thead><tbody>' +
      rows.map(function (r, i) {
        return '<tr' + ((i === 3 && c.cl > c.op + 0.5) ? ' class="am-hi"' : '') + '><td class="l"><b>' + r[0] +
          '</b></td><td class="n">' + r[1] + '</td><td class="l"><span>' + r[2] + '</span></td></tr>';
      }).join('') + '</tbody></table>');
    if (c.food) {
      out.push('<p class="am-note">' + tpl('nat_note', { perYear: won(c.perStore * 12), ind: S.ind[c.ind] }) + '</p>');
    }
    out.push('</section>');

    /* 03 */
    out.push('<section class="am-sec"><h4><span class="am-n">03</span>' + ui.s3_t + '<small>' + ui.s3_s + '</small></h4>');
    out.push('<p class="am-lead">' + tpl('s3_lead', { ind: S.ind[c.ind] || c.ind, region: regionLabel() }) + '</p>');
    out.push('<div class="am-tags">' + it.map(function (x, i) {
      return '<span' + (i < 2 ? ' class="am-tag-key"' : '') + '>' + x + '</span>';
    }).join('') + trendKeywords(c).map(function (k) {
      return '<span class="am-tag-mix">' + (S.kw[k] || '') + '</span>';
    }).join('') + '</div>');
    out.push(copyBlocks(c));
    out.push('</section>');

    /* 04 */
    out.push('<section class="am-sec"><h4><span class="am-n">04</span>' + ui.s4_t + '<small>' + ui.s4_s + '</small></h4>');
    out.push('<p class="am-lead">' + tpl('s4_lead', {
      day: S.daysLong[c.daysTop[0][0]], hour: S.hoursLong[c.hoursTop[0][0]], goal: S.goals[GOAL_KEY[c.goal]]
    }) + '</p>' + calendar(c));
    out.push('<h4 style="margin-top:14px"><span class="am-n">05</span>' + ui.s5_t + '<small>' + ui.s5_s + '</small></h4>');
    out.push(checklist(c));
    out.push('</section>');

    $('am-out').innerHTML = out.join('');
    syncAovSelect();
  }

  /* ---------- 인쇄 ---------- */
  function printReport() {
    var src = $('am-out');
    if (!src || !src.querySelector('.am-rh')) return;
    var p = $('iv-print');
    var c0 = compute();
    var sub = (c0.ty >= 0 ? S.ty[c0.ty] + ' · ' : '') + S.goals[GOAL_KEY[state.goal]];
    p.innerHTML = '<div class="p-head"><div><span class="p-k">' + ui.print_kicker + '</span><h1>' +
      regionLabel() + ' · ' + S.ind[state.ind] + '</h1></div>' +
      '<div class="p-meta">' + D.meta.q + '<br>' + ui.src_short + '<br>' + sub + '</div></div>' +
      '<p class="p-note" style="margin-bottom:2.4mm">' + ui.print_note + '</p>' + src.innerHTML;
    p.setAttribute('aria-hidden', 'false');
    window.print();
    setTimeout(function () { p.setAttribute('aria-hidden', 'true'); }, 600);
  }

  /* ---------- 복사 ---------- */
  function copyText(k) {
    var el = document.querySelector('[data-cp="' + k + '"]');
    if (!el) return;
    var txt = el.innerText;
    var done = function () { toast(ui.copied); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(done, function () { fb(txt, done); });
    } else fb(txt, done);
  }
  function fb(txt, cb) {
    var ta = document.createElement('textarea');
    ta.value = txt; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); } catch (e) {}
    document.body.removeChild(ta); cb();
  }
  var toastT = null;
  function toast(msg) {
    var t = $('iv-toast');
    if (!t) return;
    t.textContent = msg; t.classList.add('is-on');
    clearTimeout(toastT);
    toastT = setTimeout(function () { t.classList.remove('is-on'); }, 1800);
  }

  /* ---------- 입력 ---------- */
  var BANDS = [5000, 15000, 30000, 60000];
  function syncAovSelect() {
    var sel = $('am-aov');
    if (!sel) return;
    var c = compute();
    if (state.aov < 0) {
      var idx = 0;
      if (c.aov >= 60000) idx = 3; else if (c.aov >= 30000) idx = 2; else if (c.aov >= 15000) idx = 1;
      sel.value = String(idx);
    }
    var hint = $('am-aov-hint');
    if (hint) hint.textContent = ui.aov_hint.replace('{aov}', num(c.aov) + ui.u_won);
  }

  function boot() {
    var gsel = $('am-gu'), isel = $('am-ind'), tsel = $('am-ty');
    gsel.innerHTML = '';
    var og1 = document.createElement('optgroup'); og1.label = ui.og_seoul;
    var o0 = document.createElement('option'); o0.value = 'SEOUL'; o0.textContent = ui.r_seoul; og1.appendChild(o0);
    S.gu.forEach(function (x, i) {
      var o = document.createElement('option'); o.value = 'g' + i; o.textContent = x; og1.appendChild(o);
    });
    gsel.appendChild(og1);
    if (S.ext && S.ext.length) {
      var og2 = document.createElement('optgroup'); og2.label = ui.og_other;
      S.ext.forEach(function (x, i) {
        var o = document.createElement('option'); o.value = 'x' + i; o.textContent = x; og2.appendChild(o);
      });
      gsel.appendChild(og2);
    }
    isel.innerHTML = '';
    S.ind.forEach(function (x, i) {
      var o = document.createElement('option'); o.value = String(i); o.textContent = x; isel.appendChild(o);
    });
    isel.value = String(state.ind >= 0 ? state.ind : 4);
    tsel.innerHTML = '';
    var ot = document.createElement('option'); ot.value = '-1'; ot.textContent = ui.ty_all; tsel.appendChild(ot);
    S.ty.forEach(function (x, i) {
      var o = document.createElement('option'); o.value = String(i); o.textContent = x; tsel.appendChild(o);
    });
    tsel.value = String(state.ty);

    state.gu = gsel.value; state.ind = parseInt(isel.value, 10); state.ty = parseInt(tsel.value, 10);
    render();

    gsel.addEventListener('change', function () { state.gu = this.value; state.aov = -1; render(); });
    isel.addEventListener('change', function () { state.ind = parseInt(this.value, 10); state.aov = -1; render(); });
    tsel.addEventListener('change', function () { state.ty = parseInt(this.value, 10); render(); });
    $('am-aov').addEventListener('change', function () {
      state.aov = BANDS[parseInt(this.value, 10)];
      if (state.aov == null) state.aov = 0;
      render();
    });
    Array.prototype.forEach.call(document.querySelectorAll('input[name="am-goal"]'), function (r) {
      r.addEventListener('change', function () { if (this.checked) { state.goal = this.value; render(); } });
    });
    $('am-print').addEventListener('click', printReport);
    document.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('[data-copy]') : null;
      if (b) copyText(b.getAttribute('data-copy'));
    });
    syncAovSelect();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
