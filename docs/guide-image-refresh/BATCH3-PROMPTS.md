# Guide image refresh: batch 3 prompts (30 images)

December 1, 2026. Replacements for older guide figures on renalcarematters.com (see `INVENTORY-2026-12-01.md`).
Scope: the dengue guide set (15 figures; the vignette hero is already current), the alcohol, stem-cell and microbiome
sets, and the five dark obesity figures. Each prompt replaces an existing file, so the FILE NAME must be used exactly
(PNG output). Every image is 3:2 landscape, 1536 x 1024.

## House style (applies to EVERY image below; repeat it to the image tool each time)

- Light background only: white #ffffff, off-white #fafafa, soft gray #f3f4f6, light teal tint #eef6f7 or warm cream #f8f5f0. Never a navy, black, charcoal, purple or other dark background, and no dark title or footer bands.
- Typography: clean sans-serif only, Inter for titles and numbers, Manrope or Nunito Sans for labels. No serif, script, condensed display or handwritten fonts.
- Colors: navy #0f1e2e for text and lines, clinical teal #1a6b72 for headings, rules and badges; green #1f7a4d for "safe/helpful", amber #b8860b for "caution", red #b91c1c for "danger". Calm, not saturated.
- Look: premium medical-publication infographic (NEJM / AJKD graphical-abstract calm), rounded cards, generous white space, large readable labels. Not cartoon, not clip-art, not a cluttered Canva poster, no glossy neon, no fake 3D text, no glowing or fiery kidneys.
- People, where shown: realistic Filipino patients, families, nurses and doctors in bright, naturally lit Philippine clinic, hospital-ward or home settings. Every person a different face; no name badges with readable names.
- Text: ONLY the words listed under "On-image text", spelled exactly as written, in American English. No other words, no lorem ipsum, no made-up labels, no extra numbers, no doses, no drug brand names, no prices, no journal names or logos, no hospital, pharmacy, beverage or brand logos, no doctor names, no website names other than the attribution, no QR codes, no "For Patients" or "For Clinicians" badges.
- Attribution: exactly `© renalcarematters.com` in small (about 1.5% of image height), 70% opacity navy text, bottom-right corner. Nothing else in the corners.
- No blood pressure target numbers anywhere.
- After generating, OCR-check every word against the "On-image text" list. Regenerate on any misspelling, missing word, extra word or wrong number.

Dengue rule: every number on a dengue image is quoted from the guide, which follows the WHO (2025) and DOH phase framework.
No IV fluid volumes or infusion rates and no drug doses appear on any dengue image (they stay in the guide text).

---

## Dengue (`guides/dengue-aki-kidney.html`)

### 1. dengue-aki-hero.png

- Slot: first patient figure under "What Is Dengue-Associated AKI?" (shown at max 600 px wide).
- Archetype: overview poster, title block plus four cards plus a stat strip.
- Visual: left third, a realistic bright photo-style scene of a Filipina mother sitting beside her feverish teenage son in a clean Philippine hospital ward, a nurse checking a urine collection bottle (no readable labels). Right two-thirds: four rounded cards with line icons (calendar showing days 4 to 6; urine cup with a drop; tablet with a green check and a crossed-out tablet; hospital bed with a kidney). A light teal stat strip at the bottom.
- On-image text:
  - Title: `Dengue and Your Kidneys`
  - Subtitle: `Watch the urine and the creatinine, not only the platelets`
  - Card 1: `Days 4 to 6` / `Kidney risk peaks in the critical phase`
  - Card 2: `Watch urine output` / `Less urine can be the first sign`
  - Card 3: `Paracetamol only for fever` / `No mefenamic acid, ibuprofen or aspirin`
  - Card 4: `CKD plus dengue` / `Means hospital care`
  - Stat strip: `About 8% of people hospitalized with dengue develop acute kidney injury`
- Source sentences: "4–6 Days into illness when kidney risk peaks (critical phase)" · "What to watch: Urine output and color." · "Paracetamol (Biogesic, Tempra, Tylenol) is the only safe fever reducer in dengue." · Drugs to avoid: mefenamic acid, ibuprofen, aspirin · "Non-negotiable rule: CKD + dengue = hospitalization" · "acute kidney injury (AKI) occurs in approximately 8% of dengue hospitalizations".

### 2. dengue-clin-hero.png

- Slot: clinician overview figure under "What Is Dengue-Associated AKI?".
- Archetype: clinician graphical abstract, five tiles around a central kidney.
- Visual: center, a semi-realistic healthy kidney with a small Aedes mosquito outline above it, on white. Five rounded tiles (two left, two right, one bottom center) with line icons (three-branch tree; balance scale with a drop; pill pause symbol with potassium "K" in a circle; muscle fiber with a dark urine cup; dialysis machine).
- On-image text:
  - Title: `Dengue-Associated AKI: Clinical Evaluation and Management`
  - Tile 1: `Three AKI phenotypes` / `Pre-renal, intrinsic renal, post-renal`
  - Tile 2: `The fluid tightrope` / `Too little starves the kidney; too much floods the lungs`
  - Tile 3: `CKD modifications` / `Hold ACE inhibitors, ARBs and loop diuretics in the critical phase; check potassium every 6 to 8 hours`
  - Tile 4: `Rhabdomyolysis` / `Check CPK when myalgia is severe or urine is dark`
  - Tile 5: `Dialysis` / `CRRT if unstable; intermittent HD if stable`
- Source sentences: "Three distinct AKI phenotypes in dengue" (Pre-renal / Intrinsic renal / Post-renal) · "Fluid restriction worsens pre-renal AKI ... more fluid leaks into the pleural space and abdomen, risking pulmonary edema" · "ACEi ... and ARBs should be held during the dengue critical phase in CKD patients." · "Loop diuretics should be suspended during the critical phase" · "Every 6–8 hours during critical phase: Point-of-care K+" · "Consider it in any dengue patient with disproportionate myalgia ... or cola/tea-colored urine." · "CRRT — Preferred in Hemodynamic Instability" · "Intermittent HD — Standard in Stable AKI".

### 3. dengue-aki-01-overview.png

- Slot: first figure after the four stat cards.
- Archetype: stat panel plus a two-column contrast.
- Visual: left half, a light outline map of the Philippines with soft teal shading and a small realistic Aedes mosquito; three large stat tiles beside it. Right half, a contrast card: left column a blood tube with platelets icon, right column a kidney with a urine cup; a teal arrow between them.
- On-image text:
  - Title: `Dengue and the Kidneys`
  - Stat 1: `100,000 to 200,000` / `dengue cases a year in the Philippines`
  - Stat 2: `About 8%` / `of dengue hospitalizations develop AKI`
  - Stat 3: `3 to 14%` / `of those with AKI need dialysis`
  - Contrast card left: `Everyone watches the platelet count`
  - Contrast card right: `Also watch creatinine and urine output`
  - Footer line: `Kidney risk peaks on days 4 to 6 of the illness.`
- Source sentences: "the DOH ... records 100,000–200,000 cases annually" · "acute kidney injury (AKI) occurs in approximately 8% of dengue hospitalizations" · "Among those who develop AKI, 3–14% require dialysis support." · "You were told to watch your platelet count. Nobody told you to watch your creatinine." · "4–6 Days into illness when kidney risk peaks".

