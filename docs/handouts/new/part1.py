"""Handouts 1-5: sick-day card, red-flag card, medication list, fluid/weight log, AV access care."""
from common import steps2, Form, sec, box, ul, ol, p, two, three, steps, lang4, imgph, card, cardrow
from refs import refs
from pfig import pfig, tbl


# ------------------------------------------------------------------ 1. Sick-day medicine card
def sick_day():
    f = Form('sick')
    m = dict(slug='rcm-sick-day-medicine-card',
             title='Sick-Day Medicine Card: What to Pause When You Are Ill',
             doc_title='Sick-Day Medicine Card',
             subject='Sick-day medicine guidance for people with kidney disease, diabetes or heart disease: which medicines your doctor may ask you to pause during vomiting, diarrhea, fever or poor intake, and when to restart. Fillable plan and wallet card.',
             keywords='sick day rules, SADMANS, SGLT2 inhibitor, metformin, ACE inhibitor, ARB, diuretic, NSAID, sulfonylurea, dehydration, acute kidney injury',
             guide='guides/medicines-and-your-kidneys',
             more_guides=[('guides/acute-kidney-injury-on-ckd', 'Acute kidney injury on CKD'),
                          ('guides/aki-does-not-end-at-discharge', 'After an AKI')],
             tools=[('drugs/med-scheduler', 'Med Scheduler'), ('drugs/interactions', 'Interaction checker'),
                    ('guides/calc-metformin-ckd-safety', 'Metformin kidney safety'),
                    ('guides/symptom-checker', 'Symptom Checker')],
             tag='Patient card · Medicine safety', tag_color='red', emoji='💊',
             hero_title='Sick-Day Rules<br>for <em>Your Medicines</em>',
             hero_sub='When you are vomiting, have diarrhea or a fever, or cannot eat or drink,<br>some medicines need a pause. <em>Make the plan with your doctor before you get sick.</em>')

    sad = '''<table class="nh-tbl">
<tr><th style="width:14mm" class="c">Letter</th><th style="width:58mm">Medicine group</th><th style="width:46mm">Common examples</th><th>Why it matters on a sick day</th></tr>
<tr><td class="c"><b>S</b></td><td>Sulfonylureas</td><td>gliclazide, glimepiride, glibenclamide</td><td>Low blood sugar when you are not eating</td></tr>
<tr class="alt"><td class="c"><b>A</b></td><td>Angiotensin-converting enzyme (ACE) inhibitors (“-pril”)</td><td>enalapril, captopril, lisinopril</td><td>Can lower blood pressure and kidney blood flow when you are dry</td></tr>
<tr><td class="c"><b>D</b></td><td>Diuretics (“water pills”)</td><td>furosemide, hydrochlorothiazide, spironolactone</td><td>Remove more water when you are already losing fluid</td></tr>
<tr class="alt"><td class="c"><b>M</b></td><td>Metformin</td><td>metformin, metformin combinations</td><td>Can build up if the kidneys suddenly work less well</td></tr>
<tr><td class="c"><b>A</b></td><td>Angiotensin receptor blockers (ARBs, names end in “-sartan”)</td><td>losartan, telmisartan, valsartan</td><td>Same effect as ACE inhibitors</td></tr>
<tr class="alt"><td class="c"><b>N</b></td><td>Nonsteroidal anti-inflammatory drugs (NSAIDs)</td><td>ibuprofen, mefenamic acid, naproxen, diclofenac</td><td>Cut blood flow to the kidneys; avoid them, sick or not</td></tr>
<tr><td class="c"><b>S</b></td><td>Sodium–glucose cotransporter 2 (SGLT2) inhibitors (“-gliflozin”)</td><td>dapagliflozin, empagliflozin</td><td>Risk of dehydration and ketoacidosis (acid buildup)</td></tr>
</table>'''

    page1 = (
        sec(1, 'What counts as a <em>sick day</em>?',
            p('Any illness that makes you lose fluid or stop eating and drinking: <b>vomiting, diarrhea, fever with sweating or shivering,</b> or simply <b>not being able to eat or drink as usual</b>. On these days your blood volume drops, and some medicines that protect you on normal days can push the kidneys into acute kidney injury (AKI) or cause low blood sugar.'), divider=False)
        + sec(2, 'The <em>SADMANS</em> medicines to ask about', sad, 'blue')
        + sec(3, 'What to do on a sick day', steps2([
            '<b>Contact your doctor or kidney team the same day.</b> Say what is happening and which medicines you take.',
            '<b>Pause only the medicines your doctor has marked</b> on page 2; your doctor may add others or keep one. Some heart medicines must never be stopped suddenly.',
            '<b>Keep sipping fluids</b> as your team advises. On dialysis, stay within the fluid allowance your team sets.',
            '<b>Check your blood sugar more often</b> if you have diabetes. <b>Never stop insulin</b>: call your team for the dose.',
            '<b>For fever or pain, do not take NSAIDs.</b> Ask your doctor which medicine to use instead.',
            '<b>Restart</b> when you have been eating and drinking normally for 24–48 hours, or exactly as your doctor says.']), 'green')
        + box('red', 'Get help now (emergency room or call 911)',
              'You cannot keep any fluids or medicines down · you pass very little urine · you feel faint, dizzy or confused · blood sugar is very low or very high · you are breathless or have chest pain.')
    )

    rows = ''.join('<tr>%s%s%s%s</tr>' % ('<td>%s</td>' % f.i('med'),
                                          '<td style="white-space:nowrap">%s&nbsp;Pause<br>%s&nbsp;Keep</td>' % (f.c('pause'), f.c('keep')),
                                          '<td>%s</td>' % f.i('restart'), '<td>%s</td>' % f.i('note'))
                   for _ in range(7))
    plan = ('<table class="nh-tbl log"><tr><th style="width:52mm">My medicine (name and strength)</th>'
            '<th style="width:30mm">On a sick day</th><th style="width:44mm">When to restart</th><th>Doctor’s note</th></tr>'
            + rows + '</table>')
    front = card('<div class="band">SICK-DAY MEDICINE CARD</div>'
                 '<div><b>If I am vomiting, have diarrhea or fever, or cannot eat or drink:</b></div>'
                 '<ul><li>Call my doctor the same day.</li><li>Pause only the medicines on the back.</li>'
                 '<li>Never stop insulin; ask for the dose.</li><li>No NSAIDs (ibuprofen, mefenamic acid).</li>'
                 '<li>Restart after 24–48 h of normal eating and drinking, or as my doctor says.</li></ul>'
                 '<div class="cf">renalcarematters.com · Plan agreed with my doctor</div>', 'fold-l')
    back = card('<div class="band navy">PAUSE ON SICK DAYS</div>'
                + ''.join('<div>%s</div>' % f.i('card', extra=' style="height:4.6mm"') for _ in range(5))
                + '<div style="margin-top:1mm"><b>Doctor:</b> %s</div><div><b>Phone:</b> %s</div>' % (f.i('cdoc'), f.i('cph')),
                'fold-r')
    page2 = (
        sec(4, 'My sick-day plan <em>(fill in with your doctor)</em>',
            two(f.line('Name:', 'name'), f.line('Date agreed:', 'date'))
            + two(f.line('Doctor:', 'doc'), f.line('Phone or Viber:', 'phone'))
            + plan
            + p('Type into the boxes on screen, or print and write by hand. Bring this page to every visit so the plan stays up to date.', 'nh-small'), divider=False)
        + sec(5, 'Pocket card', '<div class="nh-cutnote">Cut out, fold in half and keep it with your medicines or in your wallet.</div>'
              + cardrow(front, back, fold=True), 'teal')
    )
    pages = [('Sick-Day Rules for Your Medicines', page1), ('My Sick-Day Plan and Pocket Card', page2)]
    return m, pages, refs('KDIGO24', 'KDIGO22DM', 'WATSON', 'LAPI', 'FARXIGA')


