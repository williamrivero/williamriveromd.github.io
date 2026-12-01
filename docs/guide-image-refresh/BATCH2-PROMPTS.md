# Guide image refresh: batch 2 prompts (18 generated images + 5 credit swaps + 12 share cards)

December 1, 2026. Replacements for older guide figures on renalcarematters.com (see `INVENTORY-2026-12-01.md`).
Each prompt replaces an existing file, so the FILE NAME must be used exactly (PNG output).

Not regenerated (Pillow edits only, no image model): the four heart-failure-ckd figures and `ckd-understanding-overview.png` keep their artwork; only the old `williamriveromd.com` credit is painted over and redrawn as `© renalcarematters.com`. The share cards in `images/og/` are typeset from the new figures (1200 x 630 JPEG, at most 300 KB).

## House style (applies to EVERY image below; repeat it to the image tool each time)

- Light background only: white #ffffff, off-white #fafafa, soft gray #f3f4f6, light teal tint #eef6f7 or warm cream #f8f5f0. Never a navy, black, charcoal, purple or other dark background, and no dark title or footer bands.
- Typography: clean sans-serif only, Inter for titles and numbers, Manrope or Nunito Sans for labels. No serif, script, condensed display or handwritten fonts.
- Colors: navy #0f1e2e for text and lines, clinical teal #1a6b72 for headings, rules and badges; green #1f7a4d for "safe/helpful", amber #b8860b for "caution", red #b91c1c for "danger". Calm, not saturated.
- Look: premium medical-publication infographic (NEJM / AJKD graphical-abstract calm), rounded cards, generous white space, large readable labels. Not cartoon, not clip-art, not a cluttered Canva poster, no glossy neon, no fake 3D text.
- People, where shown: realistic Filipino patients, families, nurses and doctors in bright, naturally lit Philippine clinic, dialysis-unit or home settings. Every person a different face; no name badges with readable names.
- Text: ONLY the words listed under "On-image text", spelled exactly as written, in American English. No other words, no lorem ipsum, no made-up labels, no extra numbers, no doses, no journal names or logos, no hospital, pharmacy or brand logos, no doctor names, no website names other than the attribution, no QR codes.
- Attribution: exactly `© renalcarematters.com` in small (about 1.5% of image height), 70% opacity navy text, bottom-right corner. Nothing else in the corners.
- No blood pressure target numbers anywhere (several guide pages still carry an older target that is under clinical review).
- After generating, OCR-check every word against the "On-image text" list. Regenerate on any misspelling, missing word, extra word or wrong number.

---

## 1. dkd-pat-04-stages-infographic.png

- Guide / slot: `guides/diabetes-kidneys.html`, "Disease Staging · Stages of Diabetic Kidney Disease".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: five-column stage ladder.
- Visual: five rounded columns left to right, each topped by a small semi-realistic kidney that becomes gradually smaller and more scarred (green, light green, amber, orange, red header chips). Below the columns, one thin arrow labeled with the title of the axis.
- On-image text:
  - Title: `The Stages of Diabetic Kidney Disease`
  - Subtitle: `Staged by kidney function (eGFR) and urine albumin (UACR)`
  - Column 1: `Hyperfiltration` / `eGFR above 125 mL/min` / `UACR normal` / `Control blood pressure and sugar now`
  - Column 2: `Early DKD` / `eGFR 60 to 90 mL/min` / `UACR 30 to 300 mg/g` / `ACE inhibitor or ARB plus an SGLT2 inhibitor`
  - Column 3: `Established DKD` / `eGFR 30 to 60 mL/min` / `UACR above 300 mg/g` / `Adjust medicines, check electrolytes`
  - Column 4: `Advanced DKD` / `eGFR 15 to 29 mL/min` / `Prepare for dialysis or transplant`
  - Column 5: `Kidney failure` / `eGFR below 15 mL/min` / `Dialysis or transplant`
  - Arrow label: `Early care can slow every stage`
- Source sentences: table rows "Hyperfiltration phase > 125 mL/min Normal ... Blood pressure and glucose control critical here." · "Early DKD 60–90 mL/min Microalbuminuria: 30–300 mg/g ... RAAS blockade (ACE/ARB) + SGLT2 inhibitor strongly indicated." · "Established DKD 30–60 mL/min Macroalbuminuria: > 300 mg/g ... Dose-adjust medications; monitor electrolytes" · "Advanced DKD 15–29 mL/min ... Prepare for renal replacement therapy." · "Kidney failure (ESKD) < 15 mL/min ... Dialysis or transplant required."

