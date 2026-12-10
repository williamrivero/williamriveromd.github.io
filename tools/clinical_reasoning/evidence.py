"""Evidence-first teaching tasks. Keys are (case index, zero-based development).
All numbers are fictional case observations; no simulated radiology or pathology.
"""
from html import escape as E
from pathlib import Path
import hashlib
ROOT=Path(__file__).resolve().parents[2]
BASE='/images/clinical-reasoning/evidence/'
EVIDENCE={}
def add(i,j,kind,title,data,prompt,correct,why,wrong,update=None,replace=None,description=''):
 EVIDENCE[i,j]=dict(kind=kind,title=title,data=data,prompt=prompt,options=[(correct,why),*wrong],best=0,update=update,replace=replace or [],description=description)
add(0,0,'record','Medication and illness timeline',[
 ['When','Exposure / event'],['Usual regimen','Losartan 50 mg; dapagliflozin 10 mg; furosemide 40 mg daily'],['Two weeks before admission','Losartan increased to 100 mg daily'],['Last three days','Watery diarrhea; poor intake; usual medicines continued'],['During illness','Mefenamic acid taken for body aches']],
 'Which combination in the timeline most plausibly threatens kidney perfusion?',
 'Gastrointestinal losses plus concurrent ARB, diuretic and NSAID exposure.',
 'The timing suggests multiple hemodynamic stresses. Dapagliflozin also needs illness review; the chart does not prove one drug alone caused the AKI or exclude tubular injury.',
 [('The losartan increase alone proves irreversible drug nephrotoxicity.','Chronology is not proof of irreversible toxicity; consider concurrent illness and exposures.'),('A longstanding prescription cannot contribute during a new illness.','Acute volume loss can make a previously tolerated regimen unsafe.')],
 replace=[('Losartan was increased from 50 to 100 mg daily two weeks ago; dapagliflozin 10 mg daily and furosemide 40 mg daily were continued. She took mefenamic acid, a nonsteroidal anti-inflammatory drug (NSAID), for body aches.','The medication and illness timeline is available below.')])
add(1,1,'record','Dialysis prescription and treatment record',[
 ['Item','Recorded value'],['Reference weight','50 kg'],['Planned ultrafiltration','4,000 mL'],['Planned duration','4 hours'],['At 75 minutes','1,300 mL removed; BP 82/48 mmHg'],['Intervention','UF stopped; rescue saline given'],['After stabilization','BP 112/66; oxygen still required']],
 'Using the prescribed 50-kg reference weight, what is the planned UF rate?',
 '20 mL/kg/hour; delivered net removal must also account for interruptions and rescue fluid.',
 '4,000 ÷ (50 × 4) = 20 mL/kg/hour. This arithmetic does not establish a safe individual target; persistent congestion and poor tolerance must be addressed together.',
 [('5 mL/kg/hour.','This divides by weight and time incorrectly.'),('The rate cannot be calculated until the session finishes.','The prescribed rate is calculable now; the delivered rate and net balance require the completed record.')])
add(2,0,'photo','Urine microscopy field','urine-field',
 'What is the most important structure in this field, and what does it add to the case?',
 'A red-cell cast supports a glomerular inflammatory process requiring evaluation beyond diabetic CKD.',
 'The elongated cast contains red cells. In this context it supports glomerular bleeding, but does not identify the cause or establish the biopsy diagnosis. This licensed reference image illustrates the finding; it is not from the fictional patient.',
 [('A hyaline cast establishes uncomplicated volume depletion.','This is a cellular cast, not a transparent hyaline cast.'),('The image alone diagnoses infection-related glomerulonephritis.','Microscopy narrows the differential; the infective context, serology and sometimes tissue remain necessary.')],
 replace=[('microscopy reports dysmorphic red cells and red cell casts.','a urine-microscopy field is provided below for interpretation.')],
 description='A cylindrical matrix contains numerous small reddish cell-like profiles. The surrounding field is pale. The source provides no magnification or scale bar.')
add(3,1,'chart','Six-hour observation chart',[
 ('Sodium (mmol/L)',[('0 h',116),('6 h',122)]),('Potassium (mmol/L)',[('0 h',2.7),('6 h',3.2)]),('Urine output (mL/hour)',[('Recent hourly range: lower',250),('Recent hourly range: upper',300)])],
 'Calculate the sodium change and interpret it with the recent urine-output measurements.',
 'Sodium has risen 6 mmol/L in six hours; brisk urine output warrants prompt reassessment of correction risk.',
 'The observed rise is already close to the conservative daily limit used later in this high-risk case. A new water diuresis can accelerate correction. Do not extrapolate a fixed linear 24-hour rise or wait for tomorrow’s routine sample.',
 [('A 6 mmol/L rise is automatically safe because the sodium remains below normal.','Correction risk concerns the change from baseline, not merely whether the result is normal.'),('These two measurements establish a safe constant correction rate.','The rate can change abruptly with water excretion and treatment.')])
