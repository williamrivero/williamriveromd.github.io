"""Verified existing site destinations and their purpose at each decision."""
RES = {
'prescriber':('Guide','/guides/medication-operational-guide','CKD Prescriber’s Playbook'),
'urine':('Guide','/guides/unlocking-urine-electrolytes-clinician','Urine electrolytes: timing and failure modes'),
'losartan':('Drug Reference','/drugs/losartan','Losartan'),
'dapagliflozin':('Drug Reference','/drugs/dapagliflozin','Dapagliflozin'),
'aki-guide':('Guide','/guides/aki-does-not-end-at-discharge','AKI does not end at discharge'),
'aki-stage':('Calculator','/guides/calc-aki-staging','AKI staging'),
'aki-followup':('Tool','/guides/calc-post-aki-followup','Post-AKI follow-up'),
'hd-volume':('Guide','/guides/hd-volume-bp-tolerance-clinician','HD volume, blood pressure and tolerance'),
'pocus':('Guide','/guides/pocus-nephrology','Point-of-care ultrasound field guide'),
'uf':('Calculator','/guides/calc-ultrafiltration-rate','Ultrafiltration rate'),
'dialysis-prescription':('Guide','/guides/dialysis-prescription','Dialysis prescription'),
'atlas':('Atlas','/atlas/','Nephrology Visual Atlas'),
'radiology':('Atlas','/guides/nephrology-atlas-radiology','Renal radiology cases'),
'biopsy':('Atlas','/guides/nephrology-atlas-pathology','Kidney biopsy cases'),
'diabetes-mismatch':('Guide','/guides/diabetes-kidney-disease-not-always-diabetic','When kidney disease in diabetes does not fit'),
'nephritic':('Guide','/guides/nephritic-syndromes','Nephritic syndromes'),
'infection-gn':('Guide','/guides/glomerulonephritis','Glomerulonephritis'),
'cefazolin':('Drug Reference','/drugs/cefazolin','Cefazolin'),
'anca-guide':('Guide','/guides/anca-vasculitis','ANCA vasculitis and the kidney'),
'trident':('Journal Club','/journal-club/trident-diabetic-nephropathy-classification','TRIDENT: diabetic biopsy classification'),
'sodium':('Guide','/guides/dysnatremia','Dysnatremia'),
'sodium-tool':('Tool','/guides/calc-sodium-trajectory-tracker','Sodium trajectory tracker'),
'sodium-rate':('Calculator','/guides/calc-sodium-correction-rate','Sodium correction rate'),
'desmopressin':('Drug Reference','/drugs/desmopressin','Desmopressin'),
'sodium-jc':('Journal Club','/journal-club/hyponatremia-correction-rate-debate','The hyponatremia correction-rate debate'),
'potassium-guide':('Guide','/guides/potassium-hyperkalemia-ckd','Potassium and hyperkalemia in CKD'),
'emergency':('Academy','/academy/emergency-readiness','Dialysis emergency readiness'),
'insulin':('Drug Reference','/drugs/insulin-regular','Regular insulin'),
'financial':('Guide','/guides/ckd-financial-stress','CKD and financial stress'),
'finder':('Finder','/kidney-care/','Kidney Care Finder'),
'dialize':('Journal Club','/journal-club/dialize-outcomes-szc-hemodialysis','DIALIZE-Outcomes: potassium control and outcomes'),
'deserts':('Journal Club','/journal-club/dialysis-deserts-philippines','Dialysis deserts in the Philippines'),
'dialysis':('Guide','/guides/when-should-dialysis-start','When should dialysis start?'),
'loop-response':('Calculator','/guides/calc-loop-diuretic-response','Loop diuretic response'),
'furosemide':('Drug Reference','/drugs/furosemide','Furosemide'),
'access':('Guide','/guides/hemodialysis-access-lifeline','Hemodialysis access: a lifeline that lasts'),
'icraki':('Journal Club','/journal-club/icraki-intermittent-vs-continuous-rrt','ICRAKI: starting kidney replacement modality'),
}
STAGE_LINKS = [
[
[('losartan','Review renal and potassium cautions alongside the actual dose escalation.'),('dapagliflozin','Review acute-illness and ketoacidosis precautions; this is a medication review, not proof of causation.')],
[('urine','Check how diuretics, CKD, and specimen timing alter interpretation.'),('aki-stage','Classify the creatinine and urine-output criteria using their actual time windows.')],
[('prescriber','Review monitoring and reintroduction of kidney-protective treatment.'),('aki-guide','Connect inpatient recovery with residual injury and follow-up.')],
[('aki-followup','Structure the post-discharge checks and responsible review.'),('financial','Find assistance routes to verify for medicines, testing and travel.')]
],
[
[('hd-volume','Integrate congestion with pressure and tolerance.'),('pocus','Use ultrasound as a hypothesis-driven adjunct, not a single-number volume verdict.')],
[('uf','Reproduce the proposed 20 mL/kg/hour rate; account separately for intake and rescue saline.'),('dialysis-prescription','Review how removal goals, time, and delivered treatment interact.')],
[('hd-volume','Review staged volume management and tolerance.'),('finder','Locate potential receiving services; confirm capacity and acceptance directly.')],
[('deserts','Explore geographic access constraints; modeled access does not confirm a free slot.'),('dialysis-prescription','Reconcile the written order with the treatments actually delivered.')]
],
[
[('diabetes-mismatch','Review features that suggest an additional cause despite diabetes.'),('biopsy','Compare illustrated patterns; images cannot assign this patient a tissue diagnosis.')],
[('infection-gn','Review the glomerular differential alongside the active infection.'),('cefazolin','Check the monograph if selected for susceptible infection; dosing depends on current kidney function, dialysis and infection site.')],
[('nephritic','Structure the urgent nephritic workup.'),('trident','Distinguish biopsy-based prognostic research from a treatment mandate; this study does not diagnose an acute infection-related lesion.')],
[('anca-guide','Review the urgent pulmonary–renal differential and evidence limits.'),('pocus','Reassess cardiopulmonary findings without using ultrasound alone to exclude hemorrhage or infection.')]
],
[
[('sodium','Review tonicity, thiazide confounding, and the differential.'),('urine','Check the timing and context of serum and urine samples.')],
[('sodium-tool','Plot 116 at baseline and 122 at six hours alongside subsequent results.'),('sodium-rate','Check the observed rise; do not extrapolate it as a fixed future rate.')],
[('desmopressin','Review prescribing precautions; a hyponatremia rescue strategy needs a specialist protocol, and may be off-label.'),('sodium-jc','Understand why observational mortality associations do not justify exceeding high-risk correction limits.')],
[('sodium-tool','Carry the timed trajectory into the covering-team review.'),('sodium','Review monitoring and overcorrection precautions alongside the local protocol.')]
],
[
[('emergency','Open the dialysis emergency reference while following the local resuscitation protocol.'),('potassium-guide','Review the distinction between cardiac protection, shifting and removal.')],
[('insulin','Confirm formulation and prescribing precautions; emergency insulin/glucose treatment requires protocol-based glucose surveillance.'),('dialize','Read later: chronic potassium control evidence is not a substitute for emergency dialysis.')],
[('dialysis-prescription','Review clearance and removal as separately prescribed goals.'),('finder','Identify possible services, then verify an accepted monitored transfer.')],
[('financial','Verify assistance and unresolved out-of-pocket barriers.'),('deserts','Discuss travel constraints without equating a map location with service availability.')]
],
[
[('dialysis','Review clinical indications rather than using eGFR as a standalone trigger.'),('radiology','Explore renal imaging cases; interpret this patient’s own scan and obstruction assessment.')],
[('furosemide','Review route, monitoring and adverse effects for the actual regimen.'),('loop-response','Use only if the required appropriately timed samples are available; the tool does not establish dialysis need.')],
[('access','Review urgent access versus the longer-term access plan.'),('dialysis-prescription','Connect the current indication with an individualized treatment prescription.')],
[('icraki','Apply cautiously: the trial concerns critically ill ICU AKI patients, not all stable patients starting dialysis.'),('aki-guide','Plan reassessment of the acute component and residual kidney function.'),('finder','Confirm the next treatment with an actual receiving unit.')]
]
]

