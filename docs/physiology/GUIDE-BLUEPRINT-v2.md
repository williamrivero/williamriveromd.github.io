# Normal Kidney Physiology: RenalCareMatters Course

## Blueprint v2.0 (final, build specification)

**Subtitle:** How the healthy kidney keeps you in balance, and what current research adds.
**Brand:** RenalCareMatters · renalcarematters.com
**Version:** 2.0 · evidence search date November 30, 2026 · supersedes Blueprint v1.0 of the same date
**Status:** Educational content built to the site's medical teaching standard. **Not yet medically signed off.** A named review is recorded only after it happens.

---

## 0. What changed from v1.0, and why

| # | v1.0 | v2.0 | Why |
|---|---|---|---|
| 1 | Stand-alone 12-module guide | A **course** in the Guides library: a course home, the existing immersive page as **Module 0 (Introduction)**, then Modules 1–12 as dual-mode guides | The site already has a well-loved immersive tour at /guides/kidney-physiology. It becomes the doorway rather than being replaced, and the PHYSIOLOGY menu link opens the course home. |
| 2 | Three audience layers in a custom selector | Layers mapped onto the house **Patients & Families / Clinicians** tabs: Understand = Patients & Families; Learn = Clinicians core; Apply = Clinicians "Apply" panels | One audience system across 300+ pages. Every page links across layers ("Go deeper", "Plain-language version"), so selecting an audience never hides the other. |
| 3 | Four sources lacked full metadata (R7, R8, R10, R11) | **All 13 verified in PubMed** with full authors, volume, issue and pages | R7 Staruschenko et al. 2024; R8 Geis & Kurtz 2025; R10 Hoorn, Subramanya & Boyd-Shiwarski 2026; R11 Vallon & Wewer Albrechtsen 2026. |
| 4 | Research strand limited to five syntheses | Added randomized and primary mechanistic evidence (Section 6): SSaSS, CKD WIT, Terker 2015, Gyarmati 2024, Benzing & Salant 2021, Vallon 2020, Agoro & White 2023, Tanaka 2023, Inker 2021 | A course that teaches evidence appraisal needs both a randomized trial and an observational meta-analysis on the same question. CKD WIT (randomized) beside Chen 2026 (observational) is the clearest pair available. |
| 5 | KDIGO measurement points paraphrased without grades | Exact numbers and grades verified against the KDIGO summary document (Section 7) | Rec 1.1.2.1 (1B), Rec 1.2.2.1 (1C), Rec 1.2.4.1 (1D), and the ungraded practice points 1.1.1.1, 1.1.3.1, 1.1.3.2, 1.2.2.1, 1.2.2.2, 1.2.4.2. |
| 6 | Teaching numbers were hypothetical only | Two published physiological figures added, each with its source: about 70% of filtered water is recovered in the proximal tubule and 20% in the thin descending limbs (Feraille 2022); about 98% of filtered calcium is reabsorbed (Staruschenko 2024) | Learners trust a course whose numbers have addresses. Hypothetical scenario numbers keep their "scenario" label. |
| 7 | P1 eGFR tool to be built | **Link, do not duplicate.** The site already has verified calculators for CKD-EPI 2021 creatinine and cystatin C, FENa/FEUrea, electrolyte-free water clearance, and osmolal and urine osmolal gaps. The new explorer adds only what is missing: filtered load, water–solute balance, osmolar and free-water clearance, and indexed↔absolute GFR. | Avoids two answers to the same question on one site. |
| 8 | Voice unspecified | **POD voice** (Section 3) | The owner's preferred teaching voice. |
| 9 | Diagrams listed | A full **image plan** with prompts for Codex (separate file) plus original inline diagrams for the four-process and dual-route figures | The diagrams carry the course. |
| 10 | — | **Explainer video** opportunities scoped (Section 11) | The site's cartoon explainer pipeline is mature. |
| 11 | — | **Wonder layer** (Section 2.4) | The owner asked that the course awe learners. Wonder is earned by true numbers and clear causal chains, never by hype. |

---

## 0.1 Then → Now: what we understand about the normal kidney today

The course teaches the **current** understanding of normal renal physiology. Wherever the classic textbook account has been revised or enriched, the module carries a **Then → Now** panel: the older picture in one line, the current understanding in two or three, and the evidence type behind it. The older picture is shown because learners meet it in older books and from older teachers; it is never left standing as the final answer.

