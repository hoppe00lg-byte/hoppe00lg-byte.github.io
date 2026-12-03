/* =========================================================
   INSIGHT BRIEF — 맞춤 물류 비교 견적 요청 (freight.html · /en · /zh · /ja)
   · 필요한 서비스(해상·내륙·상하차·창고)를 고른 항목만 조건부로 펼칩니다.
   · 접수는 기존 Supabase inquiries 테이블로 바로 INSERT 합니다.
     (kind=b2b, message 앞머리 [물류 견적 요청], 선택 항목 JSON 은 message 끝에 함께 저장)
     → 3시간마다 도는 '문의·구독 감시'가 새 접수를 그대로 포착합니다.
   · 저장이 끝나면 monetize.js 의 IBApi.notify 로 편집실 메일에도 알립니다(실패해도 접수는 남음).
   ========================================================= */
(function () {
  'use strict';

  var doc = document;
  var form = doc.querySelector('[data-ib-freight-quote]');
  if (!form) return;

  var LANG = (doc.documentElement.getAttribute('lang') || 'ko').toLowerCase().slice(0, 2);
  if (['ko', 'en', 'zh', 'ja'].indexOf(LANG) < 0) LANG = 'ko';

  var API = {
    url: 'https://gsyqduysdzoifvyovfsc.supabase.co',
    key: 'sb_publishable_3AGJcDCF27lkTlaKYrIgKg_9kRPJZZ3',
    mail: 'contact@insightbriefnews.com'
  };

  var UI = {
    ko: {
      needService: '필요한 서비스를 하나 이상 골라 주세요. (해상·내륙·상하차·창고)',
      needCommodity: '품목명을 적어 주세요. 예) PC 재생원료, 플라스틱 스크랩',
      needContact: '회신받으실 휴대전화나 이메일을 하나는 남겨 주세요.',
      badEmail: '이메일 주소 형식이 올바르지 않습니다.',
      sending: '보내는 중…',
      done: '<b>견적 요청이 접수되었습니다.</b> 영업일 기준 1~2일 안에 복수 포워더 3~5곳의 조건을 비교해 남겨 주신 방법으로 회신드립니다.',
      mailLine: '같은 내용을 메일로도 보내실 수 있습니다 — ',
      again: '다른 조건으로 요청',
      failed: '접수하지 못했습니다.',
      mailLink: '메일로 보내기',
      mailSubject: '[인사이트 브리프] 물류 견적 요청',
      rate: '짧은 시간에 여러 번 접수되었습니다. 잠시 뒤 다시 시도해 주세요.'
    },
    en: {
      needService: 'Choose at least one service (ocean, inland, handling, warehouse).',
      needCommodity: 'Please name the cargo, e.g. recycled PC resin, plastic scrap.',
      needContact: 'Leave a phone number or an email address so we can reply.',
      badEmail: 'That email address does not look valid.',
      sending: 'Sending…',
      done: '<b>Your quote request is in.</b> Within 1–2 business days we will compare quotes from multiple forwarders (3–5) and reply the way you asked.',
      mailLine: 'You can also send the same request by email — ',
      again: 'Send another request',
      failed: 'We could not register the request.',
      mailLink: 'Send it by email',
      mailSubject: '[INSIGHT BRIEF] Freight quote request',
      rate: 'Too many requests in a short time. Please try again shortly.'
    },
    zh: {
      needService: '请至少选择一项服务（海运、内陆、装卸、仓储）。',
      needCommodity: '请填写品名，例如再生 PC 原料、塑料废料。',
      needContact: '请留下电话或邮箱，方便我们回复。',
      badEmail: '邮箱格式不正确。',
      sending: '发送中…',
      done: '<b>报价申请已受理。</b>我们会在 1–2 个工作日内比较 3–5 家货代的报价，并按您选择的方式回复。',
      mailLine: '也可以将同样的内容发到邮箱 — ',
      again: '再提交一份',
      failed: '未能提交申请。',
      mailLink: '用邮件发送',
      mailSubject: '[洞察简报] 物流报价申请',
      rate: '短时间内提交过多，请稍后再试。'
    },
    ja: {
      needService: 'ご希望のサービスを1つ以上選んでください（海上・内陸・荷役・倉庫）。',
      needCommodity: '品名をご記入ください。例）再生PC原料、プラスチックスクラップ',
      needContact: 'ご返信先の電話番号かメールアドレスを1つご記入ください。',
      badEmail: 'メールアドレスの形式が正しくありません。',
      sending: '送信中…',
      done: '<b>お見積りのご依頼を受け付けました。</b>営業日1〜2日以内に複数のフォワーダー（3〜5社）の条件を比較し、ご指定の方法でご連絡します。',
      mailLine: '同じ内容をメールでも送れます — ',
      again: '別の条件で依頼する',
      failed: '受け付けできませんでした。',
      mailLink: 'メールで送る',
      mailSubject: '[インサイトブリーフ] 物流お見積り依頼',
      rate: '短時間に複数回送信されました。しばらくしてからお試しください。'
    }
  }[LANG];

  /* 편집실이 읽는 요약은 어떤 언어판에서 접수돼도 한국어 표준 용어로 남깁니다. */
  var KO = {
    direction: { import: '수입', export: '수출', unknown: '잘 모름' },
    special: { general: '일반 화물', dangerous: '위험물·화학', reefer: '냉동·냉장', waste: '폐기물', unknown: '잘 모름' },
    services: { sea: '해상', inland: '내륙', handling: '상하차', warehouse: '창고' },
    sea_type: { fcl20: 'FCL 20ft', fcl40: 'FCL 40ft', fcl40hq: 'FCL 40ft HQ', lcl: 'LCL', unknown: '잘 모름' },
    inland_wait: { no: '대기 없음', yes: '대기 있음', unknown: '잘 모름' },
    handling_type: { load: '상차(배닝)', unload: '하차(디배닝)', both: '상차+하차', unknown: '잘 모름' },
    pack: { pallet: '팔레트', tonbag: '톤백', box: '낱개 박스', unknown: '잘 모름' },
    equip: { dock: '도크', forklift: '지게차', none: '없음(수작업)', unknown: '잘 모름' },
    wh_type: { normal: '일반', bonded: '보세', hazmat: '위험물', cold: '냉동·냉장', unknown: '잘 모름' },
    wh_area: { busan: '부산항', incheon: '인천·평택항', inland: '내륙', unknown: '잘 모름' },
    wh_work: { none: '없음', split: '소분·재포장', label: '라벨링', inspect: '검수·사진', unknown: '잘 모름' }
  };

  var LABEL = {
    direction: '수출/수입', special: '특수 화물',
    sea: '해상', inland: '내륙', handling: '상하차', warehouse: '창고'
  };

  var $ = function (sel, ctx) { return (ctx || form).querySelector(sel); };
  var $$ = function (sel, ctx) {
    return Array.prototype.slice.call((ctx || form).querySelectorAll(sel));
  };
  var val = function (name) {
    var el = $('[name="' + name + '"]');
    return el ? String(el.value || '').trim() : '';
  };
  var ko = function (group, name) {
    var v = val(name);
    if (!v) return '';
    return (KO[group] && KO[group][v]) || v;
  };
  /* select 의 보이는 문구(언어판에서 현지 메신저명으로 바뀜)를 그대로 읽습니다. */
  var optionText = function (name) {
    var el = $('[name="' + name + '"]');
    if (!el || el.selectedIndex < 0) return '';
    var t = (el.options[el.selectedIndex].text || '').trim();
    return t;
  };

  /* ---------------- 조건부 섹션 토글 ---------------- */
  var panels = $$('[data-fq-panel]');

  function syncPanels() {
    $$('input[name="services"]').forEach(function (box) {
      var lab = box.closest('label');
      if (lab) lab.classList.toggle('is-on', !!box.checked);
      var key = box.getAttribute('data-fq-open');
      if (!key) return;
      panels.forEach(function (p) {
        if (p.getAttribute('data-fq-panel') !== key) return;
        var on = !!box.checked;
        if (p.hidden === !on) return;
        p.hidden = !on;
      });
    });
  }
  $$('input[name="services"]').forEach(function (box) {
    box.addEventListener('change', syncPanels);
  });
  syncPanels();

  /* ---------------- 중량 모름 ---------------- */
  var weight = $('[name="weight"]');
  var weightUnknown = $('[name="weight_unknown"]');
  function syncWeight() {
    if (!weight || !weightUnknown) return;
    if (weightUnknown.checked) {
      weight.dataset.prev = weight.value || '';
      weight.value = '';
      weight.disabled = true;
      weight.setAttribute('placeholder', '—');
    } else {
      weight.disabled = false;
      if (weight.dataset.prev) weight.value = weight.dataset.prev;
      weight.removeAttribute('data-prev');
      weight.setAttribute('placeholder', weight.getAttribute('data-ph') || '');
    }
  }
  if (weight) weight.setAttribute('data-ph', weight.getAttribute('placeholder') || '');
  if (weightUnknown) weightUnknown.addEventListener('change', syncWeight);

  /* ---------------- 메시지 ---------------- */
  var msgHost = $('[data-fq-msg]');
  function showMsg(html, cls) {
    if (!msgHost) return;
    msgHost.className = 'mo-msg' + (cls ? ' ' + cls : '');
    msgHost.innerHTML = html;
    msgHost.hidden = false;
  }

  function card(values) {
    return values.filter(function (v) { return v !== '' && v != null; }).join(' / ');
  }

  function payloadOf() {
    var services = $$('input[name="services"]:checked').map(function (b) { return b.value; });
    var p = {
      v: 1,
      lang: LANG,
      page: 'freight.html',
      direction: val('direction'),
      commodity: val('commodity'),
      special: val('special'),
      weight: weightUnknown && weightUnknown.checked ? 'unknown' : val('weight'),
      services: services,
      contact: {
        name: val('name'),
        phone: val('phone'),
        email: val('email'),
        kakao: val('kakao'),
        reply: val('reply')
      },
      note: val('note'),
      at: new Date().toISOString()
    };
    if (services.indexOf('sea') >= 0) {
      p.sea = { pol: val('pol'), pod: val('pod'), type: val('sea_type'), qty: val('sea_qty'), etd: val('etd'), incoterms: val('incoterms') };
    }
    if (services.indexOf('inland') >= 0) {
      p.inland = { from: val('inland_from'), to: val('inland_to'), when: val('inland_when'), wait: val('inland_wait') };
    }
    if (services.indexOf('handling') >= 0) {
      p.handling = { type: val('handling_type'), pack: val('pack'), equip: val('equip') };
    }
    if (services.indexOf('warehouse') >= 0) {
      p.warehouse = { type: val('wh_type'), area: val('wh_area'), period: val('wh_period'), plt: val('wh_plt'), work: val('wh_work') };
    }
    return p;
  }

  function summaryOf(p) {
    var services = p.services.map(function (s) { return KO.services[s] || s; });
    var replyText = optionText('reply') || p.contact.reply;
    if (LANG !== 'ko') replyText += ' (' + LANG + ')';
    var lines = [];
    lines.push('[물류 견적 요청] ' + card([KO.direction[p.direction] || p.direction, p.commodity]));
    lines.push('회신 방식: ' + replyText +
      (p.contact.kakao ? ' / 메신저 ID: ' + p.contact.kakao : ''));
    lines.push('연락처: ' + card([p.contact.phone, p.contact.email]) +
      (p.contact.name ? ' / 회사·성함: ' + p.contact.name : ''));
    lines.push('품목: ' + p.commodity + ' / 특수 화물: ' + (KO.special[p.special] || p.special));
    lines.push('중량·부피: ' + (p.weight === 'unknown' ? '모름(상담으로 확인)' : (p.weight || '미기재')));
    lines.push('필요 서비스: ' + (services.length ? services.join(', ') : '미선택'));
    if (p.sea) {
      lines.push('· 해상: ' + card([
        p.sea.pol || p.sea.pod ? 'POL ' + (p.sea.pol || '-') + ' → POD ' + (p.sea.pod || '-') : '',
        KO.sea_type[p.sea.type] || p.sea.type,
        p.sea.qty ? '수량 ' + p.sea.qty : '',
        p.sea.etd ? 'ETD ' + p.sea.etd : '',
        'Incoterms ' + (p.sea.incoterms === 'unknown' ? '잘 모름' : p.sea.incoterms)
      ]));
    }
    if (p.inland) {
      lines.push('· 내륙: ' + card([
        p.inland.from ? '상차 ' + p.inland.from : '',
        p.inland.to ? '하차 ' + p.inland.to : '',
        p.inland.when ? '희망 ' + p.inland.when : '',
        KO.inland_wait[p.inland.wait] || p.inland.wait
      ]));
    }
    if (p.handling) {
      lines.push('· 상하차: ' + card([
        KO.handling_type[p.handling.type] || p.handling.type,
        KO.pack[p.handling.pack] || p.handling.pack,
        '장비 ' + (KO.equip[p.handling.equip] || p.handling.equip)
      ]));
    }
    if (p.warehouse) {
      lines.push('· 창고: ' + card([
        KO.wh_type[p.warehouse.type] || p.warehouse.type,
        KO.wh_area[p.warehouse.area] || p.warehouse.area,
        p.warehouse.period ? '기간 ' + p.warehouse.period : '',
        p.warehouse.plt ? p.warehouse.plt : '',
        KO.wh_work[p.warehouse.work] || p.warehouse.work
      ]));
    }
    if (p.note) lines.push('요청 사항: ' + p.note);
    lines.push('[payload] ' + JSON.stringify(p));
    return lines.join('\n');
  }

  function sourceOf() {
    var p = (window.location.pathname || '').replace(/^\/+/, '');
    return (p || 'freight.html') + '#freight-quote';
  }

  function busy(on) {
    var btn = form.querySelector('button[type="submit"]');
    if (!btn) return;
    if (on) {
      btn.dataset.label = btn.textContent;
      btn.disabled = true;
      btn.textContent = UI.sending;
    } else {
      btn.disabled = false;
      if (btn.dataset.label) btn.textContent = btn.dataset.label;
    }
  }

  function mailtoLink(body) {
    return 'mailto:' + API.mail + '?subject=' + encodeURIComponent(UI.mailSubject) +
      '&body=' + encodeURIComponent(body);
  }

  function donePanel(data) {
    var host = doc.querySelector('[data-fq-done]');
    if (!host) return;
    host.innerHTML = UI.done +
      '<br><span class="fq-done-mail">' + UI.mailLine + '<a href="' + mailtoLink(data.message) + '">' + API.mail + '</a></span>' +
      '<br><button type="button" class="mo-again">' + UI.again + '</button>';
    host.hidden = false;
    form.hidden = true;
    var again = host.querySelector('.mo-again');
    if (again) {
      again.addEventListener('click', function () {
        host.hidden = true;
        host.innerHTML = '';
        form.hidden = false;
        form.classList.remove('is-done');
        form.reset();
        syncPanels();
        if (weightUnknown) weightUnknown.checked = false;
        syncWeight();
        if (msgHost) msgHost.hidden = true;
        var first = form.querySelector('select,input');
        if (first) first.focus({ preventScroll: false });
        form.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    }
    host.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }

  function fail(body) {
    showMsg(UI.failed + ' <a href="' + mailtoLink(body) + '">' + UI.mailLink + '</a>', 'is-err');
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    e.stopPropagation();

    var commodity = val('commodity');
    var services = $$('input[name="services"]:checked');
    var phone = val('phone');
    var email = val('email');
    var bad = null;

    if (!services.length) bad = ['needService', form.querySelector('input[name="services"]')];
    else if (!commodity) bad = ['needCommodity', $('[name="commodity"]')];
    else if (!phone && !email) bad = ['needContact', $('[name="phone"]')];
    else if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(email)) bad = ['badEmail', $('[name="email"]')];

    if (bad) {
      showMsg(UI[bad[0]], 'is-err');
      if (bad[1]) {
        if (bad[1].name === 'services') {
          var svc = bad[1].closest('.fq-services');
          (svc || bad[1]).scrollIntoView({ behavior: 'smooth', block: 'center' });
        } else {
          bad[1].focus({ preventScroll: false });
        }
      }
      return;
    }

    var p = payloadOf();
    var message = summaryOf(p).slice(0, 3900);
    var data = { kind: 'b2b', name: val('name'), email: email, phone: phone, message: message, source_page: sourceOf() };

    busy(true);
    fetch(API.url + '/rest/v1/inquiries', {
      method: 'POST',
      headers: {
        'apikey': API.key,
        'Authorization': 'Bearer ' + API.key,
        'Content-Type': 'application/json',
        'Prefer': 'return=minimal'
      },
      body: JSON.stringify(data)
    }).then(function (res) {
      if (res.ok) return true;
      return res.text().then(function (text) {
        var err = new Error('http_' + res.status);
        try {
          var j = text ? JSON.parse(text) : null;
          if (j && j.message) err.code = j.message;
        } catch (ignore) { /* 무시 */ }
        throw err;
      });
    }).then(function () {
      /* 편집실 메일 알림은 접수 성공 뒤에 (실패해도 접수는 남는다) */
      if (window.IBApi && window.IBApi.notify) {
        try {
          window.IBApi.notify('[인사이트 브리프] 물류 견적 요청 접수', [
            ['구분', '물류 비교 견적 요청 (freight.html)'],
            ['언어판', LANG],
            ['이름·회사', val('name') || '(미기재)'],
            ['이메일', email || '(미기재)'],
            ['연락처', phone || '(미기재)'],
            ['내용', message.slice(0, 1500)]
          ], email);
        } catch (ignore) { /* 무시 */ }
      }
      busy(false);
      donePanel(data);
    }).catch(function (err) {
      busy(false);
      if (err && err.code === 'rate_limited') {
        showMsg(UI.rate, 'is-err');
        return;
      }
      fail(data.message);
    });
  });
})();
