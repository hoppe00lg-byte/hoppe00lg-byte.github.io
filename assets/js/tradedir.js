/* trade-directory.html — 검색·분류 필터, 상단 날짜
   2026-12-13.
   · 카드는 HTML에 이미 다 들어 있습니다(다국어 페이지도 같은 HTML을 번역해 만듭니다).
     여기서는 보이기/숨기기만 하므로, JS가 꺼져 있어도 30곳이 모두 보입니다.
   · 화면 문구는 언어판에서도 한국어가 남지 않도록 네 언어를 직접 적어 둡니다. */
(function () {
  'use strict';

  var doc = document.documentElement;
  var raw = (doc.getAttribute('lang') || 'ko').toLowerCase();
  var LANG = raw.indexOf('zh') === 0 ? 'zh' : raw.indexOf('ja') === 0 ? 'ja' : raw.indexOf('en') === 0 ? 'en' : 'ko';

  var T = {
    ko: { n: function (a, b) { return '전체 ' + b + '곳 중 ' + a + '곳'; }, e: '조건에 맞는 사이트가 없습니다. 다른 낱말로 검색해 보세요.' },
    en: { n: function (a, b) { return a + ' of ' + b + ' sites'; }, e: 'No site matches that word. Try another.' },
    zh: { n: function (a, b) { return '共 ' + b + ' 个，显示 ' + a + ' 个'; }, e: '没有符合条件的网站，请换个关键词。' },
    ja: { n: function (a, b) { return '全' + b + '件中' + a + '件'; }, e: '条件に合うサイトがありません。別の言葉でお試しください。' }
  }[LANG];

  /* 상단 날짜 — 이 페이지는 app.js 를 부르지 않으므로 여기서 채웁니다. */
  (function () {
    if (window.IBToday) { window.IBToday.refresh(); return; }
    var el = document.getElementById('today-date');
    if (!el) return;
    try {
      var loc = { ko: 'ko-KR', en: 'en-US', zh: 'zh-CN', ja: 'ja-JP' }[LANG] || 'en-US';
      el.textContent = new Intl.DateTimeFormat(loc, { year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' }).format(new Date());
    } catch (e) { /* 무시 */ }
  })();

  var q = document.getElementById('td-q');
  var count = document.getElementById('td-count');
  var empty = document.getElementById('td-empty');
  var chips = [].slice.call(document.querySelectorAll('.td-chip'));
  // 30선 카드만 거릅니다(아래 '한국 기본 2곳'은 분류·검색과 별개로 늘 보입니다).
  var cards = [].slice.call(document.querySelectorAll('.td-group .td-card'));
  if (!cards.length || !chips.length) return;

  var cat = 'all';

  function apply() {
    var kw = (q && q.value ? q.value : '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (c) {
      var okCat = cat === 'all' || c.getAttribute('data-cat') === cat;
      var text = (c.textContent || '').toLowerCase();
      var okKw = !kw || text.indexOf(kw) > -1;
      var vis = okCat && okKw;
      c.hidden = !vis;
      if (vis) shown++;
    });
    // 카드가 하나도 남지 않은 묶음은 제목까지 숨깁니다.
    [].slice.call(document.querySelectorAll('.td-group')).forEach(function (g) {
      var any = [].slice.call(g.querySelectorAll('.td-card')).some(function (c) { return !c.hidden; });
      g.hidden = !any;
    });
    if (count) count.textContent = T.n(shown, cards.length);
    if (empty) {
      empty.hidden = shown > 0;
      if (!shown) empty.textContent = T.e;
    }
  }

  chips.forEach(function (b) {
    b.addEventListener('click', function () {
      cat = b.getAttribute('data-cat') || 'all';
      chips.forEach(function (x) {
        var on = x === b;
        x.classList.toggle('is-on', on);
        x.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      apply();
    });
  });

  if (q) {
    q.addEventListener('input', apply);
    q.addEventListener('search', apply);
  }
  apply();
})();