| Module | The older picture | What we understand now | Evidence (type) |
|---|---|---|---|
| 1, 2 | "Each kidney has about a million nephrons." | Nephron number varies widely and falls with healthy aging. In 1,638 living kidney donors, people aged 18–29 had a mean of about 990,000 non-sclerotic glomeruli per kidney; people aged 70–75 had about 520,000. Lower counts were associated with shorter height, family history of kidney failure, higher uric acid and lower measured GFR. | Denic 2017 (human, cross-sectional) |
| 2 | The glomerulus is a sieve that holds back albumin by pore size and charge. | The barrier works as an integrated unit (endothelium and its surface layer, basement membrane, podocytes). The proximal tubule then retrieves filtered albumin through the megalin–cubilin receptor complex; intact albumin can be returned to blood by transcytosis through the neonatal Fc receptor (FcRn), while damaged albumin is degraded. Low urinary albumin is a joint achievement of glomerulus and tubule. | Benzing & Salant 2021; Molitoris 2022 (reviews) |
| 2 | A handful of textbook cell types. | Single-cell and spatial atlases map dozens of cell identities, healthy and stressed cell states, and tissue neighborhoods in the human kidney. | Lake 2023 (human, observational atlas) |
| 3, 4 | Each segment reabsorbs a fixed percentage of the filtrate. | Transport is flow- and delivery-dependent: proximal reabsorption scales with filtration (glomerulotubular balance), and distal flow shapes potassium secretion. | Edwards 2025 (review) |
| 4 | The macula densa is a simple salt sensor for tubuloglomerular feedback. | Macula densa cells also show neuron-like features, sense the local and systemic environment and, in mice, signal to progenitor cells that remodel and repair tissue. | Gyarmati 2024 (mouse, with human translation) |
| 5 | Salt eaten is excreted within days; total body sodium stays constant in the extracellular fluid. | In long-term studies at fixed salt intake, daily sodium excretion followed roughly weekly, aldosterone-linked rhythms, and total body sodium rose and fell by about 200–400 mmol without matching changes in body weight or extracellular water. Sodium balance is rhythmic and stored, not instantaneous. | Rakova 2013 (human, small long-term study) |
| 5, 6 | Excreting salt costs water. | The concentrating mechanism couples salt excretion with water conservation. It depends on urea recycling and on urea made by liver and muscle, an energy-costly process. Body-fluid balance involves kidney, liver and muscle together. | Kitada 2017 (mice and humans) |
| 6 | Urine volume mainly reflects how much you drank. | Urine volume reflects solute excretion and concentrating capacity as well as intake. Observational data link higher fluid intake to slower eGFR decline, but a randomized trial of coaching to drink more did not change eGFR at one year. | Chen 2026 (meta-analysis, mostly observational); Clark 2018 (RCT) |
| 7 | Potassium balance is aldosterone acting on the collecting duct. | The distal convoluted tubule senses plasma potassium through cell voltage and chloride, switching the NaCl cotransporter (NCC) through WNK kinases; this links potassium intake, sodium handling and blood pressure. A potassium-enriched salt substitute lowered stroke and death in a large randomized trial in high-risk older adults. | Terker 2015 (mouse/cell); Hoorn 2026 (review); SSaSS 2021 (RCT) |
| 8 | Ammonia diffuses passively as NH₃ and is trapped as NH₄⁺. | Specific membrane proteins carry NH₃ and NH₄⁺; ammonia metabolism is the largest component of net acid excretion, is regulated (including by potassium) and differs by sex. Liver and kidney share nitrogen and bicarbonate bookkeeping. | Weiner & Verlander 2019; Vallon & Wewer Albrechtsen 2026 (reviews) |
| 9 | EPO comes from "kidney cells". | EPO comes from specialized perivascular, fibroblast-like interstitial cells that sense oxygen through hypoxia-inducible factor (HIF). Bone tells the kidney about phosphate through FGF23 and its co-receptor Klotho. | Tanaka 2023; Geis & Kurtz 2025; Agoro & White 2023 (reviews) |
| 10, 11 | GFR is kidney function. | Tubular secretion is a separate kidney function that GFR does not capture; endogenous markers of secretory clearance are being developed. | Granda 2023 (human metabolomics) |
| 11 | eGFR equations include race. | Race-free CKD-EPI 2021 equations; KDIGO 2024 recommends creatinine–cystatin C estimates when creatinine alone is less accurate. | Inker 2021; KDIGO 2024 |

Additional verified sources for this strand: R23 Rakova 2013 (*Cell Metab* 17:125–131), R24 Kitada 2017 (*J Clin Invest* 127:1944–1959), R25 Denic 2017 (*J Am Soc Nephrol* 28:313–320), R26 Weiner & Verlander 2019 (*Semin Nephrol* 39:394–405), R27 Molitoris 2022 (*Physiol Rev* 102:1625–1667), R28 Granda 2023 (*Kidney360* 4:23–31), R22 Mosteller 1987 (*N Engl J Med* 317:1098).

---

## 1. Purpose

Explain normal kidney physiology through one repeatable sequence:

**what the body needs → what the kidney senses → how the nephron responds → what changes in blood and urine.**

The course builds a common foundation for patients, families, students, nurses, dialysis staff, pharmacists, dietitians and physicians. Normal physiology stays central. Disease and medicines appear only to make a mechanism visible.

**Opening copy (course home):**
> Your kidneys do much more than make urine. Every minute, they adjust water, salt, potassium, acid and waste so that every cell in your body works in a stable environment. They also send signals that help set your blood pressure, make red blood cells and keep your bones strong. To understand the kidney, follow two paths at once: the blood, and the fluid inside its tiny working units.

---

## 2. Course architecture

### 2.1 Pages

| Page | File | Role |
|---|---|---|
| Course home | `guides/normal-kidney-physiology.html` | Course map, routes, progress, glossary, research recap, links to tools |
| Module 0 · Introduction | `guides/kidney-physiology.html` (existing, unchanged content) | The immersive guided tour. Gains a "Continue to the course" link. |
| Modules 1–12 | `guides/normal-kidney-physiology-NN-<slug>.html` | Dual-mode guides |
| Explorer | `guides/calc-kidney-balance-explorer.html` | P0 tools (Section 9) |

The PHYSIOLOGY item in the site menu points to the course home. The course home sits in the guides index under **Nephrology & Kidney Disease → Kidney basics** (`neph-basics`).

