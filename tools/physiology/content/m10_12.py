# Normal Kidney Physiology course — Modules 10–12.

M10 = dict(
n=10, slug='nutrients-and-wastes', short='Nutrients & wastes',
title='Nutrient Recovery and Waste Handling',
h1='Nutrient recovery <em>and waste handling</em>',
question='Why do kidneys return sugar but remove urea?',
desc='How the healthy proximal tubule recovers glucose, amino acids and filtered proteins, how wastes and many medicines are secreted, and why tubular secretion is a kidney function that GFR does not measure.',
keywords='SGLT2 SGLT1 GLUT2 glucose reabsorption, transport maximum, amino acid reabsorption, megalin cubilin, urea handling, uric acid kidney, organic anion transporter, tubular secretion clearance, protein-bound uremic solutes, kidney gluconeogenesis',
minutes=7, icon='recycle',
p_objectives=['Explain why healthy urine has almost no sugar even though sugar is filtered.',
  'Explain how the kidney removes wastes that are stuck to blood proteins.',
  'Explain why kidney function is more than filtration.'],
objectives=['Explain glucose reabsorption by SGLT2, SGLT1 and GLUT2 and the concept of transport maximum.',
  'Distinguish filtration-based removal from secretion of protein-bound organic anions and cations.',
  'Explain why tubular secretory clearance is a distinct kidney function that GFR does not capture, and why drug clearance depends on protein binding and secretion.'],
overview=('Your kidneys filter many useful things along with waste: sugar, amino acids, vitamins and small proteins. The first part of the tubule takes almost all of them back. '
  'Some wastes and many medicines travel in the blood stuck to proteins, so they are hardly filtered at all. For these, the tubule works in reverse: its cells pull them out of the blood and push them into the urine. This is called secretion, and it is a kidney job that the usual filtration test does not measure.'),
picture=('Think of a recycling center. Everything is dumped onto the line; workers pull out the valuable items to reuse, and send the rest to the landfill.',
  'The picture has a limit. A recycling center only sorts what arrives. The kidney also reaches back into the blood to grab wastes that never arrived on the line, because they were stuck to proteins and could not pass the filter.'),
p_sections=[
 ('p-start','Start here','Sugar is filtered, then taken back',
  '<p>Every minute, sugar passes into the filtrate. The proximal tubule is built to take all of it back, using transporters that carry sugar together with sodium [[R19]]. That is why healthy urine has almost no sugar.</p>'
  '<p>There is a limit to how fast these transporters work. When blood sugar is very high, more is filtered than they can take back, and the extra spills into the urine. Some diabetes medicines work by partly blocking these transporters on purpose.</p>'),
 ('p-wastes','Secretion','Removing wastes that stick to proteins',
  '<p>Some wastes and many medicines travel in the blood attached to proteins. The filter holds the proteins back, so these wastes barely get filtered. Tubule cells solve this by actively pulling them out of the blood and pushing them into the urine. '
  'Scientists are now finding ways to measure this secretion separately from filtration [[R28]].</p>'
  '<p><strong>Take-home: the kidney cleans the blood by filtering and by secreting; a filtration test sees only the first.</strong></p>'),
 ('p-fuel','A fuel factory','Your kidneys also make sugar',
  '<p>After an overnight fast, the proximal tubule makes new glucose and releases it into the blood, helping keep your blood sugar steady until breakfast [[R19]].</p>'),
],
wonder=('Not one grain wasted',
  'Your kidneys filter all the sugar in your blood plasma many times a day and, in health, return essentially all of it. A machine that sorts that precisely, all day, without a pause, sits inside each of your kidneys.'),
predict=dict(q='Jun has a very high blood sugar after drinking several sweet drinks. What happens to the sugar filtered by his kidneys?',
  options=['All of it is still taken back','The transporters reach their limit, so some spills into the urine','None of it is filtered'],
  answer=1, why='Glucose reabsorption has a maximum rate. When the filtered amount exceeds it, glucose appears in the urine; in a healthy person with normal blood sugar, essentially all filtered glucose is reabsorbed.'),
thennow=[('Glomerular filtration rate is kidney function.',
  'Tubular secretion is a separate kidney function that glomerular filtration rate (GFR) measurements and estimates do not reflect; candidate endogenous markers of secretory clearance have been identified, tracked against an avidly secreted medicine.',
  'Human metabolomics study', ['R28']),
 ('The proximal tubule only sorts what is filtered.',
  'It also makes glucose, retrieves filtered proteins through megalin–cubilin and returns intact albumin to the blood, and secretes protein-bound solutes from the blood.',
  'Reviews', ['R19','R27'])],
takehome=['The proximal tubule returns essentially all filtered glucose, up to a maximum rate.',
  'Protein-bound wastes and medicines leave mainly by secretion.',
  'Kidney function is filtration plus tubular work.'],
teachback='Explain why a medicine stuck to blood proteins depends on the tubule, not just the filter, to leave the body.',
c_summary=[('Recovery.','The proximal tubule reabsorbs essentially all filtered glucose through apical sodium–glucose cotransporters SGLT2 (bulk, early) and SGLT1 (late) and basolateral glucose transporter 2 (GLUT2), up to a transport maximum, and also performs gluconeogenesis.'),
  ('Secretion.','Protein-bound solutes and many drugs are cleared mainly by proximal secretion via organic anion transporters (OAT) and organic cation transporters (OCT); secretory clearance is a distinct function not reflected by glomerular filtration rate (GFR), and endogenous markers are being developed.')],
scorecard=[('2','SGLTs','Apical glucose transporters: SGLT2 then SGLT1, with basolateral GLUT2'),
  ('528','','Metabolites screened for secretory-clearance markers (Granda 2023)'),
  ('50','','Participants in that pharmacokinetics study')],
scorecard_src='Vallon 2020 · Granda 2023 · Molitoris 2022',
c_sections=[
 ('md-answer','Module 10 · Learn','Glucose: reabsorption, threshold and production','learn',
  '<p>Vallon describes a proximal tubule "programmed to reabsorb all filtered glucose": sodium–glucose cotransporter 2 (SGLT2) in the early proximal tubule reabsorbs the bulk, sodium–glucose cotransporter 1 (SGLT1) further along takes up the remainder, and the facilitative transporter GLUT2 carries glucose out basolaterally into peritubular capillaries [[R19]]. '
  'Because cotransport is saturable, excretion begins when filtered glucose exceeds the transport maximum; in diabetes, enhanced reabsorption becomes maladaptive and is coupled to sodium retention through SGLT2. The proximal tubule also forms new glucose, particularly in the post-absorptive phase and to support bicarbonate formation [[R19]].</p>'
  '<p class="kp-rule"><strong>Rule: glucosuria means filtered load exceeded transport capacity, or transport was inhibited.</strong></p>'),
 ('md-proteins','Learn','Amino acids, small proteins and albumin','learn',
  '<p>Amino acids are reabsorbed by sodium-coupled and exchange transporters. Low-molecular-weight proteins and the small amount of filtered albumin are taken up by receptor-mediated endocytosis through the megalin–cubilin–amnionless complex; intact albumin can be transcytosed back to blood through the neonatal Fc receptor (FcRn), whereas modified albumin is degraded [[R27]].</p>'),
 ('md-secretion','Learn','Secretion of organic anions and cations','learn',
  '<p>Basolateral organic anion transporters (OAT1 and OAT3) and organic cation transporter 2 (OCT2) take protein-bound solutes and many drugs from peritubular blood into proximal cells, and apical efflux transporters move them into the lumen. '
  'Granda and colleagues profiled 528 metabolites in 50 participants and identified protein-bound and poorly bound solutes whose kidney clearances tracked the clearance of furosemide, an avidly secreted organic-anion substrate, more closely than GFR did [[R28]]. These are candidate markers, not validated clinical tests.</p>'),
 ('md-apply','In practice','Why drug clearance is more than GFR','apply',
  '<ul><li>Only the unbound fraction of a drug is filtered; highly protein-bound drugs depend on tubular secretion for renal elimination.</li>'
  '<li>Drug interactions at OAT and OCT transporters can change exposure without any change in GFR; some, such as inhibition of creatinine secretion, raise serum creatinine without changing true GFR.</li>'
  '<li>Dose adjustment uses the drug\'s labeled kidney-function measure; check the site\'s <a href="/drugs/">Drug Index</a> rather than this course.</li></ul>'),
],
evidence=dict(title='Measuring the kidney\'s secretory work',
  html='<p>Granda and colleagues used metabolomics on three sequential plasma samples and a 10-hour timed urine collection in 50 participants from a kidney pharmacokinetics study [[R28]]. Among 528 metabolites, several protein-bound and poorly bound solutes had kidney clearances significantly associated with furosemide clearance, and 18 favored an association with furosemide clearance over GFR.</p>'
  '<p>The study is small and discovery-oriented. It supports teaching secretion as a distinct, measurable function; it does not yet provide a clinical test.</p>',
  design='Human metabolomics discovery study', population='50 participants in a pharmacokinetics study', limits='Small; candidate markers; not validated for clinical use'),
quiz=[dict(q='Which transporter reabsorbs the bulk of filtered glucose?',
   options=['GLUT2 on the apical membrane','SGLT2 in the early proximal tubule','SGLT1 in the collecting duct'],
   answer=1, why='SGLT2 in the early proximal tubule carries most filtered glucose; SGLT1 further along takes the rest; GLUT2 is the basolateral exit.'),
  dict(q='A drug is 98% bound to albumin. How is it mainly removed by the kidney?',
   options=['By glomerular filtration','By proximal tubular secretion','By collecting-duct reabsorption'],
   answer=1, why='Only the 2% unbound fraction can be filtered. Organic anion or cation transporters secrete such drugs from peritubular blood.'),
  dict(q='Why can an inhibitor of tubular creatinine secretion raise serum creatinine without changing GFR?',
   options=['Because it damages the glomerulus','Because creatinine excretion normally includes a secreted fraction that falls','Because it increases muscle mass'],
   answer=1, why='Creatinine is filtered and secreted. Blocking secretion lowers its excretion, so serum creatinine rises until a new steady state, while true filtration is unchanged.')],
c_takehome=['Glucose recovery is saturable: SGLT2, then SGLT1, then GLUT2.',
  'Protein-bound solutes and many drugs leave by secretion, not filtration.',
  'GFR is one kidney function; secretion is another.'],
refs=['R19','R27','R28'],
abbr={'FcRn':'Neonatal Fc receptor.','GFR':'Glomerular filtration rate.','GLUT2':'Glucose transporter 2.','OAT1':'Organic anion transporter 1.','OAT3':'Organic anion transporter 3.','OAT':'Organic anion transporter.',
  'OCT2':'Organic cation transporter 2.','OCT':'Organic cation transporter.','SGLT1':'Sodium–glucose cotransporter 1.','SGLT2':'Sodium–glucose cotransporter 2.','SGLTs':'Sodium–glucose cotransporters.'},
terms={'Transport maximum':'The highest rate at which a transporter system can reabsorb a substance.','Glucosuria':'Glucose in the urine.','Secretion':'Movement of a substance from blood into the tubule.',
  'Protein-bound':'Carried in the blood attached to a protein such as albumin.','Gluconeogenesis':'Making new glucose.','Metabolomics':'Measuring many small molecules in blood or urine at once.'},
related=['normal-kidney-physiology-09-minerals-and-hormones','normal-kidney-physiology-11-tests','diabetes-kidneys'],
calcs=[],
)