### 4. dengue-aki-02-mechanisms.png

- Slot: end of "How Dengue Damages the Kidneys — Multiple Pathways".
- Archetype: five-pathway mechanism figure around a central kidney.
- Visual: center, a semi-realistic kidney cross-section on white. Five numbered cards around it, each with a small clean illustration (virus particles entering a tubule cell; antibody-antigen complexes in a glomerulus; leaky capillary with fluid escaping; muscle fiber releasing myoglobin; macrophage engulfing a blood cell with small cytokine dots).
- On-image text:
  - Title: `How Dengue Damages the Kidneys`
  - `1 Direct viral invasion` / `The virus infects kidney cells`
  - `2 Immune complex deposition` / `Inflamed filters leak protein and blood`
  - `3 Capillary leak` / `Plasma escapes; the kidneys lose blood flow` / `Most common, most reversible`
  - `4 Rhabdomyolysis` / `Muscle breakdown releases myoglobin`
  - `5 HLH` / `An overactive immune "cytokine storm"`
  - Footer line: `More than one pathway can act in the same patient.`
- Source sentences: "All four DENV ... serotypes ... can directly infect the cells lining the kidney tubules" · "complexes ... deposit in the glomeruli ... proteinuria ..., hematuria" · "The most common and most reversible mechanism ... starving the kidneys of blood flow" · "As muscle cells break down, they release myoglobin" · "Hemophagocytic Lymphohistiocytosis (HLH) ... a 'cytokine storm'" · "more than one can operate in the same patient at the same time".

### 5. dengue-aki-03-fluid-paradox.png

- Slot: "The Fluid Paradox — The Central Challenge of Dengue".
- Archetype: two-sided paradox split with a tightrope bar.
- Visual: one central realistic figure of a Filipino man in a hospital bed seen softly from the side; left half shows a blood vessel with few red cells and a thirsty-looking kidney (amber); right half shows fluid pooling around the lungs and in the abdomen (blue-teal). Along the bottom, a thin tightrope line with a small balance icon and two red end markers.
- On-image text:
  - Title: `The Dengue Fluid Paradox`
  - Left header: `Inside the blood vessels: depleted` / `The kidneys see dehydration`
  - Right header: `Outside the vessels: overloaded` / `Fluid around the lungs, in the belly and in tissues`
  - Tightrope left end: `Too little fluid harms the kidneys`
  - Tightrope right end: `Too much fluid floods the lungs`
  - Footer line: `This is why dengue fluids must be supervised in hospital.`
- Source sentences: "Inside the Blood Vessels: Depleted ... The kidneys see this as dehydration" · "Outside the Blood Vessels: Overloaded ... pleural space ..., the peritoneal cavity ..., and soft tissues" · "Fluid restriction worsens pre-renal AKI." · "risking pulmonary edema and respiratory failure" · "This paradox is why dengue fluid management must be supervised in hospital."

### 6. dengue-aki-04-phase-timeline.png

- Slot: "The Dengue Disease Phases — When Does the Kidney Get Hit?".
- Archetype: three-phase timeline with risk bar.
- Visual: a horizontal day ruler (day 1 to day 10) with three phase blocks (light amber, red, light teal). Above each block, a small semi-realistic icon (thermometer; leaking capillary with a falling platelet arrow; lungs with a drop). A thin risk curve peaking in the middle block. A narrow red bracket over part of the middle block.
- On-image text:
  - Title: `The Three Phases of Dengue`
  - Phase 1: `Febrile` / `Days 1 to 3` / `Kidney risk: low to moderate` / `Watch urine output and color`
  - Phase 2: `Critical` / `Days 4 to 6` / `Kidney risk: highest` / `Platelets fall; creatinine may rise silently`
  - Phase 3: `Recovery` / `Days 7 to 10` / `Kidney risk: moderate` / `Leaked fluid returns; watch for breathlessness`
  - Bracket label: `Most AKI occurs in a 24 to 48 hour window`
- Source sentences: "Phase 1 · Febrile Days 1–3 Renal risk: Low–Moderate ... What to watch: Urine output and color." · "Phase 2 · Critical Days 4–6 Renal risk: HIGHEST ... the platelet count nadirs — but creatinine may be rising silently" · "Phase 3 · Recovery Days 7–10 Renal risk: Moderate ... Leaked third-space fluid reabsorbs ... What to watch: Breathlessness" · "This 24–48 hour window is when most AKI events occur."

### 7. dengue-aki-05-compare-fevers.png

- Slot: "Dengue vs. Leptospirosis vs. Other Rainy Season Fevers" (current file is 1448 x 1086; change to 3:2).
- Archetype: three-column comparison table with row icons.
- Visual: three column headers with small realistic icons (Aedes mosquito; flooded street with a rat silhouette; person coughing into an elbow). Six rows with thin dividers and small line icons at the left (house/exposure; eye; blood drop; "K" in a circle; kidney; magnifier). Amber note bar at the bottom.
- On-image text:
  - Title: `Dengue, Leptospirosis or Another Fever?`
  - Column headers: `Dengue` · `Leptospirosis` · `Other viral fever`
  - Row `Exposure`: `Daytime mosquito bite` · `Floodwater or rat urine` · `Person to person`
  - Row `Eyes`: `Pain behind the eyes` · `Bloodshot eyes, no discharge` · `Mild redness`
  - Row `Platelets`: `Fall steadily; lowest on days 4 to 6` · `Mildly low` · `Normal or mildly low`
  - Row `Potassium`: `May rise or fall` · `Often low` · `Usually normal`
  - Row `Kidneys`: `Several pathways` · `Often severe and sudden` · `Rarely affected`
  - Row `Key clue`: `NS1 test positive on days 1 to 5; severe muscle and bone pain` · `Flood exposure with bloodshot eyes` · `Cough and colds`
  - Note bar: `After typhoon flooding, a person can have dengue and leptospirosis at the same time.`
- Source sentences: table rows "Mosquito bite (Aedes aegypti), daytime / Floodwater, rat urine contact / Respiratory droplets, person-to-person" · "Retro-orbital pain / Conjunctival suffusion (bloodshot, no discharge) / Mild redness" · "Progressive thrombocytopenia — platelet nadir days 4–6 / Mild thrombocytopenia possible / Normal or mildly low" · "May rise ... or fall / Hypokalemia common / Usually normal" · "Pre-renal ..., direct viral, immune-mediated, rhabdo / AKI often severe and sudden / Rare; mild if present" · "NS1 ... antigen + (days 1–5); severe myalgia, bone pain / Flood exposure + conjunctival suffusion + hypokalemia / Respiratory symptoms predominate" · "a patient can have dengue AND leptospirosis simultaneously".

### 8. dengue-aki-06-ckd-risk.png

