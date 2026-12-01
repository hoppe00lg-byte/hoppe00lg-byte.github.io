/* =========================================================
   INSIGHT BRIEF — INVESTMENT LAB 제휴 안내 블록 (2026-12-02)
   · 주식·채권 계산기 결과 아래에 '차트 확인' 제휴 카드를 붙입니다.
   · TradingView Partner Program (aff_id=1176628) — aff_sub 는 페이지의 data-tool 값.
   · 계산 로직과 무관한 부가 블록이라 실패해도 계산기는 그대로 동작합니다.
   · 광고 표기: 링크로 가입 시 브리프에 수수료가 지급될 수 있음을 명시합니다.
   ========================================================= */
(function () {
  "use strict";

  var AFF = "https://www.tradingview.com/?aff_id=1176628&source=insightbriefnews";

  var COPY = {
    ko: {
      kicker: "PARTNER · CHART",
      title: "계산한 종목, 차트로 바로 확인하세요",
      body: "브리프 계산기가 숫자를 맞춰 주고, 실시간 차트는 TradingView에서 봅니다. 전 세계 트레이더가 쓰는 차트 플랫폼이고, 무료 플랜으로 시작할 수 있습니다.",
      cta: "TradingView 무료로 보기",
      note: "이 링크로 가입하면 인사이트 브리프에 수수료가 지급될 수 있습니다. 이용자가 내는 요금은 같습니다."
    },
    en: {
      kicker: "PARTNER · CHARTS",
      title: "Check the numbers, then the chart",
      body: "Our calculators get the numbers right. For live charts we use TradingView, a charting platform used by traders worldwide. You can start on the free plan.",
      cta: "Open TradingView free",
      note: "If you sign up through this link, Insight Brief may earn a commission. The price you pay is the same."
    },
    zh: {
      kicker: "合作 · 图表",
      title: "算完数字，再看图表",
      body: "本站计算器负责把数字算准，实时图表交给 TradingView——全球交易者使用的图表平台，可从免费方案开始。",
      cta: "免费使用 TradingView",
      note: "通过此链接注册，Insight Brief 可能获得佣金；您支付的费用不变。"
    },
    ja: {
      kicker: "パートナー · チャート",
      title: "計算した銘柄は、チャートで確認",
      body: "計算機は数字をそろえ、リアルタイムのチャートは TradingView で。世界中のトレーダーが使うチャートプラットフォームで、無料プランから始められます。",
      cta: "TradingView を無料で見る",
      note: "このリンクから登録すると Insight Brief に手数料が入ることがあります。利用料金は変わりません。"
    }
  };

  function lang() {
    var l = (document.documentElement.getAttribute("lang") || "ko").toLowerCase();
    if (l.indexOf("zh") === 0) return "zh";
    if (l.indexOf("ja") === 0) return "ja";
    if (l.indexOf("en") === 0) return "en";
    return "ko";
  }

  function css() {
    if (document.getElementById("ivo-css")) return;
    var st = document.createElement("style");
    st.id = "ivo-css";
    st.textContent =
      ".ivo{border:1px solid var(--rule-2);border-left:3px solid var(--accent);background:var(--paper-2);padding:14px 15px 13px;margin:16px 0 6px;display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}" +
      ".ivo-txt{flex:1 1 340px;min-width:0}" +
      ".ivo-k{display:block;font-family:var(--mono);font-size:10px;font-weight:700;letter-spacing:.13em;color:var(--accent);text-transform:uppercase}" +
      ".ivo-h{display:block;font-family:var(--serif);font-size:16px;font-weight:800;letter-spacing:-.03em;line-height:1.4;margin:3px 0 0;color:var(--ink)}" +
      ".ivo-p{display:block;font-size:12.5px;line-height:1.7;color:var(--ink-2);margin-top:4px;word-break:keep-all}" +
      ".ivo-a{flex:0 0 auto;display:inline-flex;align-items:center;gap:6px;background:var(--accent);color:#fff;font-weight:800;font-size:13px;letter-spacing:-.01em;padding:10px 15px;text-decoration:none;white-space:nowrap}" +
      ".ivo-a:hover{filter:brightness(.93)}" +
      ".ivo-n{flex:1 1 100%;font-size:10.5px;line-height:1.6;color:var(--ink-3);margin:0;padding-top:2px;border-top:1px dashed var(--rule-2)}" +
      "@media(max-width:560px){.ivo-a{width:100%;justify-content:center}}";
    document.head.appendChild(st);
  }

  function build(tool) {
    var c = COPY[lang()] || COPY.ko;
    var href = AFF + (tool ? "&aff_sub=" + encodeURIComponent(tool) : "");

    var box = document.createElement("aside");
    box.className = "ivo";
    box.setAttribute("aria-label", c.kicker);

    var txt = document.createElement("div");
    txt.className = "ivo-txt";
    var k = document.createElement("span");
    k.className = "ivo-k";
    k.textContent = c.kicker;
    var h = document.createElement("strong");
    h.className = "ivo-h";
    h.textContent = c.title;
    var p = document.createElement("span");
    p.className = "ivo-p";
    p.textContent = c.body;
    txt.appendChild(k);
    txt.appendChild(h);
    txt.appendChild(p);

    var a = document.createElement("a");
    a.className = "ivo-a";
    a.href = href;
    a.target = "_blank";
    a.rel = "sponsored noopener noreferrer";
    a.textContent = c.cta + " \u2197";

    var note = document.createElement("p");
    note.className = "ivo-n";
    note.textContent = c.note;

    box.appendChild(txt);
    box.appendChild(a);
    box.appendChild(note);
    return box;
  }

  function place() {
    if (document.getElementById("ivo-block")) return;
    var toolbar = document.querySelector(".iv-toolbar");
    var out = document.querySelector(".iv-out");
    var anchor = toolbar || out;
    if (!anchor || !anchor.parentNode) return;

    var tool = document.body.getAttribute("data-tool") || "";
    var box = build(tool);
    box.id = "ivo-block";
    anchor.parentNode.insertBefore(box, anchor.nextSibling);

    // 인쇄물에는 제휴 블록을 넣지 않습니다.
    var pr = document.getElementById("iv-print");
    if (pr) pr.setAttribute("data-offer", "off");
  }

  function boot() {
    try {
      css();
      place();
    } catch (e) {
      /* 부가 블록이므로 실패해도 계산기 동작에 영향을 주지 않습니다. */
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot, { once: true });
  } else {
    boot();
  }
})();
