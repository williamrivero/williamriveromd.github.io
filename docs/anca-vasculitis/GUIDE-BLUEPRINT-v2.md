# ANCA-Associated Vasculitis and the Kidney: RenalCareMatters Guide

## Blueprint v2.0 (final build specification)

**Title (H1):** ANCA Vasculitis and the Kidney
**Subtitle (patient):** When the body's defense cells attack the smallest blood vessels: the warning signs, why treatment starts fast, and how it keeps the kidneys working.
**Subtitle (clinician):** Diagnosis without delay, induction by evidence and grade, plasma exchange by absolute risk, where avacopan stands after the ADVOCATE retraction, and how to tell small-vessel from medium-vessel disease.
**Slug:** `guides/anca-vasculitis.html` · canonical `https://renalcarematters.com/guides/anca-vasculitis`
**Category:** Nephrology & Kidney Disease › Glomerular (`neph-glomerular`) · tile icon `kidney`
**Shape:** dual-mode (Patients & Families · Clinicians); patient mode in EN/TL/CEB/KAP; clinician mode English only
**Mode keys:** `wgmr-ancav-mode`, `wgmr-ancav-lang`
**Version:** 2.0 · evidence search date November 30, 2026 · supersedes v1.1 of the same date
**Status:** Built to the site's medical teaching standard and the POD voice. **Not yet medically signed off.** Items marked ⚑ need Dr. Rivero's decision before publication.

---

## 0. What changed from v1.1, and why

| # | v1.1 | v2.0 | Why |
|---|---|---|---|
| 1 | Content brief in plain outline | Written to the **POD voice** (tools/nursing/VOICE.md and the Physician on Duty modules): talk to the reader, short declarative sentences, a plain picture then "the picture has a limit," one bolded rule per section, a named Filipino case with concrete hours | The owner's preferred teaching voice, now applied to a guide |
| 2 | Plasma exchange as relative effects | **Absolute effects by risk group** from the BMJ Rapid Recommendation (Zeng 2022): one-year ESKD falls by about 0.1%, 2.1%, 4.6% and 16.0% across low → high risk groups while serious infections rise by about 2.7%, 4.9%, 8.5% and 13.5% | The teaching standard asks for absolute numbers; this is the clearest benefit–harm teaching set in the field |
| 3 | No relapse data from PEXIVAS | PEXIVAS relapse analysis (Junek 2024): 10.3 relapses per 100 patient-years; neither plasma exchange nor the steroid regimen changed relapse risk; PR3-ANCA raised it | Answers the commonest patient question ("will it come back?") with trial data |
| 4 | Long-term outlook missing | EUVAS long-term follow-up (Sánchez Álamo 2023): 848 trial patients, median follow-up 8 years, deaths mainly from infection (26%), cardiovascular disease (14%) and cancer (13%), excess mortality 14.2% at 5 years and 36.3% at 20 years; median survival 17.8 years | Shifts the reader from "surviving the first month" to "living well for decades," as the Lancet review urges (Kronbichler 2024) |
| 5 | Asian phenotype not addressed | Multinational 2020 cohort (Omura 2025): Japanese patients were older, more often MPO-ANCA and had more lung involvement; kidney-failure-or-death hazard was similar across regions | Closest published comparator for Philippine practice; no Philippine cohort exists in PubMed (searched November 30, 2026) |
| 6 | Drug-induced AAV absent | Hydralazine, propylthiouracil, levamisole-adulterated cocaine and immune checkpoint inhibitors; first step is stopping the drug (Cohen Tervaert 2026) | Propylthiouracil and hydralazine are commonly prescribed locally |
| 7 | ADVOCATE secondary analyses unaddressed | Teaching point: post hoc analyses of ADVOCATE (e.g., Geetha 2024, rituximab subgroup) inherit the trial's data-integrity problem and cannot be used to rescue it | Evidence appraisal skill the guide should model |
| 8 | No new calculator | **New calculator `calc-five-factor-score.html`** (1996 FFS and 2009 revised FFS, both items verified in PubMed) | Supports both the AAV prognosis section and the PAN section; no FFS tool exists on the site |
| 9 | KDIGO page check in v1.1 only | KDIGO page check recorded; KDOQI US commentary (April 2026) listed as further reading | The guideline page still shows no avacopan notice as of November 30, 2026 |
| 10 | Image plan as a table | Full image plan with GPT prompts in a separate production pack (`IMAGE-PROMPTS.md`) and a Codex handoff | Images built to teach, not decorate |

---

## 1. Purpose and voice

**Purpose.** Teach ANCA-associated vasculitis (AAV) through one causal chain, repeated in both tabs:

> primed neutrophil → ANCA binds → the neutrophil fires inside a small vessel → necrosis and a crescent in the glomerulus → kidney function falls within days to weeks → induction stops the attack → maintenance keeps it away → the long game is infection, heart and kidney protection.

**Voice (POD).**
- Talk to the reader ("you," "your patient," "your unit's protocol").
- One idea per sentence. Plain word first, technical term after, glossed once.
- Open the mechanism with a plain picture, then say where it stops being true ("The picture has a limit.").
- One bolded take-home rule per major section (`.key-rule`).
- Evidence sentences name the design and size, and say what the study does not show.
- KDIGO statements keep KDIGO's grade; practice points are called ungraded.
- Relative effects come with absolute numbers when the source gives them.
- Warm and steady, never alarmist.

**Medical teaching standard applied.** Intuition → physiology → evidence → application in every clinician section; certainty verbs match the evidence rung; surrogates labeled (ANCA titer, eGFR at 12 months); disagreement shown (KDIGO vs BMJ Rapid Recommendation on plasma exchange framing; KDIGO vs *NEJM* dating of the retraction).

---

## 2. Page architecture