- Slot: "Special Danger: CKD Patients with Dengue".
- Archetype: four risk cards plus a stage ladder plus a rule bar.
- Visual: top row, a stage ladder of four small semi-realistic kidneys (healthy, CKD stage 3, stage 4, kidney failure) with amber to red arrows between them. Below, four rounded cards with line icons (kidney with a low gauge; "K" in a circle with three arrows; pill pause symbol; diuretic tablet with a drop). Bottom, a red-bordered rule bar with a hospital icon.
- On-image text:
  - Title: `Dengue Is More Dangerous with CKD`
  - Ladder labels: `Stage 3 can fall to stage 4 or 5` · `Stage 4 can tip into dialysis`
  - Card 1: `Less kidney reserve` / `Small insults cause big injury`
  - Card 2: `Potassium triple threat` / `Weak kidneys, cell breakdown and muscle breakdown`
  - Card 3: `ACE inhibitors and ARBs` / `May need a supervised pause`
  - Card 4: `Diuretics` / `Can drain blood volume during capillary leak`
  - Rule bar: `CKD plus dengue = hospitalization`
- Source sentences: "can push a CKD Stage 3 patient into Stage 4–5, or a Stage 4 patient into dialysis dependency" · "Reduced renal reserve — small insults cause big injury" · "Hyperkalemia risk: triple threat ... cell lysis ... and myoglobin-driven rhabdomyolysis" · "a temporary 'RAAS ... drug holiday' under medical supervision may be necessary" · "Continuing diuretics while capillary leak is removing intravascular fluid" · "Non-negotiable rule: CKD + dengue = hospitalization".

### 9. dengue-aki-07-red-flags-card.png

- Slot: "When to Go to the ER — Red Flags" (current file 1122 x 1402 portrait; change to 3:2).
- Archetype: three-zone warning card, 10 items.
- Visual: three horizontal bands with light tints (pale red, pale amber, pale gray-teal), each holding rounded item cards with clean line icons (empty urine cup; drop of blood; lungs with cold hand; confused face; blood tube; abdomen; vomiting face; kidney; IV bag; dark urine cup with a muscle).
- On-image text:
  - Title: `Dengue Red Flags: When to Go to the ER`
  - Red band header: `Go to the ER now`
    - `No urine for 6 hours or more`
    - `Bleeding: black stools, vomiting blood, gums that keep bleeding`
    - `Fast breathing with cold, clammy hands and feet`
    - `Confusion or extreme restlessness`
  - Amber band header: `Needs hospital care`
    - `Platelet count below 100,000`
    - `Severe belly pain`
    - `Vomiting that keeps down no fluids`
  - Gray band header: `Lower threshold`
    - `Any dengue with known CKD`
    - `Urine not improving 2 to 4 hours after IV fluids`
    - `Severe muscle pain with dark urine`
  - Footer line: `Days 4 to 6 carry the highest kidney risk. Do not wait until morning.`
- Source sentences: "No urine for 6+ hours" · "Black tarry stools ..., vomiting blood, gum bleeding that doesn't stop" · "Breathlessness at rest or fast breathing plus cold, clammy hands and feet" · "Altered consciousness or extreme restlessness" · "Platelet < 100,000 on any CBC ... Hospitalization for monitoring is indicated" · "Severe abdominal pain" · "If vomiting prevents you from keeping down any oral fluids" · "Any dengue + baseline CKD" · "urine output is not improving after 2–4 hours" · "Extreme muscle pain with dark urine" · "Do not wait for the next morning's clinic slot."

### 10. dengue-aki-08-labs..png

- Slot: "Lab Tests — What to Expect and Why They Matter" (file name keeps its double dot).
- Archetype: lab panel grid, 9 tiles, one highlighted, plus a speech bubble.
- Visual: nine rounded tiles in a 3 x 3 grid, each with a small realistic tube or cup icon; the creatinine tile has a teal border and a small "key test" ribbon shape (no text in the ribbon). Right side, a realistic photo-style scene of a Filipina daughter speaking with a doctor at a hospital bedside, with a speech bubble.
- On-image text:
  - Title: `Dengue Lab Tests: What They Show`
  - `CBC with platelets` / `Platelets fall; a rising hematocrit means plasma is leaking`
  - `Creatinine and BUN` / `Order with every dengue admission`
  - `Potassium` / `May rise or fall; check daily`
  - `NS1 antigen` / `Best early test, days 1 to 5`
  - `Dengue IgM and IgG` / `IgM positive from day 5`
  - `CPK` / `Above 1,000 U/L in rhabdomyolysis`
  - `Urinalysis` / `Protein, blood, casts or myoglobin`
  - `Hematocrit trend` / `The trend matters more than one value`
  - `Liver enzymes (AST, ALT)` / `Raised in dengue hepatitis`
  - Speech bubble: `"Doctor, pwede po bang may creatinine sa mga blood tests?"`
- Source sentences: lab table rows ("Thrombocytopenia ..., hemoconcentration (rising Hct reflects plasma leakage)" · "CRITICAL Order with every dengue admission" · "May rise ... or fall ... Monitor daily" · "Positive Days 1–5 ... Best early confirmatory test" · "IgM positive from Day 5 onward" · "Elevated > 1000 U/L in rhabdomyolysis" · "Proteinuria, hematuria (RBCs), granular casts ..., myoglobin" · "Trend is more important than a single value" · "Elevated in dengue hepatitis") · request line quoted verbatim from the guide.

### 11. dengue-clin-01-kdigo-phenotype-tree.png

- Slot: clinician "AKI Classification in Dengue — KDIGO Staging Applied".
- Archetype: decision tree, one root to three phenotype columns.
- Visual: a root box at top with a small creatinine tube icon, three branches down to three column cards (teal, amber, gray), each with a tiny kidney icon showing the site (blood flow arrow; tubule; ureter). A slim amber note bar at the bottom.
- On-image text:
  - Title: `Dengue AKI: Three Phenotypes`
  - Root: `Creatinine rising in dengue`
  - Column 1: `Pre-renal` / `Capillary leak, low kidney perfusion` / `Critical phase, days 4 to 6` / `FENa below 1%; urine sodium below 20 mEq/L` / `Usually reverses in 24 to 72 hours with careful volume`
  - Column 2: `Intrinsic renal` / `Viral tubular injury, immune complex GN, rhabdomyolysis-ATN` / `FENa above 1%; tubular casts` / `2 to 6 weeks for rhabdomyolysis-ATN; months for GN`
  - Column 3: `Post-renal` / `Retroperitoneal hematoma (rare)` / `Ultrasound: hydronephrosis` / `Excellent if relieved promptly`
  - Note bar: `Mixed phenotypes are common: order CPK and urinalysis in all dengue AKI.`
- Source sentences: phenotype table rows (Pre-renal: "Capillary leak → intravascular depletion → reduced renal perfusion · Critical phase (Days 4–6) · FENa ... <1%; urine Na <20 mEq/L · typically reverses within 24–72h of adequate resuscitation"; Intrinsic: "Direct DENV tubular injury; immune complex GN; rhabdomyolysis-ATN · FENa >1%; tubular casts · 2–6 weeks for rhabdo-ATN; months for immune GN"; Post-renal: "Retroperitoneal hematoma causing ureteral obstruction (rare) · hydronephrosis · Excellent if obstruction relieved promptly") · "Mixed phenotype is common — order CPK and urinalysis in all dengue AKI".

### 12. dengue-clin-02-fluid-algorithm.png

