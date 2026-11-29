# Nephrology Visual Atlas — prompt pack B (Nov 29 2026)

Purpose: close the remaining gaps in the Atlas roster. Part E covers other organ systems that affect the kidney (new
"Kidney & the Body" tab), Part F covers kidney conditions still missing, Part G covers plates that help patients
understand, and Part H covers newer landmark trials as visual abstracts. 41 plates in all.

## 0. Universal rules (apply to every plate)

- Save each finished plate as PNG plus a same-dimension WebP companion in `~/Downloads/Imago/images/`, using the exact
  file name given. Write an audit note per batch in `images/production/` (same format as before) and record the new
  files in `manifest.json` / `manifest.csv`. When a batch is final, say so in its audit note.
- Footer on every plate, exactly `© renalcarematters.com`, bottom-right, small, clear of all content. Never another
  domain, never "Renal Care Matters", no other watermark or logo, no header logo.
- American English only (hemodialysis, anemia, edema, pediatric, color, center, liter, fiber, -ize).
- Typography: one clean sans-serif only (Inter, DM Sans, Manrope, Nunito Sans or IBM Plex Sans; name it in the prompt).
  Never a serif font. No garbled words; re-check every label before saving.
- Every medical term carries a short plain-English gloss where space allows (dual audience: clinicians and patients).
- Use only the facts and numbers written in each brief. Never invent thresholds, doses, percentages, trial numbers or
  citations. Where a value depends on the unit or the patient, say "per local protocol" rather than inventing one.
- No photographs of real people; illustrated people only, varied in age, sex and skin tone, no faces in clinical
  close-ups. No brand logos.
