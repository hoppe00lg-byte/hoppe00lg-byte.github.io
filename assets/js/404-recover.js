/* =========================================================
   INSIGHT BRIEF — 404 구제 리다이렉트 (assets/js/404-recover.js)

   주소가 조금 어긋난 경우에 실제 페이지를 찾아 보냅니다.
     · 확장자 오타           /resell.htm            → /resell.html
     · 끝에 붙은 한글·중문·일문  /market.html시장       → /market.html
     · 확장자 없는 기사 주소     /a/{id}               → /a/{id}.html
     · 기사 id 오타·구주소      /a/{id-typo}.html      → 가장 비슷한 기사
     · 언어 표기 주소         /jp/… · /cn/…         → /ja/… · /zh/…
     · 추적 토큰·중복 경로    /en/ad.html/1/010601a2… → /en/ad.html · /1/010601a2… → /
                          /zh/zh/sea.html        → /zh/sea.html · /en/a/industry-a/… → /en/a/…
   정말 없는 주소는 그대로 404 안내 화면을 보여 줍니다(리다이렉트하지 않음).

   2026-12-02 GA4 유입 404 정리 — 삭제된 기사 6편(4개국어)·오탈자 주소는
   아래 REDIRECTS 표에서 실제 정상 페이지로 바로 보냅니다(표에 있으면 즉시 이동).
   ========================================================= */