## 2. dkd-pat-05-monitoring.png

- Guide / slot: `guides/diabetes-kidneys.html`, "Routine Surveillance · What Needs Monitoring — and How Often".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: 8-card schedule grid (4 x 2) with a small photo strip.
- Visual: top-left, a realistic bright photo-style scene of a Filipino man in his 60s with a Filipina nurse drawing blood in a clean clinic. Eight rounded cards, each with a line icon (blood tube; urine cup; HbA1c drop; electrolyte beaker; BP cuff; red cells; bone; lipid droplet), the test name in bold and the interval below in teal.
- On-image text:
  - Title: `What to Check, and How Often`
  - `Creatinine and eGFR` / `Every 3 to 6 months`
  - `Urine albumin (UACR)` / `Every 6 to 12 months`
  - `HbA1c` / `Every 3 months`
  - `Potassium and electrolytes` / `Every 1 to 3 months`
  - `Blood pressure` / `Every visit, plus home checks`
  - `Blood count and iron` / `Every 3 to 6 months from Stage 3`
  - `Calcium, phosphorus, PTH` / `Every 3 to 6 months from Stage 3b`
  - `Cholesterol (lipid panel)` / `Once a year`
  - Footer line: `Missing one check can delay finding a problem that can still be reversed.`
- Source sentences: "Creatinine + eGFR ... Every 3–6 months" · "Urine UACR ... Every 6–12 months" · "HbA1c ... Every 3 months" · "Electrolytes (K, Na, HCO₃) ... Every 1–3 months" · "Blood pressure ... Every visit; home monitoring encouraged" · "CBC + Ferritin/TSAT ... Every 3–6 months (Stage 3+)" · "Calcium, Phosphorus, PTH ... Every 3–6 months (Stage 3b+)" · "Lipid panel + LDL ... Annually" · "Missing even one monitoring cycle can delay detection of potentially reversible deterioration."
- No blood pressure target number.

## 3. dkd-pat-06-medications.png

- Guide / slot: `guides/diabetes-kidneys.html`, "Evidence-Based Pharmacotherapy · Key Medications That Protect Kidneys in Diabetes".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: four-pillar cards around a central kidney.
- Visual: a semi-realistic healthy kidney at center on white, a calm teal shield behind it; four cards (two left, two right) each with a simple mechanism icon (glomerulus with a pressure gauge; tubule with glucose molecules; gut hormone and heart; receptor with a shield). A slim amber note bar at the bottom.
- On-image text:
  - Title: `Medicines That Protect the Kidneys in Diabetes`
  - `ACE inhibitors and ARBs` / `Lower pressure inside the kidney filters and cut protein leak`
  - `SGLT2 inhibitors` / `Slow CKD and protect the heart`
  - `GLP-1 receptor agonists` / `Less protein leak, weight loss, heart protection`
  - `Finerenone` / `Added on for high-risk DKD`
  - Note bar: `Avoid NSAIDs such as ibuprofen and mefenamic acid.`
- Source sentences: "ACE Inhibitors / ARBs ... Reduce intraglomerular pressure ... Cut proteinuria" · "SGLT2 Inhibitor ... Independently proven to slow CKD progression ... Also protects the heart." · "GLP-1 Receptor Agonist ... Reduces proteinuria, promotes weight loss, and provides cardiovascular protection." · "Finerenone ... used add-on to ACE/ARB + SGLT2i for high-risk DKD patients." · "NSAIDs (ibuprofen, mefenamic acid): Avoid entirely".
- No brand names, no percentages, no eGFR cutoffs, no doses.

## 4. dkd-pat-07-targets.png

- Guide / slot: `guides/diabetes-kidneys.html`, "Clinical Targets · Your Goal Numbers".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: dashboard of six target tiles plus one "ask your doctor" tile.
- Visual: right third, a realistic photo-style scene of a Filipina woman in her 50s reviewing a lab sheet with a Filipino doctor at a clinic desk (no readable text on the sheet). Left two-thirds: seven rounded tiles with small line icons, the target in large Inter numerals.
- On-image text:
  - Title: `Your Goal Numbers`
  - Subtitle: `Diabetes and kidney disease`
  - `HbA1c` / `7 to 8%`
  - `LDL cholesterol` / `Below 55 mg/dL`
  - `Urine albumin (UACR)` / `Down by 30% or more`
  - `eGFR trend` / `Stable, or less than 3 mL/min drop a year`
  - `Potassium` / `3.5 to 5.5 mEq/L`
  - `Fasting sugar` / `80 to 130 mg/dL`
  - `Blood pressure` / `Ask your doctor for your personal target`
  - Footer line: `Your doctor will individualize these numbers for you.`
