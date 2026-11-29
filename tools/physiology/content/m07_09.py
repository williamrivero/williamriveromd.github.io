# Normal Kidney Physiology course — Modules 7–9.

M07 = dict(
n=7, slug='potassium', short='Potassium',
title='Potassium as a Coordinated System',
h1='Potassium as a <em>coordinated system</em>',
question='How does blood potassium stay steady after a potassium-rich meal?',
desc='How the body handles a potassium-rich meal: rapid shift into cells, then kidney excretion driven by distal flow, sodium delivery and aldosterone; the distal "potassium switch"; and what the salt-substitute trial showed.',
keywords='potassium homeostasis kidney, internal potassium balance insulin, ROMK BK channel, aldosterone potassium secretion, potassium switch distal convoluted tubule WNK NCC, dietary potassium blood pressure, salt substitute trial SSaSS',
minutes=8, icon='bolt',
p_objectives=['Explain why a meal rich in potassium does not make blood potassium jump.',
  'Name the two steps: into the cells first, out through the kidneys later.',
  'Explain why potassium, salt and blood pressure are linked.'],
objectives=['Distinguish internal balance (cellular redistribution) from external balance (renal elimination).',
  'Explain how distal sodium delivery, tubular flow and aldosterone drive potassium secretion through ROMK and BK channels.',
  'Describe the distal convoluted tubule potassium switch (membrane voltage, chloride, WNK kinases, NCC) and appraise the evidence linking dietary potassium to blood pressure and cardiovascular outcomes.'],
overview=('Most of your body\'s potassium lives inside your cells; only a small amount is in your blood. One meal rich in fruits and vegetables can carry more potassium than is in all the fluid outside your cells. '
  'Your body handles this in two steps. Within minutes, hormones such as insulin move potassium into cells. Over the next hours, your kidneys remove the extra in the urine. Newer research shows the kidney\'s potassium and salt controls are linked, which helps explain why potassium-rich diets tend to lower blood pressure.'),
picture=('Think of a busy jeepney terminal. When a big crowd arrives, passengers are first moved into waiting areas (your cells) so the street stays clear; then jeepneys carry them away over the next hours (your kidneys).',
  'The picture has a limit. The "jeepneys" in your kidney run faster when more fluid and salt flow past them, and the system that moves potassium out is wired to the system that keeps salt in.'),
p_sections=[
 ('p-start','Start here','A small amount in the blood, a lot in the cells',
  '<p>Potassium keeps your heart and muscles working steadily. The blood level must stay in a narrow range, yet the amount you eat in a day can be larger than everything in the fluid outside your cells [[R6]]. If it all stayed in the blood, the level would rise quickly. It does not, because of the two-step system below.</p>'),
 ('p-steps','Two steps','Into the cells first, out through the kidneys later',
  '<ol class="kp-steps"><li><strong>Minutes: into the cells.</strong> The insulin released after a meal, and adrenaline, push potassium into muscle and liver cells.</li>'
  '<li><strong>Hours: out through the kidneys.</strong> Cells at the end of the nephron release potassium into the urine. They do this faster when more fluid and salt flow past them, and when the hormone aldosterone is higher.</li></ol>'
  '<p>A blood potassium result tells you how much is in the blood right now. It does not tell you how much is inside all your cells. <strong>Take-home: the blood level is the visible tip of a much larger store.</strong></p>'),
 ('p-salt','Potassium and salt','Why potassium, salt and blood pressure are linked',
  '<p>The part of the kidney that fine-tunes salt also watches potassium. When potassium intake is low, it holds on to more salt, which can raise blood pressure. When potassium intake is higher, it lets more salt go [[R10]].</p>'
  '<p>A large trial in China switched regular salt for a salt substitute containing some potassium in villages of older people with high blood pressure or a past stroke. Stroke, heart events and deaths were fewer [[R15]]. This does not mean everyone should eat more potassium: people with weak kidneys or on certain medicines can build up dangerous potassium levels, so they need their own doctor\'s advice.</p>'),
],
wonder=('A switch that listens to voltage',
  'Cells in the distal convoluted tubule sense blood potassium through the electrical charge across their own membrane. A small change in potassium changes the voltage, which changes chloride inside the cell, which turns a salt transporter up or down. Your kidney "hears" potassium electrically [[R17]].'),
predict=dict(q='Ate Joy eats a large serving of saba and leafy vegetables. Over the next hour, where does most of the absorbed potassium go first?',
  options=['Straight into the urine','Into the body\'s cells, especially muscle and liver','It stays in the blood until the next day'],
  answer=1, why='Insulin and adrenergic signals move potassium into cells within minutes, limiting the rise in blood potassium. The kidneys then excrete the extra over hours.'),
thennow=[('Potassium balance is mainly aldosterone acting on the collecting duct.',
  'The distal convoluted tubule senses plasma potassium through cell voltage and intracellular chloride, switching the sodium chloride cotransporter (NCC) through with-no-lysine (WNK) kinases. Low potassium turns NCC up and keeps sodium; high potassium turns it down, delivering more sodium and fluid downstream to drive potassium secretion.',
  'Mouse and cell studies; review', ['R17','R10']),
 ('Dietary potassium is mainly a hazard to be limited.',
  'In older adults with high blood pressure or prior stroke, a potassium-enriched salt substitute lowered stroke, cardiovascular events and death in a large randomized trial. In chronic kidney disease, the balance of benefit and hyperkalemia risk remains uncertain.',
  'Cluster-randomized trial; review', ['R15','R10'])],
takehome=['Most potassium is inside cells; the blood level is a small window.',
  'Cells take potassium in within minutes; kidneys remove it over hours.',
  'The kidney\'s potassium and salt controls are linked, connecting potassium intake to blood pressure.'],
teachback='Explain why a normal blood potassium does not tell you how much potassium is in your whole body.',
c_summary=[('Balance.','Potassium homeostasis combines rapid internal redistribution (insulin, β2-adrenergic signaling) with slower renal excretion driven by distal sodium delivery, tubular flow (ROMK and flow-activated BK channels) and aldosterone.'),
  ('Switch.','In the distal convoluted tubule, plasma potassium alters membrane voltage and intracellular chloride, regulating with-no-lysine (WNK) kinases and the sodium chloride cotransporter (NCC); this couples potassium intake to sodium balance and blood pressure.'),
  ('Evidence.','A potassium-enriched salt substitute reduced stroke (rate ratio 0.86) in a 20,995-person cluster-randomized trial; net benefit in chronic kidney disease remains uncertain.')],
scorecard=[('0.86','RR','Stroke rate ratio with salt substitute (SSaSS, 95% CI 0.77–0.96)'),
  ('20,995','','Participants in 600 villages, mean follow-up 4.74 years'),
  ('4.5','/1,000','Fewer strokes per 1,000 person-years (29.14 vs 33.65)')],
scorecard_src='SSaSS 2021 · Hoorn 2026 · Terker 2015',
c_sections=[
 ('md-answer','Module 7 · Learn','Internal and external balance','learn',
  '<p>About 98% of total body potassium is intracellular, maintained by the sodium–potassium pump. Because a single meal can deliver more potassium than the entire extracellular pool contains, survival depends first on rapid cellular uptake (insulin and β2-adrenergic stimulation of the pump) and then on renal excretion over hours [[R6]]. '
  'The kidney filters potassium freely and reabsorbs most of it proximally and in the thick ascending limb; the final excretion is set by secretion in the aldosterone-sensitive distal nephron.</p>'),
 ('md-secretion','Learn','What drives distal potassium secretion','learn',
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Driver</th><th>Mechanism</th><th>What you would observe</th></tr></thead><tbody>'
  '<tr><td>Sodium delivery and epithelial sodium channel (ENaC) activity</td><td>Sodium entry depolarizes the apical membrane, creating a lumen-negative voltage that favors potassium exit</td><td>More distal sodium, more potassium secretion</td></tr>'
  '<tr><td>Tubular flow</td><td>Washes away secreted potassium and activates flow-sensitive big-conductance potassium (BK) channels; the renal outer medullary potassium channel (ROMK) is the main basal pathway</td><td>Higher flow, more potassium secretion [[R3]]</td></tr>'
  '<tr><td>Aldosterone</td><td>Increases ENaC, the pump and potassium channel activity</td><td>More potassium excreted per unit of sodium delivered</td></tr>'
  '<tr><td>Plasma potassium itself</td><td>Stimulates aldosterone and acts on the distal convoluted tubule switch</td><td>Feedback that limits a rise</td></tr>'
  '</tbody></table></div>'
  '<p class="kp-rule"><strong>Rule: potassium secretion needs sodium delivery, flow and aldosterone together; remove one and it falls.</strong></p>'),
 ('md-switch','Learn','The potassium switch','learn',
  '<p>Terker and colleagues showed in mice and cells that dietary potassium deficiency activates the sodium chloride cotransporter (NCC) even during high salt intake, causing sodium retention and a rise in blood pressure [[R17]]. '
  'The effect depended on plasma potassium, which modulates distal convoluted tubule membrane voltage and intracellular chloride. Low intracellular chloride stimulates WNK kinases, which activate NCC through STE20/SPS1-related proline/alanine-rich kinase (SPAK), limiting potassium loss by reducing sodium delivery to the potassium-secreting segments, at the cost of higher blood pressure. '
  'Hoorn and colleagues place this within a cardiorenal framework: low-potassium diets promote salt-sensitive hypertension and potassium-rich diets enhance natriuresis [[R10]].</p>'),
 ('md-apply','In practice','Potassium results and potassium advice','apply',
  '<ul><li>Plasma potassium does not reveal total body potassium, because most is intracellular and shifts quickly with insulin, catecholamines and acid–base changes.</li>'
  '<li>The Salt Substitute and Stroke Study (SSaSS) cluster-randomized 600 villages (20,995 adults aged 60 or older with high blood pressure, or with prior stroke) to a 75% sodium chloride / 25% potassium chloride substitute or regular salt; over a mean 4.74 years, stroke fell from 33.65 to 29.14 per 1,000 person-years (rate ratio 0.86; 95% CI 0.77 to 0.96), with lower major cardiovascular events and death and no significant excess of serious hyperkalemia events in that population [[R15]].</li>'
  '<li>These results do not establish safety for people with reduced kidney function or those taking medicines that raise potassium; in chronic kidney disease the balance of benefit and hyperkalemia risk remains uncertain [[R10]]. Individual potassium advice belongs to condition-specific care.</li></ul>'),
],
evidence=dict(title='Potassium, salt and blood pressure',
  html='<p>The mechanistic link (the distal potassium switch) comes from mouse and cell studies [[R17]]. The clinical link comes from the Salt Substitute and Stroke Study (SSaSS), a large open-label cluster-randomized trial with patient-important outcomes: stroke, major cardiovascular events and death all fell with a potassium-enriched salt substitute [[R15]]. '
  'Hoorn and colleagues review how these fit together and note that whether adequate potassium intake helps or harms people with chronic kidney disease is still uncertain [[R10]].</p>',
  design='Animal mechanism; cluster-randomized trial; review', population='Older adults with hypertension or prior stroke, rural China (trial)', limits='Open-label; trial population differs from people with chronic kidney disease (CKD)'),
quiz=[dict(q='Which change will most reduce distal potassium secretion?',
   options=['Increased distal sodium delivery','Reduced tubular flow and low aldosterone','High dietary potassium'],
   answer=1, why='Secretion needs sodium delivery, flow and aldosterone. Reducing flow and aldosterone removes two of the drivers.'),
  dict(q='In the potassium switch, low plasma potassium leads to which change in the distal convoluted tubule?',
   options=['NCC is inhibited, increasing sodium excretion','NCC is activated via WNK kinases, increasing sodium reabsorption','No change in sodium handling'],
   answer=1, why='Low potassium hyperpolarizes the cell, lowers intracellular chloride, activates WNK kinases and NCC, retaining sodium and limiting downstream potassium secretion (mouse and cell data).'),
  dict(q='What was the absolute difference in stroke rate in SSaSS?',
   options=['About 45 fewer strokes per 1,000 person-years','About 4.5 fewer strokes per 1,000 person-years','No difference'],
   answer=1, why='Stroke occurred at 29.14 versus 33.65 per 1,000 person-years, a difference of about 4.5, corresponding to a rate ratio of 0.86.')],
c_takehome=['Internal balance buys time; the kidney settles the account.',
  'Distal secretion needs sodium delivery, flow and aldosterone together.',
  'Potassium intake and sodium handling are coupled through the distal convoluted tubule.'],
refs=['R3','R6','R10','R15','R17'],
abbr={'BK':'Big-conductance, calcium-activated potassium channel.','CI':'Confidence interval.','CKD':'Chronic kidney disease.','ENaC':'Epithelial sodium channel.','NCC':'Sodium chloride cotransporter.',
  'ROMK':'Renal outer medullary potassium channel.','RR':'Rate ratio.','SPAK':'STE20/SPS1-related proline/alanine-rich kinase.','SSaSS':'Salt Substitute and Stroke Study.','WNK':'With-no-lysine kinase.'},
terms={'Internal balance':'Movement of potassium between cells and the blood.','External balance':'Matching potassium intake with output, mostly in urine.',
  'Aldosterone':'An adrenal hormone that increases sodium retention and potassium secretion.','Hyperkalemia':'A high blood potassium level.','Salt substitute':'A salt with part of the sodium chloride replaced by potassium chloride.'},
related=['normal-kidney-physiology-05-sodium-and-volume','normal-kidney-physiology-08-acid-base-and-metabolism','potassium-hyperkalemia-ckd'],
calcs=[],
)

