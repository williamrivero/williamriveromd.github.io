# -*- coding: utf-8 -*-
"""High-flow AV fistula and the heart: Clinicians tab (English only).

Seed paper: Pinto, Nunes, Pazeli Júnior, Vieira & da Hora Passos, Nephrol Dial Transplant 2026 (gfag261),
"Beyond access flow: the FLASH multiorgan framework for assessing high-flow arteriovenous fistulas in hemodialysis".
Every other number is from a PubMed-verified source in refs.json (checked December 9, 2026) or is labeled arithmetic.
Fig tokens {{fig:xN}} and calc tokens {{calc:href|title|desc}} are expanded by build_guide.py.
"""

HERO_SUB_MD = ("A physiology-first approach to the high-flow arteriovenous fistula (AVF): why access flow (Qa) is exposure "
               "rather than diagnosis, how the FLASH framework (Fistula, Load, lung water, Systemic venous congestion, Heart) "
               "organizes the work-up, why volume comes first, and when flow reduction or ligation is reasonable, adapted to "
               "Philippine dialysis practice.")

HERO_SUMMARY = [
 ("Concept.", "High access blood flow (Qa), high-output physiology and clinical cardiovascular intolerance are related but distinct states. The question is not how much blood crosses the fistula but how this patient responds to it."),
 ("Assess.", "Start with the clinical and dialysis context, then FLASH: Qa and access location, cardiac output (CO) and Qa/CO, lung ultrasound B-lines, systemic venous Doppler, and echocardiography of both ventricles."),
 ("Act.", "Optimize volume first. Consider flow reduction only when substantial Qa coincides with a disproportionate systemic flow response and persistent cardiac, pulmonary or venous consequences; ligation when the access is no longer needed."),
]

CLINICAL_ABSTRACT = """
<h4>Background</h4>
<p>An arteriovenous fistula (AVF) adds a permanent low-resistance circuit: systemic vascular resistance falls, venous return, stroke volume and cardiac output (CO) rise. Most patients adapt. A minority develop high-output physiology and cardiovascular intolerance: heart failure, pulmonary hypertension, right ventricular (RV) dysfunction or congestion.</p>
<h4>Evidence anchors</h4>
<p>In 96 patients, access flow (Qa) of 2.0 L/min or more identified high-output cardiac failure with 89% sensitivity and 100% specificity, and upper-arm fistulas carried more flow (1.58 vs 0.95 L/min). Fistula creation raised left ventricular (LV) mass by 7.4 g within 6 weeks, by 15.5 g when Qa was at least 600 mL/min. Ligation in stable transplant recipients reduced LV mass by 22.1 g at 6 months versus a 1.2 g rise in controls.</p>
<h4>The FLASH framework</h4>
<ul>
<li><strong>F</strong>istula: Qa, location, configuration, serial trend.</li>
<li><strong>L</strong>oad: CO, cardiac index, left ventricular outflow tract velocity-time integral (LVOT VTI), Qa/CO.</li>
<li><strong>A</strong>ssessment of extravascular lung water: lung ultrasound B-lines.</li>
<li><strong>S</strong>ystemic venous congestion: inferior vena cava, hepatic, portal and intrarenal venous Doppler.</li>
<li><strong>H</strong>eart: LV and RV size and function, tricuspid regurgitation velocity, estimated pulmonary artery systolic pressure (PASP), and tricuspid annular plane systolic excursion (TAPSE) relative to PASP.</li>
</ul>
<h4>What to do</h4>
<ul>
<li>Optimize volume before attributing symptoms to the fistula; reassess after ultrafiltration.</li>
<li>Qa around or above 2 L/min and a high Qa/CO ratio prompt cardiovascular assessment, not intervention.</li>
<li>Flow reduction (banding, proximal artery restriction) when high Qa coincides with persistent cardiac, pulmonary or venous consequences; ligation when access preservation is unnecessary or reduction fails.</li>
</ul>
<p class="ca-bottom">FLASH is a conceptual framework, not a validated score or treatment algorithm: it organizes physiology, it does not prove causality.</p>
"""

