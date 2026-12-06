# Palengke Plate Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add Palengke Plate, an untimed market-and-plate renal nutrition puzzle, to the Renal Arcade at `/palengke-plate/`.

**Architecture:** A dependency-free static game in its own folder, like `dry-weight-detective/`. Pure meter math lives in `model.js` (loadable in Node for tests and in the browser as `window.PP`); data lives in `foods.js` and `profiles.js`; `app.js` only renders and handles input. Arcade integration reuses the existing card markup and `tools/arcade/` build scripts.

**Tech Stack:** HTML, CSS, vanilla JavaScript; Node `assert` for unit tests; Playwright (Chromium) for the browser check; Python scripts already in `tools/arcade/`.

**Spec:** `docs/superpowers/specs/2026-12-06-palengke-plate-design.md`

## Global Constraints

- Branch `feature/palengke-plate`. Nothing merges to `main` until Dr. Rivero signs off `foods.js`, `profiles.js` and the model factors.
- No dependencies, no build step for the game, no network calls, no personal data. Progress in `localStorage` key `pp-progress-v1` only, wrapped in try/catch.
- American English. Filipino food names with English descriptions. Care Loop mark only (`brand/care-loop-v2/`, rules in `brand/README.md`).
- Themes Auto, Light, Dim, Dark, E-paper; `prefers-reduced-motion`; keyboard playable; no horizontal overflow at 320 px.
- Player-facing numbers are rounded and labeled approximate; preparation effects are worded "lowers," never an amount.
- Every patient is labeled fictional. Footer has "Learning notes & sources." No sign-off badge anywhere.
- Playwright: Chromium only, browser closed in `finally`, 120-second internal limit, no leftover browser or server processes.
- Helper agents and Codex jobs use economical models.

## Review Focus

1. Serve with an empty plate or a missing main meal: Serve stays disabled and says which meal is empty.
2. The same food added many times: each tap adds one serving, meters keep summing, a count badge shows, nothing breaks past red.
3. `localStorage` blocked or holding corrupt JSON: game starts fresh with no error.
4. A preparation toggled on, then the food removed and re-added: the food returns unprepared.
5. Longest food name at 320 px in E-paper theme: wraps, no overflow, meters stay visible.

---

### Task 1: Meter model

**Files:**
- Create: `palengke-plate/assets/model.js`
- Test: `tests/palengke_model.test.cjs`

**Interfaces:**
- Produces (exported via `module.exports` and `window.PP`):
  - `PHOS_WEIGHT = {additive: 0.9, animal: 0.5, plant: 0.3}`
  - `PREP = {leach: {k: 0.7}, rinse: {na: 0.7}, noSauce: {dropSauce: true}, halfSabaw: {fluid: 0.5, na: 0.5}}`
  - `effective(food, prepIds: string[]) -> {k, phosListed, phosAbsorbed, na, fluid, protein}`; ignores prep ids not in `food.preps`.
  - `totals(plate: {meal: 'breakfast'|'lunch'|'dinner'|'merienda', foodId: string, preps: string[]}[], foodsById) -> {k, phos, na, fluid, protein}` where `phos` is absorbed.
  - `zones(totals, targets) -> {k, phos, na, fluid, protein}` each `'green'|'amber'|'red'`; caps: green ≤ 100%, amber ≤ 115%, red above; protein green 90–120% of target, amber below 90%, red above 120%; a target of `null` (no cap) is always green.
  - `canServe(plate) -> {ok: boolean, missing: string[]}`; breakfast, lunch and dinner each need one item.
  - `stars(plate, foodsById, targets) -> 0|1|2|3` per the spec's star rules; stalls counted from `food.stall`.

