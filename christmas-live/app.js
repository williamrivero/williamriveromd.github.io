(() => {
  "use strict";
  const app = document.querySelector("#app"),
    notice = document.querySelector("#notice"),
    connection = document.querySelector("#connection");
  const avatars = ["⭐", "🐧", "🦌", "🎄", "🎁", "🏮"],
    esc = (s) =>
      String(s ?? "").replace(
        /[&<>"']/g,
        (c) =>
          ({
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;",
          })[c],
      );
  const params = new URLSearchParams(location.search);
  let roomCode = params.get("room")?.toUpperCase() || "",
    view = params.get("view") || "",
    session = null,
    state = null,
    busy = false,
    pollTimer,
    signature = "",
    clockOffset = 0,
    failures = 0,
    available = true;
  // getRandomValues is available on local HTTP previews as well as production HTTPS.
  function newSessionToken() {
    const uuid = () => {
      const b = crypto.getRandomValues(new Uint8Array(16));
      b[6] = (b[6] & 15) | 64;
      b[8] = (b[8] & 63) | 128;
      const h = Array.from(b, (x) => x.toString(16).padStart(2, "0")).join("");
      return `${h.slice(0, 8)}-${h.slice(8, 12)}-${h.slice(12, 16)}-${h.slice(16, 20)}-${h.slice(20)}`;
    };
    return uuid() + uuid();
  }
  const store = {
    get(k) {
      try {
        return JSON.parse(localStorage.getItem(k));
      } catch {
        return null;
      }
    },
    set(k, v) {
      try {
        localStorage.setItem(k, JSON.stringify(v));
        return true;
      } catch {
        return false;
      }
    },
  };
  function message(s) {
    notice.textContent = s;
    clearTimeout(message.timer);
    message.timer = setTimeout(() => (notice.textContent = ""), 6500);
  }
  async function api(body, token = session?.token) {
    const controller = new AbortController(),
      timeout = setTimeout(() => controller.abort(), 12000);
    try {
      const r = await fetch(
        "/api/arcade" + (!body ? "?code=" + encodeURIComponent(roomCode) : ""),
        {
          method: body ? "POST" : "GET",
          cache: "no-store",
          signal: controller.signal,
          headers: {
            ...(body ? { "Content-Type": "application/json" } : {}),
            ...(token ? { Authorization: "Bearer " + token } : {}),
          },
          ...(body ? { body: JSON.stringify(body) } : {}),
        },
      );
      const data = await r.json();
      if (!r.ok)
        throw Object.assign(
          new Error(
            data.error || "The service could not complete that request.",
          ),
          { status: r.status },
        );
      return data;
    } catch (e) {
      if (e.name === "AbortError")
        throw new Error("The connection is taking too long. Please try again.");
      throw e;
    } finally {
      clearTimeout(timeout);
    }
  }
  function saveSession(s) {
    session = s;
    roomCode = s.code;
    view = s.role;
    if (!store.set("christmas-live:" + roomCode + ":" + view, s))
      message(
        "Browser storage is unavailable. Keep this tab open to retain your session.",
      );
    history.replaceState(null, "", "?room=" + roomCode + "&view=" + view);
  }
  const joinURL = () =>
    location.origin + location.pathname + "?room=" + roomCode;
  const button = (action, label, cls = "quiet", extra = "") =>
    `<button type="button" class="${cls}" data-action="${action}" ${extra}>${label}</button>`;
  function home() {
    document.body.classList.remove("display");
    app.innerHTML = `<section class="hero"><div><p class="eyebrow">THIS CHRISTMAS, PLAY TOGETHER</p><h1>A little cheer.<br><span class="accent">A lot to share.</span></h1><p class="lead">Your whole room. One Christmas quiz. Join on your phone, discover something new, and collect stars together.</p><div class="chips"><span class="chip">No downloads</span><span class="chip">No speed bonuses</span><span class="chip">A live scoreboard</span></div><p class="muted">Playing during dialysis? Keep your access arm still, use your free hand, or ask a companion to tap for you. Care always comes first.</p></div><section class="panel join-panel"><p class="eyebrow">YOUR SEAT AT THE PARTY</p><h2>Join the room.</h2><form id="join" class="form-grid"><label>Room code<input name="code" value="${esc(roomCode)}" placeholder="ABC234" maxlength="6" minlength="6" pattern="[A-Za-z2-9]{6}" autocomplete="off" autocapitalize="characters" spellcheck="false" required></label><label>Your nickname or team name<input name="name" maxlength="24" placeholder="Merry Penguin" autocomplete="off" required></label><div><p class="inline-note">Choose your festive friend</p><div class="avatars" aria-label="Choose an avatar">${avatars.map((a, i) => `<button class="avatar-choice" type="button" data-avatar="${i}" aria-label="Avatar ${["star", "penguin", "reindeer", "tree", "gift", "lantern"][i]}" aria-pressed="${i === 0}">${a}</button>`).join("")}</div></div><button type="submit">Join the party</button></form><p class="inline-note">One phone per person, pair, or team. Your host will explain which mode you’re playing.</p><div class="divider"></div><button class="quiet full-width" data-action="host-form">I’m hosting</button></section></section><section class="packs" aria-label="Christmas games"><article class="pack"><div class="pack-symbol" aria-hidden="true">🏮</div><p class="eyebrow">PATIENTS & CARE PARTNERS</p><h3>The Merry Kidney Christmas Party</h3><p>Help Santa prepare a holiday basket, sort fact from fiction, and unwrap good habits.</p><strong>12 questions · 2 crowd votes · 20–25 min</strong></article><article class="pack"><div class="pack-symbol" aria-hidden="true">🎁</div><p class="eyebrow">DIALYSIS STAFF TEAMS</p><h3>Operation: Save Santa’s Dialysis Shift</h3><p>Solve a holiday handover, spot safety slips, and help the whole team reach the celebration.</p><strong>16 questions · 2 crowd votes · 25–35 min</strong></article></section>`;
  }
  function hostForm() {
    session = null;
    state = null;
    roomCode = "";
    view = "";
    signature = "";
    history.replaceState(null, "", location.pathname);
    connection.textContent = "";
    app.innerHTML = `<div style="max-width:650px;margin:30px auto"><p class="eyebrow">BRING THE ROOM TOGETHER</p><h1 style="font-size:3rem">Host a Christmas party.</h1><section class="panel"><form id="create" class="form-grid"><label>Game<select name="pack"><option value="patient">Patients · Merry Kidney Christmas Party</option><option value="staff">Staff · Save Santa’s Dialysis Shift</option></select></label><label>Play as<select name="mode"><option value="individual">Individuals or pairs · one phone each</option><option value="team">Teams · one phone per team</option></select></label><label>Seconds per question<input name="seconds" type="number" min="20" max="120" step="1" value="45" required></label><label>Organizer’s hosting key<input name="key" type="password" autocomplete="off" autocapitalize="none" spellcheck="false" required></label><p class="inline-note">Use the hosting key supplied by your site organizer. It is used only to create the room and is not saved on this device.</p><button type="submit">Create game room</button><button type="button" class="quiet" data-action="home">Back to joining</button></form></section><p class="inline-note">Correct answers earn stars; speed does not. You control each reveal. Pause or add time whenever care activities need attention. Open the display on your TV after creating the room.</p></div>`;
  }
  function leaderboard(s, full = false) {
    const list = full ? s.board : s.board.slice(0, 5);
    return `<div class="scoreboard"><p class="eyebrow">${s.phase === "finished" ? "THE FINAL SCOREBOARD" : "CHRISTMAS STARS"}</p><h3>${s.phase === "lobby" ? "Our party guests" : s.phase === "finished" ? "Everyone’s results" : "Leading the cheer"}</h3>${list.length ? `<ol class="board-list">${list.map((p) => `<li><span class="rank">${p.rank}</span><span class="avatar" aria-hidden="true">${avatars[p.avatar]}</span><span class="name">${esc(p.name)}</span><strong>${p.score} ★</strong></li>`).join("")}</ol>` : '<p class="muted">Waiting for our first guest…</p>'}<p class="inline-note">Equal scores share a rank. Every player stays in the game.</p><div class="star-progress" aria-label="${s.stars} ${s.stars === 1 ? "star" : "stars"} earned together"><i style="width:${s.maxStars ? Math.min(100, (s.stars / s.maxStars) * 100) : 0}%"></i></div><p class="inline-note">${s.stars} ${s.stars === 1 ? "star" : "stars"} earned together ${s.stars ? "✦" : ""}</p></div>`;
  }
  function hostControls(s) {
    let c = "";
    if (s.phase === "lobby")
      c += button("start", "Start the party", "", s.players ? "" : "disabled");
    if (s.phase === "open") c += button("pause", "Pause");
    if (s.phase === "paused") c += button("resume", "Resume", "");
    if (["open", "paused"].includes(s.phase))
      c +=
        button("extend", "Add 20 seconds") +
        button("close", "Close answers", "");
    if (s.phase === "closed")
      c += button("reveal", "Reveal answer & scores", "");
    if (s.phase === "revealed")
      c +=
        s.index < s.total - 1
          ? button("next", "Next question", "")
          : button("finish", "Celebrate the final scores", "");
    if (s.phase === "finished")
      c +=
        button("export", "Download scoreboard", "") +
        button("host-form", "Host another game");
    return `<div class="actions" aria-label="Host game controls">${c}</div>${s.phase !== "finished" ? `<details class="host-tools" id="host-tools"><summary>Room controls & players</summary><div class="actions">${button("lock", s.locked ? "Unlock joining" : "Lock joining")}${s.index >= 0 ? button("unscore", "Make this question unscored") : ""}${["revealed", "lobby"].includes(s.phase) ? button("finish", "Finish game early", "danger") : ""}${button("export", "Download scores so far")}</div><p class="inline-note">${s.locked ? "Joining is locked. Existing players can reconnect." : "New players can join until you lock the room."} ${s.pack === "staff" && s.mode === "team" ? "Each team may ask you for one 20-second Christmas Huddle." : ""}</p>${s.board.map((p) => `<div class="roster-item"><span>${avatars[p.avatar]} ${esc(p.name)}</span>${s.pack === "staff" && s.mode === "team" && ["open", "paused"].includes(s.phase) ? button("huddle", p.huddle ? "Huddle used" : "Give huddle", "quiet", `data-player="${p.id}" ${p.huddle ? "disabled" : ""}`) : ""}${button("remove", "Remove", "quiet", `data-player="${p.id}" data-name="${esc(p.name)}"`)}</div>`).join("")}</details>` : ""}`;
  }
  function render(s) {
    if (
      state &&
      state.code === s.code &&
      (s.revision < state.revision ||
        (s.revision === state.revision && s.answered < state.answered))
    )
      return;
    const sig = JSON.stringify({ ...s, serverNow: 0 });
    clockOffset = s.serverNow - Date.now();
    state = s;
    if (signature === sig) return;
    signature = sig;
    const focused = document.activeElement?.dataset?.action,
      toolsOpen = document.querySelector("#host-tools")?.open;
    const host = s.role === "host",
      player = s.role === "player",
      display = view === "display";
    document.body.classList.toggle("display", display);
    const q = s.question,
      revealed = ["revealed", "finished"].includes(s.phase),
      answered = s.me?.answer !== null && s.me?.answer !== undefined;
    let stage = "";
    if (s.phase === "lobby")
      stage = `<div class="celebration"><span class="big-symbol" aria-hidden="true">🏮</span><p class="eyebrow">THE MORE, THE MERRIER</p><h2>Come on in.</h2><p>${s.players} ${s.mode === "team" ? "teams" : "players"} at the party so far.</p><p class="muted">${player ? "You’re in, " + esc(s.me.name) + "! Your host will start soon." : "Share the code. Choose a festive friend. Let’s learn together."}</p><p class="inline-note">${s.mode === "team" ? "One phone submits for each team." : "Play individually or with a companion on one phone."}<br>Correct answers earn stars. No speed bonuses. No elimination.</p></div>`;
    else if (s.phase === "finished")
      stage = `<div class="celebration"><span class="big-symbol" aria-hidden="true">🌟</span><p class="eyebrow">THAT’S A CHRISTMAS WRAP</p><h2>A room full of stars.</h2><p>${s.stars} ${s.stars === 1 ? "star" : "stars"}. ${s.players} ${s.mode === "team" ? "teams" : "players"}. Plenty to celebrate.</p>${
        s.board.length
          ? `<p>Our Christmas ${s.board.filter((p) => p.rank === 1).length > 1 ? "champions" : "champion"}: <strong>${s.board
              .filter((p) => p.rank === 1)
              .map((p) => esc(p.name))
              .join(" · ")}</strong></p>`
          : ""
      }${player ? `<p class="personal">${esc(s.me.name)} · ${s.me.score} ${s.me.score === 1 ? "star" : "stars"} · Rank ${s.me.rank}</p>` : ""}<p class="muted">Keep the questions coming—and carry one helpful habit into the new year.</p></div>${leaderboard(s, true)}`;
    else
      stage = `<div class="stage-meta"><p class="eyebrow">${esc(q.round)}<br>${q.kind === "poll" ? "JUST FOR FUN · NO POINTS" : q.points + " " + (q.points === 1 ? "STAR" : "STARS")} · ${s.index + 1} / ${s.total}</p><span class="timer" id="timer"></span></div><h2 id="question-title">${esc(q.prompt)}</h2>${s.phase === "paused" ? '<p class="status-banner">The host has paused the game. Take your time.</p>' : ""}<div class="answers" aria-labelledby="question-title">${q.options.map((o, i) => `<button class="answer ${revealed && q.correct === i ? "correct" : ""} ${player && s.me.answer === i ? "selected" : ""}" data-choice="${i}" ${!player || s.phase !== "open" || answered ? "disabled" : ""}><span class="letter">${String.fromCharCode(65 + i)}</span><span>${esc(o)}${revealed && q.correct === i ? " <strong>✓ Correct</strong>" : ""}${player && s.me.answer === i ? " <strong>· Your answer</strong>" : ""}</span>${revealed ? `<span class="count">${q.distribution[i]} ${q.distribution[i] === 1 ? "vote" : "votes"}</span>` : ""}</button>`).join("")}</div><p class="inline-note">${s.answered} of ${s.players} ${s.mode === "team" ? "teams" : "players"} answered${s.phase === "closed" ? " · Answers are closed. Waiting for the reveal." : ""}</p>${player && answered && !revealed ? '<p class="personal" role="status">✓ Answer received. Watch for the reveal!</p>' : ""}${revealed ? `<div class="reveal"><p>${q.kind === "poll" ? "The room has spoken!" : q.points ? "A little learning to take with you." : "This question is unscored."}</p><p>${esc(q.explanation)}</p>${q.source ? `<a href="${esc(q.source.url)}" target="_blank" rel="noopener">${esc(q.source.title)}</a>` : ""}</div>` : ""}${player ? `<p class="personal">${esc(s.me.name)} · ${s.me.score} ${s.me.score === 1 ? "star" : "stars"} · Rank ${s.me.rank}</p>` : ""}`;
    app.innerHTML = `<div class="room-top"><div><p class="eyebrow">CHRISTMAS LIVE! · ${host ? "HOST DESK" : player ? "YOUR PARTY" : "ROOM DISPLAY"}</p><h1>${esc(s.title)}</h1><span class="room-code">${s.code}</span></div><div class="actions">${host ? `<a class="button quiet" href="?room=${s.code}&view=display" target="_blank" rel="noopener">Open TV display</a>` : ""}${display ? button("fullscreen", "Full screen") : ""}${button("leave", host ? "Leave host desk" : "Leave room")}</div></div><div class="room-grid"><section class="panel stage">${stage}${host ? hostControls(s) : ""}</section><aside class="panel side-panel"><div><p class="eyebrow">${s.locked ? "ROOM JOINING LOCKED" : "SCAN. JOIN. CELEBRATE."}</p><div id="qr" class="qr" aria-label="QR code to join the room"></div><strong class="room-code">${s.code}</strong><a class="join-link" href="${esc(joinURL())}" target="_blank" rel="noopener">${esc(joinURL())}</a>${button("copy", "Copy join link", "quiet", 'style="margin-top:14px"')}<p class="inline-note">Keep this tab open. Your place reconnects on this browser.</p></div>${s.phase !== "finished" ? leaderboard(s) : ""}</aside></div>`;
    try {
      const qr = qrcode(0, "M");
      qr.addData(joinURL());
      qr.make();
      document.querySelector("#qr").innerHTML = qr.createSvgTag(4, 0);
    } catch {
      document.querySelector("#qr").hidden = true;
    }
    if (toolsOpen && document.querySelector("#host-tools"))
      document.querySelector("#host-tools").open = true;
    if (focused)
      document
        .querySelector(`[data-action="${focused}"]`)
        ?.focus({ preventScroll: true });
    tick();
  }
  function tick() {
    const el = document.querySelector("#timer");
    if (!el || !state) return;
    const left =
      state.phase === "paused"
        ? Math.ceil(state.remaining / 1000)
        : Math.max(
            0,
            Math.ceil((state.deadline - Date.now() - clockOffset) / 1000),
          );
    el.textContent =
      state.phase === "open"
        ? left
          ? left + " seconds"
          : "Answers closing…"
        : state.phase === "paused"
          ? left + " seconds · paused"
          : state.phase === "closed"
            ? "Answers closed"
            : "Revealed";
    if (state.phase === "open" && !left)
      document
        .querySelectorAll("[data-choice]")
        .forEach((b) => (b.disabled = true));
  }
  async function poll() {
    clearTimeout(pollTimer);
    if (!roomCode || (!session && view !== "display")) return;
    if (busy) {
      pollTimer = setTimeout(poll, 1000);
      return;
    }
    try {
      const s = await api();
      failures = 0;
      connection.textContent = "Connected";
      render(s);
    } catch (e) {
      failures++;
      connection.textContent = "Reconnecting…";
      if (e.status === 403 || e.status === 404) {
        connection.textContent = "Room unavailable";
        message(e.message);
        app.innerHTML = `<section class="panel"><h2>Let’s reconnect.</h2><p>${esc(e.message)}</p>${button("home", "Back to joining", "")}</section>`;
        return;
      }
    }
    if (state?.phase === "finished") return;
    pollTimer = setTimeout(
      poll,
      document.hidden ? 10000 : Math.min(10000, 2500 + failures * 1500),
    );
  }
  async function act(action, el) {
    if (action === "home" || action === "leave") {
      if (
        action === "leave" &&
        session?.role === "host" &&
        !confirm(
          "Leave the host desk? The room stays active. Return to this room on this browser to resume hosting.",
        )
      )
        return;
      clearTimeout(pollTimer);
      session = null;
      state = null;
      signature = "";
      view = "";
      roomCode = "";
      history.replaceState(null, "", location.pathname);
      connection.textContent = "";
      home();
      return;
    }
    if (action === "host-form") {
      clearTimeout(pollTimer);
      hostForm();
      return;
    }
    if (action === "copy") {
      try {
        await navigator.clipboard.writeText(joinURL());
        message("Join link copied.");
      } catch {
        message("Copy the join link shown below the QR code.");
      }
      return;
    }
    if (action === "fullscreen") {
      try {
        if (document.fullscreenElement) await document.exitFullscreen();
        else await document.documentElement.requestFullscreen();
      } catch {
        message("Use your browser’s full-screen option.");
      }
      return;
    }
    if (action === "export") {
      exportScores();
      return;
    }
    if (busy || !state) return;
    if (
      action === "finish" &&
      !confirm(
        "Finish this game and show the final scoreboard? This cannot be undone.",
      )
    )
      return;
    if (
      action === "remove" &&
      !confirm("Remove " + el.dataset.name + " from this room and scoreboard?")
    )
      return;
    if (
      action === "unscore" &&
      !confirm(
        "Remove this question’s points for everyone? This cannot be undone.",
      )
    )
      return;
    busy = true;
    el.disabled = true;
    try {
      render(
        await api({
          action,
          code: roomCode,
          revision: state.revision,
          ...(el.dataset.player ? { player: el.dataset.player } : {}),
        }),
      );
    } catch (e) {
      message(e.message);
    } finally {
      busy = false;
      signature = "";
      poll();
    }
  }
  function exportScores() {
    if (!state) return;
    const csv = (s) =>
      '"' +
      String(s)
        .replace(/^[=+\-@\t\r]/, "'")
        .replace(/"/g, '""') +
      '"';
    const text =
      "\uFEFFRank,Nickname,Stars\r\n" +
      state.board
        .map((p) => [p.rank, p.name, p.score].map(csv).join(","))
        .join("\r\n");
    const url = URL.createObjectURL(
      new Blob([text], { type: "text/csv;charset=utf-8" }),
    );
    const a = document.createElement("a");
    a.href = url;
    a.download = "christmas-" + roomCode + "-scores.csv";
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  app.addEventListener("click", async (e) => {
    const el = e.target.closest("button,a");
    if (!el || el.disabled) return;
    if (el.dataset.avatar !== undefined) {
      app
        .querySelectorAll("[data-avatar]")
        .forEach((b) => b.setAttribute("aria-pressed", String(b === el)));
      return;
    }
    if (el.dataset.action) {
      await act(el.dataset.action, el);
      return;
    }
    if (el.dataset.choice !== undefined && !busy) {
      busy = true;
      app.querySelectorAll("[data-choice]").forEach((b) => (b.disabled = true));
      try {
        render(
          await api({
            action: "answer",
            code: roomCode,
            index: state.index,
            choice: Number(el.dataset.choice),
          }),
        );
      } catch (err) {
        message(err.message);
      } finally {
        busy = false;
        signature = "";
        poll();
      }
    }
  });
  app.addEventListener("change", (e) => {
    if (e.target.name === "pack") {
      const f = e.target.form;
      f.elements.seconds.value = e.target.value === "patient" ? 45 : 40;
      f.elements.mode.value =
        e.target.value === "staff" ? "team" : "individual";
    }
  });
  app.addEventListener("submit", async (e) => {
    e.preventDefault();
    if (busy) return;
    busy = true;
    const f = e.target,
      b = f.querySelector("[type=submit]");
    b.disabled = true;
    const d = Object.fromEntries(new FormData(f));
    try {
      let s;
      if (f.id === "join") {
        const c = d.code.toUpperCase();
        let pending = store.get("christmas-live:" + c + ":pending");
        if (!pending) {
          pending = newSessionToken();
          store.set("christmas-live:" + c + ":pending", pending);
        }
        const old = store.get("christmas-live:" + c + ":player");
        s = await api(
          {
            action: "join",
            code: c,
            name: d.name,
            avatar: Number(
              f.querySelector("[aria-pressed=true]").dataset.avatar,
            ),
          },
          old?.token || pending,
        );
      } else {
        s = await api(
          {
            action: "create",
            pack: d.pack,
            mode: d.mode,
            seconds: Number(d.seconds),
          },
          d.key.trim(),
        );
        f.elements.key.value = "";
      }
      saveSession(s);
      signature = "";
    } catch (err) {
      message(err.message);
    } finally {
      busy = false;
      b.disabled = false;
      if (session) poll();
    }
  });
  const modes = ["dark", "light", "dim", "epaper"];
  let mode = store.get("christmas-appearance") || "dark";
  function appearance() {
    document.documentElement.dataset.theme =
      mode === "light" || mode === "epaper" ? "light" : "dark";
    document.documentElement.dataset.shade = mode;
    document.querySelector("meta[name=theme-color]").content = {
      dark: "#0b2526",
      light: "#f2f7f3",
      dim: "#192e30",
      epaper: "#ffffff",
    }[mode];
    document.querySelector("#appearance").textContent = {
      dark: "Dark",
      light: "Light",
      dim: "Dim",
      epaper: "E-paper",
    }[mode];
  }
  document.querySelector("#appearance").addEventListener("click", () => {
    mode = modes[(modes.indexOf(mode) + 1) % modes.length];
    store.set("christmas-appearance", mode);
    appearance();
  });
  appearance();
  setInterval(tick, 250);
  document.addEventListener("visibilitychange", () => {
    if (!document.hidden) poll();
  });
  window.addEventListener("online", () => poll());
  window.addEventListener("offline", () => {
    connection.textContent = "Offline · waiting for connection";
  });
  if (roomCode && view !== "display")
    session = store.get(
      "christmas-live:" +
        roomCode +
        ":" +
        (view === "host" ? "host" : "player"),
    );
  if (roomCode && (session || view === "display")) poll();
  else home();
})();