- Slot: clinician "Fluid Management Algorithm — The Dengue-AKI Tightrope". Deliberately no bolus volumes or infusion rates on the image.
- Archetype: three-column phase flowchart with a CKD rail.
- Visual: three columns (light amber, light red, light teal) with stacked step boxes and arrows; a decision diamond in the middle column; a slim purple-gray CKD rail running under all three columns.
- On-image text:
  - Title: `Dengue-AKI Fluid Management by Phase`
  - Column 1 header: `Febrile, days 1 to 3`
    - `Oral fluids if tolerated and urine output stays above 0.5 mL/kg/hr`
    - `IV access if vomiting or warning signs`
  - Column 2 header: `Critical, days 4 to 6`
    - `Isotonic crystalloid in small boluses`
    - `Reassess BP, pulse, urine output and hematocrit`
    - Diamond: `Urine output 0.5 mL/kg/hr or more?`
    - Yes branch: `Reduce to maintenance; reassess every 2 hours`
    - No branch: `Repeat bolus, then consider colloid`
    - Red box: `Hematocrit still rising with worsening AKI: urgent senior review`
  - Column 3 header: `Recovery, days 7 to 10`
    - `Reduce IV fluids as hematocrit falls`
    - `Avoid loop diuretics unless pulmonary edema is confirmed`
    - `Creatinine still rising: nephrology consult`
  - CKD rail: `CKD: IV access at presentation · smaller boluses · urine output 0.3 mL/kg/hr acceptable · potassium every 6 hours`
- Source sentences: "Oral rehydration is sufficient if the patient can tolerate PO and maintain UO ... >0.5 mL/kg/hr. IV access is not mandatory unless vomiting or warning signs." · "Step 1: Isotonic crystalloid ... Reassess BP, pulse, UO, Hct." · "Step 2: If UO ≥0.5 mL/kg/hr and Hct stabilizing: reduce to ... maintenance. Re-assess every 2 hours." · "Step 3: If UO <0.5 ... repeat bolus ... consider colloid" · "Danger signal: Hct continuing to rise despite fluids + worsening AKI ... Urgent senior review." · "Reduce IV fluids proactively as Hct falls" · "Avoid loop diuretics unless pulmonary edema is confirmed" · "If creatinine continues to rise in the recovery phase ... nephrology consult warranted." · "CKD patients: IV access at presentation" · "CKD modification: Start bolus at 3–5 mL/kg (not 10–20 mL/kg). UO target ≥0.3 mL/kg/hr acceptable. K+ monitoring every 6 hours."

### 13. dengue-clin-03-ckd-protocol-card.png

- Slot: clinician "Dengue + CKD — Modified Management Protocol". No doses.
- Archetype: two-panel protocol card.
- Visual: left panel, a medicine-hold timeline across three phase chips (febrile, critical, recovery) with four drug-class rows and small pause/stop/play symbols. Right panel, a three-step potassium ladder rising from amber to red, each step with a small ECG or tube icon.
- On-image text:
  - Title: `Dengue with CKD: Modified Protocol`
  - Left panel header: `Medicine holds`
    - `ACE inhibitors and ARBs` / `Hold in the critical phase; resume when creatinine is near baseline and the patient is stable`
    - `Loop diuretics` / `Suspend in the critical phase; resume only for overload with breathing difficulty`
    - `NSAIDs` / `Avoid`
    - `Potassium-sparing agents` / `Suspend if potassium is above 5.5`
  - Right panel header: `Potassium action ladder (mEq/L)`
    - `Above 5.5` / `Restrict dietary potassium; repeat in 4 hours`
    - `Above 6.0` / `IV calcium gluconate, sodium bicarbonate, insulin with dextrose; consider nephrology`
    - `Above 6.5 or ECG changes` / `Emergency dialysis evaluation`
  - Footer line: `Check potassium every 6 to 8 hours in the critical phase. Document every hold and its resumption plan.`
- Source sentences: "ACEi ... and ARBs should be held during the dengue critical phase ... Resumption should be considered once creatinine returns to near-baseline and the patient is hemodynamically stable" · "Loop diuretics should be suspended during the critical phase ... Resume only in the recovery phase if fluid overload with respiratory compromise occurs." · NSAIDs contraindicated (Drugs to Avoid) · ">5.5 mEq/L: restrict dietary K+, suspend K+-sparing agents, repeat in 4 hours" · ">6.0 mEq/L: calcium gluconate IV, sodium bicarbonate, insulin/dextrose. Consider nephrology consult." · ">6.5 mEq/L or ECG ... changes: emergency dialysis evaluation." · "Every 6–8 hours during critical phase: Point-of-care K+" · "Document the hold and resumption plan clearly."

### 14. dengue-clin-04-rhabdo-pathway.png

- Slot: clinician "Rhabdomyolysis Recognition and Management in Dengue".
- Archetype: suspicion card, CPK ladder, management steps.
- Visual: left, a "when to suspect" card with a muscle icon and three urine cups from pale to tea to cola color. Center, a three-step CPK ladder rising amber to red. Right, three management step cards with icons (IV bag; urine pH strip; dialysis machine).
- On-image text:
  - Title: `Rhabdomyolysis in Dengue`
  - Suspect card header: `Suspect it when`
    - `Muscle pain is out of proportion`
    - `Creatinine rises more than volume loss explains`
    - `Urine is tea- or cola-colored`
  - Ladder header: `CPK (U/L)`
    - `Above 1,000` / `Rhabdomyolysis confirmed`
    - `Above 5,000` / `Significant AKI risk`
    - `Above 15,000 to 20,000` / `High risk of dialysis-dependent AKI`
  - Step 1: `Aggressive hydration` / `Urine output target 200 to 300 mL/hr until urine clears` / `Balance against capillary leak`
  - Step 2: `Alkalization` / `Urine pH above 6.5`
  - Step 3: `Dialysis` / `Creatinine still rising, high potassium, acidosis or oliguria despite fluids`
  - Footer line: `Tubular recovery usually takes 1 to 3 weeks.`
- Source sentences: "Consider it in any dengue patient with disproportionate myalgia, creatinine elevation unexplained by volume depletion alone, or cola/tea-colored urine." · "CPK >1000 U/L: rhabdomyolysis confirmed. CPK >5000 U/L: significant AKI risk. CPK >15,000–20,000 U/L: high risk of dialysis-dependent AKI." · "Target urine output of 200–300 mL/hr until urine clears ... balance against capillary leak phase." · "Sodium bicarbonate infusion (target urine pH >6.5)" · "If creatinine continues to rise despite aggressive hydration, or if hyperkalemia, acidosis, or oliguria develops despite adequate fluids → HD ... or CRRT ... indicated. Expected duration: 1–3 weeks before tubular regeneration."

### 15. dengue-clin-05-dialysis-matrix.png

