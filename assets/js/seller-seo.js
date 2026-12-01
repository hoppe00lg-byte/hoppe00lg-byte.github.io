/* =========================================================
   INSIGHT BRIEF — 상품명 SEO·상세 카피 생성기 (seller-seo.html)
   서버 없이 브라우저에서 문장을 조합합니다.
   · 입력: 핵심 상품명 · 타깃 고객 · 특징 3 · 플랫폼
   · 출력: 상품명 후보 5(글자수 점검) / 헤드라인 3 / FAQ 3 / 태그 10
   · 결과 언어는 페이지 언어(ko·en·zh·ja)를 따릅니다.
   ========================================================= */
(function () {
  "use strict";

  /* ---------- 언어 ---------- */
  var LANG = (function () {
    var l = (document.documentElement.getAttribute("lang") || "ko").toLowerCase();
    if (l.indexOf("zh") === 0) return "zh";
    if (l.indexOf("ja") === 0) return "ja";
    if (l.indexOf("en") === 0) return "en";
    return "ko";
  })();

  /* ---------- 문장 틀 ---------- */
  var T = {
    ko: {
      needProduct: "핵심 상품명을 먼저 넣어 주세요.",
      needFeature: "주요 특징을 하나 이상 넣어 주세요.",
      copied: "복사했습니다.",
      copiedTags: "태그 10개를 복사했습니다.",
      copy: "복사",
      copyDone: "복사됨",
      sum: function (n) { return "상품명 " + n.names + " · 헤드라인 " + n.hooks + " · FAQ " + n.faq + " · 태그 " + n.tags; },
      nameMeta: "100자 상한 · 50자 넘으면 주의",
      fallbackTarget: "실사용자",
      limitOver: "100자 초과",
      limitWarn: "50자 초과",
      limitOk: "적정",
      nameLabels: ["핵심 키워드 우선", "타깃 앞세움", "특징 나열", "혜택 강조", "전체 조합"],
      mods: {
        smartstore: ["무료배송", "당일출발", "국내배송", "정품", "가성비"],
        coupang: ["무료배송", "판매자배송", "당일출발", "정품", "묶음배송"],
        ably: ["당일출발", "무료배송", "신상", "데일리", "인기"],
        etc: ["무료배송", "당일출발", "정품", "실속"]
      },
      names: [
        function (d) { return d.product + " " + d.f1; },
        function (d) { return d.target + " " + d.product + " " + d.f1; },
        function (d) { return d.product + " " + d.f1 + " " + d.f2; },
        function (d) { return d.mod + " " + d.product + " " + d.f3; },
        function (d) { return d.product + " " + d.target + " " + d.f1 + " " + d.f2; }
      ],
      hooks: [
        function (d) { return d.tg + " · " + d.product + " — " + d.f12; },
        function (d) { return "처음 사는 " + d.product + ", " + d.f1 + "부터 확인하세요"; },
        function (d) { return d.product + " 고르는 기준 — " + d.f1 + "·" + d.f2; },
        function (d) { return d.tg + " 맞춤 " + d.product + " — " + d.f3; },
        function (d) { return d.f1 + " 하나로 " + d.f2 + "까지 — " + d.product; },
        function (d) { return d.f1 + " 차이가 느껴지는 " + d.product; }
      ],
      faq: [
        ["배송은 얼마나 걸리나요?", "결제 후 영업일 기준 1~2일 안에 출고됩니다. 주말과 공휴일이 끼면 하루이틀 더 걸릴 수 있고, 도서산간은 추가 운임이 붙습니다."],
        ["교환·반품은 어떻게 하나요?", "수령 후 7일 이내에 신청할 수 있습니다. 사용 흔적이 있거나 구성품이 빠지면 어려울 수 있으니 개봉 과정을 영상으로 남겨 두시면 처리가 빠릅니다."],
        ["제품 사양은 어떻게 확인하나요?", "{f1}, {f2}, {f3} 사양입니다. 설치 공간과 전원 조건은 상세페이지 표에서 한 번 더 확인해 주세요."]
      ],
      generic: ["가성비", "선물추천", "인기상품", "실사용후기", "무료배송", "당일출발"]
    },

    en: {
      needProduct: "Add the core product name first.",
      needFeature: "Add at least one key feature.",
      copied: "Copied.",
      copiedTags: "All 10 tags copied.",
      copy: "Copy",
      copyDone: "Copied",
      sum: function (n) { return n.names + " names · " + n.hooks + " headlines · " + n.faq + " FAQs · " + n.tags + " tags"; },
      nameMeta: "100-character cap · caution over 50",
      fallbackTarget: "everyday users",
      limitOver: "over 100",
      limitWarn: "over 50",
      limitOk: "good",
      nameLabels: ["keyword first", "audience first", "specs listed", "benefit first", "full mix"],
      mods: {
        smartstore: ["Free shipping", "Ships today", "Made in Korea", "Genuine"],
        coupang: ["Free shipping", "Seller-fulfilled", "Ships today", "Genuine"],
        ably: ["New in", "Everyday", "Free shipping", "Trending"],
        etc: ["Free shipping", "Ships today", "Genuine", "Value pick"]
      },
      names: [
        function (d) { return d.product + " " + d.f1; },
        function (d) { return d.product + " for " + d.target + " " + d.f1; },
        function (d) { return d.product + " " + d.f1 + " " + d.f2; },
        function (d) { return d.mod + " " + d.product + " " + d.f3; },
        function (d) { return d.product + " " + d.f1 + " " + d.f2 + " " + d.target; }
      ],
      hooks: [
        function (d) { return d.tg + " · " + d.product + " — " + d.f12; },
        function (d) { return "Buying your first " + d.product + "? Start with " + d.f1 + "."; },
        function (d) { return "How to choose a " + d.product + ": " + d.f1 + " and " + d.f2; },
        function (d) { return d.product + " built for " + d.tg + " — " + d.f3; },
        function (d) { return d.f1 + " plus " + d.f2 + " — the " + d.product + " that earns a second order"; },
        function (d) { return "An everyday " + d.product + " that feels different because of " + d.f1; }
      ],
      faq: [
        ["How long does shipping take?", "Orders are dispatched within 1–2 business days. Weekends and public holidays can add a day, and remote islands may carry an extra delivery charge."],
        ["Can I return or exchange it?", "You can request a return or exchange within 7 days of delivery. Used items or missing parts may be refused, so keep the unboxing on video if you can."],
        ["What are the specifications?", "{f1}, {f2}, {f3}. Check the table on the product page for footprint and power requirements."]
      ],
      generic: ["best value", "gift idea", "popular pick", "real reviews", "free shipping", "ships today"]
    },

    zh: {
      needProduct: "请先填写核心商品名。",
      needFeature: "请至少填写一个主要卖点。",
      copied: "已复制。",
      copiedTags: "已复制 10 个标签。",
      copy: "复制",
      copyDone: "已复制",
      sum: function (n) { return "商品名 " + n.names + " · 标题 " + n.hooks + " · 问答 " + n.faq + " · 标签 " + n.tags; },
      nameMeta: "上限 100 字 · 超过 50 字提示",
      fallbackTarget: "日常用户",
      limitOver: "超过 100 字",
      limitWarn: "超过 50 字",
      limitOk: "合适",
      nameLabels: ["关键词前置", "人群前置", "规格并列", "卖点前置", "完整组合"],
      mods: {
        smartstore: ["包邮", "今日发货", "国内发货", "正品", "高性价比"],
        coupang: ["包邮", "卖家发货", "今日发货", "正品", "组合优惠"],
        ably: ["当日发货", "包邮", "新品", "日常", "人气"],
        etc: ["包邮", "今日发货", "正品", "实惠"]
      },
      names: [
        function (d) { return d.product + " " + d.f1; },
        function (d) { return d.target + " " + d.product + " " + d.f1; },
        function (d) { return d.product + " " + d.f1 + " " + d.f2; },
        function (d) { return d.mod + " " + d.product + " " + d.f3; },
        function (d) { return d.product + " " + d.target + " " + d.f1 + " " + d.f2; }
      ],
      hooks: [
        function (d) { return d.tg + " · " + d.product + " — " + d.f12; },
        function (d) { return "第一次买" + d.product + "，先看" + d.f1; },
        function (d) { return "选" + d.product + "的标准 — " + d.f1 + "与" + d.f2; },
        function (d) { return "专为" + d.tg + "设计的" + d.product + " — " + d.f3; },
        function (d) { return d.f1 + "加上" + d.f2 + " — 值得回购的" + d.product; },
        function (d) { return "每天使用的" + d.product + "，差别在" + d.f1; }
      ],
      faq: [
        ["多久发货？", "付款后 1~2 个工作日内发出。遇周末与法定节假日可能顺延一天，偏远地区另收运费。"],
        ["可以退换吗？", "签收后 7 天内可申请退换。已使用或配件不全会影响受理，建议保留开箱视频。"],
        ["规格是什么？", "{f1}、{f2}、{f3}。安装空间与电源条件请再核对详情页表格。"]
      ],
      generic: ["高性价比", "送礼推荐", "人气商品", "真实评价", "包邮", "今日发货"]
    },

    ja: {
      needProduct: "先に商品名を入力してください。",
      needFeature: "主な特徴を1つ以上入力してください。",
      copied: "コピーしました。",
      copiedTags: "タグ10個をコピーしました。",
      copy: "コピー",
      copyDone: "コピー済み",
      sum: function (n) { return "商品名 " + n.names + " · 見出し " + n.hooks + " · 質問 " + n.faq + " · タグ " + n.tags; },
      nameMeta: "上限100文字 · 50文字超は注意",
      fallbackTarget: "毎日使う方",
      limitOver: "100文字超",
      limitWarn: "50文字超",
      limitOk: "適正",
      nameLabels: ["キーワード先頭", "対象を先頭", "仕様を並べる", "特典を先頭", "全部の組合せ"],
      mods: {
        smartstore: ["送料無料", "即日発送", "国内発送", "正規品", "コスパ"],
        coupang: ["送料無料", "販売者発送", "即日発送", "正規品", "まとめ買い"],
        ably: ["即日発送", "送料無料", "新作", "デイリー", "人気"],
        etc: ["送料無料", "即日発送", "正規品", "お得"]
      },
      names: [
        function (d) { return d.product + " " + d.f1; },
        function (d) { return d.target + " " + d.product + " " + d.f1; },
        function (d) { return d.product + " " + d.f1 + " " + d.f2; },
        function (d) { return d.mod + " " + d.product + " " + d.f3; },
        function (d) { return d.product + " " + d.target + " " + d.f1 + " " + d.f2; }
      ],
      hooks: [
        function (d) { return d.tg + "・" + d.product + " — " + d.f12; },
        function (d) { return "はじめての" + d.product + "、まずは" + d.f1 + "を確認"; },
        function (d) { return d.product + "を選ぶ基準 — " + d.f1 + "と" + d.f2; },
        function (d) { return d.tg + "のための" + d.product + " — " + d.f3; },
        function (d) { return d.f1 + "に" + d.f2 + "まで — リピートされる" + d.product; },
        function (d) { return "毎日使う" + d.product + "、違いは" + d.f1; }
      ],
      faq: [
        ["発送までどのくらいかかりますか？", "ご注文から1〜2営業日以内に発送します。土日祝は1日延びることがあり、離島・遠隔地は別途送料がかかります。"],
        ["返品・交換はできますか？", "お届けから7日以内に承ります。使用済み・付属品欠品の場合はお断りすることがあるため、開封の様子を動画で残しておくと安心です。"],
        ["仕様を教えてください。", "{f1}、{f2}、{f3}です。設置スペースと電源条件は商品ページの表でご確認ください。"]
      ],
      generic: ["コスパ", "ギフト", "人気", "口コミ", "送料無料", "即日発送"]
    }
  };

  var t = T[LANG] || T.ko;

  /* ---------- 도우미 ---------- */
  function $(id) { return document.getElementById(id); }
  function clean(s) {
    return String(s || "").replace(/\s+/g, " ")
      .replace(/^[·\-–—,;\s]+/, "")
      .replace(/[,;·\-–—]+$/, "").trim();
  }
  function toast(msg) {
    var el = $("mu-toast");
    if (!el) { return; }
    el.textContent = msg;
    el.classList.add("is-on");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.classList.remove("is-on"); }, 1800);
  }
  function dedupeWords(s) {
    var seen = {}, out = [];
    s.split(" ").forEach(function (w) {
      var k = w.toLowerCase().replace(/[()[\],.:;'"]/g, "");
      if (!k || seen[k]) return;
      seen[k] = 1;
      out.push(w);
    });
    return out.join(" ");
  }
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); resolve(); } catch (e) { reject(e); }
      document.body.removeChild(ta);
    });
  }

  /* ---------- 입력 읽기 ---------- */
  var state = { platform: "smartstore", round: 0, has: false };

  function platform() {
    var on = document.querySelector('[data-group="platform"] button[aria-pressed="true"]');
    return on ? on.getAttribute("data-value") : "smartstore";
  }

  function readInput() {
    var product = clean($("seo-product").value);
    var target = clean($("seo-target").value);
    var f = [clean($("seo-f1").value), clean($("seo-f2").value), clean($("seo-f3").value)].filter(Boolean);
    var mods = t.mods[platform()] || t.mods.etc;
    var f1 = f[0] || "";
    var f2 = f[1] || "";
    var f3 = f[2] || "";
    var sep = LANG === "en" ? ", " : "·";
    return {
      product: product,
      target: target,
      tg: target || t.fallbackTarget,
      f1: f1,
      f2: f2,
      f3: f3 || f1,
      f12: f2 ? f1 + sep + f2 : f1,
      mod: mods[state.round % mods.length],
      mods: mods
    };
  }

  /* ---------- 렌더 ---------- */
  function lengthInfo(s) {
    var n = Array.from ? Array.from(s).length : s.length;
    if (n > 100) return { n: n, cls: "over", label: t.limitOver };
    if (n > 50) return { n: n, cls: "warn", label: t.limitWarn };
    return { n: n, cls: "ok", label: t.limitOk };
  }

  function truncate(s) {
    var chars = Array.from ? Array.from(s) : s.split("");
    if (chars.length <= 100) return s;
    return chars.slice(0, 99).join("").replace(/\s+\S*$/, "") + "…";
  }

  function cardTop(kind, label, s) {
    var li = lengthInfo(s);
    return '<div class="stt-card-top"><span class="k">' + kind + "</span><span>" + label +
      '</span><span class="len ' + li.cls + '">' + li.n + " / " + li.label + "</span>" +
      '<button type="button" class="stt-copy" data-copy="1">' + t.copy + "</button></div>";
  }

  function renderNames(d) {
    var out = [];
    var used = {};
    t.names.forEach(function (fn, i) {
      var raw = clean(dedupeWords(fn(d)));
      // 특징을 덜 넣었을 때 앞 후보와 같은 문장이 나오지 않도록, 남는 재료로 한 번 더 구분합니다.
      var extras = [d.target, d.f3, d.f2, d.mods[(i + 1) % d.mods.length], d.mods[(i + 2) % d.mods.length]];
      for (var g = 0; g < extras.length && used[raw.toLowerCase()]; g++) {
        var add = clean(extras[g]);
        if (add && raw.toLowerCase().indexOf(add.toLowerCase()) === -1) {
          raw = clean(raw + " " + add);
        }
      }
      used[raw.toLowerCase()] = 1;
      var shown = truncate(raw);
      out.push('<div class="stt-card"><div class="stt-card-top"><span class="k">NAME 0' + (i + 1) + "</span><span>" +
        t.nameLabels[i] + '</span><span class="len ' + lengthInfo(shown).cls + '">' + lengthInfo(shown).n + " / " +
        lengthInfo(shown).label + '</span><button type="button" class="stt-copy" data-copy="1">' + t.copy +
        '</button></div><div class="stt-card-body" data-text="' + escapeAttr(shown) + '">' + esc(shown) + "</div></div>");
    });
    $("seo-names").innerHTML = out.join("");
  }

  function renderHooks(d) {
    var out = [];
    // 3·5·6번 틀은 특징 둘을 나란히 쓰므로, 두 번째 특징이 없으면 건너뜁니다.
    var needF2 = [false, false, true, false, true, false];
    var order = [];
    for (var k = 0; k < t.hooks.length; k++) {
      if (!needF2[k] || d.f2) order.push(k);
    }
    for (var i = 0; i < 3; i++) {
      var idx = order[(state.round + i) % order.length];
      var s = clean(t.hooks[idx](d));
      out.push('<div class="stt-card"><div class="stt-card-top"><span class="k">HOOK 0' + (i + 1) + "</span>" +
        '<button type="button" class="stt-copy" data-copy="1">' + t.copy + "</button></div>" +
        '<div class="stt-card-body" data-text="' + escapeAttr(s) + '">' + esc(s) + "</div></div>");
    }
    $("seo-headlines").innerHTML = out.join("");
  }

  function renderFaq(d) {
    var out = [];
    t.faq.forEach(function (pair, i) {
      var q = clean(pair[0]);
      var a = clean(pair[1].replace(/\{f1\}/g, d.f1).replace(/\{f2\}/g, d.f2 || d.f1).replace(/\{f3\}/g, d.f3 || d.f2 || d.f1));
      out.push('<div class="stt-card"><div class="stt-card-top"><span class="k">FAQ 0' + (i + 1) + "</span>" +
        '<button type="button" class="stt-copy" data-copy="1">' + t.copy + "</button></div>" +
        '<div class="stt-card-body" data-text="' + escapeAttr("Q. " + q + "\nA. " + a) + '">' +
        '<span class="q">Q. ' + esc(q) + '</span><span class="a">A. ' + esc(a) + "</span></div></div>");
    });
    $("seo-faqs").innerHTML = out.join("");
  }

  function renderTags(d) {
    var sep = LANG === "zh" || LANG === "ja" ? "" : " ";
    var pool = [
      d.product,
      d.product + sep + d.f1,
      d.target,
      d.product + sep + d.f2,
      d.f1,
      d.f2,
      d.f3,
      d.product + sep + d.target,
      d.mods[0],
      d.mods[1],
      d.mods[2],
      d.mods[3]
    ].concat(t.generic);
    var seen = {}, tags = [];
    pool.forEach(function (s) {
      var v = clean(dedupeWords(clean(s)));
      if (!v) return;
      var k = v.toLowerCase();
      if (seen[k]) return;
      seen[k] = 1;
      tags.push(v);
    });
    tags = tags.slice(0, 10);
    $("seo-tags").innerHTML = tags.map(function (s) { return '<span class="stt-tag">' + esc(s) + "</span>"; }).join("");
    $("seo-tags").setAttribute("data-all", tags.join(", "));
    return tags.length;
  }

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function escapeAttr(s) { return esc(s).replace(/"/g, "&quot;"); }

  function render() {
    var d = readInput();
    if (!d.product) {
      toast(t.needProduct);
      $("seo-product").focus();
      return;
    }
    if (!d.f1) {
      toast(t.needFeature);
      $("seo-f1").focus();
      return;
    }
    state.has = true;
    $("seo-empty").hidden = true;
    $("seo-result").hidden = false;
    $("seo-name-meta").textContent = t.nameMeta;
    renderNames(d);
    renderHooks(d);
    renderFaq(d);
    var n = renderTags(d);
    $("seo-sum").textContent = t.sum({ names: 5, hooks: 3, faq: 3, tags: n });
  }

  /* ---------- 이벤트 ---------- */
  function bindSeg() {
    var groups = document.querySelectorAll(".stt-seg[data-group]");
    Array.prototype.forEach.call(groups, function (g) {
      g.addEventListener("click", function (e) {
        var b = e.target.closest("button[data-value]");
        if (!b) return;
        Array.prototype.forEach.call(g.querySelectorAll("button"), function (x) {
          x.setAttribute("aria-pressed", x === b ? "true" : "false");
        });
        if (state.has) render();
      });
    });
  }

  function bindChips() {
    var chips = $("seo-target-chips");
    if (!chips) return;
    chips.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-fill]");
      if (!b) return;
      // 버튼에 보이는 글자를 넣습니다(언어판에서도 그 나라 말로 채워지도록).
      $("seo-target").value = (b.textContent || "").trim();
      if (state.has) render();
    });
  }

  function bindCopy() {
    document.addEventListener("click", function (e) {
      var b = e.target.closest(".stt-copy");
      if (!b) return;
      var card = b.closest(".stt-card");
      var body = card ? card.querySelector(".stt-card-body") : null;
      var text = body ? (body.getAttribute("data-text") || body.textContent) : "";
      copyText(text).then(function () {
        var old = b.textContent;
        b.textContent = t.copyDone;
        b.classList.add("done");
        setTimeout(function () { b.textContent = old; b.classList.remove("done"); }, 1200);
        toast(t.copied);
      });
    });
  }

  function init() {
    if (!$("seo-go")) return;
    bindSeg();
    bindChips();
    bindCopy();
    $("seo-go").addEventListener("click", function () { state.round = 0; render(); });
    $("seo-again").addEventListener("click", function () { state.round += 1; render(); });
    $("seo-reset").addEventListener("click", function () {
      ["seo-product", "seo-target", "seo-f1", "seo-f2", "seo-f3"].forEach(function (id) { $(id).value = ""; });
      state.round = 0;
      state.has = false;
      $("seo-result").hidden = true;
      $("seo-empty").hidden = false;
      $("seo-sum").textContent = "";
    });
    $("seo-copy-tags").addEventListener("click", function () {
      var all = $("seo-tags").getAttribute("data-all") || "";
      copyText(all).then(function () { toast(t.copiedTags); });
    });
    // 입력란에서 Enter 로 바로 생성
    ["seo-product", "seo-target", "seo-f1", "seo-f2", "seo-f3"].forEach(function (id) {
      $(id).addEventListener("keydown", function (e) {
        if (e.key === "Enter") { e.preventDefault(); $("seo-go").click(); }
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
