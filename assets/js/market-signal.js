/* =========================================================
   INSIGHT BRIEF — 유가↔플라스틱 시차 매입·관망 시그널
   이 페이지 시황표와 같은 공개 호가(동방재부 eastmoney)를 60초마다 읽어
   WTI · USD/KRW · DCE PP/LLDPE 조합으로 점수를 다시 계산합니다.
   응답이 없으면 HTML의 기준값(data-price/data-pct)으로 계산합니다.
   ========================================================= */
(function () {
  var card = document.getElementById('pr-signal-card');
  if (!card) return;

  var LANG = (document.documentElement.lang || 'ko').slice(0, 2);
  var TXT = {
    ko: {
      live: '실시간', ref: '기준값',
      buy: '원가 상승 압력이 우세합니다. 유가 상승분은 2~4주 뒤 수입 단가에 반영되므로, 필요 물량은 지금 계약 조건을 잡아두는 편이 낫습니다.',
      mid: '방향이 엇갈립니다. 한 번에 몰아 사지 말고 2~3회로 나눠 평균 단가를 관리하세요.',
      wait: '원가 하락 압력이 우세합니다. 급한 물량이 아니면 1~2주 더 지켜보며 견적을 다시 받아보세요.',
      head: function (o, f, d, s) { return 'WTI ' + o + ' · USD/KRW ' + f + ' · DCE ' + d + ' → 합계 ' + s + '점. '; }
    },
    en: {
      live: 'live', ref: 'reference',
      buy: 'Upward cost pressure dominates. Crude moves reach import prices 2–4 weeks later, so lock in terms now for the volume you actually need.',
      mid: 'Signals point in different directions. Avoid one large order; split into 2–3 purchases to manage the average price.',
      wait: 'Downward cost pressure dominates. Unless the volume is urgent, wait 1–2 weeks and re-quote.',
      head: function (o, f, d, s) { return 'WTI ' + o + ' · USD/KRW ' + f + ' · DCE ' + d + ' → total ' + s + '. '; }
    },
    zh: {
      live: '实时', ref: '基准值',
      buy: '成本上行压力占优。原油涨幅通常在 2~4 周后反映到进口单价，必要数量现在锁定合同条件更有利。',
      mid: '方向不一致。不要一次大量采购，分 2~3 次买入以管理平均单价。',
      wait: '成本下行压力占优。若非急需，建议再观察 1~2 周并重新询价。',
      head: function (o, f, d, s) { return 'WTI ' + o + ' · USD/KRW ' + f + ' · DCE ' + d + ' → 合计 ' + s + ' 分。'; }
    },
    ja: {
      live: 'リアルタイム', ref: '基準値',
      buy: 'コスト上昇圧力が優勢です。原油の上昇は2〜4週後に輸入単価へ反映されるため、必要な数量は今の条件で押さえる方が有利です。',
      mid: '方向が分かれています。一度にまとめ買いせず、2〜3回に分けて平均単価を管理してください。',
      wait: 'コスト下落圧力が優勢です。急ぎの数量でなければ1〜2週間様子を見て再見積もりしてください。',
      head: function (o, f, d, s) { return 'WTI ' + o + ' · USD/KRW ' + f + ' · DCE ' + d + ' → 合計 ' + s + '点。'; }
    }
  }[LANG] || null;
  if (!TXT) TXT = {
    live: 'live', ref: 'reference',
    buy: 'Upward cost pressure dominates.', mid: 'Signals point in different directions.',
    wait: 'Downward cost pressure dominates.',
    head: function (o, f, d, s) { return 'WTI ' + o + ' · USD/KRW ' + f + ' · DCE ' + d + ' → total ' + s + '. '; }
  };

  var items = {
    'WTI': card.querySelector('[data-code="WTI"]'),
    'USD/KRW': card.querySelector('[data-code="USD/KRW"]'),
    'DCE': card.querySelector('[data-code="DCE"]')
  };
  var verdictEl = document.getElementById('pr-verdict');
  var stateEl = document.getElementById('pr-sig-state');
  var whyEl = document.getElementById('pr-verdict-why');
  var fillEl = document.getElementById('pr-meter-fill');

  function num(el, attr, dflt) {
    var v = el ? parseFloat(el.getAttribute(attr)) : NaN;
    return isFinite(v) ? v : dflt;
  }

  function fmt(v, dec) {
    return (v > 0 ? '+' : '') + v.toFixed(dec) + '%';
  }

  function band(p) {
    if (p >= 1) return 1;
    if (p > 0) return 0.5;
    if (p > -1) return -0.5;
    return -1;
  }
  function fxBand(p) {
    if (p >= 0.3) return 0.5;
    if (p <= -0.3) return -0.5;
    return 0;
  }

  function paintItem(el, price, pct, dec) {
    if (!el) return;
    var b = el.querySelector('b');
    var i = el.querySelector('i');
    if (b) b.innerHTML = (dec ? price.toFixed(dec) : Math.round(price).toLocaleString('en-US')) + '<em></em>';
    if (i) {
      i.className = pct > 0 ? 'pr-up' : (pct < 0 ? 'pr-down' : 'is-flat');
      i.textContent = Math.abs(pct) < 0.005 ? '0.00%' : ((pct > 0 ? '▲' : '▼') + Math.abs(pct).toFixed(2) + '%');
    }
  }

  function render(oil, fx, dce, isLive) {
    /* 유가 ±1.0 · 중국 선물 ±1.0 · 환율 ±0.5 (0.3% 기준) */
    var score = Math.round((band(oil) + fxBand(fx) + band(dce)) * 10) / 10;

    var key = score >= 1 ? 'buy' : (score <= -1 ? 'wait' : 'mid');
    if (verdictEl) verdictEl.textContent = card.getAttribute(key === 'buy' ? 'data-buy' : key === 'wait' ? 'data-wait' : 'data-mid');
    if (whyEl) whyEl.textContent = TXT.head(fmt(oil, 2), fmt(fx, 2), fmt(dce, 2), (score > 0 ? '+' : '') + score.toFixed(1)) + TXT[key];
    if (fillEl) {
      var pos = Math.max(0, Math.min(100, (score + 2.5) / 5 * 100));
      fillEl.style.left = pos + '%';
    }
    if (stateEl) {
      var d = new Date();
      var hh = ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2);
      stateEl.textContent = isLive ? TXT.live + ' ' + hh : TXT.ref;
      stateEl.style.color = isLive ? '' : 'var(--muted)';
    }
  }

  function fromFallback() {
    render(num(items['WTI'], 'data-pct', 0), num(items['USD/KRW'], 'data-pct', 0), num(items['DCE'], 'data-pct', 0), false);
  }

  function refresh() {
    var ids = ['102.CL00Y', '114.pp2701', '114.l2701', '119.USDKRW'];
    var url = 'https://push2delay.eastmoney.com/api/qt/ulist.np/get?fltt=2&invt=2&fields=f2,f3,f4,f12,f13&secids=' +
      encodeURIComponent(ids.join(','));
    var ctrl = (typeof AbortController === 'function') ? new AbortController() : null;
    var t = setTimeout(function () { if (ctrl) ctrl.abort(); }, 9000);
    var opt = { cache: 'no-store', credentials: 'omit' };
    if (ctrl) opt.signal = ctrl.signal;
    fetch(url, opt).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    }).then(function (j) {
      clearTimeout(t);
      var diff = (j && j.data && j.data.diff) || [];
      var by = {};
      diff.forEach(function (it) { if (it && it.f12) by[String(it.f13) + '.' + String(it.f12).toUpperCase()] = it; });
      function get(id) {
        var it = by[id.toUpperCase()];
        if (!it || it.f3 == null || it.f3 === '-') return null;
        var pct = Number(it.f3), price = Number(it.f2);
        if (!isFinite(pct)) return null;
        return { pct: pct, price: isFinite(price) ? price : null };
      }
      var w = get('102.CL00Y'), pp = get('114.pp2701'), l = get('114.l2701'), fx = get('119.USDKRW');
      if (!w && !pp && !l && !fx) throw new Error('eastmoney: none');
      var oil = w ? w.pct : num(items['WTI'], 'data-pct', 0);
      var dceVals = [pp, l].filter(Boolean).map(function (x) { return x.pct; });
      var dce = dceVals.length ? dceVals.reduce(function (a, b) { return a + b; }, 0) / dceVals.length : num(items['DCE'], 'data-pct', 0);
      var fxv = fx ? fx.pct : num(items['USD/KRW'], 'data-pct', 0);
      if (w && w.price) paintItem(items['WTI'], w.price, w.pct, 2);
      if (fx && fx.price) paintItem(items['USD/KRW'], fx.price, fx.pct, 2);
      if (pp && pp.price) paintItem(items['DCE'], pp.price, dce, 0);
      render(oil, fxv, dce, true);
    }).catch(function () {
      clearTimeout(t);
      fromFallback();
    });
  }

  fromFallback();
  refresh();
  setInterval(function () {
    if (!document.hidden) refresh();
  }, 60000);
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden) refresh();
  });
})();
