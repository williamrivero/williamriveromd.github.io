# CAKUT: From Childhood to Adult Kidneys: RenalCareMatters Guide

## Blueprint v2.0 (final build specification)

**Title (H1):** CAKUT: From Childhood to Adult Kidneys
**Subtitle (patient):** Some kidneys are built differently before birth. What that means for a child, why the teenage years matter, and how to keep the kidneys working into adult life.
**Subtitle (clinician):** One structural diagnosis followed across a lifetime: nephron endowment, the phenotypes that progress, who should have genetic testing (and what a 4.9% yield means), the retired diagnosis "reflux nephropathy," and a life-course plan for adult care.
**Slug:** `guides/cakut-congenital-kidney-anomalies.html` · canonical `https://renalcarematters.com/guides/cakut-congenital-kidney-anomalies`
**Category:** Nephrology & Kidney Disease › Chronic Kidney Disease (`neph-ckd`), beside `born-small-kidneys-for-life` · tile icon `dna`
**Shape:** dual-mode (Patients & Families · Clinicians); patient mode in EN/TL/CEB/KAP; clinician mode English only
**Mode keys:** `wgmr-cakut-mode`, `wgmr-cakut-lang`
**Version:** 2.0 · evidence search date November 30, 2026
**Status:** Built to the site's medical teaching standard and the POD voice. **Not yet medically signed off.** Items marked ⚑ need Dr. Rivero's decision before publication. Review copy first (in `~/Downloads/CAKUT/review/`); nothing goes live before approval.

---

## 0. Where this blueprint came from, and what it adds

No draft blueprint was attached to the request; the starting brief was the editorial note in the request and the *Kidney International* December 2026 issue (Vol. 110, No. 6). This version turns that brief into a build specification.

| # | Brief | Blueprint v2.0 | Why |
|---|---|---|---|
| 1 | "CAKUT is the commonest cause of kidney failure in children and young adults; now only inside a pediatric Academy module" | A stand-alone dual-mode guide that follows one patient from the antenatal scan to adult clinic; the Academy module (APN Module 6, first-year valves management) is linked, not repeated | Adult nephrologists and families of grown children have had no entry point |
| 2 | "The review covers pediatric origins and adult outcomes" | Hewitt & Montini 2026 [R1] is the spine; every load-bearing number is taken from its **primary** source (ERA-EDTA, ItalKid, SOFIA, PREDICT, ESCAPE, Israeli army cohort) and PubMed-verified | The teaching standard asks for the primary source |
| 3 | "WGS found a single-gene cause in only 4.9%; higher with family history, consanguinity or extrarenal features" | Full numbers from Chan 2026 [R2]: 52/1,052; 7.4% agenesis/hypodysplasia; 11.1% cystic dysplasia; odds ratios 2.2, 3.0, 3.1; yields 9.1%, 12.5%, 9.3% with each feature vs 4.3–5% without; heritability 23% (hypothesis-generating) | The number only teaches when the denominator, the subgroups and the limits come with it |
| 4 | "PAX2 iris coloboma fits a 'look at the eyes' teaching point" | Taught carefully: the **recognized** PAX2 eye feature is the optic nerve (72% of patients); the iris coloboma in Rather & Sofi 2026 [R3] is a single case that **may expand** the phenotype. The photograph is copyrighted (all rights reserved), so the guide uses its own illustration and links the image | Honest certainty, no copied image |
| 5 | "Pairs with born-small-kidneys-for-life" | Cross-links both ways; the nephron-endowment idea is shared, the content is not duplicated | One idea, two doors |
| 6 | — | **New tool:** `calc-cakut-genetic-testing.html` (CAKUT Genetic Testing Pointer): phenotype + family history + consanguinity + extrarenal clues → which published referral criteria apply, the matching WGS yields, and the gene a clue points to. No invented probabilities | Turns the WGS paper into a bedside decision aid |
| 7 | — | "Reflux nephropathy" taught as a retired diagnosis: trials of prophylaxis [R10, R28], US registry trends [R11], ERA registry reclassification [R9] | The commonest adult misdiagnosis in this field |
| 8 | — | Adult chapter: KRT timing [R5, R8], transplant survival [R5], pregnancy [R21], small absolute cancer signal [R20], neurocognitive and mental health [R1], transition | The "adult kidneys" half of the title |
| 9 | — | Philippine context from the IPNA/ESPN global KRT registry [R30]; no Philippine CAKUT cohort in PubMed (searched November 30, 2026) | Local relevance stated honestly |
| 10 | — | Image plan with 14 GPT prompts and a Codex handoff (`IMAGE-PROMPTS.md`) | Images built to teach |

---

## 1. Purpose and voice

**Purpose.** Teach CAKUT as one causal chain, repeated in both tabs:

> the kidney is built before birth (ureteric bud meets metanephric mesenchyme; nephrogenesis largely complete by 32–36 weeks) → a fault in signaling, bud position or urine flow → fewer or disorganized nephrons and/or a blocked or refluxing tract → no new nephrons can be made after birth → each remaining nephron works harder → hypertension, proteinuria and slow loss of function, often faster around puberty → kidney failure in adolescence or adulthood (median start of KRT 31 years) → a life-course plan that moves with the patient from pediatric to adult care.

**Voice (POD, `tools/nursing/VOICE.md`).** Talk to the reader; one idea per sentence; plain word first, technical term after; a plain picture followed by "The picture has a limit."; one bolded rule per section (`.key-rule`); evidence sentences name design and size and what they do not show; absolute numbers beside relative ones; surrogates labeled (proteinuria, eGFR slope, kidney length); warm and steady.

**Medical teaching standard.** Intuition → physiology → evidence → application in every clinician section; verbs matched to evidence (the ACE-inhibitor benefit in ESCAPE is "associated with" because ACE inhibition was not randomized; cancer risk is an association with low absolute incidence; the polygenic findings are hypothesis-generating); disagreement shown (ESCAPE vs ItalKid on RAS blockade; Matsell vs Flogelova on agenesis vs MCDK); no grades invented (the consensus statements cited are expert consensus, not graded guidelines).

---

## 2. Page architecture