| Part | Specification |
|---|---|
| Shell | Built by `tools/anca/build_guide.py` from the current dual-mode shell (anti-gbm-disease.html head, header, tabs, tail scripts), with guide-specific CSS in the second `<style>` block (prefix `av-`) |
| Hero, patient | Tag "Small-Vessel Vasculitis"; H1; subtitle; circular vignette (`figure.hero-figure.mode-patient`) once the image exists |
| Hero, clinician | Evidence Scorecard (left), Summary abstract (≤130 words) under the subtitle, `<template class="clinical-abstract">` (350–600 words) |
| Shared at top | Red "Go to the emergency department today" box (both modes) |
| Patient sections | 12 (Section 3) |
| Clinician sections | 11 (Section 4) |
| Calculators | `calc-anca-renal-risk` (primary), **`calc-five-factor-score` (new)**, `calc-plasma-volume`, `calc-corticosteroid-conversion`, `calc-nephritic-toolkit`, `calc-aki-staging`, `calc-egfr-ckd-epi` |
| Tail | Atlas links (auto) → Glossary accordion → References accordion (APA 7) → dr-card-wrap → related guides → footer |
| Figures | Rendered only when the file exists in `images/` (build script check), so the page never shows a broken image |
| Audits | `audit_apa_references.py`, `audit_acronym_expansion.py`, `audit_evidence_snapshot.py`, `audit_hero_abstract.py` must pass |

---

## 3. Patients & Families tab (EN/TL/CEB/KAP)

Each section: 2–5 short paragraphs, one picture where planned, one action box. TL/CEB/KAP written in full; ANCA, rituximab, plasma exchange, dialysis, biopsy stay in English with a short gloss (code-switching allowed by house rules). No doses on the patient tab.

| id | Title | Content brief | Figure |
|---|---|---|---|
| `p-what` | What ANCA vasculitis is | Plain picture: neutrophils are the body's security guards; ANCA are wrong-way signals that make the guards attack the walls of the smallest vessels. The picture's limit: the guards are switched on first by infection or inflammation. Three named forms (GPA, MPA, EGPA) and kidney-only disease. Not contagious, not caused by food. | F1 body map |
| `p-kidney` | Why the kidneys are hit so hard | The filter is a knot of tiny vessels; inflammation can scar it within days to weeks; scarred filters do not grow back. Rule: the first weeks decide most of the kidney's future. | F3 filter and crescent |
| `p-signs` | Signs to notice | Kidney, lung, nose/sinus/ear, skin, nerve, general signs; red box for emergency signs. | — |
| `p-tests` | How doctors confirm it | Urine (blood and protein), blood (ANCA: MPO and PR3; anti-GBM; kidney function), chest imaging, kidney biopsy. Treatment may start before the biopsy result. | — |
| `p-treat` | Treatment, step 1: stopping the attack | Steroids plus rituximab or cyclophosphamide; steroid doses now lower than before; plasma exchange for some; dialysis can be temporary. | F4 two-phase timeline |
| `p-avacopan` | A medicine in the news: avacopan | Plain account of the retraction, the regulators, KDIGO's review; not registered in the Philippines; do not stop it on your own. | — |
| `p-maintain` | Treatment, step 2: keeping it away | Rituximab every few months (or azathioprine) for about 18 months to 4 years after remission; relapse happens in some; regular urine checks. | — |
| `p-safe` | Staying safe while on treatment | Infection is the biggest risk; cotrimoxazole prevention; hepatitis B check before rituximab; vaccines; fever is urgent; bones, sugar, blood pressure. | F10 safety card |
| `p-living` | Living with ANCA vasculitis | Recovery over months; dialysis temporary or long-term; transplant after 6 months of remission; pregnancy planning; work and exercise; the long game (heart, infection, kidney). | — |
| `p-mimic` | A look-alike: polyarteritis nodosa | Medium-sized arteries, no ANCA, can look like a kidney infection on a scan; angiography finds small balloon-like bulges. | — |
| `p-questions` | Questions to ask your doctor | Printable tick list (reuse the anti-GBM question-builder script). | — |
| `p-faq` | Q&A | Inherited? Contagious? Caused by a medicine? Medicine for life? Can I get pregnant? Can I work and exercise? | — |

---

## 4. Clinicians tab (English)

### 4.1 Hero Summary (final text; ≤130 words)

> **Diagnosis.** ANCA-associated vasculitis (AAV) is the commonest cause of pauci-immune rapidly progressive glomerulonephritis. Send myeloperoxidase (MPO) and proteinase 3 (PR3) ANCA with anti-glomerular basement membrane antibodies the same day; a positive ANCA in a compatible, deteriorating patient should not wait for biopsy (KDIGO Practice Point 9.1.1).
> **Treatment.** Glucocorticoids with rituximab or cyclophosphamide (KDIGO 1B), on a reduced-dose taper. Plasma exchange lowers one-year kidney failure mainly at high baseline risk and adds serious infections. Avacopan's pivotal trial was retracted in 2026; KDIGO is re-reviewing.
> **Practice.** Rituximab maintenance (KDIGO 1C) for 18 months to 4 years, *Pneumocystis* prophylaxis, and the ANCA Renal Risk Score for kidney prognosis.

### 4.2 Evidence Scorecard

| `.v` | `.l` |
|---|---|
| `64%` | RAVE: remission with rituximab (53% with cyclophosphamide); noninferior, better in relapsing disease |
| `−16%` | One-year ESKD with plasma exchange in the highest-risk group; +13.5% serious infections (BMJ 2022) |
| `5%` | MAINRITSAN: major relapse at 28 months on rituximab, vs 29% on azathioprine |
| `0–11` | ANCA Renal Risk Score: 3-year ESKD 0%, 26%, 68% by risk group (Brix 2018) |

`.ov-src`: `KDIGO 2024 · avacopan under KDIGO re-review (2026)` · `.ov-foot` → `#md-evidence`

### 4.3 Section specifications

**`md-overview` · The job, and a case.** Case "Day one": Mrs. Teresita Manalo, 63, from Pampanga, three weeks of fatigue, weight loss and tea-colored urine; creatinine 1.1 mg/dL six months ago, 3.6 mg/dL today; urine 3+ blood with red cell casts; chest radiograph with patchy infiltrates; oxygen saturation 94% on room air. Questions: what do you send today, do you wait for the biopsy, and is she a plasma exchange candidate? (Illustrative values in a fictional case, never targets.) The job in two sentences: most patients now survive the first year; the work is to stop the attack fast without poisoning the patient with treatment, then to protect kidney, heart and immunity for decades. Nomenclature table (Chapel Hill 2012): GPA, MPA, EGPA, renal-limited; PR3 vs MPO; classification criteria (ACR/EULAR 2022) are for research cohorts. Key rule: **Name the antibody as well as the syndrome: PR3 or MPO predicts relapse better than the clinical label.**

