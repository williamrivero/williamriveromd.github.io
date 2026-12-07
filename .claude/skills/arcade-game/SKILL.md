---
name: arcade-game
description: Playbook for Renal Arcade work (renal-arcade.html, the game folders and tools/arcade). Use when adding, editing, re-skinning or testing a game, rebuilding the Arcade landing, artwork, share image or music, or before pushing Arcade changes.
---

# Renal Arcade playbook

The Arcade is the games section of renalcarematters.com. Site-wide rules in CLAUDE.md and AGENTS.md
still apply here: American English, the Care Loop logo, WCAG AA in Light/Dim/Dark/E-paper, and the
fact that a push to `main` goes live in under a minute.

## Map

| Piece | Where |
|---|---|
| Landing + catalog | `renal-arcade.html`. The `.game-card` elements (`data-game-id`) are the catalog source of truth. |
| On-site games | `stone-run/`, `nephron-runner/`, `nephron-crossing/`, `palengke-plate/`, `kasama/`, `dry-weight-detective/`, `acid-base-escape/` |
| External games | Star Harbor, Nephron Knockdown, Lumen, Renal Word Search, Renal Lexicon (cards link off-site; no code here) |
| Build scripts | `tools/arcade/build_artwork.py`, `build_landing.py`, `build_landing_og.cjs`, `render_music.py`, `kasama_scenes.py` |
| Tests | `tools/arcade/test_*.cjs` (see below). Notes on the landing: `tools/arcade/LANDING.md` |

## Tests, by game

| Edited | Test | Kind |
|---|---|---|
| `nephron-crossing/` | `node tools/arcade/test_crossing.cjs` | Node only |
| `dry-weight-detective/` | `node tools/arcade/test_detective_audio.cjs` | Node only |
| `nephron-runner/` | `node tools/arcade/test_runner_audio.cjs` | Node only |
| `kasama/` | `node tools/arcade/test_kasama.cjs` | Playwright, own server |
| `palengke-plate/` | `ARCADE_URL=http://localhost:8765/palengke-plate/ node tools/arcade/test_palengke.cjs` | Playwright, needs `python3 -m http.server 8765` |
| landing / `images/arcade/` | `ARCADE_URL=http://127.0.0.1:8765/renal-arcade.html node tools/arcade/test_landing.cjs` | Playwright, needs the server |
| any game or the landing (phone feel) | `ARCADE_BASE=http://127.0.0.1:8765/ node tools/arcade/test_mobile.cjs` | Playwright, needs the server |

Playwright tests need `NODE_PATH` pointing at a Playwright install (the tests use
`/opt/npm-tools/node_modules`). The `arcade_autotest.py` hook runs the matching test after every
edit in a game folder. A game with no test (Stone Run, Acid-Base Escape) gets a manual check with
the `arcade-playtester` agent or the Playwright MCP server.

## Add a new on-site game

1. Create `<slug>/index.html` plus its assets. Self-contained: no external requests, no trackers,
   assets referenced with a `?v=<label>` cache tag that you bump on every change.
2. Add the `.game-card` to `renal-arcade.html` with a stable `data-game-id` (deep links use it).
3. Add the id to exactly one category in `GROUPS` in `tools/arcade/build_landing.py`
   (`action`, `quiet`, `words`, `mysteries`). The build asserts each game is in exactly one.
4. Add its scene to `tools/arcade/build_artwork.py` if it needs new tile art.
5. Rebuild the landing in this order, from the repo root:
   ```
   python3 tools/arcade/build_artwork.py
   python3 tools/arcade/build_landing.py
   node tools/arcade/build_landing_og.cjs
   python3 tools/arcade/build_landing.py   # second pass refreshes the share image hash
   ```
6. Music, if any: add a profile to `PROFILES` in `tools/arcade/render_music.py` (original,
   procedural only; no recordings or samples).
7. Write a test (copy the closest `test_*.cjs`) and add the folder to `TESTS` in
   `.claude/hooks/arcade_autotest.py`.
8. Run the `arcade-clinical-reviewer` agent on any teaching content, then the
   `arcade-playtester` agent.

## Edit an existing game

- Bump the `?v=` tag on any changed script or stylesheet in that game's `index.html`.
- Keep saved progress keys (localStorage) compatible; never wipe a player's progress.
- Kasama scene art: `python3 tools/arcade/kasama_scenes.py --src <folder>` (rewrites `kasama/assets/scenes.js`).

## Must hold for every game

- Reduced motion and E-paper: no essential motion; animations end visible.
- Keyboard playable; touch targets at least 44 px; no overflow at 320, 390, 768 and 1440 px.
- Sound is opt-in, pauses with the game and in hidden tabs.
- Mobile native (Dec 2026, mobile-native skill): every `:hover` rule inside
  `@media (hover:hover) and (pointer:fine)` (touch gets `:active` press feedback instead); viewport meta
  `width=device-width,initial-scale=1,viewport-fit=cover`, never `user-scalable=no` or `maximum-scale`;
  `theme-color` equal to the color at the very top of the page; form fields at least 16 px on touch screens;
  and the game stylesheet ends with the "Mobile native" block (copy it from any game): transparent tap
  highlight, `overscroll-behavior-y:none` so a pull-down never reloads a game, safe-area padding on `body`
  and on fixed bars, `touch-action:manipulation` and `user-select:none` on controls, `touch-action:none`
  only on surfaces that own every gesture (canvas, joystick). App-shell heights use `dvh`/`svh`, not `vh`.
  The landing keeps the site viewport (no `viewport-fit=cover`) and pull-to-refresh, because it is a
  document inside the shared site chrome. `test_mobile.cjs` checks all of this; confirm on a real phone.
- Teaching content is fictional, labeled as education, and consistent with the site's guides
  (KDIGO 2026 wording). No individual doses, fluid allowances or lab targets presented as advice.
- Clinical content needs Dr. Rivero's sign-off before it goes live.

## Before pushing

Run every test for the games you touched, plus the landing test if `renal-arcade.html` changed, plus
`test_mobile.cjs` for any CSS or `<head>` change.
Report results plainly, including skipped browser tests.
