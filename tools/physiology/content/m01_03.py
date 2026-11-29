# Normal Kidney Physiology course — Modules 1–3 (content).
# Citations: [[R#]] markers are numbered per page by the generator. Sources: tools/physiology/refs.json.
# Voice: POD voice (tools/nursing/VOICE.md) adapted to physiology. American English.

M01 = dict(
n=1, slug='balance', short='Balance',
title='The Kidney Keeps Your Inside World Steady',
h1='The kidney keeps your <em>inside world steady</em>',
question='What must stay stable inside you, and who keeps it stable?',
desc='How the healthy kidney keeps water, salt, potassium, acid and waste in balance, sends hormone signals, and why urine volume alone is not a kidney test.',
keywords='kidney physiology, homeostasis, kidney functions, renal physiology basics, balance concentration excretion, nephron number, erythropoietin, calcitriol',
minutes=7, icon='scale',
p_objectives=['Say in one sentence what "balance" means for the body.',
  'Name the main jobs your kidneys do every day.',
  'Explain why the amount of urine you make is not, by itself, a test of how well your kidneys work.'],
objectives=['Distinguish balance (intake equals output over time), concentration (amount per volume) and excretion (amount leaving per day).',
  'Map each homeostatic variable to its sensor, signal and renal effector.',
  'Explain why urine volume is an output that depends on intake and solute load rather than a measure of glomerular filtration rate (GFR).'],
overview=('Every day you take in water, salt, potassium, protein and acid with your food and drink, and your cells make waste. '
  'For your body to stay healthy, what comes in must, over time, equal what goes out. Your kidneys are the part of that system you can adjust. '
  'They sense what has changed and decide, substance by substance, how much to keep and how much to let go. '
  'They also send hormone signals that help set your blood pressure, make red blood cells and keep your bones strong.'),
picture=('Think of your body as a house with a water tank. Water, salt and food come in through the front door. '
  'The kidneys are a smart drain that opens wider when there is too much and closes when there is too little.',
  'The picture has a limit. A drain lets everything through together. Your kidneys handle each substance separately: '
  'on a salty day they can let more salt out while keeping water, and on a hot day they can keep water while still removing waste. '
  'They are also a factory: they make hormones and even make glucose.'),
p_sections=[
 ('p-start','Start here','Your kidneys are the adjustable part of your balance',
  '<p>Your lungs remove carbon dioxide. Your liver changes many chemicals. Your skin and breath lose water you cannot control. '
  'Your kidneys are different: they are the part of the system that can be turned up or down, minute by minute, for each substance on its own.</p>'
  '<p>This module explains the idea that runs through the whole course: <strong>balance</strong>. When the body is in balance, '
  'what comes in over a day equals what goes out over a day. The kidney does not keep things constant by doing the same thing every day. '
  'It keeps things constant by changing what it does.</p>'),
 ('p-jobs','Eight jobs','What your kidneys do every day',
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Job</th><th>What it keeps steady</th><th>Where you meet it in daily life</th></tr></thead><tbody>'
  '<tr><td>Water</td><td>How concentrated your blood is</td><td>Pale urine after a big drink; dark urine in the morning</td></tr>'
  '<tr><td>Salt (sodium)</td><td>The amount of fluid outside your cells, which affects blood pressure</td><td>Puffy ankles or thirst after a salty meal</td></tr>'
  '<tr><td>Potassium</td><td>Steady heart and muscle signals</td><td>Bananas, saba, coconut water and many vegetables are rich in it</td></tr>'
  '<tr><td>Acid</td><td>The acidity (pH) of your blood</td><td>A meal rich in meat makes acid the kidney must remove</td></tr>'
  '<tr><td>Waste</td><td>Urea, creatinine and other leftovers of metabolism</td><td>These are the values on your blood test</td></tr>'
  '<tr><td>Blood pressure signals</td><td>The pressure that pushes blood to your organs</td><td>Many blood pressure medicines act on these signals</td></tr>'
  '<tr><td>Red blood cells</td><td>Oxygen delivery, through the hormone erythropoietin (EPO)</td><td>Anemia is common when kidneys are weak</td></tr>'
  '<tr><td>Bones and minerals</td><td>Calcium and phosphate, through active vitamin D</td><td>Bone health and muscle strength</td></tr>'
  '</tbody></table></div>'
  '<p>Your kidneys also make glucose, the body\'s fuel, especially after an overnight fast [[R13]]. '
  '<strong>Take-home: the kidney is a regulator and a hormone gland, not just a filter.</strong></p>'),
 ('p-balance','Three words','Balance, concentration and amount are different things',
  '<p>Three words get mixed up often. <strong>Amount</strong> is how much of something you have, like the number of spoons of salt in a pot. '
  '<strong>Concentration</strong> is how strong it is, like how salty the soup tastes. <strong>Balance</strong> is whether more is coming in than going out.</p>'
  '<p>You can change concentration without changing amount: add water to the soup and it tastes less salty, though the salt is all still there. '
  'Your blood works the same way. This is why a blood sodium result tells you about water more than about salt, a point Module 5 explains.</p>'),
 ('p-urine','A common mistake','Making a lot of urine does not prove your kidneys are strong',
  '<p>People often judge their kidneys by how much they urinate. That is understandable, but it misleads. Urine volume depends on how much you drank, '
  'how much salt and protein you ate, the weather and your hormones. A person with weak kidneys can make plenty of urine, and a person with healthy '
  'kidneys can make little on a hot day.</p>'
  '<p>Doctors check kidney health with two tests together: a blood test that estimates filtration and a urine test for albumin, a protein that should '
  'mostly stay in the blood [[R1]]. <strong>Take-home: judge the kidney by filtration and albumin, not by the amount of urine.</strong></p>'),
],
wonder=('Quiet, constant work',
  'You do not decide to make urine concentrated at night, or to remove the acid from last night\'s dinner, or to make a hormone when you climb a mountain. '
  'Your kidneys sense and adjust all of this without your knowing, every minute of your life.'),
predict=dict(q='Liza drinks three large glasses of water in an hour, and nothing else changes. What do you predict about her blood sodium concentration and her urine?',
  options=['Blood sodium rises; urine becomes darker',
           'Blood sodium falls very slightly, and her kidneys answer by making more, paler urine',
           'Nothing changes, because kidneys always make the same amount of urine'],
  answer=1,
  why='The extra water dilutes her blood a little. Sensors in her brain notice and lower a water-keeping hormone. Her kidneys then let more water go, so her urine becomes paler and larger in volume, and her blood returns to its usual concentration. Module 6 shows each step.'),
thennow=[('"Each kidney has about one million nephrons," the same for everyone.',
  'The number of filtering units differs a lot between people and falls with healthy aging. In 1,638 living kidney donors, people aged 18–29 had about 990,000 working glomeruli per kidney on average, and people aged 70–75 about 520,000. Fewer units were found in people who were shorter or had a family history of kidney failure.',
  'Human cross-sectional study', ['R25'])],
takehome=['Balance means what comes in equals what goes out over time.',
  'Your kidneys adjust each substance separately; they are a regulator, not a simple drain.',
  'Judge kidney health by filtration and urine albumin, not by the amount of urine.'],
teachback='In your own words, why can two people make the same amount of urine but have very different kidney function?',
c_summary=[('Concept.','The kidney is the body\'s adjustable effector for water, sodium, potassium, acid–base and waste balance, and an endocrine organ for erythropoietin (EPO) and calcitriol.'),
  ('Distinctions.','Balance (input = output over time), concentration and excretion rate are different variables; serum concentrations describe the extracellular fluid, not total body content.'),
  ('Practice.','Urine volume reflects intake, solute load and concentrating ability, not glomerular filtration rate (GFR); assess kidney health with GFR and urine albumin together.')],
scorecard=[('990k','','Mean non-sclerotic glomeruli per kidney, donors aged 18–29 (Denic 2017)'),
  ('520k','','Mean at ages 70–75 in the same cohort of 1,638 living donors'),
  ('8','jobs','Homeostatic and endocrine roles taught in this module')],
scorecard_src='KDIGO 2024 · Denic 2017',
c_sections=[
 ('md-answer','Module 1 · Learn','The kidney as a homeostatic effector','learn',
  '<p>Homeostasis is mass balance. In a steady state, the amount of a substance that enters the body each day equals the amount that leaves. '
  'For water, sodium, potassium, hydrogen ions and nitrogenous waste, most uncontrolled losses are small, so the kidney sets the final output. '
  'Its job is to change excretion until output again matches intake. That is why kidney behavior varies so much from hour to hour in a healthy person: constancy of the internal environment requires variability of the urine.</p>'
  '<p>Three variables must be kept apart. <strong>Balance</strong> is the difference between input and output over time. <strong>Concentration</strong> is amount per volume of a compartment. '
  '<strong>Excretion</strong> is the amount leaving per unit time, the product of urine concentration and urine flow. A change in body water alters concentration without changing amount, '
  'which is why plasma sodium concentration reports water balance more than sodium balance.</p>'),
 ('md-sensors','Learn','Each variable has its own sensor and signal','learn',
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Variable</th><th>Main sensor</th><th>Signal</th><th>Renal response</th></tr></thead><tbody>'
  '<tr><td>Plasma osmolality</td><td>Hypothalamic osmoreceptors</td><td>Vasopressin</td><td>Collecting-duct water permeability through aquaporin-2 (AQP2) [[R5]]</td></tr>'
  '<tr><td>Effective circulating volume</td><td>Baroreceptors; afferent arteriole; macula densa</td><td>Renin–angiotensin–aldosterone system (RAAS), renal nerves, natriuretic peptides</td><td>Sodium reabsorption and pressure natriuresis</td></tr>'
  '<tr><td>Plasma potassium</td><td>Adrenal zona glomerulosa; distal convoluted tubule (DCT) cell voltage</td><td>Aldosterone; WNK kinase signaling</td><td>Distal potassium secretion and sodium handling [[R17]]</td></tr>'
  '<tr><td>Acid–base status</td><td>Proximal tubule and intercalated cells</td><td>Intracellular pH, endocrine inputs</td><td>Ammoniagenesis and bicarbonate generation [[R13]]</td></tr>'
  '<tr><td>Tissue oxygen</td><td>Perivascular interstitial cells</td><td>Hypoxia-inducible factor (HIF)</td><td>Erythropoietin production [[R8]]</td></tr>'
  '<tr><td>Calcium and phosphate</td><td>Parathyroid calcium-sensing receptor; bone</td><td>Parathyroid hormone (PTH), fibroblast growth factor 23 (FGF23)</td><td>Segmental calcium and phosphate transport; calcitriol synthesis [[R7]][[R20]]</td></tr>'
  '</tbody></table></div>'
  '<p class="kp-rule"><strong>Rule: for every variable, ask what is sensed, where, and which nephron segment carries out the response.</strong></p>'),
 ('md-metab','Learn','The kidney is also a metabolic organ','learn',
  '<p>The proximal tubule is metabolically active. It performs gluconeogenesis, particularly after an overnight fast, and links nitrogen metabolism to acid–base balance through ammoniagenesis [[R13]][[R11]]. '
  'These roles connect the kidney to the liver: urea made by the liver and ammonium made by the kidney are two routes for disposing of nitrogen, and the choice between them affects bicarbonate (Module 8).</p>'),
 ('md-apply','In practice','Urine volume is an output, not a function test','apply',
  '<p>Urine volume equals the osmoles that must be excreted divided by the urine osmolality the kidney achieves (Module 6). It therefore tracks intake, solute load and concentrating capacity. '
  'Oliguria is an important signal in acute illness, but in stable outpatients a normal urine volume does not exclude reduced GFR, and polyuria can coexist with advanced chronic kidney disease (CKD).</p>'
  '<p>The Kidney Disease: Improving Global Outcomes (KDIGO) 2024 guideline asks clinicians to test people at risk for and with CKD using both urine albumin and an assessment of GFR (Practice Point 1.1.1.1, ungraded) [[R1]]. '
  'Neither intake–output charts nor urine color substitute for that pair.</p>'),
],
evidence=dict(title='Nephron number is not a fixed constant',
  html='<p>Denic and colleagues estimated glomerular number in 1,638 living kidney donors by combining cortical volume on computed tomography with glomerular density on an implantation biopsy [[R25]]. '
  'Donors aged 18–29 had a mean of about 990,661 non-sclerotic glomeruli per kidney; donors aged 70–75 had about 520,410, a 48% difference, while cortical volume differed by only 16%. '
  'Fewer non-sclerotic glomeruli were independently associated with older age, shorter height, a family history of kidney failure, higher serum uric acid and lower measured GFR.</p>'
  '<p>The study was cross-sectional, so it compares age groups rather than following people over time, and it included only healthy adults selected for donation. '
  'It supports teaching nephron number as variable and age-dependent; it does not provide a way to estimate an individual\'s nephron count.</p>',
  design='Cross-sectional human study', population='1,638 living kidney donors (USA)', limits='Cross-sectional; selected healthy donors; estimates, not counts'),
quiz=[dict(q='A healthy adult eats a very salty lunch. Over the next day, which statement best describes balance?',
   options=['Sodium excretion stays fixed, so total body sodium rises permanently',
            'Sodium excretion rises over time until output again matches the higher intake',
            'Plasma sodium concentration must rise above the reference interval'],
   answer=1, why='Balance is restored by changing output. The kidney raises sodium excretion until it matches intake, although the time course is slower and more rhythmic than older teaching assumed (Module 5). Plasma sodium concentration need not change, because water is retained along with sodium.'),
  dict(q='Which pair of tests does KDIGO 2024 ask clinicians to use when testing people at risk for chronic kidney disease?',
   options=['Urine volume and urine color','Urine albumin and an assessment of GFR','Serum sodium and serum potassium'],
   answer=1, why='Practice Point 1.1.1.1 (ungraded) pairs urine albumin with an assessment of GFR. Urine volume and color depend on intake and solute load, not on filtration.'),
  dict(q='A person drinks 3 liters of water and their plasma sodium concentration falls from 140 to 138 mmol/L. What happened to total body sodium?',
   options=['It fell by about 1.4%','It is essentially unchanged; body water increased','It rose, because the kidney retained sodium'],
   answer=1, why='The concentration fell because water was added. The amount of sodium did not have to change. This is the core distinction between concentration and amount.')],
c_takehome=['Constancy of the internal environment requires variability of the urine.',
  'Keep balance, concentration and excretion separate in every interpretation.',
  'Each regulated variable has its own sensor, signal and nephron effector.'],
refs=['R1','R5','R7','R8','R11','R13','R17','R20','R25'],
abbr={'AQP2':'Aquaporin-2, the vasopressin-regulated water channel of the collecting duct.','CKD':'Chronic kidney disease.','DCT':'Distal convoluted tubule.',
  'EPO':'Erythropoietin, the kidney hormone that drives red blood cell production.','FGF23':'Fibroblast growth factor 23, a phosphate-regulating hormone from bone.',
  'GFR':'Glomerular filtration rate, the volume of plasma filtered per minute.','HIF':'Hypoxia-inducible factor, a cellular oxygen-sensing transcription factor.',
  'KDIGO':'Kidney Disease: Improving Global Outcomes.','PTH':'Parathyroid hormone.','RAAS':'Renin–angiotensin–aldosterone system.','pH':'A measure of acidity; lower pH means more acidic.'},
terms={'Homeostasis':'Keeping the internal environment stable by adjusting output to match input.','Balance':'Whether intake equals output over a period of time.',
  'Concentration':'The amount of a substance per volume of fluid.','Excretion':'The amount of a substance leaving the body in urine per unit time.',
  'Glomerulus':'The tuft of capillaries at the start of each nephron where filtration happens.','Nephron':'The working unit of the kidney: a glomerulus and its tubule.',
  'Gluconeogenesis':'Making new glucose from non-carbohydrate sources.'},
related=['kidney-physiology','understanding-ckd','normal-kidney-physiology-02-blood-and-filtrate'],
calcs=[('calc-kidney-balance-explorer','Kidney Balance Explorer','See how urine volume follows solute and concentration.')],
)

