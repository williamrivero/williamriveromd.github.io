"""Clinical-usefulness content for agent B's non-diet handouts (December 1, 2026).

One entry per handout. Patient blocks: numbers (write-in rows), example, today / er, teach, faq.
Clinician blocks: clin = [(heading, [items])], links = [(site path, label)], qr = (site path, caption).
Rules followed: every number is either already printed in the handout, a write-in, or cited to a source
verified on PubMed / DailyMed or copied from the site's PubMed-verified reference lists (refs_b.py).
Drug statements come only from APPROVED Drug Index kidney tiles (data/drugs/renal/<slug>.json) and US labels.
Guideline grades are quoted only where verified (site guide text or the guideline full text); where a grade
could not be verified the statement says so rather than inventing one."""

G = '<span class="rcm-cl-grade">%s</span>'

C = {}

# ======================================================================= NEW SET
C['rcm-sick-day-medicine-card'] = dict(
    example=('A worked example: Mang Ramon, 62',
             '<p>Mang Ramon has diabetes and chronic kidney disease (CKD). He takes metformin, losartan, furosemide, dapagliflozin and gliclazide. '
             'After a fiesta he has diarrhea six times overnight and cannot finish breakfast.</p>'
             '<ul><li><b>He calls his doctor that morning</b> and reads out his medicine list.</li>'
             '<li><b>His doctor marks the medicines to pause</b> on page 2 of this card; this time all five, because he is not eating.</li>'
             '<li><b>He checks his blood sugar more often</b> and writes the readings down.</li>'
             '<li><b>He sips the fluid his doctor advised</b>, a little at a time.</li>'
             '<li><b>Two days later he is eating and drinking normally again</b>, and he restarts exactly as his doctor said, then gets the blood test his doctor asked for.</li></ul>'),
    numbers=[('Blood sugar on a sick day', 'Range my doctor wants'), ('Weight', 'My usual weight'),
             ('Urine', 'What is usual for me'), ('Blood test after I restart', 'Which test and when')],
    teach=['Which of my medicines do I pause on a sick day, and which do I keep?', 'Why must I never stop my insulin?',
           'Why should I not take ibuprofen or mefenamic acid for fever or pain?', 'When do I restart, and who tells me?',
           'Which signs mean I go to the emergency room now?'],
    faq=[('Should I stop all my medicines when I am sick?', 'No. Pause only the medicines your doctor marked. Some medicines, such as some heart medicines, must not be stopped suddenly.'),
         ('What if I forget to restart?', 'Restarting matters as much as pausing: these medicines protect your heart and kidneys. Put a reminder on your phone the day you pause.'),
         ('I feel better after one day. Can I restart at once?', 'Wait until you have been eating and drinking normally for 24–48 hours, or follow your doctor\'s exact instruction.'),
         ('I am on dialysis. Does this card apply?', 'Ask your dialysis team. Several of these medicines are used differently on dialysis, and your fluid allowance still applies.')],
    clin=[('Evidence base', [
            'Sick-day medication guidance rests on expert consensus, not on trials: a 2023 modified Delphi panel (26 clinicians, 4 countries) agreed that renin–angiotensin system inhibitors, diuretics, nonsteroidal anti-inflammatory drugs (NSAIDs), sodium–glucose cotransporter 2 (SGLT2) inhibitors and metformin should be temporarily stopped during volume depletion, and that medicines be resumed within 24–48 hours of symptom resolution with normal eating and drinking (Watson et al., 2023).',
            'The same panel advised holding insulin, sulfonylureas and meglitinides <b>only if blood glucose is low</b>, with insulin increased when glucose is high; this card asks the patient to pause only what you mark, so mark sulfonylureas according to intake and glucose.',
            'No randomized trial shows that pausing prevents acute kidney injury (AKI); the panel framed its recommendations for future trials.']),
          ('Drug considerations (Drug Index, approved kidney tiles; US labels)', [
            '<b>Metformin:</b> contraindicated below an estimated glomerular filtration rate (eGFR) of 30; do not start at eGFR 30–44; hold during acute illness with dehydration, sepsis, hypoxia or AKI and restart when eating and kidney function are stable (label 5.1).',
            '<b>Dapagliflozin:</b> withhold at least 3 days before surgery or prolonged fasting; watch for ketoacidosis, including with normal glucose (label).',
            '<b>NSAIDs:</b> current use of a diuretic plus an ACE inhibitor or angiotensin receptor blocker (ARB) plus an NSAID ("triple therapy") was associated with a higher rate of AKI (rate ratio 1.31, 95% CI 1.12–1.53), highest in the first 30 days (1.82) in a nested case-control study of 487,372 antihypertensive users (Lapi et al., 2013; observational).']),
          ('Monitoring and referral', [
            'After restarting an ACE inhibitor or ARB following AKI, the site\'s AKI guide (KDIGO 2026 public-review draft) checks creatinine and potassium about 1–2 weeks after restart.',
            'Refer or admit for oliguria, rising creatinine or potassium, inability to keep fluids or medicines down, or ketoacidosis.']),
          ('Common pitfalls', [
            'Stopping protective medicines and never restarting them.', 'Stopping a beta blocker abruptly.',
            'Treating fever with an over-the-counter NSAID.', 'A plan that is written only in the chart, not on the patient\'s card.'])],
    links=[('drugs/metformin', 'Metformin (Drug Index)'), ('drugs/dapagliflozin', 'Dapagliflozin'), ('drugs/ibuprofen', 'Ibuprofen'),
           ('drugs/interactions', 'Interaction checker'), ('drugs/med-scheduler', 'Med Scheduler'),
           ('guides/calc-metformin-ckd-safety', 'Metformin kidney safety'), ('guides/calc-aki-staging', 'AKI staging'),
           ('downloads/rcm-know-your-ckd-stage.pdf', 'Know your CKD stage (handout)')],
    qr=('drugs/interactions', 'Interaction checker'),
    refs=['WATSON23', 'METFORMIN_LABEL', 'IBUPROFEN_LABEL', 'KDIGO_AKI26'])