M11 = dict(
n=11, slug='tests', short='Tests',
title='What Blood and Urine Tests Can Tell You',
h1='What blood and urine tests <em>can tell you</em>',
question='What does a number really say about your kidneys?',
desc='How to read kidney tests without over-reading them: creatinine and cystatin C, eGFR versus measured GFR versus creatinine clearance, indexed versus absolute GFR, urine albumin, and the KDIGO 2024 recommendations with their grades.',
keywords='eGFR explained, creatinine cystatin C, CKD-EPI 2021 race-free equation, measured GFR, creatinine clearance, albumin creatinine ratio, KDIGO 2024 evaluation recommendations, indexed absolute GFR, reference interval',
minutes=8, icon='chart',
p_objectives=['Explain what eGFR and urine albumin each tell you.',
  'Explain why one abnormal result does not mean kidney disease.',
  'Explain why muscle, diet and some medicines can change creatinine.'],
objectives=['Distinguish measured GFR, estimated GFR (eGFR), creatinine clearance and indexed versus absolute GFR.',
  'Identify non-GFR determinants of creatinine and cystatin C and the assumptions behind estimating equations.',
  'State the KDIGO 2024 evaluation recommendations with their grades and distinguish a reference interval, a disease threshold and a teaching example.'],
overview=('Two tests together tell most of the story of kidney health. A blood test estimates how much your kidneys filter, the eGFR. A urine test checks for albumin, a protein that should mostly stay in the blood. '
  'Both have limits. Creatinine, used for eGFR, also depends on your muscle mass and diet. And kidney disease is only diagnosed when results stay abnormal for at least three months, not from one test.'),
picture=('Think of a car\'s fuel gauge. It is useful, but it estimates the fuel from a sensor; it is not the fuel itself.',
  'The picture has a limit. A fuel gauge reads one tank. The eGFR reads a waste product made by your muscles, so a very muscular person and a frail older person with the same filtration can have different creatinine levels.'),
p_sections=[
 ('p-start','Start here','Two tests, two questions',
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Test</th><th>The question it answers</th><th>Things that can mislead it</th></tr></thead><tbody>'
  '<tr><td>eGFR (from blood creatinine, sometimes also cystatin C)</td><td>How much are my kidneys filtering?</td><td>Muscle mass, a recent big meat meal, some medicines, a changing illness</td></tr>'
  '<tr><td>Urine albumin-to-creatinine ratio (ACR)</td><td>Is the filter letting albumin through?</td><td>Fever, heavy exercise, infection, very high blood sugar</td></tr>'
  '</tbody></table></div>'
  '<p>Doctors use both because each catches problems the other can miss [[R1]].</p>'),
 ('p-once','One result','Why one abnormal result is not a diagnosis',
  '<p>Kidney disease is diagnosed only when results stay abnormal for at least three months [[R1]]. A single low eGFR or high albumin can come from a short illness, dehydration or a hard workout. Your doctor will usually repeat the test.</p>'
  '<p><strong>Take-home: trust the trend more than one number.</strong></p>'),
 ('p-fair','Fairer formulas','Better equations, and a second marker',
  '<p>The formulas now used to estimate kidney function no longer include race [[R2]]. When creatinine may be misleading, a second blood marker, cystatin C, can be added to make the estimate more accurate [[R1]].</p>'),
],
wonder=('Two people, one number, different kidneys',
  'Lola Carmen, 78 and slight, and Jun, 26 and a weightlifter, can have the same creatinine. Because Jun\'s muscles make far more creatinine, the same number can mean quite different filtration. Knowing how a test is made lets you read it wisely.'),
predict=dict(q='Jun is a young weightlifter who takes creatine supplements. His creatinine is a little above the reference range, but his urine albumin is normal. What is the most reasonable first thought?',
  options=['He definitely has chronic kidney disease','His muscle mass and supplements may raise creatinine without lower filtration, so the result needs context and perhaps cystatin C','Creatinine never changes with muscle mass'],
  answer=1, why='Creatinine generation rises with muscle mass and creatine intake. A single slightly high value with normal albumin needs context, repetition and possibly a cystatin C–based estimate before any conclusion.'),
thennow=[('Estimated glomerular filtration rate (eGFR) equations include a race coefficient.',
  'Race-free creatinine and cystatin C equations (CKD-EPI 2021) are used, and the Kidney Disease: Improving Global Outcomes (KDIGO) 2024 guideline advises avoiding race in eGFR computation and using creatinine plus cystatin C when creatinine alone is less accurate.',
  'Equation development study; guideline', ['R2','R1']),
 ('Nephron number is fixed, so a "normal" GFR is the same at every age.',
  'Nephron number falls with healthy aging (about 990,000 to 520,000 non-sclerotic glomeruli per kidney between ages 18–29 and 70–75 in living donors), so age matters when interpreting a value.',
  'Human cross-sectional study', ['R25'])],
takehome=['eGFR asks about filtration; urine albumin asks about the filter.',
  'Kidney disease needs abnormal results for at least three months.',
  'Creatinine depends on muscle, diet and some medicines; cystatin C can help.'],
teachback='Explain why your doctor repeated your kidney test instead of telling you that you have kidney disease.',
c_summary=[('Measures.','Measured glomerular filtration rate (GFR) uses an exogenous marker; estimated GFR (eGFR) infers it from creatinine and/or cystatin C; creatinine clearance overestimates GFR because of tubular secretion; indexed values must be de-indexed for whole-body loads.'),
  ('Guidance.','The Kidney Disease: Improving Global Outcomes (KDIGO) 2024 guideline recommends creatinine-based eGFR in adults at risk, with creatinine–cystatin C when available (1B) or when creatinine-based eGFR is less accurate (1C), validated equations over markers alone (1D), and chronicity of at least 3 months (practice point).')],
scorecard=[('1B','','KDIGO 2024 Rec 1.1.2.1: eGFRcr; eGFRcr-cys if cystatin C available'),
  ('1C','','Rec 1.2.2.1: eGFRcr-cys when eGFRcr is less accurate'),
  ('1D','','Rec 1.2.4.1: validated equation over serum markers alone'),
  ('≥3','months','Chronicity required before diagnosing CKD (practice point)')],
scorecard_src='KDIGO 2024 · CKD-EPI 2021',
c_sections=[
 ('md-answer','Module 11 · Learn','Four quantities that are often confused','learn',
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Quantity</th><th>How obtained</th><th>Main limitation</th></tr></thead><tbody>'
  '<tr><td>Measured GFR</td><td>Plasma or urinary clearance of an exogenous filtration marker</td><td>Cost, availability</td></tr>'
  '<tr><td>eGFR (creatinine, cystatin C or both)</td><td>Estimating equation from a filtration marker plus age and sex</td><td>Non-GFR determinants; requires steady state</td></tr>'
  '<tr><td>Creatinine clearance</td><td>Timed urine creatinine × volume ÷ plasma creatinine</td><td>Overestimates GFR (tubular secretion); collection errors</td></tr>'
  '<tr><td>Indexed versus absolute GFR</td><td>Indexed = per 1.73 m²; absolute = person\'s own mL/min</td><td>Do not multiply indexed GFR by concentration for whole-body load</td></tr>'
  '</tbody></table></div>'
  '<p>Creatinine generation depends on muscle mass, dietary meat and creatine supplements; some drugs inhibit its tubular secretion and raise serum creatinine without changing GFR (Module 10). Cystatin C is less dependent on muscle but is affected by other factors, such as inflammation, thyroid status and corticosteroids. Neither is valid when kidney function is changing rapidly.</p>'),
 ('md-kdigo','Learn','What KDIGO 2024 recommends, with its grades','learn',
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Item</th><th>Content (paraphrased)</th><th>Grade</th></tr></thead><tbody>'
  '<tr><td>Practice Point 1.1.1.1</td><td>Test people at risk for and with CKD using both urine albumin and an assessment of GFR</td><td>Ungraded</td></tr>'
  '<tr><td>Recommendation 1.1.2.1</td><td>In adults at risk for CKD, use creatinine-based eGFR; if cystatin C is available, estimate the GFR category from both</td><td>1B</td></tr>'
  '<tr><td>Practice Points 1.1.3.1–1.1.3.2</td><td>Chronicity requires at least 3 months; do not assume chronicity from a single abnormal eGFR or ACR</td><td>Ungraded</td></tr>'
  '<tr><td>Practice Point 1.2.2.1</td><td>Use serum creatinine and an estimating equation for initial assessment</td><td>Ungraded</td></tr>'
  '<tr><td>Recommendation 1.2.2.1</td><td>Use creatinine–cystatin C eGFR (eGFRcr-cys) when creatinine-based eGFR (eGFRcr) is less accurate and GFR affects clinical decisions</td><td>1C</td></tr>'
  '<tr><td>Practice Point 1.2.2.2</td><td>Measure GFR with an exogenous marker when a more accurate assessment will change treatment</td><td>Ungraded</td></tr>'
  '<tr><td>Recommendation 1.2.4.1</td><td>Use a validated estimating equation rather than serum filtration markers alone</td><td>1D</td></tr>'
  '<tr><td>Practice Point 1.2.4.2</td><td>Avoid race in the computation of eGFR</td><td>Ungraded</td></tr>'
  '</tbody></table></div>'
  '<p>Source: KDIGO 2024 CKD guideline [[R1]]. A graded recommendation and an ungraded practice point are different kinds of guidance; the table keeps KDIGO\'s own wording of strength.</p>'),
 ('md-equations','Learn','The race-free equations','learn',
  '<p>Inker and colleagues developed new creatinine- and cystatin C–based equations without race, using development data from 10 studies (8,254 participants, 31.5% Black) for creatinine-based estimates, because race is a social and not a biologic construct [[R2]]. '
  'The Chronic Kidney Disease Epidemiology Collaboration (CKD-EPI) 2021 equations are implemented in the site\'s calculators. Derivation in North American and European cohorts does not by itself establish accuracy in Filipino adults.</p>'),
 ('md-apply','In practice','Three different kinds of number','apply',
  '<ul><li><strong>Reference interval:</strong> the range seen in a reference population for a laboratory method. It is not a target and not a diagnosis.</li>'
  '<li><strong>Disease threshold:</strong> a guideline cut-point, such as eGFR below 60 mL/min/1.73 m² or albumin-to-creatinine ratio (ACR) of 30 mg/g or more, that counts only with chronicity and context.</li>'
  '<li><strong>Teaching example:</strong> a value chosen to make a calculation clear, such as 125 mL/min in this course.</li></ul>'
  '<p>Context cards: aging lowers nephron number and GFR [[R25]]; adult equations are not for children; pregnancy raises GFR; exercise, heat and acute illness change creatinine and albumin transiently. Population-specific numbers need their own evidence review.</p>'),
],
evidence=dict(title='Race-free eGFR equations',
  html='<p>Inker and colleagues argued that race in eGFR equations is a social and not a biologic construct, and developed new equations without race from 10 studies for creatinine-based estimation (8,254 participants, 31.5% Black) [[R2]]. '
  'KDIGO 2024 now advises avoiding race in eGFR computation (Practice Point 1.2.4.2) and recommends combining creatinine and cystatin C when creatinine alone is less accurate (Recommendation 1.2.2.1, 1C) [[R1]].</p>'
  '<p>The equations were developed and validated in North American and European cohorts; their performance in Filipino adults has not been established by these studies.</p>',
  design='Equation development and validation study; clinical practice guideline', population='Multi-cohort, mainly North American and European adults', limits='Uncertain transportability to Filipino adults'),
quiz=[dict(q='Why does creatinine clearance usually overestimate true GFR?',
   options=['Because creatinine is reabsorbed','Because creatinine is also secreted by the proximal tubule','Because creatinine is not filtered'],
   answer=1, why='The urine contains filtered plus secreted creatinine, so clearance exceeds GFR.'),
  dict(q='What grade does KDIGO 2024 give to using eGFRcr-cys when eGFRcr is less accurate?',
   options=['Practice point, ungraded','1C','2D'],
   answer=1, why='Recommendation 1.2.2.1 is graded 1C. Keep the source\'s own grade rather than translating it.'),
  dict(q='A single eGFR of 55 mL/min/1.73 m² is found during a febrile illness. What does KDIGO advise?',
   options=['Diagnose CKD immediately','Do not assume chronicity from a single value; confirm persistence over at least 3 months','Ignore it completely'],
   answer=1, why='Practice points 1.1.3.1 and 1.1.3.2 require at least 3 months of abnormality and warn against assuming chronicity from one value.')],
c_takehome=['Measured GFR, eGFR, creatinine clearance and indexed values answer different questions.',
  'Quote KDIGO grades as KDIGO gives them; practice points are ungraded.',
  'A reference interval, a disease threshold and a teaching example are different numbers.'],
refs=['R1','R2','R25'],
abbr={'ACR':'Albumin-to-creatinine ratio.','CKD':'Chronic kidney disease.','CKD-EPI':'Chronic Kidney Disease Epidemiology Collaboration.','eGFR':'Estimated glomerular filtration rate.',
  'eGFRcr':'eGFR from creatinine.','eGFRcr-cys':'eGFR from creatinine and cystatin C.','GFR':'Glomerular filtration rate.','KDIGO':'Kidney Disease: Improving Global Outcomes.'},
terms={'Cystatin C':'A protein made by all cells, used as a second filtration marker.','Measured GFR':'Filtration measured directly with an injected marker.',
  'Reference interval':'The range of results seen in a reference population.','Chronicity':'Persistence of an abnormality for at least three months.','Indexed GFR':'GFR scaled to a standard body surface area of 1.73 m².'},
related=['normal-kidney-physiology-04-filtration-and-feedback','calc-egfr-ckd-epi','calc-egfr-cystatin'],
calcs=[('calc-egfr-ckd-epi','eGFR (CKD-EPI 2021)','Race-free creatinine-based estimate.'),('calc-egfr-cystatin','eGFR with cystatin C','Creatinine plus cystatin C estimate.'),
       ('calc-kidney-balance-explorer','Kidney Balance Explorer','De-index eGFR with body surface area.')],
)

