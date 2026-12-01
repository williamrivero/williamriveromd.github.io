# Guide image refresh: batch 1 prompts (20 images)

December 1, 2026. Replacements for 20 older guide figures on renalcarematters.com (see `INVENTORY-2026-12-01.md`).
Each prompt replaces an existing file, so the FILE NAME must be used exactly (PNG output).

## House style (applies to EVERY image below; repeat it to the image tool each time)

- Light background only: white #ffffff, off-white #fafafa, soft gray #f3f4f6, light teal tint #eef6f7 or warm cream #f8f5f0. Never a navy, black, charcoal, purple or other dark background, and no dark title or footer bands.
- Typography: clean sans-serif only, Inter for titles and numbers, Manrope or Nunito Sans for labels. No serif, script, condensed display or handwritten fonts.
- Colors: navy #0f1e2e for text and lines, clinical teal #1a6b72 for headings, rules and badges; green #1f7a4d for "safe/helpful", amber #b8860b for "caution", red #b91c1c for "danger". Calm, not saturated.
- Look: premium medical-publication infographic (NEJM / AJKD graphical-abstract calm), rounded cards, generous white space, large readable labels. Not cartoon, not clip-art, not a cluttered Canva poster, no glossy neon, no fake 3D text.
- People, where shown: realistic Filipino patients, families, nurses and doctors in bright, naturally lit Philippine clinic, dialysis-unit or home settings. Every person a different face; no name badges with readable names.
- Text: ONLY the words listed under "On-image text", spelled exactly as written, in American English. No other words, no lorem ipsum, no made-up labels, no extra numbers, no doses, no journal names or logos, no hospital or brand logos, no doctor names, no QR codes.
- Attribution: exactly `© renalcarematters.com` in small (about 1.5% of image height), 70% opacity navy text, bottom-right corner. Nothing else in the corners.
- After generating, OCR-check every word against the "On-image text" list. Regenerate on any misspelling, missing word, extra word or wrong number.

---

## 1. hypertension-ckd-overview.png

- Guide / slot: `guides/managing-hypertension.html`, first figure of "What is High Blood Pressure?" (loads eagerly near the top).
- Aspect: 3:2 landscape, 1536 x 1024 (same ratio as now; the current file is only 768 x 512).
- Archetype: multi-panel patient overview, 4 cards.
- Visual: left third, a realistic Filipino woman in her 50s seated at a table at home, measuring her blood pressure with an upper-arm cuff monitor, calm daylight. Right two-thirds: four rounded cards in a 2 x 2 grid, each with a simple line icon (heart and kidney; plate with salt shaker crossed out; pill organizer; notebook with BP log).
- On-image text:
  - Title: `High Blood Pressure and Your Kidneys`
  - Subtitle: `The silent force that damages kidneys, heart, brain and eyes`
  - Card 1: `Silent` / `Most people feel completely normal`
  - Card 2: `Lifestyle` / `Less salt, more movement, no smoking`
  - Card 3: `Medicines` / `Take them every day, even when you feel fine`
  - Card 4: `Home checks` / `Morning and evening, for 7 days before each visit`
  - Footer line: `Ask your doctor for your personal blood pressure target.`
