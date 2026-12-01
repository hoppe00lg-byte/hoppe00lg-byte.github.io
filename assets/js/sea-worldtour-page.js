/* =========================================================
   SEA — WORLD TOUR renderer (grid · continent filter · lightbox)
   Data: assets/js/sea-worldtour-data.js (window.SEA_WORLDTOUR).
   Works on all four language pages; picks strings by <html lang>.
   ========================================================= */
(function () {
  'use strict';

  var DATA = window.SEA_WORLDTOUR;
  if (!DATA || !DATA.shots) return;

  var html = document.documentElement;
  var lang = (html.getAttribute('lang') || 'ko').toLowerCase();
  var L = /^ko/.test(lang) ? 'ko' : /^zh/.test(lang) ? 'zh' : /^ja/.test(lang) ? 'ja' : 'en';
  var BASE = (document.body.getAttribute('data-asset-base') || 'assets/').replace(/\/?$/, '/');
  var PHOTO = BASE + (DATA.base || 'img/sea/photobook/');

  var UI = {
    all:      { ko: '전체', en: 'All', zh: '全部', ja: 'すべて' },
    counts:   { ko: '컷', en: 'cuts', zh: '张', ja: 'カット' },
    allDesc:  { ko: '유럽에서 오세아니아, 그리고 중국까지. 세계 125곳의 아침과 노을, 야경을 한 번에 넘겨 보세요.',
                en: 'From Europe to Oceania and across China — a hundred and twenty-five mornings, sunsets and city nights. Flip through them all.',
                zh: '从欧洲到大洋洲，再到中国。一百二十五个清晨、黄昏与夜色，一次看完。',
                ja: 'ヨーロッパからオセアニア、そして中国まで。125の朝と夕日、夜景をまとめてどうぞ。' },
    allTitle: { ko: '전체 컷', en: 'All Cuts', zh: '全部照片', ja: 'すべてのカット' },
    prev:     { ko: '이전 사진', en: 'Previous photo', zh: '上一张', ja: '前の写真' },
    next:     { ko: '다음 사진', en: 'Next photo', zh: '下一张', ja: '次の写真' },
    close:    { ko: '닫기', en: 'Close', zh: '关闭', ja: '閉じる' },
    dl:       { ko: '저장', en: 'Save', zh: '保存', ja: '保存' },
    listen:   { ko: '이 곡 듣기', en: 'Listen to this song', zh: '听这首歌', ja: 'この曲を聴く' },
    pick:     { ko: '이 사진 보기', en: 'View this photo', zh: '查看这张照片', ja: 'この写真を見る' },
    empty:    { ko: '아직 이 대륙의 사진이 없습니다.', en: 'No photos in this region yet.',
                zh: '这个地区暂时还没有照片。', ja: 'この地域の写真はまだありません。' }
  };
  function t(key) { return (UI[key] && (UI[key][L] || UI[key].ko)) || ''; }
  function pick(obj) { return obj ? (obj[L] || obj.ko || obj.en || '') : ''; }
  function pad(n) { return (n < 10 ? '0' : '') + n; }

  var concepts = DATA.concepts;
  var byId = {};
  concepts.forEach(function (c) { byId[c.id] = c; });
  var shots = DATA.shots;

  /* ---------------- tabs ---------------- */
  var barIn = document.querySelector('[data-pb-tabs]');
  var countEl = document.querySelector('[data-pb-count]');
  var headEl = document.querySelector('[data-pb-head]');
  var grid = document.querySelector('[data-pb-grid]');
  var emptyEl = document.querySelector('[data-pb-empty]');

  var allTab = '<button class="pb-tab is-on" type="button" data-c="all">' + t('all') +
    '<i>' + shots.length + '</i></button>';
  var tabs = concepts.map(function (c) {
    var n = shots.filter(function (s) { return s.c === c.id; }).length;
    if (!n) return '';
    return '<button class="pb-tab" type="button" data-c="' + c.id + '">' + pick(c.name) +
      '<i>' + n + '</i></button>';
  }).join('');
  if (barIn) barIn.innerHTML = allTab + tabs;

  /* ---------------- cards ---------------- */
  var cards = shots.map(function (s, i) {
    var c = byId[s.c] || { name: {} };
    var title = pick(s.t);
    return '<button class="pb-card" type="button" data-i="' + i + '" data-c="' + s.c + '" ' +
      'aria-label="' + escapeAttr(title + ' — ' + t('pick')) + '">' +
      '<span class="pb-card__ph">' +
        '<img src="' + PHOTO + 'thumb/' + s.id + '.jpg" width="640" height="800" alt="' +
          escapeAttr(title + ' · SEA') + '" loading="lazy" decoding="async">' +
        '<span class="pb-card__no">' + pad(i + 1) + '</span>' +
        '<span class="pb-card__tag">' + escapeAttr(pick(c.name)) + '</span>' +
      '</span>' +
      '<span class="pb-card__tx"><b>' + escapeHtml(title) + '</b></span>' +
    '</button>';
  }).join('');
  if (grid) grid.innerHTML = cards;

  function escapeHtml(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (m) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m];
    });
  }
  function escapeAttr(s) { return escapeHtml(s); }

  /* ---------------- filter ---------------- */
  var current = 'all';
  function setFilter(c, quiet) {
    current = byId[c] ? c : 'all';
    var shown = 0;
    var els = grid ? grid.querySelectorAll('.pb-card') : [];
    for (var i = 0; i < els.length; i++) {
      var on = current === 'all' || els[i].getAttribute('data-c') === current;
      els[i].hidden = !on;
      if (on) shown++;
    }
    var btns = barIn ? barIn.querySelectorAll('.pb-tab') : [];
    for (var j = 0; j < btns.length; j++) {
      btns[j].classList.toggle('is-on', btns[j].getAttribute('data-c') === current);
    }
    if (countEl) countEl.innerHTML = '<b>' + shown + '</b> / ' + shots.length + ' ' + t('counts');
    if (headEl) {
      if (current === 'all') {
        headEl.innerHTML = '<div class="pb-head__row"><h2>' + t('allTitle') +
          '<i>Vol.' + DATA.vol + '</i></h2><p>' + t('allDesc') + '</p></div>';
      } else {
        var c = byId[current];
        headEl.innerHTML = '<div class="pb-head__row"><h2>' + escapeHtml(pick(c.name)) +
          '<i>' + c.no + '</i></h2><p>' + escapeHtml(pick(c.desc)) + '</p></div>';
      }
    }
    if (emptyEl) emptyEl.hidden = shown > 0;
    if (!quiet && history.replaceState) {
      var url = location.pathname + (current === 'all' ? '' : '?c=' + current) + location.hash;
      if (current === 'all') url = location.pathname + location.hash;
      history.replaceState(null, '', url);
    }
  }
  if (barIn) {
    barIn.addEventListener('click', function (ev) {
      var b = ev.target.closest ? ev.target.closest('.pb-tab') : null;
      if (b) setFilter(b.getAttribute('data-c'));
    });
  }

  /* ---------------- lightbox ---------------- */
  var lb = document.querySelector('[data-pb-lb]');
  var lbImg = lb ? lb.querySelector('.pb-lb__img') : null;
  var lbCat = lb ? lb.querySelector('.pb-lb__cat') : null;
  var lbTitle = lb ? lb.querySelector('.pb-lb__title') : null;
  var lbDesc = lb ? lb.querySelector('.pb-lb__desc') : null;
  var lbSong = lb ? lb.querySelector('.pb-lb__song') : null;
  var lbI = lb ? lb.querySelector('.pb-lb__i') : null;
  var lbDl = lb ? lb.querySelector('.pb-lb__dl') : null;
  var idx = -1;

  function visibleIdx() {
    return shots.map(function (s, i) { return i; }).filter(function (i) {
      return current === 'all' || shots[i].c === current;
    });
  }
  function open(i) {
    if (i < 0 || i >= shots.length) return;
    idx = i;
    var s = shots[i];
    var c = byId[s.c] || { name: {} };
    var full = PHOTO + 'full/' + s.id + '.jpg';
    lbImg.src = full;
    lbImg.alt = pick(s.t) + ' · SEA';
    lbCat.textContent = pick(c.name);
    lbTitle.textContent = pick(s.t);
    lbDesc.textContent = pick(s.cap);
    lbI.innerHTML = '<b>' + pad(i + 1) + '</b> / ' + shots.length;
    lbDl.href = full;
    lbDl.setAttribute('download', (DATA.slug || 'SEA-photobook') + '-' + s.id + '.jpg');
    if (s.yt) {
      lbSong.href = 'https://youtu.be/' + s.yt;
      lbSong.innerHTML = '<span aria-hidden="true">▶</span> ' + t('listen') + ' — ' + escapeHtml(pick(s.song));
      lbSong.hidden = false;
    } else {
      lbSong.hidden = true;
      lbSong.removeAttribute('href');
    }
    lb.classList.add('is-open');
    document.documentElement.style.overflow = 'hidden';
    if (history.replaceState) {
      history.replaceState(null, '', location.pathname + '?cut=' + encodeURIComponent(s.id) +
        (current === 'all' ? '' : '&c=' + current));
    }
  }
  function close() {
    lb.classList.remove('is-open');
    document.documentElement.style.overflow = '';
    idx = -1;
    if (history.replaceState) {
      history.replaceState(null, '', location.pathname + (current === 'all' ? '' : '?c=' + current));
    }
  }
  function step(dir) {
    if (idx < 0) return;
    var list = visibleIdx();
    var pos = list.indexOf(idx);
    if (pos < 0) return;
    var next = list[(pos + dir + list.length) % list.length];
    open(next);
  }

  if (grid) {
    grid.addEventListener('click', function (ev) {
      var card = ev.target.closest ? ev.target.closest('.pb-card') : null;
      if (card) open(parseInt(card.getAttribute('data-i'), 10));
    });
  }
  if (lb) {
    lb.querySelector('.pb-lb__x').addEventListener('click', close);
    lb.querySelector('.pb-lb__nav--prev').addEventListener('click', function () { step(-1); });
    lb.querySelector('.pb-lb__nav--next').addEventListener('click', function () { step(1); });
    lb.addEventListener('click', function (ev) {
      if (ev.target === lb || ev.target.classList.contains('pb-lb__stage')) close();
    });
    /* swipe */
    var tx = 0, ty = 0, moved = false;
    lb.addEventListener('touchstart', function (ev) {
      if (ev.touches.length !== 1) return;
      tx = ev.touches[0].clientX; ty = ev.touches[0].clientY; moved = false;
    }, { passive: true });
    lb.addEventListener('touchmove', function (ev) {
      if (ev.touches.length !== 1) return;
      var dx = ev.touches[0].clientX - tx, dy = ev.touches[0].clientY - ty;
      if (Math.abs(dx) > 46 && Math.abs(dx) > Math.abs(dy) * 1.4) { moved = true; }
    }, { passive: true });
    lb.addEventListener('touchend', function (ev) {
      if (!moved) return;
      var dx = (ev.changedTouches[0].clientX - tx);
      step(dx < 0 ? 1 : -1);
      moved = false;
    }, { passive: true });
  }
  document.addEventListener('keydown', function (ev) {
    if (!lb || !lb.classList.contains('is-open')) return;
    if (ev.key === 'Escape') close();
    else if (ev.key === 'ArrowLeft') step(-1);
    else if (ev.key === 'ArrowRight') step(1);
  });

  /* ---------------- deep link ---------------- */
  var params = new URLSearchParams(location.search);
  var c0 = params.get('c');
  if (c0 && byId[c0]) setFilter(c0, true);
  else setFilter('all', true);
  var cut = params.get('cut');
  if (cut) {
    for (var k = 0; k < shots.length; k++) {
      if (shots[k].id === cut) { open(k); break; }
    }
  }

  /* ---------------- progress ---------------- */
  var bar = document.querySelector('[data-pb-prog]');
  if (bar) {
    var pct = Math.min(100, Math.round(shots.length / (DATA.total || 100) * 100));
    requestAnimationFrame(function () { bar.style.width = pct + '%'; });
    var tx2 = document.querySelector('[data-pb-prog-tx]');
    if (tx2) tx2.textContent = shots.length + ' / ' + (DATA.total || 100);
  }
})();
