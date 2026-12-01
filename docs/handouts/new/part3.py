"""Handouts 11-15: PhilHealth benefits, pre-transplant work-up, kidney stones, pregnancy and CKD, herbal safety."""
from common import Form, sec, box, ul, p, two, three, steps, steps2, lang4, imgph, card, cardrow
from refs import refs


# ------------------------------------------------------------------ 11. PhilHealth benefits
def philhealth():
    f = Form('ph')
    m = dict(slug='wgmr-philhealth-dialysis-transplant-benefits',
             title='PhilHealth Benefits for Dialysis and Kidney Transplant',
             doc_title='PhilHealth Dialysis and Transplant Benefits',
             subject='PhilHealth benefits for hemodialysis, peritoneal dialysis and kidney transplantation as announced by PhilHealth and current as of December 1, 2026: package amounts, what is covered, eligibility, PhilHealth Dialysis Database registration, and a fillable checklist. Confirm with PhilHealth.',
             keywords='PhilHealth, hemodialysis benefit, 156 sessions, 6,350, peritoneal dialysis Z benefit, kidney transplant Z benefit, PhilHealth Dialysis Database, Philippines',
             guide='guides/philhealth-z-packages',
             more_guides=[('guides/zero-balance-billing-philhealth', 'Zero balance billing'),
                          ('academy/patients-care-partners-10-understand-philippine-benefits-and-treatment-costs', 'Benefits and treatment costs (Academy)')],
             tools=[('guides/calc-philhealth-claims-toolkit', 'PhilHealth claims toolkit')],
             tag='Patient guide · Philippine coverage', tag_color='amber', emoji='🏥',
             hero_title='PhilHealth Benefits for<br><em>Dialysis and Transplant</em>',
             hero_sub='What PhilHealth has announced for hemodialysis, peritoneal dialysis and kidney transplant,<br><em>as of December 1, 2026</em>. Rules and amounts change: always confirm with PhilHealth.',
             stats=[('₱6,350', 'per hemodialysis session'), ('156', 'hemodialysis sessions a year'), ('₱990,600', 'hemodialysis coverage a year')])

    hd = '''<table class="nh-tbl">
<tr><th style="width:52mm">Item</th><th>What PhilHealth announced</th></tr>
<tr><td class="lbl">Rate</td><td>The Philippine Health Insurance Corporation (PhilHealth) pays ₱6,350 per hemodialysis session, effective October 9, 2024</td></tr>
<tr class="alt"><td class="lbl">Sessions</td><td>Up to 156 sessions a year (three a week for 52 weeks): up to ₱990,600 a year</td></tr>
<tr><td class="lbl">Who qualifies</td><td>Members and qualified dependents with chronic kidney disease stage 5 (CKD5) who are registered in the PhilHealth Dialysis Database (PDD)</td></tr>
<tr class="alt"><td class="lbl">What the rate includes</td><td>Medicines for anemia and anticoagulation, laboratory tests, supplies such as dialyzers, dialysis solutions and the dialysis kit, and administrative costs. PhilHealth’s stated aim is to remove copayments.</td></tr>
</table>'''
    pd = '''<table class="nh-tbl">
<tr><th style="width:52mm">Group</th><th>Yearly benefit announced (effective January 1, 2025)</th></tr>
<tr><td class="lbl">Adults: continuous ambulatory PD (CAPD)</td><td>₱389,640 or ₱510,140, depending on the PD solutions needed per day</td></tr>
<tr class="alt"><td class="lbl">Children: CAPD</td><td>₱510,000 to ₱765,210</td></tr>
<tr><td class="lbl">Children: automated PD (APD)</td><td>₱763,000 to about ₱1.2 million</td></tr>
<tr class="alt"><td class="lbl">Conditions</td><td>CKD5, registered in the PDD, meets membership rules, follows the treatment plan and follow-up visits, and never shares, sells or gives away PD solutions</td></tr>
</table>'''
    kt = ul(['<b>Living donor transplant:</b> raised from ₱600,000 to <b>over ₱1 million</b> (January 2025 announcement).',
             '<b>Deceased donor transplant:</b> about <b>₱2.14 million</b> (January 2025 announcement).',
             '<b>After the transplant:</b> PhilHealth Circular No. 2025-0012 extends coverage to post-transplant services. Ask your transplant center what it covers for you.'])
    page1 = (
        sec(1, 'Hemodialysis <em>(HD)</em>', hd, divider=False)
        + sec(2, 'Peritoneal dialysis <em>(PD) Z benefit</em>', pd, 'teal')
        + sec(3, 'Kidney transplant <em>Z benefit</em>', kt
              + p('Exact transplant amounts depend on the donor type and the treatment used; the transplant center’s PhilHealth coordinator can give you the figure for your case.', 'nh-small'), 'green')
    )
    chk = f.chklist([
        'Active PhilHealth membership or qualified-dependent status (check your contributions)',
        'Member Data Record (MDR) or PhilHealth ID, and a valid government ID',
        'Registered in the PhilHealth Dialysis Database (PDD) by my dialysis center',
        'Treated at a PhilHealth-accredited dialysis, PD or transplant center',
        'For PD: Z benefit application started by the accredited PD center; renew as the center instructs',
        'For transplant: met the center’s evaluation and eligibility rules (ask the coordinator)',
        'I keep copies of every statement of account and ask for an itemized bill if I am charged',
        'Sessions used this year are tracked, so I know how many of the 156 remain'])
    ask = ul(['How many PhilHealth-covered sessions have I used this year?',
              'Is anything in my bill not covered by the package? Why?',
              'Which documents do I need to renew or to move to another center?',
              'If I am admitted to the hospital, how is my dialysis session filed?'])
    page2 = (
        sec(4, 'My PhilHealth checklist', chk + two(f.line('PhilHealth number:', 'no'), f.line('Center PhilHealth desk contact:', 'desk')), divider=False)
        + sec(5, 'Questions to ask your center’s PhilHealth desk', ask, 'blue')
        + box('amber', 'Confirm before you rely on these figures',
              'These amounts come from PhilHealth news releases and circulars available on December 1, 2026. PhilHealth may change them. Check <a href="https://www.philhealth.gov.ph">philhealth.gov.ph</a>, the PhilHealth office, or your center’s PhilHealth desk.')
    )
    pages = [('PhilHealth Benefits for Dialysis and Transplant', page1), ('My PhilHealth Checklist', page2)]
    return m, pages, refs('PH_HD_2024', 'PH_HD_2025', 'PH_HD_FORM', 'PH_PD_2025', 'PH_KT_2025', 'PH_POSTKT')


