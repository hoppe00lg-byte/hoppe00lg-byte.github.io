/* =========================================================
   INSIGHT BRIEF — 수익화 접수 (뉴스레터 구독 / 문의)
   - Supabase 프로젝트 insight-brief(gsyqduysdzoifvyovfsc)의 공개 publishable 키만 쓴다.
   - 구독: public.newsletter_subscribers 에 바로 INSERT (SELECT 권한 없음, RLS)
   - 문의: public.inquiries 에 INSERT (kind: ad·b2b·saju·other)
   - 접수되면 FormSubmit(AJAX)으로 편집실 메일(contact@insightbriefnews.com → 대표 Gmail)에
     알림 메일을 바로 보낸다. 메일이 실패해도 Supabase 기록은 남는다.
   - 실패하면 contact@insightbriefnews.com 메일 링크를 만들어 준다.
   마크업 계약
     <form data-ib-newsletter>            input[name=email], [data-ib-msg]
     <form data-ib-inquiry data-kind=ad data-source="ad.html">
           [name=name] [name=email] [name=phone] [name=message] select[name=kind](선택) [data-ib-msg]
   ========================================================= */
(function () {
  'use strict';

  var API = {
    url: 'https://gsyqduysdzoifvyovfsc.supabase.co',
    key: 'sb_publishable_3AGJcDCF27lkTlaKYrIgKg_9kRPJZZ3',
    mail: 'contact@insightbriefnews.com'
  };

  var MESSAGES = {
    invalid_email: '이메일 주소 형식이 올바르지 않습니다.',
    contact_required: '회신받으실 이메일이나 연락처를 하나는 남겨 주세요.',
    message_too_short: '내용을 5자 이상 적어 주세요.',
    message_too_long: '내용은 4,000자까지 보낼 수 있습니다.',
    invalid_kind: '문의 유형을 다시 골라 주세요.',
    rate_limited: '짧은 시간에 여러 번 접수되었습니다. 잠시 뒤 다시 시도해 주세요.',
    duplicate: '이미 구독 중인 주소입니다.'
  };

  /* 뉴스레터 폼의 안내 문구는 페이지 언어를 따릅니다(한국어 페이지는 그대로 한국어). */
  var LANG = (function () {
    var m = /^\/(en|zh|ja)(\/|$)/.exec(window.location.pathname || '');
    return m ? m[1] : 'ko';
  })();
  var NL = {
    ko: {
      sending: '보내는 중…', needEmail: '이메일 주소를 입력해 주세요.',
      done: '구독 신청이 접수되었습니다. 다음 금요일 브리핑부터 보내 드립니다.',
      duplicate: '이미 구독 중인 주소입니다.', spam: ' 받은편지함의 스팸함도 한 번 확인해 주세요.',
      failed: '접수하지 못했습니다.', mailSubject: '[인사이트 브리프] 주간 브리핑 구독 신청',
      mailBody: '구독 신청 이메일: ', mailNote: '\n\n위 주소로 주간 브리핑을 받고 싶습니다.', mailLink: '메일로 보내기'
    },
    en: {
      sending: 'Sending…', needEmail: 'Please enter your email address.',
      done: 'Your subscription is in. The next Friday brief will be the first one you get.',
      duplicate: 'This address is already subscribed.', spam: ' Please check your spam folder too.',
      failed: 'We could not register it.', mailSubject: '[INSIGHT BRIEF] Subscribe to the weekly brief',
      mailBody: 'Subscribe this address: ', mailNote: '\n\nI would like to receive the weekly brief at this address.', mailLink: 'Send it by email'
    },
    zh: {
      sending: '发送中…', needEmail: '请填写邮箱地址。',
      done: '订阅已登记。从下周五的简报开始发送给你。',
      duplicate: '该邮箱已经订阅。', spam: ' 也请看一下垃圾邮件箱。',
      failed: '未能登记。', mailSubject: '[洞察简报] 订阅每周简报',
      mailBody: '订阅邮箱: ', mailNote: '\n\n请把每周简报发送到这个邮箱。', mailLink: '用邮件发送'
    },
    ja: {
      sending: '送信中…', needEmail: 'メールアドレスを入力してください。',
      done: '購読を受け付けました。次の金曜日のブリーフからお送りします。',
      duplicate: 'すでに購読済みのアドレスです。', spam: ' 迷惑メールフォルダもご確認ください。',
      failed: '受け付けできませんでした。', mailSubject: '[インサイトブリーフ] ウィークリーブリーフの購読',
      mailBody: '購読希望アドレス: ', mailNote: '\n\nこのアドレスでウィークリーブリーフを受け取りたいです。', mailLink: 'メールで送る'
    }
  }[LANG];

  function post(table, body) {
    return fetch(API.url + '/rest/v1/' + table, {
      method: 'POST',
      headers: {
        'apikey': API.key,
        'Authorization': 'Bearer ' + API.key,
        'Content-Type': 'application/json',
        'Prefer': 'return=minimal'
      },
      body: JSON.stringify(body)
    }).then(function (res) {
      if (res.ok) return true;
      return res.text().then(function (text) {
        var data = null;
        try { data = text ? JSON.parse(text) : null; } catch (e) { data = null; }
        var code = 'http_' + res.status;
        if (data && data.code === '23505') code = 'duplicate';
        else if (data && data.message) code = data.message;
        var err = new Error(code);
        err.code = code;
        throw err;
      });
    });
  }

  function sourceOf() {
    var p = window.location.pathname.replace(/^\/+/, '');
    return (p || 'index.html') + (window.location.hash || '');
  }

  /* ---------------------------------------------------------------
     접수 알림 메일 (FormSubmit AJAX)
     정적 사이트라 서버가 없으므로, 접수 즉시 편집실 메일로 알림을 보낸다.
     주소는 data/site.json 의 forms.endpoint 와 같고(없으면 아래 기본값),
     메일이 실패해도 Supabase 접수 기록은 그대로 남는다.
  --------------------------------------------------------------- */
  var MAIL_FALLBACK = 'https://formsubmit.co/ajax/contact@insightbriefnews.com';

  function mailEndpoint() {
    var s = window.__SITE__;
    var ep = (s && s.forms && s.forms.endpoint) || '';
    return ep || MAIL_FALLBACK;
  }

  function notifyOnce(ep, subject, rows, replyTo) {
    var fd = new FormData();
    (rows || []).forEach(function (r) {
      if (r && r[1] != null && r[1] !== '') fd.append(r[0], r[1]);
    });
    fd.append('보낸 페이지', sourceOf());
    fd.append('접수 시각', new Date().toLocaleString('ko-KR'));
    if (/formsubmit\.co/i.test(ep)) {
      fd.append('_subject', subject);
      fd.append('_template', 'table');
      fd.append('_captcha', 'false');
      if (replyTo && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(replyTo)) fd.append('_replyto', replyTo);
    }
    return fetch(ep, {
      method: 'POST',
      headers: { 'Accept': 'application/json' },
      body: fd
    }).then(function (r) {
      return r.text().then(function (text) {
        var data = null;
        try { data = text ? JSON.parse(text) : null; } catch (e) { data = null; }
        var bad = !r.ok || (data && (data.success === false || data.success === 'false'));
        return !bad;
      });
    }).catch(function () { return false; });
  }

  /* 한 번 실패하면 2초 뒤 한 번 더 시도한다(알림 누락을 줄이기 위한 것, 중복은 무해). */
  function notify(subject, rows, replyTo) {
    var ep = mailEndpoint();
    if (!ep) return Promise.resolve(false);
    return notifyOnce(ep, subject, rows, replyTo).then(function (ok) {
      if (ok) return true;
      return new Promise(function (resolve) {
        setTimeout(function () { resolve(notifyOnce(ep, subject, rows, replyTo)); }, 2000);
      });
    });
  }

  function subscribe(email) {
    return post('newsletter_subscribers', {
      email: email,
      source_page: sourceOf(),
      referrer: (document.referrer || '').slice(0, 200)
    });
  }

  function inquire(data) {
    return post('inquiries', {
      kind: data.kind || 'other',
      name: data.name || null,
      email: data.email || null,
      phone: data.phone || null,
      message: data.message,
      source_page: data.source || sourceOf()
    });
  }

  function mailtoLink(subject, body) {
    return 'mailto:' + API.mail +
      '?subject=' + encodeURIComponent(subject) +
      '&body=' + encodeURIComponent(body);
  }

  function setMsg(host, text, cls) {
    if (!host) return;
    host.className = 'mo-msg' + (cls ? ' ' + cls : '');
    host.innerHTML = text;
    host.hidden = false;
  }

  function msgHost(form) {
    return form.querySelector('[data-ib-msg]') || form.parentNode.querySelector('[data-ib-msg]');
  }

  function busy(form, on) {
    var btn = form.querySelector('button[type="submit"]');
    if (!btn) return;
    if (on) {
      btn.dataset.label = btn.textContent;
      btn.disabled = true;
      btn.textContent = NL.sending;
    } else {
      btn.disabled = false;
      if (btn.dataset.label) btn.textContent = btn.dataset.label;
    }
  }

  /* ---------------- 뉴스레터 ---------------- */
  function handleNewsletter(form) {
    var input = form.querySelector('input[name="email"]');
    var email = input ? (input.value || '').trim() : '';
    var host = msgHost(form);
    if (!email) {
      setMsg(host, NL.needEmail, 'is-err');
      if (input) input.focus();
      return;
    }
    busy(form, true);
    subscribe(email).then(function () {
      /* 저장이 끝나면 편집실 메일로 바로 알린다(알림 실패는 접수 자체를 막지 않는다). */
      return notify('[인사이트 브리프] 새 구독 신청 — ' + email, [
        ['구분', '뉴스레터 구독 신청'],
        ['이메일', email]
      ], email);
    }).then(function () {
      busy(form, false);
      form.classList.add('is-done');
      if (input) input.disabled = true;
      setMsg(host, NL.done, 'is-ok');
    }).catch(function (err) {
      busy(form, false);
      if (err.code === 'duplicate') {
        form.classList.add('is-done');
        if (input) input.disabled = true;
        setMsg(host, NL.duplicate + NL.spam, 'is-ok');
        return;
      }
      var why = MESSAGES[err.code] || NL.failed;
      setMsg(host, why + ' <a href="' + mailtoLink(NL.mailSubject,
        NL.mailBody + email + NL.mailNote) + '">' + NL.mailLink + '</a>', 'is-err');
    });
  }

  /* ---------------- 문의 ---------------- */
  var KIND_LABELS = { ad: '광고·스폰서', b2b: 'B2B 소싱·원가', saju: '사주 PDF 사전신청', other: '기타 문의' };

  function handleInquiry(form) {
    var get = function (n) {
      var el = form.querySelector('[name="' + n + '"]');
      return el ? (el.value || '').trim() : '';
    };
    var kindEl = form.querySelector('[name="kind"]');
    var kind = kindEl ? kindEl.value : (form.getAttribute('data-kind') || 'other');
    var data = {
      kind: kind,
      name: get('name'),
      email: get('email'),
      phone: get('phone'),
      message: get('message'),
      source: form.getAttribute('data-source') || sourceOf()
    };
    var topicEl = form.querySelector('select[name="topic"]');
    if (topicEl && topicEl.selectedIndex >= 0) {
      var topic = (topicEl.options[topicEl.selectedIndex].text || '').trim();
      if (topic) data.message = '[' + topic + '] ' + data.message;
    }
    var host = msgHost(form);

    if (!data.message) {
      setMsg(host, '문의 내용을 적어 주세요.', 'is-err');
      return;
    }
    if (!data.email && !data.phone) {
      setMsg(host, MESSAGES.contact_required, 'is-err');
      return;
    }

    busy(form, true);
    inquire(data).then(function () {
      /* DB 접수 후 편집실 메일로 알림(실패해도 접수 기록은 남는다). */
      return notify('[인사이트 브리프] ' + (KIND_LABELS[kind] || '문의') + ' 접수', [
        ['구분', KIND_LABELS[kind] || kind],
        ['이름', data.name || '(미기재)'],
        ['이메일', data.email || '(미기재)'],
        ['연락처', data.phone || '(미기재)'],
        ['내용', data.message]
      ], data.email);
    }).then(function () {
      busy(form, false);
      var done = document.createElement('div');
      done.className = 'mo-done';
      done.setAttribute('role', 'status');
      done.innerHTML = '<b>접수되었습니다.</b> 남겨 주신 연락처로 영업일 기준 1~2일 안에 회신드립니다. ' +
        '급하면 <a href="' + mailtoLink('[' + (KIND_LABELS[kind] || '문의') + '] 인사이트 브리프 문의',
          data.message + '\n\n---\n이름: ' + (data.name || '(미기재)') +
          '\n이메일: ' + (data.email || '(미기재)') + '\n연락처: ' + (data.phone || '(미기재)')) +
        '">' + API.mail + '</a> 로도 보낼 수 있습니다.';
      form.parentNode.insertBefore(done, form.nextSibling);
      form.hidden = true;
      var again = document.createElement('button');
      again.type = 'button';
      again.className = 'mo-again';
      again.textContent = '다른 문의 작성';
      again.addEventListener('click', function () {
        done.parentNode.removeChild(done);
        form.hidden = false;
        form.reset();
        var first = form.querySelector('input,select,textarea');
        if (first) first.focus();
      });
      done.appendChild(document.createElement('br'));
      done.appendChild(again);
    }).catch(function (err) {
      busy(form, false);
      var why = MESSAGES[err.code] || '접수하지 못했습니다.';
      setMsg(host, why + ' <a href="' + mailtoLink('[' + (KIND_LABELS[kind] || '문의') + '] 인사이트 브리프 문의',
        data.message + '\n\n---\n이름: ' + (data.name || '(미기재)') +
        '\n이메일: ' + (data.email || '(미기재)') + '\n연락처: ' + (data.phone || '(미기재)')) +
        '">' + API.mail + ' 로 메일 보내기</a>', 'is-err');
    });
  }

  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form || !form.matches) return;
    var isNews = form.matches('[data-ib-newsletter]');
    var isInq = form.matches('[data-ib-inquiry]');
    if (!isNews && !isInq) return;
    e.preventDefault();
    e.stopPropagation();
    if (isNews) handleNewsletter(form);
    else handleInquiry(form);
  }, true);

  window.IBApi = {
    subscribe: subscribe,
    inquire: inquire,
    notify: notify,
    mail: API.mail,
    kindLabels: KIND_LABELS
  };
})();
