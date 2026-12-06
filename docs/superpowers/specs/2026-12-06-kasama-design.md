# Kasama — design

Date: December 6, 2026 · Status: story text and learning notes signed off by Dr. Rivero and published December 6, 2026 · Home: Renal Arcade (`/kasama/`)

## Intent

Every arcade game so far teaches facts. None teaches what a dialysis day feels like, which is the thing families, new staff and newly diagnosed patients understand least. Kasama ("companion") is a short interactive story in which ordinary tasks stop working the way the player expects, so the player feels thirst on a fluid limit, brain fog, post-dialysis fatigue and cramps instead of reading about them, and then replays the same day as the daughter who cares for the patient. The method is borrowed from the narrative game *and Roger* (TearyHand Studio / Kodansha), which Dr. Rivero named as the model on December 6, 2026. The story, characters, art, wording and task designs are original.

Who it is for: care partners and families first; Renal Care Academy learners (nurses, technicians, physicians-on-duty) second; patients who want their family to understand third.

## Goals

- **The feeling to aim for (Dr. Rivero, December 6, 2026):** a player should come away saying of Kasama what Apple's editors said of the model, but about kidney patients: heartbreaking yet hopeful, artfully made, and it helped them better understand how complex it is to live with kidney failure, and what it takes from the people who care for them. Every writing, drawing, sound and animation choice is judged against that sentence. Craft matters as much as content; restraint over melodrama.

- The player finishes understanding, by feel, four things: (1) thirst on a fluid limit is physical, not weak will; (2) kidney failure and dialysis can cloud thinking and memory; (3) the hours after hemodialysis can be spent, not free; (4) a care partner carries a second, mostly invisible workload.
- Each felt experience is then named and explained in plain language, with its physiology and one practical thing that helps, and a link to the matching guide.
- End hopeful: small adjustments, teamwork with the dialysis unit, and the relationship holding.
- Ten short chapters of two to three minutes each (about 25 minutes in all), playable one chapter at a time, one finger, no reading speed required.

## Non-goals

- Not a simulation of dialysis procedures, and not a quiz. No score, stars, timer or fail state.
- No Tagalog, Cebuano or Kapampangan version in v1 (English narration with Filipino terms of address and a few everyday Filipino words). Text lives in one file so translations can follow.
- No new landing category.

## Anti-goals

- A reader comes away afraid to start dialysis, or seeing dialysis as the end of a life.
- The patient reads as helpless, childish, "noncompliant" or to blame; or the care partner reads as a nag or a saint.
- Anything recognizable from *and Roger*: its plot turn (a stranger in the house who is the husband), its characters or names, its drawings, its specific mini-games (name entry, telephone, carrot, stove), or its text.
- The player gets stuck. A "broken" task that cannot be completed by someone with a tremor, a screen reader or a slow phone is a bug.
- Any personal or health data asked for, stored or sent.
- Specific clinical numbers a patient could apply to themselves (fluid volumes, weights, doses).

## Constraints

- Static HTML, CSS and JavaScript, no dependencies or build step for the game itself, like `palengke-plate/` and `dry-weight-detective/`.
- Auto, Light, Dim, Dark and E-paper themes; reduced motion honored (motion-based frustration is replaced by a still equivalent); keyboard and switch playable; no overflow at 320 px; fast on a midrange Android phone.
- Care Loop mark only. American English. Fictional people, labeled so. Footer line and a "Learning notes & sources" dialog as in the other arcade games.
- Clinical statements in the learning notes go live only after Dr. Rivero signs off; no sign-off badge is shown.
- Content note on the title screen: "A story about living with dialysis. Ten short chapters, about 25 minutes. Some moments are meant to feel frustrating."

## Approaches considered

1. **Kasama (chosen):** one dialysis day for an older woman, then the same day from her daughter's side. Carries both halves of the model (the patient's experience and the companion's) and serves families and staff.
2. **Tahimik:** a jeepney driver whose controls degrade as silent chronic kidney disease advances. Strongest prevention message, but no companion and a fear-led ending. Kept as a possible sequel.
3. **Ulap:** uremic confusion after skipped sessions. Closest to the original's dementia theme, so the most derivative and the most frightening.