### 2.2 The three layers on two tabs

| Layer | Audience | Where it lives | Default content |
|---|---|---|---|
| **Understand** | Patients, families, new learners | Patients & Families tab | Plain mechanism, one picture, one take-home, one teach-back question. Grade 6–8 reading level. |
| **Learn** | Students in medicine, nursing and allied health | Clinicians tab, core sections | Segment anatomy, transporters, equations, worked examples, retrieval questions |
| **Apply** | Clinicians and renal care practitioners | Clinicians tab, panels marked **Apply** | Measurement limits, urine interpretation, drug connections, evidence appraisal |

Rules: one canonical account of the physiology, told at three depths. Never three competing stories. Essential qualifications appear at every depth. "Kidney" in Understand text, with "renal" introduced as a synonym. Each Understand page ends with a "Go deeper" card that switches to the Clinicians tab, and each Clinicians page offers a "Plain-language version".

### 2.3 Module anatomy (every module)

1. **Everyday question** (large display line): "What happens to a salty meal?"
2. **Objectives:** 2–4, measurable, verb-first.
3. **One-minute overview:** 60–100 words.
4. **The picture, and where it stops:** an everyday analogy, then "The picture has a limit." and the real physiology.
5. **Primary diagram** with a stepwise causal explanation.
6. **Predict before you reveal:** one question; the answer and its reasoning open only on request.
7. **Mechanism panel** (Learn): transporters, equations, worked example.
8. **Apply panel:** what this means when you read a result or look after a person.
9. **What we know now:** recent evidence, with its design, population and limits shown as badges.
10. **Retrieval questions:** three, each with an explanation of why the right answer is right and why the tempting wrong answer is wrong.
11. **Take-home rules:** one bolded rule per major section, collected at the end.
12. Glossary, APA references, share, related modules, previous/next.

Core reading time 5–8 minutes per layer. A core lesson over about 1,200 words is split.

### 2.4 The wonder layer (to awe, honestly)

Wonder comes from true numbers and clear mechanisms. Each module carries one **"Stop and wonder"** card built from a verified fact or a clearly labeled scenario:

| Module | Wonder card |
|---|---|
| Home | A live counter: at 125 mL/min (a textbook example, not a target), the liters filtered since you opened the page |
| 1 | The kidney adjusts to what you ate, drank and did today, without your thinking about it |
| 2 | Two capillary beds in series, one built to filter and one built to take back |
| 3 | 180 liters filtered, about 1.5 liters kept as urine in the scenario: 99.17% of the water returned |
| 4 | The macula densa: a small patch of cells that "tastes" salt in the tubule and adjusts filtration in its own glomerulus; in mice these cells also behave like sensory neurons that coordinate repair (Gyarmati 2024) |
| 5 | The same sodium chloride crosses four different doorways in four segments |
| 6 | A hairpin loop that builds a concentration gradient from the cortex to the papilla, and blood vessels shaped as hairpins so they do not wash it away |
| 7 | A meal can carry more potassium than your whole extracellular fluid holds; cells take it in within minutes, the kidney removes it over hours (Desai & Hoenig 2024) |
| 8 | Each ammonium ion the kidney excretes leaves behind a new bicarbonate in the blood |
| 9 | Cells in the kidney's interstitium measure oxygen and call for red blood cells |
| 10 | The proximal tubule normally takes back essentially all filtered glucose (Vallon 2020) |
| 11 | Two people with identical creatinine can have different filtration |
| 12 | You can now predict a response before you see it |

### 2.5 Routes and progress

- **Short route (Understand):** Modules 0, 1, 2, 3, 5, 6, 9, 10. About 45 minutes.
- **Full course:** Modules 0–12 in order.
- **Practitioner route:** Module 0 summary, then 4–12.
- Completed modules are stored on the device only (`localStorage` key `rcm-kp-done`). No gating. No account. Nothing sent.

---

## 3. Voice (POD voice, applied to physiology)

- Talk to the reader: "you", "your kidneys". The kidney is the actor.
- Short, declarative sentences. One idea per sentence. Plain word first, technical term after, glossed once.
- Open with a picture, then "The picture has a limit." and the real mechanism.
- State the job of the module in one or two sentences near the top.
- Mechanism as a causal chain, not a list: what normally happens → what the kidney senses → what changes in blood and urine.
- Tables that turn mechanism into observation: "Segment | What it does | What you would notice if it stopped".
- One bolded take-home rule per major section.
- Cases use named Filipino people, concrete times ("Hour two") and clearly labeled scenario values. Never present scenario values as targets.
- Evidence sentences name the design and size, and say what the study does not show: "The analysis was observational and cannot show that drinking more water protects the kidneys."
- Guideline statements keep the source's own grading (KDIGO 1B, "practice point, ungraded"). Grades are quoted only when verified.
- Relative effects come with absolute numbers when the source gives them.
- Surrogates are labeled as surrogates.
- Warm and steady. Never alarmist.
- American English throughout.

---

## 4. Module specifications

Each row lists the everyday question, objectives, core teaching, wonder card, the observation rule (Apply), and claim-level sources.

