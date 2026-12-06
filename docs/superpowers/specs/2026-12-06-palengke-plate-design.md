# Palengke Plate — design

Date: December 6, 2026 · Status: awaiting Dr. Rivero's approval · Home: Renal Arcade (`/palengke-plate/`)

## Intent

The arcade has ten games and none teaches renal nutrition, the topic patients ask about most and the one where blanket "bawal" lists do the most harm. Palengke Plate lets a patient or care partner build one day of Filipino meals for a fictional person and watch what each choice does to potassium, phosphorus, sodium, fluid and protein. The lesson is physiologic: the right plate depends on the kidney function, the labs and the treatment, and preparation changes the food.

## Goals

- Teach five ideas through play: (1) targets differ by stage and modality, (2) absorbed phosphorus matters more than listed phosphorus, with additives worst, (3) preparation changes potassium, (4) sodium hides in sauces and processed food, (5) soup, ice and juicy fruit are fluid.
- Feel Filipino: market stalls, familiar dishes, Filipino food names with English descriptions.
- Match the arcade house pattern: untimed, one-finger play, explanation after every round, progress saved on the browser only.

## Non-goals

- Not a meal planner, nutrient calculator or diet prescription.
- No pricing or peso budget in v1.
- No Tagalog, Cebuano or Kapampangan interface in v1 (English interface, Filipino food names).
- No fifth landing category; no change to the landing rotation.

## Anti-goals

- A player leaves believing a food is forbidden for everyone with kidney disease.
- A player applies a fictional character's targets to themselves.
- Any personal or health data is asked for, stored or sent.
- Numbers presented with more precision than the source supports.

## Constraints

- Static HTML, CSS and JavaScript with no dependencies or build step for the game itself, like `dry-weight-detective/`.
- Works in Auto, Light, Dim, Dark and E-paper themes; honors reduced motion; keyboard playable; no overflow at 320 px; fast on a midrange Android phone.
- Uses the Care Loop mark only. American English.
- Clinical targets and food values go live only after Dr. Rivero signs off; no sign-off badge is shown.
- Every patient is fictional and labeled so. Footer line and a "Learning notes & sources" dialog, as in Dry Weight Detective.

## Approaches considered

1. **Palengke Plate (chosen):** market-and-plate budget puzzle on renal nutrition. Fills the largest content gap and uses a mechanic the arcade lacks.
2. **Lifeline Guardian:** tower defense on AV fistula care. Good gap, but narrower audience (HD patients only).
3. **Binder Beat:** rhythm game on medication timing. Timed play conflicts with the arcade's untimed, gentle pattern.

Dr. Rivero picked Palengke Plate on December 6, 2026.

## How a round plays

1. **Meet the patient.** A card shows a fictional person, stage or modality, two or three labs and what today's plate must respect.
2. **Shop the palengke.** Five stalls: Gulayan (vegetables), Prutasan (fruit), Isdaan at Karnehan (fish and meat), Sari-sari (processed and packaged), Karinderya (cooked dishes and sabaw). Tap a food to see a plain-language card, then add it to breakfast, lunch, dinner or merienda.
3. **Watch the meters.** Potassium, phosphorus, sodium and fluid fill toward a green zone, an amber edge and a red overflow. Protein is a target to reach, not a cap. Tapping a meter shows the approximate amount and the reason it matters for this patient.
4. **Use the kusina.** Preparation actions change the numbers: peel, cut and boil in plenty of water and discard it (root crops, saba); rinse canned food; swap patis or toyo for calamansi, garlic, vinegar or pepper; measure the sabaw.
5. **Flip the label.** Sari-sari items turn over to an ingredient list. Finding a "phos" additive reveals its true phosphorus load.
6. **Serve.** One to three stars for meters in range, protein met and variety. Then a short "Why this plate works" explanation, including one thing that would differ for another patient.

## The six patients (proposed, for clinical sign-off)

| # | Patient | Teaching point |
|---|---------|----------------|
| 1 | CKD 3a, diabetes, hypertension, normal potassium | Sodium first. The potassium meter is wide: fruit and vegetables are not the enemy when potassium is normal. |
| 2 | CKD 4, potassium 5.6 on a RAAS inhibitor | Potassium now matters. Portion size and leaching keep favorite foods on the plate. |
| 3 | CKD 5, not on dialysis, high phosphorus | Additive versus plant versus animal phosphorus. Moderated protein, high quality. |
| 4 | Hemodialysis three times a week, long weekend gap | Fluid and sodium drive weight gain between sessions. Protein target goes up. |
| 5 | Peritoneal dialysis | Protein target is highest. Potassium is often more liberal. Phosphorus still counts. |
| 6 | Kidney transplant, six months | New rules: food safety (no kinilaw or raw items), suha and grapefruit with tacrolimus, sodium and sugar. |

