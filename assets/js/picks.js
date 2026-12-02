/* =========================================================
   INSIGHT BRIEF — BRIEF PICKS 필터 (정적 JS, 서버 호출 없음)
   · 카드(HTML)는 그대로 두고, 조건에 맞는 3~4개만 추린다.
   · 스펙 비교표는 카드의 data-k 항목에서 그대로 읽어 만든다.
   ========================================================= */
(function () {
  'use strict';

  var rec = document.getElementById('pk-rec');
  var form = document.getElementById('pk-filter');
  if (!rec || !form) return;

  var i18nEl = document.getElementById('pk-i18n');
  var T = {};
  try { T = JSON.parse(i18nEl.textContent); } catch (e) { T = {}; }

  var useSel = document.getElementById('pk-use');
  var budSel = document.getElementById('pk-budget');
  var goBtn = document.getElementById('pk-go');
  var resetBtn = document.getElementById('pk-reset');
  var sumEl = document.getElementById('pk-rec-sum');
  var listEl = document.getElementById('pk-rec-list');
  var cmp = document.getElementById('pk-cmp');
  var table = document.getElementById('pk-cmp-table');
  var cards = Array.prototype.slice.call(document.querySelectorAll('.pk-card'));

  var MAX = 4;

  function txt(el) { return el ? (el.textContent || '').trim().replace(/\s+/g, ' ') : ''; }

  function pick() {
    var use = useSel ? useSel.value : 'any';
    var bud = budSel ? budSel.value : 'any';
    return cards.filter(function (c) {
      var catOk = use === 'any' || c.getAttribute('data-cat') === use;
      var tier = c.getAttribute('data-tier');
      var budOk;
      if (bud === 'any') budOk = true;
      else if (bud === 'low') budOk = (tier === 'low');
      else if (bud === 'mid') budOk = (tier === 'mid' || tier === 'low');
      else budOk = (tier === 'high' || tier === 'mid');
      return catOk && budOk;
    }).sort(function (a, b) {
      return (+a.getAttribute('data-rank')) - (+b.getAttribute('data-rank'));
    });
  }

  function labelOf(sel, val) {
    if (!sel) return '';
    for (var i = 0; i < sel.options.length; i++) if (sel.options[i].value === val) return sel.options[i].textContent;
    return '';
  }

  function render(matched) {
    listEl.innerHTML = '';
    table.innerHTML = '';
    if (!matched.length) {
      sumEl.textContent = T.empty || '';
      rec.hidden = false;
      cmp.hidden = true;
      return;
    }
    var shown = matched.slice(0, MAX);
    var sum = (T.tpl || '{n}')
      .replace('{n}', shown.length)
      .replace('{cat}', labelOf(useSel, useSel.value))
      .replace('{bud}', labelOf(budSel, budSel.value));
    if (shown.length < 3 && T.hint) sum += ' ' + T.hint;
    sumEl.textContent = sum;

    shown.forEach(function (card) {
      var ico = card.querySelector('.pk-ico');
      var name = txt(card.querySelector('.pk-id h3'));
      var sub = txt(card.querySelector('.pk-id p'));
      var tier = txt(card.querySelector('.pk-tier'));
      var pros = card.querySelectorAll('.pk-pros li');
      var cons = card.querySelectorAll('.pk-cons li');
      var href = card.querySelector('.pk-cta');

      var item = document.createElement('div');
      item.className = 'pk-r-item';

      var ic = document.createElement('span');
      ic.className = 'pk-r-ico';
      if (ico) ic.innerHTML = ico.querySelector('svg') ? ico.querySelector('svg').outerHTML : '';
      item.appendChild(ic);

      var body = document.createElement('div');
      body.className = 'pk-r-body';
      var h = document.createElement('h3');
      h.textContent = name;
      body.appendChild(h);
      var meta = document.createElement('p');
      meta.className = 'pk-r-meta';
      meta.textContent = tier + ' · ' + sub;
      body.appendChild(meta);

      var ul = document.createElement('ul');
      [].slice.call(pros, 0, 2).forEach(function (li) {
        var el = document.createElement('li');
        el.className = 'p';
        el.textContent = txt(li);
        ul.appendChild(el);
      });
      if (cons[0]) {
        var c = document.createElement('li');
        c.className = 'c';
        c.textContent = txt(cons[0]);
        ul.appendChild(c);
      }
      body.appendChild(ul);

      if (href) {
        var a = document.createElement('a');
        a.href = href.getAttribute('href');
        a.target = '_blank';
        a.rel = 'sponsored noopener noreferrer';
        a.textContent = T.cta || 'Check price on Amazon';
        body.appendChild(a);
      }
      item.appendChild(body);
      listEl.appendChild(item);
    });

    buildTable(shown);
  }

  function buildTable(shown) {
    if (!table || shown.length < 2) { cmp.hidden = true; return; }
    var keys = [];
    shown.forEach(function (card) {
      [].slice.call(card.querySelectorAll('.pk-specs li')).forEach(function (li) {
        var k = li.getAttribute('data-k');
        if (k && keys.indexOf(k) < 0) keys.push(k);
      });
    });
    if (!keys.length) { cmp.hidden = true; return; }

    var thead = document.createElement('thead');
    var trh = document.createElement('tr');
    var corner = document.createElement('th');
    corner.setAttribute('scope', 'col');
    corner.textContent = T.specCol || '';
    trh.appendChild(corner);
    shown.forEach(function (card) {
      var th = document.createElement('th');
      th.setAttribute('scope', 'col');
      th.textContent = txt(card.querySelector('.pk-id h3'));
      trh.appendChild(th);
    });
    thead.appendChild(trh);
    table.appendChild(thead);

    var tbody = document.createElement('tbody');

    // 첫 행: 가격대 (숫자 대신 티어만)
    if (T.tierRow) {
      var trT = document.createElement('tr');
      var thT = document.createElement('th');
      thT.setAttribute('scope', 'row');
      thT.textContent = T.tierRow;
      trT.appendChild(thT);
      shown.forEach(function (card) {
        var td = document.createElement('td');
        td.textContent = txt(card.querySelector('.pk-tier')) || '—';
        trT.appendChild(td);
      });
      tbody.appendChild(trT);
    }

    keys.forEach(function (k) {
      var tr = document.createElement('tr');
      var th = document.createElement('th');
      th.setAttribute('scope', 'row');
      th.textContent = k;
      tr.appendChild(th);
      shown.forEach(function (card) {
        var td = document.createElement('td');
        var li = card.querySelector('.pk-specs li[data-k="' + k.replace(/"/g, '\\"') + '"] span');
        td.textContent = li ? txt(li) : '—';
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    table.appendChild(tbody);
    cmp.hidden = false;
  }

  function apply(hideGrid) {
    var matched = pick();
    render(matched);
    if (hideGrid) {
      var ids = matched.map(function (c) { return c.id; });
      cards.forEach(function (c) { c.hidden = ids.indexOf(c.id) < 0; });
    }
    rec.hidden = false;
    if (resetBtn) resetBtn.hidden = false;
  }

  function reset() {
    cards.forEach(function (c) { c.hidden = false; });
    rec.hidden = true;
    if (resetBtn) resetBtn.hidden = true;
  }

  if (goBtn) goBtn.addEventListener('click', function () { apply(true); });
  if (resetBtn) resetBtn.addEventListener('click', reset);
  if (useSel) useSel.addEventListener('change', function () { if (!rec.hidden) apply(true); });
  if (budSel) budSel.addEventListener('change', function () { if (!rec.hidden) apply(true); });

  // 첫 화면: 조건 없이 상위 4개를 조용히 준비해 두지 않고, 사용자가 누를 때만 보여준다.
})();