- Source sentences (guide text): "Most people with hypertension feel completely normal — no headache, no symptoms." · "it silently damages your heart, kidneys, brain, and eyes" · "Measure twice in the morning before medications, and twice in the evening ... Do this for 7 consecutive days before a clinic visit".
- Do NOT show any blood pressure target number (the guide's target wording is under review).

## 2. hypertension-organ-damage-map.png

- Guide / slot: `guides/managing-hypertension.html`, "What Uncontrolled Hypertension Does to Your Body".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: body-map infographic.
- Visual: center, a calm semi-transparent anatomical human torso and head (light, clean medical illustration on off-white), with five organs highlighted in soft color: brain, eyes, heart, kidneys, arteries. Thin navy leader lines to five rounded cards, two on the left, three on the right. Small red accents only on the affected organ.
- On-image text:
  - Title: `What Uncontrolled High Blood Pressure Does to Your Body`
  - `Heart` / `Enlarges and stiffens; heart failure, irregular rhythm`
  - `Kidneys` / `Scars the tiny filters; chronic kidney disease`
  - `Brain` / `Stroke and memory problems`
  - `Eyes` / `Damages retinal vessels; vision loss`
  - `Arteries` / `Plaque buildup; heart attack`
  - Footer line: `Damage often builds silently for 10 to 20 years before symptoms appear.`
- Source sentences: "High blood pressure silently scars five organ systems before any symptoms appear — often for 10–20 years." · Heart: "causing it to enlarge and stiffen. This leads to heart failure ... irregular heart rhythms" · Kidneys: "progressive scarring and CKD" · Brain: "rupture (hemorrhagic stroke) or blockage (ischemic stroke) ... impair memory" · Eyes: "damages the delicate vessels of the retina. Advanced cases cause vision loss." · Arteries: "accelerates atherosclerosis ... risk of heart attack".

## 3. hypertension-home-bp-monitoring.png

- Guide / slot: `guides/managing-hypertension.html`, "How to Check Your Blood Pressure at Home".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: technique guide with a photo and 4 numbered steps.
- Visual: left half, realistic photo-style scene of a Filipino man in his 60s seated at a dining table at home, back against the chair, both feet flat on the floor, left arm resting on the table at heart level, an upper-arm cuff on the bare upper arm, an automatic monitor on the table, bright window light. Small teal callout dots on back, feet, arm and cuff. Right half: four numbered teal step cards stacked vertically.
- On-image text:
  - Title: `How to Check Your Blood Pressure at Home`
  - Callouts on photo: `Back supported` · `Feet flat` · `Arm at heart level` · `Upper-arm cuff`
  - Step 1: `Use a validated upper-arm monitor`
  - Step 2: `Sit quietly for 5 minutes first`
  - Step 3: `Two readings, 1 to 2 minutes apart, morning and evening`
  - Step 4: `Log 7 days and bring it to every visit`
  - Footer line: `No coffee, smoking, eating or exercise 30 minutes before.`
- Source sentences: "Use a validated upper-arm cuff monitor" · "Sit quietly for 5 minutes first. Back supported, feet flat, arm resting at heart level." · "Take two readings 1–2 minutes apart and record both." · "Do this for 7 consecutive days before a clinic visit" · "Bring your log to every appointment" · "Do not eat, exercise, smoke, or drink coffee 30 minutes prior."
- No monitor brand names visible on the device.

## 4. da-hero.png

- Guide / slot: `guides/dialysis-adequacy.html`, first figure ("Why Dialysis Adequacy Is a Life-or-Death Number"); shown at max 600 px wide.
- Aspect: 1:1 square, highest square size your tool allows (2048 x 2048 preferred, at least 1024 x 1024).
- Archetype: poster card, three big elements.
- Visual: white background. Left: a clean clock-style ring showing a thin teal arc for dialysis hours against a full week ring (168 hours). Center: the large number `1.4` in Inter, navy. Right: two blood tubes (pre and post) with an arrow between them. Simple, calm.
- On-image text:
  - Title: `Is Your Dialysis Really Working?`
  - Subtitle: `Kt/V and URR`
  - Ring label: `168 hours in a week` and inside the arc `9 to 12 hours of dialysis`
  - Under the big number: `Kt/V target per session: at least 1.4`
  - Tubes: `Pre-dialysis BUN` → `Post-dialysis BUN` and under them `URR: at least 65%`
  - Footer line: `Ask for your result every month.`
- Source sentences: "Hemodialysis replaces that function for only 9–12 hours per week." · "≥1.4 spKt/V target per HD session" · "≥65% URR, a secondary HD adequacy check" · "KDIGO ... 2024 recommends measuring dialysis adequacy (Kt/V) at least once per month." · "Pre- and post-dialysis BUN (blood urea nitrogen) blood draws".
- No serif fonts, no navy footer band (the old version had both).

## 5. sodium-hero.png

- Guide / slot: `guides/sodium-salt-reduction-ckd.html`, first figure in "Why It Matters"; shown at max 600 px wide.
- Aspect: 1:1 square, 2048 x 2048 preferred (at least 1024).
- Archetype: before/after comparison poster.
- Visual: left, a large salt shaker with a heap of salt beside it (amber card); arrow; right, a small pinch of salt on a teaspoon (teal card). Below, three small benefit cards with line icons (blood pressure gauge, water drop, heart).
- On-image text:
  - Title: `Sodium and Salt in CKD`
  - Left card: `Filipino average` / `4,500 to 6,000 mg sodium a day`
  - Right card: `CKD target` / `2,000 mg sodium a day`
  - Small line under the right card: `About 1 level teaspoon of salt`
  - Benefit 1: `Lower blood pressure`
  - Benefit 2: `Less protein leak`
  - Benefit 3: `Less fluid retention`
- Source sentences: "Filipino average 4,500–6,000 mg / day" · "a 5-gram salt limit (one level teaspoon) translates to about 2,000 mg of sodium — the standard CKD target." · "Every 100 mmol (≈2.3 g) reduction in daily sodium intake lowers systolic blood pressure by 5 mmHg and proteinuria by ~25%" · "Sodium pulls water with it."
- No website names in the header (the old version had williamriveromd.com there).

## 6. phosphorus-ckd-overview-infographic.png

- Guide / slot: `guides/phosphorus-ckd.html`, first figure ("A one-page picture of the whole guide").
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024. The current 1122 x 1402 portrait poster is so dense that its text is unreadable on a phone; the page attributes will be updated.
- Archetype: overview with 4 cards.
- Visual: off-white background; a central realistic illustration of a femur bone and a blood vessel side by side, with a few small phosphate dots; four cards around it, each with one icon (bone; processed food pack with "+" additive symbol; pill bottle with a fork and spoon; checklist).
- On-image text:
  - Title: `Phosphorus in CKD`
  - Subtitle: `The silent threat to bones, blood vessels and heart`
  - Card 1: `Where it lives` / `About 85% is in bones and teeth`
  - Card 2: `Additives are worst` / `90 to 100% absorbed vs 40 to 60% from natural food`
  - Card 3: `Binders` / `Take them with the first bite of food`
  - Card 4: `Daily habit` / `Choose fresh food, read labels`
  - Footer line: `A normal blood test does not rule out early phosphorus buildup.`
- Source sentences: "About 85% of your body's phosphorus lives in your bones and teeth." · "Inorganic phosphorus (from food additives) is absorbed at 90–100%." and organic "40–60%" · "processed foods with phosphate additives are far more dangerous" · "a 'normal' blood level can be misleading early in CKD — phosphorus retention is already happening before the lab value rises." · "Take binders WITH the first bite of food — not before, not after".
- No doctor photo, badge or name (the old version had one).

## 7. potassium-hyperkalemia-overview.png

- Guide / slot: `guides/potassium-hyperkalemia-ckd.html`, first figure ("Potassium: The Mineral That Runs Your Heart"; loads eagerly).
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (the current 1024 x 1536 portrait has unreadable small text).
- Archetype: overview with a simple level gauge.
- Visual: left, a horizontal potassium gauge bar: green band, amber band, red band, with tick labels. Right, three cards with icons (kidney; heart with an ECG line; vegetables soaking in a bowl of water).
- On-image text:
  - Title: `Potassium and Your Heart in CKD`
  - Gauge labels: `Normal 3.5 to 5.0` · `Above 5.5: heart rhythm risk` · `Above 6.5: emergency` and under the bar `mEq/L`
  - Card 1: `Weak kidneys keep potassium` / `Risk rises as eGFR falls below 30`
  - Card 2: `Often no warning` / `The first sign can be a dangerous heart rhythm`
  - Card 3: `Leach vegetables` / `Peel, slice thin, soak, then boil`
  - Footer line: `Your blood test, not how you feel, tells you if you are safe.`
- Source sentences: "3.5–5.0 mEq/L in healthy people" · "When potassium rises above 5.5 mEq/L, it begins to disrupt the electrical system of the heart" · "Severe (>6.5 mEq/L) — Emergency" · "As estimated glomerular filtration rate (eGFR) falls — especially below 30" · "The first symptom may be a life-threatening heart arrhythmia. This is why regular blood tests — not how you feel — determine safety." · Leaching: "Peel and slice vegetables thin / Soak in warm water for 2–4 hours" · "Drain, rinse, then boil in fresh water".

## 8. kidney-transplant-overview.png

- Guide / slot: `guides/kidney-transplant.html`, first figure ("Why Kidney Transplant is Superior to Dialysis"; loads eagerly).
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 x 1536 portrait, unreadable small text).
- Archetype: journey with 4 milestones.
- Visual: a gentle curved teal path across the image with four milestone circles; above the path on the right, a realistic photo-style scene of a Filipino man in his 40s, recovered, walking in a park with his family in daylight. Line icons at each milestone (clipboard; two people for donor; operating light; heart with a check).
- On-image text:
  - Title: `Kidney Transplant: The Best Treatment for Kidney Failure`
  - Milestone 1: `Start evaluation at Stage 4`
  - Milestone 2: `Living or deceased donor`
  - Milestone 3: `Surgery`
  - Milestone 4: `Freedom from dialysis`
  - Side badge: `50 to 70% lower mortality than staying on dialysis`
  - Footer line: `Transplant before dialysis gives the best long-term results.`
