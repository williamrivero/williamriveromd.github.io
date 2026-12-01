# Guide image refresh: inventory (December 1, 2026)

Scope: inline `<figure>` images (including hero vignettes) in 204 content guides in `guides/` (calculators, the calculators index, the guides index, logs/printables, atlas and physiology-course pages excluded). 1,600 figure slots, 1,532 unique image files.

Method: every image was read from `origin/main`; pixel size from the PNG header; background luminance from the image border; Tesseract OCR on the bottom 15% of each image (where the old credit sits). Visual review of about 40 high-traffic candidates (contact sheets). Automated flags miss baked-in credits outside the bottom strip, serif fonts, Canva-style clutter, journal logos and tiny text; those were caught only in the visual review, so later batches still need a look before prompting.

Automatically flagged files: **386** (old credit in the bottom strip: 98; dark background: 63; under 1,200 px wide: 263). Hero vignettes are almost all current-style 1254 or 2048 px squares; the problem images are mostly the first in-body overview figures and older 1024 px infographics.

Priority score = core high-traffic guide (+3), hero or first figure (+2), +1 per flag.

## Batch 1 (top 20, chosen after visual review)

| # | File | Guide | Problems seen |
|---|---|---|---|
| 1 | `hypertension-ckd-overview.png` | managing-hypertension | 768 x 512 px (blurry); "William Rivero, MD" credit; tiny text; first figure, preloaded |
| 2 | `hypertension-organ-damage-map.png` | managing-hypertension | dark navy background; gold display font |
| 3 | `hypertension-home-bp-monitoring.png` | managing-hypertension | dark navy background |
| 4 | `da-hero.png` | dialysis-adequacy | serif display title; navy footer band; "© williamriveromd" credit; 1024 px |
| 5 | `sodium-hero.png` | sodium-salt-reduction-ckd | "williamriveromd.com" in the header; serif footer text on navy; 1024 px |
| 6 | `phosphorus-ckd-overview-infographic.png` | phosphorus-ckd | doctor photo + "William G. M. Rivero, MD" badge; very small text; 1122 x 1402 portrait |
| 7 | `potassium-hyperkalemia-overview.png` | potassium-hyperkalemia-ckd | tiny text in a 2:3 portrait poster; "William Rivero, MD" credit; 1024 px wide |
| 8 | `kidney-transplant-overview.png` | kidney-transplant | tiny text in a 2:3 portrait poster; "William Rivero, MD" credit; 1024 px wide |
| 9 | `anemia-pathophysiology-cascade.png` | anemia-management | near-black background; condensed display font; 1024 px |
| 10 | `anemia-hd-contributors.png` | anemia-management | near-black background; "© 2024 Nephrology Educational Visuals" credit; 1024 px |
| 11 | `anemia-nutrition-infographic.png` | anemia-management | serif title on navy band; script tagline; 1024 px |
| 12 | `hd-modalities-overview.png` | hemodialysis-modalities | AJKD journal logo baked in; 1024 px; tiny table text |
| 13 | `hd-diffusion-convection.png` | hemodialysis-modalities | "AJKD Visual Abstract" label; navy title band; 1024 px |
| 14 | `ckd-new-agents-overview.png` | new-therapeutic-agents-ckd | AJKD journal logo; dark background; 1024 px |
| 15 | `gout-hero.png` | gout-uric-acid | "WR William Rivero MD" logo + williamriveromd.com; serif footer on navy; shows a drug dose (febuxostat 80 mg) not in the guide hero text; 1024 px |
| 16 | `dialysis-living-well-overview.png` | dialysis-prescription | tiny text; "William Rivero, MD" credit; first figure |
| 17 | `proteins-proteinuria-overview.png` | proteins-proteinuria | tiny text; "William Rivero, MD" credit; first figure, preloaded |
| 18 | `ckd-root-causes-preventable.png` | ckd-statistics-philippines | dark navy background; serif italic title |
| 19 | `ckd-stages-iceberg.png` | ckd-statistics-philippines | dark navy background; serif title |
| 20 | `nsaid-risk-groups.png` | nsaid-kidney-injury | dark navy and red background; Tagalog/English mix differs from guide text; 1024 px |

## Also confirmed in visual review (next batches)

- `ckd-understanding-overview.png` (understanding-ckd, fig 1): style fine; only the `© williamriveromd.com` pill needs replacing (attribution-only edit, no regeneration).
- `dkd-pat-04` to `dkd-pat-09`, `dkd-clin-02` (diabetes-kidneys): williamriveromd.com footer band with "Evidence. Compassion. Culture."; dkd-pat-09 is 1122 px portrait.
- `anemia-causes-infographic.png`, `anemia-diagnosis-infographic.png`, `anemia-hif-phi-mechanism.png` (anemia-management): 1024 px; causes card has a navy band.
- `ckd-mistake1` to `ckd-mistake5` (ckd-top5-mistakes): 1024 px; mistake 1 is dark purple/black; mistake 3 carries a "William Rivero, MD" logo lockup.
- `ckd-statistics-ph-overview.png`: tiny text, doctor credit.
- `heart-failure-ckd-hero.png`, `-cardiorenal-types`, `-four-pillars`, `-md-np-thresholds`: williamriveromd.com credit.
- `iron-hero.png` (understanding-iron): serif title, williamriveromd pill, 1024 px.
- `transplant-allograft-failure-overview.png`, `pd-overview-infographic.png`, `dialysis-fluid-management-overview.png`: tiny-text 2:3 portrait posters with doctor credit.
- `alcohol-ckd-*` (4 files), `nsaid-philippines-guide.png`, `stem-cells-*`, `ckd-holistic-overview.png`, `ckd-children-*`: 1024 px older set, several dark.
- `dengue-aki-*` and `dengue-clin-*` (16 files): whole set on dark navy backgrounds.
- `obesity-ckd-*`, `microbiome-*`, `pkd-*`, `tb-renal-pathology-cross-section.png`, `uremic-toxin-hero-overview.png`: dark backgrounds.

## Content notes for Dr. Rivero (guide text, not images)

- `managing-hypertension.html` states "CKD target: <140/90 mmHg · CKD + Diabetes target: <130/80 mmHg (KDIGO 2024)" while the old overview image and its alt text say <130/80 for all CKD. KDIGO 2021 BP guidance suggests systolic <120 when tolerated. The batch 1 replacement shows no BP target at all, so it cannot contradict whatever the guide settles on. Worth a clinical review of the guide text.
- `dialysis-adequacy.html` says hemodialysis covers "9–12 hours per week"; the old hero said "Only 12 hrs". The replacement uses the guide wording.

## Full automated flag list (ranked)

