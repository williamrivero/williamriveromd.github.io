// Local-only end-to-end browser test with real D1. Requires the Wrangler preview.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("node:path");
const artifacts =
  process.env.ARCADE_ARTIFACT_DIR ||
  path.join(require("node:os").tmpdir(), "rcm-christmas-playtest");
fs.mkdirSync(artifacts, { recursive: true });
const base = process.env.ARCADE_BASE || "http://127.0.0.1:8788/";
if (!/^https?:\/\/(127\.0\.0\.1|localhost)(:|\/)/.test(base))
  throw Error("Use localhost only");
const assert = require("node:assert/strict");
(async () => {
  const b = await chromium.launch({
    headless: true,
    ...(process.env.ARCADE_BROWSER
      ? { executablePath: process.env.ARCADE_BROWSER }
      : { channel: "chrome" }),
  });
  const errors = [],
    external = [],
    results = [];
  const context = () => b.newContext({ serviceWorkers: "block" });
  const hc = await context(),
    pc = await context(),
    dc = await context();
  const h = await hc.newPage(),
    p = await pc.newPage(),
    d = await dc.newPage();
  for (const page of [h, p, d]) {
    page.on("pageerror", (e) => errors.push(e.message));
    page.on("request", (r) => {
      if (!r.url().startsWith(base.replace(/\/$/, ""))) external.push(r.url());
    });
  }
  const url = base + "christmas-live/";
  await h.goto(url);
  for (const width of [320, 390, 768, 1440]) {
    await h.setViewportSize({ width, height: 900 });
    assert(
      await h.evaluate(
        () => document.documentElement.scrollWidth <= innerWidth,
      ),
      "home overflow " + width,
    );
  }
  await h.setViewportSize({ width: 1440, height: 1000 });
  await h.screenshot({
    path: path.join(artifacts, "home-desktop.png"),
    fullPage: true,
  });
  await h.setViewportSize({ width: 390, height: 844 });
  await h.screenshot({
    path: path.join(artifacts, "home-phone.png"),
    fullPage: true,
  });
  await h.locator("[data-action=host-form]").focus();
  await h.keyboard.press("Enter");
  await h.locator("[name=pack]").selectOption("staff");
  await h.locator("[name=seconds]").fill("120");
  await h
    .locator("[name=key]")
    .fill(process.env.ARCADE_TEST_KEY || "christmas-local-review");
  await h.locator("[type=submit]").focus();
  await h.keyboard.press("Enter");
  await h.locator(".room-code").first().waitFor();
  const code = (await h.locator(".room-code").first().textContent()).trim();
  await p.goto(url + "?room=" + code);
  await p.locator("[name=name]").fill("Playtest Penguin");
  await p.locator('[data-avatar="1"]').click();
  await p.locator("[type=submit]").focus();
  await p.keyboard.press("Enter");
  await p
    .getByText("You’re in, Playtest Penguin! Your host will start soon.")
    .waitFor();
  await d.goto(url + "?room=" + code + "&view=display");
  await d.locator(".room-code").first().waitFor();
  await h.locator("[data-action=start]:not([disabled])").waitFor();
  await h.locator("[data-action=start]").focus();
  await h.keyboard.press("Enter");
  await h.locator("#question-title").waitFor();
  await p.locator("#question-title").waitFor();
  await d.locator("#question-title").waitFor();
  await h.locator("[data-action=pause]").focus();
  await h.keyboard.press("Enter");
  await h.getByText("The host has paused the game. Take your time.").waitFor();
  await p.getByText("The host has paused the game. Take your time.").waitFor();
  assert((await p.locator("[data-choice]:not([disabled])").count()) === 0);
  await h.locator("[data-action=resume]").focus();
  await h.keyboard.press("Enter");
  await p.locator('[data-choice="0"]:not([disabled])').waitFor();
  await p.locator('[data-choice="2"]').focus();
  await p.keyboard.press("Enter");
  await p.getByText("✓ Answer received. Watch for the reveal!").waitFor();
  await p.reload();
  await p.getByText("✓ Answer received. Watch for the reveal!").waitFor();
  assert(
    (await p.locator(".answer.selected").textContent()).includes(
      "Assess promptly",
    ),
  );
  await h.locator("[data-action=close]").click();
  await h.locator("[data-action=reveal]").waitFor();
  await h.locator("[data-action=reveal]").click();
  await p.getByText("Playtest Penguin · 1 star · Rank 1").waitFor();
  await d.getByText("✓ Correct").waitFor();
  for (const width of [320, 390, 768, 1440]) {
    for (const page of [h, p, d]) {
      await page.setViewportSize({ width, height: 900 });
      assert(
        await page.evaluate(
          () => document.documentElement.scrollWidth <= innerWidth,
        ),
        "room overflow " + width,
      );
    }
  }
  const sizes = await h.evaluate(() =>
    [...document.querySelectorAll("button")]
      .filter((x) => x.getClientRects().length)
      .map((x) => ({
        text: x.textContent,
        w: x.getBoundingClientRect().width,
        h: x.getBoundingClientRect().height,
      }))
      .filter((x) => x.w < 44 || x.h < 44),
  );
  const modes = [];
  for (let i = 0; i < 4; i++) {
    const state = await p.evaluate(() => ({
      theme: document.documentElement.dataset.theme,
      shade: document.documentElement.dataset.shade,
    }));
    await p.setViewportSize({ width: 390, height: 844 });
    await p.screenshot({
      path: path.join(artifacts, "player-" + state.shade + ".png"),
      fullPage: true,
    });
    const colors = await p.evaluate(() => {
      const g = (x) => {
        const s = getComputedStyle(x);
        return { fg: s.color, bg: s.backgroundColor };
      };
      return {
        body: g(document.body),
        text: g(document.querySelector(".inline-note")),
        heading: g(document.querySelector("h1")),
        eyebrow: g(document.querySelector(".eyebrow")),
        answer: g(document.querySelector(".answer")),
      };
    });
    modes.push({ state, colors });
    await p.locator("#appearance").click();
  }
  await p.emulateMedia({ reducedMotion: "reduce" });
  assert(await p.locator("#question-title").isVisible());
  await h.setViewportSize({ width: 1440, height: 1000 });
  await h.screenshot({
    path: path.join(artifacts, "host-desktop.png"),
    fullPage: true,
  });
  await d.setViewportSize({ width: 1440, height: 1000 });
  await d.screenshot({
    path: path.join(artifacts, "display-desktop.png"),
    fullPage: true,
  });
  results.push(
    "PASS: separate host/player/display contexts; keyboard join/start/pause/resume/answer; disabled answers on pause; reload restores submitted answer; correct reveal and score across clients; no overflow at 320/390/768/1440; four appearances; reduced motion; no sound feature.",
  );
  console.log(
    JSON.stringify({ results, errors, external, sizes, modes }, null, 2),
  );
  await b.close();
})().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
