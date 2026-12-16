"""Kidney Meals on a Budget: ₱100, ₱150 and ₱200 a Day (December 17, 2026; eleven new handouts, pair 3).

One builder for build_budgetmeals_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Dr. Rivero's rule: verifiable data only. Prices = Department of Agriculture (DA) Bantay Presyo "Weekly Average Retail
Price of Selected Agri-Fishery Commodities in NCR Markets, December 7-13, 2026" (36 NCR markets); the date is printed
on every price. Nutrients = USDA FoodData Central SR Legacy per 100 g (same table as the Nutrition Calculator,
assets/ckd-foods.js). Refuse (bone, skin, seeds, rind) from USDA SR Legacy FOOD_DES: chicken 32%, pork shoulder 25%,
mango 29%, papaya 38%, watermelon 48%; bought weight = eaten weight / (1 - refuse). Whole fish: no verified refuse
value was available, so fish are priced AND counted on bought weight (stated in the handout: real fish protein is a
little lower). Rice priced on uncooked weight (cooked x 130/365 kcal ratio). Not priced (not in the DA list): salt,
vinegar, pepper, cooking fuel. Reference adult 60 kg. Targets: KDOQI 2020 (Ikizler) energy 25-35 kcal/kg, HD protein
1.0-1.2 g/kg; KDIGO 2024 CKD protein 0.8 g/kg (G3-G5 not on dialysis), sodium < 2 g/day. Plans computed by
project files eleven-handouts/budget/plans.py; PSA 2023 food threshold ₱64/person/day for context.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi, url  # noqa: E402

SLUG = 'rcm-kidney-meal-plans-on-a-budget'
ROOT = Path(__file__).resolve().parents[3]
PRICE_WEEK = 'December 7–13, 2026'

R = {
 'BM_DA': 'Department of Agriculture, Agribusiness and Marketing Assistance Service. (2026). <em>Weekly average retail price of selected agri-fishery commodities in NCR markets: Bantay Presyo monitoring, for the period of December 7–13, 2026</em> [PDF]. ' + url('https://www.da.gov.ph/wp-content/uploads/2026/12/Weekly-Average-Prices-December-7-13-2026.pdf'),
 'BM_DAPAGE': 'Department of Agriculture. (2026). <em>Price monitoring</em> [Web page; daily and weekly price lists]. Retrieved December 17, 2026, from ' + url('https://www.da.gov.ph/price-monitoring/'),
 'BM_USDA': 'U.S. Department of Agriculture, Agricultural Research Service. (2019). <em>FoodData Central: SR Legacy</em> [Data set; nutrient values per 100 g and refuse percentages]. ' + url('https://fdc.nal.usda.gov/'),
 'BM_IKIZLER20': 'Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., Campbell, K. L., Carrero, J.-J., Chan, W., Fouque, D., Friedman, A. N., Ghaddar, S., Goldstein-Fuchs, D. J., Kaysen, G. A., Kopple, J. D., Teta, D., Wang, A. Y.-M., &amp; Cuppari, L. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <em>American Journal of Kidney Diseases</em>, <em>76</em>(3, Suppl. 1), S1–S107. ' + doi('10.1053/j.ajkd.2020.05.006'),
 'BM_PSA23': 'Philippine Statistics Authority. (2024). <em>2023 full-year official poverty statistics of the Philippines</em> [Press release; food threshold]. ' + url('https://psa.gov.ph/statistics/poverty'),
}
refs_b.RB.update(R)

PLANS = {  # GENERATED Dec 17 2026 by eleven-handouts/budget/plans.py: DA NCR weekly average prices Dec 7-13 2026 x USDA SR Legacy food table
 'nd100': dict(profile='CKD, not on dialysis', tier='₱100', cost=88.8, kcal=1684.7, protein=50.6, potassium=1438.4, phosphorus=731.4, sodium=1379.0, meals=[
  ('Breakfast', 'Sinangag (garlic rice) 1 cup + 1 fried egg', 12.8),
  ('Lunch', 'Rice 1½ cups + fried tilapia (70 g) + ginisang sayote (1 cup)', 26.57),
  ('Merienda', 'Ripe papaya (100 g, about ⅔ cup) + calamansi juice with 3 tsp sugar', 18.87),
  ('Dinner', 'Rice 2 cups + tortang talong (1 egg) + ginisang repolyo (1 cup)', 30.58),
 ]),
 'nd150': dict(profile='CKD, not on dialysis', tier='₱150', cost=118.2, kcal=1761.2, protein=54.6, potassium=1592.3, phosphorus=724.7, sodium=1376.9, meals=[
  ('Breakfast', 'Sinangag 1 cup + 1 fried egg + ripe papaya (100 g, about ⅔ cup)', 25.79),
  ('Lunch', 'Rice 1½ cups + pesang tilapia (70 g) with repolyo and pechay; sip only ½ cup of the sabaw', 29.15),
  ('Merienda', 'Watermelon (1 cup) + calamansi juice with 3 tsp sugar', 28.52),
  ('Dinner', 'Rice 2 cups + chicken tinola (50 g chicken meat) with sayote', 34.77),
 ]),
 'nd200': dict(profile='CKD, not on dialysis', tier='₱200', cost=154.6, kcal=1827.6, protein=53.9, potassium=1739.9, phosphorus=742.9, sodium=1368.8, meals=[
  ('Breakfast', 'Sinangag 1 cup + 1 fried egg + ripe mango (½)', 46.7),
  ('Lunch', 'Rice 1½ cups + inihaw na bangus (70 g) + ensaladang talong with tomato', 35.22),
  ('Merienda', 'Watermelon (1 cup) + calamansi juice with 3 tsp sugar', 28.52),
  ('Dinner', 'Rice 2 cups + pork and vegetable stir-fry (45 g pork kasim, repolyo, carrot, Baguio beans)', 44.2),
 ]),
 'hd100': dict(profile='Hemodialysis', tier='₱100', cost=87.3, kcal=1739.8, protein=62.3, potassium=1359.3, phosphorus=868.7, sodium=1457.5, meals=[
  ('Breakfast', 'Sinangag 1 cup + 2 fried eggs', 20.95),
  ('Lunch', 'Rice 1½ cups + fried tilapia (100 g) + ginisang sayote (1 cup)', 29.69),
  ('Merienda', 'Calamansi juice with 3 tsp sugar (counts as fluid)', 5.89),
  ('Dinner', 'Rice 2 cups + tortang talong (1 egg) + ginisang repolyo (1 cup)', 30.8),
 ]),
 'hd150': dict(profile='Hemodialysis', tier='₱150', cost=117.4, kcal=1881.0, protein=71.6, potassium=1640.6, phosphorus=902.3, sodium=1483.0, meals=[
  ('Breakfast', 'Sinangag 1 cup + 2 fried eggs', 20.95),
  ('Lunch', 'Rice 1½ cups + pesang tilapia (100 g) with repolyo and pechay; skip the sabaw', 33.82),
  ('Merienda', 'Ripe papaya (100 g, about ⅔ cup) + calamansi juice with 3 tsp sugar', 18.87),
  ('Dinner', 'Rice 2 cups + chicken tinola (80 g chicken meat) with sayote; skip the sabaw', 43.73),
 ]),
 'hd200': dict(profile='Hemodialysis', tier='₱200', cost=159.6, kcal=1985.5, protein=70.3, potassium=1986.0, phosphorus=932.0, sodium=1484.7, meals=[
  ('Breakfast', 'Sinangag 1 cup + 2 fried eggs + ripe papaya (100 g, about ⅔ cup)', 33.94),
  ('Lunch', 'Rice 1½ cups + inihaw na bangus (100 g) + ensaladang talong with tomato', 42.47),
  ('Merienda', 'Watermelon (1 cup) + calamansi juice with 3 tsp sugar', 28.52),
  ('Dinner', 'Rice 2 cups + pork and vegetable stir-fry (70 g pork kasim, repolyo, carrot, Baguio beans)', 54.65),
 ]),
}

# Cost of 10 g of protein at DA NCR weekly average prices (Dec 7-13 2026); (food, cost, K mg, P mg, note)
PROTEIN_COST = [
 ('Monggo, dry', 6.09, 521, 154, 'Cheapest, but high in potassium: small amounts only if your potassium runs high'),
 ('Tilapia, whole', 7.75, 150, 85, 'Whole-fish weight: the head and bones you leave make it a bit more'),
 ('Bangus, whole', 11.80, 142, 79, 'Whole-fish weight, as above'),
 ('Egg, medium (₱8.15 each)', 12.94, 110, 157, 'Easy to portion; the yolk holds most of the phosphorus'),
 ('Galunggong, whole', 15.16, 202, 62, 'Whole-fish weight; imported frozen is cheaper (₱255/kg)'),
 ('Chicken, whole', 16.06, 102, 79, 'Bone removed (USDA: 32% of the weight)'),
 ('Pork kasim', 24.31, 176, 106, 'Bone and skin removed (USDA: 25%)'),
]

# Foods used in the plans: (food, DA price per kg, how it is used)
PRICES = [
 ('Rice, local well-milled', '₱48.92', '1 cup cooked rice costs about ₱2.75'),
 ('Egg, white, medium', '₱8.15 each', 'Breakfast and tortang talong'),
 ('Tilapia, medium', '₱155.78', 'Fried or pesa'),
 ('Bangus, medium', '₱241.81', 'Inihaw'),
 ('Galunggong, local medium', '₱304.80', 'Swap for tilapia'),
 ('Chicken, whole', '₱203.09', 'Tinola'),
 ('Pork kasim, local', '₱313.66', 'Stir-fry'),
 ('Sayote', '₱51.85', 'Cheapest vegetable in the list'),
 ('Repolyo (cabbage, scorpio)', '₱65.26', 'Ginisa, pesa'),
 ('Talong', '₱88.11', 'Torta, ensalada'),
 ('Pechay, native', '₱93.70', 'Pesa'),
 ('Papaya', '₱80.52', 'Fruit'),
 ('Watermelon', '₱78.47', 'Fruit'),
 ('Calamansi', '₱161.95', 'Juice'),
 ('Refined sugar', '₱81.49', 'Energy for juice or merienda'),
 ('Palm oil', '₱101.98 per liter', 'Cooking; 1 Tbsp costs about ₱1.50'),
]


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


def peso(x):
    return '₱%.0f' % round(x)


def plan(key, color):
    d = PLANS[key]
    rows = [[n, dish, peso(c)] for n, dish, c in d['meals']]
    rows.append(['<b>Day total</b>', '<b>Food cost about %s</b> (leaves about %s for salt, vinegar, pepper and cooking fuel)'
                 % (peso(d['cost']), peso(int(d['tier'][1:]) - d['cost'])), '<b>%s</b>' % peso(d['cost'])])
    totals = ('About <b>%d kcal</b> · protein <b>%d g</b> · potassium <b>%s mg</b> · phosphorus <b>%d mg</b> · sodium <b>%s mg</b>'
              % (round(d['kcal'], -1), round(d['protein']), '{:,}'.format(int(round(d['potassium'], -1))), round(d['phosphorus'], -1),
                 '{:,}'.format(int(round(d['sodium'], -1)))))
    return box(color, '%s budget · %s' % (d['tier'], d['profile']),
               tbl(['Meal', 'What to eat (one person)', 'Cost'], rows, ['20mm', None, '14mm'], small=True)
               + p(totals, 'nh-small'))


def builder():
    f = Form('bm')
    m = dict(slug=SLUG,
             title='Kidney Meals on a Budget: ₱100, ₱150 and ₱200 a Day',
             doc_title='Kidney Meals on a Budget',
             subject='A plain-language guide for Filipino patients with chronic kidney disease (not on dialysis or on hemodialysis) and their families: six one-day kidney meal plans at ₱100, ₱150 and ₱200 per person, priced with the Department of Agriculture weekly average retail prices in NCR markets for December 7–13, 2026, with energy, protein, potassium, phosphorus and sodium for each day, the cheapest protein foods, money-saving habits that are also kidney-safe, and a weekly budget worksheet.',
             keywords='kidney diet budget, murang ulam, CKD meal plan, dialysis meal plan, ₱100 meal plan, food prices Philippines, Bantay Presyo, low potassium, low sodium, protein, Filipino food',
             guide='guides/nutrition-kidney-patients',
             more_guides=[('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner'),
                          ('downloads/rcm-household-measures-portion-guide', 'Measuring Portions at Home (handout)'),
                          ('downloads/rcm-carinderia-pocket-guide', 'Carinderia pocket guide'),
                          ('downloads/rcm-family-cooking-kidney-patient', 'Cooking for the family (handout)'),
                          ('downloads/rcm-potassium-food-guide', 'Potassium food guide (handout)'),
                          ('downloads/rcm-financial-help-kidney-care', 'Financial help for kidney care (handout)')],
             tools=[('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner')],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Diet', tag_color='teal', emoji='🧺',
             hero_title='Kidney Meals on a Budget:<br><em>₱100, ₱150 and ₱200 a Day</em>',
             hero_sub='A kidney diet does not need imported food or a big budget. These six day plans use palengke food at Department of Agriculture prices for %s.<br><em>More money buys variety, not a healthier kidney.</em>' % PRICE_WEEK,
             stats=[('%s' % peso(PLANS['nd100']['cost']), 'food cost of a full kidney-friendly day for one person (not on dialysis)'),
                    ('%s' % peso(PLANS['hd100']['cost']), 'for a day with dialysis-level protein, mostly from eggs and fish'),
                    ('₱2.75', 'for one cup of cooked rice at DA prices')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'How these plans work',
             fig('overview', 'A palengke basket with rice, eggs, tilapia, sayote, repolyo and papaya beside three price tags: ₱100, ₱150 and ₱200.',
                 '<b>Same kidney rules at every budget.</b> The cheaper days are not less healthy.')
             + two(box('teal', 'What the numbers are', ul([
                       '<b>Prices</b>: Department of Agriculture weekly average retail prices in 36 NCR markets, <b>%s</b>. Prices outside Metro Manila and in later weeks will differ.' % PRICE_WEEK,
                       '<b>Nutrients</b>: U.S. Department of Agriculture food table, the same one our Nutrition Calculator uses.',
                       '<b>One person, one day</b>, for an adult of about <b>60 kg</b>. Your own amounts come from your doctor or dietitian.'])),
                   box('amber', 'What is not counted', ul([
                       'Salt, vinegar, pepper and cooking fuel (not in the DA list). Each plan leaves room in the budget for them.',
                       'Bones, heads and peels you throw away <b>are</b> counted for chicken, pork and fruit. For <b>whole fish</b>, the plans count the weight you buy, so the real fish protein is a little lower.',
                       'Medicines, transport and dialysis costs: see the Financial Help handout.']))),
             divider=False)
    s2 = sec(2, 'The kidney rules <em>behind every plan</em>',
             tbl(['', 'Not on dialysis', 'On hemodialysis'], [
                 ['Energy', '25–35 kcal per kg (about 1,500–2,100 kcal at 60 kg)', 'Same: 25–35 kcal per kg'],
                 ['Protein', 'About 0.8 g per kg (about 48 g at 60 kg), unless your doctor sets a lower plan', '1.0–1.2 g per kg (60–72 g at 60 kg); dialysis removes protein'],
                 ['Sodium', 'Less than 2,000 mg a day', 'Less than 2,000 mg a day; less salt means less thirst'],
                 ['Potassium, phosphorus', 'Limit only if your blood tests are high', 'Usually limited; follow your lab results'],
                 ['Fluid', 'Usually not limited', 'Limited: count juice, coffee and sabaw'],
             ], ['26mm', None, None], small=True)
             + p('Sources: KDIGO 2024 (protein for CKD not on dialysis, sodium) and KDOQI 2020 (energy, dialysis protein).', 'nh-small')
             + box('green', 'Habits that save money <b>and</b> protect the kidneys', ul([
                   '<b>No patis, toyo, bouillon cubes or instant noodles</b> in the plans: they cost money and carry most of the day’s salt.',
                   '<b>Eggs and whole fish</b> give the most protein per peso after monggo; monggo is high in potassium.',
                   '<b>Rice, oil and a little sugar</b> are cheap energy and low in potassium and phosphorus. Diabetes: ask before adding sugar.',
                   '<b>Sayote, repolyo, upo and talong</b> are cheap and among the lower-potassium vegetables.',
                   'Buy what is in season and cheap this week; swap within the same food group.'])),
             'teal')
    s3 = sec(3, 'Not on dialysis: <em>three day plans</em>',
             plan('nd100', 'teal') + plan('nd150', 'green') + plan('nd200', 'blue'),
             'teal')
    s4 = sec(4, 'On hemodialysis: <em>three day plans</em>',
             plan('hd100', 'teal') + plan('hd150', 'green') + plan('hd200', 'blue')
             + p('On dialysis days, bring the merienda (or a boiled egg) to eat during or right after the session if your unit allows it.', 'nh-small'),
             'blue')
    s5 = sec(5, 'Protein per peso',
             fig('protein', 'Ten grams of protein from monggo, tilapia, egg, chicken and pork side by side, with the peso cost under each.',
                 '<b>Ten grams of protein, very different prices.</b> Eggs and fish are the best buys for most kidney diets.')
             + tbl(['Food (DA price, %s)' % PRICE_WEEK, 'Cost of 10 g protein', 'Potassium (mg)', 'Phosphorus (mg)', 'Notes'],
                   [[a, '₱%.2f' % b, '%d' % c, '%d' % d, e] for a, b, c, d, e in PROTEIN_COST], ['38mm', '18mm', '19mm', '21mm', None], small=True)
             + p('Potassium and phosphorus are for the same 10 g of protein. Monggo’s potassium is about four times that of fish or chicken.', 'nh-small'),
             'green')
    s6 = sec(6, 'Prices used <em>(DA, NCR, %s)</em>' % PRICE_WEEK,
             tbl(['Food', 'Average price per kg', 'Used for'], [list(r) for r in PRICES], ['58mm', '36mm', None], small=True)
             + p('Check this week’s prices at the Department of Agriculture <b>Price Monitoring</b> page (Bantay Presyo). When a price jumps, swap within the same group: galunggong or tamban for tilapia, upo or sayote for talong, watermelon or papaya for mango.', 'nh-small')
             + box('amber', 'For the whole family', ul([
                   'Cook one pot for everyone and take the patient’s portion out <b>before</b> adding patis, toyo or extra salt.',
                   'Leach high-potassium vegetables for the patient (peel, cut small, boil, throw the water away).',
                   'The Cooking for the Family handout shows how, dish by dish.'])),
             'amber')
    s7 = sec(7, 'My weekly food budget',
             p('Fill this in once a week with whoever buys the food.')
             + '<div class="nh-lines">' + f.line('My food budget per day: ₱___   per week: ₱___')
             + f.line('Protein foods this week (egg, fish, chicken): ___') + f.line('Vegetables this week (lower potassium): ___')
             + f.line('Fruit this week: ___') + f.line('Rice: ___ kg   Oil: ___ mL   Sugar: ___ (if allowed)')
             + f.line('Foods to skip this week (high price or high potassium): ___')
             + f.line('Questions for my doctor or dietitian: ___') + '</div>',
             'teal')
    s8 = sec(8, 'My plan <em>in four languages</em>',
             lang4('A kidney diet can fit a small budget. I buy eggs, fish, rice, sayote and repolyo. I do not use patis, toyo or bouillon cubes. My portion is set aside before the family’s food is salted. I check this week’s prices and swap within the same food group.',
                   'Kaya ng maliit na budget ang diyeta para sa bato. Bumibili ako ng itlog, isda, bigas, sayote at repolyo. Hindi ako gumagamit ng patis, toyo o bouillon cube. Inihihiwalay ang aking parte bago asinan ang ulam ng pamilya. Tinitingnan ko ang presyo ngayong linggo at nagpapalit sa parehong grupo ng pagkain.',
                   'Mahimo ang diyeta para sa kidney bisan gamay ang budget. Mopalit ko og itlog, isda, bugas, sayote ug repolyo. Dili ko mogamit og patis, toyo o bouillon cube. Ilain ang akong bahin sa dili pa asinan ang sud-an sa pamilya. Tan-awon nako ang presyo karong semanaha ug mobaylo sulod sa samang grupo sa pagkaon.',
                   'Agyu ning malati a budget ing diyeta para king bato. Sasaliwa ku itlog, asan, bigas, sayote at repolyo. Ali ku gagamit patis, toyo o bouillon cube. Ibukud de ing kaku bayu de asnan ing ulam ning pamilya. Lalawan ku ing presyu kaniting dominggu at pagsalitan ku king pareung grupu ning pamangan.'),
             'teal')
    pages = [('How These Plans Work', s1), ('The Kidney Rules', s2), ('Not on Dialysis: Three Day Plans', s3),
             ('On Hemodialysis: Three Day Plans', s4), ('Protein per Peso', s5), ('Prices Used', s6), ('Weekly Budget', s7 + s8)]
    return m, pages, [refs_b.RB[k] for k in ('BM_DA', 'BM_DAPAGE', 'BM_USDA', 'BM_IKIZLER20', 'KDIGO24', 'BM_PSA23')]


CT.C[SLUG] = dict(
    example=('A composite story: Nanay Lorna, 58',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Nanay Lorna, 58, a sari-sari store owner in Tondo, started hemodialysis twice a week. Her family had ₱150 a day for her food.</p>'
             '<ul><li>She ate mostly rice with toyo and instant noodles “to save money.” Her albumin was 3.2 g/dL and she gained 3.5 kg between sessions.</li>'
             '<li>Her daughter used the ₱100 hemodialysis day: two eggs at breakfast, tilapia at lunch, tortang talong at dinner, no noodles, no toyo.</li>'
             '<li>The food cost was under ₱90 a day; the rest went to fruit twice a week.</li>'
             '<li>Two months later her weight gain between sessions was 2 kg and her albumin 3.6 g/dL.</li></ul>'),
    faq=[('Is ₱100 a day really enough?', 'For food at DA average prices in Metro Manila in December 2026, yes: the plans cost under ₱100. Prices change weekly and are higher in some places, so use the swaps.'),
         ('Why so much rice?', 'Rice is cheap energy and low in potassium and phosphorus. Without enough energy, the body burns protein, which the kidneys then have to clear.'),
         ('Can I eat monggo?', 'Monggo is the cheapest protein, but it is high in potassium and phosphorus. Small amounts are fine if your blood tests are normal; ask first if they run high.'),
         ('I have diabetes. Can I follow these?', 'Yes, with changes: skip the added sugar, spread the rice evenly, and ask your doctor or dietitian how many cups per meal.'),
         ('Where do the prices come from?', 'From the Department of Agriculture Bantay Presyo weekly average retail prices in NCR markets for December 7–13, 2026.')],
    clin=[('Method', [
            'Prices: DA AMAS/Bantay Presyo weekly average retail prices, 36 NCR markets, December 7–13, 2026. Rice priced on uncooked weight (cooked weight x 130/365 by energy). Not priced: salt, vinegar, pepper, fuel.',
            'Nutrients: USDA FoodData Central SR Legacy per 100 g (site food table). Refuse from USDA SR Legacy (chicken 32%, pork shoulder 25%, mango 29%, papaya 38%, watermelon 48%). Whole fish counted on purchased weight (no verified refuse value), so fish protein is overstated.',
            'Reference adult 60 kg; KDIGO 2024 protein 0.8 g/kg (CKD G3–G5 not on dialysis) and sodium &lt; 2 g/day; KDOQI 2020 energy 25–35 kcal/kg, HD protein 1.0–1.2 g/kg.']),
          ('Practical points', [
            'Not-on-dialysis plans run about 51–55 g protein (0.85–0.9 g/kg at 60 kg on paper, lower after fish refuse); remove one egg for a stricter plan.',
            'Hemodialysis plans run about 62–72 g protein, 1,360–1,990 mg potassium, 870–930 mg phosphorus, sodium about 1,460–1,490 mg.',
            'PSA 2023 food threshold is ₱64 per person per day: some families will need the Financial Help handout as much as this one.'])],
    links=[('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner'), ('downloads/rcm-household-measures-portion-guide', 'Measuring Portions at Home')],
    qr=('guides/calc-ckd-nutrition-rx', 'Make your own plan in the Nutrition Calculator'),
    refs=[])
