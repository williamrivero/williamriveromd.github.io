"""Visual-abstract specs for agent B's non-diet handouts (December 1, 2026).
Single source for docs/handouts/image-prompts/VISUAL-ABSTRACTS-OTHER.md and for the placement slots.
Every label below is copied from text printed in the handout (or added to it in this pass); no new numbers."""

# fmt: kind = 'col' (full column 174 x 116 mm, 3:2, engine handouts) or 'page' (portrait 150 x 225 mm, new handouts)
VA = [
 # ---------------- engine (flow) handouts: full-column landscape figure after the contents box on page 1
 dict(slug='wgmr-lab-to-action-guide', kind='col', title='Your Lab Result Changed: What To Do Next',
      key='Never change a prescription because of one lab number: read it, then act by color.',
      blocks=[('Potassium high', 'flask'), ('Bicarbonate low', 'flask'), ('ACR worse', 'urine cup'), ('Hemoglobin down', 'blood drop'), ('Phosphorus up', 'bone'), ('Creatinine jumps', 'kidney')],
      do='Green: routine follow-up', avoid='Amber: call your doctor today', ask='Red: go to the ER now',
      bottom='Six labs, one system: bring your results and ask your team what they mean for you'),
 dict(slug='wgmr-physical-activity-guide', kind='col', title='Move Right, Kidneys Right',
      key='Most people with kidney disease can move safely once their team says yes.',
      blocks=[('150 minutes a week of moderate activity', 'walking person'), ('Strength work 2 times a week', 'dumbbell'), ('Borg effort 11–13: talk but cannot sing', 'speech bubble'), ('Warm up and cool down', 'clock')],
      do='Walk, stretch, light weights', avoid='Stop if chest pain, dizziness or breathlessness', ask='Ask your team before you start',
      bottom='Start low, go slow, and keep moving on most days'),
 dict(slug='wgmr-typhoon-disaster-preparedness-dialysis', kind='col', title='Typhoon Ready on Dialysis',
      key='Plan your dialysis before the storm arrives.',
      blocks=[('Watch PAGASA signals', 'storm signal'), ('Pack your go-bag', 'backpack'), ('Call your unit the same day', 'phone'), ('Follow the emergency diet', 'bowl')],
      do='Keep the go-bag ready all season', avoid='Do not skip dialysis if you can reach a unit', ask='Ask where to dialyze if your unit closes',
      bottom='Call first: your dialysis center is your first contact'),
 dict(slug='wgmr-viral-infections-vaccinations-ckd', kind='col', title='Vaccines Protect Kidney Patients',
      key='Kidney disease weakens the immune response, so vaccines matter more.',
      blocks=[('Hepatitis B: the number 1 priority vaccine', 'shield'), ('Flu vaccine every year', 'calendar'), ('Pneumococcal vaccine', 'lungs'), ('Vaccinate the household too', 'family')],
      do='Keep a vaccine record', avoid='No live vaccines after a transplant', ask='Ask which vaccines you are due for',
      bottom='Protect yourself and everyone around you'),
 dict(slug='aki-akd-90-day-recovery-planner', kind='col', title='After AKI: Your 90-Day Recovery Plan',
      key='Acute kidney injury does not end at discharge.',
      blocks=[('Know your baseline', 'chart'), ('Repeat blood and urine tests', 'flask'), ('Every medicine has a restart plan', 'pill'), ('Day 90: check function and damage', 'calendar')],
      do='Keep this planner with you', avoid='Do not restart paused medicines on your own', ask='Ask who checks your kidneys and when',
      bottom='0 to 90 days: the recovery window'),
 dict(slug='ckd-anemia-kdigo-2026-handout', kind='col', title='Anemia in Kidney Disease',
      key='Damaged kidneys make less of the hormone that tells the body to make red cells.',
      blocks=[('Tired, short of breath, pale', 'person resting'), ('Check iron first', 'flask'), ('ESA injections when needed', 'syringe'), ('Treatment reviewed regularly', 'calendar')],
      do='Keep your lab dates', avoid='Do not start iron pills on your own', ask='Ask what your hemoglobin result means',
      bottom='Iron and EPO are dosed by your team, not by a chart'),
 dict(slug='ckd-anemia-kdigo-2026-reference', kind='col', title='CKD Anemia: Iron Decisions at a Glance',
      key='Starting treatment and continuing it are different decisions.',
      blocks=[('Find reversible causes', 'magnifier'), ('Iron by population', 'flask'), ('ESA: lowest effective dose', 'syringe'), ('Review every month on HD', 'calendar')],
      do='Correct iron before escalating the ESA', avoid='Do not use an ESA to keep hemoglobin at or above 115 g/L', ask='Check reversible causes first',
      bottom='Individualize: there is no single hemoglobin trigger'),
 dict(slug='wgmr-dialysis-vaccination-tracker', kind='col', title='Unit Vaccination Tracker',
      key='Track four vaccines for every eligible patient, every quarter.',
      blocks=[('Hepatitis B', 'shield'), ('Influenza', 'calendar'), ('Pneumococcal', 'lungs'), ('COVID-19', 'virus')],
      do='Update the roster every quarter', avoid='Do not count ineligible patients in the denominator', ask='Target: 90% or more of eligible patients',
      bottom='The rollup feeds the QAPI Scorecard infection line'),
 dict(slug='wgmr-ich-cahps-patient-experience-survey', kind='col', title='Listening to Our Patients',
      key='About 5 minutes, anonymous, six experience domains.',
      blocks=[('Nephrologist communication', 'doctor'), ('Staff communication', 'nurse'), ('Being kept informed', 'info'), ('Global ratings 0–10', 'stars')],
      do='Offer the survey to every patient', avoid='Do not ask staff to fill it in for patients', ask='Review results at the QAPI meeting',
      bottom='Local tracking between official surveys'),
 dict(slug='wgmr-qapi-data-pack-workbook', kind='col', title='Monthly QAPI Data Pack',
      key='Collect once at the chair-side, type once into the Scorecard.',
      blocks=[('Adequacy and dose', 'gauge'), ('Vascular access', 'arm'), ('Anemia and CKD-MBD', 'flask'), ('Infection and water', 'droplet'), ('Outcomes and experience', 'chart')],
      do='Close the month\'s charts first', avoid='Do not change the denominator between months', ask='Bring the pack to the QAPI meeting',
      bottom='9 domains, 35 fields, about 10 minutes'),
 dict(slug='wgmr-qapi-grievance-complaint-log', kind='col', title='Every Complaint Counts',
      key='One form per incident: intake, investigation, resolution.',
      blocks=[('Intake', 'clipboard'), ('Investigation', 'magnifier'), ('Corrective action', 'wrench'), ('Monthly rolling log', 'calendar')],
      do='Acknowledge the patient', avoid='Never retaliate against a patient who complains', ask='Review trends monthly',
      bottom='The rollup feeds the QAPI Scorecard grievance line'),
 # ---------------- new handouts: full-page portrait figure as page 2
 dict(slug='wgmr-know-your-ckd-stage', kind='col', title='Two Numbers That Tell Your Kidney Story',
      key='eGFR from a blood test and urine albumin from a urine test, read together.',
      blocks=[('eGFR: how well the kidneys filter', 'blood drop'), ('UACR: how much albumin leaks into urine', 'urine cup'), ('Find your box on the chart', 'grid'), ('The color shows your risk', 'traffic light')],
      do='Get both tests, not just one', avoid='Do not judge your stage from a single test', ask='Ask your team which box you are in',
      bottom='Stage needs 2 results at least 3 months apart'),
 dict(slug='wgmr-sick-day-medicine-card', kind='col', title='Sick-Day Rules for Your Medicines',
      key='Vomiting, diarrhea, fever or not eating: some medicines need a pause.',
      blocks=[('S: sulfonylureas', 'pill'), ('A: ACE inhibitors', 'pill'), ('D: diuretics', 'droplet'), ('M: metformin', 'pill'), ('A: ARBs', 'pill'), ('N: NSAIDs', 'no sign'), ('S: SGLT2 inhibitors', 'pill')],
      do='Call your doctor the same day', avoid='Never stop insulin; no NSAIDs', ask='Restart after 24–48 hours of normal eating and drinking, or as your doctor says',
      bottom='Make the plan with your doctor before you get sick'),
 dict(slug='wgmr-emergency-red-flag-card', kind='col', title='When to Get Emergency Help',
      key='Seven signs cannot wait for the next clinic visit.',
      blocks=[('Severe breathlessness', 'lungs'), ('Chest pain or pressure', 'heart'), ('Fainting', 'person falling'), ('New confusion', 'head'), ('New weakness of face, arm or leg', 'arm'), ('Heavy access bleeding', 'drop'), ('Seizure', 'lightning')],
      do='Call 911 or go to the ER', avoid='Never wait for an online reply', ask='Say where, what, when and your kidney treatment',
      bottom='911: the Philippine emergency hotline'),
 dict(slug='wgmr-medication-list-wallet-card', kind='col', title='One List for Every Doctor',
      key='Write everything you take, and update it at every visit.',
      blocks=[('Prescription medicines', 'pill bottle'), ('Over-the-counter medicines', 'box'), ('Vitamins and supplements', 'capsule'), ('Herbal remedies', 'leaf'), ('Allergies', 'alert')],
      do='Use the generic name and the brand', avoid='Do not erase a stopped medicine: cross it out and date it', ask='Show the list before any new prescription or scan',
      bottom='Keep the wallet card behind your ID'),
 dict(slug='wgmr-fluid-weight-log-dialysis', kind='col', title='Your Fluid and Weight Log',
      key='Your team sets your fluid allowance and target weight.',
      blocks=[('Weigh before and after dialysis', 'scale'), ('Count every drink', 'glass'), ('Less salt, less thirst', 'salt shaker'), ('Note swelling and breathlessness', 'ankle')],
      do='Bring the log to every session', avoid='Do not go over the allowance your team sets', ask='Ask what weight gain is safe for you',
      bottom='Breathless lying flat: go to the ER now'),
 dict(slug='wgmr-av-fistula-graft-self-care', kind='col', title='Your Access Is Your Lifeline',
      key='Look, listen and feel every day, and protect the arm.',
      blocks=[('Look', 'eye'), ('Listen', 'ear'), ('Feel the buzz', 'fingertips'), ('Protect the arm', 'shield')],
      do='Check every day', avoid='No blood pressure cuffs, needles or IV lines on the access arm', ask='Report any change to your team the same day',
      bottom='Buzz gone or heavy bleeding: go to the ER now'),
 dict(slug='wgmr-pd-exchange-exit-site-log', kind='col', title='PD: Clean Hands, Clear Bags',
      key='Write down every exchange and check your exit site every day.',
      blocks=[('Wash hands', 'hands'), ('Check the drain bag', 'bag'), ('Weight and blood pressure', 'scale'), ('Exit-site check', 'magnifier')],
      do='Bring the log to every visit', avoid='Do not throw away a cloudy bag', ask='Cloudy bag: call your PD unit now',
      bottom='Clean technique prevents peritonitis'),
 dict(slug='wgmr-home-bp-weight-log', kind='col', title='Home Blood Pressure the Right Way',
      key='Correct technique matters as much as the number.',
      blocks=[('Rest 5 minutes, seated', 'chair'), ('Arm supported at heart level', 'arm'), ('Two readings, morning and evening', 'sun and moon'), ('Write them down', 'notebook')],
      do='Use a validated upper-arm device', avoid='No coffee, exercise or smoking for 30 minutes before', ask='Your doctor sets your target and reads the trend',
      bottom='14 days of readings tell the story'),
 dict(slug='wgmr-contrast-nsaid-alert-card', kind='col', title='Kidney Alert: Contrast Dye and NSAIDs',
      key='The test you need should not be skipped: plan it with your kidney team.',
      blocks=[('Show this card first', 'card'), ('Scan with dye: plan it', 'scanner'), ('Avoid NSAID pain relievers', 'no sign'), ('Ask your pharmacist', 'pharmacist')],
      do='Tell every doctor, dentist and pharmacist', avoid='No ibuprofen or mefenamic acid unless your doctor says so', ask='Ask: is my kidney function checked before the scan?',
      bottom='Planned, not skipped'),
 dict(slug='wgmr-travel-transient-dialysis-checklist', kind='col', title='Travel on Dialysis',
      key='Book dialysis first, everything else second.',
      blocks=[('Start 6–8 weeks before', 'calendar'), ('PSN endorsement form', 'form'), ('Confirm in writing', 'envelope'), ('Pack medicines', 'bag')],
      do='Get your nephrologist\'s clearance', avoid='Do not travel without a confirmed unit', ask='Ask the receiving unit what tests it needs',
      bottom='Plan early, confirm everything'),
 dict(slug='wgmr-philhealth-dialysis-transplant-benefits', kind='col', title='PhilHealth for Dialysis and Transplant',
      key='Rules and amounts change: always confirm with PhilHealth.',
      blocks=[('Hemodialysis: ₱6,350 per session', 'chair'), ('156 sessions a year', 'calendar'), ('Peritoneal dialysis Z benefit', 'bag'), ('Kidney transplant Z benefit', 'kidney')],
      do='Keep copies of every form', avoid='Do not assume last year\'s amount', ask='Ask your center\'s PhilHealth desk',
      bottom='As announced, as of December 1, 2026'),
 dict(slug='wgmr-pre-transplant-workup-checklist', kind='col', title='Getting Ready for a Kidney Transplant',
      key='Your transplant center\'s list comes first.',
      blocks=[('Matching tests', 'dna'), ('Infection screening', 'shield'), ('Heart check', 'heart'), ('Cancer screening', 'magnifier'), ('Vaccines and dental', 'tooth')],
      do='Keep every result in one folder', avoid='Do not let tests expire while you wait', ask='Ask which tests need repeating and when',
      bottom='Keep your work-up up to date'),
 dict(slug='wgmr-pregnancy-and-ckd', kind='col', title='Pregnancy and Kidney Disease: Plan Ahead',
      key='Many women with kidney disease have healthy babies; planning makes the biggest difference.',
      blocks=[('Plan before you try', 'calendar'), ('Review medicines first', 'pill'), ('Low-dose aspirin as prescribed', 'tablet'), ('Close checks during pregnancy', 'stethoscope')],
      do='Plan with your nephrologist and obstetrician', avoid='Do not stop or start medicines on your own', ask='Ask which medicines must change before pregnancy',
      bottom='Plan together, before conception'),
 dict(slug='wgmr-herbal-supplement-safety-card', kind='col', title='Natural Does Not Always Mean Safe',
      key='Show every product you take to your doctor, without fear of judgment.',
      blocks=[('Herbal teas', 'cup'), ('Capsules and powders', 'capsule'), ('Traditional remedies', 'leaf'), ('Products from abroad', 'globe')],
      do='List everything you take', avoid='Do not start anything new before asking', ask='Ask: is this registered with the FDA Philippines?',
      bottom='Your kidneys clear less, so products build up'),
]