- Source sentences: table "HbA1c 7–8% (CKD patients)" · "LDL cholesterol < 55 mg/dL" · "UACR (urine protein) Reduce by ≥ 30%" · "eGFR trend Stable or <3 mL/min/yr decline" · "Potassium 3.5–5.5 mEq/L" · "Fasting glucose 80–130 mg/dL" · "Your doctor will individualize this for you."
- Deliberately NO blood pressure number (the guide table still says <140/90, which is under review).

## 5. dkd-pat-08-lifestyle-infographic.png

- Guide / slot: `guides/diabetes-kidneys.html`, "Non-Pharmacologic Management · Lifestyle Strategies That Protect Kidneys".
- Aspect: 3:2 landscape, 1536 x 1024.
- Archetype: six habit cards plus a Filipino food strip.
- Visual: six rounded cards in a 3 x 2 grid, each with a realistic small photo (plate of brown rice with sayote and ampalaya; grilled bangus with egg whites; salt shaker and soy sauce crossed out lightly; Filipino couple brisk-walking in a park at morning; bathroom scale; crossed-out cigarette). Bottom strip of five realistic food photos on light cards.
- On-image text:
  - Title: `Everyday Habits That Protect Your Kidneys`
  - `Better carbs` / `Brown rice, kamote, sayote, ampalaya`
  - `The right protein` / `0.6 to 0.8 g/kg a day before dialysis`
  - `Less salt` / `Under 2,000 mg sodium a day, about 1 teaspoon of salt`
  - `Move more` / `150 minutes a week`
  - `Healthy weight` / `Losing 5 to 10% helps sugar, blood pressure and protein leak`
  - `No smoking, less alcohol`
  - Food strip labels: `Ampalaya` · `Sayote` · `Bangus` · `Kangkong` · `Egg whites`
- Source sentences: "Choose complex, low-glycemic carbohydrates — brown rice, kamote, sayote, ampalaya." · "Pre-dialysis CKD: target 0.6–0.8 g/kg/day." · "Limit to <2,000 mg/day (about 1 teaspoon of salt)." · "150 minutes per week of moderate activity" · "A 5–10% reduction in body weight significantly improves HbA1c, blood pressure, and proteinuria" · "Stop smoking, limit alcohol" · food list "Ampalaya ... Sayote ... Bangus (milkfish) / tilapia ... Kangkong / pechay ... Egg whites".

## 6. dkd-pat-09-redflags.png

- Guide / slot: `guides/diabetes-kidneys.html`, "Emergency Warning Signs · When to Seek Immediate Medical Attention".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1122 x 1402 portrait with a website footer band).
- Archetype: 10-item warning grid (5 x 2) with one red accent.
- Visual: white background; ten rounded cards with clean red-and-navy line icons (glucose meter high; glucose meter low; empty urine cup; lungs; heart with irregular ECG; swollen ankle; drowsy face; BP cuff; weak arm; vomiting). A small red warning triangle in the title row only.
- On-image text:
  - Title: `Go to the ER or Call Your Doctor Now`
  - Subtitle: `Warning signs in diabetic kidney disease`
  - `Blood sugar above 300 mg/dL with vomiting`
  - `Blood sugar below 60 mg/dL, especially with confusion`
  - `Little or no urine`
  - `Severe shortness of breath at rest`
  - `Chest pain or irregular heartbeat`
  - `Sudden, severe swelling`
  - `Confusion or hard to wake up`
  - `Blood pressure above 180/110 mmHg`
  - `Muscle weakness (high potassium)`
  - `Fruity breath with vomiting`