- Source sentences: "this is why evaluation should begin at Stage 4." · "Living vs Deceased Donor Transplant" · "50–70% lower mortality Compared to matched dialysis patients" · "Freedom from dialysis" · "Pre-emptive transplantation (before dialysis starts) provides the best long-term outcomes".

## 9. anemia-pathophysiology-cascade.png

- Guide / slot: `guides/anemia-management.html`, Clinicians tab, "Screening & Evaluation".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 square on near-black).
- Archetype: biomedical mechanism figure (organ panel → dashed-box inset → effects), muted clinical palette, white background.
- Visual: left, a semi-realistic kidney with interstitial fibrosis (organ panel). Middle, a dashed rounded box with five numbered mechanism steps stacked, each with a small icon (EPO molecule; liver with hepcidin; cytokine cluster; macrophage holding iron; red cell with shortened timeline). Right, a column of three effect cards. Thin teal arrows left to right.
- On-image text:
  - Title: `Why Anemia Develops in CKD`
  - Left label: `Kidney injury`
  - Steps: `1 Less erythropoietin (EPO)` · `2 Hepcidin rises` · `3 Inflammation (IL-6, TNF-α)` · `4 Iron locked in macrophages` · `5 Shorter red-cell survival`
  - Effects: `Fatigue` · `Heart strain` · `More hospital stays`