- Style by skill (follow the named skill's rules):
  - **Constitution v1.0** (williamriveromd-infographic-generator): 1672 × 941 landscape, white background, 7-layer
    anatomy rules (kidney convex border lateral, hilum medial, VAU order, thick-walled arteries, thin-walled ureters,
    CT grayscale only, nuclear medicine on dark background, ultrasound stones bright with shadowing).
  - **Mechanism figure** (williamriveromd-biomedical-mechanism-figure): 1672 × 941, organ-level panel → dashed magnified
    inset → bottom injury → intervention → benefit flow; muted clinical palette; "proposed mechanism" wording for
    anything not established.
  - **Algorithm** (williamriveromd-algorithm-generator-skill, Style Mode C unless stated): portrait 1024 × 1536, navy
    #0f1e2e text, teal #1a6b72 decision diamonds and arrows, green #1f7a4d actions, amber #b8860b cautions; footer gray.
  - **Organ sigil** (williamriveromd-organ-crosstalk-sigil-graphic): used as a small header motif on Part E plates,
    monoline teal organ icons joined by dotted loop arrows; never the whole plate.
  - **Landmark plate** (journal style): 1536 × 1024 landscape, one column per trial (name · year · journal ·
    population · comparison · primary result in large type · one-line lesson), navy headers, teal accents.

---

## Part E — Kidney & the Body (other organ systems)

**E1 · How kidney disease affects the whole body** — `ckd-whole-body-effects-map.png` — Constitution hybrid, dual audience
Central simplified human figure (front view, neutral, no face detail) with both kidneys highlighted; leader lines to
organ callouts: brain (poor concentration, sleep problems, stroke risk), heart and vessels (high blood pressure, heart
failure, vascular calcification — the leading cause of death in CKD), lungs (fluid overload, breathlessness), blood
(anemia from low erythropoietin and iron deficiency), bones (CKD-mineral and bone disorder: phosphate, PTH, fragile
bones), muscles (weakness, cramps), skin (itch, dryness), stomach and gut (poor appetite, nausea in advanced CKD),
nerves (tingling in feet), immune system (higher infection risk), metabolism (acidosis, high potassium), mood
(depression, fatigue). Top-right sigil motif: kidney linked to heart, brain and bone by dotted loops. Bottom band:
"Many of these improve with treatment of the underlying CKD complications — ask your kidney team." Negatives: no
alarming imagery, no numbers, no named drugs.

**E2 · Heart failure, venous congestion and the kidney (VExUS)** — `venous-congestion-vexus-hybrid.png` — Constitution hybrid
Left: cardiorenal congestion mechanism — high right atrial pressure → raised renal venous pressure → lower renal
perfusion pressure and interstitial edema in an encapsulated kidney → lower GFR, sodium retention. Right: Venous
Excess Ultrasound (VExUS) grading as a ladder: step 1 IVC diameter (below 2 cm = grade 0); if 2 cm or more, assess
three Doppler patterns — hepatic vein (normal S > D; mild S < D; severe S reversal), portal vein (pulsatility fraction
below 30% normal, 30–49% mild, 50% or more severe), intrarenal vein (continuous normal; biphasic discontinuous mild;
monophasic discontinuous severe). Grade 1 = IVC 2 cm or more with normal or only mild patterns; grade 2 = one severe
pattern; grade 3 = two or more severe patterns. Doppler traces drawn schematically in grayscale ultrasound style.
Bottom: "Congestion, not only low output, can drive AKI in heart failure — decongest and reassess." Negatives: no
colored CT, no invented cutoffs beyond those listed.

**E3 · Hypertension and the kidney — a two-way street** — `hypertension-kidney-two-way.png` — Mechanism figure
Organ panel: kidney ↔ blood vessels ↔ heart. Inset: how the kidney raises blood pressure (sodium retention, RAAS
activation, sympathetic overactivity, loss of nephrons) and how high pressure harms the kidney (arteriolar
hyalinosis, glomerular hypertension, nephrosclerosis). Bottom flow: injury (salt load, RAAS, nephron loss) →
interventions (lower sodium intake, RAAS blockade, SGLT2 inhibitor where indicated, accurate measurement: home and
ambulatory monitoring) → benefit (slower CKD progression, fewer heart events). Include the KDIGO 2021 statement
"target systolic below 120 mm Hg when tolerated, using standardized office measurement". Negatives: no doses.

**E4 · Secondary hypertension — when and how to screen** — `secondary-hypertension-algorithm.png` — Algorithm, Style C
Start: hypertension with any red flag — resistant hypertension (above goal on 3 drugs including a diuretic),
young onset, spontaneous or diuretic-induced hypokalemia, abrupt onset or sudden worsening, flash pulmonary
edema, rising creatinine on RAAS blockade, episodic headache-sweating-palpitations, adrenal incidentaloma, snoring
with daytime sleepiness. Branches: primary aldosteronism → aldosterone-renin ratio; renovascular → renal artery
imaging (fibromuscular dysplasia in young women; atherosclerotic in older adults with vascular disease);
pheochromocytoma/paraganglioma → plasma or urine metanephrines; Cushing syndrome → screening per endocrine
guideline; obstructive sleep apnea → sleep study; kidney parenchymal disease → creatinine, eGFR, urine
albumin-to-creatinine ratio, urinalysis; drugs and substances (NSAIDs, decongestants, oral contraceptives,
licorice, alcohol). Caution box: "Interpret aldosterone-renin ratio with medicines and potassium in mind — per
endocrine protocol." Negatives: no numeric ratio cutoffs.

**E5 · Cardiovascular-kidney-metabolic (CKM) syndrome and obesity** — `ckm-syndrome-obesity-kidney.png` — Mechanism figure
Organ panel: adipose tissue, heart, kidney, liver linked by sigil loops. Inset: obesity-related glomerulopathy —
glomerular hyperfiltration and enlarged glomeruli, podocyte stress, secondary FSGS pattern; insulin resistance,
inflammation, RAAS activation. Right strip: AHA 2023 CKM stages 0–4 as a five-step bar (0 no risk factors; 1 excess
or dysfunctional adiposity; 2 metabolic risk factors or CKD; 3 subclinical cardiovascular disease in CKM; 4 clinical
cardiovascular disease in CKM). Bottom flow: drivers → interventions (weight loss, activity, SGLT2 inhibitors, GLP-1
receptor agonists, finerenone in type 2 diabetes with albuminuria) → benefit. Negatives: no stigmatizing body
imagery; neutral body shapes.

**E6 · Viral infections and the kidney — hepatitis B, hepatitis C, HIV** — `viral-nephropathies-hbv-hcv-hiv.png` — Constitution hybrid
Three columns. Hepatitis B: membranous nephropathy (most typical), MPGN pattern, polyarteritis nodosa. Hepatitis C:
cryoglobulinemic MPGN (low C4, purpura, arthralgia), membranous. HIV: HIV-associated nephropathy (HIVAN — collapsing
FSGS with microcystic tubules, strongly linked to APOL1 high-risk genotypes in people of African ancestry), immune
complex kidney disease, and drug toxicity (tenofovir disoproxil — proximal tubulopathy/Fanconi). Each column: a small
glomerulus schematic with the lesion and a "treat the virus" chip (antiviral therapy is the foundation). Bottom:
"Test for hepatitis B, hepatitis C and HIV in new glomerular disease." Negatives: no stigmatizing imagery.

**E7 · The gut–kidney axis** — `gut-kidney-axis-uremic-toxins.png` — Mechanism figure with sigil header
Organ panel: colon ↔ blood ↔ kidney. Inset: in CKD, more urea reaches the gut → bacterial shift; protein
fermentation produces precursors of protein-bound uremic toxins (indoxyl sulfate, p-cresyl sulfate) and
trimethylamine → TMAO; these are poorly cleared by dialysis because they bind albumin; associated with vascular and
tubular injury (observational and experimental evidence — label "associated with"). Bottom flow: drivers (low fiber,
constipation, uremia) → interventions under study (dietary fiber, plant-forward eating, treating constipation) →
proposed benefit. Label anything experimental as "proposed". Negatives: no claims that probiotics are proven.

**E8 · Pulmonary–renal syndrome** — `pulmonary-renal-syndrome.png` — Constitution hybrid
Lungs and kidneys side by side: alveolar hemorrhage (hemoptysis, falling hemoglobin, new infiltrates) plus rapidly
progressive glomerulonephritis (hematuria, red cell casts, rising creatinine). Causes panel: ANCA-associated
vasculitis (most common), anti-GBM disease (Goodpasture), systemic lupus erythematosus, and less often other
vasculitides. Workup strip: ANCA, anti-GBM antibody, complements, ANA, urine microscopy, chest imaging, urgent kidney
biopsy. Red banner: "Emergency — send serology the same day and start treatment early." Grayscale chest CT inset
with ground-glass opacities. Negatives: CT grayscale only.

**E9 · Sickle cell disease and the kidney** — `sickle-cell-nephropathy-mechanism.png` — Mechanism figure
Organ panel: kidney with medulla highlighted. Inset: the renal medulla is hypoxic, acidic and hypertonic → red cells
sickle in the vasa recta → medullary infarcts → loss of concentrating ability (hyposthenuria, nocturia, dehydration
risk), papillary necrosis, hematuria; glomerular hyperfiltration → albuminuria and FSGS later; distal acidification
defect. Bottom flow: injury → interventions (hydration, screen for albuminuria, RAAS blockade for albuminuria,
disease-modifying sickle cell therapy per hematology) → benefit. Also note sickle cell trait and hematuria; renal
medullary carcinoma as a rare red flag in young people with sickle trait.

**E10 · Where medicines injure the kidney — a nephron map** — `nephrotoxic-drugs-nephron-map.png` — Constitution hybrid
Nephron schematic with drug classes pinned to their main site of injury: afferent/efferent arterioles (hemodynamic —
NSAIDs, ACE inhibitors and ARBs with volume depletion, calcineurin inhibitors); glomerulus (bevacizumab and other VEGF
inhibitors → proteinuria/thrombotic microangiopathy; gold, penicillamine historical); proximal tubule (aminoglycosides,
cisplatin, tenofovir disoproxil, iodinated contrast, vancomycin); interstitium (acute interstitial nephritis — proton
pump inhibitors, beta-lactams, NSAIDs, immune checkpoint inhibitors); tubular lumen crystals (acyclovir, methotrexate,
sulfonamides, indinavir); collecting duct (lithium → nephrogenic diabetes insipidus). Side box: "Safer practice —
dose for kidney function, avoid nephrotoxin combinations, check levels where available, stop the culprit early."
Negatives: no doses.

**E11 · Cancer therapy and the kidney (onconephrology)** — `onconephrology-cancer-therapy-kidney.png` — Constitution hybrid
Four quadrants: (1) chemotherapy — cisplatin proximal tubular injury and magnesium wasting, ifosfamide Fanconi
syndrome, high-dose methotrexate crystal nephropathy; (2) targeted therapy — VEGF pathway inhibitors (hypertension,
proteinuria, thrombotic microangiopathy); (3) immunotherapy — immune checkpoint inhibitor acute interstitial nephritis;
(4) the cancer itself — tumor lysis syndrome, myeloma cast nephropathy, obstruction, hypercalcemia. Center: kidney
icon with "Check kidney function before each cycle; adjust doses to eGFR." Negatives: no doses, no survival claims.

**E12 · Pregnancy and the kidney** — `pregnancy-kidney-physiology-preeclampsia.png` — Mechanism figure
Panel 1 (normal pregnancy): kidney plasma flow and GFR rise by about half; serum creatinine falls, so a "normal"
nonpregnant creatinine may be abnormal in pregnancy; mild physiological hydronephrosis, right more than left.
Panel 2 (preeclampsia): abnormal placentation → anti-angiogenic factors (sFlt-1 high, PlGF low) → endothelial
dysfunction → glomerular endotheliosis → proteinuria, hypertension, AKI; HELLP. Panel 3 (CKD in pregnancy):
pre-pregnancy counseling, review teratogenic medicines (ACE inhibitors, ARBs, mycophenolate), low-dose aspirin for
preeclampsia prevention per obstetric guidance, joint nephrology-obstetrics care. Bottom flow as mechanism figure.
Negatives: no doses; pregnant figures illustrated respectfully.

**E13 · Rheumatologic diseases and the kidney** — `rheumatologic-diseases-kidney-panel.png` — Constitution hybrid
Grid of six: systemic lupus erythematosus (lupus nephritis classes — link to plate c25), scleroderma renal crisis
(abrupt hypertension and AKI; ACE inhibitor is the treatment; high-dose glucocorticoids are a risk factor),
Sjögren disease (tubulointerstitial nephritis, distal RTA, hypokalemia), sarcoidosis (hypercalcemia, nephrocalcinosis,
granulomatous interstitial nephritis), rheumatoid arthritis and chronic inflammation (AA amyloidosis; NSAID injury),
IgG4-related disease (tubulointerstitial nephritis, mass lesions). Each tile: small kidney lesion icon plus the key
test. Negatives: no doses.

**E14 · Tropical and infection-related kidney disease** — `tropical-infections-kidney-aki.png` — Constitution hybrid
Philippine-relevant panel of five: leptospirosis (often non-oliguric AKI with hypokalemia, jaundice, pulmonary
hemorrhage; exposure to floodwater), dengue (AKI from shock, rhabdomyolysis, hemolysis; glomerular injury),
malaria (severe falciparum — AKI, blackwater fever), post-streptococcal glomerulonephritis (after skin or throat
infection; low C3; edema, hypertension, cola-colored urine), and urinary tuberculosis (sterile pyuria, strictures).
Bottom band: "Early fluids, early diagnosis, early referral — dialysis can be lifesaving." Map silhouette of the
Philippines as a faint background element, no flags. Negatives: no invented incidence figures.

**E15 · The brain and the kidney** — `brain-kidney-axis.png` — Mechanism figure with sigil header
Organ panel: brain ↔ kidney. Inset: CKD-associated stroke risk and cognitive impairment (shared vascular disease,
uremic toxins, anemia), uremic encephalopathy in advanced kidney failure, dialysis disequilibrium syndrome (rapid urea
removal at first dialysis → cerebral edema; prevented by gentle first sessions), and sodium-related brain injury
(osmotic demyelination from overly rapid correction of chronic hyponatremia — link to plate al7). Bottom flow:
injury → intervention (blood pressure control, gentle initial dialysis, safe sodium correction, screening cognition)
→ benefit. Negatives: no numbers beyond those in plates al7 and al14.

**E16 · The skin and the kidney** — `skin-kidney-calciphylaxis-pruritus.png` — Constitution hybrid
Three panels: calciphylaxis (calcific uremic arteriolopathy — painful violaceous plaques and ulcers, small-vessel
calcification in skin; risk factors: dialysis, warfarin, high phosphate, obesity), CKD-associated pruritus (common,
under-recognized; ask about itch; adequacy, phosphate control, emollients, difelikefalin where available), and
nephrogenic systemic fibrosis (historical link to older linear gadolinium agents in advanced CKD; modern group II
agents carry very low risk). Skin illustrations stylized, not photographic. Negatives: no graphic wound photography.

**E17 · The eye as a window to the kidney** — `eye-kidney-retinal-signs.png` — Constitution hybrid
Fundus illustrations: diabetic retinopathy (microaneurysms, hemorrhages — its presence supports diabetic kidney
disease), hypertensive retinopathy (arteriolar narrowing, AV nicking, hemorrhages, papilledema in malignant
hypertension), and Alport syndrome (anterior lenticonus, dot-and-fleck retinopathy) — linking to plate F1. Caption:
"Shared small vessels: what harms the retina often harms the glomerulus." Fundus drawn in standard orange-red
ophthalmoscopic palette, schematic.

**E18 · The aging kidney** — `aging-kidney-nephron-loss.png` — Mechanism figure
Organ panel: young versus older kidney. Inset: nephron number falls with age (glomerulosclerosis, tubular atrophy,
arteriosclerosis), single-nephron hyperfiltration in remaining nephrons, reduced concentrating ability and reduced
reserve. Bottom flow: aging + comorbidity → interventions (medication review and dose adjustment, avoid NSAIDs,
hydration awareness, interpret eGFR with albuminuria) → benefit (fewer adverse drug events, appropriate referral).
Note: "A lower eGFR in older adults still predicts risk; albuminuria adds information." Negatives: no age-specific
eGFR numbers.

## Part F — Kidney conditions still missing

**F1 · Alport syndrome and type IV collagen disease** — `alport-syndrome-col4-hybrid.png` — Constitution hybrid
Glomerular basement membrane schematic with the α3-α4-α5 type IV collagen network; genes COL4A3, COL4A4 (autosomal)
and COL4A5 (X-linked). Electron microscopy panel (grayscale): basket-weave splitting and thinning of the GBM.
Clinical triad tiles: hematuria → proteinuria → kidney failure; sensorineural hearing loss; eye changes (anterior
lenticonus, dot-and-fleck retinopathy). Inheritance panel: X-linked (males usually more severe; females variable,
not just "carriers"), autosomal recessive, autosomal dominant. Bottom: "Early RAAS blockade slows progression; offer
family screening and genetic counseling." Negatives: no outdated term "benign familial hematuria" as a diagnosis.

**F2 · MPGN pattern: immune-complex versus complement (C3 glomerulopathy)** — `mpgn-c3g-immune-complex-vs-complement.png` — Mechanism figure
Glomerulus with mesangial proliferation and double-contoured GBM. Two pathways: immune-complex MPGN (IgG plus C3 on
immunofluorescence; causes: infections such as hepatitis C, autoimmune disease, monoclonal gammopathy) versus
complement-mediated C3 glomerulopathy (C3-dominant staining; dense deposit disease and C3 glomerulonephritis; driven
by alternative pathway dysregulation — C3 nephritic factor, factor H problems). Bottom flow: alternative pathway
overactivity → targeted inhibitors now approved (iptacopan, a factor B inhibitor; pegcetacoplan, a C3/C3b inhibitor —
link to plate H5) → less proteinuria. Always "search for an underlying cause, including monoclonal gammopathy, in
adults".

**F3 · Kidney amyloidosis — AL versus AA** — `kidney-amyloidosis-al-aa.png` — Constitution hybrid
Glomerulus with amorphous deposits; Congo red panel (salmon-pink on light microscopy, apple-green birefringence under
polarized light); EM panel with randomly arranged nonbranching fibrils. Two columns: AL (monoclonal light chains,
plasma cell clone — link to plate c37) versus AA (serum amyloid A from chronic inflammation — rheumatoid arthritis,
chronic infection, familial Mediterranean fever). Clinical: nephrotic-range proteinuria, enlarged or normal-size
kidneys, heart and nerve involvement in AL. Bottom: "Type the amyloid (mass spectrometry) before treating." Negatives:
no invented survival numbers.

**F4 · Renal tubular acidosis — types 1, 2 and 4** — `renal-tubular-acidosis-types.png` — Constitution hybrid (comparison)
Nephron with three pins: type 2 (proximal — bicarbonate wasting, often with Fanconi features), type 1 (distal —
cannot acidify urine; urine pH stays above 5.5; hypokalemia; nephrocalcinosis and stones), type 4 (hyperkalemic —
low aldosterone effect; common with diabetes, ACE inhibitors, ARBs, calcineurin inhibitors). Comparison table rows:
site, serum potassium, urine pH, urine anion gap, stones, common causes, treatment principle (alkali; fix potassium;
in type 4 lower potassium and treat the cause). Negatives: no alkali doses.

**F5 · Inherited salt-handling disorders — Bartter, Gitelman, Liddle, Gordon** — `inherited-tubulopathies-nephron-map.png` — Constitution hybrid
Nephron map with each disorder pinned to its transporter: Bartter (thick ascending limb — NKCC2, ROMK, ClC-Kb,
barttin; like a loop diuretic; hypercalciuria), Gitelman (distal convoluted tubule — NCC; like a thiazide;
hypocalciuria, hypomagnesemia), Liddle (collecting duct — ENaC gain of function; hypertension, hypokalemia, low renin
and aldosterone; responds to amiloride), Gordon/pseudohypoaldosteronism type 2 (WNK kinases → NCC overactivity;
hypertension, hyperkalemia; thiazide-responsive). Summary table: blood pressure, potassium, calcium, magnesium,
renin, aldosterone. Footer note linking to plate a40 (diuretic sites).

**F6 · Pyelonephritis and its complications** — `pyelonephritis-abscess-imaging.png` — Constitution hybrid
Kidney cross-section showing ascending infection, wedge-shaped inflammation. Imaging panels: contrast CT (grayscale)
with striated nephrogram; renal abscess (rim-enhancing collection); emphysematous pyelonephritis (gas in parenchyma —
diabetes, emergency); obstruction with infection (infected hydronephrosis — urgent decompression). Clinical: fever,
flank pain, costovertebral angle tenderness, pyuria. Bottom: "Obstructed + infected kidney = emergency drainage."
Negatives: CT grayscale only.

**F7 · Renal infarction and renal vein thrombosis** — `renal-infarction-vein-thrombosis.png` — Constitution hybrid
Left: renal artery embolism or thrombosis (atrial fibrillation, endocarditis, dissection) → wedge-shaped infarct;
clues: flank pain, high LDH, hematuria; contrast CT (grayscale) with wedge-shaped perfusion defect and cortical rim
sign. Right: renal vein thrombosis (nephrotic syndrome — especially membranous nephropathy, hypercoagulable states,
malignancy, dehydration in infants): enlarged kidney, flank pain, hematuria, possible pulmonary embolism; CT
venography (grayscale) filling defect in the renal vein. Anatomy check: left renal vein long, passing anterior to the
aorta. Bottom: anticoagulation per guidance. Negatives: no doses.

**F8 · Posterior urethral valves and the CAKUT spectrum** — `cakut-posterior-urethral-valves.png` — Constitution hybrid
Male infant urinary tract schematic: posterior urethral valves → thick trabeculated bladder, bilateral
hydroureteronephrosis, possible vesicoureteral reflux and renal dysplasia. Prenatal ultrasound (grayscale): "keyhole"
bladder sign, oligohydramnios. CAKUT tiles: renal agenesis, dysplasia, multicystic dysplastic kidney, UPJ obstruction,
VUR, duplex system (link to c3, c5, c13). Bottom: "Lifelong kidney follow-up — CAKUT is the leading cause of CKD in
children." Negatives: no colored ultrasound.

**F9 · Transplant immunosuppression — where each drug acts** — `transplant-immunosuppression-drug-targets.png` — Mechanism figure
T-cell activation in three signals: (1) antigen presentation (HLA–T-cell receptor); (2) costimulation (CD80/86 on the
antigen-presenting cell to CD28 on the T cell — belatacept blocks it); (3) IL-2 signaling and proliferation. Drug
pins: tacrolimus and cyclosporine (calcineurin inhibition → less IL-2 transcription), basiliximab (IL-2 receptor),
sirolimus and everolimus (mTOR), mycophenolate and azathioprine (lymphocyte proliferation), glucocorticoids (broad
cytokine suppression), induction antibodies (anti-thymocyte globulin). Bottom flow: rejection risk → maintenance
combination → graft protection, with a caution chip: "Drug levels, interactions (azoles, macrolides, rifampin) and
infection risk need monitoring." Anatomy check: CD80/86 on the APC side, CD28 on the T cell.

**F10 · BK polyomavirus and CMV after kidney transplant** — `bk-cmv-transplant-infections.png` — Constitution hybrid
BK: latent in urothelium → reactivates with intense immunosuppression → viruria → viremia → BK nephropathy (tubular
cell inclusions, SV40 staining) → graft dysfunction; screening of blood BK PCR per protocol; main lever is reducing
immunosuppression. CMV: donor/recipient serostatus risk (D+/R− highest), prophylaxis or preemptive monitoring per
protocol, syndromes (fever, leukopenia, colitis, hepatitis). Timeline bar of infection risk after transplant (first
month: surgical and donor-derived; months 1–6: opportunistic — CMV, BK, Pneumocystis; after 6 months:
community-acquired). Negatives: no drug doses or PCR thresholds.

**F11 · Uric acid, gout and the kidney** — `uric-acid-gout-kidney.png` — Mechanism figure
Organ panel: kidney handling of urate (filtered, mostly reabsorbed by URAT1 and GLUT9 in the proximal tubule,
partly secreted). Inset: acute uric acid nephropathy (crystals in tubules — tumor lysis, link to c39), uric acid
stones (acidic urine; link to c32), chronic urate nephropathy (debated). Bottom flow: drivers (CKD, diuretics, diet,
alcohol, fructose) → interventions (treat-to-target urate lowering for gout with allopurinol started low and titrated
or febuxostat per guideline; urine alkalinization for uric acid stones) → benefit. Evidence note: "Lowering urate in
CKD without gout did not slow kidney decline in randomized trials (CKD-FIX, PERL)." Negatives: no doses.

**F12 · Medullary sponge kidney and nephrocalcinosis causes** — skipped (covered by c10). **F12 instead: Kidney cysts
in adults — when to worry** — `kidney-cysts-adult-decision.png` — Algorithm, Style C
Start: kidney cyst on imaging → simple cyst (thin wall, no septa, no enhancement) → no follow-up; complex cyst →
Bosniak classification (link to c1) → urology for IIF/III/IV; many bilateral cysts → consider ADPKD (age-based
ultrasound criteria per guideline; family history; link to c4) or acquired cystic disease in long-term dialysis
(raised kidney cancer risk). Caution: "Do not use Bosniak on ultrasound alone when contrast CT or MRI is needed."

## Part G — Plates that help patients understand

**G1 · Your kidney numbers — eGFR and urine albumin** — `kidney-numbers-egfr-acr-patient.png` — Constitution hybrid (patient-first)
Two friendly gauges: eGFR ("how well the kidneys filter"; G1–G5 bands with plain words) and urine
albumin-to-creatinine ratio ("how much protein leaks"; A1–A3 with plain words), then the KDIGO heat map in miniature
(link to al1) with "Your risk depends on both numbers." Tips: "One test is not enough — CKD means changes lasting more
than 3 months"; "Bring your past results to every visit." Bright, warm, uncluttered; large type.

**G2 · Treatment choices for kidney failure** — `kidney-failure-treatment-options.png` — Constitution hybrid (patient-first)
Four cards with simple illustrations: in-center hemodialysis (3 sessions a week, about 4 hours each in many units),
home dialysis (peritoneal dialysis daily at home or overnight with a machine; home hemodialysis where available),
kidney transplant (living or deceased donor; best long-term outcomes for many), and conservative kidney management
(focus on symptoms and quality of life without dialysis). Each card: how it works, what a week looks like, what to
consider. Bottom: "There is no single right choice — decide with your kidney team and family." Negatives: no
survival percentages.

**G3 · When kidney disease becomes advanced — symptoms to report** — `advanced-ckd-symptoms-when-to-call.png` — Algorithm, Style A (patient)
Green "Tell your kidney team at the next visit": tiredness, itch, poor appetite, sleep problems, mild swelling.
Amber "Call your kidney team within a day": much less urine, swelling increasing, vomiting, new confusion in family
member's observation, very high home blood pressure readings per your plan. Red "Go to the emergency room now": chest
pain, severe shortness of breath or cannot lie flat, fainting, seizure, very weak muscles or irregular heartbeat
(possible high potassium), bleeding that will not stop from a dialysis access. Large icons, plain words, footer.

**G4 · Sick-day rules — protecting your kidneys when you are unwell** — `sick-day-rules-kidney.png` — Constitution hybrid (patient-first)
When you have vomiting, diarrhea or fever with poor drinking: some medicines may need to be paused for a day or two
— only as your doctor has told you (blood pressure medicines called ACE inhibitors or ARBs, water pills, SGLT2
inhibitor diabetes/kidney medicines, metformin, and pain relievers called NSAIDs). Restart when eating and drinking
normally again, per your plan. Always: avoid NSAIDs (ibuprofen, mefenamic acid, naproxen) unless your kidney doctor
says otherwise; ask before herbal products; tell every doctor you have kidney disease before scans with contrast.
Strong caution chip: "Do not stop insulin or other medicines unless your care team has told you to." Negatives:
no doses; no blanket advice to stop all medicines.

**G5 · A kidney-friendly plate** — `kidney-friendly-plate-patient.png` — Constitution hybrid (patient-first)
Illustrated plate divided: half vegetables (Filipino examples: kangkong, sitaw, ampalaya, pechay — with note "some
are high in potassium; your dietitian will guide you"), a quarter grains (rice in measured portions), a quarter
protein (fish, chicken, tofu — amount set by your kidney team), small fruit. Side panel: "Watch salt — patis,
toyo, bagoong, instant noodles, canned and processed meats are very high in sodium." Bottom: "Potassium and
phosphorus limits differ by person — follow your own plan." Negatives: no numeric targets.

## Part H — Newer trials (visual abstracts; landmark plate style; use only these numbers)

**H1 · IgA nephropathy, newer agents — ALIGN and APPLAUSE-IgAN** — `landmark-igan-align-applause.png`
ALIGN (NEJM 2025 interim; Lancet 2026 final): atrasentan (selective endothelin A receptor antagonist) versus placebo
on top of supportive care; prespecified interim of the first 270 patients — proteinuria fell 36.1% more than placebo
at week 36; final 2.5-year results: kidney function preserved, with or without SGLT2 inhibitor use; fluid retention
11.2% versus 8.2%. APPLAUSE-IgAN (interim NEJM 2025): iptacopan (oral factor B inhibitor) versus placebo, 250
adults; proteinuria 38.3% lower than placebo at 9 months; final analysis (announced October 2025) showed a
significant improvement in eGFR slope over two years. Lesson band: "New IgAN options target endothelin and the
complement alternative pathway, on top of RAAS blockade and SGLT2 inhibition."

**H2 · Combination therapy from the start — CONFIDENCE** — `landmark-confidence-finerenone-empagliflozin.png`
CONFIDENCE (NEJM 2025, phase 2): about 800 adults with CKD and type 2 diabetes (UACR 100 to below 5,000 mg/g) on a
RAAS inhibitor; finerenone plus empagliflozin versus either alone. UACR fell 52% from baseline at day 180 with the
combination; the reduction was 29% greater than with finerenone alone and 32% greater than with empagliflozin alone.
Lesson band: "Starting both together lowered albuminuria more than either alone — a surrogate outcome; hard-outcome
trials are needed."

**H3 · Mineralocorticoid receptor antagonists in dialysis — ACHIEVE and ALCHEMIST** — `landmark-mra-dialysis-achieve-alchemist.png`
ACHIEVE (Lancet 2025): 2,538 patients on maintenance dialysis at 143 centers in 12 countries; spironolactone 25 mg
versus placebo; cardiovascular death or heart failure hospitalization 20.5% versus 21.6% — no benefit; stopped for
futility; more severe hyperkalemia with spironolactone. ALCHEMIST: 644 patients on hemodialysis; spironolactone versus
placebo; no difference in major cardiovascular events (HR 1.00); stopped early. Lesson band: "Spironolactone does not
reduce cardiovascular events in patients on dialysis and raises potassium."

**H4 · Cooler dialysate — MyTEMP** — `landmark-mytemp-dialysate-temperature.png`
MyTEMP (Lancet 2022): pragmatic cluster-randomized trial in 84 Ontario hemodialysis centers, more than 15,000 patients
over 4 years; personalized cooler dialysate (0.5–0.9 °C below the patient's body temperature, lowest 35.5 °C) versus
standard 36.5 °C; no reduction in cardiovascular death or hospitalization for myocardial infarction, ischemic stroke
or heart failure. Lesson band: "Cooler dialysate as a center-wide policy did not improve major outcomes; individual
use for intradialytic hypotension is a separate question." Small side icon linking to plate al20.

**H5 · C3 glomerulopathy — VALIANT and APPEAR-C3G** — `landmark-c3g-valiant-appear.png`
APPEAR-C3G (Lancet 2025): 74 adults with C3 glomerulopathy; iptacopan versus placebo on supportive care; proteinuria
35.1% lower than placebo at 6 months; benefit sustained to 12 months; US approval March 2025. VALIANT (NEJM 2025):
124 adolescents and adults with C3 glomerulopathy or primary immune-complex MPGN, native or recurrent after
transplant; pegcetacoplan (C3/C3b inhibitor) versus placebo; proteinuria 68% lower at week 26; composite of eGFR
stabilization plus at least 50% proteinuria reduction 49% versus 3%; US approval July 2025. Lesson band: "Blocking
the complement alternative pathway is now a treatment for C3G — link to plate F2."

**H6 · ANCA vasculitis — PEXIVAS and ADVOCATE** — `landmark-anca-pexivas-advocate.png`
PEXIVAS (NEJM 2020): 704 patients with severe ANCA vasculitis; plasma exchange did not reduce death or end-stage
kidney disease (28.4% versus 31.0%); a reduced-dose glucocorticoid regimen was noninferior to standard dosing with
fewer serious infections. ADVOCATE (NEJM 2021): 331 patients receiving rituximab or cyclophosphamide; avacopan (C5a
receptor inhibitor) in place of a prednisone taper — remission at week 26 72.3% versus 70.1% (noninferior); sustained
remission at week 52 65.7% versus 54.9% (superior). Lesson band: "Less glucocorticoid, same or better control; plasma
exchange is reserved for selected patients (KDIGO 2024)." Link to plate c33.

**H7 · SGLT2 inhibitor benefits persist — EMPA-KIDNEY long-term follow-up** — `landmark-empa-kidney-long-term.png`
EMPA-KIDNEY post-trial follow-up (NEJM 2025): of 6,609 randomized patients, 4,891 entered 2 years of post-trial
follow-up off study drug; across active and post-trial periods, kidney disease progression 23.5% with empagliflozin
versus 27.1% with placebo; cardiovascular death 3.8% versus 4.9%; no effect on noncardiovascular death. Lesson band:
"Benefits accrued during treatment persisted after stopping — keep patients on SGLT2 inhibitors." Link to plate lm4.

**H8 · Aldosterone synthase inhibition — BaxHTN** — `landmark-baxhtn-aldosterone-synthase.png`
BaxHTN (NEJM 2025): 796 patients with uncontrolled (2 drugs) or resistant (3 or more drugs including a diuretic)
hypertension; baxdrostat 1 mg or 2 mg versus placebo for 12 weeks; systolic blood pressure about 9–10 mm Hg lower than
placebo. Mechanism inset: aldosterone synthase (CYP11B2) blocked → less aldosterone → less sodium retention; watch
potassium. Lesson band: "A new way to target aldosterone in hard-to-control hypertension; kidney outcome trials are
under way." Negatives: do not claim kidney outcome benefit.

---

## QA for every plate (check before saving)

□ Exact footer "© renalcarematters.com", bottom-right, legible, nothing else as watermark or logo
□ American English spelling throughout; no garbled or misspelled words (zoom on every label)
□ Only the facts and numbers given in the brief; no invented values or citations
□ Anatomy and laterality correct (Constitution Layer A/B); CT grayscale; ultrasound grayscale
□ Plain-English gloss next to medical terms where space allows
□ File name exact; PNG + WebP same dimensions; audit note written; batch marked final when done