M08 = dict(
n=8, slug='acid-base-and-metabolism', short='Acid–base',
title='Acid, Base and the Kidney\'s Metabolism',
h1='Acid, base and <em>the kidney\'s metabolism</em>',
question='How does the kidney keep your blood from turning acidic after a protein-rich meal?',
desc='How the healthy kidney keeps blood pH steady: reclaiming filtered bicarbonate, making new bicarbonate through ammonium and titratable acid, net acid excretion, and the liver–kidney partnership in nitrogen and glucose metabolism.',
keywords='renal acid base physiology, bicarbonate reabsorption, ammoniagenesis, ammonium excretion, titratable acid, net acid excretion, intercalated cells, liver kidney crosstalk glucagon, urine pH',
minutes=8, icon='flask',
p_objectives=['Explain why food, especially protein, makes acid that must be removed.',
  'Explain the kidney\'s two jobs: save the base you filter, and make new base.',
  'Explain why the acidity of urine alone cannot tell how much acid the kidney removed.'],
objectives=['Separate reclamation of filtered bicarbonate from generation of new bicarbonate.',
  'Explain ammoniagenesis, ammonium transport and titratable acid, and calculate net acid excretion from measured rates.',
  'Describe liver–kidney coordination of nitrogen, bicarbonate and glucose metabolism.'],
overview=('Your blood must stay very slightly alkaline. Breathing removes the acid made as carbon dioxide, but digesting protein also makes acids that the lungs cannot remove. That is the kidney\'s job. '
  'It does two things: it takes back the base (bicarbonate) that it filters, so none is wasted, and it makes new bicarbonate to replace what the acids used up. The main way it makes new bicarbonate is by making ammonium and sending it out in the urine.'),
picture=('Think of a household budget. Saving the money you already have is one job; earning new money to pay new bills is another.',
  'The picture has a limit. In the kidney the "earning" is chemistry: breaking down an amino acid (glutamine) produces both ammonium, which leaves in the urine, and new bicarbonate, which returns to the blood. The liver and the kidney share the work.'),
p_sections=[
 ('p-start','Start here','Two jobs: save the base, make new base',
  '<p>Every day your blood filters a large amount of bicarbonate, the body\'s main buffer against acid. The first part of the tubule takes almost all of it back. That only prevents loss. To neutralize the acids from food, the kidney must also <strong>make new bicarbonate</strong>, and it does this mostly by producing ammonium [[R26]].</p>'),
 ('p-ammonium','Ammonium','The kidney\'s main way to remove acid',
  '<ol class="kp-steps"><li>Tubule cells break down glutamine, an amino acid.</li><li>This makes ammonium and new bicarbonate.</li>'
  '<li>The bicarbonate goes back into the blood to neutralize acid.</li><li>The ammonium is carried into the urine and leaves the body.</li></ol>'
  '<p>Special proteins move ammonia and ammonium through the kidney; it is not just passive leaking [[R26]]. <strong>Take-home: each ammonium in the urine means a new bicarbonate in the blood.</strong></p>'),
 ('p-ph','Urine pH','Why acidic urine is not the whole story',
  '<p>Urine can be acidic yet carry little acid away, or less acidic while carrying a lot, because most acid leaves bound to ammonium and other buffers rather than as free acid. That is why a urine pH strip cannot tell how much acid the kidneys removed.</p>'),
],
wonder=('Each ammonium leaves a gift behind',
  'For every ammonium ion the kidney sends out in the urine, a new bicarbonate goes back into the blood. Day after day, quietly, the kidney rebuilds the body\'s buffer from an amino acid.'),
predict=dict(q='Paolo eats a large meal of grilled meat. Which process in his kidneys rises to keep his blood pH steady?',
  options=['Making new bicarbonate by producing and excreting ammonium','Losing bicarbonate in the urine','Stopping filtration'],
  answer=0, why='Protein metabolism generates acid. The kidney responds by making more ammonium from glutamine and returning new bicarbonate to the blood.'),
thennow=[('Ammonia diffuses passively as NH₃ and is trapped in acidic urine as NH₄⁺.',
  'Specific membrane proteins transport ammonia and ammonium. Ammonia metabolism is the largest component of net acid excretion, is regulated (high potassium suppresses it; the proximal transporter NBCe1-A helps control it) and differs between the sexes.',
  'Review', ['R26']),
 ('Acid–base balance is the kidney\'s job alone.',
  'Liver and kidney coordinate nitrogen, bicarbonate and glucose handling. In metabolic acidosis the liver shifts nitrogen from urea toward glutamine, feeding kidney ammoniagenesis; glucagon links these processes.',
  'Review', ['R11'])],
takehome=['The kidney saves filtered bicarbonate and makes new bicarbonate.',
  'Ammonium excretion is the main route for removing food acids.',
  'Urine pH alone cannot measure total acid removal.'],
teachback='Explain why a person can have acidic urine and still be removing little acid.',
c_summary=[('Mechanism.','The proximal tubule reclaims filtered bicarbonate; new bicarbonate is generated mainly through ammoniagenesis from glutamine and secretion of hydrogen ions buffered as titratable acid; net acid excretion (NAE) equals ammonium plus titratable acid (TA) minus bicarbonate excretion.'),
  ('Now.','Ammonia transport depends on specific membrane proteins, ammonia metabolism is the largest component of net acid excretion, and liver–kidney crosstalk under glucagon coordinates nitrogen, bicarbonate and glucose balance.')],
scorecard=[('3','terms','Net acid excretion: ammonium + titratable acid − bicarbonate'),
  ('58','mEq/d','Scenario: 40 + 20 − 2 (teaching example, not a reference value)')],
scorecard_src='Weiner & Verlander 2019 · Vallon 2026',
c_sections=[
 ('md-answer','Module 8 · Learn','Reclaim, then regenerate','learn',
  '<p>Filtered bicarbonate is reclaimed mainly in the proximal tubule: hydrogen ions secreted largely by the sodium–hydrogen exchanger 3 (NHE3) combine with filtered bicarbonate, luminal carbonic anhydrase converts the carbonic acid to carbon dioxide and water, and bicarbonate is regenerated inside the cell and exits basolaterally. This prevents loss but adds no new base.</p>'
  '<p>New bicarbonate is generated when secreted hydrogen ions leave in the urine buffered by ammonia (as ammonium) or by filtered buffers such as phosphate, as titratable acid (TA). Proximal metabolism of glutamine yields ammonium and bicarbonate; the ammonium is secreted and handled along the loop and collecting duct by specific transporters, and the bicarbonate returns to blood [[R26]][[R13]]. '
  'In the collecting duct, type A intercalated cells secrete hydrogen ions and type B intercalated cells can secrete bicarbonate.</p>'
  '<div class="kp-eq" role="math" aria-label="Net acid excretion equals ammonium excretion plus titratable acid excretion minus bicarbonate excretion">NAE = U<sub>NH₄</sub>V + TA − U<sub>HCO₃</sub>V</div>'
  '<div class="kp-worked"><h4>Worked example (teaching scenario)</h4><p>Ammonium 40 mEq/day + titratable acid 20 mEq/day − bicarbonate 2 mEq/day = 58 mEq/day of net acid excretion. All three terms must be measured as excretion rates.</p></div>'
  '<p class="kp-rule"><strong>Rule: reclaiming bicarbonate prevents loss; only ammonium and titratable acid add new base.</strong></p>'),
 ('md-regulation','Learn','Ammonia metabolism is regulated','learn',
  '<p>Weiner and Verlander summarize three advances [[R26]]: ammonia transport uses specific proteins for NH₃ and NH₄⁺ rather than passive diffusion and trapping alone; ammonia metabolism is regulated, with hyperkalemia directly inhibiting it (one explanation for the acidosis of type IV renal tubular acidosis) and the proximal sodium-bicarbonate cotransporter NBCe1-A playing a major role; and there are sex differences in renal ammonia handling.</p>'),
 ('md-liver','Learn','The liver–kidney partnership','learn',
  '<p>Nitrogen from protein can leave as urea, made in the liver at the cost of bicarbonate, or as ammonium, made in the kidney with the gain of bicarbonate. Vallon and Wewer Albrechtsen describe how glucagon coordinates these routes with gluconeogenesis in both organs: in metabolic acidosis the liver shifts nitrogen from ureagenesis toward glutamine for kidney ammoniagenesis [[R11]]. '
  'They also describe how sodium–glucose cotransporter 2 (SGLT2) inhibitors, by reducing proximal bicarbonate reabsorption, prompt compensatory kidney ammoniagenesis and gluconeogenesis, a mechanism-level account from a review.</p>'),
 ('md-apply','In practice','Reading urine acid–base tests','apply',
  '<ul><li>Urine pH (the acidity scale) reflects free hydrogen ion concentration, a tiny fraction of total acid excretion. It cannot quantify ammonium or net acid excretion.</li>'
  '<li>Net acid excretion needs measured ammonium, titratable acid and bicarbonate excretion rates; surrogate estimates of urinary ammonium belong in disease-specific guides.</li>'
  '<li>Diagnosis and treatment of acid–base disorders are outside this physiology course.</li></ul>'),
],
evidence=dict(title='Ammonia and the liver–kidney axis',
  html='<p>Weiner and Verlander\'s review establishes ammonia metabolism as the quantitatively greatest component of net acid excretion under basal conditions and in acid–base disturbances, and reviews the transporters and regulators involved [[R26]]. '
  'Vallon and Wewer Albrechtsen\'s 2026 review frames gluconeogenesis, nitrogen metabolism and acid–base regulation as an interconnected triangle centered on liver–kidney crosstalk and glucagon [[R11]].</p>'
  '<p>Both are narrative reviews drawing on human and animal work. Full text of the 2026 review was not available for this course; its use here is limited to the abstract-level framing.</p>',
  design='Narrative reviews', population='Human and animal studies', limits='Reviews; 2026 review used at abstract level only'),
quiz=[dict(q='Which process generates new bicarbonate rather than merely preventing its loss?',
   options=['Proximal reabsorption of filtered bicarbonate','Excretion of ammonium derived from glutamine','Filtration of bicarbonate'],
   answer=1, why='Glutamine metabolism yields ammonium (excreted) and bicarbonate (returned to blood), a net gain of base. Proximal reclamation only recovers what was filtered.'),
  dict(q='Ammonium 30, titratable acid 25 and bicarbonate 5 mEq/day. What is net acid excretion?',
   options=['60 mEq/day','50 mEq/day','30 mEq/day'],
   answer=1, why='NAE = 30 + 25 − 5 = 50 mEq/day, using excretion rates.'),
  dict(q='According to recent reviews, how does high potassium affect renal ammonia metabolism?',
   options=['It stimulates it','It directly inhibits it','It has no effect'],
   answer=1, why='Hyperkalemia directly inhibits ammonia metabolism, contributing to the metabolic acidosis of type IV renal tubular acidosis.')],
c_takehome=['Reclamation prevents loss; ammonium and titratable acid add new base.',
  'NAE = ammonium + titratable acid − bicarbonate, as rates.',
  'Liver and kidney share nitrogen and bicarbonate bookkeeping.'],
refs=['R11','R13','R26'],
abbr={'NAE':'Net acid excretion.','NBCe1-A':'Electrogenic sodium-bicarbonate cotransporter 1, A variant.','NHE3':'Sodium–hydrogen exchanger 3.','SGLT2':'Sodium–glucose cotransporter 2.',
  'TA':'Titratable acid.','pH':'A measure of acidity; lower pH means more acidic.'},
terms={'Bicarbonate':'The body\'s main buffer against acid.','Ammoniagenesis':'Production of ammonia and ammonium by the kidney, mainly from glutamine.',
  'Titratable acid':'Acid excreted bound to urine buffers such as phosphate.','Intercalated cells':'Collecting-duct cells that secrete acid (type A) or base (type B).',
  'Glutamine':'An amino acid the kidney uses to make ammonium and new bicarbonate.','Glucagon':'A pancreatic hormone that coordinates glucose and nitrogen metabolism.'},
related=['normal-kidney-physiology-07-potassium','normal-kidney-physiology-10-nutrients-and-wastes','metabolic-acidosis-ckd'],
calcs=[],
)