def fname(slug):
    return 'va-%s.png' % slug

# ---------------- how-to figures for logs, trackers, forms and checklists (Dr. Rivero: no handout without an image)
# kind as above; 'steps' = numbered panels (label only, from the handout's own instructions)
HOWTO = [
 dict(slug='wgmr-fluid-weight-log-dialysis', kind='col', file='howto-wgmr-fluid-weight-log-dialysis.png', title='How to Fill In Your Fluid and Weight Log',
      steps=['Weigh yourself before and after each session', 'Write the weight your team set as your target', 'Write every drink, including soup and ice', 'Tick if you had swelling or breathlessness', 'Bring the log to your next session']),
 dict(slug='wgmr-pd-exchange-exit-site-log', kind='col', file='howto-wgmr-pd-exchange-exit-site-log.png', title='How to Fill In Your PD Log',
      steps=['Wash your hands first', 'Write the bag strength, fill and drain volumes', 'Look at the drain bag: clear or cloudy?', 'Check the exit site every day', 'Cloudy bag: keep it and call your PD unit now']),
 dict(slug='wgmr-home-bp-weight-log', kind='col', file='howto-wgmr-home-bp-weight-log.png', title='How to Fill In Your Blood Pressure Log',
      steps=['Rest 5 minutes, seated', 'Take 2 readings, 1 minute apart', 'Morning before medicines and evening before bed', 'Write every reading, even the high ones', 'Bring the log and the monitor to your visit']),
 dict(slug='wgmr-medication-list-wallet-card', kind='col', file='howto-wgmr-medication-list-wallet-card.png', title='How to Fill In Your Medication List',
      steps=['Write the generic name and the brand', 'Write the strength on the box', 'Write how you really take it', 'Cross out and date a stopped medicine', 'Show the list at every visit']),
 dict(slug='wgmr-travel-transient-dialysis-checklist', kind='col', file='howto-wgmr-travel-transient-dialysis-checklist.png', title='How to Use Your Travel Checklist',
      steps=['Start 6–8 weeks before travel', 'Ask your nephrologist for clearance and the PSN endorsement form', 'Confirm the receiving unit in writing', 'Pack medicines and papers in your hand luggage', 'Tick each item as you finish it']),
 dict(slug='wgmr-pre-transplant-workup-checklist', kind='col', file='howto-wgmr-pre-transplant-workup-checklist.png', title='How to Use Your Pre-Transplant Checklist',
      steps=['Follow your transplant center\'s list first', 'Tick each test when it is done', 'Write the date and the result', 'Keep copies in one folder', 'Ask which tests need repeating']),
 dict(slug='aki-akd-90-day-recovery-planner', kind='col', file='howto-aki-akd-90-day-recovery-planner.png', title='How to Use Your 90-Day Planner',
      steps=['Write your baseline with your clinician', 'Record each blood and urine test', 'Write the plan for every medicine', 'Log home weight and blood pressure', 'Bring it to the Day-90 visit']),
 dict(slug='wgmr-dialysis-vaccination-tracker', kind='col', file='howto-wgmr-dialysis-vaccination-tracker.png', title='How to Use the Vaccination Tracker',
      steps=['One record per patient, filed in the chart', 'One roster row per patient', 'Update every quarter', 'Count eligible patients only', 'Report coverage at the QAPI meeting']),
 dict(slug='wgmr-ich-cahps-patient-experience-survey', kind='col', file='howto-wgmr-ich-cahps-patient-experience-survey.png', title='How to Run the Patient Experience Survey',
      steps=['Offer it to every patient', 'Anonymous: no name needed', 'About 5 minutes', 'Collect in a closed box', 'Review results at the QAPI meeting']),
 dict(slug='wgmr-qapi-data-pack-workbook', kind='col', file='howto-wgmr-qapi-data-pack-workbook.png', title='How to Fill In the Monthly Data Pack',
      steps=['Close the month\'s charts', 'Fill each domain at the chair-side', 'Type once into the online Scorecard', 'Keep the same denominators each month', 'Bring the pack to the QAPI meeting']),
 dict(slug='wgmr-qapi-grievance-complaint-log', kind='col', file='howto-wgmr-qapi-grievance-complaint-log.png', title='How to Use the Grievance Log',
      steps=['One form per incident', 'Intake: what happened and when', 'Investigate and find the cause', 'Record the corrective action', 'Add the case to the monthly log']),
]