| Part | Specification |
|---|---|
| Shell | `tools/cakut/build_guide.py` from the dual-mode shell (`anti-gbm-disease.html`), guide CSS in the second `<style>` block (prefix `ck-`), dark rules as `[data-theme~="dark"]` |
| Hero, patient | Tag "Born With It"; H1; subtitle; circular vignette (`figure.hero-figure.mode-patient`) once the image exists |
| Hero, clinician | Evidence Scorecard (right), Summary abstract (≤130 words), `<template class="clinical-abstract">` (350–600 words) |
| Shared at top | Amber "See a doctor soon" box (fever with a known kidney anomaly in a child; poor urine stream in a baby boy; high blood pressure in a teen) |
| Patient sections | 12 (Section 3) |
| Clinician sections | 12 (Section 4) |
| Calculators | **`calc-cakut-genetic-testing` (new)**, `calc-ckid-u25-egfr`, `calc-schwartz-egfr`, `calc-pediatric-bp`, `calc-pediatric-ckd-krt-risk`, `calc-egfr-ckd-epi` (adult) |
| Tail | Atlas links (auto; plates c2, c3, c5, c11, c13, c48, e3, e5, e8 gain this guide in `atlas_extras.json`) → Glossary → References (APA 7) → dr-card → related guides → footer |
| Figures | Rendered only when the file exists |
| Audits | APA, acronym, Evidence Scorecard, hero abstract must pass |

---

## 3. Patients & Families tab (EN/TL/CEB/KAP)

No doses, no targets; "talk to your kidney doctor" whenever a choice is individual. CAKUT, ultrasound, reflux, dialysis, transplant and gene names stay in English with a gloss.

| id | Title | Content brief | Figure |
|---|---|---|---|
| `p-what` | What CAKUT is | Name explained; about 4 in 1,000 babies; a fifth to a third of problems found on pregnancy scans. Plain picture: a house whose plumbing was installed wrong while it was being built; **the limit**: in a house you fix the pipe and the rooms are fine, but the kidney's filters (nephrons) were being made at the time, and the ones that did not form are not made later. Not caused by anything the parents did in most cases. | — |
| `p-built` | How a kidney is built before birth | Bud grows from a tube near week 5, meets a patch of kidney-forming tissue, branches like a tree; each tip makes filters; done by about 32–36 weeks; a newborn has all the filters they will ever have. Rule: the number of filters is set before birth. | F1 |
| `p-kinds` | The main kinds | Small or poorly formed kidneys; one kidney; a blockage (at the kidney outlet or, in boys, valves in the urethra); urine flowing backward (reflux); a double, low or joined kidney. Mild forms are common and many need only checkups. | F2 |
| `p-found` | How it is found | Pregnancy ultrasound; newborn exam; a urine infection with fever; checking brothers, sisters and parents; or, in adults, high blood pressure or kidney disease with no clear cause. | — |
| `p-life` | Why it matters for life | The "filter savings account" picture and its limit; most children do well; some lose function slowly; the teenage growth spurt can speed it up; when kidney failure comes it is often in the 20s or 30s, not childhood. | F3 |
| `p-single` | Living with one kidney | Most live normal lives; the one kidney grows bigger to share the work (a good sign on ultrasound); yearly blood pressure, urine and growth checks; sports are allowed; avoid pain-relievers like ibuprofen without advice; keep a healthy weight; tell every new doctor. | F6 |
| `p-reflux` | Reflux and urine infections | What reflux is; most mild reflux goes away; fever in a child needs a urine test the same day; the old name "reflux nephropathy" and why doctors now think the kidney was often small from birth; some babies with high-grade reflux take a daily antibiotic for a time; treating constipation and toilet holding lowers infections. | F5 |
| `p-genes` | Is it in the family? Genes and clues | Most CAKUT has no single gene found; a gene test finds a cause in about 1 in 20 in a large UK study, more when a relative has it, when parents are blood relatives, or when other body parts are affected. "Look beyond the kidney": eyes, ears and hearing, diabetes, genitals, heart, spine, learning. A positive test helps the family; a negative test does not mean "not genetic." | F4 |
| `p-adult` | Growing up: from children's to adult care | Transition: who your doctor will be, what records to carry; blood pressure and heart health; pregnancy planning (higher blood pressure risk after childhood reflux with kidney damage); feelings and school or work; a small, rare raise in urinary tract cancer risk (blood in the urine always gets checked). | F9 |
| `p-care` | What you can do now | Checklist: keep the birth and ultrasound records; know which kind you have; yearly checks; fever plan; medicines to avoid; water and salt habits as advised; ask about family screening and gene testing; plan the move to adult care during the teen years. | F7 |
| `p-questions` | Questions to ask your doctor | Printable tick list. | — |
| `p-faq` | Q&A | Did I cause this? Will my next baby have it? Can my child play sports? Will my child need dialysis? Can she have children? Should her brothers and sisters be checked? | — |

---

## 4. Clinicians tab (English)

### 4.1 Hero Summary (final text; ≤130 words)

> **Diagnosis.** Congenital anomalies of the kidney and urinary tract (CAKUT) are the leading cause of kidney failure in children and a common, often unrecognized cause in young adults; the shared lesion is a nephron deficit fixed before birth. Ultrasound defines most phenotypes; "reflux nephropathy" is usually congenital hypodysplasia.
> **Genetics.** Whole-genome sequencing found a monogenic cause in 4.9% of 1,052 patients; yield rose with cystic dysplasia, agenesis/hypodysplasia, family history, consanguinity and extrarenal features. Look at the eyes, ears, pancreas and genital tract.
> **Practice.** Follow for life: blood pressure, proteinuria, growth and eGFR, closest around puberty; use renin–angiotensin blockade selectively for proteinuria or hypertension; plan transition, pregnancy and cardiovascular care.

### 4.2 Evidence Scorecard

| `.v` | `.l` |
|---|---|
| `4.9%` | Monogenic diagnosis by whole-genome sequencing in 1,052 patients; 11.1% in cystic dysplasia (Chan 2026) |
| `31` `<span class="u">y</span>` | Median age at start of KRT with CAKUT, vs 61 years for other causes (ERA-EDTA, Wühl 2013) |
| `7` | NNT: 2 years of prophylaxis prevents one UTI in infants with grade III–V reflux; scars and eGFR unchanged |
| `75%` | Any kidney injury by age 18 with a congenital solitary functioning kidney; 39% severe (SOFIA 2023) |

