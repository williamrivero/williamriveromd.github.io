"""Caring for Someone With Kidney Disease (December 16, 2026; fourth of Dr. Rivero's seven new handouts).

One builder for build_caregiver_handout.py, plus content.C and refs_b.RB. Unpublished until Dr. Rivero signs off.

Scope: a practical handout for the family member who looks after a person with CKD or on dialysis: the caregiver's
place on the care team, daily tasks (medicines, food and fluids, dialysis days, access care, home readings,
appointments), emergencies, talking and deciding together (mood, advance care planning), caring for yourself, money
and paperwork in the Philippines, a family task rota, an emergency information card and questions.
Overlap: guides/caregiver-guide-ckd holds the long-form guide; access care, red flags and advance care planning are
linked to their own guide and handouts rather than repeated in depth.

Facts and where they were checked (December 16, 2026):
- Gilbertson et al., AJKD 2019;73:332-343 (systematic review, 61 studies, 5,367 caregivers, 21 countries): caregiver
  quality of life poorer than the general population, comparable to caregivers in other chronic diseases; most
  caregivers were female spouses. Study quality generally poor (stated as such for clinicians).
- Senior citizen (RA 9994) and PWD (RA 10754) medicine discount: 20% off and VAT exemption (site SC/PWD calculator
  sources: BIR RR 5-2017, DOH AO 2010-0032). PWD ID eligibility for kidney failure is not stated as fact; the handout
  says to ask the city or municipal PWD office (PDAO).
- PhilHealth session counts change by year: the handout says to ask the unit, without a number.
Dec 18 2026 expansion (thin-handout audit, set 3): dialysis days step by step, a safer home (falls), cooking for the
household (seasoning swaps, boiling and draining vegetables to lower potassium with the dietitian, no star fruit), a
medicine-routine figure. No new numbers. 4 new figure slots.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4, exists  # noqa: E402
from refs import R as REFS  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-caring-for-someone-with-kidney-disease'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'CG_GILB19': 'Gilbertson, E. L., Krishnasamy, R., Foote, C., Kennard, A. L., Jardine, M. J., &amp; Gray, N. A. (2019). Burden of care and quality of life among caregivers for adults receiving maintenance dialysis: A systematic review. <em>American Journal of Kidney Diseases</em>, <em>73</em>(3), 332–343. ' + doi('10.1053/j.ajkd.2018.09.006'),
}
refs_b.RB.update(R)


def fig(name, alt, cap, w=164):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:%dmm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, w, cap))


def tbl(head, rows, widths=None):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    return '<table class="nh-tbl">%s%s</table>' % ('<tr>%s</tr>' % th, body)


def builder():
    f = Form('cg')
    m = dict(slug=SLUG,
             title='Caring for Someone With Kidney Disease',
             doc_title='Caring for Someone With Kidney Disease',
             subject='A practical guide for Filipino family caregivers of a person with chronic kidney disease or on dialysis: your place on the care team, daily tasks (medicines, food and fluids, dialysis days, fistula and catheter care, blood pressure and weight, appointments), emergencies, talking and deciding together, low mood and advance care planning, caring for yourself, PhilHealth, senior citizen and PWD discounts and other help, a family task rota, an emergency information card and questions.',
             keywords='caregiver, family caregiver, tagapag-alaga, kidney disease, CKD, dialysis, hemodialysis, peritoneal dialysis, fistula care, catheter care, caregiver burnout, advance care planning, PhilHealth, senior citizen discount, PWD discount, Malasakit, Philippines',
             guide='guides/caregiver-guide-ckd',
             more_guides=[('guides/dialysis-access-care', 'Dialysis access care'),
                          ('guides/advance-care-planning-dialysis', 'Advance care planning on dialysis'),
                          ('guides/ckd-mental-health-sleep', 'Mental health and sleep in CKD'),
                          ('downloads/rcm-av-fistula-graft-self-care', 'Fistula and graft self-care (handout)'),
                          ('downloads/rcm-emergency-red-flag-card', 'Emergency red-flag card (handout)'),
                          ('downloads/rcm-how-much-can-i-drink', 'How Much Can I Drink? (handout)'),
                          ('downloads/rcm-my-kidney-care-plan', 'My Kidney Care Plan (handout)')],
             tools=[],
             reviewed='December 18, 2026', reviewed_iso='2026-12-18',
             tag='Family guide · Caregiving', tag_color='teal', emoji='🤝',
             hero_title='Caring for Someone<br><em>With Kidney Disease</em>',
             hero_sub='What to do each day, what to watch for, and how to keep going without burning out.<br><em>For the family member who is always there.</em>',
             stats=[('6', 'daily jobs you can share across the family'),
                    ('20%', 'senior citizen or PWD discount on medicines, plus no VAT'),
                    ('1 card', 'of emergency information to keep in the wallet and on the ref')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'You are <em>part of the care team</em>',
             p('Kidney disease is cared for <b>at home</b> far more than in the clinic. The person who reminds about medicines, cooks with less salt, '
               'brings the patient to dialysis and notices when something is wrong is as important as the nurse and the doctor. '
               'Ask the team to <b>treat you as a member</b>: to explain the plan to you, and to tell you whom to call.')
             + two(box('teal', 'What studies say about caregivers', ul([
                     'A review of 61 studies with 5,367 caregivers of people on dialysis found that caregivers’ quality of life is <b>lower than average</b>, '
                     'about the same as caregivers of other long illnesses (Gilbertson et al., 2019).',
                     'Most caregivers were <b>wives and other women</b> in the family, often caring alone.',
                     'Tiredness, worry and money stress are <b>common and expected</b>, not a sign of weakness.'])),
                   box('green', 'What helps most', ul([
                     '<b>Knowing the plan</b>: medicines, diet, dialysis schedule and warning signs.',
                     '<b>Sharing the work</b> across the family instead of one person doing everything.',
                     'Letting the patient do <b>as much as they can</b> for themselves.',
                     'Asking for help <b>early</b>, before you are exhausted.']))),
             'teal', divider=False)
    s2 = sec(2, 'Six daily jobs, <em>and how to do them well</em>',
             tbl(['Job', 'How to do it well', 'Avoid'], [
                 ['Medicines', 'Keep one up-to-date list; use a weekly pill box; refill before running out; bring all bottles to visits', '<b>Pain relievers</b> like ibuprofen or mefenamic acid, herbal “panlinis ng bato”, and new supplements without asking'],
                 ['Food and fluids', 'Cook with less salt (patis, toyo, bagoong count); follow the potassium and phosphorus lists; count drinks and sabaw if there is a fluid limit', 'Cooking separate salty food for the rest of the family and sharing it'],
                 ['Dialysis days', 'Arrive on time, every session; bring a jacket, snack if allowed, and the medicine list; call the unit before missing', '<b>Skipping or shortening</b> sessions, even when the patient feels fine'],
                 ['The access', 'Fistula: feel the buzz (thrill) every day; no blood pressure cuff, needles or tight sleeves on that arm. Catheter: keep it dry and covered', 'Sleeping on the fistula arm; showering over a catheter dressing'],
                 ['Home readings', 'Blood pressure and morning weight in a notebook; blood sugar if diabetic', 'Changing medicine doses yourself because of one reading'],
                 ['Appointments and labs', 'One calendar for the household; bring the last results and the question list', 'Going alone when the plan is changing; bring the patient’s main caregiver'],
             ], ['26mm', None, '58mm'])
             + fig('pillbox', 'A weekly pill box being filled on Sunday from an up-to-date medicine list, with old bottles of stopped medicines set aside in a bag.',
                   '<b>One list, one pill box, one day a week to refill.</b>', w=110),
             'blue')
    s2b = sec(3, 'Dialysis days, <em>step by step</em>',
             two(box('teal', 'Before the session', ul([
                     'Check the <b>fistula buzz</b> before leaving home.',
                     'Ask the team which medicines to take that morning; some blood pressure pills are <b>held before dialysis</b>.',
                     'A light meal if the unit allows it. Weigh in the same clothes each time.',
                     'Pack: medicine list, jacket or blanket, a snack if allowed, ID and PhilHealth papers, your phone.'])),
                   box('blue', 'During and after', ul([
                     'Many units let a companion wait outside. Use the hours to rest, eat or run errands, and keep your phone on.',
                     'After the session many people feel <b>tired or dizzy</b>. Help them sit for a few minutes, then stand slowly.',
                     'No heavy lifting with the access arm. Keep the bandage on as long as the nurse says.',
                     'At home, watch for <b>bleeding</b> from the needle sites and check the buzz again.'])))
             + fig('dialysis-day', 'A dialysis day in three scenes: packing a bag at home, the caregiver waiting outside the unit, and helping the patient stand slowly after the session.',
                   '<b>Before, during, after.</b> A routine makes dialysis days easier for everyone.', w=120),
             'blue')
    s2c = sec(4, 'A safer home, <em>fewer falls</em>',
             p('Falls are more likely in kidney disease, and most likely <b>right after dialysis</b>, when blood pressure dips. '
               'Weak muscles, poor eyesight from diabetes and getting up at night to pass urine add to the risk.')
             + ul(['A <b>night light</b> on the way to the toilet.',
                   'Clear loose rugs, wires and clutter from walkways.',
                   'A sturdy chair or grab bar by the toilet and the bath; a low stool for <b>tabo-and-timba</b> bathing.',
                   'Slippers or sandals with a grip; no bare feet on wet floors.',
                   'Stand up in stages: sit on the bed edge first, then stand, then walk.',
                   'After a fall, do not rush to lift. Check for pain or injury first, and call the doctor if the head was hit, especially on a blood thinner.'], cols2=True)
             + fig('safe-home', 'A safer Filipino home: a night light in the hallway, a grab bar beside the toilet, a low stool in the bathroom, no loose rugs, and non-slip sandals.',
                   '<b>Small changes, fewer falls.</b>', w=120),
             'amber')
    s2d = sec(5, 'Cooking <em>for the whole household</em>',
             two(box('green', 'One pot for everyone', ul([
                     'Cook <b>one meal with less salt</b> for the whole family; it is healthier for everyone.',
                     'Flavor with <b>calamansi, garlic, onion, ginger, pepper and herbs</b> instead of patis, toyo, bagoong and seasoning cubes.',
                     'Serve the patient’s portion <b>before</b> adding salty sauces for others.',
                     'Ask the dietitian about <b>boiling cut vegetables</b> in plenty of water and throwing the water away; this lowers their potassium.'])),
                 box('amber', 'Watch out for', ul([
                     '<b>Star fruit (balimbing)</b>: never; it can poison people with weak kidneys.',
                     'Instant noodles, canned meats, chips and processed snacks: very salty.',
                     'With a fluid limit, <b>sabaw, ice and fruit</b> count too.',
                     'Herbal teas and “pampalakas” supplements: ask first.'])))
             + fig('family-kitchen', 'A family kitchen: the caregiver seasoning a pot with calamansi, garlic and ginger while the patis and seasoning cubes are put away, and the patient’s plate served first.',
                   '<b>Less salt in the pot, more flavor from the market.</b>', w=120),
             'green')
    s3 = sec(6, 'Emergencies: <em>know the signs</em>',
             two(box('red', 'Call for help or go to the emergency room now', ul([
                     'Chest pain, severe breathlessness or breathless lying flat',
                     'New confusion, very drowsy, a seizure, or new weakness of one side',
                     'Severe weakness or a slow or irregular pulse after a missed session (possible high potassium)',
                     'Heavy fistula bleeding (call 911 at once), or oozing that does not stop after 10 minutes of firm pressure',
                     'Fever or chills with a dialysis catheter'])),
                 box('amber', 'Call the dialysis unit or doctor today', ul([
                     'No buzz in the fistula',
                     'Swelling of the legs or face, or weight far above the limit',
                     'Vomiting, diarrhea or not eating for a day',
                     'A missed or shortened session',
                     'A fall, or a new medicine from another doctor']))),
             'red')
    s4 = sec(7, 'Talking and <em>deciding together</em>',
             ul(['<b>Low mood is common</b> in kidney disease. Watch for loss of interest, poor sleep, not eating, or talk of being a burden. Tell the team; it is treatable.',
                 'Let the patient <b>lead</b> decisions about their own care when they can. Your role is to help them understand and remember.',
                 'Talk early about <b>what matters most</b> to them: home or hospital, how much treatment, who decides if they cannot. This is <b>advance care planning</b>, and it is easier when the patient is well.',
                 'Keep one <b>family spokesperson</b> for the care team, so messages do not get lost.']),
             'green')
    s5 = sec(8, 'Caring for <em>yourself</em>',
             two(box('teal', 'Every week', ul([
                     'Sleep, eat and drink properly; keep <b>your own</b> checkups and medicines.',
                     'Take a <b>break</b>: an hour a day and a half-day a week that is yours, while someone else takes over.',
                     'Move your body: a walk while the patient is on dialysis counts.',
                     'Talk to someone: a friend, your parish, a patient support group, the unit social worker.'])),
                 box('amber', 'Signs you need more help now', ul([
                     'You feel exhausted even after sleeping.',
                     'You are often irritable, tearful or hopeless.',
                     'You are skipping your own medicines or meals.',
                     'You have thoughts of harming yourself or the person you care for: <b>tell a doctor today</b>, or call the National Center for Mental Health crisis line (1553).']))),
             'amber')
    s6 = sec(9, 'Money and <em>paperwork</em>',
             ul(['<b>PhilHealth</b>: ask the dialysis unit how many sessions your benefit covers this year and what papers are needed; keep copies of the MDR and receipts.',
                 '<b>Senior citizen or PWD discount</b>: 20% off and no VAT on prescribed medicines (RA 9994, RA 10754). Bring the ID and the purchase booklet. Ask your city or municipal PWD office (PDAO) whether the patient qualifies for a PWD ID.',
                 'In government hospitals: <b>Malasakit Center</b>. Also ask about <b>PCSO</b> Medical Access Program and <b>DSWD</b> Assistance to Individuals in Crisis Situations (AICS).',
                 'Ask the doctor about <b>generic</b> medicines; never stretch doses to save money.',
                 'Keep one folder with IDs, PhilHealth papers, the latest results, the medicine list and the emergency card.']),
             'blue')
    rota = ''.join('<tr%s><td class="lbl">%s</td><td>%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', job, f.i('f'), f.i('f'))
                   for k, job in enumerate(['Medicines and refills', 'Cooking and shopping', 'Dialysis rides', 'Access and home readings',
                                            'Appointments and labs', 'Money and paperwork', 'Caregiver’s day off']))
    s7 = sec(10, 'Our family <em>task rota</em>',
             '<table class="nh-tbl log"><tr><th style="width:52mm">Job</th><th>Who</th><th>Back-up</th></tr>' + rota + '</table>',
             'teal')
    s8 = sec(11, 'Emergency <em>information card</em>',
             p('Fill this in, cut it out or copy it, and keep one in the patient’s wallet and one on the refrigerator.', 'nh-small')
             + '<div class="nh-lines">' + ''.join(f.line(x) for x in [
                 'Patient’s name and age', 'Kidney condition and treatment', 'Dialysis unit and phone', 'Dialysis days and time',
                 'Access type and arm', 'Dry weight (kg)', 'Allergies', 'Main medicines (or where the list is)', 'Nephrologist and phone',
                 'Caregiver’s name and phone']) + '</div>',
             'red')
    s9 = sec(12, 'Our plan <em>in four languages</em>',
              lang4('We share the work. We never skip dialysis. We know the warning signs and whom to call. The caregiver rests too.',
                    'Hati-hati kami sa gawain. Hindi kami lumalaktaw sa dialysis. Alam namin ang mga babala at kung sino ang tatawagan. Nagpapahinga rin ang tagapag-alaga.',
                    'Gibahin-bahin namo ang buluhaton. Dili mi molaktaw sa dialysis. Kahibalo mi sa mga timailhan ug kinsa ang tawagan. Mopahulay usab ang tig-atiman.',
                    'Pakibabagi mi king obra. E mi lalaktawan ing dialysis. Balu mi ding pamakiabiso ampong nanu ing tatawagan. Magpainawa ya mu rin ing mamaintindi.'),
              'teal')
    s10 = sec(13, 'Questions to ask <em>the care team</em>',
              f.chklist(['What should I check every day, and what numbers should worry me?', 'Which medicines are the most important not to miss?',
                         'What can the patient still do on their own?', 'Whom do I call at night or on weekends?',
                         'Is there a caregiver class, support group or social worker here?', 'Can we talk about what matters most if things get worse?']),
              'blue')
    page1 = fig('overview', 'The caregiver at the center of the care team: medicines, food and fluids, dialysis days, access care, home readings and appointments, with family sharing the work.',
                '<b>Caregiving at a glance.</b>') + s1 + s2
    page1b = s2b + s2c
    page1c = s2d
    page2 = s3 + s4 + fig('self', 'Caring for yourself: rest, your own checkups, sharing tasks and asking for help early.',
                          '<b>You cannot pour from an empty cup.</b>') + s5
    page3 = s6 + s7 + s8
    page4 = s9 + s10
    pages = [('The Caregiver and the Daily Jobs', page1), ('Dialysis Days; A Safer Home', page1b), ('Cooking for the Household', page1c), ('Emergencies, Decisions and Your Own Health', page2),
             ('Money, Rota and Emergency Card', page3), ('Our Plan and Questions', page4)]
    return m, pages, [REFS['KDIGO24'], refs_b.RB['CG_GILB19']]


CT.C[SLUG] = dict(
    example=('A composite story: the Dela Cruz family',
             '<p><i>A composite of several families, with details changed; not real people.</i> Lolo Ben, 71, started hemodialysis last year. His wife, Lola Nena, 68, did everything for him alone.</p>'
             '<ul><li>After four months Lola Nena was sleeping four hours a night, had stopped her own blood pressure pills and cried in the waiting area.</li>'
             '<li>The unit social worker met the family. Their son took the Tuesday and Saturday rides, a granddaughter handled the pill box and refills each Sunday, '
             'and a daughter abroad paid for the tricycle on the other days.</li>'
             '<li>They filled in the emergency card. Two months later, when Lolo Ben was weak and confused after a missed session, the neighbor who found him '
             'showed the card at the emergency room; his potassium was high and he was treated in time.</li>'
             '<li>Lola Nena now has Thursday mornings for church and the market, and is back on her own medicines.</li></ul>'),
    faq=[('I feel guilty when I rest. Is that normal?', 'Very. But a rested caregiver makes fewer mistakes and lasts longer. Rest is part of the care plan.'),
         ('Should I do everything for my family member?', 'No. Doing what they can for themselves keeps their strength and dignity. Help with what they cannot do.'),
         ('Can I stay with the patient during dialysis?', 'It depends on the unit. Ask; many allow a companion in the waiting area, and some allow short visits by the chair.'),
         ('What if we cannot afford all the medicines?', 'Tell the doctor. Generics, the senior citizen or PWD discount, Malasakit, PCSO and DSWD help can close the gap. Do not cut doses on your own.'),
         ('How do we talk about the future without scaring them?', 'Ask what matters most to them and what they worry about. Your nephrologist can help start the conversation.')],
    clin=[('Evidence', [
            'Gilbertson et al., 2019 (61 studies, 5,367 caregivers, 21 countries): caregiver QoL below the general population and comparable to other chronic-disease caregivers; mostly female spouses; mostly cross-sectional, generally poor quality, 70 different scales.',
            'KDIGO 2024 CKD: patient-centered care involving family in education and decisions; screen for depression and support self-management.']),
          ('Practical points (Philippines)', [
            'Identify the primary caregiver at the first visit, document a back-up, and give the emergency card.',
            'Refer early to the unit social worker for PhilHealth, SC/PWD discount, Malasakit, PCSO and DSWD AICS; ask caregivers about their own sleep, mood and medicines.',
            'Advance care planning conversations are easier when started during stable periods; involve the family spokesperson.'])],
    links=[('guides/caregiver-guide-ckd', 'Caregiver guide'), ('guides/advance-care-planning-dialysis', 'Advance care planning')],
    qr=('guides/caregiver-guide-ckd', 'Read the full caregiver guide'),
    refs=[])