- [ ] **Step 1: Write failing tests** in `tests/palengke_model.test.cjs` with a three-food fixture: absorbed phosphorus of a 100 mg additive food is 90; `leach` on a 400 mg potassium food with `preps:['leach']` gives 280 and is ignored on a food without it; `noSauce` removes `food.sauceNa`; zones at 100%, 115% and 116% return green, amber, red; protein at 89%, 90%, 120%, 121% returns amber, green, green, red; `null` target is green; `canServe` on a plate with no dinner returns `{ok:false, missing:['dinner']}`; stars return 0 with a red meter, 1 with no red but protein amber, 2 with protein green and one amber cap, 3 with all green and three stalls; ten copies of one food sum linearly.
- [ ] **Step 2: Run** `node tests/palengke_model.test.cjs`. Expected: fails, module not found.
- [ ] **Step 3: Implement** `model.js` as a UMD-style file with no DOM access.
- [ ] **Step 4: Run** the test. Expected: all assertions pass, exit 0.
- [ ] **Step 5: Commit** `feat(arcade): Palengke Plate meter model`.

### Task 2: Draft food and patient data

**Files:**
- Create: `palengke-plate/assets/foods.js`, `palengke-plate/assets/profiles.js`
- Create: `docs/arcade/palengke-plate-signoff.md` (review table for Dr. Rivero)
- Test: `tests/palengke_data.test.cjs`

**Interfaces:**
- Consumes: Task 1 `effective`, `totals`, `zones`, `stars`.
- Produces: `FOODS: {id, name, english, stall: 'gulayan'|'prutasan'|'isdaan'|'sarisari'|'karinderya', portion, k, phos, phosClass, na, sauceNa?, fluid, protein, preps: string[], label?: string[], flags?: ('raw'|'tacrolimus')[], source: 'PhilFCT'|'USDA', note}`; `PROFILES: {id, name, age, summary, labs: [label, value][], targets: {k, phos, na, fluid, protein}, rules?: ('noRaw'|'noTacrolimusFruit')[], lesson, contrast}` in the spec's six-patient order with ids `ckd3a, ckd4k, ckd5p, hd, pd, ktx`.

- [ ] **Step 1: Write failing tests**: about 45 foods (40–50), every stall has at least six, every field present and numeric values non-negative, every `source` set; at least five sari-sari items carry a `label` containing a "phos" ingredient; six profiles in order; `ckd3a.targets.k === null`; `pd.targets.protein` is the highest; a brute-force search (random plates, fixed seed, 20,000 tries per patient) finds at least one three-star plate and, for each capped meter, one plate in red; `ktx` plates containing a `raw` or `tacrolimus` food cannot score above zero stars.
- [ ] **Step 2: Run** `node tests/palengke_data.test.cjs`. Expected: fails.
- [ ] **Step 3: Write the data.** Values from the Philippine Food Composition Tables (DOST-FNRI) first, USDA FoodData Central for gaps, rounded to the nearest 5 mg or 0.5 g. Targets drafted from KDOQI 2020 nutrition and KDIGO 2024 CKD guidance, with a `source` comment on each line. Record every lookup; do not estimate a value that neither source gives, drop the food instead.
- [ ] **Step 4: Run** both test files. Expected: pass.
- [ ] **Step 5: Write** `palengke-plate-signoff.md`: one table of all foods and values with sources, one of the six targets with the guideline line behind each, one of the model factors. This is what Dr. Rivero reviews.
- [ ] **Step 6: Commit** `feat(arcade): Palengke Plate draft data for clinical review`.

### Task 3: Game interface

**Files:**
- Create: `palengke-plate/index.html`, `palengke-plate/assets/app.js`, `palengke-plate/assets/style.css`, `palengke-plate/assets/rcm-logo.svg` (copy of the Care Loop mark used by `dry-weight-detective/assets/rcm-logo.svg` if that file is already the v2 mark, otherwise from `brand/care-loop-v2/`)
- Test: `tools/arcade/test_palengke.cjs`

**Interfaces:**
- Consumes: `window.PP`, `FOODS`, `PROFILES`.
- Produces: screens `#patients` (six cards with stars earned), `#brief`, `#market` (five stall tabs, plate tray with four meal slots, five meters, kusina and label controls on the food card), `#result`. Each food renders through `foodArt(food) -> HTMLElement`, which uses `images/arcade/palengke/<id>.webp` when present and an inline SVG token otherwise. Stable hooks for tests: `data-food`, `data-meal`, `data-meter`, `data-prep`, `#serve`.

