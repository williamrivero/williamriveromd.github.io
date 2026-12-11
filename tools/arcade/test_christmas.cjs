// Integration test against a LOCAL Wrangler preview with D1. Never point this at production.
// ARCADE_API=http://127.0.0.1:8788/api/arcade ARCADE_TEST_KEY=christmas-local-review node tools/arcade/test_christmas.cjs
const assert = require("node:assert/strict");
const URL = process.env.ARCADE_API || "http://127.0.0.1:8788/api/arcade";
if (!/^https?:\/\/(127\.0\.0\.1|localhost)(:|\/)/.test(URL))
  throw Error("Tests must use a local server");
const key = process.env.ARCADE_TEST_KEY || "christmas-local-review";
async function request(body, token, expected = 200, extra = {}) {
  const r = await fetch(
    URL + (typeof body === "string" ? "?code=" + body : ""),
    {
      method: typeof body === "string" ? "GET" : "POST",
      headers: {
        "Content-Type": "application/json",
        ...(token ? { Authorization: "Bearer " + token } : {}),
        ...extra,
      },
      ...(typeof body === "string" ? {} : { body: JSON.stringify(body) }),
    },
  );
  const d = await r.json();
  assert.equal(r.status, expected, JSON.stringify(d));
  return d;
}
(async () => {
  const { PACKS } = await import("../../functions-lib/arcade/questions.js");
  await request(
    { action: "create", pack: "patient", seconds: 20 },
    "bad-key",
    403,
  );
  await request({ action: "create", pack: "patient", seconds: 20 }, key, 403, {
    Origin: "https://foreign.example",
  });
  for (const pack of ["patient", "staff"]) {
    const host = await request(
        { action: "create", pack, seconds: 20, mode: "team" },
        key,
        201,
      ),
      code = host.code;
    const ht = host.token;
    let s = await request(code, ht);
    const control = async (action, extra = {}) => {
      s = await request({ action, code, revision: s.revision, ...extra }, ht);
      return s;
    };
    const players = await Promise.all(
      Array.from({ length: 12 }, async (_, i) => {
        const token = crypto.randomUUID() + crypto.randomUUID();
        return request(
          { action: "join", code, name: "Player " + i, avatar: i % 6 },
          token,
          201,
        );
      }),
    );
    const p = players[0];
    await request(
      { action: "join", code, name: "Player 0", avatar: 0 },
      crypto.randomUUID() + crypto.randomUUID(),
      409,
    );
    await request(
      { action: "join", code, name: "<script>", avatar: 0 },
      crypto.randomUUID() + crypto.randomUUID(),
      400,
    );
    await request(
      { action: "join", code, name: "Different name", avatar: 0 },
      p.token,
      200,
    );
    s = await request(code, ht);
    assert.equal(s.players, 12);
    await request(
      { action: "start", code, revision: s.revision },
      p.token,
      403,
    );
    await control("lock");
    await request(
      { action: "join", code, name: "Late guest", avatar: 1 },
      crypto.randomUUID() + crypto.randomUUID(),
      409,
    );
    await request(
      { action: "join", code, name: "Reconnect", avatar: 0 },
      p.token,
      200,
    );
    await control("lock");
    await control("start");
    const stale = s.revision;
    await control("pause");
    await request(
      { action: "answer", code, index: 0, choice: 0 },
      p.token,
      409,
    );
    await control("extend");
    assert(s.remaining > 20000);
    await control("resume");
    await request({ action: "pause", code, revision: stale }, ht, 409);
    if (pack === "staff") {
      const id = s.board[0].id;
      await control("huddle", { player: id });
      await request(
        { action: "huddle", code, revision: s.revision, player: id },
        ht,
        400,
      );
    }
    let expected = 0;
    for (let i = 0; i < PACKS[pack].questions.length; i++) {
      const q = PACKS[pack].questions[i];
      const publicState = await request(code);
      assert.equal(publicState.role, "display");
      assert(!("correct" in publicState.question));
      assert(!("explanation" in publicState.question));
      assert(!JSON.stringify(publicState).includes(ht));
      assert(!("id" in publicState.board[0]));
      const choice = q.correct ?? 0;
      await Promise.all(
        players.map((pl) =>
          request({ action: "answer", code, index: i, choice }, pl.token),
        ),
      );
      const retries = await Promise.all(
        [0, 1, 2].map(() =>
          request(
            {
              action: "answer",
              code,
              index: i,
              choice: (choice + 1) % q.options.length,
            },
            p.token,
          ),
        ),
      );
      assert.equal(retries[0].me.answer, choice);
      assert.equal(retries[0].answered, 12);
      assert.equal(retries[0].me.score, expected);
      await request(
        { action: "answer", code, index: i + 1, choice: 0 },
        p.token,
        409,
      );
      s = await request(code, ht);
      await control("close");
      if (i === 0) {
        const late = await request(
          { action: "join", code, name: "Late no-answer guest", avatar: 2 },
          crypto.randomUUID() + crypto.randomUUID(),
          201,
        );
        await request(
          { action: "answer", code, index: i, choice },
          late.token,
          409,
        );
        s = await request(code, ht);
        await control("remove", {
          player: s.board.find((x) => x.name === "Late no-answer guest").id,
        });
        await request(code, late.token, 403);
      }
      const sameRevision = s.revision;
      const both = await Promise.all(
        [1, 2].map(async () => {
          const r = await fetch(URL, {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
              Authorization: "Bearer " + ht,
            },
            body: JSON.stringify({
              action: "reveal",
              code,
              revision: sameRevision,
            }),
          });
          return r.status;
        }),
      );
      assert.deepEqual(both.sort(), [200, 409]);
      s = await request(code, ht);
      expected += q.points;
      assert.equal(s.board[0].score, expected);
      assert.equal(s.board[0].rank, 1);
      assert.equal(s.board[11].rank, 1);
      assert.equal(s.question.distribution[choice], 12);
      if (i === 0) {
        await control("unscore");
        expected -= q.points;
        assert.equal(s.board[0].score, expected);
        await control("unscore");
        assert.equal(s.board[0].score, expected);
      }
      if (i < PACKS[pack].questions.length - 1) await control("next");
    }
    await control("finish");
    assert.equal(s.phase, "finished");
    assert(s.locked);
    assert.equal(s.board[0].score, expected);
    await request({ action: "next", code, revision: s.revision }, ht, 409);
    console.log(
      "PASS " +
        pack +
        ": full pack, 12 concurrent players, duplicate answers/reveals, pause/resume/extend, lock/reconnect, authorization, score reversal, polls, ties, removal, finish.",
    );
  }
  const h = await request(
    { action: "create", pack: "patient", seconds: 20 },
    key,
    201,
  );
  let s = await request(h.code, h.token);
  s = await request(
    { action: "start", code: h.code, revision: s.revision },
    h.token,
  );
  const p = await request(
    { action: "join", code: h.code, name: "Deadline guest", avatar: 0 },
    crypto.randomUUID() + crypto.randomUUID(),
    201,
  );
  await new Promise((r) => setTimeout(r, 20500));
  await request(
    { action: "answer", code: h.code, index: 0, choice: 1 },
    p.token,
    409,
  );
  s = await request(h.code, p.token);
  assert.equal(s.phase, "closed");
  console.log("PASS server deadline closes answers without a connected host.");
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
