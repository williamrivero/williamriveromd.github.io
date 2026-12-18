"""Handouts 11-15: PhilHealth benefits, pre-transplant work-up, kidney stones, pregnancy and CKD, herbal safety."""
from common import Form, sec, box, ul, p, two, three, steps, steps2, lang4, imgph, card, cardrow
from refs import refs
from pfig import pfig, tbl


# ------------------------------------------------------------------ 11. PhilHealth benefits
def philhealth():
    f = Form('ph')
    m = dict(slug='rcm-philhealth-dialysis-transplant-benefits',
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
        sec(10, 'My PhilHealth checklist', chk + two(f.line('PhilHealth number:', 'no'), f.line('Center PhilHealth desk contact:', 'desk')), divider=False)
        + sec(11, 'Questions to ask your center’s PhilHealth desk', ask, 'blue')
        + box('amber', 'Confirm before you rely on these figures',
              'These amounts come from PhilHealth news releases and circulars available on December 1, 2026. PhilHealth may change them. Check <a href="https://www.philhealth.gov.ph">philhealth.gov.ph</a>, the PhilHealth office, or your center’s PhilHealth desk.')
    )
    S = m['slug']
    why = (p('PhilHealth is a shared fund. Every member’s contribution goes into one pool, and the pool pays for the few who '
             'need costly care such as dialysis. That is why your own coverage depends on two things you can check: '
             'an <b>active membership</b> (or qualified-dependent status) and your <b>registration</b> in the right list.')
           + ul(['<b>The package is paid to the center, not to you.</b> After each session, your accredited dialysis center files '
                 'a claim with PhilHealth. You never collect the ₱6,350 yourself.',
                 '<b>It is a package.</b> The session rate already includes your anemia and anticoagulation medicines, the '
                 'laboratory tests and the supplies (PhilHealth, 2025). If you are asked to pay for any of these, ask why, politely, '
                 'and ask for an itemized statement of account.',
                 '<b>The count runs per year.</b> Three sessions a week for 52 weeks is 156. Your center can tell you how many you '
                 'have used; write it in the “Sessions used this year” box.'])
           + pfig(S, 'pool', 'Many PhilHealth members drop coins into one shared jar that pays for a patient’s dialysis sessions',
                  'Many members share the load: the shared fund pays your accredited center for each session.'))
    reg = steps(['<b>Check your membership.</b> Ask for your Member Data Record (MDR) at a PhilHealth office or the member portal, '
                 'and look at your contributions. Lapsed? Ask the PhilHealth office how to update them. No PhilHealth at all? Ask '
                 'your city or municipal social welfare office about enrollment as an indigent or sponsored member.',
                 '<b>Bring proof of your kidney failure.</b> Your nephrologist documents chronic kidney disease stage 5 (CKD5) and '
                 'your need for dialysis.',
                 '<b>Your center registers you</b> in the PhilHealth Dialysis Database (PDD). Ask the PhilHealth desk to confirm '
                 'the registration is done; you cannot be paid for without it.',
                 '<b>Sign the hemodialysis benefits package agreement form</b> (Annex A) when the center gives it to you. '
                 'Read it first; never sign a blank form (PhilHealth, n.d.).',
                 '<b>Keep a folder:</b> MDR, IDs, the signed form, statements of account and receipts. Bring photocopies, keep the originals.'],
                'teal')
    page_how = (sec(4, 'Why the help works the way it does', why, divider=False)
                + sec(5, 'Step by step: <em>getting covered</em>', reg
                      + pfig(S, 'steps', 'A patient and daughter at the PhilHealth desk of a dialysis unit handing over a folder of documents',
                             'Membership, proof of kidney failure, registration in the PhilHealth Dialysis Database, the signed form, and a folder of copies.'), 'teal'))
    pdk = ul(['<b>PD at home:</b> the PD Z benefit pays the accredited PD center, which supplies your bags. The bags are for you alone: '
              'sharing, selling or giving away PD solutions breaks the rules of the benefit (PhilHealth, 2025, January 27).',
              '<b>Follow-up visits are part of the deal.</b> Missing the visits your PD center sets can put the benefit at risk.',
              '<b>Transplant:</b> the transplant center’s PhilHealth coordinator files the Z benefit. Coverage of care after the '
              'transplant (for adults) is set out in PhilHealth Circular No. 2025-0012; ask what it covers for you.'])
    meds = ul(['<b>Medicines outside dialysis:</b> PhilHealth’s GAMOT program covers up to ₱20,000 a year of outpatient medicines '
               'from a list of 75, prescribed by an accredited YAKAP doctor (PhilHealth, 2026). Ask whether your clinic is a YAKAP '
               'provider and which of your medicines are on the list.',
               '<b>When you are admitted:</b> government hospitals and participating private hospitals apply no (zero) balance billing in basic '
               'or ward accommodation (Murcia, 2026). Ask the hospital’s PhilHealth desk how your dialysis is filed during the stay.',
               '<b>Still short?</b> Ask the hospital social worker and the Malasakit Center, which bring PhilHealth, PCSO, DSWD and '
               'DOH help into one place (Republic of the Philippines, 2019). Seniors and persons with disability also get a 20% '
               'discount and no VAT on medicines and services (Republic of the Philippines, 2010, 2016).'])
    page_pd = (sec(6, 'PD at home and transplant: <em>what the rules ask of you</em>', pdk
                   + pfig(S, 'pdbags', 'A mother doing her peritoneal dialysis exchange at home, with her own boxes of PD bags stacked and labeled with her name',
                          'Your PD bags are yours alone. Keep your follow-up visits.'), 'green', divider=False)
               + sec(7, 'Medicines, hospital stays and <em>other help</em>', meds, 'blue'))
    mist = two(box('red', 'Common mistakes that cost families money', ul([
                   'Letting PhilHealth contributions lapse.',
                   'Not checking that the PDD registration is done.',
                   'Signing forms without reading them, or signing blank forms.',
                   'Paying cash without asking for an itemized bill.',
                   'Paying a “fixer” to speed up papers. Go to the PhilHealth desk or office yourself.'])),
               box('green', 'Habits that protect your coverage', ul([
                   'Check your MDR once a year and after any job change.',
                   'Ask each quarter how many sessions are left.',
                   'Keep every statement of account in one folder.',
                   'Before you transfer to another center, ask both centers what papers move with you.',
                   'Confirm any new rule with PhilHealth itself, not with rumor.'])))
    outside = two(ul(['<b>Transport and meals</b> for you and a companion, three times a week.',
                      '<b>Medicines you take at home</b> that are not part of the dialysis package, such as blood pressure pills or phosphate binders. Ask whether GAMOT, a senior or PWD discount, or the Malasakit Center can help.',
                      '<b>Access surgery or repairs</b> and hospital stays: ask the hospital’s PhilHealth desk what is covered before the procedure.',
                      '<b>Vaccines</b> recommended for people on dialysis.']),
                  box('blue', 'How to ask about a charge', p('“Good morning. I am on hemodialysis and registered in the PhilHealth Dialysis Database. '
                      'May I have an itemized statement of account? I would like to understand which items are not covered by the package, and why.”')
                      + p('Stay calm and polite, write down the name of the person who answered, and keep the paper.', 'nh-small'))) + pfig(
        S, 'desk', 'A patient politely asking a hospital billing clerk for an itemized statement of account',
        'Ask for an itemized bill, politely, and keep a copy.', 110)
    page_mis = (sec(8, 'Costs that may fall <em>outside the package</em>', outside, 'blue', divider=False)
                + sec(9, 'Mistakes to avoid', mist
                    + pfig(S, 'folder', 'A family organizing PhilHealth papers into a labeled folder on a kitchen table',
                           'One folder, kept up to date, saves days at the desk.')
                    + pfig(S, 'count', 'A wall calendar with dialysis days ticked three times a week and a running count toward 156',
                           'Three sessions a week for 52 weeks is 156. Count yours with your center.'), 'amber'))
    pages = [('PhilHealth Benefits for Dialysis and Transplant', page1), ('Why It Works and How to Get Covered', page_how),
             ('PD, Transplant and Other Help', page_pd), ('Mistakes to Avoid', page_mis), ('My PhilHealth Checklist', page2)]
    m['reviewed'], m['reviewed_iso'] = 'December 18, 2026', '2026-12-18'
    import refs_b
    import part_finhelp  # noqa: F401  (adds the FH_ references to refs_b.RB)
    return m, pages, refs('PH_HD_2024', 'PH_HD_2025', 'PH_HD_FORM', 'PH_PD_2025', 'PH_KT_2025', 'PH_POSTKT') + [
        refs_b.RB[k] for k in ('FH_GAMOT26', 'FH_TRIB26', 'FH_RA11463', 'FH_RA9994', 'FH_RA10754')]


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
    m = dict(slug='rcm-pre-transplant-workup-checklist',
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
    m = dict(slug='rcm-kidney-stone-prevention',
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
HLAD = ('Hladunewich, M. A., Hou, S., Odutayo, A., Cornelis, T., Pierratos, A., Goldstein, M., Tennankore, K., Keunen, J., Hui, D., &amp; Chan, C. T. (2014). '
        'Intensive hemodialysis associates with improved pregnancy outcomes: A Canadian and United States cohort comparison. '
        '<em>Journal of the American Society of Nephrology</em>, <em>25</em>(5), 1103–1109. <a href="https://doi.org/10.1681/ASN.2013080825">https://doi.org/10.1681/ASN.2013080825</a>')


def pregnancy():
    f = Form('pg')
    m = dict(slug='rcm-pregnancy-and-ckd',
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
        sec(7, 'During pregnancy', two(
            ul(['<b>Low-dose aspirin</b> lowers the risk of preeclampsia; guidelines advise it for women with kidney disease, started after about 12 weeks. Your obstetrician sets the dose and timing.',
                '<b>Blood pressure:</b> a UK kidney guideline suggests a target of 135/85 or lower in pregnancy; your team writes your own target below.',
                'Expect more frequent blood and urine tests and visits.']),
            box('red', 'Warning signs: call your obstetric team or go to the ER now',
                'Severe headache · blurred vision or flashing lights · pain under the ribs or in the upper belly · sudden swelling of the face or hands · breathlessness · bleeding · fewer baby movements · seizure.')), divider=False)
        + sec(8, 'My planning checklist', plan + sw
              + f.chklist(['Pre-pregnancy counseling done', 'Contraception plan agreed until ready', 'Medicines reviewed and switched',
                           'Folic acid discussed', 'Blood pressure controlled on pregnancy-safe medicines', 'Vaccines reviewed'], cols2=True), 'purple')
    )
    S = m['slug']
    body = (p('A pregnancy asks a lot of healthy kidneys, and more of kidneys that are already working hard.')
            + ul(['<b>More blood to clean.</b> The mother’s blood volume rises by about half, and the kidneys filter much more. '
                  'In healthy women, creatinine (the blood test for kidney filtering) <b>falls</b> in pregnancy.',
                  '<b>So a “normal” creatinine can be too high in pregnancy.</b> The usual eGFR formula does not work during pregnancy; '
                  'your team follows your creatinine and urine protein instead (Wiles et al., 2019).',
                  '<b>Blood pressure and protein can rise.</b> Damaged kidneys may not handle the extra load: protein in the urine '
                  'can go up, and blood pressure can climb. Sometimes kidney function drops and does not fully recover after birth.',
                  '<b>Preeclampsia</b> starts in the placenta, which releases substances that strain the blood vessels of the mother. '
                  'Kidney disease makes this more likely, which is why aspirin and close checks matter.'])
            + pfig(S, 'physiology', 'A pregnant woman with her kidneys shown working harder, with more blood flowing through them',
                   'In pregnancy the kidneys filter more blood. Creatinine normally falls, so a normal-looking number can be a warning.'))
    risk = ul(['<b>How well your kidneys work now:</b> the lower the kidney function before pregnancy, the higher the risks.',
               '<b>How much protein leaks:</b> heavy protein in the urine raises the risks, and can call for a blood thinner injection in pregnancy.',
               '<b>Blood pressure:</b> pressure that is controlled on pregnancy-safe medicines before you try is safest.',
               '<b>Disease activity:</b> lupus nephritis and other kidney inflammation should be quiet, ideally for at least six months, before you try (Wiles et al., 2019).',
               '<b>Your medicines:</b> some must be changed weeks ahead (page 1).'])
    page_why = (sec(3, 'How pregnancy changes <em>the kidneys</em>', body, 'purple', divider=False)
                + sec(4, 'What decides <em>your</em> risk', risk, 'amber'))
    contra = (ul(['<b>Until you are ready, choose a reliable method.</b> Copper or hormone intrauterine devices (IUDs) and the implant are among the most reliable.',
                  'Pills or injections with <b>estrogen</b> may not suit women with high blood pressure, lupus with antiphospholipid antibodies, or a past blood clot. Your team helps you choose.',
                  '<b>Folic acid</b> is started before you try; your team tells you the dose.',
                  'Use the planning visit to review <b>vaccines</b>, your blood sugar if you have diabetes, and your weight.'])
              + pfig(S, 'timeline', 'A timeline from planning before pregnancy, to the three trimesters, to the weeks after birth, with kidney checks marked along it',
                     'Plan before, check often during, and keep the kidney review after birth.'))
    dial = (ul(['<b>Pregnancy is possible on dialysis, but it is high risk.</b> Periods and fertility often return on dialysis and after a transplant, so use contraception until you plan.',
                '<b>More dialysis helps.</b> In a Canada–United States comparison, women who received much more dialysis each week had more live births '
                '(86% compared with 61%), and those dialyzed more than 36 hours a week did best (Hladunewich et al., 2014). '
                'If you become pregnant on dialysis, your team will usually add sessions and hours.',
                '<b>After a transplant:</b> wait until kidney function is stable on pregnancy-safe medicines, usually more than a year after the transplant. '
                'Mycophenolate is switched first; tacrolimus or ciclosporin levels are checked often (Wiles et al., 2019).'])
            + pfig(S, 'dialysis', 'A pregnant woman on hemodialysis with a nurse, the clock showing a longer session',
                   'On dialysis in pregnancy, longer and more frequent sessions were linked with more live births.'))
    page_plan = (sec(5, 'Family planning: <em>contraception, folic acid, vaccines</em>', contra, 'teal', divider=False)
                 + sec(6, 'If you are on dialysis or <em>have a transplant</em>', dial, 'blue'))
    after = (two(ul(['<b>Keep the kidney review</b> your team books for the first weeks after birth.',
                     '<b>Check blood pressure</b> at home or at the barangay health station; preeclampsia can start after delivery too.',
                     '<b>Pain relief:</b> avoid anti-inflammatory painkillers such as <b>mefenamic acid</b> or ibuprofen; ask which painkiller is safe for your kidneys (Wiles et al., 2019).',
                     '<b>Breastfeeding:</b> many kidney and transplant medicines can be used while breastfeeding. Ask before you restart or change any.']),
                 box('amber', 'In the Philippines',
                     'Tell your <b>midwife, barangay health worker or rural health unit</b> that you have kidney disease, and bring this handout to every prenatal visit. '
                     'Avoid herbal teas, “pampakapit” remedies and abdominal <b>hilot</b> unless your obstetrician agrees. '
                     'Give birth in a hospital that can care for high-risk mothers and newborns.'))
             + pfig(S, 'after', 'A new mother with her baby having her blood pressure checked by a nurse at a clinic',
                    'After birth: blood pressure checks, a kidney review, and painkillers that are safe for your kidneys.')
             + pfig(S, 'warning', 'Warning signs of preeclampsia: headache, blurred vision, pain under the ribs, swelling of the face and hands',
                    'These signs need the emergency room now, during pregnancy and in the weeks after birth.'))
    qs = two(ul(['What is my own risk in pregnancy, given my kidney function, protein and blood pressure?',
                 'Which of my medicines must change, and when?',
                 'How long should my disease be quiet before we try?',
                 'Which hospital should I give birth in?']),
             ul(['How often will I see each doctor, and who do I call first?',
                 'Will my kidney function change after the baby, and how will we check?',
                 'Which medicines can I take while breastfeeding?',
                 'What contraception suits me after the baby?']))
    fam = p('Bring your partner or a family member to the planning visit. The plan works best when the people at home know the warning signs, '
            'can take you to the hospital quickly, and help with checkups, medicines and rest. If pregnancy is not advised for you now, '
            'ask about other paths to a family and about support; you do not have to decide alone.')
    fam += pfig(S, 'family', 'A young Filipino couple and the woman’s mother at a planning visit with a nephrologist and an obstetrician',
                'Bring your partner or family: the plan works best when everyone at home knows it.', 110)
    page_after = (sec(9, 'After the baby <em>is born</em>', after, 'green', divider=False)
                  + sec(10, 'Questions to bring <em>to the planning visit</em>', qs + fam, 'purple'))
    pages = [('Pregnancy and Kidney Disease: Planning Ahead', page1), ('How Pregnancy Changes the Kidneys', page_why),
             ('Family Planning, Dialysis and Transplant', page_plan), ('During Pregnancy and My Planning Checklist', page2),
             ('After the Baby Is Born', page_after)]
    m['reviewed'], m['reviewed_iso'] = 'December 18, 2026', '2026-12-18'
    return m, pages, refs('WILES', 'USPSTF', 'FARXIGA', 'LIPITOR') + [HLAD]


# ------------------------------------------------------------------ 15. Herbal and supplement safety card
def herbal():
    f = Form('hb')
    m = dict(slug='rcm-herbal-supplement-safety-card',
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