# ------------------------------------------------------------------ 2. Emergency red-flag card
SEVEN = {
 'en': ['Severe or worsening breathlessness, or cannot lie flat', 'Chest pain or pressure', 'Fainting or collapse',
        'New confusion, severe drowsiness or trouble speaking', 'New weakness of the face, arm or leg',
        'Heavy or spurting bleeding from a dialysis access', 'Seizure'],
 'tl': ['Matinding hirap sa paghinga, o hindi makahiga nang patag', 'Pananakit o paninikip ng dibdib', 'Nahimatay o bumagsak',
        'Bagong pagkalito, sobrang antok, o hirap magsalita', 'Biglang panghihina ng mukha, braso o binti',
        'Malakas o bumubulwak na pagdurugo mula sa dialysis access', 'Kombulsyon (seizure)'],
 'ceb': ['Grabe nga kalisod sa pagginhawa, o dili makahigda nga patag', 'Sakit o pagkapit sa dughan', 'Nakuyapan o natumba',
         'Bag-ong kalibog, grabe nga katulogon, o lisod mosulti', 'Kalit nga kaluya sa nawong, bukton o tiil',
         'Kusog o mobuswak nga pagdugo gikan sa dialysis access', 'Kombulsyon (seizure)'],
 'kap': ['Mirap a pamangisnawa, o e makaidda a malatag', 'Sakit o paninikip ning dibdib (chest pain)', 'Nahimatay o mebulagta',
         'Bayung confusion, sobrang antuk, o mirap mamagsalita', 'Bigla a pangalupaypay ning lupa, gamat o bitis',
         'Masikan o bumubulwak a pamagdugu (bleeding) king dialysis access', 'Kumbulsiyon (seizure)'],
}
CALL = {
 'en': '<b>Get emergency help now: call 911 or go to the nearest emergency room.</b>',
 'tl': '<b>Humingi agad ng emergency na tulong: tumawag sa 911 o pumunta sa pinakamalapit na emergency room.</b>',
 'ceb': '<b>Pangayo dayon og emergency nga tabang: tawag sa 911 o adto sa pinakaduol nga emergency room.</b>',
 'kap': '<b>Mangayu kang emergency a saup ngeni: tawag king 911 o munta king pekamalapit a emergency room.</b>',
}