Proposed starting targets follow KDOQI 2020 nutrition guidance and KDIGO 2024 CKD guidance, written as teaching ranges per patient in `profiles.js` with a source line on each. Dr. Rivero edits or approves the table before launch.

## Food data

About 45 foods and dishes, each with portion, potassium, phosphorus (with an absorption class: additive, animal, plant), sodium, fluid, protein, available preparation actions, and source. Primary source is the Philippine Food Composition Tables (DOST-FNRI); where a value is missing, USDA FoodData Central, marked as such. Values are rounded and shown as approximate. Leaching effects use conservative published ranges and are described as "lowers," never as an exact amount.

## Meter model and rules (my draft, for Dr. Rivero to correct)

- **Day totals.** All meters sum across the day. Breakfast, lunch and dinner must each hold at least one item; merienda is optional.
- **Dishes are single entries.** Each karinderya dish has fixed values per standard serving; it is not assembled from ingredients. Only packaged sari-sari items have a flip-side label.
- **Phosphorus meter shows absorbed phosphorus.** Listed phosphorus is multiplied by a teaching weight: additive 0.9, animal 0.5, plant 0.3. The food card shows both numbers.
- **Preparation actions.** Boil-and-discard on root crops and saba: potassium × 0.7. Rinse canned food: sodium × 0.7. Swap patis or toyo for calamansi, garlic, vinegar or pepper: removes that sauce's sodium entry. Measure the sabaw: sets fluid and sodium to a half serving. These are conservative teaching factors, shown to the player as "lowers," not as amounts.
- **Zones.** Green up to 100% of the patient's target, amber to 115%, red beyond. Protein is green from 90% to 120% of target.
- **Stars.** One star: no red meter. Two: also protein in green. Three: also no amber, and foods from at least three stalls.

## Sign-off gate

Built on a feature branch with the draft data above. Nothing is merged to `main` or goes live until Dr. Rivero approves `foods.js`, `profiles.js` and the factors in this section. A preview link is provided for review.

## Files

```
palengke-plate/index.html
palengke-plate/assets/app.js        game logic and rendering
palengke-plate/assets/foods.js      food table with sources
palengke-plate/assets/profiles.js   six patients and targets
palengke-plate/assets/style.css
palengke-plate/assets/rcm-logo.svg  Care Loop mark
images/arcade/palengke-plate.svg    catalog scene, via tools/arcade/build_artwork.py
tools/arcade/test_palengke.cjs      Playwright check
```

Also touched: a new card in `renal-arcade.html`; `palengke-plate` added to the `quiet` group in `tools/arcade/build_landing.py` (my call: an untimed puzzle fits "Quiet focus," and Lumen is alone there); landing and OG rebuilt per `tools/arcade/LANDING.md`; an entry on the What's new page.

## Testing

- Unit checks on the meter math: every food and preparation action, and that each patient has at least one three-star plate and at least one plate that overflows each meter.
- Playwright (Chromium) at 320, 390, 768 and 1440 px: full round by tap and by keyboard, all themes, reduced motion, saved progress, no-JavaScript fallback. Browser closed in a `finally` block with a time limit.

## My calls (correct any)

- English interface with Filipino food names.
- "Quiet focus" category.
- Stars instead of a numeric score.
- Sound effects added December 6, 2026 at the owner's request: synthesized with Web Audio (no audio files), toggle in the top bar next to "How to play" (`pp-sound-v1`), off by default, matching Dry Weight Detective.

## Open decision for Dr. Rivero

**Food pictures.** (a) About 45 small illustrated food tiles produced by Codex in the site's illustrated style, each with a WebP, or (b) simple generated SVG tokens like the current arcade scenes. Either way the game is built with an image slot per food, starting on SVG tokens, so the choice does not block the build; images credit renalcarematters.com. Recommendation: (a), because recognizing the food is the game, and flat vector art is the style he dislikes elsewhere on the site.

## Left to the builder

Exact layout, animation, copy for food cards and explanations (to the site's voice), star thresholds, and the final food list within the stalls above.
