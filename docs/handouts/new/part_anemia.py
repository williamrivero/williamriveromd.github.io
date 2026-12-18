"""Anemia and Kidney Disease: Why Am I Always Tired? (December 16, 2026; sixth of Dr. Rivero's seven new handouts).

One builder for build_anemia_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: tiredness in CKD for patients and families: why kidneys cause anemia, the blood tests and how often, iron by
mouth and by vein, EPO and the hemoglobin ceiling, the other causes of tiredness, energy tips, a 4-week tiredness
tracker, warning signs and questions. The four-language KDIGO 2026 card (ckd-anemia-kdigo-2026-handout), the EPO home
injection handout and the anemia/iron guides are linked instead of repeated. Numbers match the site's existing KDIGO
2026 summaries (clinical_b content for ckd-anemia-kdigo-2026-handout).

Facts and where they were checked (December 16, 2026):
- KDIGO 2026 anemia in CKD guideline (Kidney Int 109(1S) S1-S99), as summarized on the site: test Hb at least yearly in
  G3, twice a year in G4, every 3 months in G5/dialysis; HD iron when ferritin <= 500 and TSAT <= 30% (IV preferred);
  withhold routine iron at ferritin > 700 or TSAT >= 40%; ESA Hb goal individualized and below 11.5 g/dL; transfuse for
  symptoms, avoid in transplant candidates.
- TREAT (Pfeffer et al., NEJM 2009;361:2019-32; PubMed): darbepoetin to Hb ~13 in diabetic CKD: no fewer deaths, heart
  or kidney events; stroke 101 vs 53 (HR 1.92); only modest fatigue benefit.
- von Siebenthal et al., Am J Hematol 2023;98:1356-63 (PubMed): oral iron absorbed best in the morning on an empty
  stomach with vitamin C; coffee cut absorption by 54%, coffee with breakfast by 66%; afternoon about 37% lower.
Dec 18 2026 expansion (thin-handout audit, set 3): how red cells are made (kidney oxygen sensing, EPO, marrow,
~120-day red cell life, iron recycling; inflammation locks iron in storage), iron timing figure, food and iron on a
kidney diet (heme vs plant iron; malunggay/kangkong/monggo can be high in potassium or phosphorus; liver high in
phosphorus and purines; star fruit not mentioned here), transfusions (KDIGO 2026: avoid when possible in transplant
candidates, as on the site card), costs (several epoetin brands registered with FDA Philippines; no prices).
4 new figure slots.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-anemia-why-am-i-tired'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'AN_TREAT09': 'Pfeffer, M. A., Burdmann, E. A., Chen, C. Y., Cooper, M. E., de Zeeuw, D., Eckardt, K. U., Feyzi, J. M., Ivanovich, P., Kewalramani, R., Levey, A. S., Lewis, E. F., McGill, J. B., McMurray, J. J., Parfrey, P., Parving, H. H., Remuzzi, G., Singh, A. K., Solomon, S. D., Toto, R., &amp; TREAT Investigators. (2009). A trial of darbepoetin alfa in type 2 diabetes and chronic kidney disease. <em>The New England Journal of Medicine</em>, <em>361</em>(21), 2019–2032. ' + doi('10.1056/NEJMoa0907845'),
 'AN_SIEBENTHAL23': 'von Siebenthal, H. K., Moretti, D., Zimmermann, M. B., &amp; Stoffel, N. U. (2023). Effect of dietary factors and time of day on iron absorption from oral iron supplements in iron deficient women. <em>American Journal of Hematology</em>, <em>98</em>(9), 1356–1363. ' + doi('10.1002/ajh.26987'),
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



def fatigue_log(f):
    cols = ['Week', 'Tiredness 0–10', 'Could I do my usual work?', 'Breathless on stairs?', 'Iron / EPO taken as told?', 'Hb result']
    th = ''.join('<th>%s</th>' % c for c in cols)
    rows = ''.join('<tr%s><td class="lbl">%d</td>%s</tr>' % (' class="alt"' if d % 2 == 0 else '', d,
                   ''.join('<td>%s</td>' % f.i('w%d%d' % (d, j), '100%') for j in range(5))) for d in range(1, 5))
    return '<table class="nh-tbl" style="font-size:8.5pt">%s%s</table>' % ('<tr>%s</tr>' % th, rows)


def builder():
    f = Form('an')
    m = dict(slug=SLUG,
             title='Anemia and Kidney Disease: Why Am I Always Tired?',
             doc_title='Anemia and Kidney Disease',
             subject='A plain-language guide for Filipino patients and families on tiredness in chronic kidney disease: why the kidneys cause anemia, which blood tests to expect and how often, iron tablets and iron by vein, EPO injections and why hemoglobin is not pushed to normal, other causes of tiredness, energy tips, a tiredness tracker, warning signs and questions to ask.',
             keywords='anemia, chronic kidney disease, tired, fatigue, hemoglobin, ferritin, TSAT, iron tablets, ferrous sulfate, IV iron, EPO, erythropoietin, epoetin, ESA, KDIGO 2026, dialysis, Philippines',
             guide='guides/anemia-management',
             more_guides=[('guides/understanding-iron', 'Iron: fueling every red cell'),
                          ('downloads/ckd-anemia-kdigo-2026-handout', 'CKD anemia card, four languages (handout)'),
                          ('downloads/rcm-epo-home-injection', 'EPO injections at home (handout)'),
                          ('guides/post-dialysis-fatigue', 'Tired after dialysis'),
                          ('guides/ckd-mental-health-sleep', 'Mental health and sleep in kidney disease'),
                          ('downloads/rcm-my-kidney-care-plan', 'My Kidney Care Plan (handout)')],
             tools=[('guides/calc-iron-status-tsat', 'Iron status (TSAT) calculator'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter')],
             reviewed='December 18, 2026', reviewed_iso='2026-12-18',
             tag='Patient guide · Anemia', tag_color='teal', emoji='🩸',
             hero_title='Anemia and Kidney Disease:<br><em>Why Am I Always Tired?</em>',
             hero_sub='Tired kidneys make tired blood. Here is how your team finds the cause and what helps.<br><em>Bring your latest blood results when you read this with your doctor.</em>',
             stats=[('2 things', 'red blood cells need from you: a kidney hormone (EPO) and iron'),
                    ('Below 11.5', 'g/dL: the hemoglobin goal while on EPO, never “normal” (KDIGO 2026)'),
                    ('54% less', 'iron absorbed when the tablet is taken with coffee (von Siebenthal et al., 2023)')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'Why kidney disease <em>makes you tired</em>',
             p('Red blood cells carry oxygen to every muscle and to the brain. When there are too few, or they carry too little <b>hemoglobin</b>, you feel '
               '<b>tired, weak, cold, short of breath</b> on stairs, and you may look pale or find it hard to concentrate. This is <b>anemia</b>.')
             + two(box('teal', 'Why the kidneys matter', ul([
                       'Healthy kidneys make a hormone, <b>erythropoietin (EPO)</b>, that tells the bone marrow to make red cells.',
                       'As kidney function falls, <b>less EPO</b> is made, so fewer red cells are made.',
                       'Kidney disease also makes it harder to <b>use iron</b>, the building block of hemoglobin, and dialysis loses a little blood each session.'])),
                   box('green', 'The good news', ul([
                       'Anemia in kidney disease is <b>common and treatable</b>.',
                       'Your team first looks for causes that are easy to fix, such as <b>low iron</b> or bleeding.',
                       'Treatment aims to make you <b>feel and function better</b> and to avoid blood transfusions, not to reach a perfect number.']))),
             divider=False)
    s1b = sec(2, 'How your body <em>makes red blood cells</em>',
             steps(['Your <b>kidneys sense</b> how much oxygen your blood is carrying.',
                    'When oxygen runs low, they release the hormone <b>EPO</b> into the blood.',
                    'EPO travels to the <b>bone marrow</b>, the soft inside of your bones, where red cells are made.',
                    'The marrow needs <b>iron</b>, vitamin B12 and folate as building materials.',
                    'Each red cell lives about <b>120 days</b>. The body then breaks it down and <b>recycles its iron</b> for new cells.'], 'teal')
             + p('In kidney disease, step 2 weakens: the kidneys make too little EPO for how low the oxygen is. Inflammation also <b>locks iron away in storage</b>, '
                 'so the marrow cannot reach it even when the ferritin number looks high. That is why treatment often needs both iron and EPO, and why it takes '
                 'weeks, not days, to feel the difference.')
             + fig('red-cell-cycle', 'The red cell cycle: the kidney senses low oxygen and sends EPO to the bone marrow, which uses iron to make red cells that live about 120 days before their iron is recycled.',
                   '<b>Kidney signal, marrow factory, iron supply.</b> Anemia in kidney disease weakens the signal and blocks the supply.', w=120),
             'teal')
    s2 = sec(3, 'The blood tests <em>and how often</em>',
             tbl(['Test', 'What it tells your team'], [
                 ['Hemoglobin (Hb)', 'How much oxygen-carrying protein is in your blood: the main anemia number'],
                 ['Ferritin', 'How much iron is stored in your body. It also rises with infection and inflammation, so it is read together with TSAT'],
                 ['Transferrin saturation (TSAT)', 'How much iron is available right now to make red cells'],
                 ['Reticulocytes', 'How many new red cells your marrow is making'],
                 ['Vitamin B12 and folate', 'Other building blocks; low levels also cause anemia'],
             ], ['44mm', None])
             + tbl(['Your kidney stage', 'Hemoglobin checked at least (KDIGO 2026)'], [
                 ['CKD stage G3', 'Once a year'], ['CKD stage G4', 'Twice a year'], ['CKD stage G5 or on dialysis', 'Every 3 months'],
             ], ['60mm', None])
             + p('If you are on EPO or iron, checks are more frequent. Write your results in the tracker in section 10.', 'nh-small'),
             'blue')
    s3 = sec(4, 'Iron: <em>tablets or by vein</em>',
             two(box('teal', 'Iron tablets: how to get the most from them', ul([
                     'Take them in the <b>morning on an empty stomach</b>, with water or a drink with vitamin C that your diet allows.',
                     '<b>Not with coffee or tea</b>: coffee cut iron absorption by 54%, and coffee with breakfast by 66% (von Siebenthal et al., 2023).',
                     'Keep them <b>2 hours apart</b> from phosphate binders, calcium and antacids, unless your team says otherwise.',
                     'Dark or black stools are expected. Constipation or an upset stomach: tell your team; another form or schedule may help.',
                     'Keep iron away from children: an overdose is dangerous.'])),
                 box('blue', 'Iron by vein (IV iron)', ul([
                     'On <b>hemodialysis</b>, IV iron is usually preferred: it is given through the dialysis machine (KDIGO 2026).',
                     'In kidney disease not on dialysis or on peritoneal dialysis, tablets or IV iron may be chosen.',
                     'Tell the nurse at once if you feel <b>itchy, flushed, short of breath or dizzy</b> during an infusion.',
                     'Iron is paused when ferritin or TSAT is high, or during a serious infection. That is planned, not a mistake.']))
             + fig('iron-morning', 'A morning routine: the iron tablet on waking with water, breakfast later, coffee two hours after the tablet, and the phosphate binder with lunch.',
                   '<b>Iron first, coffee later.</b> Timing alone can change how much iron you absorb.', w=120)),
             'teal')
    s3b = sec(5, 'Food <em>and iron</em> on a kidney diet',
             two(box('green', 'Getting iron from food', ul([
                     'Iron from <b>fish, chicken, lean meat and egg</b> is absorbed better than iron from plants.',
                     'A food with <b>vitamin C</b> in the same meal, such as calamansi on fish, helps plant iron get in.',
                     '<b>Coffee and tea</b> with meals lower absorption; have them between meals.',
                     'Cook in a cast-iron pan if you have one; a little iron passes into the food.'])),
                 box('amber', 'Watch your kidney limits', ul([
                     'Many iron-rich plant foods, such as <b>malunggay, kangkong, monggo and dried beans</b>, can be high in potassium or phosphorus.',
                     '<b>Liver and other organ meats</b> are rich in iron but also high in phosphorus and can trigger gout.',
                     'Your dietitian can fit portions to your <b>potassium, phosphorus and protein</b> plan.',
                     'Food alone <b>rarely corrects</b> anemia in kidney disease; tablets or IV iron are usually still needed.'])))
             + fig('iron-foods', 'A Filipino plate built for iron on a kidney diet: grilled fish with calamansi, rice, a small portion of vegetables, with coffee set aside for later.',
                   '<b>Build the plate with your dietitian.</b> Iron, yes; potassium and phosphorus, within your limits.', w=120),
             'green')
    s4 = sec(6, 'EPO injections <em>and the hemoglobin goal</em>',
             p('If hemoglobin stays low after iron and other causes are treated, your team may start an <b>EPO injection</b> '
               '(an erythropoiesis-stimulating agent, ESA), usually under the skin once a week or more often, or through the dialysis machine.')
             + two(box('amber', 'Why not aim for normal hemoglobin?', ul([
                       'In the <b>TREAT</b> trial, 4,038 people with diabetes and kidney disease were given EPO to reach a hemoglobin of about 13 g/dL, or placebo.',
                       'Pushing hemoglobin higher did <b>not</b> lower deaths, heart attacks or kidney failure, and <b>strokes nearly doubled</b> (101 vs 53 people) (Pfeffer et al., 2009).',
                       'So KDIGO 2026 keeps the goal on EPO <b>individualized and below 11.5 g/dL</b>.'])),
                   box('teal', 'If you are on EPO', ul([
                       'Keep it in the refrigerator, never the freezer; carry it in a cooler with ice packs.',
                       '<b>Never change the dose yourself</b>. Your team adjusts it, no more often than about every 4 weeks.',
                       'Check your <b>blood pressure</b>; EPO can raise it.',
                       'Our handout <b>EPO Injections at Home</b> shows step by step how to inject.']))
             + fig('epo-home', 'EPO at home: the pen or syringe kept in the refrigerator door, a cooler with ice packs for travel, a dose calendar and a blood pressure cuff.',
                   '<b>Cold chain, fixed day, blood pressure check.</b>', w=120)),
             'amber')
    s4b = sec(7, 'Transfusions, <em>costs and help</em>',
             two(box('blue', 'When a blood transfusion is needed', ul([
                     'For anemia with <b>severe symptoms</b>, heavy bleeding, or before some operations.',
                     'It works fast, but the effect <b>fades over weeks</b> as the donated cells age.',
                     'Each transfusion can make your body form <b>antibodies</b>, which can make it harder to find a matching kidney. '
                     'KDIGO 2026 advises avoiding transfusions when possible in people hoping for a transplant.',
                     'Donated blood is screened; ask your team why it is needed and what the risks are.'])),
                 box('teal', 'Paying for treatment', ul([
                     'Ask your unit whether <b>EPO and IV iron</b> are included in your dialysis package or PhilHealth benefit.',
                     'Several brands of <b>epoetin</b> are registered with the FDA Philippines; ask your doctor which one fits you, and keep the same storage rules.',
                     'Senior citizen and PWD IDs give <b>20% off and no VAT</b> on prescribed medicines.',
                     '<b>Malasakit Center</b>, PCSO and DSWD assistance can help with costs. Never stretch doses to save money.'])),),
             'blue')
    s5 = sec(8, 'Other reasons <em>you may be tired</em>',
             p('Anemia is only one cause of tiredness in kidney disease. Before giving more EPO, your team looks for others:')
             + ul(['Low <b>iron</b>, vitamin B12 or folate', 'Hidden <b>bleeding</b>, for example from the stomach, bowel or heavy periods',
                   '<b>Infection</b> or inflammation, including an infected access or catheter', '<b>Not enough dialysis</b>, or too much fluid between sessions',
                   'An overactive parathyroid gland', 'Poor sleep, sleep apnea, low mood or depression',
                   'Low thyroid, or medicines that cause drowsiness', 'Not enough protein and calories'], cols2=True)
             + box('green', 'What you can do for your energy', ul([
                   'Take iron and EPO <b>exactly as planned</b> and keep every blood test.',
                   'Eat the <b>protein</b> your diet plan allows (fish, chicken, egg whites); ask your dietitian which iron-rich foods fit your potassium and phosphorus limits.',
                   'Walk a little <b>every day</b>; gentle activity improves energy more than rest alone.',
                   'Keep a regular sleep time and tell your team about snoring, low mood or worry.'])),
             'green')
    s6 = sec(9, 'Warning signs',
             two(box('red', 'Go to the emergency room now', ul([
                     '<b>Chest pain</b>, severe breathlessness, or fainting',
                     'Vomiting blood, or <b>black, tarry</b> stools you did not have before',
                     'Sudden weakness of one side, trouble speaking, or a drooping face',
                     'Heavy bleeding that does not stop'])),
                 box('amber', 'Call your team this week', ul([
                     'Tiredness that is <b>getting worse</b> despite treatment',
                     'Breathless on one flight of stairs, or a racing heartbeat at rest',
                     'Headaches with high blood pressure after starting EPO',
                     'Heavy menstrual periods, or blood in the urine']))),
             'red')
    s7 = sec(10, 'My 4-week <em>tiredness tracker</em>',
             p('Once a week, score how tired you felt (0 = full of energy, 10 = could not get out of bed). Bring this to your next visit.')
             + fatigue_log(f)
             + '<div class="nh-lines">' + f.line('My last hemoglobin and date') + f.line('My ferritin and TSAT') + f.line('My iron: name, dose and time')
             + f.line('My EPO: name, dose and day') + f.line('My hemoglobin goal (from my team)') + '</div>',
             'teal')
    s8 = sec(11, 'My plan <em>in four languages</em>',
             lang4('My kidneys make less EPO, so my blood is tired. I take iron in the morning, not with coffee. I never change my EPO dose myself. I go to the emergency room for chest pain, fainting or black stools.',
                   'Kumokonti ang EPO na gawa ng aking kidney kaya pagod ang aking dugo. Umiinom ako ng iron sa umaga, hindi kasabay ng kape. Hindi ko binabago ang dosis ng EPO nang mag-isa. Pumupunta ako sa emergency room kung may pananakit ng dibdib, nahimatay, o itim ang dumi.',
                   'Mikunhod ang EPO nga himo sa akong kidney mao nga kapoy ang akong dugo. Moinom ko og iron sa buntag, dili uban sa kape. Dili nako usbon ang dosis sa EPO sa akong kaugalingon. Moadto ko sa emergency room kung sakit sa dughan, nakuyapan, o itom ang tae.',
                   'Kakaunti ing EPO a gagawan ning kidney ku, anya mapagal ing daya ku. Inumen ku ing iron king abak, e kayabe ning kape. E ku babaguan ing dosis ning EPO ku nung ku mu. Munta ku king emergency room nung masakit ing salu, menimatay ku, o maitim ing tai ku.'),
             'teal')
    s9 = sec(12, 'Questions to ask <em>your team</em>',
             f.chklist(['Is my tiredness from anemia, or from something else?', 'Are my iron stores (ferritin and TSAT) enough?',
                        'Should my iron be tablets or by vein?', 'What is my hemoglobin goal, and when is my next test?',
                        'Do I need EPO, and what does it cost? Does PhilHealth or my dialysis package cover it?', 'Should I be checked for bleeding from the stomach or bowel?']),
             'blue')
    page1 = fig('overview', 'Why kidney disease makes you tired: the kidney makes less EPO, the marrow makes fewer red cells, and iron is the building block.',
                '<b>Tired kidneys, tired blood.</b>') + s1 + s1b
    page1b = s2 + s3
    page2 = s3b + s4
    page2b = s4b
    page3 = s5 + s6
    page4 = s7 + s8 + s9
    pages = [('Why Am I Tired? How Red Cells Are Made', page1), ('The Tests; Iron', page1b), ('Food and Iron; EPO', page2), ('Transfusions and Costs', page2b), ('Other Causes and Warning Signs', page3),
             ('My Tracker, Plan and Questions', page4)]
    return m, pages, [refs_b.RB[k] for k in ('KDIGO_ANEMIA26', 'AN_TREAT09', 'AN_SIEBENTHAL23')]


CT.C[SLUG] = dict(
    example=('A composite story: Aling Liza, 48',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Aling Liza runs a sari-sari store in Iloilo and has CKD stage G4 from high blood pressure.</p>'
             '<ul><li>She felt too tired to tend the store and was breathless carrying soft-drink cases. Her hemoglobin was 8.6 g/dL.</li>'
             '<li>Her ferritin was 28 ng/mL and TSAT 9%: very low iron. Her team asked about bleeding; she had heavy periods for a year.</li>'
             '<li>She had been taking her iron tablet with her morning coffee. She moved it to an empty stomach on waking, and coffee to two hours later. '
             'Her gynecologist treated the heavy periods.</li>'
             '<li>Three months later her hemoglobin was 10.9 g/dL without EPO, and she was back at the store all day.</li></ul>'),
    faq=[('Can I just eat more iron-rich food?', 'Food helps, but in kidney disease it is rarely enough on its own, and many iron-rich foods are also high in potassium or phosphorus. Ask your dietitian which ones fit your plan.'),
         ('Will a blood transfusion fix it?', 'A transfusion helps quickly in an emergency, but the effect fades, and it can make a future kidney transplant harder to match. Your team uses it only when needed.'),
         ('Is EPO safe?', 'Yes, at the right dose. Problems come from pushing hemoglobin too high, which is why your team keeps it below 11.5 g/dL and adjusts slowly.'),
         ('Why did my iron get stopped?', 'When ferritin or TSAT are high, or during a serious infection, more iron does not help and may harm. It is restarted when the numbers allow.'),
         ('I am still tired with a good hemoglobin. Why?', 'Other causes, such as poor sleep, low mood, not enough dialysis or low protein, can be at work. Bring your tiredness tracker so your team can look.')],
    clin=[('Evidence', [
            'KDIGO 2026 (site summary): Hb at least yearly in G3, twice yearly in G4, 3-monthly in G5/dialysis; HD iron at ferritin ≤ 500 ng/mL and TSAT ≤ 30% (IV suggested); non-dialysis/PD: ferritin < 100 with TSAT < 40%, or 100 to < 300 with TSAT < 25%; withhold routine iron at ferritin > 700 or TSAT ≥ 40%; ESA Hb goal individualized and below 11.5 g/dL; transfuse for symptoms.',
            'TREAT (Pfeffer et al., 2009; RCT, n = 4,038, type 2 diabetes with CKD not on dialysis): darbepoetin to Hb ~13 g/dL vs placebo: no reduction in death/CV or death/ESKD composites; stroke HR 1.92 (95% CI 1.38–2.68); modest fatigue benefit.',
            'Oral iron absorption (von Siebenthal et al., 2023; stable-isotope study, iron-depleted women): coffee −54%, coffee with breakfast −66%, afternoon dosing −37%; 80 mg ascorbic acid +30%.']),
          ('Practical points (Philippines)', [
            'Ask about coffee timing and binder timing before calling oral iron a failure.',
            'Ferritin below the iron-start thresholds warrants a look for blood loss (menstrual, gastrointestinal).',
            'Record the Hb goal, iron and ESA plan in section 7 so the patient can track them.'])],
    links=[('guides/anemia-management', 'Anemia guide'), ('guides/understanding-iron', 'Understanding iron'),
           ('downloads/ckd-anemia-kdigo-2026-handout', 'CKD anemia card (four languages)')],
    qr=('guides/anemia-management', 'Read the Anemia guide'),
    refs=[])