- Source sentences: "Blood sugar above 300 mg/dL with nausea/vomiting" · "Blood sugar below 60 mg/dL (especially with confusion)" · "Sudden decrease or absence of urine output" · "Severe shortness of breath at rest" · "Chest pain or irregular heartbeat" · "Sudden, severe swelling of face, legs, or abdomen" · "Confusion, drowsiness, or inability to wake up" · "Blood pressure above 180/110 mmHg" · "Muscle weakness or paralysis (high potassium sign)" · "Fruity breath with vomiting (possible DKA)". (180/110 is the guide's emergency threshold, not a treatment target.)

## 7. anemia-causes-infographic.png

- Guide / slot: `guides/anemia-management.html`, "02 · Etiology · Common Causes of Anemia".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 square with a navy band).
- Archetype: six-card grid (3 x 2) with a light summary bar.
- Visual: six rounded cards, each with one clean semi-realistic object (red blood drop with small red cells; kidney with a faint EPO arrow to a bone; DNA strand with a large immature red cell; macrophage holding iron; hemoglobin chains; pill bottle). A light teal summary bar below with three linked chips.
- On-image text:
  - Title: `Common Causes of Anemia`
  - `Iron deficiency` / `Blood loss, low intake or poor absorption`
  - `Low EPO from CKD` / `Failing kidneys make too little erythropoietin`
  - `B12 or folate deficiency` / `Large, immature red cells`
  - `Anemia of chronic disease` / `Inflammation traps iron through hepcidin`
  - `Thalassemia` / `Inherited; common in the Philippines`
  - `Medicines` / `Some can slow red cell production`
  - Summary bar: `In CKD, anemia is usually multifactorial:` chips `EPO deficiency` + `Iron deficiency` + `Inflammation`
- Source sentences: "Iron deficiency ... Blood loss ..., poor dietary intake, or poor absorption" · "Failing kidneys produce insufficient erythropoietin" · "B12 / Folate deficiency ... large, immature cells (megaloblastic anemia)" · "Inflammation ... sequesters iron and suppresses erythropoiesis via hepcidin" · "Thalassemia ... Genetic disorder ... Common in Southeast Asia including the Philippines" · "Medication-related ... can suppress red cell production or cause hemolysis" · "Most CKD anemia is multifactorial ... EPO deficiency + iron deficiency + chronic inflammation".
- No drug names on the image.

## 8. anemia-diagnosis-infographic.png

- Guide / slot: `guides/anemia-management.html`, "04 · Workup · Diagnosing and Classifying Anemia".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024.
- Archetype: two-panel classifier.
- Visual: left panel "1", three rows each with a blood tube and red cells drawn small, normal or large. Right panel "2", two cards with a tube and a marrow icon. Light teal note bar at the bottom.
- On-image text:
  - Title: `Diagnosing Anemia in CKD`
  - Panel 1 header: `1. Red cell size (MCV)`
  - `Microcytic, below 80 fL` / `Iron deficiency, thalassemia`
  - `Normocytic, 80 to 100 fL` / `CKD, chronic disease, mixed`
  - `Macrocytic, above 100 fL` / `B12 or folate deficiency`
  - Panel 2 header: `2. Iron studies (ferritin and TSAT)`
  - `Systemic iron deficiency` / `Circulating AND stored iron are low`
  - `Iron-restricted erythropoiesis` / `Not enough iron reaches the marrow despite adequate stores`
  - Note bar: `Ferritin and TSAT are imperfect: ferritin also rises with inflammation.`
- Source sentences: "<80 fL = microcytic (iron deficiency, thalassemia); >100 fL = macrocytic (B12/folate deficiency); 80–100 = normocytic (CKD, chronic disease, mixed)" · "Systemic iron deficiency means both circulating iron AND stored iron are low. Iron-restricted erythropoiesis means there is not enough circulating iron reaching the marrow despite apparently adequate stores" · "They are imperfect (ferritin also rises with inflammation)".

## 9. anemia-hif-phi-mechanism.png

- Guide / slot: `guides/anemia-management.html`, Clinicians tab, "HIF Prolyl Hydroxylase Inhibitor (HIF-PHI) Therapy".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024.
- Archetype: biomedical mechanism figure (left-to-right flow), muted clinical palette, white background.
- Visual: left, a kidney cell with a PHD enzyme (teal blob) tagging HIF-α for breakdown (dashed). Center, an oral tablet labeled HIF-PHI blocking PHD (red block symbol), HIF-α stabilized entering the nucleus. Right, three effect cards with arrows converging on a small cluster of red blood cells.
- On-image text:
  - Title: `How HIF-PHI Tablets Work`
  - Step 1: `Normally, PHD enzymes break down HIF`
  - Step 2: `HIF-PHI blocks PHD`
  - Step 3: `HIF is stabilized and switches on genes`
  - Effect 1: `More of the body's own EPO`
  - Effect 2: `Better iron absorption (DMT1, ferroportin)`
  - Effect 3: `Lower hepcidin`
  - Outcome: `More red blood cells`
  - Footer line: `An ESA is generally used first. Do not combine an ESA and a HIF-PHI.`
