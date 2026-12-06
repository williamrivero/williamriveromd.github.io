"""Additional fictional rounds cases; no real patient data."""
def S(*args): return args

EXTRA_CASES = [
{
'slug':'hemodialysis-fever-rigors-catheter','title':'Rigors during hemodialysis: the catheter, the circuit, or another source?',
'topic':'Hemodialysis & infection','skill':'Separate immediate stabilization from bloodstream-infection and unit-safety decisions.',
'roles':['Trainee','Nephrologist'],
'context':'Freestanding hemodialysis center · acute event at the chair',
'opening':'During Wednesday center rounds, a 57-year-old man develops shaking chills 40 minutes into dialysis through a tunneled right internal jugular catheter. Temperature is 39.1 °C, pressure 86/50 mmHg from 138/78 before treatment, pulse 116/min, and oxygen saturation 93%. He has been catheter-dependent for four months while a fistula matures. The exit site is clean. He received intravenous iron shortly before symptoms. No other patient has symptoms so far; he reports aching lower back for three days. The nurse asks whether this is an infusion reaction and whether the catheter can be saved because his alternative access is limited.',
'stages':[
S('Respond at the chair','Which action best addresses the risk?',[
('Stop suspect infusions and ultrafiltration, stabilize under the emergency protocol, and arrange urgent hospital assessment for possible sepsis.','Evaluate anaphylaxis, circuit-related problems and other causes at the same time; hypotension with rigors warrants escalation rather than observation until the session ends.'),
('Treat fever and finish the session because a clean exit site argues against catheter infection.','A clean exit site does not exclude catheter-related bacteremia.'),
('Assume a pyrogenic reaction and change only the dialyzer.','The temporal pattern is not specific; a unit problem and patient-specific bloodstream infection both require assessment.')],0,
'The team obtains appropriate blood cultures promptly before antibiotics when this does not delay urgent treatment, documenting collection sites and times and preserving future access sites. Empiric intravenous therapy follows local resistance patterns, allergy history and renal/dialysis dosing. The receiving hospital accepts the unstable patient. The unit checks whether other patients are affected and preserves relevant machine, water and medication records.'),
S('Interpret microbiology in context','Both properly collected culture sets grow Staphylococcus aureus. What does this change?',[
('Treat the isolate as contamination if the catheter exit site remains normal.','S. aureus in this setting requires a bloodstream-infection assessment, not dismissal based on the skin examination.'),
('Pursue source control, repeat cultures and evaluation for complicated infection; the catheter is a major suspect but not the only possible source.','Review other foci and seek an access-removal plan. Treatment is not just a post-dialysis antibiotic schedule.'),
('Use antibiotic lock alone because the catheter is essential for dialysis.','Lock-only treatment is inadequate for this high-risk bloodstream infection, especially after hemodynamic instability.')],1,
'The organism is methicillin-sensitive. The team selects targeted therapy, checks current dialysis timing, and arranges catheter removal and alternative access with the vascular-access team. Access scarcity prompts urgent coordination; it does not establish that retention is safe. Exact access timing and location depend on ongoing dialysis need and infection control.'),
S('Do not miss a distant focus','Why does the back pain matter now?',[
('It confirms mechanical pain from lying on the dialysis chair.','The pain preceded the session and now occurs in the context of S. aureus bacteremia.'),
('It proves vertebral infection without further examination or imaging.','The combination raises concern, but does not establish a diagnosis.'),
('It requires directed assessment for a metastatic focus, alongside endocarditis evaluation and culture clearance.','Document focal tenderness, neurological findings and symptoms, and arrange appropriate imaging and specialist input. Persistent bacteremia or a distant focus changes treatment duration and source control.')],2,
'The hospital team reassesses the spine and heart, follows repeat cultures, and chooses further investigation according to findings. The case does not label the infection uncomplicated merely because fever improves after the first antibiotic dose.'),
S('Protect the next shift','What should the unit receive before outpatient dialysis resumes?',[
('The source-control and access plan, culture-clearance status, antibiotic administration/monitoring orders, and named follow-up ownership.','Also review any cluster signal and the incident record. A confirmed infection in one patient does not eliminate the need to evaluate a suspected unit exposure.'),
('Only the drug name and an instruction to administer it after dialysis.','Dose timing, duration, access, clearance and complication review remain unresolved.'),
('A promise that the same catheter can be reused as soon as he is afebrile.','Afebrile status alone does not establish microbiological clearance or safe access reuse.')],0,
'The handover reconciles inpatient and dialysis-center medication administration, identifies who reviews levels or safety tests when needed, and confirms the new access arrangement. The unit records actual catheter days and infection events for its quality review.')],
'reasoning':'An event during dialysis may be a bloodstream infection, infusion reaction or unit-associated exposure. The emergency response comes first; culture results then change source control and the search for complications. A clean exit site and early defervescence do not make S. aureus bacteremia benign.',
'evidence':'IDSA catheter-infection guidance supports source control and complication assessment for S. aureus catheter-related bloodstream infection. Local antimicrobial guidance and current susceptibility data determine drug selection and dosing.',
'judgment':'Alternative access, safe culture collection, transfer capability and investigations are individualized. This scenario does not prescribe a universal antibiotic duration or a catheter-salvage strategy.',
'reconsider':'Persistent shock, positive follow-up cultures, focal neurological symptoms, new murmur, embolic features or additional affected patients requires further escalation.',
'pearl':'Treat the bloodstream infection, investigate its reach, and make the access plan part of the treatment.',
'sources':['catheter'],'links':['access-infection','cefazolin','emergency','infection-rate'],
'handover':'Include timed cultures and antibiotics, hemodynamic course, access removal/replacement, clearance cultures, and the unresolved search for metastatic infection.'
},
{
'slug':'kidney-transplant-acute-rejection','title':'A transplant creatinine doubles after tuberculosis treatment starts',
'topic':'Kidney transplant & rejection','skill':'Diagnose allograft dysfunction while reconciling under-immunosuppression and infection treatment.',
'roles':['Trainee','Nephrologist'],
'context':'Transplant recipient on a medical ward · coordination with the transplant and TB teams',
'opening':'A 35-year-old living-donor kidney transplant recipient, eight months after transplantation, is referred from a provincial hospital. Baseline creatinine was 1.1 mg/dL; it is now 2.2 mg/dL and rises to 2.6 the following day. He has no fever, dysuria or graft tenderness; pressure is 142/86 mmHg and urine output is preserved. His regimen is tacrolimus, mycophenolate and prednisone. Twelve days ago an outside clinic began rifampicin-containing treatment for confirmed pulmonary tuberculosis. He also admits reducing mycophenolate to stretch his supply. A tacrolimus result is 2.1 ng/mL, but collection timing has not been checked. The family asks whether increasing tacrolimus alone will rescue the graft.',
'stages':[
S('Reconstruct actual exposure','What should happen first?',[
('Increase tacrolimus by a standard multiplier and review the creatinine next month.','Rifampicin induction is important, but a single untimed level and unexplained graft dysfunction do not justify an unmonitored dosing shortcut.'),
('Urgently contact the transplant team, verify trough timing and actual doses, and evaluate reversible and immune causes in parallel.','Review perfusion, infection, obstruction, vascular findings, urine, protein, interacting medicines and adherence barriers. Preserved urine and absent tenderness do not exclude rejection.'),
('Stop all tuberculosis treatment immediately and leave the immunosuppression unchanged.','Abruptly abandoning effective infection treatment is not a safe substitute for joint transplant/infectious-disease management.')],1,
'A correctly timed trough remains low. Ultrasound with Doppler shows no obstruction or major perfusion abnormality. Urine culture is negative; BK-virus testing and donor-specific antibody assessment are arranged. There is no obvious volume loss. Rifampicin exposure and reduced mycophenolate make under-immunosuppression plausible, but they do not establish the allograft lesion.'),
S('Choose the diagnostic threshold','The recipient is stable and prompt biopsy is feasible. What next?',[
('Arrange allograft biopsy before treating presumed rejection, with procedural risk assessment.','Tissue distinguishes rejection patterns and alternative injury. If biopsy would substantially delay urgently necessary treatment, the transplant team must make an explicit exception rather than follow a rigid waiting rule.'),
('Diagnose acute rejection from the low trough and omit biopsy.','Low exposure raises risk, but does not determine rejection type or exclude concurrent infection or another lesion.'),
('Await every viral and antibody result before contacting the biopsy service.','An enlarging creatinine change warrants timely diagnostic coordination; tests can proceed in parallel.')],0,
'Biopsy is reported as acute T-cell-mediated rejection, Banff grade IA. No microvascular inflammation or C4d deposition is reported, and SV40 staining is negative. Donor-specific antibodies are not detected. These findings support the reported T-cell process; a negative antibody test alone would not have excluded rejection.'),
S('Treat two real diseases','What is the most appropriate treatment discussion?',[
('Treat the biopsy with an antibody-mediated rejection regimen despite the reported pattern.','Treatment should follow the allograft diagnosis and clinical context, not a generic “rejection” label.'),
('Avoid rejection treatment indefinitely because tuberculosis is present.','Untreated rejection threatens the graft; infection risk requires coordinated treatment rather than automatic therapeutic paralysis.'),
('Use transplant-directed corticosteroid treatment and optimize maintenance exposure while ensuring effective TB therapy and managing interactions.','The transplant and TB teams must jointly review the infection regimen and close drug-level monitoring. Do not apply a fixed tacrolimus dose or trough target from another recipient.')],2,
'After initial therapy creatinine falls to 1.7 mg/dL, above his baseline. A single improved trough does not settle future dosing: induction effects and any subsequent TB-regimen change can alter exposure over time. Mycophenolate supply and infection/hematologic tolerability are explicitly reviewed.'),
S('Respond to incomplete recovery','What should the next rounds note address?',[
('Declare the episode resolved because creatinine has fallen.','Partial response is not the same as restoration of baseline function.'),
('Review trajectory, exposure, infection and biopsy findings with the transplant team, considering repeat biopsy if dysfunction persists or response is inadequate.','Steroid-resistant rejection and other lesions must be reassessed before reflex escalation to lymphocyte-depleting treatment.'),
('Give lymphocyte-depleting treatment solely because creatinine has not reached baseline on the first repeat sample.','Escalation requires transplant-directed assessment, especially with active infection.')],1,
'The discharge plan confirms drug supply, timed trough sampling, kidney-function monitoring, TB-team communication and a named transplant reviewer. The patient explains which team to contact before another medicine is added or stopped. Neither TB cure nor graft recovery is promised from the early response.')],
'reasoning':'The clinical problem is allograft dysfunction with a compelling exposure history, not a tacrolimus result in isolation. The biopsy changes the treatment question; active tuberculosis and financial barriers remain part of safe rejection management.',
'evidence':'KDIGO transplant-recipient guidance recommends biopsy before treating acute rejection unless it substantially delays treatment, and corticosteroids for initial acute cellular rejection. Tacrolimus prescribing information identifies rifampicin as a clinically important exposure-reducing interaction. Individual protocols and current transplant expertise govern this case.',
'judgment':'Biopsy timing, steroid protocol, immunosuppression adjustments, TB regimen and repeat-biopsy decisions require the transplant team. The guideline is longstanding; it does not substitute for current center-specific practice.',
'reconsider':'Rapid graft deterioration, systemic infection, new oliguria, unexpected drug toxicity or inability to obtain medicines/levels requires urgent reassessment.',
'pearl':'A drug interaction may explain the risk of rejection; the graft still needs a diagnosis.',
'sources':['transplant'],'links':['transplant-guide','tacrolimus','rifampicin','biopsy','financial'],
'handover':'State biopsy classification, baseline and current creatinine, correctly timed troughs, all interacting drugs and changes, TB status, and the next transplant review.'
},
{
'slug':'pd-peritonitis-cloudy-effluent','title':'Cloudy APD effluent: a low cell count, then a slow day-five response',
'topic':'Peritoneal dialysis & peritonitis','skill':'Use dwell context, microbiology and response trajectory to guide catheter decisions.',
'roles':['Trainee','Nephrologist'],
'context':'PD service and provincial ward · automated exchanges and limited antibiotic delivery support',
'opening':'A 43-year-old woman on automated peritoneal dialysis (APD) calls after her overnight cycler drain becomes cloudy. She has diffuse abdominal discomfort, temperature 37.8 °C, stable pressure and no vomiting or localized guarding. The first sample was drawn after a short 35-minute dwell: effluent white cells are 80/µL with 78% neutrophils. Her exit site appears dry. She lives two hours from the PD unit and has no trained person available to administer intraperitoneal antibiotics today. The admitting doctor says the count is below 100, so peritonitis is unlikely.',
'stages':[
S('Interpret the short dwell','What is the safest interpretation?',[
('The absolute count excludes peritonitis, so routine follow-up is sufficient.','Short APD dwells can produce a low absolute count. The neutrophil predominance and clinical presentation remain concerning.'),
('Cloudy fluid and pain warrant prompt peritonitis assessment and treatment after obtaining appropriate specimens; interpret the differential in dwell context.','Collect cell count/differential and cultures correctly. Do not delay initial treatment solely to reach a numeric cutoff or await the culture.'),
('Diagnose a specific organism from the appearance of the bag.','Cloudiness does not identify the pathogen or its antibiotic susceptibility.')],1,
'A suitably collected specimen after a longer dwell has 1,260 white cells/µL with 86% neutrophils; culture specimens are obtained using the PD service’s collection method. The team inspects the exit site and tunnel, reviews contamination and prior peritonitis, and reassesses for a surgical abdominal process.'),
S('Make empiric therapy deliverable','What plan best addresses the first treatment?',[
('Arrange prompt empiric gram-positive and gram-negative coverage using the PD protocol, generally intraperitoneal when feasible, without allowing a route-related delay.','Review local resistance, allergies, APD dwell/prescription and delivery capability. Systemic sepsis requires hospital and systemic treatment; do not wait for home PD support.'),
('Prescribe a routine intravenous monograph dose to be mixed into any cycler bag.','Intraperitoneal dosing, compatibility, dwell time and APD clearance require the PD-specific protocol; routes and doses are not interchangeable.'),
('Send her home with an antibiotic name and ask her family to work out the mixing.','Unconfirmed training and supply create a delay and administration risk.')],0,
'She is admitted for initial treatment because timely safe delivery at home cannot be confirmed. Culture grows susceptible coagulase-negative staphylococci. The regimen is narrowed by the PD team; an antifungal prophylaxis plan is reviewed during antibiotic treatment according to guideline and local suitability, including interactions.'),
S('Read day five as a trajectory','Pain has resolved. Counts fall from 1,260 to 430 on day three and 150/µL on day five, with stable examinations. What now?',[
('Remove the catheter automatically because the day-five count remains above 100.','Persistent inflammation warrants review, but a clear downward trajectory with clinical improvement may justify a closely supervised extension of observation.'),
('Stop all antibiotics because the patient feels well.','Symptomatic improvement does not establish completion of the organism-specific course.'),
('Review antibiotic delivery and susceptibility, repeat the clinical/effluent assessment, and individualize continued observation versus removal.','ISPD allows observation beyond day five when counts are decreasing toward normal. Deterioration, a flat/rising count, fungal infection or an uncontrolled surgical source changes that decision.')],2,
'On day seven the count is 55/µL and the effluent is clear in this fictional course. The team confirms the full prescribed treatment plan. This improving trajectory should not be generalized to a patient with shock, persistent pain or a different organism.'),
S('Prevent relapse without assuming the cause','What belongs in the return-home review?',[
('Audit actual exchange technique, connections, exit-site/tunnel findings, supplies, training and antibiotic delivery, with a direct access route for recurrence.','Assess retraining needs respectfully. If the same organism returns shortly after treatment, classify the episode and revisit biofilm/catheter management with the PD team.'),
('Attribute it to poor hygiene without observing technique.','That can miss device, training or delivery problems and discourages early reporting.'),
('Return to the usual cycler program without checking whether the antibiotic plan remains pharmacologically adequate.','APD cycles and dwell time may alter exposure; delivery must match the prescribed regimen.')],0,
'The home plan identifies the trained administrator, actual antibiotic supplies, repeat-review arrangements, and an urgent contact for cloudy effluent or new pain. New focal pain, mixed organisms, hemodynamic deterioration or failure to clear triggers immediate reassessment for an alternative or complicated source.')],
'reasoning':'The same cell-count cutoff cannot be applied without the dwell history. The later decision depends on organism, delivery and trajectory, not day number alone. A feasible antibiotic route and trained delivery are part of treatment efficacy.',
'evidence':'ISPD 2022 addresses diagnosis in short-dwell APD, prompt empiric treatment after specimen collection, and the option to observe an improving effluent count beyond day five. It also addresses antibiotic-associated antifungal prophylaxis. These recommendations do not replace organism-specific management.',
'judgment':'The antibiotic regimen, route, APD modifications, prophylaxis, duration and catheter decision require PD expertise. Drug monographs alone do not provide an intraperitoneal prescription.',
'reconsider':'Sepsis, localized guarding, feculent effluent, fungi or mixed enteric organisms, persistently rising cells, tunnel infection or relapse requires urgent specialist reassessment.',
'pearl':'Ask how long the fluid dwelled—and whether the prescribed antibiotic actually reached the patient.',
'sources':['pd'],'links':['pd-guide','cefazolin','ceftazidime','pd-tool'],
'handover':'Include dwell duration, timed cell counts/differentials, organism and susceptibility, actual route/dwell and doses delivered, and the next catheter-decision review.'
},
{
'slug':'advanced-ckd-transitional-care','title':'Advanced CKD after discharge: the transition plan that nobody owns',
'topic':'Transitional nephrology','skill':'Convert progression risk and patient goals into an executable kidney-failure care plan.',
'roles':['Trainee','Nephrologist'],
'context':'Inpatient-to-outpatient transition · advanced CKD to kidney replacement or conservative care',
'opening':'A 56-year-old market vendor is ready for discharge after a heart-failure admission. Diabetic CKD has progressed from eGFR 23 to 14 mL/min/1.73 m² over the preceding year; urine albumin-to-creatinine ratio was 1,800 mg/g before this admission. Creatinine rose during the acute illness and has not reached a stable baseline. She is now comfortable without oxygen, potassium is 4.8 mmol/L, bicarbonate 22 mmol/L and appetite is improving. No urgent dialysis indication is identified. Three previous notes say “counseled for dialysis,” but there is no documented modality discussion, access referral or receiving clinician. She lives far from the nearest HD center, wants to keep working, and asks whether PD or transplantation is possible.',
'stages':[
S('Define the transition problem','Which next step is most useful?',[
('Use today’s unstable eGFR in a risk equation and treat the output as a scheduled dialysis start date.','Prediction does not establish a start date, and acute nonsteady-state results need caution.'),
('Defer all planning until she develops a dialysis indication.','Education, assessment and access preparation require time even when treatment is not needed now.'),
('Reconstruct stable progression and risk, assess goals and treatment options, and assign ownership before discharge.','Use pre-illness data appropriately and reassess after recovery. Separate readiness from a clinical indication to initiate.')],2,
'The team reviews the actual eGFR and albuminuria timeline and uses a validated kidney-failure risk estimate with suitable stable inputs, acknowledging local calibration limits. The result informs preparation alongside symptoms, trajectory, recovery and patient preferences; it does not decide her modality.'),
S('Compare feasible options','What makes the modality discussion clinically meaningful?',[
('Assess home and caregiver capacity, infection/functional risks, travel, work, transplant eligibility and patient goals across PD, HD, transplant and conservative kidney care.','Discuss burdens and support needs rather than labeling distance alone as an indication for one treatment. Conservative care is an active option to discuss appropriately, not abandonment.'),
('Select PD solely because she lives far away, without assessing home delivery or training.','Geographic suitability does not establish practical readiness or patient preference.'),
('Select center HD because it is the option mentioned in earlier notes.','Prior shorthand counseling does not demonstrate an informed, documented choice.')],0,
'She prefers to explore PD and transplant assessment. A home/training review, supply and support assessment, transplant referral and contingency HD discussion are arranged. No eligibility, acceptance or financial benefit is promised without confirmation.'),
S('Prevent the discharge gap','Which discharge action is essential?',[
('Write “follow up with nephrology” and let the family obtain an appointment.','That leaves ownership and timing unresolved in a patient with progressive disease and recent acute illness.'),
('Confirm the receiving team, dated review/testing, medication reconciliation, access/modality tasks and a backup escalation route.','Document who checks recovery, potassium, symptoms and completed referrals. Protect potential access veins and coordinate other teams when relevant.'),
('Arrange access surgery before the patient’s treatment choice and vascular assessment are discussed.','Preparation should fit the patient’s informed pathway, anatomy and clinical trajectory.')],1,
'The discharge record names the receiving clinician and appointments, tests and result-review contact. Pending PD and transplant tasks have owners. The family has written urgent-return symptoms and a number to call if the scheduled pathway fails.'),
S('Close the loop','At the first review the PD appointment was missed because no one called her. What is the best response?',[
('Record refusal and wait for her next admission.','A failed referral pathway is not evidence of informed refusal.'),
('Start dialysis because the preparation timeline is delayed.','A service delay does not create a clinical indication by itself.'),
('Reassess current status and preference, repair the referral, and activate a feasible contingency if the risk or trajectory has changed.','Verify what happened and whether symptoms or laboratory findings now require treatment. Track completion rather than merely reissuing an unowned request.')],2,
'The transition plan is updated with the actual appointment and confirmed communication. Kidney function is rechecked after recovery; readiness and initiation remain separate decisions. The final pathway depends on informed preference, eligibility and locally confirmed services.')],
'reasoning':'Transitional nephrology is a chain of decisions and completed handoffs. A risk estimate, a counseling sentence and a referral slip are useful only when someone closes the next step. This case concerns advanced CKD transition, not pediatric-to-adult transfer.',
'evidence':'KDIGO 2024 supports risk-informed preparation and person-centered kidney-failure care. Preparation thresholds inform timing alongside clinical context; they are not automatic dialysis or modality-selection rules.',
'judgment':'Local services, caregiver capacity, functional status, transplant eligibility and patient goals determine the practical pathway. No calculator can confirm an appointment or a modality’s feasibility.',
'reconsider':'New symptoms, refractory volume/electrolyte problems, worsening nutrition or accelerating decline may change urgency and require admission rather than continued routine preparation.',
'pearl':'The transition is complete when the next team has accepted the patient and the next task has an owner.',
'sources':['ckd'],'links':['kfre','slope','pd-guide','transplant-guide','finder','financial'],
'handover':'Give stable versus acute kidney-function data, risk limitations, patient preferences, confirmed referrals, task owners, and the contingency if the plan fails.'
},
{
'slug':'malnourished-hospitalized-ckd','title':'The edematous CKD patient who is losing muscle and barely eating',
'topic':'Clinical nutrition & CKD','skill':'Reconcile acute illness, nutrition risk, refeeding precautions and renal restrictions.',
'roles':['Trainee','Nephrologist'],
'context':'Medical ward · acute infection, poor intake and limited dietitian access',
'opening':'A 67-year-old man with CKD G4 is admitted with an infected leg ulcer. His family has restricted meat, fruit and vegetables after being told he needs a “renal diet.” He has eaten less than half his usual intake for three weeks and almost nothing for five days. Usual weight was 67 kg three months ago; current weight is 62 kg despite bilateral edema. Temporal and shoulder muscle wasting are apparent; he needs help rising from a chair. Albumin is 2.1 g/dL, C-reactive protein is elevated, creatinine 3.1 mg/dL versus baseline 2.8, potassium 3.2 mmol/L, phosphate 2.2 mg/dL and magnesium is low. He is not receiving dialysis. The current order is a low-protein, low-potassium, low-phosphate diet with several disliked foods. A protein supplement has been requested.',
'stages':[
S('Identify the nutritional problem','Which assessment is most defensible?',[
('Use albumin alone to diagnose protein deficiency and prescribe albumin infusion.','Albumin is affected by inflammation and fluid state; infusion is not a substitute for nutritional assessment or feeding.'),
('Assess intake, tissue loss, function, weight history and edema, and request a structured nutrition review.','The change in actual tissue mass may be larger than the scale suggests. Nutrition risk and potentially reversible causes of poor intake need attention now.'),
('Use current weight and a normal-looking body mass index (BMI) to exclude malnutrition.','Edema and changing muscle mass can hide risk; BMI alone is insufficient.')],1,
'The review confirms poor intake, visible wasting and impaired function, with painful dentition and difficulty paying for recommended food. Infection is being treated. A swallowing assessment is arranged if the history or examination raises concern. The team distinguishes actual dietary intake from the diet written on the chart.'),
S('Reconsider the diet prescription','What should guide today’s feeding plan?',[
('Continue every restriction because a rising urea would otherwise mean that the diet failed.','Acute catabolism and inadequate intake need individualized support; lowering a laboratory number by underfeeding is not an adequate goal.'),
('Give unrestricted high-protein/high-electrolyte supplements at full targets immediately.','Renal function, fluid, electrolyte content, acute illness and refeeding risk still matter.'),
('Individualize energy and protein with the dietitian, remove unsupported restrictions, and choose tolerable food or supplements matched to current labs and illness.','Stable outpatient protein-restriction advice should not be carried over mechanically into an acutely ill, wasted inpatient. Assess intake and feeding route, not just a product brand.')],2,
'The plan uses an assessed weight and staged intake goals rather than edema-inflated weight alone. Current low potassium/phosphate prompt review of the restrictive diet and binders. Oral intake is supported when safe; if inadequate, the team evaluates enteral support and the reasons it may or may not be suitable.'),
S('Anticipate harm while restoring intake','Why do the low electrolytes and intake history change the plan?',[
('They raise refeeding concern: monitor and replace electrolytes cautiously, review thiamine, and advance feeding with supervision.','Reduced kidney clearance does not eliminate intracellular shifts. Replacement must account for renal function, serial results and any dialysis changes; generic replacement protocols may be unsafe.'),
('CKD prevents refeeding problems, so electrolyte follow-up can wait until discharge.','Low intake and electrolyte depletion still create risk in kidney disease.'),
('Withhold nutrition indefinitely until every electrolyte is normal.','Correction and a carefully supervised feeding plan should be coordinated; indefinite underfeeding does not address the problem.')],0,
'After intake begins, phosphate falls further and edema increases. The team promptly reassesses delivery, replacement, fluid balance and monitoring capability; it does not simply add more supplement or diuretic. The rate of nutritional advancement is reviewed and the level of care adjusted if close monitoring cannot be delivered.'),
S('Translate the plan into food at home','What is the most useful discharge check?',[
('Provide a generic list of forbidden foods and an expensive supplement brand.','That may reproduce the restrictions and affordability barriers that contributed to admission.'),
('Confirm an affordable meal plan, actual intake, medication/binder reconciliation, functional support and dated nutrition/laboratory review.','Use accessible Filipino foods, portions and preparation matched to current needs. Reassess targets as acute illness resolves or dialysis starts.'),
('Treat improved albumin as the only criterion for success.','Function, intake, tissue trajectory and clinical recovery require follow-up even when albumin changes slowly.')],1,
'The family explains the revised portions and which restrictions were relaxed for now. The plan names who reviews potassium, phosphate, weight/fluid and intake, and what to do if eating falls again. A supplement is used only if its composition, cost and actual use fit the plan.')],
'reasoning':'Edema, inflammation and low albumin can obscure substantial nutritional deterioration. The task is to improve actual intake safely while treating the illness, rather than choose between a rigid renal diet and indiscriminate supplementation.',
'evidence':'ESPEN 2024 kidney-disease nutrition guidance supports structured assessment, individualized nutrition during hospitalization and electrolyte monitoring for refeeding risk. KDIGO 2024 addresses nutrition and avoidance of inappropriate restriction in unstable or undernourished patients. These do not establish one protein or calorie target for every admitted CKD patient.',
'judgment':'Energy/protein goals, weight used, feeding route, electrolyte replacement and advancement rate depend on acute illness, catabolism, renal function, dialysis and serial response.',
'reconsider':'Worsening hypophosphatemia, arrhythmia, weakness, fluid overload, aspiration risk or failure to meet intake needs requires prompt review of feeding and care setting.',
'pearl':'A kidney-safe diet must still feed the patient.',
'sources':['nutrition','ckd'],'links':['nutrition-screen','nutrition-guide','nutrition-rx','nutrition-food'],
'handover':'Document actual intake, weight/tissue and functional changes, acute illness, refeeding risk, current electrolytes, feeding goals and the responsible dietitian/clinician.'
},
{
'slug':'ckd-pneumonia-heart-failure','title':'Pneumonia plus heart failure: creatinine rises while breathing improves',
'topic':'Cardiorenal & infection','skill':'Judge decongestion against perfusion, infection and kidney-function trajectory.',
'roles':['Trainee','Nephrologist'],
'context':'Joint medical and nephrology ward rounds · pneumonia with acute decompensated heart failure',
'opening':'A 64-year-old man with diabetic CKD G3b, baseline creatinine 1.8 mg/dL, and heart failure with an ejection fraction of 30% is admitted with fever, productive cough and orthopnea. Pressure is 148/86 mmHg, oxygen saturation 88% on room air, jugular venous pressure is elevated, and legs are edematous. Chest imaging shows a focal right-lower-zone infiltrate with bilateral interstitial congestion. Weight is 4 kg above his recent clinic value. He has received antibiotics and intravenous loop diuretics. On day two oxygen need has fallen from 6 to 2 L/min, net balance is minus 2 L, weight is down 1.7 kg, pressure is 126/74 mmHg and he is warm and alert. Creatinine has risen to 2.3 mg/dL. The primary team asks whether diuretics should be stopped and saline started to protect the kidneys.',
'stages':[
S('Name the current phenotype','What should determine the next order?',[
('Give saline solely because creatinine increased by 0.5 mg/dL.','A creatinine change needs evaluation, but it does not prove depletion or establish that saline will help.'),
('Continue fluid removal at the same intensity until the original 4-kg gain has disappeared, without reassessment.','The goal and tolerability can change during treatment; a scale difference is not an unconditional prescription.'),
('Reassess residual congestion, perfusion, urine response, infection course and exposures before deciding whether to continue or modify decongestion.','Improving oxygenation and preserved perfusion support reassessment rather than an automatic reversal. Persistent infection and alternative AKI mechanisms remain relevant.')],2,
'He still has elevated jugular venous pressure and bibasal congestion, without orthostasis or cool extremities. Urine output is 1.6 L/day. Potassium is 4.3 mmol/L and bicarbonate 23 mmol/L. He has no new NSAID exposure or obstruction. A trained ultrasound assessment is integrated with the examination rather than used as a solitary volume verdict.'),
S('Interpret the renal change','Which conclusion is best supported?',[
('The creatinine rise may accompany effective decongestion, but ongoing injury cannot be excluded; follow the joint trajectory.','The improvement in congestion/perfusion is clinically important. Serial kidney function, urine output and examination determine whether this remains a tolerated course.'),
('This proves harmless functional AKI and no further renal monitoring is needed.','A favorable respiratory response does not exclude another injury or future deterioration.'),
('The rise establishes a need for dialysis despite improving respiratory status and acceptable current electrolytes.','Dialysis need is determined by the overall clinical problem and response, not this creatinine increment alone.')],0,
'The consultant adjusts the diuretic plan to residual congestion and reviews antibiotic dosing against the changing renal function. Fever and inflammatory signs are followed separately. No fixed creatinine-rise percentage is used as permission to continue all treatment regardless of physiology.'),
S('Recognize a different next-day course','Suppose pressure then falls to 82/48 mmHg, urine output drops and oxygen need rises. What now?',[
('Continue yesterday’s strategy because it improved breathing before.','New instability invalidates an unexamined carry-forward order.'),
('Urgently reassess for sepsis, low-output failure, arrhythmia and other causes, and escalate monitored care while individualizing fluids and vasoactive/renal support.','The same patient can change phenotype. Infection and cardiogenic mechanisms may coexist; neither a blind fluid bolus nor reflex further diuresis is a complete shock plan.'),
('Use one vena cava diameter to choose the entire shock treatment.','A single measurement cannot resolve mixed shock or determine fluid responsiveness in all circumstances.')],1,
'This branch requires direct senior bedside review, repeated perfusion and respiratory assessment and a care setting able to deliver the necessary support. The team revisits cultures, imaging, cardiac findings and medication effects. Dialysis is reconsidered if complications become refractory; it is not withheld because the previous day’s potassium was normal.'),
S('Return to the recovering branch','If he instead remains stable and reaches clinical euvolemia, what makes discharge safer?',[
('Stop every heart-failure medicine permanently because there was an inpatient creatinine rise.','The long-term indications require individualized review rather than automatic permanent discontinuation.'),
('Resume the complete prior regimen without checking intake, pressure, potassium or laboratory access.','Recovery, dose changes and monitoring feasibility must be reconciled.'),
('Reconcile antibiotic completion and cardiorenal medicines, test the oral diuretic plan, and confirm weight/symptom and laboratory follow-up.','Specify restart plans for any temporary holds, an accessible result-review route, and how to respond to recurrent breathlessness, fever or poor intake.')],2,
'The stable discharge pathway records residual symptoms, weight and kidney-function trajectory, actual oral response, medication changes and the named reviewer. The shock branch and recovering branch are alternatives, not simultaneous outcomes in one patient.')],
'reasoning':'Pneumonia and congestion can both cause hypoxemia. Creatinine must be interpreted with the response of the patient, not used as a competing organ-specific goal. New shock changes the decision completely; the earlier response does not justify persisting blindly.',
'evidence':'ESC heart-failure guidance supports integrated congestion, perfusion and treatment-response assessment. KDIGO CKD guidance supports medication review and clinical-context-based decisions. Neither guarantees that a creatinine rise during diuresis is benign.',
'judgment':'The removal goal, antibiotic regimen, shock treatment, medication holds/restarts and need for renal support require repeated bedside assessment and current local protocols.',
'reconsider':'Hypotension, cool extremities, oliguria, rising lactate, worsening oxygenation, recurrent fever or dangerous electrolytes requires urgent diagnostic and treatment reassessment.',
'pearl':'Follow the patient’s congestion and perfusion alongside the creatinine—and change the plan when the physiology changes.',
'sources':['heart-failure','heart-failure-current','ckd'],'links':['heart-guide','pocus','furosemide','loop-response','ckm-jc'],
'handover':'State the residual congestion and perfusion, infection response, fluid/urine and creatinine trends, actual medicines delivered, and the findings that would change the plan.'
}
]

for case in EXTRA_CASES:
    case["published"] = '2026-12-06T14:06:35+08:00'
