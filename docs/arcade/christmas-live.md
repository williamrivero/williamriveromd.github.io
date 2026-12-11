# Christmas Live! — implementation and event guide

Status: Dr. Rivero approved publication on December 12, 2026, after previewing the games. Host and player instructions were requested in the same publication turn.

## What is included

- `/christmas-live/` entry in the Renal Arcade catalog.
- Patient pack: 12 scored questions and 2 preference polls; default 45 seconds.
- Staff pack: 16 scored questions and 2 preference polls; default 40 seconds; final four challenges worth 2 points.
- QR and six-character room code; individual/pair or team play; six avatars; nicknames only.
- Host desk, separate read-only TV display, and phone answer screens.
- Pause/resume, add 20 seconds, close, reveal, next, lock joining, remove player, make question unscored, finish, CSV export.
- Staff team mode: one host-granted 20-second huddle per team.
- Shared ranks, no speed bonuses, no elimination, room-wide star total.
- Browser reconnect, server deadlines, persistent scores, duplicate answer and host-action protection.
- Dark, light, dim, and E-paper appearance; keyboard and one-hand controls.

Question review: `christmas-question-review.html` (printable) and `christmas-question-review.md`. Regenerate after any content edits with `node tools/arcade/christmas/build_review.mjs`.

## Event operation

1. Open `/christmas-live/` and choose **I’m hosting**. Choose a pack, play mode, and 20–120 seconds per question. Enter the organizer’s hosting key.
2. Open **TV display** in a second browser tab/window and put that window on the projector. Keep the host desk on the laptop.
3. Participants scan the QR code or enter the six-character code. One phone submits for each person, pair, or team. Care partners can tap on a patient’s behalf.
4. Explain that the first submitted answer is final, speed earns no extra points, polls are unscored, and tied scores share a rank.
5. Start. Pause or extend time before the question closes when needed. Once closed, reveal the answer and discuss its brief teaching point. Advance manually.
6. For a disputed question, use **Make this question unscored**; it removes those points for everyone, including after a reveal.
7. Finish after the last reveal, celebrate the full scoreboard, and download the CSV. Finishing early is available after a reveal; unanswered future questions contribute no points.

Phones need internet access; they do not need to use the same Wi-Fi. This is an online event system. The host should pause for care activities. Sound is omitted in this first version so the host can choose appropriate room music independently.

## Backend and deployment

Cloudflare Pages Function: `functions/api/arcade.js`. Server-only question packs and room engine: `functions-lib/arcade/`. These folders are excluded from static publication by the existing `tools/deploy/cf_build.py`. Correct answers and explanations are sent only after a reveal. The review documents under `docs/` are also excluded from the public site.

Uses the existing `REVIEWS_DB` D1 binding. New tables `arcade_rooms`, `arcade_players`, and `arcade_answers`, plus the current-question index, are created on first use; existing review/certificate tables are untouched. No new database provisioning is needed when that binding is present.

Optional dedicated secret: `ARCADE_HOST_KEY`. If absent, the existing `REVIEWS_ADMIN_TOKEN` can create rooms. Prefer a dedicated strong hosting key when giving organizers access; it grants only creation through this endpoint. The hosting key is never stored in the browser. Each created room receives a random room-specific host credential. Player and host credentials are hashed in D1. Browser room credentials are saved locally so a reload can reconnect; returning to the same browser and room URL restores the role. The TV link carries no host credential.

Rooms accept up to 150 active participants/teams, expire after 12 hours, and stop accepting all requests after expiry. Expired rows are deleted when another room is created, so expiry is not a promise of immediate physical deletion. No diagnosis, full name, email, or patient identifier is requested. The nickname scoreboard is visible to people with the room code. Up to 100 active rooms are allowed.

Live updates poll every 2.5 seconds, backing off on connection failures and in hidden tabs. Completed games stop polling. No WebSocket infrastructure is needed. D1 queries use the primary database for fresh state; scores are stored at reveal in a transaction with a room revision check. Each room retains its own question snapshot so a future content deployment does not alter an active game. Client clocks do not decide whether an answer is on time.

The production backend remains unverified until publication. Check `/api/arcade` for `available` and `hostConfigured`, then run one small real-phone event on the deployed site. Do not run the automated mutation suite against production. Local multi-browser tests are not physical-phone testing or a full 150-person load test.

## Local checks

Dependencies can live outside the repository. Install `wrangler` and `playwright` in a separate tooling folder. For local development, use a small staging directory with `christmas-live/`, the logo, QR library, the API Function, and `functions-lib/arcade/`; run Wrangler from that directory so the whole large site is not watched.

```
wrangler pages dev . --d1 REVIEWS_DB=local --binding ARCADE_HOST_KEY=christmas-local-review --port 8788 --ip 127.0.0.1
node tools/arcade/test_christmas.cjs
```

The key above is for local test data only. Do not configure it in production.

Integration suite covers complete patient and staff games with 12 concurrent players, duplicate submissions and simultaneous reveals, host authorization, cross-origin rejection, invalid nicknames, pause/resume, time extension, huddle use, lock/reconnect, stale controls, late answers, score removal, polls, ties, removal, and finishing. It enforces localhost-only execution.

Browser event checks: `tools/arcade/test_christmas_browser.cjs` with local Wrangler running, `NODE_PATH` set, and optionally `ARCADE_BROWSER`. Checks separate host/player/display browser contexts, keyboard controls, pause, answer confirmation, reload reconnect, score reveal, 320/390/768/1440 widths, appearance modes, and reduced motion. Screenshots default to the system temporary directory. iPad-sized joining and reconnection also passed through the Mac’s local Wi-Fi HTTP address; physical iPad testing remains with the user.

Landing checks: `tools/arcade/test_landing.cjs`. Mobile checks: `tools/arcade/test_mobile.cjs`. Set `ARCADE_URL` / `ARCADE_BASE`, `NODE_PATH`, and optionally `ARCADE_BROWSER` for the landing browser executable. Mobile supports `ARCADE_PATHS` for a targeted run.

## Publication

Follow the repository's direct-to-main workflow after Dr. Rivero signs off on the question review. Confirm the production deployment and public page before calling it live. Publication approval recorded December 12, 2026.