### Module 1 · The kidney keeps your inside world steady
- **Question:** What must stay stable, and who keeps it stable?
- **Objectives:** Distinguish balance (intake = output over time), concentration (amount per volume) and excretion (amount leaving per day). Name the kidney's eight jobs. Explain why urine volume alone does not measure kidney function.
- **Core:** Homeostasis as matched intake and output; the kidney as the body's adjustable outflow; eight jobs: water, sodium and volume, potassium, acid–base, waste removal, blood pressure signals, erythropoietin (EPO), calcitriol and minerals, plus glucose production. Feedback loop diagram: change → sensor → kidney response → blood and urine change.
- **Apply:** Urine volume is an output that depends on intake and solute load; it is not a kidney function test.
- **Sources:** Imenez Silva & Mohebbi 2022; Geis & Kurtz 2025; Staruschenko 2024; KDIGO 2024.

### Module 2 · Follow the blood and the filtrate
- **Question:** Where does each fluid travel?
- **Objectives:** Trace the blood path and the filtrate path. Distinguish cortex from medulla. Explain why two capillary beds sit in series.
- **Core:** Renal artery → afferent arteriole → glomerular capillaries → efferent arteriole → peritubular capillaries and vasa recta → renal vein. Bowman space → proximal tubule → loop of Henle → distal convoluted tubule → connecting tubule → collecting duct → renal pelvis. Filtration barrier: fenestrated endothelium with its surface layer, glomerular basement membrane, podocyte slit diaphragm, working together (Benzing & Salant 2021).
- **What we know now:** the human kidney cell atlas (Lake 2023): over 400,000 cells and nuclei from 45 healthy reference donors and 48 patients; cell identities, states and neighborhoods. Observational molecular mapping, not proof of transport rates.
- **Apply:** Blood is not poured into a urine tube. Fluid crosses a selective barrier, and most of it is taken back.
- **Original inline diagram:** the dual route (Figure M2-A).

### Module 3 · Four processes that make urine
- **Question:** What enters and leaves the tubule?
- **Objectives:** State excretion = filtration − reabsorption + secretion. Predict excretion from the four processes. Explain why net secretion can be a valid result.
- **Core:** Filtration (blood → Bowman space), reabsorption (tubule → blood), secretion (blood → tubule), excretion (leaves the body). Mass balance worked example with the scenario values in Section 8.
- **Wonder:** 180 L filtered, 1.5 L excreted in the scenario: 99.17% of the filtered water returned.
- **Apply:** A filtered substance need not be excreted; secretion is a distinct process.
- **Retrieval questions:** the three from v1.0, rewritten in voice.
- **Original inline diagram:** four-process arrows (Figure M3-A) and a live mass-balance mini-explorer.

### Module 4 · Filtration, blood flow and feedback
- **Question:** How does the kidney hold filtration steady when blood pressure changes?
- **Objectives:** Explain the Starling forces across the glomerular capillary. Distinguish autoregulation (myogenic response, tubuloglomerular feedback) from whole-body responses. Distinguish tubuloglomerular feedback from glomerulotubular balance.
- **Core:** Glomerular capillary pressure versus Bowman space pressure and plasma oncotic pressure; filtration coefficient; afferent and efferent arteriolar tone; macula densa sensing of sodium chloride delivery; glomerulotubular balance: proximal reabsorption scales with filtered load (Edwards, McDonough & Ellison 2025).
- **What we know now:** Gyarmati 2024, macula densa cells with neuron-like features that sense the local environment and signal tissue remodeling (mouse models with human translation studies; mechanism, not therapy).
- **Apply:** Creatinine, eGFR and measured GFR are different observations of the same process.

### Module 5 · Sodium and extracellular volume
- **Question:** What happens to a salty meal?
- **Objectives:** Connect sodium balance to extracellular fluid volume. Distinguish total body sodium from serum sodium concentration. Name the main sodium doorway in each segment.
- **Core:** Na⁺/K⁺-ATPase as the engine; proximal NHE3; thick ascending limb NKCC2; distal convoluted tubule NCC; principal-cell ENaC; renin–angiotensin–aldosterone, sympathetic and natriuretic signals; pressure natriuresis.
- **Apply:** Serum sodium is a water-balance signal, not a readout of total sodium or a stand-alone volume test.
- **Table:** Segment | Sodium doorway | Medicine that blocks it (mechanism only) | What you would notice.

### Module 6 · Water and urine concentration
- **Question:** Why is morning urine dark and urine after a big drink pale?
- **Objectives:** Explain vasopressin, V2 receptor signaling and AQP2 trafficking. Explain the medullary gradient, countercurrent exchange in the vasa recta and urea recycling. Calculate urine volume from osmole excretion and urine osmolality.
- **Core:** About 70% of filtered water is recovered in the proximal tubule and 20% in the thin descending limbs; vasopressin-regulated water recovery happens in the collecting duct (Feraille 2022). Inner-medullary concentration is not fully explained by a single salt pump.
- **What we know now:** **evidence-appraisal pair.** Chen 2026 dose-response meta-analysis (16 studies, 70,053 participants): higher total fluid intake was associated with slower eGFR decline, mainly in studies with mean baseline eGFR ≥60; predominantly observational; cannot show that drinking more preserves kidney function. CKD WIT randomized trial (Clark 2018, 631 adults with CKD stage 3): coaching raised urine volume by 0.6 L/day but did not change eGFR at 12 months (−2.2 vs −1.9 mL/min/1.73 m²; difference −0.3, 95% CI −1.8 to 1.2). Teach: an association that a randomized trial did not confirm.
- **Apply:** Urine concentration depends on solute excretion and concentrating capacity as well as water intake.

