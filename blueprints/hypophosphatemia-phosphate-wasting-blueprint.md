# When Phosphate Leaks — Build Blueprint (v3, dual-mode: Patients & Families + Clinicians)

## Claude Code editorial + implementation handoff

**Guide title:** When Phosphate Leaks: Hypophosphatemia and Renal Phosphate Wasting
**Reserved slug:** `guides/hypophosphatemia-phosphate-wasting.html` (verified free on disk, Nov 30 2026; replaces the earlier `-clinician` slug)
**Companion calculator (new):** `guides/calc-hypophosphatemia-workup.html` (verified free on disk)
**Existing tool it must share a core with:** `guides/calc-mineral-metabolism-workbench.html` (already computes FEPO₄, TRP and TmP/GFR — see §E)
**Platform:** renalcarematters.com (repo `williamriveromd.github.io`, static HTML, Cloudflare Pages)
**Audience:** Two tabs. **Patients & Families** — kidney transplant recipients, people who had an iron infusion, families of ICU patients, people on tenofovir, and anyone told their phosphate is low. **Clinicians** — internists, nephrologists and fellows, endocrinologists, intensivists, hospitalists, orthopedic and rheumatology colleagues who meet the bone presentation first
**Mode:** **Dual-mode** (adopted by Dr. Rivero, Nov 30 2026). Patients & Families tab in four languages (EN/TL/CEB/KAP); Clinicians tab English-only.
**Voice:** POD-module voice per `tools/nursing/VOICE.md` — written for a physician on the Clinicians tab and for a family at about a grade-6 reading level on the Patients & Families tab; intellectual standard per the `medical-teaching-standard` skill on both
**Evidence reviewed through:** November 30, 2026 (PubMed-verified; see §H)
**Anchor case:** Liu, Y.-J., et al. (2026). The Case | A young man with vertebral collapse and progressive weakness. *Kidney International*, *110*(6), 1617–1619. https://doi.org/10.1016/j.kint.2026.08.008
**Status:** Build specification + editorial handoff. Not a clinical practice guideline. **Do not deploy without Dr. Rivero's clinical sign-off.**

> **How this v2 differs from the starting brief.** No blueprint file came with the request, so v1 was the outline in the chat critique (anchor case → bedside approach → nephrology angles → a new TmP/GFR calculator). Four things change here:
> 1. **The TmP/GFR calculator already exists.** `calc-mineral-metabolism-workbench.html` computes FEPO₄, TRP and TmP/GFR by the Kenny–Glen algorithm with Barth adult ranges (draft v0.1.0, pending sign-off), and `novel-regulators-mineral-metabolism.html` already teaches the "Low phosphate: is the kidney wasting it?" puzzle plus a ferric carboxymaltose case. A second, independent TmP/GFR formula on the site would drift. §E replaces "build a TmP/GFR calculator" with "build a hypophosphatemia work-up tool that reuses one shared, tested core and adds what the workbench lacks" (pediatric handling, 24-hour urine, the FGF23 fork, severity grading).
> 2. **Scope widened from one rare tumor to the whole bedside problem.** Tumor-induced osteomalacia (TIO) stays the hook, but most hypophosphatemia a nephrologist sees comes from CRRT, refeeding, IV iron, kidney transplantation and proximal tubulopathy. The guide is organized around three questions any clinician can ask, so the rare diagnosis is found by the same route as the common ones.
> 3. **New 2025–2026 evidence is folded in:** the first multicenter RCT of phosphate-containing CRRT replacement fluid (Ren Fail, Nov 2026), a 2026 meta-analysis of phosphate and ICU outcomes, a 2026 narrative review of ICU electrolyte deficiencies, the 2025 updated XLH recommendations, the 2025 Ga-68-DOTATATE localization series, the 2025 AuSPEN refeeding consensus, pediatric TmP/GFR references from 2022 and 2024, and a 2026 review of the autosomal forms.
> 4. **The anchor case is appraised, not repeated.** The guide retells it in our own words (Elsevier, all rights reserved — no figures, no reproduced text) and uses its gaps as teaching points (§D.1).
> 5. **v3 (Nov 30 2026): a Patients & Families tab is added inside the same guide.** The slug drops `-clinician`, the build moves to the dual-mode scaffold, and §K now specifies the patient tab in full. The main reason is safety: a CKD or dialysis patient must not read "low phosphate is dangerous" and start adding phosphate on their own.

---

## A. Executive decision

### A.1 Thesis (repeat it on the page)

> **Low phosphate is a question about three doors: did phosphate move into cells, fail to come in through the gut, or leak out through the kidney? A paired fasting blood and urine sample answers the third door in one step, and that one step is what finds the tumor, the drug, or the gene.**

### A.2 One memorable clinical sequence

> **Confirm and grade → ask the three doors → measure the leak (TmP/GFR) → ask who is turning the dial (FGF23, PTH, or the tubule itself) → treat the cause, not just the number.**

### A.3 Why this guide, and why now

- The anchor case shows a 12-month delay and a planned spinal fixation in a patient whose answer was a hypophosphatemia found on routine preoperative labs. Expert reviews describe an initial misdiagnosis rate above 95% for TIO (Minisola et al., 2023).
- The work-up needs only a serum and urine phosphate and creatinine. In the Philippines that costs very little, while FGF23 and functional imaging are send-out or tertiary-only. A guide that teaches clinicians to get the most from the cheap test first is a real service here.
- Nephrology owns several of the common causes (CRRT, transplant, IV iron in CKD, tenofovir tubulopathy), and none of the site's current guides takes the clinician from a low result to a cause.

### A.4 Non-duplication map (read before writing)

| Topic | Lives in | This guide does |
|---|---|---|
| FGF23, αKlotho, PTH network; novel regulators; research spotlight | `novel-regulators-mineral-metabolism.html` | One-paragraph recap + link; no re-teaching of research biology |
| CKD-MBD, high phosphate, binders, KDIGO 2017 | `phosphorus-ckd.html`, `novel-regulators-…` | Mentions only "over-binding" as an intake-door cause |
| Calcium disorders, hypercalciuria, stones | `calcium-disorders-and-kidney-stones.html` | Links when HHRH or post-transplant hypercalcemia appears |
| Normal mineral physiology course | `normal-kidney-physiology-09-minerals-and-hormones.html` | Links from §D.2 |
| FCM vs FDI hypophosphatemia (one bedside puzzle + one case) | `novel-regulators-…` | Owns the full IV iron section; the other guide keeps its short alert and links here |
| CRRT prescription | `crrt-continuous-renal-replacement-therapy.html` | Owns phosphate during CRRT only; links back |
| Electrolyte repletion arithmetic | `calc-electrolyte-repletion.html` | Links; see the severity-band reconciliation in §E.5 |
| Urine indices in general | `unlocking-urine-electrolytes-clinician.html` | Owns phosphate indices; cross-link both ways |

### A.5 Title, tagline, category

- `<title>` / `og:title`: **When Phosphate Leaks: Hypophosphatemia and Renal Phosphate Wasting** (no author suffix — CLAUDE.md rule 15)
- Hero eyebrow tag: `Mineral metabolism · Patients & clinicians`
- Patient hero subtitle (four languages): "Phosphate powers every cell. When it runs low, the cause can be simple or hidden. Here is what it means and what to ask your doctor."
- Clinician hero subtitle (`.hero-sub` in the clinician hero, English): "A low phosphate is a clue. This guide shows you how to read it — from the ICU and the transplant clinic to the young adult with a collapsed vertebra."
- Index category: **`nephrology`** (teal), same section as `unlocking-urine-electrolytes-clinician.html`. Tile icon: **`bone`** (exists in the `ICONS` map).
- Related-guides array: `novel-regulators-mineral-metabolism`, `unlocking-urine-electrolytes-clinician`, `calcium-disorders-and-kidney-stones`, `crrt-continuous-renal-replacement-therapy`, `ckd-associated-osteoporosis`, `kidney-transplant`, `understanding-iron`, `phosphorus-ckd`. Add this guide to each of their arrays in `related_guides.json`.

---

## B. Repo architecture — how this guide is actually built

### B.1 Scaffold (dual-mode)
- **Clone the dual-mode scaffold of `anemia-management.html`** (canonical wiring for a vignette scoped to `mode-patient` plus a clinician Evidence-Scorecard hero). Other dual-mode references: `post-dialysis-fatigue.html`, `kain-pa-rin.html`. Clinician-section density reference: `unlocking-urine-electrolytes-clinician.html`. APA exemplar: `ai-in-nephrology-practice.html`. Clinical-abstract exemplar: `vitamin-b1-niacin-kidney-care.html`. Glossary exemplar: `dialysis-cramps-stasis-pigmentation.html`.
- `<body>` has **no** `single-mode` class. Audience tabs present. Per-guide localStorage keys `wgmr-hypophosphatemia-phosphate-wasting-mode` and `wgmr-hypophosphatemia-phosphate-wasting-lang`. Pre-paint restore snippet right after `<body>` (never a post-paint restore).
- Patient sections: `class="section mode-patient"`, ids `p-…`, nav pills `mode-patient-pill`. Every translatable string carries four sibling spans in order `en`, `tl`, `ceb`, `kap` (the last three `class="lang-hidden"`). Kapampangan may gloss an unclear term with the Tagalog or English word. Keep fixed technical terms (phosphate, FGF23, TmP/GFR) untranslated with a short gloss.
- Clinician sections: `class="section mode-physician"`, ids `md-…`, nav pills `mode-physician-pill`, English-only.
- `header-lang` with exactly four chips (`glb-en/tl/ceb/kap`). **Run** `patch_mode_restore.py` after `patch_mode_cls.py`, and `patch_clinician_lang_lock.py`.
- Two-`<style>`-block rule: bespoke CSS (case boxes, evidence chips, dark-mode remaps) goes in the **second** `<style>` block only.
- House components only: `.alert.alert-{teal|red|amber|green|purple}`, `.algo-card`/`.algo-row`, `.table-wrap`, `.qa-item`, `.tier-badge.tier-1..4`, `.ov-stat`, `.calc-cards-wrap`/`.calc-card`.

### B.2 Hero (top to bottom)
1. `figure.hero-figure.mode-patient > .hero-vignette` with image 001 (§F) — scoped to the patient tab so it never fights the clinician Scorecard.
2. `<aside class="hero-cards mode-physician">` Evidence Scorecard — exactly the four rows in §D.0 (≤8-char values, unit in `<span class="u">`, guideline names in `.ov-src`).
3. `.hero-abstract` Summary (≤130 words, 2–3 bold-led paragraphs) — draft in §D.0.
4. `<template class="clinical-abstract">` (350–600 words) — draft in §D.0.
5. Nothing by hand in `.hero-meta`; the patchers add Published, Reading time and References rows. No author byline.