`.ov-src`: `ERKNet consensus 2022 · KDIGO genetics conference 2022` · `.ov-foot` → `#md-evidence`

### 4.3 Section specifications

**`md-overview` · The job, and a case.** Case "First visit in the adult clinic" (fictional, illustrative values, not targets): Jerome Dizon, 19, from Cavite, transferred from a pediatric nephrologist. Antenatal scan: small kidneys; febrile urine infections at 4 and 9 months; voiding cystourethrogram showed bilateral grade IV reflux; chart diagnosis "reflux nephropathy." eGFR (CKiD U25) 72 at 13 years, 51 now; blood pressure 138/88 mm Hg; urine albumin-to-creatinine ratio 180 mg/g; ultrasound: both kidneys small and echogenic, poor corticomedullary differentiation, no scars. An optometrist once noted "a notch in the iris." A maternal cousin started dialysis at 28. Questions: what is the real diagnosis, who should be tested and for what, and what does the next decade look like? The job in two sentences: most of these patients are well for years and then lose function in adolescence and early adulthood; the work is to name the congenital cause, slow what can be slowed, and carry the plan across the pediatric–adult gap. Key rule: **Read "chronic pyelonephritis" or "reflux nephropathy" in an adult chart as a prompt to look for a congenital kidney.**

**`md-mechanism` · How a kidney is built, and how CAKUT breaks it.** Plain picture (a tree whose branching sets how many fruit it can bear), limit, then the chain: week 4–5 ureteric bud (UB) emerges from the mesonephric (Wolffian) duct → reciprocal signaling with metanephric mesenchyme (MM) → UB branches into collecting ducts; MM condenses into nephron progenitors → mesenchymal-to-epithelial transition → nephrons; nephrogenesis largely complete by 32–36 weeks [R1]. Failure modes (review Figure 2): no bud → agenesis; bud too lateral or too low → dysplastic kidney with refluxing or obstructed ureter; obstruction in fetal life → back-pressure dysplasia. Transcription factors (HNF1B, PAX2, EYA1, GATA3, PBX1). Environmental associations (maternal diabetes and obesity, malnutrition, teratogens such as ACE inhibitors/ARBs and folate-antagonist anticonvulsants) labeled as associations [R1]. Consequence: reduced nephron endowment → single-nephron hyperfiltration → glomerular hypertension and proteinuria → secondary sclerosis; tubular concentrating defect and salt wasting in dysplasia. Certainty labels: developmental biology established in animal models and human pathology; hyperfiltration mechanism established; the polygenic contribution hypothesis-generating [R2]. Link to `born-small-kidneys-for-life`. Key rule: **No treatment after birth adds nephrons; everything we do protects the ones that formed.** Figure F8 (mechanism).

**`md-phenotypes` · The phenotypes and how fast they progress.** Classification table (kidney anomalies: hypoplasia, dysplasia, MCDK, fusion, agenesis, duplication, ectopia; urinary tract: UPJO, UVJO/megaureter, PUV, VUR, exstrophy) [R1]. Outcomes: Sanna-Cherchi 2009 (312 patients, 58 on dialysis by 30 years; HR 2.43 solitary kidney, 5.1 hypodysplasia with PUV) [R7]; ERA-EDTA (4,765 of 212,930; median KRT 31 vs 61 years; isolated dysplasia 16 years vs 29.5–39.5 years with hypoplasia and urinary tract disorders) [R5]; Hammett 2026 adult cohort (229 patients; syndromic 22 vs isolated 28 years; bilateral 22 vs unilateral 37 years; MCDK 18 years, n=9, small numbers) [R8]. Key rule: **Bilateral, syndromic and dysplastic means faster; unilateral and isolated means slower, not safe.** Figure F2.

**`md-dysplasia` · Hypodysplasia and the puberty cliff.** Definitions (hypoplasia: < −2 SD length for height, normal appearance; dysplasia: histologic, diagnosed clinically by ultrasound: reduced corticomedullary differentiation, cortical thinning, hyperechogenicity, cysts) per ERKNet consensus (expert consensus, ungraded) [R12, R1]. ItalKid: hypodysplasia with urinary tract malformation 53.6% and isolated hypodysplasia 13.9% of pediatric chronic renal failure; VUR-associated hypodysplasia 25.8% [R6]; 60% of pediatric CKD and 40% of KRT [R1]. Puberty: kidney survival inflects at 10.9 years (girls) and 11.6 years (boys); KRT probability 9.4% first decade vs 51.8% second [R1, citing ItalKid]. Mechanism hypotheses (body-size mismatch; sex steroids) labeled as hypotheses. Key rule: **Shorten the follow-up interval before puberty, not after the eGFR has fallen.**

**`md-reflux` · Reflux, infection and the end of "reflux nephropathy."** VUR grading; spontaneous resolution ~80% low grade, ~30–50% high grade over 4–5 years [R1]. Drivers of long-term morbidity are pre-existing dysplasia more than post-infectious scarring [R1]. Evidence: prophylaxis RCTs show low scarring and no GFR benefit (Hewitt 2017 meta-analysis, 7 RCTs, 1,427 children, pooled RR 0.83 for scarring) [R28]; PREDICT (292 infants 1–5 months, grade III–V, no prior UTI): first UTI 21.2% vs 35.6%, HR 0.55, NNT 7 over 2 years; new scars and eGFR not different; more non-*E. coli* and resistant isolates with prophylaxis [R10]. US registry: ESKD attributed to reflux nephropathy fell 4.4% per year 2002–2021 while "other nonspecific CAKUT" coding rose; selective voiding cystourethrography has not produced a measurable rise in reflux-related ESKD [R11]. Practice: selective VCUG; treat bladder–bowel dysfunction; prophylaxis for selected infants with high-grade reflux; surgery for breakthrough infection. Key rule: **Prevent febrile infections for the child's sake, but do not expect antibiotics to save nephrons that never formed.** Figure F5.

