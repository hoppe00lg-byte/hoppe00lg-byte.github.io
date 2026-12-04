/* =========================================================
   SEA — free emoticon pack (sea-stickers.html)
   Renders the card grid from #st-data, filters by set, and
   opens a lightbox with per-sticker download.
   Since 2026-12-05 each card also plays the animated WebP
   version (3D-feel motion) with a Motion ON/OFF toggle, and
   falls back to the still PNG when motion is off or missing.
   UI strings come from window.ST_L10N set in each language page.
   ========================================================= */
(function () {
  'use strict';
  var dataEl = document.getElementById('st-data');
  if (!dataEl) return;
  var items = JSON.parse(dataEl.textContent);
  var L = window.ST_L10N || {};
  var base = document.body.getAttribute('data-asset-base') || '';
  var lang = document.body.getAttribute('data-st-lang') || 'ko';

  var grid = document.querySelector('[data-st-grid]');
  var tabs = document.querySelector('[data-st-tabs]');
  var countEl = document.querySelector('[data-st-count]');
  var lb = document.querySelector('[data-st-lb]');
  var lbImg = lb.querySelector('.st-lb__img');
  var lbTitle = lb.querySelector('.st-lb__title');
  var lbCat = lb.querySelector('.st-lb__cat');
  var lbIdx = lb.querySelector('.st-lb__i');
  var lbDl = lb.querySelector('.st-lb__dl');
  var current = 0;
  var filter = 'all';
  var visible = [];
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var motion = !reduce;

  function src(it) { return base + 'img/sea/stickers/' + lang + '/' + it.id + '.png'; }
  function asrc(it) { return base + 'img/sea/stickers-anim/' + lang + '/' + it.id + '.webp'; }
  function imgsrc(it) { return motion ? asrc(it) : src(it); }

  function card(it, i) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'st-card';
    b.setAttribute('data-id', it.id);
    b.innerHTML =
      '<img class="st-card__img" src="' + imgsrc(it) + '" alt="' + it.alt + '" width="512" height="512" loading="lazy" decoding="async">' +
      '<span class="st-card__foot"><span class="st-card__label">' + it.label + '</span>' +
      '<span class="st-card__no">' + String(it.no).padStart(2, '0') + '</span></span>' +
      '<a class="st-card__dl" href="' + src(it) + '" download="sea-' + it.id + '.png" ' +
      'aria-label="' + (L.download || 'Download') + ' ' + it.label + '">↓</a>';
    var im = b.querySelector('img');
    im.addEventListener('error', function () {
      if (im.getAttribute('data-fallback')) return;
      im.setAttribute('data-fallback', '1');
      im.src = src(it);
    });
    b.addEventListener('click', function (e) {
      if (e.target.closest('.st-card__dl')) return;
      open(items.indexOf(it));
    });
    return b;
  }

  function render() {
    visible = items.filter(function (it) { return filter === 'all' || String(it.set) === filter; });
    grid.innerHTML = '';
    var frag = document.createDocumentFragment();
    visible.forEach(function (it) { frag.appendChild(card(it, it.no)); });
    grid.appendChild(frag);
    if (countEl) countEl.textContent = (L.count || '{n} / {t}').replace('{n}', visible.length).replace('{t}', items.length);
  }

  function open(i) {
    var it = items[i];
    if (!it) return;
    current = i;
    lbImg.src = imgsrc(it);
    lbImg.alt = it.alt;
    lbTitle.textContent = it.label;
    lbCat.textContent = it.setName;
    lbIdx.textContent = String(it.no).padStart(2, '0') + ' / ' + String(items.length).padStart(2, '0');
    lbDl.href = src(it);
    lbDl.setAttribute('download', 'sea-' + it.id + '.png');
    lb.classList.add('is-on');
    document.body.style.overflow = 'hidden';
    lb.querySelector('.st-lb__x').focus();
  }
  function close() {
    lb.classList.remove('is-on');
    document.body.style.overflow = '';
  }
  function step(n) {
    var next = (current + n + items.length) % items.length;
    open(next);
  }

  // Motion ON/OFF toggle (added to the filter bar)
  var bar = document.querySelector('.st-bar__in');
  if (bar && L.motionOn) {
    var tg = document.createElement('button');
    tg.type = 'button';
    tg.className = 'st-motion-toggle';
    tg.setAttribute('aria-pressed', String(motion));
    tg.textContent = motion ? L.motionOn : L.motionOff;
    tg.addEventListener('click', function () {
      motion = !motion;
      tg.setAttribute('aria-pressed', String(motion));
      tg.textContent = motion ? L.motionOn : L.motionOff;
      render();
      if (lb.classList.contains('is-on')) open(current);
    });
    bar.insertBefore(tg, bar.lastElementChild);
  }

  if (tabs) {
    tabs.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-set]');
      if (!b) return;
      filter = b.getAttribute('data-set');
      Array.prototype.forEach.call(tabs.querySelectorAll('button'), function (x) {
        x.setAttribute('aria-selected', String(x === b));
      });
      render();
      var url = new URL(location.href);
      if (filter === 'all') url.searchParams.delete('set'); else url.searchParams.set('set', filter);
      history.replaceState(null, '', url);
    });
  }

  lb.querySelector('.st-lb__x').addEventListener('click', close);
  lb.querySelector('.st-lb__nav--prev').addEventListener('click', function () { step(-1); });
  lb.querySelector('.st-lb__nav--next').addEventListener('click', function () { step(1); });
  lb.addEventListener('click', function (e) {
    if (e.target === lb || e.target.classList.contains('st-lb__stage')) close();
  });
  document.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('is-on')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') step(-1);
    if (e.key === 'ArrowRight') step(1);
  });

  var q = new URLSearchParams(location.search).get('set');
  if (q) {
    var tb = tabs && tabs.querySelector('button[data-set="' + q + '"]');
    if (tb) { filter = q; Array.prototype.forEach.call(tabs.querySelectorAll('button'), function (x) { x.setAttribute('aria-selected', String(x === tb)); }); }
  }
  render();
})();
