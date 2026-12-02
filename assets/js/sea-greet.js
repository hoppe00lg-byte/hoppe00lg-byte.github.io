/* SEA greeting video — muted loop by default, one tap plays the voice from the start.
   Used on sea.html / en / ja / zh. No text in this file (labels come from data attributes). */
(function () {
  var box = document.querySelector('[data-sea-greet]');
  if (!box) return;
  var video = box.querySelector('video');
  var btn = box.querySelector('[data-greet-btn]');
  if (!video || !btn) return;

  var sec = box.closest('.greet') || box;
  var labelPlay = btn.getAttribute('data-label-play') || btn.textContent;
  var labelStop = btn.getAttribute('data-label-stop') || btn.textContent;
  var live = false;

  function ambient() {
    live = false;
    video.loop = true;
    video.muted = true;
    btn.textContent = labelPlay;
    btn.setAttribute('aria-pressed', 'false');
    sec.classList.remove('is-live');
    try { video.currentTime = 0; } catch (e) {}
    var p = video.play();
    if (p && p.catch) p.catch(function () {});
  }

  function speak() {
    live = true;
    video.loop = false;
    video.muted = false;
    try { video.currentTime = 0; } catch (e) {}
    btn.textContent = labelStop;
    btn.setAttribute('aria-pressed', 'true');
    sec.classList.add('is-live');
    var p = video.play();
    if (p && p.catch) {
      p.catch(function () { ambient(); });
    }
  }

  btn.addEventListener('click', function () {
    if (live) { ambient(); } else { speak(); }
  });

  video.addEventListener('ended', function () {
    if (live) { ambient(); }
  });

  // start the silent loop right away, even when the browser ignores the autoplay attribute
  if (!live && video.paused) ambient();

  // some browsers pause a muted autoplay when the tab is hidden; resume quietly
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden && !live && video.paused) {
      var p = video.play();
      if (p && p.catch) p.catch(function () {});
    }
  });
})();
