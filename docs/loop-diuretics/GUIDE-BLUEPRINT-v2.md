# Loop Diuretics: How the Water Pill Works, and Why It Stops: RenalCareMatters Guide

## Blueprint v2.0 (final build specification)

**Title (H1):** Loop Diuretics: How the Water Pill Works, and Why It Stops
**Subtitle (patient):** Furosemide is really a salt pill. Where it works in the kidney, what a dose day looks like, why salty food cancels it, and what your doctor checks when it stops working.
**Subtitle (clinician):** The thick ascending limb (TAL) from the classic NKCC2 model to the 2026 three-cell-type view, the pharmacology that decides whether the drug reaches its target, diuretic resistance in chronic kidney disease (CKD) and heart failure, and natriuresis-guided decongestion under the 2026 ESC guidelines.
**Slug:** `guides/loop-diuretics.html` · canonical `https://renalcarematters.com/guides/loop-diuretics`
**Category:** Medicines, Supplements & Kidney Safety (`data-section="medicines"`, rose `#9d174d`) · tile icon `pill`
**Shape:** dual-mode (Patients & Families · Clinicians); patient mode in EN/TL/CEB/KAP; clinician mode English only
**Mode keys:** `wgmr-loopdiuretics-mode`, `wgmr-loopdiuretics-lang` · CSS prefix `ld-`
**Version:** 2.0 · evidence search date November 30, 2026
**Status:** Built to the medical teaching standard and the POD voice. The ⚑ items were resolved on November 30, 2026 (Section 11). Review copy first in `~/Downloads/Loop Diuretics/review/`; nothing goes live before approval.

---

## 0. Where this blueprint came from, and what it adds

No blueprint was attached to the request (the only blueprint in the uploads is the 2026 physiology-course blueprint). This version is written from the request and the *Kidney International* December 2026 packet (Vol. 110, No. 6), then brought up to date against PubMed and the ESC guidelines published on August 28, 2026.

| # | Brief | Blueprint v2.0 | Why |
|---|---|---|---|
| 1 | "The site has no diuretic guide at all" | A stand-alone dual-mode guide on loop diuretics, linked from heart-failure-ckd, nephrotic-syndrome, sodium-salt-reduction-ckd and the physiology course Module 5 | The most-prescribed kidney drug had no page |
| 2 | "The Ellison review gives the mechanism" | Ellison, Edwards & Bachmann 2026 [R1] is the mechanism spine: classic Greger–Schlatter model, then the three revisions (luminal sodium never reaches a "static head"; transport efficiency below what was assumed; three TAL cell types plus macula densa). Every revision is labeled with its evidence type (mostly mouse and modeling) | New biology taught honestly: what it changes now (understanding) and what it does not (orders) |
| 3 | "Diuretic resistance in CKD and heart failure" | Mechanism-to-fix table (intake, absorption, delivery, braking, distal adaptation, neurohormones, drugs) [R2–R8]; CKD and nephrotic specifics [R5, R6, R8]; decompensated heart failure trials DOSE, ADVOR, CLOROTIC, 3T, DAPA-RESIST, EMPULSE, DICTATE-AHF, PUSH-AHF, ENACT-HF [R13–R24] | The clinical half of the request, with absolute numbers |
| 4 | "A spot urine sodium response calculator" | **New tool:** `calc-loop-diuretic-response.html`: the Testani natriuretic response prediction equation [R25], externally validated in 638 administrations [R26], plus the ESC 2026 2-hour sodium and 6-hour urine-output checks [R10] | Turns the trials into a bedside decision |
| 5 | "Latest research and recommendations" | 2026 ESC heart failure guidelines (Class I A for IV loop diuretics; IIa B1 for acetazolamide or hydrochlorothiazide add-on; IIb B1 for urinary sodium–guided therapy) [R10] and the 2026 ESC/ERA cardiovascular disease and CKD guidelines (IIa B1 acetazolamide upfront when eGFR ≥20; IIa B1 assess diuretic response; IIb B1 thiazide upfront) [R11]; 2025 EJHF urinary sodium consensus [R30]; 2025 CKD diuretics review [R8] | Grades quoted in the ESC's own vocabulary, never converted |
| 6 | "Calculators, explainer videos" | One new calculator; links to `calc-fst` (furosemide stress test), `calc-egfr-ckd-epi`, `calc-fena-feurea`, `calc-urine-output-fluid-balance`, `calc-fluid-overload`, `calc-sodium-intake`; explainer video scoped (Section 6) | Tools where the learner makes a decision |
| 7 | — | Philippine context: furosemide is the loop diuretic most widely registered; the Drug Index lists one registration each for bumetanide, metolazone and acetazolamide and none for torsemide (checked November 30, 2026); local sodium sources (patis, toyo, bagoong, tuyo, instant noodles) | The plan has to work with what is on the shelf |
| 8 | — | Image plan: hero, 10 teaching figures, two share cards, tile; GPT prompts and a Codex handoff (`IMAGE-PROMPTS.md`, `CODEX-HANDOFF.md`) | Images built to teach |

---

## 1. Purpose and voice

**Purpose.** Teach one causal chain, repeated in both tabs:

> fluid builds up because the kidney keeps too much salt (heart failure, CKD, nephrotic syndrome, cirrhosis) → a loop diuretic must travel in the blood bound to albumin, be pumped into the tubule by the proximal tubule, and reach the TAL from the urine side → it blocks NKCC2, so about a fifth of filtered sodium (and with it water) is no longer reclaimed, and calcium and magnesium lose their driving voltage → for a few hours the urine is salty and plentiful → then the kidney pushes back (post-dose sodium retention, braking, a larger distal tubule) and salty food refills the tank → resistance is the sum of those pushes → the cure is physiologic: enough drug reaching the tubule, often enough, with less salt in, and a second nephron segment blocked when the first is not enough → measure the response in hours with a spot urine sodium, not in days with a weighing scale.

**Voice (POD, `tools/nursing/VOICE.md`).** Talk to the reader ("you"); short declarative sentences; plain picture first, then "The picture has a limit."; causal chains; tables that turn mechanism into what you see at the bedside; one bolded rule per section (`.key-rule`); Filipino named cases; evidence sentences name design and size and what they do not show; absolute numbers beside relative ones; surrogates labeled (weight loss, natriuresis, urine output are surrogates; death and rehospitalization are outcomes); warm, steady, never alarmist.