SCORECARD = [
 ("≥2.0<span class=\"u\">L/min</span>", "Qa that identified high-output heart failure, sens 89%, spec 100%, single cohort of 96 (Basile 2008)"),
 ("+15.5<span class=\"u\">g</span>", "LV mass rise 6 weeks after AVF creation when Qa ≥600 mL/min (Stoumpos 2021)"),
 ("−22.1<span class=\"u\">g</span>", "LV mass change 6 months after ligation in transplant recipients, RCT (Rao 2019)"),
 ("40→22%", "Qa/CO after proximal artery restriction in 31 patients with heart failure (Huang 2023)"),
]
SCORECARD_SRC = "Pinto et al., NDT 2026 (FLASH framework)"

SECTIONS = [
 {"id": "md-overview", "pill": "The Case", "tag": "Overview",
  "h2": "A breathless patient with a booming fistula",
  "html": """
<div class="fp-case"><div class="fp-case-lab">Fictional case · values illustrative</div>
<p><strong>Mang Rodel, 61</strong>, from Iloilo City, has hypertensive kidney disease and has dialyzed twice a week for seven years through a left brachiocephalic fistula that is now large and tortuous. Over three months he has become breathless after one flight of stairs and sleeps on three pillows. His pre-dialysis blood pressure (BP) is 150/70 mmHg, heart rate 96 beats per minute, hemoglobin 9.8 g/dL. He leaves most sessions 1 to 1.5 kg above his target weight because he cramps.</p>
<p>A duplex study done for an unrelated arm complaint reports an access flow (Qa) of 2.4 L/min. The resident asks whether he should be referred for banding.</p>
<p class="fp-case-q"><strong>Ask yourself:</strong> what would you measure, and what would you correct, before you blame the fistula?</p></div>
<p>The FLASH paper starts exactly here. High Qa describes <em>exposure</em>; high-output physiology describes the <em>systemic response</em>; cardiovascular intolerance describes the <em>organ-level consequence</em>. These overlap but are not synonyms, and the same Qa can mean very different things depending on cardiac reserve, volume status, anemia and pulmonary vascular load (Pinto et al., 2026).</p>
<p>Mang Rodel has at least four reasons to be breathless besides his fistula: incomplete ultrafiltration (UF), anemia, long-standing hypertensive heart disease and the long interdialytic interval of a twice-weekly schedule. The framework does not ask which single cause is true. It asks how much each compartment contributes, and how that changes when the reversible parts are fixed.</p>
<p class="key-rule">Assessment should move beyond how much blood crosses the fistula toward how this patient responds to that flow.</p>
"""},

 {"id": "md-physiology", "pill": "Physiology", "tag": "Physiology",
  "h2": "From shunt to strain: the physiology",
  "html": """
<p>Creating an AVF inserts a permanent low-resistance limb into the systemic circulation. Systemic vascular resistance falls, venous return and preload rise, and stroke volume and CO increase. Sympathetic activation and fluid retention help hold arterial pressure (MacRae et al., 2004; Pinto et al., 2026). The response is adaptive at first; it becomes maladaptive when it is sustained, large relative to reserve, or layered on structural heart disease.</p>
<ul class="fp-list">
<li><strong>Left ventricle.</strong> In 40 patients studied with cardiac magnetic resonance before and 6 weeks after first AVF creation, LV mass rose by 7.4 g (95% CI 1.1–13.7), with larger end-diastolic volume and CO. The rise was 15.5 g when Qa was at least 600 mL/min, against a small fall when Qa was lower (Stoumpos et al., 2021).</li>
<li><strong>Right ventricle and pulmonary circulation.</strong> More venous return, higher left-sided filling pressures and pulmonary vascular load converge on the RV. In 44 patients on maintenance hemodialysis (HD), Qa was higher in those with TAPSE below 16 mm (1,632 vs 1,061 mL/min), and high Qa independently predicted impaired RV function (Yilmaz et al., 2016).</li>
<li><strong>Location matters.</strong> Upper-arm fistulas carried more flow than forearm fistulas (mean 1.58 vs 0.95 L/min), and seven of the ten patients with high-output cardiac failure had an upper-arm access (Basile et al., 2008).</li>
<li><strong>The ratio.</strong> Qa/CO expresses how much of the cardiac output the access steals. In the same cohort, Qa/CO of 20% or more had 100% sensitivity and 74.7% specificity for high-output failure (Basile et al., 2008). Values of 20%–30% are proposed markers of disproportionate flow but are not validated thresholds (Pinto et al., 2026).</li>
</ul>
<div class="fp-formula">Qa/CO (%) = (Qa in mL/min ÷ 1,000) ÷ CO in L/min × 100 · Mang Rodel: 2.4 ÷ 7.5 × 100 = 32% (arithmetic, illustrative CO)</div>
<p>Across observational studies, higher fistula flow was consistently associated with incident or worsening heart failure, LV dilatation, lower ejection fraction and higher natriuretic peptides, though heterogeneity precluded meta-analysis (Shah et al., 2025).</p>
{{calc:calc-access-flow-cardiac.html|Access Flow and Cardiac Burden Worksheet|Qa/CO percentage, change in Qa from baseline, and warnings when measurements are not comparable.}}
"""},

 {"id": "md-flash", "pill": "FLASH", "tag": "The Framework",
  "h2": "The FLASH framework, domain by domain",
  "html": """
{{fig:m1}}
<p>FLASH is a mnemonic for five complementary domains, evaluated after the clinical and dialysis context. The order of the letters is not the order of the examination; echocardiography need not wait until the end, and not every measurement is needed in every patient (Pinto et al., 2026).</p>
<div class="table-wrap"><table class="fp-ev">
<thead><tr><th>Domain</th><th>Core assessment</th><th>When indicated</th><th>Interpretation caveat</th></tr></thead>
<tbody>
<tr><td><strong>Context</strong></td><td>Symptoms, BP, dialysis tolerance, volume status, UF response, trajectory</td><td>Reassess after volume optimization</td><td>Post-dialysis assessment alone does not ensure euvolemia</td></tr>
<tr><td><strong>F · Fistula</strong></td><td>Qa, access location and configuration</td><td>Serial duplex or ultrasound dilution</td><td>Methods differ; intradialytic BP and UF change Qa. Compare like with like</td></tr>
<tr><td><strong>L · Load</strong></td><td>CO, cardiac index, Qa/CO</td><td>LVOT VTI, stroke volume under comparable loading</td><td>High CO can be adaptation; consequences can occur without very high CO when reserve is limited</td></tr>
<tr><td><strong>A · Lung water</strong></td><td>Lung ultrasound B-line burden and distribution; pleural effusion</td><td>Serial scans after UF</td><td>Strongest evidence base of the congestion tools; not specific to AVF</td></tr>
<tr><td><strong>S · Systemic veins</strong></td><td>Inferior vena cava; hepatic and portal Doppler</td><td>Intrarenal venous Doppler; modified venous excess ultrasound (VExUS)</td><td>Incompletely validated in maintenance HD; does not measure volume</td></tr>
<tr><td><strong>H · Heart</strong></td><td>LV and RV size and function, diastolic indices, TR velocity, estimated PASP</td><td>TAPSE/PASP, comprehensive echo, selective right-heart catheterization</td><td>No AVF-specific TAPSE/PASP threshold exists</td></tr>
</tbody></table></div>
<p><strong>Measuring Qa/CO well.</strong> Measure Qa and CO close in time, under similar conditions, and record BP, heart rate, volume status and the timing relative to dialysis. Ratios built from measurements separated by large UF, hypotension or other hemodynamic change should be read cautiously. Routine intradialytic echocardiography is not required (Pinto et al., 2026).</p>
{{fig:a1}}
"""},

 {"id": "md-congestion", "pill": "Congestion Patterns", "tag": "Lungs and Veins",
  "h2": "Two compartments, five patterns",
  "html": """
{{fig:m2}}
<p>Lung ultrasound and systemic venous Doppler look at different compartments. B-lines reflect extravascular lung water; the inferior vena cava with hepatic, portal and intrarenal venous Doppler (the VExUS approach) reflects backward transmission of right-sided pressure. Neither measures total-body volume, and their dissociation is information, not contradiction (Pinto et al., 2026).</p>
<div class="table-wrap"><table class="fp-ev">
<thead><tr><th>Pattern</th><th>Lungs</th><th>Systemic veins</th><th>Physiologic reading</th></tr></thead>
<tbody>
<tr><td><strong>A</strong></td><td>Dry</td><td>Normal</td><td>No relevant congestion; high flow may be tolerated</td></tr>
<tr><td><strong>B</strong></td><td>Relatively spared</td><td>Congested</td><td>Predominantly right-sided consequences</td></tr>
<tr><td><strong>C</strong></td><td>Congested</td><td>Relatively spared</td><td>Predominantly pulmonary or left-sided involvement</td></tr>
<tr><td><strong>D</strong></td><td>Congested</td><td>Congested</td><td>Multicompartmental congestion</td></tr>
<tr><td><strong>E</strong></td><td colspan="2">Mixed or discordant</td><td>Interpret with symptoms, echo, Qa, dialysis timing</td></tr>
</tbody></table></div>
<p><strong>Practical lung ultrasound.</strong> In 98 patients on HD, 4-, 6- and 8-zone scans agreed closely with the 28-zone reference (all correlations above 0.84; AUC above 0.83 for moderate-to-severe congestion), so an abbreviated protocol is reasonable at the chairside (Reisinger et al., 2022). In a randomized trial of 71 hypertensive HD patients, a lung ultrasound-guided strategy reduced dry weight more often (54.3% vs 13.9%) and lowered 48-hour systolic BP more (−6.6 vs −0.7 mmHg) (Loutradis et al., 2019).</p>
<p class="key-rule">These patterns are dynamic and change within hours of UF. Reassess after volume removal before naming a phenotype.</p>
"""},

 {"id": "md-heart", "pill": "Heart and RV", "tag": "Heart",
  "h2": "The heart domain: watch the right ventricle",
  "html": """
<p>Echocardiography should integrate LV dimensions, systolic and diastolic function, estimated filling pressures, RV size and performance, tricuspid regurgitation and estimated PASP (Pinto et al., 2026).</p>
<ul class="fp-list">
<li><strong>RV systolic function vs coupling.</strong> TAPSE, tissue Doppler S′ and fractional area change describe RV systolic performance under prevailing load. TAPSE/PASP is a noninvasive surrogate of RV–pulmonary arterial coupling, but it correlates only moderately with invasive coupling (pooled r = 0.52), is load-dependent and has no AVF-specific threshold (Pinto et al., 2026).</li>
<li><strong>Pulmonary hypertension probability.</strong> Peak tricuspid regurgitation velocity (TRV) above 2.8 m/s suggests pulmonary hypertension; above 3.4 m/s indicates high echocardiographic probability; in between, other echocardiographic signs decide (Humbert et al., 2022). Pulmonary hypertension in HD is usually multifactorial and should not be attributed automatically to the AVF.</li>
<li><strong>Right-heart catheterization.</strong> Consider it in unexplained symptoms with intermediate or high echo probability when invasive data will change management. It separates elevated filling pressures, raised pulmonary vascular resistance and high-output physiology; transient fistula occlusion during the study can show flow dependence (Pinto et al., 2026; Humbert et al., 2022).</li>
</ul>
<p><strong>What occlusion shows, and what it does not.</strong> In five patients with dyspnea, heart failure and pulmonary hypertension, manual occlusion during catheterization lowered CO by only 1.1 L/min on average, whereas definitive banding or closure lowered it by 4.0 L/min at about 90 days, with marked falls in biventricular filling and pulmonary pressures (Raza et al., 2015). Acute and sustained flow reduction are not equivalent.</p>
<p><strong>The bedside Nicoladoni–Branham sign.</strong> Compressing the fistula for 30 seconds in 23 transplant recipients raised mean BP from 98 to 112 mmHg and slowed heart rate from 71 to 61 beats per minute, while CO fell from 6.9 to 5.6 L/min and baroreflex sensitivity rose (Velez-Roa et al., 2004). A clear response suggests an acute hemodynamic contribution; an absent response does not exclude one, and the sign is not a validated test (Pinto et al., 2026).</p>
<div class="alert alert-amber"><div class="alert-icon">⚠️</div><div class="alert-body"><h4>Compression is a clinician's maneuver</h4><p>Brief, supervised compression only, in a monitored setting. Prolonged or repeated compression risks access thrombosis; teach patients never to press or bind their own fistula.</p></div></div>
"""},

 {"id": "md-decide", "pill": "Decisions", "tag": "From Phenotype to Decision",
  "h2": "Volume first, then flow reduction, rarely ligation",
  "html": """
{{fig:a2}}
<p><strong>1. Fix volume before blaming the fistula.</strong> Inadequate volume control is the commonest reason for breathlessness on HD. Assess and correct it first, preferably with objective tools, and reassess persistent symptoms afterwards. Volume overload and access-related intolerance can coexist, and improvement after UF does not exclude an access contribution (Pinto et al., 2026). Correct anemia and treat the underlying heart disease in parallel.</p>
<p><strong>2. Qa alone never triggers intervention.</strong> Qa around or above 2 L/min and a high Qa/CO ratio identify patients who warrant cardiovascular assessment, not an operation (Pinto et al., 2026; Lok et al., 2020).</p>
<p><strong>3. Flow reduction when exposure meets consequence.</strong> Consider it when substantial Qa is accompanied by a disproportionate systemic flow response and clinically meaningful consequences: persistent heart failure symptoms or recurrent decompensation, progressive remodeling, elevated filling pressures, pulmonary hypertension, RV dysfunction, or persistent venous or pulmonary congestion. The goal is to lower the burden while keeping a usable access, not to reach a universal Qa target (Pinto et al., 2026).</p>
<ul class="fp-list">
<li>In 31 patients with heart failure, proximal artery restriction plus distal artery ligation lowered Qa from 2,047 to 1,001 mL/min and Qa/CO from 40% to 22%, improved cardiac function class at 6 months, and left primary patency at 96.8%, 93.5% and 75.2% at 6, 12 and 24 months (Huang et al., 2023).</li>
<li>Surgical banding lowered Qa and CO intraoperatively, and the fall was sustained for up to a year (Murray et al., 2004).</li>
</ul>
<p><strong>4. Ligation when the access is no longer needed or reduction fails.</strong> In a randomized trial of 64 stable kidney transplant recipients, ligation reduced LV mass by 22.1 g at 6 months against a 1.2 g rise in controls, with falls in LV volumes, CO, atrial volumes and NT-proBNP (Rao et al., 2019). Clinical outcome benefit was not tested, and a functioning fistula is a backup if the graft fails, so individualize.</p>
<p><strong>5. Reassess.</strong> Concordant improvement in systemic flow, loading conditions and symptoms after flow reduction strengthens the inference of an access contribution; persistence despite substantial reduction points to other mechanisms (Pinto et al., 2026).</p>
<p class="key-rule">Mang Rodel: reach his target weight (a third weekly session if needed), treat his anemia, scan lungs and veins and get an echo before and after. If high CO, RV strain or pulmonary hypertension persist once he is euvolemic, refer for flow reduction.</p>
"""},

 {"id": "md-philippines", "pill": "PH Practice", "tag": "Philippine Practice",
  "h2": "Applying FLASH in Philippine units",
  "html": """
<ul class="fp-list">
<li><strong>Twice-weekly schedules confound everything.</strong> Many Filipino patients dialyze twice weekly for cost. The long interdialytic gap raises interdialytic weight gain and congestion, so volume-driven breathlessness is common and must be addressed before an access is blamed. Consider a third session, at least temporarily, during the work-up.</li>
<li><strong>Measure Qa by duplex, the same way each time.</strong> Ultrasound dilution monitors are not available in most units; duplex in the vascular laboratory or by a trained nephrologist is the practical method. Record the site, technique, BP and timing relative to dialysis so serial values are comparable. Do not record the machine blood pump speed (Qb) as Qa.</li>
<li><strong>Use the probe you have.</strong> A focused cardiac, lung and inferior vena cava scan by the nephrologist answers most FLASH questions at the chairside; reserve comprehensive echocardiography and right-heart catheterization for patients in whom the result will change the decision.</li>
<li><strong>Upper-arm accesses and long vintage.</strong> Patients with upper-arm fistulas that have enlarged over many years are the group to examine deliberately, including the aneurysmal fistula, which has its own guide.</li>
<li><strong>Plan the team before the referral.</strong> Banding or proximal artery restriction needs a vascular surgeon familiar with flow-reduction techniques; decide together with cardiology, and document pre- and post-procedure Qa, echo and lung ultrasound.</li>
<li><strong>After transplant.</strong> Ask the transplant team whether to keep or close a high-flow fistula; weigh the LV benefit against the value of a backup access.</li>
</ul>
"""},

 {"id": "md-evidence", "pill": "Evidence", "tag": "Evidence and Limits",
  "h2": "Strength of the evidence",
  "html": """
<p>FLASH is a narrative review proposing a conceptual framework; it is explicitly not a validated diagnostic protocol, scoring system, staging classification or treatment algorithm, and it does not establish AVF causality (Pinto et al., 2026).</p>
<ul class="fp-list">
<li><strong>Qa and Qa/CO thresholds:</strong> derived from small single cohorts (Basile et al., 2008); not validated as intervention criteria.</li>
<li><strong>Remodeling after creation:</strong> prospective imaging cohort, 6 weeks, no clinical outcomes (Stoumpos et al., 2021).</li>
<li><strong>Ligation:</strong> one randomized trial in transplant recipients with an imaging primary outcome (Rao et al., 2019).</li>
<li><strong>Flow reduction:</strong> retrospective series and case reports (Huang et al., 2023; Murray et al., 2004; Raza et al., 2015).</li>
<li><strong>Congestion tools:</strong> lung ultrasound is better supported than systemic venous Doppler in HD (Reisinger et al., 2022; Loutradis et al., 2019).</li>
<li><strong>Guideline position:</strong> the Kidney Disease Outcomes Quality Initiative (KDOQI) 2019 guideline favors individualized assessment and surveillance of access complications (Lok et al., 2020).</li>
</ul>
<p>Practical stance: use FLASH to structure reasoning and communication across nephrology, cardiology and vascular surgery; treat volume and anemia first; intervene on flow only when exposure and consequence line up and persist.</p>
"""},
]