- [ ] **Step 1: Write the failing Playwright test**: at 320, 390, 768 and 1440 px, play patient 1 to a served plate by tap and again by keyboard only; assert no horizontal overflow, Serve disabled with a named missing meal until three main meals are filled, meters change on add and on `leach`, the label flip reveals the additive line, result screen shows stars and the lesson, reload keeps the stars, each of the five themes renders the meters with non-zero contrast between zones, reduced motion disables transitions, the `<noscript>` block links to the arcade, and the five Review Focus behaviors above. Follow the Playwright constraints in Global Constraints.
- [ ] **Step 2: Run** `python3 -m http.server 8765` in the repo root and `ARCADE_URL=http://localhost:8765/palengke-plate/ node tools/arcade/test_palengke.cjs`. Expected: fails, page not found. Stop the server.
- [ ] **Step 3: Build** the page following the shell of `dry-weight-detective/index.html` (skip link, top bar back to the arcade, footer, `<dialog>` for learning notes and sources) and the site's theme tokens. Zone state is carried by text and pattern as well as color.
- [ ] **Step 4: Run** the test again. Expected: pass at all four widths; confirm no `chrome-headless-shell` or server process remains.
- [ ] **Step 5: Commit** `feat(arcade): Palengke Plate game interface`.

### Task 4: Arcade integration

**Files:**
- Modify: `renal-arcade.html` (new `.game-card` with `data-game-id="palengke-plate"`, copied from the Lumen card's structure), `tools/arcade/build_landing.py` (`'palengke-plate'` appended to the `quiet` group), `tools/arcade/build_artwork.py` (new scene), the What's new page source
- Create: `images/arcade/palengke-plate.svg` (generated)

- [ ] **Step 1: Add** the card. Eyebrow "MARKET PUZZLE + KIDNEY NUTRITION"; blurb "One market. Six plates. Build a day of Filipino meals and see how each choice moves potassium, phosphorus, sodium, and fluid."; meta "For a thoughtful break · Six untimed patients".
- [ ] **Step 2: Run** the four commands in `tools/arcade/LANDING.md`. Expected: the build assertion passes and the library count reads 11.
- [ ] **Step 3: Run** `node tools/arcade/test_landing.cjs`. Expected: pass.
- [ ] **Step 4: Add** a What's new entry dated for the go-live day, left as a draft line until sign-off.
- [ ] **Step 5: Commit** `feat(arcade): list Palengke Plate in the Renal Arcade`.

### Task 5: Food tile images (Codex on the Mac)

**Files:**
- Create: `docs/arcade/palengke-plate-image-pack.md`, then `images/arcade/palengke/<id>.png` and `<id>.webp` for each food

- [ ] **Step 1: Write** the prompt pack: one prompt per food id from `foods.js`, in the renalcarematters.com illustrated house style, square, plain background, no text in the image, credit renalcarematters.com.
- [ ] **Step 2: Hand off** to Codex on Dr. Rivero's Mac and monitor to completion; each image gets a WebP companion.
- [ ] **Step 3: Verify** every food id has a WebP under 40 KB and the game shows it in place of the SVG token; rerun `tools/arcade/test_palengke.cjs`.
- [ ] **Step 4: Commit** `feat(arcade): Palengke Plate food tiles`.

### Task 6: Preview and sign-off

- [ ] **Step 1: Push** `feature/palengke-plate` and get the Cloudflare Pages preview link.
- [ ] **Step 2: Send** Dr. Rivero the preview link and `palengke-plate-signoff.md`.
- [ ] **Step 3: Apply** his corrections to `foods.js`, `profiles.js` or the factors; rerun all three test files.
- [ ] **Step 4: Merge** to `main` only on his explicit approval; then report what went live and where to check it.