M02 = dict(
n=2, slug='blood-and-filtrate', short='Two paths',
title='Follow the Blood and the Filtrate',
h1='Follow the blood <em>and the filtrate</em>',
question='Where does each fluid travel inside your kidney?',
desc='Trace the blood path and the filtrate path through the healthy kidney, the filtration barrier, and what the human kidney cell atlas adds to the picture.',
keywords='renal blood flow, nephron anatomy, glomerulus, Bowman space, proximal tubule, loop of Henle, filtration barrier, podocyte, albumin megalin cubilin, kidney cell atlas',
minutes=8, icon='kidney',
p_objectives=['Follow blood from the artery to the vein through the kidney.',
  'Follow the filtrate from the glomerulus to the bladder.',
  'Explain why the filter keeps blood cells and most protein in the blood.'],
objectives=['Trace the renal vascular path (afferent arteriole → glomerular capillaries → efferent arteriole → peritubular capillaries and vasa recta) and the tubular path (Bowman space → collecting duct).',
  'Explain why two capillary beds in series serve filtration and reabsorption.',
  'Describe the glomerular filtration barrier as an integrated unit and the proximal tubule\'s role in retrieving filtered albumin.'],
overview=('Inside each kidney are many tiny working units called nephrons. Two fluids travel through them side by side. '
  'Blood flows through a knot of tiny vessels, the glomerulus, where some of its liquid part is pushed out through a fine filter. '
  'That filtered fluid, the filtrate, then flows through a long tube where most of it is taken back into the blood that is waiting just outside. '
  'Whatever is left at the end becomes urine.'),
picture=('Imagine a coffee filter. Hot water and coffee pass through; the grounds stay behind.',
  'The picture has a limit. A coffee filter is passive, and everything that passes through ends up in the cup. Your kidney\'s filter is alive and selective, '
  'and almost everything that passes through is taken back. Only about one liter or two of the much larger filtered volume becomes urine each day.'),
p_sections=[
 ('p-start','Start here','Two paths that run side by side',
  '<p>Your kidneys receive a large share of the blood your heart pumps. That blood does not simply pour into the urine. It travels through two networks of tiny vessels, one after the other. '
  'The first network, in the glomerulus, is built to <strong>filter</strong>. The second network wraps around the tubules and is built to <strong>take back</strong>.</p>'
  '__FIG_DUALROUTE__'),
 ('p-blood','Path one','The blood path',
  '<ol class="kp-steps"><li><strong>Renal artery</strong> brings blood into the kidney.</li>'
  '<li>A small artery called the <strong>afferent arteriole</strong> carries blood into each glomerulus.</li>'
  '<li>In the <strong>glomerulus</strong>, pressure pushes some of the liquid part of the blood through the filter.</li>'
  '<li>The blood leaves through the <strong>efferent arteriole</strong>, a little thicker, because it has lost water.</li>'
  '<li>It then flows through the <strong>capillaries around the tubules</strong>, where it collects what the tubules send back.</li>'
  '<li>Finally it leaves through the <strong>renal vein</strong>.</li></ol>'),
 ('p-filtrate','Path two','The filtrate path',
  '<ol class="kp-steps"><li><strong>Bowman space</strong> catches the filtered fluid.</li>'
  '<li>The <strong>proximal tubule</strong> takes back most of the water, salt, glucose and other useful things.</li>'
  '<li>The <strong>loop of Henle</strong> dips deep into the kidney and helps make urine concentrated.</li>'
  '<li>The <strong>distal tubule</strong> fine-tunes salt, potassium and acid.</li>'
  '<li>The <strong>collecting duct</strong> decides the final amount of water.</li>'
  '<li>Urine drains to the <strong>bladder</strong>.</li></ol>'
  '<p><strong>Take-home: blood is not poured into urine; fluid crosses a living filter, and most of it comes back.</strong></p>'),
 ('p-filter','The filter','Why blood cells and protein stay in the blood',
  '<p>The filter has three layers that work as a team: the lining of the blood vessel, a thin supporting sheet, and special cells called podocytes whose finger-like feet interlock around the vessel [[R14]]. '
  'Water and small things like salt and glucose pass easily. Blood cells and most large proteins stay in the blood.</p>'
  '<p>Here is something newer. A small amount of albumin, the main blood protein, does get through. The first part of the tubule catches it and returns intact albumin to the blood [[R27]]. '
  'So a low urine albumin is teamwork between the filter and the tubule.</p>'),
],
wonder=('Two capillary beds in a row',
  'Almost everywhere else in your body, blood passes through one set of capillaries and returns to the heart. In the kidney it passes through two in a row: one built to push fluid out, the next built to pull it back in. '
  'Your kidneys are designed to filter generously and then reclaim almost everything.'),
predict=dict(q='Which of these normally passes through a healthy glomerular filter in large amounts?',
  options=['Red blood cells','Water, salt and glucose','Most large proteins in the blood'],
  answer=1, why='Water and small molecules such as sodium and glucose pass freely. Red blood cells are far too large, and most large proteins are held back. Almost all the filtered glucose is then taken back by the proximal tubule (Module 10).'),
thennow=[('The glomerulus is a sieve that holds back albumin by pore size and electric charge alone.',
  'The filter works as one integrated unit, and the proximal tubule retrieves the small amount of albumin that does get through. Intact albumin can be returned to the blood; damaged albumin is broken down.',
  'Reviews', ['R14','R27']),
 ('A kidney has a handful of textbook cell types.',
  'Single-cell and spatial maps of the human kidney describe many cell identities and states, and how they sit together in tissue neighborhoods.',
  'Human observational atlas', ['R9'])],
takehome=['Blood passes two capillary beds: one to filter, one to take back.',
  'The filtrate travels from Bowman space through the tubule to the collecting duct.',
  'Low urine albumin depends on both the filter and the tubule.'],
teachback='Using the coffee-filter picture, explain one way your kidney\'s filter is different.',
c_summary=[('Anatomy.','Two capillary beds in series: glomerular capillaries for filtration, then peritubular capillaries and vasa recta for reabsorption, with afferent and efferent arteriolar tone setting glomerular pressure.'),
  ('Barrier.','The endothelium with its surface layer, the glomerular basement membrane and podocytes act as an integrated barrier; the proximal tubule retrieves filtered albumin through megalin–cubilin, with neonatal Fc receptor (FcRn)–mediated transcytosis of intact albumin.'),
  ('Now.','Human single-cell and spatial atlases describe cell states and niches, observational data that do not by themselves define transport rates.')],
scorecard=[('2','beds','Capillary beds in series: glomerular, then peritubular and vasa recta'),
  ('>400k','','Cells and nuclei profiled in the 2023 human kidney atlas (Lake 2023)'),
  ('3','layers','Endothelium, basement membrane and podocytes acting together')],
scorecard_src='Benzing & Salant 2021 · Molitoris 2022 · Lake 2023',
c_sections=[
 ('md-answer','Module 2 · Learn','Two circulations and one tubule','learn',
  '<p>Renal blood reaches each glomerulus through an afferent arteriole and leaves through an efferent arteriole, so glomerular capillary pressure is set by the balance of tone in two resistance vessels in series. '
  'Constricting the afferent arteriole lowers glomerular pressure; constricting the efferent arteriole raises it while reducing plasma flow. '
  'The efferent arteriole then feeds a second capillary bed: peritubular capillaries in the cortex and vasa recta in the medulla. Because plasma leaving the glomerulus has lost water but kept its protein, '
  'its oncotic pressure is higher, which favors uptake of reabsorbed fluid into these capillaries.</p>'
  '__FIG_DUALROUTE__'
  '<p>The tubular path runs Bowman space → proximal convoluted and straight tubule → thin descending and ascending limbs → thick ascending limb → distal convoluted tubule → connecting tubule → cortical and medullary collecting duct. '
  'Cortex holds glomeruli and convoluted segments; medulla holds the loops, vasa recta and collecting ducts that build and use the concentration gradient (Module 6).</p>'),
 ('md-barrier','Learn','The filtration barrier is an integrated unit','learn',
  '<p>The barrier comprises fenestrated endothelium with its glycocalyx, the glomerular basement membrane, and podocyte foot processes bridged by the slit diaphragm [[R14]]. '
  'Size and charge contribute, but no single pore size or charge explains albumin handling; the layers function together, and injury to any layer can increase albuminuria.</p>'
  '<p>Filtered albumin is retrieved in the proximal tubule by a receptor complex of megalin, cubilin, amnionless and Dab2. Intact albumin can be rescued from degradation and returned to blood by transcytosis through the neonatal Fc receptor (FcRn), '
  'whereas albumin altered by oxidation, glycation or carbamylation is routed to lysosomes [[R27]]. Urine albumin therefore reflects glomerular permeability and tubular handling together.</p>'
  '<p class="kp-rule"><strong>Rule: read albuminuria as the output of two systems, filter and tubule.</strong></p>'),
 ('md-cells','Learn','From organ to segment to cell to neighborhood','learn',
  '<p>The 2023 human kidney atlas applied single-cell and single-nucleus assays to more than 400,000 cells and nuclei and added spatial imaging, across healthy reference kidneys from 45 donors and diseased kidneys from 48 patients [[R9]]. '
  'It describes reference cell types, altered states such as adaptive or injured epithelium, and the local neighborhoods in which they sit.</p>'),
 ('md-apply','In practice','What this changes at the bedside','apply',
  '<ul><li>Efferent and afferent tone explain why some medicines change glomerular filtration rate (GFR) quickly without injuring the kidney (Module 4).</li>'
  '<li>Albuminuria is a marker of glomerular and tubular handling; the Kidney Disease: Improving Global Outcomes (KDIGO) guideline pairs it with GFR in the assessment of chronic kidney disease (CKD) [[R1]].</li>'
  '<li>Atlas cell states are research descriptors. They are not yet clinical tests and do not predict an individual patient\'s transport capacity.</li></ul>'),
],
evidence=dict(title='A human kidney cell atlas',
  html='<p>Lake and colleagues combined single-cell and single-nucleus sequencing with spatial imaging to map cell types and states in human kidneys [[R9]]. '
  'The atlas includes healthy reference tissue (45 donors) and diseased kidneys (48 patients) and describes altered epithelial states and cellular niches.</p>'
  '<p>This is observational molecular mapping. It shows which genes and cell states are present and where; it does not measure transport rates or test treatments.</p>',
  design='Observational molecular atlas', population='45 reference donors and 48 patients', limits='Describes cell identity and state, not function'),
quiz=[dict(q='Constriction of which vessel raises glomerular capillary pressure while reducing renal plasma flow?',
   options=['Afferent arteriole','Efferent arteriole','Renal vein'],
   answer=1, why='The efferent arteriole sits downstream of the glomerulus. Narrowing it raises pressure upstream, in the glomerular capillaries, and lowers flow through the circuit.'),
  dict(q='Why does a normal urine albumin level depend on the proximal tubule as well as the glomerulus?',
   options=['The tubule secretes albumin into the urine','The tubule retrieves filtered albumin through megalin–cubilin','The tubule makes albumin'],
   answer=1, why='A small amount of albumin is filtered and retrieved by the megalin–cubilin complex. Tubular dysfunction can increase urine albumin even when the glomerulus is intact.'),
  dict(q='What can the human kidney cell atlas show directly?',
   options=['Transport rates of each segment','Cell identities, states and neighborhoods','Which treatment works best'],
   answer=1, why='The atlas is observational molecular mapping. It describes which cell types and states exist and where they sit, not how fast they transport or what treatment helps.')],
c_takehome=['Glomerular pressure is set by two arterioles in series.',
  'Peritubular capillaries and vasa recta are a reabsorptive bed fed by the efferent arteriole.',
  'Urine albumin reflects both barrier and tubule.'],
refs=['R1','R9','R14','R27'],
abbr={'CKD':'Chronic kidney disease.','FcRn':'Neonatal Fc receptor, which rescues intact albumin from breakdown.','GFR':'Glomerular filtration rate.','KDIGO':'Kidney Disease: Improving Global Outcomes.'},
terms={'Afferent arteriole':'The small artery that carries blood into a glomerulus.','Efferent arteriole':'The small artery that carries blood out of a glomerulus.',
  'Bowman space':'The cup around the glomerulus that collects the filtrate.','Filtrate':'The fluid that passes through the glomerular filter into the tubule.',
  'Podocyte':'A cell with interlocking foot processes that wraps the glomerular capillaries.','Peritubular capillaries':'Capillaries around the tubules that take back reabsorbed fluid.',
  'Vasa recta':'Hairpin-shaped blood vessels in the medulla.','Megalin':'A receptor on proximal tubule cells that helps take up filtered proteins.',
  'Cubilin':'A receptor that works with megalin to retrieve filtered albumin.','Glycocalyx':'A gel-like surface layer lining blood vessels.'},
related=['kidney-physiology','normal-kidney-physiology-03-four-processes','proteins-proteinuria'],
calcs=[],
)