# ------------------------------------------------------------------ 12. Pre-transplant work-up checklist
WORKUP = [
    ('Matching and blood group', [
        'Blood type (ABO)', 'Tissue typing (human leukocyte antigen, HLA)', 'HLA antibody screen',
        'Crossmatch with your donor (repeated close to surgery)']),
    ('Infection tests', [
        'Human immunodeficiency virus (HIV) test', 'Hepatitis B tests (HBsAg, anti-HBs, anti-HBc)', 'Hepatitis C antibody',
        'Cytomegalovirus (CMV) antibody', 'Epstein–Barr virus (EBV) antibody', 'Chickenpox (varicella) antibody',
        'Syphilis test', 'Tuberculosis screening (blood or skin test, chest X-ray)',
        'Other tests your center adds (for example, for parasites common in the Philippines)']),
    ('Heart and blood vessels', [
        'Electrocardiogram (ECG)', 'Echocardiogram, if your center asks', 'Stress test or heart scan, if you are at higher risk',
        'Check of leg and pelvic blood vessels, if needed']),
    ('Cancer screening (as for anyone your age)', [
        'Cervical (Pap or human papillomavirus, HPV, test) and breast screening, for women', 'Colon screening', 'Prostate check, if your doctor advises',
        'Skin check']),
    ('General health', [
        'Complete blood count, chemistry, urinalysis', 'Diabetes check (glycated hemoglobin, HbA1c), if you have diabetes', 'Chest X-ray',
        'Abdominal ultrasound, if your center asks', 'Dental check, if your center asks', 'Weight, fitness and frailty assessment', 'Stop smoking plan, if you smoke']),
    ('Vaccines (finish before transplant)', [
        'Review of all vaccines with your team', 'Live vaccines given before transplant if you need them (not after)']),
    ('You and your support', [
        'Psychosocial assessment: support at home, mood, finances', 'Understanding of lifelong anti-rejection medicines',
        'Transplant education session for you and your family']),
]