def red_flag():
    f = Form('red')
    m = dict(slug='rcm-emergency-red-flag-card',
             title='Emergency Red-Flag Card for Kidney Patients',
             doc_title='Emergency Red-Flag Card',
             subject='Warning signs that need emergency help now for people with chronic kidney disease, on hemodialysis, on peritoneal dialysis, or with a kidney transplant, in English, Tagalog, Cebuano and Kapampangan, with a fillable wallet card.',
             keywords='emergency, red flags, warning signs, hemodialysis, peritoneal dialysis, kidney transplant, CKD, 911, Tagalog, Cebuano, Kapampangan',
             guide='academy/patients-care-partners-08-recognize-urgent-problems-and-get-help',
             more_guides=[('guides/hemodialysis-complications', 'Hemodialysis complications'),
                          ('guides/hemodialysis-access-lifeline', 'Your access, your lifeline'),
                          ('guides/kidney-transplant', 'Kidney transplant')],
             tools=[('guides/symptom-checker', 'Symptom Checker')],
             tag='Patient card · Emergencies', tag_color='red', emoji='🚨',
             hero_title='When to Get <em>Emergency Help</em>',
             hero_sub='Seven signs that cannot wait for the next clinic visit, plus the signs<br>specific to <em>CKD, hemodialysis, peritoneal dialysis and transplant</em>.',
             stats=[('911', 'Philippine emergency hotline'), ('7', 'signs that need help now'), ('30 s', 'to say where, what, when and your kidney treatment')])

    seven_en = '<ol class="nh-ol cols-2">' + ''.join('<li><b>%s</b></li>' % s for s in SEVEN['en']) + '</ol>'
    by_tx = '''<table class="nh-tbl">
<tr><th style="width:38mm">Your treatment</th><th>Also get help the same day or sooner if you notice</th></tr>
<tr><td class="lbl">Chronic kidney disease (CKD), not on dialysis</td><td>Passing very little or no urine · swelling with breathlessness · vomiting so you cannot keep fluids or medicines down</td></tr>
<tr class="alt"><td class="lbl">Hemodialysis (HD): fistula or graft</td><td>The buzz (thrill) is gone · redness, warmth, pus or swelling at the access · bleeding that does not stop with firm, steady pressure</td></tr>
<tr><td class="lbl">Hemodialysis: catheter</td><td><b>Any fever or shaking chills</b>, especially during or after dialysis · the catheter is pulled, cracked or has moved · the dressing is wet or off</td></tr>
<tr class="alt"><td class="lbl">Peritoneal dialysis (PD)</td><td><b>A cloudy drain bag</b> (call your PD unit now and keep the bag) · belly pain or fever · redness, pus or pain at the catheter exit site</td></tr>
<tr><td class="lbl">Kidney transplant</td><td>Fever · passing much less urine · pain or swelling over the new kidney · vomiting so you cannot keep your anti-rejection medicines down</td></tr>
</table>'''
    page1 = (
        sec(1, 'Seven signs: <em>emergency help now</em>', seven_en
            + box('red', None, CALL['en'] + ' In the dialysis unit, call the staff at once. No website or chat is watched in real time, so never wait for an online reply.'), divider=False)
        + sec(2, 'Signs that belong to <em>your treatment</em>', by_tx, 'amber')
        + sec(3, 'The <em>30-second call</em>', steps([
            '<b>Where you are</b>, with a landmark (“Purok 3, near the chapel”).',
            '<b>What is happening</b> and <b>when it started</b>.',
            '<b>Your kidney treatment:</b> CKD, hemodialysis, peritoneal dialysis or transplant.',
            '<b>Whether there is bleeding</b>, and bring your medicine and allergy list (or this card).']), 'green')
    )

    def lst(k):
        return CALL[k] + '<ul>' + ''.join('<li>%s</li>' % s for s in SEVEN[k]) + '</ul>'
    def front(lang, band, head, items, foot):
        return card('<div class="band">%s</div><div><b>%s</b></div><ul>%s</ul><div class="cf">%s</div>'
                    % (band, head, ''.join('<li>%s</li>' % x for x in items), foot), 'fold-l')

    def back():
        return card('<div class="band navy">MY DETAILS · AKING DETALYE</div>'
                    + ''.join('<div><b>%s</b> %s</div>' % (lab, f.i(h)) for lab, h in [
                        ('Name:', 'n'), ('Treatment and access arm:', 't'), ('Unit / nephrologist, phone:', 'd'),
                        ('Allergies:', 'al'), ('Emergency contact:', 'ec')]), 'fold-r')
    en_card = front('en', 'KIDNEY PATIENT · EMERGENCY', 'Call 911 or go to the ER for:',
                    ['Severe breathlessness, cannot lie flat', 'Chest pain or pressure', 'Fainting or collapse',
                     'New confusion or trouble speaking', 'New weakness of face, arm or leg',
                     'Heavy bleeding from the access', 'Seizure'], 'renalcarematters.com · Emergency Red-Flag Card')
    tl_card = front('tl', 'PASYENTE SA BATO · EMERGENCY', 'Tumawag sa 911 o pumunta sa ER kung:',
                    ['Matinding hirap huminga, hindi makahiga', 'Pananakit o paninikip ng dibdib', 'Nahimatay o bumagsak',
                     'Bagong pagkalito o hirap magsalita', 'Biglang panghihina ng mukha, braso o binti',
                     'Malakas na pagdurugo sa access', 'Kombulsyon (seizure)'], 'renalcarematters.com · Emergency Red-Flag Card')
    page2 = sec(4, 'The seven signs in <em>four languages</em>',
                lang4(lst('en'), lst('tl'), lst('ceb'), lst('kap')), divider=False)
    page3 = (sec(5, 'Wallet cards <em>(fill in, cut out and fold)</em>',
                 '<div class="nh-cutnote">Two versions: English and Tagalog on the front, your details on the back. Keep one in your wallet and one on the refrigerator.</div>'
                 + cardrow(en_card, back(), fold=True) + cardrow(tl_card, back(), fold=True), divider=False)
             + box('teal', 'Before an emergency happens',
                   'Ask your team to show you how to press on a bleeding access and which emergency room to use after hours. Keep a card on the refrigerator and a photo of it on every family phone. Rehearse the 30-second call once with your household.'))
    pages = [('When to Get Emergency Help', page1), ('The Seven Signs in Four Languages', page2), ('Wallet Cards', page3)]
    return m, pages, refs('KDIGO24', 'LOK', 'LI', 'CHOW')