### Module 7 · Potassium as a coordinated system
- **Question:** How can blood potassium stay steady after a banana-rich meal?
- **Objectives:** Distinguish cellular redistribution from body elimination. Explain how distal sodium delivery, flow and aldosterone drive potassium secretion. Describe the distal convoluted tubule "potassium switch".
- **Core:** Insulin and β2-adrenergic shift into cells; principal-cell ROMK and flow-activated BK channels; aldosterone; the DCT senses plasma potassium through membrane voltage and intracellular chloride, which regulates WNK kinases and NCC (Terker 2015, mouse and cell studies).
- **What we know now:** Hoorn 2026 review; **SSaSS** randomized trial (Neal 2021, 20,995 adults in 600 Chinese villages with prior stroke or age ≥60 with high blood pressure): potassium-enriched salt substitute lowered stroke (29.14 vs 33.65 per 1,000 person-years; rate ratio 0.86), major cardiovascular events and death, with no significant excess of serious hyperkalemia events in that population. Limits: a selected population; it does not show safety for people with reduced kidney function, where benefit versus hyperkalemia remains uncertain (Hoorn 2026).
- **Apply:** Plasma potassium does not reveal total body potassium.

### Module 8 · Acid–base and metabolism
- **Question:** How does the kidney keep blood pH stable after a protein-rich meal?
- **Objectives:** Separate bicarbonate reclamation from new bicarbonate generation. Explain ammoniagenesis, ammonium excretion and titratable acid. State net acid excretion.
- **Core:** Proximal bicarbonate recovery; glutamine → ammonium + new bicarbonate; intercalated cells; NAE = NH₄⁺ excretion + titratable acid − HCO₃⁻ excretion (rates).
- **What we know now:** Vallon & Wewer Albrechtsen 2026: liver–kidney crosstalk links gluconeogenesis, nitrogen handling (urea versus ammonium) and acid–base; in metabolic acidosis the liver shifts nitrogen toward glutamine for kidney ammoniagenesis. Review-level synthesis.
- **Apply:** Urine pH alone cannot quantify acid excretion.

### Module 9 · Minerals and hormones
- **Question:** How does the kidney talk to bone and bone marrow?
- **Objectives:** Explain PTH, FGF23 and calcitriol in calcium and phosphate balance. Describe oxygen sensing and EPO production.
- **Core:** About 98% of filtered calcium is reabsorbed, segment by segment and under control (Staruschenko 2024); phosphate and FGF23–Klotho (Agoro & White 2023); magnesium in the thick ascending limb and DCT; proximal 1-alpha-hydroxylation; EPO from specialized perivascular interstitial cells under HIF control (Tanaka 2023; Geis & Kurtz 2025). Oxygen delivery, consumption and tissue oxygen tension are different things.
- **Apply:** EPO is made by sensing oxygen, not by filtering red cells.

### Module 10 · Nutrient recovery and waste handling
- **Question:** Why do kidneys return sugar but remove urea?
- **Objectives:** Explain transport maximum using glucose. Distinguish filtration-based removal from secretion of organic anions and cations. Explain why drug clearance depends on more than GFR.
- **Core:** SGLT2 (bulk, early proximal) and SGLT1 (late proximal) with GLUT2 (Vallon 2020); amino acids and low-molecular-weight proteins; urea and urate handling; OAT and OCT secretion of protein-bound compounds; kidney gluconeogenesis.
- **Apply:** Protein binding and tubular secretion change drug handling; dosing belongs in drug resources.

### Module 11 · What blood and urine tests can tell you
- **Question:** What does a number really say about your kidneys?
- **Objectives:** Distinguish eGFR, measured GFR and creatinine clearance. Interpret albumin-to-creatinine ratio (ACR) in context. Name non-GFR determinants of creatinine and cystatin C.
- **Core:** Creatinine generation and muscle mass; CKD-EPI 2021 race-free equations (Inker 2021); cystatin C; indexed versus absolute GFR; steady state; KDIGO 2024 recommendations with grades (Section 7).
- **Apply:** A reference interval, a disease threshold and a teaching example are three different things.

### Module 12 · Integrate, predict and teach back
- **Question:** Can you predict the response before you see the result?
- **Six cases** (Section 10), the explorer, answer rationales and a printable one-page summary of the whole course.

### Context cards (Module 11 and course home)
Aging, childhood, pregnancy, exercise and heat, circadian timing, sex differences, a solitary kidney. Qualitative only until topic-specific evidence review; each card says adult calculator equations do not transfer automatically.

---

## 5. Core accuracy rules (kept from v1.0, tightened)

1. Never say a single pore size or a single electrical charge explains albumin handling.
2. Never show water following salt across the thick ascending limb.
3. The DCT is not the main site of water recovery.
4. Proximal transport is regulated and metabolically active, not a passive sieve.
5. Not every thin limb is identical.
6. Distal processes are segment- and cell-specific (principal versus intercalated cells).
7. Total body sodium and serum sodium concentration are different questions.
8. Urine pH does not measure total acid excretion.
9. Mineral transport is not "all passive".
10. High whole-organ blood flow does not mean uniform tissue oxygenation.
11. An observational association is never rewritten as a recommendation.
12. No preprint or draft guideline is presented as settled guidance.
13. No green "healthy" badges on teaching numbers.
14. Indexed GFR is never multiplied by concentration to give a whole-body load without de-indexing.
15. Osmolality (per kg water) and osmolarity (per L solution) are not interchanged.

---