### B.3 Page tail (exact order, outside `<main>`)
```
</main>
  → <div class="calc-cards-wrap"> (two cards: calc-hypophosphatemia-workup, calc-mineral-metabolism-workbench; optional third: calc-electrolyte-repletion)
  → <!-- GLOSSARY-START --> <details class="glossary-acc"> (Abbreviations + Terms) <!-- GLOSSARY-END -->
  → <!-- REFERENCES-ACC-START --> <details class="ref-acc"> (APA 7, from refs.json)
  → <!-- DR CARD --> <div class="dr-card-wrap">
  → <div class="related-guides">
  → <footer class="guide-footer">   (no references line)
```

### B.4 Head and meta
Canonical and `og:url` extensionless: `https://renalcarematters.com/guides/hypophosphatemia-phosphate-wasting`. `og:image` → `../images/hypophosphatemia-phosphate-wasting-og.png` (1200×630), `og:locale en_PH`. JSON-LD `Article` + `MedicalWebPage` with `MedicalAudience` = clinician. No `williamriveromd.com` anywhere.

### B.5 Hard gates before "done"
Every patient string has all four language spans (no blank sections in TL/CEB/KAP) · glossary header in four languages · `audit_apa_references.py` N/N · `audit_acronym_expansion.py` N/N (add `TIO`, `PMT`, `XLH`, `ADHR`, `ARHR`, `HHRH`, `TmP/GFR`, `TRP`, `FEPO4`, `FCM`, `FDI`, `CSHS`, `DOTATATE`, `TDF`, `TAF` to the glossary; add any not already in the audit's global list) · `audit_evidence_snapshot.py` · `audit_hero_abstract.py` · WCAG AA in light **and** `html[data-theme="dark"]` · every figure has `.fig-desc` + `.fig-abbrevs`.

### B.6 Run order
Run the full `/setup-guide` Part B pipeline for both new files (guide and calculator) — including the dual-mode steps `patch_mode_restore.py` and `patch_clinician_lang_lock.py` for the guide — plus `generate_latest_calculators.py` for the calculator. **Do not push to `main` until Dr. Rivero signs off**; commit to a feature branch (`feature/hypophosphatemia-guide`) and use GitHub Desktop as he prefers.

---

## C. Voice and teaching standard (binding on every section)

### C.1 The POD voice, adapted for physicians
- Talk to the reader: "you," "your patient," "your unit's protocol." The physician is the actor: what you notice, order, decide, and hand over.
- Short declarative sentences. One idea per sentence. Plain word first, technical term after, glossed once.
- State the job near the top of each major section: "Most low phosphates in the ICU are shifts. A few are leaks. Your work is to tell them apart before you chase a tumor."
- Open the model section with a plain picture, then say where it stops being true ("The picture has a limit. …"), then give the real physiology.
- Mechanism as a causal chain (normal → what breaks → what you see), never a list of associations.
- Tables that turn mechanism into observation: **Defense | What weakens it | What you see.**
- One **bolded take-home rule** per major section.
- Cases: a named Filipino patient and a named Filipino physician, concrete time ("Day 3 of CRRT"), concrete values the text supports. Illustrative values are fine in fictional cases; never present them as targets.
- Warm and steady. Respect for patients and families.

### C.2 Medical-teaching-standard rules that matter most here
- **Calibrated verbs.** RCT on a patient-important outcome → "reduces." Single trial or surrogate → "suggests." Observational → "is associated with," and name the likely confounder. Mechanism only → "may," "is proposed."
- **Surrogates labeled as surrogates.** Serum phosphate, TmP/GFR, histomorphometry, BMD and fracture "healing" on imaging are surrogates or intermediate outcomes. Say so the first time each appears.
- **Absolute numbers with every relative effect.** §D gives event rates, absolute differences and NNT/NNH wherever the source allows.
- **Grades kept in the source's vocabulary.** The TIO global guidance and the XLH recommendations are Delphi consensus documents; say "consensus statement (≥70% agreement), not a graded recommendation" for TIO and use the XLH document's own grading words only after checking them in the full text. ASPEN 2020 and AuSPEN 2025 are consensus statements. ADA/EASD 2024 hyperglycemic crises is a consensus report. **Never convert any of these to KDIGO-style grades.**
- **Never invent a number.** Every ⚠ item in §I is either verified before build or cut.
- Expand every acronym at first body use. American English throughout.

### C.3 Voice exemplar (use this register; adapt, do not paste blindly)
> Phosphate is the body's energy currency in a literal sense: every molecule of ATP carries three of them. Think of the kidney as a toll gate that decides how much phosphate leaves each day. When the body has plenty, the gate opens. When it runs short, the gate should close almost completely.
>
> The picture has a limit. The gate is not one door but thousands of sodium–phosphate cotransporters on the brush border of the proximal tubule, and two hormones decide how many stay in place. Parathyroid hormone (PTH) and fibroblast growth factor 23 (FGF23) both pull these carriers off the membrane. FGF23 also switches off the enzyme that makes active vitamin D. So when FGF23 is too high, the kidney leaks phosphate **and** the gut absorbs less. Both doors fail at once.
>
> **At every low phosphate, ask whether the kidney is closing the gate as it should.**

---

## D. Section-by-section content plan

Section ids use the `md-` prefix. Nav-strip pills shown in brackets. Each section lists: job statement · learning objective · content · evidence anchors (reference numbers from §H) · figure · callout · take-home rule.

### D.0 Hero

**Evidence Scorecard (≤4 rows; values ≤8 chars excluding unit):**

| `.v` | `.l` (≤100 chars) | Source |
|---|---|---|
| `75 vs 8` `<span class="u">%</span>` | Hypophosphatemia by day 35: ferric carboxymaltose vs ferric derisomaltose (RCT, normal kidneys) | R21 |
| `69 vs 16` `<span class="u">%</span>` | Hypophosphatemia in first 48 h of CRRT: phosphate-free vs phosphate-containing fluid (RCT) | R31 |
| `≥30` `<span class="u">pg/mL</span>` | Intact FGF23 that is inappropriate when phosphate is low (diagnostic study) | R8 |
| `12` `<span class="u">months</span>` | Symptom-to-diagnosis delay in the anchor case of tumor-induced osteomalacia | R1 |

`.ov-src`: `TIO global guidance 2023 · XLH 2025 · ASPEN 2020 · AuSPEN 2025`

**Hero Summary draft (≤130 words; recount before publishing):**
> **Diagnosis.** Confirm a low serum phosphate on a fasting sample, then ask three questions: has it shifted into cells, failed to be absorbed, or leaked through the kidney? A paired fasting tubular maximum for phosphate reabsorption per glomerular filtration rate (TmP/GFR) settles the third. A low TmP/GFR with a low or normal 1,25-dihydroxyvitamin D points to fibroblast growth factor 23 (FGF23) excess.
>
> **Practice.** In the ICU, think of shifts, refeeding and continuous renal replacement therapy (CRRT). Phosphate-containing CRRT fluid cut hypophosphatemia in a 2026 trial. Ferric carboxymaltose causes FGF23-mediated phosphate loss far more often than ferric derisomaltose.
>
> **Bottom line.** Unexplained renal phosphate wasting with bone pain or fractures warrants a search for tumor-induced osteomalacia, which surgery can cure.

**Clinical abstract (`<template class="clinical-abstract">`, 350–600 words).** Headings: Background · How phosphate is lost · What to do · Evidence · Practice in the Philippines · Bottom line (`<p class="ca-bottom">`). Write it **last**, only from claims already in the body.

---

### D.1 `#md-case` [The case] — "The patient who almost had spine surgery"

**Job:** Hook the reader with a real, recent case and show that the decisive clue was one cheap blood test.
**Objective:** Recognize that persistent hypophosphatemia in a young adult with fractures is a diagnosis to pursue, not an incidental finding.

**Content (retold in our own words; cite R1; no figures or text reproduced):**
- A 36-year-old previously well man; a year of progressive leg weakness, gait trouble and low back pain. Labeled seronegative ankylosing spondylitis on a bone scan showing sacroiliac uptake; no response to anti-inflammatory drugs or injections. MRI: vertebral compression collapse with an intravertebral cleft. Spinal fixation planned.
- Preoperative labs: serum phosphate 1.4 mg/dL, alkaline phosphatase 280 U/L, 1,25-dihydroxyvitamin D low (12.9 pg/mL), 25-hydroxyvitamin D 29 ng/mL, calcium and PTH normal, creatinine 0.5 mg/dL. Dual-energy X-ray absorptiometry (DXA) T-scores –4.2 (spine) and –3.1 (hip).
- Nephrology found isolated renal phosphate wasting: fractional excretion of phosphate 30.8–31.9%; no glycosuria, normal uric acid handling (fractional excretion of urate 4.2%), normal bicarbonate. Intact FGF23 was high.
- FDG-PET/CT found a 1.8-cm thigh mass; resection; phosphaturic mesenchymal tumor with FGF23 staining. Phosphate 3.7 mg/dL and fractional excretion 5.5% within a month; symptoms resolved and T-scores rose to –1.8 and –1.0 by 6 months.

**Worked TmP/GFR from the published values (our calculation, show it):**
- Before resection: TRP = 1 − 0.319 = 0.681 (≤ 0.86, linear branch); TmP/GFR = 0.681 × 1.4 = **0.95 mg/dL (0.31 mmol/L)**, far below the adult ranges reported by Barth et al. (about 2.8–4.2 mg/dL in men).
- After resection: TRP = 0.945 (> 0.86, nonlinear branch); TmP/GFR = 3.7 × 0.3 × 0.945 ÷ (1 − 0.8 × 0.945) = **4.3 mg/dL**.

**Appraisal box (`.alert-purple`, "What the case does and does not prove"):**
- It is one patient (lowest evidence level). It shows a pattern; it cannot estimate how often anything happens.
- "Severe" hypophosphatemia is a strong word for 1.4 mg/dL; most schemes call that moderate (§D.3).
- High FGF23 plus low phosphate proves an FGF23-driven leak, not a tumor. The tumor diagnosis rests on localization, cure after resection, and FGF23 staining. Iron status, prior IV iron, family history and genetic testing are not reported.
- No postoperative FGF23 is reported, and the intact FGF23 reference range (<10 pg/mL) is unusual — name the assay when you report FGF23.
- The T-score rise within 6 months is best read as **remineralization of osteomalacic bone**, not osteoporosis treatment (inference; §D.10).
- FDG-PET found this tumor; Ga-68-DOTATATE PET/CT is the more sensitive first choice where available (R4).

**Take-home rule:** **A low phosphate found twice is a diagnosis waiting to be made.**

---

### D.2 `#md-physiology` [Physiology] — "Where phosphate lives and how the kidney decides"

**Job:** Give the minimum physiology that makes every later step obvious.
**Objective:** Trace how PTH, FGF23 with αKlotho, and 1,25-dihydroxyvitamin D set renal phosphate reabsorption, and why low phosphate injures muscle, red cells and the diaphragm.

**Content:**
- Voice exemplar from §C.3 opens the section (toll-gate picture → limit → transporters).
- Distribution: most body phosphate is in bone mineral, most of the rest is intracellular, and under 1% is in plasma — so serum phosphate is a small, mobile window on a large store. (⚠ give exact percentages only after verifying them in R9 or R3.)
- Filtered phosphate is mostly reclaimed in the proximal tubule by the sodium–phosphate cotransporters NaPi-2a (SLC34A1) and NaPi-2c (SLC34A3). PTH and FGF23 both reduce their number at the brush border; FGF23 needs αKlotho as a co-receptor. FGF23 also lowers 1α-hydroxylase (CYP27B1) and raises 24-hydroxylase (CYP24A1), so calcitriol falls. *(established physiology; R9, R3)*
- **The expected response to low phosphate:** low urinary phosphate, high calcitriol, suppressed FGF23. Any departure from that pattern is the clue.
- Why low phosphate hurts: less ATP and less red-cell 2,3-bisphosphoglycerate → muscle weakness, respiratory muscle failure, rhabdomyolysis, hemolysis, impaired leukocyte function, encephalopathy at very low levels; chronically, osteomalacia. *(established physiology; ⚠ confirm the symptom list against R9 or R26 before publishing.)*

**Table (house mechanism-to-observation style):**

| Defense | What weakens it | What you see |
|---|---|---|
| Proximal tubule reclaims filtered phosphate | FGF23 or PTH excess; tubular toxins | Urine phosphate stays high while serum is low |
| Kidney raises calcitriol when phosphate falls | FGF23 excess suppresses 1α-hydroxylase | Low or "normal" 1,25-dihydroxyvitamin D in a hypophosphatemic patient |
| Gut absorbs dietary phosphate | Binders, antacids, malabsorption, low calcitriol | Low urine phosphate, low serum phosphate |
| Cells hold phosphate in reserve | Insulin surge, respiratory alkalosis, rapid cell growth | Abrupt fall with low urine phosphate |

**Figure 004** (§F). Link: `novel-regulators-mineral-metabolism.html` for the full network; `normal-kidney-physiology-09-minerals-and-hormones.html` for the course chapter.
**Take-home rule:** **The kidney's normal answer to low phosphate is to stop losing it. If it is still losing it, find out who told it to.**

---

### D.3 `#md-define` [Define & grade] — "Confirm it, grade it, and time the sample"

**Job:** Prevent false alarms and false reassurance.
**Content:**
- Units: 1 mg/dL = 0.323 mmol/L (phosphorus atomic mass 30.97). Show a two-column conversion table (0.5 to 4.5 mg/dL).
- Severity bands: present the commonly used convention (mild 2.0–2.5, moderate 1.0–1.9, severe < 1.0 mg/dL) **as a convention, not a validated threshold**. A 2021 systematic review found no evidence for the threshold at which hypophosphatemia becomes critical or needs treatment (R28). ⚠ Cite a source for the bands (R9 or R26) or label them "common teaching convention."
- Timing: draw a fasting morning sample; glucose or insulin infusions, refeeding and hyperventilation lower serum phosphate within hours; a single post-prandial value is not a diagnosis.
- Spurious results: ⚠ only include specific interfering substances once verified in a laboratory source; otherwise state generally that hemolysis, paraproteins and some drugs can interfere with the assay and that an implausible value should be repeated.
- Children: serum phosphate reference ranges are age-dependent and much higher in infancy (R13). An adult range applied to a child misses hypophosphatemia.

**Callout `.alert-amber`:** "A 'normal' adult phosphate of 3.0 mg/dL can be low for a toddler."
**Take-home rule:** **Repeat it fasting before you chase it.**

---

### D.4 `#md-doors` [Three doors] — "Shift, gut, or kidney"

**Job:** Give the triage that sorts most cases in minutes.
**Content (R9 as the backbone; others as noted):**
- **Door 1 — Shift into cells** (urine phosphate low): refeeding (R34, R35), insulin during diabetic ketoacidosis treatment (R37), respiratory alkalosis (sepsis, salicylate, alcohol withdrawal, pain, anxiety), hungry bone after parathyroidectomy. ⚠ Verify each named cause in R9 before listing; drop any you cannot source.
- **Door 2 — Poor intake or gut loss** (urine phosphate low): starvation and alcohol use disorder, malabsorption, chronic diarrhea, phosphate binders or aluminum- and magnesium-containing antacids (relevant to CKD and dialysis patients who over-bind), vitamin D deficiency (which also raises PTH and so adds a renal component).
- **Door 3 — Renal leak** (urine phosphate inappropriately high): FGF23-mediated, PTH-mediated, or primary tubular (§D.6).
- Mixed pictures are common in the ICU: a patient on CRRT with sepsis and new feeding can open all three doors at once.

**Figure 005** (algorithm). **Table:** Door · typical setting · urine phosphate · next step.
**Take-home rule:** **Urine phosphate tells you which door is open.**

---

### D.5 `#md-leak` [Is the kidney leaking?] — "FEPO₄, TRP, TmP/GFR and the 24-hour urine"

**Job:** Teach the one calculation that finds renal wasting, its rules, and its limits.
**Content:**
- Sample: paired, fasting, second-morning serum and spot urine (phosphate and creatinine), taken together; hold phosphate supplements beforehand (⚠ state the interval only if a source gives one — Payne R10 is the place to check).
- Formulas (identical to the workbench):
  FEPO₄ (%) = 100 × (urine P × serum Cr) ÷ (serum P × urine Cr)
  TRP = 1 − FEPO₄/100
  TmP/GFR = TRP × serum P if TRP ≤ 0.86; = serum P × 0.3 × TRP ÷ (1 − 0.8 × TRP) if TRP > 0.86 (Kenny–Glen algorithm; performs better than the Walton–Bijvoet nomogram) (R10, R11).
- Interpretation in adults: with low serum phosphate, a TmP/GFR below the reference range means inappropriate renal loss. Barth et al. reported 0.90–1.35 mmol/L in men and 0.88–1.42 mmol/L in women (≈2.8–4.2 and 2.7–4.4 mg/dL) (R11). Updated IDMS-era references from measured-GFR subjects show TmP/GFR stable from 19 to 55 years and slightly lower in men (R12).
- Simple thresholds clinicians use: ⚠ "fractional excretion above about 5%" or "24-hour urine phosphate above about 100 mg/day" despite hypophosphatemia indicates renal wasting — include only with the source that states them (check R9 and R2).
- **Children:** TmP/GFR is high in infancy and falls through puberty, earlier in girls (R12, R13). The Lyon references compute TmP/GFR as TRP × serum P without the Kenny–Glen correction below age 19 (R12); the HARP study gives continuous percentiles (R13). Compare a child with an age- and sex-specific reference, never the adult range.
- Limits: not interpretable on dialysis, in anuria or oliguria; unstable in acute kidney injury; meaningless while phosphate is being infused; uses creatinine as the GFR marker, so it carries creatinine's errors (low muscle mass, as in the anchor case's creatinine of 0.5 mg/dL).
- **TmP/GFR is a surrogate.** It shows that the kidney is leaking. It does not name the hormone or prove harm.