**`md-mechanism` · How a neutrophil turns on the vessel.** Plain picture (security guard with a faulty alarm), limit, then the chain: priming by infection/cytokines brings MPO/PR3 to the surface → ANCA cross-links → respiratory burst, degranulation, NETs → alternative complement pathway and C5a recruit more neutrophils → fibrinoid necrosis, Bowman's capsule rupture, crescents. Certainty labels: established human pathology; animal-model evidence for MPO-ANCA pathogenicity; complement amplification supported by human and animal data; C5a receptor blockade's clinical benefit now unproven after the retraction. Research frontier: Weiß 2026 imaging mass cytometry (hypothesis-generating, n=15). Key rule: **Mechanism explains why a drug might work; only outcome trials show that it does.** Figure F2.

**`md-diagnosis` · Diagnosis without delay.** Presentation; same-day serology; normal complement; KDIGO PP 9.1.1 quoted; urine microscopy; biopsy findings and Berden classes; ARRS with numbers (training and validation); improved score (Bate 2024); calculator card. Nezam 2022: histology-based model identified a subgroup who might benefit from plasma exchange (needs validation). Atlas plate c33 and biopsy cases. Philippine send-out note. Key rule: **Treat the patient in front of you; the biopsy refines the plan, it does not license the delay.** Figure F9.

**`md-small-medium` · Small-vessel or medium-vessel? The pyelonephritis that wasn't.** The PAN case summarized (Van Wynsberghe 2026), comparison table, imaging pitfall (Ozaki 2009), when to think PAN, FFS 1996 and 2009 numbers, ACR/VF 2021 PAN guideline, GLOBAL-PAN outcomes, hepatitis B screening line ⚑. Calculator card for FFS. Key rule: **"Pyelonephritis" without fever, with sterile cultures and severe hypertension, is a vascular problem until proven otherwise.** Figure F5.

**`md-induction` · Induction.** Rec 9.3.1.1 (1B) quoted; PP 9.3.1.2–9.3.1.6; Figure 7 factors; RAVE, RITUXVAS, CYCLOPS; PEXIVAS reduced-dose; LoVAS with exclusions; BMJ 2022 strong recommendation for reduced-dose glucocorticoids (5.9% to 12.8% fewer serious infections, no increase in ESKD, moderate certainty). Doses: none in prose beyond what trials and KDIGO state; dosing detail sits in KDIGO Figures 8, 9 and 14 (link the guideline). Key rule: **Choose the agent by the patient (kidney severity, fertility, frailty, relapse, access), then shorten the steroid exposure.** Figure F6.

**`md-plex` · Plasma exchange.** MEPEX, PEXIVAS, Walsh 2022 meta-analysis, Zeng 2022 BMJ absolute effects (benefit and harm by risk group; panel judged that most fully informed patients at low or low-moderate risk would decline and most at moderate-high or high risk would accept), PP 9.3.1.9 and 9.3.1.10. The two framings agree in direction and differ in emphasis. Relapse unaffected (Junek 2024). Calculator card plasma volume. Key rule: **Plasma exchange buys kidney survival at the price of infection; the trade is worth it only when the baseline risk of kidney failure is high.** Figure F7.

**`md-avacopan` · Where avacopan stands (dated box, "as of November 30, 2026").** PP 9.3.1.7 quoted; KDIGO page check; timeline table; disclosure; appraisal point on secondary analyses; Philippine status (not in the PH FDA registry the Drug Index reads); practice phrasing ⚑. Key rule: **A retracted trial is not weak evidence; it is no evidence. Glucocorticoid-sparing now rests on reduced-dose regimens.** Figure F8.

**`md-maintenance` · Maintenance, relapse and ANCA.** Rec 9.3.2.1 (1C); PPs 9.3.2.1–9.3.2.6; MAINRITSAN, MAINRITSAN3, RITAZAREM; PP 9.3.3.1; PP 9.2.3.1; PEXIVAS relapse rate and predictors. Surrogate label: ANCA titer is a marker, not an outcome. Key rule: **A rising ANCA is a reason to look harder, not a reason to treat by itself.**

**`md-safety` · Infection, toxicity and the long game.** PJP: KDIGO rationale text and Park 2018 (observational, NNT 52 vs NNH 131). HBV: label boxed warning. IgG baseline and every 6 months. Vaccines. Long-term outcomes (EUVAS 2023; Klapa 2026 TriNetX cardiovascular risk, observational). Key rule: **After the first month, infection, the heart and cancer kill more patients than vasculitis does.**

**`md-special` · Special situations.** Dialysis at presentation (PP 9.3.1.5); transplant (PP 9.4.2.1, recurrence 0.02–0.03 per patient-year); double-positive with anti-GBM (PP 9.3.1.10, link anti-GBM guide); drug-induced AAV (stop the drug; generally better prognosis); EGPA in one paragraph (REOVAS: rituximab not superior to conventional induction, 63.5% vs 60.4%); children (Figure 7, Academy module); pregnancy ⚑ (one line, refer); Philippine practice (send-out map, plasma exchange centers, rituximab access ⚑, Asian phenotype data from Omura 2025).

**`md-evidence` · Evidence table and what is still uncertain.** Table: question → best evidence → design and size → result (absolute) → certainty and what it does not show. Uncertainties: rituximab in creatinine >4 mg/dL; individual selection for plasma exchange; optimal maintenance duration; avacopan pending readjudication; no Philippine outcome data.

---

## 5. Calculators and tools

