"""Renal nutrition cases for dietitians, nutritionists and the kidney team (December 10, 2026).

Fictional Philippine patients; no real patient data. Each case follows the house format:
four clinical developments, an evidence task at the first development, rationale for every
option, guideline support kept separate from judgment, and links to site tools.
Physiology first: the diet plan follows from what the kidney, the dialysis membrane and the
gut are doing with protein, acid, potassium, phosphate, sodium and glucose.
"""
def S(*args): return args

PUBLISHED = '2026-12-10T20:30:00+08:00'

NUTRITION_CASES = [
{
'slug':'ckd-stage-4-plant-forward-plate',
'title':'CKD stage 4, a potassium scare, and a plate built on fear',
'topic':'CKD nutrition & potassium',
'skill':'Set a safe protein target, correct acidosis and control potassium without emptying the plate.',
'roles':['dietitian','generalist','nephrologist','nephro-nurse','trainee'],
'context':'Outpatient kidney clinic with the renal dietitian · provincial city',
'opening':'Thursday kidney-clinic rounds in a provincial city in Central Luzon. A 66-year-old retired tricycle driver with hypertensive chronic kidney disease (CKD) stage G4 A2 (estimated glomerular filtration rate, eGFR, 21 mL/min/1.73 m²; urine albumin-to-creatinine ratio 420 mg/g) is referred to the renal dietitian. He does not have diabetes. Two months ago his potassium was 5.9 mmol/L. A neighbor and a photocopied food list told him to stop all fruit and vegetables, and he did. He also switched to a “lite” table salt for his blood pressure and drinks fresh coconut water (buko juice) most afternoons “to clean the kidneys.” He moves his bowels every three days. He takes losartan 100 mg and amlodipine 10 mg daily. Weight is 64 kg, height 163 cm, and weight has been stable. Blood pressure is 148/88 mmHg. Today potassium is 5.6 mmol/L, bicarbonate 17 mmol/L, phosphate 4.8 mg/dL, albumin 3.9 g/dL and hemoglobin 10.8 g/dL. The dietitian’s 24-hour diet recall is shown below.',
'stages':[
S('Write the first nutrition prescription','What should the first nutrition prescription prioritize?',[
('Start a very-low-protein diet with ketoanalogue tablets today and keep fruit and vegetables out until potassium is normal.','A very-low-protein diet needs a motivated, metabolically stable patient, adequate energy and close follow-up. Keeping plant foods out also keeps his acid load high and his bowels slow.'),
('Remove the potassium sources that are not vegetables, set protein near 0.6–0.8 g/kg/day with enough energy, and rebuild a plant-forward plate with lower-potassium vegetables and fiber.','This targets the salt substitute, the coconut water, constipation and the processed-meat acid load. Rice and oil keep energy adequate, so the lower protein intake is not used for fuel.'),
('Keep the current diet, stop losartan and add a potassium binder.','Stopping kidney-protective therapy before fixing the dietary and nonfood potassium sources gives up long-term benefit for a problem that has simpler causes.')],1,
'The dietitian and the nephrologist agree on a protein target of about 0.6 g/kg/day (about 40 g) with about 30 kcal/kg/day (about 1,900 kcal), because he is motivated, nondiabetic and eating enough. Rice, bihon or sotanghon noodles, bread and cooking oil carry most of the energy. The “lite” salt (potassium chloride) and the coconut water stop. Processed meats give way to modest portions of fresh fish, chicken, egg and tokwa (tofu). Lower-potassium vegetables such as sayote, upo, repolyo (cabbage), pipino (cucumber) and togue return at most meals, cooked and drained, and fruit returns in measured portions. Sodium is aimed at under 2 g/day. His bicarbonate of 17 mmol/L is still to be addressed.'),
S('Correct the acid load','Bicarbonate is 17 mmol/L. Which plan best addresses it?',[
('Start oral sodium bicarbonate, titrated with blood-pressure and edema review, while fruit and vegetables return within the potassium plan; recheck in two to four weeks.','Treating acidosis slows muscle breakdown and moves potassium back into cells. Base-producing plant foods add to the effect, and sodium given as bicarbonate raises blood pressure less than the same sodium given as chloride.'),
('Rely on a further cut in protein alone and recheck in three months.','Less animal protein lowers acid production, but bicarbonate this low deserves direct treatment, and three months is a long wait.'),
('Avoid bicarbonate because any sodium will raise his blood pressure.','The concern is reasonable to monitor, not a reason to leave the acidosis untreated. Watch blood pressure and edema while titrating.')],0,
'Four weeks later potassium is 5.1 mmol/L, bicarbonate 21 mmol/L and blood pressure 138/84 mmHg. He drinks water instead of coconut water, eats vegetables at two meals a day and now moves his bowels daily. Weight is unchanged at 64 kg. The resident asks whether losartan should be reduced to "give potassium more room."'),
S('Keep the kidney protection','Should losartan change now?',[
('Stop losartan, because potassium was the original problem.','The potassium problem had dietary and nonfood causes that are now corrected; his albuminuria still favors renin–angiotensin blockade.'),
('Continue losartan at the current dose and keep monitoring; if hyperkalemia recurs, use a potassium binder available locally before giving up renin–angiotensin blockade.','Guidelines support managing hyperkalemia so that kidney-protective therapy can continue. A potassium of 5.1 mmol/L with corrected acidosis does not require a dose change.'),
('Restrict dietary potassium to below 1,500 mg/day permanently so the dose can stay.','An overly strict potassium limit removes fiber and base-producing foods; it can worsen acidosis and constipation, the very drivers that were just fixed.')],1,
'Losartan continues. Three months later eGFR is 20 mL/min/1.73 m² and potassium 5.0 mmol/L. A friend has told him about ketoanalogue tablets, and he asks whether he should take them too. The clinic sends a 24-hour urine collection to check how much protein he is actually eating; the results are shown below.'),
S('Decide about ketoanalogues','He wants ketoanalogue tablets. What is the most appropriate response?',[
('Offer a very-low-protein diet with ketoanalogues only if he stays motivated, metabolically stable, eats enough energy, can afford them and has dietitian follow-up; otherwise continue 0.6–0.8 g/kg/day.','This matches the guideline conditions for supplemented very-low-protein diets. The tablets make sense only with the diet, not as an add-on.'),
('Add the tablets to his current intake to "protect the kidneys."','Ketoanalogues without a very-low-protein diet add cost and a calcium load without the intended effect.'),
('Refuse any protein restriction, because restriction always causes malnutrition.','With adequate energy and monitoring, a low-protein diet is supported in nondiabetic CKD G3–G5; the risk is in unsupervised or energy-poor restriction.')],0,
'After a shared discussion he keeps a 0.6–0.7 g/kg/day plan without ketoanalogues for now, mainly because of cost. The dietitian gives him a written Filipino meal plan with portion photos for rice, fish and vegetables. Reviews every three months track weight, Subjective Global Assessment, potassium, bicarbonate, phosphate and the 24-hour urine urea. Any unplanned weight loss, a falling Subjective Global Assessment rating or faster eGFR decline triggers an earlier review. Kidney-failure planning continues in parallel with the nephrologist.')],
'reasoning':'His potassium was driven less by vegetables than by potassium chloride salt, coconut water, slow bowel transit and acidosis, which shifts potassium out of cells. Removing plant foods made each of these worse: less fiber, less base, more processed animal protein. The physiology points to a plant-forward plate with a moderate protein target, adequate energy and direct correction of acidosis, so that renin–angiotensin blockade can continue.',
'evidence':'KDOQI 2020 nutrition guidance supports a low-protein diet (0.55–0.60 g/kg/day), or a very-low-protein diet (0.28–0.43 g/kg/day) with ketoanalogues, for metabolically stable adults with CKD G3–G5 who do not have diabetes, under close dietitian supervision, with energy at 25–35 kcal/kg/day. KDIGO 2024 suggests protein of 0.8 g/kg/day in CKD G3–G5, sodium under 2 g/day, avoiding overly restrictive potassium diets, and considering treatment of metabolic acidosis; it supports continuing renin–angiotensin blockade while managing hyperkalemia.',
'judgment':'Where to set protein within 0.55–0.8 g/kg/day, whether ketoanalogues are affordable and sustainable, the bicarbonate dose and the pace of follow-up depend on the patient’s goals, appetite, budget and access to a renal dietitian.',
'reconsider':'Unintended weight loss, a falling Subjective Global Assessment rating, recurrent potassium above 6 mmol/L, worsening edema or blood pressure on bicarbonate, or rapid eGFR decline would change the plan.',
'pearl':'Before you take vegetables away, look for the potassium that does not look like food.',
'sources':['kdoqi-nutrition','ckd'],
'links':['nutrition-rx','plant-forward','potassium-guide','acidosis-guide','keto-guide','label-scanner'],
'handover':'State the protein and energy targets, the potassium sources removed, the bicarbonate dose and recheck date, the losartan decision and the review criteria for ketoanalogues.',
'published':PUBLISHED,
},
{
'slug':'hemodialysis-wasting-filipino-plate',
'title':'Albumin 3.1, phosphate 7.4, and a 4-kg weight gain: eat less, or eat better?',
'topic':'Hemodialysis & nutrition',
'skill':'Recognize protein-energy wasting and rebuild a dialysis diet around real Filipino meals.',
'roles':['dietitian','hd-nurse','technician','nephrologist','trainee'],
'context':'Hemodialysis center · monthly nutrition rounds with the renal dietitian',
'opening':'Monthly nutrition rounds at a hemodialysis center in Metro Manila. A 68-year-old widow has received hemodialysis three times weekly through an arteriovenous fistula for two years. She lives with her daughter, who works long shifts. Before dialysis she was told to eat very little protein “to protect the kidneys,” and she still does. Her meals are rice with sabaw (broth) from sinigang or tinola poured over it, tuyo or daing (dried fish), canned sardines, pandesal, instant noodles and 3-in-1 coffee. She avoids meat and eggs. Her dentures are loose and her appetite is poor. Residual urine is about 100 mL a day. She gains 3.6–4.2 kg between treatments and has cramps in the last hour. Single-pool Kt/V is 1.4. Predialysis potassium is 5.9 mmol/L, phosphate 7.4 mg/dL, calcium 8.6 mg/dL and C-reactive protein 9 mg/L. Calcium carbonate 500 mg three times daily is prescribed, but she takes all three tablets at bedtime. The dietitian’s nutrition assessment record is shown below.',
'stages':[
S('Write the first dialysis nutrition plan','What should the first nutrition plan do?',[
('Keep protein low, because phosphate and potassium are already high.','Low protein intake is the main reason she is wasting. Phosphate and potassium have specific sources that can be managed without starving her of protein.'),
('Raise protein to 1.0–1.2 g/kg/day and energy to 25–35 kcal/kg/day with foods she can chew and afford, add an oral nutritional supplement in the unit, and manage phosphate and potassium separately.','Dialysis removes amino acids with every session and adds a catabolic stress, so protein needs rise after dialysis starts. Supervised supplements in the unit are a practical way to add protein and energy.'),
('Ask for intravenous albumin each session to raise the albumin.','Albumin infusion does not treat wasting; low albumin reflects intake, inflammation and fluid state, and the fix is feeding and treating its causes.')],1,
'The team sets a target of about 50–55 g of protein a day (about 1.1 g/kg) and about 1,500 kcal. A soft-boiled egg returns to breakfast. Fresh fish such as bangus or galunggong, or chicken, in palm-sized portions goes into lunch and dinner, and arroz caldo with egg and chicken is an easy-to-chew option. A dialysis-formulated oral supplement is served during treatment. She is referred to a dentist, and the social worker reviews the household food budget. One month later her protein intake is rising, but phosphate is unchanged at 7.4 mg/dL and she is worried that the eggs are to blame.'),
S('Control phosphate without cutting protein','Which strategy is most likely to lower phosphate without undoing the protein plan?',[
('Target phosphate additives in processed foods, prefer fresh protein with a lower phosphate-to-protein ratio, and take calcium carbonate with meals in proportion to their phosphate load.','Inorganic phosphate additives are almost completely absorbed, while phosphate in fresh food is partly absorbed. A binder works only when it meets the phosphate in the gut.'),
('Remove the eggs and fish, because they contain phosphate.','That trades phosphate control for worsening wasting. The protein sources are not the main problem.'),
('Double the bedtime calcium carbonate dose.','A binder taken without food binds very little phosphate and adds calcium. Timing, not dose, is the first fix.')],0,
'The dietitian reads labels with her: luncheon meat, hotdogs, instant noodles, cola and the creamer in 3-in-1 coffee list phosphate additives. She switches to plain coffee and fresh protein, and eats sardines without the bones. She takes one calcium carbonate tablet with each main meal. Phosphate falls to 5.9 mg/dL. Her weight gain is still 4.0 kg after the long interval, with cramps and a drop in blood pressure in the last hour. A staff member suggests telling her to "just drink less."'),
S('Reduce the weight gain at its source','What will most reliably reduce her interdialytic weight gain?',[
('Limit her fluid to 500 mL a day and add an hour of ultrafiltration.','Thirst follows sodium. A strict fluid limit without lowering salt is rarely sustained, and faster removal is what caused the cramps.'),
('Raise her target weight so the cramps stop.','Changing the target hides the problem. The weight gain comes from salt and fluid intake, not from a wrong target.'),
('Lower sodium from dried fish, patis, toyo, instant-noodle seasoning and sabaw to under 2.3 g/day, count sabaw as fluid, and manage thirst, with the hemodialysis nurses tracking weight gain each session.','Sodium drives thirst, and thirst drives intake. Calamansi, garlic, onion, ginger and vinegar keep food tasty with less salt; sips, ice chips and a small measured cup for sabaw help her stay within her fluid plan.')],2,
'The dietitian explains why sabaw is a hidden source: boiling moves potassium out of gabi, kangkong and malunggay into the broth, so drinking the broth returns the potassium and adds salt and water. She eats the vegetables and takes the broth in a small measured cup. The nurses chart her weight gain at every session and praise each improvement. Three months later her post-dialysis weight is 48.6 kg, albumin 3.5 g/dL, phosphate 5.6 mg/dL, potassium 5.1 mmol/L, weight gain 2.3–2.6 kg, and normalized protein catabolic rate 1.0 g/kg/day. New dentures have improved her appetite.'),
S('Make the progress last','What best sustains this progress?',[
('Stop the supplement and the dietitian visits now that albumin has improved.','Albumin is still below target and her reserve is small; stopping support early invites relapse.'),
('Keep a shared plan: the dietitian reassesses intake and Subjective Global Assessment at least every few months, the nurses track weight gain and symptoms, the technicians keep scales calibrated and weights accurate, and the nephrologist reviews dialysis dose, binders and target weight as she regains tissue.','Each role owns one part of the measurement. Regained muscle raises her true dry weight, so the target weight must be reviewed or she will have more hypotension.'),
('Return to the pre-dialysis low-protein plan to protect residual kidney function.','Her protein needs on dialysis are higher, and her residual urine is already minimal; this would restart the wasting.')],1,
'The team keeps the supplement until her intake is consistently adequate. Her target weight is raised by 1 kg after examination, and cramps become rare. Nutrition screening continues at least every six months, sooner if appetite or weight falls. Her daughter keeps a short weekly menu on the refrigerator, written in Filipino and English.')],
'reasoning':'She is wasting, not overfed. Protein needs rise after dialysis begins, because each session removes amino acids and adds a catabolic stimulus; inflammation adds to the loss. Her high phosphate, potassium and weight gain come from specific sources: phosphate additives, a binder taken without food, potassium leached into sabaw, and salt that drives thirst. Each can be fixed without cutting protein.',
'evidence':'KDOQI 2020 nutrition guidance supports protein of 1.0–1.2 g/kg/day and energy of 25–35 kcal/kg/day for metabolically stable adults on maintenance hemodialysis, sodium under 2.3 g/day, oral supplements for those at risk of wasting, routine nutrition screening at least every six months, and attention to phosphate source (additives versus natural foods). The International Society of Renal Nutrition and Metabolism (ISRNM) criteria define protein-energy wasting by serum chemistry, body mass, muscle mass and dietary intake.',
'judgment':'The protein target within the range, the supplement choice, the binder and its timing, and how fast to raise the target weight depend on appetite, chewing, budget, inflammation and repeated examination.',
'reconsider':'Continued weight loss, rising C-reactive protein, a new infection, poor dialysis adequacy, depression or a food-access problem would change the plan and may need medical review first.',
'pearl':'On dialysis, the patient who eats too little protein is in more danger than the one whose phosphate is high; fix the phosphate source, not the protein.',
'sources':['kdoqi-nutrition','pew'],
'links':['nutrition-screen','npcr','phosphorus-guide','sevelamer','sodium-guide','idwg','nutrition-food'],
'handover':'Report the protein and energy targets, supplement and binder timing, the main phosphate and sodium sources removed, the weight-gain trend, and the date and owner of the next nutrition reassessment and target-weight review.',
'published':PUBLISHED,
},
{
'slug':'pd-diabetes-weight-semaglutide',
'title':'Weight up 6 kg on PD: the dextrose, the diet, or the new injection?',
'topic':'Peritoneal dialysis & metabolic health',
'skill':'Count dialysate glucose, protect protein and plan a GLP-1 medicine safely on peritoneal dialysis.',
'roles':['dietitian','pd-nurse','nephrologist','pharmacist','generalist','trainee'],
'context':'Peritoneal dialysis clinic · nurse, dietitian and nephrologist review',
'opening':'Peritoneal dialysis (PD) clinic review in a Visayas city. A 54-year-old man with 15 years of type 2 diabetes has been on continuous ambulatory peritoneal dialysis (CAPD) for 10 months. Residual urine is about 600 mL a day on furosemide 80 mg daily. His drained weight has risen from 77 kg at PD start to 83 kg (height 165 cm). Hemoglobin A1c is 8.6%, triglycerides 290 mg/dL, albumin 3.4 g/dL and potassium 3.2 mmol/L. He eats two cups of rice per meal with pandesal and sweetened iced tea, and he avoids fruit and vegetables because he heard that “kidney patients cannot eat them.” He uses insulin glargine 20 units at night and linagliptin 5 mg daily. Because of fluid gain he has moved two exchanges to stronger dextrose bags. He asks whether he should cut his protein to lose weight. The PD nurse brings his exchange record, shown below.',
'stages':[
S('Write the first weight plan','He asks to cut protein to lose weight. What should the first plan include?',[
('Cut protein to 0.6 g/kg/day to reduce calories.','PD removes protein and amino acids into the effluent every day, so protein needs are higher on PD. Cutting protein speeds muscle loss and lowers albumin.'),
('Keep protein at 1.0–1.2 g/kg/day using an adjusted body weight, count dialysate dextrose as part of energy intake, trim refined carbohydrate and sweetened drinks, and reduce the need for stronger bags by lowering sodium and protecting urine output.','The dialysate is a meal he does not see. Less salt means less thirst and less fluid to remove, which means fewer strong dextrose bags.'),
('Change the overnight bag to 4.25% dextrose to remove more fluid, so the diet can stay as it is.','A stronger bag adds more glucose and calories and may harm the membrane over time; it treats the symptom and feeds the weight gain.')],1,
'The team sets protein at about 70 g/day (about 1.1 g/kg of adjusted body weight) and counts the dialysate calories in his energy plan. Rice drops to one cup per meal, sweetened iced tea becomes water within his fluid allowance, and sodium is aimed at under 2.3 g/day. The nephrologist changes the long overnight dwell to icodextrin, which removes fluid over long dwells with much less glucose absorption, and keeps furosemide to protect his urine output. His potassium of 3.2 mmol/L is still to be addressed.'),
S('Correct the potassium','Potassium is 3.2 mmol/L while he avoids fruit and vegetables. What is the best response?',[
('Lift the potassium restriction and add fruit and vegetables, then recheck; add a supplement only if potassium stays low.','PD removes potassium every day, and dialysate glucose raises insulin, which moves potassium into cells. Fruit and vegetables also add fiber, which prevents constipation that can block catheter drainage.'),
('Keep the restriction, because every dialysis patient needs a low-potassium diet.','Potassium advice depends on the dialysis type and the blood level. Many people on PD need more potassium, not less.'),
('Ignore it, because low potassium is harmless on PD.','Low potassium can cause weakness and arrhythmia, and it has been associated with a higher risk of peritonitis on PD.')],0,
'He adds saba banana, papaya, mango in measured portions and vegetables such as malunggay and sitaw. Six weeks later potassium is 3.9 mmol/L and his bowels move daily. Drained weight is 82 kg. His endocrinologist recommends once-weekly semaglutide, and he asks the PD team whether it is safe with dialysis.'),
S('Prepare for semaglutide','What should the team plan before he starts weekly semaglutide?',[
('Hold it, because GLP-1 receptor agonists are contraindicated on dialysis.','Semaglutide does not need dose adjustment for kidney function, although experience in kidney failure is limited. Dialysis alone is not a contraindication.'),
('Start it and let the weight loss replace dietitian follow-up.','Rapid weight loss on a GLP-1 medicine can include muscle. Follow-up is more important, not less.'),
('Start low and titrate slowly; protect protein intake and muscle with resistance exercise; watch for nausea, vomiting and poor intake that could cause volume depletion and harm residual kidney function; lower insulin to avoid hypoglycemia; track drained weight; and discuss cost.','This keeps the benefits of weight and glucose control while guarding the two things PD depends on: nutrition and residual kidney function.')],2,
'He starts semaglutide 0.25 mg weekly and titrates slowly. The PD nurse checks his drained weight, blood pressure and urine output monthly. The dietitian checks protein intake, and he does resistance exercises at home with water bottles. Four months later his drained weight is 78.5 kg, hemoglobin A1c 7.3%, insulin glargine is down to 10 units, potassium 4.0 mmol/L, albumin 3.6 g/dL, handgrip strength is stable and urine output is 550 mL a day. He now needs only one 2.5% bag a day. He checks his blood glucose at home with a meter he bought online.'),
S('Close the safety gap','Before signing off the plan, which safety check is essential now that he uses icodextrin?',[
('Confirm that his home meter, and any meter used for him in hospital, does not use a glucose dehydrogenase–PQQ method, and record icodextrin use where admitting teams will see it.','Icodextrin is broken down to maltose, which some glucose dehydrogenase–PQQ meters read as glucose. The meter can show a normal or high value while true glucose is dangerously low.'),
('Stop home glucose checks because his hemoglobin A1c is now acceptable.','He still uses insulin, so hypoglycemia remains possible. Accurate home testing matters more now that his doses are changing.'),
('Switch back to 4.25% dextrose overnight to avoid the meter problem.','That adds glucose and calories again; the safer fix is a meter that is not affected by maltose.')],0,
'The pharmacist checks the meter’s test-strip method; it is changed to one not affected by maltose. His PD card and hospital record now note icodextrin use. He continues three-monthly reviews with the PD nurse, the dietitian and the nephrologist, with protein intake, drained weight, glucose, potassium and residual urine reviewed together.')],
'reasoning':'His weight gain has three sources the scale cannot separate: food, glucose absorbed from the dialysate and fluid. Dialysate dextrose is absorbed across the peritoneum and counts as energy. Stronger bags were needed because salt intake drove fluid gain, so lowering sodium and protecting urine output reduces both fluid and glucose exposure. Protein needs stay high on PD because protein is lost into the effluent, and continuous potassium removal plus glucose-driven insulin release explain his low potassium.',
'evidence':'KDOQI 2020 nutrition guidance supports protein of 1.0–1.2 g/kg/day and energy of 25–35 kcal/kg/day on PD, with dialysate glucose counted in energy intake, and sodium under 2.3 g/day. ISPD 2020 practice recommendations support goal-directed prescribing that protects residual kidney function and limits glucose exposure. KDIGO 2022 diabetes-in-CKD guidance supports GLP-1 receptor agonists for glucose control when targets are not met, with attention to gastrointestinal effects and hypoglycemia when combined with insulin.',
'judgment':'The protein target, the reference weight used for calculations, how quickly to titrate semaglutide, how much insulin to reduce and whether icodextrin is available and affordable depend on the patient, his transport type and his budget.',
'reconsider':'Persistent vomiting, falling urine output, hypoglycemia, rapid weight loss with falling handgrip strength, peritonitis or a sharp drop in albumin would change the plan.',
'pearl':'On PD, the dialysate is part of the diet: count it before you cut protein.',
'sources':['kdoqi-nutrition','ispd-prescribing','kdigo-diabetes'],
'links':['pd-guide','pd-glucose','glp1-guide','semaglutide','obesity-guide','insulin-glargine'],
'handover':'Report the protein and energy targets, the bag strengths and icodextrin, current semaglutide and insulin doses, potassium, drained weight, urine output and the glucose-meter check.',
'published':PUBLISHED,
},
]

