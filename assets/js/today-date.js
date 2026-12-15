/* =========================================================
   INSIGHT BRIEF — 상단 '오늘 날짜' 표기
   모든 페이지의 <span id="today-date"> 를 방문 시점의 오늘 날짜로
   다시 씁니다. 정적 HTML 에는 빌드한 날짜가 적혀 있고(검색엔진·JS 꺼진
   화면용), 이 스크립트가 열리는 순간의 날짜로 덮어씁니다.
   날짜 기준은 한국 시간(Asia/Seoul)이고, 표기는 페이지 언어
   (ko·en·ja·zh)에 맞춥니다.
     ko  2026년 12월 15일 화요일
     en  December 15, 2026 (Tuesday)
     ja  2026年12月15日(火曜日)
     zh  2026年12月15日 星期二
   ========================================================= */
(function () {
  'use strict';

  var LOCALES = { ko: 'ko-KR', en: 'en-US', ja: 'ja-JP', zh: 'zh-CN' };
  var ZONE = 'Asia/Seoul';

  function pageLocale() {
    var lang = (document.documentElement.getAttribute('lang') || 'ko').toLowerCase();
    return LOCALES[lang.slice(0, 2)] || LOCALES.ko;
  }

  function label(loc) {
    if (!window.Intl || !Intl.DateTimeFormat) return null;
    var now = new Date();
    var day, weekday;
    try {
      day = new Intl.DateTimeFormat(loc, {
        year: 'numeric', month: 'long', day: 'numeric', timeZone: ZONE
      }).format(now);
      weekday = new Intl.DateTimeFormat(loc, { weekday: 'long', timeZone: ZONE }).format(now);
    } catch (e) {
      return null;
    }
    if (loc === LOCALES.en) return day + ' (' + weekday + ')';
    if (loc === LOCALES.ja) return day + '(' + weekday + ')';
    if (loc === LOCALES.zh) return day + ' ' + weekday;
    return day + ' ' + weekday;
  }

  function refresh() {
    var el = document.getElementById('today-date');
    if (!el) return;
    var text = label(pageLocale());
    if (text && el.textContent !== text) el.textContent = text;
  }

  /* 다른 스크립트(app.js · store.js 등)도 같은 표기를 쓰도록 열어 둡니다. */
  window.IBToday = { format: function (loc) { return label(loc || pageLocale()); }, refresh: refresh };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', refresh);
  else refresh();

  /* 자정을 넘겨 열어 둔 탭에서도 날짜가 어긋나지 않게 10분마다 다시 확인합니다. */
  setInterval(refresh, 600000);
})();
