/* =========================================================
   INSIGHT BRIEF — 썸네일 배지·리사이즈 툴 (seller-thumb.html)
   사진은 브라우저 안에서만 Canvas로 합성하고 서버로 보내지 않습니다.
   · 크기(정사각 1000·1200·800 또는 직접) · 배지 문구/위치/색 · 하단 한 줄 카피
   · PNG·JPG 원클릭 다운로드
   ========================================================= */
(function () {
  "use strict";

  var LANG = (function () {
    var l = (document.documentElement.getAttribute("lang") || "ko").toLowerCase();
    if (l.indexOf("zh") === 0) return "zh";
    if (l.indexOf("ja") === 0) return "ja";
    if (l.indexOf("en") === 0) return "en";
    return "ko";
  })();

  var T = {
    ko: {
      placeholder: "여기에 상품 사진",
      statusReady: "사진을 올리면 여기에 합성 결과가 나옵니다.",
      statusDone: function (w, h) { return w + "×" + h + " 미리보기입니다. 아래 버튼으로 같은 크기로 내려받으세요."; },
      needImage: "사진을 먼저 올려 주세요.",
      needBadge: "배지 문구를 넣거나 비워 두세요.",
      downloaded: "내려받았습니다.",
      sum: function (w, h) { return w + "×" + h + "px"; },
      presetLabels: ["오늘출발", "무료배송", "1+1", "최저가", "국내배송", "한정수량"],
      dropTitle: "사진을 끌어다 놓거나 눌러서 선택",
      dropSub: "1000px 이상 정사각 원본이 가장 깔끔합니다. 파일은 브라우저 밖으로 나가지 않습니다.",
      fileName: function (n) { return n + " · 다른 사진을 고르려면 누르세요"; }
    },
    en: {
      placeholder: "Your product photo",
      statusReady: "Upload a photo and the composed thumbnail appears here.",
      statusDone: function (w, h) { return "Preview at " + w + "×" + h + ". Download the same size below."; },
      needImage: "Upload a photo first.",
      needBadge: "Add badge text or leave it empty.",
      downloaded: "Downloaded.",
      sum: function (w, h) { return w + "×" + h + " px"; },
      presetLabels: ["Today", "Free shipping", "1+1", "Best price", "Ships from KR", "Limited"],
      dropTitle: "Drop a photo here or click to choose",
      dropSub: "A square original of 1000px or more looks best. The file never leaves your browser.",
      fileName: function (n) { return n + " · click to choose another"; }
    },
    zh: {
      placeholder: "在这里放商品照片",
      statusReady: "上传照片后，合成结果会显示在这里。",
      statusDone: function (w, h) { return "当前预览 " + w + "×" + h + "，可用下方按钮按同尺寸下载。" ; },
      needImage: "请先上传照片。",
      needBadge: "请输入徽章文字，或留空。",
      downloaded: "已下载。",
      sum: function (w, h) { return w + "×" + h + "px"; },
      presetLabels: ["今日发货", "包邮", "1+1", "最低价", "国内发货", "限量"],
      dropTitle: "拖入照片，或点击选择",
      dropSub: "建议使用 1000px 以上的正方形原图。文件不会离开浏览器。",
      fileName: function (n) { return n + " · 点击更换照片"; }
    },
    ja: {
      placeholder: "ここに商品写真",
      statusReady: "写真を選ぶと合成結果がここに表示されます。",
      statusDone: function (w, h) { return w + "×" + h + " のプレビューです。下のボタンで同じサイズを保存できます。" ; },
      needImage: "先に写真を選んでください。",
      needBadge: "バッジ文言を入れるか、空のままにしてください。",
      downloaded: "保存しました。",
      sum: function (w, h) { return w + "×" + h + "px"; },
      presetLabels: ["即日発送", "送料無料", "1+1", "最安値", "国内発送", "数量限定"],
      dropTitle: "写真をドロップ、またはクリックして選択",
      dropSub: "1000px 以上の正方形の原画が最もきれいです。ファイルはブラウザの外に出ません。",
      fileName: function (n) { return n + " · クリックで別の写真を選択"; }
    }
  };

  var t = T[LANG] || T.ko;

  var state = {
    img: null,
    name: "",
    size: 1000,
    badge: "",
    pos: "tl",
    color: "#b3261e",
    copy: ""
  };

  function $(id) { return document.getElementById(id); }
  function toast(msg) {
    var el = $("mu-toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.add("is-on");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.classList.remove("is-on"); }, 2000);
  }

  function size() {
    if (state.size === "custom") {
      return {
        w: Math.min(2400, Math.max(200, parseInt($("th-w").value, 10) || 1000)),
        h: Math.min(2400, Math.max(200, parseInt($("th-h").value, 10) || 1000))
      };
    }
    return { w: state.size, h: state.size };
  }

  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.lineTo(x + w - r, y);
    ctx.quadraticCurveTo(x + w, y, x + w, y + r);
    ctx.lineTo(x + w, y + h - r);
    ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    ctx.lineTo(x + r, y + h);
    ctx.quadraticCurveTo(x, y + h, x, y + h - r);
    ctx.lineTo(x, y + r);
    ctx.quadraticCurveTo(x, y, x + r, y);
    ctx.closePath();
  }

  var FONT = "Pretendard,'Pretendard Variable','Apple SD Gothic Neo','Noto Sans KR','Noto Sans JP','Noto Sans SC','Helvetica Neue',Arial,sans-serif";

  function fontStr(weight, size) {
    return weight + " " + size + "px " + FONT;
  }

  function fitFont(ctx, text, maxW, base, weight) {
    var size = base;
    for (var i = 0; i < 24; i++) {
      ctx.font = fontStr(weight, size);
      if (ctx.measureText(text).width <= maxW) break;
      size = Math.floor(size * 0.92);
      if (size < base * 0.45) break;
    }
    return size;
  }

  function draw() {
    var cv = $("th-canvas");
    if (!cv) return;
    var s = size();
    cv.width = s.w;
    cv.height = s.h;
    var ctx = cv.getContext("2d");
    ctx.clearRect(0, 0, s.w, s.h);

    /* 배경 + 사진(가운데 채우기) */
    ctx.fillStyle = "#f1f2f4";
    ctx.fillRect(0, 0, s.w, s.h);
    if (state.img) {
      var iw = state.img.naturalWidth || state.img.width;
      var ih = state.img.naturalHeight || state.img.height;
      var scale = Math.max(s.w / iw, s.h / ih);
      var dw = iw * scale, dh = ih * scale;
      ctx.drawImage(state.img, (s.w - dw) / 2, (s.h - dh) / 2, dw, dh);
    } else {
      ctx.fillStyle = "#c9ccd2";
      fitFont(ctx, t.placeholder, s.w * 0.7, Math.round(s.w * 0.055), "600");
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(t.placeholder, s.w / 2, s.h / 2);
      ctx.textAlign = "left";
      ctx.textBaseline = "alphabetic";
    }

    /* 하단 카피 띠 */
    var copy = (state.copy || "").trim();
    if (copy) {
      var barH = Math.round(s.h * 0.115);
      var bandH = Math.round(barH * 1.35);
      var grad = ctx.createLinearGradient(0, s.h - bandH, 0, s.h);
      grad.addColorStop(0, "rgba(10,11,13,0)");
      grad.addColorStop(0.55, "rgba(10,11,13,0.72)");
      grad.addColorStop(1, "rgba(10,11,13,0.92)");
      ctx.fillStyle = grad;
      ctx.fillRect(0, s.h - bandH, s.w, bandH);
      ctx.fillStyle = "#ffffff";
      var fs = fitFont(ctx, copy, s.w * 0.86, Math.round(s.h * 0.058), "800");
      ctx.font = fontStr(800, fs);
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(copy, s.w / 2, s.h - barH * 0.62);
      ctx.textAlign = "left";
      ctx.textBaseline = "alphabetic";
    }

    /* 배지 */
    var badge = (state.badge || "").trim();
    if (badge) {
      var pad = Math.round(s.w * 0.028);
      var bf = fitFont(ctx, badge, s.w * 0.52, Math.round(s.h * 0.062), "800");
      ctx.font = fontStr(800, bf);
      var tw = ctx.measureText(badge).width;
      var bw = tw + pad * 2;
      var bh = bf * 1.9;
      var m = Math.round(s.w * 0.03);
      var x = state.pos === "tl" || state.pos === "bl" ? m : s.w - bw - m;
      var y = state.pos === "tl" || state.pos === "tr" ? m : s.h - bh - m - (copy ? Math.round(s.h * 0.115) : 0);
      var light = state.color === "#f2b705" || state.color === "#ffffff";
      ctx.fillStyle = state.color;
      roundRect(ctx, x, y, bw, bh, bh * 0.18);
      ctx.fill();
      if (light) {
        ctx.strokeStyle = "rgba(10,11,13,0.16)";
        ctx.lineWidth = Math.max(1, Math.round(s.w * 0.0025));
        ctx.stroke();
      }
      ctx.fillStyle = light ? "#15171a" : "#ffffff";
      ctx.textBaseline = "middle";
      ctx.fillText(badge, x + pad, y + bh / 2 + bh * 0.03);
      ctx.textBaseline = "alphabetic";
    }

    $("th-sum").textContent = t.sum(s.w, s.h);
    $("th-status").textContent = state.img ? t.statusDone(s.w, s.h) : t.statusReady;
  }

  function loadFile(file) {
    if (!file || !/^image\//.test(file.type)) return;
    var reader = new FileReader();
    reader.onload = function (e) {
      var img = new Image();
      img.onload = function () {
        state.img = img;
        state.name = file.name;
        $("th-drop-title").textContent = t.fileName(file.name);
        draw();
      };
      img.src = e.target.result;
    };
    reader.readAsDataURL(file);
  }

  function download(type) {
    if (!state.img) { toast(t.needImage); return; }
    draw();
    var cv = $("th-canvas");
    var mime = type === "jpg" ? "image/jpeg" : "image/png";
    var ext = type === "jpg" ? "jpg" : "png";
    cv.toBlob(function (blob) {
      if (!blob) return;
      var url = URL.createObjectURL(blob);
      var a = document.createElement("a");
      a.href = url;
      a.download = "insightbrief-thumb-" + cv.width + "x" + cv.height + "." + ext;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
      toast(t.downloaded);
    }, mime, 0.92);
  }

  function bind() {
    if (!$("th-canvas")) return;

    $("th-file").addEventListener("change", function (e) { loadFile(e.target.files[0]); });
    var drop = $("th-drop");
    ["dragenter", "dragover"].forEach(function (ev) {
      drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add("is-over"); });
    });
    ["dragleave", "drop"].forEach(function (ev) {
      drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove("is-over"); });
    });
    drop.addEventListener("drop", function (e) {
      if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]) loadFile(e.dataTransfer.files[0]);
    });

    var sg = document.querySelector('[data-group="thsize"]');
    sg.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-value]");
      if (!b) return;
      Array.prototype.forEach.call(sg.querySelectorAll("button"), function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      var v = b.getAttribute("data-value");
      state.size = v === "custom" ? "custom" : parseInt(v, 10);
      $("th-custom").hidden = v !== "custom";
      draw();
    });
    ["th-w", "th-h"].forEach(function (id) { $(id).addEventListener("input", draw); });

    $("th-presets").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-badge]");
      if (!b) return;
      // 버튼에 보이는 글자를 그대로 씁니다(언어판에서도 그 나라 말로 배지가 찍히도록).
      var label = (b.textContent || "").trim();
      Array.prototype.forEach.call($("th-presets").querySelectorAll("button"), function (x) {
        x.setAttribute("aria-pressed", x === b && x.getAttribute("aria-pressed") !== "true" ? "true" : "false");
      });
      var same = $("th-badge").value === label;
      $("th-badge").value = same ? "" : label;
      state.badge = $("th-badge").value;
      draw();
    });
    $("th-badge").addEventListener("input", function () {
      state.badge = $("th-badge").value;
      Array.prototype.forEach.call($("th-presets").querySelectorAll("button"), function (x) {
        x.setAttribute("aria-pressed", (x.textContent || "").trim() === state.badge ? "true" : "false");
      });
      draw();
    });

    var pg = document.querySelector('[data-group="thpos"]');
    pg.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-value]");
      if (!b) return;
      Array.prototype.forEach.call(pg.querySelectorAll("button"), function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      state.pos = b.getAttribute("data-value");
      draw();
    });

    $("th-colors").addEventListener("click", function (e) {
      var b = e.target.closest("button[data-color]");
      if (!b) return;
      Array.prototype.forEach.call($("th-colors").querySelectorAll("button"), function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      state.color = b.getAttribute("data-color");
      draw();
    });

    $("th-copy").addEventListener("input", function () {
      state.copy = $("th-copy").value;
      draw();
    });

    $("th-png").addEventListener("click", function () { download("png"); });
    $("th-jpg").addEventListener("click", function () { download("jpg"); });
    $("th-reset").addEventListener("click", function () {
      state.img = null; state.name = ""; state.size = 1000; state.badge = ""; state.pos = "tl";
      state.color = "#b3261e"; state.copy = "";
      $("th-badge").value = ""; $("th-copy").value = "";
      $("th-custom").hidden = true;
      $("th-drop-title").textContent = t.dropTitle;
      $("th-drop-sub").textContent = t.dropSub;
      Array.prototype.forEach.call(document.querySelectorAll('[data-group="thsize"] button'), function (x) {
        x.setAttribute("aria-pressed", x.getAttribute("data-value") === "1000" ? "true" : "false");
      });
      Array.prototype.forEach.call(document.querySelectorAll('#th-presets button'), function (x) { x.setAttribute("aria-pressed", "false"); });
      Array.prototype.forEach.call(document.querySelectorAll('[data-group="thpos"] button'), function (x) {
        x.setAttribute("aria-pressed", x.getAttribute("data-value") === "tl" ? "true" : "false");
      });
      Array.prototype.forEach.call(document.querySelectorAll("#th-colors button"), function (x) {
        x.setAttribute("aria-pressed", x.getAttribute("data-color") === "#b3261e" ? "true" : "false");
      });
      draw();
    });

    /* 웹폰트가 준비되면 한 번 더 그립니다(배지 글자 폭이 달라지므로). */
    if (document.fonts && document.fonts.load) {
      Promise.all([
        document.fonts.load('800 40px Pretendard'),
        document.fonts.load('600 40px Pretendard')
      ]).then(draw).catch(draw);
    } else if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(draw);
    }
    draw();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bind);
  } else {
    bind();
  }
})();