PRIMERS = [
('Which explanation for his potassium fits the history best?', [('Vegetables he no longer eats.','He already stopped them, yet potassium stayed high.'),('Potassium from the salt substitute and coconut water, constipation and acidosis.','These sources and shifts persist after the vegetables were removed.'),('White rice.','Polished rice is low in potassium.')],1),
('What does an albumin of 3.1 g/dL alone establish?', [('Protein deficiency as the only cause.','Inflammation and fluid status also lower albumin.'),('A marker of risk that needs a structured nutrition assessment.','Albumin points to risk; weight, muscle and intake complete the picture.'),('Nothing of clinical importance.','Low albumin is strongly linked with outcomes on dialysis.')],1),
('Where else could his extra calories come from?', [('Only from food.','The dialysate contains dextrose that is absorbed.'),('From glucose absorbed out of the dialysate, as well as food.','Dialysate dextrose is a hidden energy source on PD.'),('From fluid retention alone.','Fluid explains some weight, not energy intake.')],1),
]

VISUALS = [
 dict(title='CKD G4: the potassium that does not look like food',
      chart=('Serum potassium (mmol/L)', ['Two months earlier','First clinic visit','Four weeks later','Three months later'], [5.9,5.6,5.1,5.0]),
      facts=[('Protein target','About 0.6 g/kg/day'),('Energy target','About 30 kcal/kg/day'),('Bicarbonate','17 → 21 mmol/L'),('Removed sources','KCl salt, buko juice, constipation')],
      caption='The fictional potassium values fall after nonfood potassium sources were removed, acidosis was treated and bowel transit improved, while plant foods returned. The bars are categorical, not a time scale. They do not set a potassium threshold for every patient.',
      condition='Potassium high enough to need urgent treatment, ECG changes or symptoms?',
      urgent='Treat hyperkalemia under the hospital protocol before any diet change.',
      assess='Take a diet recall and look for salt substitutes, juices, constipation, acidosis and medicines.',
      integrate='Set protein (0.55–0.8 g/kg/day) with adequate energy; rebuild a plant-forward plate.',
      decide='Potassium and bicarbonate improving with stable weight?',
      proceed='Continue kidney-protective therapy; review intake with urine urea and nutrition status.',
      revise='Recheck sources and adherence; consider a binder before stopping RAS blockade.'),
 dict(title='Hemodialysis: eat better, not less',
      chart=('Serum phosphate (mg/dL)', ['Baseline','After label review and binder timing','Three months'], [7.4,5.9,5.6]),
      facts=[('Weight','52 → 47 kg in 6 months'),('Protein target','1.0–1.2 g/kg/day'),('Weight gain between sessions','3.6–4.2 kg → 2.3–2.6 kg'),('Albumin','3.1 → 3.5 g/dL')],
      caption='The fictional phosphate values fall while protein intake rises, because additive phosphate was removed and the binder was taken with meals. The bars are categorical. Improvement in one patient does not predict the response of another.',
      condition='Acute illness, severe hyperkalemia or symptomatic hypotension now?',
      urgent='Treat the acute problem first; nutrition planning follows stabilization.',
      assess='Assess weight trend, muscle, intake, albumin, inflammation and dialysis adequacy.',
      integrate='Raise protein and energy; target additive phosphate, binder timing, sodium and sabaw.',
      decide='Intake, weight and laboratory values improving together?',
      proceed='Keep shared monitoring and review the target weight as tissue returns.',
      revise='Look for infection, inflammation, depression, dental or food-access barriers.'),
 dict(title='PD: the dialysate is part of the diet',
      chart=('Drained weight (kg)', ['PD start','Clinic review','Six weeks','Four months'], [77,83,82,78.5]),
      facts=[('Dextrose instilled','About 160 g a day'),('Estimated absorbed energy','About 300–350 kcal a day'),('Protein target','1.0–1.2 g/kg/day'),('Potassium','3.2 → 4.0 mmol/L')],
      caption='The fictional drained weights rise on PD and fall after the diet, dwell and medicine plan changed. Absorbed dialysate energy is an estimate that varies with transport status and dwell length. The bars are categorical, not a time scale.',
      condition='Hypoglycemia, vomiting with volume depletion, or peritonitis?',
      urgent='Treat the acute problem; check glucose with a maltose-safe method.',
      assess='Count dialysate dextrose, food energy, protein intake, sodium and urine output.',
      integrate='Protect protein; lower sodium and strong bags; consider icodextrin and GLP-1 therapy.',
      decide='Weight, glucose and potassium improving with stable muscle and urine output?',
      proceed='Continue joint nurse, dietitian and nephrologist reviews every three months.',
      revise='Slow titration, restore intake and fluid balance, and recheck the meter method.'),
]

