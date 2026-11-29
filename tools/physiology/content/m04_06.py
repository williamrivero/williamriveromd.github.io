# Normal Kidney Physiology course — Modules 4–6.

M04 = dict(
n=4, slug='filtration-and-feedback', short='Filtration',
title='Filtration, Blood Flow and Feedback',
h1='Filtration, blood flow <em>and feedback</em>',
question='How does the kidney hold filtration steady when blood pressure changes?',
desc='How glomerular filtration works (Starling forces), how the kidney keeps it steady (myogenic response, tubuloglomerular feedback), and what newer research shows about the macula densa.',
keywords='glomerular filtration rate physiology, Starling forces glomerulus, autoregulation kidney, myogenic response, tubuloglomerular feedback, macula densa, glomerulotubular balance, afferent efferent arteriole',
minutes=8, icon='gauge',
p_objectives=['Explain what pushes fluid through the kidney\'s filter.',
  'Describe how the kidney keeps filtering steadily when your blood pressure rises or falls.',
  'Explain why a blood test of creatinine is an estimate, not a direct measurement, of filtration.'],
objectives=['Write glomerular filtration rate (GFR) as the filtration coefficient times net filtration pressure and predict the effect of each term.',
  'Distinguish autoregulation (myogenic response, tubuloglomerular feedback) from glomerulotubular balance and from whole-body responses.',
  'Explain how afferent and efferent arteriolar tone change glomerular pressure, and why creatinine, estimated GFR and measured GFR are different observations.'],
overview=('Filtration happens because blood pressure inside the glomerulus pushes fluid through the filter, while the pull of blood proteins holds some back. '
  'Your blood pressure changes all day, yet your kidneys keep filtering at a fairly steady rate. They do this with two built-in controls: '
  'the small arteries leading into each glomerulus tighten when pressure rises, and a cluster of sensing cells checks how much salt reaches the end of the loop and adjusts that same glomerulus.'),
picture=('Think of a garden hose with a spray nozzle. Water pressure pushes water out; the nozzle controls how much comes through.',
  'The picture has a limit. A nozzle is set by hand. Each glomerulus has two nozzles, one before it and one after it, and they adjust themselves within seconds using information sent back from the tubule downstream.'),
p_sections=[
 ('p-start','Start here','What pushes fluid through the filter',
  '<p>Blood arrives in the glomerulus under pressure. That pressure pushes water and small particles through the filter into the tubule. Two things push back: the pressure of fluid already in the tubule, and the pull of the proteins left in the blood, which tend to hold water in.</p>'
  '<p>The amount filtered each minute is called the <strong>glomerular filtration rate (GFR)</strong>. It depends on that balance of pushing and pulling, and on how large and leaky the filter is.</p>'),
 ('p-steady','Staying steady','How filtration stays steady through the day',
  '<p>When you climb stairs, sleep or feel stressed, your blood pressure changes. If filtration rose and fell with every change, you would lose too much fluid one hour and too little the next. Your kidneys prevent this in two ways.</p>'
  '<ol class="kp-steps"><li><strong>The vessel reflex.</strong> When pressure rises, the small artery leading into the glomerulus tightens on its own, so the pressure inside the glomerulus stays similar.</li>'
  '<li><strong>The salt check.</strong> A small group of cells at the end of the loop, the <strong>macula densa</strong>, senses how much salt is arriving. If too much arrives, it signals its own glomerulus to filter less.</li></ol>'
  '<p>This self-adjustment is called <strong>autoregulation</strong>. It works within a range of blood pressures; very low pressure, as in shock, overwhelms it. <strong>Take-home: each nephron watches its own output and adjusts its own filter.</strong></p>'),
 ('p-test','Measuring it','Why your blood test gives an estimate',
  '<p>Measuring filtration directly needs a special test. In everyday care, doctors measure <strong>creatinine</strong>, a waste product from muscle, and use a formula to estimate filtration. That estimate is called the <strong>eGFR</strong> (estimated glomerular filtration rate). Because muscle mass, diet and some medicines change creatinine, the estimate can be off for some people (Module 11).</p>'),
],
wonder=('Cells that taste the urine and talk back',
  'The macula densa sits exactly where the end of each loop touches its own glomerulus. It samples the salt passing by and adjusts that one glomerulus. In mice, these cells also behave like sensory nerve cells and send signals that help repair the kidney [[R18]].'),
predict=dict(q='Mang Rodel climbs three flights of stairs and his blood pressure rises for a few minutes. What happens to the filtration rate in his healthy kidneys?',
  options=['It rises in step with his blood pressure','It stays fairly steady, because the vessels and the salt check adjust','It stops until his pressure falls'],
  answer=1, why='Within the usual range of blood pressure, autoregulation keeps glomerular pressure, and therefore filtration, fairly steady. The afferent arteriole tightens and the macula densa feedback fine-tunes it.'),
thennow=[('The macula densa is a simple salt sensor that adjusts filtration.',
  'Macula densa cells also have neuron-like features. In mice they sense the local and body-wide environment and release signals that guide blood-vessel growth and tissue repair; a released factor is being studied as a urine marker in people.',
  'Mouse studies with human translation', ['R18']),
 ('Filtration and reabsorption are separate, fixed processes.',
  'They are coupled by flow: tubuloglomerular feedback adjusts filtration to distal salt delivery, while glomerulotubular balance adjusts proximal reabsorption to filtration.',
  'Physiology review', ['R3'])],
takehome=['Pressure pushes fluid through the filter; blood proteins pull some back.',
  'Each nephron adjusts its own filtration using the vessel reflex and the macula densa salt check.',
  'Creatinine-based eGFR is an estimate of filtration, not a direct measurement.'],
teachback='Explain to a friend why your kidneys do not filter more just because you climbed the stairs.',
c_summary=[('Forces.','Glomerular filtration rate (GFR) equals the filtration coefficient times net filtration pressure: glomerular capillary hydrostatic pressure minus Bowman space pressure and plasma oncotic pressure.'),
  ('Control.','Autoregulation (myogenic response and tubuloglomerular feedback via the macula densa) holds GFR steady across a range of pressures; glomerulotubular balance scales proximal reabsorption to filtration.'),
  ('Now.','Mouse studies show neuron-like macula densa cells that also signal tissue remodeling; creatinine, estimated GFR and measured GFR remain different observations.')],
scorecard=[('2','','Resistance vessels in series: afferent and efferent arterioles'),
  ('2','loops','Autoregulatory mechanisms: myogenic response and tubuloglomerular feedback'),
  ('JCI 2024','','Neuron-like macula densa cells in mice (Gyarmati 2024)')],
scorecard_src='Edwards 2025 · Gyarmati 2024',
c_sections=[
 ('md-answer','Module 4 · Learn','The Starling equation at the glomerulus','learn',
  '<div class="kp-eq" role="math" aria-label="GFR equals Kf times the quantity glomerular capillary pressure minus Bowman space pressure minus glomerular oncotic pressure">GFR = Kf × [(P<sub>GC</sub> − P<sub>BS</sub>) − (π<sub>GC</sub> − π<sub>BS</sub>)]</div>'
  '<p>K<sub>f</sub> is the filtration coefficient, the product of hydraulic permeability and filtering surface area. P<sub>GC</sub> is glomerular capillary hydrostatic pressure; P<sub>BS</sub> is Bowman space pressure; π<sub>GC</sub> is plasma oncotic pressure in the glomerular capillary; oncotic pressure in Bowman space (π<sub>BS</sub>) is close to zero because the filtrate is nearly protein-free. '
  'As plasma moves along the capillary and loses water, π<sub>GC</sub> rises, so net filtration pressure falls along its length.</p>'
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Change</th><th>Effect on P<sub>GC</sub></th><th>Effect on GFR</th><th>Effect on renal plasma flow</th></tr></thead><tbody>'
  '<tr><td>Afferent arteriole constricts</td><td>Falls</td><td>Falls</td><td>Falls</td></tr>'
  '<tr><td>Afferent arteriole dilates</td><td>Rises</td><td>Rises</td><td>Rises</td></tr>'
  '<tr><td>Efferent arteriole constricts (moderately)</td><td>Rises</td><td>Rises or is preserved</td><td>Falls</td></tr>'
  '<tr><td>Efferent arteriole dilates</td><td>Falls</td><td>Falls</td><td>Rises</td></tr>'
  '<tr><td>Ureteral obstruction</td><td>—</td><td>Falls (P<sub>BS</sub> rises)</td><td>Variable</td></tr>'
  '</tbody></table></div>'
  '<p class="kp-rule"><strong>Rule: to predict GFR, ask which vessel changed and which way.</strong></p>'),
 ('md-auto','Learn','Autoregulation: two mechanisms, one goal','learn',
  '<p>The <strong>myogenic response</strong> is intrinsic to the afferent arteriole: stretch from rising pressure opens stretch-sensitive channels, depolarizes smooth muscle and constricts the vessel within seconds. '
  '<strong>Tubuloglomerular feedback (TGF)</strong> is slower: macula densa cells sense luminal sodium chloride through the Na-K-2Cl cotransporter (NKCC2); higher delivery triggers paracrine signals that constrict the afferent arteriole of the same nephron and suppress renin release. Together they keep GFR and distal delivery relatively stable over a range of renal perfusion pressures.</p>'
  '<p>Keep TGF and <strong>glomerulotubular balance (GTB)</strong> apart. TGF adjusts filtration to match distal delivery; GTB adjusts proximal reabsorption to match filtration. Both are flow-dependent, and the 2025 synthesis by Edwards and colleagues integrates them with distal transport [[R3]].</p>'),
 ('md-whole','Learn','Whole-body signals override local control','learn',
  '<p>Autoregulation is local. Whole-body signals act on top of it: sympathetic nerves and angiotensin II constrict the arterioles in volume depletion, and natriuretic peptides dilate the afferent arteriole when volume is expanded. In severe hypotension the autoregulatory range is exceeded and GFR falls with pressure.</p>'),
 ('md-apply','In practice','Creatinine, estimated GFR and measured GFR are different observations','apply',
  '<p>Measured GFR uses the clearance of an exogenous marker. Estimated GFR (eGFR) infers GFR from a filtration marker and demographic terms; its accuracy depends on steady state and on non-GFR determinants such as muscle mass and diet. '
  'Medicines that change arteriolar tone can change GFR quickly through hemodynamics rather than injury; interpreting such a change belongs in condition-specific guides. '
  'The Kidney Disease: Improving Global Outcomes (KDIGO) 2024 guideline recommends a validated estimating equation rather than serum filtration markers alone (Recommendation 1.2.4.1, 1D) [[R1]].</p>'),
],
evidence=dict(title='The macula densa as a sensory, regulatory cell',
  html='<p>Gyarmati and colleagues described neuronal differentiation features in macula densa cells. In mouse models with serial intravital imaging, these cells responded to loss of body fluid and salt by secreting angiogenic, growth and matrix-remodeling factors and by controlling resident progenitor cells [[R18]]. '
  'Human translation work explored one secreted factor, cell communication network factor 1 (CCN1), as a urinary biomarker and therapeutic target in chronic kidney disease.</p>'
  '<p>Most of the evidence is from mice. It reframes the macula densa as a sensory hub; it does not yet change how kidney function is measured or treated.</p>',
  design='Animal mechanism with human translation studies', population='Mouse models; human samples', limits='Mechanistic; no clinical outcome data'),
quiz=[dict(q='Moderate efferent arteriolar constriction has which effect?',
   options=['Lowers glomerular capillary pressure and GFR','Raises glomerular capillary pressure and tends to preserve GFR while lowering plasma flow','Has no effect, because it is downstream of the glomerulus'],
   answer=1, why='Constricting the outflow vessel raises pressure upstream in the glomerular capillaries, supporting GFR, while overall plasma flow through the circuit falls.'),
  dict(q='What does tubuloglomerular feedback sense, and what does it adjust?',
   options=['Plasma potassium; it adjusts aldosterone','Sodium chloride delivery to the macula densa; it adjusts afferent arteriolar tone of the same nephron','Urine volume; it adjusts thirst'],
   answer=1, why='The macula densa senses luminal sodium chloride through NKCC2 and signals the afferent arteriole of its own nephron, coupling distal delivery to filtration.'),
  dict(q='Which statement distinguishes glomerulotubular balance from tubuloglomerular feedback?',
   options=['They are two names for the same reflex','Glomerulotubular balance adjusts proximal reabsorption to GFR; tubuloglomerular feedback adjusts GFR to distal delivery','Glomerulotubular balance happens only in disease'],
   answer=1, why='The two mechanisms run in opposite directions along the nephron and together stabilize distal delivery.')],
c_takehome=['Predict GFR from which arteriole changed and in which direction.',
  'Tubuloglomerular feedback adjusts filtration; glomerulotubular balance adjusts reabsorption.',
  'Estimated glomerular filtration rate (eGFR) is inferred, so its accuracy depends on steady state and non-GFR determinants.'],
refs=['R1','R3','R18'],
abbr={'CCN1':'Cell communication network factor 1, a protein secreted by macula densa cells.','eGFR':'Estimated glomerular filtration rate.','GFR':'Glomerular filtration rate.','GTB':'Glomerulotubular balance.',
  'KDIGO':'Kidney Disease: Improving Global Outcomes.','NKCC2':'Na-K-2Cl cotransporter 2 of the thick ascending limb and macula densa.','TGF':'Tubuloglomerular feedback.'},
terms={'Autoregulation':'The kidney\'s ability to keep filtration steady when blood pressure changes.','Macula densa':'Sensing cells at the end of the thick ascending limb, next to their own glomerulus.',
  'Myogenic response':'Constriction of a small artery when it is stretched by rising pressure.','Filtration coefficient':'How permeable and how large the filtering surface is (Kf).',
  'Oncotic pressure':'The pull of proteins in the blood that holds water in the vessels.','Creatinine':'A waste product of muscle used to estimate filtration.'},
related=['normal-kidney-physiology-03-four-processes','normal-kidney-physiology-11-tests','calc-egfr-ckd-epi'],
calcs=[('calc-egfr-ckd-epi','eGFR (CKD-EPI 2021)','Estimate filtration from creatinine, age and sex.')],
)

