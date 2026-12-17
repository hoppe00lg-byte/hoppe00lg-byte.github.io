/* =========================================================
   INSIGHT BRIEF — 플로팅 '무료 리포트 구독' 버튼 (4개국어)
   · 우측 하단 알약(pill) 버튼(메일 아이콘 + '무료 리포트 구독' 라벨)
     → 각 언어의 pro.html(이메일 무료 리포트 구독 페이지)로 바로 이동합니다.
       ko: pro.html · en: en/pro.html · zh: zh/pro.html · ja: ja/pro.html
   · 기존 플로팅 공유 바(share-float.js) · 맨 위로(.to-top) · SEA 플레이어(.sp)와
     겹치지 않도록 위치는 assets/css/chat.css 가 잡고, 이 스크립트는
     body.ib-has-chat 클래스만 답니다.
   · 라벨은 <html lang> 에 맞춰 한국어/영어/중국어/일본어로 표시합니다.
   ========================================================= */
(function () {
  'use strict';
  if (/store-bot-chat/.test(location.pathname)) return;

  var html = document.documentElement;
  var raw = (html.getAttribute('lang') || 'ko').toLowerCase();
  var L = /^en/.test(raw) ? 'en' : /^zh/.test(raw) ? 'zh' : /^ja/.test(raw) ? 'ja' : 'ko';

  var T = {
    ko: { pill: '무료 리포트 구독', label: '무료 리포트 구독 페이지로 이동' },
    en: { pill: 'Free Report', label: 'Go to the free report subscription page' },
    zh: { pill: '免费订阅报告', label: '前往免费报告订阅页面' },
    ja: { pill: '無料レポート購読', label: '無料レポート購読ページへ移動' }
  }[L];

  /* 이 스크립트의 src 로 사이트 루트까지의 상대 경로(prefix)를 구합니다.
     /en/a/x.html → '../../'  ·  /en/x.html → '../'  ·  /x.html → ''  ·  404.html → '/' */
  function rootPrefix() {
    var s = document.currentScript;
    if (!s) {
      var all = document.querySelectorAll('script[src*="chat-float.js"]');
      s = all[all.length - 1];
    }
    var src = s && s.getAttribute('src');
    if (src && /assets\/js\/chat-float\.js/.test(src)) {
      return src.replace(/assets\/js\/chat-float\.js.*$/, '');
    }
    return '';
  }

  function proHref() {
    /* 이미 구독 페이지에 있으면 상단 대신 이메일 신청 폼(#pro-email)으로 이동 */
    if (/(^|\/)(?:en\/|zh\/|ja\/)?pro\.html$/.test(location.pathname)) return '#pro-email';
    return rootPrefix() + (L === 'ko' ? 'pro.html' : L + '/pro.html');
  }

  var ICON_MAIL =
    '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">' +
    '<rect x="3" y="5" width="18" height="14" rx="2"/>' +
    '<path d="m3.5 7.2 8.5 6 8.5-6"/>' +
    '</svg>';

  function build() {
    if (document.getElementById('ib-cf')) return;
    document.body.classList.add('ib-has-chat');

    var wrap = document.createElement('div');
    wrap.className = 'ib-cf';
    wrap.id = 'ib-cf';
    wrap.innerHTML =
      '<a class="ib-cf-launch" id="ib-cf-launch" href="' + proHref() + '" aria-label="' + T.label + '" title="' + T.pill + '">' +
        ICON_MAIL +
        '<span class="ib-cf-launch-txt">' + T.pill + '</span>' +
      '</a>';

    document.body.appendChild(wrap);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', build);
  else build();
})();