**`md-obstruction` · Obstruction before birth: posterior urethral valves and LUTO.** Prevalence 1.26 per 10,000; ~10% of pediatric CKD [R1]. Prenatal predictors (oligohydramnios, cortical cysts, echogenic kidneys) are insufficient to predict KRT; fetal urine biomarkers insufficiently validated [R1, R13]. Vesico-amniotic shunting: meta-analysis of 355 fetuses improved perinatal survival but not postnatal kidney function [R27]; ERKNet consensus: offer in selected cases with counseling about long-term CKD [R13]. After valve ablation: bladder dysfunction ("valve bladder"), polyuria, salt wasting; first-year care in the Academy module (link `academy/attending-pediatric-nephrologist-06-cakut-and-valves`). Key rule: **A boy with valves has two organs to protect for life: the kidneys and the bladder that drains them.**

**`md-sfk` · The single functioning kidney.** SOFIA (944 patients, median follow-up 12.8 years): by 18 years any kidney injury 75%, severe 39% in congenital SFK; risk factors agenesis, anomalies in the SFK, high BMI [R14]. Matsell (230 children): agenesis more syndromes, extrarenal anomalies, hypertension and proteinuria than MCDK [R15]; Flogelova (160 children followed from birth): normal GFR 82% MCDK vs 67% agenesis; overall damage mostly mild [R16]. The studies differ in definitions and follow-up (disagreement stated). Practice (expert consensus): confirm on neonatal ultrasound; compensatory hypertrophy is reassuring; yearly blood pressure (consider ambulatory monitoring for masked hypertension), urinalysis and growth; creatinine when no hypertrophy or added CAKUT; avoid excess salt and protein; do not restrict sports; ACE inhibitor first line if injury appears [R32, R33]. Female patients: look for genital tract malformations [R33]. Key rule: **A big single kidney is the good news on the scan; a normal-sized one is the warning.** Figure F6.

**`md-genetics` · Who to test, and what a 4.9% yield means.** Review criteria for testing: syndromic multi-organ disease; familial dysplasia; bilateral (especially cystic) dysplasia; unilateral MCDK or agenesis with contralateral damage; CKD or KRT of unknown cause at any age [R1]. WGS in the 100,000 Genomes Project (selected for syndromic, familial, multiple-anomaly or early kidney failure presentations): 52/1,052 (4.9%); 6.7% excluding isolated PUV and exstrophy; HNF1B commonest (7, including 4 with 17q12 deletion), then PAX2 (3); 14 diagnoses were phenocopies (ADPKD, ARPKD, nephronophthisis, etc.); sensitivity analysis 3.1%; yield 7.4% agenesis/hypodysplasia, 11.1% cystic dysplasia; independent predictors extrarenal features OR 3.1, consanguinity OR 3.0, family history OR 2.2; yields 9.3%, 12.5%, 9.1% with vs ~4.3–5% without [R2]. Contrast with earlier panel/exome yields up to ~20% in selected cohorts (Weber 17% in hypodysplasia with CKD [R26]; Milo Rasouly 14.1% [R24]; Kolvenbach 12–20%, CNV 4–11% [R22, R23]). Polygenic: common/low-frequency variants explain ~23% (95% CI 1–45%) of variance; PUV genomic risk score validated in 77 cases (hypothesis-generating) [R2]. Gene clues: HNF1B (cysts, early diabetes, low magnesium, abnormal liver tests, genital tract malformations, early gout) [R25]; PAX2 (optic nerve anomalies in ~72%, kidney anomalies in ~92%; iris coloboma reported in one 2026 case as a possible phenotype expansion) [R3, R29]; EYA1/SIX1 (branchio-oto-renal: hearing, preauricular pits) [R1]; 17q12 deletion (neurodevelopment, diabetes) [R1]; neurodevelopmental and cardiac phenotypes in 18% of those with diagnostic variants [R24]. KDIGO conference advice: "think genetic": family history, age of onset, extrarenal examination, consider testing (conference statement, not a graded recommendation) [R31]. Family history is under-recorded (5.4% of 1.1 million adults) yet associated with kidney failure (OR 3.16) [R4]. Calculator card. Key rule: **A negative gene test lowers the chance of a single-gene cause; it does not make CAKUT non-genetic.** Figure F4.

**`md-protect` · Slowing progression across childhood and adulthood.** RAS blockade: ESCAPE (385 children, 70% CAKUT; fixed ramipril, intensified vs conventional BP): primary endpoint 29.9% vs 41.7% (HR 0.65); ACE inhibition not randomized, so not proof of ACE-inhibitor superiority [R17]; early proteinuria reduction >60% associated with HR 0.42 for progression (post hoc, surrogate) [R18]; ItalKid observational, no clear ACEi benefit in hypodysplasia (41 vs 123) [R19]. Interpretation: selective use for proteinuria or hypertension, caution in infants [R1]. Adults: general CKD care (KDIGO 2024 CKD guideline) applies; we found no trial designed for CAKUT adults (state this; no grades borrowed). Avoid nephrotoxins and dehydration; growth and nutrition in children; weight in SFK [R14]. Key rule: **Treat the proteinuria and the blood pressure you can measure; do not start a drug for the diagnosis alone.**

**`md-adult` · The adult years.** Registry: CAKUT ~40–50% of children starting KRT but <5% of adults; misclassification as "reflux nephropathy"/"chronic pyelonephritis" [R1]; ERA Registry 2019: inherited kidney disease plus CAKUT the commonest cause under 20 years (41%) and in prevalent patients under 45 years (29.1%); CAKUT alone 1.5% of incident KRT [R9]. Outcomes on KRT: better 10-year survival than age-matched non-CAKUT (76.4% vs 70.7%), lower cardiovascular mortality [R5]. Pregnancy after childhood reflux with kidney damage: meta-analysis of 879 pregnancies (case series, no controls in studies) with higher PIH (OR 5.55) and preeclampsia (OR 6.04) vs low-risk controls [R21]. Cancer: 1.5 million Israeli recruits, adjusted HR 1.98 (men) and 5.88 (women) for urinary tract cancer; absolute incidence low (11 of 1,999 men and 4 of 1,166 women with CAKUT) [R20, R1]. Cardiovascular risk factors, neurocognitive deficits, psychological impact [R1]. Transition clinics. Key rule: **The adult who carries a pediatric diagnosis needs the pediatric history: get the antenatal scan, the cystogram and the first creatinine.** Figure F9.