M03 = dict(
n=3, slug='four-processes', short='Four processes',
title='Four Processes That Make Urine',
h1='Four processes <em>that make urine</em>',
question='What enters the tubule, what leaves it, and what is left?',
desc='Filtration, reabsorption, secretion and excretion: how 180 liters of filtrate become about 1.5 liters of urine in a textbook example, with the mass-balance equation and worked numbers.',
keywords='filtration reabsorption secretion excretion, mass balance kidney, filtered load, tubular reabsorption, glomerulotubular balance, net secretion creatinine, renal physiology',
minutes=8, icon='flow',
p_objectives=['Name the four processes that make urine.',
  'Explain how 180 liters of filtered fluid can become about 1.5 liters of urine in a textbook example.',
  'Explain why something can be filtered and still not appear in the urine.'],
objectives=['State and apply excretion = filtration − reabsorption + secretion.',
  'Calculate filtered volume, filtered load and apparent net fractional recovery with correct units.',
  'Explain why excretion greater than filtered load indicates net secretion under the model assumptions, and list the alternative explanations.'],
overview=('Every substance in your urine got there through the same four steps. It is filtered out of the blood, much of it is taken back (reabsorbed), '
  'some extra may be added by the tubule (secreted), and what remains leaves the body (excreted). '
  'In a textbook adult, the kidneys filter about 180 liters a day and keep all but about one and a half. That is why a tiny change in what the tubule takes back can make a big change in what you lose.'),
picture=('Think of a sorting line at a busy market. Everything from the delivery truck is dumped onto the belt (filtration). Workers pull back the good produce (reabsorption). '
  'A worker also tosses in spoiled items found in the stall (secretion). Whatever reaches the end of the belt goes to the trash (excretion).',
  'The picture has a limit. At the market you can see each item. In the kidney, the same substance can be taken back in one segment and added in another, '
  'so from the urine alone you only ever see the net result.'),
p_sections=[
 ('p-start','Start here','One simple equation',
  '<div class="kp-eq" role="math" aria-label="Excretion equals filtration minus reabsorption plus secretion">Excretion = Filtration − Reabsorption + Secretion</div>'
  '<p>This is the most useful sentence in kidney physiology. It says that what leaves the body is what was filtered, minus what was taken back, plus what was added.</p>'
  '__FIG_FOURPROC__'),
 ('p-numbers','The numbers','From 180 liters to 1.5 liters',
  '<p>Here is a textbook example. These are teaching numbers for a healthy adult, not targets for anyone.</p>'
  '<div class="kp-numgrid">'
  '<div><span class="v">125</span><span class="u">mL each minute</span><span class="l">Fluid filtered (an example value)</span></div>'
  '<div><span class="v">180</span><span class="u">liters a day</span><span class="l">The same rate over 24 hours</span></div>'
  '<div><span class="v">1.5</span><span class="u">liters a day</span><span class="l">Urine in this example</span></div>'
  '<div><span class="v">99.2%</span><span class="u">of the water</span><span class="l">Taken back into the blood</span></div>'
  '</div>'
  '<p>If the tubules took back 98% instead of 99.2%, the urine would rise from 1.5 to 3.6 liters. A change of about one percentage point more than doubles the urine. '
  '<strong>Take-home: because so much is filtered, small changes in what is taken back have large effects.</strong></p>'),
 ('p-filtered','Filtered is not lost','Why something can be filtered and still not appear in urine',
  '<p>Glucose is filtered every minute, yet healthy urine has almost none, because the tubule takes nearly all of it back [[R19]]. '
  'Creatinine, a waste product from muscle, is the opposite: it is filtered and the tubule also adds a little more [[R4]]. '
  'So "filtered" tells you what entered the tubule, not what left the body.</p>'),
],
wonder=('Your blood is cleaned many times a day',
  'At 180 liters a day, the kidneys filter the whole liquid part of your blood, about three liters, roughly 60 times a day in the textbook example. '
  'Almost all of it is returned, cleaned and adjusted, without your feeling a thing.'),
predict=dict(q='A substance is filtered, completely taken back by the tubule, and never added by the tubule. How much of it appears in the urine?',
  options=['About the same as was filtered','None','Twice what was filtered'],
  answer=1, why='Excretion = filtration − reabsorption + secretion. If reabsorption equals filtration and secretion is zero, excretion is zero. This is roughly what happens to glucose in a healthy person.'),
thennow=[('Each segment reabsorbs a fixed percentage of the filtrate.',
  'Transport depends on flow and delivery. When filtration rises, the proximal tubule takes back more, so the fraction stays similar (glomerulotubular balance), and faster flow in the distal nephron raises potassium secretion.',
  'Physiology review', ['R3'])],
takehome=['Excretion = filtration − reabsorption + secretion.',
  'Because the filtered amount is huge, small changes in reabsorption matter a lot.',
  'Being filtered does not mean being lost.'],
teachback='Explain to a family member why making a little less urine does not always mean the kidneys filter less.',
c_summary=[('Model.','Urinary excretion equals filtered load minus reabsorption plus secretion; the urine reveals only the net of tubular transport.'),
  ('Numbers.','With an absolute glomerular filtration rate (GFR) of 125 mL/min and plasma sodium 140 mmol/L, filtered sodium is 25,200 mmol/day; excreting 150 mmol/day implies 99.40% apparent net recovery, a teaching scenario.'),
  ('Interpretation.','Excretion above filtered load implies net secretion under steady-state, matched-sample assumptions; reabsorption is flow-dependent (glomerulotubular balance).')],
scorecard=[('180','L/day','Filtered volume at 125 mL/min, a deliberately chosen example'),
  ('25,200','mmol','Filtered sodium per day at plasma sodium 140 mmol/L (scenario)'),
  ('99.40','%','Apparent net sodium recovery if 150 mmol/day is excreted (scenario)')],
scorecard_src='Teaching model · Edwards 2025',
c_sections=[
 ('md-answer','Module 3 · Learn','Mass balance across the nephron','learn',
  '<p>For any substance that is freely filtered and neither made nor destroyed by the kidney, excretion = filtered load − reabsorption + secretion. Filtered load is GFR multiplied by the plasma concentration that reaches the filtrate. '
  'With GFR in mL/min, filtered volume in L/day is GFR × 1.44; filtered load in mmol/day is GFR × plasma concentration (mmol/L) × 1.44, and in mg/day it is GFR × concentration (mg/dL) × 14.4.</p>'
  '__FIG_FOURPROC__'
  '<div class="kp-worked"><h4>Worked example (teaching scenario)</h4>'
  '<p>Absolute GFR 125 mL/min; plasma sodium 140 mmol/L; urinary sodium 150 mmol/day.</p>'
  '<div class="kp-eq">Filtered volume = 125 × 1.44 = 180 L/day</div>'
  '<div class="kp-eq">Filtered sodium = 125 × 140 × 1.44 = 25,200 mmol/day</div>'
  '<div class="kp-eq">Apparent net recovery = 100 × (25,200 − 150) ÷ 25,200 = 99.40%</div>'
  '<p>If urine is 1.5 L/day, (180 − 1.5) ÷ 180 = 99.17% of filtered water was returned under this net-balance model.</p></div>'
  '<p class="kp-rule"><strong>Rule: use absolute GFR for whole-body loads. An estimated GFR (eGFR) indexed to 1.73 m² must be de-indexed by body surface area first.</strong></p>'),
 ('md-net','Learn','Net recovery is not gross reabsorption','learn',
  '<p>The urine reports only the net of reabsorption and secretion. Potassium, for example, is largely reabsorbed proximally and can then be secreted distally, so a "fractional recovery" for potassium blends opposite fluxes [[R6]]. '
  'When excretion exceeds filtered load, the model requires net secretion, as for creatinine, which is filtered and secreted by the proximal tubule [[R4]]. '
  'Before concluding secretion, exclude mismatched or non-simultaneous samples, an incomplete timed collection, a non-steady state, protein binding (only the unbound fraction is filtered) and intrarenal production.</p>'),
 ('md-gtb','Learn','Glomerulotubular balance: transport follows delivery','learn',
  '<p>Proximal reabsorption rises when GFR rises, so the fraction reabsorbed stays relatively constant. This glomerulotubular balance blunts the effect of changes in filtration on distal delivery [[R3]]. '
  'The 2025 synthesis by Edwards, McDonough and Ellison updates Wright\'s 1982 account with modern transport mechanisms: flow along the thick ascending limb changes luminal ion concentrations, and flow along the distal nephron increases potassium secretion [[R3]]. '
  'Many of the underlying experiments are in animals or isolated tubules; the principles are well established, while quantitative values vary with conditions.</p>'),
 ('md-apply','In practice','Using the four processes when you read results','apply',
  '<ul><li>A fractional excretion is a net quantity. It cannot separate reabsorption from secretion.</li>'
  '<li>Protein-bound drugs and toxins are filtered only in their unbound fraction; their clearance depends heavily on tubular secretion (Module 10).</li>'
  '<li>Small shifts in fractional reabsorption change excretion substantially because filtered loads are large. Explore this in the Kidney Balance Explorer.</li></ul>'),
],
evidence=dict(title='Flow-dependent transport, updated',
  html='<p>Edwards, McDonough and Ellison revisited flow-dependent processes from first principles: how glomerular blood flow shapes filtration, how GFR affects proximal reabsorption (glomerulotubular balance), how flow into the thick ascending limb affects solute transport, and how distal flow affects potassium secretion [[R3]].</p>'
  '<p>The article is a narrative synthesis (indexed in PubMed as an editorial). It integrates animal, isolated-tubule and modeling work; it is not a clinical trial and makes no treatment recommendation.</p>',
  design='Narrative physiology synthesis', population='Mechanistic, mainly animal and modeling studies', limits='No patient outcome data; values vary with conditions'),
quiz=[dict(q='Absolute GFR is 100 mL/min and plasma creatinine is 1 mg/dL. Urinary creatinine is 1,600 mg/day. What does the model show?',
   options=['Net reabsorption of creatinine','Net secretion of creatinine','No net tubular transport'],
   answer=1, why='Filtered creatinine = 100 × 1 × 14.4 = 1,440 mg/day. Excretion of 1,600 mg/day exceeds the filtered load, so net secretion is required under the model assumptions, which fits creatinine\'s known proximal secretion. Sampling error and non-steady state must still be excluded.'),
  dict(q='Why must an eGFR reported in mL/min/1.73 m² be de-indexed before calculating a person\'s filtered load?',
   options=['Because eGFR is always wrong','Because indexed values describe filtration per standard body size, not the person\'s own filtration','Because filtered load is measured in L/min'],
   answer=1, why='Indexing scales filtration to 1.73 m² so people of different sizes can be compared. Whole-body load needs the person\'s own filtration: indexed eGFR × BSA ÷ 1.73.'),
  dict(q='Is a small urine volume proof of reduced GFR?',
   options=['Yes, always','No; water recovery, solute load and intake also set urine volume','Yes, if the urine is dark'],
   answer=1, why='Urine volume reflects how much water the tubules return and how much solute must be excreted. A healthy person conserving water can make little urine with a normal GFR.')],
c_takehome=['Excretion = filtration − reabsorption + secretion, always with matched units.',
  'Net recovery is not gross reabsorption; excretion above load means net secretion if the data are valid.',
  'Reabsorption follows delivery: glomerulotubular balance.'],
refs=['R3','R4','R6','R19'],
abbr={'BSA':'Body surface area.','GFR':'Glomerular filtration rate.','eGFR':'Estimated glomerular filtration rate.'},
terms={'Filtration':'Movement of fluid and small solutes from glomerular blood into Bowman space.','Reabsorption':'Movement from the tubule back into the blood.',
  'Secretion':'Movement from the blood into the tubule.','Excretion':'What leaves the body in urine.','Filtered load':'The amount of a substance entering the tubules per day.',
  'Glomerulotubular balance':'The rise in proximal reabsorption when filtration rises.','Fractional excretion':'The share of the filtered amount that appears in urine.'},
related=['normal-kidney-physiology-02-blood-and-filtrate','normal-kidney-physiology-06-water-and-concentration','calc-fena-feurea'],
calcs=[('calc-kidney-balance-explorer','Kidney Balance Explorer','Filtered load, recovery and net secretion, step by step.'),
       ('calc-fena-feurea','FENa and FEUrea','Fractional excretion from paired urine and plasma samples.')],
)