M05 = dict(
n=5, slug='sodium-and-volume', short='Sodium',
title='Sodium and the Fluid Outside Your Cells',
h1='Sodium and the fluid <em>outside your cells</em>',
question='What happens to a salty meal?',
desc='How the healthy kidney handles salt: sodium doorways in each nephron segment, the hormones that control them, pressure natriuresis, and newer evidence that sodium balance is rhythmic and stored.',
keywords='sodium balance kidney, extracellular volume, NHE3 NKCC2 NCC ENaC, renin angiotensin aldosterone, pressure natriuresis, salt intake kidney, sodium storage rhythms, serum sodium versus total body sodium',
minutes=8, icon='salt',
p_objectives=['Explain what salt does to the fluid outside your cells.',
  'Explain why a blood sodium result is mostly about water, not about how much salt you ate.',
  'Describe, in plain words, how the kidney gets rid of extra salt.'],
objectives=['Connect sodium balance to extracellular fluid volume and distinguish total body sodium from plasma sodium concentration.',
  'Name the main apical sodium entry pathway in each nephron segment and the signal that regulates it.',
  'Interpret newer human evidence that sodium excretion and storage follow rhythms independent of intake.'],
overview=('Salt is mostly sodium. Sodium stays mainly in the fluid outside your cells, and water follows it. When you eat a salty meal, you feel thirsty, drink, and the fluid outside your cells grows a little. '
  'Your kidneys then let more sodium go, over the following day or longer, until output matches what you ate. The level of sodium in a blood test usually stays about the same, because water is kept along with the salt.'),
picture=('Think of a sponge that holds as much water as the salt in it allows. More salt, more water held; less salt, the sponge shrinks.',
  'The picture has a limit. Your body is not one sponge. Some sodium is stored in tissues such as skin and muscle without much water, and the kidney does not clear a salty meal in one smooth step; recent studies show it follows rhythms over days and weeks.'),
p_sections=[
 ('p-start','Start here','Salt sets the size of the fluid outside your cells',
  '<p>Your body has fluid inside your cells and fluid outside them, including your blood plasma. Sodium is the main particle outside the cells. Where sodium goes, water follows. That is why the amount of sodium in your body largely sets how much fluid is outside your cells, which affects your blood pressure and whether your ankles swell.</p>'),
 ('p-salty','A salty meal','What happens after a salty lunch',
  '<ol class="kp-steps"><li>You eat salty food. Sodium enters your blood.</li><li>You feel thirsty and drink. Water is kept with the sodium, so the blood sodium level stays about the same.</li>'
  '<li>The fluid outside your cells grows a little. Sensors in your heart, blood vessels and kidneys notice.</li>'
  '<li>Hormones that make the kidney keep salt are turned down; signals that help it release salt are turned up.</li>'
  '<li>Over the next day or longer, your kidneys let more sodium out in the urine until output matches intake.</li></ol>'
  '<p><strong>Take-home: the kidney matches salt output to salt intake, but not instantly.</strong></p>'),
 ('p-level','Blood sodium','Why your blood sodium is mostly about water',
  '<p>A blood sodium result tells you how much sodium there is <em>per liter</em> of water, not how much sodium is in your body. You can have too much salt and water together with a normal level, or a low level because of extra water. That is why doctors never judge how much salt you ate, or how much fluid you carry, from that one number.</p>'),
],
wonder=('Four doorways for one particle',
  'The same sodium particle meets four different doorways as it travels along the nephron, each run by a different protein and controlled by a different signal. Many blood pressure and water pills work by closing one of these doorways.'),
predict=dict(q='After a very salty meal and a few glasses of water, what usually happens to the blood sodium level in a healthy person?',
  options=['It rises far above normal','It stays about the same, because water is kept with the salt','It falls sharply'],
  answer=1, why='Thirst and the water-keeping hormone make you keep water along with the sodium, so the concentration changes little while the amount of salt and water both rise for a while.'),
thennow=[('Salt you eat is promptly excreted, and total body sodium stays constant.',
  'At a fixed salt intake held for months, daily sodium excretion rose and fell in roughly weekly cycles linked to aldosterone, and total body sodium changed by about 200–400 mmol without matching changes in body weight or extracellular water.',
  'Small long-term human study', ['R23']),
 ('Getting rid of salt costs water.',
  'The kidney\'s concentrating system lets it excrete salt while saving water, using urea recycled in the kidney and made by the liver and muscle, an energy-costly process.',
  'Mouse and human studies', ['R24'])],
takehome=['Sodium mostly sets the size of the fluid outside your cells.',
  'Blood sodium measures concentration, which mostly reflects water.',
  'The kidney matches salt output to intake over days, in rhythms, not instantly.'],
teachback='In your own words, why can a person retain extra salt and water and still have a normal blood sodium result?',
c_summary=[('Concept.','Total body sodium sets extracellular fluid volume; plasma sodium concentration reports water balance. The kidney matches sodium excretion to intake through segmental transporters under renin–angiotensin–aldosterone, sympathetic and natriuretic control, plus pressure natriuresis.'),
  ('Now.','Long-term human balance studies at fixed intake show rhythmic, aldosterone-linked sodium excretion and storage of about 200–400 mmol without parallel weight or extracellular water change; salt excretion is coupled to urea-driven water conservation.')],
scorecard=[('4','','Apical sodium pathways taught: NHE3, NKCC2, NCC, ENaC'),
  ('±200–400','mmol','Swings in total body sodium at fixed intake (Rakova 2013)'),
  ('~7','days','Approximate period of sodium excretion rhythm in that study')],
scorecard_src='Rakova 2013 · Kitada 2017',
c_sections=[
 ('md-answer','Module 5 · Learn','Sodium content sets extracellular volume','learn',
  '<p>Sodium and its accompanying anions are the main effective osmoles of the extracellular fluid. Because water distributes to equalize osmolality, total body sodium largely determines extracellular fluid volume, and through it effective circulating volume and blood pressure. '
  'Plasma sodium concentration, by contrast, is the ratio of exchangeable sodium and potassium to total body water; it reports water balance. Keep the questions separate: "Is the person salt- and volume-expanded or depleted?" and "Is there too much or too little water for the solute?"</p>'),
 ('md-segments','Learn','One particle, four doorways','learn',
  '<p>Every segment uses the basolateral sodium–potassium ATPase (Na⁺/K⁺-ATPase) to keep intracellular sodium low; the apical entry step differs [[R4]].</p>'
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Segment</th><th>Apical sodium entry</th><th>Main regulators</th><th>Medicines that block it (mechanism only)</th></tr></thead><tbody>'
  '<tr><td>Proximal tubule</td><td>Sodium–hydrogen exchanger 3 (NHE3); sodium-coupled glucose, amino acid and phosphate transporters</td><td>Angiotensin II, sympathetic nerves, glomerulotubular balance</td><td>Carbonic anhydrase inhibitors; sodium–glucose cotransporter 2 (SGLT2) inhibitors</td></tr>'
  '<tr><td>Thick ascending limb</td><td>Sodium–potassium–2-chloride cotransporter (NKCC2)</td><td>Hormonal and flow inputs</td><td>Loop diuretics</td></tr>'
  '<tr><td>Distal convoluted tubule</td><td>Sodium chloride cotransporter (NCC)</td><td>with-no-lysine kinase (WNK) and SPAK (STE20/SPS1-related proline/alanine-rich kinase) signaling, angiotensin II, plasma potassium</td><td>Thiazide diuretics</td></tr>'
  '<tr><td>Connecting tubule and collecting duct</td><td>Epithelial sodium channel (ENaC) in principal cells</td><td>Aldosterone</td><td>Amiloride; mineralocorticoid receptor antagonists act on its regulation</td></tr>'
  '</tbody></table></div>'
  '<p>The thick ascending limb is water-impermeable: it separates salt from water and is the engine of the medullary gradient (Module 6). The distal convoluted tubule is not a major site of water recovery.</p>'
  '<p class="kp-rule"><strong>Rule: name the segment, its doorway and its regulator before predicting the effect of a signal or a medicine.</strong></p>'),
 ('md-signals','Learn','Signals and pressure natriuresis','learn',
  '<p>Low effective volume activates the renin–angiotensin–aldosterone system (RAAS) and renal sympathetic nerves, increasing proximal, distal and collecting-duct sodium reabsorption. Volume expansion suppresses them and releases natriuretic peptides. '
  'Independently, a rise in renal perfusion pressure increases sodium excretion (pressure natriuresis), linking long-term blood pressure to the kidney\'s sodium handling.</p>'),
 ('md-apply','In practice','Reading sodium results','apply',
  '<ul><li>Plasma sodium concentration is a water-balance signal. It is not a measure of total body sodium or a stand-alone volume assessment.</li>'
  '<li>Urinary sodium reflects recent intake and the kidney\'s current response. Rhythmic excretion at fixed intake suggests that a single 24-hour collection may not represent long-term average intake [[R23]].</li>'
  '<li>Volume status is a bedside synthesis of history, examination and trends, not one laboratory value.</li></ul>'),
],
evidence=dict(title='Sodium balance runs in rhythms',
  html='<p>Rakova and colleagues fixed the salt intake of men taking part in long-term space-flight simulations at 12, 9 and 6 g per day for months and measured what came out [[R23]]. '
  'At constant intake, daily sodium excretion showed aldosterone-dependent, roughly weekly (circaseptan) rhythms, with periodic sodium storage. Total body sodium varied by about 200–400 mmol over monthly and longer cycles without parallel changes in body weight or extracellular water, related directly to urinary aldosterone and inversely to urinary cortisol.</p>'
  '<p>Kitada and colleagues then showed, in mice and humans, that the concentrating mechanism couples salt excretion with water reabsorption through urea recycling and urea production by liver and muscle [[R24]].</p>'
  '<p>The human study was small, in men only, and in an unusual confined setting. These findings challenge the steady-state textbook model; they do not yet give a clinical test or treatment.</p>',
  design='Long-term human balance study; mouse and human mechanism', population='Small group of men in space-flight simulation', limits='Very small; men only; confined setting'),
quiz=[dict(q='A person retains 2 liters of isotonic saline. What happens to plasma sodium concentration and extracellular volume?',
   options=['Concentration rises; volume falls','Concentration is about unchanged; extracellular volume rises','Both fall'],
   answer=1, why='Isotonic saline adds sodium and water in proportion. The extracellular volume expands while concentration changes little, the clearest demonstration that concentration and content are different variables.'),
  dict(q='Which transporter is the apical sodium entry step in the distal convoluted tubule?',
   options=['ENaC','NCC','NHE3'],
   answer=1, why='The thiazide-sensitive sodium chloride cotransporter (NCC) is the main apical entry step in the early distal convoluted tubule.'),
  dict(q='What did long-term fixed-intake studies show about sodium balance?',
   options=['Excretion equals intake every day','Excretion followed roughly weekly rhythms, with storage and release independent of intake','Sodium is never stored'],
   answer=1, why='Rakova and colleagues found aldosterone-linked rhythms and storage of 200–400 mmol without parallel changes in weight or extracellular water. The study was small and in men only.')],
c_takehome=['Total body sodium sets extracellular volume; plasma sodium reports water.',
  'Name the segment, the doorway and the regulator.',
  'Sodium balance is rhythmic; one urine collection is a snapshot.'],
refs=['R4','R23','R24'],
abbr={'ENaC':'Epithelial sodium channel.','NCC':'Sodium chloride cotransporter (thiazide-sensitive).','NHE3':'Sodium–hydrogen exchanger 3.','NKCC2':'Na-K-2Cl cotransporter 2.',
  'RAAS':'Renin–angiotensin–aldosterone system.','SGLT2':'Sodium–glucose cotransporter 2.','SPAK':'STE20/SPS1-related proline/alanine-rich kinase.','WNK':'With-no-lysine kinase.','ATPase':'An enzyme that uses ATP for energy, as in the sodium–potassium pump.'},
terms={'Extracellular fluid':'All body fluid outside cells, including blood plasma.','Natriuresis':'Sodium loss in the urine.','Pressure natriuresis':'More sodium in the urine when kidney perfusion pressure rises.',
  'Effective circulating volume':'The part of the extracellular fluid that is actually filling the arteries and perfusing organs.','Aldosterone':'An adrenal hormone that makes the kidney keep sodium and release potassium.'},
related=['normal-kidney-physiology-06-water-and-concentration','normal-kidney-physiology-07-potassium','understanding-ckd'],
calcs=[],
)

