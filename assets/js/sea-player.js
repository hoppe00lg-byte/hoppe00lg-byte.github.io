/* =========================================================
   SEA — 전 페이지 하단 미니 오디오 플레이어
   · 기본은 정지 상태. 재생 버튼을 눌렀을 때만 유튜브 음원을 켭니다.
   · 곡 넘기기 · 접기 · 31곡 전체(디스코그래피) 이동을 제공합니다.
   · 소리는 유튜브 임베드(자기 채널 MV)에서 나옵니다 — 별도 음원 파일 없음.
   ========================================================= */
(function () {
  'use strict';

  /* [2026-12-23] 사용자 요청: 전 페이지 하단 SEA 미니 플레이어 숨김(비활성화).
     원본 로직·곡 목록은 그대로 보존합니다. 다시 켜려면 아래 값을 true 로 바꾸세요. */
  var SEA_PLAYER_ENABLED = false;
  if (!SEA_PLAYER_ENABLED) return;

  var path = location.pathname;
  var seaPage = /(^|\/)(sea|sea-photobook|sea-stickers|sea-worldtour)\.html$/.test(path) || /\/sea(\/|$)/.test(path);
  /* SEA 페이지로 다시 들으러 오면 닫아 둔 미니 플레이어를 살립니다 */
  if (seaPage) { try { sessionStorage.removeItem('seaPlayerClosed'); } catch (e) {} }
  if (/(^|\/)(sea|sea-photobook|sea-stickers|sea-worldtour)\.html$/.test(path)) return;

  /* ---------- 언어 ---------- */
  var raw = (document.documentElement.getAttribute('lang') || 'ko').toLowerCase();
  var L = raw.indexOf('zh') === 0 ? 'zh' : raw.indexOf('ja') === 0 ? 'ja' : raw.indexOf('en') === 0 ? 'en' : 'ko';

  var D = {
    ko: { play: '재생', pause: '일시정지', prev: '이전 곡', next: '다음 곡',
          all: '31곡 전체', min: '접기', max: '펼치기', now: '지금 듣는 곡', open: 'SEA 아티스트 페이지', close: '플레이어 닫기' },
    en: { play: 'Play', pause: 'Pause', prev: 'Previous track', next: 'Next track',
          all: 'All 31', min: 'Minimize', max: 'Expand', now: 'Now playing', open: 'SEA artist page', close: 'Close player' },
    ja: { play: '再生', pause: '一時停止', prev: '前の曲', next: '次の曲',
          all: '31曲', min: '折りたたむ', max: '開く', now: '再生中', open: 'SEA アーティストページ', close: 'プレーヤーを閉じる' },
    zh: { play: '播放', pause: '暂停', prev: '上一首', next: '下一首',
          all: '全部31首', min: '收起', max: '展开', now: '正在播放', open: 'SEA 艺人页', close: '关闭播放器' }
  }[L];

  var SONGS = [
    { n: 31, t: ['들은 사람', 'The Ones Who Heard', '聞いた人', '听过的人'], g: ['인디포크', 'Indie Folk', 'インディーフォーク', '独立民谣'], v: 'ZXBd2O8h2I0' },
    { n: 30, t: ['박스 테이프', 'Packing Tape', '段ボールテープ', '胶带'], g: ['소울 RnB', 'Soul R&B', 'ソウルR&B', '灵魂R&B'], v: 'kZExSbAVYIo' },
    { n: 29, t: ['복도에서', 'In the Hallway', '廊下で', '走廊里'], g: ['소울 RnB', 'Soul R&B', 'ソウルR&B', '灵魂R&B'], v: 'AQfwHAQ_r8s' },
    { n: 28, t: ['남의 노래', "Someone Else's Song", '他人の歌', '别人的歌'], g: ['드림팝', 'Dream Pop', 'ドリームポップ', '梦幻流行'], v: 'EiP4rBF3Zs8' },
    { n: 27, t: ['사인', 'Sign', 'サイン', '签名'], g: ['피아노 발라드', 'Piano Ballad', 'ピアノバラード', '钢琴抒情曲'], v: '55aVkz5hNyA' },
    { n: 26, t: ['비슷한 노래', 'A Similar Song', '似た歌', '相似的歌'], g: ['힙합 RnB', 'Hip-hop R&B', 'ヒップホップR&B', '嘻哈R&B'], v: '6LJUEmlj75M' },
    { n: 25, t: ['삼백만 원', 'Three Million Won', '三百万ウォン', '三百万韩元'], g: ['모던록', 'Modern Rock', 'モダンロック', '现代摇滚'], v: 'G6vWBAG2_ag' },
    { n: 24, t: ['새해 복 많이 받아, 라고 쓰다가', "New Year's Greetings, Written and Erased", '明けましておめでとう、と書いては消した', '写到“新年快乐”又删掉'], g: ['드림팝', 'Dream Pop', 'ドリームポップ', '梦幻流行'], v: '_TqQaVIbnCA' },
    { n: 23, t: ['이번 달 월세는 노래로 낼게요', "I'll Pay This Month's Rent in a Song", '今月の家賃は歌で払います', '这个月的房租我用一首歌来付'], g: ['인디팝', 'Indie Pop', 'インディーポップ', '独立流行'], v: 'P6PuFQ3diiQ' },
    { n: 22, t: ['다음 주부터는 안 나와도 돼요', "You Don't Have to Come In from Next Week", '来週からは出なくていいんだって', '从下周起你不用来了'], g: ['모던록 발라드', 'Rock Ballad', 'ロックバラード', '摇滚抒情曲'], v: 'gzcyvHEL3CE' },
    { n: 21, t: ['건배사는 짧게 할게', 'Keep the Toast Short', '乾杯の挨拶は短くするね', '祝酒词我就说短一点'], g: ['펑키 시티팝', 'Funk City Pop', 'ファンキーシティポップ', '放克城市流行'], v: 'Aix0uxAjrjM' },
    { n: 20, t: ['엔딩 크레딧은 아직이야', "The End Credits Aren't Rolling Yet", 'エンドクレジットはまだだよ', '片尾字幕还没开始'], g: ['모던록 인디팝', 'Indie Rock', 'インディーロック', '独立摇滚'], v: 'vXLRlcCgLnY' },
    { n: 19, t: ['지도에 없는 길로', 'On a Road Not on the Map', '地図にない道へ', '走向地图上没有的路'], g: ['로드트립 신스팝', 'Synth Pop', 'シンセポップ', '合成器流行'], v: '5HzD8pmukgU' },
    { n: 18, t: ['반찬통은 돌려줘야지', 'Bring Back the Banchan Containers', 'おかずの容器は返さなくちゃ', '小菜盒得还回去'], g: ['힙합 RnB 발라드', 'Hip-hop R&B', 'ヒップホップR&B', '嘻哈R&B'], v: 'px3JzwlOMDo' },
    { n: 17, t: ['십이월의 마지막 금요일', 'The Last Friday of December', '十二月の最後の金曜日', '十二月的最后一个星期五'], g: ['연말 시티팝', 'City Pop', 'シティポップ', '城市流行'], v: 'ca-hoXVE0Pk' },
    { n: 16, t: ['한 바퀴만 돌고 올게', 'One More Lap', 'もう一回りだけしてくるね', '再绕一圈就回来'], g: ['강아지 겨울 산책 RnB', 'Winter Walk R&B', '冬の散歩R&B', '冬日散步R&B'], v: 'lQ8UVa3TIKo' },
    { n: 15, t: ['토요일 열한 시', 'Saturday at Eleven', '土曜日の十一時', '星期六十一点'], g: ['주말 홈카페 시티팝', 'City Pop', 'シティポップ', '城市流行'], v: 'QwR3nrZ8mAA' },
    { n: 14, t: ['빨래는 다 돌았어', 'The Wash Is Done', '洗濯はもう回り終わった', '衣服洗完了'], g: ['새벽 코인세탁소 RnB', 'Late-night R&B', '深夜R&B', '深夜R&B'], v: 'bV2-zOeRUf0' },
    { n: 13, t: ['전구 하나가 안 들어와', "One Bulb Won't Light", '電球がひとつ点かない', '有一个灯泡不亮'], g: ['겨울 스트리트 시티팝', 'City Pop', 'シティポップ', '城市流行'], v: '-GpHLM9Wl20' },
    { n: 12, t: ['축의금은 십만 원', 'A Hundred Thousand Won', 'ご祝儀は十万ウォン', '礼金十万韩元'], g: ['힙합 RnB 발라드', 'Hip-hop R&B', 'ヒップホップR&B', '嘻哈R&B'], v: 'InmDOdGGHcA' },
    { n: 11, t: ['붕어빵은 꼬리부터', 'Bungeoppang: Tail First', 'たい焼きはしっぽから', '鲷鱼烧从尾巴吃起'], g: ['겨울 스트리트 시티팝', 'City Pop', 'シティポップ', '城市流行'], v: 'gu4yIftAS6w' },
    { n: 10, t: ['검진 결과는 다음 주', 'Results Next Week', '検査結果は来週', '体检结果下周出'], g: ['감성 소울 RnB', 'Soul R&B', 'ソウルR&B', '灵魂R&B'], v: 'gBGi902Jbw8' },
    { n: 9, t: ['네고는 안 돼요', 'No Haggling', '値引きはダメよ', '不讲价哦'], g: ['어쿠스틱 세미트롯', 'Semi-trot', 'セミトロット', '半演歌'], v: '4ATZxW51Q7U' },
    { n: 8, t: ['내일부터', 'From Tomorrow', '明日から', '从明天起'], g: ['K팝 댄스', 'K-Pop Dance', 'K-POPダンス', 'K-POP舞曲'], v: 'kUoY6bwA3oc' },
    { n: 7, t: ['이사 가는 날', 'Moving Day', '引っ越しの日', '搬家的那天'], g: ['감성 소울 RnB', 'Soul R&B', 'ソウルR&B', '灵魂R&B'], v: '7NAhJu1hItU' },
    { n: 6, t: ['아무렇지 않은 척', "Acting Like It's Fine", '平気なふり', '装作无所谓'], g: ['힙합 RnB 소울', 'Hip-hop R&B', 'ヒップホップR&B', '嘻哈R&B'], v: '8GVv0EEfEHw' },
    { n: 5, t: ['첫눈 오는 크리스마스', 'First Snow Christmas', '初雪のクリスマス', '初雪圣诞'], g: ['크리스마스 캐롤', 'Christmas Carol', 'クリスマスキャロル', '圣诞颂歌'], v: 'Xm2iycQsMDo' },
    { n: 4, t: ['그 계절이 다시 오면', 'When That Season Comes Again', 'あの季節がまた来たら', '那个季节再来时'], g: ['감성 발라드', 'Piano Ballad', 'ピアノバラード', '钢琴抒情曲'], v: 'Hgl6pUcZqq8' },
    { n: 3, t: ['북악스카이웨이', 'Night Drive: Bukak Skyway', '北岳スカイウェイ', '北岳天空之路'], g: ['나이트 드라이브 시티팝', 'City Pop', 'シティポップ', '城市流行'], v: '2fmj2WmQy60' },
    { n: 2, t: ['비 오는 성수동', 'Rainy Seongsu-dong', '雨の聖水洞', '下雨的圣水洞'], g: ['새벽 RnB 발라드', 'R&B Ballad', 'R&Bバラード', 'R&B抒情曲'], v: 'ptbodJqf2sk' },
    { n: 1, t: ['한강의 밤바람', 'Hangang Night Breeze', '漢江の夜風', '汉江的夜风'], g: ['서울 시티팝 발라드', 'City Pop Ballad', 'シティポップバラード', '城市流行抒情曲'], v: 'PG2WsXq30ho' }
  ];
  var LI = { ko: 0, en: 1, ja: 2, zh: 3 }[L];

  /* ---------- 경로: 이 스크립트 위치에서 사이트 루트를 계산 ---------- */
  var sh = document.currentScript;
  var src = (sh && sh.src) || '';
  var root = src ? src.replace(/assets\/js\/sea-player\.js.*$/, '') : '/';
  var langDir = { ko: '', en: 'en/', zh: 'zh/', ja: 'ja/' }[L];
  var urlArtist = root + langDir + 'sea.html';
  var urlHub = root + langDir + 'sea/';

  /* ---------- 상태 ---------- */
  var store = {
    get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  };
  var idx = 0;
  var savedN = parseInt(store.get('seaPlayerTrack') || '31', 10);
  for (var i = 0; i < SONGS.length; i++) if (SONGS[i].n === savedN) idx = i;
  var min = store.get('seaPlayerMin');
  var minimised = min === '1' ? true : min === '0' ? false : window.innerWidth <= 720;

  /* 닫힘 상태는 이 탭(세션) 동안만 유지 — 페이지를 옮겨도 다시 덮지 않습니다 */
  var sstore = {
    get: function (k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } },
    set: function (k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} },
    del: function (k) { try { sessionStorage.removeItem(k); } catch (e) {} }
  };
  var closed = sstore.get('seaPlayerClosed') === '1';

  /* ---------- DOM ---------- */
  var el = document.createElement('section');
  el.className = 'sp';
  el.setAttribute('aria-label', 'SEA');
  el.innerHTML =
    '<div class="sp__row">' +
      '<button class="sp__pp" type="button" aria-label="' + D.play + '">' +
        '<svg class="sp__i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"></path></svg>' +
        '<svg class="sp__i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5h3v14H8zM13 5h3v14h-3z"></path></svg>' +
      '</button>' +
      '<button class="sp__tx" type="button" title="' + D.open + '">' +
        '<b class="sp__t"></b><i class="sp__g"></i>' +
      '</button>' +
      '<div class="sp__nav">' +
        '<button class="sp__b sp__prev" type="button" aria-label="' + D.prev + '">' +
          '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6v12l-8-6zM7 5v14"></path></svg></button>' +
        '<button class="sp__b sp__next" type="button" aria-label="' + D.next + '">' +
          '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6v12l8-6zM17 5v14"></path></svg></button>' +
      '</div>' +
      '<a class="sp__all" href="' + urlHub + '">' + D.all + '</a>' +
      '<button class="sp__min" type="button" aria-label="' + D.min + '">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"></path></svg></button>' +
      '<button class="sp__x" type="button" aria-label="' + D.close + '" title="' + D.close + '">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 6.5l11 11M17.5 6.5l-11 11"></path></svg></button>' +
    '</div>' +
    '<div class="sp__bar" aria-hidden="true"><i></i></div>' +
    '<div class="sp__vid" id="spVid"></div>';
  document.body.appendChild(el);

  var $t = el.querySelector('.sp__t');
  var $g = el.querySelector('.sp__g');
  var $pp = el.querySelector('.sp__pp');
  var $min = el.querySelector('.sp__min');
  var $x = el.querySelector('.sp__x');
  var $bar = el.querySelector('.sp__bar i');
  var holder = el.querySelector('.sp__vid');
  var playing = false;

  function cur() { return SONGS[idx]; }

  function paint() {
    var s = cur();
    $t.textContent = s.t[LI];
    $g.textContent = s.g[LI];
    el.classList.toggle('is-min', minimised);
    $min.setAttribute('aria-label', minimised ? D.max : D.min);
    el.classList.toggle('is-playing', playing);
    $pp.setAttribute('aria-label', playing ? D.pause : D.play);
  }

  function setIdx(v, autoplay) {
    idx = (v + SONGS.length) % SONGS.length;
    store.set('seaPlayerTrack', String(cur().n));
    paint();
    if (autoplay) start();
    else if (player) stopPlayer();
  }

  /* ---------- YouTube ---------- */
  var player = null, apiPending = false, apiQueue = [], fallbackFrame = null, tickTimer = null;

  function loadAPI(cb) {
    if (window.YT && window.YT.Player) return cb(true);
    apiQueue.push(cb);
    if (apiPending) return;
    apiPending = true;
    var s = document.createElement('script');
    s.src = 'https://www.youtube.com/iframe_api';
    s.onerror = function () {
      apiPending = false;
      var q = apiQueue; apiQueue = [];
      for (var i = 0; i < q.length; i++) q[i](false);
    };
    document.head.appendChild(s);
    window.onYouTubeIframeAPIReady = function () {
      apiPending = false;
      var q = apiQueue; apiQueue = [];
      for (var i = 0; i < q.length; i++) q[i](true);
    };
  }

  function markPlaying(on) {
    playing = on;
    paint();
    if (!on) { $bar.style.width = '0%'; if (tickTimer) { clearInterval(tickTimer); tickTimer = null; } }
    else tick();
  }

  function tick() {
    if (tickTimer) clearInterval(tickTimer);
    tickTimer = setInterval(function () {
      if (!player || !player.getDuration) return;
      var d = player.getDuration(), t = player.getCurrentTime();
      if (d) $bar.style.width = Math.min(100, (t / d) * 100).toFixed(1) + '%';
    }, 700);
  }

  function start() {
    if (closed) openBar();
    var s = cur();
    loadAPI(function (ok) {
      if (!ok) { fallback(s.v); return; }
      if (!player) {
        holder.innerHTML = '<div id="spVidIn"></div>';
        player = new window.YT.Player('spVidIn', {
          width: 320, height: 180, videoId: s.v,
          playerVars: { autoplay: 1, controls: 0, playsinline: 1, rel: 0, modestbranding: 1, origin: location.origin },
          events: {
            onReady: function (e) { e.target.playVideo(); },
            onStateChange: function (e) {
              if (e.data === 1) markPlaying(true);
              else if (e.data === 2 || e.data === 0) markPlaying(false);
              if (e.data === 0) setIdx(idx + 1, true);   /* 다음 곡으로 (이전 번호 = 다음 트랙) */
            }
          }
        });
      } else {
        try { player.loadVideoById(s.v); player.playVideo(); } catch (e) { fallback(s.v); }
      }
    });
  }

  /* 유튜브 API 차단 환경 — 평범한 iframe 으로 대신 재생 */
  function fallback(id) {
    if (fallbackFrame) fallbackFrame.parentNode.removeChild(fallbackFrame);
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube.com/embed/' + encodeURIComponent(id) + '?autoplay=1&controls=0&playsinline=1&rel=0';
    f.width = '320'; f.height = '180';
    f.setAttribute('allow', 'autoplay; encrypted-media');
    f.setAttribute('frameborder', '0');
    f.className = 'sp__frame';
    holder.innerHTML = '';
    holder.appendChild(f);
    fallbackFrame = f;
    markPlaying(true);
  }

  function stopPlayer() {
    if (player) { try { player.pauseVideo(); } catch (e) {} }
    if (fallbackFrame) {
      try {
        fallbackFrame.contentWindow.postMessage(JSON.stringify({ event: 'command', func: 'pauseVideo', args: [] }), '*');
      } catch (e) {}
    }
    markPlaying(false);
  }

  /* 소리를 완전히 끊습니다 — 유튜브 재생기까지 없애므로 뒤에서 계속 흐르지 않습니다 */
  function hardStop() {
    stopPlayer();
    if (player) { try { player.destroy(); } catch (e) {} player = null; }
    if (fallbackFrame) {
      try { fallbackFrame.parentNode.removeChild(fallbackFrame); } catch (e) {}
      fallbackFrame = null;
    }
    holder.innerHTML = '';
    if (tickTimer) { clearInterval(tickTimer); tickTimer = null; }
    playing = false;
  }

  function openBar() {
    closed = false;
    sstore.del('seaPlayerClosed');
    el.classList.remove('is-off');
    el.removeAttribute('aria-hidden');
  }

  function closeBar() {
    hardStop();
    closed = true;
    sstore.set('seaPlayerClosed', '1');
    el.classList.add('is-off');
    el.setAttribute('aria-hidden', 'true');
    paint();
  }

  /* ---------- 버튼 ---------- */
  $pp.addEventListener('click', function () {
    if (playing) { stopPlayer(); return; }
    if (player) { try { player.playVideo(); } catch (e) {} markPlaying(true); return; }
    if (fallbackFrame) {
      try {
        fallbackFrame.contentWindow.postMessage(JSON.stringify({ event: 'command', func: 'playVideo', args: [] }), '*');
      } catch (e) {}
      markPlaying(true);
      return;
    }
    start();
  });
  el.querySelector('.sp__prev').addEventListener('click', function () { setIdx(idx - 1, playing); });
  el.querySelector('.sp__next').addEventListener('click', function () { setIdx(idx + 1, playing); });
  el.querySelector('.sp__tx').addEventListener('click', function () { location.href = urlArtist; });
  $min.addEventListener('click', function () {
    minimised = !minimised;
    store.set('seaPlayerMin', minimised ? '1' : '0');
    paint();
  });
  $x.addEventListener('click', closeBar);

  /* 화면을 떠나면 소리를 멈춥니다 */
  document.addEventListener('visibilitychange', function () {
    if (document.hidden && playing) stopPlayer();
  });

  paint();
  if (closed) { el.classList.add('is-off'); el.setAttribute('aria-hidden', 'true'); }

  window.SeaPlayer = {
    pause: stopPlayer,
    play: start,
    close: closeBar,
    open: openBar,
    isPlaying: function () { return playing; }
  };
})();