- Source sentences (figure caption in the guide): "less EPO, hepcidin locking iron away, inflammation, blocked iron export, and shorter red-cell survival, with the resulting effects on the heart and overall health."
- No AJKD, journal or year credits; no "© 2024" lines.

## 10. anemia-hd-contributors.png

- Guide / slot: `guides/anemia-management.html`, "Dialysis-Specific Anemia Management".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024.
- Archetype: radial diagram.
- Visual: center, a clean realistic hemodialysis machine with a simple blood circuit and dialyzer (light rendering, white background). Around it, six rounded cards with line icons and thin connector lines.
- On-image text:
  - Title: `What Makes Anemia Worse on Hemodialysis`
  - `Blood left in the circuit` / `More if the circuit clots`
  - `Frequent blood tests`
  - `Hidden gut bleeding`
  - `Catheter inflammation`
  - `Inflammatory signals`
  - `Not enough dialysis` / `Kt/V below target`
- Source sentences: figure caption "blood left in the tubing or lost to clotting, repeated lab draws, gut bleeding, catheter-related inflammation, inflammatory cytokines, and reduced red-cell production" · "Circuit losses: a few mL of residual blood each session, and a full circuit (often 150–250 mL) if it clots" · "Kt/V <1.2 → EPO hyporesponsiveness."
- No "Nephrology Educational Visuals" or any other credit except the house attribution.

## 11. anemia-nutrition-infographic.png

- Guide / slot: `guides/anemia-management.html`, "07 · Nutritional Support · Eating for Healthy Blood".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024.
- Archetype: food matrix, three columns.
- Visual: realistic food photography on light cards. Column 1 (green header): lean beef, malunggay leaves, mongo beans, bangus, egg yolk, kangkong. Column 2 (amber header): cup of tea, cup of coffee, glass of milk, antacid tablets. Column 3 (teal header): calamansi halves squeezed over a bowl of mongo.
- On-image text:
  - Title: `Eating for Healthy Blood`
  - Column 1 header: `Iron-rich foods` with item labels `Lean beef` · `Malunggay` · `Mongo` · `Bangus` · `Egg yolk` · `Kangkong`
  - Column 2 header: `Not with iron meals or pills` with labels `Tea` · `Coffee` · `Milk` · `Antacids`
  - Column 3 header: `Add calamansi` / `Vitamin C helps absorb plant iron`