**Worked example:** the anchor case (§D.1). **Figure 006.** **Calc cards:** `calc-hypophosphatemia-workup.html` and `calc-mineral-metabolism-workbench.html`.
**Take-home rule:** **One paired fasting sample turns "low phosphate" into "leaking" or "not leaking."**

---

### D.6 `#md-fork` [Who turns the dial?] — "The FGF23 fork"

**Job:** Sort renal wasting by mechanism with tests most hospitals can get.
**Content:**
- Step 1, look at the rest of the tubule: glycosuria with normal blood glucose, low serum uric acid with high fractional excretion of urate, normal-anion-gap acidosis, low-molecular-weight proteinuria, aminoaciduria → **generalized proximal tubulopathy (Fanconi syndrome)**: tenofovir disoproxil fumarate (TDF), ifosfamide, light-chain proximal tubulopathy, inherited causes (⚠ list only causes supported by cited sources; TDF is supported by R42, R43). The anchor case had none of these — an **isolated** phosphate leak.
- Step 2, isolated leak → measure PTH, 25- and 1,25-dihydroxyvitamin D, urine calcium, and intact FGF23 (name the assay).
- **FGF23 high (intact ≥30 pg/mL while hypophosphatemic; R8) with low or normal 1,25-dihydroxyvitamin D:** TIO; X-linked hypophosphatemia (XLH; PHEX); autosomal dominant hypophosphatemic rickets (ADHR; FGF23 variants — iron deficiency drives the phenotype, and correcting iron can correct the disease) (R18, R19); autosomal recessive forms (DMP1, ENPP1, FAM20C) (R18); fibrous dysplasia/McCune-Albright and cutaneous skeletal hypophosphatemia syndrome (CSHS) (⚠ cite R3 or R18 for these); IV ferric carboxymaltose (§D.8); persistent FGF23 early after kidney transplantation (§D.9).
- **FGF23 low/suppressed with high 1,25-dihydroxyvitamin D and hypercalciuria:** hereditary hypophosphatemic rickets with hypercalciuria (HHRH; SLC34A3) and NaPi-2a defects; kidney calcification is common, and some patients have unexpectedly high C-terminal FGF23 and are first mislabeled as TIO (R20). **Never give calcitriol to this group** — they already make too much (⚠ confirm this statement in R20 or R18 before writing it as a rule).
- **PTH high:** primary hyperparathyroidism, tertiary hyperparathyroidism after transplantation, secondary hyperparathyroidism from vitamin D deficiency.
- Assay notes: intact assays (pg/mL) measure the active hormone; C-terminal assays (RU/mL) measure intact plus fragments and rise in iron deficiency. Endo et al. found every TIO and XLH patient at ≥38 pg/mL and every other cause at ≤23.9 pg/mL on their intact assay (cross-sectional, 76 patients) (R8).

**Figure 007** (fork algorithm). **Table:** Pattern (FGF23 · 1,25D · urine Ca · PTH · other tubular signs) → likely group → confirmatory step.
**Take-home rule:** **In a phosphate leak, a "normal" calcitriol is abnormal.**

---

### D.7 `#md-tio` [Tumor-induced osteomalacia] — "Find the tumor"

