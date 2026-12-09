# -*- coding: utf-8 -*-
"""Pregnancy on dialysis: Clinicians tab (English only).

Seed papers (Dec 9 2026, from William's Studies folder): Ní Catháin, Bramham & Hamill, CKJ 2026 sfag404 (CC BY)
and Imbert et al., NDT 2026 gfag108 (CC BY). Every number is in a cited source (PubMed-verified December 9, 2026)
or is labeled arithmetic. Fig tokens {{fig:aN}} and calc tokens {{calc:href|title|desc}} are expanded by build_guide.py.
"""

HERO_SUB_MD = ("Why pregnancy on dialysis needs near-daily dialysis, the targets that now define it (more than 36 hours a week, "
               "predialysis blood urea nitrogen below 35 mg/dL), anemia, blood pressure, preeclampsia that hides behind "
               "proteinuria and hypertension, kidney biopsy in pregnancy, and how to plan it within PhilHealth limits.")

HERO_SUMMARY = [
 ("Problem.", "Pregnancy on dialysis is still high risk: preterm birth is the rule, and preeclampsia, fetal growth restriction and neonatal intensive care admission are common. Thrice-weekly hemodialysis (HD) leaves the fetus exposed to urea and wide volume swings."),
 ("Evidence.", "Live births rose from 48% with 20 or fewer HD hours a week to 85% with more than 36 hours (Hladunewich et al., 2014); a midweek blood urea nitrogen (BUN) of 35 mg/dL best separated good from poor fetal outcomes (Luders et al., 2018)."),
 ("Practice.", "Intensify HD to more than 36 h/week or titrate to residual function, keep predialysis BUN below 35 mg/dL, adjust the dialysate, raise dry weight as pregnancy advances, target hemoglobin 100–110 g/L, start aspirin, and plan delivery in a tertiary center."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>Fertility is reduced on dialysis, but conception still happens, and outcomes have improved with intensified dialysis and neonatal care. A systematic review of 14 studies (2010–2020) reported a live birth rate of 71% and preterm birth below 37 weeks in 83%; a UK registry of 72 HD pregnancies (1997–2022) reported 96% live births at a median of 32 weeks (Baouche et al., 2023; Ní Catháin et al., 2026).</p>
<h4>Key physiology</h4>
<ul>
<li>Urea crosses the placenta; fetal osmotic diuresis produces polyhydramnios, a sign that maternal clearance is inadequate.</li>
<li>Plasma volume expands, so dry weight must rise; pregnancy is a state of mild respiratory alkalosis and erythropoietin resistance.</li>
<li>Serum beta-human chorionic gonadotropin (hCG) can be raised without pregnancy in dialysis patients, so diagnosis needs serial values and ultrasound.</li>
</ul>
<h4>What to do</h4>
<ul>
<li>HD more than 36 hours a week (or titrated to residual kidney function), predialysis BUN below 35 mg/dL (urea below 12.5 mmol/L).</li>
<li>Dialysate: potassium about 3 mEq/L, calcium about 1.5 mmol/L, bicarbonate 25–30 mmol/L, phosphate added as needed.</li>
<li>Post-dialysis blood pressure below 140/90 mmHg without intradialytic hypotension; labetalol, nifedipine or methyldopa; stop angiotensin-converting enzyme (ACE) inhibitors, angiotensin receptor blockers (ARBs), mineralocorticoid receptor antagonists (MRAs) and sodium–glucose cotransporter 2 (SGLT2) inhibitors at the first positive test.</li>
<li>Hemoglobin 100–110 g/L with intravenous iron and roughly doubled erythropoiesis-stimulating agent (ESA) doses; protein 1.5–1.8 g/kg/day; aspirin 150 mg nightly from the end of the first trimester to 36 weeks.</li>
<li>Screen for preeclampsia with platelets, liver enzymes, hemolysis markers, uterine artery Doppler and, where available, the soluble fms-like tyrosine kinase-1 to placental growth factor (sFlt-1/PlGF) ratio, not urine protein.</li>
</ul>
"""

SCORECARD = [
 ("85%", "Live births with &gt;36 HD hours a week vs 48% with ≤20 hours (Hladunewich 2014)"),
 ('&lt;35<span class="u">mg/dL</span>', "Predialysis BUN target (urea &lt;12.5 mmol/L)"),
 ("83%", "Preterm birth &lt;37 weeks across 14 studies, 2010–2020 (Baouche 2023)"),
 ("1.3%", "Serious complication rate of kidney biopsy in 76 pregnancies (Imbert 2026)"),
]
SCORECARD_SRC = "Ní Catháin 2026 · UK Renal Association 2019 · KDIGO Controversies 2025"

SECTIONS = [
 {"id": "md-overview", "pill": "The Case", "tag": "Overview",
  "h2": "A positive test in the dialysis unit",
  "html": """
<div class="fp-case"><div class="fp-case-lab">Fictional case · values illustrative, not targets</div>
<p><strong>Joanna, 29</strong>, from Iloilo, has been on hemodialysis (HD) three times a week for two years because of IgA nephropathy. She still passes about 400 mL of urine a day. Her periods have been irregular for months, so she ignored a missed one. A nurse notices she is nauseated and asks; a serum hCG is 2,400 IU/L, and 48 hours later it is 5,100 IU/L. Her predialysis blood urea nitrogen (BUN) last midweek was 62 mg/dL, hemoglobin 98 g/L, and she takes losartan, sevelamer and cinacalcet. She and her husband want to keep the pregnancy. PhilHealth will cover 156 sessions this year.</p>
<p class="fp-case-q"><strong>Ask yourself:</strong> what changes this week, in the prescription, the medicines and the funding plan, and who else must be in the room?</p></div>
<p>Pregnancy on dialysis used to be discouraged outright. Advances in dialysis delivery and neonatal care have changed the counseling from "do not" to "here is what it takes" (Ní Catháin et al., 2026). The work is front-loaded: confirm the pregnancy, change the dialysis prescription within days, stop fetotoxic drugs, and build a team of nephrology, maternal-fetal medicine (perinatology), neonatology and dietetics.</p>
<p class="key-rule">For Joanna: stop losartan, sevelamer and cinacalcet now; move to near-daily HD aiming for more than 36 hours a week and a predialysis BUN below 35 mg/dL; refer to a perinatologist this week; and start the funding conversation the same day.</p>
"""},

 {"id": "md-physiology", "pill": "Physiology", "tag": "Physiology",
  "h2": "Why the dialysis prescription must change",
  "html": """
<h3>Urea is fetotoxic, and the placenta lets it through</h3>
<p>Urea and other small solutes cross the placenta freely. A fetus bathed in high urea develops an osmotic diuresis, which shows up as <strong>polyhydramnios</strong>; in a pregnant dialysis patient that is read as a sign of inadequate maternal clearance and a reason to intensify further, whereas oligohydramnios points instead to placental insufficiency (Ní Catháin et al., 2026). Thrice-weekly HD gives a saw-tooth of urea, volume and blood pressure; more frequent, longer sessions flatten the peaks and allow slower ultrafiltration, protecting uteroplacental perfusion.</p>
<p>The clinical evidence follows a dose response. In the Canadian–United States comparison, live births were 86.4% in the intensively dialyzed Toronto cohort versus 61.4% in the American registry; across both, live births were 48% with 20 or fewer hours a week and 85% with more than 36 hours, with longer gestation and heavier infants (Hladunewich et al., 2014). A meta-regression of 681 pregnancies linked weekly HD hours with less preterm delivery and fewer small-for-gestational-age (SGA) infants (Piccoli et al., 2016). In 93 HD pregnancies, an average midweek BUN of 35 mg/dL best discriminated perinatal death or extreme prematurity (Luders et al., 2018).</p>
<h3>Pregnancy changes the baseline</h3>
<ul>
<li><strong>Volume.</strong> Total body water rises by 6–8 L; a pre-pregnancy dry weight becomes progressively too low. From the second trimester, target weight usually rises by 300–500 g a week (Ní Catháin et al., 2026).</li>
<li><strong>Acid–base.</strong> Progesterone drives a mild chronic respiratory alkalosis (mean pH about 7.44). A standard high-bicarbonate bath run daily risks alkalemia, hence a 25–30 mmol/L bath.</li>
<li><strong>Erythropoiesis.</strong> Plasma volume expands more than red cell mass, iron demand rises, and pregnancy is a state of relative erythropoietin resistance.</li>
<li><strong>Diagnosis.</strong> The hypothalamic–pituitary–ovarian axis is blunted (less pulsatile gonadotropin-releasing hormone, reduced prolactin clearance), so amenorrhea is common and a missed period means little. Anti-Müllerian hormone runs lower in CKD and should not be relied on to judge fertility (Piccoli et al., 2025). Serum hCG can be elevated without pregnancy in up to 14.5% of women on dialysis; look for a rapid serial rise and confirm a gestational sac on ultrasound (Ní Catháin et al., 2026).</li>
<li><strong>Screening tests.</strong> Combined first-trimester screening relies on hCG and pregnancy-associated plasma protein-A (PAPP-A), both altered in kidney failure and by heparin; prefer cell-free DNA where available, with nuchal translucency ultrasound.</li>
</ul>
"""},

 {"id": "md-prescription", "pill": "Dialysis Targets", "tag": "Prescription",
  "h2": "The intensified dialysis prescription",
  "html": """
<div class="table-wrap"><table class="fp-table">
<thead><tr><th>Element</th><th>Target in pregnancy</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Weekly HD time</td><td>More than 36 hours (for example 6 sessions of 6 hours)</td><td>Or titrate to residual kidney function in new starts and women with good urine output</td></tr>
<tr><td>Predialysis BUN</td><td>Below 35 mg/dL (urea below 12.5 mmol/L)</td><td>Midweek urea above 12.5 mmol/L had 88% sensitivity for adverse fetal outcome; Kt/V is not validated in pregnancy</td></tr>
<tr><td>Dialysate potassium</td><td>About 3 mEq/L</td><td>Daily sessions remove more potassium</td></tr>
<tr><td>Dialysate calcium</td><td>About 1.5 mmol/L</td><td>Fetal skeletal demand; supplement calcium and vitamin D if at risk of hypocalcemia</td></tr>
<tr><td>Dialysate bicarbonate</td><td>25–30 mmol/L</td><td>Pregnancy is a mild respiratory alkalosis</td></tr>
<tr><td>Phosphate</td><td>Keep in the normal range</td><td>Intensive HD often causes hypophosphatemia; add phosphate to the bath and stop binders</td></tr>
<tr><td>Dry weight</td><td>Reassess every session; rises 300–500 g/week from the second trimester</td><td>Lower, slower ultrafiltration</td></tr>
<tr><td>Blood pressure</td><td>Post-dialysis below 140/90 mmHg</td><td>Avoid intradialytic values below 120/70 mmHg</td></tr>
<tr><td>Anticoagulation</td><td>Unfractionated heparin or low-molecular-weight heparin in the circuit</td><td>Thromboprophylaxis on non-dialysis days if nephrotic or other risk factors</td></tr>
</tbody></table></div>
<p>Sources: Ní Catháin et al. (2026), Wiles et al. (2019), Oliverio and Hladunewich (2020).</p>
{{fig:a1}}
<h3>Access</h3>
<p>For women starting dialysis in pregnancy, perinatal outcomes did not differ between tunneled catheters and arteriovenous fistulas (AVFs) at the start of dialysis; in selected women an AVF can be created and used during pregnancy (10 created at a median of 14.5 weeks, 6 used successfully) (Jesudason et al., 2022). Reassess access after delivery.</p>
<h3>Peritoneal dialysis</h3>
<p>Peritoneal dialysis (PD) can continue, but the growing uterus limits fill volume and can displace the catheter. Reduce dwell volumes, increase the number of exchanges, consider tidal PD, and steer by predialysis-equivalent urea rather than Kt/V. Most women on PD will need supplemental or full HD as pregnancy advances (Ní Catháin et al., 2026). Women on PD have about half the chance of conceiving compared with HD; those planning pregnancy may consider switching.</p>
{{calc:calc-dialysis-adequacy-ktv.html|Kt/V Calculator|Useful outside pregnancy; in pregnancy steer by predialysis BUN}}
"""},

 {"id": "md-anemia-nutrition", "pill": "Anemia & Nutrition", "tag": "Anemia · Nutrition",
  "h2": "Anemia, nutrition and the medicines to stop",
  "html": """
<h3>Anemia</h3>
<p>Target hemoglobin 100–110 g/L with regular intravenous iron and continued ESA. Expect ESA requirements to roughly double; ESAs can be used throughout pregnancy, including the first trimester. Optimize hemoglobin before delivery and keep a high threshold for transfusion, because allosensitization narrows future transplant options (Ní Catháin et al., 2026).</p>
<h3>Nutrition: the renal diet is lifted</h3>
<ul>
<li><strong>Protein</strong> 1.5–1.8 g/kg/day; <strong>energy</strong> at least 35 kcal/kg/day, plus 300–400 kcal/day from the second trimester. Positive maternal weight gain is associated with fewer SGA infants and neonatal intensive care admissions.</li>
<li><strong>Folic acid 5 mg daily</strong>, ideally from before conception, plus water-soluble vitamins and zinc from the first trimester to replace dialytic losses.</li>
<li><strong>Binders</strong> can often stop with intensified dialysis. If still needed, calcium-based binders are acceptable; avoid sevelamer (theoretical effect on fetal ossification). Stop cinacalcet.</li>
<li>Involve a renal dietitian early; potassium and phosphate restrictions usually relax, and the dialysate is adjusted instead.</li>
</ul>
{{calc:calc-ckd-nutrition-rx.html|Nutrition Prescription Calculator|Protein and energy targets; enter the pregnancy targets above by hand}}
<h3>Medicine review</h3>
<div class="table-wrap"><table class="fp-table">
<thead><tr><th>Stop at the first positive test</th><th>Continue or start</th></tr></thead>
<tbody>
<tr><td>ACE inhibitors, angiotensin receptor blockers (ARBs), mineralocorticoid receptor antagonists (MRAs), SGLT2 inhibitors</td><td>Labetalol, nifedipine, methyldopa for blood pressure</td></tr>
<tr><td>Sevelamer, cinacalcet</td><td>Calcium-based binder if needed; ESA; intravenous iron</td></tr>
<tr><td>Mycophenolate (if used for glomerular disease)</td><td>Hydroxychloroquine, azathioprine, tacrolimus, steroids where indicated</td></tr>
<tr><td>Statins, warfarin and other teratogens on review</td><td>Heparin for the circuit; low-molecular-weight heparin if at thrombotic risk</td></tr>
</tbody></table></div>
<p>Women with advanced chronic kidney disease (CKD) who are planning pregnancy face a trade-off: renin–angiotensin blockade and SGLT2 inhibitors protect the kidney, so discuss continuing them with regular testing and stopping at the first positive test (Wiles et al., 2019). Tacrolimus whole-blood troughs fall in pregnancy while the unbound fraction rises, so watch for toxicity symptoms, not only levels. Magnesium sulfate for eclampsia prophylaxis should be omitted or dose-reduced, with dialysis used to treat toxicity (Ní Catháin et al., 2026).</p>
"""},

 {"id": "md-preeclampsia", "pill": "Preeclampsia", "tag": "Surveillance",
  "h2": "Blood pressure, preeclampsia and fetal surveillance",
  "html": """
<h3>Blood pressure</h3>
<p>Aim for a post-dialysis blood pressure below 140/90 mmHg. The target is borrowed from consensus guidance and from the Chronic Hypertension and Pregnancy (CHAP) trial, in which treating mild chronic hypertension to below 140/90 mmHg reduced the composite adverse outcome (30.2% vs 37.0%; adjusted risk ratio 0.82) without increasing SGA birth weight (Tita et al., 2022). No dialysis-specific trial exists.</p>
<h3>Aspirin</h3>
<p>Start low-dose aspirin (150 mg) by the end of the first trimester and continue to 36 weeks. This is extrapolated from trials that excluded dialysis, such as the Aspirin for Evidence-Based Preeclampsia Prevention (ASPRE) trial, in which 150 mg from 11–14 weeks reduced preterm preeclampsia from 4.3% to 1.6% (Rolnik et al., 2017). Routine calcium supplementation is not recommended for preeclampsia prevention.</p>
<h3>Recognizing preeclampsia when hypertension and proteinuria were already there</h3>
<p>Preeclampsia complicates 5–20% of dialysis pregnancies and is hard to see against preexisting hypertension and proteinuria. Do not use the urine protein-to-creatinine ratio. Instead:</p>
<ul>
<li>Clinical features: new headache, visual change, epigastric or right upper quadrant pain, rising blood pressure despite dialysis.</li>
<li>Laboratory: platelet count, liver enzymes, hemolysis markers.</li>
<li>Ultrasound: abnormal uterine artery Doppler and fetal growth restriction.</li>
<li>Angiogenic markers: in 97 women with CKD, the soluble fms-like tyrosine kinase-1 to placental growth factor (sFlt-1/PlGF) ratio was predictive of preterm preeclampsia only when sampled in the third trimester; in suspected preeclampsia, it detected 80% of cases at a 26% false-positive rate, and lower kidney function was associated with higher PlGF (Melamed et al., 2024). Interpret with that caveat.</li>
</ul>
{{fig:a2}}
<h3>Surveillance schedule</h3>
<ul>
<li>Weekly nephrology review of volume and blood pressure, alongside early consultant-led obstetric care.</li>
<li>Anatomy scan at 18–20 weeks, with cervical length (cervical insufficiency is more common on dialysis).</li>
<li>Growth scans every 2 weeks from viability (about 24 weeks) and weekly from 34 weeks, more often if Dopplers are abnormal.</li>
<li>Anti-Ro/La positive (for example lupus): fetal heart rate monitoring and fetal echocardiography.</li>
</ul>
"""},

 {"id": "md-new-onset", "pill": "New Kidney Disease", "tag": "Biopsy · New Starts",
  "h2": "Kidney disease found during pregnancy, and when to biopsy",
  "html": """
<p>Pregnancy is often a young woman's first contact with adult health care, and it unmasks kidney disease. When noninvasive work-up fails and the answer would change treatment before delivery, a native kidney biopsy is a reasonable option in the first two trimesters.</p>
<p>In a French nationwide series of 76 native biopsies in pregnancy (2006–2025), biopsy was done at a median of 13.5 weeks (range 4–26), mostly for nephrotic syndrome or non-nephrotic proteinuria (40.8% each). It gave a diagnosis in 94.7%: lupus nephritis 43%, focal segmental glomerulosclerosis 13%, membranous nephropathy 13%, IgA nephropathy 12%. One serious complication occurred (1.3%: gross hematuria needing one unit of red cells at 21 weeks); 11.8% had any adverse event, mostly pain from perinephric hematoma or self-limited hematuria. Specific treatment started in 63.2% (steroids 35.5%, hydroxychloroquine 27.6%, azathioprine 18.4%, calcineurin inhibitor 13.2%), and in one woman biopsy avoided empirical lupus therapy. Two women needed daily HD during pregnancy. Pregnancy outcomes in this group were poor: preeclampsia 16.4%, SGA 21.3%, intrauterine fetal death 9.0%, preterm birth 65.0% (Imbert et al., 2026).</p>
<ul>
<li>Do not biopsy to distinguish preeclampsia from kidney disease; preeclampsia is a clinical and angiogenic-marker diagnosis.</li>
<li>Avoid the third trimester; positioning and bleeding risk rise, and delivery may be the better first step.</li>
<li>Retrospective survey design: the numbers describe experienced centers and may underestimate complications elsewhere.</li>
</ul>
<p>Women who start dialysis during pregnancy usually keep meaningful residual function. Titrate dialysis to it, aiming for the same BUN target, and reassess residual function after delivery to decide whether dialysis can stop (Ní Catháin et al., 2026).</p>
"""},

 {"id": "md-counsel", "pill": "Counseling & PH Practice", "tag": "Practice",
  "h2": "Counseling, delivery and planning in the Philippines",
  "html": """
<h3>Before pregnancy</h3>
<ul>
<li>Ask every woman of reproductive age on dialysis about pregnancy intentions; offer effective contraception to those not planning, because spontaneous conception happens (Ní Catháin et al., 2026).</li>
<li>Discuss timing against transplantation: outcomes after a successful transplant are generally better, but waiting may not be realistic. Respect the woman's informed choice.</li>
<li>Give honest numbers: 2- to 10-fold higher risks of pregnancy loss, preeclampsia, preterm birth, fetal growth restriction and neonatal intensive care admission than the general population, but most pregnancies with intensive care end in a live birth.</li>
<li>Optimize first: HbA1c below 7% and retinal screening in diabetes; lupus quiescent for at least 6 months on pregnancy-safe drugs; echocardiography if cardiopulmonary risk; folic acid 5 mg.</li>
</ul>
<h3>Delivery and the fourth trimester</h3>
<ul>
<li>Deliver in a tertiary center with nephrology, perinatology, neonatology and anesthesia. If no complication forces earlier delivery, induction around 37 weeks lets dialysis and anticoagulation be timed. Mode of delivery follows obstetric indications; cesarean is often advised in polycystic kidney disease with a personal or family history of intracranial aneurysm.</li>
<li>Monitor potassium after a cesarean. After delivery, return to the usual schedule but reassess dry weight and blood pressure often; wait 4–6 weeks before restarting PD after a cesarean.</li>
<li>Encourage breastfeeding, check lactation safety of each drug, and avoid aggressive ultrafiltration, which can reduce milk volume.</li>
<li>Offer estrogen-free contraception, and reactivate the transplant listing; pregnancy suspends it.</li>
</ul>
<h3>Filipino practice context</h3>
<ul>
<li><strong>Funding.</strong> PhilHealth's hemodialysis benefit covers up to 156 sessions a year, enough for three a week. Near-daily dialysis from the first trimester to 37 weeks needs well over 156 sessions in the pregnancy alone (arithmetic: about 6 sessions × 28 weeks = 168). Start the funding plan on the day of diagnosis: social worker, Malasakit Center, Philippine Charity Sweepstakes Office (PCSO) and local government assistance, and the unit's own charity slots.</li>
<li><strong>Longer, not just more, sessions.</strong> Where sessions are capped, some units extend each session (for example 5–6 hours) and add sessions as funding allows; document predialysis BUN to show the need.</li>
<li><strong>PD households.</strong> Many Filipino PD patients live far from an HD unit. Plan the switch or supplemental HD early, before the uterus limits fill volume.</li>
<li><strong>Delivery hospital.</strong> Identify a hospital with a perinatologist, neonatal intensive care and in-hospital dialysis before 24 weeks, and confirm it can dialyze the mother during the admission.</li>
</ul>
<p>Globally, the greatest need for kidney replacement therapy in pregnancy is in low- and middle-income countries, where sustaining intensified dialysis is often impossible; counseling should be honest about what the local system can deliver (Ní Catháin et al., 2026).</p>
"""},

 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence",
  "h2": "Evidence at a glance",
  "html": """
<div class="table-wrap"><table class="fp-ev">
<thead><tr><th>Source</th><th>Design and population</th><th>Key finding</th></tr></thead>
<tbody>
<tr><td>Ní Catháin et al., 2026</td><td>Narrative review, ten practical tips</td><td>HD more than 36 h/week; predialysis urea below 12.5 mmol/L (BUN below 35 mg/dL); hemoglobin 100–110 g/L; protein 1.5–1.8 g/kg/day; aspirin 150 mg to 36 weeks</td></tr>
<tr><td>Hladunewich et al., 2014</td><td>Cohort comparison, 22 Toronto vs 70 US registry pregnancies</td><td>Live births 86.4% vs 61.4%; 48% with ≤20 h/week vs 85% with &gt;36 h/week</td></tr>
<tr><td>Piccoli et al., 2016</td><td>Systematic review and meta-regression, 681 pregnancies</td><td>Weekly HD hours associated with less preterm delivery and fewer SGA infants; preterm delivery 83% in case series</td></tr>
<tr><td>Luders et al., 2018</td><td>Cohort, 93 HD pregnancies</td><td>Midweek BUN of 35 mg/dL best discriminated perinatal death or extreme prematurity</td></tr>
<tr><td>Baouche et al., 2023</td><td>Systematic review, 14 studies, 2010–2020</td><td>Live births 71%; preterm birth 83%</td></tr>
<tr><td>Jesudason et al., 2022</td><td>International cohort, 23 women starting dialysis in pregnancy</td><td>No perinatal outcome difference between catheter and AVF starts; AVFs can be created and used in pregnancy</td></tr>
<tr><td>Melamed et al., 2024</td><td>Prospective blinded cohort, 97 women with CKD</td><td>sFlt-1/PlGF ratio predictive of preterm preeclampsia only in the third trimester; diagnostic 80% detection at 26% false positives</td></tr>
<tr><td>Imbert et al., 2026</td><td>Retrospective national survey, 76 biopsies in pregnancy</td><td>Diagnosis 94.7%; serious complication 1.3%; new treatment 63.2%</td></tr>
<tr><td>Tita et al., 2022 (CHAP)</td><td>Randomized trial, 2,408 women with mild chronic hypertension (not on dialysis)</td><td>Target below 140/90 mmHg reduced the composite adverse outcome (adjusted risk ratio 0.82)</td></tr>
<tr><td>Rolnik et al., 2017 (ASPRE)</td><td>Randomized trial, 1,776 high-risk women (not on dialysis)</td><td>Aspirin 150 mg: preterm preeclampsia 1.6% vs 4.3%</td></tr>
</tbody></table></div>
<p>Most dialysis-specific evidence is observational, from experienced centers, and recommendations rest on cohorts, consensus and extrapolation (Wiles et al., 2019; Popa et al., 2025).</p>
"""},
]

FIG_TEXT = {
 "a1": {"alt": "Algorithm: positive pregnancy test on dialysis. Confirm with serial serum hCG and ultrasound; same week stop ACE inhibitors, ARBs, MRAs, SGLT2 inhibitors, sevelamer and cinacalcet and start folic acid 5 mg; intensify HD to more than 36 hours a week or titrate to residual function; target predialysis BUN below 35 mg/dL; adjust dialysate; check BUN weekly and intensify further if above 35 or polyhydramnios.",
        "desc": "From a positive test to the intensified prescription. Based on Ní Catháin et al. (2026) and Wiles et al. (2019).",
        "abbr": [("hCG", "Human chorionic gonadotropin"), ("BUN", "Blood urea nitrogen"), ("HD", "Hemodialysis"), ("PD", "Peritoneal dialysis"),
                 ("ACEi", "Angiotensin-converting enzyme inhibitor"), ("ARB", "Angiotensin receptor blocker"), ("MRA", "Mineralocorticoid receptor antagonist"),
                 ("SGLT2i", "Sodium–glucose cotransporter 2 inhibitor")]},
 "a2": {"alt": "Algorithm: suspected preeclampsia in a pregnant woman on dialysis. Do not use urine protein. Check symptoms and blood pressure, platelets, liver enzymes and hemolysis, uterine artery Doppler and fetal growth, and the sFlt-1/PlGF ratio where available; if positive, admit to a tertiary center, plan delivery and give magnesium only at reduced dose with dialysis available.",
        "desc": "Preeclampsia on dialysis is a clinical, laboratory and ultrasound diagnosis. Based on Ní Catháin et al. (2026) and Melamed et al. (2024).",
        "abbr": [("sFlt-1", "Soluble fms-like tyrosine kinase-1"), ("PlGF", "Placental growth factor"), ("BP", "Blood pressure"), ("HELLP", "Hemolysis, elevated liver enzymes, low platelets")]},
}

GLOSSARY_ABBR = [
 ("ACE", "Angiotensin-converting enzyme"), ("ARB", "Angiotensin receptor blocker"), ("ASPRE", "Aspirin for Evidence-Based Preeclampsia Prevention (trial)"),
 ("AVF", "Arteriovenous fistula"), ("BUN", "Blood urea nitrogen"), ("CHAP", "Chronic Hypertension and Pregnancy (trial)"), ("CKD", "Chronic kidney disease"),
 ("ESA", "Erythropoiesis-stimulating agent"), ("HD", "Hemodialysis"), ("hCG", "Human chorionic gonadotropin"), ("MRA", "Mineralocorticoid receptor antagonist"),
 ("PAPP-A", "Pregnancy-associated plasma protein-A"), ("PCSO", "Philippine Charity Sweepstakes Office"), ("PD", "Peritoneal dialysis"),
 ("PlGF", "Placental growth factor"), ("SGA", "Small for gestational age"), ("SGLT2", "Sodium–glucose cotransporter 2"),
 ("sFlt-1", "Soluble fms-like tyrosine kinase-1"),
]
GLOSSARY_TERMS = [
 ("Dry weight", "Your weight with no extra fluid; in pregnancy it has to go up every week."),
 ("Perinatologist", "An obstetrician who specializes in high-risk pregnancy (maternal-fetal medicine)."),
 ("Polyhydramnios", "Too much fluid around the baby; on dialysis it can mean the mother's urea is too high."),
 ("Preeclampsia", "A pregnancy disorder of the placenta that raises blood pressure and can harm the kidneys, liver, brain and baby."),
 ("Residual kidney function", "The work your own kidneys still do, shown by how much urine you pass."),
 ("Small for gestational age", "A baby smaller than expected for the weeks of pregnancy."),
]
GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("ckd-and-pregnancy.html", "Women's Health", "CKD and Pregnancy", "Risk by CKD stage, safe medicines, transplant and lupus pregnancies."),
 ("hemodialysis-access-lifeline.html", "Dialysis", "Hemodialysis Access", "Fistulas, grafts and catheters, and how to protect them."),
 ("anemia-management.html", "Dialysis", "Anemia Management", "Iron, ESAs and hemoglobin targets in CKD."),
 ("peritoneal-dialysis-ckd.html", "Dialysis", "Peritoneal Dialysis", "How PD works at home, and when it needs to change."),
 ("kidney-transplant.html", "Transplant", "Kidney Transplant", "Getting listed, and pregnancy after a transplant."),
 ("dialysis-not-a-free-pass.html", "Nutrition", "Dialysis Is Not a Free Pass", "How to eat after dialysis starts."),
]

CALCS_END = [
 ("calc-dialysis-adequacy-ktv.html", "Kt/V", "Dialysis adequacy outside pregnancy."),
 ("calc-ckd-nutrition-rx.html", "Nutrition Prescription Calculator", "Protein and energy targets."),
 ("calc-idwg-fluid.html", "Interdialytic Weight Gain", "Interdialytic weight gain (IDWG) and ultrafiltration rate."),
]