C['rcm-emergency-red-flag-card'] = dict(
    example=('Practice the call: Aling Nena, on hemodialysis',
             '<p>It is Sunday night. Aling Nena missed Saturday\'s session because of a flood. She cannot lie flat because she is breathless.</p>'
             '<p><b>Her daughter calls 911:</b> "We are at Purok 3, near the chapel. My mother has been breathless since this afternoon and cannot lie flat. '
             'She is on hemodialysis and missed her session yesterday. No bleeding. We have her medicine list." Then she calls the dialysis unit on the way.</p>'),
    numbers=[('My dialysis or clinic phone', 'Number'), ('My usual blood pressure', 'Range my team gave'),
             ('My target (dry) weight, if on dialysis', 'kg'), ('My last potassium result', 'Value and date'),
             ('Nearest emergency room open at night', 'Name and route')],
    teach=['Which seven signs mean I call 911 or go to the emergency room now?', 'What do I say in the 30-second call?',
           'What should I do with a cloudy peritoneal dialysis bag?', 'How do I press on a bleeding access, and for how long has my team told me?'],
    faq=[('Should I go to my dialysis unit instead of the emergency room?', 'For the seven signs, go to the emergency room or call 911, and call your unit on the way. In the unit during dialysis, tell the staff at once.'),
         ('Can I message my doctor online instead?', 'No. No website or chat is watched in real time. Call or go.'),
         ('What should I bring?', 'This card, your medicine list, your latest lab results and your dialysis or transplant papers.')],
    clin=[('Peritoneal dialysis: cloudy effluent', [
            'Treat cloudy effluent as peritonitis until proven otherwise; obtain effluent cell count, Gram stain and culture before antibiotics. The International Society for Peritoneal Dialysis (ISPD) 2022 recommendations set unit targets of no more than 0.40 peritonitis episodes per year at risk and more than 80% of patients peritonitis-free per year (Li et al., 2022).']),
          ('Kidney transplant recipient with fever or vomiting', [
            'Tacrolimus is dosed by whole-blood trough level and is nephrotoxic; check for interacting drugs before adding antibiotics or antifungals (Drug Index tacrolimus tile; Prograf label).',
            'Inability to take immunosuppressants by mouth needs same-day transplant-team contact.']),
          ('Hemodialysis patient', [
            'Fever or rigors with a catheter: blood cultures per unit protocol and same-day review.',
            'Missed sessions and breathlessness: assess volume and potassium urgently.']),
          ('Common pitfalls', ['Fluid boluses in an anuric patient without reassessment.', 'NSAIDs for pain in CKD, dialysis or transplant.', 'Blood pressure cuffs or cannulas on the access arm.'])],
    links=[('guides/symptom-checker', 'Symptom Checker'), ('drugs/tacrolimus', 'Tacrolimus (Drug Index)'), ('drugs/interactions', 'Interaction checker'),
           ('guides/hemodialysis-complications', 'Hemodialysis complications guide')],
    qr=('guides/symptom-checker', 'Symptom Checker'),
    refs=['LI', 'PROGRAF'])

C['rcm-medication-list-wallet-card'] = dict(
    example=('A worked example: one line, written well',
             '<table class="nh-tbl"><tr><th>Medicine</th><th>Strength</th><th>How I take it</th><th>For</th></tr>'
             '<tr><td>amlodipine (brand on my box)</td><td>5 mg</td><td>1 tablet after breakfast</td><td>blood pressure</td></tr>'
             '<tr><td>calcium carbonate</td><td>500 mg</td><td>1 tablet with each meal</td><td>phosphate</td></tr>'
             '<tr><td><s>ibuprofen</s> (stopped 11/2026)</td><td>400 mg</td><td>stopped by my doctor</td><td>pain</td></tr></table>'
             '<p class="nh-small">The strengths above are an example of how to write a line, not a prescription.</p>'),
    numbers=[('My latest kidney function (eGFR)', 'Value and date'), ('My weight', 'kg and date'),
             ('Do I have dialysis?', 'Type and days'), ('My pharmacy', 'Name and phone')],
    teach=['Can I name each medicine and say what it is for?', 'Which medicines did my doctor tell me to avoid?',
           'What do I do with a medicine that was stopped?', 'Who do I show this list to?'],
    faq=[('Do vitamins and herbal products count?', 'Yes. Write every product, including teas, capsules and traditional remedies.'),
         ('The brand at the pharmacy is different. Is it the same medicine?', 'Check the generic name and the strength with your pharmacist, then update the list.'),
         ('Should I bring the boxes to my visit?', 'Yes, bring the boxes or bottles once in a while so your doctor can check them against this list.')],
    clin=[('Medication review in CKD', [
            'Reconcile this list at every visit and every transition of care; many kidney-cleared drugs need dose changes as kidney function falls (Battistella et al., 2025).',
            'Use the measure the label uses: the Drug Index keeps Cockcroft–Gault creatinine clearance (CrCl) where the US label states CrCl, and eGFR where it states eGFR.']),
          ('Examples from approved Drug Index kidney tiles', [
            '<b>Gabapentin:</b> 400–1,400 mg/day in 2 doses at CrCl 30–59; 200–700 mg once daily at CrCl 15–29 (label).',
            '<b>Sitagliptin:</b> 50 mg once daily at eGFR 30–44; 25 mg once daily below 30 and on dialysis (label).',
            '<b>Metformin:</b> contraindicated below eGFR 30; do not start at 30–44 (label).',
            '<b>Valacyclovir:</b> dose reduced by CrCl, and given after hemodialysis on dialysis days (label).']),
          ('Common pitfalls', ['Duplicate brands of the same generic.', 'Supplements and herbal products left off the list.',
            'Doses set for normal kidney function carried into advanced CKD.', 'Stopped medicines restarted from an old prescription.'])],
    links=[('drugs/', 'Drug Index'), ('drugs/interactions', 'Interaction checker'), ('drugs/med-scheduler', 'Med Scheduler'),
           ('guides/calc-cockcroft-gault', 'Cockcroft–Gault CrCl'), ('guides/calc-egfr-ckd-epi', 'eGFR (CKD-EPI)'), ('guides/calc-renal-med-safety', 'Kidney medicine safety')],
    qr=('drugs/med-scheduler', 'Med Scheduler'),
    refs=['BATTISTELLA'])

C['rcm-fluid-weight-log-dialysis'] = dict(
    example=('A worked example: reading the weekend gain',
             '<p>Lola Cora\'s target (dry) weight is <b>58.0 kg</b>. After Friday\'s session she weighs 58.2 kg. Before Monday\'s session she weighs 61.4 kg.</p>'
             '<p><b>Her gain is 61.4 − 58.2 = 3.2 kg.</b> Each kilogram gained between sessions is about one liter of retained fluid, because one liter of water weighs one kilogram. '
             'She compares 3.2 kg with the limit her team wrote on page 1 and tells the nurse about the salty food she ate on Sunday.</p>'),
    numbers=[('Target (dry) weight', 'kg, set by my team'), ('Most I should gain between sessions', 'kg, set by my team'),
             ('My daily fluid allowance', 'set by my team'), ('My urine per day, if I still pass urine', 'about how much')],
    today=['You gained more than the limit your team set', 'Your ankles or face are more swollen than usual', 'You are short of breath when walking'],
    er=['You are breathless lying flat or at rest', 'Chest pain or pressure', 'You feel faint or confused'],
    teach=['How do I work out my weight gain between sessions?', 'What is my target weight, and who sets it?',
           'Why does salty food make me thirsty?', 'When do I go to the emergency room?'],
    faq=[('Does soup count as fluid?', 'Yes. Soup, coffee, ice, and fruit with a lot of water all count.'),
         ('Why is the weekend gain bigger?', 'There is one more day without dialysis, so more fluid builds up.'),
         ('Can I drink more if I still pass urine?', 'Your team sets your allowance from your urine output; ask before changing it.')],
    clin=[('Why the numbers matter (observational evidence)', [
            'In 34,107 hemodialysis patients, a 3-month average interdialytic weight gain of 4.0 kg or more (versus 1.5–2.0 kg) was associated with higher cardiovascular death (hazard ratio [HR] 1.25, 95% CI 1.12–1.39) after adjustment for nutrition and inflammation markers (Kalantar-Zadeh et al., 2009).',
            'In the HEMO study, ultrafiltration rates above 13 mL/kg/h were associated with higher all-cause (adjusted HR 1.59) and cardiovascular (HR 1.71) mortality (Flythe et al., 2011; secondary analysis, observational).',
            'The long 2-day interdialytic interval is associated with higher mortality (Foley et al., 2011).']),
          ('Guidance', [
            'A 2020 KDIGO Controversies Conference on blood pressure and volume in dialysis summarized consensus and gaps; it is not a graded guideline (Flythe et al., 2020).',
            'Allowances and target weight are individualized; this log carries no fixed fluid amount by design (site rule).']),
          ('Common pitfalls', ['Lowering target weight aggressively, with intradialytic hypotension and loss of residual urine.',
            'Counting only water, not soup and fruit.', 'Ignoring salt as the driver of thirst.'])],
    links=[('guides/calc-idwg-fluid', 'Interdialytic weight gain'), ('guides/calc-ultrafiltration-rate', 'Ultrafiltration rate'),
           ('guides/calc-ufr-ceiling', 'Ultrafiltration rate ceiling'), ('guides/calc-dry-weight-estimator', 'Dry weight estimator')],
    qr=('guides/calc-ultrafiltration-rate', 'Ultrafiltration rate calculator'),
    refs=['KZ09', 'FLYTHE11', 'FOLEY', 'FLYTHE'])