- Source sentences: "Lean beef and pork — heme iron" · "Malunggay (moringa) leaves — high non-heme iron" · "Mongo beans" · "Kangkong — moderate iron" · "Egg yolks" · "Bangus (milkfish)" · "Tea and coffee within 1 hour of iron-rich meals" · "Calcium-rich foods (dairy) taken at the same time as iron supplements" · "Antacids, phosphate binders taken simultaneously with oral iron" · "Squeeze calamansi or dalandan over iron-rich plant foods at mealtime."
- No vitamin C dose numbers on the image.

## 12. hd-modalities-overview.png

- Guide / slot: `guides/hemodialysis-modalities.html`, "How Dialysis Removes Waste — Two Principles", first figure.
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 square with a journal logo and tiny table).
- Archetype: six-card overview grid (3 x 2).
- Visual: six rounded cards, each with one clean realistic object: dialysis machine in a center; dialysis machine with a substitution-fluid bag; compact home machine in a living room; PD bags with a catheter outline over the abdomen; ICU bedside CRRT machine; dialysis machine next to an ICU bed with a clock.
- On-image text:
  - Title: `Six Ways to Do Dialysis`
  - `Conventional hemodialysis` / `In-center, 3 times a week`
  - `Hemodiafiltration (HDF)` / `Adds convection for middle molecules`
  - `Home hemodialysis` / `At home, more often`
  - `Peritoneal dialysis` / `The belly lining is the filter`
  - `CRRT` / `Continuous, in the ICU`
  - `SLED` / `Slower, longer sessions in the ICU`
- Source: guide lede "conventional hemodialysis, hemodiafiltration, home hemodialysis, peritoneal dialysis, CRRT (continuous renal replacement therapy), and SLED (sustained low-efficiency dialysis) — comparing how each one works ... where it is done". Section text: "Conventional Intermittent HD (3×/week) ... used in all Philippine dialysis centers"; SLED "Extended-duration intermittent HD — the bridge between IHD and CRRT"; PD "Using Your Own Membrane".
- No AJKD logo or any journal name.

## 13. hd-diffusion-convection.png

- Guide / slot: `guides/hemodialysis-modalities.html`, same section, second figure.
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024.
- Archetype: side-by-side mechanism comparison.
- Visual: two panels. Left: a vertical semipermeable membrane; blood side with many small solute dots and a few large ones; small dots crossing to the dialysate side down a concentration gradient (teal arrows). Right: same membrane with larger pores; a pressure arrow pushes fluid across, carrying small and middle-sized dots; a replacement-fluid bag drips back into the blood side.
- On-image text:
  - Title: `How Dialysis Clears Waste`
  - Left header: `Diffusion` / `Conventional hemodialysis` / `Clears small molecules: urea, creatinine, potassium`
  - Right header: `Convection` / `Hemodiafiltration (HDF)` / `Also clears middle molecules like β2-microglobulin`
  - Labels: `Blood` · `Membrane` · `Dialysate` · `Pressure` · `Replacement fluid`
- Source sentences: "diffusion (molecules move across a semi-permeable membrane from high to low concentration) and convection (fluid and dissolved molecules are pushed through a membrane by pressure)" · "Diffusion clears small molecules well (urea, creatinine, potassium) but misses middle molecules." · "clearing middle molecules like β2-microglobulin" · "Replacement fluid given IV".
- No "Visual Abstract" label, no journal names.

## 14. ckd-new-agents-overview.png

- Guide / slot: `guides/new-therapeutic-agents-ckd.html`, "Why the Last Five Years Changed Everything".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 square, dark, AJKD logo).
- Archetype: radial diagram, kidney in the center.
- Visual: a large semi-realistic healthy kidney in the center on white; four drug-class cards around it, each with a simple mechanism icon (glucose molecule with a block sign at a tubule; hormone receptor with a shield; gut-and-brain hormone icon with a scale; glomerulus with two blocked receptors).
- On-image text:
  - Title: `New Medicines That Protect the Kidneys`
  - `SGLT2 inhibitors` / `Dapagliflozin, empagliflozin`
  - `Finerenone` / `Non-steroidal MRA`
  - `GLP-1 receptor agonists` / `Semaglutide`
  - `Sparsentan` / `For IgA nephropathy and FSGS`
  - Footer line: `Each one works on a different pathway, so they can be combined.`