- Slot: clinician "Dialysis Indications and Modality Choice in Dengue AKI".
- Archetype: indications card plus three modality cards plus a reassurance bar.
- Visual: left, a red-bordered card with four indication rows and small icons (lungs; ECG; pH strip; brain). Right, three modality cards stacked (realistic small renderings of a CRRT machine at an ICU bedside, a hemodialysis machine, a peritoneal dialysis bag), with a small blood-pressure-gauge icon on the first two. A light green reassurance bar at the bottom.
- On-image text:
  - Title: `Dialysis in Dengue AKI`
  - Indications header: `Start dialysis urgently for any one`
    - `Pulmonary edema with SpO2 below 92% on room air`
    - `Potassium above 6.5 mEq/L or ECG changes`
    - `pH below 7.1 or bicarbonate below 10 despite treatment`
    - `Uremic encephalopathy or pericarditis`
  - Modality 1: `CRRT` / `Preferred in shock or unstable blood pressure`
  - Modality 2: `Intermittent HD` / `Standard when stable: 3 to 4 hours daily or every 48 hours`
  - Modality 3: `Peritoneal dialysis` / `Last resort only: ascites, low platelets and bleeding risk`
  - Reassurance bar: `Most patients recover kidney function and are off dialysis within 2 to 4 weeks.`
- Source sentences: "Fluid overload causing respiratory compromise (pulmonary edema, SpO₂ <92% on room air)" · "Hyperkalemia K+ >6.5 mEq/L or with ECG changes" · "Severe metabolic acidosis pH <7.1 or HCO₃ <10 mEq/L refractory to bicarbonate" · "Uremic encephalopathy or pericarditis" · "Dengue shock syndrome with AKI requiring dialysis is best managed with CRRT" · "standard intermittent HD 3–4 hours daily or every 48 hours is appropriate" · "PD should be reserved for settings where neither HD nor CRRT is available ... ascites ... thrombocytopenia increases the risk of intra-abdominal hemorrhage" · "The overwhelming majority ... will recover kidney function and be dialysis-free within 2–4 weeks."

---

## Alcohol (`guides/alcohol-ckd.html`)

### 16. alcohol-ckd-hero.png

- Slot: first figure under the hero, before the section pills (currently a dim 1024 square photo).
- Archetype: realistic editorial photograph, NO TEXT except the attribution.
- Visual: a bright, naturally lit Filipino home dining area in daytime. A Filipino man in his late 50s with glasses sits at a wooden table reviewing a lab result sheet (no readable text) with his wife; his adult daughter sets down a glass of water beside him; a closed amber beer bottle stands pushed slightly aside. Warm, hopeful, not staged; white and wood tones, soft window light.
- On-image text: none (only `© renalcarematters.com`).

### 17. alcohol-ckd-standard-drinks.png

- Slot: "The Honest Numbers" (currently a dark 1024 square photo with no text).
- Archetype: standard-drink comparison chart.
- Visual: white background; six realistic, unbranded drinks in a row on a light wooden shelf line (plain brown beer bottle; tall brown beer bottle; large 1-liter bottle; small shot glass of clear liquor; small glass of amber rice wine; red wine glass). Under each, a card with its serving and a row of filled teal circles showing standard drinks (partial circles allowed). No labels on bottles.
- On-image text:
  - Title: `One Standard Drink = 14 g of Pure Alcohol`
  - Card 1: `Beer, 330 mL bottle, 5%` / `About 0.9 drink`
  - Card 2: `Strong beer, 500 mL bottle, 6.9%` / `About 1.9 drinks`
  - Card 3: `Strong beer, 1 liter, 6.9%` / `About 3.9 drinks`
  - Card 4: `Rum, whisky or lambanog, 30 mL shot` / `About 0.7 to 0.8 drink`
  - Card 5: `Basi, tapuy or rice wine, 200 mL glass` / `About 1.6 drinks`
  - Card 6: `Red wine, 150 mL glass` / `1 drink`
- Source sentences: "One standard drink = 14 g of pure ethanol." · table rows "330 mL bottle | 5.0% | 13 g | ~0.9" · "500 mL bottle | 6.9% | 27 g | ~1.9" · "1000 mL | 6.9% | 55 g | ~3.9" · "Tanduay ... 30 mL shot | 40% | 9.5 g | ~0.7" · "Lambanog | 30 mL shot | 40–45% | 10–11 g | ~0.8" · "Whisky / brandy | 30 mL shot | 40% | ~0.7" · "Basi / tapuy / rice wine | 200 mL glass | ~14% | 22 g | ~1.6" · "Red wine | 150 mL glass | 12% | 14 g | 1.0". Brand names deliberately left off.

### 18. alcohol-ckd-drug-interactions.png

- Slot: "Drug Interactions You Need to Know" (currently an untitled 1024 square photo).
- Archetype: six interaction cards around a glass.
- Visual: center, a realistic clear glass with ice and a little amber liquid on a light countertop. Six rounded cards around it (two red-topped "Top risk", four amber-topped "Caution"), each with a simple line icon (pill with a lactate drop; tablet with a kidney; drop of blood; glucose meter low at night with a moon; standing person feeling dizzy; liver).
- On-image text:
  - Title: `Alcohol and Your Kidney Medicines`
  - Card 1 (red): `Metformin` / `With eGFR below 45: risk of lactic acidosis`
  - Card 2 (red): `NSAIDs for a hangover` / `A top cause of preventable kidney injury` / `Use paracetamol instead`
  - Card 3 (amber): `Warfarin and other blood thinners` / `Bleeding or clotting risk swings`
  - Card 4 (amber): `Sulfonylureas and insulin` / `Severe low blood sugar 6 to 12 hours later`
  - Card 5 (amber): `Blood pressure medicines` / `Dizziness and fainting on standing`
  - Card 6 (amber): `Statins and paracetamol` / `More strain on the liver`
- Source sentences: "Metformin + alcohol + eGFR < 45 ... Lactic acidosis." · "Alcohol + NSAIDs ... A top-3 cause of preventable acute kidney injury ... Use paracetamol ... instead." · "Warfarin / DOACs ... swing your ... INR up (more bleeding risk) or down (more clot risk)" · "sulfonylurea ... or insulin → severe nocturnal hypoglycemia 6–12 hours later" · "ACE inhibitors / ARBs / BP combinations ... orthostatic hypotension — getting up ... and fainting" · "Statins / paracetamol ... metabolized by the same liver enzymes ... higher transaminase rise risk". No doses.

### 19. alcohol-ckd-replacement.png

- Slot: "Practical Strategies to Cut Back".
- Archetype: realistic editorial photograph, NO TEXT except the attribution.
- Visual: three Filipino friends in their 40s laughing together on a bright veranda in late-afternoon daylight, sharing non-alcoholic drinks: glasses of calamansi soda with ice, a cup of kape barako, and a fresh buko with a straw; a plate of grilled fish and fresh vegetables on the table. Green garden behind them, natural light, no bottles of alcohol.
- On-image text: none (only `© renalcarematters.com`).
- Source sentence (figure description): "friends enjoying non-alcoholic drinks like calamansi soda, kape barako, and buko".

---

## Stem cells (`guides/stem-cells-ckd.html`)

### 20. stem-cells-ckd-overview.png