## 6. Evidence register (all verified in PubMed or at the publisher, November 30, 2026)

| ID | Source | Type | Use |
|---|---|---|---|
| R1 | KDIGO CKD Work Group. KDIGO 2024 CKD guideline. *Kidney Int* 2024;105(4S):S117–S314. doi:10.1016/j.kint.2023.10.018 | Guideline | Module 11 bridge |
| R2 | Inker LA et al. New creatinine- and cystatin C–based equations to estimate GFR without race. *N Engl J Med* 2021;385:1737–49. doi:10.1056/NEJMoa2102953 | Development/validation study | Module 11 |
| R3 | Edwards A, McDonough AA, Ellison DH. Flow-dependent transport processes 2024. *Am J Physiol Renal Physiol* 2025;328:F627–37. doi:10.1152/ajprenal.00303.2024 | Review (indexed as editorial) | Modules 3, 4, 7 |
| R4 | Alamilla-Sanchez M et al. Understanding renal tubular function. *Pathophysiology* 2025;32(3):33. doi:10.3390/pathophysiology32030033 | Review | Modules 2, 3, 10 |
| R5 | Feraille E et al. Renal water transport in health and disease. *Pflugers Arch* 2022;474:841–52. doi:10.1007/s00424-022-02712-9 | Review | Module 6 (70%/20% figure) |
| R6 | Desai NB, Hoenig MP. Potassium homeostasis. *Adv Kidney Dis Health* 2024;31:504–13. doi:10.1053/j.akdh.2024.08.001 | Case-based review | Module 7 |
| R7 | Staruschenko A, Alexander RT, Caplan MJ, Ilatovskaya DV. Calcium signalling and transport in the kidney. *Nat Rev Nephrol* 2024;20:541–55. doi:10.1038/s41581-024-00835-z | Review | Module 9 (98% figure) |
| R8 | Geis L, Kurtz A. Oxygen sensing in the kidney. *Nephrol Dial Transplant* 2025;40:446–54. doi:10.1093/ndt/gfae225 | Review | Module 9 |
| R9 | Lake BB et al. An atlas of healthy and injured cell states and niches in the human kidney. *Nature* 2023;619:585–94. doi:10.1038/s41586-023-05769-3 | Primary observational human atlas | Module 2 |
| R10 | Hoorn EJ, Subramanya AR, Boyd-Shiwarski CR. Potassium and the kidney. *Nat Rev Nephrol* 2026;22:347–62. doi:10.1038/s41581-026-01053-5 | Review | Module 7 |
| R11 | Vallon V, Wewer Albrechtsen NJ. Metabolic control by liver–kidney crosstalk and glucagon. *Nat Rev Nephrol* 2026;22:765–83. doi:10.1038/s41581-026-01111-y | Review | Modules 8, 10 |
| R12 | Chen JJ et al. Fluid intake and kidney function: dose-response meta-analysis. *Am J Nephrol* 2026 (online Oct 16). doi:10.1159/ajn/ablag027 | Systematic review/meta-analysis, mostly observational | Module 6 |
| R13 | Imenez Silva PH, Mohebbi N. Kidney metabolism and acid–base control. *Pflugers Arch* 2022;474:919–34. doi:10.1007/s00424-022-02696-6 | Review | Modules 1, 8 |
| R14 | Benzing T, Salant D. Insights into glomerular filtration and albuminuria. *N Engl J Med* 2021;384:1437–46. doi:10.1056/NEJMra1808786 | Review | Module 2 |
| R15 | Neal B et al. Effect of salt substitution on cardiovascular events and death (SSaSS). *N Engl J Med* 2021;385:1067–77. doi:10.1056/NEJMoa2105675 | Cluster-randomized trial | Module 7 |
| R16 | Clark WF et al. Coaching to increase water intake in CKD (CKD WIT). *JAMA* 2018;319:1870–9. doi:10.1001/jama.2018.4930 | Randomized trial | Module 6 |
| R17 | Terker AS et al. Potassium modulates electrolyte balance and blood pressure through effects on distal cell voltage and chloride. *Cell Metab* 2015;21:39–50. doi:10.1016/j.cmet.2014.12.006 | Animal and cell mechanism | Module 7 |
| R18 | Gyarmati G et al. Neuronally differentiated macula densa cells regulate tissue remodeling and regeneration in the kidney. *J Clin Invest* 2024;134(11):e174558. doi:10.1172/JCI174558 | Animal mechanism with human translation | Module 4 |
| R19 | Vallon V. Glucose transporters in the kidney in health and disease. *Pflugers Arch* 2020;472:1345–70. doi:10.1007/s00424-020-02361-w | Review | Module 10 |
| R20 | Agoro R, White KE. Regulation of FGF23 production and phosphate metabolism by bone–kidney interactions. *Nat Rev Nephrol* 2023;19:185–93. doi:10.1038/s41581-022-00665-x | Review | Module 9 |
| R21 | Tanaka S, Portilla D, Okusa MD. Role of perivascular cells in kidney homeostasis, inflammation, repair and fibrosis. *Nat Rev Nephrol* 2023;19:721–32. doi:10.1038/s41581-023-00752-7 | Review | Module 9 |

The rendered pages carry these as APA 7 references built from PubMed metadata. **Search boundary:** targeted, not systematic. Full text was not available here for R10 and R11; their panels stay at the abstract-level framing above.

