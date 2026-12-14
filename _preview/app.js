/* 우리매장 AI 비서 v2.0 - 화면 */
(function () {
  "use strict";

  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));

  const state = {
    meta: {},
    license: {},
    settings: {},
    job: null,
    pick: 0,
    runId: null,
    timer: null,
  };

  const PLATFORM_TAG = { naver: "네이버", daangn: "당근", instagram: "인스타", kakao: "문자" };
  const STATE_LABEL = {
    queued: "준비 중",
    running: "실행 중",
    filled: "입력 완료",
    sent: "전송 완료",
    manual: "직접 붙여넣기 필요",
    needs_login: "로그인 필요",
    no_playwright: "자동 실행 모듈 미설치",
    error: "문제 발생",
    done: "완료",
  };

  function toast(msg) {
    const t = $("#toast");
    t.textContent = msg;
    t.hidden = false;
    clearTimeout(t._h);
    t._h = setTimeout(() => (t.hidden = true), 2400);
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;")
      .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  async function copy(text) {
    try {
      await navigator.clipboard.writeText(text);
    } catch (e) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.top = "-1000px";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
    }
    toast("복사됐습니다. 붙여넣기 하세요!");
  }

  /* ---------------- 채팅 ---------------- */
  function addMsg(role, text) {
    const box = $("#chatLog");
    const d = document.createElement("div");
    d.className = "msg " + (role === "user" ? "user" : "bot");
    d.innerHTML = '<div class="bubble">' + esc(text).replace(/\n/g, "<br>") + "</div>";
    box.appendChild(d);
    box.scrollTop = box.scrollHeight;
    return d;
  }

  function addTyping() {
    const box = $("#chatLog");
    const d = document.createElement("div");
    d.className = "msg bot typing";
    d.innerHTML = '<div class="bubble"><span class="dot"></span><span class="dot"></span><span class="dot"></span></div>';
    box.appendChild(d);
    box.scrollTop = box.scrollHeight;
    return d;
  }

  async function send(text) {
    text = (text || "").trim();
    if (!text) return;
    addMsg("user", text);
    $("#chatText").value = "";
    autoGrow();
    const t = addTyping();
    $("#chatState").textContent = "생각하는 중";
    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          text,
          store: $("#store").value.trim(),
          industry: $("#industry").value,
          dong: $("#dong").value.trim(),
        }),
      });
      const data = await res.json();
      t.remove();
      addMsg("bot", data.reply || "…");
      if (data.license) applyLicense(data.license);
      if (data.job) renderJob(data.job);
    } catch (e) {
      t.remove();
      addMsg("bot", "프로그램과 연결이 끊겼습니다. 검은 창(서버)이 켜져 있는지 확인해 주세요.");
    } finally {
      $("#chatState").textContent = "대기 중";
    }
  }

  function autoGrow() {
    const el = $("#chatText");
    el.style.height = "auto";
    el.style.height = Math.min(el.scrollHeight, 180) + "px";
  }

  /* ---------------- 작업 카드 ---------------- */
  function renderJob(job) {
    state.job = job;
    state.pick = 0;
    $("#jobEmpty").hidden = true;
    $("#jobBody").hidden = false;
    $("#jobPlatform").textContent = PLATFORM_TAG[job.platform] || job.platform;
    $("#jobTitle").textContent = job.title || "작업";
    $("#jobSource").textContent = job.source ? "요청 내용: " + job.source : "";

    const box = $("#drafts");
    box.innerHTML = (job.drafts || [])
      .map((d, i) => (
        '<div class="draft' + (i === 0 ? " on" : "") + '" data-i="' + i + '">' +
        '<span class="d-label">' + esc(d.label || "후보 " + (i + 1)) + "</span>" +
        '<p class="d-text">' + esc(d.text) + "</p></div>"
      ))
      .join("");
    $$(".draft", box).forEach((el) => {
      el.addEventListener("click", () => {
        state.pick = Number(el.dataset.i);
        $$(".draft", box).forEach((x) => x.classList.toggle("on", x === el));
        $("#draftText").value = state.job.drafts[state.pick].text;
      });
    });
    $("#draftText").value = (job.drafts && job.drafts[0] && job.drafts[0].text) || "";

    if (job.hashtags && job.hashtags.length) {
      $("#hashtagBox").hidden = false;
      $("#hashtags").innerHTML = job.hashtags.map((t) => "<span>" + esc(t) + "</span>").join("");
      $("#btnCopyTags").onclick = () => copy(job.hashtags.join(" "));
    } else {
      $("#hashtagBox").hidden = true;
    }

    const noBrowser = job.platform === "kakao";
    $("#btnRunCheck").hidden = noBrowser;
    $("#btnRunSend").hidden = noBrowser || !state.settings.auto_send;
    $("#btnCopy").hidden = false;
    $("#runBox").hidden = true;
  }

  async function run(mode) {
    if (!state.job) return;
    const btn = mode === "send" ? $("#btnRunSend") : $("#btnRunCheck");
    btn.disabled = true;
    const old = btn.textContent;
    btn.textContent = "여는 중…";
    try {
      const res = await fetch("/api/job", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ job: state.job, mode, text: $("#draftText").value.trim() }),
      });
      const data = await res.json();
      if (!data.ok) {
        toast(data.message || "실행하지 못했습니다.");
        $("#runBox").hidden = false;
        $("#runState").textContent = "";
        $("#runSteps").innerHTML = "<li>" + esc(data.message || "") + "</li>";
        return;
      }
      state.runId = data.id;
      $("#runBox").hidden = false;
      $("#runState").textContent = "시작";
      $("#runSteps").innerHTML = "";
      pollRun();
    } catch (e) {
      toast("실행 요청을 보내지 못했습니다.");
    } finally {
      btn.disabled = false;
      btn.textContent = old;
    }
  }

  function pollRun() {
    clearInterval(state.timer);
    state.timer = setInterval(async () => {
      if (!state.runId) return;
      try {
        const res = await fetch("/api/job/" + state.runId);
        const st = await res.json();
        $("#runState").textContent = STATE_LABEL[st.state] || st.state || "";
        $("#runSteps").innerHTML = (st.steps || [])
          .map((s) => "<li><span>" + esc(s.t) + "</span> " + esc(s.msg) + "</li>").join("");
        if (st.screenshot) {
          $("#runShot").hidden = false;
          $("#runShot").src = "/api/shot/" + st.screenshot.split("/").pop() + "?t=" + Date.now();
        }
        if (st.message) $("#runState").title = st.message;
        if (st.finished) {
          clearInterval(state.timer);
          if (st.state === "sent" || st.state === "filled") toast(STATE_LABEL[st.state] + " — " + (st.message || ""));
          else if (st.message) toast(st.message.slice(0, 90));
        }
      } catch (e) {}
    }, 1500);
  }

  /* ---------------- 라이선스 ---------------- */
  function applyLicense(lic) {
    state.license = lic || {};
    const badge = $("#licenseBadge");
    const bar = $("#licenseBar");
    const mode = lic.mode;
    if (mode === "paid") {
      badge.textContent = "정식 사용 D-" + lic.days_left;
      badge.className = "badge badge-ai";
      bar.hidden = true;
    } else if (mode === "trial") {
      badge.textContent = "무료 체험 D-" + lic.days_left;
      badge.className = "badge " + (lic.days_left <= 7 ? "badge-warn" : "badge-rule");
      bar.hidden = false;
      bar.className = "license-bar" + (lic.days_left <= 7 ? " warn" : "");
      bar.innerHTML = "무료 체험 <b>D-" + lic.days_left + "</b> · " + esc(lic.trial_end) +
        "까지 모든 기능을 그대로 씁니다. <button type='button' id='barBtn'>연장 안내 보기</button>";
      const b = $("#barBtn");
      if (b) b.onclick = () => openLic();
    } else {
      badge.textContent = "체험 종료";
      badge.className = "badge badge-warn";
      bar.hidden = false;
      bar.className = "license-bar over";
      bar.innerHTML = "<b>무료 체험 30일이 끝났습니다.</b> 계속 쓰시려면 라이선스 키를 넣어 주세요. (월 3,900원) " +
        "<button type='button' id='barBtn'>라이선스 키 입력</button>";
      const b = $("#barBtn");
      if (b) b.onclick = () => openLic();
    }
    $("#licText").innerHTML = licenseText(lic);
    if (mode === "expired") openLic();
  }

  function licenseText(lic) {
    if (lic.mode === "paid") return "정식 사용 중 · <b>" + esc(lic.expires) + "</b>까지 (D-" + lic.days_left + ")";
    if (lic.mode === "trial") return "무료 체험 중 · <b>" + esc(lic.trial_end) + "</b>까지 " + lic.days_left + "일 남음";
    return "무료 체험이 끝났습니다. 키를 넣으면 바로 다시 켜집니다.";
  }

  function openLic() {
    const lic = state.license || {};
    $("#licModalTitle").textContent = lic.mode === "expired" ? "무료 체험 30일이 끝났습니다" : "라이선스 안내";
    $("#licModalLead").innerHTML = lic.mode === "expired"
      ? "그동안 잘 쓰셨죠? 계속 쓰시려면 <b>월 3,900원</b>으로 연장하시면 됩니다.<br>키를 받으셨다면 아래에 넣어 주세요."
      : "무료 체험 기간과 남은 날짜입니다. 언제든지 연장할 수 있습니다.";
    $("#licModal").hidden = false;
  }

  async function activate(key, msgEl) {
    if (!key) return;
    const res = await fetch("/api/license", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ key }),
    });
    const data = await res.json();
    msgEl.textContent = data.message || "";
    msgEl.className = "mini " + (data.ok ? "ok" : "err");
    if (data.ok) {
      applyLicense(data.license);
      setTimeout(() => ($("#licModal").hidden = true), 1200);
      toast("라이선스 등록 완료");
    }
  }

  /* ---------------- 폰 연결 ---------------- */
  function renderPhone(room) {
    const url = (room && room.phone_url) || "";
    $("#phoneUrl").value = url;
    const qr = $("#qr");
    qr.innerHTML = "";
    if (!url) return;
    if (window.QRCode) {
      new window.QRCode(qr, { text: url, width: 180, height: 180, correctLevel: window.QRCode.CorrectLevel.M });
    } else {
      qr.innerHTML = '<p class="mini">QR을 못 그렸습니다. 아래 링크를 복사해 폰으로 보내주세요.</p>';
    }
  }

  /* ---------------- 설정 ---------------- */
  function renderChannels(list) {
    $("#loginList").innerHTML = (list || [])
      .map((c) => (
        '<div class="login-row"><span>' + esc(c.label) +
        (c.profile ? ' <b class="oktag">로그인됨</b>' : ' <span class="mini">아직</span>') +
        '</span><button class="btn-ghost small" data-login="' + c.key + '" type="button">로그인 창 열기</button></div>'
      ))
      .join("");
    $$("[data-login]").forEach((b) => {
      b.addEventListener("click", async () => {
        b.disabled = true;
        const res = await fetch("/api/login", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ channel: b.dataset.login }),
        });
        const data = await res.json();
        toast(data.message || "로그인 창을 열었습니다.");
        b.disabled = false;
      });
    });
  }

  function applyConfig(cfg) {
    const badge = $("#engineBadge");
    if (badge) {
      badge.textContent = cfg && cfg.has_key ? "AI 모드" : "기본 모드 (무료)";
    }
    $("#provider").value = (cfg && cfg.provider) || "none";
    toggleKeyField();
  }

  function toggleKeyField() {
    const p = $("#provider").value;
    $("#keyField").hidden = p === "none";
    $("#keyHelp").textContent =
      p === "groq" ? "무료 키: console.groq.com/keys (구글 로그인 → Create API Key)" :
      p === "openai" ? "유료 키: platform.openai.com/api-keys" : "";
  }

  async function saveCfg() {
    const res = await fetch("/api/config", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ provider: $("#provider").value, api_key: $("#apiKey").value.trim() }),
    });
    const data = await res.json();
    applyConfig(data.config);
    $("#cfgMsg").textContent = "저장했습니다.";
    $("#apiKey").value = "";
    toast("설정 저장 완료");
  }

  async function saveSetting(patch) {
    const res = await fetch("/api/settings", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(patch),
    });
    const data = await res.json();
    state.settings = data.settings || state.settings;
    $("#btnRunSend").hidden = !(state.settings.auto_send && state.job && state.job.platform !== "kakao");
    $("#autoSendNote").textContent = state.settings.auto_send
      ? "자동 전송이 켜져 있습니다. [자동 전송까지]를 누르면 제가 등록 버튼까지 누릅니다."
      : "기본은 ‘확인 모드’입니다. 문장을 넣고 멈추니, 마지막 [등록]만 사장님이 눌러 주세요.";
  }

  /* ---------------- init ---------------- */
  async function init() {
    try {
      const res = await fetch("/api/meta");
      state.meta = await res.json();
    } catch (e) {
      state.meta = {};
    }
    const m = state.meta;
    state.settings = m.settings || {};
    state.license = m.license || {};

    $("#industry").innerHTML = (m.industries || ["기타"]).map((n) => '<option value="' + n + '">' + n + "</option>").join("");
    $("#store").value = state.settings.store || "";
    $("#industry").value = state.settings.industry || "기타";
    $("#dong").value = state.settings.dong || "";
    $("#autoSend").checked = !!state.settings.auto_send;

    applyLicense(m.license || {});
    applyConfig(m.config || {});
    renderChannels(m.channels || []);
    renderPhone(m.room || {});

    // 매장 정보 저장
    let saveT = null;
    ["#store", "#industry", "#dong"].forEach((sel) => {
      $(sel).addEventListener("input", () => {
        clearTimeout(saveT);
        saveT = setTimeout(() => saveSetting({
          store: $("#store").value.trim(),
          industry: $("#industry").value,
          dong: $("#dong").value.trim(),
        }), 700);
      });
      $(sel).addEventListener("change", () => saveSetting({
        store: $("#store").value.trim(),
        industry: $("#industry").value,
        dong: $("#dong").value.trim(),
      }));
    });

    // 채팅
    $("#btnSend").addEventListener("click", () => send($("#chatText").value));
    $("#chatText").addEventListener("input", autoGrow);
    $("#chatText").addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        send($("#chatText").value);
      }
    });
    $$("#chips button").forEach((b) => b.addEventListener("click", () => send(b.dataset.chip)));

    // 작업 카드
    $("#btnRunCheck").addEventListener("click", () => run("check"));
    $("#btnRunSend").addEventListener("click", () => run("send"));
    $("#btnCopy").addEventListener("click", () => copy($("#draftText").value));
    $("#btnRegen").addEventListener("click", async () => {
      if (!state.job) return;
      const res = await fetch("/api/regenerate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ job: state.job }),
      });
      const data = await res.json();
      if (data.job) renderJob(data.job);
      toast("다시 만들었습니다.");
    });

    // 모달들
    $("#btnPhone").addEventListener("click", () => ($("#phoneModal").hidden = false));
    $("#btnClosePhone").addEventListener("click", () => ($("#phoneModal").hidden = true));
    $("#btnCopyPhone").addEventListener("click", () => copy($("#phoneUrl").value));
    $("#btnNewRoom").addEventListener("click", async () => {
      const res = await fetch("/api/room/new", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" });
      const data = await res.json();
      if (data.room) {
        renderPhone(data.room);
        $("#roomMsg").textContent = "새 방 코드로 바꿨습니다. 예전 링크는 더 이상 쓰이지 않습니다.";
      }
    });

    $("#btnSettings").addEventListener("click", () => {
      $("#modal").hidden = false;
      $("#licText").innerHTML = licenseText(state.license);
    });
    $("#btnCloseModal").addEventListener("click", () => ($("#modal").hidden = true));
    $("#btnCloseLic").addEventListener("click", () => ($("#licModal").hidden = true));
    $("#modal").addEventListener("click", (e) => { if (e.target.id === "modal") $("#modal").hidden = true; });
    $("#licModal").addEventListener("click", (e) => { if (e.target.id === "licModal") $("#licModal").hidden = true; });
    $("#phoneModal").addEventListener("click", (e) => { if (e.target.id === "phoneModal") $("#phoneModal").hidden = true; });

    $("#autoSend").addEventListener("change", () => saveSetting({ auto_send: $("#autoSend").checked }));
    $("#provider").addEventListener("change", toggleKeyField);
    $("#btnSaveCfg").addEventListener("click", saveCfg);
    $("#btnTest").addEventListener("click", async () => {
      $("#cfgMsg").textContent = "확인 중…";
      const res = await fetch("/api/test", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ provider: $("#provider").value, api_key: $("#apiKey").value.trim() }),
      });
      const data = await res.json();
      $("#cfgMsg").textContent = data.message;
    });
    $("#btnLic").addEventListener("click", () => activate($("#licKey").value.trim(), $("#licMsg")));
    $("#btnLic2").addEventListener("click", () => activate($("#licKey2").value.trim(), $("#licMsg2")));

    // QR 라이브러리 (인터넷 필요, 없으면 링크만)
    if (window.QRCode === undefined) {
      const s = document.createElement("script");
      s.src = "https://cdn.jsdelivr.net/npm/qrcodejs@1.0.0/qrcode.min.js";
      s.onload = () => renderPhone(state.meta.room || {});
      document.body.appendChild(s);
    }
  }

  document.addEventListener("DOMContentLoaded", init);
})();