Dr. Rivero picked Kasama on December 6, 2026.

## The story (my draft, for Dr. Rivero to correct)

People: **Lola Ising**, 68, a retired public-school teacher, on hemodialysis three times a week for about a year. **Liza**, her daughter, who works and has a child of her own. In Chapters 1 and 2 Liza is shown only as hands, a voice and things left on the table; the player experiences her as "the one who says no." She is never a stranger. The turn in Chapter 3 is a change of viewpoint, not of identity.

Dr. Rivero asked for ten chapters (December 6, 2026). The scenes below are grouped in three parts; the ten chapters are:

| # | Chapter | Player | Scene |
|---|---|---|---|
| 1 | Umaga (Morning) | Lola Ising | The glass. Thirst |
| 2 | Gamot (Pills) | Lola Ising | The pill box. Fog, pill burden |
| 3 | Timbangan (The scale) | Lola Ising | The scale. Being measured |
| 4 | Noon (Before) | Lola Ising | Flashback: cooking for the family. Everything works |
| 5 | Biyahe (The ride) | Lola Ising | To the unit. Staff greet her by name |
| 6 | Makina (The machine) | Lola Ising | The session. The clock, the crossword |
| 7 | Pulikat (The cramp) | Lola Ising | The call button. The nurse arrives |
| 8 | Hagdan (The stairs) | Lola Ising | Home. The stairs, the classroom flashback, the sharp word |
| 9 | Kasama (Companion) | Liza | The same day from 4:30 a.m.: the bottle, the pile, the waiting |
| 10 | Bukas (Tomorrow) | Liza | The stairs behind her mother, hand over hand, two small changes |

Each chapter has a title card, one main task, and a closing line. "What you just felt" follows Chapter 10; after any earlier chapter the player can open the cards for the chapters already played.

**Part one (Chapters 1 to 4) — Umaga (Morning).** Player is Lola Ising.

| Task | What goes wrong | What it stands for |
|---|---|---|
| Drink from the glass | A sip never feels like enough; the mouth stays dry; the marked bottle for the day is already low; a hand slides it away | Thirst on a fluid limit |
| Morning pills | Labels drift and swap; the lid for today will not stay found | Brain fog; pill burden |
| Step on the scale | The player does not know which number is "good"; a voice sighs | Weight gain between sessions, and being measured |
| Flashback: cooking for the family years ago | Every tap works the first time. Pouring water is free | Before |

**Part two (Chapters 5 to 8) — Makina (The machine).** Player is Lola Ising.

| Task | What goes wrong | What it stands for |
|---|---|---|
| The ride to the unit | A calm, working task. The unit staff greet her by name | Routine, and the unit as a community |
| The session | Tapping the clock barely moves it; a crossword loses its letters | Four hours; fog during treatment |
| A cramp | The call button slides away from the finger, then a nurse arrives before she reaches it | Cramps with fluid removal; staff watching |
| Home, the stairs | Each step needs more taps than the last | Post-dialysis fatigue |
| Flashback: walking her class up the same kind of stairs | One tap a step | Before |
| Evening | She snaps at the voice. The screen stays quiet | Irritability, guilt |

**Part three (Chapters 9 and 10) — Kasama.** Player is Liza. The same day again.

| Task | What it shows |
|---|---|
| 4:30 a.m.: fill and mark the day's bottle, sort the pill box | The controls work. There are just many of them |
| Too many things at once: fare, a message from work, her child's baon, the scale log | The second workload. A fixed, scripted pile: items arrive faster than they clear, then the story sets some down for her. No player choice here; it ends by the same attempts-or-20-seconds rule |
| Waiting outside the unit | Time passes normally. She does the crossword her mother could not |
| The stairs, behind her mother | A steadying hand; the player holds, not taps |
| Evening | Lola Ising's hand over hers on the pill box. One line each. Then two small changes for tomorrow, chosen by the player from things that help |

**After the story — "What you just felt."** One card per experience: what it was, why it happens in plain physiologic terms, one thing that helps, a link to the matching guide, and the line "Tell your dialysis team" where that is the right step. A closing card speaks to care partners about their own rest and asking for help.

## How the "broken" tasks work (rules for the builder)