# ------------------------------------------------------------------ 3. Medication list wallet card
def med_list():
    f = Form('meds')
    m = dict(slug='rcm-medication-list-wallet-card',
             title='My Medication List and Wallet Card',
             doc_title='My Medication List',
             subject='A fillable medication list for people with kidney disease: every medicine, vitamin, supplement and herbal product, with doses, reasons and prescribers, plus an allergy record and a fold-up wallet card.',
             keywords='medication list, medicine card, wallet card, allergies, supplements, kidney disease, dialysis, transplant, polypharmacy',
             guide='guides/medicines-and-your-kidneys',
             more_guides=[('academy/patients-care-partners-34-never-miss-a-dose-routines-and-phone-reminders', 'Never miss a dose'),
                          ('academy/patients-care-partners-33-keep-your-medical-records-organized', 'Keep your records organized')],
             tools=[('drugs/', 'Drug Index'), ('drugs/med-scheduler', 'Med Scheduler'), ('drugs/interactions', 'Interaction checker')],
             tag='Patient form · Medicines', tag_color='blue', emoji='📋',
             hero_title='My <em>Medication List</em><br>and Wallet Card',
             hero_sub='One up-to-date list of everything you take, for every doctor, pharmacist,<br>dentist and emergency room. <em>Update it at every visit.</em>')

    how = ul(['<b>Write every product</b>: prescription medicines, over-the-counter medicines, vitamins, food supplements, herbal teas and traditional remedies.',
              '<b>Use the generic name and the brand</b> (for example, “amlodipine (Norvasc)”) and the strength on the box (“5 mg”).',
              '<b>Write how you really take it</b>: “1 tablet after breakfast”, “only after dialysis”, “Monday, Wednesday, Friday”.',
              '<b>Cross out and date</b> a medicine that was stopped; do not just erase it.',
              '<b>Show the list</b> before any new prescription, procedure, scan with contrast dye, or hospital stay.'])
    rows = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % f.i(h) for h in ('name', 'str', 'how', 'why', 'start', 'by')) for _ in range(15))
    table = ('<table class="nh-tbl log"><tr><th style="width:46mm">Medicine (generic and brand)</th><th style="width:18mm">Strength</th>'
             '<th style="width:38mm">How I take it</th><th style="width:28mm">What it is for</th><th style="width:17mm">Started</th>'
             '<th>Prescribed by</th></tr>' + rows + '</table>')
    page1 = (
        sec(1, 'How to fill it in', how, divider=False)
        + '<div class="sec">' + two(f.line('Name:', 'pn'), f.line('Date updated:', 'pd')) + '</div>'
        + sec(2, 'Everything I take', table, 'blue')
    )
    al_rows = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (f.i('alm'), f.i('alr'), f.i('ald')) for _ in range(4))
    allergy = ('<table class="nh-tbl log"><tr><th style="width:55mm">Medicine, food or material</th><th>What happened</th>'
               '<th style="width:28mm">When</th></tr>' + al_rows + '</table>')
    front = card('<div class="band navy">MY MEDICINE CARD</div>'
                 + ''.join('<div><b>%s</b> %s</div>' % (lab, f.i(h)) for lab, h in [
                     ('Name:', 'cn'), ('Kidney condition / treatment:', 'ck'), ('Allergies:', 'ca'),
                     ('Doctor and phone:', 'cd'), ('Emergency contact:', 'ce')])
                 + '<div class="cf">Full list at home · renalcarematters.com</div>', 'fold-l')
    back = card('<div class="band teal">MEDICINES I TAKE NOW</div>'
                + ''.join('<div>%s</div>' % f.i('cm') for _ in range(7)), 'fold-r')
    page2 = (
        sec(3, 'Allergies and <em>bad reactions</em>', allergy, 'red', divider=False)
        + sec(4, 'Medicines my doctor told me to <em>avoid</em>',
              p('Many people with kidney disease are told to avoid certain pain relievers (nonsteroidal anti-inflammatory drugs, NSAIDs, such as ibuprofen and mefenamic acid) and some supplements. Write what your own doctor said:')
              + ''.join(f.line('Avoid:', 'av') for _ in range(2)), 'amber')
        + sec(5, 'Wallet card', '<div class="nh-cutnote">Fill in, cut out, fold in half, and keep it behind your ID. Change it whenever a medicine changes.</div>'
              + cardrow(front, back, fold=True), 'teal')
    )
    pages = [('My Medication List', page1), ('Allergies, Medicines to Avoid and Wallet Card', page2)]
    return m, pages, refs('KDIGO24')