C['rcm-av-fistula-graft-self-care'] = dict(
    example=('A worked example: the buzz feels weaker',
             '<p>On Tuesday morning Mang Jun feels that the buzz in his fistula is weaker than usual, and the sound is higher-pitched. There is no pain and no bleeding.</p>'
             '<p><b>He calls his dialysis unit that day</b>, describes the change, and is checked before his next session. If the buzz had been <b>gone</b>, he would have gone to the emergency room at once.</p>'),
    numbers=[('My access type and arm', 'fistula or graft; left or right'), ('Date it was made', 'date'),
             ('My usual buzz and whoosh', 'strong / soft'), ('My unit\'s after-hours number', 'number')],
    teach=['How do I check my access every day?', 'What should never be done on my access arm?',
           'What do I do if the buzz is gone?', 'How do I stop bleeding after the needles come out?'],
    faq=[('Can I carry heavy bags?', 'Avoid heavy loads and tight straps on the access arm; ask your team what is safe for you.'),
         ('Can I sleep on that arm?', 'Try not to; pressure can slow the blood flow.'),
         ('Can blood be drawn from that arm?', 'Not by other clinics. Blood for tests is taken by the dialysis team, or from the other arm.')],
    clin=[('Guideline positions', [
            'KDOQI 2019 and the UK Kidney Association 2025 guidance replace "fistula first" with an individualized End-Stage Kidney Disease (ESKD) Life-Plan: the patient\'s goals, the access that fits now, and the contingency if it fails (Lok et al., 2020; Aitken et al., 2025).',
            'KDOQI does not support routine instrument surveillance or preemptive angioplasty of an asymptomatic stenosis; act on clinical indicators (site guide summary of KDOQI 2019).',
            'Rope-ladder cannulation is the KDOQI default for most fistulas and all grafts; buttonhole trends toward more infection.',
            'KDIGO 2024 practice point (ungraded): a 2-year kidney failure risk above 40% can inform kidney replacement therapy preparation, including access planning.']),
          ('Monitoring and referral', [
            'Review a new fistula at about 4–6 weeks and refer one that is not progressing (site guide).',
            'Same-day review for loss of thrill, new pulsatility, prolonged bleeding after needle removal, hand pain or coldness, or signs of infection.']),
          ('Common pitfalls', ['Peripherally inserted central catheters or venipuncture in a likely future access arm.',
            'Blood pressure cuffs on the access arm.', 'Treating a percentage stenosis without a clinical indicator.'])],
    links=[('guides/hemodialysis-access-lifeline', 'Access guide (Clinicians tab)'), ('guides/calc-av-fistula-maturation', 'Fistula maturation'),
           ('guides/calc-hand-ischemia-dbi', 'Hand ischemia (DBI)'), ('guides/calc-access-flow-cardiac', 'Access flow and heart'), ('guides/calc-kfre', 'Kidney failure risk')],
    qr=('guides/hemodialysis-access-lifeline', 'Access guide: open the Clinicians tab'),
    refs=['LOK', 'AITKEN', 'KDIGO24'])

C['rcm-pd-exchange-exit-site-log'] = dict(
    example=('A worked example: one day in the log',
             '<p>Ate Liza does four exchanges. In the evening the drain bag looks cloudy and her belly hurts.</p>'
             '<ul><li><b>She does not throw the bag away.</b> She calls her PD unit at once and brings the bag.</li>'
             '<li>She writes the time, the bag strength and "cloudy" in the log.</li>'
             '<li>She also notes that her exit site was clean that morning.</li></ul>'),
    numbers=[('My usual daily drain (ultrafiltration)', 'as my PD nurse taught me'), ('My target weight', 'kg'),
             ('My usual blood pressure', 'range'), ('PD unit phone, day and night', 'number')],
    today=['Redness, crust or discharge at the exit site', 'Weight up or swelling', 'Drain volume less than usual'],
    er=['A cloudy drain bag (call your PD unit now; keep the bag)', 'Belly pain with fever', 'Breathless lying flat'],
    teach=['What do I do if my drain bag is cloudy?', 'How do I clean my exit site?', 'What do I write after each exchange?', 'When do I call my PD unit?'],
    faq=[('Can my pet stay in the room during an exchange?', 'Keep pets out of the room during exchanges, as your PD nurse teaches.'),
         ('The exit site looks a little red. Is that an emergency?', 'Call your PD unit the same day; redness can be an early infection.')],
    clin=[('Unit targets and prevention (ISPD 2022 and 2023)', [
            'ISPD 2022: overall peritonitis rate no more than 0.40 episodes per year at risk; more than 80% of patients peritonitis-free per year (Li et al., 2022).',
            'ISPD 2022 also addresses contamination management, antibiotic prophylaxis before invasive procedures, training and retraining, and modifiable risks such as pets, hypokalemia and histamine-2 receptor antagonists (Li et al., 2022).',
            'Exit-site care and catheter-related infection follow the ISPD 2023 update (Chow et al., 2023).']),
          ('What to look at in this log', ['Falling ultrafiltration with weight gain (membrane, catheter or adherence problem).',
            'Repeated exit-site entries (recurrent infection).', 'Cloudy bags (every one needs a cell count and culture).']),
          ('Common pitfalls', ['Starting antibiotics before effluent samples.', 'Missing hypokalemia, a modifiable peritonitis risk named by ISPD 2022.'])],
    links=[('guides/calc-pd-adequacy', 'PD adequacy'), ('guides/calc-pd-glucose-absorption', 'PD glucose absorption'), ('drugs/', 'Drug Index')],
    qr=('guides/calc-pd-adequacy', 'PD adequacy calculator'),
    refs=['LI', 'CHOW'])

