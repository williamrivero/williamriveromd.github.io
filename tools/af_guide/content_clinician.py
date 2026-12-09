# -*- coding: utf-8 -*-
"""Atrial fibrillation and anticoagulation in CKD and dialysis: Clinicians tab (English only).

Seed sources (Studies appraisal, Dec 9 2026): 2026 ESC/ERA CVD-CKD guideline (NDT gfag208, paraphrased) with its
learning-points synopsis (gfag214), the AF treatment standard by Schneppe et al. (gfag263) and the risk-score
perspective by Zoccali et al. (gfag191). Every other number is from a PubMed-verified source in refs.json
(checked December 9, 2026), a cited Philippine source, or labeled arithmetic.
Fig tokens {{fig:xN}} and calc tokens {{calc:href|title|desc}} are expanded by build_guide.py.
"""

HERO_SUB_MD = ("A kidney-first approach to atrial fibrillation (AF): why chronic kidney disease (CKD) raises both stroke and "
               "bleeding risk, why the usual scores fail below an eGFR of 30, what the 2026 ESC/ERA guideline recommends at "
               "each level of kidney function, how to decide on dialysis, and what it costs in the Philippines.")

HERO_SUMMARY = [
 ("Estimated GFR (eGFR) 30 or more.", "Anticoagulate by the usual CHA<sub>2</sub>DS<sub>2</sub>-VA rules and prefer a direct oral anticoagulant (DOAC) over a vitamin K antagonist (VKA), dosed to creatinine clearance."),
 ("eGFR 15 to 29.", "If you anticoagulate, prefer a factor Xa inhibitor. Below 30, stroke and bleeding scores lose accuracy: assume both risks are high."),
 ("Below 15 and dialysis.", "No outcome trial answers the question. Decide with the patient; if treating, low-dose apixaban is preferred over a VKA. Withholding anticoagulation is a reasonable choice for some."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>Atrial fibrillation (AF) is common in chronic kidney disease (CKD): risk rises about 1.5-fold at eGFR 30–59 and 2.4-fold below 30 mL/min/1.73 m², and about 1 in 9 patients on kidney replacement therapy (KRT) has AF (Damman et al., 2026). CKD raises the risk of stroke and of bleeding at the same time (Olesen et al., 2012).</p>
<h4>Mechanism</h4>
<p>Pressure and volume overload, renin–angiotensin–aldosterone activation, inflammation and atrial fibrosis create the arrhythmic substrate; fluid and potassium shifts during hemodialysis (HD) trigger paroxysms. The same uremic milieu impairs platelet function and adds anemia, heparin exposure and access procedures, so bleeding risk climbs in parallel with thrombotic risk.</p>
<h4>Recommendations (2026 ESC/ERA)</h4>
<ul>
<li>eGFR ≥30: DOAC in preference to VKA (recommended).</li>
<li>eGFR 15–29: factor Xa inhibitor in preference to VKA if anticoagulating (should be considered).</li>
<li>eGFR &lt;15 not on dialysis: individualize; apixaban 2.5 mg twice daily or VKA are options.</li>
<li>On KRT: individualize; if anticoagulating, a factor Xa inhibitor (e.g. apixaban 2.5 mg twice daily) may be preferred over VKA.</li>
<li>Do not use existing stroke or bleeding scores to decide at eGFR &lt;30.</li>
</ul>
<h4>Evidence</h4>
<p>Four small HD trials (RENAL-AF, AXADIA-AFNET 8, Valkyrie, SAFE-D) found stroke rates far below bleeding and death rates; none was powered for stroke. Outcome trials of anticoagulation versus none on dialysis are due 2027–2029 (Schneppe et al., 2026).</p>
<p class="ca-bottom">Below an eGFR of 30, anticoagulation is a values-based decision about two high risks, not a score result. Make it with the patient and revisit it as kidney function and life expectancy change.</p>
"""

SCORECARD = [
 ("2.4×", "Risk of incident AF at eGFR below 30 vs normal kidney function (ESC/ERA 2026)"),
 ("11.6%", "AF prevalence on kidney replacement therapy, 25 studies (range 4.5–27%)"),
 ("≤0.68", "Best c-statistic of CHA<sub>2</sub>DS<sub>2</sub>-VASc-type scores at eGFR below 30 (range 0.49–0.68)"),
 ("32%", "1-year major or clinically relevant bleeding on apixaban in RENAL-AF, vs 3% stroke"),
]
SCORECARD_SRC = "ESC/ERA CVD-CKD guideline 2026; Pokorney 2022"

SECTIONS = [
 {"id": "md-overview", "pill": "Two Patients", "tag": "Overview",
  "h2": "Same rhythm, different decisions",
  "html": """
<div class="fp-case"><div class="fp-case-lab">Fictional cases · values are illustrative</div>
<p><strong>Lola Remedios, 78</strong>, from Malolos, Bulacan, has diabetic kidney disease with an eGFR of 22 mL/min/1.73 m² and a urine albumin-to-creatinine ratio of 450 mg/g. AF was found when her family doctor felt an irregular pulse. She weighs 52 kg and has hypertension. She has never bled.</p>
<p><strong>Mang Danilo, 61</strong>, has been on hemodialysis (HD) three times a week through a left arm fistula for four years. He had a small ischemic stroke last year and was found to be in AF. Six months ago he was admitted for a bleeding duodenal ulcer. His daughter asks whether he should be on a blood thinner.</p>
<p class="fp-case-q"><strong>Ask yourself:</strong> for each, is anticoagulation indicated, which drug and dose, and what would change your mind?</p></div>
<p>For Lola Remedios the 2026 European Society of Cardiology and European Renal Association (ESC/ERA) guideline gives a clear direction: AF with CKD carries a high stroke risk, the default is to anticoagulate, and below an eGFR of 30 a factor Xa inhibitor is preferred over warfarin (Damman et al., 2026). Her dose follows her creatinine clearance, age and weight, not her eGFR alone.</p>
<p>For Mang Danilo there is no trial-based answer. His prior stroke weighs heavily toward treatment, his recent gastrointestinal bleed weighs against, and on dialysis the absolute risks of major bleeding and of death exceed the risk of stroke (Schneppe et al., 2026). The decision is individualized and shared, and it is revisited.</p>
<p class="key-rule">Above an eGFR of 30, follow the AF guideline and choose a DOAC. Below 30, both risks are high and the scores are blind: decide with the patient.</p>
"""},

 {"id": "md-burden", "pill": "Physiology", "tag": "Burden and Mechanism",
  "h2": "One substrate, two hazards",
  "html": """
{{fig:m1}}
<p><strong>Burden.</strong> Compared with normal kidney function, the risk of incident AF is about 50% higher at eGFR 30–59 and 2.4 times higher below 30 mL/min/1.73 m²; in a systematic review of 25 studies, AF prevalence on KRT was 11.6% (range 4.5–27%) (Damman et al., 2026). On chronic HD the reported prevalence reaches 24–35%, and implantable loop recorders find previously unrecognized AF in 20–33% (Schneppe et al., 2026). The guideline suggests opportunistic screening by pulse or electrocardiogram (ECG) in everyone with decreased GFR (Damman et al., 2026).</p>
<p><strong>Why the kidney makes AF.</strong> Hypertension, diabetes, obesity and arterial stiffness raise left ventricular filling pressure and stretch the atria. Volume overload, renin–angiotensin–aldosterone activation, inflammation and fibrosis remodel atrial tissue. On HD, rapid fluid removal and low dialysate potassium provoke paroxysms, which occur most often during the session itself (Schneppe et al., 2026). AF in turn lowers cardiac output, worsens heart failure and reduces kidney perfusion, closing a loop (Zoccali et al., 2026).</p>
<p><strong>Why the kidney raises both risks.</strong> Thrombosis: endothelial dysfunction, a prothrombotic milieu and stasis in the left atrial appendage. Stroke risk with AF is about five times higher when CKD is accompanied by severely increased albuminuria (A3) (Damman et al., 2026). Bleeding: uremic platelet dysfunction, anemia, heparin three times a week, cannulation and access procedures, and frequent co-prescription of antiplatelets. In a Danish national cohort, both non-end-stage CKD and KRT increased the risk of stroke or systemic thromboembolism (hazard ratio [HR] 1.49 and 1.83) and of bleeding (Olesen et al., 2012).</p>
<p><strong>Competing death.</strong> In CKD, incident AF raised the risk of death by 66%, with a median survival of 1.7 versus 3.3 years without AF (Zoccali et al., 2026). Stroke prevention benefits accrue slowly, while major bleeding often occurs early after starting treatment. When expected survival is shorter than the time to net benefit, anticoagulation can do net harm.</p>
"""},

 {"id": "md-risk", "pill": "Risk Scores", "tag": "Risk Assessment",
  "h2": "Why the scores fail below an eGFR of 30",
  "html": """
<p>Above an eGFR of 30, use the general AF rules: the 2024 ESC AF guideline recommends oral anticoagulation (OAC) at a CHA<sub>2</sub>DS<sub>2</sub>-VA score of 2 or more and says it should be considered at a score of 1 (Van Gelder et al., 2024). Because hypertension is nearly universal in CKD, the default position will usually be to offer anticoagulation (Damman et al., 2026).</p>
<p>Below an eGFR of 30, the scores break down. CHADS<sub>2</sub>, CHA<sub>2</sub>DS<sub>2</sub>-VASc and CHA<sub>2</sub>DS<sub>2</sub>-VA have c-statistics of only 0.49 to 0.68 in severe CKD and on KRT, largely because these patients were excluded when the scores were derived. Bleeding scores (HAS-BLED, ATRIA, HEMORR<sub>2</sub>HAGES, ORBIT) perform as poorly, even when they include kidney items. The guideline therefore advises against using them at eGFR below 30 and asks clinicians to regard these patients as high risk for stroke, systemic embolism and major bleeding, while noting a general trend to under-treat them (Damman et al., 2026).</p>
{{fig:m2}}
<p>Zoccali and colleagues add three refinements (Zoccali et al., 2026):</p>
<ul class="fp-list">
<li><strong>Scores are static; CKD is not.</strong> eGFR, albuminuria, anemia, dialysis status and medications change within months, so reassess after every major change.</li>
<li><strong>Kidney disease is under-represented.</strong> HAS-BLED treats CKD as yes or no, and neither score includes albuminuria.</li>
<li><strong>Competing mortality.</strong> In advanced CKD and on dialysis, many patients die of heart failure, infection or sudden death within one to two years of AF diagnosis. The question becomes not only who is at high stroke risk, but who will live long enough, with acceptable bleeding risk, to benefit.</li>
</ul>
<p><strong>A dialysis-specific aid.</strong> For dialysis patients, Schneppe and colleagues propose the Dialysis Risk Score: 3 points for prior ischemic stroke or transient ischemic attack (TIA), 1 point each for age 75 or older and diabetes, minus 1 point for clinically relevant gastrointestinal bleeding in the past 12 months; they suggest offering OAC at a score of 2 or more. It has not been validated prospectively and does not include prior intracerebral hemorrhage (Schneppe et al., 2026). Use it to structure the conversation, not to replace it.</p>
{{calc:calc-af-anticoagulation.html|AF Anticoagulation Decision|CHA<sub>2</sub>DS<sub>2</sub>-VASc + HAS-BLED, with CKD caveats.}}
"""},

 {"id": "md-anticoag", "pill": "By eGFR", "tag": "Anticoagulation",
  "h2": "Anticoagulation by level of kidney function",
  "html": """
{{fig:a1}}
<div class="table-wrap"><table class="fp-table fp-ev"><thead><tr><th>Kidney function</th><th>2026 ESC/ERA position</th><th>Basis</th></tr></thead><tbody>
<tr><td>eGFR ≥30</td><td>DOAC <strong>recommended</strong> in preference to VKA to reduce stroke, systemic embolism and bleeding</td><td>Pooled randomized controlled trials (RCTs); network meta-analysis of 170,059 participants with CKD: DOACs reduced thromboembolic events by 14% and bleeding by 19% vs VKA</td></tr>
<tr><td>eGFR 15–29</td><td>If anticoagulating, factor Xa inhibitor <strong>should be considered</strong> in preference to VKA</td><td>Few RCT patients; only factor Xa inhibitor trials enrolled eGFR &lt;30</td></tr>
<tr><td>eGFR &lt;15, not on dialysis</td><td>Individualize; apixaban 2.5 mg twice daily or VKA are possible options</td><td>No RCT; observational data</td></tr>
<tr><td>On KRT</td><td>Individualize; if anticoagulating, factor Xa inhibitor (e.g. apixaban 2.5 mg twice daily) <strong>may be considered</strong> over VKA</td><td>Small RCTs; observational data</td></tr>
</tbody></table></div>
<p class="fp-src">Source: Damman et al., 2026 (Section 9.1.2, Figure 17), paraphrased.</p>
<p><strong>When a VKA is still the drug.</strong> Mechanical heart valves, moderate-to-severe mitral stenosis and antiphospholipid syndrome. Otherwise Schneppe and colleagues regard advanced CKD as a relative contraindication to a VKA (Schneppe et al., 2026), because of poor time in therapeutic range, intracranial bleeding, and the association of VKAs with vascular calcification and calciphylaxis (Damman et al., 2026).</p>
<p><strong>Dose to creatinine clearance, then recheck.</strong> DOAC labels use Cockcroft–Gault creatinine clearance (CrCl), not indexed eGFR; the guideline also notes that indexed eGFR misleads at very high or low body surface area (Damman et al., 2026). Recheck kidney function regularly and with every acute illness, because the right dose moves with it.</p>
<div class="table-wrap"><table class="fp-table fp-ev"><thead><tr><th>Drug (renal clearance)</th><th>Usual AF dose</th><th>Reduced dose</th><th>Severe CKD and dialysis</th></tr></thead><tbody>
<tr><td><strong>Apixaban</strong> (~27%)</td><td>5 mg twice daily</td><td>2.5 mg twice daily if 2 of: age ≥80 y, weight ≤60 kg, creatinine ≥1.5 mg/dL (133 µmol/L)</td><td>Most trial and observational data. ESC/ERA suggests 2.5 mg twice daily at eGFR &lt;15 and on dialysis; labels differ by country</td></tr>
<tr><td><strong>Rivaroxaban</strong> (~35%)</td><td>20 mg once daily with food</td><td>15 mg once daily at CrCl 15–49 mL/min</td><td>Not recommended below CrCl 15 in European labeling; Valkyrie used 10 mg daily on HD</td></tr>
<tr><td><strong>Edoxaban</strong> (~50%)</td><td>60 mg once daily</td><td>30 mg at CrCl 15–50, weight ≤60 kg, or certain P-gp inhibitors</td><td>Not recommended below CrCl 15; 15 mg tested only in very elderly Japanese patients</td></tr>
<tr><td><strong>Dabigatran</strong> (~80%)</td><td>150 mg twice daily</td><td>110 mg twice daily at age ≥80 or with high bleeding risk</td><td>Contraindicated below CrCl 30 in European labeling; avoid in dialysis</td></tr>
</tbody></table></div>
<p class="fp-src">Renal clearance from Schneppe et al., 2026 (Table 1). Doses from European product labeling as summarized in the ESC AF guideline (Van Gelder et al., 2024); confirm against the local Philippine label.</p>
<p><strong>Edoxaban 15 mg.</strong> In ELDERCARE-AF, 984 Japanese patients aged 80 or older who were not candidates for standard OAC received edoxaban 15 mg daily or placebo: stroke or systemic embolism fell from 6.7% to 2.3% per year, with more gastrointestinal bleeding and a non-significant rise in major bleeding (3.3% vs 1.8% per year) (Okumura et al., 2020). Patients with CrCl 15 mL/min or less were excluded, and this dose is not approved for long-term AF use in many countries (Schneppe et al., 2026).</p>
<p><strong>No antiplatelet on top.</strong> Long-term OAC plus antiplatelet therapy increases bleeding without preventing atherosclerotic events. In advanced CKD, limit the combination to the few months after a coronary event or stent when antiplatelet therapy is mandatory, and avoid triple therapy (Schneppe et al., 2026).</p>
{{calc:calc-doac-renal-dosing.html|DOAC Renal Dosing|Apixaban, rivaroxaban, dabigatran, edoxaban by CrCl.}}
{{calc:calc-cockcroft-gault.html|Cockcroft–Gault CrCl|The clearance DOAC labels use.}}
"""},

 {"id": "md-dialysis", "pill": "On Dialysis", "tag": "Kidney Failure",
  "h2": "On dialysis: to anticoagulate or not",
  "html": """
<p>Observational studies on dialysis have shown weak, absent or even reversed associations between warfarin and stroke, probably with heavy residual confounding (Damman et al., 2026). Four small randomized trials compared a DOAC with a VKA; none was powered for stroke, and all show the same pattern: stroke is uncommon, bleeding and death are common.</p>
<div class="table-wrap"><table class="fp-table fp-ev"><thead><tr><th>Trial</th><th>Patients</th><th>Comparison</th><th>Key result</th></tr></thead><tbody>
<tr><td>RENAL-AF (Pokorney et al., 2022)</td><td>154 on HD, US</td><td>Apixaban 5 mg twice daily (2.5 mg if age ≥80 or ≤60 kg) vs warfarin</td><td>1-year major or clinically relevant bleeding 32% vs 26%; stroke or embolism 3.0% vs 3.3%; death the most common event. Warfarin time in range 44%. Stopped early.</td></tr>
<tr><td>AXADIA-AFNET 8 (Reinecke et al., 2023)</td><td>97 on HD, Germany</td><td>Apixaban 2.5 mg twice daily vs phenprocoumon</td><td>Primary safety outcome 45.8% vs 51.0% (HR 0.93); major bleeding 10.4% vs 12.2%; death 18.8% vs 24.5%. VKA time in range 50.7%.</td></tr>
<tr><td>Valkyrie (De Vriese et al., 2021)</td><td>132 on HD, Belgium</td><td>Rivaroxaban 10 mg daily (± vitamin K2) vs VKA</td><td>Composite of cardiovascular events and major bleeding 26.2 vs 63.8 per 100 person-years (HR 0.41); life-threatening and major bleeding HR 0.39. Stroke and death did not differ.</td></tr>
<tr><td>SAFE-D (Harel et al., 2025)</td><td>151 on dialysis, Canada and Australia</td><td>Apixaban vs warfarin vs no OAC</td><td>Feasibility pilot: one stroke; major bleeding 2, 4 and 2; death 2, 9 and 4 (apixaban, warfarin, none).</td></tr>
</tbody></table></div>
<p>Meta-analysis of these trials shows less major bleeding with a DOAC than with a VKA, but the most important lesson is that the absolute risk of stroke was far lower than the risks of major bleeding and death (Schneppe et al., 2026). In a large United States Renal Data System cohort, apixaban was associated with less major bleeding than warfarin (HR 0.72), with no difference in stroke or systemic embolism (Siontis et al., 2018).</p>
{{fig:a2}}
<p><strong>What should tip the decision.</strong></p>
<ul class="fp-list">
<li><strong>Toward treatment:</strong> prior ischemic stroke or TIA, older age, diabetes, AF that predates dialysis (it reflects structural heart disease), longer expected survival.</li>
<li><strong>Away from treatment:</strong> recent gastrointestinal or intracranial bleeding, frailty and falls, short life expectancy, need for antiplatelet therapy, AF that appeared only at dialysis start during acute illness or fluid imbalance (better prognosis), and the patient's own values (Schneppe et al., 2026).</li>
<li><strong>Transplant candidates:</strong> plan around surgery, interruptions and calcineurin inhibitor interactions with nephrology, cardiology and the transplant team (Zoccali et al., 2026).</li>
<li><strong>Peritoneal dialysis (PD):</strong> even less evidence; PD patients do not receive heparin three times a week and often keep residual kidney function (Schneppe et al., 2026).</li>
</ul>
<p><strong>At the dialysis unit.</strong> No trial defines circuit heparin dosing for patients who also take an oral anticoagulant. Units commonly individualize heparin and watch hemostasis after needle removal; agree a written unit protocol and record the anticoagulant on the HD sheet.</p>
"""},

 {"id": "md-rhythm", "pill": "Rate and Rhythm", "tag": "Rate and Rhythm",
  "h2": "Rate, rhythm and the dialysis session",
  "html": """
{{fig:a3}}
<p>Rate or rhythm control follows the 2024 ESC AF guideline, with kidney-specific cautions: drug accumulation, QT prolongation amplified by electrolyte shifts, poor hemodynamic tolerance of AF during dialysis, frequent structural heart disease, and tachycardia-induced cardiomyopathy (Damman et al., 2026). Trials of rate versus rhythm control enrolled few patients with CKD and almost none on dialysis.</p>
<ul class="fp-list">
<li><strong>Rate control.</strong> Beta-blockers are first line. Lipophilic agents (metoprolol, carvedilol, bisoprolol) need no dose adjustment; atenolol needs careful titration in advanced CKD. Verapamil and diltiazem need no adjustment but are contraindicated at left ventricular ejection fraction (LVEF) of 40% or less. Digoxin is about 75% renally excreted: reduce the dose and monitor levels, especially at eGFR below 30 (Damman et al., 2026; Schneppe et al., 2026).</li>
<li><strong>Rhythm drugs.</strong> Amiodarone needs no kidney adjustment and is not dialyzable, but its thyroid, liver and lung toxicity limit long-term use. Flecainide needs dose reduction below a GFR of 35 and should be avoided with structural heart disease. Sotalol is contraindicated in advanced CKD. Dofetilide needs adjustment. Dronedarone raises serum creatinine by about 0.1 mg/dL (9 µmol/L) without changing true GFR (Damman et al., 2026; Schneppe et al., 2026).</li>
<li><strong>Cardioversion.</strong> Success is similar across kidney function, but recurrence is up to six times higher with reduced eGFR (Schneppe et al., 2026).</li>
<li><strong>Catheter ablation.</strong> Recurrence rises as eGFR falls; at 5 years about 20% of HD patients remained AF-free after one ablation versus about 60% without CKD. Ablation should be considered for patients on KRT whose AF causes hemodynamic instability during dialysis (Damman et al., 2026).</li>
<li><strong>The session itself.</strong> Paroxysms cluster during HD with large ultrafiltration (UF) volumes or low dialysate potassium (Schneppe et al., 2026). Limiting the UF rate and avoiding a very low potassium bath are rhythm interventions.</li>
</ul>
"""},

 {"id": "md-frontier", "pill": "What Is Coming", "tag": "New Developments",
  "h2": "Left atrial appendage closure, factor XI and the trials to watch",
  "html": """
<p><strong>Left atrial appendage occlusion (LAAO)</strong> is mechanically attractive for patients who bleed, but recent trials have tempered it. In CLOSURE-AF (high stroke and bleeding risk; 24% had CKD G4) LAAO did not meet non-inferiority for net clinical benefit against best medical care, and in CHAMPION-AF it was non-inferior to a DOAC but with numerically more strokes (Schneppe et al., 2026). Procedural risks are higher with CKD. Until dedicated trials such as LAA-KIDNEY report, LAAO is not a default strategy in CKD (Damman et al., 2026; Schneppe et al., 2026).</p>
<p><strong>Factor XI inhibitors</strong> promise to separate thrombosis from hemostasis. In HD, fesomersen (RE-THINc) and osocimab (CONVERT) suppressed factor XI without a bleeding signal and reduced dialyzer clotting, but did not show efficacy; MK-2060 did not reduce graft thrombosis and increased bleeding. OCEANIC-AF (asundexian vs apixaban) stopped early for lack of efficacy (Schneppe et al., 2026).</p>
<p><strong>Trials of anticoagulation versus none.</strong> DANWARD (warfarin vs no OAC, 718 dialysis patients), SACK (apixaban 2.5 mg twice daily vs no OAC, CKD G5 with or without dialysis), VISIONAIRE (edoxaban vs warfarin vs no OAC, Brazil) and SAFE-D2 (apixaban vs placebo on dialysis) are expected between 2027 and 2029 (Schneppe et al., 2026). Their results will likely change this section.</p>
"""},

 {"id": "md-ph", "pill": "Philippine Practice", "tag": "Philippine Practice",
  "h2": "Making it work in the Philippines",
  "html": """
<ul class="fp-list">
<li><strong>What is financed.</strong> In 2023 the Secretary of Health approved government financing of apixaban (2.5 and 5 mg), dabigatran (110 and 150 mg) and rivaroxaban (15 and 20 mg) through the Philippine National Formulary for non-valvular AF (Department of Health, 2023). Edoxaban was not in that decision.</li>
<li><strong>What it costs.</strong> At a national pharmacy chain's online store (checked December 2026), generic apixaban was about ₱28–30 per tablet and the original brand about ₱91 per tablet. At 2.5 mg twice daily that is roughly ₱1,700–1,800 a month for a generic versus ₱5,460 for the brand (arithmetic: price × 60 tablets). Prices vary by outlet and change; ask patients what they actually pay.</li>
<li><strong>Warfarin is not free.</strong> The tablets are cheap, but INR tests, travel and missed checks add cost. Even in the dialysis trials, time in therapeutic range was only 44% to 58% (Pokorney et al., 2022; Reinecke et al., 2023; Harel et al., 2025). East Asian patients typically need lower warfarin doses (Schneppe et al., 2026).</li>
<li><strong>Adherence and cost pressure.</strong> Patients who cannot afford twice-daily dosing may skip doses or split tablets on their own. A generic at the right dose taken every day is better than a brand taken irregularly. Check what the patient can sustain before prescribing.</li>
<li><strong>Common bleeding traps.</strong> Over-the-counter NSAIDs such as mefenamic acid and ibuprofen, aspirin kept from an old prescription, and herbal or supplement products (for example high-dose fish oil, ginkgo and turmeric capsules). Ask about them at every visit.</li>
<li><strong>Who decides.</strong> Many dialysis patients see a cardiologist, an internist and a nephrologist. Name one physician as the owner of the anticoagulation decision and write the plan, the drug, the dose and the review date in the dialysis record.</li>
</ul>
"""},

 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence",
  "h2": "How strong is the evidence?",
  "html": """
<ul class="fp-list">
<li><strong>eGFR ≥30, DOAC over VKA:</strong> randomized trials and meta-analyses; class I in the 2026 ESC/ERA guideline (Damman et al., 2026).</li>
<li><strong>eGFR 15–29, factor Xa inhibitor over VKA:</strong> few randomized patients, pharmacokinetic data; weaker recommendation.</li>
<li><strong>eGFR &lt;15 not on dialysis:</strong> no randomized trials; observational data only.</li>
<li><strong>Dialysis:</strong> four small randomized trials (Pokorney et al., 2022; Reinecke et al., 2023; De Vriese et al., 2021; Harel et al., 2025) and large observational cohorts (Siontis et al., 2018). Whether to anticoagulate at all is unproven; trials will report from 2027.</li>
<li><strong>Risk scores:</strong> poor discrimination at eGFR &lt;30; the Dialysis Risk Score is unvalidated (Damman et al., 2026; Schneppe et al., 2026; Zoccali et al., 2026).</li>
<li><strong>LAAO and factor XI inhibitors:</strong> not established in CKD.</li>
</ul>
<p>Practical stance: follow the AF guideline while eGFR is 30 or more; below that, treat the decision as preference-sensitive, favor apixaban when anticoagulating, avoid antiplatelet add-ons, and revisit the choice at every change in kidney function, bleeding history or goals of care.</p>
"""},
]

FIG_TEXT = {
 "o2": {"alt": "Clinician overview poster: AF and CKD, anticoagulation by kidney function. eGFR 30 or more: DOAC preferred over VKA. eGFR 15 to 29: if anticoagulating, factor Xa inhibitor over VKA. eGFR below 15 not on dialysis and on dialysis: individualize, apixaban 2.5 mg twice daily. Risk scores unreliable below eGFR 30. Avoid anticoagulant plus antiplatelet. VKA only for mechanical valve, mitral stenosis, antiphospholipid syndrome.",
        "desc": "The 2026 European Society of Cardiology and European Renal Association (ESC/ERA) anticoagulation positions on one page, by level of kidney function.",
        "abbr": [("AF", "Atrial fibrillation"), ("CKD", "Chronic kidney disease"), ("DOAC", "Direct oral anticoagulant"), ("VKA", "Vitamin K antagonist"), ("eGFR", "Estimated glomerular filtration rate")]},
 "m1": {"alt": "Infographic: one substrate, two hazards. Pressure and volume overload, RAAS activation, inflammation and fibrosis, and fluid and potassium shifts on dialysis lead to atrial fibrillation, which leads to thrombosis from stasis in the left atrial appendage and to bleeding from platelet dysfunction, anemia, heparin and access procedures.",
        "desc": "Kidney disease builds the atrial substrate for AF and, through uremia, raises both clotting and bleeding risk.",
        "abbr": [("RAAS", "Renin–angiotensin–aldosterone system")]},
 "m2": {"alt": "Schematic chart of competing risks after AF diagnosis over five years: non-stroke death rises highest, major bleeding rises steeply in the first year, ischemic stroke rises least. Bleeding comes early; stroke benefit accrues slowly.",
        "desc": "Schematic after Zoccali et al., 2026 (not to scale): in advanced CKD, death and early bleeding can close the window in which stroke prevention pays off.",
        "abbr": [("AF", "Atrial fibrillation")]},
 "a1": {"alt": "Flowchart: AF in CKD. First check for mechanical valve, moderate-to-severe mitral stenosis or antiphospholipid syndrome, which need a VKA. Otherwise, by eGFR: 30 or more, DOAC over VKA dosed to creatinine clearance; 15 to 29, factor Xa inhibitor over VKA if anticoagulating; below 15 not on dialysis, individualize with apixaban 2.5 mg twice daily or VKA; on dialysis, individualize and if treating apixaban 2.5 mg twice daily. For all: no antiplatelet add-on, correct bleeding risks, recheck kidney function.",
        "desc": "Anticoagulation for AF by level of kidney function (2026 ESC/ERA guideline).",
        "abbr": [("VKA", "Vitamin K antagonist"), ("DOAC", "Direct oral anticoagulant"), ("CrCl", "Creatinine clearance"), ("NSAID", "Nonsteroidal anti-inflammatory drug")]},
 "a2": {"alt": "Flowchart: AF on dialysis. Step 1 check VKA-only indications. Step 2 Dialysis Risk Score: plus 3 prior ischemic stroke or TIA, plus 1 age 75 or older, plus 1 diabetes, minus 1 clinically relevant GI bleeding in the past year. Score 2 or more: offer anticoagulation, apixaban preferred over VKA. Below 2: withholding is reasonable. Then weigh modifiers and patient values, avoid antiplatelet add-on, and revisit.",
        "desc": "A structured way to have the dialysis conversation. The Dialysis Risk Score is a proposal by Schneppe et al., 2026, not yet validated.",
        "abbr": [("TIA", "Transient ischemic attack"), ("GI", "Gastrointestinal"), ("OAC", "Oral anticoagulation"), ("VKA", "Vitamin K antagonist"), ("ICH", "Intracranial hemorrhage"), ("LAAO", "Left atrial appendage occlusion")]},
 "a3": {"alt": "Diagram: rate and rhythm control in CKD and dialysis. Rate: beta-blocker first, non-dihydropyridine calcium channel blocker if LVEF above 40 percent, digoxin with dose reduction and levels. Rhythm drugs: amiodarone no renal adjustment but toxicity, flecainide reduce below GFR 35 and avoid with structural disease, sotalol avoid in advanced CKD, dronedarone raises creatinine. Procedures: cardioversion with high recurrence, ablation for hemodynamic instability on dialysis. Session triggers: large ultrafiltration, low potassium bath.",
        "desc": "Rate and rhythm choices with kidney-specific cautions (Damman et al., 2026; Schneppe et al., 2026).",
        "abbr": [("LVEF", "Left ventricular ejection fraction"), ("GFR", "Glomerular filtration rate"), ("UF", "Ultrafiltration"), ("HD", "Hemodialysis"), ("KRT", "Kidney replacement therapy")]},
}

GLOSSARY_ABBR = [
 ("AF", "Atrial fibrillation"), ("CKD", "Chronic kidney disease"), ("CrCl", "Creatinine clearance (Cockcroft–Gault)"),
 ("DOAC", "Direct oral anticoagulant"), ("ECG", "Electrocardiogram"), ("eGFR", "Estimated glomerular filtration rate"),
 ("ERA", "European Renal Association"), ("ESC", "European Society of Cardiology"), ("GI", "Gastrointestinal"),
 ("HD", "Hemodialysis"), ("HR", "Hazard ratio"), ("INR", "International normalized ratio"), ("KRT", "Kidney replacement therapy"),
 ("LAAO", "Left atrial appendage occlusion"), ("LVEF", "Left ventricular ejection fraction"), ("NSAID", "Nonsteroidal anti-inflammatory drug"),
 ("OAC", "Oral anticoagulation"), ("PD", "Peritoneal dialysis"), ("RCT", "Randomized controlled trial"),
 ("TIA", "Transient ischemic attack"), ("UF", "Ultrafiltration"), ("VKA", "Vitamin K antagonist"),
]
GLOSSARY_TERMS = [
 ("Atrial fibrillation", "An irregular, often fast heart rhythm in which the upper chambers quiver instead of contracting."),
 ("Left atrial appendage", "A small pouch of the left upper chamber where most AF-related clots form."),
 ("Anticoagulant", "A medicine that slows blood clotting (a \"blood thinner\"), such as apixaban or warfarin."),
 ("Factor Xa inhibitor", "A DOAC that blocks clotting factor Xa: apixaban, rivaroxaban, edoxaban."),
 ("CHA2DS2-VA score", "A stroke-risk score for AF based on heart failure, hypertension, age, diabetes, prior stroke and vascular disease."),
 ("Competing risk", "An event, such as death from another cause, that prevents the outcome of interest from ever happening."),
 ("Time in therapeutic range", "The share of time a patient on warfarin spends with the INR inside the target range."),
 ("Dialysis Risk Score", "A proposed, unvalidated score to guide anticoagulation decisions on dialysis (Schneppe et al., 2026)."),
]
GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("heart-kidney-connection.html", "Heart", "The Heart–Kidney Connection", "How the heart and kidneys fail together."),
 ("cardiovascular-death-dialysis.html", "Dialysis", "Cardiovascular Death on Dialysis", "Sudden death, arrhythmia and stunning."),
 ("heart-failure-ckd.html", "Heart", "Heart Failure in CKD", "Treatment when both organs are weak."),
 ("potassium-hyperkalemia-ckd.html", "Electrolytes", "Potassium and Hyperkalemia", "Why potassium shifts matter to rhythm."),
 ("anemia-management.html", "Blood", "Anemia Management", "Hemoglobin targets and bleeding risk."),
 ("nsaid-kidney-injury.html", "Medicines", "NSAIDs and the Kidney", "Pain pills that hurt kidneys and raise bleeding."),
]

CALCS_END = [
 ("calc-af-anticoagulation.html", "AF Anticoagulation Decision", "CHA<sub>2</sub>DS<sub>2</sub>-VASc + HAS-BLED."),
 ("calc-doac-renal-dosing.html", "DOAC Renal Dosing", "Dose by creatinine clearance."),
 ("calc-cockcroft-gault.html", "Cockcroft–Gault CrCl", "The clearance DOAC labels use."),
 ("calc-cha2ds2-vasc.html", "CHA<sub>2</sub>DS<sub>2</sub>-VASc", "Stroke risk score."),
 ("calc-has-bled.html", "HAS-BLED", "Bleeding risk score."),
]
