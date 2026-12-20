"""My First Month on Peritoneal Dialysis (December 17, 2026; gap handout for the Home PD starter pack).

One builder for build_pdmonth_handout.py, plus its clinical-usefulness content (content.C, refs_b.RB). Kept unpublished
(data/handouts.json published:false, no NEW-TILES row) until Dr. Rivero signs off.

Brief (starter-packs plan, Dec 17 2026): no patient PD how-to existed. Cover the first weeks at home after training:
the exchange space, a manual (CAPD) exchange step by step, the cycler (APD) and power cuts, exit-site care, the cloudy
bag and peritonitis, touch contamination, weight, fluid and bag strengths, food (more protein, potassium often LOW on PD,
constipation), medicines and procedures, supplies and PhilHealth, feelings, whom to call. The PD log
(rcm-pd-exchange-exit-site-log) holds the daily records; the red-flag card holds the ER signs. Every step defers to the
unit's own training, because systems and brands differ.

Facts and where they were checked (December 17, 2026):
- ISPD peritonitis 2022 (Li et al., PDI 42:110-153, PubMed 35264029): hand hygiene and training by a PD nurse,
  retraining after peritonitis or a long break; report cloudy effluent at once and bring the bag; wet contamination
  (line open or leaking) -> call the unit, prophylactic antibiotics recommended; antibiotic prophylaxis before
  colonoscopy and invasive gynecologic procedures with the abdomen drained; modifiable risks named: domestic pets,
  hypokalemia, H2-receptor antagonists; constipation linked with enteric peritonitis.
- ISPD catheter-related infection 2023 (Chow et al., PDI 43:201-219): daily topical antibiotic at the exit site is
  recommended; pus at the exit site means infection; report redness, pain or crusting early.
- ISPD prescribing 2020 (Brown et al., PDI 40:244-253, PubMed 32063219): goal-directed PD, protect residual urine,
  prescription adjusted to how the person feels and lives, not to a number alone.
- KDOQI nutrition 2020 (Ikizler et al.): 1.0 to 1.2 g protein per kg a day for adults on maintenance dialysis,
  including PD, who are metabolically stable.
- PhilHealth PD Z benefit amounts: taken from the site's PhilHealth handout (as of December 1, 2026), stated as
  "announced; confirm with PhilHealth". Not repeated as numbers here; the handout links that page.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402
from refs import R as REFS  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-first-month-peritoneal-dialysis'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'PD_BROWN20': 'Brown, E. A., Blake, P. G., Boudville, N., Davies, S., de Arteaga, J., Dong, J., Finkelstein, F., Foo, M., Hurst, H., Johnson, D. W., Johnson, M., Liew, A., Moraes, T., Perl, J., Shroff, R., Teitelbaum, I., Wang, A. Y.-M., &amp; Warady, B. (2020). International Society for Peritoneal Dialysis practice recommendations: Prescribing high-quality goal-directed peritoneal dialysis. <em>Peritoneal Dialysis International</em>, <em>40</em>(3), 244–253. ' + doi('10.1177/0896860819895364'),
}
refs_b.RB.update(R)


def _dl(slug):
    return (ROOT / 'downloads' / (slug + '.html')).is_file()


def fig(name, alt, cap):
    """A full-width picture block; left out until the drawing exists."""
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def _more():
    out = [('downloads/rcm-pd-exchange-exit-site-log', 'PD exchange and exit-site log (handout)'),
           ('downloads/rcm-emergency-red-flag-card', 'Emergency red-flag card (handout)'),
           ('downloads/rcm-philhealth-dialysis-transplant-benefits', 'PhilHealth benefits for dialysis (handout)'),
           ('guides/dialysis-access-care', 'Dialysis access care')]
    for s, lab in (('rcm-low-albumin-dialysis', 'Low albumin on dialysis (handout)'),
                   ('rcm-typhoon-disaster-preparedness-dialysis', 'Typhoon and disaster preparedness (handout)')):
        if _dl(s):
            out.append(('downloads/' + s, lab))
    return out


def builder():
    f = Form('pdm')
    m = dict(slug=SLUG,
             title='My First Month on Peritoneal Dialysis',
             doc_title='My First Month on Peritoneal Dialysis',
             subject='A plain-language guide for Filipino patients starting peritoneal dialysis (PD) at home and the family member who helps: the first four weeks after training, a clean exchange space, a manual exchange step by step, the cycler and power cuts, daily exit-site care, the cloudy bag and peritonitis, touch contamination, weight, fluid and bag strengths, food on PD, medicines and procedures, supplies and PhilHealth, feelings, and whom to call, with fill-in boxes.',
             keywords='peritoneal dialysis, PD, CAPD, APD, cycler, first month PD, PD exchange, exit site care, peritonitis, cloudy bag, touch contamination, dialysate, bag strength, dextrose, protein on PD, low potassium, constipation, PhilHealth PD Z benefit, brownout, Philippines',
             guide='guides/peritoneal-dialysis-ckd',
             more_guides=_more(),
             tools=[('guides/calc-pd-adequacy', 'PD adequacy calculator')],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Peritoneal dialysis', tag_color='teal', emoji='🏠',
             hero_title='My First Month<br><em>on Peritoneal Dialysis</em>',
             hero_sub='You are now your own dialysis unit. Clean hands, clear bags, a healthy exit site, and a call the moment something looks wrong.<br><em>Keep this booklet beside your supplies.</em>',
             stats=[('Clean', 'hands, table and air for every single exchange'),
                    ('Clear', 'drain bag every time; cloudy means call your PD unit now'),
                    ('Daily', 'weight, blood pressure and exit-site check, written in your log')])

    weeks = steps([
        '<b>Week 1: your first days alone.</b> Do every step exactly as your PD nurse taught you, even when it feels slow. Keep the unit’s number on the wall where you do exchanges. Expect a phone call or home visit from the team.',
        '<b>Week 2: learning your body.</b> Weigh yourself every morning and record each bag. Notice how much comes out (ultrafiltration) with each bag strength. Watch the exit site daily.',
        '<b>Week 3: building a routine.</b> Fit exchanges around meals, work and sleep. Restock before you run low. Practice a manual exchange even if you use a cycler, so a brownout does not catch you unprepared.',
        '<b>Week 4: first review.</b> Bring your log, your questions and a drain bag sample if asked. Your team checks your labs, your weight and how well the fluid is working, and may change your prescription.'], 'teal')
    s1 = sec(1, 'Your first month at home, <em>week by week</em>',
             p('Peritoneal dialysis uses the lining of your belly (the peritoneum) as a filter. Fresh fluid goes in through a soft tube (the catheter), stays for some hours while it draws out waste and extra water, then drains out. You do this at home, by hand during the day (CAPD) or with a machine at night (APD). Training is done; the first month is when habits are set for good.')
             + weeks, 'teal', divider=False)

    space = two(box('green', 'Your exchange space', ul([
                    'A clean table or counter, wiped before each exchange. A room you can close.',
                    '<b>Fans and aircon off</b> during the connection, windows closed: moving air carries dust and germs.',
                    '<b>No pets</b> in the room, and no one coughing nearby. Wear a mask if your unit taught you to.',
                    'Bags stored in their boxes, off the floor, out of the sun, in a cool dry place.',
                    'Warm a bag only the way your unit showed you (dry heat). Never in a microwave or in hot water.'])),
                box('amber', 'Check every bag before you use it', ul([
                    'The <b>strength</b> is the one your team prescribed for this exchange.',
                    'The <b>expiry date</b> has not passed.',
                    'The fluid is <b>clear</b>, the bag is dry, and nothing leaks when you press it gently.',
                    'The seals and caps are in place. If anything is wrong, set the bag aside and use another; tell your supplier.'])))
    s2 = sec(2, 'Setting up <em>a clean space</em>', space, 'green')
    page1 = (s1 + fig('weeks', 'A four-week timeline of the first month of peritoneal dialysis at home: first days alone, learning your body, building a routine, first review.',
                      '<b>Your first month at home.</b> Each week adds one habit.')
             + s2 + fig('space', 'A clean exchange corner at home: wiped table, closed window, fan switched off, no pets, bags off the floor, the PD unit number on the wall.',
                        '<b>A clean space.</b> Most infections start with a small slip in the routine.'))

    exch = steps([
        '<b>Prepare.</b> Gather the bag, a new cap, clamps and your log. Check the bag (strength, expiry, clear, no leaks).',
        '<b>Clean your hands.</b> Wash with soap and water for at least 20 seconds and dry with a clean towel, or use the hand rub your unit gave you. Mask on if you were taught to.',
        '<b>Connect.</b> Join the bag to your catheter line exactly as trained. Do not touch the open tips.',
        '<b>Drain.</b> Let the used fluid drain out (often about 20 minutes). Look at it: it should be <b>clear</b> enough to read newsprint through it.',
        '<b>Flush and fill.</b> Flush as taught, then let the fresh fluid run in (often about 10 minutes).',
        '<b>Disconnect.</b> Close the line with a <b>new cap</b> every time. Never reuse a cap.',
        '<b>Record.</b> Write the bag strength, the time, the amount out and whether the drain was clear in your PD log.'], 'blue')
    s3 = sec(3, 'A manual exchange, <em>step by step</em>',
             exch + p('Bag systems and brands differ. Always follow the exact steps and times from your own PD nurse; this list is a reminder, not a replacement.', 'nh-small'),
             'blue')
    apd = two(ul([
        'A cycler does the exchanges for you at night, over about 8 to 10 hours. Set it up the same clean way: hands, table, air.',
        'Answer alarms calmly. Most are about a kinked line or your position in bed; your nurse will show you the common ones.',
        'Keep the cycler, its lines and your bags away from children and pets.']),
        box('amber', 'Brownouts and typhoons', ul([
            'Know <b>how to finish by hand</b>: keep manual-exchange supplies at home and practice a manual exchange every few weeks.',
            'If the power fails during a cycle, follow the steps your unit taught you for disconnecting safely, then do a manual exchange if needed.',
            'Keep a <b>flashlight</b>, a charged phone and at least a few days of bags before typhoon season. Ask your unit about a backup plan.'])))
    s4 = sec(4, 'Using a cycler <em>(APD)</em>', apd, 'teal')
    page2 = (s3 + fig('exchange', 'Step-by-step pictures of a manual peritoneal dialysis exchange: check the bag, wash hands, connect, drain, fill, disconnect with a new cap, record.',
                      '<b>One exchange.</b> Same steps, same order, every time.')
             + s4)

    exit_ = two(box('teal', 'Every day', ul([
                    'Wash your hands, then look at the exit site (where the tube leaves your skin) in good light.',
                    'Clean it the way your unit taught you. Put on the <b>antibiotic cream</b> if one was prescribed (many units use one daily).',
                    'Keep the catheter <b>taped or held</b> so it does not pull or swing. Never use scissors near the tube.',
                    'Shower when your team says the site has healed. Avoid tub baths, rivers, the sea and swimming pools unless your team says yes.'])),
                box('red', 'Call your PD team right away if you see', ul([
                    '<b>Pus</b> or wet discharge from the exit site: this is an infection.',
                    'Redness spreading around the tube, swelling, pain or new crusting.',
                    'Pain or a lump along the tunnel under the skin.',
                    'A crack, a cut, a leak or a loose part on the catheter.',
                    'With <b>fever or belly pain</b>: call now, even at night.'])))
    s5 = sec(5, 'Caring for <em>your exit site</em>', exit_, 'teal')
    perit = two(box('red', 'Cloudy bag = call your PD unit now', ul([
                    'A <b>cloudy</b> drain bag, with or without belly pain or fever, can mean <b>peritonitis</b>, an infection inside the belly.',
                    '<b>Call at once, even at night.</b> Keep the cloudy bag and bring it in: the unit tests it to choose the right antibiotic.',
                    'Peritonitis treated early usually clears with antibiotics, often given in the PD bags. Waiting can cost the catheter, or your life.'])),
                box('amber', 'If the line opens, leaks or you touch the tip', ul([
                    'This is a <b>contamination</b>. Clamp the line, put on a new sterile cap if you can, and <b>call your PD unit</b> before the next exchange.',
                    'You may need a new transfer set or a dose of antibiotics, even if you feel well.',
                    'Do not just carry on and hope. Tell the nurse what happened; nobody will scold you.'])))
    s6 = sec(6, 'Cloudy bags <em>and infection</em>', perit, 'red')
    page3 = (s5 + fig('exit-site', 'Daily exit-site care: wash hands, look in good light, clean, apply antibiotic cream if prescribed, secure the catheter; pus or redness means call the unit.',
                      '<b>Your exit site.</b> Look every day. Pus means infection.')
             + s6 + fig('cloudy', 'Two drain bags side by side over newsprint: a clear bag where the print can be read, and a cloudy bag where it cannot, with the words call your PD unit now.',
                        '<b>Clear or cloudy?</b> If you cannot read print through the bag, call.'))

    fluid = two(ul([
        '<b>Weigh yourself every morning</b> after the toilet, before breakfast, with the belly drained if you were taught to. Write it down with your blood pressure.',
        'Your bags come in strengths (for example 1.5%, 2.5% and 4.25% dextrose). <b>Stronger bags pull more water</b> but add sugar and wear the lining faster.',
        'Use the strengths your team prescribed. Ask before using strong bags on your own.']),
        two(box('amber', 'Too much water', ul(['Weight up, swelling of legs or eyelids', 'Short of breath, cannot lie flat', 'Blood pressure higher than usual'])),
            box('blue', 'Too little water', ul(['Weight down, dizzy when standing', 'Cramps, very dry mouth', 'Blood pressure lower than usual']))))
    s7 = sec(7, 'Weight, fluid and <em>bag strengths</em>',
             fluid + p('Either one: call your PD unit for advice on your bags. Breathlessness at rest is an emergency.', 'nh-small'), 'blue')
    food = two(box('green', 'What usually changes on PD', ul([
                   '<b>More protein than before.</b> PD fluid carries some protein out every day. Most adults on PD need about 1.0 to 1.2 g of protein per kg of body weight a day: fish, chicken, egg white, tofu at every meal.',
                   '<b>Potassium is often LOW, not high,</b> on PD. Do not cut fruits and vegetables unless your labs show high potassium. Low potassium also makes peritonitis more likely.',
                   '<b>The bags contain sugar.</b> Watch rice, sweets and soft drinks, especially with diabetes; weight can creep up.',
                   'Salt still matters: it makes you thirsty and raises blood pressure.'])),
               box('amber', 'Keep your bowels moving', ul([
                   'Constipation can stop the fluid draining well and makes infection from the bowel more likely.',
                   'Eat fiber you are allowed (vegetables, fruits, oats), move every day, and ask your doctor for a stool softener if needed.',
                   'Avoid laxatives or enemas containing phosphate or magnesium unless your doctor says yes.'])))
    s8 = sec(8, 'Food <em>on PD</em>', food, 'green')
    page4 = s7 + fig('strengths', 'Three PD bags of different strengths beside a bathroom scale and a blood pressure monitor, with signs of too much and too little water.',
                     '<b>Weight and bags.</b> Your morning weight tells you which way the water is going.') + s8

    meds = ('<table class="nh-tbl"><tr><th style="width:46mm">Situation</th><th>What to do</th></tr>'
            '<tr><td class="lbl">Any new medicine</td><td>Tell every doctor and pharmacist: “I am on peritoneal dialysis.” Many medicines, especially antibiotics, need a kidney dose.</td></tr>'
            '<tr class="alt"><td class="lbl">Pain relievers</td><td>Avoid NSAIDs (mefenamic acid, ibuprofen, naproxen, diclofenac). They can hurt the kidney function you still have.</td></tr>'
            '<tr><td class="lbl">Colonoscopy, gynecologic procedure or dental work</td><td>Tell the doctor you are on PD <b>before</b> the procedure. You may need antibiotics first and to drain your belly.</td></tr>'
            '<tr class="alt"><td class="lbl">Acid or ulcer medicines</td><td>Ask your nephrologist before taking stomach-acid pills long term; some are linked with more peritonitis.</td></tr>'
            '<tr><td class="lbl">Herbal remedies and supplements</td><td>Ask first. “Natural” is not always safe for kidneys.</td></tr>'
            '<tr class="alt"><td class="lbl">Your remaining urine</td><td>Most people still pass urine early on PD. Protect it: no NSAIDs, ask before contrast dye, and tell your team if it drops.</td></tr></table>')
    s9 = sec(9, 'Medicines <em>and procedures</em>', meds, 'amber')
    supplies = two(ul([
        'Agree on a <b>delivery day</b> with your supplier and count your boxes weekly. Order before you are down to one week.',
        'Keep a small <b>spare stock</b> for typhoons, floods and holidays when deliveries stop.',
        'Check expiry dates when boxes arrive; use the oldest first.']),
        ul([
        'PhilHealth has a <b>PD Z benefit</b> for registered patients. The amounts are in our PhilHealth handout (as announced; confirm with PhilHealth and your unit’s PhilHealth desk).',
        'Ask your unit about the Malasakit Center and other help for costs PhilHealth does not cover.',
        'Keep receipts and delivery slips in one folder.']))
    s10 = sec(10, 'Supplies <em>and costs</em>', supplies, 'teal')
    feel = two(box('blue', 'Feelings and family', ul([
                   'Doing your own dialysis can feel heavy at first. Most people feel more confident by the end of the first month.',
                   'Teach one family member the steps as a back-up, with your PD nurse.',
                   'Many people on PD go back to work, school or travel. Ask your unit how to plan it.',
                   'Low mood, poor sleep or worry that does not lift: tell your team. Help is available.'])),
               box('amber', 'Myths and facts', ul([
                   '<b>Myth:</b> a slightly cloudy bag can wait until the clinic visit. <b>Fact:</b> cloudy means call now.',
                   '<b>Myth:</b> on PD I must avoid all fruits. <b>Fact:</b> many people on PD need more potassium, not less. Follow your labs.',
                   '<b>Myth:</b> strong bags are better because they take out more water. <b>Fact:</b> use them only as prescribed; they add sugar and wear the lining.',
                   '<b>Myth:</b> once trained, I never need retraining. <b>Fact:</b> retraining after an infection or a long break is normal and recommended.'])))
    s11 = sec(11, 'Feelings, <em>myths and facts</em>', feel, 'blue')
    page5 = s9 + s10 + s11

    call = ('<table class="nh-tbl"><tr><th style="width:62mm">Whom to call</th><th>Name and number</th></tr>'
            + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('wc'))
                      for k, lab in enumerate(['My PD unit (day)', 'PD nurse or after-hours line',
                                               'PD supplier hotline (Baxter or Fresenius)', 'My nephrologist',
                                               'My supplier and delivery day', 'My bag strengths and exchanges a day',
                                               'My target weight', 'Nearest emergency room', 'Family member who can help with exchanges']))
            + '</table>')
    s12 = sec(12, 'Whom <em>to call</em>', call
              + p('Baxter and Fresenius run hotlines for their PD patients. Ask for yours and write it above.', 'nh-small')
              + box('red', 'Call 911 or go to the emergency room now', ul([
                  '<b>Chest pain</b>, severe shortness of breath, or you cannot lie flat.',
                  'Fainting, confusion, or new weakness of the face, arm or leg.',
                  'Severe belly pain with fever and vomiting, if you cannot reach your PD unit.'])), 'red', divider=False)
    qs = f.chklist(['What are my bag strengths, and when may I change them?', 'What is my target weight?',
                    'Which exit-site cleaner and cream do I use, and how often?', 'What do I do if the power fails during a cycle?',
                    'When is my first review and which labs are due?', 'Should my potassium be checked soon?',
                    'Who can I call at night or in a typhoon?'])
    s13 = sec(13, 'Questions to ask <em>this month</em>', qs, 'teal')
    s14 = sec(14, 'Remember', lang4('Clean hands, clear bag, healthy exit site. Cloudy bag: call your PD unit now.',
                                    'Malinis na kamay, malinaw na bag, malusog na exit site. Malabo ang bag: tawagan agad ang PD unit mo.',
                                    'Limpyo nga kamot, tin-aw nga bag, himsog nga exit site. Lubog ang bag: tawgi dayon ang imong PD unit.',
                                    'Malinis a gamat, malino a bag, masalusu a exit site. Malabu ing bag: tawagan mu agad ing PD unit mu.'),
                'blue')
    page6 = s12 + s13 + s14
    pages = [('Week by Week and a Clean Space', page1), ('Exchanges and the Cycler', page2),
             ('Exit Site and Infection', page3), ('Weight, Fluid and Food', page4),
             ('Medicines, Supplies and Feelings', page5), ('Whom to Call', page6)]
    return m, pages, [REFS['LI'], REFS['CHOW'], refs_b.RB['PD_BROWN20'], REFS['IKIZLER']]


CT.C[SLUG] = dict(
    example=('A worked example: Aling Nora, 58',
             '<p>Nora, a sari-sari store owner from Iloilo with diabetes, chose manual PD (CAPD) so she could keep her store open. Her daughter Joy trained with her. Names and details are invented.</p>'
             '<ul><li><b>Week 1:</b> she did four exchanges a day at a cleared table behind the store, fan off, cat shut outside. Slow, but every step was right.</li>'
             '<li><b>Week 2:</b> her morning weight rose 1.5 kg with puffy eyelids after a fiesta. The PD nurse changed one bag to a stronger strength for three days, then back.</li>'
             '<li><b>Week 3:</b> a drain bag looked hazy one morning. Joy called the unit at 6 AM and brought the bag in. It was early peritonitis; antibiotics in her bags cleared it, and the nurse reviewed her hand washing with her.</li>'
             '<li><b>Week 4:</b> at her review her potassium was low, so she was told to eat more fruits and vegetables, not fewer, and a stool softener ended her constipation.</li></ul>'),
    faq=[('Can I sleep, travel or work on PD?', 'Yes. Exchanges can fit around work, and a cycler works overnight. For travel, ask your supplier to deliver bags to where you are going and bring your log and prescription.'),
         ('Why does my belly look bigger?', 'Some fluid is always inside between drains, and sugar in the fluid can add body weight. Tell your team about new swelling at the catheter or groin: it may be a hernia or a leak.'),
         ('The fluid drains slowly. What do I do?', 'Check for kinks and clamps, change position, and treat constipation. If it still drains poorly, call your PD unit.'),
         ('Can I switch to hemodialysis later?', 'Yes. Many people move between treatments over the years, or get a transplant. Talk about it with your nephrologist.')],
    clin=[('Guideline positions', [
            'ISPD peritonitis 2022: training by a PD nurse with retraining after peritonitis or interruption; prompt presentation for cloudy effluent; antibiotic prophylaxis after wet contamination and before colonoscopy or invasive gynecologic procedures (abdomen drained); address modifiable risks (domestic pets, hypokalemia, H2-receptor antagonists).',
            'ISPD catheter-related infection 2023: daily topical antibiotic (cream or ointment) to the exit site; purulent drainage defines exit-site infection; report erythema, pain or crusting early.',
            'ISPD 2020 prescribing: goal-directed PD built around symptoms, residual kidney function and life goals rather than small-solute targets alone.',
            'KDOQI 2020 nutrition: 1.0 to 1.2 g/kg/day protein for metabolically stable adults on maintenance dialysis, PD included.']),
          ('Practical points (Philippines)', [
            'Check potassium early: hypokalemia is common on PD and is a peritonitis risk factor; do not give generic high-potassium food restrictions to PD patients.',
            'Plan for brownouts and typhoons: manual-exchange competence and spare supplies for APD patients; confirm the PhilHealth PD Z benefit registration and supply delivery schedule early.'])],
    links=[('guides/peritoneal-dialysis-ckd', 'Peritoneal dialysis in CKD'), ('guides/dialysis-access-care', 'Dialysis access care'),
           ('guides/calc-pd-adequacy', 'PD adequacy calculator'), ('downloads/rcm-pd-exchange-exit-site-log', 'PD exchange and exit-site log')],
    qr=('guides/peritoneal-dialysis-ckd', 'Read the Peritoneal Dialysis guide'),
    refs=[])