C['rcm-home-bp-weight-log'] = dict(
    custom='bp',
    numbers=[('My home blood pressure target', 'written by my doctor'), ('My call-today blood pressure', 'written by my doctor'),
             ('My usual weight', 'kg'), ('My monitor model', 'name')],
    today=['Your readings stay above the call-today number your doctor wrote', 'You feel dizzy when you stand up', 'Your weight rises quickly or your ankles swell'],
    er=['Chest pain or pressure', 'Sudden weakness of the face, arm or leg, or trouble speaking', 'Severe headache or confusion with a high reading'],
    teach=['How do I sit and where does the cuff go?', 'How many readings, and when?', 'Which arm can I never use if I am on hemodialysis?', 'Which numbers mean I call my doctor today?'],
    faq=[('My reading is high. Should I take an extra tablet?', 'No. Never change your medicines because of one reading. Call if readings stay above your call-today number.'),
         ('The first reading is always higher. Which do I write?', 'Write every reading. Your doctor reads the average and the trend.'),
         ('Can I use my smartwatch?', 'Not for treatment decisions. Use a validated upper-arm monitor.')],
    clin=[('Targets: measurement-bound', [
            'KDIGO 2024 (inheriting KDIGO 2021) suggests a systolic blood pressure below 120 mmHg for adults with hypertension and non-dialysis CKD, when tolerated ' + G % '2B' + ', using <b>standardized office</b> measurement; kidney transplant: below 130/80 (practice point); dialysis: no validated universal target (site guide).',
            'KDIGO gives no home blood pressure target. Do not derive one by subtracting a fixed value; write the patient\'s home target here yourself.']),
          ('Home monitoring protocol (AHA 2019)', [
            'Validated upper-arm oscillometric device with a correctly sized cuff; 2 readings at least 1 minute apart in the morning before medicines and 2 in the evening before bed; preferred period 7 days (28 readings), minimum 3 days (12 readings); first-day readings may be discarded (Muntner et al., 2019).']),
          ('White-coat and masked patterns', [
            'Home or ambulatory readings classify sustained, white-coat, masked and controlled patterns. In a pooled analysis cited by AHA 2019, white-coat hypertension on home monitoring was associated with higher cardiovascular risk (HR 1.42, 95% CI 1.06–1.91); white-coat effect in treated patients was not (HR 1.16) (Muntner et al., 2019; observational).',
            'Ambulatory monitoring is the reference standard for out-of-office assessment; use home monitoring when ambulatory monitoring is not available or tolerated (Muntner et al., 2019). Consider ambulatory monitoring when home and office readings disagree or nocturnal hypertension is suspected.']),
          ('Drug considerations', ['<b>Losartan:</b> no label dose adjustment by kidney function unless volume depleted; monitor potassium and creatinine (approved Drug Index tile).',
            'Recheck creatinine and electrolytes after each titration step (site guide).'])],
    links=[('guides/ckd-blood-pressure-target-standardized', 'BP target guide (Clinicians tab)'), ('guides/calc-bp-map', 'Blood pressure and MAP'),
           ('guides/calc-prevent-cvd', 'PREVENT risk'), ('guides/calc-proteinuria-uacr', 'Urine albumin-to-creatinine'), ('drugs/losartan', 'Losartan (Drug Index)')],
    qr=('guides/ckd-blood-pressure-target-standardized', 'BP guide: open the Clinicians tab'),
    refs=['MUNTNER', 'AHA2025', 'KDIGOBP', 'KDIGO24', 'STRIDEBP', 'VALIDATEBP'])

C['rcm-contrast-nsaid-alert-card'] = dict(
    example=('A worked example: Tito Ben needs a CT scan',
             '<p>Tito Ben has CKD. His doctor orders a CT scan with contrast dye for belly pain.</p>'
             '<ul><li>He shows this card and asks: <b>"Has my kidney function been checked recently?"</b></li>'
             '<li>His doctor checks his latest eGFR, decides whether he needs extra fluid through a drip before the scan, and whether to pause metformin.</li>'
             '<li>He gets the scan he needs, on time, and has the blood test his doctor asks for afterward.</li></ul>'),
    numbers=[('My latest eGFR', 'value and date'), ('Am I on dialysis?', 'yes / no'),
             ('Do I take metformin?', 'yes / no'), ('My kidney doctor\'s phone', 'number')],
    teach=['Why should I show this card before a scan with dye?', 'Which pain relievers should I avoid?', 'Should I skip a scan I need?'],
    faq=[('Should I refuse a CT scan with dye?', 'No. The kidney risk from dye given into a vein has been overstated in the past. Needed scans should be planned, not skipped.'),
         ('What about MRI dye (gadolinium)?', 'Tell the team you have kidney disease or are on dialysis; they choose the type of dye.'),
         ('Is paracetamol an NSAID?', 'No. Ask your doctor which pain reliever is right for you.')],
    clin=[('Iodinated contrast (ACR–NKF consensus, 2020)', [
            'Prophylaxis with intravenous normal saline is indicated for patients with AKI or eGFR below 30 who are not on maintenance dialysis; it may be considered at eGFR 30–44 in individual high-risk circumstances (Davenport et al., 2020). Consensus statements, not graded recommendations.',
            'The risk of contrast-induced AKI has been overstated because earlier studies lacked control groups (Davenport et al., 2020).']),
          ('Gadolinium (ACR–NKF consensus, 2021)', [
            'With group II agents, no nephrogenic systemic fibrosis occurred in 4,931 administrations to patients with eGFR below 30 (upper 95% bound 0.07%); dialysis initiation or alteration is likely unnecessary after group II or III agents (Weinreb et al., 2021).']),
          ('Drug considerations (approved Drug Index tiles, US labels)', [
            '<b>Metformin:</b> stop before or at the time of iodinated contrast in at-risk patients, per label.',
            '<b>Ibuprofen and other NSAIDs:</b> not recommended in advanced renal disease (label); monitor creatinine, potassium and blood pressure in CKD, and avoid with an ACE inhibitor or ARB plus a diuretic (Lapi et al., 2013, observational).']),
          ('Common pitfalls', ['Withholding a needed contrast study.', 'Scheduling dialysis after contrast without a volume indication.', 'Missing over-the-counter NSAIDs on the medicine history.'])],
    links=[('guides/calc-ci-aki-mehran', 'Contrast AKI risk (Mehran)'), ('drugs/metformin', 'Metformin'), ('drugs/ibuprofen', 'Ibuprofen'),
           ('drugs/interactions', 'Interaction checker'), ('guides/calc-egfr-ckd-epi', 'eGFR (CKD-EPI)')],
    qr=('guides/calc-ci-aki-mehran', 'Contrast AKI risk calculator'),
    refs=['DAVENPORT', 'WEINREB', 'METFORMIN_LABEL', 'IBUPROFEN_LABEL', 'LAPI'])

C['rcm-travel-transient-dialysis-checklist'] = dict(
    example=('A worked example: a trip to Davao',
             '<p>Mang Rudy, on hemodialysis three times a week, wants to attend a wedding in Davao in March.</p>'
             '<ul><li><b>In January (about 8 weeks before)</b> he tells his nephrologist and asks for clearance.</li>'
             '<li>He calls two units near the venue and asks what papers and tests they need, and by when.</li>'
             '<li>His unit sends the PSN endorsement form and his dialysis prescription; he gets written confirmation of his slots.</li>'
             '<li>He packs his medicines for the whole trip plus extra days, in his hand luggage.</li></ul>'),
    numbers=[('Target (dry) weight', 'kg'), ('Access type and arm', ''), ('Hepatitis B and C test dates', 'as the receiving unit requires'),
             ('Receiving unit and contact person', 'name and number')],
    teach=['How early do I start planning?', 'Which papers does the receiving unit need?', 'What do I do if a session is canceled while I travel?'],
    faq=[('Will PhilHealth cover sessions in another unit?', 'Ask both units and the PhilHealth desk before you go how the sessions will be counted.'),
         ('Can I skip a session while traveling?', 'No. Book every session; a missed session puts you at risk.')],
    clin=[('What the receiving unit needs from you', [
            'The Philippine Society of Nephrology (PSN) Hemodialysis Patient\'s Endorsement Form and the current prescription: dialyzer, duration, blood and dialysate flow, dialysate potassium, calcium and sodium, anticoagulation, target weight, access, recent laboratory results, medicines and allergies (PSN, 2024; PSN form).',
            'Hepatitis B surface antigen, hepatitis C antibody and HIV results with dates, as the receiving unit requires.']),
          ('Infection control', [
            'CDC 2001: hepatitis B surface antigen–positive patients are dialyzed in a separate room with dedicated machines and equipment (CDC, 2001).',
            'Philippine units keep a dedicated machine for hepatitis C–positive patients (local standard kept on this site).']),
          ('Common pitfalls', ['Serologies too old for the receiving unit.', 'No written confirmation of the slot.', 'A long gap between sessions on travel days.'])],
    links=[('downloads/psn-hd-endorsement-form.pdf', 'PSN endorsement form'), ('guides/calc-dialysis-prescription', 'Dialysis prescription'),
           ('guides/calc-dialysis-continuity-planner', 'Dialysis continuity planner')],
    qr=('downloads/psn-hd-endorsement-form.pdf', 'PSN endorsement form'),
    refs=['PSN', 'PSNFORM', 'CDC2001'])

