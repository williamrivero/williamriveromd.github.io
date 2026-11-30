# ANCA-Associated Vasculitis and the Kidney: RenalCareMatters Guide

## Blueprint v1.0 (build specification)

**Working title:** ANCA-Associated Vasculitis and the Kidney
**Subtitle:** When the body's own defense cells attack small blood vessels, and how treatment protects the kidneys
**Slug:** `guides/anca-vasculitis.html` · canonical `https://renalcarematters.com/guides/anca-vasculitis`
**Shape:** Dual-mode guide (Patients & Families · Clinicians), four languages in patient mode, clinician mode English-only
**Category on the guides index:** Nephrology & Kidney Disease › `glomerular` sub-group (`neph-glomerular`), icon `kidney` (or a new `vessel` glyph)
**Version:** 1.1 · evidence search date November 30, 2026 · KDIGO statements checked against the KDIGO website and the corrected guideline PDF (kdigo.org, November 30, 2026)
**Status:** Draft built to the site's medical teaching standard. **Not yet medically signed off.** Statements still marked ⚑ need Dr. Rivero's decision before the guide goes live; KDIGO wording is now quoted from the guideline (v1.1).

---

## 0. Why this guide, and why now

| # | Gap or trigger | What the guide does |
|---|---|---|
| 1 | `calc-anca-renal-risk.html` (Brix ANCA Renal Risk Score) has no guide to support it. Clinicians land on a score without the disease, and patients have no plain-language page at all. | A full disease guide that links the calculator at the point of use (biopsy and prognosis section). |
| 2 | ANCA vasculitis is covered only in passing: `nephritic-syndromes.html` (RPGN work-up), `anti-gbm-disease.html` (double-positive disease), `complement-targeted-therapy-kidney-disease.html` (avacopan), and the pediatric Academy module. | One page that owns the topic; the others link to it. |
| 3 | **KDIGO's response to the ADVOCATE retraction** (Rovin et al., *Kidney International* 2026;110:1335–1336). | A dedicated, dated "Where avacopan stands" box: what happened, what is still pending, and what KDIGO said it will do. |
| 4 | **The polyarteritis nodosa case** (Van Wynsberghe et al., *Kidney International* 2026;110:1615–1616): renal microaneurysms first read as pyelonephritis. | A section on telling small-vessel from medium-vessel disease, built around the case. |

---

### 0.0 KDIGO website check (November 30, 2026)

- The guidelines index (kdigo.org/guidelines/) lists 18 guidelines with no status, update or notice lines. The ANCA vasculitis page has no banner, notice or update about ADVOCATE, the retraction or the Evidence Review Team. It still describes the 2024 update as covering avacopan "as an alternative to glucocorticoids."
- The page lists the March 2024 *Kidney International Supplements* guideline (a focused update of the AAV chapter of the 2021 Glomerular Diseases guideline), the Executive Summary, both corrigenda (Figures 6–8 and 13; Practice Points 9.3.1.9 and 9.3.3.1), the Top 10 Takeaways for Clinicians, and a new **KDOQI US commentary (April 2026)**. It does not say the guideline is under review.
- So the only public KDIGO position on avacopan after the retraction is the *Kidney International* editorial [R11]. The guide should say exactly that, and re-check the KDIGO page whenever the avacopan box is reviewed.

Document links (KDIGO):
- Guideline PDF (corrected): https://kdigo.org/wp-content/uploads/2024/05/KDIGO-2024-ANCA-Vasculitis-Guideline-Update.pdf
- Executive Summary: https://kdigo.org/wp-content/uploads/2024/01/KDIGO-2024-ANCA-Vasculitis-Guideline-Update-Executive-Summary.pdf
- Corrigendum: https://kdigo.org/wp-content/uploads/2024/01/KDIGO-2024-ANCA-Vasculitis-Guideline-Corrigendum.pdf
- Top 10 Takeaways: https://kdigo.org/wp-content/uploads/2024/01/KDIGO-2024-AAV-Guideline-Top-10-Takeaways-for-Clinicians-1.pdf
- KDOQI commentary (Almaani, Ayoub & Geetha, 2026): https://kdigo.org/wp-content/uploads/2026/04/KDOQI-Commentary-KDIGO-2024-ANCA-Vasculitis-Guideline.pdf

---

## 0.1 Then → Now

| The older picture | What we understand now | Evidence (type) |
|---|---|---|
| "Wegener's granulomatosis" and "Churg–Strauss syndrome." | Eponyms retired. Granulomatosis with polyangiitis (GPA), microscopic polyangiitis (MPA), eosinophilic GPA (EGPA) and renal-limited vasculitis, defined by vessel size and ANCA (Chapel Hill 2012). | Consensus nomenclature [R19] |
| Name the disease by clinical syndrome (GPA vs MPA). | The antibody target (PR3 vs MPO) predicts relapse and phenotype better than the clinical label; ACR/EULAR 2022 classification criteria weight PR3/MPO heavily. Classification criteria are for research cohorts, not diagnosis. | Classification studies [R20, R21] |
| Cyclophosphamide is the only serious induction drug. | Rituximab is noninferior for induction and better for relapsing disease (RAVE); KDIGO 2024 recommends glucocorticoids with rituximab **or** cyclophosphamide. | RCTs [R5, R6]; guideline [R1] |
| High-dose glucocorticoids for months. | Reduced-dose glucocorticoid regimens were noninferior with fewer serious infections (PEXIVAS, LoVAS). | RCTs [R3, R9] |
| Plasma exchange for every patient with severe kidney disease. | PEXIVAS showed no significant reduction in death or end-stage kidney disease (ESKD); a meta-analysis found lower 12-month ESKD risk but more serious infections. KDIGO now says *consider* plasma exchange in defined groups. | RCT [R3]; meta-analysis [R4]; guideline [R1, R2] |
| Azathioprine maintenance. | Rituximab maintenance reduced major relapse compared with azathioprine (MAINRITSAN; RITAZAREM in relapsing disease), and extended rituximab lowered relapse further (MAINRITSAN3). | RCTs [R15–R17] |
| Avacopan as a glucocorticoid-sparing option (KDIGO 2024 Practice Point 9.3.1.7). | The ADVOCATE publication was **retracted** in 2026 after regulators found manipulated endpoint data. KDIGO will re-review the readjudicated data before deciding whether or how avacopan fits. | Retraction [R12]; editorial [R11]; regulator notices [R13, R14] |

---

## 1. Purpose and audience

Explain ANCA-associated vasculitis (AAV) through one chain: **neutrophils primed by infection or inflammation → ANCA binds → neutrophils fire inside small vessels → necrosis and crescents in the glomerulus → rapidly falling kidney function → treatment that stops the attack, then keeps it from returning.**

- **Patients & Families:** what the disease is, why it is urgent, what the treatments do, the warning signs, infection safety, and living with maintenance treatment.
- **Clinicians:** diagnosis without delay, histology and prognosis (link the calculator), induction and plasma exchange by evidence and grade, the avacopan status, maintenance and relapse, infection prophylaxis, and the small- vs medium-vessel distinction.

