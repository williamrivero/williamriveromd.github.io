import { PACKS, SOURCES } from "./questions.js";
const TTL = 12 * 60 * 60 * 1000,
  MAX_PLAYERS = 150;
const TABLES = [
  `CREATE TABLE IF NOT EXISTS arcade_rooms(code TEXT PRIMARY KEY,host_hash TEXT NOT NULL,pack TEXT NOT NULL,questions TEXT NOT NULL,title TEXT NOT NULL,seconds INTEGER NOT NULL,mode TEXT NOT NULL,phase TEXT NOT NULL DEFAULT 'lobby',idx INTEGER NOT NULL DEFAULT -1,revision INTEGER NOT NULL DEFAULT 0,deadline INTEGER NOT NULL DEFAULT 0,remaining INTEGER NOT NULL DEFAULT 0,revealed INTEGER NOT NULL DEFAULT 0,unscored TEXT NOT NULL DEFAULT '[]',locked INTEGER NOT NULL DEFAULT 0,created INTEGER NOT NULL,expires INTEGER NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS arcade_players(room TEXT NOT NULL,id TEXT NOT NULL,token_hash TEXT NOT NULL,name TEXT NOT NULL,avatar INTEGER NOT NULL,removed INTEGER NOT NULL DEFAULT 0,huddle INTEGER NOT NULL DEFAULT 0,score INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(room,id),UNIQUE(room,token_hash),UNIQUE(room,name))`,
  `CREATE TABLE IF NOT EXISTS arcade_answers(room TEXT NOT NULL,player TEXT NOT NULL,idx INTEGER NOT NULL,choice INTEGER NOT NULL,created INTEGER NOT NULL,PRIMARY KEY(room,player,idx))`,
  `CREATE INDEX IF NOT EXISTS arcade_answers_question ON arcade_answers(room,idx)`,
];
const initialized = new WeakSet();
export const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Content-Type-Options": "nosniff",
    },
  });
function fail(message, status = 400) {
  throw Object.assign(new Error(message), { status });
}
const token = () => crypto.randomUUID() + crypto.randomUUID();
async function hash(s) {
  return Array.from(
    new Uint8Array(
      await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)),
    ),
  )
    .map((x) => x.toString(16).padStart(2, "0"))
    .join("");
}
function code() {
  const a = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789",
    b = crypto.getRandomValues(new Uint8Array(6));
  return [...b].map((x) => a[x % a.length]).join("");
}
const cleanCode = (x) =>
  String(x || "")
    .toUpperCase()
    .replace(/[^A-Z2-9]/g, "");
