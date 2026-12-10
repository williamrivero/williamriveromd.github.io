"""Fictional Philippine inpatient and dialysis rounds. No real patient data."""
def S(title, question, options, best, reveal):
    return (title, question, options, best, reveal)

CASES = [
{
'slug':'creatinine-after-losartan','title':'AKI after a prescription change: the drug, the illness, or both?',
'topic':'AKI & medication stewardship','skill':'Separate a hemodynamic change from evolving injury, then plan a safe restart.',
'roles':['Trainee','Nephrologist'],
'opening':'Monday medical-ward rounds in a provincial hospital: a referral for acute kidney injury (AKI). A 59-year-old woman with type 2 diabetes, albuminuric chronic kidney disease (CKD), and heart failure with an ejection fraction of 35% was admitted overnight after three days of watery diarrhea and poor intake. Creatinine had been 1.6–1.8 mg/dL for six months. Losartan was increased from 50 to 100 mg daily two weeks ago; dapagliflozin 10 mg daily and furosemide 40 mg daily were continued. She took mefenamic acid, a nonsteroidal anti-inflammatory drug (NSAID), for body aches. Admission findings: blood pressure 96/58 mmHg, pulse 94/min, oxygen saturation 97% on room air, no elevated jugular venous pressure or crackles, trace ankle edema, weight 2 kg below her usual clinic weight, and urine output 180 mL over eight hours at 60 kg. Creatinine is 2.9 mg/dL, potassium 5.8 mmol/L, bicarbonate 18 mmol/L, and glucose 166 mg/dL. The electrocardiogram (ECG) has no new hyperkalemic changes. The referral asks whether losartan should be stopped permanently.',
'stages':[
S('The first bedside plan','Which approach best addresses the immediate problem?',[
('Continue the cardiorenal drugs and repeat creatinine tomorrow; a post-treatment dip is expected.','The hypotension, oliguria, gastrointestinal losses, and magnitude of change are not adequately explained by a routine initiation dip.'),
('Treat probable volume depletion with closely reassessed fluid replacement; stop the NSAID and temporarily withhold medicines made unsafe by this illness.','This addresses current physiology while checking potassium, perfusion, urine output, and the heart-failure risk. Temporary withholding needs an explicit review and restart plan.'),
('Escalate intravenous diuretics because ankle edema and known heart failure imply congestion.','Trace edema does not outweigh the weight loss, low pressure, clear lungs, and fluid-loss history; establish the present hemodynamic phenotype first.')],1,
'The team gives cautious isotonic crystalloid with repeated lung and perfusion assessment, stops mefenamic acid, and temporarily holds losartan, dapagliflozin, and furosemide. Potassium is promptly rechecked and managed under the hospital protocol. Blood ketones are not elevated, lactate is 1.3 mmol/L, urinalysis shows protein without an active sediment, and ultrasound excludes retention or hydronephrosis. These results support the working diagnosis without proving that tubular injury is absent.'),
S('Interpret an attractive number','A spot urine taken after a diuretic dose has a fractional excretion of sodium of 2.2%. What weight should this carry?',[
('Treat it as evidence of intrinsic injury and abandon further perfusion assessment.','Diuretic exposure and CKD reduce the discriminatory value of a standalone fractional sodium excretion.'),
('Replace it with fractional urea excretion and let that result determine all further fluid treatment.','Fractional urea excretion also has failure modes. Changing the index does not remove the need to integrate the examination and trajectory.'),
('Document specimen timing and interpret it alongside sediment, medication exposure, and response to treatment.','The timing and context determine whether the number can help. Neither index reliably divides every mixed AKI into two clean categories.')],2,
'By the next morning blood pressure is 116/68 mmHg, urine output is 900 mL over 24 hours, creatinine is 2.4 mg/dL, potassium 4.9 mmol/L, and bicarbonate 21 mmol/L. She is eating again, without new crackles or oxygen requirement. Diarrhea has stopped. Improvement after correction of losses strengthens a hemodynamic component; residual injury remains possible.'),
S('Restore protection without recreating the insult','What should the consultant write about the withheld medicines?',[
('Reassess each indication and restart suitable therapy in a deliberate sequence once stable, with follow-up testing.','Her albuminuria and heart failure still matter. Stable perfusion, intake, potassium, and a practical testing route should guide reintroduction; all medicines need not restart together.'),
('Resume the entire preadmission list at full doses on the discharge morning.','That recreates a complex regimen before tolerability and monitoring are established, and misses the recent dose escalation.'),
('Discharge without the cardiorenal medicines and let the next physician decide whether to revisit them.','An unspecified hold can become permanent loss of beneficial treatment. Name the responsible clinician and criteria for review.')],0,
'At 48 hours creatinine is 2.0 mg/dL and potassium 4.7 mmol/L. The team agrees on a lower-dose losartan restart when clinically appropriate, a separate dapagliflozin review after recovery, and a diuretic plan based on congestion. The dates and actual doses are documented. No fixed restart day is promised for every patient.'),
S('The discharge barrier','She can afford only one return trip this week. What makes discharge safer?',[
('Require the original frequent clinic schedule without discussing transport.','An inaccessible monitoring plan is not a completed safety plan.'),
('Confirm an achievable laboratory and review arrangement, reconcile what she will actually take, and use teach-back for illness instructions.','A nearby laboratory with an agreed result-review contact may be feasible. If essential monitoring cannot be arranged, revise the regimen or discharge plan rather than assume it will happen.'),
('Ask her to restart or stop tablets according to how her legs look.','Edema alone is an unreliable guide to perfusion, potassium, or medication safety.')],1,
'The discharge summary lists baseline, peak, and discharge creatinine; current doses; medicines still on hold; the clinician responsible for restarting them; the agreed creatinine/potassium test; and red flags for urgent return. Recovery and residual CKD are reassessed after discharge, including at the three-month AKI follow-up window.')],
'reasoning':'This is a mixed-exposure acute kidney injury (AKI), not a one-drug causality exercise. Gastrointestinal losses, a diuretic, renin–angiotensin blockade, and a nonsteroidal anti-inflammatory drug (NSAID) act on a vulnerable circulation. Heart failure makes indiscriminate fluid replacement hazardous, but does not prove current congestion. The response supports a hemodynamic contribution; it does not identify one exclusive mechanism.',
'evidence':'KDIGO 2024 supports reassessing substantial creatinine changes and medicine tolerability. KDIGO AKI guidance supports reassessment after an AKI episode, including at three months. Neither provides a universal sequence for restarting this patient’s medicines.',
'judgment':'Fluid increments, potassium treatment, monitoring frequency, and restart order depend on the repeated bedside assessment. A favorable creatinine trend must be read alongside perfusion and pulmonary findings.',
'reconsider':'Persistent oliguria, recurrent hyperkalemia, pulmonary edema, a newly active sediment, or failure of creatinine to improve would broaden the differential and may change the level of care.',
'pearl':'A temporary hold is a treatment decision only when its reassessment and restart are also planned.',
'sources':['ckd','aki'],'links':['prescriber','urine','losartan','dapagliflozin','aki-guide'],
'context':'Provincial medical ward · emergency admission followed by discharge planning',
'handover':'State the competing hemodynamic and injury mechanisms, current potassium and urine output, response to treatment, and exactly who owns medication reintroduction.'
},
{
'slug':'edema-and-effective-volume','title':'Still congested, but hypotensive on dialysis: change the target or the prescription?',
'topic':'Hemodialysis & volume','skill':'Reconcile pulmonary congestion, dialysis tolerance, and an achievable fluid-removal plan.',
'roles':['Trainee','Nephrologist'],
'opening':'Tuesday morning dialysis rounds. A 52-year-old woman receives maintenance hemodialysis three times weekly through a functioning fistula. Her recorded target weight is 50 kg; urine output is less than 100 mL/day. She weighs 54 kg before dialysis after the long interval, with orthopnea, bibasal crackles, blood pressure 166/92 mmHg, and oxygen saturation 92% on room air. A recent echocardiogram showed an ejection fraction of 35%. The order is to remove 4 L over four hours. Seventy-five minutes later she develops nausea and cramps; pressure falls to 82/48 mmHg, with 1.3 L removed. Ultrafiltration is stopped, a small saline bolus is given, and the medical officer calls. Similar episodes have shortened her last three sessions. Staff suggest raising her target weight because she “cannot tolerate being dry.”',
'stages':[
S('Stabilize and discriminate','After stopping ultrafiltration, what assessment is most useful?',[
('Increase target weight immediately because hypotension proves that the old target is too low.','The episode may reflect a mismatch between removal rate and vascular refill even while extracellular excess remains.'),
('Exclude dangerous alternative causes, reassess perfusion and congestion, and review the treatment record.','Check rhythm, chest symptoms, glucose, bleeding, fever, access/circuit events, and the actual removal and saline delivered. Do not label every pressure drop as routine.'),
('Continue the original removal target after the saline because predialysis weight proves that 4 L must leave today.','The weight excess matters, but does not establish that this rate and duration are tolerable now.')],1,
'Pressure recovers to 112/66 mmHg; she is alert, glucose is normal, and ECG shows no acute ischemic change or new arrhythmia. There is no fever, bleeding, or circuit concern. Jugular venous pressure remains elevated; crackles and oxygen need persist. A trained bedside ultrasound examination shows diffuse bilateral B-lines consistent with the overall congested picture; the finding alone does not establish the cause of hypotension.'),
S('Do the prescription arithmetic','How should the original 4-L, four-hour order be interpreted?',[
('At 50 kg it is approximately 20 mL/kg/hour, before accounting for intake and rescue saline; the rate and session plan need review.','This calculation makes the circulatory burden visible. It is not a universal safe/unsafe cutoff or an instruction to leave her chronically overloaded.'),
('It is acceptable because four hours is a standard session length.','A standard duration does not make every fluid-removal prescription appropriate for every body size and cardiac reserve.'),
('Only the total liters matter; extending treatment would not change the circulatory burden.','More time or an additional treatment can spread removal, though availability and the patient’s stability determine what is feasible.')],0,
'The nurse confirms she took morning antihypertensives immediately before arrival, often eats during treatment, and has recently lost appetite and muscle. One session was shortened for transport home. The current target may need reassessment after weight loss, while the immediate removal rate is also poorly tolerated. These are overlapping issues, not mutually exclusive diagnoses.'),
S('Choose a feasible revised course','She remains oxygen-dependent after recovery. Which plan best addresses both risks?',[
('Raise the target by 2 kg and keep the same four-hour schedule indefinitely.','That may reduce episodes by accepting persistent excess without resolving the pulmonary findings or reassessing body composition.'),
('Complete the remaining removal aggressively, using repeated saline boluses whenever pressure falls.','Repeated rescue fluid can undermine the goal and expose her to recurrent ischemic stress.'),
('Arrange a slower, reassessed removal strategy using more time or an additional treatment, with hospital care if needed for persistent instability.','Clarify the oxygen requirement, monitoring, session availability, transport, medication timing, and revised target-weight assessment. A unit without the needed capability should arrange transfer.')],2,
'The receiving hospital can provide monitored treatment and an additional session. The team specifies the net fluid goal after subtracting rescue-fluid effects, reassesses during treatment, and reviews the target weight over subsequent sessions. Oxygen need improves in this fictional course; no single final weight is declared correct from one episode.'),
S('Prevent the same call next week','Which follow-up is most likely to change the pattern?',[
('Audit delivered treatment time, weight trajectories, symptoms, intake, pressure events, and medication timing with the patient and unit.','The prescribed schedule is not always the delivered schedule. Address transport and fluid/salt intake without assuming deliberate nonadherence.'),
('Withhold every antihypertensive before every future session by default.','Medication timing should be individualized; a blanket rule can worsen interdialytic hypertension and does not fix an excessive removal requirement.'),
('Use a single ultrasound measurement to set target weight for the next month.','Imaging can support serial clinical assessment, but cannot replace trajectory, tolerance, or nutrition review.')],0,
'The unit records actual hours, saline, net ultrafiltration, symptom timing, and post-treatment status. A workable transport arrangement and a reviewed prescription are confirmed before she resumes outpatient dialysis. The next review asks whether congestion improved without recurrent symptomatic hypotension.')],
'reasoning':'Intradialytic hypotension and excess extracellular fluid can coexist. The problem includes removal rate, cardiac reserve, vascular refill, medication timing, shortened treatments, and changing tissue mass. Raising target weight can sometimes be appropriate, but should not become the automatic response to a pressure nadir.',
'evidence':'UK Kidney Association hemodialysis guidance supports regular volume and tolerance assessment, avoiding excessive removal rates, and considering longer or additional treatments and staged target-weight achievement. The arithmetic here describes the proposed prescription rather than a validated patient-specific safety boundary.',
'judgment':'The exact removal goal, additional session, drug timing, and use of ultrasound require serial examination and knowledge of the unit’s capabilities. Persistent hypoxemia warrants an appropriate level of care, not just a rewritten outpatient weight.',
'reconsider':'Fever or rigors, chest pain, an arrhythmia, persistent shock, unexplained hypoxemia, or access/circuit problems require a fresh diagnosis and urgent escalation.',
'pearl':'Being fluid overloaded does not mean being able to tolerate any rate of fluid removal.',
'sources':['hd-fluid'],'links':['hd-volume','pocus','uf','dialysis-prescription','atlas'],
'context':'Maintenance dialysis unit · recurrent shortened sessions and limited extra slots',
'handover':'Include oxygen requirement, pressure recovery, actual net removal and rescue fluid, the rate calculation, and the accepted location and timing of the next treatment.'
},
{
'slug':'diabetes-and-an-active-sediment','title':'Diabetes, a foot infection, and rapidly worsening kidney function',
'topic':'Glomerular disease & infection','skill':'Keep infection-related disease and urgent immune disease in the same differential.',
'roles':['Trainee','Nephrologist'],
'opening':'Medical-ward referral in a regional hospital. A 61-year-old man with 15 years of type 2 diabetes and documented retinopathy is admitted with a draining foot ulcer and fever. Creatinine was 1.4 mg/dL three months ago, 2.2 on admission, and 3.1 on hospital day three. Blood pressure is 154/86 mmHg, urine output 600 mL/day, potassium 5.2 mmol/L, bicarbonate 19 mmol/L, hemoglobin 8.6 g/dL, and platelets 118 × 10⁹/L. Urine protein-to-creatinine ratio is 3.8 g/g; microscopy reports dysmorphic red cells and red cell casts. Ultrasound shows normal-sized kidneys without obstruction. He received fluids, antibiotics, and one contrast-enhanced foot study. The ward list reads “diabetic nephropathy plus contrast AKI.”',
'stages':[
S('Build a problem representation','Which formulation best captures the unanswered problem?',[
('Long-standing diabetes with retinopathy makes additional glomerular disease unlikely enough to defer workup.','Retinopathy supports diabetic microvascular disease, but does not explain away a rapid creatinine rise and an active sediment.'),
('Contrast exposure identifies the cause of the entire renal deterioration.','Exposure and deterioration can coexist without establishing exclusive causation; the urine findings require their own explanation.'),
('AKI with a nephritic sediment and heavy proteinuria during active infection, possibly superimposed on diabetic CKD.','This preserves multiple mechanisms: infection-related glomerular disease, tubular injury from illness, and an immune process that may require a different treatment.')],2,
'Two blood-culture sets grow methicillin-sensitive Staphylococcus aureus. Complement C3 is reduced and C4 is normal. Source-control assessment is ongoing. Repeat microscopy confirms casts. He has no hemoptysis, hypoxemia, rash, or focal neurologic deficit. Infection-related glomerulonephritis is plausible; the pattern does not establish tissue diagnosis or exclude another process.'),
S('Choose the next consequential action','What should proceed now while the diagnosis is clarified?',[
('Continue targeted infection treatment and source control while urgently evaluating the renal differential, including biopsy suitability.','Infection and the renal workup should proceed together. Review cultures, examination, selected serologies, medication dosing, and whether tissue would alter management.'),
('Start pulse glucocorticoids immediately because red cell casts establish an immune process requiring suppression.','Casts localize the problem but do not distinguish infection-related disease from other glomerulonephritides; active bacteremia materially changes the risk.'),
('Complete the entire antibiotic course before repeating renal assessment or considering biopsy.','A worsening renal course cannot be left unassessed for weeks simply because infection is being treated.')],0,
'After source control and targeted antibiotics, he is afebrile and repeat blood cultures are clearing, but creatinine rises to 3.8 mg/dL over the next 48 hours. Antinuclear antibody, anti-glomerular-basement-membrane (anti-GBM), and myeloperoxidase/proteinase-3 antineutrophil cytoplasmic antibody (MPO/PR3-ANCA) tests are sent with the clinical question documented. The results will not be available today. An echocardiogram and further infection evaluation are coordinated with the primary team when clinically indicated.'),
S('Turn “needs biopsy” into an actionable plan','A biopsy service is available only at a receiving center. What must the referral contain?',[
('A request for biopsy with no timing or risk discussion; the receiving unit can reconstruct the details.','A procedure label alone omits the renal trajectory, infection status, and decisions the result is meant to inform.'),
('The treatment question, urgency, infection and culture status, blood pressure, blood count/coagulation review, antithrombotics, and transfer arrangements.','A platelet count of 118 and anemia prompt assessment; they do not by themselves settle safety. Check local procedural criteria, consent, and capacity to manage bleeding.'),
('Cancel tissue assessment because bacteremia proves the kidney lesion and determines all subsequent therapy.','Culture identifies an organism in blood, not the renal histologic pattern or all concurrent disease.')],1,
'The accepting nephrologist discusses biopsy timing and procedural optimization with the team. The case ends before pathology: the decision being tested is safe, timely diagnostic escalation. A biopsy result is not invented to reward one earlier guess.'),
S('Recognize when the tempo changes','Before transfer he develops new hypoxemia and blood-streaked sputum. What now?',[
('Attribute this to fluid alone because infection-related disease is already the leading diagnosis.','Pulmonary edema, infection, hemorrhage, and other causes must be reconsidered; the new findings change the risk.'),
('Wait for all serologies and pathology before changing the level of care.','A potentially organ-threatening deterioration needs immediate stabilization and specialist assessment.'),
('Escalate immediately and reassess for pulmonary–renal disease as well as edema and infection; do not make biopsy a universal treatment-delay rule.','If rapidly progressive vasculitis becomes strongly supported, urgent specialist-directed treatment may need to precede tissue confirmation. That decision must account for the active infection and available evidence.')],2,
'The team arranges monitored emergency assessment and direct consultant communication. Oxygenation, imaging, hemoglobin trend, volume status, microbiology, and pending immune tests are reviewed together. The new syndrome is not automatically labeled vasculitis, but the earlier working diagnosis is actively reopened.')],
'reasoning':'The challenging task is not noticing an abnormal sediment. It is deciding how far the evidence supports an infection-related lesion, when tissue will change treatment, and when a new pulmonary syndrome makes waiting unsafe. Diabetes, tubular injury, and a glomerular process may coexist.',
'evidence':'ADA 2026 identifies rapid decline and active sediment as reasons to consider additional disease. KDIGO glomerular guidance supports selective biopsy in suspected infection-related disease. KDIGO ANCA guidance allows treatment before biopsy in an appropriate, rapidly deteriorating presentation with supporting serology; it is not permission to immunosuppress every patient with casts.',
'judgment':'The biopsy risk assessment, serologic panel, infection evaluation, and treatment timing are individualized. No steroid, plasma exchange, or disease-specific regimen follows from the vignette alone.',
'reconsider':'Pulmonary symptoms, rising potassium, oliguria, encephalopathy, or an accelerating creatinine trajectory increase urgency even before a definitive diagnosis is available.',
'pearl':'A working diagnosis should direct the next test without preventing you from recognizing the next emergency.',
'sources':['ada','glomerular','anca'],'links':['diabetes-mismatch','nephritic','biopsy','cefazolin','infection-gn'],
'context':'Regional medical ward · active infection and interhospital biopsy referral',
'handover':'Transmit the creatinine timeline, confirmed sediment, complement and culture findings, infection treatment, biopsy risks, and any new pulmonary findings.'
},
{
'slug':'hyponatremia-before-the-label','title':'Sodium 116, hypokalemia, and a sudden water diuresis',
'topic':'Sodium & water','skill':'Recognize when correcting the cause makes the sodium trajectory dangerous.',
'roles':['Trainee','Nephrologist'],
'opening':'Evening ward rounds after an emergency admission. A 72-year-old woman weighing 42 kg has five days of nausea, little solid food, and mostly water and thin rice porridge. Hydrochlorothiazide 25 mg daily was added ten days ago. She is tired but oriented, with no seizure, persistent vomiting, focal deficit, or reduced consciousness. Blood pressure is 104/64 mmHg supine and 86/54 standing with dizziness. Sodium is 116 mmol/L, potassium 2.7 mmol/L, glucose 112 mg/dL, creatinine 1.0 mg/dL, and measured serum osmolality 246 mOsm/kg. The last sodium, six months earlier, was 137 mmol/L. The admitting note proposes syndrome of inappropriate antidiuresis (SIAD) because urine osmolality is 480 mOsm/kg and urine sodium 62 mmol/L.',
'stages':[
S('What does the pattern actually establish?','Which interpretation is best supported?',[
('The urine confirms SIAD, so strict fluid restriction is the complete initial plan.','Recent thiazide exposure, low intake, and orthostasis undermine that conclusion; urine sodium is not a direct volume meter.'),
('This is hypotonic hyponatremia of uncertain duration, likely multifactorial, requiring monitored management and medication review.','Tonicity is established, but the cause remains mixed. Stop the thiazide, assess symptoms and perfusion, and consider endocrine causes when appropriate.'),
('Because she is oriented, observation without serial sodium testing is sufficient.','Profound hyponatremia with hypokalemia and poor nutrition can evolve rapidly during treatment even without severe initial neurologic symptoms.')],1,
'The treating team stops the thiazide, arranges a monitored setting, begins careful potassium replacement and clinically indicated volume treatment, and sets a conservative correction plan. Sodium and urine output are followed serially. Her unknown duration and nutritional risk matter more than assuming that all five symptomatic days represent acute-onset hyponatremia.'),
S('Read the six-hour chart','At six hours, what finding deserves the most attention?',[
('Sodium is now 122 mmol/L, potassium 3.2 mmol/L, and urine output has increased to 250–300 mL/hour.','A 6-mmol/L rise plus brisk new diuresis signals a trajectory that may overshoot. Potassium replacement also contributes to effective correction.'),
('Blood pressure has improved to 118/70 mmHg.','This supports improved perfusion but does not establish that the sodium correction remains safe.'),
('The original urine osmolality was high, making a subsequent water diuresis improbable.','Urine handling changes when volume stimuli and drug effects resolve; an initial sample is not a fixed property of the patient.')],0,
'Repeat urine osmolality is now 95 mOsm/kg. The current infusion order still reflects the admission assessment. The ward normally measures electrolytes twice daily, and the next routine sample would be the following morning. The change in water excretion makes that routine schedule inadequate.'),
S('Respond to the trajectory','What is the most appropriate next action?',[
('Continue the same orders until the laboratory upper correction limit is crossed.','A limit is a ceiling, not a target. Waiting ignores a rapid trajectory and ongoing electrolyte-free water loss.'),
('Stop all monitoring once the infusion is stopped; the sodium will then stop rising.','A water diuresis can continue to raise sodium after sodium-containing fluid is discontinued.'),
('Urgently reassess active therapy and obtain closer sodium/urine monitoring, with specialist-directed prevention or reversal of excess correction when indicated.','Review all fluid and potassium inputs. A plan may require desmopressin and/or electrolyte-free water, but its selection and dosing require the current trajectory and monitored supervision.')],2,
'The team adopts a high-risk correction ceiling no greater than 8 mmol/L in 24 hours, aiming below it, and reviews the cumulative change from the pretreatment baseline. If the ward cannot deliver the required checks and rescue therapy, transfer to a capable monitored unit is arranged rather than accepting an overnight blind interval.'),
S('Make the overnight handover safe','What must the covering physician receive?',[
('Only the latest sodium, because the prior values are in the chart.','Safe correction assessment depends on the cumulative rise and elapsed time, not one isolated value.'),
('Timed sodium values, urine output, potassium replacement, current fluids, correction goals/limits, and explicit escalation and rescue instructions.','Name who reviews each result and what change requires immediate contact; include monitoring after active correction has stopped.'),
('An instruction to continue the same plan unless a seizure occurs.','Osmotic injury prevention requires acting on the trajectory before a late neurologic event.')],1,
'The handover states 116 at baseline and 122 at six hours, the onset of dilute polyuria, all treatment changes, and the next check and responsible clinician. This case does not supply a universal infusion order: its endpoint is recognition and management of changing risk.')],
'reasoning':'The main risk changes during the admission. Initial impaired water excretion can become brisk aquaresis after treatment of the cause. Hypokalemia, low nutritional intake, uncertain duration, and a substantial early rise make a static sodium formula or a twice-daily blood draw unsafe as the whole plan.',
'evidence':'European guidance addresses paired diagnostic samples, monitoring, and response to rapid correction. The 2022 endocrine review describes tighter limits in patients at higher risk of osmotic demyelination. The 8-mmol/L ceiling selected here reflects this high-risk scenario; it is not the treatment target.',
'judgment':'Symptom attribution, fluid treatment, potassium replacement, and any desmopressin or relowering strategy require bedside supervision and repeated results. Severe neurologic symptoms would require immediate emergency treatment, not completion of this diagnostic sequence.',
'reconsider':'New neurologic symptoms, faster sodium rise, continued high urine output, hypoglycemia, or inability to obtain timely repeat tests changes the urgency and required care setting.',
'pearl':'The sodium that is improving can become the sodium that is correcting too fast.',
'sources':['sodium','sodium-review'],'links':['sodium','sodium-tool','urine','desmopressin'],
'context':'Evening medical ward · limited overnight electrolyte testing',
'handover':'Give the timed trajectory and water balance, not just the latest sodium. Specify the next sample, result reviewer, and what triggers rescue or transfer.'
},
{
'slug':'the-prescription-the-patient-cannot-obtain','title':'Missed dialysis, potassium 7.1, and no confirmed receiving slot',
'topic':'Dialysis emergencies & access','skill':'Stabilize now, secure definitive removal, and prevent the next missed treatment.',
'roles':['Trainee','Nephrologist'],
'opening':'A 46-year-old maintenance hemodialysis patient arrives at a district emergency department on Sunday night after missing two sessions. Flooding interrupted transport; the family could not afford an alternative trip. His fistula has a palpable thrill. Weight is 65 kg versus a usual post-dialysis weight of 60 kg. He is breathless, blood pressure is 184/104 mmHg, respiratory rate 28/min, and oxygen saturation 89% on room air. Potassium is 7.1 mmol/L on a nonhemolyzed specimen, bicarbonate 15 mmol/L, glucose 108 mg/dL, and blood urea nitrogen 116 mg/dL. ECG shows broad QRS complexes and peaked T waves. The hospital has oxygen, monitoring, intravenous calcium and insulin/glucose, but no dialysis overnight. A nearby center’s receptionist says “call again in the morning.”',
'stages':[
S('The first minutes','Which action best matches the immediate threat?',[
('Wait for the receiving dialysis slot before starting potassium treatment.','Toxic ECG changes require immediate treatment while definitive care is being arranged.'),
('Give an oral potassium binder and repeat testing at the next regular dialysis session.','This does not provide an adequate emergency response to electrical toxicity and pulmonary compromise.'),
('Begin monitored emergency hyperkalemia and respiratory care now, including intravenous calcium for ECG toxicity, while arranging urgent dialysis.','Use the local emergency protocol for intracellular shifting and glucose surveillance. Calcium stabilizes myocardium; it does not remove potassium.')],2,
'After initial treatment the QRS narrows. He remains oxygen-dependent with crackles. Potassium at the planned early reassessment is 5.9 mmol/L. He is nearly anuric. The family asks whether the improved ECG means they can wait until his usual Tuesday session.'),
S('Interpret the early response','What does that improvement permit you to conclude?',[
('The immediate electrical risk has improved, but definitive potassium removal and monitoring remain necessary.','Shifting treatment is temporary, rebound is possible, and the volume problem remains. Repeat ECG, potassium, and glucose surveillance should follow the protocol.'),
('A normalizing ECG excludes further serious hyperkalemia during transfer.','ECG appearance cannot guarantee a safe potassium concentration or protect against rebound.'),
('The lower potassium removes the need to communicate the original ECG findings to the receiving team.','The original value, toxicity, timed treatment, and response are essential for subsequent decisions.')],0,
'The referring physician speaks directly to a receiving nephrologist and emergency team. They confirm an available monitored bed and dialysis capability, rather than relying on an unverified outpatient slot. Oxygen, monitored transport, treatment documentation, and a plan for deterioration en route are arranged according to local capacity.'),
S('Define the dialysis task','Which prescription discussion should accompany the referral?',[
('Ask for maximum potassium and fluid removal in the shortest possible session.','Both rapid electrolyte shifts and aggressive ultrafiltration can create new risks, particularly with cardiac compromise and a prolonged treatment gap.'),
('Address potassium clearance, fluid removal, hemodynamic tolerance, and post-treatment reassessment as separate but linked goals.','The treating nephrologist individualizes dialysate potassium, treatment duration and intensity, removal goal, and any further session. Provide actual weight and all interim fluid and drug inputs.'),
('Request fluid removal alone because the emergency medicines have already treated the potassium.','Intracellular shifting is not definitive removal. Dialysis planning still needs to address potassium and other accumulated solutes.')],1,
'The receiving team selects monitored dialysis and plans post-treatment potassium review for rebound. Glucose surveillance continues after insulin treatment because kidney failure increases concern for delayed hypoglycemia. The fistula is assessed before use; a palpable thrill alone is not a complete functional access assessment.'),
S('Prevent recurrence without blaming the patient','At discharge, what constitutes a completed access plan?',[
('Document “noncompliance” and restore the original schedule without further discussion.','That label does not address transport interruption, cost, or how the patient obtains urgent help.'),
('Provide a list of centers and assume one will accept him.','A listing is a starting point, not confirmation of availability, acceptance, or funding.'),
('Confirm the next treatment with the unit, identify a feasible backup route, and give clear missed-session and illness contacts.','Review medications, potassium sources and salt substitutes, actual costs, transport, and social-service referral. Verify benefits and supply rather than promising coverage.')],2,
'The discharge record names the accepting outpatient unit, next session, transport arrangement, backup contact, and unresolved financial referrals. It includes the actual discharge medicine list. The family repeats back that breathlessness or a missed treatment with concerning symptoms requires urgent assessment rather than waiting for an appointment.')],
'reasoning':'The error would be to treat a temporary laboratory improvement as resolution of the emergency. Electrical toxicity, extracellular overload, and a service-access failure all need attention. A clinically correct prescription is insufficient without an accepted destination and a safe bridge to treatment.',
'evidence':'The July 2026 UK Kidney Association hyperkalemia guidance supports urgent management of severe hyperkalemia, calcium for ECG toxicity, dialysis in maintenance patients with severe hyperkalemia, and continued biochemical and glucose surveillance. Local resources determine how these principles are delivered, not whether urgent care is needed.',
'judgment':'The dialysis prescription, respiratory support, transfer capability, and monitoring intervals require an individualized emergency plan. No particular Philippine benefit, ambulance capability, or dialysis slot is presumed available.',
'reconsider':'Recurrent QRS widening, bradycardia, worsening oxygenation, chest pain, altered mentation, hypoglycemia, or transfer delay requires immediate reassessment and escalation.',
'pearl':'A better potassium result is a bridge to definitive care—not a confirmed dialysis slot.',
'sources':['hyperkalemia'],'links':['potassium-guide','emergency','insulin','financial','finder','dialysis-prescription'],
'context':'District emergency department · missed dialysis during transport disruption',
'handover':'Include initial and current ECG/potassium, timed calcium and shifting therapy, glucose monitoring, respiratory status, access assessment, and confirmed receiving arrangements.'
},
{
'slug':'dialysis-planning-versus-starting','title':'eGFR 8 with infection and worsening congestion: when does planning become initiation?',
'topic':'Kidney failure & acute deterioration','skill':'Distinguish advanced CKD, a reversible acute component, and a current dialysis indication.',
'roles':['Trainee','Nephrologist'],
'opening':'Joint medical and nephrology rounds in a provincial hospital. A 68-year-old woman with diabetic chronic kidney disease (CKD) had creatinine 4.6 mg/dL and estimated glomerular filtration rate (eGFR) 10 mL/min/1.73 m² a month ago. She had chosen hemodialysis after counseling, but no access has been created. She is admitted with pneumonia, poor appetite, worsening edema and orthopnea. Blood pressure is 168/90 mmHg, oxygen saturation 91% on room air, jugular venous pressure is elevated, and crackles are bilateral. Current creatinine is 5.2 mg/dL; the reported eGFR is 8. Potassium is 5.3 mmol/L, bicarbonate 18 mmol/L, blood urea nitrogen 98 mg/dL, and urine output 700 mL/day at 58 kg. She is alert and has no pericardial rub. Her son asks whether to wait for antibiotics to work and a fistula to mature.',
'stages':[
S('Separate the questions','What should frame today’s discussion?',[
('The reported eGFR alone proves that immediate catheter dialysis is required.','The estimate describes very low function but is less reliable during a changing creatinine; current complications and trajectory matter.'),
('Assess congestion and other possible kidney-failure complications, treat the infection, and test whether medical management can achieve a safe response.','Determine what is attributable to pneumonia, kidney failure, or both; do not postpone preparation while testing a reversible component.'),
('Because she makes 700 mL of urine, dialysis can be deferred until she becomes anuric.','Residual urine does not prove adequate sodium, water, potassium, or solute handling.')],1,
'Antibiotics and an individualized intravenous diuretic strategy are started with monitoring. The team checks adherence before admission, recent intake, nephrotoxic exposure, bladder drainage and ultrasound, prior diuretic doses, oxygen trajectory, and weight. There is no obstruction. The family’s treatment preference remains hemodialysis, with informed consent discussions continuing.'),
S('Judge an adequate treatment trial','Which information best determines whether the diuretic plan is working?',[
('Only whether she has passed any urine since the dose.','Some urine output can coexist with continued positive balance and worsening pulmonary edema.'),
('A single creatinine value obtained shortly after the dose.','That result neither measures net fluid removal nor proves that the acute respiratory problem is improving.'),
('Delivered dose and timing, urine response, net balance, weight, oxygen need, pressure and perfusion, with reassessment of the respiratory differential.','This tests both response and tolerability. Distinguish an inadequate trial from true failure and avoid anchoring on edema when infection or another lung problem may explain hypoxemia.')],2,
'Despite an appropriately escalated, supervised diuretic strategy, she produces only 250 mL over the next 12 hours and remains in positive balance. Oxygen requirement rises from 2 to 6 L/min, pressure is 176/94 mmHg, examination and lung imaging support worsening pulmonary congestion, and the treating team judges that medical removal is not controlling volume. Potassium is 5.8 mmol/L and bicarbonate 16 mmol/L.'),
S('Decide whether waiting is still safe','What is the most defensible next step?',[
('Proceed to urgent dialysis assessment and treatment for uncontrolled volume, while continuing infection treatment and reassessing reversibility.','The indication now arises from the uncontrolled clinical complication. Neither a mature fistula nor certainty about permanent dialysis dependence is required before treating an urgent problem.'),
('Wait for the fistula to mature because temporary access inevitably causes more harm than the congestion.','Access risks require consent and mitigation, but cannot justify withholding urgently needed therapy.'),
('Require potassium to exceed a fixed emergency threshold before starting dialysis.','Uncontrolled volume can be an indication independently of the potassium value.')],0,
'The team arranges a capable monitored setting, informed consent, and an appropriate temporary access plan using local infection-prevention and procedural protocols. Active infection, bleeding risk, vascular access preservation, and intended longer-term treatment are reviewed. The immediate access choice is not presented as her permanent access plan.'),
S('Plan the first treatments and the next review','Which approach best addresses the next 48 hours?',[
('Deliver the most intensive clearance and fluid removal possible in a single first treatment.','A first treatment after severe azotemia and acute illness needs attention to disequilibrium risk, tolerance, and staged goals.'),
('Individualize initial clearance and removal, reassess after treatment, and separate the acute indication from long-term dependence and access planning.','Document respiratory response, neurological status, potassium/acid–base trends, residual urine, and the need for further sessions. Review recovery after infection treatment without promising dialysis independence.'),
('Declare irreversible dialysis dependence immediately because her baseline CKD was advanced.','Permanent dependence is plausible, but today’s acute component and future course still require reassessment.')],1,
'Following initial treatment, oxygen need and congestion improve in this fictional course. A second assessment determines ongoing needs. Before discharge the team confirms a receiving unit, funding and transport review, infection follow-up, residual-function reassessment, and a permanent-access discussion consistent with her goals. Clinical improvement does not erase the risks of advanced CKD.')],
'reasoning':'This case changes from preparation to treatment because the clinical condition changes. An isolated eGFR, persistent urine production, a possible reversible component, or an immature access cannot independently settle the decision. The team must identify and document which complication has become unmanageable.',
'evidence':'KDIGO 2024 bases dialysis initiation on a composite clinical assessment and includes inability to control volume as an indication. KDIGO AKI guidance emphasizes the broader clinical context rather than isolated urea or creatinine thresholds. Neither specifies this patient’s initial dialysis prescription.',
'judgment':'The adequacy of medical therapy, contribution of pneumonia, access choice, initial clearance and removal, and subsequent dialysis dependence all require individualized assessment. A short or staged initial prescription is not a substitute for treating the urgent complication adequately.',
'reconsider':'Worsening respiratory failure, dangerous potassium or acid–base abnormalities, encephalopathy, pericarditic features, or hemodynamic instability require immediate escalation rather than routine ward waiting.',
'pearl':'Treat the urgent complication today; reassess recovery, dependence, and permanent access as separate decisions.',
'sources':['ckd','aki'],'links':['dialysis','dialysis-prescription','loop-response','access','finder','aki-guide'],
'context':'Provincial inpatient service · acute infection, no mature access, and transition to dialysis',
'handover':'Name the refractory complication, the medical trial and response, respiratory status, accepted dialysis/access plan, and the next assessment of ongoing treatment need.'
}
]

from tools.clinical_reasoning.extra_cases import EXTRA_CASES
CASES.extend(EXTRA_CASES)

for index in (0, 4, 5, 9, 10, 11):
    CASES[index]["roles"].insert(0, "GP / Internist")

from tools.clinical_reasoning.access_decision import enrich
enrich(CASES[6])

# Renal nutrition cases (Dec 10 2026) and role categories for every case.
from tools.clinical_reasoning.nutrition_cases import NUTRITION_CASES
CASES.extend(NUTRITION_CASES)
from tools.clinical_reasoning.role_cases import ROLE_CASES
CASES.extend(ROLE_CASES)
from tools.clinical_reasoning.roles import apply as _apply_roles
_apply_roles(CASES)