RES.update({
'insulin':('Drug Reference','/drugs/human-insulin','Human insulin: verify short-acting formulation'),
'access-infection':('Guide','/guides/dialysis-access-infection','Dialysis access infection'),
'infection-rate':('Calculator','/guides/calc-access-infection-rate','Access infection rate'),
'transplant-guide':('Guide','/guides/kidney-transplant','Kidney transplantation'),
'tacrolimus':('Drug Reference','/drugs/tacrolimus','Tacrolimus'),
'rifampicin':('Drug Reference','/drugs/rifampicin','Rifampicin'),
'pd-guide':('Guide','/guides/peritoneal-dialysis-ckd','Peritoneal dialysis'),
'ceftazidime':('Drug Reference','/drugs/ceftazidime','Ceftazidime'),
'pd-tool':('Calculator','/guides/calc-pd-adequacy','PD adequacy'),
'kfre':('Calculator','/guides/calc-kfre','Kidney Failure Risk Equation'),
'slope':('Calculator','/guides/calc-ckd-progression-slope','CKD progression slope'),
'nutrition-screen':('Tool','/guides/calc-nutrition-screening','Nutrition screening'),
'nutrition-rx':('Calculator','/guides/calc-ckd-nutrition-rx','CKD nutrition prescription'),
'nutrition-guide':('Guide','/guides/nutrition-kidney-patients','Nutrition for kidney patients'),
'nutrition-food':('Guide','/guides/kain-pa-rin','Kain Pa Rin: Filipino CKD nutrition'),
'heart-guide':('Guide','/guides/heart-failure-ckd','Heart failure and CKD'),
'ckm-jc':('Journal Club','/journal-club/ckm-guideline-2026-kidney','Cardiovascular–kidney–metabolic care: 2026 review')
})
STAGE_LINKS.extend([
[
[('emergency','Use the center emergency reference alongside local protocols.'),('access-infection','Review catheter and other access sources.')],
[('cefazolin','Review targeted prescribing when susceptible, with the actual dialysis schedule.'),('access-infection','Review the source-control question with the receiving service.')],
[('access-infection','Revisit complications rather than treating fever resolution as cure.'),('transplant-guide','Background only: avoid applying transplant immunosuppression assumptions to this maintenance-HD patient.')],
[('infection-rate','Audit unit events using the correct access-specific denominator; not an individual diagnostic score.'),('access','Plan the next access step with the vascular-access service.')]
],
[
[('tacrolimus','Review rifampicin and other exposure-changing interactions.'),('rifampicin','Reconcile the full TB regimen with the transplant and TB teams.')],
[('biopsy','Explore transplant biopsy patterns; educational images are not this recipient’s pathology.'),('transplant-guide','Review the recipient’s monitoring and treatment context.')],
[('tacrolimus','Check exposure monitoring after any interaction change; no fixed dose multiplier is supplied.'),('rifampicin','Do not modify infection treatment without the responsible TB team.')],
[('financial','Verify medicine-supply assistance rather than recording an unfillable regimen.'),('transplant-guide','Connect discharge with the transplant team’s continuing review.')]
],
[
[('pd-guide','Review PD complications and prompt reporting of cloudy effluent.'),('infection-gn','Differential background only; effluent neutrophils and urine sediment answer different clinical questions.')],
[('cefazolin','Use with the PD protocol: systemic label dosing is not an intraperitoneal regimen.'),('ceftazidime','Review safety information; route, compatibility and APD dwell require PD-specific orders.')],
[('pd-guide','Review the infection course with organism, delivery and response in view.'),('ceftazidime','Reconcile any remaining gram-negative coverage against current cultures rather than automatically continuing it.')],
[('pd-guide','Support observed technique review and urgent-return instructions.'),('pd-tool','Assess adequacy after the acute episode as appropriate; this calculator does not classify or treat peritonitis.')]
],
[
[('kfre','Use suitable stable inputs; risk does not predict a calendar start date.'),('slope','Review progression across dated stable results rather than the acute admission alone.')],
[('pd-guide','Discuss home treatment and training requirements.'),('transplant-guide','Explore eligibility assessment without promising acceptance.')],
[('finder','Identify possible services and confirm acceptance directly.'),('financial','Check eligibility and actual costs for the chosen pathway.')],
[('dialysis','Reassess whether a current treatment indication has emerged.'),('deserts','Review travel access limitations; a map cannot close a failed referral.')]
],
[
[('nutrition-screen','Structure the screening; edema, muscle loss and clinical assessment still matter.'),('nutrition-guide','Review nutrition principles in the context of current illness.')],
[('nutrition-rx','Use only targets appropriate to this acute clinical state; a stable-CKD calculator is not an inpatient feeding order.'),('nutrition-food','Build tolerable Filipino food choices after individualized dietitian assessment.')],
[('nutrition-guide','Review feeding and monitoring with the nutrition team.'),('prescriber','Reconcile binders, diuretics and other medicines against current intake and labs.')],
[('nutrition-food','Translate the revised plan into affordable meals and portions.'),('financial','Identify support to verify for food, testing and follow-up.')]
],
[
[('heart-guide','Integrate the heart and kidney problems in one assessment.'),('pocus','Review the limits and uses of lung/cardiac/venous assessment.')],
[('loop-response','Assess response only with the required timing and inputs, not as a standalone AKI classifier.'),('furosemide','Review current dose, route and monitoring.')],
[('emergency','Support rapid escalation while following the hospital’s shock protocol.'),('icraki','Read in context if ICU renal support is needed; the population and modality limitations matter.')],
[('prescriber','Reconcile holds and restarts with the actual pressure, potassium and follow-up plan.'),('ckm-jc','Review the scope of integrated cardiorenal evidence rather than extrapolating one study to this admission.')]
]
])
# Keep links directly relevant to the decision rather than filling category quotas.
STAGE_LINKS[6][2] = [('access-infection','Review the need to search for distant infection and persistent bacteremia.'),('cefazolin','Link targeted treatment to the infection site and duration established by the treating team.')]
STAGE_LINKS[8][0] = [('pd-guide','Review PD complications and prompt reporting of cloudy effluent.')]

RES.update({
'catheter-exposure':('Calculator','/guides/calc-catheter-exposure','Catheter exposure'),
'access-burden':('Calculator','/guides/calc-access-intervention-burden','Access intervention burden')
})
STAGE_LINKS[6][3:3] = [
 [('access','Review life-plan and permanent-access choices.'),('pd-guide','Compare modality suitability, support and training requirements.'),('catheter-exposure','Describe time at risk; this is not a validated selector of fistula, graft or PD.')],
 [('access-burden','Compare the recorded procedure burden, without treating the calculation as an individual access recommendation.'),('financial','Verify the actual assistance pathway and remaining costs.'),('finder','Identify services, then directly confirm acceptance and procedure availability.')]
]
from tools.clinical_reasoning.nutrition_cases import RES as _NR, STAGE_LINKS as _NS
RES.update(_NR)
STAGE_LINKS.extend(_NS)
from tools.clinical_reasoning.role_cases import RES as _RR, STAGE_LINKS as _RS
RES.update(_RR)
STAGE_LINKS.extend(_RS)