STAGE_LINKS = [
[
[('nutrition-rx','Build the protein and energy prescription from weight and CKD stage.'),('potassium-load','Estimate the potassium in the recalled foods, including drinks and salt substitutes.')],
[('acidosis-guide','Review how acidosis drives potassium shifts and muscle breakdown.'),('sodium-bicarbonate','Check dosing and sodium content before titrating.')],
[('potassium-guide','Review potassium management that keeps kidney-protective therapy.'),('calcium-polystyrene','Check the binder monograph if hyperkalemia recurs.')],
[('keto-guide','Review who benefits from a supplemented very-low-protein diet.'),('keto-calc','Estimate a ketoanalogue plan only after the diet target is agreed.')],
],
[
[('nutrition-screen','Run a structured screen before writing the plan.'),('npcr','Relate measured protein catabolic rate to intake targets.')],
[('phosphorus-guide','Compare additive and natural phosphate sources.'),('label-scanner','Find phosphate additives on Philippine food labels.')],
[('idwg','Express weight gain as a share of dry weight and plan fluid.'),('sodium-guide','Teach practical salt reduction with Filipino flavors.')],
[('nutrition-food','Use Filipino meal ideas that fit a dialysis plan.'),('dry-weight','Review how to reassess target weight as tissue changes.')],
],
[
[('pd-glucose','Estimate glucose absorbed from the exchange record.'),('pd-guide','Review PD prescription, dwell types and residual kidney function.')],
[('potassium-load','Estimate potassium from added fruit and vegetables.'),('pd-guide','Review why potassium runs low on PD.')],
[('glp1-guide','Review GLP-1 medicines in CKD and dialysis.'),('semaglutide','Check dosing, titration and adverse effects.')],
[('insulin-glargine','Review insulin adjustment as weight and glucose fall.'),('obesity-guide','Review weight management that protects muscle in CKD.')],
],
]