**Medical teaching standard.** Intuition → physiology → evidence → application in every clinician section; verbs matched to evidence ("increased natriuresis" for PUSH-AHF's randomized surrogate; "no difference in death or rehospitalization" stated with it; animal and model data labeled "in rats," "in mice," "in models"); disagreement shown (thiazide vs acetazolamide vs SGLT2 inhibitor as the second drug; whether urinary albumin binding matters in nephrotic syndrome [R6]); ESC grades quoted as ESC writes them.

---

## 2. Page architecture

| Part | Specification |
|---|---|
| Shell | `tools/loopdiuretics/build_guide.py`, copied from the CAKUT/ANCA generator; guide CSS in the second `<style>` (prefix `ld-`), dark rules as `[data-theme~="dark"]` only |
| Hero, patient | Tag "Medicines and Your Kidneys"; H1; subtitle; circular vignette (`figure.hero-figure.mode-patient`) once the image exists |
| Hero, clinician | Evidence Scorecard (right), Summary abstract (≤130 words), `<template class="clinical-abstract">` (350–600 words) |
| Shared at top | Red "Get help now" box: breathless lying flat, chest pain, fainting, no urine for a day, confusion; amber "Call your doctor today" box: dizziness on standing, vomiting or diarrhea while on the pill, weight up by the amount your team told you, muscle cramps with weakness |
| Patient sections | 11 (Section 3) |
| Clinician sections | 12 (Section 4) |
| Calculators | **`calc-loop-diuretic-response` (new)**, `calc-fst`, `calc-egfr-ckd-epi`, `calc-fena-feurea`, `calc-urine-output-fluid-balance`, `calc-fluid-overload`, `calc-sodium-intake` |
| Tail | Atlas links (auto) → Glossary → References (APA 7) → dr-card → related guides → footer |
| Figures | Rendered only when the image file exists |
| Audits | APA, acronym, Evidence Scorecard, hero abstract must pass |

---

## 3. Patients & Families tab (EN/TL/CEB/KAP)

No doses, no targets, no salt numbers: "the amount your doctor gives you" whenever a number would be individual. Drug names stay in English (furosemide, bumetanide, torsemide); "water pill" is glossed once in each language.

| id | Title | Content brief | Figure |
|---|---|---|---|
| `p-what` | What a loop diuretic is | Furosemide and its relatives. "Water pill" is the common name, but the pill makes the kidney let go of **salt**, and water follows salt. Plain picture: the kidney has a busy salt pump in a U-shaped tube (the loop); the pill switches the pump off for a few hours. **The limit:** a switch you flip once; the kidney is alive and pushes back, which is why the pill can seem to stop working. Rule: **A water pill is a salt pill; the water only follows.** | F1 |
| `p-where` | Where it works | Each kidney has about a million tiny tubes; each has a U-turn; the climbing part of the U (the thick ascending limb) pumps salt out but lets no water through. The pill must reach the pump from inside the tube, so the kidney itself has to deliver it into the urine. Weak kidneys deliver less, which is why people with kidney disease often need more. | F2 |
| `p-why` | Why your doctor prescribed it | Swelling of legs, belly or lungs from heart failure, kidney disease, nephrotic syndrome or liver disease; breathlessness from fluid; sometimes high potassium or high blood pressure in advanced kidney disease. It relieves fluid; it does not "clean" the kidneys, cure the disease or melt fat. | — |
| `p-day` | What a dose day looks like | Urine increases within an hour of a tablet (minutes after an injection) and most of the effect is over in about six hours. Take it at the times your doctor set, usually morning and early afternoon, not at bedtime. Plan bathroom access for travel, church, the market; do not skip doses because you are going out without asking your team how to move the time. | F6 |
| `p-salt` | Salt can cancel the pill | After the pill wears off, the kidney holds salt tightly; a salty meal then refills what the pill removed. Common sources: patis, toyo, bagoong, tuyo and daing, instant noodles, canned meats, chips, seasoning packets, bread. Use the salt allowance your team gives you. Rule: **The pill opens the drain; salt keeps filling the sink.** | F6 |
| `p-stop` | When it stops working | Five plain reasons: doses missed or salt high; a swollen gut absorbs less of a tablet; weak kidneys deliver less pill into the urine; the next part of the tube grows and grabs the salt; the body's salt-saving hormones push back. What doctors do: check the reasons first, give it by vein or at a higher dose, give it twice a day, add a second kind of diuretic, and test the urine. | F7 |
| `p-urine` | The two-hour urine test | Why the nurse asks for a urine sample about two hours after an injection: the salt in that urine shows within hours whether the dose is working, much faster than waiting for tomorrow's weight. A low result means the dose is changed today, not tomorrow. | — |
| `p-safety` | Side effects and warning signs | Dizziness when standing, very dry mouth, little urine (too much fluid removed); muscle cramps or weakness, a fluttering heart (low potassium or magnesium); gout flares; ringing ears or hearing change with very large injected doses. Pain relievers such as ibuprofen, naproxen and mefenamic acid weaken the pill and strain the kidneys: ask first. Sick days: if you are vomiting, have diarrhea or cannot eat or drink, call your team the same day; some people are told to pause the pill, but that decision is theirs. Blood tests for kidney function and potassium are part of the plan. | F10 |
| `p-track` | Keep a daily record | Weigh yourself every morning after urinating, before breakfast, same clothes, same scale; note swelling, breathing at night, how much you urinate, and missed doses. Bring the record to every visit. Call when your weight rises by the amount your team told you, or when breathing gets worse. | F9 |
| `p-questions` | Questions to ask your doctor | Printable tick list: why am I taking it; what time should I take it; what is my weight-gain warning number; how much salt and fluid; what do I do on a sick day; which pain relievers are safe; when are my next blood tests. | — |
| `p-faq` | Q&A | Will it damage my kidneys? Why did my creatinine go up? Can I drink lots of water to help? Can I skip it when I go out? I am on dialysis and still pass urine: should I keep taking it? Is it the same as boiled corn silk or other herbal "pampaihi"? | — |

---

## 4. Clinicians tab (English)

### 4.1 Hero Summary (final text; ≤130 words)

> **Mechanism.** Loop diuretics block the sodium-potassium-2-chloride cotransporter (NKCC2) in the thick ascending limb (TAL), which reabsorbs about 20% of filtered sodium and powers calcium and magnesium uptake; the drug must be secreted into the tubule to act.
> **Resistance.** In chronic kidney disease (CKD) and heart failure, reduced delivery, post-dose sodium retention, distal adaptation and dietary sodium blunt the response.
> **Practice.** Measure the response early: a 2-hour spot urine sodium ≥70 mmol/L or urine output ≥100 mL/h; if lower, double the dose or add acetazolamide or hydrochlorothiazide (ESC 2026). These strategies increase natriuresis and decongestion; none has yet reduced death or rehospitalization.

### 4.2 Evidence Scorecard

| `.v` | `.l` |
|---|---|
| `20%` | Filtered sodium reabsorbed in the thick ascending limb, plus 60–70% of filtered magnesium (Ellison 2026) |
| `≥70` `<span class="u">mmol/L</span>` | 2-hour spot urine sodium that marks an adequate loop diuretic response (ESC 2026) |
| `42%` | Successful decongestion with acetazolamide vs 30.5% placebo; death or readmission unchanged (ADVOR) |
| `0.95` | AUC of a spot-urine equation for a poor 6-hour natriuretic response in 50 patients (Testani 2016) |

`.ov-src`: `ESC 2026 heart failure · ESC/ERA 2026 CVD–CKD` · `.ov-foot` → `#md-evidence`

### 4.3 Section specifications

**`md-overview` · The job, and a case.** Case "Anasarca on the ward" (fictional, illustrative values, not targets): Ramon Villanueva, 68, retired jeepney driver from Malolos, Bulacan; type 2 diabetes, heart failure with preserved ejection fraction, CKD G4 (eGFR 26 mL/min/1.73 m²), urine albumin-to-creatinine ratio 900 mg/g. On oral furosemide twice daily for two years; eats tuyo and instant noodles most days. Admitted with orthopnea, scrotal and leg edema, weight up 6 kg in three weeks. Given IV furosemide at twice his home oral dose. Two hours later: spot urine sodium 48 mmol/L, urine creatinine 52 mg/dL; serum creatinine 2.6 mg/dL. The calculator predicts about 10 mmol of sodium over 6 hours (poor response; height 165 cm, weight 78 kg). Questions: why so little; what should change before the night shift? The job in two sentences: get enough drug into the tubule often enough and keep sodium intake below output; prove it in hours with the urine, not in days with the scale. Rule: **Ask "did the urine get salty?" before you ask "did he lose weight?"**

**`md-tal` · The thick ascending limb: the classic model and why the drug works there.** Plain picture: a salt pump in a waterproof pipe; limit: the pipe also sets the medullary gradient and the urine's dilution, and the pump's voltage carries calcium and magnesium. Chain [R1]: TAL reabsorbs ~20% of filtered Na⁺, K⁺, Cl⁻, ~20% of filtered Ca²⁺ and 60–70% of filtered Mg²⁺; nearly water-impermeable, so it dilutes tubular fluid and builds the medullary interstitial gradient. Apical NKCC2 (SLC12A1, 1 Na⁺ : 1 K⁺ : 2 Cl⁻) driven by basolateral Na⁺/K⁺-ATPase; K⁺ recycles through apical ROMK; Cl⁻ exits via ClC-Kb (with barttin); the result is a lumen-positive voltage that drives paracellular Na⁺ (claudin 10b) and Ca²⁺/Mg²⁺ (claudins 16 and 19). NKCC2 has A, B and F isoforms; the macula densa uses NKCC2 to sense chloride for tubuloglomerular feedback and renin release. Consequences of blocking NKCC2 (table "what the drug does → what you see"): natriuresis and diuresis; loss of both concentrating and diluting capacity; calciuria and magnesiuria (voltage lost); kaliuresis (distal delivery plus aldosterone); renin release through the macula densa. Human genetics as proof: Bartter syndromes (NKCC2, ROMK, ClC-Kb, barttin), familial hypomagnesemia with hypercalciuria and nephrocalcinosis (claudins 16/19), HELIX syndrome (claudin 10) [R1]. Rule: **Block one transporter and you change five things: salt, water, potassium, calcium and magnesium.** Figure F2; F1 for the nephron map.

**`md-new` · The 2026 view of the TAL: what changed, and what it means.** Three revisions in Ellison, Edwards & Bachmann [R1], each labeled: (1) luminal sodium falls along the whole TAL and approaches, but does not reach, a limiting "static head" (micropuncture in rats: end-TAL sodium as low as ~25 mM; models 30–70 mM); (2) net efficiency of sodium transport may be lower than the classic ~1.7, with paracellular sodium back-leak in the cortical TAL (models); (3) three cell types plus macula densa: TAL-α (apical ROMK, claudin 10b; salt and concentration genes, SPAK, prostaglandin E2 receptor), TAL-β (basolateral Kir4.1, no apical ROMK, ringed by claudin 16/19; parathyroid hormone receptor and calcium-sensing receptor; divalent cation transport), TAL-γ (inner stripe only; Kir4.1, claudin 10b; likely potassium absorption) (mouse immunofluorescence, single-nucleus RNA sequencing and function; conserved gene expression in human kidney). Regulation: only 3–5% of NKCC2 sits in the apical membrane at rest; cyclic AMP hormones insert more; WNK–SPAK/OSR1 phosphorylation; calcineurin dephosphorylates NKCC2, so calcineurin inhibitors **may** stimulate TAL transport (a hypothesis relevant to transplant hypertension) [R1]. Uromodulin and epidermal growth factor, both TAL products, as kidney-disease biomarkers [R1]. What changes now: understanding, not orders. Rule: **New cell biology gives reasons to think, not reasons to change a prescription.** Figure F3.

**`md-pk` · Getting the drug to its target.** Plain picture: a key that must be posted to the lock through the proximal tubule; limit: the mailbox can be crowded. Chain [R3, R4, R6, R8]: loop diuretics are >90% bound to albumin, so little is filtered; they reach the lumen by organic anion transporter (OAT1/OAT3) secretion in the proximal tubule; they act from the luminal side. Dose–response is sigmoid with a threshold and a ceiling; below threshold nothing happens, above the ceiling only toxicity rises. In CKD, retained organic anions compete for secretion and fewer nephrons share the dose, so the curve shifts right; in heart failure and nephrotic syndrome the maximal response falls [R2, R5, R6]. Oral furosemide bioavailability averages about half with wide variation; bumetanide and torsemide are absorbed more completely [R3, R4]. Short half-lives mean the response is over within about 6 hours, leaving the rest of the day for sodium retention. Approximate equivalence for orientation, never as a conversion order: oral furosemide 40 mg ≈ bumetanide 1 mg ≈ torsemide 20 mg; IV furosemide is about twice as potent as oral. Evidence: bolus vs continuous infusion, and 2.5× vs 1× the home dose, made no significant difference to symptoms or creatinine in DOSE (308 patients); high dose gave more diuresis with transient creatinine rises [R13]. Torsemide vs furosemide after discharge: 1-year mortality 26.1% vs 26.2% (TRANSFORM-HF, open-label; crossover and loss to follow-up limit it) [R27]. Rule: **If no drug reaches the lumen, no dose is high enough; if it reaches it, the dose only has to cross the threshold.** Figures F4, F5.

**`md-resist` · Why loop diuretics stop working.** Definition: failure to achieve the intended natriuresis despite an adequate dose; operationally, ESC 2026's thresholds [R10]. Table "cause → mechanism → what you see → what helps" [R2, R4, R5, R6, R7, R8]: (1) intake and adherence (salt, missed doses); (2) absorption (gut wall edema; oral furosemide's variable bioavailability); (3) delivery (low GFR, OAT competition, hypoalbuminemia raising volume of distribution); (4) post-diuretic sodium retention (short action, once-daily dosing); (5) braking (within-dose tolerance from volume contraction, renin–angiotensin–aldosterone and sympathetic activation); (6) distal adaptation (in rats, chronic furosemide nearly doubled the fractional volume of distal convoluted tubule cells [R7]; in nephrotic syndrome urinary plasmin may activate the epithelial sodium channel, ENaC [R5]); (7) drugs (non-steroidal anti-inflammatory drugs). Disease specifics: CKD [R6, R8], nephrotic syndrome (whether urinary albumin binds the drug enough to matter is disputed; albumin infusion is not a routine fix [R6]), heart failure [R2, R9]. Rule: **Diuretic resistance is a diagnosis of causes; name the cause before you add a drug.** Figure F7.