- Every frustrating task resolves on its own after a fixed number of attempts (three to five) or about 20 seconds, whichever comes first, and the story moves on. The player never needs skill or speed.
- A quiet "Continue" control is always reachable by keyboard and screen reader. Screen-reader text describes what the character experiences ("You drink. Your mouth is still dry.") instead of the visual trick.
- With reduced motion or E-paper, drifting and sliding are replaced by still equivalents (the label is simply a different one each time the player looks).
- Flashback tasks reuse the same control and succeed on the first try. The contrast is the lesson.
- Nothing in Chapters 1 to 8 is explained while it happens. Explanation is held for the end.
- Progress is saved per chapter on the browser only. A chapter can be replayed from the title screen.

## Sound

On by default after the first tap, with a visible mute control (Dr. Rivero asked for sound in Palengke Plate; a narrative game needs it more). Generated in the browser with Web Audio, no audio files: soft room tone, the dialysis machine's hum and a gentle alarm chime, footsteps, a glass, a short musical motif that is thin in the present and full in the flashbacks. Muted for reduced-motion users only if they choose; never required to follow the story.

Sound effects (Dr. Rivero asked for them explicitly, December 6, 2026): every task and every scene change has its own effect, 26 in all (a sip, a pour, pills rattling, a lid, the scale, chopping and sizzling, the jeepney engine, coins, a door, the machine's hum and chime, a clock tick, pencil on paper, the call bell, footsteps, dawn birds, a phone buzz, water filling a bottle), plus a tap on every Continue and a page sound on every chapter card. The list is fixed in the build plan.

## Pictures: simple moving illustrations

Dr. Rivero shared a recording of the model's animated artwork (December 6, 2026) and asked for "simple moving illustrations in game." What that recording shows, and what Kasama takes from it as technique:

- A thin ink line draws itself onto a paper-colored page, then soft flat color washes in behind it.
- One small thing moves per picture: petals open, dots drift, a line travels from one person to another.
- Pale, warm backgrounds; two or three colors per picture; a lot of empty space.

Kasama's pictures are original drawings made this way, as SVG drawn and animated in code (no image files, no Codex step, nothing to wait for): about 20 scenes of Filipino home and dialysis-unit life (the glass and the marked bottle, the pill box, the scale, the kitchen, the jeepney, the dialysis chair, the stairs, two hands). Colors come from the site palette (navy line, teal, orange, green, gold on ivory), so the look is the site's own. The line and color states carry meaning: the present-day scenes stay as unfinished line with little color; the flashbacks fill with color; Liza's chapters regain color as the day goes on.

This is a deliberate exception to the site rule against flat vector figures in guides: here the drawing style is the game's design, chosen by Dr. Rivero.

Animations (from the second recording Dr. Rivero shared, December 6, 2026; techniques only): each scene sits in a framed panel that slides, fades or flips between scenes; the one moving detail has a gentle idle loop while its panel is on screen; a hand enters the panel to do each task; in present-day tasks loose scribble lines grow over the picture with each failed try and clear when the task ends; flashbacks flood the page with warm color; night and dawn scenes invert to an ivory line on navy; captions fade up beneath the panel; each chapter number draws itself as one ink stroke. The exact list is in the build plan.

**Decision, December 6, 2026 (supersedes "drawn in code" above):** after seeing the first code-drawn pass, Dr. Rivero chose to have Codex redraw all 22 scenes as hand-drawn line art (navy ink line, flat peach, sand and sage washes on ivory), because hands and people carry the emotion and the code drawings were stiff. Handoffs: `~/Downloads/Kasama/CODEX-HANDOFF.md` (reference sheet and ten scenes with people) and `CODEX-HANDOFF-PART2.md` (twelve objects and places); Codex model `gpt-6.2-sol`. The game keeps every animation; for these pictures the ink fades and wipes in instead of drawing stroke by stroke, and each PNG is split into a line layer and a color layer so the color can still flood in. The code-drawn scenes stay as the fallback until each picture arrives.

Motion rules: line drawing and color fades only (stroke reveal, opacity, transform), each finishing within about two seconds, apart from the one gentle idle loop, which stops when its panel leaves or the tab is hidden; with reduced motion or E-paper every picture appears finished and still.

## Clinical content for sign-off (my draft)

The learning notes will say, in plain words, and nothing stronger:

- Thirst: salt intake and fluid limits drive thirst; lowering salt is the most effective way to ease it; ice chips, small cups and mouth care help.
- Thinking and memory: trouble with attention and memory is common in advanced kidney disease and on dialysis, has several causes, and is worth reporting; it is not laziness or stubbornness. Links to the Kidney–Brain Axis guide.
- After dialysis: many people need hours to recover after a session; this varies and is worth reporting.
- Cramps: more likely when a large amount of fluid has to be removed; smaller gains between sessions help; tell the nurse early.
- Care partners: caregiver strain is common; the unit team, including the social worker, can help.

- Many pills: a large daily pill count is normal on dialysis and hard to manage; a pill organizer and a medication review with the team help. (Shares the scene with the thinking-and-memory card.)
- Weight between sessions: the scale mostly tracks fluid, not fat or failure; it guides how much the machine removes. (Shares the scene with the thirst card.)
- Mood: irritability and low mood are common with kidney failure and with caregiving, and are worth telling the team about.
- The four hours: no clinical claim; a short card on what people do with the time and why sessions should not be cut short.

That makes nine cards. Each links to the closest existing guide chosen by the builder (for example `fluid-management-dialysis`, `dialysis-cramps-stasis-pigmentation`, `caregiver-guide-ckd`, the Kidney–Brain Axis guide); a card with no good match carries no link.

"No numbers" means no figure tied to a volume, weight, dose or lab value. Ages, clock times, "three times a week" and "four hours" are fine; the data test checks for digits next to mL, L, kg, mg, mmol and similar units. Sources listed in the notes dialog in APA 7 after PubMed verification; none invented.

## Sign-off gate

Built on the feature branch `feature/kasama` (this gate is the review-mode exception to the repo's commit-to-main rule, as with Palengke Plate). Everything, including the arcade card, landing rebuild, What's new entry and sitemap, stays on that branch; Dr. Rivero plays it on the Cloudflare Pages branch preview. Nothing is merged to `main` or goes live until he has approved the story text and the learning notes.

## Files

```
kasama/index.html
kasama/assets/app.js        scene engine: sequencing, saving, accessibility
kasama/assets/story.js      all text and scene order (translation-ready)
kasama/assets/tasks.js      the interactive tasks, each with its "then" and "now" behavior
kasama/assets/art.js        the SVG scene drawings and their draw-in animation
kasama/assets/audio.js      Web Audio effects and motif
kasama/assets/style.css
kasama/assets/rcm-logo.svg  Care Loop mark
images/arcade/kasama.svg    catalog scene, via tools/arcade/build_artwork.py
tests/kasama_story.test.cjs story data checks
tools/arcade/test_kasama.cjs Playwright check
```

Also touched: a new card in `renal-arcade.html`; `kasama` added to the `quiet` group in `tools/arcade/build_landing.py`; landing and share image rebuilt per `tools/arcade/LANDING.md`; an entry on the What's new page; sitemap.

## Testing

- Data checks: every scene reachable in order; every task has an auto-resolve; every experience in Chapters 1 to 8 has a learning-note card; no clinical number appears in the text.
- Playwright (Chromium) at 320, 390, 768 and 1440 px: the whole story by tap, by keyboard only, and doing nothing but waiting; all themes; reduced motion; saved progress; mute. Browser closed in a `finally` block with a time limit.

## My calls (correct any)

- Patient is a woman on in-center hemodialysis; care partner is her adult daughter. Names Lola Ising and Liza.
- English narration with Filipino terms of address in v1.
- No score of any kind.
- Joins the existing "Quiet focus" category on the landing page (no new category).
- Sound on by default after the first tap.
- Ten chapters, about 25 minutes, saved chapter by chapter.
- Pictures are animated line drawings made in code, final from the first version (no placeholder stage, no Codex image job).

## Left to the builder

Exact wording of narration and dialogue (to the site's voice, spare and unsentimental), layout, timing and animation, the Web Audio design, the number of attempts before each task resolves, and the drawings themselves within the rules above.
