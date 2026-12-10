/* =========================================================
   INSIGHT BRIEF — BRIEF STORE
   · 카드 필터·검색·정렬 (DOM만 조작, 서버 없음)
   · 상세 모달 / 결제 방법 모달 (자체 PG 4종은 준비 중으로 비활성)
   · 입점 신청 → Supabase RPC submit_store_listing
   · 승인된 입점 상품 → Supabase RPC list_store_listings
   ========================================================= */
(function () {
  'use strict';

  var CFG = window.__STORE__ || {};
  var PRODUCTS = CFG.products || [];
  var L = CFG.labels || {};
  var SB = CFG.supabase || {};
  var LANG = (document.documentElement.getAttribute('lang') || 'ko').slice(0, 2).toLowerCase();
  if (['ko', 'en', 'zh', 'ja'].indexOf(LANG) < 0) LANG = 'ko';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function pick(obj) { return (obj && (obj[LANG] || obj.ko)) || ''; }
  function won(n) { return Number(n || 0).toLocaleString(LANG === 'ko' ? 'ko-KR' : 'en-US') + (LANG === 'ko' ? '원' : ' KRW'); }
  function esc(s) { return String(s == null ? '' : s); }

  /* 상단 날짜 — store.js 를 쓰는 페이지는 app.js 를 부르지 않으므로 여기서 채웁니다. */
  (function fillDate() {
    var el = document.getElementById('today-date');
    if (!el) return;
    try {
      var loc = { ko: 'ko-KR', en: 'en-US', zh: 'zh-CN', ja: 'ja-JP' }[LANG] || 'en-US';
      el.textContent = new Intl.DateTimeFormat(loc, { year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' }).format(new Date());
    } catch (e) { /* 무시 */ }
  })();

  var byId = {};
  PRODUCTS.forEach(function (p) { byId[p.id] = p; });

  /* ---------------- 필터·검색·정렬 ---------------- */
  var grid = $('#store-grid');
  var cards = grid ? $$('.store-card', grid) : [];
  var state = { cat: 'all', q: '', sort: 'featured' };

  function applyFilter() {
    if (!grid) return;
    var q = state.q.trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {
      var cats = (card.getAttribute('data-cat') || '').split(' ');
      var okCat = state.cat === 'all' || cats.indexOf(state.cat) > -1;
      var hay = (card.getAttribute('data-search') || '').toLowerCase();
      var okQ = !q || hay.indexOf(q) > -1;
      var on = okCat && okQ;
      card.hidden = !on;
      if (on) shown++;
    });
    var empty = $('#store-empty');
    if (empty) empty.hidden = shown !== 0;
    var cnt = $('#store-count-num');
    if (cnt) cnt.textContent = String(shown);
    if (state.sort === 'price-asc' || state.sort === 'price-desc') {
      var dir = state.sort === 'price-asc' ? 1 : -1;
      cards.slice().sort(function (a, b) {
        return dir * (Number(a.getAttribute('data-price')) - Number(b.getAttribute('data-price')));
      }).forEach(function (c) { grid.appendChild(c); });
    }
    if (state.sort === 'featured') {
      cards.slice().sort(function (a, b) {
        return Number(a.getAttribute('data-order')) - Number(b.getAttribute('data-order'));
      }).forEach(function (c) { grid.appendChild(c); });
    }
  }

  $$('.store-filter').forEach(function (btn) {
    btn.addEventListener('click', function () {
      state.cat = btn.getAttribute('data-cat') || 'all';
      $$('.store-filter').forEach(function (b) { b.classList.toggle('is-on', b === btn); });
      applyFilter();
    });
  });

  var search = $('#store-search');
  if (search) {
    search.addEventListener('input', function () { state.q = search.value; applyFilter(); });
  }
  var sort = $('#store-sort');
  if (sort) sort.addEventListener('change', function () { state.sort = sort.value; applyFilter(); });

  /* ---------------- 모달 공통 ---------------- */
  function openModal(id) {
    var m = document.getElementById(id);
    if (!m) return;
    m.classList.add('is-open');
    m.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    var f = $('.sm-close', m);
    if (f) f.focus();
  }
  function closeModal(m) {
    m.classList.remove('is-open');
    m.setAttribute('aria-hidden', 'true');
    if (!$('.store-modal.is-open')) document.body.style.overflow = '';
  }
  $$('.store-modal').forEach(function (m) {
    $$('[data-close]', m).forEach(function (b) {
      b.addEventListener('click', function () { closeModal(m); });
    });
    m.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeModal(m);
    });
  });

  /* ---------------- 상세 모달 ---------------- */
  var detail = $('#store-detail');
  function renderDetail(p) {
    if (!detail || !p) return;
    $('#sd-badge').textContent = pick(p.badge);
    $('#sd-title').textContent = pick(p.title);
    $('#sd-lead').textContent = pick(p.lead);
    $('#sd-inc').textContent = pick(p.includes);
    var tb = $('#sd-tiers');
    tb.innerHTML = '';
    (p.packages || []).forEach(function (pk) {
      var tr = document.createElement('tr');
      var td1 = document.createElement('td');
      td1.textContent = (CFG.packageLabel[pk.type] || {})[LANG] || pk.type;
      var td2 = document.createElement('td');
      td2.textContent = LANG === 'ko' ? (pk.title || '') : '';
      var td3 = document.createElement('td');
      td3.className = 'price';
      td3.textContent = won(pk.price);
      tr.appendChild(td1);
      tr.appendChild(td2);
      tr.appendChild(td3);
      tb.appendChild(tr);
    });
    $('#sd-delivery').textContent = pick(p.delivery);
    var buy = $('#sd-buy');
    buy.href = 'https://kmong.com/gig/' + p.id;
    buy.setAttribute('data-id', p.id);
    var co = $('#sd-checkout');
    co.setAttribute('data-id', p.id);
    openModal('store-detail');
  }

  $$('[data-detail]').forEach(function (b) {
    b.addEventListener('click', function () { renderDetail(byId[b.getAttribute('data-detail')]); });
  });

  /* ---------------- 결제 방법 모달 ---------------- */
  var checkout = $('#store-checkout');
  function renderCheckout(id) {
    if (!checkout) return;
    var p = byId[id];
    var name = p ? pick(p.title) : '';
    $('#sc-product').textContent = name;
    var buy = $('#sc-buy');
    if (p) buy.href = 'https://kmong.com/gig/' + p.id;
    openModal('store-checkout');
  }
  $$('[data-checkout]').forEach(function (b) {
    b.addEventListener('click', function () { renderCheckout(b.getAttribute('data-checkout')); });
  });
  if (detail) {
    var sdco = $('#sd-checkout');
    if (sdco) sdco.addEventListener('click', function () {
      closeModal(detail);
      renderCheckout(sdco.getAttribute('data-id'));
    });
  }

  /* ---------------- 입점 신청 ---------------- */
  var form = $('#store-sell-form');
  var statusEl = $('#sf-status');
  function setStatus(msg, kind) {
    if (!statusEl) return;
    statusEl.textContent = msg || '';
    statusEl.className = 'sf-status' + (kind ? ' is-' + kind : '');
  }

  function postRPC(fn, body) {
    return fetch(SB.url + '/rest/v1/rpc/' + fn, {
      method: 'POST',
      headers: {
        'apikey': SB.key,
        'Authorization': 'Bearer ' + SB.key,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(body || {})
    }).then(function (res) {
      return res.text().then(function (t) {
        var data = null;
        try { data = t ? JSON.parse(t) : null; } catch (e) { data = null; }
        if (!res.ok) {
          var msg = (data && (data.message || data.error)) || ('HTTP ' + res.status);
          throw new Error(msg);
        }
        return data;
      });
    });
  }

  function postRow(table, body) {
    return fetch(SB.url + '/rest/v1/' + table, {
      method: 'POST',
      headers: {
        'apikey': SB.key,
        'Authorization': 'Bearer ' + SB.key,
        'Content-Type': 'application/json',
        'Prefer': 'return=minimal'
      },
      body: JSON.stringify(body || {})
    }).then(function (res) {
      if (res.ok) return true;
      return res.text().then(function (t) {
        var data = null;
        try { data = t ? JSON.parse(t) : null; } catch (e) { data = null; }
        throw new Error((data && (data.message || data.error)) || ('HTTP ' + res.status));
      });
    });
  }

  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements;
      var brand = (f.brand.value || '').trim();
      var product = (f.product_name.value || '').trim();
      var category = f.category.value;
      var price = parseInt(String(f.price.value || '0').replace(/[^0-9]/g, ''), 10) || 0;
      var summary = (f.summary.value || '').trim();
      var url = (f.pay_url.value || '').trim();
      var email = (f.email.value || '').trim();
      var agree = f.agree.checked;
      var kind = (f.kind && f.kind.value) || 'listing';

      if (brand.length < 2) return setStatus(L.errBrand, 'err');
      if (product.length < 2) return setStatus(L.errProduct, 'err');
      if (summary.length < 10) return setStatus(L.errSummary, 'err');
      if (kind === 'listing' && !/^https:\/\/[^\s]+$/i.test(url)) return setStatus(L.errUrl, 'err');
      if (kind === 'sponsor' && url && !/^https:\/\/[^\s]+$/i.test(url)) return setStatus(L.errUrl, 'err');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return setStatus(L.errEmail, 'err');
      if (!agree) return setStatus(L.errAgree, 'err');

      var btn = $('#sf-submit');
      btn.disabled = true;
      setStatus(L.sending);
      postRPC('submit_store_listing', {
        p_brand: brand,
        p_product: product,
        p_category: category,
        p_price: price,
        p_summary: summary,
        p_url: url,
        p_email: email,
        p_kind: kind
      }).then(function (data) {
        var row = Array.isArray(data) ? data[0] : data;
        var id = row && (row.listing_id || row.id);
        var short = id ? String(id).slice(0, 8).toUpperCase() : '';
        setStatus((L.ok || '').replace('{id}', short ? ' · ' + L.receipt + ' ' + short : ''), 'ok');
        form.reset();
      }).catch(function (err) {
        var code = String(err && err.message || '');
        var map = {
          invalid_brand: L.errBrand, invalid_product: L.errProduct,
          invalid_category: L.errCategory, invalid_price: L.errPrice,
          invalid_summary: L.errSummary, invalid_url: L.errUrl,
          invalid_email: L.errEmail, rate_limited: L.errRate
        };
        var msg = map[code] || (L.errFail + ' (' + code + ')');
        setStatus(msg, 'err');
      }).then(function () {
        btn.disabled = false;
      });
    });
  }

  /* ---------------- 자체 프로그램 주문서 ---------------- */
  var OWN = {
    elevator: {
      name: '승강기 교체주기 영업 키트', tag: '주문', delivery: '결제 후 1~3영업일',
      pkgs: [
        { id: 'STANDARD', label: '스탠다드', price: 190000 },
        { id: 'DELUXE', label: '디럭스', price: 290000 },
        { id: 'PREMIUM', label: '프리미엄', price: 490000 }
      ]
    },
    atomy: {
      name: '애터미 본사몰 납품 가격·마진 분석기', tag: '주문', delivery: '결제 후 1~3영업일',
      pkgs: [
        { id: 'STANDARD', label: '스탠다드', price: 90000 },
        { id: 'DELUXE', label: '디럭스', price: 150000 },
        { id: 'PREMIUM', label: '프리미엄', price: 250000 }
      ]
    },
    auto: {
      name: '인사이트 오토 스튜디오 v1.0', tag: '주문', delivery: '라피드 즉시 다운로드 / 설치 지원은 1~3영업일',
      pkgs: [
        { id: 'STANDARD', label: 'v1.0 기본', price: 99000 },
        { id: 'DELUXE', label: '설치 지원', price: 190000 },
        { id: 'PREMIUM', label: '풀세팅', price: 290000 }
      ]
    },
    quant: {
      name: '퀀트시그널 키트 v1.0', tag: '주문', delivery: '결제 후 1일 (ZIP 전달)',
      pkgs: [
        { id: 'STANDARD', label: '베이직', price: 19000 },
        { id: 'DELUXE', label: '스탠다드', price: 29000 },
        { id: 'PREMIUM', label: '프리미엄', price: 39000 }
      ]
    },
    pro: {
      name: '건물 영업 타깃 추출기 PRO', tag: '상담', delivery: '상담 후 안내',
      pkgs: [{ id: 'CONSULT', label: '출시·가격 상담', price: 0 }]
    },
    g2b: {
      name: '공고·지원금 매칭 봇', tag: '상담', delivery: '상담 후 안내',
      pkgs: [{ id: 'CONSULT', label: '출시·가격 상담', price: 0 }]
    }
  };

  var ownForm = $('#store-own-form');
  if (ownForm) {
    var ownProduct = $('#oo-product');
    var ownPackage = $('#oo-package');
    var ownStatus = $('#oo-status');
    var ownSumName = $('#oo-sum-name');
    var ownSumPrice = $('#oo-sum-price');
    var sentAt = 0;

    function won0(n) { return Number(n || 0).toLocaleString('ko-KR') + '원'; }
    function sset(msg, kind) {
      if (!ownStatus) return;
      ownStatus.textContent = msg || '';
      ownStatus.className = 'sf-status' + (kind ? ' is-' + kind : '');
    }
    function curPkg() {
      var p = OWN[ownProduct.value] || OWN.elevator;
      var id = ownPackage.value;
      for (var i = 0; i < p.pkgs.length; i++) if (p.pkgs[i].id === id) return p.pkgs[i];
      return p.pkgs[0];
    }
    function fillPackages(prefer) {
      var p = OWN[ownProduct.value] || OWN.elevator;
      ownPackage.innerHTML = '';
      p.pkgs.forEach(function (k) {
        var o = document.createElement('option');
        o.value = k.id;
        o.textContent = k.price ? k.label + ' · ' + won0(k.price) : k.label;
        ownPackage.appendChild(o);
      });
      var has = p.pkgs.some(function (k) { return k.id === prefer; });
      ownPackage.value = has ? prefer : p.pkgs[0].id;
      paint();
    }
    function paint() {
      var p = OWN[ownProduct.value] || OWN.elevator;
      var k = curPkg();
      if (ownSumName) ownSumName.textContent = p.name + ' · ' + k.label.replace(' (출시 예정가)', '');
      if (ownSumPrice) {
        ownSumPrice.textContent = k.price
          ? won0(k.price) + ' (VAT 포함) · ' + p.delivery
          : '가격 협의 · ' + p.delivery;
      }
    }
    ownProduct.addEventListener('change', function () { fillPackages(''); });
    ownPackage.addEventListener('change', paint);
    fillPackages('DELUXE');

    /* 카드의 '주문서 작성' / '샘플 요청' 버튼 */
    $$('[data-own-order]').forEach(function (b) {
      b.addEventListener('click', function () {
        var pid = b.getAttribute('data-own-order') || 'elevator';
        if (!OWN[pid]) return;
        ownProduct.value = pid;
        fillPackages(b.getAttribute('data-own-pkg') || '');
        sset('');
        ownForm.scrollIntoView({ behavior: 'smooth', block: 'start' });
        var nm = $('#oo-name');
        if (nm) setTimeout(function () { nm.focus({ preventScroll: true }); }, 380);
      });
    });
    $$('[data-own-sample]').forEach(function (b) {
      b.addEventListener('click', function () {
        var pid = b.getAttribute('data-own-sample') || 'elevator';
        if (!OWN[pid]) return;
        ownProduct.value = pid;
        fillPackages('STANDARD');
        var memo = $('#oo-memo');
        if (memo && !memo.value) memo.value = '샘플 요청 — 결제 전에 화면·엑셀 샘플을 먼저 보고 싶습니다.';
        sset('');
        ownForm.scrollIntoView({ behavior: 'smooth', block: 'start' });
        var nm = $('#oo-name');
        if (nm) setTimeout(function () { nm.focus({ preventScroll: true }); }, 380);
      });
    });

    ownForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = ownForm.elements;
      var name = (f.name.value || '').trim();
      var phone = (f.phone.value || '').trim();
      var email = (f.email.value || '').trim();
      var tax = f.tax ? f.tax.value : '불필요';
      var memo = (f.memo.value || '').trim().replace(/\s+/g, ' ');
      var agree = f.agree.checked;

      if (name.length < 2) return sset('이름(회사명)을 2자 이상 적어 주세요.', 'err');
      if (phone.length < 5) return sset('연락처나 카톡 ID를 적어 주세요.', 'err');
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return sset('이메일 형식을 확인해 주세요.', 'err');
      if (!agree) return sset('개인정보 수집·이용에 동의해 주세요.', 'err');
      if (sentAt && Date.now() - sentAt < 60000) return sset('방금 접수하셨습니다. 1분 뒤 다시 시도해 주세요.', 'err');

      var p = OWN[ownProduct.value] || OWN.elevator;
      var k = curPkg();
      var lines = [
        '[브리프 자체 프로그램 ' + p.tag + ']',
        '상품: ' + p.name + ' (' + ownProduct.value + ')',
        '패키지: ' + k.label + (k.price ? ' · ' + won0(k.price) + ' VAT 포함' : ' · 가격 협의'),
        '희망 납품: ' + p.delivery,
        '이름/회사: ' + name,
        '연락처/카톡: ' + phone,
        '이메일: ' + email,
        '세금계산서: ' + tax,
        '요청사항: ' + (memo || '-')
      ];

      var btn = $('#oo-submit');
      if (btn) btn.disabled = true;
      sset('보내는 중…');

      postRow('inquiries', {
        kind: 'b2b',
        name: name,
        email: email,
        phone: phone,
        message: lines.join('\n').slice(0, 3900),
        source_page: 'store/own-order'
      }).then(function () {
        sentAt = Date.now();
        var sub = '[인사이트 브리프] 자체 프로그램 ' + p.tag + ' 접수 — ' + p.name + ' / ' + k.label;
        if (window.IBApi && window.IBApi.notify) {
          try {
            window.IBApi.notify(sub, [
              ['상품', p.name + ' (' + ownProduct.value + ')'],
              ['패키지', k.label + (k.price ? ' · ' + won0(k.price) + ' VAT 포함' : ' · 가격 협의')],
              ['이름/회사', name],
              ['연락처/카톡', phone],
              ['이메일', email],
              ['세금계산서', tax],
              ['요청사항', memo || '-']
            ], email);
          } catch (ignore) { /* 알림만 실패해도 접수는 남습니다. */ }
        }
        sset('접수되었습니다. 영업일 1일 안에 ' + email + '로 결제 방법과 전달 일정을 보내 드립니다. 급하시면 요청사항에 희망 시간을 적어 두셨어도 됩니다.', 'ok');
        ownForm.reset();
        fillPackages('STANDARD');
      }).catch(function (err) {
        var code = String(err && err.message || '');
        var msg = code === 'rate_limited' ? '짧은 시간에 여러 번 접수되었습니다. 잠시 뒤 다시 시도해 주세요.' : '접수하지 못했습니다. (' + code + ') 잠시 후 다시 시도하시거나 contact@insightbriefnews.com 으로 같은 내용을 보내 주세요.';
        sset(msg, 'err');
      }).then(function () {
        if (btn) btn.disabled = false;
      });
    });
  }

  /* ---------------- 승인된 입점 상품 ---------------- */
  var partnerWrap = $('#partner-grid');
  if (partnerWrap) {
    postRPC('list_store_listings', { p_limit: 60 }).then(function (rows) {
      if (!Array.isArray(rows) || !rows.length) return;
      var emptyEl = $('#partner-empty');
      if (emptyEl) emptyEl.hidden = true;
      rows.forEach(function (r) {
        var card = document.createElement('article');
        card.className = 'partner-card';
        var brand = document.createElement('div');
        brand.className = 'pc-brand';
        brand.textContent = esc(r.brand);
        var h = document.createElement('h4');
        h.textContent = esc(r.product_name);
        var p = document.createElement('p');
        p.textContent = esc(r.summary);
        var foot = document.createElement('div');
        foot.className = 'pc-foot';
        var price = document.createElement('span');
        price.className = 'pc-price';
        price.textContent = won(r.price_krw);
        var a = document.createElement('a');
        a.href = r.pay_url;
        a.target = '_blank';
        a.rel = 'noopener noreferrer nofollow';
        a.textContent = L.partnerBuy || '→';
        foot.appendChild(price);
        foot.appendChild(a);
        card.appendChild(brand);
        card.appendChild(h);
        card.appendChild(p);
        card.appendChild(foot);
        partnerWrap.appendChild(card);
      });
    }).catch(function () { /* 목록이 없거나 망이 막히면 빈 상태를 그대로 둡니다. */ });
  }

  applyFilter();
})();