RES = {
'plant-forward':('Guide','/guides/plant-forward-renal-diet','Plant-forward renal diet'),
'acidosis-guide':('Guide','/guides/metabolic-acidosis-ckd','Metabolic acidosis in CKD'),
'keto-guide':('Guide','/guides/ketoanalogue-supplementation','Ketoanalogue supplementation'),
'keto-calc':('Calculator','/guides/calc-ketoanalogue-dose','Ketoanalogue dose'),
'label-scanner':('Tool','/guides/ckd-label-scanner','Food label scanner'),
'potassium-load':('Calculator','/guides/calc-potassium-load','Potassium load'),
'sodium-bicarbonate':('Drug Reference','/drugs/sodium-bicarbonate','Sodium bicarbonate'),
'calcium-polystyrene':('Drug Reference','/drugs/calcium-polystyrene-sulfonate','Calcium polystyrene sulfonate'),
'npcr':('Calculator','/guides/calc-npcr','Normalized protein catabolic rate'),
'phosphorus-guide':('Guide','/guides/phosphorus-ckd','Phosphorus in CKD'),
'sevelamer':('Drug Reference','/drugs/sevelamer','Sevelamer'),
'sodium-guide':('Guide','/guides/sodium-salt-reduction-ckd','Salt reduction in CKD'),
'idwg':('Calculator','/guides/calc-idwg-fluid','Interdialytic weight gain'),
'dry-weight':('Guide','/guides/dry-weight-determination','Dry weight determination'),
'pd-glucose':('Calculator','/guides/calc-pd-glucose-absorption','PD glucose absorption'),
'glp1-guide':('Guide','/guides/glp1-ozempic-ckd','GLP-1 medicines and CKD'),
'semaglutide':('Drug Reference','/drugs/semaglutide','Semaglutide'),
'obesity-guide':('Guide','/guides/obesity-ckd','Obesity and CKD'),
'insulin-glargine':('Drug Reference','/drugs/insulin-glargine','Insulin glargine'),
}

