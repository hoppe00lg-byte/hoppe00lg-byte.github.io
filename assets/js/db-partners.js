/* =========================================================
   INSIGHT BRIEF PARTNERS — db-partners.html
   1) 예상 비용 계산   2) 문의·지원 폼 전송   3) 등장 애니메이션
   폼은 Supabase inquiries 테이블로 직접 POST 합니다(서버 없음).
   ========================================================= */
(function () {
  'use strict';

  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };

  /* ---------- 1. 예상 비용 계산 ---------- */
  (function calc() {
    var ind = $('#calcInd'), vol = $('#calcVol');
    if (!ind || !vol) return;
    var out = {
      unit: $('#calcUnit'), day: $('#calcDay'),
      week: $('#calcWeek'), month: $('#calcMonth')
    };
    function won(n) { return Math.round(n).toLocaleString('ko-KR'); }
    function run() {
      var parts = (ind.value || '0|0').split('|');
      var lo = +parts[0] || 0, hi = +parts[1] || 0;
      var q = Math.min(500, Math.max(1, parseInt(vol.value, 10) || 1));
      out.unit.textContent = won(lo) + '–' + won(hi) + '원';
      out.day.textContent = won(lo * q) + '–' + won(hi * q) + '원';
      out.week.textContent = won(lo * q * 6) + '–' + won(hi * q * 6) + '원';
      out.month.textContent = won(lo * q * 26) + '–' + won(hi * q * 26) + '원';
    }
    ind.addEventListener('change', run);
    vol.addEventListener('input', run);
    vol.addEventListener('blur', function () {
      vol.value = Math.min(500, Math.max(1, parseInt(vol.value, 10) || 1));
      run();
    });
    run();
  })();

  /* ---------- 2. 폼 전송 ---------- */
  var SB = {
    url: 'https://gsyqduysdzoifvyovfsc.supabase.co',
    key: 'sb_publishable_3AGJcDCF27lkTlaKYrIgKg_9kRPJZZ3'
  };
  var PHONE_RE = /^[0-9+\-\s()]{7,20}$/;
  var MAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

  function post(payload) {
    return fetch(SB.url + '/rest/v1/inquiries', {
      method: 'POST',
      headers: {
        'apikey': SB.key,
        'Authorization': 'Bearer ' + SB.key,
        'Content-Type': 'application/json',
        'Prefer': 'return=minimal'
      },
      body: JSON.stringify(payload)
    }).then(function (r) {
      if (r.ok) return true;
      return r.text().then(function (t) {
        var e = new Error('http_' + r.status);
        e.body = t;
        throw e;
      });
    });
  }

  function say(el, text, ok) {
    if (!el) return;
    el.textContent = text;
    el.className = 'form-msg is-on ' + (ok ? 'ok' : 'err');
  }

  function bad(field, on) {
    if (!field) return;
    var wrap = field.closest('.field');
    if (wrap) wrap.classList.toggle('is-bad', !!on);
  }

  function limited(key) {
    try {
      var last = +(localStorage.getItem(key) || 0);
      if (Date.now() - last < 60000) return true;
      localStorage.setItem(key, String(Date.now()));
      return false;
    } catch (e) {
      return false;
    }
  }

  function onOff(btn, busy, label) {
    if (!btn) return;
    btn.disabled = busy;
    if (busy) {
      btn.dataset.label = btn.dataset.label || btn.innerHTML;
      btn.textContent = label || '보내는 중…';
    } else if (btn.dataset.label) {
      btn.innerHTML = btn.dataset.label;
    }
  }

  /* 원청 광고주 문의 */
  var adv = $('#advForm');
  if (adv) {
    adv.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = $('#advMsgOut');
      var f = adv;
      var industry = f.industry.value;
      var region = f.region.value.trim();
      var daily = f.daily.value.trim();
      var monthly = f.monthly.value.trim();
      var company = f.company.value.trim();
      var name = f.name.value.trim();
      var phone = f.phone.value.trim();
      var email = f.email.value.trim();
      var when = (f.querySelector('input[name="when"]:checked') || {}).value || '일정 협의';
      var memo = f.message.value.trim().replace(/\s+/g, ' ');

      if (f.website && f.website.value) return; // 허니팟
      [f.industry, f.region, f.daily, f.company, f.name, f.phone, f.email].forEach(function (x) { bad(x, false); });
      if (!industry) { bad(f.industry, true); return say(msg, '업종을 선택해 주세요.', false); }
      if (!region) { bad(f.region, true); return say(msg, '희망 지역을 적어 주세요. (예: 대구 수성구)', false); }
      if (!daily || +daily < 1) { bad(f.daily, true); return say(msg, '희망 일 물량을 숫자로 적어 주세요.', false); }
      if (!company) { bad(f.company, true); return say(msg, '회사·상호를 적어 주세요.', false); }
      if (!name) { bad(f.name, true); return say(msg, '담당자 성함을 적어 주세요.', false); }
      if (!PHONE_RE.test(phone)) { bad(f.phone, true); return say(msg, '연락처 형식을 확인해 주세요. (예: 010-0000-0000)', false); }
      if (!MAIL_RE.test(email)) { bad(f.email, true); return say(msg, '이메일 형식을 확인해 주세요.', false); }
      if (!f.advConsent.checked) { return say(msg, '개인정보 수집·이용 동의에 체크해 주세요.', false); }
      if (limited('jnkdb_adv')) { return say(msg, '방금 접수하셨습니다. 1분 뒤 다시 시도해 주세요.', false); }

      var lines = [
        '[인사이트 브리프 파트너스 · 원청 DB 공급 문의]',
        '업종: ' + industry,
        '희망 지역: ' + region,
        '희망 일 물량: ' + daily + '건',
        '희망 월 물량: ' + (monthly ? monthly + '건' : '-'),
        '시작 희망: ' + when,
        '회사/상호: ' + company,
        '담당자: ' + name,
        '연락처: ' + phone,
        '이메일: ' + email,
        '문의 내용: ' + (memo || '-')
      ];

      var btn = f.querySelector('button[type="submit"]');
      onOff(btn, true);
      post({
        kind: 'b2b',
        name: name + ' / ' + company,
        email: email,
        phone: phone,
        message: lines.join('\n').slice(0, 3500),
        source_page: 'db-partners/advertiser'
      }).then(function () {
        say(msg, '접수됐습니다. 영업일 1일 안에 연락드립니다. 급하시면 문의 내용에 희망 시간을 남겨 주세요.', true);
        f.reset();
        [f.industry, f.region, f.daily, f.company, f.name, f.phone, f.email].forEach(function (x) { bad(x, false); });
      }).catch(function () {
        say(msg, '접수에 실패했습니다. 잠시 후 다시 시도해 주세요. 계속 안 되면 문의 내용을 복사해 두시고 알려 주세요.', false);
      }).then(function () { onOff(btn, false); });
    });
  }

  /* 마케터 파트너 지원 */
  var mk = $('#mkForm');
  if (mk) {
    mk.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = $('#mkMsgOut');
      var f = mk;
      var company = f.company.value.trim();
      var name = f.name.value.trim();
      var phone = f.phone.value.trim();
      var email = f.email.value.trim();
      var media = $$('input[name="media"]:checked', f).map(function (x) { return x.value; });
      var industry = f.industry.value.trim();
      var cap = f.capacity.value.trim();
      var price = f.price.value.trim();
      var link = f.link.value.trim();
      var memo = f.message.value.trim().replace(/\s+/g, ' ');

      if (f.website && f.website.value) return; // 허니팟
      [f.company, f.name, f.phone, f.email, f.industry, f.capacity].forEach(function (x) { bad(x, false); });
      if (!company) { bad(f.company, true); return say(msg, '활동명이나 상호를 적어 주세요.', false); }
      if (!name) { bad(f.name, true); return say(msg, '담당자 성함을 적어 주세요.', false); }
      if (!PHONE_RE.test(phone)) { bad(f.phone, true); return say(msg, '연락처 형식을 확인해 주세요.', false); }
      if (!MAIL_RE.test(email)) { bad(f.email, true); return say(msg, '이메일 형식을 확인해 주세요.', false); }
      if (!media.length) { return say(msg, '주력 매체를 하나 이상 선택해 주세요.', false); }
      if (!industry) { bad(f.industry, true); return say(msg, '가능한 업종을 적어 주세요.', false); }
      if (!cap || +cap < 1) { bad(f.capacity, true); return say(msg, '일 최대 공급량을 숫자로 적어 주세요.', false); }
      if (link && !/^https?:\/\//i.test(link)) { bad(f.link, true); return say(msg, '채널 링크는 https:// 로 시작해야 합니다.', false); }
      if (!f.mkConsent.checked) { return say(msg, '개인정보 수집·이용 동의에 체크해 주세요.', false); }
      if (limited('jnkdb_mk')) { return say(msg, '방금 접수하셨습니다. 1분 뒤 다시 시도해 주세요.', false); }

      var lines = [
        '[인사이트 브리프 파트너스 · 마케터 파트너 지원]',
        '활동명/상호: ' + company,
        '담당자: ' + name,
        '연락처: ' + phone,
        '이메일: ' + email,
        '주력 매체: ' + media.join(', '),
        '가능 업종: ' + industry,
        '일 최대 공급량: ' + cap + '건',
        '희망 단가: ' + (price ? price + '원/건' : '-'),
        '채널: ' + (link || '-'),
        '소개: ' + (memo || '-')
      ];

      var btn = f.querySelector('button[type="submit"]');
      onOff(btn, true);
      post({
        kind: 'other',
        name: name + ' / ' + company,
        email: email,
        phone: phone,
        message: lines.join('\n').slice(0, 3500),
        source_page: 'db-partners/marketer'
      }).then(function () {
        say(msg, '지원서가 접수됐습니다. 영업일 1일 안에 회신합니다. 샘플 10건 일정은 회신 때 함께 드립니다.', true);
        f.reset();
        [f.company, f.name, f.phone, f.email, f.industry, f.capacity].forEach(function (x) { bad(x, false); });
      }).catch(function () {
        say(msg, '접수에 실패했습니다. 잠시 후 다시 시도해 주세요.', false);
      }).then(function () { onOff(btn, false); });
    });
  }

  /* ---------- 3. 등장 애니메이션 ---------- */
  (function reveal() {
    var items = $$('.rv');
    if (!items.length) return;
    if (!('IntersectionObserver' in window) ||
        window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      items.forEach(function (el) { el.classList.add('in'); });
      return;
    }
    var io = new IntersectionObserver(function (rows) {
      rows.forEach(function (r) {
        if (r.isIntersecting) {
          r.target.classList.add('in');
          io.unobserve(r.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  })();
})();