**`md-measure` · Measuring the response in hours.** Weight and fluid balance are delayed and often inaccurate [R25]. Spot urine sodium about 2 hours after an IV loop diuretic: ESC 2026 counts ≥70 mmol/L (or urine output ≥100 mL/h over the first 6 hours) as adequate [R10]; consensus document [R30]. The natriuretic response prediction equation: predicted 6-hour Na⁺ output = eGFR × (BSA/1.73) × (serum creatinine / urine creatinine) × 60 × 2.5 × urine Na⁺/1000 [R25]; derived from physiology, validated in 50 patients after IV bumetanide (r = 0.91; area under the curve 0.95 for <50 mmol) and externally in 638 administrations (areas under the curve ≥0.90), with a nurse-driven pathway that increased daily urine output from 1.8 to 3.0 L in a pre–post comparison (not randomized) [R26]. Thresholds: <50 mmol poor (twice-daily dosing would not offset a ~130 mmol/day hospital diet), <100 suboptimal, >150 excellent [R25]. Limits: incomplete bladder emptying; oral dosing and furosemide timing not validated; not validated in CKD without heart failure, nephrotic syndrome or cirrhosis. In acute kidney injury the furosemide stress test is a different question (prognosis of tubular function): <200 mL urine in 2 hours after 1.0–1.5 mg/kg predicted progression to stage 3 (sensitivity 87.1%, specificity 84.1%; 77 patients) [R29]; link `calc-fst`. Calculator card. Rule: **Two hours and one urine sample tell you more than tomorrow's weight.** Figure F8.