def transplant_workup():
    f = Form('tx')
    m = dict(slug='wgmr-pre-transplant-workup-checklist',
             title='Getting Ready for a Kidney Transplant: Work-Up Checklist',
             doc_title='Pre-Transplant Work-Up Checklist',
             subject='A fillable checklist of the tests and assessments commonly done before a kidney transplant, based on the KDIGO guideline on the evaluation of transplant candidates: matching, infection tests, heart, cancer screening, general health, vaccines and support. Your transplant center may add or skip tests.',
             keywords='kidney transplant evaluation, work-up, HLA, crossmatch, infection screening, cancer screening, vaccines, KDIGO, transplant candidate',
             guide='guides/kidney-transplant',
             more_guides=[('guides/transplant-prehabilitation', 'Transplant prehabilitation'),
                          ('academy/patients-care-partners-23-prepare-for-a-kidney-transplant-evaluation', 'Prepare for the evaluation (Academy)')],
             tools=[('guides/calc-transplant-coordinator-toolkit', 'Transplant coordinator toolkit')],
             tag='Patient checklist · Transplant', tag_color='green', emoji='🫘',
             hero_title='Getting Ready for a<br><em>Kidney Transplant</em>',
             hero_sub='The tests and visits most transplant centers ask for before listing or surgery.<br><em>Your transplant center may add or skip tests</em>: follow its list first.')

    def block(title, items):
        rows = ''.join('<tr><td>%s</td><td class="c">%s</td><td>%s</td><td>%s</td></tr>' % (it, f.c('d'), f.i('dt'), f.i('r')) for it in items)
        return ('<table class="nh-tbl log"><tr><th>%s</th><th style="width:13mm" class="c">Done</th><th style="width:25mm">Date</th>'
                '<th style="width:48mm">Result / note</th></tr>%s</table>' % (title, rows))
    intro = p('Before a transplant, your team checks that surgery is safe, that a donor kidney is a good match, and that no hidden infection or cancer could flare once anti-rejection medicines lower your defenses. '
              'Tick each item when it is done and keep copies of every result in one folder.')
    page1 = (sec(1, 'How to use this checklist', intro + two(f.line('Name:', 'n'), f.line('Transplant center:', 'c'))
                 + two(f.line('Coordinator and phone:', 'co'), f.line('Possible donor:', 'dn')), divider=False)
             + sec(2, 'Tests and checks', ''.join(block(t, i) for t, i in WORKUP[:3]), 'blue'))
    page2 = (sec(3, 'Tests and checks <em>(continued)</em>', ''.join(block(t, i) for t, i in WORKUP[3:]), divider=False)
             + box('teal', 'While you wait', 'Keep going to dialysis and clinic visits, take your medicines, stay as active as your team allows, keep your vaccines up to date, and tell the center at once about any infection, hospital stay or blood transfusion.'))
    pages = [('Pre-Transplant Work-Up: Matching, Infections, Heart', page1), ('Cancer Screening, General Health, Vaccines and Support', page2)]
    return m, pages, refs('CHADBAN')