**`md-ph` · Philippine practice.** Global KRT registry (23,620 children, 80 countries): immune-mediated glomerulopathy the commonest cause in Southeast Asia, but CAKUT and hereditary disease predominate in younger children [R30]. No Philippine CAKUT outcome cohort in PubMed (searched November 30, 2026). Practical points ⚑: third-trimester ultrasound coverage; access to voiding cystourethrography and renal scintigraphy; genetic testing as send-out panels (cost; choose the patient by the WGS predictors); pediatric-to-adult transition across institutions; PhilHealth coverage for KRT in young adults. Key rule: **Where testing is scarce, spend it where the yield is: cystic or bilateral dysplasia, a family history, related parents, or features outside the kidney.**

**`md-evidence` · Evidence table and what is still uncertain.** Question → best evidence → design and size → result (absolute) → certainty and what it does not show. Uncertainties: why progression accelerates at puberty; who benefits from fetal intervention; which children benefit from RAS blockade; adult long-term outcomes of SFK; non-Mendelian genetics; Philippine data.

---

## 5. Calculators and tools

| Tool | Status | Where |
|---|---|---|
| **CAKUT Genetic Testing Pointer (`calc-cakut-genetic-testing.html`)** | **New.** Inputs: phenotype (agenesis/hypodysplasia; cystic dysplasia; obstructive uropathy; VUR; PUV; bladder exstrophy; duplex/ectopic/fusion), bilateral, family history of CAKUT or unexplained CKD, parental consanguinity, extrarenal features (eyes, ears/hearing, early diabetes or low magnesium or abnormal liver tests, genital tract, heart, spine/skeleton, neurodevelopment), CKD/KRT of unknown cause. Output: (1) which of the review's testing criteria are met [R1]; (2) the published WGS yield for each matching subgroup, shown side by side, never combined into one probability [R2]; (3) gene clues for each extrarenal feature [R1, R3, R25, R29]; (4) a reminder that a negative test does not exclude a genetic cause and that the 100,000 Genomes cohort was preselected. Educational, not a referral rule. | `md-genetics` |
| CKiD U25 eGFR, bedside Schwartz | Exist | `md-dysplasia`, `md-protect` |
| Pediatric blood pressure | Exists | `md-sfk`, `md-protect` |
| Pediatric CKD KRT risk | Exists | `md-protect` |
| CKD-EPI eGFR (adults) | Exists | `md-adult` |

---

## 6. Explainer video (scoped for the cartoon pipeline)

**"CAKUT in two minutes: built before birth, cared for for life"** (male guide, Ryan voice, to alternate with the female-guide ANCA explainer), for the patient tab and `/watch/cakut`:
1. The tree that builds the kidney (bud and branching), and that filters are set before birth.
2. Four kinds in one picture: small kidney, one kidney, blockage, reflux.
3. Why the teenage years matter.
4. Look beyond the kidney: eyes, ears, family.
5. Moving to adult care: what to bring.
Produce after Dr. Rivero signs off the guide text. Sources would live in `tools/academy/explainers/cakut/`.

---

## 7. Image plan (summary; full prompts in `IMAGE-PROMPTS.md`)

| ID | File | Where | Purpose | Skill |
|---|---|---|---|---|
| F0 | `cakut-congenital-kidney-anomalies-vignette-hero.png` 2048² | Patient hero | Father and grown daughter with her baby ultrasound photo: a life-course story, wordless | hero-vignette v3 |
| F1 | `cakut-01-built-before-birth.png` 1792×1024 | `p-built` | Bud → branching tree → nephrons, weeks 5 to 36, "no new filters after birth" | simple figure |
| F2 | `cakut-02-anomaly-map.png` 1792×1024 | `p-kinds`, `md-phenotypes` | Where each anomaly sits on one kidney-and-tract drawing | infographic |
| F3 | `cakut-03-life-course.png` 1792×1024 | `p-life` | Birth → childhood → puberty dip → adulthood; median KRT 31 years | infographic |
| F4 | `cakut-04-look-beyond-the-kidney.png` 1792×1024 | `p-genes`, `md-genetics` | Body clues (eyes, ears, pancreas, genital tract, heart, spine, brain) + family tree + WGS yield bars | infographic |
| F5 | `cakut-05-reflux-then-and-now.png` 1792×1024 | `p-reflux`, `md-reflux` | Old story vs new story; PREDICT per-100 icon arrays | simple figure |
| F6 | `cakut-06-single-kidney-plan.png` 1536×1152 | `p-single`, `md-sfk` | Risk tiers and yearly checks for one kidney | infographic |
| F7 | `cakut-07-care-checklist.png` 1536×1152 | `p-care` | Family's yearly checklist and records to keep | infographic |
| F8 | `cakut-08-nephrogenesis-mechanism.png` 1792×1024 | `md-mechanism` | Organ → UB–MM inset → failure modes → nephron deficit → hyperfiltration → benefit row | biomedical mechanism |
| F9 | `cakut-09-adult-years.png` 1792×1024 | `p-adult`, `md-adult` | Adult outcomes card with absolute risks | simple figure |
| F10 | `cakut-10-testing-and-follow-up-algorithm.png` 1024×1536 | `md-genetics` / `md-protect` | Journal-style algorithm: phenotype → testing → life-course follow-up | algorithm (Mode B) |
| OG1 | `cakut-congenital-kidney-anomalies-og.png` 1200×630 | Share card | Title + bud-tree motif | infographic (OG) |
| OG2 | `calc-cakut-genetic-testing-og.png` 1200×630 | New tool | Tool share card | infographic (OG) |
| T1 | `cakut-congenital-kidney-anomalies-tile.png` 1024×1024 | Index tile / Latest strip | Wordless tile | hero-vignette (tile variant) |

---

## 8. Glossary