FIG_TEXT = {
 "o2": {"alt": "Clinician overview poster: high-flow AV fistula, how does this patient respond to the flow? Start with context; F fistula Qa; L load cardiac output and Qa/CO; A lung water B-lines; S systemic venous congestion IVC and Doppler; H heart LV, RV, TAPSE/PASP, TR velocity; volume first; flow reduction when high Qa meets real cardiac consequences. Qa of 2 L/min prompts assessment, not intervention.",
        "desc": "The clinician summary on one page: context first, the five FLASH domains, volume before blame, and when flow reduction fits.",
        "abbr": [("Qa", "Access blood flow"), ("CO", "Cardiac output"), ("IVC", "Inferior vena cava"), ("TAPSE", "Tricuspid annular plane systolic excursion"), ("PASP", "Pulmonary artery systolic pressure")]},
 "m1": {"alt": "Infographic: the FLASH framework. F fistula, access-related exposure (Qa); L load, systemic flow response (CO, CI, Qa/CO); A lung water, pulmonary congestion (B-lines); S systemic venous congestion, IVC and venous Doppler; H heart, adaptation or maladaptation (LV, RV, PASP); all within the clinical and dialysis context.",
        "desc": "Five complementary domains, read inside the clinical and dialysis context. A conceptual guide, not a score.",
        "abbr": [("Qa", "Access blood flow"), ("CO", "Cardiac output"), ("CI", "Cardiac index"), ("IVC", "Inferior vena cava"), ("LV/RV", "Left/right ventricle"), ("PASP", "Pulmonary artery systolic pressure")]},
 "m2": {"alt": "Infographic: two compartments, five patterns. A no relevant congestion; B systemic venous predominant; C pulmonary predominant; D both compartments; E mixed or discordant. Reassess after ultrafiltration.",
        "desc": "Lung ultrasound and systemic venous Doppler interrogate different compartments; discordance carries physiological meaning.",
        "abbr": []},
 "a1": {"alt": "Flowchart of the FLASH assessment: suspicion from symptoms or high Qa; clinical and dialysis context; optimize volume and reassess; then F fistula, L load, A lung water, S systemic veins, H heart; integrate into patterns from preserved tolerance to multicompartmental involvement; reassess after UF or flow change.",
        "desc": "How the domains fit together in practice: context and volume first, the five domains in the order the presentation demands, then integration and reassessment.",
        "abbr": [("Qa", "Access blood flow"), ("CO", "Cardiac output"), ("UF", "Ultrafiltration"), ("LUS", "Lung ultrasound"), ("IVC", "Inferior vena cava"), ("TRV", "Tricuspid regurgitation velocity")]},
 "a2": {"alt": "Flowchart of decisions for a high-flow fistula: optimize volume, anemia and heart disease; if consequences persist with substantial Qa and disproportionate systemic flow, consider flow reduction when the access is needed, or ligation when it is not; if consequences resolve, keep the access and monitor; reassess after any change.",
        "desc": "Qa prompts assessment. Persisting consequences after euvolemia point to flow reduction; ligation is for when the access is no longer needed.",
        "abbr": [("Qa", "Access blood flow"), ("CO", "Cardiac output"), ("RV", "Right ventricle"), ("PH", "Pulmonary hypertension")]},
}

