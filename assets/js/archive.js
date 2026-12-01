/* =========================================================
   INSIGHT BRIEF — 기사 아카이브(/a/ · /en/a/ · /zh/a/ · /ja/a/) 동작
   · 분류 거르기: JavaScript 가 없으면 전체 목록이 그대로 보입니다(버튼만 동작하지 않음).
   · 검색 열기 버튼: 다른 페이지(app.js)와 같은 동작만 이 페이지에서 따로 처리합니다.
   · 페이지는 tools/build_archive_pages.py 가 만듭니다.
   ========================================================= */
(function () {
  'use strict';

  /* ---- 상단 검색 열기/닫기 ---- */
  var toggle = document.querySelector('.search-toggle');
  var mobileSearch = document.getElementById('search-mobile');
  if (toggle && mobileSearch) {
    toggle.addEventListener('click', function () {
      var open = !mobileSearch.hasAttribute('hidden');
      if (open) {
        mobileSearch.setAttribute('hidden', '');
      } else {
        mobileSearch.removeAttribute('hidden');
        var inp = mobileSearch.querySelector('input');
        if (inp) inp.focus();
      }
      toggle.setAttribute('aria-expanded', String(!open));
    });
  }

  /* ---- 분류 거르기 ---- */
  var bar = document.getElementById('arc-filter');
  var list = document.getElementById('arc-list');
  if (!bar || !list) return;

  var buttons = [].slice.call(bar.querySelectorAll('button[data-cat]'));
  var items = [].slice.call(list.querySelectorAll('.arc-item'));
  var months = [].slice.call(list.querySelectorAll('.arc-month'));
  var empty = document.getElementById('arc-empty');
  var len = buttons.length;
  var i;

  var catLabel = {};
  var baseTitle = document.title;
  for (i = 0; i < len; i++) {
    var bt = buttons[i].querySelector('b');
    var lbl = bt ? buttons[i].textContent.replace(bt.textContent, '') : buttons[i].textContent;
    catLabel[buttons[i].getAttribute('data-cat')] = lbl.trim();
  }

  function countOf(cat) {
    if (cat === 'all') return items.length;
    var n = 0;
    for (var j = 0; j < items.length; j++) {
      if (items[j].getAttribute('data-cat') === cat) n++;
    }
    return n;
  }

  /* 분류를 고르면 그 분류의 기사만 남기고, 비어 버린 달 제목은 감춥니다. */
  function apply(cat, push) {
    var shown = 0;
    var j;
    for (j = 0; j < len; j++) {
      buttons[j].setAttribute('aria-pressed', String(buttons[j].getAttribute('data-cat') === cat));
    }
    for (j = 0; j < items.length; j++) {
      var ok = cat === 'all' || items[j].getAttribute('data-cat') === cat;
      items[j].hidden = !ok;
      if (ok) shown++;
    }
    for (j = 0; j < months.length; j++) {
      var node = months[j].nextElementSibling;
      var any = false;
      var cnt = 0;
      while (node && !node.classList.contains('arc-month')) {
        if (node.classList.contains('arc-item') && !node.hidden) { any = true; cnt++; }
        node = node.nextElementSibling;
      }
      months[j].hidden = !any;
      /* 달 제목의 편수도 거른 결과에 맞춰 다시 씁니다(113편 → 38편). */
      var unit = months[j].querySelector('span');
      if (unit && any) unit.textContent = unit.textContent.replace(/[\d,]+/, String(cnt));
    }
    if (empty) empty.hidden = shown > 0;
    document.documentElement.setAttribute('data-arc-cat', cat);
    if (push && window.history && history.replaceState) {
      var q = cat === 'all' ? '' : '?cat=' + encodeURIComponent(cat);
      history.replaceState(null, '', window.location.pathname + q + window.location.hash);
    }
    /* 거른 결과를 제목에 반영 — 화면 낭독기·탭 제목에서도 알 수 있게. */
    document.title = cat === 'all' ? baseTitle : (catLabel[cat] || cat) + ' · ' + baseTitle;
  }

  bar.addEventListener('click', function (ev) {
    var btn = ev.target.closest ? ev.target.closest('button[data-cat]') : null;
    if (!btn) return;
    var cat = btn.getAttribute('data-cat');
    if (!countOf(cat)) return;
    apply(cat, true);
  });

  /* 주소에 ?cat= 이 붙어 들어오면 그 분류로 시작합니다(/a/?cat=economy). */
  var start = 'all';
  try {
    var wanted = new URLSearchParams(window.location.search).get('cat');
    if (wanted && countOf(wanted)) start = wanted;
  } catch (err) { /* 구형 브라우저는 전체 목록으로 */ }
  if (start !== 'all') apply(start, false);
})();