- Slot: first figure, "Why This Guide Exists" (current file is dark and its source line names journals).
- Archetype: three-card explainer with an evidence ladder.
- Visual: left, a clean semi-realistic mesenchymal stem cell (soft lavender cell with processes) beside a kidney. Center, a four-step evidence ladder (lab and animal studies, Phase 1, Phase 2, Phase 3) with the first three steps teal and the top step a dashed outline. Right, a red-bordered card with a crossed-out kidney-regrowth icon.
- On-image text:
  - Title: `Stem Cells and Kidney Disease: What the Evidence Shows`
  - Card 1: `What stem cells are` / `Cells that can renew themselves and become other cell types`
  - Ladder labels: `Lab and animal studies` · `Phase 1` · `Phase 2` · `Phase 3: not yet done for CKD`
  - Card 2 caption under the ladder: `Where research is now`
  - Card 3: `Not yet possible` / `Reversing CKD, replacing lost nephrons or ending the need for dialysis`
  - Footer line: `No stem cell therapy for CKD has regulatory approval.`
- Source sentences: "Undifferentiated cells with the ability to self-renew and differentiate into specialized cell types." · "Phase 1–2 clinical trials for CKD ... Promising in animal models ... No Phase 3 trial has demonstrated clinical benefit sufficient for approval." · "Reversing established CKD, replacing lost nephrons, eliminating the need for dialysis, or curing ESKD" · "no stem cell therapy for CKD has completed Phase 3 trials or received regulatory approval".

### 21. stem-cells-science.png

- Slot: "How Stem Cells Work — and Why Kidneys Are Difficult" (the current file is an unrelated "kidney superpowers" poster with a serif title).
- Archetype: biomedical mechanism figure, left-to-right.
- Visual: left, four small cell icons in a column (embryonic, iPSC, mesenchymal highlighted, renal progenitor). Center, a mesenchymal stem cell releasing small signal vesicles toward a kidney section with inflamed (red) and scarred (gray) areas fading to calmer tissue. Right, a single nephron (glomerulus plus tubule) with a lock icon on the glomerulus.
- On-image text:
  - Title: `How Stem Cells May Help, and Why Kidneys Are Hard to Repair`
  - Column labels: `Embryonic` · `iPSC` · `Mesenchymal (MSC)` · `Renal progenitor`
  - MSC callout: `Most studied for CKD`
  - Center effects: `Less inflammation` · `Slower scarring` · `Protective signals`
  - Right card: `About 1 million nephrons per kidney` / `Lost nephrons cannot be regrown`
  - Footer line: `MSCs may calm and protect the kidney. They do not rebuild it.`
- Source sentences: types list "Embryonic (ESC) · Induced iPSC · Mesenchymal (MSC) · Renal Progenitor" · "MSC ... are the most studied type for kidney disease, primarily because of their anti-inflammatory and anti-fibrotic properties — not because they regenerate new nephrons." · "reduce inflammation within the kidney, slow the progression of fibrosis (scarring), and produce protective signaling molecules" · "A single human kidney contains approximately 1 million nephrons ... Once nephrons are lost to CKD, the body cannot regenerate them." · "they are not the same as 'reversing kidney damage' or 'regrowing your kidney.'"

### 22. stem-cells-myths.png

- Slot: "Common Claims — Separated from the Evidence" (current file mixes Tagalog and English and shows a cost claim).
- Archetype: six claim rows with verdict chips.
- Visual: six rounded rows; left a quoted claim in navy, center a verdict chip (red FALSE, amber PARTLY TRUE, gray CAUTION), right the short fact with a small line icon (kidney; dialysis machine; flame of inflammation; IV bag; scale of justice; group of people).
- On-image text:
  - Title: `Stem Cell Claims vs. the Evidence`
  - Row 1: `"Stem cells can regenerate your kidneys and reverse CKD."` / chip `FALSE` / `Lost nephrons cannot be regenerated`
  - Row 2: `"This treatment can eliminate the need for dialysis."` / chip `FALSE` / `Only a transplant restores function in kidney failure`
  - Row 3: `"Stem cells reduce inflammation and slow kidney disease."` / chip `PARTLY TRUE` / `In animals, yes; not yet shown in human trials`
  - Row 4: `"It is completely safe because they are your own cells."` / chip `FALSE` / `Infusion reactions, lung clots and infections occur`
  - Row 5: `"Doctors are hiding stem cell therapy."` / chip `FALSE` / `The trial evidence is simply not there yet`
  - Row 6: `"I've seen patients improve."` / chip `CAUTION` / `Stories are not controlled trials`
- Source sentences: the six claims and verdicts in "Common Claims" (FALSE, FALSE, PARTIALLY TRUE, FALSE, FALSE, CAUTION) · "the nephron — cannot be regenerated once lost" · "The only definitive treatment that restores meaningful kidney function in ESKD is kidney transplantation." · "In laboratory and animal studies, yes ... In humans, this has not yet been reliably demonstrated" · "infusion reactions ...; pulmonary embolism ...; immunosuppression leading to opportunistic infections" · "the clinical trial evidence is not yet sufficient" · "Science requires controlled comparison — not testimonials."

---

## Microbiome (`guides/microbiome-probiotics-health.html`)

### 23. microbiome-what-gut-health.png

- Slot: "What Is the Microbiome?" (current file near-black).
- Archetype: healthy-versus-dysbiosis split with a gut-kidney link.
- Visual: left, a clean semi-realistic colon segment with diverse soft-colored bacteria (green card); center, the same segment with fewer kinds of bacteria and a leaky wall (amber card); right, a kidney with small toxin dots arriving from the gut by a thin arrow (red-outlined card). A light strip of six small function icons at the bottom.
- On-image text:
  - Title: `Your Gut Microbiome`
  - Subtitle: `38 trillion microorganisms that work with your body`
  - Left card: `Healthy and diverse` / `Makes short-chain fatty acids, supports immunity, protects the kidneys`
  - Center card: `Dysbiosis` / `Fewer kinds of bacteria; harmful ones crowd in`
  - Right card: `The gut-kidney link` / `More uremic toxins and inflammation in CKD`
  - Function strip: `Digests fiber` · `Makes vitamins` · `Trains immunity` · `Guards the gut wall` · `Processes medicines` · `Makes brain messengers`
- Source sentences: "Your gut microbiome contains 38 trillion microorganisms" · "A healthy, diverse microbiome produces SCFAs, supports immunity, and protects kidney function. Dysbiosis increases uremic toxin production and systemic inflammation" · "When the microbiome loses diversity or beneficial species are crowded out by harmful ones, it is called dysbiosis." · "Digests dietary fiber ... Synthesizes vitamins B12, K2, and folate · Trains and regulates the immune system · Maintains gut wall integrity · Metabolizes medications and toxins · Produces neurotransmitters".

### 24. microbiome-biotics-toolbox.png

- Slot: end of "Probiotics" (current file near-black, serif title).
- Archetype: four-quadrant toolbox.
- Visual: four rounded cards in a row, each with one clean illustration (live rod-shaped bacteria; fiber foods: oats, banana, onion, garlic; bacteria resting on a fiber strand; small molecules released from inactive bacteria). A light teal bar below.
- On-image text:
  - Title: `The Biotics Toolbox`
  - Card 1: `Probiotics` / `Add live beneficial microbes`
  - Card 2: `Prebiotics` / `Feed the good bacteria you already have`
  - Card 3: `Synbiotics` / `Probiotics plus their food, together`
  - Card 4: `Postbiotics` / `Helpful compounds, no live bacteria`
  - Bar: `All four have roles in CKD care. Ask your doctor before starting any supplement.`