# ------------------------------------------------------------------ 4. Fluid and weight log
def fluid_log():
    f = Form('fluid')
    m = dict(slug='rcm-fluid-weight-log-dialysis',
             title='Fluid and Weight Log for Dialysis',
             doc_title='Fluid and Weight Log for Dialysis',
             subject='A fillable two-week log of weights before and after hemodialysis, daily home weights, fluid intake, urine output, swelling and breathlessness, built around the fluid allowance and target weight set by your own dialysis team.',
             keywords='fluid log, interdialytic weight gain, dry weight, target weight, fluid allowance, hemodialysis, peritoneal dialysis, swelling',
             guide='guides/fluid-management-dialysis',
             more_guides=[('guides/dry-weight-determination', 'Dry weight'),
                          ('academy/patients-care-partners-06-follow-your-own-fluid-and-monitoring-plan', 'Your fluid and monitoring plan')],
             tools=[('guides/calc-idwg-fluid', 'Weight gain between sessions'), ('guides/calc-dry-weight-estimator', 'Dry weight estimator')],
             tag='Patient log · Dialysis', tag_color='blue', emoji='💧',
             hero_title='My <em>Fluid and Weight</em> Log',
             hero_sub='Two weeks of weights, drinks and symptoms to bring to your dialysis team.<br><em>Your team sets your fluid allowance and target weight</em>; this log helps you keep to them.')

    setup = (two(f.line('Name:', 'n'), f.line('Starting date:', 'd'))
             + two(f.line('Target (dry) weight from my team:', 'tw'), f.line('My daily fluid allowance:', 'fa'))
             + f.line('Call my team if my weight gain between sessions is more than:', 'call'))
    tips = ul(['Weigh on the <b>same scale</b>, at the <b>same time</b>, in similar light clothes, after emptying your bladder.',
               '“Fluid” means <b>everything liquid at room temperature</b>: water, coffee, soup, sabaw, ice, gelatin, ice cream, juice.',
               'Thirst grows with salt: salty food (patis, toyo, bagoong, instant noodles, chips) makes it harder to keep to your allowance.',
               'Bring this log to every session and review it with your nurse or doctor.'], cols2=True)
    hd_rows = ''.join('<tr><td class="c">%d</td>%s</tr>' % (k + 1, ''.join('<td>%s</td>' % f.i(h) for h in ('date', 'pre', 'post', 'gain', 'bp', 'sym')))
                      for k in range(12))
    hd = ('<table class="nh-tbl log"><tr><th style="width:8mm" class="c">#</th><th style="width:22mm">Date</th><th style="width:26mm">Weight before (kg)</th>'
          '<th style="width:26mm">Weight after (kg)</th><th style="width:28mm">Gain since last session (kg)</th><th style="width:24mm">Blood pressure</th>'
          '<th>Cramps, dizziness, other</th></tr>' + hd_rows + '</table>')
    page1 = (
        sec(1, 'My numbers <em>(written by my team)</em>', setup, divider=False)
        + sec(2, 'Tips that make the log useful', tips, 'green')
        + sec(3, 'Hemodialysis sessions', p('Skip this table if you are on peritoneal dialysis (use the PD exchange log instead) and fill in the daily table on page 2.', 'nh-small') + hd, 'blue')
    )
    day_rows = ''.join('<tr>%s<td class="c">%s</td><td class="c">%s</td></tr>' % (
        ''.join('<td>%s</td>' % f.i(h) for h in ('date', 'wt', 'drink', 'urine')), f.c('sw'), f.c('br')) for _ in range(14))
    daily = ('<table class="nh-tbl log"><tr><th style="width:24mm">Date</th><th style="width:26mm">Morning weight (kg)</th>'
             '<th style="width:44mm">Drinks today (cups or mL)</th><th>Urine today (if you still pass urine)</th>'
             '<th style="width:20mm" class="c">Swelling?</th><th style="width:24mm" class="c">Short of breath?</th></tr>' + day_rows + '</table>')
    page2 = (
        sec(4, 'Daily home record', daily, divider=False)
        + box('red', 'Do not wait for your next session if',
              'you are short of breath or cannot lie flat, have chest pain, or feel faint: get emergency help now (call 911). '
              'Call your team the same day for fast weight gain above the limit they gave you, or new swelling of the legs, face or belly.')
    )
    pages = [('My Fluid and Weight Log', page1), ('Daily Home Record', page2)]
    return m, pages, refs('FLYTHE', 'KDIGO24')


