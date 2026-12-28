/* =========================================================
   INSIGHT BRIEF — 주택청약 가점 계산기 (cheongyak-score)
   · 입력: 기준일(입주자모집공고일), 생년월일, 혼인 여부·혼인신고일,
           주택 소유 이력(없음·처분·보유)·처분일, 소형·저가주택 1호 예외,
           직계존속(본인·배우자)·미혼 직계비속 인원,
           청약통장 가입일(순위기산일)·배우자 가입일·최근 2년 가점제 당첨 여부
   · 계산: 무주택기간(32) + 부양가족 수(35) + 청약통장 가입기간(17) = 84점
           미성년 가입기간 5년 인정(2024.7.1 이후 공고분, 이전은 2년),
           배우자 통장 가입기간의 50%(최대 3점), 합산 17점 상한
   · 근거: 주택공급에 관한 규칙 제2조제8호·별표 1(가점제 적용기준, 2026.11.24 개정),
           제10조제6항(미성년 가입기간), 제28조(민영주택 일반공급),
           제53조(주택소유여부 판정기준), 국토교통부령 제1635호(2026.11.24 시행)
   · 모든 계산은 화면 안에서만 하고 서버로 아무것도 보내지 않습니다.
   ========================================================= */
(function () {
  'use strict';

  var D_2024_01_01 = Date.UTC(2024, 0, 1);
  var D_2024_03_25 = Date.UTC(2024, 2, 25);
  var D_2024_07_01 = Date.UTC(2024, 6, 1);
  var D_2026_11_24 = Date.UTC(2026, 10, 24);
  var D_2027_11_25 = Date.UTC(2027, 10, 25);
  var DAY = 86400000;

  function $(id) { return document.getElementById(id); }
  function val(id) { var el = $(id); return el ? String(el.value || '').trim() : ''; }
  function chk(id) { var el = $(id); return !!(el && el.checked); }
  function numSel(id) {
    var v = parseInt(val(id), 10);
    return isFinite(v) && v > 0 ? Math.min(v, 6) : 0;
  }
  function setText(id, text) { var el = $(id); if (el) el.textContent = text; }
  function chip(id, cls, value, desc) {
    var box = $(id);
    if (!box) return;
    box.className = 'cs-req' + (cls ? ' ' + cls : '');
    box.querySelector('.v').textContent = value;
    box.querySelector('.d').textContent = desc || '';
  }

  /* ---------- 날짜 도우미 (UTC 자정 기준) ---------- */
  function parseDate(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || ''));
    if (!m) return null;
    var y = +m[1], mo = +m[2], d = +m[3];
    var t = new Date(Date.UTC(y, mo - 1, d));
    if (t.getUTCFullYear() !== y || t.getUTCMonth() !== mo - 1 || t.getUTCDate() !== d) return null;
    return t.getTime();
  }
  function vd(id) { return parseDate(val(id)); }
  function fmt(t) {
    if (t === null || t === undefined) return '—';
    var d = new Date(t);
    var mm = ('0' + (d.getUTCMonth() + 1)).slice(-2);
    var dd = ('0' + d.getUTCDate()).slice(-2);
    return d.getUTCFullYear() + '-' + mm + '-' + dd;
  }
  function days(a, b) { return Math.round((b - a) / DAY); }
  function addMonths(t, n) {
    var d = new Date(t);
    var y = d.getUTCFullYear(), m = d.getUTCMonth() + n, day = d.getUTCDate();
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return Date.UTC(y, m, Math.min(day, last));
  }
  function addYears(t, n) { return addMonths(t, n * 12); }
  function ymd(a, b) {
    var da = new Date(a), db = new Date(b);
    var y = db.getUTCFullYear() - da.getUTCFullYear();
    var m = db.getUTCMonth() - da.getUTCMonth();
    var d = db.getUTCDate() - da.getUTCDate();
    if (d < 0) {
      m--;
      var pm = new Date(Date.UTC(db.getUTCFullYear(), db.getUTCMonth(), 0)).getUTCDate();
      d += pm;
    }
    if (m < 0) { y--; m += 12; }
    return { y: y, m: m, d: d };
  }
  function ymdText(a, b) {
    var p = ymd(a, b);
    var out = [];
    if (p.y > 0) out.push(p.y + '년');
    if (p.m > 0) out.push(p.m + '개월');
    if (out.length < 2) out.push(p.d + '일');
    return out.join(' ');
  }

  /* ---------- 점수표 ---------- */
  /* ① 무주택기간: 1년 미만 2점, 매 1년마다 +2점, 15년 이상 32점 */
  function housePtsFor(start, asOf) {
    if (start === null || asOf === null || asOf < start) return 0;
    var full = ymd(start, asOf).y;
    return Math.min(32, (full + 1) * 2);
  }
  /* ② 부양가족 수: 0명 5점, 1명당 +5점, 6명 이상 35점 */
  function depPtsFor(n) {
    if (n < 0) n = 0;
    return Math.min(35, 5 + n * 5);
  }
  /* ③ 청약통장 가입기간: 6개월 미만 1, 6개월~1년 2, 1년마다 +1, 15년 이상 17 */
  function accountPtsFor(join, asOf) {
    if (join === null || asOf === null || asOf < join) return 0;
    if (asOf < addMonths(join, 6)) return 1;
    if (asOf < addYears(join, 1)) return 2;
    return Math.min(17, 2 + Math.min(15, ymd(join, asOf).y));
  }
  /* 배우자 통장: 가입기간의 50%에 해당하는 기간의 점수, 최대 3점 */
  function spousePtsFor(join, asOf) {
    if (join === null || asOf === null || asOf < join) return 0;
    if (asOf < addYears(join, 1)) return 1;   /* 50% → 6개월 미만 */
    if (asOf < addYears(join, 2)) return 2;   /* 50% → 6개월~1년 미만 */
    return 3;                                  /* 50% → 1년 이상 */
  }

  /* 미성년 가입기간 절사: 2024.7.1 이후 공고 5년(2023.12.31 이전 인정분은 2년), 이전 공고 2년 */
  function minorAdjust(join, birth, asOf) {
    var res = { eff: join, cut: 0, note: '' };
    if (join === null || birth === null || asOf === null) return res;
    var adult = addYears(birth, 19);
    if (!(join < adult)) return res;
    var end = adult < asOf ? adult : asOf;
    if (!(join < end)) return res;
    var total = days(join, end);
    var allowed;
    if (asOf < D_2024_07_01) {
      allowed = Math.min(total, 730);
      if (allowed < total) res.note = 'd2';
    } else {
      var preEnd = Math.min(end, D_2024_01_01);
      var pre = preEnd > join ? Math.min(days(join, preEnd), 730) : 0;
      var postStart = Math.max(join, D_2024_01_01);
      var post = end > postStart ? days(postStart, end) : 0;
      allowed = Math.min(pre + post, 1826);
    }
    if (allowed < total) {
      res.eff = end - allowed * DAY;
      res.cut = total - allowed;
    }
    return res;
  }

  function render() {
    var asOf = vd('cs-date');
    var birth = vd('cs-birth');
    var married = val('cs-married') === 'yes';
    var marryDate = married ? vd('cs-marrydate') : null;
    var own = val('cs-own');
    var soldDate = own === 'sold' ? vd('cs-solddate') : null;
    var small = chk('cs-small');
    var par1 = numSel('cs-par1');
    var par2 = numSel('cs-par2');
    var kids = numSel('cs-kids');
    var join = vd('cs-join');
    var spouseJoin = vd('cs-spousejoin');
    var winner = chk('cs-winner');

    /* 표시 전환 */
    var mr = $('cs-marry-row'); if (mr) mr.hidden = !married;
    var sr = $('cs-sold-row'); if (sr) sr.hidden = !(own === 'sold' && !small);
    var sj = $('cs-spousejoin-row'); if (sj) sj.hidden = !married;

    var checks = [];
    function check(k, text) { checks.push({ k: k, text: text }); }

    if (asOf === null || birth === null) {
      setText('cs-k-total', '—');
      setText('cs-k-total-sub', '기준일·생년월일을 입력하세요');
      setText('cs-k-house', '—'); setText('cs-k-house-sub', '');
      setText('cs-k-dep', '—'); setText('cs-k-dep-sub', '');
      setText('cs-k-acc', '—'); setText('cs-k-acc-sub', '');
      chip('cs-st-house', 'is-check', '—', '');
      chip('cs-st-dep', 'is-check', '—', '');
      chip('cs-st-acc', 'is-check', '—', '');
      chip('cs-st-elig', 'is-check', '—', '');
      setText('cs-verdict-msg', '기준일(입주자모집공고일)과 생년월일을 넣으면 84점 만점 가점이 여기에 나옵니다.');
      var vb0 = $('cs-verdict'); if (vb0) vb0.className = 'vw-verdict';
      return;
    }

    /* ---------- ① 무주택기간 ---------- */
    var age30 = addYears(birth, 30);
    var under30single = (asOf < age30) && !married;
    var base = age30;
    if (married && marryDate !== null && marryDate < age30) base = marryDate;
    var ownedNow = (own === 'now') && !small;
    var start = null;
    var housePts = 0;
    var houseReason = '';
    if (ownedNow) {
      housePts = 0;
      houseReason = '공고일 현재 주택 소유(무주택 아님)';
    } else if (under30single) {
      housePts = 0;
      houseReason = '만 30세 미만 미혼 — 0점';
    } else {
      start = base;
      if (own === 'sold' && !small && soldDate !== null && soldDate > start) start = soldDate;
      if (asOf >= start) {
        housePts = housePtsFor(start, asOf);
      } else {
        housePts = 0;
      }
    }

    /* ---------- ② 부양가족 ---------- */
    var spouseCount = married ? 1 : 0;
    var depN = spouseCount + par1 + par2 + kids;
    var depPts = depPtsFor(depN);

    /* ---------- ③ 청약통장 ---------- */
    var adj = minorAdjust(join, birth, asOf);
    var myPts = join === null ? 0 : accountPtsFor(adj.eff, asOf);
    var spPts = 0;
    if (married && spouseJoin !== null && asOf >= D_2024_03_25) {
      spPts = spousePtsFor(spouseJoin, asOf);
    }
    var accRaw = myPts + spPts;
    var accPts = Math.min(17, accRaw);

    /* ---------- 자격 ---------- */
    var excl = [];
    if (ownedNow) excl.push('1주택 세대(가점제 제외, 추첨제)');
    if (winner) excl.push('최근 2년 이내 가점제 당첨 세대(가점제 제외)');
    var eligible = excl.length === 0;

    var total = housePts + depPts + accPts;

    /* ---------- KPI ---------- */
    setText('cs-k-total', total + '점');
    setText('cs-k-total-sub', '/ 84점 만점 · 만점까지 ' + Math.max(0, 84 - total) + '점');

    setText('cs-k-house', housePts + '점');
    if (ownedNow) setText('cs-k-house-sub', '주택 소유 — 0점 / 32');
    else if (under30single) setText('cs-k-house-sub', '만 30세 미만 미혼 — 0점 / 32');
    else if (start !== null && asOf > start) setText('cs-k-house-sub', ymdText(start, asOf) + ' · / 32');
    else setText('cs-k-house-sub', '0년 · / 32');

    setText('cs-k-dep', depPts + '점');
    setText('cs-k-dep-sub', depN + '명 (본인 제외) · / 35');

    setText('cs-k-acc', accPts + '점');
    setText('cs-k-acc-sub', '본인 ' + myPts + ' + 배우자 ' + spPts + (accRaw > 17 ? ' (합산 상한 17)' : '') + ' · / 17');

    /* ---------- 단계 칩 ---------- */
    chip('cs-st-house', ownedNow || under30single ? 'is-fail' : (housePts >= 32 ? 'is-pass' : ''),
      housePts + '점',
      ownedNow ? '주택 소유 — 0점' : under30single ? '만 30세 미만 미혼 — 0점' : (start !== null && asOf > start ? ymdText(start, asOf) + ' · ' + fmt(start) + ' 기산' : '기산일 이후 기간 없음'));

    chip('cs-st-dep', 'is-pass', depPts + '점',
      '배우자 ' + spouseCount + ' + 직계존속 ' + (par1 + par2) + ' + 직계비속 ' + kids + ' = ' + depN + '명');

    chip('cs-st-acc', accPts >= 17 ? 'is-pass' : '',
      accPts + '점',
      join === null ? '청약통장 미가입' : ('가입 ' + (adj.eff <= asOf ? ymdText(adj.eff, asOf) : '0일') + (spPts ? ' · 배우자 +' + spPts : '') + (adj.cut ? ' · 미성년 절사' : '')));

    chip('cs-st-elig', eligible ? 'is-pass' : 'is-fail',
      eligible ? '가점제 대상' : '가점제 제외',
      eligible ? '무주택 세대 · 최근 2년 미당첨' : excl.join(' · '));

    /* ---------- 판정 문장 ---------- */
    var msg = '총점 ' + total + '점 / 84점 — 무주택기간 ' + housePts + '점 · 부양가족 ' + depPts + '점 · 청약통장 ' + accPts + '점. ';
    if (total >= 84) msg += '만점(84점)입니다. ';
    else msg += '만점까지 ' + (84 - total) + '점 남았습니다. ';
    if (!eligible) msg += '다만 ' + excl.join(', ') + ' 사유로 이 점수는 가점제가 아닌 추첨제 참고용입니다 — 공고문의 가점제 적용 여부를 확인하세요.';
    else msg += '최종 점수는 청약홈·은행의 순위확인서 자동 산정값과 대조하세요.';
    setText('cs-verdict-msg', msg);
    var vb = $('cs-verdict');
    if (vb) vb.className = 'vw-verdict ' + (eligible ? 'is-pass' : 'is-fail');

    /* ---------- 보조 패널 ---------- */
    if (ownedNow) {
      setText('cs-p-base', '공고일 현재 주택 소유 — 무주택 아님');
    } else if (under30single) {
      setText('cs-p-base', fmt(age30) + ' (만 30세 생일 전 — 미성년 아님, 0점)');
    } else if (start !== null) {
      var br = (married && marryDate !== null && marryDate < age30) ? '만 30세 전 혼인신고일' : '만 30세 생일';
      if (own === 'sold' && !small && soldDate !== null && soldDate > base) br = '주택 처분일(무주택이 된 날)';
      if (small) br += ' · 소형·저가주택 1호 예외';
      setText('cs-p-base', fmt(start) + ' (' + br + ')');
    } else {
      setText('cs-p-base', '—');
    }
    setText('cs-p-house', (ownedNow || under30single) ? '—' : (start !== null && asOf > start ? ymdText(start, asOf) + ' → ' + housePts + '점' : '0일 → 0점'));
    setText('cs-p-dep', depN + '명 (배우자 ' + spouseCount + ' · 본인 존속 ' + par1 + ' · 배우자 존속 ' + par2 + ' · 직계비속 ' + kids + ') → ' + depPts + '점');
    if (join === null) {
      setText('cs-p-acc', '청약통장 미가입 → 0점');
    } else {
      var accTxt = fmt(adj.eff) + ' 가입 · ' + (asOf > adj.eff ? ymdText(adj.eff, asOf) : '0일') + ' → 본인 ' + myPts + '점';
      if (adj.cut > 0) accTxt += ' (미성년 ' + ymdText(asOf - adj.cut * DAY, asOf) + ' 절사)';
      setText('cs-p-acc', accTxt);
    }
    if (spouseJoin !== null && married) {
      setText('cs-p-spouse', (asOf >= D_2024_03_25 ? '+' + spPts + '점' : '0점 (2024.3.25 이전 공고분은 배우자 가산 없음)') + ' · 배우자 가입 ' + (asOf > spouseJoin ? ymdText(spouseJoin, asOf) : '0일'));
    } else {
      setText('cs-p-spouse', '배우자 통장 없음 또는 미혼 → 0점');
    }

    /* 다음 점수 */
    var nextTxt = [];
    if (!ownedNow && !under30single && start !== null && housePts < 32 && asOf >= start) {
      var fullH = ymd(start, asOf).y;
      var nextDate = addYears(start, fullH + 1);
      if (nextDate > asOf) nextTxt.push('무주택기간 ' + fmt(nextDate) + '에 ' + Math.min(32, housePts + 2) + '점(' + ymdText(asOf, nextDate) + ' 후)');
    }
    if (join !== null && myPts < 17) {
      var nextAccDate;
      if (asOf < addMonths(adj.eff, 6)) nextAccDate = addMonths(adj.eff, 6);
      else if (asOf < addYears(adj.eff, 1)) nextAccDate = addYears(adj.eff, 1);
      else nextAccDate = addYears(adj.eff, ymd(adj.eff, asOf).y + 1);
      if (nextAccDate > asOf) nextTxt.push('청약통장 ' + fmt(nextAccDate) + '에 ' + Math.min(17, myPts + 1) + '점(' + ymdText(asOf, nextAccDate) + ' 후)');
    }
    setText('cs-p-next', nextTxt.length ? nextTxt.join(' · ') : '이미 항목별 상한(무주택 32·통장 17) 도달');
    setText('cs-p-note', asOf >= D_2026_11_24
      ? '2026.11.24 이후 공고분: 부양가족은 같은 등본에 등재되고 ' + '같이 거주' + '하는 경우에만 인정됩니다. 30세 이상 미혼 직계비속 3년 요건과 해외 90일 초과 체류 제외는 2027.11.25 공고분부터입니다.'
      : '부양가족은 공고일 현재 같은 세대별 주민등록표에 등재된 세대원 기준입니다(같이 거주 요건은 2026.11.24 공고분부터 적용).');

    /* ---------- 내역 표 ---------- */
    var tbody = $('cs-break');
    if (tbody) {
      var rows = [
        ['① 무주택기간', ownedNow ? '공고일 현재 주택 소유 — 무주택 아님'
          : under30single ? '만 30세 미만 미혼 무주택 — 0점'
            : (start !== null ? fmt(start) + ' 기산 → ' + fmt(asOf) + ' · ' + ymdText(start, asOf) : '—'), housePts + '점 / 32'],
        ['② 부양가족 수', '배우자 ' + spouseCount + ' + 직계존속 ' + par1 + ' + 배우자 직계존속 ' + par2 + ' + 미혼 직계비속 ' + kids + ' = ' + depN + '명', depPts + '점 / 35'],
        ['③ 청약통장 가입기간', join === null ? '통장 미가입' : (fmt(adj.eff) + ' 가입 · ' + ymdText(adj.eff, asOf) + (adj.cut ? ' (미성년 절사)' : '') + ' · 본인 ' + myPts + ' + 배우자 ' + spPts), accPts + '점 / 17'],
        ['합계', '무주택기간 + 부양가족 수 + 청약통장', '<b>' + total + '점</b> / 84']
      ];
      tbody.innerHTML = rows.map(function (r) {
        return '<tr><td>' + r[0] + '</td><td>' + r[1] + '</td><td class="num">' + r[2] + '</td></tr>';
      }).join('');
    }

    /* ---------- 체크리스트 ---------- */
    if (ownedNow) check('no', '공고일 현재 주택(분양권 포함)을 소유하고 있어 무주택기간이 0점이고, 1주택 세대는 가점제 대상에서 제외됩니다(추첨제). 일부 공고(제28조 제2항 제1호나목·제2호나목 지역)는 예외이니 공고문을 확인하세요.');
    if (winner) check('no', '최근 2년 이내에 가점제로 다른 주택에 당첨된 자의 세대는 가점제 대상에서 제외됩니다(별표 1 비고 1, 제28조 제6항).');
    if (under30single) check('note', '만 30세 미만 미혼 무주택자는 무주택기간 가점이 0점입니다(만 30세가 되는 날부터 기산).');
    if (!ownedNow && !under30single && start !== null) {
      if (married && marryDate !== null && marryDate < age30) check('ok', '만 30세 전 혼인(' + fmt(marryDate) + ')이라 혼인신고일부터 무주택기간을 기산했습니다.');
      else check('ok', '만 30세가 되는 ' + fmt(age30) + '부터 무주택기간을 기산했습니다.');
      if (own === 'sold' && !small && soldDate !== null) {
        if (soldDate > base) check('ok', '주택을 처분한 ' + fmt(soldDate) + '부터 무주택기간을 셉니다(기산일과 처분일 중 늦은 날). 2회 이상 소유했다면 가장 최근에 무주택자가 된 날을 넣으세요.');
        else check('note', '처분일이 기산일보다 앞서 기산일(' + fmt(base) + ')부터 셉니다.');
      }
      if (start > asOf) check('note', '기산일(' + fmt(start) + ')이 공고일보다 늦어 아직 무주택기간이 없습니다.');
    }
    if (small) check('note', '소형·저가주택(전용 60㎡ 이하, 공시가격 수도권 1.3억·비수도권 0.8억 원 이하) 1호는 보유기간을 무주택기간으로 인정합니다(제53조 제9호). 공고문의 가격 기준은 공고일 기준입니다.');
    if (married && marryDate === null) check('note', '혼인신고일을 넣으면 만 30세 전 혼인 여부를 반영합니다. 비워 두면 만 30세 생일부터 기산합니다.');
    if (join === null) check('no', '청약통장 가입일이 없으면 가입기간 점수가 0점이고 1순위 자격도 확인해야 합니다.');
    else {
      if (adj.cut > 0) check('note', '미성년 가입기간은 최대 5년만 인정되어 ' + ymdText(asOf - adj.cut * DAY, asOf) + '을 빼고 ' + fmt(adj.eff) + '부터 셉니다(제10조제6항, 2024.7.1 이후 공고분). 2023.12.31 이전 인정분은 최대 2년입니다.' + (adj.note === 'd2' ? ' 2024.7.1 이전 공고분은 2년만 인정됩니다.' : ''));
      else check('ok', '청약통장은 최초 가입일(' + fmt(join) + ')부터 ' + fmt(asOf) + '까지 ' + ymdText(join, asOf) + '입니다(명의변경·종류 변경·예치금 변경과 무관).');
      if (spouseJoin !== null && married) {
        if (asOf < D_2024_03_25) check('note', '배우자 통장 가산(최대 3점)은 2024.3.25 이후 공고분부터 적용됩니다.');
        else check('ok', '배우자 통장 가입기간의 50%에 해당하는 기간으로 ' + spPts + '점을 더했습니다(최대 3점, 본인과 합산 17점 상한).');
      }
      if (accRaw > 17) check('note', '본인 ' + myPts + '점 + 배우자 ' + spPts + '점 = ' + accRaw + '점이지만 합산 상한 17점으로 계산했습니다.');
    }
    if (depN > 0) {
      if (spouseCount) check('ok', '배우자는 같은 등본에 없어도(분리세대) 부양가족으로 포함됩니다.');
      if (par1 + par2 > 0) check('note', '직계존속은 신청자가 세대주이고, 최근 3년 이상 계속 같은 등본에 등재되고 같이 거주하며, 직계존속(그 배우자 포함)이 주택을 소유하지 않아야 부양가족으로 인정됩니다.');
      if (kids > 0) check('note', '미혼 직계비속은 같은 등본에 등재(30세 이상은 최근 1년 이상 — 2027.11.25 공고분부터 3년 이상)되고 같이 거주해야 인정됩니다. 혼인한 적이 있는 자녀는 제외됩니다.');
      if (depN >= 6) check('note', '부양가족 6명 이상은 35점 상한입니다.');
    }
    if (asOf >= D_2026_11_24) check('note', '2026.11.24 이후 공고분은 부양가족에게 "같이 거주" 요건이 적용되고, 가점제 당첨 시 요양급여 내역에 더해 건강보험자격득실확인서를 제출합니다(제23조 제2항 제11호).');
    if (asOf >= D_2027_11_25) check('note', '2027.11.25 이후 공고분은 30세 이상 미혼 직계비속 3년 이상 등재와 최근 3년 내 90일 초과 해외 체류자 제외 규정이 적용됩니다.');
    if (eligible) check('ok', '공고일 기준 무주택 세대이고 최근 2년 이내 가점제 당첨 이력이 없어 가점제 대상입니다. 최종 확인은 청약홈 청약가점계산·순위확인서로 하세요.');

    var ul = $('cs-checks');
    if (ul) {
      ul.innerHTML = checks.map(function (c) {
        var mark = c.k === 'ok' ? '확인' : (c.k === 'no' ? '제외' : '주의');
        return '<li class="is-' + c.k + '"><span class="m">' + mark + '</span><span>' + c.text + '</span></li>';
      }).join('');
    }
  }

  function bind() {
    var box = $('cs-calc');
    if (!box) return;
    var els = box.querySelectorAll('input, select');
    for (var i = 0; i < els.length; i++) {
      els[i].addEventListener('input', render);
      els[i].addEventListener('change', render);
    }
    render();
  }

  if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
    else bind();
  }

  /* QA 하네스용 (브라우저에서는 전역 오염 없음) */
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
      parseDate: parseDate, addMonths: addMonths, addYears: addYears, ymd: ymd,
      housePtsFor: housePtsFor, depPtsFor: depPtsFor, accountPtsFor: accountPtsFor,
      spousePtsFor: spousePtsFor, minorAdjust: minorAdjust
    };
  }
})();