C['rcm-philhealth-dialysis-transplant-benefits'] = dict(
    example=('A worked example: counting sessions',
             '<p>Aling Rosa is on hemodialysis three times a week. Three sessions a week for 52 weeks is 156 sessions, the yearly number on page 1.</p>'
             '<p>She asks the PhilHealth desk each quarter how many sessions she has used, writes it in the “Sessions used this year” box, and keeps copies of every form she signs.</p>'),
    numbers=[('Sessions used this year', 'as of date'), ('My PhilHealth number', 'number'), ('My category', 'member or dependent'),
             ('PhilHealth desk contact at my center', 'name and number')],
    teach=['Where do I check how many sessions I have used?', 'Which forms must I sign?', 'Who do I ask when the rules change?'],
    faq=[('The amount on this handout is different from what my center says.', 'Rules and amounts change. Your center\'s PhilHealth desk and PhilHealth itself have the current figure.'),
         ('Does PhilHealth cover peritoneal dialysis and transplant?', 'Yes, through Z benefit packages announced by PhilHealth; ask the desk which documents you need.')],
    clin=[('For the clinic', [
            'The hemodialysis benefits package agreement form (Annex A) is the patient\'s enrollment document (PhilHealth form).',
            'Figures on this handout are as announced in PhilHealth releases up to December 1, 2026; confirm current circulars before advising a patient.',
            'Post-transplant services are covered under PhilHealth Circular No. 2025-0012.',
            'Clinical abstracts for PhilHealth must state the diagnosis, dialysis dependence and dates the claim requires.'])],
    links=[('guides/calc-philhealth-claims-toolkit', 'PhilHealth claims toolkit'), ('guides/philhealth-z-packages', 'PhilHealth Z packages guide')],
    qr=('guides/calc-philhealth-claims-toolkit', 'PhilHealth claims toolkit'),
    refs=['PH_HD_FORM', 'PH_POSTKT'])

C['rcm-pre-transplant-workup-checklist'] = dict(
    example=('A worked example: keeping the work-up current',
             '<p>Kuya Jay finished his work-up in June. In December his transplant center asks for some tests to be repeated because they are now older than the center allows.</p>'
             '<p>He keeps every result in one folder, with the date written on each, and asks at every visit which tests are due again.</p>'),
    numbers=[('My blood type', ''), ('Date I was listed or referred', ''), ('Transplant coordinator', 'name and number'),
             ('Possible living donor', 'name, if any')],
    teach=['Which tests are still missing?', 'Which tests must be repeated, and when?', 'Who is my transplant coordinator?'],
    faq=[('Do I have to be on dialysis before a transplant?', 'Not always. Ask your nephrologist about referral before dialysis starts.'),
         ('Am I too old?', 'Age alone is not the deciding factor; your transplant team looks at your whole health.')],
    clin=[('Guideline', [
            'KDIGO 2020 guideline on the evaluation of kidney transplant candidates addresses access to transplantation, age, adherence, tobacco, diabetes, obesity, infections, malignancy, cardiac and peripheral arterial disease, and immunological and psychosocial assessment, rated with GRADE (Chadban et al., 2020). Grades are in the guideline and are not reproduced here.']),
          ('Practical points', ['Refer early, so that living-donor evaluation and preemptive transplantation are possible.',
            'Vaccinate before transplant: live vaccines are avoided after transplant.',
            'Keep serologies, cancer screening and cardiac testing within the center\'s validity windows.']),
          ('Drug considerations', ['<b>Tacrolimus</b> (after transplant) is dosed by trough level; many antibiotics and antifungals interact (approved Drug Index tile; Prograf label).'])],
    links=[('guides/kidney-transplant', 'Kidney transplant guide'), ('guides/calc-epts', 'EPTS'), ('guides/calc-kdpi-kdri', 'KDPI / KDRI'),
           ('guides/calc-transplant-coordinator-toolkit', 'Transplant coordinator toolkit'), ('drugs/tacrolimus', 'Tacrolimus (Drug Index)')],
    qr=('guides/calc-transplant-coordinator-toolkit', 'Transplant coordinator toolkit'),
    refs=['CHADBAN', 'PROGRAF'])

C['rcm-pregnancy-and-ckd'] = dict(
    example=('A worked example: planning ahead',
             '<p>Ana, 29, has IgA nephropathy and takes losartan. She and her husband want a baby next year.</p>'
             '<ul><li>She keeps using contraception and books a planning visit with her nephrologist.</li>'
             '<li>Her nephrologist reviews each medicine: losartan is to be stopped or changed before she tries to conceive.</li>'
             '<li>When pregnant, she will be offered low-dose aspirin and seen often by both teams.</li></ul>'),
    numbers=[('My latest creatinine', 'value and date'), ('My urine protein (UPCR or UACR)', 'value and date'),
             ('My blood pressure target in pregnancy', 'written by my doctor'), ('My obstetrician', 'name and number')],
    today=['New swelling of the face or hands', 'Blood pressure above the number your doctor wrote', 'Passing much less urine'],
    er=['Severe headache, blurred vision or seeing spots', 'Pain under the ribs on the right', 'Bleeding, or the baby moving much less'],
    teach=['Which of my medicines must change before I try to get pregnant?', 'Why is low-dose aspirin offered?', 'Which signs need the emergency room?'],
    faq=[('Can I breastfeed on my kidney medicines?', 'Many are compatible. Ask your team before delivery.'),
         ('Should I stop my medicines when I find out I am pregnant?', 'Do not stop on your own; call your team the same day.')],
    clin=[('UK Renal Association guideline on pregnancy and renal disease (Wiles et al., 2019)', [
            'Low-dose aspirin 75–150 mg in pregnancy to reduce the risk of preeclampsia ' + G % '1B' + '.',
            'Target blood pressure 135/85 mmHg or less during pregnancy, documented in the record ' + G % '1D' + '; labetalol, nifedipine and methyldopa may be used ' + G % '1B' + '; ACE inhibitors, ARBs and diuretics are not used to treat hypertension in pregnancy ' + G % '1B' + '.',
            'Women taking ACE inhibitors need a plan for discontinuation or conversion ' + G % '1B' + '; ARBs are discontinued before pregnancy ' + G % '1D' + '; mycophenolate, methotrexate and cyclophosphamide are not taken in pregnancy ' + G % '1B' + '.',
            'Assess kidney function by serum creatinine, because eGFR is not valid in pregnancy ' + G % '1C' + '; quantify proteinuria by UPCR or UACR ' + G % '1B' + '.',
            'Nephrotic-range proteinuria: offer low molecular weight heparin thromboprophylaxis in pregnancy and postpartum ' + G % '1D' + '. No NSAIDs postnatally ' + G % '1C' + '; planned early postpartum renal review ' + G % '1D' + '.',
            'USPSTF 2021 also recommends low-dose aspirin after 12 weeks for people at high risk of preeclampsia (US Preventive Services Task Force, 2021).']),
          ('Drug considerations', ['<b>Tacrolimus</b> levels change in pregnancy: check throughout pregnancy and immediately postpartum ' + G % '1C' + ' (Wiles et al., 2019).',
            'SGLT2 inhibitors and statins: see the labels cited on page 1.'])],
    links=[('guides/ckd-and-pregnancy', 'CKD and pregnancy guide (Clinicians tab)'), ('guides/calc-proteinuria-uacr', 'Urine albumin-to-creatinine'),
           ('drugs/interactions', 'Interaction checker'), ('drugs/tacrolimus', 'Tacrolimus (Drug Index)')],
    qr=('guides/ckd-and-pregnancy', 'Pregnancy guide: open the Clinicians tab'),
    refs=['WILES', 'USPSTF'])