M09 = dict(
n=9, slug='minerals-and-hormones', short='Minerals & hormones',
title='Minerals and Hormones',
h1='Minerals <em>and hormones</em>',
question='How does the kidney talk to bone and bone marrow?',
desc='How the healthy kidney regulates calcium, phosphate and magnesium, activates vitamin D, responds to parathyroid hormone and FGF23, and senses oxygen to make erythropoietin.',
keywords='renal calcium handling, phosphate FGF23 Klotho, parathyroid hormone kidney, calcitriol 1-alpha hydroxylase, magnesium kidney, erythropoietin oxygen sensing, HIF, perivascular cells kidney',
minutes=8, icon='bone',
p_objectives=['Explain how the kidney keeps calcium and phosphate in balance with bone.',
  'Explain how the kidney turns vitamin D into its active form.',
  'Explain how the kidney senses oxygen and calls for more red blood cells.'],
objectives=['Describe segment-specific reabsorption of calcium, phosphate and magnesium and their hormonal regulation.',
  'Explain the parathyroid hormone (PTH), fibroblast growth factor 23 (FGF23)–Klotho and calcitriol axes linking kidney and bone.',
  'Explain two-step renal oxygen sensing and erythropoietin (EPO) production by perivascular interstitial cells.'],
overview=('Your kidneys are a hormone hub. They keep calcium and phosphate in balance with your bones, they finish making active vitamin D, and they sense oxygen to call for red blood cells. '
  'Hormones from the parathyroid glands and from bone tell the kidney how much calcium and phosphate to keep. And special cells in the kidney\'s tissue measure oxygen; when it falls, they make erythropoietin, which tells the bone marrow to make more red blood cells.'),
picture=('Think of the kidney as a switchboard operator connecting calls between bone, gut, parathyroid glands and bone marrow.',
  'The picture has a limit. An operator only passes messages. The kidney also acts on them, reabsorbing minerals segment by segment, and makes two of the messages itself: active vitamin D and erythropoietin.'),
p_sections=[
 ('p-start','Start here','Calcium and phosphate: kept in balance with bone',
  '<p>Calcium and phosphate build bone and keep nerves and muscles working. Your kidney filters both and takes most of them back; about 98% of filtered calcium is reabsorbed, in carefully controlled steps along the nephron [[R7]]. '
  'Hormones fine-tune how much: parathyroid hormone tells the kidney to keep calcium and let phosphate go, and a hormone from bone, FGF23 (fibroblast growth factor 23), tells it to release phosphate [[R20]].</p>'),
 ('p-vitd','Vitamin D','Finishing the job on vitamin D',
  '<p>Vitamin D from sunlight and food is not yet active. The liver changes it once; the kidney changes it again into its active form, called <strong>calcitriol</strong>, which helps your gut absorb calcium. This makes the kidney a gland as well as a filter.</p>'),
 ('p-epo','Oxygen and red cells','How the kidney calls for red blood cells',
  '<p>Special cells around the small blood vessels in the kidney act as oxygen sensors [[R21]]. When oxygen delivery falls, as at high altitude or after blood loss, they make more <strong>erythropoietin (EPO)</strong>. EPO travels to the bone marrow and tells it to make more red blood cells [[R8]].</p>'
  '<p>EPO is not made by filtering blood cells; it is made by sensing oxygen. <strong>Take-home: when kidney tissue makes less EPO, anemia often follows.</strong></p>'),
],
wonder=('An organ that measures oxygen for the whole body',
  'Your kidneys receive far more blood than they need for their own fuel, so they are well placed to judge how much oxygen your blood carries. Rather than the heart or the lungs, it is cells in the kidney that decide how many red blood cells the body needs.'),
predict=dict(q='Ate Joy spends a week at high altitude, where the air has less oxygen. What do you predict about her kidneys?',
  options=['They make less erythropoietin','They make more erythropoietin, and her marrow makes more red blood cells','Nothing changes'],
  answer=1, why='Lower oxygen content is sensed in the kidney tissue, hypoxia-inducible factor (HIF) signaling increases, EPO rises and the marrow responds over days to weeks.'),
thennow=[('Erythropoietin comes from "kidney cells".',
  'It comes from specialized perivascular, fibroblast-like cells in the kidney interstitium. Their erythropoietin (EPO) production depends on oxygen sensing through hypoxia-inducible factor (HIF) and can be enhanced by HIF prolyl hydroxylase inhibitors.',
  'Reviews', ['R21','R8']),
 ('Phosphate balance is set by parathyroid hormone and vitamin D.',
  'Bone talks to the kidney directly: fibroblast growth factor 23 (FGF23), made in bone, acts with its co-receptor α-Klotho to increase phosphate excretion and lower calcitriol, alongside parathyroid hormone (PTH).',
  'Review', ['R20'])],
takehome=['The kidney reabsorbs about 98% of filtered calcium, under hormonal control.',
  'The kidney makes active vitamin D and listens to hormones from bone and the parathyroid glands.',
  'Oxygen-sensing kidney cells make erythropoietin.'],
teachback='Explain why people with weak kidneys often develop anemia, using the word "oxygen".',
c_summary=[('Minerals.','About 98% of filtered calcium is reabsorbed segment by segment; parathyroid hormone (PTH) increases distal calcium reabsorption and phosphaturia, and bone-derived fibroblast growth factor 23 (FGF23) acts with α-Klotho to increase phosphate excretion and suppress calcitriol.'),
  ('Oxygen.','Erythropoietin (EPO) is made by perivascular interstitial cells through a two-step oxygen-sensing process: arterial oxygen content becomes interstitial oxygen tension, which hypoxia-inducible factor (HIF) signaling translates into EPO production.')],
scorecard=[('98','%','Filtered calcium reabsorbed in the nephron (Staruschenko 2024)'),
  ('2','steps','Oxygen sensing: oxygen content → tissue oxygen tension → HIF')],
scorecard_src='Staruschenko 2024 · Agoro & White 2023 · Geis & Kurtz 2025',
c_sections=[
 ('md-answer','Module 9 · Learn','Calcium, segment by segment','learn',
  '<p>Staruschenko and colleagues note that approximately 98% of filtered calcium is reabsorbed and that this is tightly controlled through calcium channels, transporters and binding proteins along the nephron [[R7]]. '
  'In the proximal tubule and thick ascending limb, reabsorption is largely paracellular, driven in the thick ascending limb by the lumen-positive voltage and regulated through tight-junction proteins and the calcium-sensing receptor. In the distal convoluted and connecting tubules, transcellular reabsorption through apical calcium channels is regulated by PTH and calcitriol. Mineral transport is not "all passive".</p>'
  '<div class="table-wrap"><table class="kp-table"><thead><tr><th>Mineral</th><th>Main sites</th><th>Main regulators</th></tr></thead><tbody>'
  '<tr><td>Calcium</td><td>Proximal tubule and thick ascending limb (paracellular); distal convoluted and connecting tubules (transcellular)</td><td>PTH, calcitriol, calcium-sensing receptor</td></tr>'
  '<tr><td>Phosphate</td><td>Proximal tubule, sodium-phosphate cotransporters</td><td>PTH and FGF23 reduce reabsorption [[R20]]</td></tr>'
  '<tr><td>Magnesium</td><td>Thick ascending limb (paracellular); distal convoluted tubule (transcellular)</td><td>Magnesium status; distal channel regulation</td></tr>'
  '</tbody></table></div>'),
 ('md-axis','Learn','The bone–kidney axis','learn',
  '<p>A rise in circulating phosphate and calcitriol stimulates FGF23 production in bone. FGF23 binds fibroblast growth factor receptors with the co-receptor α-Klotho in the kidney, promoting phosphaturia and reducing circulating calcitriol [[R20]]. '
  'Agoro and White also describe kidney-derived factors, including erythropoietin and lipocalin-2, that influence FGF23 production, linking mineral and red-cell physiology.</p>'
  '<p class="kp-rule"><strong>Rule: for any calcium or phosphate result, ask what PTH, FGF23 and calcitriol are doing.</strong></p>'),
 ('md-oxygen','Learn','Oxygen sensing and erythropoietin','learn',
  '<p>Geis and Kurtz describe oxygen sensing as two steps: translating arterial oxygen content into interstitial oxygen tension, then perceiving that tension to drive responses such as EPO production [[R8]]. '
  'High whole-organ blood flow does not mean uniform tissue oxygenation; oxygen delivery, consumption and local oxygen tension differ across cortex and medulla. '
  'EPO-producing cells are a subset of perivascular cells (pericytes and fibroblasts) whose output can be enhanced by HIF prolyl hydroxylase inhibitors [[R21]].</p>'),
 ('md-apply','In practice','Connecting labs to physiology','apply',
  '<ul><li>Anemia in kidney disease reflects, among other causes, reduced EPO signaling; EPO is made by oxygen sensing, not by filtration.</li>'
  '<li>Calcium, phosphate, PTH, FGF23 and calcitriol form one system; interpreting one in isolation misleads.</li>'
  '<li>Management of mineral and bone disorder and of anemia belongs in condition-specific guides.</li></ul>'),
],
evidence=dict(title='Who makes erythropoietin, and how they sense oxygen',
  html='<p>Geis and Kurtz review the two-step process of renal oxygen sensing, intrarenal hypoxia in disease, and how sodium–glucose cotransporter 2 (SGLT2) inhibitors and HIF prolyl hydroxylase inhibitors might influence it [[R8]]. '
  'Tanaka and colleagues review perivascular cells, including the subset that produces EPO and responds to HIF stabilizers [[R21]].</p>'
  '<p>Both are narrative reviews integrating animal and human studies. They explain mechanism; they do not compare treatments.</p>',
  design='Narrative reviews', population='Animal and human studies', limits='Mechanistic; no outcome comparisons'),
quiz=[dict(q='Where is most filtered phosphate reabsorbed, and which hormones reduce that reabsorption?',
   options=['Collecting duct; aldosterone','Proximal tubule; PTH and FGF23','Thick ascending limb; vasopressin'],
   answer=1, why='Proximal sodium-phosphate cotransporters reabsorb most phosphate; PTH and FGF23 (with α-Klotho) reduce their activity, increasing phosphaturia.'),
  dict(q='Which cells produce erythropoietin in the kidney?',
   options=['Glomerular podocytes','Perivascular, fibroblast-like interstitial cells','Collecting-duct principal cells'],
   answer=1, why='A subset of perivascular interstitial cells senses oxygen through HIF and produces EPO.'),
  dict(q='Why is "high renal blood flow" not the same as "well-oxygenated kidney tissue"?',
   options=['Because blood flow is low in the kidney','Because delivery, consumption and local oxygen tension differ between regions such as cortex and medulla','Because the kidney does not use oxygen'],
   answer=1, why='The medulla has low blood flow and high transport work; whole-organ flow does not reveal regional oxygen tension.')],
c_takehome=['Mineral transport is active, segmental and hormonally controlled.',
  'PTH, FGF23 with Klotho, and calcitriol form one bone–kidney system.',
  'EPO is made by oxygen sensing in perivascular cells.'],
refs=['R7','R8','R20','R21'],
abbr={'EPO':'Erythropoietin.','FGF23':'Fibroblast growth factor 23.','HIF':'Hypoxia-inducible factor.','PTH':'Parathyroid hormone.','SGLT2':'Sodium–glucose cotransporter 2.'},
terms={'Calcitriol':'The active form of vitamin D, made in the kidney.','Klotho':'A co-receptor that FGF23 needs to act on the kidney.','Pericyte':'A cell wrapped around small blood vessels.',
  'Paracellular':'Passing between cells rather than through them.','Transcellular':'Passing through cells, across two membranes.','Phosphaturia':'Phosphate loss in the urine.'},
related=['normal-kidney-physiology-10-nutrients-and-wastes','anemia-management','ckd-mbd'],
calcs=[],
)