Voice: POD voice (as in the physiology course): direct, calm, mechanism first, Philippine practice in view (send-out ANCA and anti-GBM assays, transfer for plasma exchange and dialysis, cost of rituximab).

---

## 2. Page architecture

| Part | Detail |
|---|---|
| Template | Copy a current dual-mode guide (`lupus-nephritis.html` or `anti-gbm-disease.html`); keep the scaffold, change content only. |
| Mode keys | `wgmr-anca-vasculitis-mode`, `wgmr-anca-vasculitis-lang`; pre-paint restore (`patch_mode_restore.py`). |
| Hero | Patient: circular vignette (`hero-figure mode-patient`). Clinician: Summary abstract + Evidence Scorecard. |
| Calculator cards | `calc-anca-renal-risk.html` (primary), `calc-nephritic-toolkit.html`, `calc-anti-gbm-renal-risk.html`, `calc-plasma-volume.html`, `calc-corticosteroid-conversion.html`. |
| Tail | Glossary accordion → References accordion → dr-card-wrap → related-guides → footer. |
| Audits | APA, acronym, Evidence Scorecard, hero abstract: all must pass. |

---

## 3. Patients & Families tab (four languages)

Each section: short paragraphs, one picture, one "what you can do" box. English drafts below are the content brief; TL/CEB/KAP are written at build, with code-switching for hard terms (ANCA, rituximab, plasma exchange stay in English with a gloss).

**P1 · What is ANCA vasculitis?**
Vasculitis means inflamed blood vessels. In ANCA vasculitis, the immune system makes antibodies (ANCA) against proteins inside a type of white blood cell called a neutrophil. When those neutrophils are switched on, they attack the walls of the smallest blood vessels. The kidneys, lungs, nose, sinuses, ears, skin and nerves can all be hit. It is not contagious and it is not caused by anything you ate or did.

**P2 · Why the kidneys are hit so hard, and why it is urgent**
The kidney's filters (glomeruli) are knots of tiny vessels. Inflammation can scar them within days to weeks. Kidney function can fall fast ("rapidly progressive glomerulonephritis"). Scarred filters do not grow back, so the first weeks matter most. *What you can do:* if a doctor says this may be vasculitis, do not wait for a second opinion before starting treatment.

**P3 · Signs to notice**
Tea- or cola-colored urine, foamy urine, swelling, high blood pressure, coughing blood, shortness of breath, nosebleeds or crusting, sinus pain, ear problems, rash or purple spots, numbness or weakness in hands or feet, fever, weight loss, joint pain. *Red box (go to the emergency room now):* coughing up blood, struggling to breathe, passing very little urine.

**P4 · How doctors confirm it**
Blood tests (ANCA, anti-GBM, kidney function), urine tests (blood and protein), chest imaging, and often a kidney biopsy. Treatment may start before the biopsy, because waiting can cost kidney function.

**P5 · Treatment, step 1: stopping the attack (induction)**
Steroids plus rituximab or cyclophosphamide. Some people also get plasma exchange (blood is cleaned of antibodies through a machine) or dialysis while the kidneys recover. Explain each in two lines; no doses on the patient tab.

**P6 · Where avacopan stands (plain-language box)**
"You may read about a medicine called avacopan. In 2026 the main study behind it was withdrawn by the journal because some of its data had been changed. Drug regulators in the United States and Europe are reviewing it, and the kidney guideline group KDIGO will look at the corrected data before deciding whether it should be used. It is not registered in the Philippines. If you were prescribed it abroad, do not stop it on your own: talk to your nephrologist."

**P7 · Treatment, step 2: keeping it away (maintenance)**
Usually rituximab every few months (or azathioprine) for years. Relapses can happen; most are caught early with regular visits and urine tests.

**P8 · Staying safe from infection**
The treatment lowers immunity. An antibiotic (cotrimoxazole) is often given to prevent a dangerous lung infection; hepatitis B is checked before rituximab; vaccines are reviewed (no live vaccines while on treatment unless the doctor says so). Fever on treatment is urgent.

**P9 · Living with it**
Kidney recovery can continue for months. Some people need dialysis for a while; some need it long-term, and kidney transplant is possible once the disease is quiet. Fertility, pregnancy planning and bone health are part of the conversation. Questions to ask at each visit (printable list).

**P10 · A look-alike: when it is not small-vessel vasculitis**
One short paragraph pointing to the clinician section on polyarteritis nodosa: some vessel inflammation affects medium-sized arteries, does not involve ANCA, and can look like a kidney infection on a scan.

---

## 4. Clinicians tab (English only)

### 4.1 Hero Summary abstract (draft, ≤130 words; final text must match the body)

> **Diagnosis.** ANCA-associated vasculitis (AAV) is the leading cause of pauci-immune rapidly progressive glomerulonephritis; send myeloperoxidase (MPO)/proteinase 3 (PR3)-ANCA and anti-glomerular basement membrane (anti-GBM) antibodies together, and do not delay immunosuppression for biopsy in a compatible, deteriorating ANCA-positive patient (KDIGO 2024).
> **Treatment.** Glucocorticoids with rituximab or cyclophosphamide; reduced-dose glucocorticoids were noninferior with fewer serious infections (PEXIVAS). Consider plasma exchange for creatinine above 3.4 mg/dL, dialysis, rapidly rising creatinine, or alveolar hemorrhage with hypoxemia. Avacopan's evidence base (ADVOCATE) was retracted in 2026; KDIGO is re-reviewing.
> **Practice.** Rituximab maintenance, Pneumocystis prophylaxis, and the ANCA Renal Risk Score for kidney prognosis.

(≈118 words. `audit_hero_abstract.py` must pass.)

Add the `<template class="clinical-abstract">` (350–600 words): Background · Mechanism · What to do · Evidence · Practice · Bottom line, drawn only from sections 4.3–4.12.

### 4.2 Evidence Scorecard (≤4 rows)

| `.v` | `.l` (≤100 characters) |
|---|---|
| `64%` | RAVE: remission with rituximab (53% with cyclophosphamide); noninferior, better in relapsing disease |
| `HR 0.86` | PEXIVAS: death or ESKD with vs without plasma exchange (28.4% vs 31.0%); not significant |
| `5%` | MAINRITSAN: major relapse at 28 months on rituximab, vs 29% on azathioprine |
| `0–11` | ANCA Renal Risk Score: 3-year ESKD 0%, 26%, 68% by risk group (Brix 2018) |

`.ov-src`: `KDIGO 2024 · avacopan under re-review (2026)`. Keep values ≤8 characters; check with `audit_evidence_snapshot.py`.

### 4.3 C1 · Definitions and nomenclature

