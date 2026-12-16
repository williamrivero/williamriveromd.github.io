"""How Much Can I Drink? Understanding Fluid Allowance (December 16, 2026; third of Dr. Rivero's seven new handouts).

One builder for build_fluid_handout.py, plus content.C and refs_b.RB. Unpublished until Dr. Rivero signs off.

Scope: who needs a fluid limit and who does not (CKD not on dialysis, hemodialysis, PD, transplant), what counts as
fluid in a Filipino day, salt and thirst, weight gain between hemodialysis sessions and why fast fluid removal is
hard on the heart, a fill-in allowance and cup planner, a 7-day log, warning signs, hot weather and fiestas.
Overlap: guides/fluid-management-dialysis (clinician depth), dry-weight-determination, sodium-salt-reduction-ckd and
the handout rcm-fluid-weight-log-dialysis (a log only) are linked, not repeated.

Facts and where they were checked (PubMed, December 16, 2026):
- Kalantar-Zadeh et al., Circulation 2009;119:671-679: 34,107 US hemodialysis patients; after adjustment, weight gain
  >= 4.0 kg vs 1.5-2.0 kg between sessions was associated with cardiovascular death HR 1.25 (1.12-1.39) (observational).
- Pirkle et al., Hemodial Int 2018;22:270-278: a 13 mL/kg/h maximum ultrafiltration rate was associated with fewer
  intradialytic hypotension events (single-center cohort). The worked example (60 kg x 13 mL/kg/h x 4 h = about 3.1 L)
  is arithmetic, labeled as one safety reference many units use; the unit sets the patient's own limit.
- KDOQI 2015 HD adequacy update (AJKD 66:884-930): more emphasis on volume and blood pressure control and on
  ultrafiltration rate; longer or extra sessions for large weight gains (stated generally).
- CKD WIT (Clark et al., JAMA 2018;319:1870-1879): coaching adults with stage 3 CKD to drink more water did not slow eGFR
  decline at 1 year (possibly underpowered). Basis for "drinking extra water does not protect the kidneys".
- KDIGO 2024 CKD guideline: sodium < 2 g a day.
- "Urine output plus about 500 mL" is common practice for hemodialysis, worded as such, not as a guideline.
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

SLUG = 'rcm-how-much-can-i-drink'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'FL_KZ09': 'Kalantar-Zadeh, K., Regidor, D. L., Kovesdy, C. P., Van Wyck, D., Bunnapradist, S., Horwich, T. B., &amp; Fonarow, G. C. (2009). Fluid retention is associated with cardiovascular mortality in patients undergoing long-term hemodialysis. <em>Circulation</em>, <em>119</em>(5), 671–679. ' + doi('10.1161/CIRCULATIONAHA.108.807362'),
 'FL_PIRKLE18': 'Pirkle, J. L., Comeau, M. E., Langefeld, C. D., Russell, G. B., Balderston, S. S., Freedman, B. I., &amp; Burkart, J. M. (2018). Effects of weight-based ultrafiltration rate limits on intradialytic hypotension in hemodialysis. <em>Hemodialysis International</em>, <em>22</em>(2), 270–278. ' + doi('10.1111/hdi.12578'),
 'FL_KDOQI15': 'National Kidney Foundation. (2015). KDOQI clinical practice guideline for hemodialysis adequacy: 2015 update. <em>American Journal of Kidney Diseases</em>, <em>66</em>(5), 884–930. ' + doi('10.1053/j.ajkd.2015.07.015'),
 'FL_CKDWIT18': 'Clark, W. F., Sontrop, J. M., Huang, S.-H., Gallo, K., Moist, L., House, A. A., Cuerden, M. S., Weir, M. A., Bagga, A., Brimble, S., Burke, A., Muirhead, N., Pandeya, S., &amp; Garg, A. X. (2018). Effect of coaching to increase water intake on kidney function decline in adults with chronic kidney disease: The CKD WIT randomized clinical trial. <em>JAMA</em>, <em>319</em>(18), 1870–1879. ' + doi('10.1001/jama.2018.4930'),
}
refs_b.RB.update(R)


def fig(name, alt, cap):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def tbl(head, rows, widths=None):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    return '<table class="nh-tbl">%s%s</table>' % ('<tr>%s</tr>' % th, body)


def builder():
    f = Form('fl')
    m = dict(slug=SLUG,
             title='How Much Can I Drink? Understanding Fluid Allowance',
             doc_title='How Much Can I Drink?',
             subject='A plain-language guide for Filipino patients with kidney disease and their families about fluid allowance: who needs a fluid limit and who does not (CKD not on dialysis, hemodialysis, peritoneal dialysis, kidney transplant), what counts as fluid, how salt drives thirst, weight gain between hemodialysis sessions and why fast fluid removal strains the heart, tricks for thirst, a fill-in allowance and cup planner, a 7-day log, warning signs, hot weather and fiestas.',
             keywords='fluid allowance, fluid restriction, how much water, interdialytic weight gain, dry weight, hemodialysis, peritoneal dialysis, CKD, thirst, salt, sodium, ultrafiltration, swelling, edema, Philippines',
             guide='guides/fluid-management-dialysis',
             more_guides=[('guides/dry-weight-determination', 'Finding your dry weight'),
                          ('guides/sodium-salt-reduction-ckd', 'Sodium and salt reduction'),
                          ('guides/intradialytic-hypotension', 'Low blood pressure during dialysis'),
                          ('guides/heart-failure-ckd', 'Heart failure and CKD'),
                          ('guides/el-nino-heat-dialysis', 'Extreme heat and dialysis'),
                          ('downloads/rcm-fluid-weight-log-dialysis', 'Fluid and weight log (handout)'),
                          ('downloads/rcm-sodium-food-guide', 'Sodium food guide (handout)'),
                          ('downloads/rcm-my-kidney-care-plan', 'My Kidney Care Plan (handout)')],
             tools=[('guides/calc-idwg-fluid', 'Weight gain and fluid calculator'),
                    ('guides/calc-sodium-intake', 'Sodium intake calculator'),
                    ('guides/calc-dry-weight-estimator', 'Dry weight estimator')],
             reviewed='December 16, 2026', reviewed_iso='2026-12-16',
             tag='Patient guide · Fluids', tag_color='teal', emoji='💧',
             hero_title='How Much<br><em>Can I Drink?</em>',
             hero_sub='Who needs a fluid limit, what counts as fluid, and how to stay comfortable on your allowance.<br><em>Write your own numbers in the boxes inside.</em>',
             stats=[('&lt; 2 g', 'sodium a day: less salt means less thirst (KDIGO 2024)'),
                    ('1 baso', 'about 250 mL; a soup bowl holds about the same'),
                    ('≥ 4 kg', 'weight gain between sessions linked with more heart deaths')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'Do I need <em>a fluid limit?</em>',
             p('Healthy kidneys remove whatever extra water you drink. As kidney function falls, especially once you are on dialysis, '
               'water stays in the body. It goes to the <b>legs, the lungs and the heart</b>, and pushes up <b>blood pressure</b>. '
               'Whether you need a limit depends on <b>where you are</b> in kidney disease, so ask your team which row is yours.')
             + tbl(['My situation', 'Usual advice', 'Notes'], [
                 ['CKD, not on dialysis', 'Usually <b>no fixed limit</b>. Drink to thirst.', 'Drinking <b>extra</b> water does not slow kidney disease (CKD WIT trial, 2018). A limit is set only for swelling, heart failure or low blood sodium.'],
                 ['Hemodialysis', '<b>Yes, a daily allowance.</b> Many units start from your daily urine plus about 500 mL, then adjust.', 'The less urine you make, the tighter the limit. Your weight before each session shows how you did.'],
                 ['Peritoneal dialysis', 'Often a <b>looser</b> limit, set by how much fluid your bags remove and how much urine you make', 'Weigh daily; swelling or a rising weight means calling your PD nurse.'],
                 ['Kidney transplant', 'Usually <b>plenty of fluid</b>, as your transplant team tells you', 'Do not carry over your old dialysis limit; ask for your new target.'],
                 ['Heart failure or swelling', 'A limit set by your heart or kidney doctor', 'Weigh daily; follow the number they give you.'],
             ], ['34mm', '52mm', None]),
             'blue', divider=False)
    s2 = sec(2, 'What <em>counts as fluid</em>',
             p('Anything that is <b>liquid at room temperature</b> counts, not only water.')
             + two(box('teal', 'Count these', ul([
                     'Water, coffee, tea, milk, softdrinks, juice, <b>buko juice</b>',
                     '<b>Sabaw</b>: sinigang, tinola, nilaga and bulalo broth, mami and lugaw liquid',
                     'Ice and ice candy, <b>halo-halo</b>, ice cream, gulaman and sago drinks, jelly',
                     'Water for swallowing medicines; oral rehydration drinks',
                     'Very watery fruits (watermelon, melon) count partly'])),
                   box('blue', 'Know your cups', tbl(['Container', 'About'], [
                         ['Regular baso', '250 mL'], ['Small coffee cup or tasa', '150 mL'], ['Styro cup', '240 mL'],
                         ['Soup bowl of sabaw', '250 mL'], ['Small bottle of water', '330–350 mL'], ['Softdrink can', '330 mL'],
                         ['1 ice cube', 'about 30 mL']]))),
             'teal')
    s3 = sec(3, 'Salt makes you <em>thirsty</em>',
             p('Salt (sodium) pulls water into the body and switches on thirst. Cutting fluid without cutting salt is a fight you will lose. '
               'Aim for <b>less than 2 g of sodium a day</b> (KDIGO 2024), about one level teaspoon of salt in all, including what is already in food.')
             + two(box('amber', 'Hidden salt in a Filipino day', ul([
                     '<b>Patis, toyo, bagoong, alamang</b>, seasoning cubes and powders',
                     'Instant noodles, canned meats, <b>tuyo, daing</b>, longganisa, tocino, hotdogs',
                     'Chichirya and salted nuts; fast food', 'Sawsawan refilled again and again'])),
                   box('green', 'Tricks that help with thirst', ul([
                     'Use a <b>small cup</b> and sip; measure your day’s fluid into one pitcher each morning.',
                     'Suck on <b>ice</b> (count it) or a frozen grape; rinse your mouth and spit.',
                     'Sour candy or calamansi slice; sugar-free gum. If you have diabetes, choose sugar-free.',
                     'Keep <b>blood sugar</b> controlled: high sugar makes you thirsty.',
                     'Take medicines with meals or with your counted drinks.']))),
             'amber')
    s4 = sec(4, 'On hemodialysis: <em>the weight between sessions</em>',
             p('Every kilo gained between sessions is about <b>one liter of water</b> the machine must take out. Taking out a lot in 4 hours '
               'is hard on the heart: blood pressure can drop, and you may get <b>cramps, dizziness or vomiting</b>. In a study of 34,107 people on '
               'hemodialysis, a gain of <b>4 kg or more</b> between sessions was linked with a <b>25% higher risk</b> of death from heart disease than a '
               'gain of 1.5 to 2 kg (Kalantar-Zadeh et al., 2009). That study shows a link, not proof of cause, but it matches what nurses see every day.')
             + p('Many units use a safety limit for how fast water may be removed, about <b>13 mL per kg of body weight per hour</b>; '
                 'one clinic that started using it saw fewer drops in blood pressure (Pirkle et al., 2018). Here is what that means in a 4-hour session:')
             + tbl(['Dry weight', 'Most that can be removed safely in 4 hours at that limit', 'So aim to gain no more than about'], [
                 ['50 kg', '2.6 L', '2 to 2.5 kg'], ['60 kg', '3.1 L', '2.5 to 3 kg'], ['70 kg', '3.6 L', '3 to 3.5 kg'],
             ], ['30mm', None, '50mm'])
             + p('Gains after the <b>long weekend gap</b> are larger. If you often gain more, ask about a longer or extra session (KDOQI 2015); '
                 'your unit sets your own limit.', 'nh-small'),
             'red')
    s5 = sec(5, 'My <em>fluid allowance</em>',
             '<div class="nh-lines">' + f.line('My allowance per day (mL)') + f.line('My dry weight (kg)') + f.line('Most I should gain between sessions (kg)')
             + f.line('My urine per day (mL), measured on') + f.line('My sodium limit per day') + '</div>'
             + p('Split your allowance across the day. Example for 1,000 mL: breakfast 200, merienda 100, lunch 200, merienda 100, dinner 200, '
                 'medicines and ice 200.', 'nh-small')
             + tbl(['', 'Breakfast', 'Merienda', 'Lunch', 'Merienda', 'Dinner', 'Medicines and ice', 'Total'],
                   [['Planned (mL)'] + [f.i('v') for _ in range(7)]]),
             'teal')
    rows = ''.join('<tr%s><td>%s</td>%s</tr>' % (' class="alt"' if k % 2 else '', f.i('d'), ''.join('<td>%s</td>' % f.i('v') for _ in range(5)))
                   for k in range(7))
    s6 = sec(6, 'My <em>7-day log</em>',
             '<table class="nh-tbl log"><tr><th style="width:24mm">Date</th><th>Morning weight (kg)</th><th>Fluid drunk (mL)</th>'
             '<th>Urine (mL), if measured</th><th>Swelling or breathlessness?</th><th>Blood pressure</th></tr>' + rows + '</table>'
             + p('Weigh at the same time each morning, after the toilet, in the same clothes. For a longer log, use the Fluid and Weight Log handout.', 'nh-small'),
             'blue')
    s7 = sec(7, 'Warning signs: <em>too much or too little</em>',
             two(box('red', 'Too much fluid: get help', ul([
                     '<b>Breathless</b>, especially lying flat, or waking up gasping: <b>go to the emergency room now</b>',
                     'Chest pain or tightness: <b>emergency room now</b>',
                     'New swelling of the feet, legs, face or belly',
                     'Weight up much more than your limit; blood pressure much higher than usual: call your unit today'])),
                 box('amber', 'Too little fluid: call your team', ul([
                     'Dizzy when standing, very low blood pressure',
                     'Cramps, very dry mouth, little urine if you still make urine',
                     'Vomiting or diarrhea: you may need <b>less</b> dialysis fluid removal or a check of your dry weight',
                     'Very hot days with heavy sweating']))),
             'red')
    s8 = sec(8, 'Hot days, fiestas <em>and travel</em>',
             ul(['On <b>very hot days</b>, stay in the shade and use a fan; heat raises thirst. Do not drink beyond your limit without asking your team.',
                 'At <b>fiestas, birthdays and Noche Buena</b>: choose dishes with less sabaw and less salt; put your drinks in a small cup; skip the second round of halo-halo.',
                 'When <b>traveling</b>, bring your measured bottle and a small food scale or cup marked in mL.',
                 'If you are not on dialysis and have no limit: during heat, drink to thirst and watch for dark urine.']),
             'green')
    s9 = sec(9, 'My plan <em>in four languages</em>',
              lang4('Count every drink, including sabaw and ice. Keep salt low so I am less thirsty. Weigh myself every morning. Go to the emergency room if I cannot breathe lying down.',
                    'Bilangin ang bawat inumin, pati sabaw at yelo. Bawasan ang alat para hindi gaanong mauhaw. Magtimbang tuwing umaga. Pumunta sa emergency room kung hindi makahinga nang nakahiga.',
                    'Ihapa ang matag ilimnon, apil ang sabaw ug yelo. Kunhoran ang asin aron dili kaayo uhawon. Magtimbang matag buntag. Adto sa emergency room kung dili makaginhawa samtang naghigda.',
                    'Bilangan ke ing balang inuman, kayabe ing sabo ampong yelu. Bawasan ke ing asin ban e ku maparung pagmaw. Mantimbang ku balang abak. Munta ku king emergency room nung e ku makahinga nung makaili ku.'),
              'teal')
    s10 = sec(10, 'Questions to ask <em>at your next visit</em>',
              f.chklist(['Do I need a fluid limit, and how many mL a day?', 'What is my dry weight, and when was it last checked?',
                         'How much weight may I gain between sessions, and after the weekend?', 'How much urine do I make, and should I measure it?',
                         'Which of my medicines make me thirsty or hold water?', 'What should I do on very hot days or when I have diarrhea?']),
              'blue')
    page1 = fig('overview', 'Fluid allowance at a glance: who needs a limit, what counts as fluid, salt and thirst, weight between sessions and warning signs.',
                '<b>Fluids at a glance.</b> Each part is explained below.') + s1 + s2
    page2 = s3 + fig('cups', 'A day of drinks measured in Filipino cups: a baso, a tasa, a soup bowl, ice cubes, adding up to a daily allowance.',
                     '<b>Seeing it in cups.</b> Pour your allowance into one pitcher each morning.') + s4
    page3 = s5 + s6
    page4 = fig('warning', 'Warning signs: breathless lying flat or chest pain means emergency room now; swelling and big weight gains mean calling the unit; dizziness and cramps mean too little.',
                '<b>Too much or too little.</b>') + s7 + s8 + s9 + s10
    pages = [('Do I Need a Limit, and What Counts', page1), ('Salt, Thirst and the Weight Between Sessions', page2),
             ('My Allowance and My Log', page3), ('Warning Signs, Hot Days and Questions', page4)]
    return m, pages, [REFS['KDIGO24']] + [refs_b.RB[k] for k in ('FL_KZ09', 'FL_PIRKLE18', 'FL_KDOQI15', 'FL_CKDWIT18')]


CT.C[SLUG] = dict(
    example=('A composite story: Aling Cora, 64',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Aling Cora is a retired market vendor from Iloilo on hemodialysis three times a week. '
             'Her dry weight is 52 kg and she makes almost no urine.</p>'
             '<ul><li>She drank only "a little water" but kept arriving <b>3.5 to 4 kg</b> heavier, with cramps and low blood pressure near the end of each session.</li>'
             '<li>With her dietitian she counted everything: two bowls of <b>sinigang sabaw</b> a day, three cups of coffee, ice candy in the afternoon and water for '
             'her medicines came to almost <b>2 liters</b>. Tuyo and patis made her thirsty all evening.</li>'
             '<li>She switched to a small tasa, took sabaw once a day, cut the dried fish to twice a week and kept one pitcher of her day’s allowance on the table.</li>'
             '<li>Within a month her gains were <b>2 to 2.5 kg</b>, the cramps stopped, and her blood pressure medicines were reduced.</li></ul>'),
    faq=[('Should I drink a lot of water to “flush” my kidneys?', 'No. In a trial of people with stage 3 CKD, drinking more water did not slow kidney disease. If you are not on dialysis, drink to thirst unless your doctor gives you a limit.'),
         ('Does sweating let me drink more?', 'A little, on very hot days, but sweat also carries salt and it is hard to measure. Ask your unit before drinking more than your allowance.'),
         ('Why do I gain more after the weekend?', 'The gap from the last session of the week to the first of the next is three days instead of two. Spread your allowance evenly and take extra care with salt that weekend.'),
         ('Do fruits count?', 'Very watery fruits like watermelon count partly. Many fruits are also high in potassium, so check your potassium list too.'),
         ('My mouth is always dry. What helps?', 'Less salt, controlled blood sugar, ice chips counted in your allowance, sour candy, rinsing without swallowing and sugar-free gum. Some medicines cause dry mouth; ask your doctor.')],
    clin=[('Evidence', [
            'Kalantar-Zadeh et al., 2009 (34,107 HD patients): IDWG ≥ 4.0 kg vs 1.5–2.0 kg, adjusted HR for CV death 1.25 (1.12–1.39); unadjusted, higher IDWG tracked better nutrition (malnutrition-inflammation confounding). Observational.',
            'Pirkle et al., 2018: a 13 mL/kg/h maximum UF rate was associated with fewer intradialytic hypotension events (OR 0.78), mostly in patients with high baseline UF rates; no significant change in volume-related hospitalization over 8 weeks (single-center, before-after).',
            'KDOQI 2015 HD adequacy: added emphasis on volume and BP control and UF rate; supports longer or additional treatments for large IDWG or high UF rates.',
            'CKD WIT (Clark et al., 2018; 631 adults, stage 3 CKD): coached hydration raised urine volume by 0.6 L/day without slowing eGFR decline at 1 year (difference −0.3 mL/min/1.73 m²; possibly underpowered).']),
          ('Practical points (Philippines)', [
            'Common starting allowance on HD: residual urine output plus about 500 mL/day, individualized; measure residual urine output periodically and protect it.',
            'Sodium < 2 g/day (KDIGO 2024) is the most effective thirst lever; review dialysate sodium if IDWG stays high despite diet adherence.',
            'Sabaw-based meals, coffee and ice candy are the usual hidden volumes; a 1-day count with the patient is often revealing.'])],
    links=[('guides/fluid-management-dialysis', 'Fluid management on dialysis'), ('guides/dry-weight-determination', 'Dry weight'),
           ('guides/calc-idwg-fluid', 'IDWG and fluid calculator')],
    qr=('guides/fluid-management-dialysis', 'Read the fluid management guide'),
    refs=[])