add(4,0,'ecg','Admission rhythm strip','ecg-before',
 'At 25 mm/s, inspect the QRS duration and repolarization. What is the priority interpretation?',
 'Broad QRS complexes with prominent T waves indicate electrical toxicity in this hyperkalemic patient.',
 'In this calibrated simulation the QRS spans four small squares (160 ms); T waves are tall and pointed. This supports urgent monitored treatment in the supplied clinical context. A rhythm strip does not replace a full 12-lead ECG.',
 [('The strip excludes potassium-related cardiac toxicity.','The QRS is prolonged and the morphology is concerning in the setting of potassium 7.1 mmol/L.'),('The tracing alone gives the exact potassium concentration.','ECG appearance cannot quantify potassium or reliably exclude severe hyperkalemia.')],
 replace=[('ECG shows broad QRS complexes and peaked T waves.','The admission rhythm strip is shown below.')],
 description='25 mm/s and 10 mm/mV. Regular complexes; each ventricular complex occupies four small horizontal squares, with tall pointed deflections after it. One small horizontal square represents 40 ms.')
add(4,1,'ecg','Before and after initial treatment','ecg-pair',
 'Compare the QRS duration on the two strips at the same recording scale. What has changed?',
 'QRS duration falls from about 160 to 80 ms; this does not establish adequate potassium removal.',
 'The first complex spans four small squares and the second two at 25 mm/s. The ECG response is encouraging, but calcium does not remove potassium and shifting therapy is temporary. Potassium 5.9 mmol/L, near-anuria and persistent respiratory compromise still require definitive care.',
 [('The QRS has widened, proving that treatment worsened toxicity.','Measure the horizontal width: the second strip’s complexes occupy fewer small squares.'),('The second tracing proves dialysis can safely wait until Tuesday.','Improved electrical appearance does not establish durable potassium control or resolve fluid overload.')],
 replace=[('After initial treatment the QRS narrows.','After initial treatment a repeat rhythm strip is recorded; compare it with the admission strip below.'),('The family asks whether the improved ECG means they can wait until his usual Tuesday session.','The family asks whether this new tracing means they can wait until his usual Tuesday session.')],
 description='Both strips use 25 mm/s and 10 mm/mV. Strip A ventricular complexes occupy four small horizontal squares; strip B complexes occupy two. Each small square represents 40 ms. The second strip’s T deflections are less tall.')
add(5,2,'record','Respiratory and fluid-balance review',[
 ['Observation','Before treatment trial','At reassessment'],['Oxygen flow','2 L/min','6 L/min'],['Urine output','700 mL over prior 24 h','250 mL over next 12 h'],['Fluid balance','Congested at admission','Still positive'],['Blood pressure','168/90 mmHg','176/94 mmHg'],['Potassium','5.3 mmol/L','5.8 mmol/L'],['Bicarbonate','18 mmol/L','16 mmol/L']],
 'Which combined trajectory matters more than the reported eGFR alone?',
 'Increasing oxygen requirement with inadequate fluid removal despite the supervised treatment trial.',
 'The collection intervals for urine output differ, so compare rates cautiously. The worsening respiratory and balance picture supports urgent dialysis assessment for uncontrolled volume, while infection and reversibility still need review.',
 [('Any urine output excludes a dialysis indication.','Residual urine does not guarantee adequate control of volume or solute complications.'),('The eGFR number alone establishes permanent dialysis dependence.','The acute indication and the question of long-term dependence must be assessed separately.')],
 update='Despite an appropriately escalated, supervised diuretic strategy, the bedside record below is obtained. Examination and lung imaging support pulmonary congestion. Review the measured course before deciding whether continued waiting is safe.')
