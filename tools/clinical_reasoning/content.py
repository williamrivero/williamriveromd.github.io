CASES = [
{
'slug':'creatinine-after-losartan','title':'The creatinine rose. Is the treatment harming the kidney?','topic':'Medicines & kidney function','skill':'Interpret the change before changing the treatment.','roles':['GP / Internist','Trainee'],
'opening':'A 58-year-old woman with albuminuric chronic kidney disease (CKD) returns 14 days after starting losartan. Creatinine was 1.50 mg/dL and is now 1.78 mg/dL. The laboratory flags the new value in red. She asks whether the medicine is destroying her kidneys.',
'stages':[
('Put the number in context','Which next step best tests that concern?',[
('Stop losartan permanently because any rise proves kidney injury.','A change in filtration is not, by itself, proof of structural damage. This response discards the indication before assessing the patient.'),
('Calculate the change and check blood pressure, potassium, symptoms, fluid losses, and other medicines.','This combines the size and timing of the change with the information that can make continuation unsafe.'),
('Ignore the result because a rise after losartan is always harmless.','The timing is suggestive, but hypotension, hyperkalemia, volume depletion, and another cause of acute kidney injury still matter.')],1,
'The rise is about 19%: (1.78 − 1.50) / 1.50 × 100. Blood pressure is 126/76 mmHg, potassium 4.7 mmol/L, intake is normal, and she has no dizziness, diarrhea, or recent nonsteroidal anti-inflammatory drug use. The same laboratory performed both tests.'),
('Choose a provisional plan','What is the most defensible plan for this patient now?',[
('Continue the prescribed dose with a documented monitoring plan.','Her assessment supports continuation. Explain the result, check that monitoring is accessible, and specify when the next creatinine and potassium will be reviewed.'),
('Double the dose immediately because the rise is below 30%.','The threshold is not a dose-escalation instruction. Titration requires its own assessment and follow-up.'),
('Order a biopsy solely because the value is red.','A flagged result does not establish an indication for biopsy; trajectory and clinical context come first.')],0,
'At the planned review, creatinine is 1.70 mg/dL and potassium remains acceptable. She has continued treatment and knows whom to contact for illness or symptoms.')],
'reasoning':'The useful comparison is with her own pretreatment value. The stable examination and potassium reduce concern, while the later plateau strengthens the working interpretation. They do not prove that every future rise has the same cause.',
'evidence':'KDIGO 2024 practice points 3.6.2–3.6.5 support monitoring after initiation or titration and using the size of the creatinine change, symptoms, and potassium to guide reassessment. A rise above 30% within four weeks calls for evaluation; it is not a diagnosis by itself.',
'judgment':'The repeat-test interval depends on stability, kidney function, potassium risk, and access to testing. The follow-up in this fictional case illustrates one course, not a guaranteed response.',
'reconsider':'New symptomatic hypotension, rising potassium, oliguria, fluid losses, a continued creatinine rise, or a new interacting medicine would reopen the assessment.',
'pearl':'A threshold helps organize the review. It does not replace the review.','sources':['ckd'], 'links':['prescriber','egfr','losartan']
},
{
'slug':'edema-and-effective-volume','title':'Edematous—but what is the circulating volume?','topic':'Fluid & physiology','skill':'Separate tissue edema from perfusion.','roles':['Trainee','Nephrologist'],
'opening':'A 34-year-old man with nephrotic syndrome has marked ankle edema and serum albumin 1.9 g/dL. After increasing his diuretic at home, he has lost 3 kg in four days. His ankles are still swollen. He now feels faint on standing.',
'stages':[
('Resist the visual shortcut','What should drive the next assessment?',[
('Persistent ankle edema proves that a larger diuretic dose is needed.','Edema describes interstitial fluid. It does not establish adequate organ perfusion or justify an automatic dose increase.'),
('A low albumin proves he needs an albumin infusion.','A laboratory value alone does not establish the benefit or safety of an infusion.'),
('Review perfusion, postural symptoms, weight and urine trends, intake, losses, and congestion together.','The question is whether the current treatment has produced intravascular depletion despite persistent tissue edema.')],2,
'Blood pressure falls from 104/68 mmHg supine to 82/54 standing with dizziness. His pulse rises, his jugular venous pressure is not elevated, lungs are clear, and creatinine has increased from 1.0 to 1.6 mg/dL over four days. There is no fever or bleeding history.'),
('Act on the mismatch','What is the safest next direction?',[
('Give a fixed large fluid bolus to every patient with low albumin.','The amount and type of fluid require reassessment and attention to pulmonary and cardiac status. Low albumin is not a universal bolus indication.'),
('Arrange urgent clinical assessment, review the diuretic, and reassess perfusion while excluding other causes.','Symptomatic hypotension and an acute creatinine change require action. Persistent ankle edema must not distract from the new instability.'),
('Wait for the edema to disappear before changing anything.','The symptoms and kidney-function trajectory already signal that the plan needs review.')],1,
'He is assessed the same day. Medication reconciliation confirms the extra diuretic doses. The team adjusts treatment and monitors blood pressure, urine output, weight, electrolytes, and kidney function during recovery.')],
'reasoning':'The key new evidence is the combination of rapid weight loss, symptomatic orthostasis, and worsening kidney function. A bedside ultrasound examination may add information when available and performed by a trained clinician; no isolated vena cava measurement should settle the whole question.',
'evidence':'The KDIGO glomerular disease guideline discusses nephrotic edema management and the risk of depletion during intensive diuresis. Edema treatment requires attention to intravascular status, not just swollen ankles.',
'judgment':'Attributing this episode to excessive diuresis is a working interpretation supported by the timeline. The actual examination must still consider infection, bleeding, cardiac disease, and other causes of hypotension or kidney injury.',
'reconsider':'Dyspnea, hypoxemia, chest pain, fever, persistent hypotension, or failure to improve would demand escalation and a broader diagnosis.',
'pearl':'The compartment you can see is not the only compartment that matters.','sources':['glomerular'],'links':['pocus','loop','nephrotic']
},
{
'slug':'diabetes-and-an-active-sediment','title':'Diabetes and proteinuria: when does the story stop fitting?','topic':'Diagnostic mismatch','skill':'Recognize evidence that challenges a familiar label.','roles':['GP / Internist','Trainee','Nephrologist'],
'opening':'A 62-year-old man with type 2 diabetes has been labeled as having diabetic kidney disease. Creatinine has risen from 1.2 to 2.3 mg/dL in six weeks. Urine albumin-to-creatinine ratio was 180 mg/g a year ago and is now 2,400 mg/g. He reports new dark urine.',
'stages':[
('Find the discriminating information','Which next step is most useful?',[
('Review the trajectory, examine the urine sediment, assess acute causes, and arrange prompt nephrology review.','The speed of change and new urine findings deserve investigation. Diabetes can coexist with another kidney disease.'),
('Assume the diabetes explains everything and repeat testing in six months.','That delay ignores a potentially time-sensitive change in kidney function.'),
('Diagnose vasculitis from dark urine alone.','Dark urine has several causes. It cannot identify the pathology or justify immunosuppression by itself.')],0,
'A fresh, properly collected urine specimen shows dysmorphic red cells and red cell casts on expert microscopy. Ultrasound shows no obstruction. The medication review identifies no clear explanation. He has no hemoptysis or respiratory distress.'),
('Name what you know—and what you do not','What can you reasonably conclude?',[
('Diabetic kidney disease is excluded.','Diabetic lesions and an additional glomerular process can coexist.'),
('The exact glomerular diagnosis is already established.','The sediment supports a glomerular source of bleeding, but does not identify one specific disease.'),
('An additional glomerular process is concerning; expedite etiologic testing and consider biopsy with the nephrologist.','The next task is to identify a cause and determine whether tissue would change treatment, while checking procedural safety.')],2,
'The nephrology team organizes targeted serologic testing and evaluates biopsy suitability. No histologic diagnosis is supplied in this case: the teaching decision is to reopen the diagnosis before the result is known.')],
'reasoning':'A common disease creates a strong starting hypothesis. Rapid decline and an active sediment change its adequacy. The referral should transmit the dates, creatinine values, protein measurements, urine findings, and current clinical stability—not simply the label “diabetic nephropathy.”',
'evidence':'The ADA Standards of Care 2026 identify active sediment, a rapid filtration decline, rapidly increasing proteinuria, and nephrotic syndrome as clues to another or additional cause. They support specialist evaluation and possible biopsy.',
'judgment':'The pattern determines urgency and the targeted workup. It does not authorize empiric treatment of a named glomerulonephritis without the appropriate assessment.',
'reconsider':'Oliguria, pulmonary symptoms, hyperkalemia, severe hypertension, or a further rapid decline would increase urgency. A negative serologic panel would not alone exclude glomerular disease.',
'pearl':'A diagnosis should explain the trajectory as well as the risk factors.','sources':['ada'],'links':['diabetes-mismatch','nephritic','biopsy']
},
{
'slug':'hyponatremia-before-the-label','title':'The sodium result is clear. The cause isn’t.','topic':'Sodium & water','skill':'Check the conditions behind a diagnostic pattern.','roles':['GP / Internist','Trainee'],
'opening':'A 73-year-old woman has sodium 124 mmol/L on a repeat test. She is alert, with no seizure, vomiting, severe headache, or new confusion. The handover calls this “probably syndrome of inappropriate antidiuresis (SIAD).” No serum osmolality or urine studies have yet been obtained.',
'stages':[
('Establish the starting point','What should come before accepting that label?',[
('Confirm tonicity, review glucose and medicines, and obtain paired blood and urine studies when feasible.','This tests whether the diagnostic framework applies and preserves the timing needed to interpret the urine.'),
('Give hypertonic saline solely because the number is below 125.','Clinical severity, duration, and the monitored setting matter. A number alone is not a complete emergency prescription.'),
('Restrict fluids permanently without further assessment.','The cause is not established, and a treatment chosen from an untested label can be inappropriate.')],0,
'Measured serum osmolality is 261 mOsm/kg, glucose 106 mg/dL, urine osmolality 430 mOsm/kg, and urine sodium 58 mmol/L from contemporaneous specimens. Medication reconciliation reveals that hydrochlorothiazide was started ten days ago.'),
('Test the apparent fit','Does this prove syndrome of inappropriate antidiuresis (SIAD)?',[
('Yes: concentrated urine plus urine sodium above 30 is diagnostic.','That pattern is not specific, especially during diuretic use.'),
('No: hypotonicity is established, but thiazide exposure confounds the pattern and other causes remain.','A diagnosis of exclusion cannot be established while a relevant competing explanation is still present.'),
('No: hypotonic hyponatremia always means excess drinking alone.','Several mechanisms impair water excretion. Concentrated urine argues against fully suppressed antidiuresis at the time sampled.')],1,
'She receives a supervised, individualized plan with medication review and serial sodium monitoring. The team anticipates that water excretion can change after the cause is addressed and plans for overcorrection surveillance.')],
'reasoning':'The urine findings were useful, but their meaning depended on the drug history. This case stops at diagnostic discipline rather than offering an unsupervised correction regimen. The speed of correction cannot be planned from the starting sodium alone.',
'evidence':'The European hyponatremia guideline prioritizes tonicity and contemporaneous urine assessment. Diuretics and impaired kidney function limit interpretation; adrenal and other causes must be considered before diagnosing SIAD.',
'judgment':'The thiazide is a plausible contributor, not proof that it is the only cause. Local protocols and the patient’s course determine the monitored treatment plan.',
'reconsider':'Seizure, reduced consciousness, respiratory compromise, or other severe symptoms require immediate emergency management. An unexpectedly rapid sodium rise also requires urgent intervention.',
'pearl':'A laboratory pattern is only as reliable as the assumptions behind it.','sources':['sodium'],'links':['sodium','urine']
},
{
'slug':'the-prescription-the-patient-cannot-obtain','title':'The prescription is appropriate. The patient cannot obtain it.','topic':'Access & shared decisions','skill':'Turn a treatment recommendation into an achievable plan.','roles':['GP / Internist','Trainee','Nephrologist'],
'opening':'A 55-year-old tricycle driver with albuminuric chronic kidney disease (CKD) returns with an unchanged medicine list. The note says “poor adherence.” In private, he explains that he buys only one week of tablets each month. Transport, laboratory tests, and medicines compete for the same household budget.',
'stages':[
('Find the actual barrier','Which response is most useful?',[
('Repeat the instructions more firmly.','He understands the instructions. The immediate obstacle is whether the plan is financially and practically possible.'),
('Add a new medicine without discussing the existing purchases.','An unfilled addition can increase the gap between the recorded plan and what is actually taken.'),
('Ask what he takes, what he pays, what he can obtain, and which visits or tests he cannot reach.','This creates a usable account of access, actual exposure, and monitoring constraints without blaming the patient.')],2,
'He brings receipts and the tablets he actually has. A prescribed medicine is out of stock locally; a lower-cost formulation may be available at another pharmacy. He cannot travel weekly. His most recent potassium and kidney-function results are available, but future monitoring has no funding plan.'),
('Make the plan executable','What is the next useful action?',[
('Agree on a prioritized regimen, verify suitable affordable options, and arrange feasible monitoring and assistance.','Specify who will verify supply or eligibility, how results will be reviewed, and what happens if the first access route fails.'),
('Assume a listed benefit guarantees that every medicine will be supplied.','Eligibility, stock, accreditation, and program scope must be checked for the actual patient.'),
('Let the patient choose which tablets to alternate without review.','Intermittent use should not become an unexamined substitute for a clinical prescribing decision.')],0,
'The clinician and patient write one reconciled list, a dated testing and review plan, and a named contact for access problems. The assistance referral is recorded as pending until availability is confirmed. No benefit amount or drug supply is promised.')],
'reasoning':'An electronic prescription is not evidence of treatment exposure. The clinically relevant history includes the doses actually taken and the barriers that shape them. A workable plan must include the cost and route of monitoring as well as the tablets.',
'evidence':'KDIGO 2024 emphasizes patient-centered care and medication stewardship. The specific prioritization and assistance workflow here are clinical and service-design judgments, not a validated treatment-ranking algorithm.',
'judgment':'Lower price does not establish therapeutic equivalence. The prescriber or pharmacist must verify the drug, formulation, dose, indication, and suitability of any proposed substitution.',
'reconsider':'Supply failure, inability to complete essential monitoring, adverse effects, or a change in income should trigger a revised plan and clinical review rather than another unchanged prescription.',
'pearl':'The best documented regimen is the one the patient can safely carry out.','sources':['ckd'],'links':['financial','finder','drugs']
},
{
'slug':'dialysis-planning-versus-starting','title':'An eGFR of 8: plan dialysis—or start today?','topic':'Kidney failure & decisions','skill':'Separate preparation from the indication to begin.','roles':['GP / Internist','Trainee','Nephrologist'],
'opening':'A 67-year-old woman with progressive chronic kidney disease (CKD) has an estimated glomerular filtration rate (eGFR) of 8 mL/min/1.73 m². She has chosen hemodialysis and is undergoing access planning. A family member asks for admission to start dialysis immediately because the eGFR has reached a single digit.',
'stages':[
('Look beyond the filtration estimate','What information should determine the immediate decision?',[
('The eGFR alone; no further history is necessary.','The filtration estimate is important, but it is not a complete assessment of current need.'),
('Symptoms, examination, volume and blood-pressure control, laboratory abnormalities, nutrition, trajectory, and preferences.','These establish whether kidney failure is causing problems that require treatment now and whether they can be managed medically.'),
('Whether the patient still makes urine; urine output excludes dialysis need.','People may continue producing urine despite inadequate solute clearance or other indications for dialysis.')],1,
'She has stable appetite and weight, no nausea, confusion, chest pain, or dyspnea, and no clinical congestion. Potassium is 4.8 mmol/L and bicarbonate 22 mmol/L. Blood pressure is controlled. She has reliable close follow-up and access to urgent assessment.'),
('Keep the two decisions separate','What is the most defensible interpretation?',[
('Defer dialysis indefinitely because she currently feels well.','The current assessment does not cancel preparation or close surveillance.'),
('Arrange a temporary catheter solely because eGFR is 8.','A catheter and immediate initiation need a clinical indication; neither follows automatically from this estimate.'),
('Continue active preparation and close reassessment; the number alone does not establish a need to start today.','Confirm the symptom review, monitoring, access timeline, emergency route, and the patient’s understanding of what would change the decision.')],2,
'The team documents the current assessment, coordinates access preparation, and agrees on the next review. If symptoms or refractory complications develop, the timing is reassessed promptly; completion of a preferred access must not delay urgently needed treatment.')],
'reasoning':'Preparation takes time, and starting treatment is a separate clinical decision. This case deliberately supplies reassuring findings and reliable follow-up. Without those conditions, the same eGFR would require a different practical plan.',
'evidence':'KDIGO 2024 practice points 5.4.1–5.4.3 distinguish a composite assessment for initiation from advance preparation for kidney replacement therapy. The eGFR informs both decisions but does not settle either alone.',
'judgment':'The review interval and access pathway are individualized. Shared decision-making includes the patient’s goals and suitable treatment alternatives; this patient has already chosen hemodialysis.',
'reconsider':'Uremic manifestations, refractory electrolyte or acid–base abnormalities, uncontrolled volume or blood pressure, or progressive nutritional deterioration would reopen the timing decision. Acute severe complications require urgent assessment.',
'pearl':'Be ready before treatment is needed. Start when the patient’s condition calls for it.','sources':['ckd'],'links':['dialysis','kfre','access']
}
]