- Source sentences: "HIF-PHIs inhibit prolyl hydroxylase domain (PHD) enzymes, preventing HIFα degradation." · "transcription of EPO ..., iron absorption genes (DMT1, ferroportin)" · fig-desc "raises the body's own EPO, improves iron absorption, and lowers hepcidin, leading to more red blood cells" · "an ESA is generally suggested before a hypoxia-inducible factor prolyl hydroxylase inhibitor (HIF-PHI)" · "Do not combine an ESA and a HIF-PHI."
- No drug names, no doses.

## 10. ckd-mistake1-stop-meds.png

- Guide / slot: `guides/ckd-top5-mistakes.html`, Mistake 1.
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 square, dark purple/black, serif quote).
- Archetype: three-panel explainer.
- Visual: three light cards. Card 1: a calm semi-realistic kidney with tiny faint scars and a "mute" icon. Card 2: a Filipino man in his 50s at home taking a pill with water, smiling. Card 3: a Filipina patient talking with a doctor in a clinic.
- On-image text:
  - Title: `Mistake 1: Stopping Your CKD Medicines`
  - Card 1: `The damage is silent` / `Kidneys have no pain receptors`
  - Card 2: `Feeling well means they are working` / `Not proof you no longer need them`
  - Card 3: `Side effects or cost?` / `Tell your doctor before stopping`
  - Footer line: `Generic substitutes and patient assistance programs exist.`
- Source sentences: "Your kidneys have no pain receptors." · "Feeling well is the treatment working, not evidence the treatment is no longer needed." · "If you feel a medication is unnecessary, ask your nephrologist before stopping" · "If you cannot afford a medication, tell your doctor. Generic substitutes, PCSO assistance, and pharmaceutical patient programs exist."

## 11. ckd-mistake2-protein.png

- Guide / slot: `guides/ckd-top5-mistakes.html`, Mistake 2.
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current square has a serif title and the doctor-name logo).
- Archetype: before/after split.
- Visual: left card (amber header): a modest Filipino plate with a small fish fillet, one egg and rice. Right card (teal header): a larger plate with a bigger fish fillet, two eggs and chicken breast, a dialysis chair softly in the background. A teal arrow between them.
- On-image text:
  - Title: `Mistake 2: The Wrong Protein at the Wrong Stage`
  - Left header: `Before dialysis` / `0.6 to 0.8 g/kg a day` / `Less protein slows kidney decline`
  - Right header: `On dialysis` / `1.0 to 1.2 g/kg a day (hemodialysis)` / `1.2 to 1.5 g/kg a day (PD)` / `Each hemodialysis session removes 6 to 12 g of amino acids`
  - Arrow label: `Starting dialysis changes the rule`
  - Footer line: `Protein-energy wasting is the leading nutritional cause of death on dialysis.`
- Source sentences: "Dietary protein restriction (0.6–0.8 g/kg/day) reduces the uremic burden and measurably slows GFR decline." · "Every hemodialysis session removes 6–12 grams of amino acids" · "(1.0–1.2 g/kg/day for HD; 1.2–1.5 g/kg/day for PD)" · "protein-energy wasting (PEW), the leading nutritional cause of death in dialysis patients".

## 12. ckd-mistake3-nephrotoxins.png

- Guide / slot: `guides/ckd-top5-mistakes.html`, Mistake 3.
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current square has the doctor-name logo, serif title and brand names).
- Archetype: three danger columns plus a safer-choice chip.
- Visual: three light cards with a thin red top rule: blister pack of generic white tablets (no brand); dried herbs and a cup of herbal tea; an IV bag on a pole. A small green chip at the bottom left.
- On-image text:
  - Title: `Mistake 3: NSAIDs, Herbals and IV Glutathione`
  - Column 1: `NSAID pain relievers` / `Mefenamic acid, ibuprofen` / `Kidney injury within 24 to 72 hours`
  - Column 2: `Herbal supplements` / `Aristolochic acid, star fruit, tawatawa` / `"Natural" does not mean safe`
  - Column 3: `IV glutathione and whitening drips` / `High-dose IV vitamin C turns into oxalate` / `Can block and injure the kidney tubules`
  - Green chip: `For pain, ask about paracetamol`
  - Footer line: `Always tell your nephrologist or pharmacist about any pain medicine, supplement or drip.`