REFS = {
'kdoqi-nutrition':('Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., Campbell, K. L., Carrero, J.-J., Chan, W., Fouque, D., Friedman, A. N., Ghaddar, S., Goldstein-Fuchs, D. J., Kaysen, G. A., Kopple, J. D., Teta, D., Yee-Moon Wang, A., & Cuppari, L. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <em>American Journal of Kidney Diseases</em>, <em>76</em>(3 Suppl 1), S1–S107.','10.1053/j.ajkd.2020.05.006'),
'pew':('Fouque, D., Kalantar-Zadeh, K., Kopple, J., Cano, N., Chauveau, P., Cuppari, L., Franch, H., Guarnieri, G., Ikizler, T. A., Kaysen, G., Lindholm, B., Massy, Z., Mitch, W., Pineda, E., Stenvinkel, P., Treviño-Becerra, A., & Wanner, C. (2008). A proposed nomenclature and diagnostic criteria for protein-energy wasting in acute and chronic kidney disease. <em>Kidney International</em>, <em>73</em>(4), 391–398.','10.1038/sj.ki.5002585'),
'ispd-prescribing':('Brown, E. A., Blake, P. G., Boudville, N., Davies, S., de Arteaga, J., Dong, J., Finkelstein, F., Foo, M., Hurst, H., Johnson, D. W., Johnson, M., Liew, A., Moraes, T., Perl, J., Shroff, R., Teitelbaum, I., Wang, A. Y.-M., & Warady, B. (2020). International Society for Peritoneal Dialysis practice recommendations: Prescribing high-quality goal-directed peritoneal dialysis. <em>Peritoneal Dialysis International</em>, <em>40</em>(3), 244–253.','10.1177/0896860819895364'),
'kdigo-diabetes':('Kidney Disease: Improving Global Outcomes (KDIGO) Diabetes Work Group. (2022). KDIGO 2022 clinical practice guideline for diabetes management in chronic kidney disease. <em>Kidney International</em>, <em>102</em>(5S), S1–S127.','10.1016/j.kint.2022.06.008'),
}