M06 = dict(
n=6, slug='water-and-concentration', short='Water',
title='Water and Urine Concentration',
h1='Water and <em>urine concentration</em>',
question='Why is morning urine dark and urine after a big drink pale?',
desc='How the healthy kidney concentrates and dilutes urine: vasopressin and aquaporin-2, the medullary gradient, urea recycling, why urine volume follows solute, and what the 2026 fluid-intake evidence does and does not show.',
keywords='urine concentration, vasopressin, aquaporin-2, countercurrent multiplication, vasa recta, urea recycling, urine osmolality, free water clearance, fluid intake kidney function meta-analysis, CKD WIT trial',
minutes=8, icon='drop',
p_objectives=['Explain why urine is sometimes dark and sometimes pale.',
  'Explain how the hormone vasopressin tells the kidney to keep water.',
  'Explain what we know, and do not know, about drinking more water for kidney health.'],
objectives=['Explain vasopressin signaling through the V2 receptor and aquaporin-2 trafficking in the collecting duct.',
  'Describe the medullary gradient, countercurrent multiplication, vasa recta exchange and urea recycling, and calculate urine volume from osmole excretion and urine osmolality.',
  'Appraise observational and randomized evidence on fluid intake and kidney function without converting association into prescription.'],
overview=('Your kidneys can make urine that is much more dilute than blood, or much more concentrated. A hormone from the brain, vasopressin, decides which. '
  'Overnight, when you are not drinking, vasopressin is high and your kidneys keep water, so morning urine is dark. After a big drink, vasopressin falls and the kidneys let water go, so urine is pale. '
  'Deep inside the kidney, a salty zone built by the loops of Henle makes this possible.'),
picture=('Think of a sponge squeezed beside a very salty wall: the salt pulls water out of the sponge.',
  'The picture has a limit. The kidney builds its "salty wall" itself, using the loops of Henle, and keeps it from washing away with hairpin-shaped blood vessels. Water only leaves the urine when vasopressin opens water channels; without them, the salty wall cannot pull water out.'),
p_sections=[
 ('p-start','Start here','Two jobs: keep water or let it go',
  '<p>Most of the water you filter is taken back early in the nephron, whatever you drank [[R5]]. The final say comes at the end, in the <strong>collecting duct</strong>. There, the hormone <strong>vasopressin</strong> (also called antidiuretic hormone) opens water channels called <strong>aquaporins</strong>. With the channels open, water moves out of the urine into the salty tissue around it. With them closed, water stays in the urine.</p>'),
 ('p-day','Your day','Dark in the morning, pale after a drink',
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Situation</th><th>Vasopressin</th><th>Water channels</th><th>Urine</th></tr></thead><tbody>'
  '<tr><td>Overnight, no drinking</td><td>High</td><td>Open</td><td>Small amount, dark, concentrated</td></tr>'
  '<tr><td>After a big glass of water</td><td>Low</td><td>Mostly closed</td><td>Larger amount, pale, dilute</td></tr>'
  '<tr><td>A hot day, sweating</td><td>High</td><td>Open</td><td>Less, darker</td></tr>'
  '</tbody></table></div>'
  '<p>The amount of urine also depends on how much the urine must carry out: salt, and urea from the protein you eat. More of these means more urine, even at the same concentration. <strong>Take-home: urine color tells you about water-keeping today, not about kidney strength.</strong></p>'),
 ('p-drink','Drinking more water','What we know about drinking more for kidney health',
  '<p>A 2026 review of 16 studies with more than 70,000 adults found that people who drank more fluid tended to lose kidney function a little more slowly, mainly in people with normal kidney function [[R12]]. But most of those studies only observed people; they could not show that the water itself protected the kidneys.</p>'
  '<p>A randomized trial tested it directly. Adults with chronic kidney disease were coached to drink more water for a year. They did make more urine, but their kidney function did not decline more slowly than in the comparison group [[R16]].</p>'
  '<p>So there is no single amount of water that is right for everyone. Some people need a personal plan from their doctor: people with kidney stones, heart failure, or on dialysis, for example.</p>'),
],
wonder=('A hairpin that builds a salt gradient',
  'The loops of Henle and the hairpin-shaped blood vessels beside them build and protect a gradient that runs from blood-like saltiness near the surface to several times saltier deep in the kidney. A design this elegant lets you go through a night without drinking.'),
predict=dict(q='Liza drinks a liter of water quickly on a cool day. What happens to her urine over the next hour or two?',
  options=['Less urine, darker','More urine, paler','No change'],
  answer=1, why='The water slightly dilutes her blood, vasopressin falls, water channels in the collecting ducts close, and more dilute urine is made.'),
thennow=[('Excreting salt costs water, and the concentrating mechanism is mainly a salt pump.',
  'The concentrating system couples salt excretion with water conservation. It depends on urea recycling by the kidney and on urea made by the liver and muscle, an energy-costly process, so body-fluid balance involves several organs.',
  'Mouse and human studies', ['R24']),
 ('Drinking more water protects the kidneys.',
  'Higher total fluid intake is associated with slower kidney function decline in observational studies, but a randomized trial of coaching people with chronic kidney disease to drink more did not change kidney function at one year.',
  'Meta-analysis (mostly observational) and randomized trial', ['R12','R16'])],
takehome=['Vasopressin opens water channels; that is what makes urine concentrated.',
  'Urine amount depends on solute as well as water.',
  'Drinking more is linked with slower decline in studies that only observe, but a trial did not confirm a benefit; there is no one-size water target.'],
teachback='Explain to a family member why dark morning urine does not mean the kidneys are failing.',
c_summary=[('Mechanism.','About 70% of filtered water is reabsorbed in the proximal tubule and 20% in the thin descending limbs; vasopressin, acting through vasopressin type 2 (V2) receptors, inserts aquaporin-2 into collecting-duct membranes to regulate final water excretion against a medullary gradient maintained by countercurrent multiplication, vasa recta exchange and urea recycling.'),
  ('Evidence.','Higher total fluid intake is associated with slower estimated glomerular filtration rate (eGFR) decline in a 2026 dose-response meta-analysis of mostly observational data, but coaching to drink more did not change eGFR at 12 months in the Chronic Kidney Disease Water Intake Trial (CKD WIT), a randomized trial in people with chronic kidney disease (CKD).')],
scorecard=[('70','%','Filtered water reabsorbed in the proximal tubule (Feraille 2022)'),
  ('20','%','Filtered water reabsorbed in thin descending limbs'),
  ('70,053','','Participants, fluid-intake meta-analysis (Chen 2026)'),
  ('−0.3','mL/min','eGFR difference at 1 year, CKD WIT (95% CI −1.8 to 1.2)')],
scorecard_src='Feraille 2022 · Chen 2026 · CKD WIT 2018',
c_sections=[
 ('md-answer','Module 6 · Learn','Where water is recovered, and where it is regulated','learn',
  '<p>Feraille and colleagues summarize that about 70% of filtered water is reabsorbed by proximal tubules and 20% by thin descending limbs of Henle, segments with constitutively water-permeable membranes [[R5]]. '
  'The remaining fraction reaches the distal nephron, where water permeability is regulated. Vasopressin binds the V2 receptor on principal cells, raises cyclic adenosine monophosphate (cyclic AMP) and triggers insertion of aquaporin-2 (AQP2) into the apical membrane; aquaporin-3 and aquaporin-4 provide the basolateral exit. Without vasopressin, the collecting duct is relatively water-tight and dilute urine is excreted.</p>'),
 ('md-gradient','Learn','Building and keeping the medullary gradient','learn',
  '<p>The thick ascending limb transports sodium chloride without water, diluting the tubular fluid and adding solute to the outer medullary interstitium. The countercurrent arrangement of descending and ascending limbs multiplies this single effect along the loop. '
  'The vasa recta, hairpin-shaped capillaries, exchange solute and water passively so that blood flow does not wash out the gradient. In the inner medulla, urea recycling through urea transporters contributes substantially; how the inner medulla concentrates is not fully explained by a single salt pump [[R5]].</p>'
  '<p>Urea links this to metabolism. Kitada and colleagues showed that during high salt intake, urea recycling by the kidney and urea production by the liver and muscle let the kidney excrete salt while conserving water, at an energy cost to those organs [[R24]].</p>'),
 ('md-calc','Learn','Urine volume follows solute','learn',
  '<div class="kp-eq" role="math" aria-label="Urine volume equals osmole excretion divided by urine osmolality">Urine volume (L/day) ≈ osmole excretion (mOsm/day) ÷ urine osmolality (mOsm/kg)</div>'
  '<div class="kp-worked"><h4>Worked example (teaching scenario)</h4><p>With 600 mOsm to excrete, urine at 100 mOsm/kg needs about 6 L/day; at 600 mOsm/kg, about 1 L/day. Doubling urine osmolality halves the volume for the same solute load. Water density is taken as about 1 kg/L.</p></div>'
  '<p>Osmolar clearance is C<sub>osm</sub> = U<sub>osm</sub> × V ÷ P<sub>osm</sub>, and solute-free water clearance is C<sub>H₂O</sub> = V − C<sub>osm</sub>, with V in mL/min. With U<sub>osm</sub> 600, P<sub>osm</sub> 300 and V 1 mL/min, C<sub>osm</sub> is 2 mL/min and C<sub>H₂O</sub> is −1 mL/min: the kidney is conserving water. '
  'This counts all measured osmoles, including urea; electrolyte-free water clearance is the related quantity for predicting changes in plasma sodium.</p>'
  '<p class="kp-rule"><strong>Rule: concentration and quantity are separate; volume = solute ÷ concentration.</strong></p>'),
 ('md-apply','In practice','Fluid intake: association, trial and advice','apply',
  '<p>Chen and colleagues pooled 16 studies (70,053 adults; search through February 2025). Higher total fluid intake was linearly associated with slower eGFR decline (β 0.97 mL/min/1.73 m² per year; 95% confidence interval [CI] 0.15 to 1.79) and lower odds of prevalent advanced chronic kidney disease (CKD), in studies with mean baseline eGFR ≥60 but not <60 mL/min/1.73 m²; evidence for plain water and urine volume was limited [[R12]]. '
  'The authors state that, because the evidence was predominantly observational, it cannot establish that increasing fluid intake preserves kidney function.</p>'
  '<p>The Chronic Kidney Disease Water Intake Trial (CKD WIT) randomized 631 adults with CKD stage 3 and albuminuria to coaching to drink more or to usual intake [[R16]]. Urine volume rose by 0.6 L/day, plasma copeptin fell, but the 12-month change in eGFR did not differ (−2.2 vs −1.9 mL/min/1.73 m²; adjusted difference −0.3, 95% CI −1.8 to 1.2). '
  'An association that a randomized trial did not confirm is a reason for caution, not for a universal fluid target. Individual fluid advice belongs to condition-specific care (stones, heart failure, dialysis, hyponatremia).</p>'),
],
evidence=dict(title='An association that a trial did not confirm',
  html='<p>The 2026 meta-analysis is the best summary of how habitual fluid intake relates to kidney function [[R12]]: more fluid, slower decline, mainly where kidney function was normal. CKD WIT asked the causal question in people with CKD and found more urine but no change in eGFR at one year [[R16]].</p>'
  '<p>The two are not strictly contradictory: they studied different populations (largely people with normal function versus CKD stage 3), different exposures (habitual intake versus coached increase) and different durations. Together they teach the difference between association and effect.</p>',
  design='Dose-response meta-analysis (mostly observational) and a randomized trial', population='70,053 adults (meta-analysis); 631 adults with CKD stage 3 (trial)', limits='Confounding in observational data; 1-year trial in CKD only'),
quiz=[dict(q='Which segment\'s water permeability is regulated by vasopressin?',
   options=['Proximal tubule','Thick ascending limb','Collecting duct'],
   answer=2, why='Vasopressin acts through V2 receptors on collecting-duct principal cells to insert aquaporin-2. The thick ascending limb is water-impermeable regardless, and proximal water reabsorption is constitutive.'),
  dict(q='A person excretes 600 mOsm/day. Their urine osmolality rises from 300 to 600 mOsm/kg. What happens to urine volume?',
   options=['It doubles','It halves, from about 2 to about 1 L/day','It does not change'],
   answer=1, why='Volume = osmoles ÷ osmolality: 600/300 = 2 L/day and 600/600 = 1 L/day.'),
  dict(q='What did the CKD WIT trial show?',
   options=['Coaching to drink more slowed eGFR decline','Coaching increased urine volume but did not change eGFR at 12 months','Drinking more water caused harm'],
   answer=1, why='Urine volume rose by 0.6 L/day, but the adjusted eGFR difference was −0.3 mL/min/1.73 m² (95% CI −1.8 to 1.2), not significant.')],
c_takehome=['Proximal and thin descending limbs recover most water; the collecting duct regulates the rest.',
  'Volume = solute ÷ concentration; free-water clearance tells you which way water is moving.',
  'Do not turn an observational association into a universal fluid prescription.'],
refs=['R5','R12','R16','R24'],
abbr={'AQP2':'Aquaporin-2.','CI':'Confidence interval.','CKD':'Chronic kidney disease.','CKD WIT':'Chronic Kidney Disease Water Intake Trial.','eGFR':'Estimated glomerular filtration rate.',
  'V2':'Vasopressin type 2 receptor.','GFR':'Glomerular filtration rate.','AMP':'Adenosine monophosphate (cyclic AMP is a signaling molecule).'},
terms={'Vasopressin':'A brain hormone (antidiuretic hormone) that makes the kidney keep water.','Aquaporin':'A protein water channel in cell membranes.',
  'Medulla':'The inner part of the kidney where the concentration gradient is built.','Countercurrent multiplication':'Building a concentration gradient using two flows running in opposite directions.',
  'Urea recycling':'Movement of urea between the collecting duct and the loop that helps concentrate urine.','Osmolality':'Solute particles per kilogram of water.','Copeptin':'A blood marker released with vasopressin.'},
related=['normal-kidney-physiology-05-sodium-and-volume','calc-kidney-balance-explorer','calc-efw-clearance'],
calcs=[('calc-kidney-balance-explorer','Kidney Balance Explorer','Urine volume from solute, and free-water clearance.'),
       ('calc-efw-clearance','Electrolyte-Free Water Clearance','How urine changes plasma sodium.')],
)