- Source sentences: "probiotics add beneficial organisms, prebiotics feed them, synbiotics combine both for synergistic effect, and postbiotics deliver bioactive compounds without live bacteria. All four have roles in CKD management." · "prebiotics modify your existing microbiome rather than adding foreign organisms" · "Always inform your physician of all supplement[s]". No brand names, no strains, no doses.

### 25. microbiome-phage-ckd.png

- Slot: start of "Biotics in CKD — Evidence and Protocol".
- Archetype: upstream pathway with two intervention points.
- Visual: a left-to-right flow: gut (bacteria eating protein) → toxin molecules (indoxyl sulfate, p-cresyl sulfate) entering the blood → kidney under strain. Above the gut, two green intervention badges (fiber and biotics; a precise bacteriophage targeting one bacterium). Below the kidney, a dialysis machine icon drawn faded with a small note.
- On-image text:
  - Title: `Biotics in CKD: Working Upstream`
  - Flow labels: `Gut bacteria` · `Uremic toxins: indoxyl sulfate, p-cresyl sulfate` · `Kidneys`
  - Badge 1: `Fiber and biotics` / `Lower toxin production in the gut`
  - Badge 2: `Phage therapy` / `Targets one bacterial species; still research`
  - Note under the dialysis icon: `Dialysis removes these protein-bound toxins poorly`
  - Footer line: `Start at the gut, not only at the dialysis machine.`
- Source sentences: "Biotics work upstream of dialysis — reducing toxin production at the gut level rather than trying to remove albumin-bound toxins from the blood. Phage therapy represents the next frontier: precision elimination of specific toxin-producing bacterial species." · "Bacteriophages are viruses that infect only specific bacterial strains" · "This is still primarily research" · indoxyl sulfate and p-cresol named in the biotics table. No brand names or doses.

---

## Obesity (`guides/obesity-ckd.html`)

### 26. obesity-ckd-pathophys-mechanisms-clinician.png

- Slot: clinician "How obesity drives CKD — three converging mechanisms." (current file near-black).
- Archetype: three pathways converging on one glomerulus.
- Visual: three horizontal lanes (teal, amber, purple-gray) on the left, each with 2 to 3 small step boxes and icons (adipose tissue; fatty liver; belly fat with insulin key), all arrows converging on a central semi-realistic glomerulus with a pressure gauge. Right, a teal card with three therapy chips.
- On-image text:
  - Title: `How Obesity Drives CKD: Three Converging Pathways`
  - Lane 1: `Hyperfiltration` / `RAAS and sympathetic activation, adipokines` / `Obesity-related glomerulopathy`
  - Lane 2: `MASLD and MASH` / `Inflammation, endothelial dysfunction` / `Proteinuria and CKD progression`
  - Lane 3: `Metabolic syndrome` / `Hypertension, dyslipidemia, high uric acid, insulin resistance` / `Mild proteinuria, slow eGFR decline`
  - Center label: `Intraglomerular hypertension`
  - Therapy card header: `One shared target`
  - Chips: `ACE inhibitor or ARB` · `SGLT2 inhibitor` · `GLP-1 RA`
- Source sentences: "RAAS activation, sympathetic nervous system upregulation, and direct adipokine signalling ... obesity-related glomerulopathy (ORG)" · "MASLD ... and its inflammatory form MASH ... independent risk factors for CKD progression and incident proteinuria, mediated by systemic inflammation, hepato-renal endothelial dysfunction" · "central adiposity, hypertension, dyslipidaemia, hyperuricaemia, and dysglycaemia ... mild proteinuria, slowly declining eGFR" · "Obesity, type 2 diabetes, and hypertension all converge on intraglomerular hypertension — the same final common pathway that ... (ACEi)/... (ARBs), SGLT2i, and now GLP-1 RAs all target." (American spelling used on the image.)

### 27. obesity-ckd-glp1-semaglutide-filipino-patient.png

- Slot: "Weight-loss medications and the GLP-1 revolution." (current file is dark and shows brand packs and peso prices).
- Archetype: how-it-works column plus safety cards plus a photo.
- Visual: left, a vertical column of four small semi-realistic organ icons (stomach, brain, pancreas, kidney). Center, three rounded cards. Right, a realistic bright photo-style scene of a Filipino man in his 50s at a clinic table being shown a generic unbranded pen injector by a Filipina nurse (no labels, no brand colors).
- On-image text:
  - Title: `GLP-1 Medicines and CKD`
  - Organ labels: `Stomach: empties slower` · `Brain: less hunger` · `Pancreas: better insulin action` · `Kidneys: direct protection`
  - Card 1: `Common side effects` / `Nausea, vomiting, constipation; usually settle in weeks` / `Start low, go slow`
  - Card 2: `Do not undereat` / `Tell your team about skipped meals or fast loss of strength`
  - Card 3: `Not for everyone` / `Medullary thyroid cancer or MEN2 history, severe gastroparesis, past pancreatitis`
  - Footer line: `Not yet covered by PhilHealth. Discuss with your nephrologist before starting.`
- Source sentences: "How they work: slow stomach emptying, reduce appetite, improve insulin sensitivity, directly protect kidneys." · "Common side effects: nausea, vomiting, constipation — usually settle within weeks. Start low, go slow." · "Skipping most meals or becoming afraid to eat · Rapid loss of strength or muscle" · "Cautions: personal or family history of medullary thyroid cancer or MEN2 syndrome; severe gastroparesis; pancreatitis history." · "not yet covered by the Philippine Health Insurance Corporation (PhilHealth)" · "Discuss any weight-loss medication with your nephrologist before starting." No brand names, no prices, no trial percentages.

### 28. obesity-ckd-weightloss-targets-ckd-stages.png

- Slot: end of "Weight-loss targets that actually fit CKD." (current file 1024 x 1536 navy portrait).
- Archetype: four stage columns, green to purple.
- Visual: four rounded columns with header chips (green, amber, orange-red, purple) and a small semi-realistic icon on each (bathroom scale; tortoise for slow; flexed arm for muscle; transplant kidney).
- On-image text:
  - Title: `Safe Weight Loss in CKD: Targets by Stage`
  - Column 1: `Stage 1 to 3` / `Lose 5 to 10% of body weight` / `Lose fat, not muscle` / `Resistance exercise`
  - Column 2: `Stage 4` / `Slow and supervised` / `At most 0.5 kg a week` / `No crash diets or long fasts`
  - Column 3: `Stage 5 and dialysis` / `Keep weight stable` / `Protein 1.0 to 1.2 g/kg a day` / `Rising weight may be fluid, not fat`
  - Column 4: `Transplant candidate` / `BMI below 35 at most centers` / `Supervised weight loss improves outcomes`
  - Footer line: `What is right for stage 1 to 3 can be wrong for stage 5.`