# ------------------------------------------------------------------ 5. AV fistula / graft self-care
def av_access():
    f = Form('avf')
    m = dict(slug='rcm-av-fistula-graft-self-care',
             title='Caring for Your AV Fistula or Graft',
             doc_title='AV Fistula and Graft Self-Care',
             subject='Daily look-listen-feel checks, arm protection rules, needle-site care and emergency warning signs for a hemodialysis arteriovenous fistula or graft, with an arm-alert wallet card in English and Tagalog.',
             keywords='AV fistula, arteriovenous graft, thrill, bruit, vascular access, hemodialysis, access care, bleeding, infection',
             guide='guides/hemodialysis-access-lifeline',
             more_guides=[('guides/dialysis-access-care', 'Dialysis access care'), ('guides/dialysis-access-infection', 'Access infection'),
                          ('academy/patients-care-partners-17-protect-fistulas-grafts-and-dialysis-catheters', 'Protect your access (Academy)')],
             tools=[('guides/calc-av-fistula-maturation', 'Fistula maturation check')],
             tag='Patient card · Dialysis access', tag_color='teal', emoji='💪',
             hero_title='Caring for Your <em>AV Fistula</em><br>or Graft',
             hero_sub='Your arteriovenous (AV) fistula or graft is your lifeline for hemodialysis.<br><em>Look, listen and feel every day, and protect the arm.</em>',
             stats=[('Every day', 'look, listen, feel'), ('0', 'blood pressure cuffs, needles or IV lines on the access arm'), ('Same day', 'report any change to your team')])

    lf = three(box('teal', '👀 Look', 'Redness, swelling, shiny or thin skin, sores, scabs that do not heal, or a new bulge.'),
               box('teal', '👂 Listen', 'Hold the access near your ear or use a stethoscope: you should hear a steady whoosh (the bruit).'),
               box('teal', '✋ Feel', 'Rest two fingers lightly on it: you should feel a continuous buzz (the thrill).'))
    do = ul(['Wash the access arm with soap and water before every session.',
             'After dialysis, press gently on the needle sites until the bleeding stops; do not press so hard that you lose the buzz.',
             'Keep the skin clean; do not scratch or pick at scabs.',
             'Ask your surgeon whether hand-squeeze exercises suit a new fistula.'])
    dont = ul(['No blood pressure cuff, blood draws, IV lines or injections on this arm.',
               'No tight sleeves, watches, bracelets or bag straps on this arm.',
               'Do not sleep on the arm or carry heavy loads with it.',
               'Do not let anyone needle a new fistula before your team says it is ready.'])
    page1 = (
        sec(1, 'Every day: <em>look, listen, feel</em>', lf, divider=False)
        + sec(2, 'Protect the arm', two(box('green', 'Do', do), box('red', 'Do not', dont)), 'green')
        + sec(3, 'Warning signs', '''<table class="nh-tbl">
<tr><th style="width:52mm">Sign</th><th>What to do</th></tr>
<tr><td class="lbl">Heavy bleeding</td><td class="warn">Call 911 now. Press firmly on the exact spot and keep pressing until help arrives.</td></tr>
<tr class="alt"><td class="lbl">The buzz (thrill) is gone</td><td class="warn">Go to your dialysis unit or the ER now; early treatment gives the best chance of saving the access.</td></tr>
<tr><td class="lbl">Fever or shaking chills</td><td class="warn">Go to the ER or your unit now.</td></tr>
<tr class="alt"><td class="lbl">Redness, warmth, pus or a painful lump</td><td>Tell your dialysis team the same day.</td></tr>
<tr><td class="lbl">Weaker buzz, new arm or hand swelling, cold or numb fingers, longer bleeding after dialysis</td><td>Tell your dialysis team the same day.</td></tr>
</table>''', 'red')
        + box('amber', 'Say it out loud in any clinic or hospital',
              '“I have a dialysis fistula (or graft) in my LEFT / RIGHT arm. Please do not use that arm for blood pressure, blood tests, IV lines or injections.”')
    )
    front = card('<div class="band">DIALYSIS ACCESS ARM</div>'
                 '<div style="font-size:10pt"><b>I have a dialysis fistula / graft in my</b></div>'
                 '<div style="font-size:10pt">%s LEFT &nbsp; %s RIGHT arm.</div>'
                 '<div style="margin-top:1mm"><b>Do NOT use this arm for:</b> blood pressure · blood draws · IV lines · injections.</div>'
                 '<div style="margin-top:1mm"><b>Huwag gamitin ang brasong ito</b> sa BP, pagkuha ng dugo, swero o iniksiyon.</div>'
                 '<div class="cf">renalcarematters.com</div>' % (f.c('l'), f.c('r')), 'fold-l')
    back = card('<div class="band navy">MY ACCESS</div>'
                + ''.join('<div><b>%s</b> %s</div>' % (lab, f.i(h)) for lab, h in [
                    ('Name:', 'n'), ('Access type and date made:', 't'), ('Dialysis unit and phone:', 'u'),
                    ('Nephrologist / surgeon:', 'd'), ('Emergency contact:', 'e')]), 'fold-r')
    page2 = sec(4, 'Arm-alert wallet card <em>(English and Tagalog)</em>',
                '<div class="nh-cutnote">Fill in, cut out and fold. Show it before any blood test, IV line or blood pressure check.</div>'
                + cardrow(front, back, fold=True)
                , divider=False)
    log_rows = ''.join('<tr><td>%s</td><td class="c">%s</td><td class="c">%s</td><td class="c">%s</td><td>%s</td></tr>'
                       % (f.i('d'), f.c('t'), f.c('b'), f.c('l'), f.i('n')) for _ in range(12))
    page2 += sec(5, 'My daily access check', p('Tick each box when the check is normal. Write anything new in the last column and tell your team.', 'nh-small')
                 + '<table class="nh-tbl log"><tr><th style="width:26mm">Date</th><th style="width:24mm" class="c">Buzz felt</th>'
                 '<th style="width:26mm" class="c">Whoosh heard</th><th style="width:30mm" class="c">Skin looks normal</th><th>Anything new</th></tr>'
                 + log_rows + '</table>', 'green')
    m['figure'] = dict(file='handout-av-access-look-listen-feel.png', plain_title='Look, Listen, Feel: The Daily Check',
        title='Look, Listen, Feel: <em>The Daily Check</em>', sub='Thirty seconds every day protects your lifeline.',
        alt='Three-step daily check of an arteriovenous fistula: look at the skin, listen for the whoosh, feel for the buzz, with warning signs',
        cap='Look for redness, swelling or sores; listen for the steady whoosh; feel for the continuous buzz. Any change: tell your dialysis team the same day.')
    S = m['slug']
    how = (p('Dialysis needs blood to flow out and back fast, far faster than an ordinary vein can give. An access makes that possible.')
           + ul(['<b>Fistula:</b> a surgeon joins an artery directly to a nearby vein, usually in the arm. Fast, high-pressure blood from the artery '
                 'stretches the vein until its wall grows thick and wide enough for needles, again and again, for years.',
                 '<b>Graft:</b> when the veins are too small, a soft tube joins the artery to a vein. It can be used sooner but clots and gets infected more often.',
                 '<b>Catheter:</b> a tube in a large neck or chest vein. It works on day one but carries the highest risk of serious infection, '
                 'so it is usually a bridge to a fistula or graft (Lok et al., 2020).',
                 '<b>The buzz and the whoosh</b> are the sound and feel of fast, swirling blood. They tell you blood is flowing. '
                 'A change in them is often the first sign of a narrowing or a clot.'])
           + pfig(S, 'anatomy', 'An arm showing an artery joined to a vein at the wrist, with the vein becoming wide and thick up the forearm',
                  'A fistula joins an artery to a vein; the fast flow makes the vein strong enough for dialysis needles.'))
    new = (steps(['<b>The first days:</b> keep the dressing clean and dry, keep the arm raised on a pillow, and check the buzz every day. '
                  'Some swelling and bruising are expected; tell the surgeon if they get worse.',
                  '<b>Maturing:</b> a new fistula usually needs about 6 weeks or more to grow; some take months. Your surgeon or nephrologist decides when it is ready.',
                  '<b>Exercise only if advised:</b> squeezing a soft ball for a few minutes several times a day may help some fistulas grow. Ask first.',
                  '<b>Keep caring for your catheter</b> until the fistula is in use and the catheter is removed.'], 'teal')
           + pfig(S, 'maturing', 'A calendar-style strip showing a new fistula at week 1, week 3 and week 6, growing wider, with a patient squeezing a soft ball',
                  'A new fistula grows over weeks. Your team, not the calendar, decides when it is ready.'))
    page_how = (sec(4, 'How an access works <em>and why it buzzes</em>', how, divider=False)
                + sec(5, 'A new fistula: <em>the first weeks</em>', new, 'teal'))
    nd = (ul(['<b>Wash the arm</b> with soap and water before every session, and tell the nurse if the arm is sore, red or swollen.',
              '<b>Needle sites move.</b> For most fistulas, nurses spread the needle sites along the vein (the “rope ladder” method) so one spot is not weakened. '
              'The “buttonhole” method uses the same tunnels each time and is kept for selected patients because of a higher infection risk (Lok et al., 2020). Ask which one your unit uses.',
              '<b>Speak up</b> if needling hurts more than usual or a lump forms during dialysis.',
              '<b>Low blood pressure clots an access.</b> Dizziness after dialysis, vomiting, diarrhea or not drinking during illness can slow the flow. '
              'On those days, check the buzz more often and call your unit if it weakens.'])
          + pfig(S, 'needles', 'A forearm fistula with needle sites spread along the vein like the rungs of a rope ladder',
                 'Rope ladder: the sites move along the vein from session to session.'))
    bleed = (steps(['<b>Heavy (spurting, pouring or soaking through)? Call 911 now.</b> Press firmly on the exact spot with one or two fingers and keep pressing until help arrives. Do not wait 10 minutes.',
                    '<b>Only oozing after dialysis?</b> Sit down and press with two fingers over folded gauze for <b>10 minutes</b> without peeking.',
                    'No towels or thick cloth: they hide the bleeding and spread the pressure.',
                    'If oozing turns heavy, or has not stopped after 10 minutes, <b>call 911</b>, still pressing.',
                    'Never put a tight band or tourniquet around the access arm.'], 'red')
             + pfig(S, 'bleeding', 'Heavy bleeding steps: press on the exact spot, raise the arm, someone calls 911, lie down and press until help arrives. A few drops after dialysis: press for 10 minutes.',
                    'Heavy bleeding: call 911 now and press on the exact spot. Do not wait 10 minutes.'))
    page_nd = (sec(6, 'On dialysis day: <em>needles and blood pressure</em>', nd, 'blue', divider=False)
               + sec(7, 'Bleeding at home: <em>what to do</em>', bleed, 'red'))
    other = (tbl(['Change', 'Why it matters', 'What to do'], [
                 ['Cold, pale, numb or painful hand, worse during dialysis', 'The access may be taking too much blood from the hand (“steal”).', 'Tell your team the same day.'],
                 ['A growing bulge with thin, shiny skin or a scab on top', 'The wall of the vein may be thinning and could burst.', 'Show your team the same day; go to the ER if it bleeds.'],
                 ['Swelling of the whole arm, face or chest veins', 'A narrowing in a large vein upstream can back up the blood.', 'Tell your team the same day.'],
                 ['Needle sites bleeding longer after dialysis', 'Often a sign of a narrowing further along the vein.', 'Tell your team at the next session.']],
                 ['48mm', None, '42mm'])
             + pfig(S, 'warning', 'Warning changes in an access arm: a pale cold hand, a large bulge with shiny skin, and a swollen arm',
                    'Report these changes early. Many can be fixed with a small procedure before the access fails.'))
    ph = (two(ul(['No <b>hilot</b> or massage on the access arm, and no herbal poultice or “tapal” on the skin over it.',
                  'Do not carry heavy loads, a bayong or a sack of rice with that arm, or hang a bag strap on it.',
                  'No rings that are tight, bracelets, watches or rubber bands on that arm.',
                  'Do not sleep with your head on that arm or on that side.']),
              ul(['At the barangay health station or any clinic, show your arm-alert card before a blood pressure check.',
                  'In very hot weather, drink only within your fluid allowance, and check the buzz if you feel dizzy.',
                  'Keep the arm clean when working outdoors or with animals; cover cuts.',
                  'Wear loose sleeves; long sleeves protect the skin from the sun and scratches.']))
          + pfig(S, 'dailylife', 'A man carrying his groceries in the arm without the fistula, with his access arm free and a watch on the other wrist',
                 'Use the other arm for loads, watches and blood pressure checks.'))
    save = two(box('teal', 'Before the operation: protect your veins', ul([
                   'Once your team says you may need dialysis, ask that blood draws and IV lines use the <b>back of the hand</b> or the arm your surgeon will not use (Lok et al., 2020).',
                   'Avoid “PICC” lines (long IV lines in the arm) if you can; they can damage the veins a fistula needs.',
                   'Ask for vein mapping (an ultrasound of your arm veins) before the operation.'])),
               box('blue', 'When a problem is found: it can often be fixed', ul([
                   '<b>Angioplasty:</b> a small balloon, passed through a needle, opens a narrowed vein.',
                   '<b>Clot removal (thrombectomy):</b> a doctor removes the clot and opens the narrowing. The sooner it is done, the better the chance of saving the access.',
                   'If the access cannot be saved, a catheter is used for a while and a new access is planned. Tell your team early, every time.'])))
    page_ph = (sec(8, 'Other changes to report', other, 'amber', divider=False) + sec(9, 'Daily life <em>in the Philippines</em>', ph, 'green')
               + sec(10, 'Protecting veins and <em>saving an access</em>', save, 'blue'))
    page2 = page2.replace('<span class="sec-num ">4<', '<span class="sec-num ">11<').replace('<span class="sec-num green">5<', '<span class="sec-num green">12<')
    pages = [('Caring for Your AV Fistula or Graft', page1), ('How an Access Works', page_how), ('Needles and Bleeding', page_nd),
             ('Other Changes and Daily Life', page_ph), ('Wallet Card and Daily Check', page2)]
    m['reviewed'], m['reviewed_iso'] = 'December 18, 2026', '2026-12-18'
    return m, pages, refs('LOK', 'KDIGO24')