- Chapel Hill 2012: necrotizing vasculitis with few or no immune deposits, predominantly small vessels; GPA, MPA, EGPA, single-organ (renal-limited) [R19].
- PR3- vs MPO-ANCA; ANCA-negative pauci-immune GN exists (biopsy decides).
- ACR/EULAR 2022 criteria classify, they do not diagnose [R20, R21].
- Double-positive (ANCA + anti-GBM): link `anti-gbm-disease.html` (induce like anti-GBM, maintain like AAV).

### 4.4 C2 · Mechanism (certainty ladder applied)

Infection or inflammation primes neutrophils so MPO/PR3 move to the cell surface → ANCA binds → respiratory burst, degranulation, neutrophil extracellular traps (NETs) in glomerular capillaries → fibrinoid necrosis → Bowman's capsule rupture → crescents. The alternative complement pathway and C5a amplify neutrophil recruitment (this is the rationale for C5a receptor blockade; mechanism, not proof of benefit). Mark each step with its evidence rung (established physiology / animal model / hypothesis).

*Research frontier (one paragraph, labeled hypothesis-generating):* imaging mass cytometry of 15 biopsies (5 AAV, 5 lupus nephritis, 5 reference) found phosphorylated RIPK3 and FACL4 up-regulated in tubular and endothelial cells next to interstitial immune cells, especially T cells, suggesting cell-death pathways in tubulointerstitial injury [R33]. Small, cross-sectional; no treatment implication.

### 4.5 C3 · Presentation and diagnosis

- Renal: active sediment (dysmorphic red cells, red cell casts), subnephrotic proteinuria, rising creatinine; pulmonary–renal syndrome.
- Same-day MPO/PR3-ANCA and anti-GBM; C3/C4 normal in AAV.
- **KDIGO Practice Point 9.1.1:** in suspected small-vessel vasculitis with positive MPO- or PR3-ANCA, "waiting for a kidney biopsy to be performed or reported should not delay starting immunosuppressive therapy" [R1].
- Biopsy: pauci-immune necrotizing crescentic GN; Berden classes focal / crescentic / mixed / sclerotic, prognostic at 1 and 5 years [R23].
- **Calculator card here:** ANCA Renal Risk Score (normal glomeruli N0 >25% / N1 10–25% = 4 / N2 <10% = 6; interstitial fibrosis and tubular atrophy T1 >25% = 2; eGFR ≤15 = 3; low 0, intermediate 2–7, high 8–11; 36-month ESKD 0%, 26%, 68% in training and 0%, 27%, 78% in validation) [R24]. Note the improved score (Bate 2024) [R25]. Both predict kidney survival, not patient survival, and do not decide treatment.
- Philippine note: the send-out map (which lab runs ANCA/anti-GBM, turnaround, pathology with immunofluorescence and electron microscopy); link the nephritic-syndromes "send-out map" box rather than duplicating it.
- Link atlas plate **c33** (crescentic GN, ANCA vs anti-GBM) and biopsy cases `path-anca-necrosis`, `path-crescentic`, `path-crescentic-if`, `path-antigbm-if`; Video Lessons card `rpgn`.

### 4.6 C4 · Small-vessel or medium-vessel? The pyelonephritis that wasn't

**The case (summarize, never reproduce; cite [R26]).** A 41-year-old man with inflammatory low back pain, C-reactive protein 197 mg/L, neutrophilia, blood pressure 183/112 mm Hg, 4 kg weight loss and a prior *Staphylococcus aureus* paravertebral abscess. Microscopic hematuria without proteinuria or pyuria. Contrast CT: multiple bilateral wedge-shaped hypodense renal lesions, read as pyelonephritis. He stayed afebrile with sterile cultures while creatinine rose from 79 to 129 µmol/L over 2 weeks. ANCA, hepatitis B and C, HIV and cryoglobulins were negative; complement normal; transthoracic and transesophageal echocardiography, spine and brain MRI and whole-body PET were unrevealing. **Renal arteriography** showed bilateral distal intrarenal microaneurysms of the interlobar arteries: **polyarteritis nodosa (PAN).** Five-Factor Score (1996 version) 0, so glucocorticoids alone (pulse for 3 days, then prednisone 1 mg/kg/day), with blood pressure controlled on three drugs including an ACE inhibitor; creatinine stabilized at 126 µmol/L.

**Teaching table: how to tell them apart**

| Feature | ANCA-associated vasculitis (small vessels) | Polyarteritis nodosa (medium arteries) |
|---|---|---|
| Vessels | Capillaries, venules, arterioles; glomerular capillaries | Medium muscular arteries (interlobar, arcuate); spares capillaries |
| Glomerulonephritis | Pauci-immune necrotizing crescentic GN is the hallmark | **Absent by definition** (Chapel Hill 2012) [R19, R26] |
| Urine | Active sediment, red cell casts, proteinuria | Hematuria, moderate proteinuria, or bland |
| Blood pressure | Variable | Often severe (renin-mediated, from arterial stenosis and infarcts) |
| ANCA | Positive in most (MPO/PR3) | Negative |
| Lungs | Alveolar hemorrhage, nodules | Spared |
| Other clues | Sinus, ear, nose disease (GPA) | Mononeuritis multiplex, skin nodules or livedo, abdominal pain, testicular pain; hepatitis B in some |
| Best test | Kidney biopsy | **Angiography** (CT or catheter): microaneurysms, segmental irregularity |
| Biopsy | Diagnostic | Risky (bleeding from microaneurysms); imaging preferred [R26, R29] |
| Imaging pitfall | — | CT wedge-shaped areas mimic pyelonephritis or infarcts when microaneurysms are not seen [R28] |

**When to think PAN:** "pyelonephritis" with no fever, sterile cultures, severe hypertension and systemic inflammation; multifocal bilateral wedge-shaped lesions; weight loss, neuropathy, abdominal pain. Order targeted vascular imaging early.

**Prognosis and treatment (PAN, brief):** the 1996 Five-Factor Score (proteinuria >1 g/day, creatinine >1.58 mg/dL [140 µmol/L], cardiomyopathy, gastrointestinal and central nervous system involvement) stratified 5-year mortality at 11.9%, 25.9% and 45.95% [R31]; the 2009 revision (age >65, cardiac, gastrointestinal, creatinine ≥150 µmol/L, absence of ear-nose-throat signs in GPA/EGPA) gives 9%, 21% and 40% [R32]. ACR/Vasculitis Foundation 2021 supports cyclophosphamide with glucocorticoids for severe PAN and imaging or tissue biopsy for diagnosis [R30]. In an international cohort of 358 patients, relapse occurred in 48.5% and 10-year survival in systemic PAN was 89.0%; age ≥65, creatinine >140 µmol/L, gastrointestinal and central nervous system disease predicted death [R27]. Hepatitis B-associated PAN is managed differently (antiviral-based): one line plus a "screen for hepatitis B" note ⚑.

Figure: side-by-side "small vs medium vessel" schematic (see Section 6, F4).

### 4.7 C5 · Induction