- Source sentences: "NSAIDs (mefenamic acid, ibuprofen) Acute kidney injury within 24–72 hours." · "Aristolochic acid (some Chinese herbs), star fruit (carambola), tawatawa ... 'Natural' does not mean safe for damaged kidneys." · "Extremely high-dose IV vitamin C metabolizes to oxalate — causing oxalate nephropathy and acute tubular obstruction." · "Paracetamol (acetaminophen) ... The first choice for pain and fever in all CKD stages." · "Always tell your nephrologist or pharmacist about any pain medicine you take".
- No brand names, no doses.

## 13. ckd-mistake4-skip-dialysis.png

- Guide / slot: `guides/ckd-top5-mistakes.html`, Mistake 4.
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current square has the doctor-name header and a serif title).
- Archetype: horizontal timeline, green to red.
- Visual: a clean timeline bar from green to amber to red with three milestone circles; under each, a small icon (rising potassium tube; ECG with peaked T-waves and a scale; lungs with fluid). Bottom-left, a small realistic photo of an empty dialysis chair in a bright Philippine unit.
- On-image text:
  - Title: `Mistake 4: Skipping or Shortening Dialysis`
  - Subtitle: `What happens after a missed session`
  - `0 to 12 hours` / `Potassium rises 0.3 to 0.5 mEq/L`
  - `12 to 36 hours` / `Potassium 5.5 to 6.0; peaked T-waves` / `Fluid builds 0.5 to 1 kg a day`
  - `36 to 48 hours` / `Potassium may reach 6.5 to 7.0` / `Fluid in the lungs; risk of a fatal heart rhythm`
  - Bottom card: `Cutting 30 to 60 minutes each time adds up to a missed session within 2 weeks.`
- Source sentences: "Hours 0–12: Potassium rises 0.3–0.5 mEq/L." · "Hours 12–36: Potassium reaches 5.5–6.0 ... peaked T-waves ... Fluid accumulates: 0.5–1 kg/day." · "Hours 36–48: Potassium may reach 6.5–7.0. Risk of fatal ventricular fibrillation. Fluid overload causes pulmonary edema" · "Shortened sessions (cutting 30–60 minutes): Over a 2-week period, the cumulative under-clearance ... is equivalent to missing one full session."

## 14. ckd-mistake5-skip-followup.png

- Guide / slot: `guides/ckd-top5-mistakes.html`, Mistake 5.
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current square has the doctor-name logo, a serif title and a BP target).
- Archetype: 9-tile grid plus a callout.
- Visual: left two-thirds, nine small rounded tiles (3 x 3) with line icons (kidney; urine cup; lightning; bone; red cell; bicarbonate beaker; parathyroid gland; calcium crystal; BP cuff). Right third, a realistic photo-style scene of a Filipina in her 40s at a clinic reception holding a lab request, and below it a teal callout card.
- On-image text:
  - Title: `Mistake 5: Skipping Follow-Up and Lab Checks`
  - Tiles: `eGFR` · `UACR` · `Potassium` · `Phosphorus` · `Hemoglobin` · `Bicarbonate` · `PTH` · `Calcium` · `Blood pressure`
  - Callout: `Symptoms usually appear only when eGFR falls below 15.`
  - Footer line: `Know your eGFR, your blood pressure target and your protein target.`
- Source sentences: schedule "eGFR and urine albumin/creatinine ratio (UACR). BP check at every visit." · "eGFR, UACR, potassium, phosphorus, hemoglobin, bicarbonate" · "plus PTH, calcium, phosphorus" · "Uremic symptoms ... typically appear only when eGFR falls below 15 mL/min" · "Every CKD patient should know three numbers by heart: their eGFR, their blood pressure target, and their protein target."
- No blood pressure number (the guide text still says <130/80, under review).

## 15. iron-hero.png

- Guide / slot: `guides/understanding-iron.html`, first figure in "What Does Iron Do in Your Body?"; shown at max 600 px wide.
- Aspect: 1:1 square, 2048 x 2048 preferred (at least 1024).
- Archetype: journey poster.
- Visual: a gentle curved path across the image linking five realistic illustrations: Filipino iron-rich foods (malunggay, mongo, lean beef, bangus) → small intestine (duodenum) → transferrin carrier with iron spheres → bone marrow → red blood cells. A small light inset card at the bottom about CKD with a hepcidin "lock" icon.
- On-image text:
  - Title: `Iron: Fueling Every Red Cell`
  - Path labels: `Food` · `Gut absorbs it` · `Transferrin carries it` · `Bone marrow uses it` · `Red cells carry oxygen`
  - Inset: `In CKD, hepcidin traps iron in storage`