add(6,0,'photo','Access inspection: training model','access-model',
 'Identify the access and the limits of what this inspection can tell you.',
 'A chest-wall tunneled HD catheter; a dry-looking exit site cannot exclude tunnel or bloodstream infection.',
 'The chest exit and paired external limbs are consistent with the stated tunneled HD access. Its cuff is beneath the skin. In a real examination assess erythema, drainage, tenderness, induration and the tunnel; photograph appearance cannot assess tenderness, confirm internal tip position or exclude bacteremia. This AI-generated mannequin illustration is not a patient photograph.',
 [('A dry exit site rules out catheter-related bloodstream infection.','A catheter bloodstream infection may occur without visible exit-site inflammation.'),('The external photograph establishes the intravascular tip location.','Internal position requires the appropriate procedural/imaging record; it cannot be inferred from an external photo.')],
 replace=[('The exit site is clean.','The exit-site appearance is represented by the training model below; tenderness and tunnel findings still need bedside assessment.')],
 description='Opaque mannequin chest with a catheter exiting below the right clavicle, paired red- and blue-clamped external limbs, and intact surrounding skin without visible drainage. The cuff and internal course are not visible.')
add(7,0,'record','Transplant medication-exposure timeline',[
 ['Time','Documented information'],['Baseline','Creatinine 1.1 mg/dL; tacrolimus, mycophenolate, prednisone'],['12 days before referral','Rifampicin-containing TB treatment started'],['Recent patient report','Mycophenolate doses reduced to stretch supply'],['Referral day','Creatinine 2.2 mg/dL; tacrolimus 2.1 ng/mL; sampling time unverified'],['Following day','Creatinine 2.6 mg/dL']],
 'Which inference is justified before the tacrolimus sampling time is verified?',
 'Reduced immunosuppressant exposure is plausible; the allograft lesion remains unproven.',
 'Rifampicin can reduce tacrolimus exposure, and reduced mycophenolate adds concern. Verify dose and trough timing, coordinate TB and transplant care, and evaluate competing causes rather than diagnosing rejection from the medication timeline.',
 [('The measured concentration alone proves biopsy-confirmed rejection.','Drug exposure is not a tissue diagnosis.'),('The interaction can be ignored because urine output is preserved.','Preserved urine output does not exclude serious allograft dysfunction.')],
 update='A 35-year-old living-donor kidney transplant recipient, eight months after transplantation, is referred from a provincial hospital. He has no fever, dysuria or graft tenderness; pressure is 142/86 mmHg and urine output is preserved. Review the medication and laboratory timeline below. The family asks whether increasing tacrolimus alone will rescue the graft.')
add(7,2,'record','Allograft pathology worksheet',[
 ['Reported observation','Finding'],['Interstitial inflammation score','i2'],['Tubulitis score','t2'],['Intimal arteritis','v0'],['Glomerulitis / peritubular capillaritis','g0 / ptc0'],['C4d','Negative'],['SV40','Negative'],['Donor-specific antibodies','Not detected']],
 'With adequate biopsy sampling and the pathologist’s assessment, which classification is supported by i2/t2 with v0?',
 'Acute T-cell-mediated rejection, Banff grade IA, in the supplied context.',
 'The worksheet reproduces the defined teaching biopsy findings (i2/t2, no arteritis). The absent microvascular/C4d findings and negative SV40 help frame competing diagnoses; negative donor-specific antibodies alone would not exclude rejection. This is a simulated report, not generated histology.',
 [('Antibody-mediated rejection is established solely by the creatinine rise.','AMR requires its diagnostic criteria; creatinine alone is not sufficient.'),('Negative donor-specific antibodies exclude all forms of rejection.','T-cell-mediated rejection can occur without detectable donor-specific antibodies.')],
 update='The allograft biopsy has been reviewed by the transplant pathologist. The structured findings are available below. Interpret these findings before discussing treatment with the transplant and TB teams.')
add(8,0,'photo','Effluent appearance comparison','effluent-model',
 'The right-hand bag represents the reported drain appearance; the left is a comparison. What is the appropriate inference?',
 'The right-hand fluid is turbid and needs prompt assessment; appearance alone does not establish the organism or cause.',
 'The right-hand sample obscures the pattern behind it. In this symptomatic APD case, 78% neutrophils after a 35-minute dwell matters even though the absolute count is 80/µL. Assess and obtain appropriate specimens without delaying treatment. This AI-generated fluid comparison is not an actual sample.',
 [('The appearance identifies the bacterial species.','Visual turbidity cannot identify an organism.'),('An absolute count below 100/µL after any dwell rules out peritonitis.','Short APD dwells can have a low absolute count; interpret neutrophil proportion and clinical findings in context.')],
 replace=[('calls after her overnight cycler drain becomes cloudy.','calls about a change in her overnight cycler drain, represented by the right-hand bag below.')],
 description='Two bags contain pale straw fluid. The comparison bag on the left permits a checkerboard pattern to be seen through it. The right-hand fluid obscures the background pattern.')