REF_LABELS = {'kdoqi-nutrition':'KDOQI nutrition in CKD (2020)','pew':'ISRNM protein-energy wasting (2008)','ispd-prescribing':'ISPD goal-directed PD (2020)','kdigo-diabetes':'KDIGO diabetes in CKD (2022)'}


def add_evidence(add):
    """Register the three diet-record interpretation tasks (call before option rotation)."""
    add(12,0,'record','24-hour diet recall',[
     ['Time','What he ate or drank','Amount'],
     ['Breakfast','Garlic rice; luncheon meat; 3-in-1 coffee','2 cups; 3 slices; 1 sachet'],
     ['Lunch','Rice; canned corned beef','2 cups; half a can'],
     ['Afternoon','Fresh coconut water (buko juice)','2 glasses (about 500 mL)'],
     ['Dinner','Rice; instant pancit canton; hotdogs','2 cups; 1 pack; 2 pieces'],
     ['At the table','“Lite” salt substitute; patis','Several shakes; about 1 tablespoon'],
     ['Bowel pattern','Hard stools','Every three days']],
     'Vegetables and fruit are already gone. Which items most plausibly keep his potassium and acid load high?',
     'The potassium-chloride salt substitute, coconut water, constipation and a processed-meat diet that adds acid.',
     'Lite salts replace sodium chloride with potassium chloride, and coconut water is rich in potassium. Slow bowel transit reduces colonic potassium excretion, which matters more as kidney function falls. Processed animal protein generates acid, and acidosis shifts potassium out of cells. Removing vegetables did not remove any of these.',
     [('The rice, because it is eaten at every meal.','Polished white rice is low in potassium; it is the energy base of the plan, not the problem.'),('Nothing in the recall; his potassium must be from the kidneys alone.','Reduced kidney excretion sets the stage, but the recall shows several sources that can be removed.')])
    add(12,3,'record','24-hour urine collection',[
     ['Measurement','Result'],['Body weight','64 kg'],['Urine volume','1,800 mL/24 h'],['Urine urea nitrogen','5.6 g/24 h'],['Urine creatinine','1.2 g/24 h'],['Urine protein','0.4 g/24 h']],
     'Use the Maroni formula, protein intake = 6.25 × (urine urea nitrogen + 0.031 × weight), to estimate his protein intake.',
     'About 47 g/day, or about 0.74 g/kg/day: above the 0.6 target but within 0.8 g/kg/day.',
     '0.031 × 64 = 1.98 g of nonurea nitrogen; 5.6 + 1.98 = 7.58 g; 7.58 × 6.25 = 47 g/day. Creatinine excretion of about 19 mg/kg suggests a reasonably complete collection. Protein losses of 0.4 g/day are too small to add.',
     [('About 35 g/day, from 5.6 × 6.25.','This leaves out nonurea nitrogen losses and underestimates intake.'),('It cannot be estimated while he has proteinuria.','Urinary protein is added only when losses are large; 0.4 g/day does not change the estimate meaningfully.')])
    add(13,0,'record','Nutrition assessment record',[
     ['Measure','Result'],['Post-dialysis weight','52 kg six months ago; 47 kg now'],['Height and body mass index','152 cm; 20.3 kg/m²'],['Mid-arm muscle circumference','Below the reference range for age and sex'],['Serum albumin','3.1 g/dL'],['Normalized protein catabolic rate','0.7 g/kg/day on two monthly checks'],['7-point Subjective Global Assessment','3 (moderately malnourished)'],['C-reactive protein','9 mg/L']],
     'Using the ISRNM categories, what does this record establish?',
     'Protein-energy wasting: criteria are met for serum chemistry, body mass, muscle mass and dietary intake, with inflammation contributing.',
     'ISRNM requires at least three of four categories: low albumin, low or falling body mass (here a body mass index under 23), reduced muscle mass and low protein intake (under 0.8 g/kg/day on dialysis). Inflammation is a clue and a cause, but it does not define the diagnosis.',
     [('Malnutrition from low protein intake alone, proven by the albumin of 3.1 g/dL.','Albumin is also lowered by inflammation and fluid; the diagnosis rests on several categories together.'),('Adequate nutrition, because a body mass index of 20 is normal.','On dialysis a body mass index under 23 counts toward wasting, and she has lost 5 kg.')])
    add(14,0,'record','PD exchange record',[
     ['Exchange','Bag strength','Volume','Dwell'],['Morning','1.5% dextrose','2 L','About 4 hours'],['Noon','1.5% dextrose','2 L','About 4 hours'],['Afternoon','2.5% dextrose','2 L','About 5 hours'],['Overnight','2.5% dextrose','2 L','About 10 hours']],
     'Assume about 60% of the instilled dextrose is absorbed and dextrose provides 3.4 kcal/g. About how much energy does he absorb from the dialysate each day?',
     'About 300–350 kcal a day: an estimate that varies with transport status and dwell length.',
     'Instilled dextrose is 15 g/L × 4 L + 25 g/L × 4 L = 60 + 100 = 160 g. Sixty percent is about 96 g, and 96 × 3.4 ≈ 330 kcal. Long dwells and fast transporters absorb more. This energy belongs in his meal plan.',
     [('None: the glucose stays in the bag and is drained.','Glucose diffuses across the peritoneum into the blood during each dwell.'),('About 640 kcal: count all 160 g as absorbed at 4 kcal/g.','Not all dextrose is absorbed, and dextrose monohydrate provides about 3.4 kcal/g.')])