| Tool | Status | Where |
|---|---|---|
| ANCA Renal Risk Score (`calc-anca-renal-risk.html`) | Exists; add a "Read the guide" link back | `md-diagnosis` |
| **Five-Factor Score (`calc-five-factor-score.html`)** | **New.** Two tabs: 1996 FFS (proteinuria >1 g/day; creatinine >1.58 mg/dL [140 µmol/L]; cardiomyopathy; gastrointestinal involvement; central nervous system involvement; 5-year mortality 11.9% / 25.9% / 45.95% for 0 / 1 / ≥2) and 2009 revised FFS (age >65; cardiac symptoms; gastrointestinal involvement; stabilized peak creatinine ≥150 µmol/L [≈1.7 mg/dL]; absence of ear-nose-throat signs in GPA/EGPA, +1 each; 5-year mortality 9% / 21% / 40%). Units toggle (µmol/L ↔ mg/dL). States clearly: prognostic only, derived in French cohorts, not a treatment rule. | `md-small-medium`, `md-safety` |
| Plasma volume (`calc-plasma-volume.html`) | Exists | `md-plex` |
| Corticosteroid conversion | Exists | `md-induction` |
| Nephritic toolkit, AKI staging, CKD-EPI eGFR | Exist | `md-diagnosis` |
| Roadmap (not this release) | Plasma exchange benefit–harm explorer built on the BMJ 2022 risk groups, once the guideline's group definitions are verified from the full text (not reachable during this build) | — |

---

## 6. Explainer video (scoped for the cartoon pipeline)

**"ANCA vasculitis in two minutes"** (female guide, Lessac voice), for the patient tab and `/watch/anca-vasculitis`:
1. The security guard picture (neutrophil, ANCA as the faulty alarm), and its limit.
2. Why the kidney filter is vulnerable; a crescent forming.
3. The warning signs, and the red emergency signs.
4. Two phases of treatment, with the infection-safety habits.
5. Avacopan in one sentence; "do not stop medicines on your own."
6. Where to read more (this guide, the calculator for clinicians).
Sources would live in `tools/academy/explainers/anca-vasculitis/`. Produce in a separate pass after Dr. Rivero signs off the guide text.

---

## 7. Image plan (summary; full prompts in `IMAGE-PROMPTS.md`)

| ID | File | Where | Purpose | Skill |
|---|---|---|---|---|
| F0 | `anca-vasculitis-vignette-hero.png` 2048² | Patient hero | One idea: a family meeting a nephrologist about urine results; calm urgency | hero-vignette v3 |
| F1 | `anca-vasculitis-01-body-map.png` 1792×1024 | `p-what` | Organs that small-vessel vasculitis can hit, kidney first | infographic |
| F2 | `anca-vasculitis-02-neutrophil-mechanism.png` 1792×1024 | `md-mechanism` | Organ → glomerulus inset → priming, ANCA, NETs, C5a → crescent; injury → therapy → benefit row | biomedical mechanism |
| F3 | `anca-vasculitis-03-filter-crescent.png` 1792×1024 | `p-kidney` | Healthy filter vs inflamed filter with crescent, plain labels | simple figure |
| F4 | `anca-vasculitis-04-two-phases.png` 1792×1024 | `p-treat` | Timeline: induction weeks → maintenance years → monitoring | simple figure |
| F5 | `anca-vasculitis-05-small-vs-medium.png` 1792×1024 | `md-small-medium` | AAV glomerular capillary vs PAN interlobar microaneurysms and wedge infarcts; CT look-alike | simple figure + Constitution layers A/D |
| F6 | `anca-vasculitis-06-induction-algorithm.png` 1024×1536 | `md-induction` | Journal-style algorithm with KDIGO numbers | algorithm (Mode B) |
| F7 | `anca-vasculitis-07-plex-benefit-harm.png` 1792×1024 | `md-plex` | Icon arrays per 1,000: ESKD avoided vs serious infections added, four risk groups | simple figure |
| F8 | `anca-vasculitis-08-avacopan-timeline.png` 1792×1024 | `md-avacopan` | Dated timeline 2021 → 2026 → KDIGO review | simple figure |
| F9 | `anca-vasculitis-09-renal-risk-score.png` 1792×1024 | `md-diagnosis` | How to read N, T and G on the biopsy report and eGFR, with point values and risk bands | simple figure |
| F10 | `anca-vasculitis-10-safety-habits.png` 1536×1152 | `p-safe` | Six safety habits on treatment | infographic |
| OG1 | `anca-vasculitis-og.png` 1200×630 | Share card | Guide title + kidney filter motif | infographic (OG) |
| OG2 | `calc-five-factor-score-og.png` 1200×630 | New calculator | Calculator share card | infographic (OG) |
| T1 | `anca-vasculitis-tile.png` 1024×1024 | Guides index / Latest strip / related cards | Wordless square tile | hero-vignette (tile variant) |

All figures: light background, approved sans-serif font named in the prompt, `© renalcarematters.com` bottom right (except the wordless hero and tile), plain-language `fig-desc` and `fig-abbrevs` in the page.

---

## 8. Glossary

**Abbreviations:** AAV, ACR, AKI, ANCA, anti-GBM, ARRS, BMJ, BSR, C5a, CHCC, CKD, CNS, CT, CYC, DAH, DCRI, eGFR, EGPA, EMA, ENT, ESKD, EULAR, EUVAS, FDA, FFS, GBM, GI, GN, GPA, HBV, HR, IgG, IFTA, KDIGO, KDOQI, MPA, MPO, NEJM, NETs, NNH, NNT, PAN, PJP, PLEX, PP, PR3, RCT, RPGN, RR, TMP-SMX.
**Terms:** vasculitis, neutrophil, pauci-immune, crescent, fibrinoid necrosis, glomerulus, induction, maintenance, remission, relapse, plasma exchange, microaneurysm, interlobar artery, mononeuritis multiplex, retraction, readjudication, practice point, surrogate outcome.

---

## 9. Accuracy rules

1. KDIGO wording quoted with number and grade; practice points called ungraded.
2. No dose that no trial or guideline states; the guide points to KDIGO Figures 8, 9 and 14 for regimens.
3. Observational findings worded "associated with"; mechanism labeled as mechanism.
4. Avacopan box dated and re-checked against kdigo.org, the Federal Register docket and the EMA page at every review.
5. The PAN case summarized in our own words; its images not reproduced.
6. Patient tab: no doses, no targets; "talk to your nephrologist" whenever a decision is individual.
7. American English.

---

## 10. Acceptance checklist

- [ ] All four audits pass
- [ ] Light, Dim, Dark and E-paper legible; WCAG AA contrast
- [ ] Patient tab complete in EN/TL/CEB/KAP
- [ ] Calculator reverse link; related_guides.json both ways; guides index tile in `neph-glomerular`; Latest strip
- [ ] `calc-five-factor-score.html` built, listed on calculators.html, Calculo build run
- [ ] Images placed (build script re-run), OG cards ≤300 KB
- [ ] ⚑ items resolved; Dr. Rivero sign-off