- **KDIGO 2024 Recommendation 9.3.1.1 (1B):** "We recommend that glucocorticoids in combination with rituximab or cyclophosphamide be used as initial treatment of new-onset AAV" [R1].
- **Practice Point 9.3.1.2:** with serum creatinine >4 mg/dL, data for rituximab are limited; cyclophosphamide with glucocorticoids, or rituximab plus cyclophosphamide, can be considered [R1].
- **Practice Point 9.3.1.3 / Figure 7 (choosing the agent):** rituximab preferred for children and adolescents, premenopausal women and men concerned about fertility, frail older adults, when glucocorticoid-sparing matters most, relapsing disease and PR3-ANCA disease; cyclophosphamide preferred in severe GN (creatinine >4 mg/dL [354 µmol/L]) [R1]. (The PDF text layer runs the two columns together; confirm the column placement against the figure image before build.)
- **Practice Point 9.3.1.4 / Figure 8:** oral vs intravenous cyclophosphamide [R1].
- **Practice Point 9.3.1.5:** "Consider discontinuation of immunosuppressive therapy after 3 months in patients who remain on dialysis" and have no extrarenal disease [R1].
- **Practice Point 9.3.1.6 / Figure 9:** oral prednisolone taper, including the PEXIVAS reduced-dose schedule; rapid tapering preferred [R1].
- **RAVE** (197 ANCA-positive patients): remission 64% with rituximab vs 53% with cyclophosphamide, noninferior; in relapsing disease 67% vs 42% [R5].
- **RITUXVAS** (44 patients, median age 68, GFR 18): sustained remission 76% vs 82%, no difference; adverse events similar [R6].
- **CYCLOPS:** pulse vs daily oral cyclophosphamide, remission 88.1% vs 87.7%; cumulative dose 8.2 vs 15.9 g; less leukopenia (HR 0.41); more relapses after pulse [R7].
- **Glucocorticoid dose:** PEXIVAS reduced-dose regimen noninferior for death or ESKD (27.9% vs 25.5%) with fewer serious infections in year one (incidence rate ratio 0.69) [R3]; LoVAS (140 patients, median age 73) reduced vs high-dose with rituximab: remission 71.0% vs 69.2%, serious adverse events 18.8% vs 36.9%, serious infections 7.2% vs 20.0% [R9]. KDIGO notes LoVAS enrolled Japanese patients, mostly MPO-ANCA, and **excluded severe glomerulonephritis and alveolar hemorrhage (oxygen >2 L/min)**, so its result does not extend to severe kidney disease [R1].
- Doses: show only the regimens as the trials and KDIGO state them, in a table labeled with the source; no house doses.

Algorithm figure F3 (journal style): new AAV → severity → induction choice → plasma exchange decision → maintenance.

### 4.8 C6 · Plasma exchange

- **MEPEX** (137 patients, creatinine >5.8 mg/dL): dialysis-independent at 3 months 69% vs 49%; ESKD at 12 months 19% vs 43%; survival similar [R10].
- **PEXIVAS** (704 patients): death or ESKD 28.4% vs 31.0%, HR 0.86, not significant [R3].
- **Walsh 2022 meta-analysis** (9 trials, 1,060 participants): no important effect on mortality (RR 0.90); lower 12-month ESKD (RR 0.62, 95% CI 0.39–0.98); more serious infections (RR 1.27); moderate certainty [R4].
- **KDIGO 2024 Practice Point 9.3.1.9 (as corrected):** consider plasma exchange for serum creatinine >3.4 mg/dL (>300 µmol/L), patients requiring dialysis or with rapidly rising creatinine, and diffuse alveolar hemorrhage with hypoxemia [R1, R2]. KDIGO assigns no grades to practice points: say so.
- **Practice Point 9.3.1.10:** add plasma exchange for ANCA and anti-GBM overlap [R1]. **Practice Points 9.4.1.1–9.4.1.2 (refractory disease, alveolar hemorrhage):** increase glucocorticoids or switch between rituximab and cyclophosphamide, and consider plasma exchange [R1].
- Reasoning: the benefit is absolute-risk dependent (greater with higher baseline creatinine); the cost is infection. Link `calc-plasma-volume.html`.
- Philippine note: plasma exchange availability is center-dependent; early transfer.

### 4.9 C7 · Where avacopan stands (dated box; update when KDIGO acts)

**What KDIGO 2024 said.** Practice Point 9.3.1.7: "Avacopan may be used as an alternative to glucocorticoids"; KDIGO adds that patients at higher risk of glucocorticoid toxicity may benefit most. It was an implementation consideration to Recommendation 9.3.1.1, based on ADVOCATE [R1, R8, R11]. As of November 30, 2026, the KDIGO guideline page still carries this wording with no notice; the editorial is KDIGO's only public update [R11].

**What happened in 2026** (from the KDIGO editorial and the primary notices):

| When | Event | Source |
|---|---|---|
| Early 2026 | FDA and EMA raise data-integrity concerns about ADVOCATE; formal reviews begin | [R11] |
| April 2026 | FDA's Center for Drug Evaluation and Research proposes withdrawal; its April 27 letter to Amgen says unblinded study personnel manipulated endpoint results | [R11, R13] |
| June 2026 | EMA's CHMP recommends revoking the EU marketing authorization | [R11, R14] |
| June 29, 2026 | *NEJM* publishes the retraction of the ADVOCATE paper (the KDIGO editorial dates it July 2026) | [R12] |
| Late July 2026 | Amgen submits a blinded readjudication by the Duke Clinical Research Institute plus real-world data to the FDA with a hearing request | [R11] |
| August 2026 | European Commission confirms revocation; as of August 22, avacopan had not been withdrawn from the US market; hearing pending in mid-August | [R11] |
| Next | **KDIGO will reconvene its Evidence Review Team to evaluate the readjudicated ADVOCATE data and real-world data, then decide whether or how avacopan is included in the guideline** | [R11] |

**Disclosure to show:** the editorial's authors wrote the 2024 guideline; Dr. Jayne was one of the two academic authors who requested the retraction [R11].

