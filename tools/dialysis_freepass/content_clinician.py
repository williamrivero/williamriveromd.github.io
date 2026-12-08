# -*- coding: utf-8 -*-
"""Dialysis is not a free pass: Clinicians tab (English only).

Every number here is in a cited source (PubMed-verified December 8, 2026) or is labeled arithmetic.
Fig tokens {{fig:fN}} and calc tokens {{calc:href|title|desc}} are expanded by build_guide.py.
"""

HERO_SUB_MD = ("Why patients often eat without limits after dialysis starts, the intermittent-clearance physiology that makes "
               "the long interdialytic interval the riskiest stretch, the KDOQI 2020 targets that raise protein while sodium, "
               "potassium and phosphorus stay controlled, and a Filipino counseling script built on a weekly rhythm.")

HERO_SUMMARY = [
 ("Problem.", "As uremic anorexia lifts after dialysis starts, appetite returns and many patients read dialysis as a license to eat freely; intermittent hemodialysis (HD) cannot keep pace with unrestricted sodium, fluid, potassium and phosphorus."),
 ("Risk.", "Deaths and cardiovascular admissions cluster after the long interdialytic interval, and interdialytic weight gain (IDWG) of 4 kg or more carries a hazard ratio of 1.25 for cardiovascular death."),
 ("Practice.", "Counsel the opposite of restriction for protein: 1.0 to 1.2 g/kg/day (Kidney Disease Outcomes Quality Initiative [KDOQI] 2020), with sodium below 2.3 g/day, potassium and phosphorus adjusted to the blood, and the strictest days placed in the long gap."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>Before kidney replacement therapy, many patients eat little: uremic retention solutes, inflammation and altered appetite hormones suppress intake, and months of dietary restriction add to it. Within weeks of starting dialysis, appetite returns. Many patients and families then treat dialysis as a free pass. Thrice-weekly hemodialysis (HD) runs about 12 of the 168 hours in a week; between sessions, sodium, water, potassium and phosphate accumulate in a saw-tooth pattern whose tallest tooth is the 68-hour weekend gap.</p>
<h4>Risk</h4>
<ul>
<li>In 32,065 patients on thrice-weekly HD, all-cause mortality was 22.1 versus 18.0 per 100 person-years on the day after the long interval, and cardiovascular admissions 44.2 versus 19.7.</li>
<li>In 34,107 HD patients, interdialytic weight gain (IDWG) of 4.0 kg or more carried a hazard ratio of 1.25 for cardiovascular death against a 1.5 to 2.0 kg reference.</li>
<li>Ultrafiltration rates above 13 mL/h/kg were associated with higher all-cause (hazard ratio 1.59) and cardiovascular (1.71) mortality.</li>
<li>Protein-energy wasting (PEW) affects 28% to 54% of dialysis patients (interquartile range of 90 studies), so restriction must never extend to protein and energy.</li>
</ul>
<h4>What to do</h4>
<ul>
<li>Prescribe protein of 1.0 to 1.2 g/kg/day for metabolically stable patients on HD and peritoneal dialysis (PD), and energy of 25 to 35 kcal/kg/day (Kidney Disease Outcomes Quality Initiative [KDOQI] 2020).</li>
<li>Limit sodium to below 100 mmol/day (2.3 g/day); adjust potassium and phosphorus intake to keep serum levels normal, weighing phosphorus bioavailability (additives over animal over plant).</li>
<li>Give binders with meals, look for nondietary causes of hyperkalemia, and remember that hypokalemia is common on PD.</li>
<li>Teach a weekly rhythm: planned special meals after an early-week session, strictest days in the long gap, no skipped or shortened sessions.</li>
</ul>
<h4>Evidence</h4>
<p>The outcome data are observational; no trial has tested weekly-rhythm counseling. The KDOQI protein recommendation for HD is graded 1C and for PD is opinion; phosphorus adjustment is 1C and potassium adjustment is opinion.</p>
<p class="ca-bottom">Dialysis restores appetite, not kidney function: raise protein, keep sodium, fluid, potassium and phosphorus in step with a part-time kidney, and protect the long gap.</p>
"""

SCORECARD = [
 ("22.1", "Deaths per 100 person-years on the day after the long gap vs 18.0 on other days (Foley 2011)"),
 ("1.25", "Hazard ratio for cardiovascular death with IDWG of 4 kg or more vs 1.5–2 kg (Kalantar-Zadeh 2009)"),
 ('1.0–1.2<span class="u">g/kg</span>', "Daily protein for metabolically stable adults on HD (1C) and PD (opinion)"),
 ("28–54%", "Interquartile range of protein-energy wasting prevalence across 90 dialysis studies (Carrero 2018)"),
]
SCORECARD_SRC = "KDOQI 2020 nutrition · KDIGO 2017 CKD-MBD"

SECTIONS = [
 {"id": "md-overview", "pill": "Two Patients", "tag": "Overview",
  "h2": "Two patients in the same unit",
  "html": """
<div class="fp-case"><div class="fp-case-lab">Three months on hemodialysis · fictional cases</div>
<p><strong>Rodel, 54</strong>, a tricycle driver from Calamba, Laguna, started hemodialysis (HD) for diabetic kidney disease 12 weeks ago. He feels better than he has in two years. "Doc, the machine cleans it all out, right?" On Mondays his interdialytic weight gain (IDWG) is 4.6 kg; his Monday potassium was 6.4 mmol/L and phosphorus 7.1 mg/dL. His wife brings lechon and buko juice from Sunday family lunches.</p>
<p><strong>Aling Nena, 71</strong>, on the next chair, heard the same warnings and took them to heart. She eats rice with a little vegetable and avoids meat and eggs "to protect the dialysis." She has lost 5 kg since starting, her serum albumin has fallen to 3.2 g/dL, and she needs help to climb onto the scale.</p>
<p class="fp-case-q"><strong>Ask yourself:</strong> both are following a rule they believe. What single message serves both, and how would you set Rodel's weekend and Aling Nena's protein? (Values are illustrative, not targets.)</p></div>
<p>Starting dialysis changes the nutritional problem rather than ending it. Uremic retention solutes, inflammation and disordered appetite signals suppress intake in advanced chronic kidney disease (CKD) (Carrero, 2011). Dialysis lifts part of that load, appetite returns, and after months of restriction many patients experience the first sessions as freedom. That feeling deserves empathy, not a lecture. It also rests on a misunderstanding: a thrice-weekly session is a part-time kidney.</p>
<p>The counseling task has two halves that pull in opposite directions. Sodium, fluid, potassium and phosphorus must stay in step with intermittent clearance, while protein and energy must <em>rise</em> above predialysis prescriptions (Ikizler et al., 2020). Patients like Rodel hear only the first half; patients like Aling Nena hear only the restrictions.</p>
<p class="key-rule">One message for both: dialysis gives back the appetite, not the kidneys. Eat better, not less.</p>
"""},

 {"id": "md-physiology", "pill": "Intermittent Clearance", "tag": "Physiology",
  "h2": "Intermittent clearance: the saw-tooth and the long gap",
  "html": """
<p>Native kidneys adjust excretion continuously to intake. Conventional HD delivers clearance in three pulses of about 4 hours (12 of 168 hours a week; arithmetic). Everything ingested in between accumulates, so plasma sodium-driven thirst, extracellular volume, potassium and phosphate rise in a saw-tooth whose amplitude scales with intake and with interval length. On a Monday-Wednesday-Friday schedule the gaps are about 44, 44 and 68 hours.</p>
{{fig:f1}}
<p><strong>The long interval is a measurable hazard.</strong> In 32,065 patients on thrice-weekly HD (End-Stage Renal Disease Clinical Performance Measures Project, 2004–2007), event rates on the day after the long interval exceeded those on other days: all-cause mortality 22.1 versus 18.0 per 100 person-years, cardiac mortality 10.2 versus 7.5, and admissions for heart failure 29.9 versus 16.9, dysrhythmia 20.9 versus 11.0 and any cardiovascular event 44.2 versus 19.7 (Foley et al., 2011). Volume and potassium accumulation are the plausible drivers; diet is the part the patient controls.</p>
<p><strong>Volume.</strong> In 34,107 HD patients, after adjustment for case mix and malnutrition-inflammation surrogates, IDWG of 4.0 kg or more carried a hazard ratio of 1.25 (95% confidence interval 1.12–1.39) for cardiovascular death compared with 1.5–2.0 kg (Kalantar-Zadeh et al., 2009). Unadjusted, higher IDWG tracked with better nutrition, a reminder that the aim is to cut sodium and fluid, not food. Large gains also force high ultrafiltration rates; rates above 13 mL/h/kg were associated with hazard ratios of 1.59 for all-cause and 1.71 for cardiovascular mortality (Flythe et al., 2011).</p>
<p><strong>Sodium drives the water.</strong> Thirst defends plasma tonicity, so water intake follows sodium intake. About 8 g of sodium chloride (NaCl; about 137 mmol of sodium) requires roughly 1 L of water to stay at a plasma sodium of 140 mmol/L (arithmetic). Fluid restriction without sodium restriction asks patients to fight osmotic thirst with willpower.</p>
<div class="fp-formula">8 g NaCl ÷ 58.4 g/mol ≈ 137 mmol Na⁺ → 137 mmol ÷ 140 mmol/L ≈ 0.98 L of retained water</div>
<p><strong>Phosphate.</strong> Phosphate removal during conventional HD is limited by its largely intracellular distribution and slow transfer to plasma; removal improves with longer or more frequent sessions and hemodiafiltration (Kuhlmann, 2010). Thrice-weekly 4-hour HD therefore rarely matches unrestricted intake, and binders plus food choice carry the rest.</p>
<p><strong>Peritoneal dialysis (PD)</strong> flattens the saw-tooth but adds dialysate glucose calories and daily peritoneal protein losses. Potassium behaves differently: in 266 PD patients, 20.3% had serum potassium below 3.5 mmol/L, and hypokalemia independently predicted mortality (hazard ratio 1.79) (Szeto et al., 2005).</p>
<p class="key-rule">Diet sets the height of every tooth; the schedule decides which tooth is tallest.</p>
"""},

 {"id": "md-targets", "pill": "KDOQI 2020 Targets", "tag": "Guidelines",
  "h2": "What the guidelines actually ask for",
  "html": """
<p>The Kidney Disease Outcomes Quality Initiative (KDOQI) 2020 nutrition guideline, written with the Academy of Nutrition and Dietetics, is the reference for adults on maintenance dialysis (Ikizler et al., 2020). The positions that matter for this conversation:</p>
<div class="table-wrap"><table class="fp-ev">
<thead><tr><th>Nutrient</th><th>Maintenance dialysis position</th><th>Grade</th></tr></thead>
<tbody>
<tr><td><strong>Protein</strong></td><td>1.0–1.2 g/kg body weight/day in metabolically stable adults, to maintain a stable nutritional status</td><td>HD 1C; PD opinion</td></tr>
<tr><td><strong>Energy</strong></td><td>25–35 kcal/kg/day, by age, sex, activity, body composition, weight goals and inflammation</td><td>1C</td></tr>
<tr><td><strong>Sodium</strong></td><td>Below 100 mmol/day (below 2.3 g/day) to lower blood pressure and improve volume control</td><td>Varies by aim</td></tr>
<tr><td><strong>Potassium</strong></td><td>Adjust dietary potassium to keep serum potassium in the normal range</td><td>Opinion</td></tr>
<tr><td><strong>Phosphorus</strong></td><td>Adjust dietary phosphorus to keep serum phosphate normal; consider the bioavailability of its sources (animal, vegetable, additives)</td><td>1C; bioavailability opinion</td></tr>
</tbody></table></div>
<p>The Kidney Disease: Improving Global Outcomes (KDIGO) 2017 chronic kidney disease–mineral and bone disorder (CKD-MBD) update likewise advises lowering elevated phosphate toward the normal range and limiting dietary phosphate, alone or with other treatments, while considering the source of the phosphate (KDIGO CKD-MBD Update Work Group, 2017).</p>
<p>Two practical consequences. First, the predialysis low-protein prescription must be explicitly retired at the start of dialysis; patients rarely change it on their own. Second, "restriction" applies to sodium, fluid and, where the blood says so, potassium and phosphorus, never to total intake.</p>
{{calc:calc-ckd-nutrition-rx.html|Nutrition Prescription Calculator|Protein, energy, sodium, potassium and phosphorus targets by stage and modality, as a printable prescription.}}
"""},

 {"id": "md-potassium", "pill": "Potassium", "tag": "Electrolytes",
  "h2": "Potassium: diet is one input among several",
  "html": """
<p>The 2018 Kidney Disease: Improving Global Outcomes (KDIGO) Controversies Conference moved the discussion from blanket restriction toward eating patterns associated with better outcomes, noting how little evidence shows that dietary change alone corrects abnormal serum potassium (Clase et al., 2020). For a patient whose Monday potassium is high, review the whole input-output ledger before blaming fruit:</p>
<ul class="fp-steps">
<li><strong>Intake:</strong> buko juice, saging, mango, durian, avocado and langka; sinigang mix, tomato products and root crops; "lite" salt (potassium chloride).</li>
<li><strong>Shift and release:</strong> metabolic acidosis, insulin deficiency or fasting in diabetes, hemolysis, tissue breakdown.</li>
<li><strong>Reduced removal:</strong> missed or shortened sessions, a high dialysate potassium, poor access flow, constipation (colonic potassium secretion rises in kidney failure), loss of residual kidney function.</li>
<li><strong>Drugs:</strong> renin-angiotensin system inhibitors, mineralocorticoid receptor antagonists, beta-blockers, trimethoprim, nonsteroidal anti-inflammatory drugs (NSAIDs).</li>
</ul>
<p>Practical counsel for the HD patient: keep high-potassium foods small and early in the week, leach root crops and leafy vegetables (cut small, boil in plenty of water, discard the water), treat constipation, and never shorten a session. On PD, check for hypokalemia before advising any restriction (Szeto et al., 2005).</p>
<div class="alert alert-red"><div class="alert-icon">⛔</div><div class="alert-body"><h4>Star fruit (balimbing) is contraindicated</h4><p>Star fruit contains a neurotoxin that accumulates in kidney failure. Among 32 uremic patients (20 on HD, 8 on PD), intractable hiccups occurred in 30 (93.75%), vomiting in 22, disturbed consciousness in 21 and seizures in 7; patients promptly treated with HD recovered, while those with severe intoxication who were untreated or treated with PD died (Neto et al., 2003). Ask about it by name; families sometimes offer it as a "healthy" fruit.</p></div></div>
{{calc:calc-potassium-load.html|Potassium Load Calculator|Estimate the potassium in a day's Filipino meals and snacks.}}
"""},

 {"id": "md-phosphorus", "pill": "Phosphorus", "tag": "CKD-MBD",
  "h2": "Phosphorus: source, ratio and binder timing",
  "html": """
<p>Protein and phosphorus intake are tightly correlated, which is why the post-dialysis rise in protein needs creates tension with phosphate control. The resolution is to choose by source and ratio rather than to cut protein (Kalantar-Zadeh et al., 2010):</p>
<ul class="fp-steps">
<li><strong>Inorganic additive phosphate</strong> (sodium phosphates, phosphoric acid, polyphosphates) in processed meats, instant noodles, processed cheese and dark colas is absorbed far more completely than organic phosphorus, and is often missing from food databases.</li>
<li><strong>Plant phosphorus</strong> in legumes and seeds is largely phytate-bound and less bioavailable.</li>
<li><strong>Phosphorus-to-protein ratio:</strong> egg white and fresh fish or poultry deliver protein with relatively little phosphorus; processed meats deliver salt and additive phosphate with it.</li>
<li><strong>Binders</strong> act only on phosphate in the gut at the same time; prescribe them with each meal and phosphate-containing snack, and match the dose to the meal rather than splitting evenly by default.</li>
</ul>
<p>Filipino counseling points: luncheon meat, hotdog, longganisa, tocino and corned beef carry both sodium and additive phosphate; fresh fish, chicken and egg are better protein choices; colas add phosphoric acid on top of fluid and sugar. The Food Label Scanner reads ingredient lists for "phos" additives.</p>
{{calc:calc-phosphorus-load.html|Phosphorus Load Calculator|Daily phosphorus from foods, with additive sources flagged.}}
"""},

 {"id": "md-pew", "pill": "Protein-Energy Wasting", "tag": "Malnutrition",
  "h2": "The opposite trap: protein-energy wasting",
  "html": """
<p>The International Society of Renal Nutrition and Metabolism (ISRNM) defines protein-energy wasting (PEW) as loss of body protein mass and fuel reserves, diagnosed from serum chemistry (low albumin, transthyretin or cholesterol), reduced body mass, reduced muscle mass and low intake (Fouque et al., 2008). A meta-analysis of 90 studies covering 16,434 dialysis patients from 34 countries found an interquartile range of PEW prevalence of 28% to 54%, with geographic region the only significant moderator (Carrero et al., 2018).</p>
<p>Dialysis itself adds to the protein requirement: in a prospective study, a single HD session removed 6.1 to 8.0 g of amino acids into the dialysate depending on the membrane, with losses rising on dialyzer reuse (Ikizler et al., 1994). That loss, together with the catabolic stimulus of the procedure, is why the KDOQI target of 1.0–1.2 g/kg/day is higher than any predialysis prescription.</p>
<p>Patients like Aling Nena, who over-apply restriction, need explicit permission and a concrete plan: an egg at breakfast, a palm-sized portion of fish or chicken at lunch and dinner, adequate rice and oil for energy, and dietitian follow-up. Screen at regular intervals (weight trend, appetite, albumin, a structured tool such as subjective global assessment), and consider oral nutritional supplements formulated for dialysis when intake falls short (Ikizler et al., 2020).</p>
<p class="key-rule">Never let "temper your diet" become "eat less." Protein and energy go up; sodium, fluid and additives come down.</p>
{{calc:calc-nutrition-screening.html|Nutrition Screening Tools|Malnutrition screening and assessment scores for kidney patients.}}
"""},

 {"id": "md-counsel", "pill": "Counseling Script", "tag": "Practice",
  "h2": "A counseling script built on a weekly rhythm",
  "html": """
<p>Patients follow a rhythm more easily than a list of forbidden foods. A four-step conversation, ideally in the first month of dialysis and repeated before Christmas and fiesta season:</p>
<div class="algo-card">
<div class="algo-header">Weekly-rhythm counseling</div>
<div class="algo-row"><div class="algo-step-num">1</div><div class="algo-content"><strong>Validate, then reframe.</strong> Acknowledge the returning appetite as recovery. Then: "Dialysis is a part-time kidney: about 12 hours a week. Between sessions, you are the kidney."</div></div>
<div class="algo-row"><div class="algo-step-num">2</div><div class="algo-content"><strong>Raise protein explicitly.</strong> Retire the predialysis low-protein diet; set 1.0–1.2 g/kg/day in household portions (egg; palm-sized fish or chicken twice daily).</div></div>
<div class="algo-row"><div class="algo-step-num">3</div><div class="algo-content"><strong>Name the load carriers.</strong> Salt (patis, toyo, bagoong, sinigang mix, processed meats), sabaw and drinks, high-potassium fruit and buko juice, colas and additive phosphate. Smaller shares of these, never less food overall.</div></div>
<div class="algo-row"><div class="algo-step-num">4</div><div class="algo-content"><strong>Set the week.</strong> Planned special meals after a Monday or Wednesday session (Tuesday or Thursday on a Tuesday-Thursday-Saturday schedule); strictest days across the long gap; morning weights; binders with meals; no skipped or shortened sessions, and early schedule changes for family events.</div></div>
</div>
<p><strong>Monitor:</strong> IDWG on long and short gaps separately, pre-dialysis potassium on the first session of the week, phosphate monthly, and weight, appetite and albumin for wasting. Refer to a renal dietitian early; KDOQI 2020 recommends medical nutrition therapy delivered by a registered dietitian nutritionist (Ikizler et al., 2020).</p>
<p><strong>Evidence limits.</strong> The mortality and IDWG associations are observational, from United States cohorts; no randomized trial has tested weekly-rhythm counseling or long-gap dietary advice. The physiology is consistent, and the advice carries little risk provided protein and energy are protected.</p>
{{fig:a3}}
{{calc:calc-idwg-fluid.html|Interdialytic Weight Gain and Fluid|IDWG as kilograms and percent of dry weight, with ultrafiltration rate.}}
"""},

 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence",
  "h2": "Evidence at a glance",
  "html": """
<div class="table-wrap"><table class="fp-ev">
<thead><tr><th>Source</th><th>Design and population</th><th>Key finding</th></tr></thead>
<tbody>
<tr><td>Foley et al., 2011</td><td>Cohort, 32,065 patients on thrice-weekly HD</td><td>Day after the long interval: mortality 22.1 vs 18.0 per 100 person-years; any cardiovascular event 44.2 vs 19.7</td></tr>
<tr><td>Kalantar-Zadeh et al., 2009</td><td>Cohort, 34,107 HD patients</td><td>IDWG ≥ 4.0 kg: hazard ratio 1.25 for cardiovascular death vs 1.5–2.0 kg</td></tr>
<tr><td>Flythe et al., 2011</td><td>Secondary analysis of the Hemodialysis (HEMO) Study, 1,846 patients</td><td>Ultrafiltration rate &gt; 13 mL/h/kg: hazard ratio 1.59 all-cause, 1.71 cardiovascular mortality</td></tr>
<tr><td>Carrero et al., 2018</td><td>Meta-analysis, 90 studies, 16,434 dialysis patients</td><td>PEW prevalence interquartile range 28–54%</td></tr>
<tr><td>Ikizler et al., 1994</td><td>Prospective, 9 HD patients, 3 membranes</td><td>6.1–8.0 g amino acids lost per session</td></tr>
<tr><td>Szeto et al., 2005</td><td>Cohort, 266 PD patients</td><td>20.3% hypokalemic; hazard ratio 1.79 for death</td></tr>
<tr><td>Neto et al., 2003</td><td>Case series, 32 uremic patients</td><td>Star fruit: hiccups 93.75%, seizures 21.8%; prompt HD curative</td></tr>
<tr><td>Ikizler et al., 2020 (KDOQI)</td><td>Guideline</td><td>Protein 1.0–1.2 g/kg/day; energy 25–35 kcal/kg/day; sodium &lt; 2.3 g/day</td></tr>
</tbody></table></div>
"""},
]

FIG_TEXT = {
 "f1": {"alt": "Line chart of one week on Monday-Wednesday-Friday hemodialysis: relative fluid weight and potassium climb between sessions and drop at each session, with the highest peak before Monday after the 68-hour weekend gap.",
        "desc": "Schematic saw-tooth of extracellular volume and serum potassium on a Monday-Wednesday-Friday schedule. Gaps of about 44, 44 and 68 hours; the tallest peak precedes the first session of the week. Schematic, not patient data.",
        "abbr": [("HD", "Hemodialysis")]},
}

GLOSSARY_ABBR = [
 ("CKD", "Chronic kidney disease"), ("CKD-MBD", "Chronic kidney disease–mineral and bone disorder"), ("HD", "Hemodialysis"),
 ("HEMO", "Hemodialysis Study (trial)"), ("IDWG", "Interdialytic weight gain"), ("ISRNM", "International Society of Renal Nutrition and Metabolism"),
 ("KDIGO", "Kidney Disease: Improving Global Outcomes"), ("KDOQI", "Kidney Disease Outcomes Quality Initiative"),
 ("NaCl", "Sodium chloride (table salt)"), ("NSAIDs", "Nonsteroidal anti-inflammatory drugs"), ("PD", "Peritoneal dialysis"),
 ("PEW", "Protein-energy wasting"),
]
GLOSSARY_TERMS = [
 ("Amino acids", "The building blocks of protein; some are lost into the dialysate at every hemodialysis session."),
 ("Binder (phosphate binder)", "A medicine taken with food that holds phosphorus in the gut so it is not absorbed."),
 ("Dry weight", "Your weight with no extra fluid, the target your team aims for at the end of each session."),
 ("Interdialytic interval", "The time between two dialysis sessions; the long interval is the weekend gap."),
 ("Leaching", "Cutting vegetables and root crops small, boiling them in plenty of water and discarding the water to lower potassium."),
 ("Phosphate additive", "Phosphorus added to processed food or drinks; it is absorbed more completely than natural phosphorus."),
 ("Protein-energy wasting", "Loss of muscle and body stores in kidney disease, with low intake and low blood protein markers."),
 ("Residual kidney function", "The kidney function and urine you still have after dialysis starts."),
 ("Ultrafiltration", "Removal of fluid by the dialysis machine; the faster it runs, the more it stresses the heart."),
 ("Uremic anorexia", "Loss of appetite caused by waste products that build up in kidney failure."),
]

GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("eating-on-dialysis.html", "Dialysis", "Eating on Dialysis", "What the evidence says about each nutrient on dialysis."),
 ("fluid-management-dialysis.html", "Dialysis", "Fluid Management and Weight Gain", "What happens between your sessions, and dry weight."),
 ("potassium-hyperkalemia-ckd.html", "Electrolytes", "Potassium and Hyperkalemia", "Why potassium rises and how to keep it safe."),
 ("phosphorus-ckd.html", "Nutrition", "Phosphorus in CKD", "Natural and additive phosphorus, binders and bones."),
 ("sodium-salt-reduction-ckd.html", "Nutrition", "Sodium and Salt Reduction", "Practical ways to eat less salt."),
 ("surviving-fiestas-holidays-ckd.html", "Nutrition", "Surviving Fiestas and Holidays", "Celebrating safely with kidney disease."),
]

CALCS_END = [
 ("calc-ckd-nutrition-rx.html", "Nutrition Prescription Calculator", "Protein, energy, sodium, potassium and phosphorus targets."),
 ("ckd-recipe-analyzer.html", "Recipe Analyzer", "Salt, potassium and phosphorus per serving of a recipe."),
 ("ckd-label-scanner.html", "Food Label Scanner", "Sodium and phosphate additives from a food label."),
 ("calc-idwg-fluid.html", "Interdialytic Weight Gain", "IDWG and ultrafiltration rate."),
 ("calc-potassium-load.html", "Potassium Load", "Potassium in a day's meals."),
 ("calc-phosphorus-load.html", "Phosphorus Load", "Phosphorus in a day's meals."),
]

FIG_TEXT.update({
 "o2": {"alt": "Clinician overview poster: after dialysis starts, temper, don't starve. Intermittent clearance (12 of 168 h; gaps of 44, 44 and 68 h), the long gap, IDWG, KDOQI 2020 protein 1.0-1.2 g/kg/day, PEW prevalence 28-54%, phosphorus by source, PD differences and a four-step counseling script.",
        "desc": "The clinician summary on one page: intermittent clearance and the long interdialytic gap, the IDWG and long-gap associations, KDOQI 2020 protein, protein-energy wasting, phosphorus by source, peritoneal dialysis differences and the four-step counseling script.",
        "abbr": [("IDWG", "Interdialytic weight gain"), ("KDOQI", "Kidney Disease Outcomes Quality Initiative"), ("PEW", "Protein-energy wasting"), ("PD", "Peritoneal dialysis"), ("HR", "Hazard ratio")]},
 "m1": {"alt": "Infographic: intermittent clearance. Saw-tooth curves of extracellular volume, potassium and phosphate over a Monday-to-Sunday week, with 44-hour short gaps and a 68-hour weekend gap; native kidney continuous versus HD three times about 4 hours.",
        "desc": "Conventional hemodialysis clears in three pulses; between them intake accumulates, and the amplitude scales with intake and interval length.",
        "abbr": [("ECV", "Extracellular volume"), ("HD", "Hemodialysis")]},
 "m2": {"alt": "Infographic: KDOQI 2020 positions. Protein 1.0-1.2 g/kg/day (HD 1C; PD opinion); energy 25-35 kcal/kg/day; sodium below 2.3 g/day; potassium and phosphate adjusted to serum; count PD dialysate glucose calories.",
        "desc": "The KDOQI 2020 nutrition positions that matter after dialysis starts, with their grades.",
        "abbr": [("KDOQI", "Kidney Disease Outcomes Quality Initiative"), ("HD", "Hemodialysis"), ("PD", "Peritoneal dialysis")]},
 "m3": {"alt": "Infographic: high Monday potassium, check the whole ledger. Intake (buko juice, saging, sinigang mix, lite salt); shift (acidosis, insulin deficiency or fasting, tissue breakdown); less removal (missed or shortened session, high dialysate potassium, constipation, lost residual function); drugs (RAS inhibitors, MRAs, beta-blockers, trimethoprim, NSAIDs).",
        "desc": "Before blaming fruit, review intake, transcellular shift, reduced removal and drugs. Diet is one input among several (KDIGO 2018 Controversies Conference).",
        "abbr": [("RAS", "Renin-angiotensin system"), ("MRA", "Mineralocorticoid receptor antagonist"), ("NSAID", "Nonsteroidal anti-inflammatory drug"), ("KDIGO", "Kidney Disease: Improving Global Outcomes")]},
 "m4": {"alt": "Infographic: phosphorus by source. Additive phosphate in processed meats, instant noodles and dark colas is absorbed far more completely; fresh fish, poultry and egg white give protein with relatively little phosphorus; plant phosphorus is phytate-bound and less bioavailable; binder with each meal and phosphate-containing snack.",
        "desc": "Resolve the protein-phosphorus tension by source and ratio rather than by cutting protein, and time binders to meals.",
        "abbr": []},
 "m5": {"alt": "Infographic: protein-energy wasting. ISRNM criteria of serum chemistry (albumin, transthyretin, cholesterol), body mass, muscle mass and dietary intake; prevalence 28-54% (interquartile range across 90 studies); each HD session loses about 6-8 g of amino acids.",
        "desc": "Protein-energy wasting is common on dialysis; protect protein and energy while limiting the load carriers.",
        "abbr": [("ISRNM", "International Society of Renal Nutrition and Metabolism"), ("PEW", "Protein-energy wasting"), ("HD", "Hemodialysis")]},
 "m6": {"alt": "Infographic: weekly-rhythm counseling in four steps: validate then reframe; raise protein to 1.0-1.2 g/kg in household portions; name the load carriers; set the week with special meals after a Monday or Wednesday session and the strictest days across the long gap.",
        "desc": "A four-step conversation for the first month of dialysis, repeated before Christmas and fiesta season. Monitor IDWG on long and short gaps separately.",
        "abbr": [("IDWG", "Interdialytic weight gain")]},
})

FIG_TEXT.update({
 "a3": {"alt": "Algorithm: Monday pre-dialysis review. From pre-dialysis weight, potassium, phosphate, appetite, weight trend and albumin, four branches: high IDWG (salt, sabaw and drinks, glucose, long versus short gap), high potassium (intake, shift, removal, drugs), high phosphate (source and binder timing), wasting signs (raise protein to 1.0-1.2 g/kg/day, renal dietitian); then set the week with the patient; on PD check for hypokalemia first.",
        "desc": "A Monday review after the long gap, built from this guide's sections: work through each abnormal value before advising restriction, then set the week with the patient.",
        "abbr": [("IDWG", "Interdialytic weight gain"), ("RAS", "Renin-angiotensin system"), ("MRA", "Mineralocorticoid receptor antagonist"), ("NSAID", "Nonsteroidal anti-inflammatory drug"), ("PD", "Peritoneal dialysis")]},
})