**Job:** Equip the reader to suspect, localize and cure TIO, and to know what to do when the tumor cannot be found.
**Content:**
- Clinical picture: progressive bone pain, proximal muscle weakness, fragility fractures and pseudofractures, height loss; years of delay and misdiagnosis are typical (R2, R3).
- The global guidance (R2; Delphi consensus, ≥70% agreement — **not graded**) says: measure serum phosphate in patients with chronic muscle pain or weakness, fragility fractures or bone pain; priority labs include urine and serum phosphate and creatinine for TRP and TmP/GFR, alkaline phosphatase, PTH, 25- and 1,25-dihydroxyvitamin D and FGF23; refer suspected cases; use functional imaging to localize.
- Tumors are small, slow-growing, anywhere from head to toe, in bone or soft tissue; FN1–FGFR1 or FN1–FGF1 fusions are present in about half (R3).
- Localization: Ga-68-DOTATATE PET/CT had patient-level sensitivity 85.7% and specificity 77.8% in 30 patients at one center, outperformed FDG-PET/CT, and changed management in 80%; recent fractures, parathyroid adenomas, hemangiomas and avascular necrosis are false-positive pitfalls (R4). Confirm anatomy with MRI or CT. ⚠ Selective venous sampling — include only if R2 or R3 describes its role.
- Treatment: complete resection with clear margins is curative and the treatment of choice (R2, R3). For small tumors in surgically difficult sites, radiofrequency ablation or cryoablation has been used (single-center series of 10; very low certainty) (R7).
- Unresectable or not found: oral phosphate plus active vitamin D, or burosumab (R2). Burosumab evidence in TIO = two open-label, single-arm phase 2 studies (14 and 13 patients): serum phosphate rose and stayed in range; bone biopsy markers of osteomalacia improved; some fractures healed; pain and fatigue improved (R5, R6). No randomized comparison; endpoints are largely surrogates.
- After cure: phosphate normalizes quickly; follow for recurrence. ⚠ Give a follow-up interval only if R2 or R3 states one.
- **Do not start an antiresorptive for "osteoporosis" before mineralization recovers** (§D.10).

**Figure 008.** **Callout `.alert-teal`:** "If you cannot find it, keep the patient safe while you look: replete, follow urine calcium and kidney ultrasound, and re-image later."
**Take-home rule:** **In TIO the scalpel, not the supplement, is the cure.**

---

### D.8 `#md-iron` [IV iron] — "Iron infusions and phosphate"

**Job:** Make formulation choice and phosphate monitoring routine.
**Content:**
- Mechanism: certain IV iron formulations raise biologically active intact FGF23, causing renal phosphate loss, lower calcitriol and a rise in PTH (R21). Exactly why ferric carboxymaltose (FCM) does this more than other formulations is **proposed** (reduced FGF23 cleavage), not settled — label it.
- Evidence (state absolute numbers):
  - PHOSPHARE-IDA, two identical open-label RCTs (n = 245, normal kidney function): hypophosphatemia (<2.0 mg/dL) by day 35 in 74–75% after FCM vs about 8% after ferric derisomaltose (FDI); adjusted difference about −66 percentage points; **NNH ≈ 1.5** (R21).
  - PHOSPHARE-IBD, double-blind RCT (n = 97, inflammatory bowel disease): 51.0% vs 8.3%; adjusted difference −42.8 points; fatigue improved more slowly with FCM (R22).
  - Meta-analysis of 42 studies: 47% vs 4%; hypophosphatemia persisted to study end (up to 3 months) in up to 45% after FCM; low ferritin, low transferrin saturation and normal kidney function predicted it (R23). Network meta-analysis: FCM vs iron sucrose RR 9.40 (R24).
  - Repeated FCM courses can produce hypophosphatemic osteomalacia with fractures (case series, very low certainty) (R25).
- Population limits: the RCTs excluded reduced kidney function. In dialysis patients, the FGF23 effect needs functioning tubules to cause a leak, so risk is expected to be low — **an inference, not tested**. Iron sucrose, the common dialysis-unit IV iron, carried a much lower risk in pooled trials (R24).
- Practice: prefer formulations with lower risk when repeated dosing is planned; check phosphate before any repeat FCM course and in anyone with new bone pain or weakness after FCM. Link `calc-iv-iron-dose.html`. ⚠ The workbench and `calc-iv-iron-dose.html` cite KDIGO 2026 for phosphate monitoring after FCM — quote that statement and its grade only after checking the guideline text.
- **Journal Club tie-in:** PHOSPHARE-IDA is a candidate Journal Club appraisal (RCT; PMC free text; check its license before featuring).

**Figure 009. Take-home rule:** **Before the second dose of ferric carboxymaltose, check the phosphate.**

---

### D.9 `#md-icu` [ICU, CRRT, refeeding] — "The ICU: shifts, filters and food"

**Job:** Cover the setting where nephrologists meet hypophosphatemia most.
**Content:**
- Scale: hypophosphatemia affects 15–53% of ICU patients across studies (R26).
- What it does to outcomes: a 2026 meta-analysis of 43 observational studies found hypophosphatemia associated with about 1.5 more ICU days and about 1.5 more days of mechanical ventilation, but **not** significantly with ICU or hospital mortality (low to very low certainty, high heterogeneity) (R27). A 2021 systematic review found no evidence on the treatment threshold, measurement frequency or correction window (R28). Say plainly: we do not know that correcting it improves survival.
- **CRRT:**
  - Phosphate is removed continuously; supplementation is needed in most patients, especially after 48 hours (R29).
  - Cohort, 1,396 patients: hypophosphatemia in 62% with phosphate-free vs 21% with phosphate-containing solutions (adjusted OR 8.05 for phosphate-free) (R30).
  - **RCT, Nov 2026 (n = 90, multicenter):** hypophosphatemia in the first 48 hours 68.9% with phosphate-free vs 15.6% with phosphate-containing replacement fluid (absolute difference 53 points; NNT ≈ 2 to prevent one episode); less supplementation; **hypoglycemia 8.9% vs 0%**; no difference in creatinine or SOFA score; patient-important outcomes not tested (R31). Biochemical benefit, short follow-up, surrogate endpoint.
  - Cohort in paracetamol-induced acute liver failure: severe hypophosphatemia 0% vs 38% with a phosphate-containing fluid; slightly lower pH and base excess (R32).
  - Earlier ("accelerated") RRT start raised hypophosphatemia (OR 2.11) without a mortality benefit in a meta-analysis of 12 RCTs (R33).
  - Practice: use a phosphate-containing solution where available and monitor phosphate, glucose and acid–base; otherwise supplement on a schedule rather than waiting for a low value (R29). ⚠ Philippine availability of phosphate-containing CRRT solutions — owner to confirm (§I).
- **Refeeding:**
  - ASPEN 2020 consensus definition: a 10–20% (mild), 20–30% (moderate) or >30% fall (or organ dysfunction) in phosphate, potassium and/or magnesium within 5 days of reintroducing calories (R34).
  - AuSPEN 2025 consensus: diagnose refeeding syndrome only after intake reaches at least 50% of requirements; give thiamin and a multivitamin and monitor electrolytes in everyone at risk; no evidence supports starting enteral feeds more slowly than usual; reach goal within 24–72 hours (R35). Note where ASPEN and AuSPEN differ, and why.
  - Refeeding Syndrome Trial (RCT, 339 ICU adults): protocolized caloric restriction did **not** change the primary outcome (days alive after ICU discharge; difference 4.9 days, 95% CI −2.3 to 13.6), but day-60 survival was higher (91% vs 78%; absolute difference ≈ 12 points; NNT ≈ 8) — a secondary outcome, so it **suggests** benefit rather than proves it (R36).
- **Diabetic ketoacidosis:** phosphate falls as insulin drives it into cells. ⚠ The ADA/EASD/JBDS/AACE/DTS 2024 consensus position on when to give phosphate (often taught as < 1.0 mg/dL with cardiac dysfunction, respiratory depression or hemolysis) must be quoted from the full text before inclusion (R37).
- **Repletion basics:** oral when the gut works and the level is mild to moderate; IV for severe levels, symptoms or no gut. IV phosphate risks hypocalcemia and calcium–phosphate precipitation; reduce and slow in kidney impairment. Dosing bands follow Kraft et al. (R38) as used in `calc-electrolyte-repletion.html` — reconcile terminology (§E.5).

**Figures 010, 011. Callout `.alert-red`:** "On CRRT, a falling phosphate is expected. A missing phosphate order is the error."
**Take-home rule:** **In the ICU, prevent the fall rather than chase it.**

---

### D.10 `#md-bone` [Bone] — "Osteomalacia, not osteoporosis: the DXA trap"

**Job:** Stop the most harmful downstream error.
**Content:**
- Osteomalacia = defective mineralization of new bone matrix; DXA measures mineral, so it cannot tell unmineralized bone from lost bone. A very low T-score with high alkaline phosphatase and low phosphate is osteomalacia until proven otherwise. *(established physiology)*
- Bone scans in osteomalacia show uptake at insufficiency fractures and pseudofractures; sacroiliac uptake can mimic sacroiliitis (the anchor case).
- Antiresorptives in untreated hypophosphatemic osteomalacia can worsen it: a case of TDF-related Fanconi syndrome treated with denosumab developed worse bone pain and a stress fracture (case report, very low certainty) (R42). The large hypocalcemia signal with denosumab in dialysis is covered in `novel-regulators-…` — link, do not repeat.
- Recovery: after the cause is removed, BMD can rise sharply as osteoid mineralizes (the anchor case, inference).

**Figure 012. Callout `.alert-red`:** "Check phosphate, alkaline phosphatase and 25-hydroxyvitamin D before any bisphosphonate or denosumab."
**Take-home rule:** **Fix the mineral before you block the bone.**

---

### D.11 `#md-kidney` [Kidney patients] — "Transplant, tenofovir and dialysis"

**Job:** Address the nephrology-specific causes.
**Content:**
- **After kidney transplantation:** hypophosphatemia is common early. In a cohort of 957 recipients, the median lowest phosphate in year one was 1.58 mg/dL, reached at a median of 33 days (R39). Persistent PTH and FGF23 are the usual drivers (R41).
  - Outcome data conflict: in that Dutch cohort, more severe early hypophosphatemia was associated with **lower** risk of death-censored graft failure and cardiovascular death (likely reflecting a well-functioning graft — residual confounding) (R39). In a Korean cohort of 2,786 recipients, phosphate at 1 year had a U-shaped association with death and graft loss (R40). Both are observational. Neither shows that supplementing phosphate helps.
  - Practice: replete symptomatic or severe hypophosphatemia; for mild, asymptomatic early values, recognize the uncertainty; follow calcium and PTH for tertiary hyperparathyroidism, which may need a calcimimetic or parathyroidectomy (R41). ⚠ Any claim that phosphate supplements worsen PTH after transplant must be sourced or labeled "mechanistic concern."
- **Tenofovir disoproxil fumarate (TDF):** proximal tubulopathy can appear even after a decade of uneventful use (case report) (R43). Look for glycosuria with normal glucose, low uric acid, acidosis and rising creatinine. Switching to tenofovir alafenamide was followed by recovery in reported cases. ⚠ Prevalence figures (e.g., "<0.1%") must come from a primary source, not the case report's introduction. Relevance: TDF remains widely used for hepatitis B and HIV in the Philippines (⚠ owner to confirm current program regimens).
- **Dialysis:** low phosphate on maintenance hemodialysis or peritoneal dialysis usually means poor intake or over-binding — a nutrition signal. Link `phosphorus-ckd.html` and the Renal Dietitian track. ⚠ Intensive or nocturnal hemodialysis and phosphate added to dialysate: include only with a source.