C['rcm-herbal-supplement-safety-card'] = dict(
    example=('A worked example: a gift from abroad',
             '<p>Tita Remy receives a bottle of "kidney cleanse" capsules from a relative abroad. The label lists several herbs she does not recognize.</p>'
             '<ul><li>She does not start it. She writes it on page 2 and brings the bottle to her next visit.</li>'
             '<li>Her doctor checks whether it is registered with the FDA Philippines and what is in it.</li></ul>'),
    numbers=[('Products I take besides prescriptions', 'how many'), ('My latest eGFR', 'value and date'), ('My latest potassium', 'value and date')],
    teach=['Why can natural products harm the kidneys?', 'What do I do before I start any new product?', 'How do I check if a product is registered?'],
    faq=[('It is only a tea. Do I still need to say?', 'Yes. Teas and drinks can contain potassium or substances that affect your medicines.'),
         ('How do I check registration?', 'Your doctor or pharmacist can search the FDA Philippines verification portal with the product name.')],
    clin=[('Evidence', [
            'Aristolochic acid causes a progressive tubulointerstitial nephropathy and urothelial cancer; products have been mislabeled or substituted (Debelle et al., 2008).',
            'Reviews describe supplement-associated kidney injury through direct toxicity, interstitial nephritis, nephrolithiasis, rhabdomyolysis, electrolyte disturbance and adulteration (Gabardi et al., 2007; Isnard Bagnis et al., 2004).']),
          ('Practice', ['Ask about every product at every visit, without judgment, and record it on the medicine list.',
            'Check FDA Philippines registration; unregistered products are not in the site\'s Drug Index.',
            'Check interactions with transplant and anticoagulant drugs before any herbal product is continued.'])],
    links=[('drugs/', 'Drug Index (includes registered supplements)'), ('drugs/interactions', 'Interaction checker'), ('guides/herbal-nephropathy', 'Herbal nephropathy guide')],
    qr=('drugs/', 'Drug Index'),
    refs=['DEBELLE', 'GABARDI', 'ISNARD'])

# ======================================================================= ENGINE SET
C['rcm-lab-to-action-guide'] = dict(
    heat=True,
    numbers=[('eGFR (kidney filter)', 'what my team says'), ('Urine albumin-to-creatinine ratio (UACR)', ''), ('Potassium', ''),
             ('Bicarbonate', ''), ('Hemoglobin', ''), ('Phosphorus', '')],
    teach=['Which of my results changed, and what does that change mean?', 'Which color is it: red, amber or green?', 'What will my doctor do next, and when is my next test?'],
    faq=[('One result is high. Should I change my medicine?', 'No. Never change a prescription from a lab number. Call your doctor.'),
         ('Why test both blood and urine?', 'Blood (eGFR) shows how well the kidneys filter; urine (UACR) shows kidney damage. Both together set your risk.')],
    clin=[('KDIGO 2024 positions (grades as stated)', [
            'Creatinine-based eGFR in adults at risk, with creatinine–cystatin C when available ' + G % '1B' + '.',
            'An externally validated risk equation such as the Kidney Failure Risk Equation (KFRE) for CKD G3–G5 ' + G % '1A' + '.',
            'Renin–angiotensin system inhibitors for A2–A3 with diabetes ' + G % '1B' + ' or A3 without diabetes ' + G % '1B' + '.',
            'SGLT2 inhibitors: type 2 diabetes with CKD and eGFR ≥20 ' + G % '1A' + '; eGFR ≥20 with UACR ≥200 mg/g or heart failure ' + G % '1A' + '; eGFR 20–45 with UACR below 200 ' + G % '2B' + '.',
            'Nonsteroidal mineralocorticoid receptor antagonist for type 2 diabetes with eGFR above 25, normal potassium and albuminuria despite maximum tolerated renin–angiotensin blockade ' + G % '2A' + '.',
            'Statin with or without ezetimibe at age ≥50 and eGFR below 60 ' + G % '1A' + '.']),
          ('Anemia and mineral bone disorder', ['KDIGO 2026 anemia: never use an ESA to maintain hemoglobin at or above 115 g/L (site anemia guide).',
            'KDIGO 2017: lower high phosphorus toward the normal range.']),
          ('Drug considerations', ['<b>Finerenone:</b> start 10 mg at eGFR 25–59 or 20 mg at eGFR ≥60 if potassium ≤5.0 mEq/L; do not start below eGFR 25 (approved Drug Index tile, label).',
            '<b>Dapagliflozin:</b> may start 10 mg at eGFR ≥25 for CKD; not for glycemic control below eGFR 45 (approved tile, label).'])],
    links=[('guides/calc-egfr-ckd-epi', 'eGFR (CKD-EPI)'), ('guides/calc-kfre', 'Kidney failure risk'), ('guides/calc-sglt2i-eligibility', 'SGLT2 inhibitor eligibility'),
           ('guides/calc-uacr-trend', 'UACR trend'), ('drugs/finerenone', 'Finerenone'), ('drugs/interactions', 'Interaction checker')],
    qr=('guides/calc-kfre', 'Kidney Failure Risk Equation'),
    refs=['KDIGO24', 'KDIGO22DM', 'KDIGO_ANEMIA26'])