---

## 11. Open items for Dr. Rivero

1. Avacopan practice phrasing (`md-avacopan`).
2. Philippine specifics: rituximab access and cost, PhilHealth/HMO coverage, plasma exchange centers.
3. Hepatitis B-associated PAN: keep as one line with a referral note, or expand.
4. Pregnancy: one line with referral (current), or a short subsection.
5. KDIGO Figure 7 column placement (confirm against the figure image).
6. Whether to add the UKIVAS May 2026 avacopan statement and the KDOQI US commentary as further reading.

---

## 12. References (APA 7; PubMed-verified unless noted)

- **[R1]** Kidney Disease: Improving Global Outcomes (KDIGO) ANCA Vasculitis Work Group. (2024). KDIGO 2024 clinical practice guideline for the management of antineutrophil cytoplasmic antibody (ANCA)-associated vasculitis. *Kidney International*, *105*(3S), S71–S116. https://doi.org/10.1016/j.kint.2023.10.008
- **[R2]** Kidney Disease: Improving Global Outcomes (KDIGO) ANCA Vasculitis Work Group. (2024). *Corrigendum: KDIGO 2024 clinical practice guideline for the management of ANCA-associated vasculitis (amendments to Figures 6–8 and 13 and Practice Points 9.3.1.9 and 9.3.3.1)*. https://doi.org/10.1016/j.kint.2024.04.003 (publisher record; not indexed in PubMed)
- **[R3]** Walsh, M., Merkel, P. A., Peh, C. A., Szpirt, W. M., Puéchal, X., Fujimoto, S., Hawley, C. M., Khalidi, N., Floßmann, O., Wald, R., Girard, L. P., Levin, A., Gregorini, G., Harper, L., Clark, W. F., Pagnoux, C., Specks, U., Smyth, L., Tesar, V., ... Jayne, D. R. W. (2020). Plasma exchange and glucocorticoids in severe ANCA-associated vasculitis. *New England Journal of Medicine*, *382*(7), 622–631. https://doi.org/10.1056/NEJMoa1803537
- **[R4]** Walsh, M., Collister, D., Zeng, L., Merkel, P. A., Pusey, C. D., Guyatt, G., Au Peh, C., Szpirt, W., Ito-Hara, T., Jayne, D. R. W., & Plasma Exchange and Glucocorticoid Dosing for Patients with ANCA-Associated Vasculitis BMJ Rapid Recommendations Group. (2022). The effects of plasma exchange in patients with ANCA-associated vasculitis: An updated systematic review and meta-analysis. *BMJ*, *376*, e064604. https://doi.org/10.1136/bmj-2021-064604
- **[R5]** Stone, J. H., Merkel, P. A., Spiera, R., Seo, P., Langford, C. A., Hoffman, G. S., Kallenberg, C. G., St Clair, E. W., Turkiewicz, A., Tchao, N. K., Webber, L., Ding, L., Sejismundo, L. P., Mieras, K., Weitzenkamp, D., Ikle, D., Seyfert-Margolis, V., Mueller, M., Brunetta, P., ... RAVE-ITN Research Group. (2010). Rituximab versus cyclophosphamide for ANCA-associated vasculitis. *New England Journal of Medicine*, *363*(3), 221–232. https://doi.org/10.1056/NEJMoa0909905
- **[R6]** Jones, R. B., Tervaert, J. W., Hauser, T., Luqmani, R., Morgan, M. D., Peh, C. A., Savage, C. O., Segelmark, M., Tesar, V., van Paassen, P., Walsh, D., Walsh, M., Westman, K., Jayne, D. R., & European Vasculitis Study Group. (2010). Rituximab versus cyclophosphamide in ANCA-associated renal vasculitis. *New England Journal of Medicine*, *363*(3), 211–220. https://doi.org/10.1056/NEJMoa0909169
- **[R7]** de Groot, K., Harper, L., Jayne, D. R., Flores Suarez, L. F., Gregorini, G., Gross, W. L., Luqmani, R., Pusey, C. D., Rasmussen, N., Sinico, R. A., Tesar, V., Vanhille, P., Westman, K., Savage, C. O., & EUVAS (European Vasculitis Study Group). (2009). Pulse versus daily oral cyclophosphamide for induction of remission in antineutrophil cytoplasmic antibody-associated vasculitis: A randomized trial. *Annals of Internal Medicine*, *150*(10), 670–680. https://doi.org/10.7326/0003-4819-150-10-200905190-00004
- **[R8]** Jayne, D. R. W., Merkel, P. A., Schall, T. J., Bekker, P., & ADVOCATE Study Group. (2021). Avacopan for the treatment of ANCA-associated vasculitis [Retracted]. *New England Journal of Medicine*, *384*(7), 599–609. https://doi.org/10.1056/NEJMoa2023386
- **[R9]** Furuta, S., Nakagomi, D., Kobayashi, Y., Hiraguri, M., Sugiyama, T., Amano, K., Umibe, T., Kono, H., Kurasawa, K., Kita, Y., Matsumura, R., Kaneko, Y., Ninagawa, K., Hiromura, K., Kagami, S. I., Inaba, Y., Hanaoka, H., Ikeda, K., Nakajima, H., & LoVAS Collaborators. (2021). Effect of reduced-dose vs high-dose glucocorticoids added to rituximab on remission induction in ANCA-associated vasculitis: A randomized clinical trial. *JAMA*, *325*(21), 2178–2187. https://doi.org/10.1001/jama.2021.6615
- **[R10]** Jayne, D. R., Gaskin, G., Rasmussen, N., Abramowicz, D., Ferrario, F., Guillevin, L., Mirapeix, E., Savage, C. O., Sinico, R. A., Stegeman, C. A., Westman, K. W., van der Woude, F. J., de Lind van Wijngaarden, R. A., Pusey, C. D., & European Vasculitis Study Group. (2007). Randomized trial of plasma exchange or high-dosage methylprednisolone as adjunctive therapy for severe renal vasculitis. *Journal of the American Society of Nephrology*, *18*(7), 2180–2188. https://doi.org/10.1681/ASN.2007010090
- **[R11]** Rovin, B. H., Jayne, D. R. W., Sanders, J. F., Tesar, V., & Floege, J. (2026). Kidney Disease: Improving Global Outcomes (KDIGO) response to the retraction of the ADVOCATE trial publication on avacopan for the treatment of ANCA-associated vasculitis. *Kidney International*, *110*(6), 1335–1336. https://doi.org/10.1016/j.kint.2026.08.012
- **[R12]** Rubin, E. J. (2026). Retraction: Jayne DRW et al. Avacopan for the treatment of ANCA-associated vasculitis. N Engl J Med 2021;384:599-609. *New England Journal of Medicine*. Advance online publication. https://doi.org/10.1056/NEJMe2608684
- **[R13]** U.S. Food and Drug Administration, Center for Drug Evaluation and Research. (2026). *ChemoCentryx, Inc.; Proposal to withdraw approval of new drug application for TAVNEOS (avacopan) capsules, 10 mg; opportunity for a hearing* (Docket No. FDA-2026-N-1321). Federal Register. https://www.federalregister.gov/d/2026-08455 (as cited by Rovin et al., 2026; see also the FDA statement of April 27, 2026: https://www.fda.gov/drugs/drug-alerts-and-statements/cder-proposes-withdraw-approval-tavneos)
- **[R14]** European Medicines Agency. (2026). *Tavneos: Article 20 procedure (referral)*. https://www.ema.europa.eu/en/medicines/human/referrals/tavneos (as cited by Rovin et al., 2026; verify the page before publishing)
- **[R15]** Guillevin, L., Pagnoux, C., Karras, A., Khouatra, C., Aumaître, O., Cohen, P., Maurier, F., Decaux, O., Ninet, J., Gobert, P., Quémeneur, T., Blanchard-Delaunay, C., Godmer, P., Puéchal, X., Carron, P. L., Hatron, P. Y., Limal, N., Hamidou, M., Ducret, M., ... French Vasculitis Study Group. (2014). Rituximab versus azathioprine for maintenance in ANCA-associated vasculitis. *New England Journal of Medicine*, *371*(19), 1771–1780. https://doi.org/10.1056/NEJMoa1404231
- **[R16]** Charles, P., Perrodeau, É., Samson, M., Bonnotte, B., Néel, A., Agard, C., Huart, A., Karras, A., Lifermann, F., Godmer, P., Cohen, P., Hanrotel-Saliou, C., Martin-Silva, N., Pugnet, G., Maurier, F., Sibilia, J., Carron, P. L., Gobert, P., Meaux-Ruault, N., ... French Vasculitis Study Group. (2020). Long-term rituximab use to maintain remission of antineutrophil cytoplasmic antibody-associated vasculitis: A randomized trial. *Annals of Internal Medicine*, *173*(3), 179–187. https://doi.org/10.7326/M19-3827
- **[R17]** Smith, R. M., Jones, R. B., Specks, U., Bond, S., Nodale, M., Al-Jayyousi, R., Andrews, J., Bruchfeld, A., Camilleri, B., Carette, S., Cheung, C. K., Derebail, V., Doulton, T., Ferraro, A., Forbess, L., Fujimoto, S., Furuta, S., Gewurz-Singer, O., Harper, L., ... RITAZAREM co-investigators. (2023). Rituximab versus azathioprine for maintenance of remission for patients with ANCA-associated vasculitis and relapsing disease: An international randomised controlled trial. *Annals of the Rheumatic Diseases*, *82*(7), 937–944. https://doi.org/10.1136/ard-2022-223559
- **[R18]** Park, J. W., Curtis, J. R., Moon, J., Song, Y. W., Kim, S., & Lee, E. B. (2018). Prophylactic effect of trimethoprim-sulfamethoxazole for pneumocystis pneumonia in patients with rheumatic diseases exposed to prolonged high-dose glucocorticoids. *Annals of the Rheumatic Diseases*, *77*(5), 644–649. https://doi.org/10.1136/annrheumdis-2017-211796
- **[R19]** Jennette, J. C., Falk, R. J., Bacon, P. A., Basu, N., Cid, M. C., Ferrario, F., Flores-Suarez, L. F., Gross, W. L., Guillevin, L., Hagen, E. C., Hoffman, G. S., Jayne, D. R., Kallenberg, C. G., Lamprecht, P., Langford, C. A., Luqmani, R. A., Mahr, A. D., Matteson, E. L., Merkel, P. A., ... Watts, R. A. (2013). 2012 revised International Chapel Hill Consensus Conference nomenclature of vasculitides. *Arthritis and Rheumatism*, *65*(1), 1–11. https://doi.org/10.1002/art.37715
- **[R20]** Robson, J. C., Grayson, P. C., Ponte, C., Suppiah, R., Craven, A., Judge, A., Khalid, S., Hutchings, A., Watts, R. A., Merkel, P. A., Luqmani, R. A., & DCVAS Investigators. (2022). 2022 American College of Rheumatology/European Alliance of Associations for Rheumatology classification criteria for granulomatosis with polyangiitis. *Annals of the Rheumatic Diseases*, *81*(3), 315–320. https://doi.org/10.1136/annrheumdis-2021-221795
- **[R21]** Suppiah, R., Robson, J. C., Grayson, P. C., Ponte, C., Craven, A., Khalid, S., Judge, A., Hutchings, A., Merkel, P. A., Luqmani, R. A., Watts, R. A., & DCVAS Investigators. (2022). 2022 American College of Rheumatology/European Alliance of Associations for Rheumatology classification criteria for microscopic polyangiitis. *Annals of the Rheumatic Diseases*, *81*(3), 321–326. https://doi.org/10.1136/annrheumdis-2021-221796
- **[R22]** Hellmich, B., Sanchez-Alamo, B., Schirmer, J. H., Berti, A., Blockmans, D., Cid, M. C., Holle, J. U., Hollinger, N., Karadag, O., Kronbichler, A., Little, M. A., Luqmani, R. A., Mahr, A., Merkel, P. A., Mohammad, A. J., Monti, S., Mukhtyar, C. B., Musial, J., Price-Kuehne, F., ... Jayne, D. (2024). EULAR recommendations for the management of ANCA-associated vasculitis: 2022 update. *Annals of the Rheumatic Diseases*, *83*(1), 30–47. https://doi.org/10.1136/ard-2022-223764
- **[R23]** Berden, A. E., Ferrario, F., Hagen, E. C., Jayne, D. R., Jennette, J. C., Joh, K., Neumann, I., Noël, L. H., Pusey, C. D., Waldherr, R., Bruijn, J. A., & Bajema, I. M. (2010). Histopathologic classification of ANCA-associated glomerulonephritis. *Journal of the American Society of Nephrology*, *21*(10), 1628–1636. https://doi.org/10.1681/ASN.2010050477
- **[R24]** Brix, S. R., Noriega, M., Tennstedt, P., Vettorazzi, E., Busch, M., Nitschke, M., Jabs, W. J., Özcan, F., Wendt, R., Hausberg, M., Sellin, L., Panzer, U., Huber, T. B., Waldherr, R., Hopfer, H., Stahl, R. A. K., & Wiech, T. (2018). Development and validation of a renal risk score in ANCA-associated glomerulonephritis. *Kidney International*, *94*(6), 1177–1188. https://doi.org/10.1016/j.kint.2018.07.020
- **[R25]** Bate, S., McGovern, D., Costigliolo, F., Tan, P. G., Kratky, V., Scott, J., Chapman, G. B., Brown, N., Floyd, L., Brilland, B., Martín-Nares, E., Aydın, M. F., Ilyas, D., Butt, A., Nic An Riogh, E., Kollar, M., Lees, J. S., Yildiz, A., Hinojosa-Azaola, A., ... Brix, S. R. (2024). The improved kidney risk score in ANCA-associated vasculitis for clinical practice and trials. *Journal of the American Society of Nephrology*, *35*(3), 335–346. https://doi.org/10.1681/ASN.0000000000000274
- **[R26]** Van Wynsberghe, M., de Nattes, T., Rives, C., Gomez, H., Curado, A., Le Roy, F., & Guerrot, D. (2026). The Case | A 41-year-old man with presumed pyelonephritis and AKI. *Kidney International*, *110*(6), 1615–1616. https://doi.org/10.1016/j.kint.2026.05.037
- **[R27]** Karadag, O., Bolek, E. C., Ayan, G., Mohammad, A. J., Grayson, P. C., Pagnoux, C., Martín-Nares, E., Monti, S., Abe, Y., Alberici, F., Alibaz-Oner, F., Cuthbertson, D., Dagna, L., Direskeneli, H., Khalidi, N. A., Koening, C., Langford, C. A., McAlear, C. A., Monach, P. A., ... GLOBAL-PAN Collaborators. (2024). Clinical characteristics and outcomes of polyarteritis nodosa: An international study. *Arthritis & Rheumatology*, *76*(7), 1120–1129. https://doi.org/10.1002/art.42817
- **[R28]** Ozaki, K., Miyayama, S., Ushiogi, Y., & Matsui, O. (2009). Renal involvement of polyarteritis nodosa: CT and MR findings. *Abdominal Imaging*, *34*(2), 265–270. https://doi.org/10.1007/s00261-008-9377-7
- **[R29]** Terrier, B., Darbon, R., Durel, C. A., Hachulla, E., Karras, A., Maillard, H., Papo, T., Puechal, X., Pugnet, G., Quemeneur, T., Samson, M., Taille, C., & Guillevin, L. (2020). French recommendations for the management of systemic necrotizing vasculitides (polyarteritis nodosa and ANCA-associated vasculitides). *Orphanet Journal of Rare Diseases*, *15*(Suppl 2), 351. https://doi.org/10.1186/s13023-020-01621-3
- **[R30]** Chung, S. A., Gorelik, M., Langford, C. A., Maz, M., Abril, A., Guyatt, G., Archer, A. M., Conn, D. L., Full, K. A., Grayson, P. C., Ibarra, M. F., Imundo, L. F., Kim, S., Merkel, P. A., Rhee, R. L., Seo, P., Stone, J. H., Sule, S., Sundel, R. P., ... Mustafa, R. A. (2021). 2021 American College of Rheumatology/Vasculitis Foundation guideline for the management of polyarteritis nodosa. *Arthritis & Rheumatology*, *73*(8), 1384–1393. https://doi.org/10.1002/art.41776
- **[R31]** Guillevin, L., Lhote, F., Gayraud, M., Cohen, P., Jarrousse, B., Lortholary, O., Thibult, N., & Casassus, P. (1996). Prognostic factors in polyarteritis nodosa and Churg-Strauss syndrome: A prospective study in 342 patients. *Medicine*, *75*(1), 17–28. https://doi.org/10.1097/00005792-199601000-00003
- **[R32]** Guillevin, L., Pagnoux, C., Seror, R., Mahr, A., Mouthon, L., Toumelin, P. L., & French Vasculitis Study Group (FVSG). (2011). The Five-Factor Score revisited: Assessment of prognoses of systemic necrotizing vasculitides based on the French Vasculitis Study Group (FVSG) cohort. *Medicine*, *90*(1), 19–27. https://doi.org/10.1097/MD.0b013e318205a4c6
- **[R33]** Weiß, M., Baker, M. L., Budiman, T., Lerner, G., Shelar, A., Moledina, D. G., Kakade, V. R., & Cantley, L. G. (2026). Resident immune cell neighborhoods associate with protein kinase pRIPK3 and fatty acid ligase FACL4 expression during cell injury in ANCA associated vasculitis and lupus nephritis. *Kidney International*, *110*, 1582–1587. https://doi.org/10.1016/j.kint.2026.07.031 (author list and pages from the article PDF; confirm issue number in PubMed)
- **[R34]** U.S. Food and Drug Administration. (2026). *RIABNI (rituximab-arrx) injection: Prescribing information* (Version 13, effective October 1, 2026) [Drug label]. DailyMed. https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=da1c4de7-0e5b-4f72-97ec-7a8d368f085f
- **[R35]** Kronbichler, A., Bajema, I. M., Bruchfeld, A., Mastroianni Kirsztajn, G., & Stone, J. H. (2024). Diagnosis and management of ANCA-associated vasculitis. *Lancet*, *403*(10427), 683–698. https://doi.org/10.1016/S0140-6736(23)01736-1
- **[R36]** Zeng, L., Walsh, M., Guyatt, G. H., Siemieniuk, R. A. C., Collister, D., Booth, M., Brown, P., Farrar, L., Farrar, M., Firth, T., Fussner, L. A., Kilian, K., Little, M. A., Mavrakanas, T. A., Mustafa, R. A., Piram, M., Stamp, L. K., Xiao, Y., Lytvyn, L., ... Mahr, A. (2022). Plasma exchange and glucocorticoid dosing for patients with ANCA-associated vasculitis: A clinical practice guideline. *BMJ*, *376*, e064597. https://doi.org/10.1136/bmj-2021-064597
- **[R37]** Junek, M. L., Merkel, P. A., Vilayur, E., Wald, R., Khalidi, N., Jayne, D., Walsh, M., & PEXIVAS Investigators. (2024). Risk of relapse of antineutrophil cytoplasmic antibody-associated vasculitis in a randomized controlled trial of plasma exchange and glucocorticoids. *Arthritis & Rheumatology*, *76*(9), 1431–1438. https://doi.org/10.1002/art.42843
- **[R38]** Omura, S., Kida, T., Kronbichler, A., Geetha, D., Noma, H., Seno, T., Ito-Ihara, T., Yajima, N., Kawaguchi, T., Tamura, N., & Kawahito, Y. (2025). Differences in phenotypes, treatments, and outcomes of ANCA-associated vasculitis across Europe, Japan and the USA in 2020. *Rheumatology*, *64*(6), 3691–3700. https://doi.org/10.1093/rheumatology/keae661
- **[R39]** Nezam, D., Porcher, R., Grolleau, F., Morel, P., Titeca-Beauport, D., Faguer, S., Karras, A., Solignac, J., Jourde-Chiche, N., Maurier, F., Sakhi, H., El Karoui, K., Mesbah, R., Carron, P. L., Audard, V., Ducloux, D., Paule, R., Augusto, J. F., Aniort, J., ... on behalf of the French Vasculitis Study Group. (2022). Kidney histopathology can predict kidney function in ANCA-associated vasculitides with acute kidney injury treated with plasma exchanges. *Journal of the American Society of Nephrology*, *33*(3), 628–637. https://doi.org/10.1681/ASN.2021060771
- **[R40]** Sánchez Álamo, B., Moi, L., Bajema, I., Faurschou, M., Flossmann, O., Hauser, T., Hruskova, Z., Jayne, D., Luqmani, R., Mahr, A., Åkesson, A., Westman, K., & EUVAS. (2023). Long-term outcomes and prognostic factors for survival of patients with ANCA-associated vasculitis. *Nephrology Dialysis Transplantation*, *38*(7), 1655–1665. https://doi.org/10.1093/ndt/gfac320
- **[R41]** Cohen Tervaert, J. W. (2026). Drug- and vaccine induced ANCA-associated vasculitis: An overview. *Autoimmunity Reviews*, *25*(1), 103924. https://doi.org/10.1016/j.autrev.2025.103924
- **[R42]** Terrier, B., Pugnet, G., de Moreuil, C., Bonnotte, B., Benhamou, Y., Chauveau, D., Besse, M. C., Duffau, P., Limal, N., Néel, A., Urbanski, G., Jourde-Chiche, N., Martin-Silva, N., Campagne, J., Mekinian, A., Schleinitz, N., Ackermann, F., Fauchais, A. L., Froissart, A., ... French Vasculitis Study Group. (2025). Rituximab versus conventional therapy for remission induction in eosinophilic granulomatosis with polyangiitis: A randomized controlled trial. *Annals of Internal Medicine*, *178*(9), 1249–1257. https://doi.org/10.7326/ANNALS-24-03947
- **[R43]** Arnold, S., Kitching, A. R., Witko-Sarsat, V., Wiech, T., Specks, U., Klapa, S., Comdühr, S., Stähle, A., Müller, A., & Lamprecht, P. (2024). Myeloperoxidase-specific antineutrophil cytoplasmic antibody-associated vasculitis. *The Lancet Rheumatology*, *6*(5), e300–e313. https://doi.org/10.1016/S2665-9913(24)00025-0
- **[R44]** Biddle, K., Jade, J., Wilson-Morkeh, H., Adikari, M., Yaghchi, C. A., Anastasa, Z., Basu, N., Brogan, P., Chanouzas, D., Dass, S., D'Cruz, D., Del Pero, M. M., Dhillon, E., Ducker, G., Griffin, S., Hollick, R. J., Jackson, D., King, C., Marlais, M., ... British Society for Rheumatology Guideline Steering Group. (2025). The 2025 British Society for Rheumatology management recommendations for ANCA-associated vasculitis. *Rheumatology*, *64*(8), 4470–4494. https://doi.org/10.1093/rheumatology/keaf240
- **[R45]** Casal Moura, M., Merkel, P. A., Jayne, D., Cid, M. C., Basu, N., Hellmich, B., Terrier, B., Rutgers, A., Gordon, J., Verhoeven, P., Kullman, J., Langford, C. A., Bajema, I. M., Geetha, D., Fervenza, F. C., Kitching, A. R., Stone, J. H., Specks, U., & Kronbichler, A. (2025). Challenges in the diagnosis, classification and prognosis of ANCA-associated vasculitis. *Nature Reviews Rheumatology*, *21*(12), 719–736. https://doi.org/10.1038/s41584-025-01306-w
- **[R46]** Geetha, D., Dua, A., Yue, H., Springer, J., Salvarani, C., Jayne, D., Merkel, P., & ADVOCATE Study Group. (2024). Efficacy and safety of avacopan in patients with ANCA-associated vasculitis receiving rituximab in a randomised trial. *Annals of the Rheumatic Diseases*, *83*(2), 223–232. https://doi.org/10.1136/ard-2023-224816
- **[R47]** Klapa, S., Bieber, K., Vorobyev, A., Ludwig, M., Vollert, G., Arnold, S., Olbrich, H., Nording, H., Müller, A., Kridin, K., Schirmer, J. H., von Allwörden, K., Staehle, A., Ludwig, R., & Lamprecht, P. (2026). ANCA-associated vasculitis is associated with an increased risk of cardiac and vascular morbidity: Results of a large-scale propensity-matched global retrospective cohort study. *Frontiers in Immunology*, *17*, 1794549. https://doi.org/10.3389/fimmu.2026.1794549