**Take-home rule:** **After transplant, a low phosphate may mean a good kidney — but a high PTH beside it still needs a plan.**

---

### D.12 `#md-treat` [Treatment] — "Replete, then remove the cause"

**Table (cause → first action → definitive action → monitoring):**

| Cause | First action | Definitive | Monitor |
|---|---|---|---|
| Refeeding | Replete; slow calorie advance in ICU (R36); thiamin (R35) | Nutrition plan | Phosphate, K, Mg daily first days |
| CRRT | Phosphate-containing fluid or scheduled supplement (R29–R31) | — | Phosphate, glucose, acid–base |
| FCM | Replete if low; stop further FCM | Alternative formulation (R21–R24) | Phosphate before repeat dosing |
| TIO | Oral phosphate + active vitamin D (R2) | Resection or ablation (R2, R7); burosumab if unresectable (R5, R6) | Phosphate, PTH, urine calcium, kidney ultrasound |
| XLH (adult) | Conventional therapy or burosumab (R15) | Lifelong multidisciplinary care (R15) | As per R15 |
| ADHR | Correct iron deficiency (R18, R19) | — | Iron indices, phosphate |
| HHRH | Oral phosphate **without** calcitriol (⚠ verify) | Genetic diagnosis (R20) | Urine calcium, kidney calcification |
| TDF tubulopathy | Replete; stop TDF with the HIV/hepatitis team | Switch antiviral | Creatinine, phosphate, glycosuria |
| Post-transplant tertiary HPT | Replete if symptomatic | Calcimimetic or parathyroidectomy (R41) | Calcium, PTH |

- Conventional therapy (phosphate salts + calcitriol): ⚠ give adult and pediatric doses **only** from R15 and R2 full texts, in their own units; name the risks (diarrhea, secondary hyperparathyroidism, hypercalciuria, nephrocalcinosis).
- **Burosumab in adult XLH (RCT, n = 134):** serum phosphate above the lower limit of normal in 94.1% vs 7.6% (surrogate); stiffness improved; active fractures fully healed at week 24 in 43.1% vs 7.7% (imaging outcome); physical function and worst pain did not reach significance after multiplicity adjustment (R16). In children, burosumab healed rickets more than conventional therapy (RCT, R17). Do not extrapolate to FGF23 blockade in CKD.
- Philippine notes: burosumab registration, price and access; Ga-68-DOTATATE PET availability; oral phosphate preparations; IV sodium and potassium phosphate products — **owner to confirm; check the site's Dosis drug index before naming brands.**

**Take-home rule:** **The number tells you how fast to act. The cause tells you what to do.**

---

### D.13 `#md-cases` [Cases] — Worked cases (named Filipino patients and physicians; illustrative values)

All indices below are computed; reproduce them in the calculator's golden tests.

1. **Ramon, 36 — the spine that was not the problem** (anchor case, retold with our own illustrative framing; values as published). TmP/GFR 0.95 → 4.3 mg/dL after resection. Knowledge check: what does the calcitriol tell you?
2. **Maricel, 42 — three iron infusions and a thigh pain.** Heavy menstrual bleeding; three FCM courses in 9 months; ALP raised. Fasting paired sample: serum P 1.6 mg/dL, serum Cr 0.6 mg/dL, urine P 40 mg/dL, urine Cr 80 mg/dL → **FEPO₄ 18.8%, TRP 0.812, TmP/GFR 1.30 mg/dL (0.42 mmol/L)**. Dr. Santos stops FCM, repletes, orders a pelvic X-ray for pseudofracture, and plans phosphate review before any further iron.
3. **Tatay Ben, 67 — Day 3 of CRRT.** Septic shock; CVVHDF with phosphate-free fluids; serum P 1.1 mg/dL; failed spontaneous breathing trial. TmP/GFR is **not** interpretable here. Dr. Villanueva switches to phosphate-containing replacement fluid if stocked or adds scheduled IV phosphate (doses via `calc-electrolyte-repletion.html`, reduced for kidney failure), checks glucose, and writes the phosphate order into the CRRT bundle.
4. **Jun, 48 — five weeks after a living-donor kidney transplant.** eGFR 68; serum P 1.5 mg/dL, calcium 10.6 mg/dL, PTH high; serum Cr 1.1 mg/dL, urine P 30 mg/dL, urine Cr 60 mg/dL → **FEPO₄ 36.7%, TRP 0.633, TmP/GFR 0.95 mg/dL**. Persistent hyperparathyroidism and FGF23. Dr. Reyes repletes for symptoms, follows calcium and PTH, and discusses tertiary hyperparathyroidism.
5. **Lorna, 55 — hepatitis B on TDF for eight years.** Bone pain; glucose 95 mg/dL with 2+ glycosuria; uric acid 1.9 mg/dL; bicarbonate 17 mmol/L; creatinine 1.3 mg/dL (baseline 0.8); urine P 35 mg/dL, urine Cr 50 mg/dL, serum P 1.8 mg/dL → **FEPO₄ 50.6%, TRP 0.494, TmP/GFR 0.89 mg/dL**. Generalized proximal tubulopathy. Dr. Cruz contacts the hepatology team about switching to tenofovir alafenamide and holds the orthopedist's denosumab order.

Each case: setting and time → what has been done → the numbers → the question → a model answer in the POD voice → what the case does **not** show.

---

### D.14 `#md-pearls` [Pearls & pitfalls]
Pearls: normal calcitriol is abnormal in a leak; TmP/GFR before FGF23; iron status in every FGF23-high case; name the FGF23 assay; ask about IV iron brand and dates; children need age-specific references.
Pitfalls: treating DXA "osteoporosis" in osteomalacia; giving calcitriol in HHRH; reading TmP/GFR in AKI, dialysis or during phosphate infusion; calling 1.4 mg/dL "severe" without a scheme; assuming FDG-negative means no tumor.

### D.15 `#md-evidence` [Evidence] — Evidence cards
One card per key source: design · population · outcome · absolute result · certainty word (`.tier-badge`) · what it does **not** show. Minimum set: R21, R22, R23, R31, R30, R36, R27, R4, R5/R6, R16, R39/R40, R2, R8, R1.

### D.16 `#md-unknowns` [What we do not know]
Treatment thresholds in the ICU; whether correcting hypophosphatemia changes survival; long-term bone effects of single FCM courses; risk with FCM in CKD and dialysis; burosumab vs conventional therapy in TIO (no RCT); whether to replete mild early post-transplant hypophosphatemia; Philippine prevalence data (none).

---

## E. Calculator — `calc-hypophosphatemia-workup.html`

### E.1 Decision
Build **one new focused tool** and keep the workbench. **Both must call the same TmP/GFR core.** Move the workbench's tested phosphate-handling function into a shared script (proposed `assets/calc/phosphate-handling-core.<hash>.js`, fingerprinted like other assets) and import it in both pages, or — if the build pipeline makes that impractical — copy it verbatim with an identical golden-test file and a comment linking the twin. No second formula.

### E.2 What the new tool adds (the workbench does not do these)
1. Units toggle (mg/dL ↔ mmol/L) and a severity label using the convention adopted in §D.3, clearly marked as a convention.
2. A "three doors" pre-check: setting chips (ICU/CRRT, refeeding, DKA treatment, recent IV iron with brand and date, transplant, TDF, dialysis, child). Selecting dialysis, anuria, AKI or active phosphate infusion **blocks** the TmP/GFR result with an explanation.
3. Paired-sample TmP/GFR with **age-aware handling**: adults use Kenny–Glen with Barth sex-specific ranges (R11); under 19 years show TRP × serum P (as in R12) and a "compare with an age- and sex-specific reference" note linking R12/R13 — do **not** embed HARP percentile tables unless their license allows.
4. Optional 24-hour urine phosphate entry with a threshold note (⚠ only with a verified source).
5. **FGF23 fork classifier (pattern, not diagnosis):** inputs FGF23 (with assay type: intact pg/mL or C-terminal RU/mL), 1,25-dihydroxyvitamin D (low / normal / high), urine calcium (low / normal / high), PTH (low / normal / high), tubular signs (glycosuria with normoglycemia, low uric acid, acidosis). Output: the matching group from §D.6 and the next confirmatory step, with the sentence "This is a pattern, not a diagnosis."
6. Next-tests list and links back to the guide sections.

### E.3 Golden fixtures (must pass to 1e-6)
| Input | FEPO₄ | TRP | Branch | TmP/GFR |
|---|---|---|---|---|
| Anchor pre-op: serum P 1.4, FEPO₄ given 31.9% | 31.9 | 0.681 | linear | 0.9534 mg/dL |
| Anchor post-op: serum P 3.7, FEPO₄ 5.5% | 5.5 | 0.945 | nonlinear | 4.2990 mg/dL |
| Case 2: UP 40, SCr 0.6, SP 1.6, UCr 80 | 18.75 | 0.8125 | linear | 1.3000 mg/dL |
| Case 4: UP 30, SCr 1.1, SP 1.5, UCr 60 | 36.667 | 0.6333 | linear | 0.9500 mg/dL |
| Case 5: UP 35, SCr 1.3, SP 1.8, UCr 50 | 50.556 | 0.4944 | linear | 0.8900 mg/dL |
| Boundary TRP exactly 0.86 | — | 0.86 | linear (≤) | TRP × SP |
| Plus the workbench's existing fixtures | | | | |

Add a test file (`tools/test_hypophos_calc.cjs`) in the style of the other `tools/test_*_calcs.cjs`.

### E.4 Page requirements
Standard calculator shell (`make_calc_shell.py` conventions), English-only, no lang chips, `article:published_time`, appears in `calculators.html` under the mineral/electrolyte group and in the Latest Calculators carousel, cross-linked from this guide, the workbench, `novel-regulators-…`, and `unlocking-urine-electrolytes-clinician.html`. Disclaimer: educational aid; pending nephrologist sign-off.

### E.5 Housekeeping found during the audit
- `calc-electrolyte-repletion.html` uses **dosing bands** (2.3–3.0 / 1.5–2.2 / < 1.5 mg/dL, from Kraft et al.) that differ from the **severity convention** in §D.3. Label them as dosing bands on that page, or align both — owner's choice (§I).
- The workbench's TmP/GFR tool is "Draft v0.1.0 — adult Barth ranges only; pending nephrologist sign-off." Sign-off for the new tool should cover both at once.

---

## F. Image plan (Stage 1 inventory → full prompt pack after sign-off)

