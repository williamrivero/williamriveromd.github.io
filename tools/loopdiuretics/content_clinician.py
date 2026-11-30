# -*- coding: utf-8 -*-
"""Loop diuretics guide, Clinicians tab (English only), POD voice.

Blueprint: docs/loop-diuretics/GUIDE-BLUEPRINT-v2.md, Section 4. Every number here is in the cited
source (PubMed-verified November 30, 2026; ESC 2026 text read on the publisher's page). Fig tokens
{{fig:fN}} and calc tokens {{calc:href|title|desc}} are expanded by build_guide.py.
"""

HERO_SUMMARY = [
 ("Mechanism.", "Loop diuretics block the sodium-potassium-2-chloride cotransporter (NKCC2) in the thick ascending limb (TAL), which reabsorbs about 20% of filtered sodium and powers calcium and magnesium uptake; the drug must be secreted into the tubule to act."),
 ("Resistance.", "In chronic kidney disease (CKD) and heart failure, reduced delivery, post-dose sodium retention, distal adaptation and dietary sodium blunt the response."),
 ("Practice.", "Measure the response early: a 2-hour spot urine sodium of at least 70 mmol/L or urine output of at least 100 mL/h; if lower, double the dose or add acetazolamide or hydrochlorothiazide (European Society of Cardiology [ESC] 2026). These steps increase natriuresis and decongestion; none has yet reduced death or rehospitalization."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>Loop diuretics (furosemide, bumetanide, torsemide) are the first-line treatment for fluid overload in heart failure, chronic kidney disease (CKD), nephrotic syndrome and cirrhosis. Intravenous (IV) loop diuretics carry a Class I, Level A recommendation for decompensated heart failure with fluid overload in the 2026 European Society of Cardiology (ESC) guidelines.</p>
<h4>Mechanism</h4>
<p>The thick ascending limb (TAL) reabsorbs about 20% of filtered sodium, potassium and chloride, about 20% of filtered calcium and 60% to 70% of filtered magnesium, while staying nearly impermeable to water. The apical sodium-potassium-2-chloride cotransporter (NKCC2), with potassium recycling through the renal outer medullary potassium channel (ROMK), generates a lumen-positive voltage that drives paracellular calcium and magnesium uptake. Blocking NKCC2 causes natriuresis and loss of both urinary concentration and dilution, calciuria, magnesiuria and kaliuresis. The 2026 view adds three TAL cell types: TAL-α (salt, potassium secretion), TAL-β (calcium and magnesium) and TAL-γ (inner stripe), mostly from mouse data.</p>
<h4>Pharmacology and resistance</h4>
<ul>
<li>Loop diuretics are heavily protein bound, reach the lumen by organic anion transporter (OAT) secretion in the proximal tubule, and have a threshold and a ceiling dose.</li>
<li>Resistance comes from sodium intake and missed doses, poor absorption, reduced delivery in CKD, post-diuretic sodium retention, within-dose braking, distal tubule adaptation and nonsteroidal anti-inflammatory drugs (NSAIDs).</li>
</ul>
<h4>What to do</h4>
<ul>
<li>Start with 40 mg IV furosemide in diuretic-naive patients or twice the usual oral dose IV in chronic users (ESC 2026).</li>
<li>Assess response at 2 hours: urine sodium of at least 70 mmol/L, or urine output of at least 100 mL/h over 6 hours. If lower, double the IV dose and/or add acetazolamide or hydrochlorothiazide (Class IIa, Level B1); acetazolamide may be preferable in advanced CKD. Urinary sodium-guided therapy is Class IIb, Level B1.</li>
<li>A spot-urine equation predicts 6-hour sodium output after an IV loop diuretic (area under the curve 0.95 in the derivation study; 0.90 or higher in 638 validation doses).</li>
</ul>
<h4>Evidence</h4>
<p>Natriuresis-guided therapy raised 24-hour natriuresis from 345 to 409 mmol without changing death or heart failure rehospitalization (31% in both arms; PUSH-AHF). Acetazolamide raised successful decongestion from 30.5% to 42.2% without changing death or readmission (ADVOR). Hydrochlorothiazide increased weight loss but tripled kidney function impairment (CLOROTIC). A creatinine rise during effective decongestion was not associated with worse outcomes.</p>
<h4>Practice</h4>
<p>Look for the cause of resistance before adding drugs, dose often enough to cross the threshold, restrict sodium, and check potassium, magnesium and creatinine while escalating.</p>
<p class="ca-bottom">Get enough drug into the tubule, often enough, with less sodium in, and judge the response in hours by the urine, not in days by the scale.</p>
"""

SCORECARD = [
 ("20%", "Filtered sodium reclaimed by the thick ascending limb, plus 60–70% of magnesium (Ellison 2026)"),
 ('≥70<span class="u">mmol/L</span>', "2-hour spot urine sodium that marks an adequate loop diuretic response (ESC 2026)"),
 ("42%", "Successful decongestion with acetazolamide vs 30.5% placebo; death or readmission unchanged (ADVOR)"),
 ("0.95", "AUC of a spot-urine equation for a poor 6-hour natriuretic response in 50 patients (Testani 2016)"),
]
SCORECARD_SRC = "ESC 2026 heart failure · ESC/ERA 2026 CVD–CKD"

SECTIONS = [
 {"id": "md-overview", "pill": "The Job", "tag": "Overview",
  "h2": "The job, and a patient on the ward",
  "html": """
<div class="ld-case"><div class="ld-case-lab">Anasarca on the ward · fictional case</div>
<p>Ramon Villanueva, 68, a retired jeepney driver from Malolos, Bulacan, has type 2 diabetes, heart failure with preserved ejection fraction and chronic kidney disease (CKD) stage G4: estimated glomerular filtration rate (eGFR) 26 mL/min/1.73 m², urine albumin-to-creatinine ratio 900 mg/g. He has taken oral furosemide twice a day for two years. He eats tuyo and instant noodles most days. He is admitted with orthopnea and scrotal and leg edema; his weight is up 6 kg in three weeks. He receives intravenous (IV) furosemide at twice his usual oral dose. Two hours later his spot urine sodium is 48 mmol/L and urine creatinine 52 mg/dL; serum creatinine is 2.6 mg/dL. He is 165 cm tall and weighs 78 kg.</p>
<p class="ld-case-q"><strong>Ask yourself:</strong> Is he responding? The spot-urine equation predicts about 10 mmol of sodium over the next 6 hours, a poor response. Why so little, and what should change before the night shift? (Values are illustrative, not targets.)</p></div>
<p>Loop diuretics are the most prescribed drugs in nephrology and cardiology wards, and the most often under-dosed or mis-timed. The job has two halves. First, get enough drug into the tubule, often enough, while sodium intake stays below sodium output. Second, prove it worked within hours, using the urine, because weight and fluid charts arrive a day late and are often wrong (Testani et al., 2016).</p>
<p>Ramon shows every common cause of resistance at once: reduced delivery from low eGFR, two years of distal adaptation, a high-sodium diet, and an oral drug with variable absorption. The sections below take each in turn, then the 2026 guideline algorithm that tells you what to do with his urine result.</p>
<p class="key-rule">Ask "did the urine get salty?" before you ask "did he lose weight?"</p>
"""},

 {"id": "md-tal", "pill": "The TAL", "tag": "Physiology",
  "h2": "The thick ascending limb: the classic model, and why the drug works there",
  "html": """
<p>Picture a salt pump built into a waterproof pipe. The pump pulls salt out of the urine; the pipe lets no water follow. So the urine leaving the pipe is dilute, and the salt left outside the pipe makes the medulla concentrated.</p>
<p><strong>The picture has a limit.</strong> The pump also makes a voltage, and that voltage carries calcium and magnesium across the gaps between cells. Switch the pump off and you lose far more than salt.</p>
<p>The thick ascending limb (TAL) reabsorbs about 20% of filtered sodium, potassium and chloride, about 20% of filtered calcium and 60% to 70% of filtered magnesium, while staying nearly impermeable to water (Ellison et al., 2026). The chain runs like this:</p>
<ol class="ld-steps">
<li><strong>Entry.</strong> The apical sodium-potassium-2-chloride cotransporter (NKCC2, gene <em>SLC12A1</em>) carries 1 sodium, 1 potassium and 2 chloride ions into the cell, driven by the low intracellular sodium that the basolateral sodium-potassium adenosine triphosphatase (Na⁺/K⁺-ATPase) maintains.</li>
<li><strong>Recycling.</strong> Most of the potassium returns to the lumen through the renal outer medullary potassium channel (ROMK). Chloride leaves across the basolateral membrane through the kidney chloride channel b (ClC-Kb).</li>
<li><strong>Voltage.</strong> The asymmetric movement makes the lumen positive. That voltage pushes sodium (through claudin 10b) and calcium and magnesium (through claudins 16 and 19) across the tight junctions.</li>
<li><strong>Dilution and the gradient.</strong> Salt leaves without water, so tubular fluid is diluted as it rises and the medullary interstitium becomes hypertonic, which later lets vasopressin concentrate the urine.</li>
<li><strong>Sensing.</strong> At the end of the TAL the macula densa uses NKCC2 to sense chloride, driving tubuloglomerular feedback and renin release.</li>
</ol>
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Block NKCC2 and…</th><th>…you see</th></tr></thead><tbody>
<tr><td>Less sodium chloride reabsorbed</td><td>Natriuresis and diuresis</td></tr>
<tr><td>No dilution, no medullary gradient</td><td>The urine can be neither dilute nor concentrated (isosthenuria during the effect)</td></tr>
<tr><td>Lumen-positive voltage lost</td><td>Calciuria and magnesiuria; hypomagnesemia over time</td></tr>
<tr><td>More sodium delivered downstream, aldosterone high</td><td>Kaliuresis and hypokalemia; contraction alkalosis</td></tr>
<tr><td>Macula densa cannot sense chloride</td><td>Renin release</td></tr>
</tbody></table></div>
<p>Human genetics proves the model. Loss of NKCC2, ROMK, ClC-Kb or its subunit barttin causes the Bartter syndromes, which look like a lifelong loop diuretic. Mutations in claudins 16 and 19 cause familial hypomagnesemia with hypercalciuria and nephrocalcinosis. Claudin 10 mutations cause HELIX syndrome: salt wasting, hypokalemia and hypermagnesemia (Ellison et al., 2026).</p>
{{fig:f1}}
{{fig:f2}}
<p class="key-rule">Block one transporter and you change five things: salt, water, potassium, calcium and magnesium.</p>
"""},

 {"id": "md-new", "pill": "2026 View", "tag": "New Biology",
  "h2": "The 2026 view of the TAL: what changed, and what it means",
  "html": """
<p>The classic cell model comes from rabbit tubules perfused in the laboratory in the 1980s. Ellison, Edwards and Bachmann (2026) bring three revisions. Each rests mostly on rats, mice and mathematical models, and the table says so.</p>
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Revision</th><th>What the data show</th><th>Evidence type</th></tr></thead><tbody>
<tr><td>No "static head"</td><td>Luminal sodium falls along the whole TAL and approaches, but does not reach, a limiting value. Micropuncture near the macula densa measured sodium as low as about 25 mM; models predict 30 to 70 mM at the end of the TAL.</td><td>Rat micropuncture, mathematical models</td></tr>
<tr><td>Less efficient than assumed</td><td>The classic estimate had about 0.7 mole of sodium crossing passively between cells for each mole carried actively. Newer models suggest passive back-leak in the cortical TAL, so efficiency may fall below 1 there.</td><td>Mathematical models</td></tr>
<tr><td>Three cell types plus the macula densa</td><td>TAL-α: apical ROMK, ringed by claudin 10b; expresses salt-transport genes such as Ste20-related proline/alanine-rich kinase (SPAK) and a prostaglandin E2 receptor. TAL-β: basolateral inwardly rectifying potassium channel 4.1 (Kir4.1), no apical ROMK, ringed by claudins 16 and 19; expresses the parathyroid hormone receptor and the calcium-sensing receptor. TAL-γ: inner stripe of the outer medulla only; Kir4.1, claudin 10b; likely absorbs potassium.</td><td>Mouse immunofluorescence, single-nucleus RNA sequencing and functional studies; similar gene expression in human kidney</td></tr>
</tbody></table></div>
<p>Regulation got sharper too. At rest only 3% to 5% of NKCC2 sits in the apical membrane; hormones that raise cyclic adenosine monophosphate (cAMP) insert more. The with-no-lysine kinase (WNK) pathway phosphorylates NKCC2 through SPAK and oxidative stress response kinase 1 (OSR1). Calcineurin dephosphorylates NKCC2, so calcineurin inhibitors <em>may</em> stimulate TAL transport and add to volume expansion after transplantation: a hypothesis, not a proven mechanism in patients (Ellison et al., 2026).</p>
<p>The TAL also makes uromodulin (UMOD) and epidermal growth factor, both now studied as markers of kidney disease and injury (Ellison et al., 2026).</p>
<p>What changes at the bedside today? Understanding, not orders. The divalent-cation cell type explains why loop diuretics waste calcium and magnesium so reliably: the voltage that the drug abolishes is the driving force for TAL-β. Whether drugs can one day target one cell type is an open question.</p>
{{fig:f3}}
<p class="key-rule">New cell biology gives reasons to think, not reasons to change a prescription.</p>
"""},

 {"id": "md-pk", "pill": "Pharmacology", "tag": "Pharmacology",
  "h2": "Getting the drug to its target",
  "html": """
<p>Think of the drug as a key that cannot reach its lock from the blood. It has to be posted into the tubule through the proximal tubule's mailbox, then travel downstream to the TAL.</p>
<p><strong>The picture has a limit.</strong> The mailbox can be crowded. In CKD, retained organic anions compete for the same slot, and fewer nephrons share what gets through (Wilcox, 2002).</p>
<ol class="ld-steps">
<li><strong>Absorption.</strong> Oral furosemide's bioavailability averages about half and varies widely between and within patients; bumetanide and torsemide are absorbed more completely (Brater, 1998; Novak &amp; Ellison, 2022). Gut wall edema slows absorption further.</li>
<li><strong>Binding.</strong> Loop diuretics are heavily bound to albumin, so very little is filtered at the glomerulus.</li>
<li><strong>Secretion.</strong> Organic anion transporters (OATs) in the proximal tubule secrete the drug into the lumen. Uremic anions, acidosis and some drugs compete (Wilcox, 2002).</li>
<li><strong>Action.</strong> The drug binds NKCC2 from the luminal side of the TAL.</li>
</ol>
<p>The dose–response curve is sigmoid. Below a threshold, almost nothing happens; above a ceiling, more drug adds toxicity, not natriuresis. CKD shifts the curve to the right, so a larger dose is needed to cross the threshold. Heart failure and nephrotic syndrome lower the ceiling, because the rest of the nephron is avid for sodium (Brater, 1998; Hoorn &amp; Ellison, 2017).</p>
<p>The drugs act briefly: most of a dose's natriuresis is over within about 6 hours, leaving the rest of the day for sodium retention (Testani et al., 2016). For orientation only, never as a conversion order: oral furosemide 40 mg is roughly equivalent to bumetanide 1 mg, and IV furosemide is about twice as potent as oral furosemide (Brater, 1998; Novak &amp; Ellison, 2022). Torsemide is usually converted at 20 mg for 40 mg of oral furosemide, but in the TRANSFORM-Mechanism substudy (88 patients with heart failure) that conversion produced substantially more natriuresis with torsemide; about 10 mg matched 40 mg of furosemide, and the extra natriuresis came with more neurohormonal activation and no better plasma volume or weight (Rao et al., 2025). Treat any switch between loop diuretics as a new dose to titrate against the urine response.</p>
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Question</th><th>Trial</th><th>Result (absolute)</th><th>What it does not show</th></tr></thead><tbody>
<tr><td>Bolus or continuous infusion? Low or high dose?</td><td>DOSE (Diuretic Optimization Strategies Evaluation), 308 patients with acute decompensated heart failure</td><td>No significant difference in symptoms or creatinine between bolus and infusion; high dose (2.5 times the oral dose) gave more diuresis, a nonsignificant symptom trend (P = 0.06) and transient creatinine rises</td><td>Long-term outcomes; patients with very low eGFR</td></tr>
<tr><td>Torsemide or furosemide after discharge?</td><td>TRANSFORM-HF, 2,859 patients</td><td>12-month mortality 26.1% vs 26.2%</td><td>Open-label, with crossover and loss to follow-up; doses were not standardized</td></tr>
</tbody></table></div>
<p>Sources: Felker et al. (2011); Mentz et al. (2023).</p>
{{fig:f4}}
{{fig:f5}}
<p class="key-rule">If no drug reaches the lumen, no dose is high enough; if it reaches the lumen, the dose only has to cross the threshold.</p>
"""},

 {"id": "md-resist", "pill": "Resistance", "tag": "Diuretic Resistance",
  "h2": "Why loop diuretics stop working",
  "html": """
<p>Diuretic resistance is a failure to reach the intended natriuresis despite an adequate dose. In decompensated heart failure the 2026 ESC guidelines make it operational: a 2-hour spot urine sodium below 70 mmol/L or urine output below 100 mL/h over the first 6 hours (Køber et al., 2026). The useful question is not "is he resistant?" but "which of these causes is it?"</p>
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Cause</th><th>Mechanism</th><th>What you see</th><th>What helps</th></tr></thead><tbody>
<tr><td>Intake and adherence</td><td>Sodium in exceeds sodium out; missed doses</td><td>Edema despite "good" urine output; high spot urine sodium on the ward but weight up at home</td><td>Diet history, sodium restriction, pill counts</td></tr>
<tr><td>Absorption</td><td>Gut edema; variable oral furosemide bioavailability</td><td>Response to IV but not oral</td><td>IV dosing until decongested; a better-absorbed oral drug</td></tr>
<tr><td>Delivery</td><td>Low glomerular filtration rate (GFR), competing organic anions, hypoalbuminemia raising the volume of distribution</td><td>Low urine sodium after a dose</td><td>Higher dose to cross the threshold</td></tr>
<tr><td>Post-diuretic sodium retention</td><td>Short action; avid reabsorption between doses</td><td>Good 6-hour response, flat 24-hour balance</td><td>Twice-daily dosing; sodium restriction</td></tr>
<tr><td>Braking</td><td>Within-dose tolerance from volume contraction and renin–angiotensin–aldosterone and sympathetic activation</td><td>Response falls over days</td><td>Combination therapy</td></tr>
<tr><td>Distal adaptation</td><td>In rats, chronic furosemide nearly doubled the fractional volume of distal convoluted tubule (DCT) cells; in nephrotic syndrome, urinary plasmin may activate the epithelial sodium channel (ENaC)</td><td>Resistance after months of therapy</td><td>Add a thiazide (DCT) or an ENaC blocker</td></tr>
<tr><td>Drugs</td><td>Nonsteroidal anti-inflammatory drugs (NSAIDs) block prostaglandin-mediated natriuresis</td><td>New resistance after a pain reliever</td><td>Stop the NSAID</td></tr>
</tbody></table></div>
<p>Sources: Ellison &amp; Felker (2017); Novak &amp; Ellison (2022); Hoorn &amp; Ellison (2017); Wilcox (2002); Ellison, Velázquez &amp; Wright (1989); Agarwal et al. (2025).</p>
<p><strong>Disease specifics.</strong> In CKD, delivery is the main problem and the dose has to rise with falling eGFR (Wilcox, 2002; Agarwal et al., 2025). In nephrotic syndrome, avid distal reabsorption dominates; whether urinary albumin binds enough drug to matter is disputed, because clinical studies have challenged the animal data, and albumin infusion is not a routine fix (Wilcox, 2002). In heart failure, neurohormonal activation raises sodium avidity along the whole tubule (Mullens et al., 2019).</p>
{{fig:f7}}
<p class="key-rule">Diuretic resistance is a diagnosis of causes; name the cause before you add a drug.</p>
"""},

 {"id": "md-measure", "pill": "Measure", "tag": "Diuretic Response",
  "h2": "Measuring the response in hours",
  "html": """
<p>Weight and fluid balance are the traditional measures, but they come a day late and they are often wrong. In the derivation study of the spot-urine equation, the nursing-shift fluid balance correlated with measured sodium output at r = 0.66; the equation reached r = 0.91 (Testani et al., 2016).</p>
<p><strong>The ESC thresholds.</strong> About 2 hours after an IV loop diuretic, a spot urine sodium of at least 70 mmol/L, or urine output of at least 100 mL/h over the first 6 hours, marks an adequate response (Køber et al., 2026). The European Journal of Heart Failure consensus document reviews the evidence and its gaps (Meekers et al., 2025).</p>
<p><strong>The natriuretic response prediction equation.</strong> It converts one spot urine into an estimate of the whole dose's sodium output:</p>
<p class="ld-formula">Predicted 6-hour sodium output (mmol) = eGFR × (BSA ÷ 1.73) × (serum creatinine ÷ urine creatinine) × 60 × 2.5 × (urine sodium ÷ 1,000)</p>
<p>The idea is physiology, not curve-fitting: eGFR, un-indexed to body surface area (BSA), times the serum-to-urine creatinine ratio gives the instantaneous urine flow; multiply by urine sodium for the sodium excretion rate, and by a 2.5-hour time constant for the cumulative output. In 50 patients given IV bumetanide it predicted measured 6-hour sodium output with r = 0.91, and a poor response (below 50 mmol) with an area under the curve (AUC) of 0.95 (Testani et al., 2016). In 638 loop diuretic administrations the AUCs were 0.90 or higher; a nurse-driven pathway using it was followed by daily urine output rising from 1.8 to 3.0 L, a pre–post comparison, not a randomized one (Rao et al., 2021).</p>
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Predicted 6-hour sodium output</th><th>Meaning (Testani et al., 2016)</th></tr></thead><tbody>
<tr><td>Below 50 mmol</td><td>Poor: twice-daily dosing would not offset a hospital diet of about 130 mmol of sodium a day</td></tr>
<tr><td>50 to 99 mmol</td><td>Suboptimal</td></tr>
<tr><td>100 to 150 mmol</td><td>Adequate</td></tr>
<tr><td>Above 150 mmol</td><td>Excellent</td></tr>
</tbody></table></div>
<p><strong>Limits.</strong> Incomplete bladder emptying spoils both the spot sample and timed collections. The equation was built for IV dosing in heart failure; it is not validated after oral dosing, or in CKD without heart failure, nephrotic syndrome or cirrhosis. A data-driven time constant of 3.25 hours fit better in the derivation cohort but needs validation (Testani et al., 2016).</p>
<p><strong>Which eGFR equation.</strong> The equation studies used the 2009 Chronic Kidney Disease Epidemiology Collaboration (CKD-EPI) creatinine equation. The calculator below uses the race-free CKD-EPI 2021 equation, the site's standard, and says so on the page. In non-Black participants of its validation data, the 2021 equation overestimated measured GFR by a median of 3.9 mL/min/1.73 m², against 0.5 for the 2009 equation (Inker et al., 2021). Because the prediction is directly proportional to eGFR, the 2021 value usually gives a slightly higher prediction; the calculator shows the result with both equations, and accepts a measured or reported eGFR instead.</p>
<p><strong>A different question in acute kidney injury.</strong> The furosemide stress test asks about tubular function, not decongestion: in 77 critically ill patients with early acute kidney injury (AKI), less than 200 mL of urine in 2 hours after 1.0 or 1.5 mg/kg of furosemide predicted progression to stage 3 with a sensitivity of 87.1% and a specificity of 84.1% (Chawla et al., 2013).</p>
{{calc:calc-loop-diuretic-response.html|Loop Diuretic Response: Spot Urine Sodium|Predicted 6-hour sodium output from a 2-hour spot urine, with the ESC 2026 checks.}}
{{calc:calc-fst.html|Furosemide Stress Test|Urine output after a furosemide challenge in early acute kidney injury.}}
<p class="key-rule">Two hours and one urine sample tell you more than tomorrow's weight.</p>
"""},

 {"id": "md-step", "pill": "Stepped Care", "tag": "Decompensated Heart Failure",
  "h2": "Stepped decongestion under the 2026 ESC guidelines",
  "html": """
<p>The 2026 ESC heart failure guidelines give the algorithm in plain terms (Køber et al., 2026):</p>
<ol class="ld-steps">
<li><strong>Start.</strong> Diuretic-naive patients "usually respond well to 40 mg of i.v. furosemide or equivalent"; patients on chronic oral therapy should receive "i.v. doses of two times the patient's usual oral diuretic dose." Higher starting doses are considered in CKD.</li>
<li><strong>Check at 2 and 6 hours.</strong> An adequate response is a urine sodium of at least 70 mmol/L at 2 hours or urine output of at least 100 mL/h during the first 6 hours.</li>
<li><strong>If insufficient,</strong> "the loop diuretic i.v. dose can be doubled and/or a non-loop diuretic added": acetazolamide 500 mg IV once daily, or hydrochlorothiazide 25, 50 or 100 mg daily for eGFR above 50, 20 to 50, or below 20 mL/min/1.73 m². Acetazolamide "might be preferable in more advanced CKD."</li>
<li><strong>Ceiling.</strong> The highest daily IV dose is generally furosemide 600 mg, with up to 1,000 mg possible in severely impaired kidney function. Replace potassium, or add a mineralocorticoid receptor antagonist (MRA), for hypokalemia.</li>
</ol>
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Recommendation</th><th>Class</th><th>Level</th><th>Source</th></tr></thead><tbody>
<tr><td>IV loop diuretics for all patients with decompensated heart failure admitted with fluid overload</td><td>I</td><td>A</td><td>ESC 2026 heart failure</td></tr>
<tr><td>Short-term IV acetazolamide or oral hydrochlorothiazide added in patients with fluid overload previously treated with loop diuretics</td><td>IIa</td><td>B1</td><td>ESC 2026 heart failure</td></tr>
<tr><td>Urinary sodium-guided diuretic therapy during the first days of treatment</td><td>IIb</td><td>B1</td><td>ESC 2026 heart failure</td></tr>
<tr><td>In-hospital sodium-glucose cotransporter 2 (SGLT2) inhibitor after initial stabilization</td><td>I</td><td>B1</td><td>ESC 2026 heart failure</td></tr>
<tr><td>Ultrafiltration for refractory volume overload in advanced heart failure</td><td>IIb</td><td>C</td><td>ESC 2026 heart failure</td></tr>
<tr><td>Heart failure with CKD (eGFR of at least 20, on chronic loop therapy): upfront acetazolamide with adequately dosed IV loop diuretic</td><td>IIa</td><td>B1</td><td>ESC with the European Renal Association (ERA) 2026, cardiovascular disease (CVD) and CKD</td></tr>
<tr><td>Heart failure with CKD (not on kidney replacement therapy, KRT): assess diuretic response in the first days</td><td>IIa</td><td>B1</td><td>ESC/ERA 2026 CVD–CKD</td></tr>
<tr><td>Heart failure with CKD (not on KRT): upfront thiazide with adequately dosed IV loop diuretic</td><td>IIb</td><td>B1</td><td>ESC/ERA 2026 CVD–CKD</td></tr>
</tbody></table></div>
<p>Sources: Køber et al. (2026); Damman et al. (2026).</p>
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Trial</th><th>Design and size</th><th>Result (absolute)</th><th>What it does not show</th></tr></thead><tbody>
<tr><td>PUSH-AHF (Pragmatic Urinary Sodium-based algoritHm in Acute Heart Failure)</td><td>Open-label randomized controlled trial (RCT), 310; intensify if spot sodium below 70 mmol/L</td><td>24-hour natriuresis 409 vs 345 mmol; death or heart failure rehospitalization at 180 days 31% vs 31%</td><td>Any outcome benefit; single center</td></tr>
<tr><td>ENACT-HF</td><td>Non-randomized two-phase study, 401 patients, 29 centers</td><td>Day-1 natriuresis 282 vs 174 mmol; stay 5.8 vs 7.0 days</td><td>Randomized proof</td></tr>
<tr><td>Meta-analysis of natriuresis-guided protocols</td><td>3 RCTs and 2 observational studies, 933 patients</td><td>More natriuresis and diuresis at 48 hours; less creatinine doubling</td><td>Effect on death or rehospitalization</td></tr>
<tr><td>ADVOR (acetazolamide)</td><td>Double-blind RCT, 519</td><td>Successful decongestion 42.2% vs 30.5%; death or heart failure readmission 29.7% vs 27.8%</td><td>Outcome benefit</td></tr>
<tr><td>CLOROTIC (hydrochlorothiazide)</td><td>Double-blind RCT, 230, mean age 83; stopped early</td><td>Weight loss at 72 hours 2.3 vs 1.5 kg; dyspnea unchanged; kidney function impairment 46.5% vs 17.2%</td><td>Outcome benefit</td></tr>
<tr><td>3T</td><td>RCT, 60 with established resistance</td><td>Metolazone, IV chlorothiazide and tolvaptan gave similar 48-hour weight loss</td><td>Outcomes; power to detect differences</td></tr>
<tr><td>DAPA-RESIST</td><td>RCT, dapagliflozin vs metolazone</td><td>Dapagliflozin not more effective; less biochemical upset</td><td>Outcomes</td></tr>
<tr><td>EMPULSE</td><td>RCT, empagliflozin started in hospital</td><td>Clinical benefit win ratio 1.36</td><td>A pure diuretic effect</td></tr>
<tr><td>DICTATE-AHF</td><td>Open-label RCT, 240</td><td>Diuretic efficiency not significantly different; lower loop doses; higher 24-hour natriuresis</td><td>Outcome benefit</td></tr>
</tbody></table></div>
<p>Sources: Ter Maaten et al. (2023); Dauw et al. (2024); Prata et al. (2025); Mullens et al. (2022); Trullàs et al. (2023); Cox et al. (2020); Yeoh et al. (2023); Voors et al. (2022); Cox et al. (2024). In a mechanistic crossover study, empagliflozin added natriuresis to loop diuretics without potassium wasting (Griffin et al., 2020).</p>
<p><strong>Where the evidence disagrees.</strong> No trial has compared acetazolamide, a thiazide and an SGLT2 inhibitor head to head for outcomes. Acetazolamide works proximally and was well tolerated in ADVOR; hydrochlorothiazide decongests strongly but worsens kidney function and potassium more; SGLT2 inhibitors are already indicated for their own long-term benefits. Every result in this section is a surrogate (natriuresis, weight, decongestion), not survival.</p>
{{fig:f8}}
<p class="key-rule">Escalate by the urine, not by the calendar; and remember that every trial here improved a surrogate, not survival.</p>
"""},

 {"id": "md-kidney", "pill": "Creatinine", "tag": "Kidney Function",
  "h2": "Creatinine during decongestion",
  "html": """
<p>Creatinine often rises while you decongest. The question is what the rise means.</p>
<p>In a prespecified analysis of PUSH-AHF (309 patients; median eGFR 53 mL/min/1.73 m²), eGFR fell more with natriuresis-guided therapy in the first 3 days (−11.0 vs −6.9 mL/min/1.73 m²), the difference shrank by discharge, and worsening kidney function was not associated with worse outcomes. Natriuresis rose regardless of baseline eGFR, and the benefit on death or rehospitalization looked greater at lower eGFR, an interaction finding that generates a hypothesis rather than proving one (Damman et al., 2024). The 2026 ESC guidelines draw the same line: worsening kidney function with a poor diuretic response is linked to adverse outcomes, while worsening kidney function with good decongestion is not (Køber et al., 2026).</p>
<p>In practice, judge a creatinine rise against two other facts: is the patient still congested, and is the urine still salty? Slow down or stop for hypotension, hypovolemia, or dangerous potassium or sodium levels, not for a creatinine rise alone in a congested patient who is responding.</p>
<p class="key-rule">A rising creatinine in a patient who is still wet and still making salty urine is usually the price of decongestion, not a reason to stop.</p>
"""},

 {"id": "md-ckd", "pill": "CKD Clinic", "tag": "Outpatient Care",
  "h2": "Outpatients with CKD and nephrotic syndrome",
  "html": """
<p>The outpatient version of the same physiology:</p>
<ul class="ld-list">
<li><strong>Sodium first.</strong> No diuretic outruns a high-sodium diet; ask what the patient actually ate (Novak &amp; Ellison, 2022).</li>
<li><strong>Dose to the threshold, often enough.</strong> Twice-daily dosing limits post-diuretic retention; a better-absorbed loop diuretic helps when oral absorption is in doubt (Novak &amp; Ellison, 2022).</li>
<li><strong>Block the next segment.</strong> A thiazide-type diuretic adds distal blockade. In CLICK, chlorthalidone lowered 24-hour systolic blood pressure by 10.5 mm Hg more than placebo in CKD stage 4 with poorly controlled hypertension, with more hypokalemia and reversible creatinine rises; it was a blood-pressure trial, not an edema trial (Agarwal et al., 2021).</li>
<li><strong>Mineralocorticoid receptor antagonists</strong> help diuretic-resistant overload and resistant hypertension; <strong>SGLT2 inhibitors</strong> are used for their own kidney and heart indications (Agarwal et al., 2025).</li>
<li><strong>Nephrotic syndrome.</strong> Distal sodium avidity dominates. ENaC blockade with amiloride or triamterene is a mechanism-based add-on described in case-based review (Hoorn &amp; Ellison, 2017); lowering albuminuria with renin–angiotensin blockade helps the diuretic too (Wilcox, 2002).</li>
<li><strong>Dialysis with residual urine.</strong> The aim is to keep the urine the patient still makes. <em>Our practice</em> (a practice approach, not trial evidence): ultrafiltration is not pushed aggressively, because rapid fluid removal and intradialytic hypotension can injure the remaining nephrons; interdialytic fluid and salt limits are stricter instead; when fluid still accumulates, we add an extra session or lengthen session time rather than raise the ultrafiltration rate; and a low-dose loop diuretic may be given on non-dialysis days. Loop diuretics support urine volume and sodium excretion. In a randomized trial of 61 patients starting continuous ambulatory peritoneal dialysis, furosemide 250 mg daily increased urine volume and urinary sodium excretion over 12 months, while urine volume fell without it; residual creatinine and urea clearance declined at the same rate in both groups (Medcalf et al., 2001). So the drug supports volume control, not the remaining kidney function itself; the decision is individual, and there are no outcome trials in hemodialysis (Agarwal et al., 2025).</li>
</ul>
<p class="key-rule">In CKD, the dose that works is the dose that crosses the threshold, given often enough, with less salt in.</p>
"""},

 {"id": "md-safety", "pill": "Safety", "tag": "Adverse Effects",
  "h2": "Adverse effects and monitoring",
  "html": """
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Effect</th><th>Mechanism</th><th>What to do</th></tr></thead><tbody>
<tr><td>Hypovolemia, hypotension, prerenal AKI</td><td>Removal faster than refill from the interstitium</td><td>Reassess congestion; slow or pause</td></tr>
<tr><td>Hypokalemia, contraction alkalosis</td><td>Distal sodium delivery with high aldosterone</td><td>Replace potassium; consider an MRA</td></tr>
<tr><td>Hypomagnesemia</td><td>Loss of the TAL voltage that drives paracellular magnesium uptake</td><td>Check and replace</td></tr>
<tr><td>Hyponatremia</td><td>Less often than with thiazides, because loop diuretics also weaken medullary concentration</td><td>Check sodium during escalation</td></tr>
<tr><td>Hyperuricemia and gout</td><td>Volume contraction raises urate reabsorption</td><td>Treat flares; review the dose</td></tr>
<tr><td>Ototoxicity</td><td>Rapid high IV doses, especially with other ototoxic drugs</td><td>Avoid rapid boluses of very large doses</td></tr>
<tr><td>Blunted response</td><td>NSAIDs</td><td>Stop the NSAID</td></tr>
</tbody></table></div>
<p><strong>Sulfonamide allergy.</strong> Furosemide, bumetanide and torsemide carry a sulfonamide group, but they lack the arylamine group linked to allergy to sulfonamide antibiotics. In a cohort of 969 patients with a prior reaction to a sulfonamide antibiotic, 9.9% reacted to a later sulfonamide nonantibiotic (1.6% without that history), yet their risk after a penicillin was even higher; the association reflects a general predisposition to drug allergy rather than cross-reactivity (Strom et al., 2003). A past reaction to a sulfonamide antibiotic is therefore not by itself a reason to withhold a loop diuretic; ask what the reaction was. Ethacrynic acid, the loop diuretic without a sulfonamide group, is reserved for a documented serious reaction to a loop diuretic itself. Monitor electrolytes and creatinine during escalation (Brater, 1998; Novak &amp; Ellison, 2022; Køber et al., 2026).</p>
{{fig:f10}}
<p class="key-rule">Every extra liter out is also potassium and magnesium out: check both while you escalate.</p>
"""},

 {"id": "md-ph", "pill": "Philippines", "tag": "Philippine Practice",
  "h2": "Philippine practice",
  "html": """
<p>Furosemide is the loop diuretic most widely registered in the Philippines, in oral and IV forms. In the site's Drug Index (checked November 30, 2026; check again before prescribing), IV furosemide is registered as 10 mg/mL ampules; bumetanide has one registration (1 mg tablet); acetazolamide has one, a 250 mg oral tablet, and <strong>no IV acetazolamide is registered</strong>; metolazone (5 mg tablet) is listed as pending license renewal; torsemide has none. Hydrochlorothiazide is widely registered as 12.5, 25 and 50 mg tablets, so the ESC doses of 25, 50 and 100 mg can be given with available strengths.</p>
<p>The practical consequence: on Philippine wards the ESC algorithm usually runs on IV furosemide with hydrochlorothiazide as the add-on. ADVOR tested IV acetazolamide 500 mg; oral acetazolamide was not tested there, so using the oral tablet instead is an extrapolation and should be labeled as such in the chart (Mullens et al., 2022).</p>
<p>Spot urine sodium and creatinine are inexpensive, widely available laboratory tests. The limiting step is workflow, and a simple ward routine covers it: write the exact time of the IV dose on the chart; about 2 hours later collect a fresh spot sample (from a catheter's sampling port, never from the drainage bag, which holds hours of older urine); send urine sodium and urine creatinine together with the day's serum creatinine; and have the result read the same shift, so a poor response is acted on before the next scheduled dose. Where a laboratory cannot turn the sample around within the shift, 6-hour urine output measured at the bedside is the ESC alternative. The dietary history in the patient tab (patis, toyo, bagoong, dried fish, instant noodles, canned meats) is where most outpatient resistance starts. We found no Philippine outcome data on natriuresis-guided therapy in PubMed (searched November 30, 2026).</p>
<p class="key-rule">The most available tools are the cheapest: a spot urine, a scale, and a conversation about salt.</p>
"""},

 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence",
  "h2": "Evidence table, and what is still uncertain",
  "html": """
<div class="table-wrap"><table class="ld-ev">
<thead><tr><th>Question</th><th>Best evidence</th><th>Result</th><th>Certainty, and what it does not show</th></tr></thead><tbody>
<tr><td>Does urinary sodium-guided therapy help?</td><td>PUSH-AHF RCT; ENACT-HF; meta-analysis</td><td>More natriuresis and diuresis; shorter stay in ENACT-HF</td><td>Moderate for surrogates; no proven effect on death or rehospitalization (ESC Class IIb)</td></tr>
<tr><td>Which second diuretic?</td><td>ADVOR, CLOROTIC, 3T, DAPA-RESIST</td><td>All improve decongestion; harms differ</td><td>No head-to-head outcome trial</td></tr>
<tr><td>Bolus or infusion; high or low dose?</td><td>DOSE</td><td>No significant difference on coprimary endpoints</td><td>Moderate; small trial, short follow-up</td></tr>
<tr><td>Torsemide over furosemide?</td><td>TRANSFORM-HF</td><td>Same 12-month mortality</td><td>Limited by crossover and loss to follow-up</td></tr>
<tr><td>Can a spot urine predict the response?</td><td>Testani 2016; Rao 2021</td><td>AUC 0.95 and 0.90 or higher</td><td>Validated after IV dosing in heart failure only</td></tr>
<tr><td>Are there three TAL cell types?</td><td>Ellison 2026 review of mouse and human data</td><td>TAL-α, TAL-β, TAL-γ</td><td>Mostly mouse; no clinical application yet</td></tr>
</tbody></table></div>
<p><strong>Still uncertain:</strong> whether natriuresis-guided therapy changes hard outcomes; the best second drug in CKD; how well the prediction equation works outside heart failure; what TAL cell types mean for drug design; and Philippine outcome data.</p>
"""},
]

FIG_TEXT = {
 "f1": {"alt": "Diagram of one nephron showing where each diuretic class acts: acetazolamide and SGLT2 inhibitors in the proximal tubule, loop diuretics in the thick ascending limb, thiazides in the distal convoluted tubule, and amiloride and mineralocorticoid receptor antagonists in the collecting duct.",
        "desc": "Sequential nephron blockade: where each diuretic class acts along the nephron.",
        "abbr": [("SGLT2", "Sodium-glucose cotransporter 2"), ("TAL", "Thick ascending limb"), ("DCT", "Distal convoluted tubule"), ("MRA", "Mineralocorticoid receptor antagonist")]},
 "f2": {"alt": "Thick ascending limb cell with NKCC2 on the luminal side, potassium recycling through ROMK, chloride exit through ClC-Kb, the Na/K-ATPase on the blood side, a lumen-positive voltage and paracellular sodium, calcium and magnesium flow; furosemide blocks NKCC2 from the lumen.",
        "desc": "The classic thick ascending limb cell model, and the five consequences of blocking NKCC2.",
        "abbr": [("NKCC2", "Sodium-potassium-2-chloride cotransporter 2"), ("ROMK", "Renal outer medullary potassium channel"), ("ClC-Kb", "Kidney chloride channel b"), ("TAL", "Thick ascending limb")]},
 "f3": {"alt": "Mosaic of thick ascending limb cells: TAL-alpha cells with apical ROMK ringed by claudin 10b, TAL-beta cells with basolateral Kir4.1 ringed by claudins 16 and 19, and TAL-gamma cells in the inner stripe; labeled as mostly mouse data.",
        "desc": "The 2026 view: three thick ascending limb cell types plus the macula densa, mostly from mouse studies.",
        "abbr": [("TAL", "Thick ascending limb"), ("ROMK", "Renal outer medullary potassium channel"), ("Kir4.1", "Inwardly rectifying potassium channel 4.1"), ("ISOM", "Inner stripe of the outer medulla")]},
 "f4": {"alt": "Path of a loop diuretic from the gut to the bloodstream bound to albumin, secreted by organic anion transporters in the proximal tubule into the lumen, and acting on the thick ascending limb; blockers shown at each step: gut edema, uremic anions, low albumin.",
        "desc": "How a loop diuretic reaches its target, and where kidney disease, nephrotic syndrome and gut edema block the path.",
        "abbr": [("OAT", "Organic anion transporter"), ("TAL", "Thick ascending limb"), ("CKD", "Chronic kidney disease")]},
 "f5": {"alt": "Sigmoid dose-response curves of natriuresis against log dose: normal, shifted right in chronic kidney disease, and with a lower ceiling in heart failure and nephrotic syndrome; threshold and ceiling marked.",
        "desc": "Threshold and ceiling: why kidney disease needs a larger dose and heart failure has a lower maximum response.",
        "abbr": [("CKD", "Chronic kidney disease")]},
 "f7": {"alt": "Infographic of the causes of diuretic resistance along the path from intake to the collecting duct, each paired with its remedy.",
        "desc": "Causes of diuretic resistance and the remedy matched to each.",
        "abbr": [("DCT", "Distal convoluted tubule"), ("ENaC", "Epithelial sodium channel"), ("NSAID", "Nonsteroidal anti-inflammatory drug")]},
 "f8": {"alt": "Journal-style flowchart of the 2026 ESC decongestion algorithm: starting IV loop dose, 2-hour urine sodium and 6-hour urine output checks, continue if adequate, otherwise double the dose and/or add acetazolamide or hydrochlorothiazide by eGFR, and reassess.",
        "desc": "The 2026 ESC stepped decongestion algorithm, with the response thresholds.",
        "abbr": [("ESC", "European Society of Cardiology"), ("IV", "Intravenous"), ("HCTZ", "Hydrochlorothiazide"), ("eGFR", "Estimated glomerular filtration rate")]},
 "f10": {"alt": "Body map of loop diuretic adverse effects: hypotension, hypokalemia and hypomagnesemia, alkalosis, gout, ototoxicity, NSAID interaction, and laboratory monitoring.",
         "desc": "Adverse effects of loop diuretics and what to monitor.",
         "abbr": [("NSAID", "Nonsteroidal anti-inflammatory drug"), ("AKI", "Acute kidney injury")]},
}

GLOSSARY_ABBR = [
 ("AKI", "Acute kidney injury"), ("AUC", "Area under the (receiver operating characteristic) curve"), ("BSA", "Body surface area"),
 ("cAMP", "Cyclic adenosine monophosphate"), ("CKD", "Chronic kidney disease"), ("CKD-EPI", "Chronic Kidney Disease Epidemiology Collaboration equation"),
 ("ClC-Kb", "Kidney chloride channel b"), ("CVD", "Cardiovascular disease"), ("DCT", "Distal convoluted tubule"),
 ("DOSE", "Diuretic Optimization Strategies Evaluation trial"), ("eGFR", "Estimated glomerular filtration rate"), ("ENaC", "Epithelial sodium channel"),
 ("ERA", "European Renal Association"), ("ESC", "European Society of Cardiology"), ("FDA", "Food and Drug Administration"),
 ("GFR", "Glomerular filtration rate"), ("HCTZ", "Hydrochlorothiazide"), ("IV", "Intravenous"), ("Kir4.1", "Inwardly rectifying potassium channel 4.1"),
 ("KRT", "Kidney replacement therapy (dialysis or transplant)"), ("MRA", "Mineralocorticoid receptor antagonist"),
 ("Na⁺/K⁺-ATPase", "Sodium-potassium adenosine triphosphatase (the sodium pump)"), ("NKCC2", "Sodium-potassium-2-chloride cotransporter 2"),
 ("NSAIDs", "Nonsteroidal anti-inflammatory drugs"), ("OAT", "Organic anion transporter"), ("OSR1", "Oxidative stress response kinase 1"),
 ("PUSH-AHF", "Pragmatic Urinary Sodium-based algoritHm in Acute Heart Failure trial"), ("RCT", "Randomized controlled trial"),
 ("ROMK", "Renal outer medullary potassium channel"), ("SGLT2", "Sodium-glucose cotransporter 2"),
 ("SPAK", "Ste20-related proline/alanine-rich kinase"), ("TAL", "Thick ascending limb"), ("UMOD", "Uromodulin"), ("WNK", "With-no-lysine kinase"),
]
GLOSSARY_TERMS = [
 ("Bartter syndrome", "An inherited condition in which the thick ascending limb does not reabsorb salt properly; it behaves like a lifelong loop diuretic."),
 ("Bioavailability", "The share of a swallowed dose that reaches the bloodstream."),
 ("Braking", "A fall in diuretic response over hours to days of treatment as the body defends its volume."),
 ("Ceiling dose", "The dose above which a diuretic gives no more natriuresis, only more side effects."),
 ("Claudin", "A tight-junction protein that sets which ions can pass between cells."),
 ("Decongestion", "Removal of excess salt and water until signs of fluid overload are gone."),
 ("Diuretic resistance", "Too little salt and water loss despite an adequate diuretic dose."),
 ("Macula densa", "Cells at the end of the thick ascending limb that sense salt and signal the glomerulus and the renin system."),
 ("Natriuresis", "Loss of sodium in the urine."),
 ("Paracellular", "Passing between cells through the tight junctions rather than through the cells."),
 ("Post-diuretic sodium retention", "Avid sodium reabsorption once a diuretic dose wears off."),
 ("Sequential nephron blockade", "Combining diuretics that act on different nephron segments."),
 ("Threshold dose", "The smallest dose that produces any natriuresis."),
 ("Thick ascending limb", "The water-tight segment of the loop of Henle that reabsorbs salt and dilutes the urine."),
 ("Tubuloglomerular feedback", "The macula densa's adjustment of glomerular filtration according to the salt reaching it."),
]

GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("heart-failure-ckd.html", "Heart and Kidneys", "Heart Failure and CKD", "How a weak heart and weak kidneys make each other worse."),
 ("nephrotic-syndrome.html", "Glomerular Disease", "Nephrotic Syndrome", "Protein loss, swelling and the treatments that help."),
 ("sodium-salt-reduction-ckd.html", "Nutrition", "Sodium and Salt Reduction in CKD", "Practical ways to eat less salt."),
 ("normal-kidney-physiology-05-sodium-and-volume.html", "Physiology", "Sodium and Volume", "How the kidney sets the body's salt and water."),
 ("fluid-management-dialysis.html", "Dialysis", "Fluid Management on Dialysis", "Fluid limits, dry weight and residual urine."),
 ("cardio-kidney-metabolic-syndrome.html", "Heart and Kidneys", "Cardio-Kidney-Metabolic Syndrome", "One connected disease of heart, kidney and metabolism."),
]

CALCS_END = [
 ("calc-loop-diuretic-response.html", "Loop Diuretic Response: Spot Urine Sodium", "Predicted 6-hour sodium output and the ESC 2026 checks."),
 ("calc-fst.html", "Furosemide Stress Test", "Urine output after a furosemide challenge in early AKI."),
 ("calc-egfr-ckd-epi.html", "eGFR (CKD-EPI 2021)", "Kidney function from creatinine."),
 ("calc-fena-feurea.html", "FENa and FEUrea", "Fractional excretion of sodium and urea."),
 ("calc-urine-output-fluid-balance.html", "Urine output and fluid balance", "Hourly urine output and net balance."),
 ("calc-sodium-intake.html", "Sodium intake", "Daily sodium from foods and seasonings."),
]