**Abbreviations:** ABPM, ACE, ADPKD, ARB, ARPKD, BMI, BOR, CAKUT, CI, CKD, CKiD, CNV, eGFR, ERA, ERKNet, ESKD, GFR, HNF1B, HR, KDIGO, KRT, LUTO, MCDK, MM, NNT, OR, PAX2, PIH, PUV, RAS, RCT, SD, SFK, UB, UPJO, UTI, UVJ, VCUG, VUR, WGS.
**Terms:** nephron, nephrogenesis, nephron endowment, ureteric bud, metanephric mesenchyme, hypoplasia, dysplasia, agenesis, multicystic dysplastic kidney, compensatory hypertrophy, hyperfiltration, vesicoureteral reflux, posterior urethral valves, voiding cystourethrogram, bladder–bowel dysfunction, consanguinity, phenocopy, copy number variant, polygenic, penetrance, coloboma, transition.

---

## 9. Accuracy rules

1. Numbers from the primary source; the review cited only for its own synthesis.
2. Consensus statements (ERKNet, Italian Society, SFK overview, KDIGO conference) called consensus or conference advice, never graded.
3. No doses anywhere (ESCAPE's ramipril dose is not repeated); patient tab has no targets.
4. Causal verbs only for randomized comparisons; ESCAPE ACE-inhibitor effect described as an association.
5. The PAX2 iris photograph is not reproduced (all rights reserved); our own drawing teaches the clue.
6. American English.

---

## 10. Acceptance checklist

- [ ] All four audits pass; light, Dim, Dark and E-paper legible
- [ ] Patient tab complete in EN/TL/CEB/KAP
- [ ] Calculator built and tested; listed on calculators.html; Calculo build run
- [ ] Index tile in `neph-ckd`; related_guides.json both ways (born-small, ckd-children-young-adults, preventing-uti, recurrent-uti-ckd); Atlas plate links
- [ ] Review copy in `~/Downloads/CAKUT/review/` approved by Dr. Rivero before push
- [ ] Images placed (after Codex), OG cards ≤300 KB
- [ ] ⚑ items resolved; Dr. Rivero sign-off

---

## 11. Open items for Dr. Rivero

1. Philippine specifics (`md-ph`): access to VCUG, scintigraphy and genetic send-out panels; transition arrangements; PhilHealth coverage.
2. Whether to name a local genetic-testing route (laboratory or program) or keep it generic.
3. Case details in `md-overview` (Cavite, the cousin on dialysis, the iris finding): keep or simplify.
4. Explainer video: approve the script outline before production.

---

## 12. References (APA 7; PubMed-verified November 30, 2026)

- **[R1]** Hewitt, I. K., & Montini, G. (2026). Congenital anomalies of the kidney and urinary tract: Pediatric origins and adult outcomes. *Kidney International*, *110*(6), 1392–1401. https://doi.org/10.1016/j.kint.2026.06.052
- **[R2]** Chan, M. M. Y., Sadeghi-Alavijeh, O., du Preez, S., Voinescu, C. D., van der Zanden, L. F. M., Groen In 't Woud, S., Schreuder, M. F., Feitz, W., Mingardo, E., Hilger, A. C., Reutter, H., Vendrig, L. M., Westland, R., Beaman, G. M., Newman, W. G., Woolf, A. S., Stanescu, H. C., Levine, A. P., Böckenhauer, D., & Gale, D. P. (2026). Whole-genome sequencing characterizes monogenic and polygenic contributions to structural kidney and urinary tract malformations. *Kidney International*, *110*(6), 1536–1546. https://doi.org/10.1016/j.kint.2026.07.037
- **[R3]** Rather, J. I., & Sofi, R. A. (2026). Iris coloboma in PAX2-related disorder. *Kidney International*, *110*(6), 1609. https://doi.org/10.1016/j.kint.2026.07.006
- **[R4]** Bucaloiu, A., Surapaneni, A., Mehta, S., Bradshaw, R., Hu, Y., Grams, M. E., Williams, M. S., Del Fiol, G., Kawamoto, K., & Chang, A. R. (2026). Prevalence and significance of family history of kidney disease in the electronic health record in three United States health systems. *Kidney International*, *110*(6), 1547–1557. https://doi.org/10.1016/j.kint.2026.08.028
- **[R5]** Wühl, E., van Stralen, K. J., Verrina, E., Bjerre, A., Wanner, C., Heaf, J. G., Zurriaga, O., Hoitsma, A., Niaudet, P., Palsson, R., Ravani, P., Jager, K. J., & Schaefer, F. (2013). Timing and outcome of renal replacement therapy in patients with congenital malformations of the kidney and urinary tract. *Clinical Journal of the American Society of Nephrology*, *8*(1), 67–74. https://doi.org/10.2215/CJN.03310412
- **[R6]** Ardissino, G., Daccò, V., Testa, S., Bonaudo, R., Claris-Appiani, A., Taioli, E., Marra, G., Edefonti, A., Sereni, F., & ItalKid Project. (2003). Epidemiology of chronic renal failure in children: Data from the ItalKid project. *Pediatrics*, *111*(4 Pt 1), e382–e387. https://doi.org/10.1542/peds.111.4.e382
- **[R7]** Sanna-Cherchi, S., Ravani, P., Corbani, V., Parodi, S., Haupt, R., Piaggio, G., Innocenti, M. L., Somenzi, D., Trivelli, A., Caridi, G., Izzi, C., Scolari, F., Mattioli, G., Allegri, L., & Ghiggeri, G. M. (2009). Renal outcome in patients with congenital anomalies of the kidney and urinary tract. *Kidney International*, *76*(5), 528–533. https://doi.org/10.1038/ki.2009.220
- **[R8]** Hammett, C., Petzold, F., Stopp, S., Brigl, C. B., Münch, J., Jens, A., Yealland, G., Popp, B., Eckardt, K. U., Budde, K., Schrezenmeier, E., de Fallois, J., & Halbritter, J. (2026). CAKUT subtypes determine the rate of progression to kidney failure-an adult patient cohort study. *Nephrology Dialysis Transplantation*, *41*(3), 476–488. https://doi.org/10.1093/ndt/gfaf172
- **[R9]** Ortiz, A., Kramer, A., Ariceta, G., Rodríguez Arévalo, O. L., Gjerstad, A. C., Santiuste, C., Trujillo-Alemán, S., Ferraro, P. M., Methven, S., Santamaría, R., Naumovic, R., Resic, H., Hommel, K., Segelmark, M., Ambühl, P. M., Sorensen, S. S., Parmentier, C., Vidal, E., Bakkaloglu, S. A., ... Torra, R. (2025). Inherited kidney disease and CAKUT are common causes of kidney failure requiring kidney replacement therapy: An ERA Registry study. *Nephrology Dialysis Transplantation*, *40*(5), 1020–1031. https://doi.org/10.1093/ndt/gfae240
- **[R10]** Morello, W., Baskin, E., Jankauskiene, A., Yalcinkaya, F., Zurowska, A., Puccio, G., Serafinelli, J., La Manna, A., Krzemień, G., Pennesi, M., La Scola, C., Becherucci, F., Brugnara, M., Yuksel, S., Mekahli, D., Chimenz, R., De Palma, D., Zucchetta, P., Vajauskas, D., ... PREDICT Study Group. (2023). Antibiotic prophylaxis in infants with grade III, IV, or V vesicoureteral reflux. *New England Journal of Medicine*, *389*(11), 987–997. https://doi.org/10.1056/NEJMoa2300161
- **[R11]** Wolf, A. J., Liu, S., Stedman, M., Grimm, P., Chaudhuri, A., Hains, D. S., Starr, M. C., Kan, K., Sutherland, S. M., & Schroeder, A. R. (2026). Trends in end-stage kidney disease due to reflux nephropathy in children and young adults. *Pediatrics*, *157*, e2025072092. https://doi.org/10.1542/peds.2025-072092
- **[R12]** Kohl, S., Avni, F. E., Boor, P., Capone, V., Clapp, W. L., De Palma, D., Harris, T., Heidet, L., Hilger, A. C., Liapis, H., Lilien, M., Manzoni, G., Montini, G., Negrisolo, S., Pierrat, M. J., Raes, A., Reutter, H., Schreuder, M. F., Weber, S., ... Liebau, M. C. (2022). Definition, diagnosis and clinical management of non-obstructive kidney dysplasia: A consensus statement by the ERKNet Working Group on Kidney Malformations. *Nephrology Dialysis Transplantation*, *37*(12), 2351–2362. https://doi.org/10.1093/ndt/gfac207
- **[R13]** Capone, V., Persico, N., Berrettini, A., Decramer, S., De Marco, E. A., De Palma, D., Familiari, A., Feitz, W., Herthelius, M., Kazlauskas, V., Liebau, M., Manzoni, G., Maternik, M., Mosiello, G., Schanstra, J. P., Vande Walle, J., Wühl, E., Ylinen, E., Zurowska, A., ... Montini, G. (2022). Definition, diagnosis and management of fetal lower urinary tract obstruction: Consensus of the ERKNet CAKUT-Obstructive Uropathy Work Group. *Nature Reviews Urology*, *19*(5), 295–303. https://doi.org/10.1038/s41585-022-00563-8
- **[R14]** Groen In 't Woud, S., Roeleveld, N., Westland, R., Renkema, K. Y., Steffens, M. G., Gracchi, V., Lilien, M. R., van Wijk, J. A. E., Feitz, W. F. J., Schreuder, M. F., van der Zanden, L. F. M., & Solitary Functioning Kidney: Aetiology and Prognosis (SOFIA) study group. (2023). Uncovering risk factors for kidney injury in children with a solitary functioning kidney. *Kidney International*, *103*(1), 156–165. https://doi.org/10.1016/j.kint.2022.09.028
- **[R15]** Matsell, D. G., Bao, C., Po White, T., Chan, E., Matsell, E., Cojocaru, D., Catapang, M., & Pediatric Nephrology Clinical Pathway Development Team. (2021). Outcomes of solitary functioning kidneys: Renal agenesis is different than multicystic dysplastic kidney disease. *Pediatric Nephrology*, *36*(11), 3673–3680. https://doi.org/10.1007/s00467-021-05064-1
- **[R16]** Flogelova, H., Bouchalova, K., Smakal, O., Halek, J., Langova, K., & Cizkova, K. (2024). Early diagnosis of solitary functioning kidney: Comparing the prognosis of kidney agenesis and multicystic dysplastic kidney. *Pediatric Nephrology*, *39*(9), 2645–2654. https://doi.org/10.1007/s00467-024-06360-2
- **[R17]** ESCAPE Trial Group, Wühl, E., Trivelli, A., Picca, S., Litwin, M., Peco-Antic, A., Zurowska, A., Testa, S., Jankauskiene, A., Emre, S., Caldas-Afonso, A., Anarat, A., Niaudet, P., Mir, S., Bakkaloglu, A., Enke, B., Montini, G., Wingen, A. M., Sallay, P., ... Schaefer, F. (2009). Strict blood-pressure control and progression of renal failure in children. *New England Journal of Medicine*, *361*(17), 1639–1650. https://doi.org/10.1056/NEJMoa0902066
- **[R18]** van den Belt, S. M., Heerspink, H. J. L., Gracchi, V., de Zeeuw, D., Wühl, E., Schaefer, F., & ESCAPE Trial Group. (2018). Early proteinuria lowering by angiotensin-converting enzyme inhibition predicts renal survival in children with CKD. *Journal of the American Society of Nephrology*, *29*(8), 2225–2233. https://doi.org/10.1681/ASN.2018010036
- **[R19]** Ardissino, G., Viganò, S., Testa, S., Daccò, V., Paglialonga, F., Leoni, A., Belingheri, M., Avolio, L., Ciofani, A., Claris-Appiani, A., Cusi, D., Edefonti, A., Ammenti, A., Cecconi, M., Fede, C., Ghio, L., La Manna, A., Maringhini, S., Papalia, T., ... ItalKid Project. (2007). No clear evidence of ACEi efficacy on the progression of chronic kidney disease in children with hypodysplastic nephropathy: Report from the ItalKid Project database. *Nephrology Dialysis Transplantation*, *22*(9), 2525–2530. https://doi.org/10.1093/ndt/gfm237
- **[R20]** Calderon-Margalit, R., Efron, G., Pleniceanu, O., Tzur, D., Stern-Zimmer, M., Afek, A., Erlich, T., Derazne, E., Kark, J. D., Keinan-Boker, L., Twig, G., & Vivante, A. (2021). Congenital anomalies of the kidney and urinary tract and adulthood risk of urinary tract cancer. *Kidney International Reports*, *6*(4), 946–952. https://doi.org/10.1016/j.ekir.2021.01.003
- **[R21]** Attini, R., Kooij, I., Montersino, B., Fassio, F., Gerbino, M., Biolcati, M., Versino, E., Todros, T., & Piccoli, G. B. (2018). Reflux nephropathy and the risk of preeclampsia and of other adverse pregnancy-related outcomes: A systematic review and meta-analysis of case series and reports in the new millennium. *Journal of Nephrology*, *31*(6), 833–846. https://doi.org/10.1007/s40620-018-0515-1
- **[R22]** Kolvenbach, C. M., Shril, S., & Hildebrandt, F. (2023). The genetics and pathogenesis of CAKUT. *Nature Reviews Nephrology*, *19*(11), 709–720. https://doi.org/10.1038/s41581-023-00742-9
- **[R23]** Verbitsky, M., Westland, R., Perez, A., Kiryluk, K., Liu, Q., Krithivasan, P., Mitrotti, A., Fasel, D. A., Batourina, E., Sampson, M. G., Bodria, M., Werth, M., Kao, C., Martino, J., Capone, V. P., Vivante, A., Shril, S., Kil, B. H., Marasà, M., ... Sanna-Cherchi, S. (2019). The copy number variation landscape of congenital anomalies of the kidney and urinary tract. *Nature Genetics*, *51*(1), 117–127. https://doi.org/10.1038/s41588-018-0281-y
- **[R24]** Milo Rasouly, H., Krishna Murthy, S. B., Vena, N., Povysil, G., Beenken, A., Verbitsky, M., Shril, S., Lekkerkerker, I., Yang, S., Khan, A., Fasel, D., Wongboonsin, J., Martino, J., Ke, J., Elefant, N., Tomar, N., Harnof, O., Kisselev, S., Bheda, S., ... Gharavi, A. G. (2025). Exome analysis links kidney malformations to developmental disorders and reveals causal genes. *Nature Communications*, *16*(1), 7290. https://doi.org/10.1038/s41467-025-62319-3
- **[R25]** Clissold, R. L., Hamilton, A. J., Hattersley, A. T., Ellard, S., & Bingham, C. (2015). HNF1B-associated renal and extra-renal disease: An expanding clinical spectrum. *Nature Reviews Nephrology*, *11*(2), 102–112. https://doi.org/10.1038/nrneph.2014.232
- **[R26]** Weber, S., Moriniere, V., Knüppel, T., Charbit, M., Dusek, J., Ghiggeri, G. M., Jankauskiené, A., Mir, S., Montini, G., Peco-Antic, A., Wühl, E., Zurowska, A. M., Mehls, O., Antignac, C., Schaefer, F., & Salomon, R. (2006). Prevalence of mutations in renal developmental genes in children with renal hypodysplasia: Results of the ESCAPE study. *Journal of the American Society of Nephrology*, *17*(10), 2864–2870. https://doi.org/10.1681/ASN.2006030277
- **[R27]** Saccone, G., D'Alessandro, P., Escolino, M., Esposito, R., Arduino, B., Vitagliano, A., Quist-Nelson, J., Berghella, V., Esposito, C., & Zullo, F. (2020). Antenatal intervention for congenital fetal lower urinary tract obstruction (LUTO): A systematic review and meta-analysis. *Journal of Maternal-Fetal & Neonatal Medicine*, *33*(15), 2664–2670. https://doi.org/10.1080/14767058.2018.1555704
- **[R28]** Hewitt, I. K., Pennesi, M., Morello, W., Ronfani, L., & Montini, G. (2017). Antibiotic prophylaxis for urinary tract infection-related renal scarring: A systematic review. *Pediatrics*, *139*(5), e20163145. https://doi.org/10.1542/peds.2016-3145
- **[R29]** Harshman, L. A., & Brophy, P. D. (2012). PAX2 in human kidney malformations and disease. *Pediatric Nephrology*, *27*(8), 1265–1275. https://doi.org/10.1007/s00467-011-2053-0
- **[R30]** Borzych-Dużałka, D., Bonthuis, M., Ali, U., Yap, Y. C., Manno, M., Zhai, Y., Loza, R., Hashmi, S., Choi, N., Soulami, K., Exantus, J., Al Riyami, M. S., Mabrouk, S., Angeles, M. M., Zelaya-Camacho, C., Puspitasari, H. A., Huque, S. S., Cano, F., Ng, K. H., ... Schaefer, F. (2026). Regional variation of underlying kidney diseases in children undergoing chronic kidney replacement therapy around the globe. *Pediatric Nephrology*, *41*(5), 1451–1463. https://doi.org/10.1007/s00467-025-07096-3
- **[R31]** KDIGO Conference Participants. (2022). Genetics in chronic kidney disease: Conclusions from a Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference. *Kidney International*, *101*(6), 1126–1141. https://doi.org/10.1016/j.kint.2022.03.019
- **[R32]** Groen In 't Woud, S., Westland, R., Feitz, W. F. J., Roeleveld, N., van Wijk, J. A. E., van der Zanden, L. F. M., & Schreuder, M. F. (2021). Clinical management of children with a congenital solitary functioning kidney: Overview and recommendations. *European Urology Open Science*, *25*, 11–20. https://doi.org/10.1016/j.euros.2021.01.003
- **[R33]** La Scola, C., Ammenti, A., Bertulli, C., Bodria, M., Brugnara, M., Camilla, R., Capone, V., Casadio, L., Chimenz, R., Conte, M. L., Conversano, E., Corrado, C., Guarino, S., Luongo, I., Marsciani, M., Marzuillo, P., Meneghesso, D., Pennesi, M., Pugliese, F., ... Montini, G. (2022). Management of the congenital solitary kidney: Consensus recommendations of the Italian Society of Pediatric Nephrology. *Pediatric Nephrology*, *37*(9), 2185–2207. https://doi.org/10.1007/s00467-022-05528-y
