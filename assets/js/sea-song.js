/* =========================================================
   SEA — song page helpers
   1) 유튜브 영상은 누를 때만 임베드를 붙입니다(자동재생·무거운 iframe 없음).
   2) 곡 영상을 재생하면 하단 미니 플레이어는 잠시 멈춥니다(소리 겹침 방지).
   ========================================================= */
(function () {
  'use strict';

  var buttons = document.querySelectorAll('[data-yt]');

  function mount(btn) {
    var id = btn.getAttribute('data-yt');
    if (!id) return;
    var box = btn.parentNode;
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube.com/embed/' + encodeURIComponent(id) +
            '?autoplay=1&rel=0&modestbranding=1&playsinline=1';
    f.title = btn.getAttribute('aria-label') || 'YouTube';
    f.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share');
    f.setAttribute('allowfullscreen', '');
    f.setAttribute('loading', 'lazy');
    f.className = 'ss-frame';
    box.innerHTML = '';
    box.appendChild(f);
  }

  for (var i = 0; i < buttons.length; i++) {
    buttons[i].addEventListener('click', function () {
      if (window.SeaPlayer && typeof window.SeaPlayer.pause === 'function') {
        window.SeaPlayer.pause();
      }
      mount(this);
    });
  }
})();