async function database(env) {
  const raw = env.REVIEWS_DB;
  if (!raw)
    fail(
      "Live rooms are not configured yet. Please contact the organizer.",
      503,
    );
  if (!initialized.has(raw)) {
    await raw.batch(TABLES.map((s) => raw.prepare(s)));
    initialized.add(raw);
  }
  // Without the Sessions API, D1 routes every query to the primary database.
  // Keep this game on primary for fresh answers and host controls.
  return raw;
}
async function room(db, c) {
  const r = await db
    .prepare("SELECT * FROM arcade_rooms WHERE code=? AND expires>?")
    .bind(c, Date.now())
    .first();
  if (!r) fail("Room not found or expired. Check the six-character code.", 404);
  r.qs = JSON.parse(r.questions);
  r.excluded = JSON.parse(r.unscored);
  return r;
}
function effective(r, now = Date.now()) {
  return r.phase === "open" && r.deadline <= now ? "closed" : r.phase;
}
async function identity(db, r, t) {
  if (!t) return { role: "display" };
  const h = await hash(t);
  if (h === r.host_hash) return { role: "host" };
  const p = await db
    .prepare(
      "SELECT id,name,avatar,huddle,removed FROM arcade_players WHERE room=? AND token_hash=?",
    )
    .bind(r.code, h)
    .first();
  if (!p || p.removed)
    fail(
      "This player session is no longer active. Ask the host for help.",
      403,
    );
  return { role: "player", player: p };
}
async function snapshot(db, r, who) {
  const now = Date.now(),
    phase = effective(r, now),
    q = r.qs[r.idx];
  const ps = (
    await db
      .prepare(
        "SELECT id,name,avatar,huddle,score FROM arcade_players WHERE room=? AND removed=0 ORDER BY name",
      )
      .bind(r.code)
      .all()
  ).results;
  const current = (
    await db
      .prepare(
        "SELECT a.player,a.choice FROM arcade_answers a JOIN arcade_players p ON p.room=a.room AND p.id=a.player WHERE a.room=? AND a.idx=? AND p.removed=0",
      )
      .bind(r.code, r.idx)
      .all()
  ).results;
  const board = ps.sort(
    (a, b) => b.score - a.score || a.name.localeCompare(b.name),
  );
  board.forEach((p, i) => {
    p.rank = i && p.score === board[i - 1].score ? board[i - 1].rank : i + 1;
  });
  const revealed = phase === "revealed" || phase === "finished";
  const question = q
    ? {
        id: q.id,
        round: q.round,
        prompt: q.prompt,
        options: q.options,
        kind: q.kind,
        points: r.excluded.includes(r.idx) ? 0 : q.points,
      }
    : null;
  if (question && revealed)
    Object.assign(question, {
      correct: q.correct,
      explanation: q.explanation,
      source: SOURCES[q.source] || null,
      distribution: q.options.map(
        (_, i) => current.filter((a) => a.choice === i).length,
      ),
    });
  const me = who.player
    ? {
        ...board.find((p) => p.id === who.player.id),
        answer: current.find((a) => a.player === who.player.id)?.choice ?? null,
      }
    : null;
  // Only host can see roster identifiers and huddle tokens; display needs nicknames and scores only.
  const publicBoard = board.map(({ name, avatar, score, rank }) => ({
    name,
    avatar,
    score,
    rank,
  }));
  return {
    code: r.code,
    title: r.title,
    pack: r.pack,
    mode: r.mode,
    phase,
    revision: r.revision,
    index: r.idx,
    total: r.qs.length,
    question,
    deadline: r.deadline,
    remaining: r.remaining,
    serverNow: now,
    expires: r.expires,
    locked: !!r.locked,
    answered: current.length,
    players: ps.length,
    role: who.role,
    me,
    board: who.role === "host" ? board : publicBoard,
    stars: board.reduce((n, p) => n + p.score, 0),
    maxStars:
      ps.length *
      r.qs.reduce((n, x, i) => n + (r.excluded.includes(i) ? 0 : x.points), 0),
  };
}
async function update(db, r, patch) {
  const fields = Object.keys(patch);
  const res = await db
    .prepare(
      `UPDATE arcade_rooms SET ${fields.map((k) => k + "=?").join(",")},revision=revision+1 WHERE code=? AND revision=? AND expires>?`,
    )
    .bind(...fields.map((k) => patch[k]), r.code, r.revision, Date.now())
    .run();
  if (!res.meta.changes)
    fail("The room changed. Refreshing it now; please try again.", 409);
}
export async function handle(request, env) {
  try {
    const url = new URL(request.url),
      method = request.method;
    if (!["GET", "POST"].includes(method))
      return json({ error: "Method not allowed" }, 405);
    if (method === "POST") {
      const origin = request.headers.get("origin");
      if (origin && origin !== url.origin)
        fail("Please use the game on this website.", 403);
      if (!request.headers.get("content-type")?.includes("application/json"))
        fail("Expected JSON.", 415);
    }
    const t =
      request.headers.get("authorization")?.replace(/^Bearer /, "") || "";
    if (t.length > 256) fail("Invalid session.", 403);
    if (method === "GET" && !url.searchParams.has("code"))
      return json({
        packs: Object.entries(PACKS).map(([id, p]) => ({
          id,
          title: p.title,
          audience: p.audience,
          seconds: p.seconds,
          questions: p.questions.length,
          scored: p.questions.filter((q) => q.points).length,
        })),
        available: !!env.REVIEWS_DB,
        hostConfigured: !!(env.ARCADE_HOST_KEY || env.REVIEWS_ADMIN_TOKEN),
      });
    let body = {};
    if (method === "POST") {
      const raw = await request.text();
      if (raw.length > 4096) fail("Request too large.", 413);
      try {
        body = JSON.parse(raw);
      } catch {
        fail("Invalid JSON.");
      }
      if (!body || typeof body !== "object" || Array.isArray(body))
        fail("Invalid request.");
    }
    const db = await database(env);
    if (body.action === "create") {
      const key = env.ARCADE_HOST_KEY || env.REVIEWS_ADMIN_TOKEN;
      if (!key)
        fail("The organizer’s hosting key has not been configured.", 503);
      if (!t || (await hash(t)) !== (await hash(key)))
        fail("The hosting key is incorrect.", 403);
      const pack = PACKS[body.pack];
      if (!pack) fail("Choose a patient or staff game.");
      const seconds = Number(body.seconds);
      if (!Number.isInteger(seconds) || seconds < 20 || seconds > 120)
        fail("Choose 20–120 seconds per question.");
      const mode = body.mode === "team" ? "team" : "individual",
        now = Date.now();
      await db.batch([
        db
          .prepare(
            "DELETE FROM arcade_answers WHERE room IN (SELECT code FROM arcade_rooms WHERE expires<=?)",
          )
          .bind(now),
        db
          .prepare(
            "DELETE FROM arcade_players WHERE room IN (SELECT code FROM arcade_rooms WHERE expires<=?)",
          )
          .bind(now),
        db.prepare("DELETE FROM arcade_rooms WHERE expires<=?").bind(now),
      ]);
      const active = await db
        .prepare("SELECT COUNT(*) AS n FROM arcade_rooms")
        .first();
      if (active.n >= 100)
        fail("All live room slots are in use. Please try later.", 429);
      const h = token(),
        hh = await hash(h);
      let c;
      for (let i = 0; i < 5; i++) {
        c = code();
        const result = await db
          .prepare(
            "INSERT OR IGNORE INTO arcade_rooms(code,host_hash,pack,questions,title,seconds,mode,created,expires) VALUES(?,?,?,?,?,?,?,?,?)",
          )
          .bind(
            c,
            hh,
            body.pack,
            JSON.stringify(pack.questions),
            pack.title,
            seconds,
            mode,
            now,
            now + TTL,
          )
          .run();
        if (result.meta.changes)
          return json({ code: c, token: h, role: "host" }, 201);
      }
      fail("Could not create a room. Please try again.", 503);
    }
    const c = cleanCode(
      method === "GET" ? url.searchParams.get("code") : body.code,
    );
    if (c.length !== 6) fail("Enter the six-character room code.");
    let r = await room(db, c);
    if (body.action === "join") {
      if (!/^[a-f0-9-]{72}$/.test(t))
        fail("Please reload and try joining again.");
      const h = await hash(t),
        existing = await db
          .prepare(
            "SELECT id,removed FROM arcade_players WHERE room=? AND token_hash=?",
          )
          .bind(c, h)
          .first();
      if (existing) {
        if (existing.removed)
          fail("The host removed this player. Ask the host for help.", 403);
        return json({ code: c, token: t, role: "player" });
      }
      const name = String(body.name || "")
        .trim()
        .normalize("NFKC");
      if (!/^[\p{L}\p{N} .’'_-]{1,24}$/u.test(name))
        fail(
          "Use a nickname of 1–24 letters, numbers, spaces, or simple punctuation.",
        );
      const avatar = Number(body.avatar);
      if (!Number.isInteger(avatar) || avatar < 0 || avatar > 5)
        fail("Choose an avatar.");
      const result = await db
        .prepare(
          `INSERT OR IGNORE INTO arcade_players(room,id,token_hash,name,avatar) SELECT code,?,?,?,? FROM arcade_rooms WHERE code=? AND expires>? AND locked=0 AND phase!='finished' AND (SELECT COUNT(*) FROM arcade_players WHERE room=? AND removed=0)<?`,
        )
        .bind(
          crypto.randomUUID(),
          h,
          name,
          avatar,
          c,
          Date.now(),
          c,
          MAX_PLAYERS,
        )
        .run();
      if (!result.meta.changes)
        fail(
          "That nickname is taken, or the room is locked, full, or finished. Check with the host.",
          409,
        );
      return json({ code: c, token: t, role: "player" }, 201);
    }
    const who = await identity(db, r, t);
    if (method === "GET") return json(await snapshot(db, r, who));
    const phase = effective(r),
      now = Date.now();
    if (body.action === "answer") {
      if (who.role !== "player") fail("Join as a player to answer.", 403);
      if (!Number.isInteger(body.index) || body.index !== r.idx)
        fail("That question has ended.", 409);
      const q = r.qs[r.idx],
        choice = body.choice;
      if (
        !q ||
        !Number.isInteger(choice) ||
        choice < 0 ||
        choice >= q.options.length
      )
        fail("Choose an answer.");
      const result = await db
        .prepare(
          `INSERT OR IGNORE INTO arcade_answers(room,player,idx,choice,created) SELECT r.code,p.id,r.idx,?,? FROM arcade_rooms r JOIN arcade_players p ON p.room=r.code WHERE r.code=? AND p.id=? AND p.removed=0 AND r.idx=? AND r.phase='open' AND r.deadline>? AND r.expires>?`,
        )
        .bind(choice, now, c, who.player.id, r.idx, now, now)
        .run();
      if (!result.meta.changes) {
        const prior = await db
          .prepare(
            "SELECT choice FROM arcade_answers WHERE room=? AND player=? AND idx=?",
          )
          .bind(c, who.player.id, r.idx)
          .first();
        if (!prior) fail("Answers are closed or paused.", 409);
      }
    } else {
      if (who.role !== "host")
        fail("Only the host can control this room.", 403);
      if (body.revision !== r.revision)
        fail("The room changed. Refreshing it now; please try again.", 409);
      const action = body.action;
      let patch = {};
      if (action === "start" || action === "next") {
        if (
          (action === "start" && phase !== "lobby") ||
          (action === "next" && phase !== "revealed")
        )
          fail("Reveal this question before continuing.", 409);
        const idx = r.idx + 1;
        if (idx >= r.qs.length)
          fail("All questions are complete. Finish the game.");
        patch = {
          idx,
          phase: "open",
          deadline: now + r.seconds * 1000,
          remaining: 0,
        };
      } else if (action === "pause") {
        if (phase !== "open") fail("Only an open question can be paused.", 409);
        patch = {
          phase: "paused",
          remaining: Math.max(0, r.deadline - now),
          deadline: 0,
        };
      } else if (action === "resume") {
        if (phase !== "paused") fail("This question is not paused.", 409);
        patch = { phase: "open", deadline: now + r.remaining, remaining: 0 };
      } else if (action === "extend") {
        if (!["open", "paused"].includes(phase))
          fail("Extend time before answers close.", 409);
        patch =
          phase === "paused"
            ? { remaining: r.remaining + 20000 }
            : { deadline: r.deadline + 20000 };
      } else if (action === "huddle") {
        if (
          r.mode !== "team" ||
          r.pack !== "staff" ||
          !["open", "paused"].includes(phase)
        )
          fail("Huddles are available during staff team questions.", 409);
        const player = await db
          .prepare(
            "SELECT huddle FROM arcade_players WHERE room=? AND id=? AND removed=0",
          )
          .bind(c, body.player)
          .first();
        if (!player || player.huddle)
          fail("That team has already used its huddle.");
        // Both operations run in a transaction; revision gating protects repeated requests.
        const results = await db.batch([
          db
            .prepare(
              `UPDATE arcade_players SET huddle=1 WHERE room=? AND id=? AND huddle=0 AND EXISTS(SELECT 1 FROM arcade_rooms WHERE code=? AND revision=?)`,
            )
            .bind(c, body.player, c, r.revision),
          db
            .prepare(
              `UPDATE arcade_rooms SET ${phase === "paused" ? "remaining=remaining+20000" : "deadline=deadline+20000"},revision=revision+1 WHERE code=? AND revision=?`,
            )
            .bind(c, r.revision),
        ]);
        if (!results[1].meta.changes)
          fail("The room changed. Please try again.", 409);
        return json(await snapshot(db, await room(db, c), who));
      } else if (action === "close") {
        if (!["open", "paused", "closed"].includes(phase))
          fail("There is no open question.", 409);
        patch = { phase: "closed", deadline: 0, remaining: 0 };
      } else if (action === "reveal") {
        if (phase !== "closed") fail("Close answers before revealing.", 409);
        patch = { phase: "revealed", revealed: r.idx + 1 };
      } else if (action === "unscore") {
        if (r.idx < 0 || phase === "finished") fail("No active question.");
        patch = {
          unscored: JSON.stringify([...new Set([...r.excluded, r.idx])]),
        };
      } else if (action === "finish") {
        if (!["revealed", "lobby"].includes(phase))
          fail("Close and reveal the question before finishing.", 409);
        patch = { phase: "finished", locked: 1, deadline: 0, remaining: 0 };
      } else if (action === "lock") {
        patch = { locked: r.locked ? 0 : 1 };
      } else if (action === "remove") {
        await db
          .prepare(
            "UPDATE arcade_players SET removed=1 WHERE room=? AND id=? AND EXISTS(SELECT 1 FROM arcade_rooms WHERE code=? AND revision=?)",
          )
          .bind(c, body.player, c, r.revision)
          .run();
        patch = { locked: r.locked };
      } else fail("Unknown host action.");
      if (action === "reveal" || action === "unscore") {
        const q = r.qs[r.idx],
          delta = action === "reveal" ? q.points : -q.points;
        const eligible =
          q.kind === "quiz" &&
          !r.excluded.includes(r.idx) &&
          (action === "reveal" || r.idx < r.revealed);
        const fields = Object.keys(patch);
        const results = await db.batch([
          db
            .prepare(
              "UPDATE arcade_players SET score=score+? WHERE room=? AND id IN (SELECT player FROM arcade_answers WHERE room=? AND idx=? AND choice=?) AND EXISTS(SELECT 1 FROM arcade_rooms WHERE code=? AND revision=?)",
            )
            .bind(
              eligible ? delta : 0,
              c,
              c,
              r.idx,
              q.correct ?? -1,
              c,
              r.revision,
            ),
          db
            .prepare(
              `UPDATE arcade_rooms SET ${fields.map((k) => k + "=?").join(",")},revision=revision+1 WHERE code=? AND revision=? AND expires>?`,
            )
            .bind(...fields.map((k) => patch[k]), c, r.revision, Date.now()),
        ]);
        if (!results[1].meta.changes)
          fail("The room changed. Please try again.", 409);
      } else await update(db, r, patch);
    }
    r = await room(db, c);
    return json(await snapshot(db, r, who));
  } catch (error) {
    if (!error.status) console.error("Arcade request failed", error.message);
    return json(
      {
        error: error.status
          ? error.message
          : "The game service is temporarily unavailable. Please try again.",
      },
      error.status || 503,
    );
  }
}