add(8,2,'chart','Serial effluent cell counts',[
 ('Effluent white cells (per µL)',[('Treatment start',1260),('Day 3',430),('Day 5',150)])],
 'What does the plotted course support, and what does it not establish?',
 'A downward cell-count trajectory supports response, but day-five clearance and clinical safety still need assessment.',
 'The day-five count remains above 100/µL but has fallen substantially. Interpret trajectory with symptoms, susceptibility and delivered therapy. This is not permission to observe deterioration, shock or an organism requiring removal.',
 [('The count is rising and proves immediate treatment failure.','The recorded values fall from 1,260 to 430 to 150/µL.'),('A falling count makes examination and antibiotic-delivery checks unnecessary.','A trend supplements clinical assessment; it does not replace it.')])
add(9,0,'record','Transition-of-care task board',[
 ['Task','Status at discharge planning'],['Dialysis counseling','Mentioned in three notes'],['Patient goals','Keep working; explore PD and transplant'],['Modality discussion','Not documented'],['Access referral','Not documented'],['Receiving clinician','Not identified'],['Kidney function','Recent AKI; baseline not yet stable']],
 'Which gap on the board should prevent the team from treating “counseled” as a completed transition?',
 'There is no owned, confirmed pathway from counseling to modality/access assessment and follow-up.',
 'The board identifies missing handoffs, not a reason to force HD. Confirm a responsible receiving team, dated tasks and a contingency while reassessing recovery and patient goals.',
 [('All preparation is complete once counseling is mentioned.','Documentation of a conversation does not establish delivery of the next steps.'),('A single inpatient eGFR fixes the modality choice.','Nonsteady kidney function and patient circumstances require broader evaluation.')],
 replace=[('Three previous notes say “counseled for dialysis,” but there is no documented modality discussion, access referral or receiving clinician.','The transition task board below summarizes what has and has not been completed.')])
add(10,0,'record','Nutrition assessment worksheet',[
 ['Domain','Observation'],['Weight','67 kg three months ago → 62 kg now, with bilateral edema'],['Intake','Less than half usual for 3 weeks; almost none for 5 days'],['Examination / function','Temporal and shoulder wasting; needs help rising from chair'],['Inflammation','Infected leg ulcer; CRP elevated; albumin 2.1 g/dL'],['Electrolytes','K 3.2 mmol/L; phosphate 2.2 mg/dL; magnesium low'],['Current diet order','Low protein, low potassium, low phosphate']],
 'What does the combination of measured weight, edema, intake and function suggest?',
 'Clinically important tissue loss and poor intake may be underestimated by the edematous weight; review nutrition and refeeding risk.',
 'Weight has fallen about 7.5% from 67 to 62 kg despite edema. Albumin is influenced by inflammation and fluid status; it is not a stand-alone nutrition diagnosis. Low intake and electrolytes make supervised restoration particularly important.',
 [('Edema proves nutritional stores are adequate.','Fluid weight can mask tissue loss.'),('Albumin alone quantifies the protein dose required.','Protein and energy planning requires clinical and dietetic assessment, not a single albumin value.')],
 update='A 67-year-old man with CKD G4 is admitted with an infected leg ulcer. His family restricted meat, fruit and vegetables after being told he needs a “renal diet.” He is not receiving dialysis. Creatinine is 3.1 mg/dL versus baseline 2.8. A protein supplement has been requested. Review the nutrition assessment worksheet before deciding what the current diet order is achieving.')
add(11,0,'record','Two-day cardiorespiratory record',[
 ['Observation','Admission','Day 2'],['Creatinine','1.8 mg/dL baseline','2.3 mg/dL'],['Oxygen flow','6 L/min after initial stabilization','2 L/min'],['Fluid / weight','4 kg above clinic weight','Net −2 L; weight −1.7 kg'],['Blood pressure','148/86 mmHg','126/74 mmHg'],['Perfusion','Assess at bedside','Warm and alert']],
 'What does this joint trajectory permit you to say about the creatinine rise?',
 'It accompanies improving respiratory and fluid measures; residual congestion and ongoing kidney injury still need reassessment.',
 'An isolated creatinine change should not erase the concurrent respiratory improvement. These findings do not prove that the rise is harmless or justify continuing diuresis through shock. Examine perfusion, congestion and competing injury.',
 [('The creatinine rise alone proves that saline is now required.','The decision also depends on perfusion, congestion and the respiratory course.'),('Improved oxygen need excludes further kidney injury.','Kidney injury can coexist with successful decongestion.')],
 update='A 64-year-old man with diabetic CKD G3b and heart failure (ejection fraction 30%) is admitted with fever, productive cough and orthopnea. On arrival oxygen saturation is 88% on room air, jugular venous pressure is elevated and his legs are edematous. Chest imaging is reported as a focal right-lower-zone infiltrate with bilateral interstitial congestion. Antibiotics and intravenous loop diuretics are started. Review the two-day record below before responding to the request to stop diuretics and start saline.')