- Source sentences: "Iron is the mineral at the center of hemoglobin — the protein in red blood cells that carries oxygen" · alt/iron cycle "food → duodenum → transferrin → bone marrow → red blood cells" · "in chronic kidney disease (CKD), hepcidin traps iron in storage even when ferritin appears normal".
- No serif fonts, no credit pill other than the house attribution.

## 16. transplant-allograft-failure-overview.png

- Guide / slot: `guides/kidney-transplant.html`, "Complications · Understanding Rejection".
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 x 1536 portrait with tiny text and the doctor's name).
- Archetype: three cause cards plus a "call now" panel.
- Visual: left two-thirds, three rounded cards each with a semi-realistic transplanted kidney in the lower right abdomen icon (T-cells near kidney; antibodies on small vessels; slow scarring). Right third, a red-bordered checklist card with a phone icon and a realistic small photo of a Filipino man in his 40s calling on his mobile phone at home.
- On-image text:
  - Title: `Transplant Rejection: Know the Warning Signs`
  - Card 1: `Acute rejection` / `Days to months after transplant` / `About 90% reversed if caught early`
  - Card 2: `Antibody-mediated rejection` / `Leading cause of late graft loss`
  - Card 3: `Chronic allograft nephropathy` / `Slow scarring over years`
  - Panel header: `Call your transplant team now`
  - `Creatinine 20 to 30% above your baseline`
  - `Less urine than usual`
  - `Fever above 38°C`
  - `Pain or swelling over the transplant`
  - `New foamy urine`
  - `Any medicine missed for more than 24 hours`
- Source sentences: "Acute rejection Occurs days to months after transplant ... Reversal rate ~90% if caught early." · "AMR is the leading cause of late graft loss" · "Chronic allograft nephropathy Slow, progressive fibrosis and tubular atrophy over years" · "Rising creatinine above your personal baseline by more than 20–30% · New reduction in urine output · Fever above 38°C · Pain or swelling over the transplant site (lower right abdomen) · Foamy urine (new proteinuria ...) · Any medication missed for more than 24 hours".
- No drug names.

## 17. pd-overview-infographic.png

- Guide / slot: `guides/peritoneal-dialysis-ckd.html`, first figure in "What is Peritoneal Dialysis?" (loads eagerly).
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 x 1536 portrait, tiny text, doctor credit).
- Archetype: mechanism + cycle + two options + warning card.
- Visual: left, a clean semi-realistic abdominal cross-section with a soft Tenckhoff catheter entering the lower abdomen and dialysate in the peritoneal cavity, the peritoneum highlighted in teal. Center, a three-step circular cycle with bag icons. Right, two cards: a Filipina at home doing a manual exchange in daylight; a bedside cycler machine at night. Bottom right, a small red-bordered warning card.
- On-image text:
  - Title: `Peritoneal Dialysis: Dialysis at Home`
  - Cross-section labels: `Peritoneum: your natural filter` · `Catheter` · `Dialysate`
  - Cycle: `1 Fill` · `2 Dwell` · `3 Drain`
  - Card 1: `CAPD` / `3 to 5 exchanges a day, by hand`
  - Card 2: `APD` / `A cycler machine does exchanges overnight`
  - Warning card: `Go to the hospital if:` / `Cloudy dialysate` / `Belly pain or fever` / `Redness or pus at the exit site`
- Source sentences: "The peritoneum ... acts as a natural filter." · "dialysate ... introduced into the abdomen through a soft catheter" · "(1) Fresh dialysate fills the abdomen → (2) ... dwell period → (3) Used fluid is drained" · "CAPD: 3–5 exchanges/day by hand. APD: automated exchanges at night while you sleep." · "Cloudy or milky dialysate — PERITONITIS until proven otherwise · Abdominal pain, fever, chills · Exit site redness, pus, or warmth".

## 18. dialysis-fluid-management-overview.png