- Source sentences: figure caption "SGLT2 ... inhibitors, finerenone, GLP-1 ... receptor agonists, and sparsentan — showing how each one works" · "Dapagliflozin / Empagliflozin" · "Non-steroidal MRA" · "semaglutide" (FLOW trial line) · "Sparsentan Dual ET-A + AT1 blockade IgA nephropathy / FSGS" · "Each new drug class targets a distinct pathway — enabling simultaneous multi-layer kidney protection".
- No trial percentages, no brand names, no journal logo.

## 15. gout-hero.png

- Guide / slot: `guides/gout-uric-acid.html`, first in-body figure ("What is Gout?"); shown at max 600 px wide.
- Aspect: 1:1 square, 2048 x 2048 preferred (at least 1024).
- Archetype: poster card with a central foot illustration and a uric-acid scale.
- Visual: realistic medical illustration of a foot with the big-toe joint glowing soft red and needle-shaped crystals in an inset circle. Below, a horizontal uric acid scale bar (green to red) with three markers.
- On-image text:
  - Title: `Gout and Uric Acid`
  - Subtitle: `Crystals in joints, damage in kidneys`
  - Inset label: `Uric acid crystals`
  - Scale markers: `Below 6.0: target` · `6.8: crystals form` · `Below 5.0 with tophi`
  - Scale unit: `mg/dL`
  - Footer line: `Every CKD patient should have uric acid checked.`
- Source sentences: "kept below 6.0 mg/dL" · "<5.0 Target with visible tophi or frequent flares" · "6.8 Saturation point — crystals form above this level mg/dL" · "Every CKD (chronic kidney disease) patient should have uric acid checked".
- No drug names or doses (the old version showed febuxostat 80 mg), no logo or doctor name.

## 16. dialysis-living-well-overview.png

- Guide / slot: `guides/dialysis-prescription.html`, first figure ("What a Dialysis Prescription Is").
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: editorial photo with four cards (one recipe metaphor).
- Visual: left, a realistic bright in-center hemodialysis scene in the Philippines: a Filipina patient in her 50s in a dialysis chair, smiling slightly, a nurse checking the machine. Right, four cards styled like recipe cards with line icons (pump speed gauge; clock; water drop with minus; filter cartridge).
- On-image text:
  - Title: `Your Dialysis Prescription`
  - Subtitle: `A personal recipe for cleaning your blood`
  - `Blood flow` · `Session time` · `Fluid removal` · `Filter type`
  - Footer line: `Your nephrologist adjusts it as your labs and body change.`
- Source sentences: "Think of your dialysis prescription as a personal recipe for cleaning your blood." · "your prescription specifies how fast blood flows, how long the session runs, how much fluid is removed, and what type of filter is used." · "Your nephrologist adjusts this recipe based on your labs, your weight, how you feel".
- Note: the current alt text ("Living Well With Dialysis — Treatment, Routine, Resilience") and caption describe the old poster; they will be updated to match this image.

## 17. proteins-proteinuria-overview.png

- Guide / slot: `guides/proteins-proteinuria.html`, first figure ("What is Proteinuria?"; loads eagerly).
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: mechanism + action cards.
- Visual: left, a semi-realistic glomerulus cross-section with albumin molecules (small spheres) leaking through the filter into the urinary space, and a clear glass of slightly foamy urine below. Right, three cards with icons (kidney with warning; urine test cup; plate with a modest protein portion).
- On-image text:
  - Title: `Proteinuria: Protein Leaking Into the Urine`
  - Card 1: `A sign and a driver` / `Leaking protein damages the kidney further`
  - Card 2: `Test to confirm` / `Persistent on two tests, weeks apart`
  - Card 3: `The right protein` / `Not too much, not too little`
  - Footer line: `Foamy urine is a clue, but only a urine test confirms it.`
- Source sentences: "Proteinuria means protein leaking into the urine." · "Proteinuria is both a sign of kidney damage and an active driver of further damage" · "Persistent proteinuria detected on two separate tests weeks apart is the clinically significant finding" · "Only a urine test confirms proteinuria." · caption "the right balance protects your kidneys".

## 18. ckd-root-causes-preventable.png