| Score | File | Guide | Fig # | Flags |
|---|---|---|---|---|
| 7 | `da-hero.png` | dialysis-adequacy | 1 | old credit (williamriveromd.com / doctor name); low resolution (1024x1024) |
| 7 | `gout-hero.png` | gout-uric-acid | 1 | old credit (williamriveromd.com / doctor name); low resolution (1024x1024) |
| 7 | `ckd-new-agents-overview.png` | new-therapeutic-agents-ckd | 1 | dark background; low resolution (1024x1024) |
| 7 | `phosphorus-ckd-overview-infographic.png` | phosphorus-ckd | 1 | dark background; low resolution (1122x1402) |
| 7 | `sodium-hero.png` | sodium-salt-reduction-ckd | 1 | old credit (williamriveromd.com / doctor name); low resolution (1024x1024) |
| 6 | `ckd-statistics-ph-overview.png` | ckd-statistics-philippines | 1 | old credit (williamriveromd.com / doctor name) |
| 6 | `ckd-mistake1-stop-meds.png` | ckd-top5-mistakes | 2 | old credit (williamriveromd.com / doctor name); dark background; low resolution (1024x1024) |
| 6 | `dialysis-living-well-overview.png` | dialysis-prescription | 1 | old credit (williamriveromd.com / doctor name) |
| 6 | `dialysis-fluid-management-overview.png` | fluid-management-dialysis | 1 | low resolution (1024x1536) |
| 6 | `heart-failure-ckd-hero.png` | heart-failure-ckd | 1 | old credit (williamriveromd.com / doctor name) |
| 6 | `hd-modalities-overview.png` | hemodialysis-modalities | 1 | low resolution (1024x1024) |
| 6 | `kidney-transplant-overview.png` | kidney-transplant | 1 | low resolution (1024x1536) |
| 6 | `hypertension-ckd-overview.png` | managing-hypertension | 1 | low resolution (768x512) |
| 6 | `pd-overview-infographic.png` | peritoneal-dialysis-ckd | 1 | low resolution (1024x1536) |
| 6 | `potassium-hyperkalemia-overview.png` | potassium-hyperkalemia-ckd | 1 | low resolution (1024x1536) |
| 6 | `proteins-proteinuria-overview.png` | proteins-proteinuria | 1 | old credit (williamriveromd.com / doctor name) |
| 6 | `ckd-understanding-overview.png` | understanding-ckd | 1 | old credit (williamriveromd.com / doctor name) |
| 6 | `iron-hero.png` | understanding-iron | 1 | low resolution (1024x1024) |
| 5 | `anemia-pathophysiology-cascade.png` | anemia-management | 9 | dark background; low resolution (1024x1024) |
| 5 | `anemia-hd-contributors.png` | anemia-management | 14 | dark background; low resolution (1024x1024) |
| 5 | `ckd-mistake3-nephrotoxins.png` | ckd-top5-mistakes | 4 | old credit (williamriveromd.com / doctor name); low resolution (1024x1024) |
| 5 | `ckd-mistake4-skip-dialysis.png` | ckd-top5-mistakes | 5 | old credit (williamriveromd.com / doctor name); low resolution (1024x1024) |
| 5 | `dkd-pat-09-redflags.png` | diabetes-kidneys | 9 | old credit (williamriveromd.com / doctor name); low resolution (1122x1402) |
| 5 | `sglt2-ckd-mechanism.png` | new-therapeutic-agents-ckd | 2 | dark background; low resolution (1024x1024) |
| 5 | `nsaid-risk-groups.png` | nsaid-kidney-injury | 2 | dark background; low resolution (1024x1024) |
| 4 | `ckd-sick-day-rules-filipino-patient.png` | acute-kidney-injury-on-ckd | 4 | old credit (williamriveromd.com / doctor name) |
| 4 | `alcohol-ckd-hero.png` | alcohol-ckd | 1 | dark background; low resolution (1024x1024) |
| 4 | `anemia-causes-infographic.png` | anemia-management | 3 | low resolution (1024x1024) |
| 4 | `anemia-diagnosis-infographic.png` | anemia-management | 4 | low resolution (1024x1024) |
| 4 | `anemia-nutrition-infographic.png` | anemia-management | 7 | low resolution (1024x1024) |
| 4 | `anemia-hif-phi-mechanism.png` | anemia-management | 13 | low resolution (1024x1024) |
| 4 | `ckd-holistic-overview.png` | ckd-alternative-holistic-medicine | 1 | dark background; low resolution (1024x1024) |
| 4 | `ckd-root-causes-preventable.png` | ckd-statistics-philippines | 2 | dark background |
| 4 | `ckd-stages-iceberg.png` | ckd-statistics-philippines | 3 | dark background |
| 4 | `ckd-mistake2-protein.png` | ckd-top5-mistakes | 3 | low resolution (1024x1024) |
| 4 | `ckd-mistake5-skip-followup.png` | ckd-top5-mistakes | 6 | low resolution (1024x1024) |
| 4 | `dkd-pat-04-stages-infographic.png` | diabetes-kidneys | 4 | old credit (williamriveromd.com / doctor name) |
| 4 | `dkd-pat-05-monitoring.png` | diabetes-kidneys | 5 | old credit (williamriveromd.com / doctor name) |
| 4 | `dkd-pat-06-medications.png` | diabetes-kidneys | 6 | old credit (williamriveromd.com / doctor name) |
| 4 | `dkd-pat-07-targets.png` | diabetes-kidneys | 7 | old credit (williamriveromd.com / doctor name) |
| 4 | `dkd-pat-08-lifestyle-infographic.png` | diabetes-kidneys | 8 | old credit (williamriveromd.com / doctor name) |
| 4 | `dkd-clin-02-screening.png` | diabetes-kidneys | 11 | old credit (williamriveromd.com / doctor name) |
| 4 | `dialysis-coming-pre-eskd-overview-infographic.png` | dialysis-coming-pre-eskd | 1 | dark background; low resolution (1055x1491) |
| 4 | `dialysis-prescription-clinician-overview.png` | dialysis-prescription | 3 | low resolution (1024x1536) |
| 4 | `pet-overview.png` | dialysis-prescription | 4 | low resolution (1024x1536) |
| 4 | `eod-pat-filipino-kitchen.png` | eating-on-dialysis | 9 | low resolution (1122x1402) |
| 4 | `eod-clin-visual-abstract.png` | eating-on-dialysis | 11 | low resolution (1024x1536) |
| 4 | `fiber-patient-education-hero-market.webp` | fiber-patient-education | 1 | old credit (williamriveromd.com / doctor name); dark background |
| 4 | `filipino-dm-phenotype.png` | filipino-diabetic-diet | 2 | old credit (williamriveromd.com / doctor name) |
| 4 | `rice-cooling-resistant-starch.png` | filipino-diabetic-diet | 6 | low resolution (1122x1402) |
| 4 | `star-fruit-ckd-warning.png` | filipino-diabetic-diet | 8 | low resolution (1024x1536) |
| 4 | `filipino-dishes-modify-vs-limit.png` | filipino-diabetic-diet | 11 | low resolution (1149x1369) |
| 4 | `dm-ckd-diet-transition-zones.png` | filipino-diabetic-diet | 13 | low resolution (1199x1312) |
| 4 | `sglt2-glp1-stop-before-fasting.png` | filipino-diabetic-diet | 14 | low resolution (1024x1536) |
| 4 | `ph-food-label-reading-dm.png` | filipino-diabetic-diet | 15 | low resolution (1024x1536) |
| 4 | `dm-philippines-stats-card.png` | filipino-diabetic-diet | 16 | low resolution (1197x1315) |
| 4 | `dm-diet-evidence-summary.png` | filipino-diabetic-diet | 17 | low resolution (1149x1369) |
| 4 | `hba1c-reduction-diet-vs-drugs.png` | filipino-diabetic-diet | 18 | low resolution (1024x1536) |
| 4 | `filipino-dm-macronutrient-targets.png` | filipino-diabetic-diet | 19 | low resolution (1159x1358) |
| 4 | `rnd-referral-decision-tree.png` | filipino-diabetic-diet | 20 | low resolution (1024x1536) |
| 4 | `dm-drug-diet-interaction-matrix.png` | filipino-diabetic-diet | 21 | low resolution (1024x1536) |
| 4 | `sglt2-dka-euglycemic-risk.png` | filipino-diabetic-diet | 22 | low resolution (1024x1536) |
| 4 | `sulfonylurea-hypoglycemia-meal-timing.png` | filipino-diabetic-diet | 23 | low resolution (1024x1536) |
| 4 | `heart-failure-ckd-cardiorenal-types.png` | heart-failure-ckd | 2 | old credit (williamriveromd.com / doctor name) |
| 4 | `heart-failure-ckd-four-pillars.png` | heart-failure-ckd | 5 | old credit (williamriveromd.com / doctor name) |
| 4 | `heart-failure-ckd-md-np-thresholds.png` | heart-failure-ckd | 8 | old credit (williamriveromd.com / doctor name) |
| 4 | `hd-diffusion-convection.png` | hemodialysis-modalities | 2 | low resolution (1024x1024) |
| 4 | `hd-modalities-comparison.png` | hemodialysis-modalities | 3 | low resolution (1024x1024) |
| 4 | `transplant-allograft-failure-overview.png` | kidney-transplant | 2 | low resolution (1024x1536) |
| 4 | `hypertension-organ-damage-map.png` | managing-hypertension | 3 | dark background |
| 4 | `hypertension-home-bp-monitoring.png` | managing-hypertension | 6 | dark background |
| 4 | `ckd-new-agents-pipeline.png` | new-therapeutic-agents-ckd | 3 | low resolution (1024x1024) |
| 4 | `nsaid-philippines-guide.png` | nsaid-kidney-injury | 3 | low resolution (1024x1024) |
| 4 | `glomerular-defense-system.png` | proteins-proteinuria | 3 | low resolution (1024x1536) |
| 4 | `stem-cells-ckd-overview.png` | stem-cells-ckd | 1 | dark background; low resolution (1024x1024) |
| 4 | `understanding-ckd-causes-comparison.png` | understanding-ckd | 3 | old credit (williamriveromd.com / doctor name) |
| 4 | `understanding-ckd-lab-targets.png` | understanding-ckd | 4 | old credit (williamriveromd.com / doctor name) |
| 4 | `understanding-ckd-management-steps.png` | understanding-ckd | 5 | old credit (williamriveromd.com / doctor name) |
| 3 | `anti-gbm-disease-07-kidney-lung-sigil.png` | anti-gbm-disease | 1 | low resolution (1024x1024) |
| 3 | `buko-ckd-hero-market-temptation.png` | buko-juice-alkaline-water-ckd | 1 | dark background |
| 3 | `caffeine-ckd-hero.png` | caffeine-ckd | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `calcium-disorders-and-kidney-stones-07-red-flag-signs.png` | calcium-disorders-and-kidney-stones | 1 | low resolution (1024x1024) |
| 3 | `calcium-iron-vitamin-e-safety-01-six-risk-factors.png` | calcium-iron-vitamin-e-safety | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `cardiovascular-death-dialysis-00-hero-editorial.png` | cardiovascular-death-dialysis | 1 | dark background |
| 3 | `ckd-caregiver-overview.png` | caregiver-guide-ckd | 1 | low resolution (1024x1536) |
| 3 | `cholesterol-diet-guide-hero.png` | cholesterol-diet-guide | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `ckd-children-hero-overview.png` | ckd-children-young-adults | 1 | low resolution (1024x1024) |
| 3 | `ckd-children-md-monitoring-matrix.png` | ckd-children-young-adults | 14 | old credit (williamriveromd.com / doctor name); dark background; low resolution (1024x1024) |
| 3 | `ckd-friendly-recipes-overview.webp` | ckd-friendly-recipes | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `ckd-friendly-recipes-regional-overview.webp` | ckd-friendly-recipes-regional | 0 | old credit (williamriveromd.com / doctor name) |
| 3 | `ckd-recipe-analyzer-overview.png` | ckd-recipe-analyzer | 1 | low resolution (1024x1536) |
| 3 | `code-blue-first-5-minutes-algorithm.png` | code-blue-acls-dialysis-unit | 1 | low resolution (1024x1536) |
| 3 | `dengue-aki-hero.png` | dengue-aki-kidney | 1 | dark background |
| 3 | `dialysis-water-treatment-systems-vignette-hero.png` | dialysis-water-treatment-systems | 0 | old credit (williamriveromd.com / doctor name) |
| 3 | `dyslipidemia-stepwise-therapy.webp` | dyslipidemia-2026 | 1 | dark background |
| 3 | `hantavirus-ckd-pat-00-hero.png` | hantavirus-ckd | 1 | dark background |
| 3 | `hematuria-gross-vs-microscopic.png` | hematuria-blood-in-urine | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `hdf-mechanism-figure.png` | hemodiafiltration-deep-dive | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `hd-arrhythmia-cardiac-monitor-ecg-irregular.png` | hemodialysis-complications | 1 | dark background |
| 3 | `hepatorenal-syndrome-aki-01-liver-kidney-sigil.png` | hepatorenal-syndrome-aki | 1 | low resolution (1024x1024) |
| 3 | `hivan-hero.webp` | hivan-hiv-kidney-disease | 0 | dark background |
| 3 | `hmo-ckd-coverage-vignette-hero.png` | hmo-ckd-coverage | 0 | old credit (williamriveromd.com / doctor name) |
| 3 | `hmo-ckd-coverage-hero.png` | hmo-ckd-coverage | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `home-hemodialysis-philippines-og.png` | home-hemodialysis-philippines | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `kidney-cancers-hero-overview.png` | kidney-cancers | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `magnesium-supplements-ckd-01-gut-kidney-bone-sigil.png` | magnesium-supplements-ckd | 1 | low resolution (1024x1024) |
| 3 | `renal-clearance-drug-accumulation-visual-aid-hybrid-v2.png` | medicines-and-your-kidneys | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `metabolic-acidosis-ckd-patient-infographic.png` | metabolic-acidosis-ckd | 1 | low resolution (1024x1024) |
| 3 | `microbiome-what-gut-health.png` | microbiome-probiotics-health | 1 | dark background |
| 3 | `obesity-ckd-ucurve-reverse-epidemiology-infographic.png` | obesity-ckd | 1 | low resolution (1024x1024) |
| 3 | `organ-donation-ph-overview.png` | organ-donation-philippines | 0 | old credit (williamriveromd.com / doctor name) |
| 3 | `organ-donation-ph-od-05-myths-vs-facts.png` | organ-donation-philippines | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `philhealth-z-three-packages.png` | philhealth-z-packages | 1 | low resolution (1024x1024) |
| 3 | `pkd-adpkd-vs-arpkd-comparison-diptych.png` | polycystic-kidney-disease | 1 | dark background |
| 3 | `pwd-card-ckd-hero.png` | pwd-card-ckd | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `substance-abuse-ckd-hero.png` | substance-abuse-ckd | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `thalassemia-ckd-overview.png` | thalassemia-ckd | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `thyroid-ckd-mechanism.png` | thyroid-ckd | 1 | old credit (williamriveromd.com / doctor name) |
| 3 | `tropical-infection-aki-07-warning-signs.png` | tropical-infection-aki | 1 | low resolution (1024x1024) |
| 3 | `tb-renal-pathology-cross-section.png` | tuberculosis-kidney-disease | 1 | dark background |
| 3 | `uremic-pruritus-infographic.png` | uremic-pruritus-ckd | 1 | low resolution (1024x1536) |
| 3 | `uremic-toxin-hero-overview.png` | uremic-toxin-precursors | 0 | dark background |
| 3 | `when-should-dialysis-start-04-urgent-vs-planned.png` | when-should-dialysis-start | 1 | low resolution (1024x1536) |
| 3 | `zbb-philhealth-overview.png` | zero-balance-billing-philhealth | 1 | low resolution (1024x1536) |
| 2 | `alcohol-ckd-standard-drinks.png` | alcohol-ckd | 2 | dark background; low resolution (1024x1024) |
| 2 | `calcium-iron-vitamin-e-safety-04-vitamin-e-bleeding.png` | calcium-iron-vitamin-e-safety | 4 | old credit (williamriveromd.com / doctor name); dark background |
| 2 | `calcium-iron-vitamin-e-safety-md-01-iron-threshold-algorithm.png` | calcium-iron-vitamin-e-safety | 6 | old credit (williamriveromd.com / doctor name); dark background |
| 2 | `ckd-associated-osteoporosis-04-workup-algorithm.png` | ckd-associated-osteoporosis | 4 | old credit (williamriveromd.com / doctor name); low resolution (1024x1536) |
| 2 | `ckd-children-transition-care.png` | ckd-children-young-adults | 5 | dark background; low resolution (1024x1024) |
| 2 | `dengue-aki-07-red-flags-card.png` | dengue-aki-kidney | 9 | dark background; low resolution (1122x1402) |
| 2 | `epilepsy-seizures-ckd-status-algo.png` | epilepsy-seizures-ckd | 2 | old credit (williamriveromd.com / doctor name); low resolution (1024x1536) |
| 2 | `hdf-outcomes-infographic.png` | hemodiafiltration-deep-dive | 3 | old credit (williamriveromd.com / doctor name); low resolution (1122x1402) |
| 2 | `lupus-nephritis-ph-sle-epidemiology.png` | lupus-nephritis | 12 | old credit (williamriveromd.com / doctor name); low resolution (1024x1024) |
| 2 | `obesity-ckd-weightloss-targets-ckd-stages.png` | obesity-ckd | 8 | dark background; low resolution (1024x1536) |
| 2 | `obesity-ckd-bariatric-sleeve-gastrectomy-transplant.png` | obesity-ckd | 11 | dark background; low resolution (1024x1536) |
| 2 | `obesity-ckd-visual-clinical-abstract-umj.png` | obesity-ckd | 15 | dark background; low resolution (1024x1536) |
| 2 | `organ-donation-ph-kd-02-donation-process-flow.png` | organ-donation-philippines | 5 | old credit (williamriveromd.com / doctor name); low resolution (1024x1536) |
| 2 | `philhealth-pd-kt-coverage.png` | philhealth-z-packages | 3 | dark background; low resolution (1024x1024) |
| 2 | `prostate-enlargement-treatment-ladder.png` | prostate-enlargement | 3 | old credit (williamriveromd.com / doctor name); low resolution (1024x1536) |
| 2 | `pwd-card-ckd-documents.png` | pwd-card-ckd | 3 | old credit (williamriveromd.com / doctor name); low resolution (1024x1536) |
| 2 | `stem-cells-science.png` | stem-cells-ckd | 2 | dark background; low resolution (1024x1024) |
| 1 | `adding-peritoneal-dialysis-program-03-phase-gate-roadmap.png` | adding-peritoneal-dialysis-program | 3 | low resolution (1024x1536) |
| 1 | `adding-peritoneal-dialysis-program-05-peritonitis-tracer.png` | adding-peritoneal-dialysis-program | 5 | low resolution (1024x1536) |
| 1 | `aki-biomarkers-routine-care-04-decision-pathway.png` | aki-biomarkers-routine-care | 6 | low resolution (1024x1536) |
| 1 | `aki-does-not-end-at-discharge-03-medication-restart.png` | aki-does-not-end-at-discharge | 3 | low resolution (1024x1536) |
| 1 | `aki-icu-dialysis-decisions-09-comfort-care.png` | aki-icu-dialysis-decisions | 7 | low resolution (1024x1024) |
| 1 | `aki-icu-dialysis-decisions-10-questions-card.png` | aki-icu-dialysis-decisions | 8 | low resolution (1024x1536) |
| 1 | `aki-icu-dialysis-decisions-11-what-krt-replaces.png` | aki-icu-dialysis-decisions | 9 | low resolution (1024x1024) |
| 1 | `al-amyloidosis-kidneys-09-care-sigil.png` | al-amyloidosis-kidneys | 7 | low resolution (1024x1024) |
| 1 | `al-amyloidosis-kidneys-05-discordant-pathway.png` | al-amyloidosis-kidneys | 10 | low resolution (1024x1536) |
| 1 | `alcohol-ckd-drug-interactions.png` | alcohol-ckd | 3 | low resolution (1024x1024) |
| 1 | `alcohol-ckd-replacement.png` | alcohol-ckd | 4 | low resolution (1024x1024) |
| 1 | `anca-vasculitis-06-induction-algorithm.png` | anca-vasculitis | 8 | low resolution (1024x1536) |
| 1 | `anti-gbm-disease-16-regimen-card.png` | anti-gbm-disease | 13 | low resolution (1024x1536) |
| 1 | `anti-gbm-disease-04-first-24-hours.png` | anti-gbm-disease | 14 | low resolution (1024x1536) |
| 1 | `anti-gbm-disease-15-who-to-treat.png` | anti-gbm-disease | 15 | low resolution (1024x1536) |
| 1 | `anti-gbm-disease-21-philippine-pathway.png` | anti-gbm-disease | 21 | low resolution (1024x1536) |
| 1 | `born-small-kidneys-for-life-06-clinician-pathway.png` | born-small-kidneys-for-life | 4 | low resolution (1024x1536) |
| 1 | `buko-juice-composition-electrolytes.png` | buko-juice-alkaline-water-ckd | 2 | dark background |
| 1 | `alkaline-water-machine-substitution.png` | buko-juice-alkaline-water-ckd | 4 | dark background |
| 1 | `caffeine-ckd-stage-guide.png` | caffeine-ckd | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `cakut-10-testing-and-follow-up-algorithm.png` | cakut-congenital-kidney-anomalies | 14 | low resolution (1024x1536) |
| 1 | `calcium-disorders-and-kidney-stones-08-calcium-three-helpers.png` | calcium-disorders-and-kidney-stones | 3 | low resolution (1024x1024) |
| 1 | `calcium-disorders-and-kidney-stones-13-hypocalcemia-workup-algorithm.png` | calcium-disorders-and-kidney-stones | 11 | low resolution (1024x1536) |
| 1 | `calcium-disorders-and-kidney-stones-16-acute-stone-pathway.png` | calcium-disorders-and-kidney-stones | 15 | low resolution (1024x1536) |
| 1 | `calcium-iron-vitamin-e-safety-02-elemental-calcium.png` | calcium-iron-vitamin-e-safety | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `calcium-iron-vitamin-e-safety-03-hepcidin-gate.png` | calcium-iron-vitamin-e-safety | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `calcium-iron-vitamin-e-safety-05-ckd-stage-matrix.png` | calcium-iron-vitamin-e-safety | 5 | old credit (williamriveromd.com / doctor name) |
| 1 | `ckm-sglt2i-pleiotropy-visual-aid-hybrid-v2.png` | cardio-kidney-metabolic-syndrome | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `ckm-triad-overview-visual-aid-hybrid-v2.png` | cardio-kidney-metabolic-syndrome | 4 | old credit (williamriveromd.com / doctor name) |
| 1 | `cardiovascular-death-dialysis-01-hd-cardiac-cycle.png` | cardiovascular-death-dialysis | 3 | dark background |
| 1 | `cardiovascular-death-dialysis-md-01-clinical-reference.png` | cardiovascular-death-dialysis | 4 | low resolution (1024x1536) |
| 1 | `cholesterol-roles-infographic.png` | cholesterol-diet-guide | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `ckd-holistic-traffic-light.png` | ckd-alternative-holistic-medicine | 2 | low resolution (1024x1024) |
| 1 | `ckd-holistic-filipino-herbs.png` | ckd-alternative-holistic-medicine | 3 | low resolution (1024x1024) |
| 1 | `ckd-preg-04-monitoring-timeline.png` | ckd-and-pregnancy | 5 | low resolution (1024x1536) |
| 1 | `ckd-preg-05-dialysis-protocol.png` | ckd-and-pregnancy | 6 | low resolution (1024x1536) |
| 1 | `ckd-preg-06-transplant-checklist.png` | ckd-and-pregnancy | 7 | low resolution (1024x1536) |
| 1 | `ckd-associated-osteoporosis-02-umbrella-tmv.png` | ckd-associated-osteoporosis | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `ckd-associated-osteoporosis-05-master-algorithm.png` | ckd-associated-osteoporosis | 5 | low resolution (1024x1536) |
| 1 | `ckd-blood-pressure-target-standardized-02-applicability-pathway.png` | ckd-blood-pressure-target-standardized | 3 | low resolution (1024x1536) |
| 1 | `ckd-blood-pressure-target-standardized-03-philippine-workflow.png` | ckd-blood-pressure-target-standardized | 4 | low resolution (1024x1536) |
| 1 | `ckd-children-causes-comparison.png` | ckd-children-young-adults | 2 | low resolution (1024x1024) |
| 1 | `ckd-children-age-spectrum.png` | ckd-children-young-adults | 3 | low resolution (1024x1024) |
| 1 | `ckd-children-school-social.png` | ckd-children-young-adults | 4 | low resolution (1024x1024) |
| 1 | `ckd-children-transition-checklist.png` | ckd-children-young-adults | 6 | low resolution (1024x1024) |
| 1 | `ckd-children-mental-health.png` | ckd-children-young-adults | 7 | low resolution (1024x1024) |
| 1 | `ckd-children-md-epidemiology.png` | ckd-children-young-adults | 8 | low resolution (1024x1024) |
| 1 | `ckd-children-md-etiology-algorithm.png` | ckd-children-young-adults | 9 | low resolution (1024x1024) |
| 1 | `ckd-children-md-staging-growth.png` | ckd-children-young-adults | 10 | low resolution (1024x1024) |
| 1 | `ckd-children-md-transition-timeline.png` | ckd-children-young-adults | 11 | low resolution (1024x1024) |
| 1 | `ckd-children-md-management-bp.png` | ckd-children-young-adults | 12 | low resolution (1024x1024) |
| 1 | `ckd-children-md-immunosuppression.png` | ckd-children-young-adults | 13 | low resolution (1024x1024) |
| 1 | `ckd-monthly-cost-waterfall-philippines.png` | ckd-financial-stress | 2 | low resolution (1122x1402) |
| 1 | `climate-extremes-kidney-care-07-disaster-roadmap.png` | climate-extremes-kidney-care | 6 | low resolution (1024x1536) |
| 1 | `code-blue-rebound-pulmonary-congestion.png` | code-blue-acls-dialysis-unit | 5 | old credit (williamriveromd.com / doctor name) |
| 1 | `dialysis-code-blue-acls-algorithm.png` | code-blue-acls-dialysis-unit | 8 | low resolution (1024x1536) |
| 1 | `acls-adult-cardiac-arrest-algorithm.png` | code-blue-acls-dialysis-unit | 9 | low resolution (1024x1536) |
| 1 | `acls-adult-bls-aed-algorithm.png` | code-blue-acls-dialysis-unit | 10 | low resolution (1024x1536) |
| 1 | `acls-adult-bradycardia-algorithm.png` | code-blue-acls-dialysis-unit | 11 | low resolution (1024x1536) |
| 1 | `acls-adult-tachycardia-algorithm.png` | code-blue-acls-dialysis-unit | 12 | low resolution (1024x1536) |
| 1 | `airway-difficult-failed-intubation-algorithm.png` | code-blue-acls-dialysis-unit | 14 | low resolution (1024x1536) |
| 1 | `bls-opioid-associated-emergency-algorithm.png` | code-blue-acls-dialysis-unit | 15 | low resolution (1024x1536) |
| 1 | `complement-mediated-kidney-disease-06-c3g-pathway.png` | complement-mediated-kidney-disease | 7 | low resolution (1024x1536) |
| 1 | `complement-mediated-kidney-disease-05-tma-algorithm.png` | complement-mediated-kidney-disease | 8 | low resolution (1024x1536) |
| 1 | `complement-targeted-therapy-kidney-disease-04-tma-pathway.png` | complement-targeted-therapy-kidney-disease | 4 | low resolution (1024x1536) |
| 1 | `dengue-clin-hero.png` | dengue-aki-kidney | 2 | dark background |
| 1 | `dengue-aki-01-overview.png` | dengue-aki-kidney | 3 | dark background |
| 1 | `dengue-aki-02-mechanisms.png` | dengue-aki-kidney | 4 | dark background |
| 1 | `dengue-aki-03-fluid-paradox.png` | dengue-aki-kidney | 5 | dark background |
| 1 | `dengue-aki-04-phase-timeline.png` | dengue-aki-kidney | 6 | dark background |
| 1 | `dengue-aki-05-compare-fevers.png` | dengue-aki-kidney | 7 | dark background |
| 1 | `dengue-aki-06-ckd-risk.png` | dengue-aki-kidney | 8 | dark background |
| 1 | `dengue-aki-08-labs..png` | dengue-aki-kidney | 10 | dark background |
| 1 | `dengue-clin-01-kdigo-phenotype-tree.png` | dengue-aki-kidney | 11 | old credit (williamriveromd.com / doctor name) |
| 1 | `dengue-clin-02-fluid-algorithm.png` | dengue-aki-kidney | 12 | dark background |
| 1 | `dengue-clin-03-ckd-protocol-card.png` | dengue-aki-kidney | 13 | dark background |
| 1 | `dengue-clin-04-rhabdo-pathway.png` | dengue-aki-kidney | 14 | dark background |
| 1 | `diabetes-tests-07-confirm-diagnosis.png` | diabetes-tests | 5 | low resolution (1024x1536) |
| 1 | `diabetes-tests-15-low-sugar-action.png` | diabetes-tests | 14 | low resolution (1024x1536) |
| 1 | `diabetes-tests-11-kidney-marrow-sugar-sigil.png` | diabetes-tests | 16 | low resolution (1024x1024) |
| 1 | `diabetes-tests-18-ada-dx-algorithm.png` | diabetes-tests | 18 | low resolution (1024x1536) |
| 1 | `diabetes-tests-19-a1c-gmi-workup.png` | diabetes-tests | 20 | low resolution (1024x1536) |
| 1 | `pre-eskd-philhealth-zbenefit-documents-organized.png` | dialysis-coming-pre-eskd | 5 | dark background |
| 1 | `dialysis-coming-pre-eskd-clinician-quickguide.png` | dialysis-coming-pre-eskd | 6 | dark background |
| 1 | `dialysis-cramps-abi-tbi-algorithm.png` | dialysis-cramps-stasis-pigmentation | 12 | old credit (williamriveromd.com / doctor name) |
| 1 | `dialysis-cramps-management-tiers-workflow.png` | dialysis-cramps-stasis-pigmentation | 13 | old credit (williamriveromd.com / doctor name) |
| 1 | `wts-golden-rule-decision-flow.png` | dialysis-water-treatment-systems | 9 | low resolution (1024x1536) |
| 1 | `difficult-to-control-hypertension-05-consultation-algorithm.png` | difficult-to-control-hypertension | 7 | low resolution (1152x1536) |
| 1 | `dry-weight-determination-04-probing-flowchart.png` | dry-weight-determination | 5 | low resolution (1024x1536) |
| 1 | `dysnatremia-03-tonicity-first.png` | dysnatremia | 6 | low resolution (1024x1536) |
| 1 | `dysnatremia-04-hyponatremia-pathway.png` | dysnatremia | 7 | low resolution (1024x1536) |
| 1 | `eos-kidney-05-red-flags.png` | eosinophilia-kidney-disease-clinician | 3 | low resolution (1024x1024) |
| 1 | `eos-kidney-20-autoinfection-loop.png` | eosinophilia-kidney-disease-clinician | 6 | low resolution (1024x1024) |
| 1 | `eos-kidney-08-eosinophil-journey.png` | eosinophilia-kidney-disease-clinician | 13 | low resolution (1024x1024) |
| 1 | `eos-kidney-decision-pathway.png` | eosinophilia-kidney-disease-clinician | 17 | low resolution (1024x1536) |
| 1 | `eos-kidney-13-steroid-decision.png` | eosinophilia-kidney-disease-clinician | 20 | low resolution (1024x1536) |
| 1 | `eos-kidney-18-dialysis-reaction-card.png` | eosinophilia-kidney-disease-clinician | 26 | low resolution (1024x1536) |
| 1 | `eos-kidney-25-bedside-checklist.png` | eosinophilia-kidney-disease-clinician | 33 | low resolution (1024x1536) |
| 1 | `epo-resistant-renal-anemia-08-organ-crosstalk-sigil.png` | epo-resistant-renal-anemia | 4 | old credit (williamriveromd.com / doctor name) |
| 1 | `esa-cancer-kim-2026.png` | esa-dose-cancer-risk | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `exercise-ckd-calculator-ui.png` | exercise-guide-ckd | 13 | low resolution (1024x1536) |
| 1 | `fenofibrate-creatinine-kidney-function-md-02-decision-pathway.png` | fenofibrate-creatinine-kidney-function | 4 | low resolution (1024x1536) |
| 1 | `fiber-patient-education-cholesterol-mechanism-infographic.webp` | fiber-patient-education | 5 | old credit (williamriveromd.com / doctor name) |
| 1 | `fiber-patient-education-constipation-comparison-infographic.webp` | fiber-patient-education | 9 | old credit (williamriveromd.com / doctor name) |
| 1 | `hd-volume-bp-tolerance-clinician-05-multiorgan-sigil.png` | hd-volume-bp-tolerance-clinician | 2 | low resolution (1024x1024) |
| 1 | `hd-volume-bp-tolerance-clinician-07-p01-recurrent-idh.png` | hd-volume-bp-tolerance-clinician | 7 | low resolution (1024x1536) |
| 1 | `hd-volume-bp-tolerance-clinician-08-p02-congested-intolerant.png` | hd-volume-bp-tolerance-clinician | 8 | low resolution (1024x1536) |
| 1 | `hd-volume-bp-tolerance-clinician-14-incremental-hd-selection.png` | hd-volume-bp-tolerance-clinician | 13 | low resolution (1024x1536) |
| 1 | `hd-volume-bp-tolerance-clinician-16-symptom-cycle-map.png` | hd-volume-bp-tolerance-clinician | 16 | low resolution (1024x1024) |
| 1 | `hd-volume-bp-tolerance-clinician-18-unit-review-cycle.png` | hd-volume-bp-tolerance-clinician | 18 | low resolution (1024x1024) |
| 1 | `hematuria-three-tube-test.png` | hematuria-blood-in-urine | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `hematuria-rbc-morphology.png` | hematuria-blood-in-urine | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `hematuria-igan-timeline.png` | hematuria-blood-in-urine | 4 | old credit (williamriveromd.com / doctor name) |
| 1 | `hematuria-triage.png` | hematuria-blood-in-urine | 5 | old credit (williamriveromd.com / doctor name) |
| 1 | `hematuria-clin-08-referral.png` | hematuria-blood-in-urine | 15 | dark background |
| 1 | `hdf-selection-algorithm.png` | hemodiafiltration-deep-dive | 5 | low resolution (1024x1536) |
| 1 | `hemodiafiltration-new-standard-13-questions-card.png` | hemodiafiltration-new-standard | 8 | low resolution (1024x1536) |
| 1 | `hemodialysis-access-lifeline-12-urgent-signs.png` | hemodialysis-access-lifeline | 7 | low resolution (1024x1536) |
| 1 | `hemodialysis-access-lifeline-09-monitoring-vs-surveillance.png` | hemodialysis-access-lifeline | 15 | low resolution (1024x1536) |
| 1 | `hemodialysis-access-lifeline-10-rescue-algorithm.png` | hemodialysis-access-lifeline | 16 | low resolution (1024x1536) |
| 1 | `hemodialysis-access-lifeline-13-access-heart-crosstalk.png` | hemodialysis-access-lifeline | 18 | low resolution (1024x1024) |
| 1 | `hd-headache-disequilibrium-patient-dialysis.png` | hemodialysis-complications | 3 | dark background |
| 1 | `hd-elderly-ckm-infographic.png` | hemodialysis-elderly | 2 | low resolution (1122x1402) |
| 1 | `hemoperfusion-cytokine-storm.png` | hemoperfusion-blood-purification | 2 | dark background |
| 1 | `hepatorenal-syndrome-aki-05-four-elements-card.png` | hepatorenal-syndrome-aki | 5 | low resolution (1024x1536) |
| 1 | `hepatorenal-syndrome-aki-06-first-shift-algorithm.png` | hepatorenal-syndrome-aki | 6 | low resolution (1024x1536) |
| 1 | `hepatorenal-syndrome-aki-10-safety-gate.png` | hepatorenal-syndrome-aki | 10 | low resolution (1024x1536) |
| 1 | `highly-sensitized-kidney-transplant-candidates-clinician-03-access-staircase.png` | highly-sensitized-kidney-transplant-candidates-clinician | 3 | low resolution (1024x1536) |
| 1 | `hmo-ckd-coverage-denial-algorithm.png` | hmo-ckd-coverage | 3 | low resolution (1024x1536) |
| 1 | `hmo-ckd-coverage-preexisting-timeline.png` | hmo-ckd-coverage | 4 | old credit (williamriveromd.com / doctor name) |
| 1 | `hmo-ckd-coverage-safety-nets.png` | hmo-ckd-coverage | 8 | old credit (williamriveromd.com / doctor name) |
| 1 | `home-hemodialysis-philippines-household.png` | home-hemodialysis-philippines | 4 | old credit (williamriveromd.com / doctor name) |
| 1 | `home-hemodialysis-philippines-readiness-gates.png` | home-hemodialysis-philippines | 7 | low resolution (1024x1536) |
| 1 | `how-to-properly-assess-kidney-function-05-which-kidney-test-algorithm.png` | how-to-properly-assess-kidney-function | 6 | low resolution (1024x1536) |
| 1 | `hypophosphatemia-phosphate-wasting-03-three-doors.png` | hypophosphatemia-phosphate-wasting | 6 | low resolution (1024x1536) |
| 1 | `hypophosphatemia-phosphate-wasting-05-fgf23-fork.png` | hypophosphatemia-phosphate-wasting | 8 | low resolution (1024x1536) |
| 1 | `hypophosphatemia-phosphate-wasting-12-post-transplant-sigil.png` | hypophosphatemia-phosphate-wasting | 14 | low resolution (1024x1024) |
| 1 | `igan-clinician-overview.png` | igan-guide | 3 | low resolution (1024x1536) |
| 1 | `incremental-dialysis-06-incremental-hd-algorithm.png` | incremental-dialysis | 8 | low resolution (1024x1536) |
| 1 | `inflammation-in-dialysis-04-assessment-pathway.png` | inflammation-in-dialysis | 12 | low resolution (1199x1312) |
| 1 | `interorgan-crosstalk-kidney-health-disease-14-one-habit-many-organs.png` | interorgan-crosstalk-kidney-health-disease | 8 | low resolution (1024x1024) |
| 1 | `kidney-brain-axis-cognitive-dysfunction-ckd-11-protect-brain-and-kidneys.png` | kidney-brain-axis-cognitive-dysfunction-ckd | 9 | low resolution (1024x1024) |
| 1 | `kidney-brain-axis-cognitive-dysfunction-ckd-05-acute-vs-progressive-algorithm.png` | kidney-brain-axis-cognitive-dysfunction-ckd | 14 | low resolution (1024x1536) |
| 1 | `kidney-brain-axis-cognitive-dysfunction-ckd-17-medication-review-card.png` | kidney-brain-axis-cognitive-dysfunction-ckd | 17 | low resolution (1024x1536) |
| 1 | `kidney-functions-immune.png` | kidney-functions | 19 | low resolution (1024x1536) |
| 1 | `kidney-functions-homeostasis.png` | kidney-functions | 22 | low resolution (1024x1536) |
| 1 | `kidney-functions-ckd-cascade.png` | kidney-functions | 24 | low resolution (1024x1536) |
| 1 | `leptospirosis-multiorgan-red-flags.png` | leptospirosis-nephropathy | 7 | low resolution (1024x1024) |
| 1 | `loop-diuretics-08-stepped-decongestion-algorithm.png` | loop-diuretics | 13 | low resolution (1024x1536) |
| 1 | `lupus-nephritis-md-01-clinician-quickguide.png` | lupus-nephritis | 11 | low resolution (1024x1536) |
| 1 | `lupus-nephritis-md-02-decision-algorithm.png` | lupus-nephritis | 13 | low resolution (1149x1369) |
| 1 | `magnesium-supplements-ckd-04-elemental-ladder.png` | magnesium-supplements-ckd | 4 | low resolution (1024x1536) |
| 1 | `magnesium-supplements-ckd-08-decision-pathway.png` | magnesium-supplements-ckd | 8 | low resolution (1024x1536) |
| 1 | `triple-whammy-arteriole-visual-aid-hybrid-v2.png` | medicines-and-your-kidneys | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `brown-bag-medication-review-visual-aid-hybrid-v2.png` | medicines-and-your-kidneys | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `metabolic-acidosis-ckd-clinician-infographic.png` | metabolic-acidosis-ckd | 3 | low resolution (1024x1024) |
| 1 | `metabolic-acidosis-ckd-diagnosis-algorithm.png` | metabolic-acidosis-ckd | 4 | low resolution (1024x1536) |
| 1 | `metabolic-reprogramming-dkd-four-shields-infographic.png` | metabolic-reprogramming-dkd | 5 | low resolution (1024x1024) |
| 1 | `metabolic-reprogramming-dkd-warning-signs-infographic.png` | metabolic-reprogramming-dkd | 9 | low resolution (1024x1536) |
| 1 | `metabolic-reprogramming-dkd-fuel-crosstalk-sigil.png` | metabolic-reprogramming-dkd | 10 | low resolution (1024x1024) |
| 1 | `metabolic-reprogramming-dkd-bedside-algorithm-infographic.png` | metabolic-reprogramming-dkd | 18 | low resolution (1024x1792) |
| 1 | `microbiome-directed-supplements-for-kidney-health-14-gut-kidney-sigil.png` | microbiome-directed-supplements-for-kidney-health | 12 | low resolution (1024x1024) |
| 1 | `microbiome-directed-supplements-for-kidney-health-16-constipation-ckd-algorithm.png` | microbiome-directed-supplements-for-kidney-health | 16 | low resolution (1024x1536) |
| 1 | `microbiome-directed-supplements-for-kidney-health-20-probiotic-safety-triage.png` | microbiome-directed-supplements-for-kidney-health | 20 | low resolution (1024x1536) |
| 1 | `microbiome-biotics-toolbox.png` | microbiome-probiotics-health | 2 | dark background |
| 1 | `microbiome-phage-ckd.png` | microbiome-probiotics-health | 3 | dark background |
| 1 | `neonatal-acute-kidney-injury-clinician-03-diagnostic-pathway.png` | neonatal-acute-kidney-injury-clinician | 3 | low resolution (1024x1536) |
| 1 | `neonatal-acute-kidney-injury-clinician-04-baby-ninja-workflow.png` | neonatal-acute-kidney-injury-clinician | 5 | low resolution (1024x1024) |
| 1 | `neonatal-acute-kidney-injury-clinician-07-followup-router.png` | neonatal-acute-kidney-injury-clinician | 7 | low resolution (1024x1536) |
| 1 | `nephritic-syndromes-05-first-hours-algorithm.png` | nephritic-syndromes | 8 | low resolution (1024x1536) |
| 1 | `nephrotic-syndrome-10-steroid-safety-card.png` | nephrotic-syndrome | 8 | low resolution (1024x1024) |
| 1 | `nephrotic-syndrome-13-warning-signs-card.png` | nephrotic-syndrome | 11 | low resolution (1024x1024) |
| 1 | `nephrotic-syndrome-14-one-physiology-sigil.png` | nephrotic-syndrome | 12 | low resolution (1024x1024) |
| 1 | `nephrotic-syndrome-04-adult-workup-algorithm.png` | nephrotic-syndrome | 13 | low resolution (1024x1536) |
| 1 | `nephrotic-syndrome-15-mn-risk-treatment-algorithm.png` | nephrotic-syndrome | 15 | low resolution (1024x1536) |
| 1 | `nephrotic-syndrome-18-mcd-fsgs-treatment-algorithm.png` | nephrotic-syndrome | 18 | low resolution (1024x1536) |
| 1 | `nephrotic-syndrome-19-anticoagulation-albumin-algorithm.png` | nephrotic-syndrome | 20 | low resolution (1024x1536) |
| 1 | `novel-regulators-mineral-metabolism-17-crosstalk-sigil.png` | novel-regulators-mineral-metabolism | 7 | low resolution (1024x1024) |
| 1 | `novel-regulators-mineral-metabolism-14-evidence-ladder.png` | novel-regulators-mineral-metabolism | 14 | low resolution (1024x1536) |
| 1 | `novel-regulators-mineral-metabolism-13-phosphate-handling-algorithm.png` | novel-regulators-mineral-metabolism | 15 | low resolution (1024x1536) |
| 1 | `obesity-ckd-paradox-three-confounders-infographic.png` | obesity-ckd | 2 | low resolution (1024x1024) |
| 1 | `obesity-ckd-asian-pacific-paradox-extrapolation-infographic.png` | obesity-ckd | 3 | low resolution (1024x1024) |
| 1 | `obesity-ckd-bmi-patient-infographic.png` | obesity-ckd | 5 | low resolution (1122x1402) |
| 1 | `obesity-filipino-bmi-statistics-infographic.png` | obesity-ckd | 6 | low resolution (1024x1024) |
| 1 | `obesity-ckd-overview-patient-infographic.png` | obesity-ckd | 7 | low resolution (1122x1402) |
| 1 | `obesity-ckd-weightloss-glp1-patient-infographic.png` | obesity-ckd | 9 | low resolution (1122x1402) |
| 1 | `obesity-ckd-glp1-semaglutide-filipino-patient.png` | obesity-ckd | 10 | dark background |
| 1 | `obesity-ckd-dialysis-flip-protein-pew-warning.png` | obesity-ckd | 12 | low resolution (1024x1024) |
| 1 | `obesity-ckd-paradox-bmicurve-muscle-clinician.png` | obesity-ckd | 13 | low resolution (1024x1024) |
| 1 | `obesity-ckd-pathophys-mechanisms-clinician.png` | obesity-ckd | 14 | dark background |
| 1 | `obesity-ckd-clinician-infographic.png` | obesity-ckd | 16 | low resolution (1024x1024) |
| 1 | `obesity-ckd-glp1-trial-evidence-clinician.png` | obesity-ckd | 17 | low resolution (1024x1024) |
| 1 | `organ-donation-ph-od-06-how-to-register.png` | organ-donation-philippines | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `organ-donation-ph-od-07-family-conversation.png` | organ-donation-philippines | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `organ-donation-ph-kd-01b-living-donor-consultation-landscape.png` | organ-donation-philippines | 4 | old credit (williamriveromd.com / doctor name) |
| 1 | `organ-donation-ph-od-04-not-for-sale.png` | organ-donation-philippines | 6 | old credit (williamriveromd.com / doctor name) |
| 1 | `organ-donation-ph-kd-03-life-after-donation.png` | organ-donation-philippines | 7 | low resolution (1086x1448) |
| 1 | `personal-medical-journal-health-history-08-md-bpmh-algorithm.png` | personal-medical-journal-health-history | 8 | low resolution (1024x1536) |
| 1 | `personalized-dialysis-care-04-clinician-review.png` | personalized-dialysis-care | 12 | low resolution (1024x1536) |
| 1 | `philhealth-hd-coverage.png` | philhealth-z-packages | 2 | low resolution (1024x1024) |
| 1 | `pkd-symptoms-kidney-extra-kidney-emergency.png` | polycystic-kidney-disease | 2 | dark background |
| 1 | `pkd-living-well-water-exercise-monitoring-daily.png` | polycystic-kidney-disease | 5 | low resolution (1024x1536) |
| 1 | `post-dialysis-fatigue-md-01-clinical-reference.png` | post-dialysis-fatigue | 4 | low resolution (1024x1536) |
| 1 | `primary-aldosteronism-08-clinician-algorithm.png` | primary-aldosteronism | 22 | low resolution (1024x1536) |
| 1 | `prostate-enlargement-luts-symptoms.png` | prostate-enlargement | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `prostate-enlargement-anatomy-mechanism.png` | prostate-enlargement | 4 | old credit (williamriveromd.com / doctor name) |
| 1 | `prostate-enlargement-clin-obstruction-model.png` | prostate-enlargement | 5 | old credit (williamriveromd.com / doctor name) |
| 1 | `prostate-enlargement-clin-ipss-algorithm.png` | prostate-enlargement | 6 | low resolution (1024x1536) |
| 1 | `prostate-enlargement-clin-pharmacotherapy-card.png` | prostate-enlargement | 7 | old credit (williamriveromd.com / doctor name) |
| 1 | `pwd-card-ckd-apply-steps.png` | pwd-card-ckd | 4 | low resolution (1024x1536) |
| 1 | `pwd-card-ckd-using-card.png` | pwd-card-ckd | 5 | low resolution (1024x1536) |
| 1 | `starting-dialysis-new-beginning-16-transition-pathway-algorithm.png` | starting-dialysis-new-beginning | 18 | low resolution (1024x1536) |
| 1 | `stem-cells-myths.png` | stem-cells-ckd | 3 | low resolution (1024x1024) |
| 1 | `substance-abuse-ckd-six-pathways.png` | substance-abuse-ckd | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `substance-abuse-ckd-warning-signs.png` | substance-abuse-ckd | 6 | low resolution (1024x1536) |
| 1 | `substance-abuse-ckd-help-philippines.png` | substance-abuse-ckd | 7 | low resolution (1024x1536) |
| 1 | `substance-abuse-ckd-sbirt-flow.png` | substance-abuse-ckd | 8 | low resolution (1024x1536) |
| 1 | `sugar-control-kidney-disease-03-pharmacotherapy-tree.png` | sugar-control-kidney-disease | 4 | low resolution (1024x1536) |
| 1 | `thalassemia-ckd-trait-vs-disease.png` | thalassemia-ckd | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `thalassemia-ckd-kidney-damage-pathway.png` | thalassemia-ckd | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `thalassemia-ckd-lab-guide.png` | thalassemia-ckd | 4 | old credit (williamriveromd.com / doctor name) |
| 1 | `thalassemia-ckd-warning-signs.png` | thalassemia-ckd | 6 | old credit (williamriveromd.com / doctor name) |
| 1 | `thalassemia-ckd-followup-schedule.png` | thalassemia-ckd | 7 | old credit (williamriveromd.com / doctor name) |
| 1 | `thalassemia-ckd-pathophysiology-clinician.png` | thalassemia-ckd | 8 | low resolution (1024x1536) |
| 1 | `thyroid-ckd-symptom-overlap.png` | thyroid-ckd | 2 | old credit (williamriveromd.com / doctor name) |
| 1 | `thyroid-ckd-anatomy.png` | thyroid-ckd | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `transplant-prehabilitation-19-kidney-muscle-sigil.png` | transplant-prehabilitation | 11 | low resolution (1024x1024) |
| 1 | `transplant-prehabilitation-12-habit-cycle.png` | transplant-prehabilitation | 12 | low resolution (1024x1024) |
| 1 | `transplant-prehabilitation-14-tacrolimus-food-safety.png` | transplant-prehabilitation | 15 | low resolution (1024x1024) |
| 1 | `transplant-prehabilitation-16-clinician-pathway.png` | transplant-prehabilitation | 19 | low resolution (1024x1536) |
| 1 | `tropical-infection-aki-03-eschar-sites.png` | tropical-infection-aki | 6 | low resolution (1024x1536) |
| 1 | `tropical-infection-aki-10-malaria-where-now.png` | tropical-infection-aki | 7 | low resolution (1024x1024) |
| 1 | `tropical-infection-aki-11-knowlesi-sigil.png` | tropical-infection-aki | 8 | low resolution (1024x1024) |
| 1 | `tropical-infection-aki-05-first-24h-algorithm.png` | tropical-infection-aki | 11 | low resolution (1024x1536) |
| 1 | `tropical-infection-aki-15-scrub-multiorgan-sigil.png` | tropical-infection-aki | 14 | low resolution (1024x1024) |
| 1 | `tin-pattern-to-cause-workflow.png` | tubulointerstitial-kidney-disease-clinician | 6 | low resolution (1024x1536) |
| 1 | `tin-systemic-crosstalk-sigil.png` | tubulointerstitial-kidney-disease-clinician | 10 | low resolution (1024x1024) |
| 1 | `typhoon-emergency-disconnect.png` | typhoon-disaster-preparedness-dialysis | 3 | old credit (williamriveromd.com / doctor name) |
| 1 | `typhoon-missed-dialysis.png` | typhoon-disaster-preparedness-dialysis | 4 | dark background |
| 1 | `vitamin-b1-niacin-kidney-care-09-who-runs-low-on-b1.png` | vitamin-b1-niacin-kidney-care | 2 | low resolution (1024x1024) |
| 1 | `vitamin-b1-niacin-kidney-care-03-low-b1-warning-signs.png` | vitamin-b1-niacin-kidney-care | 3 | low resolution (1024x1536) |
| 1 | `vitamin-b1-niacin-kidney-care-10-thiamine-crosstalk-sigil.png` | vitamin-b1-niacin-kidney-care | 8 | low resolution (1024x1024) |
| 1 | `vitamin-b1-niacin-kidney-care-04-thiamine-recognition-algorithm.png` | vitamin-b1-niacin-kidney-care | 9 | low resolution (1024x1536) |
| 1 | `vitamin-d-philippines-kidney-disease-md-02-lab-constellation.png` | vitamin-d-philippines-kidney-disease | 7 | low resolution (1024x1024) |
| 1 | `when-should-dialysis-start-md-01-initiation-algorithm.png` | when-should-dialysis-start | 7 | low resolution (1024x1536) |
