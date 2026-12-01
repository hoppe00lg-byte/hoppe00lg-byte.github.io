/* =========================================================
   INSIGHT BRIEF — AI 검색(GEO·AEO) 진단·원고 생성기 (2026-12-01)
   · 12개 항목 100점 채점 + 감점 사유·개선 로드맵
   · 같은 입력으로 보도자료·기사 초안 / FAQ 5쌍 / JSON-LD 를 조립
   · 화면 문구는 geo.html 의 <script id="iv-str"> 에서만 가져옵니다
     (이 파일에는 사용자에게 보이는 문장을 두지 않습니다).
   · 입력값은 브라우저 안에서만 쓰고 어디로도 보내지 않습니다.
   ========================================================= */
(function (global) {
  "use strict";

  var IV = global.IV;
  if (!IV) return;

  var LANG = IV.lang;
  function t(k, v) { return IV.t(k, v); }
  function esc(s) { return IV.esc(s == null ? "" : String(s)); }
  function $(id) { return document.getElementById(id); }

  /* ---------- 12개 항목(배점 합계 100) ---------- */
  var ITEMS = [
    { id: "site",   w: 12, eff: "mid",  time: "week"  },
    { id: "schema", w: 12, eff: "low",  time: "30"    },
    { id: "faq",    w: 10, eff: "low",  time: "h2"    },
    { id: "qa",     w: 10, eff: "mid",  time: "day"   },
    { id: "robots", w: 10, eff: "low",  time: "30"    },
    { id: "llms",   w: 4,  eff: "low",  time: "30"    },
    { id: "cite",   w: 12, eff: "high", time: "month" },
    { id: "naver",  w: 6,  eff: "mid",  time: "h2"    },
    { id: "entity", w: 8,  eff: "low",  time: "h2"    },
    { id: "gbp",    w: 6,  eff: "mid",  time: "h2"    },
    { id: "fresh",  w: 6,  eff: "low",  time: "30"    },
    { id: "price",  w: 4,  eff: "low",  time: "h2"    }
  ];

  /* ---------- 한국어 조사(받침) ---------- */
  var PAIRS = {
    "은": ["은", "는"], "이": ["이", "가"], "을": ["을", "를"],
    "과": ["과", "와"], "으로": ["으로", "로"], "이란": ["이란", "란"], "의": ["의", "의"]
  };
  function hasJong(word) {
    var s = String(word == null ? "" : word).trim();
    if (!s) return false;
    var ch = s.charAt(s.length - 1), c = ch.charCodeAt(0);
    if (c >= 0xAC00 && c <= 0xD7A3) return ((c - 0xAC00) % 28) > 0;
    if (/[0-9]/.test(ch)) return "013678".indexOf(ch) >= 0;      /* 영·일·삼·육·칠·팔 */
    if (/[A-Za-z]/.test(ch)) return "bcdgklmnpqrstxz".indexOf(ch.toLowerCase()) >= 0;
    return false;
  }
  var NORM = { "를": "을", "는": "은", "가": "이", "와": "과", "로": "으로", "란": "이란" };
  function josa(word, key) {
    if (LANG !== "ko") return word;
    key = NORM[key] || key || "은";
    var p = PAIRS[key] || PAIRS["은"];
    var jong = hasJong(word);
    /* 받침 ㄹ 뒤에는 '으로'가 아니라 '로'를 씁니다(서울로, 월정액으로). */
    if (key === "으로" && jong) {
      var s = String(word).trim(), c = s.charCodeAt(s.length - 1);
      if (c >= 0xAC00 && c <= 0xD7A3 && ((c - 0xAC00) % 28) === 8) return word + "로";
    }
    return word + (jong ? p[0] : p[1]);
  }

  /* ---------- 문장 틀 채우기 ---------- */
  function tidy(s) {
    return String(s)
      .replace(/([.。])\s*([.。])/g, "$1")
      .replace(/\s+([,.;:。、])/g, "$1")
      .replace(/[ \t]{2,}/g, " ")
      .replace(/\(\s*\)/g, "")
      .replace(/\n{3,}/g, "\n\n")
      .trim();
  }
  function fill(tpl, vars) {
    if (!tpl) return "";
    var out = String(tpl).replace(/\{(\w+)(?::([^}]+))?\}/g, function (m, k, j) {
      var v = vars[k];
      if (v === undefined || v === null || v === "") return "";
      return j ? josa(v, j) : String(v);
    });
    return tidy(out);
  }

  /* ---------- 입력 읽기 ---------- */
  function val(id) { var n = $(id); return n ? String(n.value || "").trim() : ""; }
  function lines(id) {
    return val(id).split(/\r?\n/).map(function (s) { return s.trim(); }).filter(Boolean);
  }
  function absUrl(u) {
    if (!u) return "";
    if (/^https?:\/\//i.test(u)) return u;
    return "https://" + u.replace(/^\/+/, "");
  }

  function read() {
    var st = {
      brand: val("geo-brand"),
      cat: val("geo-cat"),
      url: absUrl(val("geo-url")),
      product: val("geo-product"),
      audience: val("geo-audience"),
      contact: val("geo-contact"),
      strengths: lines("geo-strengths").slice(0, 5),
      questions: lines("geo-questions").slice(0, 3),
      picks: {},
      got: 0,
      lost: 0
    };
    ITEMS.forEach(function (it) {
      var n = $("geo-" + it.id);
      var f = n ? parseFloat(n.value) / 2 : 0;     /* 선택값 0·1·2 → 0 · 0.5 · 1 */
      if (isNaN(f)) f = 0;
      st.picks[it.id] = f;
      st.got += it.w * f;
    });
    st.got = Math.round(st.got);
    st.lost = 100 - st.got;
    var rows = [];
    ITEMS.forEach(function (it) {
      var got = Math.round(it.w * st.picks[it.id]);
      rows.push({
        id: it.id, w: it.w, got: got, lost: it.w - got,
        label: t("it_" + it.id), hint: t("ih_" + it.id),
        reason: st.picks[it.id] === 1 ? "" : t("r_" + it.id),
        fix: st.picks[it.id] === 1 ? "" : t("f_" + it.id),
        eff: it.eff, time: it.time
      });
    });
    st.rows = rows;
    return st;
  }

  /* ---------- 등급 ---------- */
  function gradeOf(score) {
    if (score >= 85) return "A";
    if (score >= 70) return "B";
    if (score >= 50) return "C";
    if (score >= 30) return "D";
    return "E";
  }
  function gradeClass(g) {
    return g === "A" || g === "B" ? "ok" : (g === "C" ? "warn" : "bad");
  }

  /* ---------- 진단 결과 ---------- */
  function renderScore(st) {
    var box = $("geo-out");
    if (!box) return;
    var score = st.got, g = gradeOf(score);
    var lost = st.rows.filter(function (r) { return r.lost > 0; })
      .sort(function (a, b) { return b.lost - a.lost || a.w - b.w; });
    var top3 = lost.slice(0, 3);
    var win = top3.reduce(function (s, r) { return s + r.lost; }, 0);

    var h = '<div class="iv-sec-head"><h2>' + esc(t("res_t")) + "</h2><span>" + esc(t("resKicker")) + "</span></div>";

    /* 점수 게이지 */
    h += '<div class="iv-score"><div class="iv-dial" style="background:conic-gradient(var(--accent) '
      + Math.round(score * 3.6) + 'deg, var(--paper-3) 0)"><b>' + score + "<small>/100</small></b></div>"
      + '<div class="iv-score-body"><h3>' + esc(g + " · " + t("g" + g)) + "</h3>"
      + "<p>" + esc(t("b" + g)) + "</p>";
    if (top3.length) {
      h += "<ul>" + top3.map(function (r) {
        return "<li>" + esc(r.label) + " <b>−" + r.lost + "</b></li>";
      }).join("") + "</ul>";
    }
    h += "</div></div>";

    /* 지표 */
    h += '<div class="iv-kpis">'
      + '<div class="iv-kpi is-key"><dt>' + esc(t("kScore")) + "</dt><dd>" + score
      + "<small>" + esc(t("kScoreSub")) + "</small></dd></div>"
      + '<div class="iv-kpi"><dt>' + esc(t("kGrade")) + "</dt><dd>" + g + "</dd></div>"
      + '<div class="iv-kpi' + (lost.length ? " is-bad" : " is-ok") + '"><dt>' + esc(t("kLost")) + "</dt><dd>"
      + lost.length + "<small>" + esc(t("kLostSub")) + "</small></dd></div>"
      + '<div class="iv-kpi"><dt>' + esc(t("kWin")) + "</dt><dd>+" + win
      + "<small>" + esc(t("kWinSub")) + "</small></dd></div>"
      + "</div>";

    /* 항목별 표 */
    h += '<div class="iv-tbl-wrap"><table class="iv-tbl"><caption>' + esc(t("tbl_t")) + "</caption><thead><tr>"
      + '<th class="l">' + esc(t("thItem")) + "</th><th>" + esc(t("thW")) + "</th><th>" + esc(t("thGot")) + "</th>"
      + '<th class="l">' + esc(t("thFix")) + "</th></tr></thead><tbody>";
    st.rows.forEach(function (r) {
      var cls = r.lost >= 8 ? "hl" : "";
      h += "<tr" + (cls ? ' class="' + cls + '"' : "") + '><td class="l"><b>' + esc(r.label) + "</b><span>"
        + esc(r.hint) + "</span></td>"
        + '<td class="n">' + r.w + '</td><td class="n">' + r.got + "</td>"
        + '<td class="l">' + (r.lost > 0
          ? "<span><b>" + esc(r.reason) + "</b> " + esc(r.fix) + "</span>"
          : '<span class="geo-ok">—</span>') + "</td></tr>";
    });
    h += "</tbody></table></div>";

    /* 로드맵 */
    if (lost.length) {
      h += '<div class="geo-sub"><h3>' + esc(t("road_t")) + "</h3><p>" + esc(t("road_n")) + "</p></div>";
      h += '<div class="iv-tbl-wrap"><table class="iv-tbl"><thead><tr>'
        + '<th class="l">' + esc(t("thNo")) + "</th><th>" + esc(t("thGain")) + "</th>"
        + '<th>' + esc(t("thEff")) + "</th><th>" + esc(t("thTime")) + "</th>"
        + '<th class="l">' + esc(t("thTodo")) + "</th></tr></thead><tbody>";
      lost.slice(0, 5).forEach(function (r, i) {
        h += '<tr><td class="l n">' + (i + 1) + '</td><td class="n">+' + r.lost + "</td>"
          + '<td class="n">' + esc(t("ef_" + r.eff)) + '</td><td class="n">' + esc(t("tm_" + r.time)) + "</td>"
          + '<td class="l"><b>' + esc(r.label) + "</b><span>" + esc(r.fix) + "</span></td></tr>";
      });
      h += "</tbody></table></div>";

      var quick = lost.filter(function (r) { return r.eff === "low"; }).slice(0, 3);
      if (quick.length) {
        h += '<div class="iv-risks"><h4>' + esc(t("quick_t")) + "</h4><ul>"
          + quick.map(function (r) { return "<li><b>" + esc(r.label) + "</b> — " + esc(r.fix) + "</li>"; }).join("")
          + "</ul></div>";
      }
    } else {
      h += '<div class="iv-verdict ok"><p>' + esc(t("noLoss")) + "</p></div>";
    }
    box.innerHTML = h;
  }

  /* ---------- 원고 생성 ---------- */
  function ensureQ(q) {
    var s = String(q).trim();
    if (!/[?？]$/.test(s)) s += LANG === "zh" || LANG === "ja" ? "？" : "?";
    return s;
  }
  function normQ(q) {
    return String(q).toLowerCase().replace(/[\s?？.。!！]/g, "");
  }

  /* 질문마다 같은 문단이 반복되지 않도록 세 가지 문형을 돌려 씁니다. */
  function answerFor(st, v, i) {
    var hasB = st.product && st.cat && v.s1;
    var hasC = st.product && st.audience && v.s1 && st.cat;
    var variant = "A";
    if (i % 3 === 1 && hasB) variant = "B";
    else if (i % 3 === 2 && hasC) variant = "C";
    var key = "j_ans" + (variant === "A" ? "" : variant) + (st.contact ? "" : "_nocontact");
    if (!t(key)) key = st.contact ? "j_ans" : "j_ans_nocontact";
    return fill(t(key), v);
  }

  function buildArticle(st) {
    var s1 = st.strengths[0] || "";
    var v = { brand: st.brand, product: st.product, category: st.cat, audience: st.audience,
              s1: s1, contact: st.contact, url: st.url };
    var deck = "";
    if (st.audience && s1) deck = fill(t("j_deck"), v);
    else if (s1) deck = fill("{s1}.", v);
    var lead = st.audience && s1 ? fill(t("j_lead"), v)
      : st.audience ? fill(t("j_lead_nos"), v)
      : s1 ? fill(t("j_lead_noaud"), v)
      : fill(t("j_lead_bare"), v);

    var secs = [];
    if (st.product) {
      secs.push({ h: fill(t("j_h2_what"), v), p: st.audience ? fill(t("j_what"), v) : fill(t("j_lead_bare"), v) });
    }
    if (st.strengths.length) {
      secs.push({ h: fill(t("j_h2_strength"), v), p: fill(t("j_strength_intro"), v), ul: st.strengths.slice() });
    }
    st.questions.forEach(function (q, i) {
      secs.push({ h: ensureQ(q), p: answerFor(st, v, i) });
    });

    var quote = "";
    if (st.product && s1) {
      quote = fill(t("j_quote"), v);
    }
    return {
      title: s1 ? fill(t("j_title"), v) : fill(t("j_title_nos"), v),
      deck: deck, lead: lead, secs: secs,
      quote: quote, attrib: quote ? fill(t("j_attrib"), v) : ""
    };
  }

  function buildFaq(st) {
    var v = { brand: st.brand, product: st.product, category: st.cat, audience: st.audience,
              s1: st.strengths[0] || "", contact: st.contact, url: st.url };
    var out = [];
    if (st.product) out.push({ q: fill(t("j_f1q"), v), a: fill(t("j_f1a"), v) });
    st.questions.forEach(function (q, i) {
      var qq = ensureQ(q);
      if (out.some(function (x) { return normQ(x.q) === normQ(qq); })) return;
      out.push({ q: qq, a: answerFor(st, v, i) });
    });
    if (out.length < 5) out.push({ q: fill(t("j_f3q"), v), a: st.contact ? fill(t("j_f3a"), v) : fill(t("j_f3a_nocontact"), v) });
    if (out.length < 5) out.push({ q: fill(t("j_f2q"), v), a: st.audience ? fill(t("j_f2a"), v) : fill(t("j_f3a_nocontact"), v) });
    if (out.length < 5) out.push({ q: fill(t("j_f4q"), v), a: st.url ? fill(t("j_f4a"), v) : fill(t("j_f4a_nourl"), v) });
    return out.slice(0, 5);
  }

  function articleText(art, faq) {
    var out = [art.title];
    if (art.deck) out.push(art.deck);
    out.push("", art.lead);
    art.secs.forEach(function (s) {
      out.push("", s.h);
      if (s.p) out.push(s.p);
      if (s.ul) s.ul.forEach(function (x) { out.push("- " + x); });
    });
    if (art.quote) out.push("", t("j_quote_label"), art.quote, art.attrib);
    out.push("", t("j_h2_faq"));
    faq.forEach(function (x) { out.push("", "Q. " + x.q, "A. " + x.a); });
    return tidy(out.join("\n"));
  }

  function faqText(faq) {
    var out = [];
    faq.forEach(function (x, i) { out.push((i + 1) + ". " + x.q, x.a, ""); });
    return tidy(out.join("\n"));
  }

  function buildLd(st, art, faq) {
    var org = { "@type": "Organization", "name": st.brand };
    if (st.url) { org["@id"] = st.url + "#org"; org.url = st.url; }
    if (art.lead) org.description = art.lead;
    var graph = [org];
    if (st.url) {
      graph.push({
        "@type": "Article",
        headline: art.title,
        description: art.deck || art.lead,
        datePublished: new Date().toISOString().slice(0, 10),
        author: { "@id": st.url + "#org" },
        publisher: { "@id": st.url + "#org" },
        inLanguage: LANG
      });
    }
    graph.push({
      "@type": "FAQPage",
      mainEntity: faq.map(function (x) {
        return {
          "@type": "Question",
          name: x.q,
          acceptedAnswer: { "@type": "Answer", text: x.a }
        };
      })
    });
    return JSON.stringify({ "@context": "https://schema.org", "@graph": graph }, null, 2);
  }

  function docHtml(art) {
    var h = '<h3 class="geo-t">' + esc(art.title) + "</h3>";
    if (art.deck) h += '<p class="geo-dek">' + esc(art.deck) + "</p>";
    h += "<p>" + esc(art.lead) + "</p>";
    art.secs.forEach(function (s) {
      h += "<h4>" + esc(s.h) + "</h4>";
      if (s.p) h += "<p>" + esc(s.p) + "</p>";
      if (s.ul) h += "<ul>" + s.ul.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
    });
    if (art.quote) {
      h += '<blockquote><p>' + esc(t("j_quote_label")) + " " + esc(art.quote) + "</p><cite>"
        + esc(art.attrib) + "</cite></blockquote>";
    }
    return h;
  }

  var DOCS = { art: "", faq: "", ld: "", all: "" };

  function renderGen(st) {
    var box = $("geo-gen");
    if (!box) return;
    if (!st.brand || !st.product) {
      box.innerHTML = '<div class="iv-verdict"><p>' + esc(t("emptyHint")) + "</p></div>";
      DOCS = { art: "", faq: "", ld: "", all: "" };
      return;
    }
    var art = buildArticle(st);
    var faq = buildFaq(st);
    var ld = buildLd(st, art, faq);
    DOCS.art = articleText(art, faq);
    DOCS.faq = faqText(faq);
    DOCS.ld = ld;
    DOCS.all = DOCS.art + "\n\n/* JSON-LD */\n" + ld;

    var h = "";
    h += '<div class="geo-blk"><div class="geo-blk-h"><span class="geo-tag">①</span><h3>'
      + esc(t("b1")) + '</h3><button class="iv-btn geo-copy" type="button" data-copy="art">'
      + esc(t("copy1")) + "</button></div>"
      + '<div class="geo-doc" translate="no">' + docHtml(art) + "</div></div>";

    h += '<div class="geo-blk"><div class="geo-blk-h"><span class="geo-tag">②</span><h3>'
      + esc(t("b2")) + '</h3><button class="iv-btn geo-copy" type="button" data-copy="faq">'
      + esc(t("copy2")) + "</button></div>"
      + '<div class="geo-doc" translate="no"><dl class="geo-faq">'
      + faq.map(function (x) { return "<dt>" + esc(x.q) + "</dt><dd>" + esc(x.a) + "</dd>"; }).join("")
      + "</dl></div></div>";

    h += '<div class="geo-blk"><div class="geo-blk-h"><span class="geo-tag">③</span><h3>'
      + esc(t("b3")) + '</h3><button class="iv-btn geo-copy" type="button" data-copy="ld">'
      + esc(t("copy3")) + "</button></div>"
      + '<pre class="geo-code" translate="no"><code>' + esc(ld) + "</code></pre>"
      + '<p class="iv-hint">' + esc(t("ldNote")) + "</p></div>";

    h += '<p class="geo-draftnote">' + esc(t("draftNote")) + "</p>";
    box.innerHTML = h;
  }

  /* ---------- 인쇄(A4) ---------- */
  function renderPrint(st) {
    var g = gradeOf(st.got);
    var lost = st.rows.filter(function (r) { return r.lost > 0; })
      .sort(function (a, b) { return b.lost - a.lost || a.w - b.w; });
    var title = fill(t("print_title"), { brand: st.brand || t("ph_brand") });

    /* 표는 차례대로 직접 조립합니다 — 어느 표가 페이지 어디서 끊기는지 예측할 수 있게. */
    var h = "";
    h += "<h2>" + esc(t("printInputs")) + '</h2><div class="p-avoid"><ul class="p-ul p-ul-in">'
      + [
        [t("lb_brand"), st.brand], [t("lb_cat"), st.cat], [t("lb_product"), st.product],
        [t("lb_audience"), st.audience || "—"], [t("lb_url"), st.url || "—"], [t("lb_contact"), st.contact || "—"]
      ].map(function (r) {
        return "<li><b>" + esc(r[0]) + "</b> " + esc(r[1] || "—") + "</li>";
      }).join("") + "</ul></div>";

    h += "<h2>" + esc(t("tbl_t")) + "</h2>";
    h += IV.printTable(
      [{ t: t("thItem"), cls: "l" }, { t: t("thW") }, { t: t("thGot") }, { t: t("thFix"), cls: "l" }],
      st.rows.map(function (r) {
        return { cells: [
          { t: r.label, cls: "l" }, { t: String(r.w), cls: "n" }, { t: String(r.got), cls: "n" },
          { t: r.lost > 0 ? r.reason + " " + r.fix : "—", cls: "l" }
        ] };
      }));

    if (lost.length) {
      h += "<h2>" + esc(t("road_t")) + "</h2>";
      h += IV.printTable(
        [{ t: t("thNo"), cls: "l" }, { t: t("thGain") }, { t: t("thEff") }, { t: t("thTime") }, { t: t("thTodo"), cls: "l" }],
        lost.slice(0, 5).map(function (r, i) {
          return { cells: [
            { t: String(i + 1), cls: "l n" }, { t: "+" + r.lost, cls: "n" },
            { t: t("ef_" + r.eff), cls: "n" }, { t: t("tm_" + r.time), cls: "n" },
            { t: r.label + " — " + r.fix, cls: "l" }
          ] };
        }));
      /* 화면의 '오늘 30분' 목록은 인쇄에서 빼고, 로드맵의 난이도·시간 열로 대신합니다
         (A4 한 장에 진단 표와 로드맵이 모두 들어가도록). */
    }


    if (LAST_DOC && LAST_DOC.art) h += '<div class="p-break">' + artPrintHtml() + "</div>";

    IV.printReport({
      title: title,
      meta: [IV.today(), "insightbriefnews.com/geo.html", st.got + "/100"],
      verdict: { title: g + " · " + t("g" + g), body: t("b" + g) },
      kpis: [
        { k: t("kScore"), v: st.got + "/100" },
        { k: t("kGrade"), v: g },
        { k: t("kLost"), v: String(lost.length) },
        { k: t("kWin"), v: "+" + lost.slice(0, 3).reduce(function (s, r) { return s + r.lost; }, 0) }
      ],
      extra: h
    });
  }

  /* 인쇄용 원고(간단한 문단 구조) */
  var LAST_DOC = null;
  function artPrintHtml() {
    var d = LAST_DOC;
    if (!d || !d.art) return "";
    var h = "<h2>" + esc(t("gen_t")) + "</h2>";
    h += "<h2>" + esc(t("b1")) + "</h2>";
    h += artBlockHtml(d.art);
    h += "<h2>" + esc(t("b2")) + "</h2>";
    h += '<dl class="p-faq">' + d.faq.map(function (x) {
      return "<dt>" + esc(x.q) + "</dt><dd>" + esc(x.a) + "</dd>";
    }).join("") + "</dl>";
    return h;
  }
  function artBlockHtml(art) {
    var h = '<p><b>' + esc(art.title) + "</b></p>";
    if (art.deck) h += "<p>" + esc(art.deck) + "</p>";
    h += "<p>" + esc(art.lead) + "</p>";
    art.secs.forEach(function (s) {
      h += "<p><b>" + esc(s.h) + "</b><br>" + esc(s.p || "") + "</p>";
      if (s.ul) h += '<ul class="p-ul">' + s.ul.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>";
    });
    if (art.quote) h += "<p><i>" + esc(t("j_quote_label")) + " " + esc(art.quote) + "</i> " + esc(art.attrib) + "</p>";
    return h;
  }

  /* ---------- 렌더 ---------- */
  function render() {
    var st = read();
    renderScore(st);
    renderGen(st);
    if (st.brand && st.product) {
      var art = buildArticle(st), faq = buildFaq(st);
      LAST_DOC = { art: art, faq: faq, st: st };
    } else {
      LAST_DOC = null;
    }
    LAST = st;
  }
  var LAST = null;

  /* ---------- 초기화(처음 값으로) ---------- */
  var INIT = null;
  function snapshot() {
    var o = { inputs: {}, selects: {} };
    ["geo-brand", "geo-cat", "geo-url", "geo-product", "geo-audience", "geo-contact",
      "geo-strengths", "geo-questions"].forEach(function (id) { o.inputs[id] = val(id); });
    ["geo-strengths", "geo-questions"].forEach(function (id) {
      var n = $(id); o.inputs[id] = n ? n.value : "";
    });
    ITEMS.forEach(function (it) {
      var n = $("geo-" + it.id);
      o.selects[it.id] = n ? n.value : "0";
    });
    return o;
  }
  function restore() {
    if (!INIT) return;
    Object.keys(INIT.inputs).forEach(function (id) {
      var n = $(id); if (n) n.value = INIT.inputs[id];
    });
    ITEMS.forEach(function (it) {
      var n = $("geo-" + it.id);
      if (n) n.value = INIT.selects[it.id];
    });
    render();
    IV.toast(t("resetDone"));
  }

  /* ---------- 시작 ---------- */
  function boot() {
    INIT = snapshot();
    render();

    IV.bind(render, ["geo-brand", "geo-cat", "geo-url", "geo-product", "geo-audience", "geo-contact",
      "geo-strengths", "geo-questions"].concat(ITEMS.map(function (it) { return "geo-" + it.id; })));

    var gen = $("geo-gen");
    if (gen) {
      gen.addEventListener("click", function (ev) {
        var btn = ev.target.closest ? ev.target.closest(".geo-copy") : null;
        if (!btn) return;
        var key = btn.getAttribute("data-copy");
        IV.copyText(DOCS[key] || "", t("copied"));
      });
    }

    var pr = $("geo-print");
    if (pr) pr.addEventListener("click", function () {
      IV.printPage(function () { if (LAST) renderPrint(LAST); });
    });

    var ca = $("geo-copy-all");
    if (ca) ca.addEventListener("click", function () {
      if (!DOCS.all) { IV.toast(t("emptyHint")); return; }
      IV.copyText(DOCS.all, t("copied"));
    });

    var rs = $("geo-reset");
    if (rs) rs.addEventListener("click", restore);
  }

  global.GEO = { read: read, score: function () { return LAST ? LAST.got : 0; }, article: buildArticle };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})(this);