**`md-step` · Stepped decongestion in decompensated heart failure (ESC 2026).** Algorithm text quoted from the guideline [R10]: diuretic-naive patients "usually respond well to 40 mg of i.v. furosemide or equivalent"; on chronic oral therapy, "i.v. doses of two times the patient's usual oral diuretic dose should be considered"; adequate response "uNa⁺ ≥70 mEq/L at 2 h or … urine output ≥100 mL/h during the first 6 h"; if insufficient, "the loop diuretic i.v. dose can be doubled and/or a non-loop diuretic added": acetazolamide 500 mg IV once daily or hydrochlorothiazide 25/50/100 mg daily for eGFR >50 / 20–50 / <20, and acetazolamide "might be preferable in more advanced CKD"; highest daily IV dose generally furosemide 600 mg, up to 1,000 mg in severely impaired kidney function. Grades: IV loop diuretics Class I, Level A; acetazolamide or hydrochlorothiazide add-on IIa, B1; urinary sodium–guided therapy IIb, B1; in-hospital SGLT2 inhibitor after stabilization I, B1; ultrafiltration IIb, C in advanced heart failure [R10]. ESC/ERA 2026 for heart failure with CKD: upfront acetazolamide with adequately dosed IV loop diuretic IIa, B1 when eGFR ≥20 on chronic loop therapy; assess diuretic response IIa, B1; upfront thiazide IIb, B1 [R11]. Trials, absolute numbers: PUSH-AHF (310; spot sodium <70 → intensify): 24-hour natriuresis 409 vs 345 mmol; death or HF rehospitalization 31% vs 31% at 180 days [R21]; ENACT-HF (401, 29 centers, non-randomized two-phase): day-1 natriuresis 282 vs 174 mmol, stay 5.8 vs 7.0 days [R22]; meta-analysis 933 patients: more natriuresis and diuresis, less creatinine doubling, no outcome signal [R24]; ADVOR (519): successful decongestion 42.2% vs 30.5%, death or HF readmission 29.7% vs 27.8% [R14]; CLOROTIC (230, mean age 83, stopped early): weight 2.3 vs 1.5 kg at 72 h, dyspnea unchanged, kidney function impairment 46.5% vs 17.2% [R15]; 3T (60 with established resistance): metolazone, IV chlorothiazide and tolvaptan gave similar weight loss [R16]; DAPA-RESIST: dapagliflozin not more effective than metolazone, less biochemical upset [R17]; EMPULSE: clinical benefit win ratio 1.36 [R18]; DICTATE-AHF (240): diuretic efficiency not significantly different, lower loop doses and higher 24-hour natriuresis [R19]; empagliflozin natriuresis without potassium wasting in a mechanistic crossover [R20]. Disagreement shown: which second drug (no head-to-head outcome trial). Rule: **Escalate by the urine, not by the calendar; and remember that every trial here improved a surrogate, not survival.** Figure F8.

**`md-kidney` · Creatinine during decongestion.** In PUSH-AHF, eGFR fell more with natriuresis-guided therapy in the first 3 days (−11.0 vs −6.9 mL/min/1.73 m²), the difference shrank by discharge, and worsening kidney function was not associated with worse outcomes; benefit on death or rehospitalization was greater at lower baseline eGFR (interaction analysis, hypothesis-generating) [R23]. ESC 2026: worsening kidney function with a poor diuretic response is linked to adverse outcomes; with good decongestion it is not [R10]. Practice: judge creatinine against congestion and natriuresis; stop or slow for hypotension, hypovolemia or electrolyte danger, not for a creatinine rise alone in a congested patient who is responding. Rule: **A rising creatinine in a patient who is still wet and still making salty urine is usually the price of decongestion, not a reason to stop.**

**`md-ckd` · Outpatients with CKD and nephrotic syndrome.** Sodium restriction first; twice-daily dosing; a better-absorbed loop diuretic when absorption is doubtful; add a thiazide-type diuretic when needed (CLICK: chlorthalidone lowered 24-hour systolic blood pressure by 10.5 mm Hg vs placebo in CKD stage 4 with poorly controlled hypertension; a blood-pressure trial, with more hypokalemia and reversible creatinine rises [R28]); mineralocorticoid receptor antagonists for refractory overload; SGLT2 inhibitors for their own indications [R8]. Nephrotic syndrome: avid distal reabsorption; ENaC blockade (amiloride, triamterene) as a mechanism-based add-on described in case-based review [R5]; reduce albuminuria [R6]. Dialysis with residual urine output: loop diuretics are used to maintain urine volume (R32). Rule: **In CKD, the dose that works is the dose that crosses the threshold, given often enough, with less salt in.**