GLOSSARY_ABBR = [
 ("AVF", "Arteriovenous fistula"), ("BP", "Blood pressure"), ("CI", "Cardiac index"), ("CO", "Cardiac output"),
 ("HD", "Hemodialysis"), ("IVC", "Inferior vena cava"), ("LUS", "Lung ultrasound"), ("LV", "Left ventricle"),
 ("LVOT VTI", "Left ventricular outflow tract velocity-time integral"), ("NT-proBNP", "N-terminal pro-B-type natriuretic peptide"),
 ("PASP", "Pulmonary artery systolic pressure"), ("Qa", "Access blood flow"), ("Qb", "Blood pump flow on the dialysis machine"),
 ("RV", "Right ventricle"), ("TAPSE", "Tricuspid annular plane systolic excursion"), ("TRV", "Tricuspid regurgitation velocity"),
 ("UF", "Ultrafiltration"), ("VExUS", "Venous excess ultrasound"),
]
GLOSSARY_TERMS = [
 ("High-flow fistula", "A fistula carrying a large share of the cardiac output; values around or above 2 L/min usually prompt assessment."),
 ("Qa/CO ratio", "The fraction of cardiac output passing through the access."),
 ("Thrill", "The buzz felt over a working fistula."),
 ("Banding", "Surgical narrowing of a fistula to reduce its flow while keeping it usable."),
 ("Proximal artery restriction", "Narrowing of the feeding artery near the anastomosis to reduce flow."),
 ("Ligation", "Surgical closure of a fistula."),
 ("Nicoladoni–Branham sign", "Slowing of the heart rate and a rise in blood pressure when a fistula is briefly compressed."),
 ("B-lines", "Vertical lung ultrasound artifacts that increase with lung water."),
 ("Dry weight / target weight", "The weight aimed for at the end of a session, when extra fluid has been removed without symptoms."),
]
GLOSS_HEAD = ("Glossary &amp; abbreviations", "Glosaryo at mga daglat", "Glosaryo ug mga minubo", "Glosaryo at deng daglat")