- Source sentences: "CKD Stage 1–3 ... Target: 5–10% of body weight, sustained ... Weight should come from fat, not muscle ... prioritize resistance exercise." · "CKD Stage 4 ... cautious, slow, supervised. Aim for 0.5 kg/week maximum. Avoid prolonged fasting and crash diets" · "CKD Stage 5 / Dialysis ... weight stability with muscle preservation ... protein adequacy (1.0–1.2 g/kg/day on dialysis) ... treating fluid weight (not fat)" · "Most centers require BMI <35 (Asian-Pacific) for transplant listing. Weight loss before transplant — supervised ... improves transplant outcomes" · fig caption "what's right for Stage 1–3 can be wrong for Stage 5".

### 29. obesity-ckd-bariatric-sleeve-gastrectomy-transplant.png

- Slot: end of "Bariatric surgery: when and why in CKD." (current file 1024 x 1536 navy portrait with a peso price).
- Archetype: two-procedure comparison plus indications and cautions.
- Visual: left, two clean semi-realistic stomach diagrams side by side (sleeve gastrectomy with a green check chip; Roux-en-Y bypass with an amber caution chip). Right, two cards (indications with green checks; cautions with amber triangles). A light teal bar at the bottom with a kidney-transplant icon.
- On-image text:
  - Title: `Bariatric Surgery and CKD`
  - Diagram labels: `Sleeve gastrectomy` / `Preferred in CKD` · `Roux-en-Y bypass` / `Risk of oxalate kidney damage`
  - Indications header: `Strong indications`
    - `BMI 35 or more in a transplant candidate`
    - `BMI 40 or more with progressive CKD and metabolic disease`
    - `BMI 32.5 to 37.5 with diabetes and CKD when GLP-1 medicines are blocked or have failed`
  - Cautions header: `Lifelong care`
    - `Vitamin and mineral checks: B12, D, iron, zinc, calcium`
    - `On dialysis: higher risk; needs a center with nephrology support`
  - Bottom bar: `Surgery can open the path to a kidney transplant. Allow 12 to 18 months.`
- Source sentences: "Sleeve gastrectomy is generally preferred over Roux-en-Y in CKD" · "Risk of oxalate nephropathy after Roux-en-Y" · "BMI ≥35 in a transplant candidate. BMI ≥40 with progressive CKD and metabolic comorbidities ... BMI 32.5–37.5 with diabetes plus CKD, when GLP-1 access is blocked or has failed." · "Vitamin and mineral monitoring (B12, D, iron, zinc, calcium) for life." · "In dialysis patients, surgery is feasible but has higher risk; a bariatric center with nephrology support is essential." · "surgery can unlock transplant eligibility" · "the path takes 12–18 months from first consultation to transplant." No price.

### 30. obesity-ckd-visual-clinical-abstract-umj.png

- Slot: clinician "Filipino body composition and the case for Asian-Pacific cutoffs." (current file 1024 x 1536 navy portrait with society logos and the old website).
- Archetype: graphical abstract, four panels plus a metric strip.
- Visual: four rounded panels in a 2 x 2 grid with small semi-realistic icons (BMI scale with Asian-Pacific bands; glomerulus with pressure gauge; four stage chips; dialysis chair with a protein plate). A metric strip of three tiles at the bottom.
- On-image text:
  - Title: `Obesity and CKD in Filipino Patients`
  - Panel 1: `Asian-Pacific cutoffs` / `Overweight: BMI 23 or more` / `Obese: BMI 25 or more`
  - Panel 2: `Three pathways, one target` / `All converge on intraglomerular hypertension`
  - Panel 3: `Targets by stage` / `Stage 1 to 3: lose 5 to 10%` / `Stage 4: at most 0.5 kg a week` / `Dialysis: keep weight stable`
  - Panel 4: `The dialysis flip` / `Protein 0.6 to 0.8 g/kg before dialysis, 1.0 to 1.2 g/kg on dialysis` / `Counsel about muscle, not pounds`
  - Metric tiles: `Waist: men below 90 cm, women below 80 cm` · `FLOW trial: 24% fewer major kidney disease events with semaglutide` · `Transplant listing: BMI below 35 at most centers`
- Source sentences: "classify overweight at BMI ≥23 and obese at BMI ≥25" · "Obesity, type 2 diabetes, and hypertension all converge on intraglomerular hypertension" · stage targets (see image 28) · "Protein at the CKD-appropriate target (0.6–0.8 g/kg/day in pre-dialysis; 1.0–1.2 g/kg/day on dialysis)" · "Counsel about muscle, not about pounds." · "Waist circumference <90 cm" (men) and "<80 cm" (women) · hero scorecard "24% Semaglutide cut kidney/CV death (FLOW)" · "Most centers require BMI <35 (Asian-Pacific) for transplant listing."

---

## Share cards (typeset in Pillow, 1200 x 630 JPEG, at most 300 KB)

Light background, the guide's own title in Inter on the left, the new figure on the right, `© renalcarematters.com`
bottom right: `og/dengue-aki-hero.jpg` (rebuilt), `og/microbiome-what-gut-health.jpg` (rebuilt), and new
`og/alcohol-ckd-hero.jpg` and `og/stem-cells-ckd-overview.jpg` (those two guides pointed `og:image` straight at an old
figure). `og:image` gets `?v=2` and `og:image:width/height` 1200/630.

---

## Results (December 1, 2026)

- All 30 images generated in Codex (built-in image tool), every one at 1536 x 1024; audit in
  `~/Downloads/Guide Image Refresh Dec 1/batch3/AUDIT.md` (OCR transcripts of finals and rejected drafts in `_review/`).
  Codex rejected 12 drafts itself (extra "K" and gauge numerals, a misspelled "potassuim", dark header bands, an open beer
  bottle, drink circles that did not match the counts, a missing phage illustration, tiny measuring-tape numerals).
- Re-checked at full size against each On-image text list. Two finals rejected on review and regenerated:
  `dengue-clin-02-fluid-algorithm.png` (the decision diamond had unlabeled branches and both branches pointed into the
  "urgent senior review" box; now labeled Yes / No and the danger box stands alone) and
  `obesity-ckd-bariatric-sleeve-gastrectomy-transplant.png` (malformed "x" in "oxalate").
- Known limitation: the partial circles on `alcohol-ckd-standard-drinks.png` are approximate; the printed values are exact.
- Placement as in batches 1 and 2: `images/<name>.png` (Pillow-optimized), `.webp` q82, `images/resp/<name>-800.webp` q78;
  `?v=2` on src/srcset, width/height 1536 x 1024, srcset widths 1536w, new alt text and `fig-desc` (four languages on the
  translated dengue patient overview), `fig-abbrevs` where acronyms appear. The dengue lab figure keeps its double-dot PNG
  name (`dengue-aki-08-labs..png`); its WebP copies use the single-dot name the page already referenced.
- Share cards (1200 x 630, about 105 to 120 KB): rebuilt `og/dengue-aki-hero.jpg` and `og/microbiome-what-gut-health.jpg`;
  new `og/alcohol-ckd-hero.jpg` and `og/stem-cells-ckd-overview.jpg` (those two pages had pointed `og:image` straight at
  the old figure WebP). `og:image` and `twitter:image` carry `?v=2`; width/height 1200/630.