**`md-safety` · Adverse effects and monitoring.** Hypovolemia and hypotension; hypokalemia and hypomagnesemia; contraction alkalosis; hyponatremia (less often than thiazides); hyperuricemia and gout; ototoxicity with rapid high IV doses or with other ototoxic drugs; non-steroidal anti-inflammatory drugs blunt the effect [R3, R4]. Cross-reactivity with sulfonamide antibiotics is uncommon; ethacrynic acid is the non-sulfonamide loop diuretic [R3, R4]; sulfonamide-antibiotic allergy is not cross-reactivity (R33). Monitoring: electrolytes and creatinine during escalation; potassium and magnesium replacement or an MRA for hypokalemia [R10]. Rule: **Every extra liter out is also potassium and magnesium out: check both while you escalate.** Figure F10.

**`md-ph` · Philippine practice.** Furosemide is widely registered (oral and IV); the Drug Index lists one registration each for bumetanide, metolazone and acetazolamide and none for torsemide (November 30, 2026; check before prescribing). Spot urine sodium and creatinine are inexpensive, widely available laboratory tests; point-of-care urine sodium sensors are not routine. Dietary sodium sources in the patient tab. Availability and the 2-hour ward routine: Section 11, item 5. Rule: **The most available tools are the cheapest: a spot urine, a scale, and a salt conversation.**

**`md-evidence` · Evidence table and what is still uncertain.** Question → best evidence → design and size → result (absolute) → certainty and what it does not show. Uncertainties: whether natriuresis-guided therapy changes death or rehospitalization; the best second drug (acetazolamide vs thiazide vs SGLT2 inhibitor); validation of the prediction equation outside heart failure; the clinical meaning of TAL cell types; Philippine outcome data (none found in PubMed, November 30, 2026).

---

## 5. Calculators and tools

| Tool | Status | Where |
|---|---|---|
| **Loop Diuretic Response: Spot Urine Sodium (`calc-loop-diuretic-response.html`)** | **New.** Inputs: age, sex, height, weight (BSA by Du Bois; ideal body weight by Robinson when body mass index >40, as in the source [R25]); serum creatinine and spot urine creatinine (mg/dL or µmol/L, same unit for both); spot urine sodium (mmol/L) about 2 hours after an IV loop diuretic; optional measured or reported eGFR to override the computed CKD-EPI 2021 value (the source used CKD-EPI 2009; stated on the page); optional urine output over the first 6 hours. Outputs: predicted 6-hour sodium output (mmol) and predicted 6-hour urine output (mL) with the formula shown; category (<50 poor, 50–99 suboptimal, 100–150 adequate, >150 excellent [R25]); the ESC 2026 check (2-hour urine sodium ≥70 mmol/L; urine output ≥100 mL/h) [R10]; what the guideline says to consider next, quoted, not ordered. Notes on limits: IV dosing, heart failure population, bladder emptying, the data-driven 3.25-hour constant shown as exploratory only. Sample data from the case. Calculo picks it up automatically. | `md-measure`, `md-step` |
| Furosemide stress test (`calc-fst`) | Exists | `md-measure` |
| CKD-EPI eGFR, FENa/FEUrea, urine output and fluid balance, fluid overload, sodium intake | Exist | `md-pk`, `md-measure`, `p-salt` |

---

## 6. Explainer video (scoped for the cartoon pipeline)

**"The water pill in two minutes: where it works and the two-hour urine test"** (female guide, Lessac voice), for the patient tab and `/watch/loop-diuretics`:
1. The salt pump in the U-turn, and that water follows salt.
2. The pill has to be delivered into the urine; weak kidneys deliver less.
3. A dose day: urine for about six hours, then the kidney holds salt; a salty meal refills it.
4. When it stops working: five reasons, and the urine test two hours after a dose.
5. Your daily record and when to call.
Produce after Dr. Rivero signs off the guide text; sources in `tools/academy/explainers/loop-diuretics/`.

---

## 7. Image plan (summary; full prompts in `IMAGE-PROMPTS.md`)

| ID | File | Where | Purpose | Skill |
|---|---|---|---|---|
| F0 | `loop-diuretics-vignette-hero.png` 2048² | Patient hero | A Filipino adult checking the morning weight and a tablet beside the scale; wordless | hero-vignette v3 |
| F1 | `loop-diuretics-01-nephron-diuretic-map.png` 1792×1024 | `p-what`, `md-tal` | One nephron: where each diuretic class acts (proximal acetazolamide and SGLT2 inhibitor, TAL loop, DCT thiazide, collecting duct amiloride/MRA) | simple figure |
| F2 | `loop-diuretics-02-tal-cell-classic.png` 1792×1024 | `p-where`, `md-tal` | TAL cell: NKCC2, ROMK recycling, ClC-Kb, Na⁺/K⁺-ATPase, lumen-positive voltage, paracellular Na⁺/Ca²⁺/Mg²⁺; furosemide blocking from the lumen | biomedical mechanism |
| F3 | `loop-diuretics-03-tal-three-cell-types.png` 1792×1024 | `md-new` | TAL-α / TAL-β / TAL-γ mosaic with claudin rings, cortex vs inner stripe (mouse data label) | biomedical mechanism |
| F4 | `loop-diuretics-04-drug-journey.png` 1792×1024 | `md-pk` | Gut → albumin-bound in blood → OAT secretion → TAL lumen; what blocks each step in CKD, nephrotic syndrome, gut edema | simple figure |
| F5 | `loop-diuretics-05-dose-response-curve.png` 1792×1024 | `md-pk` | Sigmoid curve: threshold and ceiling; normal vs CKD (shift right) vs heart failure/nephrotic (lower ceiling) | simple figure |
| F6 | `loop-diuretics-06-dose-day-timeline.png` 1792×1024 | `p-day`, `p-salt` | 24-hour sodium output: 6-hour natriuresis then post-dose retention; once vs twice daily; salty dinner overlay | simple figure |
| F7 | `loop-diuretics-07-why-it-stops-working.png` 1792×1024 | `p-stop`, `md-resist` | Five causes on a nephron path, each with its fix | infographic |
| F8 | `loop-diuretics-08-stepped-decongestion-algorithm.png` 1024×1536 | `md-step` (clinician only; it carries guideline doses) | ESC 2026 algorithm: dose → 2-hour urine sodium / 6-hour output → continue, or double and/or add acetazolamide or HCTZ → reassess | algorithm (Mode B) |
| F9 | `loop-diuretics-09-daily-record.png` 1536×1152 | `p-track` | Patient diary: morning weight, swelling, breathing, urine, doses; call triggers | infographic |
| F10 | `loop-diuretics-10-side-effects-map.png` 1536×1152 | `p-safety`, `md-safety` | Body map: dizziness, cramps (K⁺, Mg²⁺), gout, ears, NSAID warning, kidney blood tests | infographic |
| OG1 | `loop-diuretics-og.png` 1200×630 | Share card | Title + TAL "salt pump in a waterproof pipe" motif | infographic (OG) |
| OG2 | `calc-loop-diuretic-response-og.png` 1200×630 | New tool | Tool share card: urine cup, 2-hour clock, sodium gauge | infographic (OG) |
| T1 | `loop-diuretics-tile.png` 1024×1024 | Index tile / Latest strip | Wordless tile | hero-vignette (tile variant) |