RELATED = [
 ("hemodialysis-access-lifeline.html", "Dialysis Access", "The Access Lifeline", "Creating, maturing and protecting hemodialysis access."),
 ("dialysis-access-care.html", "Dialysis Access", "Dialysis Access Care", "Protecting your fistula or graft every day."),
 ("avf-aneurysm-and-changes.html", "Dialysis Access", "Your Fistula After Years on Dialysis", "Enlargement, aneurysms and when to worry."),
 ("heart-failure-ckd.html", "Heart and Kidney", "Heart Failure and CKD", "Diagnosis and treatment across kidney function."),
 ("dry-weight-determination.html", "Dialysis", "Dry Weight Determination", "How the target weight is set and reviewed."),
 ("intradialytic-hypotension.html", "Dialysis", "When Blood Pressure Drops on Dialysis", "Five phenotypes of intradialytic hypotension."),
]

CALCS_END = [
 ("calc-access-flow-cardiac.html", "Access Flow and Cardiac Burden", "Qa/CO and change from baseline."),
 ("calc-hand-ischemia-dbi.html", "Hand Ischemia (DBI)", "Digital-brachial index for steal."),
 ("calc-dry-weight-estimator.html", "Dry Weight Estimator", "Structured dry-weight review."),
 ("calc-av-fistula-maturation.html", "AV Fistula Maturation", "Rule of 6s and maturation checks."),
]