### Claim ledger
Kept as data beside the content (`tools/physiology/claims.json`): claim ID, exact claim, module, layer, source IDs, source location (abstract, figure, section), evidence type (established physiology · human mechanistic · animal/in-vitro mechanism · observational human · review synthesis · graded recommendation · practice point · teaching model), population, limitation, verification depth (full text · abstract · publisher extract), reviewer and review date (left empty until review happens).

---

## 7. Clinical bridge: how kidney function is measured (verified wording)

| KDIGO 2024 item | What it says (paraphrased) | Grade |
|---|---|---|
| Practice Point 1.1.1.1 | Test people at risk for and with CKD using both urine albumin and an assessment of GFR | Practice point, ungraded |
| Recommendation 1.1.2.1 | In adults at risk for CKD, use creatinine-based eGFR; if cystatin C is available, estimate the GFR category from creatinine and cystatin C combined | 1B |
| Practice Points 1.1.3.1–1.1.3.2 | Chronicity needs at least 3 months; do not assume chronicity from a single abnormal eGFR or ACR | Practice points, ungraded |
| Practice Point 1.2.2.1 | Use serum creatinine and an estimating equation for the initial assessment of GFR | Practice point, ungraded |
| Recommendation 1.2.2.1 | Use eGFRcr-cys when eGFRcr is less accurate and GFR affects clinical decisions | 1C |
| Practice Point 1.2.2.2 | Measure GFR with an exogenous filtration marker when a more accurate assessment will change treatment | Practice point, ungraded |
| Recommendation 1.2.4.1 | Use a validated estimating equation rather than serum filtration markers alone | 1D |
| Practice Point 1.2.4.2 | Avoid race in the computation of eGFR | Practice point, ungraded |

Equation performance varies by population. Derivation in US and European cohorts does not by itself establish validation in Filipino adults.

---

## 8. Teaching values (every number has a type)

| ID | Quantity | Value | Kind | Context and source |
|---|---|---|---|---|
| TV1 | Absolute GFR | 125 mL/min (180 L/day) | Scenario input | A deliberately chosen adult example; not a reference interval |
| TV2 | Plasma sodium | 140 mmol/L | Scenario input | Not an assessment of volume |
| TV3 | Filtered sodium | 25,200 mmol/day | Derived | 0.125 L/min × 140 mmol/L × 1,440 min/day |
| TV4 | Urine volume | 1.5 L/day | Scenario input | |
| TV5 | Water returned | 99.1667% | Derived | (180 − 1.5)/180 × 100 |
| TV6 | Urinary sodium | 150 mmol/day | Scenario input | |
| TV7 | Apparent net sodium recovery | 99.4048% | Derived | (25,200 − 150)/25,200 × 100 |
| TV8 | Proximal and thin-descending-limb share of filtered water | about 70% and 20% | Published physiology | Feraille 2022 (abstract) |
| TV9 | Filtered calcium reabsorbed | about 98% | Published physiology | Staruschenko 2024 (abstract) |
| TV10 | Osmole excretion | 600 mOsm/day | Scenario input | Not a dietary recommendation |
| TV11 | Urine osmolality | 100 vs 600 mOsm/kg | Scenario inputs | Water density ≈ 1 kg/L |
| TV12 | Urine volume | ≈ 6 vs 1 L/day | Derived | Osmoles ÷ Uosm |

---

## 9. Tools

### 9.1 New: Kidney Balance Explorer (`calc-kidney-balance-explorer.html`) — P0
Four calculator units on one page, in the site's calculator design layer (Calculo, Sample data, side rail with Formula & evidence):

1. **Filtered load and tubular recovery.** Inputs: absolute GFR (mL/min); plasma solute in mmol/L, or mg/dL with explicit molecular weight; optional urinary excretion per day. Outputs: filtered volume (L/day) = GFR × 1.44; filtered load (mmol/day) = GFR × P × 1.44; (mg/day) = GFR × P(mg/dL) × 14.4; net removal = load − excretion; apparent net recovery % = 100 × (load − excretion)/load. Excretion above load → "net secretion under the model assumptions", with the reasons it could also be measurement error.
2. **Water–solute balance.** Urine volume (L/day) ≈ osmoles (mOsm/day) ÷ Uosm (mOsm/kg). Presets compare one osmole load at several concentrations.
3. **Osmolar and free-water clearance** (Learn). Cosm = Uosm × V ÷ Posm; CH₂O = V − Cosm (V in mL/min). States that this is solute-free water clearance relative to all measured osmoles, not electrolyte-free water clearance, and links the existing EFWC calculator.
4. **Indexed ↔ absolute GFR.** Absolute (mL/min) = indexed eGFR × BSA ÷ 1.73; BSA by the named Mosteller convention √(height cm × weight kg ÷ 3600), labeled an approximation. Fixture: 90 and 2.0 → 104.046 mL/min. Not creatinine clearance; no dosing output.

Behavior rules (all units): explicit finite-number parsing; blanks are not zero; field-level messages; no NaN or Infinity; full internal precision; deliberate display rounding; unit switches convert existing values; units in copied and printed results; scenario labels for unusual values without silent clipping; no "normal/abnormal" labels; no prescriptions; fictional presets in the Patients view; nothing stored and nothing in the URL. Calculation core is a pure module (`assets/kidney-balance-core.js`) tested with Node.