**Style:** soft semi-3D illustrated, light backgrounds only, sans-serif labels (Inter or Manrope), `renalcarematters.com` attribution bottom-right. **No flat vector clip-art** (Dr. Rivero's stated dislike). Numbers stay code-native except where listed; proofread any digit in an image character by character.
**Visual grammar (shared with the novel-regulators set):** phosphate = small amber (#b8860b) spheres; calcium = pearl-white spheres; FGF23 = teal (#1a6b72) capsules; PTH = coral (#c55a11) capsules; active vitamin D = sun-yellow; αKlotho = small purple (#6c3d8e) latch; established pathways solid teal arrows; proposed pathways dashed purple.

| # | File stem (`hypophosphatemia-phosphate-wasting-…`) | Section | Skill | Size | Priority |
|---|---|---|---|---|---|
| 001 | `vignette-hero` (patient tab only, `mode-patient`) — calm 3D still-life: a translucent kidney with a magnified proximal tubule, amber spheres escaping into the lumen; a faint vertebra silhouette in soft focus; no people, no text | Hero | `williamriveromd-hero-vignette` (anatomy scaffold) | 2048×2048 | P1 |
| 002 | `og` — title text on white with the hero motif | `<head>` | `williamriveromd-infographic-skill` (OG card) | 1200×630 | P1 |
| 003 | `01-where-phosphate-lives` — bone, cells and plasma pools as proportional vessels; no digits | §D.2 | `williamriveromd-simple-figure` | 1792×1024 | P2 |
| 004 | `02-proximal-tubule-gate` — NaPi-2a/2c on the brush border; PTH and FGF23 + αKlotho pulling carriers inward; 1α-hydroxylase off, 24-hydroxylase on | §D.2 | `williamriveromd-biomedical-mechanism-figure` | 1792×1024 | P1 |
| 005 | `03-three-doors` — shift / gut / kidney decision flow keyed on urine phosphate | §D.4 | `williamriveromd-algorithm-generator-skill` | 1024×1536 | P1 |
| 006 | `04-tmp-gfr-worked-example` — paired sample → FEPO₄ → TRP → branch → TmP/GFR with the anchor numbers (1.4; 31.9%; 0.681; 0.95) — **proofread digits** | §D.5 | `williamriveromd-simple-figure` | 1792×1024 | P1 |
| 007 | `05-fgf23-fork` — tubulopathy check → FGF23 high vs low → calcitriol and urine calcium branches | §D.6 | `williamriveromd-algorithm-generator-skill` | 1024×1536 | P1 |
| 008 | `06-tio-pathway` — symptoms → biochemistry → Ga-68-DOTATATE → MRI → resection / ablation / medical | §D.7 | `williamriveromd-infographic-skill` | 1792×1024 | P1 |
| 009 | `07-iv-iron-fgf23` — two infusion bags, one releasing extra teal FGF23 capsules that pull tubular carriers; no digits | §D.8 | `williamriveromd-simple-figure` | 1792×1024 | P2 |
| 010 | `08-crrt-phosphate` — CVVHDF circuit with phosphate-free vs phosphate-containing replacement fluid entering the **blood line** (follow the skill's hemofilter anatomy rules) | §D.9 | `williamriveromd-infographic-skill` (+ hemofilter rules) | 1792×1024 | P2 |
| 011 | `09-refeeding-timeline` — days 0–5 after feeding; insulin drives phosphate, potassium, magnesium into cells; thiamin and monitoring checkpoints | §D.9 | `williamriveromd-simple-figure` | 1792×1024 | P2 |
| 012 | `10-osteomalacia-vs-osteoporosis` — side-by-side bone microstructure: thick unmineralized osteoid seams vs thin trabeculae; "DXA sees both as low" | §D.10 | `williamriveromd-simple-figure` | 1792×1024 | P1 |
| 013 | `11-proximal-tubulopathy` — Fanconi pattern: glucose, amino acids, urate, bicarbonate and phosphate all leaking; TDF label | §D.11 | `williamriveromd-biomedical-mechanism-figure` | 1792×1024 | P3 |
| P01 | `p01-three-reasons` — three open home-style doors: moves into cells / not enough comes in / kidneys let too much out | `#p-why-low` | `williamriveromd-simple-figure` | 1792×1024 | P1 |
| P02 | `p02-paired-sample-steps` — four steps: no breakfast → first urine at home → second urine at the lab → blood at the same visit | `#p-tests` | `williamriveromd-simple-figure` | 1792×1024 | P1 |
| P03 | `p03-kidney-disease-phosphate-warning` — red card for kidney disease/dialysis, green card for others | `#p-food` | `williamriveromd-simple-figure` (reference card) | 1792×1024 | P1 |
| 014 | `12-post-transplant-sigil` — new kidney, parathyroid and bone with lingering PTH and FGF23 arrows | §D.11 | `williamriveromd-organ-crosstalk-sigil-graphic` | 1024×1024 | P3 |

Stage 2 (after generation): `williamriveromd-local-image-generator` schema; drop folder `~/Downloads/Hypophosphatemia/images` (replacements in `images/Corrected`); convert to WebP twins; every `<figure>` gets `.fig-desc` + `.fig-abbrevs`.

---

## G. Glossary seed

**Abbreviations:** ADHR, ALP, ARHR, ATP, CKD, CRRT, CSHS, CVVHDF, DKA, DXA, FCM, FDI, FDG, FEPO₄, FGF23, HHRH, HIV, IV, KT, NaPi-2a/2c, NNH, NNT, PET/CT, PHEX, PMT, PTH, RCT, RRT, SOFA, TAF, TDF, TIO, TmP/GFR, TRP, XLH, 1,25(OH)₂D, 25(OH)D.
**Terms:** osteomalacia, osteoid, pseudofracture (Looser zone), phosphaturic mesenchymal tumor, refeeding syndrome, Fanconi syndrome, tertiary hyperparathyroidism, αKlotho, 1α-hydroxylase, transcellular shift, remineralization, intact vs C-terminal FGF23 assay.

---

## H. Verified references (PubMed-checked Nov 30 2026; build `refs.json` from these, APA 7)

Status key: ✅ metadata verified this session via PubMed · ☑ already verified on the site (`novel-regulators-…` or workbench) · ⚠ needs a full-text check for the specific claim marked in §D.

- **R1** ✅ Liu, Y.-J., Hsu, Y.-J., Hsu, C.-L., Liao, J.-H., & Hsu, S.-N. (2026). The Case | A young man with vertebral collapse and progressive weakness. *Kidney International*, *110*(6), 1617–1619. https://doi.org/10.1016/j.kint.2026.08.008
- **R2** ✅ Jan de Beur, S. M., Minisola, S., Xia, W.-B., Abrahamsen, B., Body, J.-J., Brandi, M. L., Clifton-Bligh, R., Collins, M., Florenzano, P., Houillier, P., Imanishi, Y., Imel, E. A., Khan, A. A., Zillikens, M. C., & Fukumoto, S. (2023). Global guidance for the recognition, diagnosis, and management of tumor-induced osteomalacia. *Journal of Internal Medicine*, *293*(3), 309–328. https://doi.org/10.1111/joim.13593
- **R3** ✅ Minisola, S., Fukumoto, S., Xia, W., Corsi, A., Colangelo, L., Scillitani, A., Pepe, J., Cipriani, C., & Thakker, R. V. (2023). Tumor-induced osteomalacia: A comprehensive review. *Endocrine Reviews*, *44*(2), 323–353. https://doi.org/10.1210/endrev/bnac026
- **R4** ✅ Hoong, C. W. S., Sfeir, J. G., Drake, M. T., & Broski, S. M. (2025). Gallium-68-DOTATATE PET/CT for phosphaturic mesenchymal tumor localization in suspected tumor-induced osteomalacia. *JBMR Plus*, *9*(5), ziaf040. https://doi.org/10.1093/jbmrpl/ziaf040
- **R5** ✅ Jan de Beur, S. M., Miller, P. D., Weber, T. J., Peacock, M., Insogna, K., Kumar, R., Rauch, F., Luca, D., Cimms, T., Roberts, M. S., San Martin, J., & Carpenter, T. O. (2021). Burosumab for the treatment of tumor-induced osteomalacia. *Journal of Bone and Mineral Research*, *36*(4), 627–635. https://doi.org/10.1002/jbmr.4233
- **R6** ✅ Imanishi, Y., Ito, N., Rhee, Y., Takeuchi, Y., Shin, C. S., Takahashi, Y., Onuma, H., Kojima, M., Kanematsu, M., Kanda, H., Seino, Y., & Fukumoto, S. (2021). Interim analysis of a phase 2 open-label trial assessing burosumab efficacy and safety in patients with tumor-induced osteomalacia. *Journal of Bone and Mineral Research*, *36*(2), 262–270. https://doi.org/10.1002/jbmr.4184
- **R7** ✅ Gonzalez, M. R., Patel, N., Connolly, J. J., Hung, Y. P., Chang, C. Y., & Lozano-Calderon, S. A. (2024). Phosphaturic mesenchymal tumor: Management and outcomes of ten patients treated at a single institution. *Skeletal Radiology*, *53*(8), 1495–1506. https://doi.org/10.1007/s00256-024-04614-6
- **R8** ✅ Endo, I., Fukumoto, S., Ozono, K., Namba, N., Tanaka, H., Inoue, D., Minagawa, M., Sugimoto, T., Yamauchi, M., Michigami, T., & Matsumoto, T. (2008). Clinical usefulness of measurement of fibroblast growth factor 23 (FGF23) in hypophosphatemic patients: Proposal of diagnostic criteria using FGF23 measurement. *Bone*, *42*(6), 1235–1239. https://doi.org/10.1016/j.bone.2008.02.014
- **R9** ☑ Imel, E. A., & Econs, M. J. (2012). Approach to the hypophosphatemic patient. *The Journal of Clinical Endocrinology & Metabolism*, *97*(3), 696–706. https://doi.org/10.1210/jc.2011-1319
- **R10** ✅ Payne, R. B. (1998). Renal tubular reabsorption of phosphate (TmP/GFR): Indications and interpretation. *Annals of Clinical Biochemistry*, *35*(2), 201–206. https://doi.org/10.1177/000456329803500203
- **R11** ☑ Barth, J. H., Jones, R. G., & Payne, R. B. (2000). Calculation of renal tubular reabsorption of phosphate: The algorithm performs better than the nomogram. *Annals of Clinical Biochemistry*, *37*(1), 79–81. https://doi.org/10.1258/0004563001901371
- **R12** ✅ Derain Dubourg, L., Aurelle, M., Chardon, L., Flammier, S., Lemoine, S., & Bacchetta, J. (2022). Tubular phosphate handling: References from child to adulthood in the era of standardized serum creatinine. *Nephrology Dialysis Transplantation*, *37*(11), 2150–2156. https://doi.org/10.1093/ndt/gfab331
- **R13** ✅ Pott, V., Tietze, H., Kanzelmeyer, N., von der Born, J., Baumann, U., Mindermann, C., Suhlrie, A., Drube, J., Melk, A., Das, A. M., Schnabel, D., Haffner, D., & Leifheit-Nestler, M. (2024). LMS-based pediatric reference values for parameters of phosphate homeostasis in the HARP cohort. *The Journal of Clinical Endocrinology & Metabolism*, *109*(3), 668–679. https://doi.org/10.1210/clinem/dgad597
- **R14** ✅ Haffner, D., Emma, F., Eastwood, D. M., Biosse Duplan, M., Bacchetta, J., Schnabel, D., Wicart, P., Bockenhauer, D., Santos, F., Levtchenko, E., Harvengt, P., Kirchhoff, M., Di Rocco, F., Chaussain, C., Brandi, M. L., Savendahl, L., Briot, K., Kamenicky, P., Rejnmark, L., & Linglart, A. (2019). Clinical practice recommendations for the diagnosis and management of X-linked hypophosphataemia. *Nature Reviews Nephrology*, *15*(7), 435–455. https://doi.org/10.1038/s41581-019-0152-5
- **R15** ✅ Haffner, D., Emma, F., Seefried, L., Högler, W., Javaid, K. M., Bockenhauer, D., Bacchetta, J., Eastwood, D., Biosse Duplan, M., Schnabel, D., Wicart, P., Ariceta, G., Levtchenko, E., Harvengt, P., Kirchhoff, M., Gardiner, O., Di Rocco, F., Chaussain, C., Brandi, M. L., . . . Linglart, A. (2025). Clinical practice recommendations for the diagnosis and management of X-linked hypophosphataemia. *Nature Reviews Nephrology*, *21*(5), 330–354. https://doi.org/10.1038/s41581-024-00926-x
- **R16** ✅ Insogna, K. L., Briot, K., Imel, E. A., Kamenický, P., Ruppe, M. D., Portale, A. A., Weber, T., Pitukcheewanont, P., Cheong, H. I., Jan de Beur, S., Imanishi, Y., Ito, N., Lachmann, R. H., Tanaka, H., Perwad, F., Zhang, L., Chen, C.-Y., Theodore-Oklota, C., Mealiffe, M., . . . Carpenter, T. O. (2018). A randomized, double-blind, placebo-controlled, phase 3 trial evaluating the efficacy of burosumab, an anti-FGF23 antibody, in adults with X-linked hypophosphatemia: Week 24 primary analysis. *Journal of Bone and Mineral Research*, *33*(8), 1383–1393. https://doi.org/10.1002/jbmr.3475
- **R17** ☑ Imel, E. A., et al. (2019). Burosumab versus conventional therapy in children with X-linked hypophosphataemia: A randomised, active-controlled, open-label, phase 3 trial. *The Lancet*, *393*(10189), 2416–2427. https://doi.org/10.1016/S0140-6736(19)30654-3 — copy the full APA author list from `novel-regulators-mineral-metabolism.html`.
- **R18** ✅ Ferreira, C. R., & Imel, E. A. (2026). When X does not mark the spot: Autosomal dominant and recessive forms of renal hypophosphatemic rickets and osteomalacia. *Current Osteoporosis Reports*, *24*(1). https://doi.org/10.1007/s11914-026-00963-4 — ⚠ add article number/pages when indexed.
- **R19** ✅ Davis, K., Imel, E. A., & Kelley, J. (2024). Hypophosphatemic rickets and short stature. *Journal of Bone and Mineral Research*, *39*(7), 821–825. https://doi.org/10.1093/jbmr/zjae103 (case report; use only to illustrate ADHR–iron).
- **R20** ✅ Dodamani, M. H., Memon, S. S., Karlekar, M., Lila, A. R., Khan, M., Sarathi, V., Arya, S., Jamale, T., Thakare, S., Patil, V. A., Shah, N. S., Bergwitz, C., & Bandgar, T. R. (2024). Hereditary hypophosphatemic rickets with hypercalciuria presenting with enthesopathy, renal cysts, and high serum c-terminal FGF23: Single-center experience and systematic review. *Calcified Tissue International*, *114*(2), 137–146. https://doi.org/10.1007/s00223-023-01156-2
- **R21** ✅ Wolf, M., Rubin, J., Achebe, M., Econs, M. J., Peacock, M., Imel, E. A., Thomsen, L. L., Carpenter, T. O., Weber, T., Brandenburg, V., & Zoller, H. (2020). Effects of iron isomaltoside vs ferric carboxymaltose on hypophosphatemia in iron-deficiency anemia: Two randomized clinical trials. *JAMA*, *323*(5), 432–443. https://doi.org/10.1001/jama.2019.22450
- **R22** ✅ Zoller, H., Wolf, M., Blumenstein, I., Primas, C., Lindgren, S., Thomsen, L. L., Reinisch, W., & Iqbal, T. (2023). Hypophosphataemia following ferric derisomaltose and ferric carboxymaltose in patients with iron deficiency anaemia due to inflammatory bowel disease (PHOSPHARE-IBD): A randomised clinical trial. *Gut*, *72*(4), 644–653. https://doi.org/10.1136/gutjnl-2022-327897
- **R23** ☑ Schaefer, B., Tobiasch, M., Viveiros, A., Tilg, H., Kennedy, N. A., Wolf, M., & Zoller, H. (2021). Hypophosphataemia after treatment of iron deficiency with intravenous ferric carboxymaltose or iron isomaltoside—A systematic review and meta-analysis. *British Journal of Clinical Pharmacology*, *87*(5), 2256–2273. https://doi.org/10.1111/bcp.14643
- **R24** ☑ Bellos, I., Frountzas, M., & Pergialiotis, V. (2020). Comparative risk of hypophosphatemia following the administration of intravenous iron formulations: A network meta-analysis. *Transfusion Medicine Reviews*, *34*(3), 188–194. https://doi.org/10.1016/j.tmrv.2020.07.002
- **R25** ✅ Ferreira, C. C., Pereira, P., Correia, M., Costa, E., Almeida, D. E., Costa, J. R., Ribeiro, A. R., & Silva, J. L. (2024). Ferric carboxymaltose-induced hypophosphatemia - a case series. *ARP Rheumatology*, *3*(3), 226–230. https://doi.org/10.63032/DGZN9101
- **R26** ✅ Yarnell, C. J., Donato-Woodger, S., Prakash, V., Tengco, J. M., Wei, L., Batra, G., Fernando, S. M., Mohammed-Ali, Z., Soliman, K., Haskings, J., Burry, L., & Bodley, T. (2026). Electrolyte deficiencies in adult patients admitted to the intensive care unit: A narrative review. *Canadian Journal of Anesthesia*. Advance online publication. https://doi.org/10.1007/s12630-026-03212-5
- **R27** ✅ Irandoost, P., Ansari, M. M., Lahiji, M. N., Talebi, S., Torabinasab, K., Pourmoradian, S., Ashoori, M., Milanifard, M., & Moghaddam, O. M. (2026). Association between blood phosphorus level and clinical outcomes in critically ill patients: A systematic review and meta-analysis. *JPEN. Journal of Parenteral and Enteral Nutrition*, *50*(6), 767–780. https://doi.org/10.1002/jpen.70115
- **R28** ✅ Reintam Blaser, A., Gunst, J., Ichai, C., Casaer, M. P., Benstoem, C., Besch, G., Dauger, S., Fruhwald, S. M., Hiesmayr, M., Joannes-Boyau, O., Malbrain, M. L. N. G., Perez, M.-H., Schaller, S. J., de Man, A., Starkopf, J., Tamme, K., Wernerman, J., & Berger, M. M. (2021). Hypophosphatemia in critically ill adults and children – A systematic review. *Clinical Nutrition*, *40*(4), 1744–1754. https://doi.org/10.1016/j.clnu.2020.09.045
- **R29** ✅ Heung, M., & Mueller, B. A. (2018). Prevention of hypophosphatemia during continuous renal replacement therapy—An overlooked problem. *Seminars in Dialysis*, *31*(3), 213–218. https://doi.org/10.1111/sdi.12677
- **R30** ✅ Thompson Bastin, M. L., Adams, P. M., Nerusu, S., Morris, P. E., Mayer, K. P., & Neyra, J. A. (2022). Association of phosphate containing solutions with incident hypophosphatemia in critically ill patients requiring continuous renal replacement therapy. *Blood Purification*, *51*(2), 122–129. https://doi.org/10.1159/000514418
- **R31** ✅ Jin, L., Zhou, Z., Xu, Q., Wang, F., Chen, K., Huang, X., Yang, M., He, F., Peng, Z., Liu, Z., Wen, D., Tang, Y., Feng, P., & Zhang, L. (2026). Phosphate-containing versus phosphate-free replacement solution in critically ill patients requiring continuous renal replacement therapy: A randomized controlled trial. *Renal Failure*, *48*(1), 2741989. https://doi.org/10.1080/0886022X.2026.2741989
- **R32** ✅ Chan, G., Fisher, C., Baldwin, I. C., Warrillow, S. J., Chaba, A., Bellomo, R., & Serpa Neto, A. (2026). Phoxilium® as a phosphate-sparing solution for continuous renal replacement therapy in paracetamol-induced acute liver failure. *Blood Purification*, *55*(1), 13–25. https://doi.org/10.1159/000548502
- **R33** ✅ Lan, S.-H., Lai, C.-C., Chang, S.-P., Lu, L.-C., Hung, S.-H., & Lin, W.-T. (2022). Accelerated-strategy renal replacement therapy for critically ill patients: A systematic review and meta-analysis. *Medicine*, *101*(27), e29747. https://doi.org/10.1097/MD.0000000000029747
- **R34** ✅ da Silva, J. S. V., Seres, D. S., Sabino, K., Adams, S. C., Berdahl, G. J., Citty, S. W., Cober, M. P., Evans, D. C., Greaves, J. R., Gura, K. M., Michalski, A., Plogsted, S., Sacks, G. S., Tucker, A. M., Worthington, P., Walker, R. N., & Ayers, P. (2020). ASPEN consensus recommendations for refeeding syndrome. *Nutrition in Clinical Practice*, *35*(2), 178–195. https://doi.org/10.1002/ncp.10474
- **R35** ✅ Matthews-Rensch, K., Blackwood, K., Lawlis, D., Breik, L., McLean, C., Nguyen, T., Phillips, S., Small, K., Stewart, T., Thatcher, A., Venkat, L., Brodie, E., Cleeve, B., Diamond, L., Ng, M. Y., Small, A., Viner Smith, E., & Asrani, V. (2025). The Australasian Society of Parenteral and Enteral Nutrition: Consensus statements on refeeding syndrome. *Nutrition & Dietetics*, *82*(2), 128–142. https://doi.org/10.1111/1747-0080.70003
- **R36** ✅ Doig, G. S., Simpson, F., Heighes, P. T., Bellomo, R., Chesher, D., Caterson, I. D., Reade, M. C., & Harrigan, P. W. J. (2015). Restricted versus continued standard caloric intake during the management of refeeding syndrome in critically ill adults: A randomised, parallel-group, multicentre, single-blind controlled trial. *The Lancet Respiratory Medicine*, *3*(12), 943–952. https://doi.org/10.1016/S2213-2600(15)00418-X
- **R37** ✅ Umpierrez, G. E., Davis, G. M., ElSayed, N. A., Fadini, G. P., Galindo, R. J., Hirsch, I. B., Klonoff, D. C., McCoy, R. G., Misra, S., Gabbay, R. A., Bannuru, R. R., & Dhatariya, K. K. (2024). Hyperglycemic crises in adults with diabetes: A consensus report. *Diabetes Care*, *47*(8), 1257–1275. https://doi.org/10.2337/dci24-0032
- **R38** ✅ Kraft, M. D., Btaiche, I. F., Sacks, G. S., & Kudsk, K. A. (2005). Treatment of electrolyte disorders in adult patients in the intensive care unit. *American Journal of Health-System Pharmacy*, *62*(16), 1663–1682. https://doi.org/10.2146/ajhp040300
- **R39** ✅ van Londen, M., Aarts, B. M., Deetman, P. E., van der Weijden, J., Eisenga, M. F., Navis, G., Bakker, S. J. L., & de Borst, M. H. (2017). Post-transplant hypophosphatemia and the risk of death-censored graft failure and mortality after kidney transplantation. *Clinical Journal of the American Society of Nephrology*, *12*(8), 1301–1310. https://doi.org/10.2215/CJN.10270916
- **R40** ✅ Jeon, H. J., Kim, Y. C., Park, S., Kim, C. T., Ha, J., Han, D. J., Oh, J., Lim, C. S., Jung, I. M., Ahn, C., Kim, Y. S., Lee, J. P., & Kim, Y. H. (2017). Association of serum phosphorus concentration with mortality and graft failure among kidney transplant recipients. *Clinical Journal of the American Society of Nephrology*, *12*(4), 653–662. https://doi.org/10.2215/CJN.07090716
- **R41** ✅ Torregrosa, J.-V., Ferreira, A. C., Cucchiari, D., & Ferreira, A. (2021). Bone mineral disease after kidney transplantation. *Calcified Tissue International*, *108*(4), 551–560. https://doi.org/10.1007/s00223-021-00837-0
- **R42** ✅ Chung, T.-L., Chen, N.-C., & Chen, C.-L. (2019). Severe hypophosphatemia induced by denosumab in a patient with osteomalacia and tenofovir disoproxil fumarate-related acquired Fanconi syndrome. *Osteoporosis International*, *30*(2), 519–523. https://doi.org/10.1007/s00198-018-4679-2
- **R43** ✅ Petrakis, V., Themelidis, D., Panopoulou, M., Kriki, P., Valsamaki, P. N., Papazoglou, D., & Panagopoulos, P. (2026). Never too late: A case report of severe Fanconi syndrome developing after more than a decade of silent tenofovir disoproxil fumarate exposure. *Reports*, *9*(3), 244. https://doi.org/10.3390/reports9030244

Optional (cite only if used): Böckmann & Haffner (2025), *Calcified Tissue International*, 116(1), 66, https://doi.org/10.1007/s00223-025-01374-w (XLH review); Leypoldt et al. (2024), *Blood Purification*, 53(1), 40–48, https://doi.org/10.1159/000533322 (CRRT phosphate mass-balance model — mechanistic).

---

## I. Open items for Dr. Rivero (decide or verify before build)

**Clinical decisions**
1. Severity convention for the site (mild 2.0–2.5 / moderate 1.0–1.9 / severe < 1.0 mg/dL) — adopt as house convention? And should `calc-electrolyte-repletion.html` relabel its bands as dosing bands?
2. Early post-transplant hypophosphatemia: house stance on repleting mild, asymptomatic values.
3. ~~Patient tab~~ — **resolved Nov 30 2026: adopted inside the same guide (dual-mode, §K).** Still open: confirm the paired-sample collection steps in §K.5 match your laboratories' instructions.

**Philippine availability (owner knowledge)**
4. Ga-68-DOTATATE PET/CT centers; FGF23 testing (send-out lab, assay type, turnaround).
5. Burosumab: FDA Philippines registration and access route.
6. Phosphate-containing CRRT solutions stocked in your ICUs; IV sodium and potassium phosphate products; oral phosphate preparations (check Dosis).
7. Whether TDF remains first-line in current DOH hepatitis B and HIV programs.

**Full-text checks before writing (cut if not confirmable)**
8. ADA/EASD 2024 consensus wording on phosphate in DKA (R37).
9. Thresholds "FEPO₄ > 5%" and "24-hour urine phosphate > 100 mg/day" (R9, R2); exact body-phosphate distribution percentages (R9, R3); symptom list of severe hypophosphatemia.
10. Conventional-therapy doses (R15, R2), XLH grading vocabulary (R15), follow-up after TIO resection, role of venous sampling (R2, R3).
11. HHRH "no calcitriol" rule (R18, R20).
12. KDIGO 2026 statement on phosphate after FCM (already quoted in two calculators — confirm wording and grade).
13. Spurious hypophosphatemia causes (laboratory source).

---

## K. Patients & Families tab (adopted Nov 30 2026)

**Decision: a second tab in this same guide (dual-mode), not a separate guide.** Reasons recorded:
- Most people who read about low phosphate are not TIO patients. They are kidney transplant recipients, people who had an iron infusion, families of ICU patients, and people on tenofovir. These are groups the site already serves.
- **Safety.** A patient with CKD or on dialysis who reads "low phosphate is dangerous" may start eating more phosphate on their own. That is usually the wrong move for them. Only a patient tab written for that reader can say clearly, in four languages, "If you have kidney disease or are on dialysis, do not add phosphate foods or pills unless your doctor tells you to."
- It keeps one URL, one reference list and one image set, which matches how the site's other dual-audience guides are built.

**What this changes (now binding; see §B):**
- Slug drops `-clinician` → `guides/hypophosphatemia-phosphate-wasting.html` (verified free Nov 30 2026). Canonical and OG URLs follow.
- Scaffold: dual-mode template `anemia-management.html` (canonical wiring for vignette scoped to `mode-patient`) instead of the single-mode scaffold. Remove `single-mode` from `<body>`; per-guide keys `wgmr-hypophosphatemia-phosphate-wasting-mode` / `-lang`; pre-paint restore snippet; **run** `patch_mode_restore.py` (and `patch_clinician_lang_lock.py` if lang pills are present).
- Patient content needs four sibling spans (en, tl, ceb, kap); the clinician tab stays English-only. Kapampangan may mix in Tagalog or English glosses.
- Hero: vignette 001 shows on the patient tab only (`<figure class="hero-figure mode-patient">`); the clinician hero keeps the Evidence Scorecard, Summary and clinical-abstract template.
- Reading time and translation effort roughly double for the patient sections; budget for it.

**Patient tab outline (grade ~6 reading level, POD voice adapted for families; ids `p-…`):**
1. `p-what` — "Phosphate: the spark inside every cell." Plain picture (a phone battery that powers muscles and breathing) → where the picture stops being true → bone stores most of it; blood holds only a little.
2. `p-why-low` — "Three reasons phosphate drops": it moves into cells (after a long time without food, during some hospital treatments), not enough comes in, or the kidneys let too much out.
3. `p-who` — Who should know about this: after a kidney transplant; after certain iron infusions; in the ICU or on CRRT; on tenofovir for hepatitis B or HIV; rarely, an inherited condition or a small tumor that makes a hormone.
4. `p-signs` — Weakness, bone or hip pain, trouble climbing stairs, broken bones from small falls; in hospital, weakness of the breathing muscles.
5. `p-tests` — "Why your doctor asks for blood and urine at the same time": what a paired fasting sample is and how to give it (no breakfast, second urine of the morning, both on the same visit).
6. `p-iron` — "If you get an iron infusion": ask the name of the iron; tell your doctor about new bone pain or weakness in the weeks after; ask whether phosphate should be checked before another dose.
7. `p-bone` — "Before you start a bone-strengthening medicine": ask whether your phosphate, alkaline phosphatase and vitamin D were checked.
8. `p-food` — **`.alert-red` safety box**: "If you have kidney disease or are on dialysis, do not add phosphate foods, drinks or supplements on your own. Most people with kidney disease need less phosphate, not more." Then, for people without kidney disease who were told to raise phosphate, a few everyday Filipino foods, with "follow your doctor's or dietitian's plan." Link `phosphorus-ckd.html`.
9. `p-faq` — Is low phosphate dangerous? Can it come back? Will I need pills for life? Is it cancer? (Answer that the tumor in TIO is usually not cancer, with the honest caveat that this is decided by the doctors who remove and test it.)

**Patient images (required, P1–P2):** P01 `p01-three-reasons`, P02 `p02-paired-sample-steps`, P03 `p03-kidney-disease-phosphate-warning` — full prompts in `image-prompts-hypophosphatemia-phosphate-wasting.md`. Each gets a four-language `fig-desc`; on-image text stays English (short labels only), as in the novel-regulators set.

**Patient-tab copy rules:** POD voice for families — "you," "your doctor," short sentences, plain word first; one bolded take-home line per section (e.g., **"If you have kidney disease, never add phosphate on your own."**); a named Filipino family in one short story (e.g., Aling Rosa's son after his kidney transplant) with illustrative values only; warm and never alarming. Patient tab Evidence: certainty in plain words, no grades or trial names.

**Patient-tab FAQ answers (draft lines to translate):** "Is low phosphate dangerous?" — Mild low phosphate often causes no symptoms. Very low levels can weaken muscles, including the breathing muscles, which is why hospitals check it. · "Will I need pills for life?" — It depends on the cause. If the cause is removed — a medicine stopped, a tumor taken out, eating restored — many people stop needing them. · "Is it cancer?" — The rare tumor that causes this is usually not cancer, and removing it often cures the problem. Your doctors decide this from the tests on the tumor.

**Evidence rules on the patient tab:** translate certainty into plain words ("this has been tested in large trials" / "this comes from a few patients"); no trial names or grades in the running text; numbers only where they help ("about 3 in 4 people" for the iron trial).

---

## J. Build checklist (in order)
1. Resolve §I items 1, 8–13 (cut what cannot be verified).
2. Extract or mirror the TmP/GFR core (§E.1); write `tools/test_hypophos_calc.cjs`; all fixtures pass.
3. Author the guide from the `anemia-management.html` dual-mode scaffold; write the Clinicians tab in the POD voice, then the Patients & Families tab (English first, then TL/CEB/KAP); abstracts last.
4. Author `calc-hypophosphatemia-workup.html`.
5. Write `refs.json` from §H; run `/setup-guide` Part B for both files, including the dual-mode steps in §B.1.
6. Wire: `guides/index.html` (nephrology section, `bone` icon), `related_guides.json` both ways, `calculators.html`, calc cards in `novel-regulators-…`, workbench and `unlocking-urine-electrolytes-clinician.html`.
7. Gates: APA N/N, acronyms N/N, Evidence Scorecard, hero Summary, WCAG light + dark, figures with `.fig-desc`.
8. Image prompt pack is written (`~/Downloads/Hypophosphatemia/images/image-prompts-hypophosphatemia-phosphate-wasting.md`, handed to Codex); after images arrive, process, wire with four-language `fig-desc` on patient figures, and audit.
9. Feature branch only; push to `main` after Dr. Rivero's sign-off.
