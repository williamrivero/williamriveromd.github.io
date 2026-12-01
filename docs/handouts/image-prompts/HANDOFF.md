# Handout images, December 1, 2026: Codex handoff

**Codex: generate each image, save PNG with the exact FILE NAME into `~/Downloads/Handout Images Dec 1/images/`; spell-check every word against the prompt and regenerate on any typo.**

Placement (for the person placing the files): copy each PNG to `images/handouts/<FILE NAME>` (keep the PNG; add a WebP copy if wanted), then replace the matching `<!-- IMAGE PLACEHOLDER ... -->` comment in the companion HTML with the `<img>` shown in that comment, run `python3 build_companion_pdfs.py <name>`, and confirm `pdfinfo` page count still equals the number of `.page` divs. The `<img>` classes are in `downloads/_companion-style.css`: `.fig-155` (155 mm wide; for 1536 px art, ≈ 252 dpi), `.fig-100` (100 mm; for 1024 px art, ≈ 260 dpi), `.fig-80` (80 mm). Never print art wider than these.

Every word and number below comes from the handout text that was reviewed on December 1, 2026. Do not add numbers.

House rules for all four images (from the williamriveromd-infographic-skill): light background only (white #ffffff or off-white #fafafa; cards #f3f4f6 or #eef6f7), Inter font for every word, American English, navy #0f1e2e text, teal #1a6b72 headings, green #1f7a4d safe, amber #b8860b caution, red #b91c1c warning, rounded cards, no paragraph text, attribution `renalcarematters.com` in small semi-transparent navy (70% opacity) at the bottom-right (landscape/square) or bottom-center (portrait).

---

## 1. Potassium: the leaching steps

FILE NAME: handout-potassium-leaching-steps.png
HANDOUT / PLACEMENT: `wgmr-potassium-food-guide.html`, page 4, in "The Leaching Technique" section, before the "Leaching Limits" box; class `fig-155`
IMAGE TYPE: Multi-panel educational infographic (step sequence)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024
AUDIENCE: Patients with CKD and their families (Philippines)
VISUAL GOAL: Show the five leaching steps a Filipino home cook can follow to lower potassium in root crops and leafy vegetables.

PROMPT:
Clean patient-education step infographic on a white (#ffffff) background, landscape 3:2, Inter font throughout. Title at top in bold navy (#0f1e2e) Inter: "Leaching: 5 Steps to Lower Potassium". Five rounded cards in a left-to-right row joined by teal (#1a6b72) arrows, each card with a numbered teal circle, a realistic semi-photographic image of the step in a bright Filipino home kitchen, and a short label in navy Inter:
1 "Peel & cut small" — hands peeling and dicing kamote (sweet potato) into thin small pieces on a wooden chopping board.
2 "Soak 2+ hours" — diced kamote in a large bowl of water; small caption "Lots of water (10:1). Change the water once."
3 "Drain & rinse" — pouring the soak water away through a strainer, then rinsing under a faucet; caption "Throw the soak water away."
4 "Boil in fresh water" — a pot of fresh boiling water with the pieces; caption "Throw the cooking water away too. Do not use it as soup."
5 "30–50% less potassium" — the cooked, drained pieces in a bowl with a green (#1f7a4d) down-arrow badge reading "30–50% less potassium".
Bottom strip in a soft light teal (#eef6f7) rounded bar, navy Inter text: "Works best for root crops and leafy vegetables (kamote, gabi, cassava, kangkong, pechay). It does not work well for fruits." Attribution "renalcarematters.com" small, navy, 70% opacity, bottom-right corner.

NEGATIVE INSTRUCTIONS:
Avoid cartoon style, avoid clutter, avoid tiny unreadable labels, avoid AI gibberish text, avoid overprocessed HDR, avoid generic stock-photo look, avoid excessive saturation. Never use dark, navy, charcoal, or black backgrounds. Use only the Inter font; no serif, decorative or handwritten type. No numbers other than "2+ hours", "10:1" and "30–50%". No bananas or coconut water shown as allowed foods. Never omit the renalcarematters.com attribution.

QUALITY CHECK:
All five labels spelled exactly as above; readable when printed 150 mm wide; white background; attribution visible bottom-right.

---

## 2. AKI: the 90-day recovery timeline

FILE NAME: handout-aki-90-day-recovery-timeline.png
HANDOUT / PLACEMENT: `aki-akd-90-day-recovery-planner.html`, page 2 ("Milestones from discharge to the Day-90 decision"), above the Day 0 row; class `fig-155`
IMAGE TYPE: Horizontal timeline infographic
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024
AUDIENCE: Patients after acute kidney injury and their clinicians
VISUAL GOAL: Show the six recovery checkpoints from discharge to the Day-90 decision as one clear road.

PROMPT:
Clean clinical timeline infographic on an off-white (#fafafa) background, landscape 3:2, Inter font throughout. Title in bold navy (#0f1e2e) Inter: "After AKI: Your 90-Day Recovery Road". A single horizontal teal (#1a6b72) road line with six round milestone markers, evenly spaced, each with a small clean icon above and a rounded card below:
1 "Day 0 · Discharge" — icon: folder with papers. Card: "Passport complete; medicines and follow-up plan in hand."
2 "Days 1–7 · Safety check" — icon: home blood pressure cuff. Card: "Volume, BP, potassium, medicine tolerance. Home monitoring daily."
3 "Days 7–14 · Early review" — icon: clinic building. Card: "For higher-risk patients."
4 "Day 30 · Trajectory & meds" — icon: blood test tube. Card: "Repeat kidney function; review medicines."
5 "Day 60 · Checkpoint" (amber #b8860b marker) — icon: magnifying glass. Card: "Still abnormal? Reassess now — do not just wait."
6 "Day 90 · The decision" (navy marker, slightly larger) — icon: kidney with a check mark. Card: "Kidney function + kidney damage + CKD decision."
Small footer line in navy Inter: "Your clinician decides which reviews you need and when." Attribution "renalcarematters.com" small, navy, 70% opacity, bottom-right corner.

NEGATIVE INSTRUCTIONS:
Avoid cartoon style, clutter, tiny labels, AI gibberish text, unrealistic anatomy, excessive saturation. Never a dark background. Inter only; no serif or decorative fonts. Do not add lab values, creatinine numbers or dates. Never omit the renalcarematters.com attribution.

QUALITY CHECK:
Six markers in the order above; every label spelled exactly; readable at 150 mm print width; attribution bottom-right.

---

## 3. Anemia in CKD: iron and EPO basics

FILE NAME: handout-anemia-iron-epo-basics.png
HANDOUT / PLACEMENT: `ckd-anemia-kdigo-2026-handout.html`, English page (before "Iron safety") or the back page if it does not fit; class `fig-80`
IMAGE TYPE: Simple patient diagram (square)
ASPECT RATIO: 1:1
PIXEL DIMENSIONS: 1024 × 1024
AUDIENCE: Adults with CKD (patients and families)
VISUAL GOAL: Explain in one picture that red blood cells need both iron and a kidney hormone (EPO), and that the team checks both.

PROMPT:
Clean, calm patient-education diagram on a white (#ffffff) background, square 1:1, Inter font throughout. Title in bold navy (#0f1e2e) Inter: "Making red blood cells needs two things". Center: a semi-photorealistic 3D cross-section of bone marrow producing round red blood cells flowing to the right. Left input card (teal #1a6b72 header "Iron"): an iron-tablet icon and an IV drip icon, caption "Iron tests: ferritin and TSAT". Top input card (teal header "EPO"): a soft 3D kidney sending a signal arrow to the marrow, caption "Kidneys make EPO; CKD makes less". Right output card (green #1f7a4d header "Hemoglobin (Hb)"): a blood drop icon, caption "Your team sets your Hb goal". Bottom amber (#b8860b) rounded note: "Do not change your EPO or iron dose yourself." Attribution "renalcarematters.com" small, navy, 70% opacity, bottom-right corner.

NEGATIVE INSTRUCTIONS:
Avoid cartoon style, clutter, tiny labels, AI gibberish text, unrealistic anatomy, overprocessed HDR. Never a dark background. Inter only. Do not show any hemoglobin, ferritin or TSAT numbers. Never omit the renalcarematters.com attribution.

QUALITY CHECK:
All captions spelled exactly; readable at 80 mm print width; white background; attribution bottom-right.

---

## 4. Physical activity: a safe exercise session

FILE NAME: handout-safe-exercise-session.png
HANDOUT / PLACEMENT: `wgmr-physical-activity-guide.html`, "Building a Safe Session — Warm-Up to Cool-Down"; class `fig-155`
IMAGE TYPE: Multi-panel educational infographic
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024
AUDIENCE: Adults with CKD or on dialysis (Philippines)
VISUAL GOAL: Show one safe session from warm-up to cool-down, with the talk test and the stop signs.

PROMPT:
Patient education infographic on an off-white (#fafafa) background, landscape 3:2, Inter font throughout. Title in bold navy (#0f1e2e) Inter: "One Safe Session". Three rounded cards left to right joined by teal (#1a6b72) arrows, each with a bright, naturally lit photorealistic Filipino adult in comfortable clothes:
Card 1 "Warm-up" — a woman in her 50s marching in place and rolling her shoulders in a sunny barangay park at early morning.
Card 2 "Move: 20–30 min, somewhat hard" — a man in his 60s walking briskly; speech bubble icon with the caption "Talk test: you can speak short sentences but not sing".
Card 3 "Cool-down & stretch" — the same woman stretching her calves against a bench, then sipping water from a small cup.
Below the cards, a red (#b91c1c) outlined rounded bar titled "STOP right away if you feel" with six small icons and labels: "Chest pressure or pain", "Severe breathlessness", "Dizziness or feeling faint", "Racing or irregular heartbeat", "Bleeding or pain at your dialysis access", "Unusual, bone-deep exhaustion".
Small green (#1f7a4d) side note card: "On dialysis: gentle pedaling in the first 2 hours, if your team clears you". Attribution "renalcarematters.com" small, navy, 70% opacity, bottom-right corner.

NEGATIVE INSTRUCTIONS:
Avoid cartoon style, clutter, tiny labels, AI gibberish text, gym-bodybuilder imagery, excessive saturation. Never a dark background. Inter only. No heart-rate numbers or targets. Never omit the renalcarematters.com attribution.

QUALITY CHECK:
Labels spelled exactly; people look like ordinary Filipino adults; readable at 150 mm print width; attribution bottom-right. The six stop signs are copied from the handout's own "STOP right away" list.