---

## 8. Glossary

**Abbreviations:** ADVOR, AUC, BSA, CKD, CKD-EPI, ClC-Kb, CLOROTIC, DCT, DOSE, eGFR, ENaC, ERA, ESC, HCTZ, HF, IV, KRT, MRA, NKCC2, NSAID, OAT, PUSH-AHF, ROMK, SGLT2, SPAK, TAL, UMOD.
**Terms:** natriuresis, diuretic resistance, threshold dose, ceiling dose, braking, post-diuretic sodium retention, sequential nephron blockade, macula densa, tubuloglomerular feedback, claudin, paracellular, bioavailability, protein binding, organic anion transporter, decongestion, anasarca, euvolemia, Bartter syndrome, uromodulin.

---

## 9. Accuracy rules

1. Numbers from primary sources; reviews cited only for their own synthesis.
2. ESC grades quoted as written (Class I/IIa/IIb; Level A/B1/C), never converted to other systems.
3. Patient tab: no doses, no salt or fluid numbers, no weight thresholds.
4. Clinician doses only where a guideline states them (ESC 2026 algorithm), quoted and attributed; the equivalence line is approximate and flagged.
5. Animal and model findings labeled ("in rats," "in mice," "in models").
6. Natriuresis, diuresis and weight are surrogates; say so next to every trial result.
7. American English.

---

## 10. Acceptance checklist

- [ ] All four audits pass; Light, Dim, Dark and E-paper legible
- [ ] Patient tab complete in EN/TL/CEB/KAP
- [ ] Calculator built and unit-tested (equation reproduces a worked example); listed on calculators.html; Calculo build run
- [ ] Index tile in Medicines; related_guides.json both ways (heart-failure-ckd, nephrotic-syndrome, sodium-salt-reduction-ckd, normal-kidney-physiology-05-sodium-and-volume, fluid-management-dialysis)
- [ ] Review copy in `~/Downloads/Loop Diuretics/review/` approved before push
- [ ] Images placed after Codex; OG cards ≤300 KB
- [x] ⚑ items resolved (Section 11)
- [ ] Dr. Rivero approves the review copy

---

## 11. Open items: resolved November 30, 2026 (Dr. Rivero delegated the decisions)

1. **Equivalence line (`md-pk`): kept, corrected.** Oral furosemide 40 mg ≈ bumetanide 1 mg; IV furosemide about twice as potent as oral (R3, R4). Torsemide no longer given a fixed ratio: the usual 20 mg conversion produced more natriuresis than 40 mg furosemide in TRANSFORM-Mechanism, where about 10 mg matched, with more neurohormonal activation and no better volume or weight (R31). The text now says any switch is a new dose to titrate against the urine response.
2. **Calculator eGFR: CKD-EPI 2021, stated openly (Dr. Rivero).** The page says it uses CKD-EPI 2021 while the source studies used 2009, explains the difference (race factor 1.159 removed; refitted coefficients; in non-Black validation participants the 2021 equation overestimated measured GFR by a median 3.9 vs 0.5 mL/min/1.73 m², R34), shows the prediction with both equations in the result panel, and accepts a measured eGFR. The clinician tab says the same in `md-measure`.
3. **Dialysis with residual urine: our practice (Dr. Rivero), labeled as practice, not trial evidence.** Ultrafiltration not pushed aggressively (protect the remaining nephrons, avoid intradialytic hypotension); stricter interdialytic fluid and salt limits; extra sessions or longer session time when fluid still accumulates; ± a low-dose loop diuretic on non-dialysis days. Evidence line kept: CAPD trial (R32), urine volume up, residual clearance unchanged; no hemodialysis outcome trials. Patient FAQ in all four languages.
4. **Sulfonamide wording: rewritten.** Strom 2003 cohort (R33): 9.9% vs 1.6% later reactions, but the penicillin risk was higher still, so the association reflects allergic predisposition, not cross-reactivity. A past sulfonamide-antibiotic reaction is not by itself a reason to withhold a loop diuretic; ethacrynic acid is reserved for a documented serious reaction to a loop diuretic. New patient FAQ in all four languages.
5. **Philippine ward specifics: written from the Drug Index registry.** IV furosemide 10 mg/mL ampules; bumetanide 1 mg tablet (one registration); acetazolamide only as a 250 mg oral tablet, **no IV acetazolamide registered**; metolazone 5 mg pending license renewal; no torsemide; hydrochlorothiazide 12.5, 25 and 50 mg tablets, enough for the ESC 25/50/100 mg steps. Oral acetazolamide in place of IV is labeled an extrapolation (ADVOR tested IV). Ward routine: chart the dose time, fresh sample at about 2 hours from the catheter port (never the drainage bag), urine sodium + creatinine with the serum creatinine, read the same shift; 6-hour urine output when the laboratory cannot turn it around.
6. **Case details: kept.** Ramon (68, retired jeepney driver, Malolos; tuyo and instant noodles) gives the salt history a local face without stereotyping; the numbers are unchanged.
7. **Explainer video: outline approved; produce after the images are placed** (it uses F1, F2, F6 and F8 on screen), then add it to the guide hero and /watch/.

Remaining before publication: Codex images, then Dr. Rivero's look at the review copy.

---

## 12. References (APA 7; PubMed-verified November 30, 2026)

