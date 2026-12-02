/* =========================================================
   INSIGHT BRIEF — 산업 뉴스 요약(데일리 12선) 카드뉴스 렌더러
   본문의 `:::cardnews YYYY-MM-DD` 블록이 .cn-mount 를 만들면
   /data/cardnews/{날짜}.json 에서 그 언어판을 읽어 그립니다.
   데이터 파일 하나에 ko·en·zh·ja 네 벌이 들어 있습니다.
   ========================================================= */
(function () {
  'use strict';

  var DATA_BASE = '/data/cardnews/';
  var ICON = {
    chip: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="15" y="9" width="22" height="22" rx="2"/><rect x="22" y="16" width="8" height="8" rx="1"/><path d="M21 9V4M31 9V4M21 40v-5M31 40v-5M15 15h-5M15 29h-5M42 15h-5M42 29h-5"/></svg>',
    wafer: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="26" cy="22" r="16"/><path d="M26 6a16 16 0 0 1 0 32z" fill="currentColor" opacity=".08"/><path d="M14 14l24 16M38 14L14 30M26 6v32"/></svg>',
    ai: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="12" width="16" height="20" rx="2"/><path d="M9 18h8M9 23h8M9 28h5"/><circle cx="38" cy="14" r="4"/><circle cx="42" cy="30" r="4"/><circle cx="31" cy="34" r="4"/><path d="M21 20l13-4M21 26l13-1M33 32l-2-15"/></svg>',
    auto: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 28h36v6H8z"/><path d="M12 28l5-10h18l5 10"/><circle cx="16" cy="35" r="3.5"/><circle cx="36" cy="35" r="3.5"/><path d="M20 18v10M32 18v10"/></svg>',
    ship: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 30h36l-4 7H12z"/><path d="M14 30V20h9v10M23 30V12h10v18"/><path d="M8 37c3 3 7 3 10 0 3 3 7 3 10 0 3 3 7 3 10 0"/></svg>',
    steel: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 36h40M10 36V22l8-6v20M18 36V16l8-6v26M26 36V18l8-5v23M34 36V22l8-6v20"/><path d="M8 14l6-5M16 10l6-5"/></svg>',
    energy: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M18 40l6-26 6 26M14 40h16"/><path d="M24 14V6M24 28l8-4"/><path d="M34 26c3 2 5 4 5 7a5 5 0 0 1-10 0c0-3 2-5 5-7z"/></svg>',
    retail: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M13 15h26l-3 22H16z"/><path d="M20 15a6 6 0 0 1 12 0"/><path d="M20 26h12"/></svg>',
    finance: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 36h40"/><path d="M10 32V24M18 32V16M26 32V20M34 32V10M42 32V22"/><path d="M8 14l8 2 8-6 8 4 8-8"/></svg>',
    trade: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="18" width="15" height="9" rx="1"/><rect x="24" y="18" width="15" height="9" rx="1"/><rect x="16" y="27" width="15" height="9" rx="1"/><path d="M4 18h44"/><path d="M12 13V8h11v5"/></svg>',
    policy: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 38h36M11 38V18l15-8 15 8v20"/><path d="M19 24h5v6h-5zM28 24h5v6h-5z"/><path d="M26 6v4"/></svg>',
    battery: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="10" y="12" width="30" height="20" rx="3"/><path d="M40 18h4v8h-4"/><path d="M18 26l6-9v6h4l-6 9v-6z"/></svg>',
    bio: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10h10v7l6 14a5 5 0 0 1-4.6 7H19.6a5 5 0 0 1-4.6-7l6-14z"/><path d="M18 27h16M21 10V6h10v4"/></svg>',
    crypto: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="26" cy="22" r="15"/><path d="M26 12v20M22 17h6a4 4 0 0 1 0 8h-6M22 25h7a4 4 0 0 1 0 8h-7"/></svg>',
    property: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 38V17l10-6v27M19 38V11l11-5v32M30 38V20l12 5v13"/><path d="M13 22h3M13 28h3M23 16h4M23 23h4M23 30h4"/></svg>',
    factory: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 38h40"/><path d="M9 38V22l9 5v-5l9 5v-5l9 5V14h6v24"/><path d="M14 30h3M23 30h3M32 30h3"/></svg>',
    power: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M27 5L13 24h9l-4 15 17-21h-9z"/></svg>',
    plane: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M43 22L9 12l6 9-4 4 5 1 3 7 4-8 16 3 4-6z"/></svg>',
    oil: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 38h28M18 38l5-24h6l5 24"/><path d="M20 26h12M23 14l-6-5M29 14l7-4"/><path d="M38 22c2 3 3 5 3 7a3.5 3.5 0 0 1-7 0c0-2 1-4 4-7z"/></svg>',
    people: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="20" cy="15" r="6"/><path d="M8 36c0-7 5-11 12-11s12 4 12 11"/><circle cx="36" cy="17" r="4.5"/><path d="M32 36c0-5 2-8 6-8s8 3 8 8"/></svg>',
    grid: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="10" width="15" height="11" rx="1.5"/><rect x="29" y="10" width="15" height="11" rx="1.5"/><rect x="8" y="26" width="15" height="11" rx="1.5"/><rect x="29" y="26" width="15" height="11" rx="1.5"/></svg>',
    percent: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="19" cy="16" r="5"/><circle cx="33" cy="30" r="5"/><path d="M11 34L41 12"/></svg>',
    bar: '<svg viewBox="0 0 52 44" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 38h34"/><rect x="13" y="24" width="6" height="14" rx="1"/><rect x="23" y="16" width="6" height="22" rx="1"/><rect x="33" y="9" width="6" height="29" rx="1"/></svg>'
  };

  function lang() {
    /* 표지 캡처용 페이지처럼 언어를 강제해야 할 때만 window.IB_CN_LANG 을 씁니다. */
    if (window.IB_CN_LANG) return window.IB_CN_LANG;
    var p = (window.location.pathname || '');
    if (/^\/en(\/|$)/.test(p)) return 'en';
    if (/^\/zh(\/|$)/.test(p)) return 'zh';
    if (/^\/ja(\/|$)/.test(p)) return 'ja';
    return 'ko';
  }

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  /* 본문에 **굵게** 로 적은 부분만 살립니다(데이터는 우리가 쓴 글). */
  function rich(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>');
  }

  function iconFor(kind) {
    return ICON[kind] || ICON.grid;
  }

  function deltaClass(d) {
    if (!d) return '';
    if (d.charAt(0) === '+') return 'up';
    if (d.charAt(0) === '-' || d.charAt(0) === '−' || d.charAt(0) === '▲' || d.charAt(0) === '▼') return 'down';
    return 'flat';
  }

  /* ▲/▼ 는 색으로만 구분하고, 화면에는 방향 부호를 그대로 둡니다(언어 공통). */
  function deltaTone(d) {
    if (!d) return 'flat';
    if (/^\+/.test(d)) return 'up';
    if (/^-|^−/.test(d)) return 'down';
    return 'flat';
  }

  function stripHTML(strip) {
    if (!strip || !strip.length) return '';
    return strip.map(function (it) {
      var d = it.delta || '';
      return '<div class="cn-ind">' +
        '<span class="k">' + esc(it.label) + '</span>' +
        '<span class="v"><b>' + esc(it.value) + '</b>' +
        (d ? '<em class="' + deltaTone(d) + '">' + esc(d) + '</em>' : '') + '</span>' +
        (it.sub ? '<span class="s">' + esc(it.sub) + '</span>' : '') +
        '</div>';
    }).join('');
  }

  function cardHTML(it) {
    return '<article class="cn-card" id="cn-' + esc(it.n) + '">' +
      '<div class="cn-card-top"><span class="cn-num">' + esc(it.n) + '</span>' +
      '<span class="cn-cat">' + esc(it.cat) + '</span></div>' +
      '<h3>' + rich(it.title) + '</h3>' +
      '<div class="cn-figure" aria-hidden="true">' + iconFor(it.kind) + '</div>' +
      '<p>' + rich(it.body) + '</p>' +
      '<div class="cn-take">' + rich(it.take) + '</div>' +
      '</article>';
  }

  function render(mount, date, doc) {
    var d = (doc.langs && doc.langs[lang()]) || (doc.langs && doc.langs.ko);
    if (!d) { mount.innerHTML = '<div class="cn-loading">데이터 없음</div>'; return; }
    var badges = (d.badges || []).map(function (b, i) {
      return '<i' + (i === 0 ? ' data-tone="accent"' : '') + '>' + esc(b) + '</i>';
    }).join('');
    var side = (d.side && d.side.items || []).map(function (s) {
      return '<li>' + rich(s) + '</li>';
    }).join('');
    mount.innerHTML =
      '<div class="cn-wrap" role="region" aria-label="' + esc(d.aria || '산업 뉴스 요약') + '">' +
        '<div class="cn-head">' +
          '<div class="cn-titlebox">' +
            '<span class="cn-logo" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 19V7M12 19V4M19 19v-8"/></svg></span>' +
            '<div class="cn-titles"><b>' + esc(d.title) + '</b><span>' + esc(d.subtitle || '') + '</span></div>' +
          '</div>' +
          '<div class="cn-headright"><span class="cn-date">' + esc(d.dateLabel) + '</span>' +
            '<span class="cn-badges">' + badges + '</span></div>' +
        '</div>' +
        '<div class="cn-strip">' + stripHTML(d.indicators) + '</div>' +
        (d.stripNote ? '<div class="cn-strip-note">' + (d.stripNote || []).map(function (x) { return '<span>' + esc(x) + '</span>'; }).join('') + '</div>' : '') +
        '<div class="cn-grid">' + (d.items || []).map(cardHTML).join('') + '</div>' +
        '<div class="cn-foot">' +
          '<div class="cn-flow"><span class="tag">' + esc(d.flowLabel || '오늘의 흐름') + '</span><p>' + rich(d.flow) + '</p></div>' +
          '<div class="cn-side"><span class="tag">' + esc((d.side && d.side.title) || '') + '</span><ul>' + side + '</ul></div>' +
        '</div>' +
      '</div>';
  }

  function load(mount) {
    var date = mount.getAttribute('data-cn-date');
    if (!date) return;
    var url = DATA_BASE + date + '.json';
    if (window.fetch) {
      fetch(url, { credentials: 'same-origin' })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (doc) { render(mount, date, doc); })
        .catch(function () { mount.innerHTML = '<div class="cn-loading">카드뉴스를 불러오지 못했습니다. 새로고침해 주세요.</div>'; });
    } else {
      var x = new XMLHttpRequest();
      x.open('GET', url, true);
      x.onload = function () {
        if (x.status >= 200 && x.status < 300) { try { render(mount, date, JSON.parse(x.responseText)); } catch (e) { } }
      };
      x.send();
    }
  }

  function boot() {
    var nodes = document.querySelectorAll('.cn-mount[data-cn-date]');
    Array.prototype.forEach.call(nodes, load);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
  window.IB_CARDNEWS = { render: render, lang: lang };
})();