M12 = dict(
n=12, slug='integrate', short='Integrate',
title='Integrate, Predict and Teach Back',
h1='Integrate, predict <em>and teach back</em>',
question='Can you predict the response before you see the result?',
desc='Six everyday cases that bring the whole course together: water, salt, potassium, fasting, creatinine and acid. Predict first, then see the mechanism and what the numbers cannot tell you.',
keywords='kidney physiology cases, renal physiology review, predict physiology, teach back, water load, salt meal, potassium meal, fasting kidney, creatinine muscle mass, urine pH acid excretion',
minutes=10, icon='spark',
p_objectives=['Predict what your kidneys do after water, salt, potassium and fasting.',
  'Explain one thing a lab number cannot tell you.',
  'Teach one idea from this course to someone else.'],
objectives=['Predict directional renal responses to water, salt, potassium, fasting and acid loads before seeing them.',
  'Identify what cannot be inferred from a single measurement in each case.',
  'Integrate flow-dependent transport, multi-organ coordination and evidence appraisal across the course.'],
overview=('This module puts everything together in six short stories. For each, first make a prediction. Then read what the kidney does, step by step, and what you cannot tell from one number. '
  'If you can explain these stories to someone at home, you understand how a healthy kidney keeps you in balance.'),
picture=('Think of learning to drive: knowing the parts of the car is not the same as predicting how it will handle on a wet road.',
  'The picture has a limit. A car does not change its own parts. Your kidney adjusts many parts at once, and other organs, like the liver, muscles, heart and brain, adjust with it.'),
p_sections=[
 ('p-start','Case 1','Water after merienda: Liza, 24',
  '<p>Liza drinks a large bottle of water with her afternoon snack. <strong>Predict:</strong> what happens to her urine?</p>'
  '<p><strong>What happens:</strong> her blood becomes very slightly more dilute, vasopressin falls, the water channels in her collecting ducts close, and her kidneys make more, paler urine within an hour or two (Module 6). '
  '<strong>What you cannot tell:</strong> exactly how much urine she will make. That also depends on how much salt and urea her urine must carry.</p>'),
 ('p-salt','Case 2','A salty lunch: Mang Rodel, 58',
  '<p>Mang Rodel eats a very salty lunch. <strong>Predict:</strong> does his blood sodium level jump?</p>'
  '<p><strong>What happens:</strong> he gets thirsty and drinks, water is kept with the salt, so his blood sodium level changes little. The fluid outside his cells grows a little, and his kidneys let more sodium go over the next day or longer, in rhythms rather than one smooth step (Module 5). '
  '<strong>What you cannot tell:</strong> how much salt he ate from his blood sodium level.</p>'),
 ('p-k','Case 3','Saba and greens: Ate Joy, 41',
  '<p>Ate Joy eats a large potassium-rich meal. <strong>Predict:</strong> where does the potassium go first?</p>'
  '<p><strong>What happens:</strong> insulin moves most of it into her cells within minutes; her kidneys excrete the extra over hours, faster when more fluid and salt reach the end of the nephron (Module 7). '
  '<strong>What you cannot tell:</strong> how much potassium is in her whole body from one blood test.</p>'),
 ('p-fast','Case 4','Fasting before blood tests: Paolo, 30',
  '<p>Paolo fasts overnight. <strong>Predict:</strong> what do his kidneys do?</p>'
  '<p><strong>What happens:</strong> vasopressin rises and his morning urine is concentrated; his proximal tubules also make some new glucose to help keep his blood sugar steady (Modules 6 and 10). '
  '<strong>What you cannot tell:</strong> exactly how much of his morning glucose came from his kidneys rather than his liver.</p>'),
 ('p-cr','Case 5','Same creatinine, different people: Lola Carmen, 78, and Jun, 26',
  '<p>They have the same creatinine result. <strong>Predict:</strong> do they have the same kidney function?</p>'
  '<p><strong>What happens:</strong> Jun\'s muscles make much more creatinine, so the same number can mean more filtration for him and less for Lola Carmen. The eGFR equation partly adjusts for age and sex, and cystatin C can help (Module 11). '
  '<strong>What you cannot tell:</strong> filtration from creatinine alone, without knowing who the person is.</p>'),
 ('p-acid','Case 6','Acidic urine, different acid removal',
  '<p>Two adults have equally acidic urine after a protein-rich meal. <strong>Predict:</strong> are their kidneys removing the same amount of acid?</p>'
  '<p><strong>What happens:</strong> most acid leaves bound to ammonium, not as free acid; the person making more ammonium removes more acid even with the same urine pH (Module 8). '
  '<strong>What you cannot tell:</strong> total acid removal from a pH strip.</p>'),
],
wonder=('You can now think like a kidney',
  'At the start of this course, a kidney may have seemed like a filter. Now you can follow a glass of water, a salty meal or a bunch of saba through sensors, hormones and transporters, and predict what the urine and blood will do. That is physiology.'),
predict=dict(q='After a salty meal, which change would you expect over the next day in a healthy person?',
  options=['Blood sodium rises steadily above normal','Sodium excretion rises gradually while blood sodium changes little','Urine sodium falls to zero'],
  answer=1, why='Water is kept with the salt, so concentration changes little, and the kidney raises sodium excretion over time to match the higher intake.'),
thennow=[('Kidney physiology is a list of separate segment facts.',
  'It is an integrated, flow-dependent system: filtration, reabsorption and secretion are coupled by delivery and flow, and the kidney shares sodium, water, nitrogen and glucose regulation with the liver, muscle and heart.',
  'Reviews and mechanism studies', ['R3','R11','R24'])],
takehome=['Predict first, then check: that is how physiology becomes understanding.',
  'For every number, ask what it cannot tell you.',
  'The kidney works with other organs, not alone.'],
teachback='Pick one of the six cases and explain it to someone at home in under a minute.',
c_summary=[('Integration.','Six cases (water load, salt load, potassium load, overnight fast, creatinine and muscle mass, urine pH and ammonium) require predicting directional renal responses from flow-dependent transport and multi-organ coordination before seeing results.'),
  ('Appraisal.','Each case names what a single measurement cannot show, reinforcing the distinction between mechanism, association and demonstrated effect.')],
scorecard=[('6','cases','Integrative cases spanning Modules 3–11'),
  ('12','','Modules summarized in the printable course summary')],
scorecard_src='Course synthesis · Edwards 2025 · Vallon 2026',
c_sections=[
 ('md-answer','Module 12 · Learn','Case analyses for students and clinicians','learn',
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Case</th><th>Sensor → signal</th><th>Nephron response</th><th>Expected observation</th><th>What one value cannot show</th></tr></thead><tbody>'
  '<tr><td>Water load</td><td>Osmoreceptors → vasopressin ↓</td><td>Aquaporin-2 (AQP2) withdrawn from collecting duct</td><td>Urine osmolality (Uosm) falls; positive free-water clearance</td><td>Urine volume without osmole excretion</td></tr>'
  '<tr><td>Salt load</td><td>Volume sensors → renin–angiotensin–aldosterone system (RAAS) ↓, natriuretic peptides ↑</td><td>Less proximal, distal and epithelial sodium channel (ENaC) reabsorption; pressure natriuresis</td><td>Sodium excretion rises over days, rhythmically [[R23]]</td><td>Sodium intake from plasma sodium</td></tr>'
  '<tr><td>Potassium load</td><td>Insulin, β2; plasma K → aldosterone and distal convoluted tubule (DCT) switch</td><td>Cell uptake; sodium chloride cotransporter (NCC) down, distal delivery and secretion up [[R17]]</td><td>Small rise in plasma K, kaliuresis over hours</td><td>Total body potassium</td></tr>'
  '<tr><td>Overnight fast</td><td>Osmolality, hormones</td><td>Water conservation; proximal gluconeogenesis [[R19]]</td><td>Concentrated morning urine</td><td>Kidney share of glucose output</td></tr>'
  '<tr><td>Same creatinine</td><td>Muscle mass sets generation</td><td>Filtration plus secretion of creatinine</td><td>Different glomerular filtration rate (GFR) at the same creatinine</td><td>GFR without context or cystatin C</td></tr>'
  '<tr><td>Acid load</td><td>Proximal cells sense acid; liver shifts nitrogen to glutamine [[R11]]</td><td>Ammoniagenesis and new bicarbonate [[R26]]</td><td>Urine ammonium rises</td><td>Net acid excretion from urine pH</td></tr>'
  '</tbody></table></div>'
  '<p class="kp-rule"><strong>Rule: name the sensor, the signal, the segment and the observation, then the limit of the observation.</strong></p>'),
 ('md-summary','Learn','The course on one page','learn',
  '<ol class="kp-steps"><li><strong>Balance:</strong> output matches intake over time; concentration and amount differ (Module 1).</li>'
  '<li><strong>Two paths:</strong> two capillary beds in series; barrier plus tubule set albuminuria (Module 2).</li>'
  '<li><strong>Four processes:</strong> excretion = filtration − reabsorption + secretion (Module 3).</li>'
  '<li><strong>Filtration:</strong> Starling forces; autoregulation; neuron-like macula densa (Module 4).</li>'
  '<li><strong>Sodium:</strong> four doorways; rhythmic balance and storage (Module 5).</li>'
  '<li><strong>Water:</strong> vasopressin and AQP2; volume = solute ÷ concentration (Module 6).</li>'
  '<li><strong>Potassium:</strong> cells first, kidney later; the distal switch (Module 7).</li>'
  '<li><strong>Acid:</strong> reclaim and regenerate; ammonium; liver–kidney partnership (Module 8).</li>'
  '<li><strong>Minerals and hormones:</strong> parathyroid hormone (PTH), fibroblast growth factor 23 (FGF23)–Klotho, calcitriol, erythropoietin (EPO) (Module 9).</li>'
  '<li><strong>Nutrients and wastes:</strong> saturable recovery; secretion as its own function (Module 10).</li>'
  '<li><strong>Tests:</strong> eGFR, albumin-to-creatinine ratio (ACR), chronicity and Kidney Disease: Improving Global Outcomes (KDIGO) grades (Module 11).</li></ol>'),
 ('md-apply','In practice','Turning mechanisms into observations, not prescriptions','apply',
  '<p>These cases predict directions, not amounts, and they describe healthy physiology. They do not generate fluid, potassium, bicarbonate or drug instructions. '
  'When evidence is discussed, keep its level visible: an observational association (higher fluid intake and slower eGFR decline) is not the same as an effect shown by a randomized trial (no eGFR change with coached water intake) [[R12]][[R16]].</p>'),
],
evidence=dict(title='Why prediction matters',
  html='<p>The modern picture of the kidney is integrative: transport is coupled by flow and delivery [[R3]], salt excretion is coupled to water conservation through urea made by liver and muscle [[R24]], and nitrogen, bicarbonate and glucose handling are shared with the liver [[R11]]. '
  'Prediction exercises make learners use this coupling rather than memorize isolated facts.</p>'
  '<p>The cases are teaching models built from the evidence in Modules 1–11; they are not validated clinical prediction tools.</p>',
  design='Teaching synthesis of reviews and studies', population='Not applicable', limits='Directional predictions; not quantitative or clinical'),
quiz=[dict(q='A person drinks a liter of water and their urine osmolality falls well below plasma osmolality. What is the sign of free-water clearance?',
   options=['Negative','Positive','Zero'],
   answer=1, why='When urine is more dilute than plasma, CH₂O = V − Cosm is positive: water is being excreted free of solute.'),
  dict(q='Which single measurement can tell you total body potassium?',
   options=['Plasma potassium','None of these single measurements','Urine potassium on one sample'],
   answer=1, why='Most potassium is intracellular and shifts quickly; neither plasma nor a single urine sample measures the total.'),
  dict(q='Two adults share the same urine pH. What else do you need to compare their acid excretion?',
   options=['Nothing; pH is enough','Ammonium, titratable acid and bicarbonate excretion rates','Serum creatinine'],
   answer=1, why='Net acid excretion = ammonium + titratable acid − bicarbonate, measured as rates. pH alone cannot quantify it.')],
c_takehome=['Sensor, signal, segment, observation, limit.',
  'Predict direction, not dose; physiology is not a prescription.',
  'Keep the level of evidence visible in every claim.'],
refs=['R3','R11','R12','R16','R17','R19','R23','R24','R26'],
abbr={'AQP2':'Aquaporin-2.','DCT':'Distal convoluted tubule.','ENaC':'Epithelial sodium channel.','EPO':'Erythropoietin.','FGF23':'Fibroblast growth factor 23.','GFR':'Glomerular filtration rate.',
  'eGFR':'Estimated glomerular filtration rate.','ACR':'Albumin-to-creatinine ratio.','KDIGO':'Kidney Disease: Improving Global Outcomes.','NCC':'Sodium chloride cotransporter.','PTH':'Parathyroid hormone.',
  'RAAS':'Renin–angiotensin–aldosterone system.','Uosm':'Urine osmolality.','K':'Potassium (chemical symbol).'},
terms={'Teach-back':'Explaining an idea in your own words to check that you understand it.','Free-water clearance':'Water excreted beyond what is needed to carry the urine\'s solutes.',
  'Merienda':'A Filipino afternoon snack.','Saba':'A cooking banana common in the Philippines.'},
related=['normal-kidney-physiology','kidney-physiology','calc-kidney-balance-explorer'],
calcs=[('calc-kidney-balance-explorer','Kidney Balance Explorer','Test your predictions with the numbers.')],
)