(function () {
  'use strict';
  var path = location.pathname || '/';
  var search = location.search || '';
  var hash = location.hash || '';

  /* 같은 주소로 되돌리면 404 페이지가 다시 열려 리다이렉트가 끝없이 반복됩니다.
     대상이 지금 주소(pathname)와 같으면 아무것도 하지 않습니다. */
  function samePath(url) {
    if (!url) return true;
    if (url === path) return true;
    try { return decodeURIComponent(url) === decodeURIComponent(path); } catch (e) { return false; }
  }

  function go(url) {
    if (samePath(url)) return;
    location.replace(url + search + hash);
  }

  /* 2026-12-20 · 2026-12-23 GA4 404 정리 — 공유·인용 과정에서 주소 끝에 붙은 문자 제거.
     .html) · .html/ · .html. · .html)、 · .html%29 처럼 끝나면 GA4가 404로 세기 전에
     즉시 정상 주소로 보냅니다. %29 처럼 퍼센트 인코딩된 ) 는 decodeURIComponent 로 먼저 풀고,
     꼬리 구두점( ) · ] · } · , · ; · ' · " · ” · ’ · 、 · 。 · ） )과 / 를 모두 떼어 냅니다.
     주소 중간 공백(/en/a/scfi-e europe-…)은 하이픈으로 바꿉니다. */
  var decodedEarly = path;
  try { decodedEarly = decodeURIComponent(path); } catch (e) { decodedEarly = path; }
  var trimmedEarly = decodedEarly.replace(/[)\]}.,;:'"”’、。）\/]+$/i, '');
  var cleaned = (trimmedEarly || decodedEarly)
    .replace(/%20/g, '-')
    .replace(/ /g, '-');
  if (cleaned !== decodedEarly && /\.html$/i.test(cleaned)) {
    go(cleaned);
    return;
  }

  /* 정확히 일치하는 404 주소 → 정상 페이지 (2026-12-02)
     · 11-30 삭제한 오류 기사 6편: 같은 주제의 정상 기사나 해당 카테고리로
     · 경로가 바뀐 페이지(주간 리셀 리포트 → resell.html PDF 전용)
     · 오탈자 주소(.htm · 주소 뒤에 붙은 한글)
     주소에 붙은 ?쿼리·#해시는 옮기지 않습니다(대상 주소의 쿼리를 그대로 씁니다). */
  var REDIRECTS = {
    /* 삭제된 기사 — 스위스 무기 수출 (2026-11-30) */
    '/a/switzerland-army-export-reform-2026-20261130.html': '/index.html?cat=world',
    '/en/a/switzerland-army-export-reform-2026-20261130.html': '/en/index.html?cat=world',
    '/zh/a/switzerland-army-export-reform-2026-20261130.html': '/zh/index.html?cat=world',
    '/ja/a/switzerland-army-export-reform-2026-20261130.html': '/ja/index.html?cat=world',
    /* 삭제된 기사 — 연준 준비금 설문 (2026-11-30) → 같은 주제 정상 기사 */
    '/a/reserve-balance-survey-2026-nov-30-20261130.html': '/a/fed-reserve-officer-survey-analysis-2026-20261129.html',
    '/en/a/reserve-balance-survey-2026-nov-30-20261130.html': '/en/a/fed-reserve-officer-survey-analysis-2026-20261129.html',
    '/zh/a/reserve-balance-survey-2026-nov-30-20261130.html': '/zh/a/fed-reserve-officer-survey-analysis-2026-20261129.html',
    '/ja/a/reserve-balance-survey-2026-nov-30-20261130.html': '/ja/a/fed-reserve-officer-survey-analysis-2026-20261129.html',
    /* 삭제된 기사 — 중국 관세·수입 원가 (2026-11-30) → 같은 주제 정상 기사 */
    '/a/tariff-cost-calculation-nov-2026-20261130.html': '/a/trump-tariff-overcapacity-analysis-20261128.html',
    '/en/a/tariff-cost-calculation-nov-2026-20261130.html': '/en/a/trump-tariff-overcapacity-analysis-20261128.html',
    '/zh/a/tariff-cost-calculation-nov-2026-20261130.html': '/zh/a/trump-tariff-overcapacity-analysis-20261128.html',
    '/ja/a/tariff-cost-calculation-nov-2026-20261130.html': '/ja/a/trump-tariff-overcapacity-analysis-20261128.html',
    /* 삭제된 기사 — AI 암호 해독 (2026-11-30) */
    '/a/ai-bombshell-revelations-2026-11-30-20261130.html': '/index.html?cat=ai',
    '/en/a/ai-bombshell-revelations-2026-11-30-20261130.html': '/en/index.html?cat=ai',
    '/zh/a/ai-bombshell-revelations-2026-11-30-20261130.html': '/zh/index.html?cat=ai',
    '/ja/a/ai-bombshell-revelations-2026-11-30-20261130.html': '/ja/index.html?cat=ai',
    /* 삭제된 기사 — NHS 기록 공유 (2026-11-30) */
    '/a/nhs-record-share-patient-cost-nov-2026-20261130.html': '/index.html?cat=health',
    '/en/a/nhs-record-share-patient-cost-nov-2026-20261130.html': '/en/index.html?cat=health',
    '/zh/a/nhs-record-share-patient-cost-nov-2026-20261130.html': '/zh/index.html?cat=health',
    '/ja/a/nhs-record-share-patient-cost-nov-2026-20261130.html': '/ja/index.html?cat=health',
    /* 삭제된 기사 — 미국 전력 손실 (2026-11-30) */
    '/a/energy-loss-60pct-us-2025-analysis-20261130.html': '/index.html?cat=energy',
    '/en/a/energy-loss-60pct-us-2025-analysis-20261130.html': '/en/index.html?cat=energy',
    '/zh/a/energy-loss-60pct-us-2025-analysis-20261130.html': '/zh/index.html?cat=energy',
    '/ja/a/energy-loss-60pct-us-2025-analysis-20261130.html': '/ja/index.html?cat=energy',
    /* 주간 리셀 리포트 → 지금은 resell.html PDF 전용 페이지 */
    '/a/weekly-resell-report-2026-11-30.html': '/resell.html',
    '/a/weekly-resell-report-2026-11-30': '/resell.html',
    '/en/a/weekly-resell-report-2026-11-30.html': '/en/resell.html',
    '/zh/a/weekly-resell-report-2026-11-30.html': '/zh/resell.html',
    '/ja/a/weekly-resell-report-2026-11-30.html': '/ja/resell.html',
    /* 확장자 오탈자 */
    '/resell.htm': '/resell.html',
    '/en/resell.htm': '/en/resell.html',
    '/zh/resell.htm': '/zh/resell.html',
    '/ja/resell.htm': '/ja/resell.html',
    /* 주소 뒤에 한글이 붙은 경우(메일·메신저 자동 링크) */
    '/market.html시장': '/market.html',
    '/style.html시장': '/style.html',
    /* 중국어판에 없는 금 시세 주소 → 원자재 시황판 */
    '/zh/gold.html': '/zh/market.html',
    /* 2026-12-13~19 GA4 404 — 짧게 줄인 기사 주소·없는 언어 경로 */
    '/a/micron-20261217.html': '/a/micron-61-5b-86-25-8-5b-december-17-20261217.html',
    '/en/a/micron-61-5b-86-25-8b-december-17-20261217.html': '/en/a/micron-61-5b-86-25-8-5b-december-17-20261217.html',
    '/a/cloudflare-86-79-23-7-20261217.html': '/a/cloudflare-single-tenant-cpu-86b-20261217.html',
    '/a/vietnam-pet-antidumping-china-300kt-20261219.html': '/a/vietnam-pet-ad26-china-304226-20261219.html',
    '/a/vietnam-china-pet-antidumping-recycled-20261219.html': '/a/vietnam-pet-ad26-china-304226-20261219.html',
    '/a/hbm4-2026-20261217.html': '/index.html?cat=ai',
    '/a/hbm4-20261217.html': '/index.html?cat=ai',
    '/ja/a/hbm4-2026-20261217.html': '/ja/index.html?cat=ai',
    '/a/meta-muse-image-20261217.html': '/index.html?cat=ai',
    '/a/google-ai-20261217.html': '/index.html?cat=ai',
    '/a/openai-nonprofit-260b-20261217.html': '/index.html?cat=ai',
    '/a/china-2026-20261217.html': '/index.html?cat=world',
    '/a/iea-20261217.html': '/index.html?cat=energy',
    '/a/samsung-20261217.html': '/index.html?cat=economy',
    '/a/spacex-20261217.html': '/index.html?cat=world',
    '/kceleb-site': '/',
    '/zh/margin-jp.html': '/zh/margin-kr.html',
    /* 2026-12-23 GA4 7일 404 — SNS·메신저에서 [제목](URL) 원문이 복사되며 끝에 붙은
       ) · / · )、 이 붙은 주소 14개 (꼬리를 떼면 실재하는 정상 기사) */
    '/en/a/scfi-3812-ccfi-1889-us-turn-20261218.html)': '/en/a/scfi-3812-ccfi-1889-us-turn-20261218.html',
    '/en/a/scfi-3812-ccfi-1889-us-turn-20261218.html)、': '/en/a/scfi-3812-ccfi-1889-us-turn-20261218.html',
    '/en/a/industry-daily-12-20261219.html)': '/en/a/industry-daily-12-20261219.html',
    '/en/a/industry-daily-12-20261219.html/': '/en/a/industry-daily-12-20261219.html',
    '/en/a/meta-muse-korea-launch-invite-20261210.html)': '/en/a/meta-muse-korea-launch-invite-20261210.html',
    '/en/a/vietnam-pet-ad26-china-304226-20261219.html)': '/en/a/vietnam-pet-ad26-china-304226-20261219.html',
    '/ja/a/hbm-8hi-stack-supply-math-20261217.html)': '/ja/a/hbm-8hi-stack-supply-math-20261217.html',
    '/en/a/anthropic-pretraining-block-8th-6weeks-14days-20261219.html)': '/en/a/anthropic-pretraining-block-8th-6weeks-14days-20261219.html',
    '/en/a/copper-tc-2027-no-benchmark-20261215.html)': '/en/a/copper-tc-2027-no-benchmark-20261215.html',
    '/en/a/cpa-junior-293-370-4570-20261219.html)': '/en/a/cpa-junior-293-370-4570-20261219.html',
    '/en/a/ieepa-refunds-166-130-94-70000-20261212.html)': '/en/a/ieepa-refunds-166-130-94-70000-20261212.html',
    '/en/a/land-permit-zone-6m-97weeks-20261218.html)': '/en/a/land-permit-zone-6m-97weeks-20261218.html',
    '/en/a/lutnick-chip-kill-switch-127000-2810-20261219.html/': '/en/a/lutnick-chip-kill-switch-127000-2810-20261219.html',
    '/ja/a/scfi-3812-ccfi-1889-us-turn-20261218.html)': '/ja/a/scfi-3812-ccfi-1889-us-turn-20261218.html',
    /* 2026-12-23 기타 404 — 축약한 기사 주소, 언어판에 없는 advertise */
    '/a/chip-killswitch-127k-38-2810-20261219.html': '/a/lutnick-chip-kill-switch-127000-2810-20261219.html',
    '/zh/advertise.html': '/zh/ad.html',
    '/en/advertise.html': '/en/ad.html',
    '/ja/advertise.html': '/ja/ad.html'
  };

  function goExact(url) {
    if (samePath(url)) return;
    try {
      if (window.gtag) gtag('event', '404_recover', { from_path: path, to_path: url, mode: 'map' });
    } catch (e) { /* 측정 실패는 무시 */ }
    location.replace(url);
  }

  /* 2026-12-28 GA4 404 정리 — 추적 토큰·중복 경로가 붙은 주소를 되돌립니다.
     대상이 지금 pathname 과 같으면 이동하지 않아 무한 리다이렉트를 막습니다. */
  function goRule(url, mode) {
    if (samePath(url)) return false;
    try {
      if (window.gtag) gtag('event', '404_recover', { from_path: path, to_path: url, mode: mode || 'rule' });
    } catch (e) { /* 측정 실패는 무시 */ }
    location.replace(url);
    return true;
  }

  var decodedPath = path;
  try { decodedPath = decodeURIComponent(path); } catch (e) { decodedPath = path; }
  var mapped = REDIRECTS[decodedPath] || REDIRECTS[path];
  if (mapped) {
    goExact(mapped);
    return;
  }

  /* 2026-12-28 GA4 404 정리 — 12/27 404 17뷰 중 12뷰가 메일 추적 토큰이 붙은 두 주소에서 나왔습니다.
     (1) /en/ad.html/1/010601a2…  → /en/ad.html   (광고 문의 페이지 뒤에 추적 경로가 붙은 형태,
         /ad.html/… · /zh/ad.html/… · /ja/ad.html/… 도 같은 규칙으로 보냅니다) */
  var adTail = /^(\/(?:en|zh|ja))?\/ad\.html\/.+$/i.exec(decodedPath);
  if (adTail && goRule((adTail[1] || '').toLowerCase() + '/ad.html', 'ad_tail')) return;

  /* (2) /1/010601a2…  — 메일 추적 토큰이 루트 경로로 들어온 주소 → / */
  if (/^\/1\/010601a2/i.test(decodedPath) && goRule('/', 'mail_token')) return;

  /* (3) /zh/zh/sea.html  — 같은 언어 폴더가 두 번 붙은 주소 → /zh/sea.html */
  var dupLang = /^\/(en|zh|ja)\/\1\/(.+)$/i.exec(decodedPath);
  if (dupLang && goRule('/' + dupLang[1].toLowerCase() + '/' + dupLang[2], 'dup_lang')) return;

  /* (4) /en/a/industry-a/{id}.html  — 기사 폴더 경로가 한 번 더 붙은 주소 → /en/a/{id}.html
         (ko · zh · ja 의 /a/industry-a/… 도 같습니다) */
  var indA = /^\/((?:en|zh|ja)\/)?a\/industry-a\/(.+)$/i.exec(decodedPath);
  if (indA && goRule('/' + (indA[1] || '').toLowerCase() + 'a/' + indA[2], 'industry_a')) return;

  /* 2026-11-29 언어 전환기 표기를 JA→JP, ZH→CN 으로 바꿨습니다.
     폴더와 hreflang 은 ISO 코드(/ja/ · /zh/)를 그대로 두므로, 예전 표기로 들어오는
     주소(/jp/… · /cn/…)는 실제 폴더로 보내 줍니다. */
  var alias = /^\/(jp|cn)(?=\/|$)/.exec(path);
  if (alias) {
    var rest = path.replace(/^\/(jp|cn)\/?/, '');
    go('/' + (alias[1] === 'jp' ? 'ja' : 'zh') + '/' + rest);
    return;
  }

  function candidateUrls() {
    var out = [];
    function add(u) { if (u && u.charAt(0) === '/' && out.indexOf(u) === -1 && u !== path) out.push(u); }
    /* 주소창의 한글은 퍼센트 인코딩(%EC%8B%9C…)이라 먼저 풀어서 봅니다. */
    var decoded = path;
    try { decoded = decodeURIComponent(path); } catch (e) { decoded = path; }
    var ascii = (decoded.match(/^[\x21-\x7E]+/) || [''])[0];
    var bases = [];
    /* '/market.html시장' 처럼 URL 뒤에 다른 문자권 글자가 붙은 주소는 앞의 ASCII 부분을 먼저 봅니다. */
    if (ascii && ascii.length > 1 && ascii !== decoded) bases.push(ascii);
    bases.push(decoded);
    if (decoded !== path) bases.push(path);
    bases.forEach(function (p) {
      var noSlash = p.replace(/\/+$/, '');
      add(noSlash);
      if (/\.htm$/i.test(p)) add(p.replace(/\.htm$/i, '.html'));
      if (/\/index\.html?$/i.test(p)) add(p.replace(/\/index\.html?$/i, '/'));
      if (p.charAt(p.length - 1) === '/') add(p + 'index.html');
      if (!/\.[a-z0-9]{2,5}$/i.test(noSlash)) { add(noSlash + '.html'); add(noSlash + '/index.html'); }
      if (noSlash !== '') add(noSlash + '/');
    });
    return out;
  }

  function exists(url) {
    return fetch(url, { method: 'HEAD', cache: 'no-store' }).then(function (r) {
      return !!(r && r.ok);
    }).catch(function () { return false; });
  }

  function tryNext(list, i) {
    if (i >= list.length) return Promise.reject(new Error('none'));
    return exists(list[i]).then(function (ok) {
      if (ok) { go(list[i]); return new Promise(function () {}); }
      return tryNext(list, i + 1);
    });
  }

  /* 기사 id 오타·구주소 살리기 */
  function closestArticle() {
    var m = /^(\/(?:en|zh|ja))?\/a\/([^\/]+?)(?:\.html?)?$/.exec(path);
    var id = m ? decodeURIComponent(m[2]) : '';
    var lang = m && m[1] ? m[1] : '';
    if (!id && /\/article\.html$/.test(path)) {
      var q = new URLSearchParams(search);
      id = q.get('id') || q.get('slug') || '';
      var lm = /^\/(en|zh|ja)\//.exec(path);
      lang = lm ? '/' + lm[1] : '';
    }
    if (!id) return Promise.reject(new Error('none'));
    var dataUrl = lang ? lang + '/data/articles.json' : '/data/articles.json';
    return fetch(dataUrl, { cache: 'no-store' }).then(function (r) {
      return r.ok ? r.json() : [];
    }).then(function (list) {
      var norm = function (s) { return String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); };
      var want = norm(id);
      if (!want) throw new Error('none');
      var wantTokens = want.split(' ').filter(function (t) { return t.length > 2; });
      var best = null, bestScore = 0;
      (list || []).forEach(function (a) {
        if (!a || !a.id) return;
        var have = norm(a.id);
        if (have === want) { best = a.id; bestScore = 2; return; }
        var score = 0;
        if (have.indexOf(want) === 0 || want.indexOf(have) === 0) score += 1;
        var haveTokens = have.split(' ');
        var hit = 0;
        wantTokens.forEach(function (t) { if (haveTokens.indexOf(t) !== -1) hit += 1; });
        if (wantTokens.length) score += hit / wantTokens.length;
        if (score > bestScore) { bestScore = score; best = a.id; }
      });
      if (!best || bestScore < 1) throw new Error('none');
      go((lang || '') + '/a/' + encodeURIComponent(best) + '.html');
      return new Promise(function () {});
    });
  }

  var list = candidateUrls();
  (list.length ? tryNext(list, 0) : Promise.reject(new Error('none')))
    .catch(closestArticle)
    .catch(function () { /* 안내 화면 유지 */ });
})();