- Guide / slot: `guides/fluid-management-dialysis.html`, first figure in "Why Fluid Builds Up Between Sessions" (loads eagerly).
- Aspect: CHANGE to 3:2 landscape, 1536 x 1024 (current 1024 x 1536 portrait, tiny text, doctor credit).
- Archetype: week strip + four cards.
- Visual: top, a clean Monday-to-Sunday strip with water drops that grow between sessions and the biggest stack over Saturday–Sunday (amber/red), small "HD" chips on Mon, Wed, Fri. Below, four cards with icons (scale; heart; lungs; low-BP gauge with cramp). Right side, a realistic photo-style scene of a Filipino man in his 60s stepping on a scale in a bright dialysis unit while a Filipina nurse watches.
- On-image text:
  - Title: `Fluid Between Dialysis Sessions`
  - Week strip: `Mon` `Tue` `Wed` `Thu` `Fri` `Sat` `Sun` and chips `HD` (three times) and the label `The weekend gap is the riskiest time`
  - Card 1: `2 to 4 kg` / `Average gain between sessions`
  - Card 2: `Dry weight` / `Your weight with no extra fluid`
  - Card 3: `Too much fluid` / `Strains the heart and can flood the lungs`
  - Card 4: `Removed too fast` / `Cramps, dizziness and low blood pressure`
  - Footer line: `Sudden breathlessness or not being able to lie flat is an emergency.`
- Source sentences: "The average Filipino dialysis patient gains 2–4 kg between sessions." · "The 2–3 day weekend gap produces the most dangerous fluid accumulation." · "Your dry weight ... the weight at which ... your body carries no excess fluid." · "it pressurizes blood vessels, overloads the heart, and can flood the lungs" · "Removing too much fluid too fast ... causes intradialytic hypotension — a BP crash that triggers cramps, dizziness, and vomiting" · "pulmonary edema ... Symptoms: sudden breathlessness, inability to lie flat ... This is a medical emergency".
- No fluid-allowance formula or number on the image (allowances are set per patient).

---

## Credit-only edits (Pillow, no regeneration)

| File | Guide | Change |
|---|---|---|
| `heart-failure-ckd-hero.png` | heart-failure-ckd | williamriveromd.com logo + text (bottom right) painted over; `© renalcarematters.com` redrawn |
| `heart-failure-ckd-cardiorenal-types.png` | heart-failure-ckd | same |
| `heart-failure-ckd-four-pillars.png` | heart-failure-ckd | same |
| `heart-failure-ckd-md-np-thresholds.png` | heart-failure-ckd | same |
| `ckd-understanding-overview.png` | understanding-ckd | navy `© williamriveromd.com` pill replaced by a navy `© renalcarematters.com` pill |

## Share cards (typeset, 1200 x 630 JPEG, at most 300 KB)

Built in Pillow from the new figures: light background, the figure on the right, the guide's own title in Inter on the left, `© renalcarematters.com` bottom right. Cards: `og/hypertension-ckd-overview.jpg`, `og/da-hero.jpg`, `og/phosphorus-ckd-overview-infographic.jpg`, `og/potassium-hyperkalemia-overview.jpg`, `og/kidney-transplant-overview.jpg`, `og/dialysis-living-well-overview.jpg`, `og/proteins-proteinuria-overview.jpg`, `og/iron-hero.jpg`, `og/pd-overview-infographic.jpg`, `og/dialysis-fluid-management-overview.jpg`; credit swap on `og/heart-failure-ckd-og.jpg` and `og/understanding-ckd-og.jpg`.

---

## Results (December 1, 2026)

- All 18 images generated in Codex (built-in image tool); audit in `~/Downloads/Guide Image Refresh Dec 1/batch2/AUDIT.md`. 17 landscapes at 1536 x 1024, `iron-hero.png` at 1254 x 1254 (the tool's largest square). Codex rejected six drafts (an unrelated first draft from a parsing error; an extra "K" on dkd-pat-07; extra "Zzz" on dkd-pat-09; dark panel bands on anemia-diagnosis; extra step and molecule labels twice on anemia-hif-phi).
- Every final image re-checked at full size against its On-image text list: spelling, numbers, light background, sans-serif type, bottom-right credit, no names or logos, no blood pressure target. One retouch: a small gray speck above the "s" of "star fruit" on `ckd-mistake3-nephrotoxins.png` was painted out in Pillow.
- Placement as in batch 1: `images/<name>.png` (Pillow-optimized), `.webp` q82 where the guide uses one, `images/resp/<name>-800.webp` q78 where the guide uses one; `?v=2` on src/srcset, new width/height and srcset widths, new alt text and figure description, and a `fig-abbrevs` list where the new picture shows acronyms.