def update_for(c,i,j):
 text=c['opening'] if j==0 else c['stages'][j-1][4]
 e=EVIDENCE.get((i,j))
 if not e:return text
 if e['update']:return e['update']
 for old,new in e['replace']:
  assert old in text,(i,j,old)
  text=text.replace(old,new)
 return text

def table(rows):
 return '<div class="rr-record-scroll" tabindex="0" role="region" aria-label="Clinical evidence table"><table class="rr-evidence-table"><thead><tr>'+''.join('<th scope="col">'+E(x)+'</th>' for x in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(('<th scope="row">' if k==0 else '<td>')+E(x)+('</th>' if k==0 else '</td>') for k,x in enumerate(row))+'</tr>' for row in rows[1:])+'</tbody></table></div>'
def visual(i,j):
 e=EVIDENCE.get((i,j))
 if not e:return ''
 kind=e['kind'];title=E(e['title']);credit='Fictional teaching record; values come from this case. Interpret before opening the explanations.'
 if kind=='record':body=table(e['data'])
 else:
  name=f'evidence-{i}-{j}.svg' if kind=='chart' else e['data']+'.svg'
  path=ROOT/BASE.lstrip('/')/name;url=BASE+name+'?v='+hashlib.sha256(path.read_bytes()).hexdigest()[:10]
  body=f'<figure><img src="{url}" alt="{title}. Use the adjacent text alternative for the observations." loading="lazy"><figcaption><a href="{url}" target="_blank" rel="noopener">Open evidence at full size</a></figcaption></figure>'
  if kind=='photo':
   if e['data']=='urine-field':credit='Reference micrograph by Rian Kabir, CC BY 2.0. Representative teaching image, not from this fictional patient. Image unchanged; RCM frame added. <a href="https://commons.wikimedia.org/wiki/File:Red_blood_cell_cast_in_urine_sediment.jpg">Source and original</a> · <a href="https://creativecommons.org/licenses/by/2.0/">License</a>'
   else:credit='AI-generated teaching simulation, not a patient photograph or actual specimen. Device details are illustrative; use the case observations and clinical assessment.'
  elif kind=='ecg':credit='Calibrated synthetic lead-II-style rhythm strip, not a recorded patient ECG. 25 mm/s; 10 mm/mV. Horizontal and vertical scales remain proportional when enlarged. Not a substitute for a 12-lead ECG.'
  if kind=='chart':
   alt=''.join(table([['Time / observation',label]]+[[str(t),str(v)] for t,v in points]) for label,points in e['data'])
  else:alt='<p>'+E(e['description'])+'</p>'
  body+='<details class="rr-evidence-alt"><summary>Text alternative: observations without interpretation</summary>'+alt+'</details>'
 credit += ' Clinical principles: <a href="#sources">case references</a>.'
 if i==7 and j==2:credit += ' <a href="https://banfffoundation.org/central-repository-for-banff-classification-resources-3/">Current Banff reference guide</a>.'
 return f'<div class="rr-evidence" data-evidence="{kind}"><p class="rr-kicker">Evidence to interpret</p><h3>{title}</h3>{body}<p class="rr-evidence-credit">{credit}</p></div>'

from tools.clinical_reasoning.nutrition_cases import add_evidence as _nutrition_evidence
_nutrition_evidence(add)
from tools.clinical_reasoning.role_cases import add_evidence as _role_evidence
_role_evidence(add)
from tools.clinical_reasoning.content import CASES as _CASES
# One initial interpretation question per case, one question per development, plus later evidence tasks.
QUESTION_TOTAL = sum(len(c['stages']) for c in _CASES) + len(_CASES) + sum(j>0 for i,j in EVIDENCE)
# Keep downstream management questions from restating the finding before interpretation.
EVIDENCE[4,1]['decision_prompt']='How should the repeat tracing, potassium and respiratory findings change the plan?'
EVIDENCE[8,2]['decision_prompt']='Pain has resolved and the examinations remain stable. After interpreting the serial counts, what should the PD team do next?'
# Rotate answer positions deterministically; the first choice is not always correct.
for (i,j),e in EVIDENCE.items():
 shift=(i+j)%3
 e['options']=e['options'][shift:]+e['options'][:shift]
 e['best']=(-shift)%3