- Guide / slot: `guides/ckd-statistics-philippines.html`, "Leading Causes of Kidney Disease in the Philippines".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: donut chart with callouts.
- Visual: white background; a large clean donut chart, segments exactly proportional: 33.07% red, 30.04% amber, 12.20% teal, 24.69% light gray. Big headline number on the right. Small realistic icons beside labels (BP cuff; glucose meter).
- On-image text:
  - Title: `63% of Kidney Disease in the Philippines Is Preventable`
  - Segment labels: `Hypertension 33.07%` · `Diabetes 30.04%` · `Chronic glomerulonephritis 12.20%` · `Other or unknown 24.69%`
  - Right callout: `63.11%` / `from high blood pressure and diabetes`
  - Footer line: `Control your blood pressure. Know your HbA1c. Check your creatinine.`
  - Source line (small, bottom-left): `Source: Philippine Renal Disease Registry, DOH, March 2025`
- Source sentences: table "Hypertensive Nephrosclerosis 33.07% · Diabetic Nephropathy 30.04% · Chronic Glomerulonephritis 12.20% · Other / Unknown 24.69%" · "Together, hypertension and diabetes account for over 63% of all kidney disease in the Philippines" · caption "Source: Philippine Renal Disease Registry, DOH March 2025." (33.07 + 30.04 = 63.11.)

## 19. ckd-stages-iceberg.png

- Guide / slot: `guides/ckd-statistics-philippines.html`, "Where Are Those 12.94 Million? — CKD by Stage".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: iceberg diagram, LIGHT version.
- Visual: a pale daylight sea scene on a light background: soft sky-blue above, pale aqua water below (no dark ocean). A white-and-ice-blue iceberg with a small tip above the waterline and a large mass below. A stacked stage bar on the left.
- On-image text:
  - Title: `The CKD Iceberg in the Philippines`
  - Above water: `Stages 4 and 5: about 1.5 million` / `Symptoms appear`
  - Below water: `Stages 1 to 3: about 11.4 million` / `No symptoms, found only by testing`
  - Stage bar: `Stage 1 · 4.1M` · `Stage 2 · 3.5M` · `Stage 3a · 2.1M` · `Stage 3b · 1.7M` · `Stage 4 · 0.9M` · `Stage 5 · 0.64M`
  - Footer line: `Estimated 12.94 million Filipinos with CKD`
  - Source line (small): `Estimates: J Med Econ 2025, GBD 2021`
- Source sentences: table "Stage 1 ~4.1M (32%) · Stage 2 ~3.5M (27%) · Stage 3a ~2.1M (16%) · Stage 3b ~1.7M (13%) · Stage 4 ~0.9M (7%) · Stage 5 / ESKD ~0.64M (5%)" (Stages 1–3 sum 11.4M; Stages 4–5 sum 1.54M) · "12.94 million Filipinos" · caption sources "GBD 2021, J Med Econ 2025".

## 20. nsaid-risk-groups.png

- Guide / slot: `guides/nsaid-kidney-injury.html`, "High-Risk Groups Who Should Never Use NSAIDs Without Medical Supervision".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 square, dark).
- Archetype: 6-card warning grid with one red "stop" accent.
- Visual: white background; six rounded cards in a 3 x 2 grid, each with a clean line icon (kidney; dialysis machine; heart; water drop with a sun; older person with a cane; three pills combined). A small red warning triangle in the title row only.
- On-image text:
  - Title: `Who Should Not Take NSAIDs Without a Doctor's Advice`
  - `CKD with eGFR below 60`
  - `On dialysis`
  - `Heart failure`
  - `Dehydration` / `Diarrhea, vomiting, fasting, heat`
  - `Over 70 years old`
  - `ACE inhibitor or ARB plus a diuretic` / `"Triple whammy": AKI in up to 30%`
  - Footer line: `Examples: ibuprofen, mefenamic acid, naproxen, diclofenac.`
- Source sentences: "Any CKD patient with estimated glomerular filtration rate (eGFR) <60 mL/min" · "Dialysis patients" · "Patients with heart failure" · "Dehydrated patients — diarrhea, vomiting, fasting, or heat exposure" · "Elderly patients (>70 years)" · "'triple whammy' combination (ACE/ARB + diuretic + NSAID) causes AKI in up to 30% of patients" · All four example drugs (ibuprofen, mefenamic acid, naproxen, diclofenac) are named in the guide text.
- English only on the image (the old one mixed English and Tagalog).