C['rcm-physical-activity-guide'] = dict(
    numbers=[('Minutes of activity this week', 'goal my team set'), ('Strength sessions this week', ''), ('Blood pressure before exercise', 'my safe range'),
             ('How hard it felt (Borg 6–20)', 'aim 11–13')],
    teach=['How many minutes a week am I aiming for, and how do I build up?', 'How do I know I am working at moderate effort?', 'Which signs mean I stop at once?'],
    faq=[('Can I exercise on dialysis days?', 'Many people can; ask your team, and avoid heavy exercise right after a session if you feel washed out.'),
         ('Can I lift weights with a fistula?', 'Ask your team about the access arm; protect it from heavy loads and pressure.')],
    clin=[('Guideline', [
            'KDIGO 2024 advises people with CKD to undertake moderate-intensity physical activity for a cumulative 150 minutes a week, or to a level compatible with cardiovascular and physical tolerance ' + G % '1D' + '.',
            'The Global Renal Exercise Network practical guide (Wilkinson et al., 2025) sets out prescribing by frequency, intensity, time and type.']),
          ('Evidence', ['Meta-analysis of intradialytic cycling (Young et al., 2018) reports effects on exercise capacity, quality of life, physical function and cardiovascular measures; outcomes are mostly surrogate and trials small.']),
          ('Refer and screen', ['Refer to rehabilitation for frailty, falls or sarcopenia; screen with the tools below.',
            'Cardiac evaluation before vigorous training follows general cardiology indications.'])],
    links=[('guides/calc-renal-rehabilitation-toolkit', 'Renal rehabilitation toolkit'), ('guides/calc-frailty-assessment', 'Frailty assessment'),
           ('guides/calc-sarcopenia-sarcf', 'Sarcopenia (SARC-F)'), ('guides/calc-exercise-hr-zones', 'Exercise heart-rate zones')],
    qr=('guides/calc-renal-rehabilitation-toolkit', 'Renal rehabilitation toolkit'),
    refs=['KDIGO24', 'WILKINSON'])

C['rcm-typhoon-disaster-preparedness-dialysis'] = dict(
    numbers=[('My dialysis unit and phone', ''), ('Backup unit and phone', ''), ('My target (dry) weight', 'kg'),
             ('My dialysis days and shift', ''), ('PD supplies at home', 'days\' worth')],
    teach=['What do I do when PAGASA raises a signal in my area?', 'What is in my go-bag?', 'What do I eat and drink if a session is missed?', 'Where do I go if my unit is closed?'],
    faq=[('Should I ask for an earlier session before the storm?', 'Ask your unit; many units move sessions earlier before a typhoon.'),
         ('The power is out. Can I still do PD?', 'Manual exchanges do not need power; ask your PD unit to teach you before typhoon season.')],
    clin=[('Evidence', [
            'After Hurricane Katrina, missed dialysis sessions were associated with more hospitalization (Anderson et al., 2009; observational).',
            'Before Hurricane Sandy, dialysis given early was associated with fewer emergency visits and hospitalizations (Lurie et al., 2015; observational).',
            'Hurricanes were associated with higher mortality among patients receiving dialysis (Blum et al., 2022; observational).']),
          ('Unit preparedness', ['Keep a patient list with contacts, access, prescriptions and serologies; agree on partner units; plan early dialysis before landfall (Sever et al., 2024).',
            'Teach the 3-day emergency diet and the emergency needle disconnection before the season.'])],
    links=[('guides/calc-dialysis-continuity-planner', 'Dialysis continuity planner'), ('academy/emergency-readiness', 'Emergency Readiness'),
           ('downloads/three-day-emergency-kidney-diet.pdf', 'Three-day emergency kidney diet')],
    qr=('guides/calc-dialysis-continuity-planner', 'Dialysis continuity planner'),
    refs=[])

C['rcm-viral-infections-vaccinations-ckd'] = dict(
    numbers=[('Hepatitis B surface antigen (HBsAg)', 'result and date'), ('Hepatitis B antibody (anti-HBs)', 'level and date'),
             ('Hepatitis C antibody', 'result and date'), ('Last flu vaccine', 'date'), ('Pneumococcal vaccine', 'type and date')],
    teach=['Which vaccines am I due for this year?', 'What does my hepatitis B antibody level mean?', 'Which vaccines must I avoid after a transplant?'],
    faq=[('Can I get vaccines on a dialysis day?', 'Usually yes; ask your unit. Vaccines are given in the arm without the access.'),
         ('Why do I need more hepatitis B shots than other people?', 'Kidney disease weakens the vaccine response, so the dose and schedule are different.')],
    clin=[('Hemodialysis units (CDC, 2001)', [
            'Test susceptible patients monthly for HBsAg; test anti-HBs 1–2 months after the last vaccine dose; responders are retested annually and given a booster when anti-HBs falls below 10 mIU/mL.',
            'HBsAg-positive patients are dialyzed in a separate room with dedicated machines, equipment and supplies.',
            'Philippine local standard kept on this site: a dedicated machine for hepatitis C–positive patients.']),
          ('Transplant', ['Live vaccines are avoided after transplant; vaccinate before transplant (Danziger-Isakov &amp; Kumar, 2019; Rubin et al., 2014).']),
          ('Drug considerations', ['<b>Valacyclovir</b> is dose-reduced by CrCl and given after hemodialysis (approved Drug Index tile, label).'])],
    links=[('downloads/rcm-dialysis-vaccination-tracker.pdf', 'Vaccination tracker'), ('drugs/valacyclovir', 'Valacyclovir (Drug Index)'), ('drugs/', 'Drug Index')],
    qr=('downloads/rcm-dialysis-vaccination-tracker.pdf', 'Vaccination tracker (PDF)'),
    refs=['CDC2001'])

C['aki-akd-90-day-recovery-planner'] = dict(
    numbers=[('My baseline creatinine', 'value and date'), ('Today\'s creatinine', 'value'), ('Ratio: today ÷ baseline', 'my clinician fills in'),
             ('UACR at about 3 months', 'value and date')],
    faq=[('My creatinine is normal again. Am I healed?', 'Not necessarily. A normal creatinine does not prove the kidney has fully healed, which is why the Day-90 check also tests the urine.'),
         ('When do I restart my blood pressure medicines?', 'Only when your clinician says, usually with a blood test 1–2 weeks after restarting.')],
    clin=[('KDIGO 2026 public-review draft (thresholds draft-derived)', [
            'Complete resolution: creatinine or cystatin C below 1.2 × baseline; partial: 1.2 to below 1.5 × baseline. Never classify in non-steady state.',
            'Follow-up tiers: urgent (same day to 72 hours), early (1–2 weeks: stage 2–3, discharge creatinine ≥1.2 × baseline, any temporary dialysis), standard (by 30 days), and a universal day-90 assessment with eGFR, UACR, blood pressure, volume and medicine review.',
            'Resume renin–angiotensin system inhibitors when indicated ' + G % '1B, draft' + '; check creatinine and potassium about 1–2 weeks after restart; a rise above 30% within 4 weeks warrants evaluation.']),
          ('Dialysis-requiring AKI', ['Assess endogenous function at least weekly in the first month, avoid intradialytic hypotension, and code "recovery under assessment" (Vijayan et al., 2025; site guide).']),
          ('Refer', ['Dialysis-requiring AKI, persistent creatinine ≥1.5 × baseline, eGFR below 30, A3 albuminuria, nephritic sediment, recurrent AKI, or no timely monitoring.']),
          ('Drug considerations', ['<b>Metformin</b> generally at eGFR ≥30, at most 1,000 mg/day at 30–44 (approved tile). SGLT2 inhibitors once eating, without ketosis and volume stable. Usually avoid NSAIDs.'])],
    links=[('guides/aki-does-not-end-at-discharge', 'AKI guide (Clinicians tab)'), ('guides/calc-post-aki-followup', 'Post-AKI follow-up'), ('guides/calc-aki-staging', 'AKI staging')],
    qr=('guides/aki-does-not-end-at-discharge', 'AKI guide: open the Clinicians tab'),
    refs=['KDIGO_AKI26', 'VIJAYAN'])