- **[R1]** Ellison, D. H., Edwards, A., & Bachmann, S. (2026). New perspectives on thick ascending limb function and cell types. *Kidney International*, *110*(6), 1402–1416. https://doi.org/10.1016/j.kint.2026.06.053
- **[R2]** Ellison, D. H., & Felker, G. M. (2017). Diuretic treatment in heart failure. *The New England Journal of Medicine*, *377*(20), 1964–1975. https://doi.org/10.1056/NEJMra1703100
- **[R3]** Brater, D. C. (1998). Diuretic therapy. *The New England Journal of Medicine*, *339*(6), 387–395. https://doi.org/10.1056/NEJM199808063390607
- **[R4]** Novak, J. E., & Ellison, D. H. (2022). Diuretics in states of volume overload: Core Curriculum 2022. *American Journal of Kidney Diseases*, *80*(2), 264–276. https://doi.org/10.1053/j.ajkd.2021.09.029
- **[R5]** Hoorn, E. J., & Ellison, D. H. (2017). Diuretic resistance. *American Journal of Kidney Diseases*, *69*(1), 136–142. https://doi.org/10.1053/j.ajkd.2016.08.027
- **[R6]** Wilcox, C. S. (2002). New insights into diuretic use in patients with chronic renal disease. *Journal of the American Society of Nephrology*, *13*(3), 798–805. https://doi.org/10.1681/ASN.V133798
- **[R7]** Ellison, D. H., Velázquez, H., & Wright, F. S. (1989). Adaptation of the distal convoluted tubule of the rat: Structural and functional effects of dietary salt intake and chronic diuretic infusion. *The Journal of clinical investigation*, *83*(1), 113–126. https://doi.org/10.1172/JCI113847
- **[R8]** Agarwal, R., Verma, A., & Georgianos, P. I. (2025). Diuretics in patients with chronic kidney disease. *Nature Reviews Nephrology*, *21*(4), 264–278. https://doi.org/10.1038/s41581-024-00918-x
- **[R9]** Mullens, W., Damman, K., Harjola, V. P., Mebazaa, A., Brunner-La Rocca, H. P., Martens, P., Testani, J. M., Tang, W. H. W., Orso, F., Rossignol, P., Metra, M., Filippatos, G., Seferovic, P. M., Ruschitzka, F., & Coats, A. J. (2019). The use of diuretics in heart failure with congestion: A position statement from the Heart Failure Association of the European Society of Cardiology. *European Journal of Heart Failure*, *21*(2), 137–155. https://doi.org/10.1002/ejhf.1369
- **[R10]** Køber, L., Adamo, M., Ruwald, A.-C., Tomasoni, D., Anderson, L. J., Andersson, C., Brugts, J. J., Chioncel, O., Donal, E., Ferdinandy, P., Jhund, P. S., Leyva, F., Lorusso, R., Madigan, M., Mullens, W., Paolillo, S., Ryan, N., Simpson, M., Thiele, H., ... ESC Guidelines Advisory Group. (2026). 2026 ESC guidelines for the management of heart failure. *European Heart Journal*, *47*(38), 5346–5457. https://doi.org/10.1093/eurheartj/ehag100
- **[R11]** Damman, K., Ter Maaten, J. M., Mayne, K. J., Bolignano, D., Brown, E. M., da Costa, B. R., Dagre, A., Gansevoort, R. T., Gavina, C., Goette, A., Gorog, D. A., Gotcheva, N. N., Kaluzna-Oleksy, M., Kelly, D. M., Korzh, O., Lees, J. S., Manfrini, O., Martens, P., Nunez, J., ... ESC Guidelines Advisory Group. (2026). 2026 ESC guidelines for the management of cardiovascular disease and chronic kidney disease, in collaboration with the European Renal Association (ERA). *European Heart Journal*. Advance online publication. https://doi.org/10.1093/eurheartj/ehag098
- **[R12]** Heidenreich, P. A., Bozkurt, B., Aguilar, D., Allen, L. A., Byun, J. J., Colvin, M. M., Deswal, A., Drazner, M. H., Dunlay, S. M., Evers, L. R., Fang, J. C., Fedson, S. E., Fonarow, G. C., Hayek, S. S., Hernandez, A. F., Khazanie, P., Kittleson, M. M., Lee, C. S., Link, M. S., ... ACC/AHA Joint Committee Members. (2022). 2022 AHA/ACC/HFSA guideline for the management of heart failure: A report of the American College of Cardiology/American Heart Association Joint Committee on Clinical Practice Guidelines. *Circulation*, *145*(18), e895–e1032. https://doi.org/10.1161/CIR.0000000000001063
- **[R13]** Felker, G. M., Lee, K. L., Bull, D. A., Redfield, M. M., Stevenson, L. W., Goldsmith, S. R., LeWinter, M. M., Deswal, A., Rouleau, J. L., Ofili, E. O., Anstrom, K. J., Hernandez, A. F., McNulty, S. E., Velazquez, E. J., Kfoury, A. G., Chen, H. H., Givertz, M. M., Semigran, M. J., Bart, B. A., ... NHLBI Heart Failure Clinical Research Network. (2011). Diuretic strategies in patients with acute decompensated heart failure. *The New England Journal of Medicine*, *364*(9), 797–805. https://doi.org/10.1056/NEJMoa1005419
- **[R14]** Mullens, W., Dauw, J., Martens, P., Verbrugge, F. H., Nijst, P., Meekers, E., Tartaglia, K., Chenot, F., Moubayed, S., Dierckx, R., Blouard, P., Troisfontaines, P., Derthoo, D., Smolders, W., Bruckers, L., Droogne, W., Ter Maaten, J. M., Damman, K., Lassus, J., ... ADVOR Study Group. (2022). Acetazolamide in acute decompensated heart failure with volume overload. *The New England Journal of Medicine*, *387*(13), 1185–1195. https://doi.org/10.1056/NEJMoa2203094
- **[R15]** Trullàs, J. C., Morales-Rull, J. L., Casado, J., Carrera-Izquierdo, M., Sánchez-Marteles, M., Conde-Martel, A., Dávila-Ramos, M. F., Llácer, P., Salamanca-Bautista, P., Pérez-Silvestre, J., Plasín, M. Á., Cerqueiro, J. M., Gil, P., Formiga, F., Manzano, L., & CLOROTIC trial investigators (2023). Combining loop with thiazide diuretics for decompensated heart failure: The CLOROTIC trial. *European Heart Journal*, *44*(5), 411–421. https://doi.org/10.1093/eurheartj/ehac689
- **[R16]** Cox, Z. L., Hung, R., Lenihan, D. J., & Testani, J. M. (2020). Diuretic strategies for loop diuretic resistance in acute heart failure: The 3T trial. *JACC: Heart Failure*, *8*(3), 157–168. https://doi.org/10.1016/j.jchf.2019.09.012
- **[R17]** Yeoh, S. E., Osmanska, J., Petrie, M. C., Brooksbank, K. J. M., Clark, A. L., Docherty, K. F., Foley, P. W. X., Guha, K., Halliday, C. A., Jhund, P. S., Kalra, P. R., McKinley, G., Lang, N. N., Lee, M. M. Y., McConnachie, A., McDermott, J. J., Platz, E., Sartipy, P., Seed, A., ... Campbell, R. T. (2023). Dapagliflozin vs. metolazone in heart failure resistant to loop diuretics. *European Heart Journal*, *44*(31), 2966–2977. https://doi.org/10.1093/eurheartj/ehad341
- **[R18]** Voors, A. A., Angermann, C. E., Teerlink, J. R., Collins, S. P., Kosiborod, M., Biegus, J., Ferreira, J. P., Nassif, M. E., Psotka, M. A., Tromp, J., Borleffs, C. J. W., Ma, C., Comin-Colet, J., Fu, M., Janssens, S. P., Kiss, R. G., Mentz, R. J., Sakata, Y., Schirmer, H., ... Ponikowski, P. (2022). The SGLT2 inhibitor empagliflozin in patients hospitalized for acute heart failure: A multinational randomized trial. *Nature Medicine*, *28*(3), 568–574. https://doi.org/10.1038/s41591-021-01659-1
- **[R19]** Cox, Z. L., Collins, S. P., Hernandez, G. A., McRae, A. T., Davidson, B. T., Adams, K., Aaron, M., Cunningham, L., Jenkins, C. A., Lindsell, C. J., Harrell, F. E., Kampe, C., Miller, K. F., Stubblefield, W. B., & Lindenfeld, J. (2024). Efficacy and safety of dapagliflozin in patients with acute heart failure. *Journal of the American College of Cardiology*, *83*(14), 1295–1306. https://doi.org/10.1016/j.jacc.2024.02.009
- **[R20]** Griffin, M., Rao, V. S., Ivey-Miranda, J., Fleming, J., Mahoney, D., Maulion, C., Suda, N., Siwakoti, K., Ahmad, T., Jacoby, D., Riello, R., Bellumkonda, L., Cox, Z., Collins, S., Jeon, S., Turner, J. M., Wilson, F. P., Butler, J., Inzucchi, S. E., & Testani, J. M. (2020). Empagliflozin in heart failure: Diuretic and cardiorenal effects. *Circulation*, *142*(11), 1028–1039. https://doi.org/10.1161/CIRCULATIONAHA.120.045691
- **[R21]** Ter Maaten, J. M., Beldhuis, I. E., van der Meer, P., Krikken, J. A., Postmus, D., Coster, J. E., Nieuwland, W., van Veldhuisen, D. J., Voors, A. A., & Damman, K. (2023). Natriuresis-guided diuretic therapy in acute heart failure: A pragmatic randomized trial. *Nature Medicine*, *29*(10), 2625–2632. https://doi.org/10.1038/s41591-023-02532-z
- **[R22]** Dauw, J., Charaya, K., Lelonek, M., Zegri-Reiriz, I., Nasr, S., Paredes-Paucar, C. P., Borbély, A., Erdal, F., Benkouar, R., Cobo-Marcos, M., Barge-Caballero, G., George, V., Zara, C., Ross, N. T., Barker, D., Lekhakul, A., Frea, S., Ghazi, A. M., Knappe, D., ... Mullens, W. (2024). Protocolized natriuresis-guided decongestion improves diuretic response: The multicenter ENACT-HF study. *Circulation: Heart Failure*, *17*(1), e011105. https://doi.org/10.1161/CIRCHEARTFAILURE.123.011105
- **[R23]** Damman, K., Beldhuis, I. E., van der Meer, P., Krikken, J. A., Coster, J. E., Nieuwland, W., van Veldhuisen, D. J., Voors, A. A., & Ter Maaten, J. M. (2024). Renal function and natriuresis-guided diuretic therapy: A pre-specified analysis from the PUSH-AHF trial. *European Journal of Heart Failure*, *26*(6), 1347–1357. https://doi.org/10.1002/ejhf.3228
- **[R24]** Prata, A. A., Prata, A. A., Coan, A. C. C., Scardini, P. G., Fernandes, J. M., Neto, W. F., & Gioli-Pereira, L. (2025). Protocolized natriuresis-guided diuretic therapy in acute heart failure: A systematic review and meta-analysis. *Critical Care*, *29*(1), 474. https://doi.org/10.1186/s13054-025-05707-x
- **[R25]** Testani, J. M., Hanberg, J. S., Cheng, S., Rao, V., Onyebeke, C., Laur, O., Kula, A., Chen, M., Wilson, F. P., Darlington, A., Bellumkonda, L., Jacoby, D., Tang, W. H., & Parikh, C. R. (2016). Rapid and highly accurate prediction of poor loop diuretic natriuretic response in patients with heart failure. *Circulation: Heart Failure*, *9*(1), e002370. https://doi.org/10.1161/CIRCHEARTFAILURE.115.002370
- **[R26]** Rao, V. S., Ivey-Miranda, J. B., Cox, Z. L., Riello, R., Griffin, M., Fleming, J., Soucier, R., Sangkachand, P., O'Brien, M., LoRusso, F., D'Ambrosi, J., Churchwell, K., Mahoney, D., Bellumkonda, L., Asher, J. L., Maulion, C., Turner, J. M., Wilson, F. P., Collins, S. P., & Testani, J. M. (2021). Natriuretic equation to predict loop diuretic response in patients with heart failure. *Journal of the American College of Cardiology*, *77*(6), 695–708. https://doi.org/10.1016/j.jacc.2020.12.022
- **[R27]** Mentz, R. J., Anstrom, K. J., Eisenstein, E. L., Sapp, S., Greene, S. J., Morgan, S., Testani, J. M., Harrington, A. H., Sachdev, V., Ketema, F., Kim, D. Y., Desvigne-Nickens, P., Pitt, B., Velazquez, E. J., & TRANSFORM-HF Investigators (2023). Effect of torsemide vs furosemide after discharge on all-cause mortality in patients hospitalized with heart failure: The TRANSFORM-HF randomized clinical trial. *JAMA*, *329*(3), 214–223. https://doi.org/10.1001/jama.2022.23924
- **[R28]** Agarwal, R., Sinha, A. D., Cramer, A. E., Balmes-Fenwick, M., Dickinson, J. H., Ouyang, F., & Tu, W. (2021). Chlorthalidone for hypertension in advanced chronic kidney disease. *The New England Journal of Medicine*, *385*(27), 2507–2519. https://doi.org/10.1056/NEJMoa2110730
- **[R29]** Chawla, L. S., Davison, D. L., Brasha-Mitchell, E., Koyner, J. L., Arthur, J. M., Shaw, A. D., Tumlin, J. A., Trevino, S. A., Kimmel, P. L., & Seneff, M. G. (2013). Development and standardization of a furosemide stress test to predict the severity of acute kidney injury. *Critical Care*, *17*(5), R207. https://doi.org/10.1186/cc13015
- **[R30]** Meekers, E., Dauw, J., Ter Maaten, J. M., Martens, P., Nijst, P., Verbrugge, F. H., Van Es, M., Erzeel, J., Damman, K., Trullàs, J. C., Dupont, M., & Mullens, W. (2025). Urinary sodium analysis: The key to effective diuretic titration? European Journal of Heart Failure expert consensus document. *European Journal of Heart Failure*, *27*(6), 940–949. https://doi.org/10.1002/ejhf.3632
31. Rao, V. S., et al. (2025). Mechanistic differences between torsemide and furosemide. JASN, 36(1), 99–107. https://doi.org/10.1681/ASN.0000000000000481 (R31)
32. Medcalf, J. F., Harris, K. P., & Walls, J. (2001). Role of diuretics in the preservation of residual renal function in patients on CAPD. Kidney International, 59(3), 1128–1133. https://doi.org/10.1046/j.1523-1755.2001.0590031128.x (R32)
33. Strom, B. L., et al. (2003). Absence of cross-reactivity between sulfonamide antibiotics and sulfonamide nonantibiotics. NEJM, 349(17), 1628–1635. https://doi.org/10.1056/NEJMoa022963 (R33)