**Fixtures (tests):** GFR 125, PNa 140, UNaV 150 → 180 L/day, 25,200 mmol/day, 99.4047619%; 600/100 → 6 L/day; 600/600 → 1 L/day; Uosm 600, Posm 300, V 1 → Cosm 2, CH₂O −1 mL/min; 90 × 2.0/1.73 → 104.04624; invariants (doubling GFR doubles load; doubling Uosm halves volume); unit round trips; blank, zero and negative inputs; net secretion.

### 9.2 Existing tools linked from the modules (not duplicated)
CKD-EPI 2021 eGFR (`calc-egfr-ckd-epi`), cystatin C eGFR (`calc-egfr-cystatin`), FENa/FEUrea (`calc-fena-feurea`), electrolyte-free water clearance (`calc-efw-clearance`), serum and urine osmolal gaps (`calc-osmolal-gap`, `calc-urine-osmolal-gap`).

### 9.3 Roadmap (P2, not in this release)
Nephron transport sandbox (qualitative), acid excretion workbench (NAE from measured components; fixture 40 + 20 − 2 = 58 mEq/day), tonicity explainer, potassium coordination map, homeostatic response timeline. Not planned: hydration targets, a "kidney health score", inferred nephron counts, bicarbonate dosing, a diagnosis engine.

---

## 10. Cases (Module 12; named, fictional)

1. **Water after merienda: Liza, 24.** Predict vasopressin suppression and dilute urine. Why the urine volume cannot be predicted without osmole data.
2. **A salty lunch: Mang Rodel, 58.** Total sodium content versus serum sodium; the delayed rise in sodium excretion; hormone and pressure signals. No exact time course.
3. **Bananas and saba: Ate Joy, 41.** Rapid cellular buffering versus later urinary removal; distal flow and sodium delivery as cofactors.
4. **Overnight fast before blood tests: Paolo, 30.** Water conservation; the kidney's role in making glucose; no quantitative share of gluconeogenesis without a source.
5. **Same creatinine, different people: Lola Carmen, 78, and Jun, 26, a weightlifter.** Creatinine generation and muscle mass; why identical values need not mean identical GFR.
6. **Acidic urine, different acid excretion: two dialysis-free adults after a protein-rich meal.** Why pH alone does not quantify ammonium or net acid excretion.

Each case: predict → reveal → mechanism → "what you cannot tell from this".

---

## 11. Explainer videos (opportunities, for the cartoon pipeline)

| # | Title | Length | Placement | Why video |
|---|---|---|---|---|
| V1 | Follow the blood, follow the filtrate | ~2 min | Module 2 hero, course home | Two paths in series are easier to see moving than to read |
| V2 | 180 liters in, 1.5 out | ~1.5 min | Module 3 | Animates the mass balance and the explorer |
| V3 | How your kidneys make concentrated urine | ~2.5 min | Module 6 | Countercurrent multiplication is the hardest picture in the course |
| V4 | How to use the Kidney Balance Explorer | ~1.5 min | Explorer page, Module 3 | Same pattern as the other calculator explainers |

Production follows the existing explainer pipeline (Piper voice, cartoon guide, watch page, Videos page group "Physiology"). Out of scope for this build; recommended next.

---

## 12. Interface and visual design

- **Bespoke within the house system.** House tokens, fonts (Inter, Manrope, Nunito Sans), master CSS, dual-mode tabs and floating controls. Course-specific styling lives in each page's second style block.
- **Course home hero:** a deep-to-light gradient band with the live filtration counter (labeled scenario), the course title, routes and a primary "Start Module 0" button.
- **Course map:** an original inline SVG nephron drawn as a path from glomerulus to collecting duct, with numbered stations; each station links to its module. A list view gives the same information without the graphic.
- **Module cards:** tile image, number, everyday question, time, layer chips, "done" check.
- **Module chrome:** a course bar under the tabs ("Module 3 of 12", 12-segment progress, previous/next), a large everyday-question band, and an editorial pager at the end.
- **Panels:** Predict (indigo), Mechanism (teal), Apply (amber outline with an "Apply" chip), What we know now (violet, with design, population and limits badges), Stop and wonder (deep navy with a gold rule). Every color is paired with a text label.
- **Equations:** typeset in HTML with a plain-language reading under each.
- **Accessibility:** WCAG 2.2 AA in light, dim, dark and E-paper; keyboard-operable reveals (`<details>` and buttons with `aria-expanded`); reduced motion stops the counter animation and shows a static value; print shows all reveals open and keeps references.
- **Images:** see the image plan (separate file). Figures appear on a page only once the image file exists, so no broken images go live.

---

## 13. Verification and acceptance

- Calculator core: Node tests for every fixture and invariant above; report actual results.
- Pages: `audit_apa_references.py`, `audit_acronym_expansion.py`, `audit_evidence_snapshot.py` and `audit_hero_abstract.py` pass for every module.
- Render checks at 390, 834 and 1280 px; light and dark; keyboard path through predict and retrieval reveals; print preview.
- Acceptance criteria from the handoff stand unchanged.

## 14. Governance

- Publication date (`article:published_time`), evidence search date (November 30, 2026) and clinical review date are separate fields.
- Before public promotion: review by a nephrologist and a physiology educator of anatomy, equations, units, examples and audience fit. Record names only after review.
- Re-check when KDIGO publishes updates, equations change, major human mechanistic evidence appears, or a correction or retraction touches a claim. Suggested full review every 12 months.
- Translations (Tagalog, Cebuano, Kapampangan) follow in a second pass once the English science is settled.