# ------------------------------------------------------------------ 13. Kidney stone prevention
def stones():
    f = Form('st')
    m = dict(slug='wgmr-kidney-stone-prevention',
             title='Preventing Kidney Stones: Fluids, Food and Follow-Up',
             doc_title='Preventing Kidney Stones',
             subject='How to lower the chance of another kidney stone: urine volume goal, salt, calcium, oxalate, animal protein, fruits and vegetables, stone analysis and 24-hour urine testing, Filipino food tips and warning signs, based on the AUA and EAU guidelines. People with heart failure, advanced CKD or on dialysis follow their own team.',
             keywords='kidney stones, nephrolithiasis, prevention, urine volume, oxalate, calcium, sodium, citrate, 24-hour urine, Filipino diet',
             guide='guides/managing-kidney-stones',
             more_guides=[('guides/calcium-disorders-and-kidney-stones', 'Calcium disorders and stones')],
             tools=[('guides/calc-stone-prevention-fluid', 'Stone prevention fluid planner'),
                    ('guides/calc-stone-recurrence-cari', 'Stone recurrence risk'), ('guides/calc-stone-passage-risk', 'Stone passage estimate')],
             tag='Patient guide · Kidney stones', tag_color='blue', emoji='💎',
             hero_title='Preventing <em>Kidney Stones</em>',
             hero_sub='Once you have had a stone, another is common. Fluids, a few food changes and the right tests<br>lower the chance. <em>The plan depends on your stone type and your kidneys.</em>',
             stats=[('≥ 2.5 L', 'urine a day: the AUA goal for most stone formers'), ('Normal', 'calcium intake from food: do not cut it'), ('Less', 'salt and animal protein')])

    page1 = (
        sec(1, 'Fluids: the <em>first step</em>', two(
            ul(['The American Urological Association (AUA) guideline advises drinking enough to pass <b>at least 2.5 liters of urine a day</b>.',
                'Spread drinks through the day; pale yellow urine is a quick home check. In hot weather or with heavy sweating, you need more.',
                'In a 5-year Italian trial, people who drank more water had fewer repeat stones than those who did not.']),
            box('amber', 'Not for everyone', 'If you have <b>heart failure, advanced chronic kidney disease (CKD) or are on dialysis</b>, do not follow this fluid goal: your own team sets how much you may drink.')), divider=False)
        + sec(2, 'Food changes that help', '''<table class="nh-tbl">
<tr><th style="width:44mm">Change</th><th>What the guidelines say, in plain words</th></tr>
<tr><td class="lbl">Less salt</td><td>Salt makes the kidneys pass more calcium into the urine. Go easy on patis, toyo, bagoong, instant noodles, chips and canned or processed meats.</td></tr>
<tr class="alt"><td class="lbl">Keep calcium normal</td><td>Do not cut milk, cheese or other calcium foods: calcium from food binds oxalate in the gut. For calcium stone formers with high urine calcium, the AUA suggests about 1,000 to 1,200 mg of calcium a day from food.</td></tr>
<tr><td class="lbl">Less oxalate, if your urine oxalate is high</td><td>Limit high-oxalate foods such as kangkong, talbos ng kamote, nuts, dark chocolate and chocolate drinks.</td></tr>
<tr class="alt"><td class="lbl">Less animal protein</td><td>Large servings of meat, organ meats and seafood raise urine calcium and uric acid. Keep portions moderate.</td></tr>
<tr><td class="lbl">More fruits and vegetables</td><td>They raise urine citrate, a natural stone blocker; citrus such as calamansi and dalandan are good choices (unless your team limits potassium).</td></tr>
</table>''', 'green')
        + sec(3, 'Find out why you form stones', ul([
            '<b>Stone analysis:</b> strain your urine when a stone is passing and bring the stone in; knowing its type guides prevention.',
            '<b>Blood tests</b> and, for people at higher risk of repeat stones, <b>24-hour urine collections</b> measure volume, calcium, oxalate, citrate, uric acid and sodium.',
            '<b>Medicines</b> such as a thiazide, potassium citrate or allopurinol may be added when tests show a reason; your doctor decides which, if any.']), 'blue')
    )
    plan = (two(f.line('My stone type:', 't'), f.line('Date of last stone:', 'd'))
            + two(f.line('24-hour urine done on:', 'u'), f.line('My urine volume goal (from my team):', 'g'))
            + two(f.line('Medicines for stones:', 'm'), f.line('Next check-up:', 'n')))
    day = ('<table class="nh-tbl log"><tr><th style="width:44mm">Day</th>' + ''.join('<th class="c">%s</th>' % d for d in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
           + '</tr>' + ''.join('<tr><td class="lbl">%s</td>%s</tr>' % (r, ''.join('<td class="c">%s</td>' % f.c('w') for _ in range(7)))
                              for r in ['Urine pale all day', 'Drinks spread through the day', 'Low-salt meals', 'Fruit or vegetables at each meal']) + '</table>')
    page2 = (
        sec(4, 'My stone prevention plan', plan, divider=False)
        + sec(5, 'My weekly check', day, 'green')
        + box('red', 'Go to the emergency room now if',
              'you have stone pain <b>with fever or chills</b> (an infected, blocked kidney is an emergency), pain you cannot control, vomiting so you cannot keep fluids down, or you pass little or no urine.')
    )
    m['figure'] = dict(file='handout-kidney-stone-prevention-plate.png', plain_title='Stone Prevention at a Glance',
        title='Stone Prevention <em>at a Glance</em>', sub='Fluids first, then less salt, normal calcium and more fruits and vegetables.',
        alt='Infographic of kidney stone prevention: urine color check, less salt, normal calcium, less oxalate and animal protein, more fruits and vegetables',
        cap='If you have heart failure, advanced CKD or are on dialysis, your own team sets how much you may drink.')
    pages = [('Preventing Kidney Stones', page1), ('My Stone Prevention Plan', page2)]
    import part5
    pages = part5.wire(m, pages, m['slug'], part5.STONES, 6)
    return m, pages, refs('PEARLE', 'SKOL', 'BORGHI', 'KDIGO24', 'DRUGINDEX', 'RCM_FOOD')


# ------------------------------------------------------------------ 14. Pregnancy and CKD
def pregnancy():
    f = Form('pg')
    m = dict(slug='wgmr-pregnancy-and-ckd',
             title='Pregnancy and Kidney Disease: Planning Ahead',
             doc_title='Pregnancy and Kidney Disease',
             subject='Planning a pregnancy with chronic kidney disease, dialysis or a kidney transplant: pre-pregnancy counseling, medicines to stop or switch before conception, low-dose aspirin, blood pressure, warning signs of preeclampsia, and a fillable planning checklist. Plan with your nephrologist and obstetrician.',
             keywords='pregnancy, chronic kidney disease, preconception counseling, preeclampsia, aspirin, ACE inhibitor, ARB, mycophenolate, kidney transplant, contraception',
             guide='guides/ckd-and-pregnancy',
             more_guides=[('guides/lupus-nephritis', 'Lupus nephritis'), ('guides/kidney-transplant', 'Kidney transplant')],
             tools=[('drugs/', 'Drug Index (pregnancy sections of each label)'), ('drugs/interactions', 'Interaction checker')],
             tag='Patient guide · Women’s health', tag_color='purple', emoji='🤰',
             hero_title='Pregnancy and <em>Kidney Disease</em>:<br>Planning Ahead',
             hero_sub='Many women with kidney disease have healthy babies, and planning makes the biggest difference.<br><em>Plan together with your nephrologist and obstetrician before you try.</em>')

    meds = '''<table class="nh-tbl">
<tr><th style="width:56mm">Medicine</th><th>What the guideline or label says</th></tr>
<tr><td class="lbl">Mycophenolate (CellCept, Myfortic), methotrexate, cyclophosphamide</td><td>Not taken in pregnancy (they can harm the baby). Mycophenolate is stopped <b>before</b> pregnancy; your team switches it to a pregnancy-safe medicine weeks ahead.</td></tr>
<tr class="alt"><td class="lbl">Angiotensin-converting enzyme (ACE) inhibitors (“-pril”)</td><td>Your doctor makes a plan to stop or switch them, either before trying or as soon as pregnancy is confirmed. They are not used to treat blood pressure in pregnancy.</td></tr>
<tr><td class="lbl">Angiotensin receptor blockers (ARBs, “-sartan”)</td><td>Stopped before pregnancy.</td></tr>
<tr class="alt"><td class="lbl">Sodium–glucose cotransporter 2 (SGLT2) inhibitors (“-gliflozin”)</td><td>The dapagliflozin label does not recommend use in the second and third trimesters; ask before you try.</td></tr>
<tr><td class="lbl">Statins (“-statin”)</td><td>The atorvastatin label says to stop when pregnancy is recognized; ask before you try.</td></tr>
<tr class="alt"><td class="lbl">Sirolimus, everolimus, rituximab</td><td>Avoided in pregnancy when other options exist.</td></tr>
<tr><td class="lbl">Generally used in pregnancy</td><td>Low-dose aspirin, low-molecular-weight heparin, labetalol, nifedipine, methyldopa, prednisolone, azathioprine, ciclosporin, tacrolimus, hydroxychloroquine (tacrolimus and ciclosporin blood levels are checked often).</td></tr>
</table>'''
    page1 = (
        sec(1, 'Plan before you try', ul([
            'Ask for <b>pre-pregnancy counseling</b> with your nephrologist and an obstetrician who cares for high-risk pregnancies.',
            'Kidney disease raises the chance of preeclampsia (high blood pressure with organ strain), early birth, a small baby, a stay in the newborn unit, and cesarean delivery. Your team can tell you your own risk.',
            'Use <b>reliable contraception</b> until you are ready, especially if you take a medicine that can harm a baby, your kidney disease is active, or you had a transplant or rejection within the past year.',
            'After a transplant, the UK kidney guideline advises waiting until kidney function is stable on pregnancy-safe medicines, usually more than a year after the transplant.']), divider=False)
        + sec(2, 'Medicines to review <em>before</em> conception', meds
              + p('Never stop a medicine on your own: stopping some suddenly can make your kidney disease flare. Make every change with your doctors.', 'nh-small'), 'red')
    )
    plan = (two(f.line('My kidney condition:', 'k'), f.line('Latest eGFR (estimated kidney filtration) and date:', 'e'))
            + two(f.line('Protein in urine (latest):', 'pr'), f.line('My blood pressure target in pregnancy:', 'bp'))
            + two(f.line('Nephrologist and phone:', 'nd'), f.line('Obstetrician and phone:', 'ob')))
    sw = ('<table class="nh-tbl log"><tr><th style="width:52mm">Medicine to change</th><th style="width:52mm">Change to / plan</th><th>Date agreed</th></tr>'
          + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (f.i('m'), f.i('to'), f.i('d')) for _ in range(4)) + '</table>')
    page2 = (
        sec(3, 'During pregnancy', two(
            ul(['<b>Low-dose aspirin</b> lowers the risk of preeclampsia; guidelines advise it for women with kidney disease, started after about 12 weeks. Your obstetrician sets the dose and timing.',
                '<b>Blood pressure:</b> a UK kidney guideline suggests a target of 135/85 or lower in pregnancy; your team writes your own target below.',
                'Expect more frequent blood and urine tests and visits.']),
            box('red', 'Warning signs: call your obstetric team or go to the ER now',
                'Severe headache · blurred vision or flashing lights · pain under the ribs or in the upper belly · sudden swelling of the face or hands · breathlessness · bleeding · fewer baby movements · seizure.')), divider=False)
        + sec(4, 'My planning checklist', plan + sw
              + f.chklist(['Pre-pregnancy counseling done', 'Contraception plan agreed until ready', 'Medicines reviewed and switched',
                           'Folic acid discussed', 'Blood pressure controlled on pregnancy-safe medicines', 'Vaccines reviewed'], cols2=True), 'purple')
    )
    pages = [('Pregnancy and Kidney Disease: Planning Ahead', page1), ('During Pregnancy and My Planning Checklist', page2)]
    return m, pages, refs('WILES', 'USPSTF', 'FARXIGA', 'LIPITOR')


