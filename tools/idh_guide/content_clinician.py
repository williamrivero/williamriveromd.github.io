# -*- coding: utf-8 -*-
"""Intradialytic hypotension: Clinicians tab (English only).

Seed paper: Beige, Hausschild, Hecking & Mussnig, Nephrol Dial Transplant 2026 (gfag250), "Treatment standards for
hypotension on hemodialysis: physiology-based phenotyping of acute and chronic scenarios". Every other number is from a
PubMed-verified source in refs.json (checked December 9, 2026) or is labeled arithmetic.
Fig tokens {{fig:xN}} and calc tokens {{calc:href|title|desc}} are expanded by build_guide.py.
"""

HERO_SUB_MD = ("A physiology-first approach to intradialytic hypotension (IDH): five phenotypes built on three pillars "
               "(preload, cardiac performance, vascular tone), a rescue sequence for the acute event, an objective volume "
               "work-up for the chronic patient, and what each prevention lever can and cannot do, adapted to Philippine units.")

HERO_SUMMARY = [
 ("Concept.", "Intradialytic hypotension (IDH) is a perfusion problem, not a number: a nadir systolic blood pressure (SBP) below 90 mmHg tracks mortality best, while symptom- and intervention-based definitions did not."),
 ("Acute.", "Stop ultrafiltration (UF), lay the patient flat with legs raised, give 100 to 250 mL saline, then phenotype at the bedside: early allergic-type reactions need dialyzer substitution and, if anaphylactic, intramuscular adrenaline."),
 ("Chronic.", "Measure volume objectively, lower UF stress, then correct by phenotype: raise target weight in true hypovolemia, remove fluid more gently in refill mismatch, accept some overload with limited cardiac reserve."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>Intradialytic hypotension (IDH) is the commonest complication of hemodialysis (HD). In a meta-analysis, 10.1% of sessions met the European Best Practice Guideline (EBPG) definition and 11.6% a nadir systolic blood pressure (SBP) below 90 mmHg. Across definitions, an absolute nadir SBP below 90 mmHg in at least 30% of sessions was most strongly associated with mortality; symptom- and intervention-based criteria were not.</p>
<h4>Mechanism</h4>
<p>Blood pressure equals cardiac output times systemic vascular resistance. IDH arises when ultrafiltration (UF) outruns vascular refilling (falling preload), when the heart cannot raise output (limited cardiac reserve), or when vascular tone fails (allergy, autonomic imbalance, warm dialysate, vasodilators). The endpoint is hypoperfusion of heart, brain and gut; myocardial stunning occurred in 64% of prevalent HD patients in one cohort.</p>
<h4>Five phenotypes</h4>
<ul>
<li>Acute: (1) allergic or material-incompatibility event; (2) autonomic imbalance, often postprandial.</li>
<li>Chronic: (3) true hypovolemia from a target weight set too low; (4) UF–refill mismatch despite whole-body overload; (5) limited cardiac reserve.</li>
</ul>
<h4>What to do</h4>
<ul>
<li>Any acute event: stop or reduce UF, Trendelenburg, 100–250 mL isotonic saline; consider ending the session after a first or severe event, an anaphylactoid pattern or a suspected cardiac event.</li>
<li>Anaphylaxis: adrenaline 0.5 mg intramuscularly, tryptase, switch the dialyzer, no rechallenge.</li>
<li>Chronic: objective volume assessment, UF rate below 10–13 mL/kg/h, longer or more frequent sessions, then phenotype-directed correction; review antihypertensive timing, meals and adrenal function.</li>
</ul>
<h4>Evidence</h4>
<p>Most single measures lack outcome trials. Albumin was not better than saline; personalized cooler dialysate did not reduce cardiovascular events in MyTEMP; midodrine use was associated with worse outcomes in an observational cohort; dialysate sodium of 138 mmol/L or lower was associated with higher mortality.</p>
<p class="ca-bottom">Treat the perfusion, not the number: rescue every acute event the same way, then find the phenotype, because the chronic types look alike and need opposite corrections.</p>
"""

SCORECARD = [
 ("&lt;90<span class=\"u\">mmHg</span>", "Nadir systolic BP that best tracked mortality among IDH definitions (Flythe 2015)"),
 ("10–12%", "Sessions complicated by IDH, EBPG or nadir-90 definition (Kuipers 2019 meta-analysis)"),
 ("1.31", "Adjusted HR for death with UF rate above 13 mL/h/kg (Assimon 2016, 118,394 patients)"),
 ("2.4%", "HD patients with a hypersensitivity reaction needing a dialyzer change (Esteras 2018)"),
]
SCORECARD_SRC = "Beige et al., NDT 2026 treatment standards"

SECTIONS = [
 {"id": "md-overview", "pill": "Two Patients", "tag": "Overview",
  "h2": "Same drop, different patients",
  "html": """
<div class="fp-case"><div class="fp-case-lab">Twice-weekly hemodialysis · fictional cases</div>
<p><strong>Mang Ernesto, 66</strong>, from San Fernando, Pampanga, has diabetic kidney disease and has been on hemodialysis (HD) twice a week for three years. His Monday interdialytic weight gain (IDWG) is often 4 kg. Every session he cramps in the last hour, his systolic blood pressure (SBP) falls to the 80s, and the nurse gives saline so he can "finish his kilos." He still has ankle edema.</p>
<p><strong>Ate Joy, 48</strong>, on the next chair, lost 6 kg after a hospital admission for pneumonia two months ago. Her target weight was never changed. Her pre-dialysis SBP is 100 mmHg, she is dizzy by the third hour, and she leaves "washed out" for the rest of the day.</p>
<p class="fp-case-q"><strong>Ask yourself:</strong> both have the same bedside picture. Which one needs a higher target weight, and which one needs gentler removal of fluid that is really there? (Values are illustrative.)</p></div>
<p>Intradialytic hypotension (IDH) is a syndrome of impaired organ perfusion, not merely a low reading (Beige et al., 2026). The treatment-standards paper by Beige and colleagues organizes it into two entry scenarios and five phenotypes. In the acute scenario, blood pressure (BP) falls unexpectedly within minutes in a patient who started normally. In the chronic scenario, hypotension recurs predictably across sessions, often with a low pre-dialysis BP, with or without symptoms. The same patient can move from one to the other.</p>
<p>The practical point is uncomfortable: the three chronic phenotypes are often clinically indistinguishable, yet the correct move for one is the wrong move for another. Mang Ernesto probably has fluid in the interstitium that will not refill fast enough; Ate Joy probably has a target weight that no longer fits her body.</p>
<p class="key-rule">Rescue every acute event the same way. Then find the phenotype, because the corrections diverge.</p>
"""},

 {"id": "md-definition", "pill": "Definition", "tag": "Definition and Burden",
  "h2": "Which definition matters",
  "html": """
<p>Definitions vary: absolute nadir thresholds, relative falls, symptoms, or the need for an intervention. In 1,409 patients from the HEMO Study and 10,392 from a large dialysis organization, an absolute nadir SBP below 90 mmHg (in at least 30% of baseline sessions) was most potently associated with mortality in patients whose pre-dialysis SBP was below 160 mmHg; with pre-dialysis SBP of 160 mmHg or more, a nadir below 100 mmHg performed best. Definitions built on symptoms, interventions or the size of the fall were not associated with outcome, and adding them to the nadir did not strengthen the association (Flythe et al., 2015).</p>
<p>The burden is lower than often quoted. A meta-analysis found IDH in 10.1% of sessions by the European Best Practice Guideline (EBPG) definition and 11.6% by the nadir-below-90 definition; diabetes, higher IDWG, female sex and lower body weight were the recurring risk factors (Kuipers et al., 2019).</p>
<p>Two consequences for practice. First, record the intradialytic nadir, not only pre- and post-dialysis BP. Second, recurrent <em>asymptomatic</em> nadirs below 90 mmHg do not need acute rescue without signs of hypoperfusion, but they deserve the same systematic work-up as symptomatic ones (Beige et al., 2026).</p>
<p><strong>Why it matters.</strong> Hypoperfusion during HD injures the organs with the least reserve. In 70 prevalent HD patients, 64% had significant myocardial stunning during dialysis; IDH and ultrafiltration (UF) volume were independent determinants, and stunning was associated with higher 12-month mortality (Burton et al., 2009). Brain and splanchnic perfusion also fall during HD (Beige et al., 2026).</p>
"""},

 {"id": "md-physiology", "pill": "Three Pillars", "tag": "Physiology",
  "h2": "Three pillars: preload, pump and tone",
  "html": """
{{fig:m1}}
<p>Arterial BP is cardiac output times systemic vascular resistance (SVR), and cardiac output is stroke volume times heart rate. During HD, three determinants hold the pressure up (Beige et al., 2026):</p>
<ul class="fp-list">
<li><strong>Preload.</strong> UF removes water from plasma; the circulating volume is sustained only by refilling from the interstitium, governed by hydrostatic and oncotic gradients, interstitial compliance and sympathetic venoconstriction. When UF exceeds refill capacity, venous return and stroke volume fall.</li>
<li><strong>Cardiac performance.</strong> Contractility, rate, rhythm and valves. Limited cardiac reserve is near-universal in maintenance HD; beta-blockade, autonomic neuropathy and arrhythmia blunt the compensatory rise in output.</li>
<li><strong>Vascular tone.</strong> The arteriolar and venous constriction that defends pressure. It is lost with anaphylactic or complement-mediated reactions, parasympathetic breakthrough, warm dialysate, vasodilator drugs, chronic microinflammation, splanchnic pooling after a meal, and adrenal insufficiency.</li>
</ul>
<p><strong>The refill equation in plain terms.</strong> A patient who gains 4 kg between sessions and dialyzes for 4 hours needs 1,000 mL/h of UF; at 60 kg that is about 16.7 mL/kg/h (arithmetic). The same gain over a 2.5-hour shortened session needs 1,600 mL/h, about 26.7 mL/kg/h. Refill capacity does not scale up to match.</p>
<div class="fp-formula">UF rate (mL/kg/h) = fluid to remove (mL) ÷ session hours ÷ body weight (kg) · 4,000 mL ÷ 4 h ÷ 60 kg ≈ 16.7 mL/kg/h</div>
<p>Most IDH episodes come with a fall, not a rise, in cardiac output, so inflammation likely modifies vascular tone rather than producing a septic, hyperdynamic state (Beige et al., 2026).</p>
{{calc:calc-ultrafiltration-rate.html|Ultrafiltration Rate Calculator|UF rate in mL/kg/h from weight gain, session length and body weight.}}
"""},

 {"id": "md-phenotypes", "pill": "Five Phenotypes", "tag": "Phenotypes",
  "h2": "The five phenotypes",
  "html": """
{{fig:m2}}
<div class="table-wrap"><table class="fp-ev">
<thead><tr><th>Phenotype</th><th>Main defect</th><th>Bedside and tool clues</th><th>Correction</th></tr></thead>
<tbody>
<tr><td><strong>1 · Acute allergic or material event</strong></td><td>Vascular tone</td><td>Abrupt drop early in the session, often within 20–30 minutes; may recur with a specific dialyzer; dyspnea, flushing, urticaria, pruritus, wheeze, gastrointestinal symptoms, or isolated hypotension</td><td>Stop the session; anaphylaxis pathway if criteria met; switch dialyzer (and bloodlines if needed); no rechallenge</td></tr>
<tr><td><strong>2 · Acute autonomic (often postprandial)</strong></td><td>Tone, with or without preload</td><td>Disproportionate symptoms (vomiting, syncope, incontinence) with a modest BP fall; no heart-rate rise or frank bradycardia; meal before or during HD; diabetic neuropathy</td><td>Rescue; small meals, none just before or during HD; consider cooler dialysate</td></tr>
<tr><td><strong>3 · Chronic true hypovolemia</strong></td><td>Preload</td><td>Predictable drop toward the end; low pre-dialysis BP; little or no fluid overload on bioimpedance; low absolute blood volume; recent loss of body mass</td><td>Raise target weight toward objective euvolemia; relax UF goal; stop repeated rescue boli</td></tr>
<tr><td><strong>4 · Chronic UF–refill mismatch</strong></td><td>Preload (impaired refilling)</td><td>Edema despite hypotension; target rarely reached; whole-body overload with low blood volume; steep relative blood volume (RBV) fall; cramps</td><td>Keep removing fluid, more slowly: longer or more frequent sessions, cooler dialysate, individualized sodium, nutrition for oncotic deficit</td></tr>
<tr><td><strong>5 · Limited cardiac reserve</strong></td><td>Pump</td><td>Low BP despite overload; flat RBV curve; dilated inferior vena cava; severe systolic, valvular or ischemic disease or arrhythmia</td><td>Diagnose and treat the heart; accept some overload; longer or more frequent sessions or peritoneal dialysis (PD)</td></tr>
</tbody></table></div>
<p>The authors illustrate each with a case. The allergic case was an 86-year-old man whose SBP fell from 142 to 85 mmHg within 20 minutes of starting, eleven weeks into HD; type I allergy was confirmed by basophil degranulation and the hypotension did not recur after a switch to a polymethylmethacrylate (PMMA) dialyzer. The autonomic case was a 72-year-old man with diabetes who lost consciousness with SBP still at 100–120 mmHg; he ate his largest meal just before morning HD, and the events stopped with smaller portions. The hypovolemic case had a target weight 1.0–1.5 kg too low by bioimpedance and absolute blood volume. The refill-mismatch case had 2.6 L (14.4%) of overload but low blood volume (60 mL/kg falling to 55 mL/kg) with only 74% of the ultrafiltrate refilled, even at a UF rate of 11 mL/kg/h. The cardiac case had severe left ventricular dysfunction and an aortic valve area of 0.5 cm², with up to 10 L of bioimpedance overload that could not be removed without deterioration (Beige et al., 2026).</p>
<p class="key-rule">A steep RBV fall means UF is outrunning refill. It does not, by itself, mean the patient is dry.</p>
"""},

 {"id": "md-acute", "pill": "Acute Rescue", "tag": "Acute Event",
  "h2": "The acute event: rescue first, then phenotype",
  "html": """
{{fig:a1}}
<p><strong>Immediate measures (every phenotype).</strong> Stop or reduce UF; place the patient supine with legs raised (Trendelenburg); give 100–250 mL isotonic saline (or an online dialysate bolus where the machine allows), repeated if needed. A small hypertonic bolus (10–20 mL of 5.85% sodium chloride, or 50 mL of 40% glucose) is an alternative. Albumin 20% 50 mL only if hypoalbuminemic: in a randomized crossover trial of 72 patients, 5% albumin was no better than saline for UF achieved, time to restore BP, treatment failure or recurrence (Knoll et al., 2004; Beige et al., 2026).</p>
<p><strong>When to end the session.</strong> After a first or severe event, an anaphylactoid pattern, a suspected cardiac event, or hypotension that persists despite the measures above.</p>
<p><strong>Rapid bedside phenotyping.</strong></p>
<ul class="fp-list">
<li><strong>Ask about food.</strong> A large meal before or during HD points to postprandial splanchnic pooling. In Philippine units, ask specifically about a heavy rice breakfast before a morning shift and the baon eaten in the chair.</li>
<li><strong>Check heart rate, rhythm, chest pain and dyspnea.</strong> Absent tachycardia or bradycardia with yawning, nausea or vomiting suggests autonomic imbalance. Record an electrocardiogram (ECG); consider bedside echocardiography for ischemia, new arrhythmia or decompensated heart failure.</li>
<li><strong>Look for allergy.</strong> Early onset, flushing, urticaria, pruritus, wheeze, back or chest discomfort, especially with a new dialyzer brand or lot.</li>
<li><strong>Think adrenal.</strong> Refractory or disproportionate hypotension after prior glucocorticoid exposure warrants testing for adrenal insufficiency.</li>
</ul>
<div class="alert alert-amber"><div class="alert-icon">⚠️</div><div class="alert-body"><h4>Repeated boli to finish the prescription</h4><p>If saline is needed session after session just to reach the prescribed UF, the removed sodium and fluid are partly returned and the mismatch between prescription and patient is hidden. Recurrent rescue should trigger the chronic work-up, not another bag.</p></div></div>
"""},

 {"id": "md-allergy", "pill": "Dialyzer Reactions", "tag": "Material Incompatibility",
  "h2": "Allergic and material reactions",
  "html": """
{{fig:a2}}
<p>Material incompatibility is a non-volume cause of instability that is frequently missed. The cue is a paradoxical mismatch: hypotension that is abrupt, early, disproportionate to UF, or accompanied by allergic-type symptoms (Beige et al., 2026). In nine Spanish hospitals, 37 of 1,561 HD patients (2.37%) had a hypersensitivity reaction that required a change of dialyzer membrane, most often polysulfone (Esteras et al., 2018).</p>
<ul class="fp-list">
<li><strong>Anaphylaxis</strong> (airway, breathing or circulatory compromise, usually with skin or mucosal signs, or hypotension on re-exposure to a known culprit material): stop the session; adrenaline 0.5 mg intramuscularly, repeated after 5 minutes if needed; in refractory cases 0.05 mg intravenous boluses under monitoring. H1-antihistamine and glucocorticoid are adjuncts only. The authors suggest not returning the extracorporeal blood, while noting there are no data for this.</li>
<li><strong>Isolated hypotension or skin-limited symptoms:</strong> acute IDH measures, H1-antihistamine with or without a glucocorticoid, close observation, low threshold for adrenaline. A first event of isolated hypotension, as in the authors' first case, is often not recognizable as anaphylaxis.</li>
<li><strong>Document and substitute.</strong> Draw serum tryptase 30 minutes to 2 hours after onset and again at least 24 hours after resolution; check the eosinophil count. Record dialyzer brand, membrane, sterilization method and lot. Switch, for example, from polysulfone or polyethersulfone to cellulose triacetate or PMMA; avoid ethylene oxide (EtO)-sterilized supplies if EtO sensitization is suspected. Basophil activation and lymphocyte transformation tests can identify the culprit later, where available.</li>
<li><strong>Angiotensin-converting enzyme (ACE) inhibitors and AN69 (acrylonitrile–sodium methallyl sulfonate copolymer) membranes.</strong> Bradykinin-mediated anaphylactoid reactions were described within the first minutes of HD on AN69 membranes in patients taking ACE inhibitors (Tielemans et al., 1990): change either the drug or the membrane.</li>
</ul>
<p><strong>Philippine note.</strong> Dialyzer reprocessing is common in local units. When a reaction occurs, record whether the dialyzer was new or reprocessed and which germicide was used, and report it to the unit's reuse program; first-use and germicide reactions are a different problem from membrane hypersensitivity, and the substitution plan differs.</p>
"""},

 {"id": "md-chronic", "pill": "Chronic Work-up", "tag": "Chronic and Recurrent IDH",
  "h2": "Chronic IDH: measure volume, lower UF stress, then correct",
  "html": """
{{fig:a3}}
<p><strong>Step 1: assess volume objectively.</strong> Interdialytic weight gain, edema and recovery time cannot separate the chronic phenotypes (Beige et al., 2026).</p>
{{fig:m3}}
<ul class="fp-list">
<li><strong>Bioimpedance spectroscopy:</strong> overload above 2.5 L or 15% is severe; its assumptions need care in interpretation.</li>
<li><strong>Lung ultrasound:</strong> more than 15 B-lines suggests congestion. It has the largest randomized base: in 367 high-risk HD patients, an ultrasound-guided strategy relieved congestion more often (78% vs 56%) but did not change the primary composite of death, myocardial infarction or decompensated heart failure (hazard ratio [HR] 0.88); fewer decompensations appeared only post hoc (Zoccali et al., 2021).</li>
<li><strong>Absolute blood volume</strong> (from a dialysate bolus and the RBV response): below 65 mL/kg suggests critical volume.</li>
<li><strong>Relative blood volume:</strong> a steep fall shows UF outrunning refill; hypotension also occurs with flat slopes (limited cardiac reserve).</li>
<li><strong>Inferior vena cava:</strong> load- and operator-dependent, without outcome data in HD.</li>
</ul>
<p><strong>Step 2: reduce UF stress (every phenotype).</strong> In 118,394 HD patients, UF rates above 13 mL/h/kg were associated with higher mortality (adjusted HR 1.31) and rates above 10 mL/h/kg also (HR 1.22), consistently across subgroups (Assimon et al., 2016). Keep UF below 10–13 mL/kg/h: extend time, add sessions, avoid catch-up UF early in the session, and consider frequent or nocturnal HD or PD when targets cannot be met safely.</p>
<p><strong>Step 3: phenotype-directed correction.</strong></p>
<ul class="fp-list">
<li><strong>True hypovolemia:</strong> raise the target weight toward objective euvolemia, relax the UF goal, reassess after each change. The error is iatrogenic.</li>
<li><strong>UF–refill mismatch:</strong> the fluid is there and must come off, at a rate the vascular space can refill: longer or more frequent sessions; dialysate 0.5 °C below pre-dialysis body temperature, not below 35.5 °C; avoid dialysate sodium of 138 mmol/L or lower and consider 140–142 mmol/L with low IDWG, watching IDWG, BP, thirst and post-dialysis sodium; UF plus conductivity biofeedback; address malnutrition and inflammation (routine albumin infusion is not supported).</li>
<li><strong>Limited cardiac reserve:</strong> echocardiography at initiation and with clinical change, regular and symptom-driven ECGs; treat heart failure, valve disease, ischemia and arrhythmia; accept some overload when euvolemia cannot be reached safely.</li>
</ul>
<p><strong>Modifiers (all chronic phenotypes).</strong> Review the timing and dose of antihypertensives, especially short-acting vasodilators. In a cluster-randomized trial (131 patients), taking BP medications dosed more than once daily before HD was not shown noninferior to holding them for IDH, but holding them increased uncontrolled pre-dialysis hypertension (Chang et al., 2021), so individualize. Avoid meals before and during HD, particularly with diabetic autonomic neuropathy; screen for adrenal insufficiency when hypotension is refractory; consider intradialytic exercise (Beige et al., 2026).</p>
{{calc:calc-ufr-ceiling.html|UF Rate Ceiling|The longest safe weight gain for a session length and body weight.}}
"""},

 {"id": "md-levers", "pill": "What Works", "tag": "Evidence for Each Lever",
  "h2": "What each prevention lever can and cannot do",
  "html": """
{{fig:m4}}
<div class="table-wrap"><table class="fp-ev">
<thead><tr><th>Lever</th><th>Evidence</th><th>Use</th></tr></thead>
<tbody>
<tr><td><strong>Lower UF rate, longer or more frequent sessions</strong></td><td>Higher UF rate consistently associated with IDH, organ hypoperfusion and death (observational; Assimon et al., 2016)</td><td>Cornerstone for every chronic phenotype</td></tr>
<tr><td><strong>Cooler dialysate</strong></td><td>MyTEMP (84 centers, 15,413 patients): personalized cooler dialysate (mean 35.8 vs 36.4 °C) did not reduce cardiovascular death or admission (adjusted HR 1.00); mean intradialytic SBP fall 26.6 vs 27.1 mmHg (MyTEMP Writing Committee, 2022)</td><td>Individual tool for refill-limited or autonomic patients, 0.5 °C below body temperature, not below 35.5 °C; avoid shivering; not a center-wide outcome strategy</td></tr>
<tr><td><strong>Dialysate sodium</strong></td><td>In 68,196 patients, dialysate sodium of 138 mmol/L or lower was associated with higher mortality than above 138 (observational; Pinter et al., 2024); randomized data pending (RESOLVE)</td><td>Avoid low dialysate sodium in IDH-prone patients; monitor for sodium loading</td></tr>
<tr><td><strong>Biofeedback</strong></td><td>Reduced IDH only when both UF rate and conductivity were adjusted; UF-only RBV feedback did not (Beige et al., 2026)</td><td>Where available, choose combined systems</td></tr>
<tr><td><strong>Albumin for rescue</strong></td><td>5% albumin no better than saline (randomized crossover, 72 patients; Knoll et al., 2004)</td><td>Saline first; albumin only if hypoalbuminemic</td></tr>
<tr><td><strong>Midodrine</strong></td><td>Use associated with higher death (incidence rate ratio 1.37) and admission, with no better BP (observational, 1,046 users vs 2,037 matched controls; Brunelli et al., 2018)</td><td>Not routine; residual confounding possible</td></tr>
<tr><td><strong>Isolated UF early</strong></td><td>Sparse; benefit largely thermal (Beige et al., 2026)</td><td>Only if the measures above fail; cooler dialysate achieves the same effect</td></tr>
<tr><td><strong>Hemodiafiltration</strong></td><td>Fewer episodes in some studies with adequate substitution volume; heterogeneous outcomes (Beige et al., 2026)</td><td>Reasonable where available, not a substitute for UF control</td></tr>
<tr><td><strong>Compression stockings, prophylactic mannitol</strong></td><td>No convincing benefit (Beige et al., 2026)</td><td>Not recommended</td></tr>
</tbody></table></div>
<p>Most of these are single interventions tested in heterogeneous "IDH-prone" populations. The authors argue that future trials should enroll by phenotype (refill-limited, autonomic, material-intolerant), with cardiac reserve as a stratifier, and measure end-organ ischemia and patient-reported outcomes rather than BP events alone (Beige et al., 2026).</p>
"""},

 {"id": "md-ph", "pill": "Philippine Units", "tag": "Philippine Practice",
  "h2": "Applying this in Philippine units",
  "html": """
<ul class="fp-list">
<li><strong>Twice-weekly schedules drive UF stress.</strong> Many patients still dialyze twice a week because of cost or travel, which means longer gaps, larger gains and higher UF rates per session. PhilHealth's hemodialysis benefit now reaches 156 sessions a year, enough for three sessions a week; for a patient with recurrent IDH, a third session is often the single most effective prevention step, and it is now financeable for most.</li>
<li><strong>No bioimpedance or blood volume monitor?</strong> Lung ultrasound with the unit's point-of-care probe is the most accessible objective tool; combine it with a structured clinical review (post-dialysis symptoms, intradialytic nadir log, edema, recent change in body mass). A patient who lost weight from illness, surgery or poor intake needs a target-weight review, not more saline.</li>
<li><strong>Shortened sessions.</strong> Late arrivals, transport schedules and machine turnover shorten sessions and raise the UF rate. Protect the full session time for IDH-prone patients and schedule them where the slot can be extended.</li>
<li><strong>Food in the chair.</strong> Discourage heavy meals just before or during the session; a small snack is reasonable for patients at risk of hypoglycemia.</li>
<li><strong>Antihypertensives.</strong> Reconcile the medication list at every review; patients often take a full morning dose of several agents before an early shift.</li>
<li><strong>Dialyzer reactions.</strong> Keep a reaction log by brand, lot and reprocessing status, and have an alternative membrane available in the unit.</li>
<li><strong>An IDH plan for the unit.</strong> Rehearse the rescue sequence with new staff and orient new patients to report symptoms early (Beige et al., 2026).</li>
</ul>
{{calc:calc-hd-session-review.html|HD Session Review|Structured review of weight gain, UF rate, nadir BP and session time.}}
"""},

 {"id": "md-counsel", "pill": "Counseling", "tag": "Talking with Patients",
  "h2": "What to tell the patient",
  "html": """
<ul class="fp-list">
<li><strong>Name it without blame.</strong> "Your pressure drops because water is taken out of your blood faster than your body can refill it. We will change the plan, not scold you."</li>
<li><strong>Give permission to speak up.</strong> Dizziness, yawning, cramps, nausea, sweating, blurred vision: tell the nurse at once. Stopping fluid removal early is safe.</li>
<li><strong>Salt before water.</strong> Smaller weight gains mean gentler removal. The lever is salt, sabaw and drinks, not food overall.</li>
<li><strong>Meals and medicines.</strong> No heavy meal before or during dialysis; ask before taking BP pills on dialysis days, and never stop them without the team.</li>
<li><strong>Target weight is not permanent.</strong> Weight lost through illness means the target needs a new look; weight gained as muscle does too.</li>
<li><strong>A third session can be protective,</strong> not a sign of failure.</li>
</ul>
<p class="key-rule">Dialysis should end with a patient who can walk home, not just a number on the scale.</p>
"""},

 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence and Limits",
  "h2": "Strength of the evidence",
  "html": """
<p>The phenotype framework comes from a treatment-standards review illustrated by five single cases, not from a trial; the authors present it as a working model (Beige et al., 2026). Its building blocks rest on different levels of evidence:</p>
<ul class="fp-list">
<li><strong>Prognosis of nadir SBP and UF rate:</strong> large observational cohorts (Flythe et al., 2015; Assimon et al., 2016), subject to residual confounding.</li>
<li><strong>Rescue fluids:</strong> one small randomized trial (Knoll et al., 2004); no trials of positioning or saline against nothing.</li>
<li><strong>Cooler dialysate:</strong> a large cluster-randomized trial without cardiovascular benefit (MyTEMP Writing Committee, 2022).</li>
<li><strong>Dialysate sodium and midodrine:</strong> observational associations only (Pinter et al., 2024; Brunelli et al., 2018).</li>
<li><strong>Tool-guided volume management:</strong> lung ultrasound negative on its primary outcome (Zoccali et al., 2021); bioimpedance and blood volume tools lack outcome trials for IDH.</li>
<li><strong>Hypersensitivity:</strong> multicenter observational incidence (Esteras et al., 2018) and case series (Tielemans et al., 1990).</li>
</ul>
<p>Practical stance: the acute rescue sequence is consensus; objective volume assessment and lower UF stress are physiologically sound and supported by observational outcome data; most other levers are individual tools for selected phenotypes, not routine policy.</p>
"""},
]

FIG_TEXT = {
 "o2": {"alt": "Clinician overview poster: intradialytic hypotension, treat the perfusion not the number. BP equals cardiac output times SVR with three pillars; acute phenotypes 1 allergic and 2 autonomic; chronic phenotypes 3 true hypovolemia, 4 UF-refill mismatch, 5 limited cardiac reserve; rescue with stop UF, Trendelenburg and 100-250 mL saline; objective volume assessment; lower UF stress; anaphylaxis treatment; and what is not routine.",
        "desc": "The clinician summary on one page: three pillars, five phenotypes, the rescue sequence, the chronic work-up and the measures that are not routine.",
        "abbr": [("BP", "Blood pressure"), ("SVR", "Systemic vascular resistance"), ("UF", "Ultrafiltration"), ("IM", "Intramuscular")]},
 "m1": {"alt": "Infographic: three pillars of intradialytic blood pressure (preload, cardiac performance, vascular tone) holding up organ perfusion of heart, brain and gut.",
        "desc": "Blood pressure on dialysis rests on preload (refill), the pump and vascular tone; a failure of any pillar lowers perfusion of heart, brain and gut.",
        "abbr": [("BP", "Blood pressure")]},
 "m2": {"alt": "Infographic table of five phenotypes of intradialytic hypotension with main defect and bedside clue for each: allergic, autonomic, true hypovolemia, UF-refill mismatch, limited cardiac reserve.",
        "desc": "The five phenotypes at a glance. The three chronic types can look the same at the bedside but need different corrections.",
        "abbr": [("UF", "Ultrafiltration"), ("RBV", "Relative blood volume")]},
 "m3": {"alt": "Infographic: objective volume assessment tools: bioimpedance overload above 2.5 L or 15 percent, lung ultrasound more than 15 B-lines, absolute blood volume below 65 mL/kg, steep relative blood volume fall.",
        "desc": "Thresholds from the treatment-standards paper for separating true hypovolemia, refill mismatch and cardiac limitation.",
        "abbr": [("IDWG", "Interdialytic weight gain")]},
 "m4": {"alt": "Infographic of prevention levers: use a UF rate below 10-13 mL/kg/h, longer or more frequent sessions, dialysate 0.5 degrees below body temperature, avoid dialysate sodium of 138 or lower, review antihypertensive timing, no meals before or during HD; not routine: midodrine, albumin infusion, UF-only biofeedback, isolated UF first, compression stockings.",
        "desc": "What to use and what not to use routinely, with the caveat that randomized evidence is limited for most single measures.",
        "abbr": [("UF", "Ultrafiltration"), ("HD", "Hemodialysis")]},
 "a1": {"alt": "Flowchart of the acute intradialytic hypotension event: stop or reduce UF, Trendelenburg, 100 to 250 mL saline; decide whether to end the session; then bedside phenotyping by meal, heart rate and rhythm, allergic features, and refractory hypotension, each with its action; recurrent rescue leads to the chronic work-up.",
        "desc": "Rescue first, then a two-minute bedside phenotype check. Recurrent rescue means the prescription needs review.",
        "abbr": [("UF", "Ultrafiltration"), ("ECG", "Electrocardiogram"), ("HD", "Hemodialysis")]},
 "a2": {"alt": "Flowchart of suspected material incompatibility: stop the session; anaphylaxis with adrenaline 0.5 mg IM or isolated hypotension with antihistamine; draw tryptase; switch dialyzer and document; ACE inhibitor with AN69; no rechallenge.",
        "desc": "Early, abrupt or allergic-type hypotension: treat the reaction, document the material, substitute, and never rechallenge a type I pattern.",
        "abbr": [("IM", "Intramuscular"), ("IV", "Intravenous"), ("ACE", "Angiotensin-converting enzyme"), ("PMMA", "Polymethylmethacrylate"), ("EtO", "Ethylene oxide")]},
 "a3": {"alt": "Flowchart of chronic intradialytic hypotension: step 1 objective volume assessment; step 2 reduce UF stress; step 3 branch to true hypovolemia (raise target weight), UF-refill mismatch (slower removal, cooler dialysate, individualized sodium, nutrition) or limited cardiac reserve (treat the heart, accept some overload); modifiers below.",
        "desc": "The chronic pathway: measure, lower UF stress, then correct by phenotype.",
        "abbr": [("UF", "Ultrafiltration"), ("RBV", "Relative blood volume"), ("ABV", "Absolute blood volume"), ("PD", "Peritoneal dialysis")]},
}

GLOSSARY_ABBR = [
 ("ABV", "Absolute blood volume"), ("ACE", "Angiotensin-converting enzyme"), ("AN69", "Acrylonitrile–sodium methallyl sulfonate copolymer membrane"),
 ("BP", "Blood pressure"), ("ECG", "Electrocardiogram"), ("EBPG", "European Best Practice Guideline"), ("EtO", "Ethylene oxide"),
 ("HD", "Hemodialysis"), ("HR", "Hazard ratio"), ("IDH", "Intradialytic hypotension"), ("IDWG", "Interdialytic weight gain"),
 ("PD", "Peritoneal dialysis"), ("PMMA", "Polymethylmethacrylate"), ("RBV", "Relative blood volume"), ("SBP", "Systolic blood pressure"),
 ("SVR", "Systemic vascular resistance"), ("UF", "Ultrafiltration"),
]
GLOSSARY_TERMS = [
 ("Dry weight / target weight", "The weight the team aims for at the end of a session, when extra fluid has been removed without symptoms."),
 ("Nadir", "The lowest blood pressure reading during a session."),
 ("Plasma refilling", "The movement of fluid from the tissues back into the bloodstream while fluid is removed by the machine."),
 ("Trendelenburg position", "Lying flat with the legs raised, to return blood to the heart."),
 ("Myocardial stunning", "Temporary weakness of part of the heart muscle caused by reduced blood flow during dialysis."),
 ("Bioimpedance spectroscopy", "A bedside test that passes a tiny painless current through the body to estimate extra fluid."),
 ("Biofeedback dialysis", "Machine systems that adjust fluid removal and dialysate sodium during the session based on blood volume readings."),
 ("Anaphylaxis", "A severe, rapid allergic reaction affecting breathing, circulation or both."),
 ("Tryptase", "A blood test that rises after an anaphylactic reaction."),
 ("Splanchnic pooling", "Blood collecting in the vessels of the stomach and bowel after a meal."),
]
GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("hemodialysis-complications.html", "Dialysis", "Hemodialysis Complications", "Cramps, low pressure, fever and other problems during a session."),
 ("dry-weight-determination.html", "Dialysis", "Dry Weight Determination", "How the target weight is set and reviewed."),
 ("hd-volume-bp-tolerance-clinician.html", "Dialysis", "Volume, BP and Tolerance on HD", "Clinician guide to volume and blood pressure on dialysis."),
 ("iso-uf-sodium-uf-ramping.html", "Dialysis", "Isolated UF and Sodium Profiling", "When isolated ultrafiltration and profiling help."),
 ("fluid-management-dialysis.html", "Dialysis", "Fluid Management and Weight Gain", "What happens between your sessions."),
 ("dialyzer-reprocessing-reuse.html", "Dialysis", "Dialyzer Reprocessing and Reuse", "Safety of reused dialyzers."),
]

CALCS_END = [
 ("calc-ultrafiltration-rate.html", "Ultrafiltration Rate", "UF rate in mL/kg/h."),
 ("calc-ufr-ceiling.html", "UF Rate Ceiling", "Safe weight gain for a session."),
 ("calc-idwg-fluid.html", "Interdialytic Weight Gain", "IDWG and ultrafiltration rate."),
 ("calc-dry-weight-estimator.html", "Dry Weight Estimator", "Structured dry-weight review."),
 ("calc-hd-session-review.html", "HD Session Review", "Weight gain, UF rate, nadir BP, session time."),
]
