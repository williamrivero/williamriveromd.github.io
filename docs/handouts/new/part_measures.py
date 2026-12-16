"""Sandok, Tasa, Kutsara: Measuring Portions at Home (December 17, 2026; eleven new handouts, pair 2).

One builder for build_measures_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Dr. Rivero (Dec 17, 2026): no real photographs for now, so portions are shown with illustrated figures and measured
tables. Scope: Filipino household measures (kutsarita, kutsara, tasa, baso, sandok), measuring your own utensils once,
the hand guide (rough), cooked vs uncooked rice, and a portion table of 41 common foods with protein, potassium,
phosphorus and sodium. Numbers come from the same food table as the Nutrition Calculator & Meal Planner
(assets/ckd-foods.js = USDA FoodData Central SR Legacy per 100 g x the calculator's household-measure grams), so the
handout and the calculator agree. Values are for the food as listed (raw unless stated); vegetables before leaching.
Feeds the carinderia card, budget meal plans and family cooking handouts.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import url  # noqa: E402

SLUG = 'rcm-household-measures-portion-guide'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'MS_USDA': 'U.S. Department of Agriculture, Agricultural Research Service. (2019). <em>FoodData Central: SR Legacy</em> [Data set; values per 100 g used in the Renal Care Matters food table, assets/ckd-foods.js]. ' + url('https://fdc.nal.usda.gov/'),
 'MS_FNRI': 'Food and Nutrition Research Institute, Department of Science and Technology. (n.d.). <em>Pinggang Pinoy</em> [Web page]. Retrieved December 17, 2026, from ' + url('https://fnri.dost.gov.ph/index.php/116-pinggang-pinoy'),
}
refs_b.RB.update(R)

PORTIONS = {  # GENERATED Dec 17 2026 from assets/ckd-foods.js (USDA SR Legacy per 100 g x household-measure grams); (label, g, protein, K, P, Na, fdc)
 'starch': [
  ('1 cup cooked rice (kanin)', 158, 4.3, 55, 68, 2, 169757),
  ('½ cup cooked rice', 79, 2.1, 28, 34, 1, 169757),
  ('2 pandesal', 60, 6.5, 83, 73, 280, 172793),
  ('2 slices white bread', 56, 5.0, 71, 55, 274, 174924),
  ('½ cup kamote, cubed', 66, 1.0, 224, 31, 37, 168482),
  ('1 saba banana', 100, 1.3, 487, 32, 4, 169130),
  ('½ cup bihon, dry', 45, 2.7, 14, 69, 82, 169742),
  ('½ cup rolled oats, dry', 40, 5.3, 147, 166, 2, 173904),
 ],
 'protein': [
  ('1 egg', 50, 6.3, 69, 99, 71, 171287),
  ('2 egg whites', 66, 7.2, 108, 10, 110, 172183),
  ('1 medium galunggong, raw (about 80 g of fish)', 80, 16.1, 325, 100, 69, 173672),
  ('½ cup tilapia meat, raw', 70, 14.1, 211, 119, 36, 175176),
  ('½ chicken breast, raw', 85, 19.1, 284, 181, 38, 171077),
  ('1 chicken thigh with skin', 110, 18.1, 224, 173, 89, 172385),
  ('½ cup pork kasim, raw', 75, 12.9, 226, 136, 49, 167843),
  ('1 tokwa block (120 g)', 120, 20.8, 284, 228, 17, 172475),
  ('3 Tbsp monggo, dry', 39, 9.3, 486, 143, 6, 174256),
  ('5 medium shrimp', 75, 10.2, 85, 183, 424, 174210),
 ],
 'veg': [
  ('1 cup sayote, raw', 132, 1.1, 165, 24, 3, 170402),
  ('1 cup upo, raw', 116, 0.7, 174, 15, 2, 169232),
  ('1 cup repolyo, raw', 89, 1.1, 151, 23, 16, 169975),
  ('1 cup pechay, raw', 70, 1.1, 176, 26, 46, 170390),
  ('1 cup kangkong, raw', 56, 1.5, 175, 22, 63, 169301),
  ('1 cup kalabasa, raw', 116, 1.2, 394, 51, 1, 168448),
  ('1 talong (100 g)', 100, 1.0, 229, 24, 2, 169228),
 ],
 'fruit': [
  ('1 lakatan or latundan', 100, 1.1, 358, 22, 1, 173944),
  ('½ ripe mango', 100, 0.8, 168, 14, 1, 169910),
  ('½ cup ripe papaya', 72, 0.3, 132, 7, 6, 169926),
  ('1 slice pineapple', 84, 0.5, 92, 7, 1, 169124),
  ('1 cup watermelon', 152, 0.9, 170, 17, 2, 167765),
  ('1 apple', 180, 0.5, 193, 20, 2, 171688),
  ('1 cup buko juice', 240, 1.7, 600, 48, 252, 170174),
  ('1 cup fresh milk', 244, 7.7, 322, 205, 105, 171265),
  ('2 Tbsp evaporated milk', 32, 2.2, 97, 65, 34, 171276),
  ('1 cup brewed coffee', 237, 0.3, 116, 7, 5, 171890),
 ],
 'season': [
  ('1 Tbsp patis', 18, 0.9, 52, 1, 1413, 174531),
  ('1 Tbsp toyo', 16, 1.3, 70, 27, 879, 174277),
  ('1 tsp salt', 6, 0.0, 0, 0, 2325, 173468),
  ('1 seasoning cube', 10, 1.7, 31, 17, 2388, 171562),
  ('1 pack instant noodles', 55, 5.6, 100, 63, 1020, 171177),
  ('1 Tbsp ketchup', 17, 0.2, 48, 4, 154, 168556),
  ('1 Tbsp cooking oil', 14, 0.0, 0, 0, 0, 172370),
 ],
}

GROUP_TITLES = {'starch': 'Rice, bread and other starches', 'protein': 'Fish, meat, egg and other protein foods',
                'veg': 'Vegetables (raw, before leaching)', 'fruit': 'Fruits, milk and drinks', 'season': 'Seasonings and packaged foods'}


def fig(name, alt, cap):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def tbl(head, rows, widths=None, small=False):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    st = ' style="font-size:8.5pt"' if small else ''
    return '<table class="nh-tbl"%s>%s%s</table>' % (st, '<tr>%s</tr>' % th, body)


def ptable(group):
    rows = []
    for (lab, g, pr, k, ph, na, _fdc) in PORTIONS[group]:
        hi_k = ' <b>(high)</b>' if k >= 300 else ''
        hi_na = ' <b>(high)</b>' if na >= 400 else ''
        rows.append([lab, '%d' % g, '%.0f' % pr if pr >= 1 else '%.1f' % pr, '%d%s' % (k, hi_k), '%d' % ph, '%d%s' % (na, hi_na)])
    return (p('<b>%s</b>' % GROUP_TITLES[group], 'nh-p')
            + tbl(['Portion', 'Grams', 'Protein (g)', 'Potassium (mg)', 'Phosphorus (mg)', 'Sodium (mg)'], rows,
                  ['62mm', '14mm', '18mm', None, None, None], small=True))


def builder():
    f = Form('ms')
    m = dict(slug=SLUG,
             title='Sandok, Tasa, Kutsara: Measuring Portions at Home',
             doc_title='Measuring Portions at Home',
             subject='A plain-language guide for Filipino patients and families on measuring food portions for a kidney diet: the household measures (kutsarita, kutsara, tasa, baso, sandok), how to measure your own utensils once, a rough hand guide, cooked versus uncooked rice, and a table of 41 common Filipino foods with their protein, potassium, phosphorus and sodium, using the same food table as the Nutrition Calculator.',
             keywords='portion size, household measures, kutsara, kutsarita, tasa, baso, sandok, cup of rice, kidney diet, CKD diet, potassium, phosphorus, sodium, protein, Filipino food, Philippines',
             guide='guides/nutrition-kidney-patients',
             more_guides=[('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner'),
                          ('downloads/rcm-potassium-food-guide', 'Potassium food guide (handout)'),
                          ('downloads/rcm-phosphorus-food-guide', 'Phosphorus food guide (handout)'),
                          ('downloads/rcm-sodium-food-guide', 'Sodium food guide (handout)'),
                          ('downloads/rcm-how-much-can-i-drink', 'How much can I drink? (handout)')],
             tools=[('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner'),
                    ('guides/ckd-recipe-analyzer', 'Recipe Analyzer')],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Diet', tag_color='teal', emoji='🥄',
             hero_title='Sandok, Tasa, Kutsara:<br><em>Measuring Portions at Home</em>',
             hero_sub='Your diet plan is written in grams and cups. This guide turns those numbers into the spoons, cups and plates in your kitchen.<br><em>Measure once with a measuring cup; after that, your eyes will know.</em>',
             stats=[('3 cups', 'of cooked rice come from about 1 cup of uncooked rice'),
                    ('1 tablespoon', 'of patis holds about 1,410 mg sodium, most of a day’s 2,000 mg'),
                    ('1 saba', 'has about 490 mg potassium, more than 8 cups of cooked rice')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'Why measure?',
             p('A kidney diet limits some things (salt, potassium, phosphorus, sometimes protein and fluid) and makes sure you get enough of others (energy and good protein). '
               'Your doctor or dietitian writes these as <b>grams, cups or exchanges</b>. A “cup of rice” at home may be a full sandok, a heaping bowl or half a plate. '
               'Measuring once shows you what your portions really are.')
             + two(box('teal', 'What you need', ul([
                       'One <b>measuring cup</b> (240 mL) and <b>measuring spoons</b>: tablespoon (kutsara) and teaspoon (kutsarita).',
                       'A small <b>kitchen scale</b> if you can borrow one (optional).',
                       'Your usual <b>plate, bowl, baso, tasa and sandok</b>.'])),
                   box('green', 'Measure once, then use your eyes', ul([
                       'Fill your sandok, baso and bowl with water or rice, then pour into the measuring cup.',
                       'Write the answers in section 2: <b>“my sandok = ___ cup.”</b>',
                       'Check again every few months; portions creep up.']))),
             divider=False)
    s2 = sec(2, 'The household measures',
             fig('measures', 'Household measures lined up: kutsarita (teaspoon), kutsara (tablespoon), tasa (coffee cup), baso (glass), measuring cup and sandok (serving ladle).',
                 '<b>Same name, different sizes.</b> Your own baso and sandok may be bigger or smaller: measure them.')
             + tbl(['Measure', 'About', 'Notes'], [
                   ['1 kutsarita (teaspoon, tsp)', '5 mL', 'A level measuring teaspoon, not a heaping table spoon'],
                   ['1 kutsara (tablespoon, Tbsp)', '15 mL = 3 kutsarita', 'Eating spoons hold less or more; use a measuring spoon'],
                   ['1 measuring cup', '240 mL = 16 kutsara', 'The “cup” in recipes and in your diet plan'],
                   ['1 tasa (coffee cup)', 'about 150 mL', 'Varies; measure yours'],
                   ['1 baso (drinking glass)', 'about 250 mL', 'Varies from 200 to 350 mL; measure yours'],
                   ['1 sandok (serving ladle)', 'varies a lot', 'Measure yours with rice and with sabaw'],
               ], ['52mm', '38mm', None])
             + '<div class="nh-lines">' + f.line('My sandok of rice = ___ cup') + f.line('My baso = ___ mL') + f.line('My tasa = ___ mL') + f.line('My rice bowl = ___ cup') + '</div>',
             'teal')
    s3 = sec(3, 'Rice: <em>cooked or uncooked?</em>',
             fig('rice', 'One cup of uncooked rice becomes about three cups of cooked rice.',
                 '<b>Your plan means cooked rice</b> unless it says “uncooked” or “raw”.')
             + two(box('blue', 'Know the difference', ul([
                       '1 cup <b>uncooked</b> rice (about 185 g) becomes about <b>3 cups cooked</b>.',
                       '1 cup <b>cooked</b> rice is about 158 g, about 205 kcal and 4 g protein (U.S. Department of Agriculture, 2019).',
                       'Rice is low in potassium and phosphorus, so it is a good energy food for most kidney diets.'])),
                   box('amber', 'For diabetes too', ul([
                       'If you also have diabetes, your plan may give you a set number of cups each meal; spread them evenly.',
                       'Half a cup of rice plus more vegetables keeps the plate full with fewer carbohydrates.',
                       'Brown rice has more potassium and phosphorus; ask before switching.']))),
             'blue')
    s4 = sec(4, 'The hand guide <em>(a rough guide)</em>',
             fig('hand', 'Hand guide for portions: palm for a serving of fish or meat, fist for one cup, cupped hand for half a cup, thumb for one tablespoon, fingertip for one teaspoon.',
                 '<b>Your hand goes everywhere</b>: the carinderia, a party, a relative’s house.')
             + ul(['<b>Palm</b> (no fingers), as thick as your little finger: one serving of cooked fish, chicken or meat. Your plan says how many servings a day.',
                   '<b>Fist</b>: about 1 cup, for rice or cooked vegetables.',
                   '<b>Cupped hand</b>: about ½ cup.',
                   '<b>Thumb</b> (tip to the first fold): about 1 tablespoon; <b>fingertip</b>: about 1 teaspoon.'])
             + p('Hands differ in size: compare your hand once with a measuring cup and spoon.', 'nh-small'),
             'green')
    s5 = sec(5, 'Portions of common Filipino foods',
             p('Values are for the amount listed, from the U.S. Department of Agriculture FoodData Central (the same food table as our Nutrition Calculator). '
               '<b>(high)</b> marks potassium of 300 mg or more, or sodium of 400 mg or more, in one portion. Your own limits come from your doctor or dietitian.')
             + ptable('starch') + ptable('protein'),
             'teal')
    s6 = sec(6, 'Portions <em>(continued)</em>',
             ptable('veg')
             + p('Leaching (peeling, cutting small, soaking and boiling in plenty of water, then throwing the water away) lowers the potassium of many vegetables and root crops. See the Potassium food guide.', 'nh-small')
             + ptable('fruit') + ptable('season'),
             'teal')
    s7 = sec(7, 'Fruit and seasonings <em>at a glance</em>',
             fig('fruit', 'Fruit portions compared: one saba and one lakatan are high in potassium; a slice of pineapple, half a cup of papaya and an apple are lower.',
                 '<b>Same size, different potassium.</b> Pick the lower ones most days if your potassium runs high.')
             + fig('seasonings', 'One spoon of patis, one spoon of toyo, one teaspoon of salt and one seasoning cube each carry a large share of a day’s sodium.',
                   '<b>The spoon is small; the salt is not.</b> Measure condiments; never pour from the bottle.'),
             'amber')
    s8 = sec(8, 'My portions',
             p('Ask your doctor or dietitian to fill this in with you, or copy it from your Nutrition Calculator plan.')
             + '<div class="nh-lines">' + f.line('Rice each meal: ___ cup cooked') + f.line('Fish, chicken or meat each meal: ___ palm-size pieces')
             + f.line('Egg: ___ a day / a week') + f.line('Vegetables each meal: ___ cup, leached if needed') + f.line('Fruit a day: ___ portion(s), which ones')
             + f.line('Drinks a day (if limited): ___ mL') + f.line('Salt and condiments a day: ___') + '</div>',
             'teal')
    s9 = sec(9, 'My plan <em>in four languages</em>',
             lang4('I measured my sandok, baso and bowl once. My plan means cooked rice. I use my palm for fish and meat. I measure patis and toyo with a spoon. I pick lower-potassium fruit most days.',
                   'Sinukat ko nang isang beses ang aking sandok, baso at mangkok. Lutong kanin ang ibig sabihin ng plano ko. Palad ko ang sukat ng isda at karne. Sinusukat ko ang patis at toyo gamit ang kutsara. Pinipili ko ang prutas na mas mababa ang potassium.',
                   'Gisukod nako kausa ang akong sandok, baso ug panaksan. Lutong kan-on ang buot ipasabot sa akong plano. Akong palad ang sukod sa isda ug karne. Sukdon nako ang patis ug toyo gamit ang kutsara. Pilion nako ang prutas nga ubos ang potassium.',
                   'Sinukat ku misan ing sandok, baso at mangkok ku. Lutung nasi ing buri nang sabian ning plano ku. Ing palad ku ing sukat ning asan at karni. Susukatan ku ing patis at toyo king kutsara. Pipilian ku ing prutas a mababa ing potassium.'),
             'teal')
    page1 = s1 + s2
    pages = [('Why Measure; Household Measures', page1), ('Rice and the Hand Guide', s3 + s4), ('Portion Tables', s5), ('Portion Tables (continued)', s6),
             ('At a Glance; My Portions', s7 + s8 + s9)]
    return m, pages, [refs_b.RB[k] for k in ('MS_USDA', 'MS_FNRI', 'KDIGO24')]


CT.C[SLUG] = dict(
    example=('A composite story: Aling Rosa, 63',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Aling Rosa, a retired teacher in Batangas with CKD stage G4 and diabetes, was told to eat “1 cup of rice per meal.”</p>'
             '<ul><li>Her potassium was 5.8 mmol/L and her blood sugar high. She said she already ate “one sandok” of rice.</li>'
             '<li>Her daughter poured that sandok into a measuring cup: it held almost 2 cups. Her ulam was ginataang kalabasa with saba for merienda most days.</li>'
             '<li>She switched to a smaller bowl that holds exactly 1 cup, swapped saba for pineapple, and leached her kalabasa.</li>'
             '<li>Six weeks later her potassium was 4.9 mmol/L and her fasting sugar was lower. The measuring cup now lives beside the rice cooker.</li></ul>'),
    faq=[('Do I have to weigh everything forever?', 'No. Measure your usual utensils once and check every few months. After that, your eyes and your hand do the work.'),
         ('Are these numbers exact?', 'No food table is exact; sizes, varieties and cooking change the numbers. They are close enough to compare foods and plan portions.'),
         ('Why are vegetables listed raw?', 'Most tables list raw values. Leaching and boiling then lower the potassium; the Potassium food guide shows how.'),
         ('Can I use the Pinggang Pinoy plate?', 'Pinggang Pinoy is a good guide for healthy Filipinos. In kidney disease, the protein, potassium and phosphorus parts change, so use your own plan.'),
         ('Where do the numbers come from?', 'From the U.S. Department of Agriculture FoodData Central, the same table our Nutrition Calculator uses, multiplied by the household-measure grams.')],
    clin=[('Method', [
            'Values = USDA FoodData Central SR Legacy per 100 g edible portion x household-measure grams from the site food table (assets/ckd-foods.js); raw unless stated; vegetables before leaching.',
            'Thresholds for “(high)”: potassium ≥ 300 mg or sodium ≥ 400 mg per listed portion (practical teaching cut-offs, not guideline values).',
            'Household volumes: US customary cup 240 mL, Tbsp 15 mL, tsp 5 mL; tasa and baso volumes vary and are measured by the patient.']),
          ('Practical points', [
            'Ask patients to measure their sandok and rice bowl; “one cup” is often closer to two.',
            'Use the hand guide only for eating out; at home, measured utensils are more reliable.',
            'Pair this handout with a written plan from the Nutrition Calculator & Meal Planner.'])],
    links=[('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner'), ('downloads/rcm-potassium-food-guide', 'Potassium food guide')],
    qr=('guides/calc-ckd-nutrition-rx', 'Make your plan in the Nutrition Calculator'),
    refs=[])