C['ckd-anemia-kdigo-2026-handout'] = dict(
    clin=[('KDIGO 2026 anemia in CKD (as summarized in the site guide; grades in the guideline)', [
            'Test at least annually in CKD G3, twice a year in G4 and every 3 months in G5 or on dialysis. Start with a complete blood count, reticulocytes, ferritin and transferrin saturation (TSAT).',
            'Hemodialysis: start iron when ferritin ≤500 ng/mL and TSAT ≤30%; intravenous iron suggested. Non-dialysis CKD or peritoneal dialysis: ferritin below 100 with TSAT below 40%, or ferritin 100 to below 300 with TSAT below 25%; oral or intravenous.',
            'Withhold routine iron at ferritin above 700 ng/mL or TSAT ≥40%.',
            'On dialysis, consider an erythropoiesis-stimulating agent (ESA) at hemoglobin ≤90–100 g/L after reversible causes are addressed; never use an ESA to maintain hemoglobin at or above 115 g/L.',
            'Transfuse for symptoms, not a fixed hemoglobin; avoid transfusion in transplant candidates.']),
          ('Drug considerations', ['<b>Epoetin alfa:</b> start when hemoglobin is below 10 g/dL; reduce or interrupt if it approaches or exceeds 11 g/dL (approved Drug Index tile, label).',
            '<b>Oral iron (iron polymaltose):</b> no kidney dose change; on hemodialysis KDIGO 2026 prefers intravenous iron (approved tile).'])],
    links=[('guides/anemia-management', 'Anemia guide (Clinicians tab)'), ('guides/calc-iron-status-tsat', 'Iron status (TSAT)'), ('guides/calc-esa-dose-adjustment', 'ESA dose adjustment'), ('drugs/epoetin-alfa', 'Epoetin alfa'),
           ('downloads/rcm-know-your-ckd-stage.pdf', 'Know your CKD stage (KDIGO chart)')],
    qr=('guides/anemia-management', 'Anemia guide: open the Clinicians tab'),
    refs=['KDIGO_ANEMIA26'])

C['ckd-anemia-kdigo-2026-reference'] = dict(
    clin=[('Pitfalls before escalating an ESA', [
            'Absolute iron deficiency, B12 or folate deficiency, underdialysis, severe hyperparathyroidism, inflammation and occult bleeding.',
            'Ferritin above 500 ng/mL does not exclude iron-restricted erythropoiesis; ferritin below 45 ng/mL warrants evaluation for blood loss (site guide summary of KDIGO 2026).',
            'Pure red cell aplasia: stop all ESAs; do not switch brands.']),
          ('Dose review', ['Adjust no more often than every 4 weeks; reduce by 25–50% if hemoglobin rises more than 10 g/L in 2–4 weeks; check hemoglobin every 2–4 weeks after a change (site guide).'])],
    links=[('guides/calc-eri', 'ESA resistance index'), ('guides/calc-iv-iron-dose', 'IV iron dose'), ('guides/calc-iron-deficit-ganzoni', 'Iron deficit (Ganzoni)')],
    qr=('guides/calc-esa-dose-adjustment', 'ESA dose adjustment'),
    refs=['KDIGO_ANEMIA26'])

STAFF = 'staff'
C['rcm-dialysis-vaccination-tracker'] = dict(
    staff=[('How to use it', ['One per-patient record in the chart and one roster row per patient; update every quarter.']),
           ('What the data mean', ['Coverage = vaccinated eligible patients ÷ all eligible patients. Exclude only patients who are not eligible (for example, documented immunity or a contraindication) and record the reason.']),
           ('Thresholds as the sources state them', [
            'Unit target in this tracker: 90% or more of eligible patients (site QAPI field manual, Section 6.5).',
            'CDC 2001 (hemodialysis): monthly HBsAg for susceptible patients; anti-HBs 1–2 months after the series; annual anti-HBs in responders with a booster when it falls below 10 mIU/mL (CDC, 2001).'])],
    refs=['CDC2001'])
C['rcm-ich-cahps-patient-experience-survey'] = dict(
    staff=[('How to use it', ['Offer it to every patient; patients or caregivers fill it in themselves, anonymously. Staff do not fill it in for patients.']),
           ('What the data mean', ['The official In-Center Hemodialysis CAHPS survey (US) has three composite scales, Nephrologists\' Communication and Caring (7 items), Quality of Dialysis Center Care and Operations (22 items) and Providing Information to Patients (11 items), plus global ratings of the kidney doctor, the staff and the center (Weidmer et al., 2014). This local form follows those domains; its scores are for local tracking, not comparison with official results.',
            'Report each item as the share of respondents choosing the most favorable answer, with the number who answered (local method).']),
           ('Thresholds', ['The source sets no pass mark. Track your own trend quarter to quarter and act on items that fall.'])],
    refs=['WEIDMER'])
C['rcm-qapi-data-pack-workbook'] = dict(
    staff=[('How to use it', ['Close the month\'s charts, fill each domain once, type once into the online Scorecard.']),
           ('What the data mean', ['Keep the same numerator and denominator definitions every month, so a change reflects care, not counting.',
            'Use a run chart: look for shifts and trends, not single points.']),
           ('Thresholds as the sources state them', ['Peritoneal dialysis: no more than 0.40 peritonitis episodes per year at risk; more than 80% peritonitis-free per year (Li et al., 2022).',
            'Other targets: those printed in each section of this workbook and in your unit policy. The CMS Conditions for Coverage require a QAPI program but do not set the numeric targets themselves.'])],
    refs=['LI'])
C['rcm-qapi-grievance-complaint-log'] = dict(
    staff=[('How to use it', ['One form per incident: intake, investigation, corrective action, then one row in the monthly log.']),
           ('What the data mean', ['Count grievances by category every month; a rising category is a system problem to investigate, not a person to blame.',
            'Patients must be able to complain without fear of reprisal; record how the patient was told the outcome.']),
           ('Thresholds', ['Timeframes to acknowledge and resolve follow your unit policy; the sources cited here set no national numeric target.'])],
    refs=[])

# BP extra sections (Dr. Rivero, Dec 1 2026)
BP_EXTRA = dict(
    proper=['<b>Rest 5 minutes</b>, seated, before the first reading.', '<b>Back supported, feet flat on the floor, legs uncrossed.</b>',
            '<b>Arm supported</b> on a table, with the cuff at heart level.', '<b>Correct cuff size</b>, on the bare upper arm, just above the bend of the elbow.',
            '<b>No caffeine, exercise or smoking</b> for 30 minutes before. <b>Empty your bladder</b> first.', '<b>Do not talk or text</b> during the rest or the reading.',
            '<b>Take 2 readings at least 1 minute apart</b> in the morning before your blood pressure medicines, and 2 in the evening before bed.',
            '<b>For 7 days before a visit</b> (at least 3 days), and <b>write down every reading</b>.',
            '<b>On hemodialysis: never on the fistula or graft arm.</b> Use the other arm.'],
    devices=[('Upper-arm automatic (oscillometric)', 'Easy; stores readings; recommended for home use', 'Must be validated; needs the right cuff size', 'Almost everyone', 'Preferred'),
             ('Wrist', 'Small; fits very large arms', 'Accurate only with the wrist at heart level and the sensor over the artery', 'Only if the upper arm cannot be used', 'Use with caution'),
             ('Finger', 'Convenient', 'Readings often lower than in the clinic', 'No one: not for diagnosis or treatment', 'Not recommended'),
             ('Manual (aneroid or mercury) with stethoscope', 'Reference method in trained hands', 'Needs training; aneroid gauges lose calibration, especially if dropped', 'Trained users', 'Clinic use')],
)
