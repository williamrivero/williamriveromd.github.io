"""High Blood Pressure and My Kidneys (December 17, 2026; first of Dr. Rivero's eleven new handouts).

One builder for build_bp_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: patients and families with CKD and high blood pressure: the two-way street, the numbers and the personal
target, measuring at home, salt and the Filipino salt sources, the medicine classes in plain words, the sick-day
pause, warning signs, a 7-day home log and questions. The Home BP & Weight Log, Kidney-Heart Protective Medicines and
Sick-Day Card handouts, the BP guides and the sodium food guide are linked instead of repeated.

Facts and where they were checked (December 17, 2026):
- KDIGO 2021 BP in CKD: SBP < 120 mm Hg when tolerated, using standardized office BP; ACEi or ARB for CKD with
  albuminuria; do not combine ACEi + ARB.
- 2025 AHA/ACC high BP guideline: categories normal < 120/< 80, elevated 120-129/< 80, stage 1 130-139 or 80-89,
  stage 2 >= 140 or >= 90; general treatment goal < 130/80; severe >= 180/120.
- AHA 2019 measurement statement (Muntner): rest 5 min, back supported, feet flat, cuff on bare upper arm at heart
  level, no talking, 2 readings 1 min apart, morning and evening for about 7 days.
- KDIGO 2024 CKD: sodium < 2 g/day (about 5 g salt).
- Sodium in condiments: USDA FoodData Central SR Legacy: fish sauce 7,851 mg/100 g (1 Tbsp 18 g = about 1,410 mg);
  soy sauce (shoyu) 5,493 mg/100 g (1 Tbsp 16 g = about 880 mg).
- SPRINT (NEJM 2015): intensive SBP target < 120 lowered cardiovascular events and deaths in high-risk adults
  without diabetes, CKD subgroup included.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi, url  # noqa: E402

SLUG = 'rcm-high-blood-pressure-and-my-kidneys'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'BP_SPRINT15': 'SPRINT Research Group, Wright, J. T., Jr., Williamson, J. D., Whelton, P. K., Snyder, J. K., Sink, K. M., Rocco, M. V., Reboussin, D. M., Rahman, M., Oparil, S., Lewis, C. E., Kimmel, P. L., Johnson, K. C., Goff, D. C., Jr., Fine, L. J., Cutler, J. A., Cushman, W. C., Cheung, A. K., &amp; Ambrosius, W. T. (2015). A randomized trial of intensive versus standard blood-pressure control. <em>The New England Journal of Medicine</em>, <em>373</em>(22), 2103–2116. ' + doi('10.1056/NEJMoa1511939'),
 'BP_USDA': 'U.S. Department of Agriculture, Agricultural Research Service. (2019). <em>FoodData Central: SR Legacy</em> (Fish sauce, ready-to-serve; Soy sauce made from soy and wheat, shoyu) [Data set]. ' + url('https://fdc.nal.usda.gov/'),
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


def bp_log(f):
    cols = ['Day', 'Morning 1', 'Morning 2', 'Evening 1', 'Evening 2', 'Pulse', 'Medicines taken?']
    th = ''.join('<th>%s</th>' % c for c in cols)
    rows = ''.join('<tr%s><td class="lbl">%d</td>%s</tr>' % (' class="alt"' if d % 2 == 0 else '', d,
                   ''.join('<td>%s</td>' % f.i('d%d%d' % (d, j), '100%') for j in range(6))) for d in range(1, 8))
    return '<table class="nh-tbl" style="font-size:8.5pt">%s%s</table>' % ('<tr>%s</tr>' % th, rows)


def builder():
    f = Form('bp')
    m = dict(slug=SLUG,
             title='High Blood Pressure and My Kidneys',
             doc_title='High Blood Pressure and My Kidneys',
             subject='A plain-language guide for Filipino patients and families on high blood pressure and kidney disease: why it is a two-way street, the numbers and your own target, how to check your blood pressure at home, where the salt hides in Filipino food, what each kind of blood pressure medicine does, the sick-day pause, emergency warning signs, a 7-day home log and questions to ask.',
             keywords='high blood pressure, hypertension, chronic kidney disease, CKD, blood pressure target, home blood pressure, salt, sodium, patis, toyo, losartan, ACE inhibitor, ARB, amlodipine, SGLT2 inhibitor, KDIGO 2021, Philippines',
             guide='guides/managing-hypertension',
             more_guides=[('guides/hypertensive-kidney-disease', 'Hypertensive kidney disease'),
                          ('guides/ckd-blood-pressure-target-standardized', 'Your CKD blood pressure target'),
                          ('guides/difficult-to-control-hypertension', 'Hard-to-control blood pressure'),
                          ('downloads/rcm-home-bp-weight-log', 'Home BP and weight log (handout)'),
                          ('downloads/rcm-kidney-heart-protective-medicines', 'Medicines that protect my kidneys and heart (handout)'),
                          ('downloads/rcm-sick-day-medicine-card', 'Sick-day medicine card (handout)'),
                          ('downloads/rcm-sodium-food-guide', 'Sodium food guide (handout)')],
             tools=[('guides/calc-bp-map', 'Blood pressure and MAP calculator'),
                    ('guides/calc-sodium-intake', 'Sodium intake calculator')],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Blood pressure', tag_color='teal', emoji='🩺',
             hero_title='High Blood Pressure<br><em>and My Kidneys</em>',
             hero_sub='High blood pressure hurts the kidneys, and sick kidneys raise blood pressure. Here is how to break the cycle.<br><em>Bring your home readings when you read this with your doctor.</em>',
             stats=[('No pain', 'most people feel nothing until damage is done: the only way to know is to measure'),
                    ('Below 120', 'mm Hg top number: the KDIGO target for many people with CKD, when tolerated'),
                    ('1 tablespoon', 'of patis holds about 1,400 mg of sodium: most of a day’s 2,000 mg limit')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'A two-way street',
             p('Your kidneys clean the blood through about a million tiny filters. Each one is a small ball of thin blood vessels. '
               '<b>High blood pressure</b> pounds those filters day and night, scars them, and kidney function slowly falls. '
               'In turn, <b>sick kidneys hold on to salt and water</b> and release hormones that tighten the blood vessels, so blood pressure rises further.')
             + two(box('teal', 'Why it matters', ul([
                       'High blood pressure is one of the two biggest causes of kidney failure, with diabetes.',
                       'It also causes <b>stroke, heart attack and heart failure</b>, the commonest reasons people with kidney disease get sick.',
                       'Usually there is <b>no pain and no warning</b>. Feeling fine does not mean your pressure is fine.'])),
                   box('green', 'The good news', ul([
                       'Controlling blood pressure <b>slows kidney damage</b> and protects the heart and brain.',
                       'Less salt, daily movement and the right medicines work together.',
                       'You can check it yourself at home, cheaply and accurately.']))),
             divider=False)
    s2 = sec(2, 'Your numbers <em>and your target</em>',
             p('A reading has two numbers, for example <b>128/76</b>. The top number (systolic) is the pressure when the heart pumps; '
               'the bottom number (diastolic) is the pressure between beats. Both are in mm Hg.')
             + tbl(['Category (adults)', 'Top number', '', 'Bottom number'], [
                   ['Normal', 'below 120', 'and', 'below 80'],
                   ['Elevated', '120 to 129', 'and', 'below 80'],
                   ['High, stage 1', '130 to 139', 'or', '80 to 89'],
                   ['High, stage 2', '140 or higher', 'or', '90 or higher'],
                   ['Severe', '180 or higher', 'and/or', '120 or higher'],
               ], ['44mm', None, '14mm', None])
             + p('Categories from the 2025 American Heart Association and American College of Cardiology guideline (Jones et al., 2025).', 'nh-small')
             + two(box('blue', 'What target is right for me?', ul([
                       'For most adults with kidney disease, the kidney guideline <b>KDIGO</b> suggests a top number <b>below 120</b> if you tolerate it, measured the careful way shown in section 3 (KDIGO, 2021).',
                       'The general goal for adults is <b>below 130/80</b> (Jones et al., 2025).',
                       'Older or frail people, people on dialysis, and people who get dizzy may have a <b>different target</b>. Your doctor sets yours.'])),
                   box('amber', 'Two traps', ul([
                       '<b>White-coat high blood pressure</b>: high only at the clinic. Home readings show the truth.',
                       '<b>Hidden (masked) high blood pressure</b>: normal at the clinic, high at home. Only home or 24-hour readings find it.',
                       'This is why your doctor asks for <b>home readings</b>.'])))
             + '<div class="nh-lines">' + f.line('My blood pressure target (from my doctor)') + '</div>',
             'blue')
    s3 = sec(3, 'How to check <em>at home</em>',
             fig('measure', 'Six steps to check blood pressure at home: rest 5 minutes, back supported and feet flat, cuff on bare arm, arm at heart level, no talking, two readings one minute apart.',
                 '<b>The careful way.</b> A rushed reading can be 10 or more points too high.')
             + two(box('teal', 'Every time', ul([
                       'No coffee, cigarettes or exercise for <b>30 minutes</b> before. Empty your bladder.',
                       'Sit with your <b>back supported</b> and <b>feet flat</b>; do not cross your legs. Rest <b>5 minutes</b>.',
                       'Cuff on the <b>bare upper arm</b>, arm resting on a table at <b>heart level</b>.',
                       '<b>Do not talk</b> or use your phone. Take <b>2 readings, 1 minute apart</b>, and write both down.'])),
                   box('blue', 'Which monitor and when', ul([
                       'Use an <b>upper-arm automatic monitor</b>, not a wrist or finger one. Ask your clinic to check it against theirs once a year.',
                       'Use the right <b>cuff size</b>: a cuff too small for a big arm reads too high.',
                       'Measure <b>morning</b> (before medicines and breakfast) and <b>evening</b>, for the <b>7 days</b> before each visit.',
                       'On dialysis: your team may ask for readings on non-dialysis days; follow their plan.'])))
             + p('Validated monitor lists are online (STRIDE BP; American Medical Association validatebp.org). Bring your monitor to a visit so the nurse can compare.', 'nh-small'),
             'teal')
    s4 = sec(4, 'Salt: <em>where it hides</em>',
             fig('salt', 'Where the salt hides in a Filipino kitchen: patis and toyo, bagoong, instant noodles, seasoning cubes and mixes, tuyo and daing, processed meats, chips and crackers; flavor without salt from garlic, onion, ginger, calamansi and herbs.',
                 '<b>Most salt comes from the bottle, the pack and the can</b>, not the salt shaker.')
             + p('Salt pulls water into the blood and raises pressure. Kidney guidelines advise less than <b>2,000 mg of sodium a day</b>, a little <b>less than 1 level teaspoon of salt</b> in total from all foods (KDIGO, 2024).')
             + tbl(['Food', 'Sodium (approximate)'], [
                   ['1 tablespoon patis (fish sauce)', 'about 1,400 mg'],
                   ['1 tablespoon toyo (soy sauce)', 'about 880 mg'],
                   ['1 level teaspoon table salt', 'about 2,300 mg'],
               ], ['80mm', None])
             + p('Patis and toyo values from USDA FoodData Central; brands differ, so read the label (U.S. Department of Agriculture, 2019).', 'nh-small')
             + two(box('green', 'Easy changes', ul([
                       'Cook without patis, toyo or seasoning cubes; <b>season at the table</b> with a measured small amount, if at all.',
                       'Flavor with <b>garlic, onion, ginger, calamansi, pepper, tanglad</b> and herbs.',
                       'Choose fresh fish and meat over tuyo, daing, longganisa, hotdog, ham and canned meat.',
                       'Skip the sabaw of instant noodles and seasoned soups; ask for “walang patis” when eating out.'])),
                   box('blue', 'Other daily habits', ul([
                       'Move <b>30 minutes a day</b>, most days: brisk walking counts.',
                       'Lose a little weight if you are heavy; every kilo helps.',
                       '<b>Stop smoking</b> and keep alcohol low.',
                       'Sleep 7 to 8 hours; tell your doctor about loud snoring.']))),
             'green')
    s5 = sec(5, 'Your medicines <em>in plain words</em>',
             fig('medicines', 'How blood pressure medicines help: relax the blood vessels, protect the kidney filters, remove extra salt and water, slow the heart, take them every day.',
                 '<b>Most people with kidney disease need two or more medicines.</b> That is normal, not a failure.', w=118)
             + tbl(['Kind of medicine', 'Examples sold in the Philippines', 'What to know'], [
                   ['ACE inhibitor or ARB', 'enalapril, lisinopril; losartan, telmisartan, valsartan, irbesartan',
                    'Protect the kidney filters, especially with protein in the urine. Creatinine may rise a little at the start; potassium is checked in 2 to 4 weeks. Never take an ACE inhibitor and an ARB together.'],
                   ['Calcium channel blocker', 'amlodipine, felodipine, nifedipine (long-acting)', 'Relaxes vessels. Ankle swelling can happen; tell your doctor.'],
                   ['Diuretic (water pill)', 'hydrochlorothiazide, chlorthalidone, indapamide, furosemide', 'Removes salt and water. You may urinate more; take it in the morning.'],
                   ['Beta blocker', 'metoprolol, carvedilol, bisoprolol', 'Slows the heart. Do not stop suddenly.'],
                   ['SGLT2 inhibitor', 'dapagliflozin, empagliflozin', 'Mainly to protect the kidneys and heart; lowers pressure a little.'],
               ], ['34mm', '52mm', None])
             + two(box('amber', 'Rules that keep you safe', ul([
                       'Take them <b>every day</b>, even when you feel well. Use a pill box and a phone alarm.',
                       'Missed a dose? Take it when you remember the same day; <b>never double</b> the next dose.',
                       'Avoid <b>pain relievers like ibuprofen, mefenamic acid and naproxen</b>, and cold tablets with decongestants (for example phenylephrine): they raise pressure and harm the kidneys.',
                       'Bring <b>all</b> your medicines and herbal products to every visit.'])),
                   box('red', 'The sick-day pause', ul([
                       'If you are <b>vomiting, have diarrhea or cannot eat or drink</b>, some medicines (ACE inhibitor or ARB, water pill, SGLT2 inhibitor) may need a short pause.',
                       'Follow your <b>Sick-Day Medicine Card</b> and call your doctor the same day.',
                       'Restart only when you are eating and drinking again, or as your doctor says.']))),
             'amber')
    s6 = sec(6, 'When high blood pressure <em>is an emergency</em>',
             fig('warning', 'Emergency signs with high blood pressure: chest pain, severe headache, weakness or numbness on one side, trouble speaking or seeing, breathlessness; call your doctor today for repeated high readings, dizziness on standing or swollen feet.',
                 '<b>A number alone is not the emergency; the symptoms are.</b>')
             + two(box('red', 'Go to the emergency room now', ul([
                       'Reading <b>180/120 or higher</b> with chest pain, severe headache, weakness or numbness on one side, trouble speaking or seeing, confusion or breathlessness.',
                       'Any sudden weakness of one side or a drooping face, whatever the reading: <b>this is a stroke until proven otherwise</b>.'])),
                   box('amber', 'Call your doctor today', ul([
                       'Reading <b>180/120 or higher without symptoms</b>: rest 5 minutes and measure again; if still high, call. Do not take extra tablets on your own.',
                       'Readings <b>above your target most days</b> for a week.',
                       'Dizzy or faint when standing, or readings below 100 on top.',
                       'New swelling of the feet or face.']))),
             'red')
    s7 = sec(7, 'My 7-day <em>home log</em>',
             p('Write both readings each time, for the 7 days before your visit. Bring this page, or use the Home BP and Weight Log handout for longer records.')
             + bp_log(f)
             + '<div class="nh-lines">' + f.line('My monitor (upper-arm) checked at the clinic on') + f.line('My medicines and times') + '</div>',
             'teal')
    s8 = sec(8, 'My plan <em>in four languages</em>',
             lang4('High blood pressure hurts my kidneys. I check my blood pressure at home the careful way. I eat less salt, patis and toyo. I take my medicines every day. I go to the emergency room for chest pain, severe headache or weakness on one side.',
                   'Sinisira ng mataas na presyon ang aking kidney. Sinusukat ko ang presyon ko sa bahay nang tama. Kaunti lang ang asin, patis at toyo ko. Iniinom ko ang gamot ko araw-araw. Pumupunta ako sa emergency room kung masakit ang dibdib, matindi ang sakit ng ulo, o nanghihina ang isang bahagi ng katawan.',
                   'Ang taas nga presyon makadaot sa akong kidney. Sukdon nako ang akong presyon sa balay sa husto nga paagi. Gamay ra ang asin, patis ug toyo nako. Imnon nako ang akong tambal adlaw-adlaw. Moadto ko sa emergency room kung sakit ang dughan, grabe ang sakit sa ulo, o maluya ang usa ka bahin sa lawas.',
                   'Sisiran ning matas a presyon ing kidney ku. Susukatan ku ing presyon ku king bale king tamang paralan. Kakaunti mu ing asin, patis at toyo ku. Inumen ku ing gamut ku aldo-aldo. Munta ku king emergency room nung masakit ing salu, masakit ing buntuk ku, o malatang ing metung a pitak ning katawan ku.'),
             'teal')
    s9 = sec(9, 'Questions to ask <em>your doctor</em>',
             f.chklist(['What is my blood pressure target, and why?', 'Is my home monitor accurate? Is my cuff the right size?',
                        'Do I have protein in my urine? Should I be on an ACE inhibitor or ARB?',
                        'Which of my medicines should I pause on a sick day?', 'Could an SGLT2 inhibitor protect my kidneys?',
                        'How much salt am I really eating? Can I see a dietitian?']),
             'blue')
    page1 = fig('overview', 'A two-way street: high pressure damages the kidney filters, and sick kidneys hold salt and water, raising pressure further; checking at home breaks the cycle.',
                '<b>High blood pressure and kidney disease feed each other.</b>') + s1 + s2
    pages = [('A Two-Way Street; Your Numbers', page1), ('Checking at Home', s3), ('Salt', s4), ('Your Medicines', s5),
             ('Warning Signs and My Home Log', s6 + s7), ('My Plan and Questions', s8 + s9)]
    return m, pages, [refs_b.RB[k] for k in ('KDIGOBP', 'KDIGO24', 'AHA2025', 'MUNTNER', 'BP_SPRINT15', 'BP_USDA', 'STRIDEBP', 'VALIDATEBP')]


CT.C[SLUG] = dict(
    example=('A composite story: Mang Ronnie, 50',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Mang Ronnie drives a delivery van in Cavite. He felt well and had not checked his blood pressure in three years.</p>'
             '<ul><li>A company checkup found 168/102 and protein in his urine; his eGFR was 52 (CKD stage G3a).</li>'
             '<li>He bought an upper-arm monitor and kept a 7-day log: mornings averaged 158/96. He cooked with patis daily and had instant noodles three nights a week.</li>'
             '<li>His doctor started losartan, checked creatinine and potassium after 2 weeks, then added amlodipine. His wife switched to calamansi and garlic and measured salt at the table.</li>'
             '<li>Three months later his home average was 124/78, his urine protein had dropped by half, and he kept his log on the refrigerator.</li></ul>'),
    faq=[('I feel fine. Why take medicine?', 'High blood pressure damages the kidneys, heart and brain without pain. Medicines prevent damage you cannot feel yet.'),
         ('My creatinine went up after losartan. Is it harming me?', 'A small rise in the first weeks is expected and usually means the pressure inside the filters has eased. Your doctor checks how big the rise is; do not stop it on your own.'),
         ('Can I stop my medicines when my readings are normal?', 'Normal readings usually mean the medicines are working. Stopping often brings the pressure back. Ask your doctor before changing anything.'),
         ('Is rock salt or sea salt healthier?', 'No. All salts, including rock salt, sea salt and “lite” salts, contain sodium. Lite salts also contain potassium, which can be dangerous in kidney disease.'),
         ('Is a wrist monitor OK?', 'Upper-arm monitors are more accurate. If you can only use a wrist monitor, keep the wrist at heart level and check it against the clinic’s machine.')],
    clin=[('Evidence', [
            'KDIGO 2021 BP in CKD: target SBP < 120 mm Hg when tolerated, using standardized office BP measurement (2B); RAS blockade for CKD with severely increased albuminuria with or without diabetes (1B); avoid ACEi + ARB combination (1B).',
            'SPRINT (2015; RCT, n = 9,361 adults at high CV risk without diabetes, 28% with CKD): SBP target < 120 vs < 140 reduced the primary CV outcome (HR 0.75) and all-cause death (HR 0.73).',
            '2025 AHA/ACC guideline: categories as in section 2; treatment goal < 130/80 for most adults; standardized office and out-of-office BP to confirm diagnosis.',
            'AHA 2019 measurement statement (Muntner): validated upper-arm device, correct cuff, 2 readings 1 min apart, twice daily, about 7 days before visits.']),
          ('Practical points (Philippines)', [
            'Ask about patis, toyo, bagoong, seasoning cubes and instant noodles; they dominate sodium intake.',
            'Check over-the-counter cold medicines (decongestants) and NSAIDs such as mefenamic acid.',
            'Recheck creatinine and potassium 2 to 4 weeks after starting or increasing an ACEi or ARB; an eGFR fall up to about 30% is generally accepted.'])],
    links=[('guides/managing-hypertension', 'Managing high blood pressure'), ('guides/hypertensive-kidney-disease', 'Hypertensive kidney disease'),
           ('downloads/rcm-home-bp-weight-log', 'Home BP and weight log')],
    qr=('guides/managing-hypertension', 'Read the High Blood Pressure guide'),
    refs=[])