# ---------------- blood pressure figures (Dr. Rivero, Dec 1 2026): custom prompts, text from the expanded BP handout
BP_FIGS = [
 dict(slug='wgmr-home-bp-weight-log', kind='col', file='bp-posture-home-measurement.png', title='Taking Your Blood Pressure the Right Way',
      custom=('Clean, semi-photorealistic annotated illustration of a Filipino adult seated at a small table at home, back against the chair, '
              'both feet flat on the floor and legs uncrossed, left forearm resting on the table so the upper arm cuff is at heart level, '
              'an automatic upper-arm blood pressure monitor on the table. Thin teal leader lines with short navy labels: '
              '"Back supported", "Feet flat, legs uncrossed", "Arm supported at heart level", "Cuff on bare upper arm", '
              '"Right cuff size", "No talking", "Rest 5 minutes first". A small boxed note at the bottom: '
              '"No caffeine, exercise or smoking for 30 minutes before. Empty your bladder." A second small inset: '
              '"On hemodialysis: never on the fistula or graft arm."')),
 dict(slug='wgmr-home-bp-weight-log', kind='col', file='bp-device-comparison.png', title='Which Blood Pressure Monitor?',
      custom=('Clean four-column comparison panel, one rounded card per device with a simple line drawing: '
              '1 "Upper-arm automatic" with a green check badge "Preferred: choose a validated model"; '
              '2 "Wrist" with an amber badge "Only if the upper arm cannot be used; wrist must be at heart level"; '
              '3 "Finger" with a red cross badge "Not recommended"; '
              '4 "Manual cuff with stethoscope" with a teal badge "Needs training; aneroid gauges need calibration". '
              'Bottom strip: "Irregular heartbeat? Automatic monitors read the top number better than the bottom number. Tell your doctor."')),
 dict(slug='wgmr-home-bp-weight-log', kind='col', file='bp-device-check-steps.png', title='Is My Home Monitor Accurate?',
      custom=('Clean three-step horizontal flow with numbered teal circles: '
              '1 "Bring your monitor and cuff to the clinic"; '
              '2 "Staff compare it with a manual reading: same arm one after the other, or both arms at the same time"; '
              '3 "Repeat the comparison 3 times; your clinic tells you if the device is accurate". '
              'Below, a light card with three small icons: "Check once a year", "Recheck after a drop or a worn cuff", "Replace the batteries".')),
]

BP_FIGS.append(dict(slug='wgmr-home-bp-weight-log', kind='col', file='bp-categories.png', title='Your Blood Pressure Category',
      custom=('Clean horizontal four-band chart, each band a rounded card: green "Normal: below 120 and below 80"; yellow "Elevated: 120–129 and below 80"; '
              'orange "Stage 1 hypertension: 130–139 or 80–89"; red "Stage 2 hypertension: 140 or more, or 90 or more". '
              'Under it a small note: "Office readings. Your doctor sets your target." Source line, small: "2025 AHA/ACC guideline categories".')))

ALL_FIGS = ([dict(v, file=fname(v['slug']), kind=v['kind'], figtype='va') for v in VA]
            + [dict(h, figtype='howto') for h in HOWTO] + [dict(b, figtype='custom') for b in BP_FIGS])


def figs_for(slug):
    return [f for f in ALL_FIGS if f['slug'] == slug]