# ------------------------------------------------------------------ 15. Herbal and supplement safety card
def herbal():
    f = Form('hb')
    m = dict(slug='wgmr-herbal-supplement-safety-card',
             title='Herbal Remedies and Supplements: A Kidney Safety Card',
             doc_title='Herbal and Supplement Safety Card',
             subject='Why “natural” is not always safe for the kidneys: examples of herbal products and supplements linked with kidney harm or drug interactions, how to check Philippine FDA registration, and a fillable list of everything you take to show your doctor.',
             keywords='herbal medicine, supplements, aristolochic acid, star fruit, balimbing, licorice, St John’s wort, FDA Philippines, kidney safety, CKD, transplant',
             guide='guides/herbal-nephropathy',
             more_guides=[('guides/natural-supplements-kidney', 'Natural supplements and the kidney'),
                          ('academy/patients-care-partners-35-medicines-and-products-to-avoid', 'Medicines and products to avoid (Academy)')],
             tools=[('drugs/supplements/', 'Supplements and medical foods index'), ('drugs/interactions', 'Interaction checker')],
             tag='Patient card · Supplements', tag_color='green', emoji='🌿',
             hero_title='Herbal Remedies and <em>Supplements</em>:<br>A Kidney Safety Card',
             hero_sub='“Natural” does not always mean safe, especially when the kidneys clear less.<br><em>Show every product you take to your doctor, without fear of judgment.</em>')

    ex = '''<table class="nh-tbl">
<tr><th style="width:56mm">Product</th><th>Why it worries kidney doctors</th></tr>
<tr><td class="lbl">Herbs with aristolochic acid (some slimming and traditional preparations)</td><td>Linked with permanent kidney scarring and cancers of the urinary tract; no safe dose is known.</td></tr>
<tr class="alt"><td class="lbl">Star fruit (balimbing) and its juice</td><td>Dangerous for people with kidney disease: high in oxalate and a toxin the failing kidney cannot clear.</td></tr>
<tr><td class="lbl">Traditional patent pills of unknown content</td><td>Some have been found to contain heavy metals such as lead, mercury or arsenic.</td></tr>
<tr class="alt"><td class="lbl">Licorice root</td><td>Can raise blood pressure and lower potassium.</td></tr>
<tr><td class="lbl">St. John’s wort</td><td>Lowers blood levels of tacrolimus and ciclosporin: a rejection risk after a transplant.</td></tr>
<tr class="alt"><td class="lbl">Ginkgo and garlic extracts</td><td>More bleeding with blood thinners.</td></tr>
<tr><td class="lbl">Chromium, high-protein and creatine products</td><td>Chromium builds up when kidneys clear less; protein and creatine products add to the kidneys’ workload.</td></tr>
</table>'''
    page1 = (
        sec(1, 'Examples from the site’s herbal safety guide', ex
            + p('This is not a complete list. A product not named here is not automatically safe.', 'nh-small'), divider=False)
        + sec(2, 'Before you take anything new', steps2([
            '<b>Ask your nephrologist or pharmacist first</b>, and bring the actual bottle or box.',
            '<b>Check the Philippine Food and Drug Administration (FDA) registration</b> on the FDA verification portal or our Supplements index.',
            'Remember that a registered food supplement must say <b>“no approved therapeutic claims”</b>: registration is not proof that it treats anything.',
            '<b>Stop and call your doctor</b> if you notice less urine, swelling, unusual tiredness, or a change in your blood tests after starting a product.']), 'green')
        + box('teal', 'On dialysis or after a transplant?', 'Supplements and herbal teas can change potassium, phosphorus and fluid, and can interact with anti-rejection medicines. Ask before every new product, including “kidney cleanse” and “detox” items.')
    )
    rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % f.i(h) for h in ('p', 'why', 'how', 'since', 'ok')) for _ in range(9))
    tbl = ('<table class="nh-tbl log"><tr><th style="width:46mm">Product (name and brand)</th><th style="width:34mm">Why I take it</th>'
           '<th style="width:30mm">How much, how often</th><th style="width:22mm">Since</th><th>Doctor’s advice</th></tr>' + rows + '</table>')
    front = card('<div class="band teal">MY SUPPLEMENTS AND HERBS</div>'
                 + ''.join('<div>%s</div>' % f.i('c') for _ in range(6))
                 + '<div class="cf">Show this to every doctor and pharmacist · renalcarematters.com</div>', 'fold-l')
    back = card('<div class="band navy">ABOUT ME</div>'
                + ''.join('<div><b>%s</b> %s</div>' % (lab, f.i(h)) for lab, h in [
                    ('Name:', 'n'), ('Kidney condition / dialysis / transplant:', 'k'), ('Doctor and phone:', 'd'), ('Updated on:', 'u')]), 'fold-r')
    page2 = (
        sec(3, 'Everything I take besides my prescriptions', tbl, divider=False)
        + sec(4, 'Wallet card', cardrow(front, back, fold=True), 'teal')
    )
    pages = [('Herbal Remedies and Supplements', page1), ('My Supplements List and Wallet Card', page2)]
    return m, pages, refs('DEBELLE', 'GABARDI', 'KDIGO24')