**How the guide phrases practice** (⚑ Dr. Rivero's call; the sources state no recommendation): avacopan is not in the Philippine FDA registry that the Drug Index reads; the published efficacy evidence for it is retracted; glucocorticoid-sparing currently rests on reduced-dose regimens (PEXIVAS, LoVAS). A patient started on it abroad should not stop it without a nephrologist's review. Link `complement-targeted-therapy-kidney-disease.html` and atlas plate **lm25**, which already carry the retraction.

### 4.10 C8 · Maintenance, relapse and monitoring

- **MAINRITSAN** (115 patients): major relapse at 28 months 5% with rituximab vs 29% with azathioprine (HR 6.61 for azathioprine) [R15].
- **MAINRITSAN3** (97 patients): extended rituximab, relapse-free survival at 28 months 96% vs 74% with placebo [R16].
- **RITAZAREM** (relapsing disease): rituximab superior to azathioprine (HR 0.41); serious adverse events 22% vs 36% [R17].
- **KDIGO Recommendation 9.3.2.1 (1C):** "We recommend maintenance therapy with either rituximab, or azathioprine and low-dose glucocorticoids" after induction [R1].
- **Practice Point 9.3.2.1:** "Following rituximab induction, maintenance immunosuppressive therapy should be given to most patients." **9.3.2.2:** "The optimal duration of remission therapy is between 18 months and 4 years after induction of remission." **9.3.2.3:** weigh relapse risk before stopping, and tell patients to seek care promptly if symptoms return [R1].
- **Practice Point 9.3.2.4:** mycophenolate mofetil or methotrexate may replace azathioprine if it is not tolerated; "Methotrexate should not be used for patients with a GFR <60 ml/min per 1.73 m2." **9.3.2.5 / Figure 13:** rituximab favored for relapsing disease, PR3-ANCA and frail older adults; azathioprine for allergy to rituximab, low baseline IgG or limited rituximab access. **9.3.2.6 / Figure 14:** doses and durations [R1].
- **Relapse, Practice Point 9.3.3.1 (corrected):** "Patients with relapsing disease should be reinduced (Recommendation 9.3.1.1.), preferably with rituximab" [R1, R2].
- **ANCA monitoring, Practice Point 9.2.3.1:** persistent ANCA, a rising level, or conversion from negative to positive may predict relapse and should inform treatment decisions [R1]. Phrase it as KDIGO does: a signal to look harder, alongside clinical and urine review.
- Relapse vs damage: active sediment and new proteinuria vs stable scarring.

### 4.11 C9 · Infection prevention and long-term care

- *Pneumocystis jirovecii* pneumonia (PJP) prophylaxis: in rheumatic disease on prolonged high-dose glucocorticoids, trimethoprim-sulfamethoxazole was associated with lower 1-year PJP incidence (adjusted HR 0.07); PJP mortality 36.7%; number needed to treat 52 vs number needed to harm for serious reaction 131 [R18] (observational). KDIGO's rationale text (not a numbered practice point) advises low-dose trimethoprim-sulfamethoxazole "for the duration of the cyclophosphamide course or for 6 months following rituximab induction," with longer use considered for repeated rituximab [R1]. Link drug page `sulfamethoxazole-trimethoprim`; kidney dose adjustment per the drug page.
- Hepatitis B: KDIGO lists HBV and HCV reactivation as a long-term risk that differs between agents but gives no screening instruction [R1]; the US rituximab label's boxed warning says to screen all patients for HBV before starting and to monitor during and after treatment [R34]. Immunoglobulin G at baseline and every 6 months on rituximab (KDIGO rationale text) [R1]. Vaccines: link `viral-infections-vaccinations-ckd.html`.
- Cumulative cyclophosphamide (bladder, malignancy, fertility); glucocorticoid toxicity (bone, glucose, cataract).
- Dialysis-dependent at presentation: Practice Point 9.3.1.5, consider stopping immunosuppression after 3 months on dialysis without extrarenal disease [R1].
- **Transplant, Practice Point 9.4.2.1:** delay transplantation until complete clinical remission for at least 6 months; persistent ANCA should not delay it. AAV recurs after transplant at about 0.02–0.03 per patient-year, unaffected by remission length or pre-transplant ANCA status [R1].
- Cardiovascular risk is raised after AAV; blood pressure and lipids per CKD care.

### 4.12 C10 · Prognosis and the Philippine setting

- Kidney prognosis: ARRS (calculator), Berden class, eGFR at diagnosis.
- Practical: send-out serology turnaround, biopsy access, rituximab cost and access ⚑ (no unverified prices; link the Drug Index product list), PhilHealth/HMO coverage ⚑ (verify before stating).

### 4.13 Pediatric note
One paragraph linking `academy/attending-pediatric-nephrologist-12-lupus-vasculitis.html`; KDIGO Figure 7 lists children and adolescents among those in whom rituximab is preferred [R1]; adult trial data are extrapolated.

---

## 5. Cross-links and wiring

| Target | Where it appears |
|---|---|
| `calc-anca-renal-risk.html` | Card in C3; reverse link: add "Read the guide" to the calculator's Related Guides |
| `nephritic-syndromes.html`, `anti-gbm-disease.html`, `glomerulonephritis.html`, `complement-targeted-therapy-kidney-disease.html`, `lupus-nephritis.html`, `hematuria-blood-in-urine.html`, `recurrent-uti-ckd.html` (the pyelonephritis mimic), `viral-infections-vaccinations-ckd.html` | Related guides + inline links; add `anca-vasculitis.html` to each sibling's `related_guides.json` array |
| Atlas plates c33, lm25 | "See it in the Atlas" (automatic via `patch_atlas_links.py` once plates list the guide in `atlas_extras.json`) |
| Biopsy cases `path-anca-necrosis`, `path-crescentic`, `path-crescentic-if`, `path-antigbm-if` | C3 links |
| Video Lessons `rpgn` | C3 "Introductory video lesson" box |
| Drug pages rituximab, cyclophosphamide, azathioprine, methotrexate, mycophenolate-mofetil, sulfamethoxazole-trimethoprim, prednisone, methylprednisolone | Inline on first mention |
| Guides index | Tile in `neph-glomerular`; run `generate_latest_guides.py`, `patch_audience_chips.py`, `generate_search_index.py`, `generate_sitemap.py` |
| `tools/drugdb/related_guides_overrides.json` | Make sure rituximab and cyclophosphamide pick up the new guide |

---

## 6. Image plan (prompts written at build with the house skills)

| # | Asset | Skill | Notes |
|---|---|---|---|
| F0 | Hero vignette (patient) | `williamriveromd-hero-vignette` | Filipino adult with family at a nephrology clinic reviewing urine test results; wordless, no watermark |
| F1 | Mechanism figure | `williamriveromd-biomedical-mechanism-figure` | Kidney → glomerulus inset: primed neutrophil, ANCA binding, NETs, necrosis, crescent; bottom flow injury → induction → remission; C5a step labeled "mechanism" |
| F2 | Organs involved | `williamriveromd-infographic-skill` | Body map: kidney, lung, ENT, skin, nerves; patient tab |
| F3 | Induction and maintenance algorithm | `williamriveromd-algorithm-generator-skill` (journal style, Mode B) | Plasma exchange node uses PP 9.3.1.9 criteria; avacopan node shown as "under KDIGO re-review" |
| F4 | Small vs medium vessel | `williamriveromd-simple-figure` | Left: glomerular capillary with crescent (AAV). Right: interlobar artery with microaneurysms and wedge infarct (PAN); caption: "CT can mimic pyelonephritis" |
| F5 | Avacopan timeline | simple figure | Dated strip, 2021 approval → 2024 KDIGO PP 9.3.1.7 → 2026 events → "KDIGO Evidence Review Team" |
| OG | Share card 1200 × 630 | infographic skill | Light background, title, kidney + vessel motif |

All figures: `<figcaption>` with `.fig-desc` and `fig-abbrevs`; `© renalcarematters.com` on every figure.

---

## 7. Glossary seed

**Abbreviations:** AAV, ANCA, MPO, PR3, GPA, MPA, EGPA, GN, RPGN, anti-GBM, ESKD, eGFR, IFTA, ARRS, NETs, C5a, PJP, TMP-SMX, PAN, FFS, CT, MRI, PET, CHCC, ACR, EULAR, KDIGO, FDA, EMA, CHMP, NEJM, HBV, HR, RR, RCT.
**Terms:** vasculitis, neutrophil, pauci-immune, crescent, fibrinoid necrosis, induction, maintenance, remission, relapse, plasma exchange, microaneurysm, interlobar artery, mononeuritis multiplex, retraction, readjudication, practice point.

---

## 8. Accuracy rules for this guide

1. KDIGO statements quoted with their number and grade exactly; ungraded practice points called ungraded. Items marked ⚑ are checked against the guideline text before build.
2. No dose that no trial or guideline states; dose tables carry their source.
3. Observational findings worded "associated with" (PJP prophylaxis, cardiovascular risk).
4. Avacopan box dated ("as of November 30, 2026") and revised when KDIGO, the FDA hearing or any regulator acts. The date discrepancy (KDIGO "July"; *NEJM* online June 29) is shown with both sources.
5. The PAN case is summarized in our own words with a citation; its figures are not reproduced.
6. American English throughout.

---

## 9. Acceptance checklist

- [ ] `audit_apa_references.py --guide anca-vasculitis.html` N/N
- [ ] `audit_acronym_expansion.py --guide anca-vasculitis.html` N/N
- [ ] `audit_evidence_snapshot.py` and `audit_hero_abstract.py` pass
- [ ] WCAG AA contrast in Light, Dim, Dark; E-paper legible
- [ ] Patient tab complete in EN/TL/CEB/KAP
- [ ] Calculator reverse link added; related_guides.json updated both ways
- [ ] `/setup-guide anca-vasculitis.html` pipeline run; Latest guides strip shows it
- [ ] All ⚑ items resolved and signed off by Dr. Rivero

---

## 10. Open items for Dr. Rivero

1. ~~KDIGO wording and grades~~ **Resolved in v1.1** from the corrected guideline PDF (Rec 9.3.1.1 1B; Rec 9.3.2.1 1C; PPs 9.1.1, 9.2.3.1, 9.3.1.2–9.3.1.10, 9.3.2.1–9.3.2.6, 9.3.3.1, 9.4.1.1–9.4.1.2, 9.4.2.1). Remaining check: Figure 7 column placement against the figure image.
2. The practice phrasing in the avacopan box (C7): the sources give no recommendation.
3. ~~LoVAS exclusions~~ **Resolved in v1.1:** severe GN and alveolar hemorrhage were excluded (KDIGO text).
6. Whether to cite the KDOQI US commentary (April 2026) and the UK and Ireland Vasculitis Society (UKIVAS) statement on avacopan (May 1, 2026) in the avacopan box; both found during the KDIGO check, not yet reviewed.
4. Philippine specifics: rituximab access and cost, PhilHealth/HMO coverage, plasma exchange centers.
5. Hepatitis B-associated PAN: one line or a short subsection.

---

## 11. References (APA 7; PubMed-verified unless noted)

1. **[R1]** Kidney Disease: Improving Global Outcomes (KDIGO) ANCA Vasculitis Work Group. (2024). KDIGO 2024 clinical practice guideline for the management of antineutrophil cytoplasmic antibody (ANCA)-associated vasculitis. *Kidney International*, *105*(3S), S71–S116. https://doi.org/10.1016/j.kint.2023.10.008
2. **[R2]** Kidney Disease: Improving Global Outcomes (KDIGO) ANCA Vasculitis Work Group. (2024). *Corrigendum: KDIGO 2024 clinical practice guideline for the management of ANCA-associated vasculitis (amendments to Figures 6–8 and 13 and Practice Points 9.3.1.9 and 9.3.3.1)*. https://doi.org/10.1016/j.kint.2024.04.003 (publisher record; not indexed in PubMed)
3. **[R3]** Walsh, M., Merkel, P. A., Peh, C. A., Szpirt, W. M., Puéchal, X., Fujimoto, S., Hawley, C. M., Khalidi, N., Floßmann, O., Wald, R., Girard, L. P., Levin, A., Gregorini, G., Harper, L., Clark, W. F., Pagnoux, C., Specks, U., Smyth, L., Tesar, V., ... Jayne, D. R. W. (2020). Plasma exchange and glucocorticoids in severe ANCA-associated vasculitis. *New England Journal of Medicine*, *382*(7), 622–631. https://doi.org/10.1056/NEJMoa1803537
4. **[R4]** Walsh, M., Collister, D., Zeng, L., Merkel, P. A., Pusey, C. D., Guyatt, G., Au Peh, C., Szpirt, W., Ito-Hara, T., Jayne, D. R. W., & Plasma Exchange and Glucocorticoid Dosing for Patients with ANCA-Associated Vasculitis BMJ Rapid Recommendations Group. (2022). The effects of plasma exchange in patients with ANCA-associated vasculitis: An updated systematic review and meta-analysis. *BMJ*, *376*, e064604. https://doi.org/10.1136/bmj-2021-064604
5. **[R5]** Stone, J. H., Merkel, P. A., Spiera, R., Seo, P., Langford, C. A., Hoffman, G. S., Kallenberg, C. G., St Clair, E. W., Turkiewicz, A., Tchao, N. K., Webber, L., Ding, L., Sejismundo, L. P., Mieras, K., Weitzenkamp, D., Ikle, D., Seyfert-Margolis, V., Mueller, M., Brunetta, P., ... RAVE-ITN Research Group. (2010). Rituximab versus cyclophosphamide for ANCA-associated vasculitis. *New England Journal of Medicine*, *363*(3), 221–232. https://doi.org/10.1056/NEJMoa0909905
6. **[R6]** Jones, R. B., Tervaert, J. W., Hauser, T., Luqmani, R., Morgan, M. D., Peh, C. A., Savage, C. O., Segelmark, M., Tesar, V., van Paassen, P., Walsh, D., Walsh, M., Westman, K., Jayne, D. R., & European Vasculitis Study Group. (2010). Rituximab versus cyclophosphamide in ANCA-associated renal vasculitis. *New England Journal of Medicine*, *363*(3), 211–220. https://doi.org/10.1056/NEJMoa0909169
7. **[R7]** de Groot, K., Harper, L., Jayne, D. R., Flores Suarez, L. F., Gregorini, G., Gross, W. L., Luqmani, R., Pusey, C. D., Rasmussen, N., Sinico, R. A., Tesar, V., Vanhille, P., Westman, K., Savage, C. O., & EUVAS (European Vasculitis Study Group). (2009). Pulse versus daily oral cyclophosphamide for induction of remission in antineutrophil cytoplasmic antibody-associated vasculitis: A randomized trial. *Annals of Internal Medicine*, *150*(10), 670–680. https://doi.org/10.7326/0003-4819-150-10-200905190-00004
8. **[R8]** Jayne, D. R. W., Merkel, P. A., Schall, T. J., Bekker, P., & ADVOCATE Study Group. (2021). Avacopan for the treatment of ANCA-associated vasculitis [Retracted]. *New England Journal of Medicine*, *384*(7), 599–609. https://doi.org/10.1056/NEJMoa2023386
9. **[R9]** Furuta, S., Nakagomi, D., Kobayashi, Y., Hiraguri, M., Sugiyama, T., Amano, K., Umibe, T., Kono, H., Kurasawa, K., Kita, Y., Matsumura, R., Kaneko, Y., Ninagawa, K., Hiromura, K., Kagami, S. I., Inaba, Y., Hanaoka, H., Ikeda, K., Nakajima, H., & LoVAS Collaborators. (2021). Effect of reduced-dose vs high-dose glucocorticoids added to rituximab on remission induction in ANCA-associated vasculitis: A randomized clinical trial. *JAMA*, *325*(21), 2178–2187. https://doi.org/10.1001/jama.2021.6615
10. **[R10]** Jayne, D. R., Gaskin, G., Rasmussen, N., Abramowicz, D., Ferrario, F., Guillevin, L., Mirapeix, E., Savage, C. O., Sinico, R. A., Stegeman, C. A., Westman, K. W., van der Woude, F. J., de Lind van Wijngaarden, R. A., Pusey, C. D., & European Vasculitis Study Group. (2007). Randomized trial of plasma exchange or high-dosage methylprednisolone as adjunctive therapy for severe renal vasculitis. *Journal of the American Society of Nephrology*, *18*(7), 2180–2188. https://doi.org/10.1681/ASN.2007010090
11. **[R11]** Rovin, B. H., Jayne, D. R. W., Sanders, J. F., Tesar, V., & Floege, J. (2026). Kidney Disease: Improving Global Outcomes (KDIGO) response to the retraction of the ADVOCATE trial publication on avacopan for the treatment of ANCA-associated vasculitis. *Kidney International*, *110*(6), 1335–1336. https://doi.org/10.1016/j.kint.2026.08.012
12. **[R12]** Rubin, E. J. (2026). Retraction: Jayne DRW et al. Avacopan for the treatment of ANCA-associated vasculitis. N Engl J Med 2021;384:599-609. *New England Journal of Medicine*. Advance online publication. https://doi.org/10.1056/NEJMe2608684
13. **[R13]** U.S. Food and Drug Administration, Center for Drug Evaluation and Research. (2026). *ChemoCentryx, Inc.; Proposal to withdraw approval of new drug application for TAVNEOS (avacopan) capsules, 10 mg; opportunity for a hearing* (Docket No. FDA-2026-N-1321). Federal Register. https://www.federalregister.gov/d/2026-08455 (as cited by Rovin et al., 2026; see also the FDA statement of April 27, 2026: https://www.fda.gov/drugs/drug-alerts-and-statements/cder-proposes-withdraw-approval-tavneos)
14. **[R14]** European Medicines Agency. (2026). *Tavneos: Article 20 procedure (referral)*. https://www.ema.europa.eu/en/medicines/human/referrals/tavneos (as cited by Rovin et al., 2026; verify the page before publishing)
15. **[R15]** Guillevin, L., Pagnoux, C., Karras, A., Khouatra, C., Aumaître, O., Cohen, P., Maurier, F., Decaux, O., Ninet, J., Gobert, P., Quémeneur, T., Blanchard-Delaunay, C., Godmer, P., Puéchal, X., Carron, P. L., Hatron, P. Y., Limal, N., Hamidou, M., Ducret, M., ... French Vasculitis Study Group. (2014). Rituximab versus azathioprine for maintenance in ANCA-associated vasculitis. *New England Journal of Medicine*, *371*(19), 1771–1780. https://doi.org/10.1056/NEJMoa1404231
16. **[R16]** Charles, P., Perrodeau, É., Samson, M., Bonnotte, B., Néel, A., Agard, C., Huart, A., Karras, A., Lifermann, F., Godmer, P., Cohen, P., Hanrotel-Saliou, C., Martin-Silva, N., Pugnet, G., Maurier, F., Sibilia, J., Carron, P. L., Gobert, P., Meaux-Ruault, N., ... French Vasculitis Study Group. (2020). Long-term rituximab use to maintain remission of antineutrophil cytoplasmic antibody-associated vasculitis: A randomized trial. *Annals of Internal Medicine*, *173*(3), 179–187. https://doi.org/10.7326/M19-3827
17. **[R17]** Smith, R. M., Jones, R. B., Specks, U., Bond, S., Nodale, M., Al-Jayyousi, R., Andrews, J., Bruchfeld, A., Camilleri, B., Carette, S., Cheung, C. K., Derebail, V., Doulton, T., Ferraro, A., Forbess, L., Fujimoto, S., Furuta, S., Gewurz-Singer, O., Harper, L., ... RITAZAREM co-investigators. (2023). Rituximab versus azathioprine for maintenance of remission for patients with ANCA-associated vasculitis and relapsing disease: An international randomised controlled trial. *Annals of the Rheumatic Diseases*, *82*(7), 937–944. https://doi.org/10.1136/ard-2022-223559
18. **[R18]** Park, J. W., Curtis, J. R., Moon, J., Song, Y. W., Kim, S., & Lee, E. B. (2018). Prophylactic effect of trimethoprim-sulfamethoxazole for pneumocystis pneumonia in patients with rheumatic diseases exposed to prolonged high-dose glucocorticoids. *Annals of the Rheumatic Diseases*, *77*(5), 644–649. https://doi.org/10.1136/annrheumdis-2017-211796
19. **[R19]** Jennette, J. C., Falk, R. J., Bacon, P. A., Basu, N., Cid, M. C., Ferrario, F., Flores-Suarez, L. F., Gross, W. L., Guillevin, L., Hagen, E. C., Hoffman, G. S., Jayne, D. R., Kallenberg, C. G., Lamprecht, P., Langford, C. A., Luqmani, R. A., Mahr, A. D., Matteson, E. L., Merkel, P. A., ... Watts, R. A. (2013). 2012 revised International Chapel Hill Consensus Conference nomenclature of vasculitides. *Arthritis and Rheumatism*, *65*(1), 1–11. https://doi.org/10.1002/art.37715
20. **[R20]** Robson, J. C., Grayson, P. C., Ponte, C., Suppiah, R., Craven, A., Judge, A., Khalid, S., Hutchings, A., Watts, R. A., Merkel, P. A., Luqmani, R. A., & DCVAS Investigators. (2022). 2022 American College of Rheumatology/European Alliance of Associations for Rheumatology classification criteria for granulomatosis with polyangiitis. *Annals of the Rheumatic Diseases*, *81*(3), 315–320. https://doi.org/10.1136/annrheumdis-2021-221795
21. **[R21]** Suppiah, R., Robson, J. C., Grayson, P. C., Ponte, C., Craven, A., Khalid, S., Judge, A., Hutchings, A., Merkel, P. A., Luqmani, R. A., Watts, R. A., & DCVAS Investigators. (2022). 2022 American College of Rheumatology/European Alliance of Associations for Rheumatology classification criteria for microscopic polyangiitis. *Annals of the Rheumatic Diseases*, *81*(3), 321–326. https://doi.org/10.1136/annrheumdis-2021-221796
22. **[R22]** Hellmich, B., Sanchez-Alamo, B., Schirmer, J. H., Berti, A., Blockmans, D., Cid, M. C., Holle, J. U., Hollinger, N., Karadag, O., Kronbichler, A., Little, M. A., Luqmani, R. A., Mahr, A., Merkel, P. A., Mohammad, A. J., Monti, S., Mukhtyar, C. B., Musial, J., Price-Kuehne, F., ... Jayne, D. (2024). EULAR recommendations for the management of ANCA-associated vasculitis: 2022 update. *Annals of the Rheumatic Diseases*, *83*(1), 30–47. https://doi.org/10.1136/ard-2022-223764
23. **[R23]** Berden, A. E., Ferrario, F., Hagen, E. C., Jayne, D. R., Jennette, J. C., Joh, K., Neumann, I., Noël, L. H., Pusey, C. D., Waldherr, R., Bruijn, J. A., & Bajema, I. M. (2010). Histopathologic classification of ANCA-associated glomerulonephritis. *Journal of the American Society of Nephrology*, *21*(10), 1628–1636. https://doi.org/10.1681/ASN.2010050477
24. **[R24]** Brix, S. R., Noriega, M., Tennstedt, P., Vettorazzi, E., Busch, M., Nitschke, M., Jabs, W. J., Özcan, F., Wendt, R., Hausberg, M., Sellin, L., Panzer, U., Huber, T. B., Waldherr, R., Hopfer, H., Stahl, R. A. K., & Wiech, T. (2018). Development and validation of a renal risk score in ANCA-associated glomerulonephritis. *Kidney International*, *94*(6), 1177–1188. https://doi.org/10.1016/j.kint.2018.07.020
25. **[R25]** Bate, S., McGovern, D., Costigliolo, F., Tan, P. G., Kratky, V., Scott, J., Chapman, G. B., Brown, N., Floyd, L., Brilland, B., Martín-Nares, E., Aydın, M. F., Ilyas, D., Butt, A., Nic An Riogh, E., Kollar, M., Lees, J. S., Yildiz, A., Hinojosa-Azaola, A., ... Brix, S. R. (2024). The improved kidney risk score in ANCA-associated vasculitis for clinical practice and trials. *Journal of the American Society of Nephrology*, *35*(3), 335–346. https://doi.org/10.1681/ASN.0000000000000274
26. **[R26]** Van Wynsberghe, M., de Nattes, T., Rives, C., Gomez, H., Curado, A., Le Roy, F., & Guerrot, D. (2026). The Case | A 41-year-old man with presumed pyelonephritis and AKI. *Kidney International*, *110*(6), 1615–1616. https://doi.org/10.1016/j.kint.2026.05.037
27. **[R27]** Karadag, O., Bolek, E. C., Ayan, G., Mohammad, A. J., Grayson, P. C., Pagnoux, C., Martín-Nares, E., Monti, S., Abe, Y., Alberici, F., Alibaz-Oner, F., Cuthbertson, D., Dagna, L., Direskeneli, H., Khalidi, N. A., Koening, C., Langford, C. A., McAlear, C. A., Monach, P. A., ... GLOBAL-PAN Collaborators. (2024). Clinical characteristics and outcomes of polyarteritis nodosa: An international study. *Arthritis & Rheumatology*, *76*(7), 1120–1129. https://doi.org/10.1002/art.42817
28. **[R28]** Ozaki, K., Miyayama, S., Ushiogi, Y., & Matsui, O. (2009). Renal involvement of polyarteritis nodosa: CT and MR findings. *Abdominal Imaging*, *34*(2), 265–270. https://doi.org/10.1007/s00261-008-9377-7
29. **[R29]** Terrier, B., Darbon, R., Durel, C. A., Hachulla, E., Karras, A., Maillard, H., Papo, T., Puechal, X., Pugnet, G., Quemeneur, T., Samson, M., Taille, C., & Guillevin, L. (2020). French recommendations for the management of systemic necrotizing vasculitides (polyarteritis nodosa and ANCA-associated vasculitides). *Orphanet Journal of Rare Diseases*, *15*(Suppl 2), 351. https://doi.org/10.1186/s13023-020-01621-3
30. **[R30]** Chung, S. A., Gorelik, M., Langford, C. A., Maz, M., Abril, A., Guyatt, G., Archer, A. M., Conn, D. L., Full, K. A., Grayson, P. C., Ibarra, M. F., Imundo, L. F., Kim, S., Merkel, P. A., Rhee, R. L., Seo, P., Stone, J. H., Sule, S., Sundel, R. P., ... Mustafa, R. A. (2021). 2021 American College of Rheumatology/Vasculitis Foundation guideline for the management of polyarteritis nodosa. *Arthritis & Rheumatology*, *73*(8), 1384–1393. https://doi.org/10.1002/art.41776
31. **[R31]** Guillevin, L., Lhote, F., Gayraud, M., Cohen, P., Jarrousse, B., Lortholary, O., Thibult, N., & Casassus, P. (1996). Prognostic factors in polyarteritis nodosa and Churg-Strauss syndrome: A prospective study in 342 patients. *Medicine*, *75*(1), 17–28. https://doi.org/10.1097/00005792-199601000-00003
32. **[R32]** Guillevin, L., Pagnoux, C., Seror, R., Mahr, A., Mouthon, L., Toumelin, P. L., & French Vasculitis Study Group (FVSG). (2011). The Five-Factor Score revisited: Assessment of prognoses of systemic necrotizing vasculitides based on the French Vasculitis Study Group (FVSG) cohort. *Medicine*, *90*(1), 19–27. https://doi.org/10.1097/MD.0b013e318205a4c6
33. **[R33]** Weiß, M., Baker, M. L., Budiman, T., Lerner, G., Shelar, A., Moledina, D. G., Kakade, V. R., & Cantley, L. G. (2026). Resident immune cell neighborhoods associate with protein kinase pRIPK3 and fatty acid ligase FACL4 expression during cell injury in ANCA associated vasculitis and lupus nephritis. *Kidney International*, *110*, 1582–1587. https://doi.org/10.1016/j.kint.2026.07.031 (author list and pages from the article PDF; confirm issue number in PubMed)
34. **[R34]** U.S. Food and Drug Administration. (2026). *RIABNI (rituximab-arrx) injection: Prescribing information* (Version 13, effective October 1, 2026) [Drug label]. DailyMed. https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=da1c4de7-0e5b-4f72-97ec-7a8d368f085f
