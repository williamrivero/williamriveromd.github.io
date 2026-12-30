#!/usr/bin/env python3
"""Clinical-usefulness pass for the DIET handouts (December 1, 2026).

Adds, between <!-- CLIN-DIET-START --> and <!-- CLIN-DIET-END --> at the end of <main> in each
flow source (docs/handouts/src/<slug>.html), idempotently:
  * an everyday Filipino food heat map (sodium, potassium, phosphorus, fluid; purine for gout),
  * an eating-out box,
  * a patient FAQ and teach-back questions,
  * a "For your clinician" section: guideline positions with grades as stated, monitoring,
    Drug Index kidney tiles (APPROVED renal-short data only, verbatim), referral, pitfalls, links.
New references are appended to the source's meta refs.

Food values: only those already published in the renalcarematters.com food guides (Philippine
Food Composition Tables / USDA FoodData Central, cited there); every other grade is qualitative,
with its basis stated. Run after content_edits_2026_12_01.py; then build only these slugs.
"""
import html as H
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / 'docs' / 'handouts' / 'src'
DRUGDATA = next(p for p in [ROOT / 'data' / 'drugs', Path('/home/claude/williamriveromd.github.io/data/drugs')]
                if (p / 'renal-short').is_dir())
SITE = 'https://renalcarematters.com'


def doi(d):
    return '<a href="https://doi.org/%s">https://doi.org/%s</a>' % (d, d)


def url(u):
    return '<a href="%s">%s</a>' % (u, u)


REFS = {
    'KDIGO24': 'Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. <em>Kidney International</em>, <em>105</em>(4S), S117–S314. ' + doi('10.1016/j.kint.2023.10.018'),
    'KDIGOBP': 'Kidney Disease: Improving Global Outcomes (KDIGO) Blood Pressure Work Group. (2021). KDIGO 2021 clinical practice guideline for the management of blood pressure in chronic kidney disease. <em>Kidney International</em>, <em>99</em>(3S), S1–S87. ' + doi('10.1016/j.kint.2020.11.003'),
    'KDIGO22DM': 'Kidney Disease: Improving Global Outcomes (KDIGO) Diabetes Work Group. (2022). KDIGO 2022 clinical practice guideline for diabetes management in chronic kidney disease. <em>Kidney International</em>, <em>102</em>(5S), S1–S127. ' + doi('10.1016/j.kint.2022.06.008'),
    'IKIZLER': 'Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., Campbell, K. L., Carrero, J. J., Chan, W., Fouque, D., Friedman, A. N., Ghaddar, S., Goldstein-Fuchs, D. J., Kaysen, G. A., Kopple, J. D., Teta, D., Yee-Moon Wang, A., &amp; Cuppari, L. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <em>American Journal of Kidney Diseases</em>, <em>76</em>(3 Suppl 1), S1–S107. ' + doi('10.1053/j.ajkd.2020.05.006'),
    'KDIGOMBD': 'Kidney Disease: Improving Global Outcomes (KDIGO) CKD-MBD Update Work Group. (2017). KDIGO 2017 clinical practice guideline update for the diagnosis, evaluation, prevention, and treatment of chronic kidney disease–mineral and bone disorder (CKD-MBD). <em>Kidney International Supplements</em>, <em>7</em>(1), 1–59. ' + doi('10.1016/j.kisu.2017.04.001'),
    'WANNER': 'Wanner, C., Tonelli, M., &amp; Kidney Disease: Improving Global Outcomes Lipid Guideline Development Work Group Members. (2014). KDIGO clinical practice guideline for lipid management in CKD: Summary of recommendation statements and clinical approach to the patient. <em>Kidney International</em>, <em>85</em>(6), 1303–1309. ' + doi('10.1038/ki.2014.31'),
    'FITZGERALD': 'FitzGerald, J. D., Dalbeth, N., Mikuls, T., Brignardello-Petersen, R., Guyatt, G., Abeles, A. M., Gelber, A. C., Harrold, L. R., Khanna, D., King, C., Levy, G., Libbey, C., Mount, D., Pillinger, M. H., Rosenthal, A., Singh, J. A., Sims, J. E., Smith, B. J., Wenger, N. S., … Neogi, T. (2020). 2020 American College of Rheumatology guideline for the management of gout. <em>Arthritis Care &amp; Research</em>, <em>72</em>(6), 744–760. ' + doi('10.1002/acr.24180'),
    'FOLEY': 'Foley, R. N., Gilbertson, D. T., Murray, T., &amp; Collins, A. J. (2011). Long interdialytic interval and mortality among patients receiving hemodialysis. <em>The New England Journal of Medicine</em>, <em>365</em>(12), 1099–1107. ' + doi('10.1056/NEJMoa1103313'),
    'DRUGINDEX': 'renalcarematters.com. (2026). <em>Drug Index: Kidney dosing</em> [Database; physician-approved summaries of U.S. prescribing information]. ' + url('https://renalcarematters.com/drugs/'),
    'RCM_FOOD': 'renalcarematters.com. (2026). <em>Potassium, sodium, phosphorus and gout food guides</em> [Patient guides; values from the Philippine Food Composition Tables and USDA FoodData Central]. ' + url('https://renalcarematters.com/guides/'),
}

# ------------------------------------------------------------------ everyday Filipino food heat map
# (food, portion, Na, K, P, fluid, basis, purine-or-None); a grade is (level, shown value)
S = 'S'
EVERYDAY = [
    ('t', 'Rice and its alternatives'),
    ('Plain white rice (kanin)', '1 tasa', ('L', '0 mg'), ('L', '55 mg'), ('L', '68 mg'), ('L', ''), S, ('L', '')),
    ('Brown rice, red rice, adlai', '1 tasa', ('L', ''), ('M', ''), ('M', ''), ('L', ''), 'whole grains carry more potassium and phosphorus than white rice', ('L', '')),
    ('Kamote, boiled', '1 medium', ('L', '10–30 mg'), ('H', '400 mg'), ('L', '50 mg'), ('L', ''), S, ('L', '<10 mg')),
    ('Saba, boiled', '1 piece', ('L', ''), ('H', '450 mg'), ('L', ''), ('L', ''), S, ('L', '<10 mg')),
    ('Cassava (kamoteng kahoy), boiled', '1 tasa', ('L', ''), ('L', '75 mg'), ('L', '28 mg'), ('L', ''), S, ('L', '<10 mg')),
    ('Pandesal or white bread', '1 piece', ('M', '160 mg'), ('L', ''), ('L', '40 mg'), ('L', ''), S, ('L', '')),
    ('t', 'Everyday ulam'),
    ('Adobo (chicken or pork)', '1 sandok', ('H', ''), ('M', ''), ('M', ''), ('L', ''), 'toyo; meat (chicken 180, pork 195 mg phosphorus per 100 g, S)', ('M', '150–175 mg')),
    ('Sinigang, with sabaw', '1 mangkok', ('H', ''), ('H', ''), ('M', ''), ('H', ''), 'souring mix or patis; potassium leaches into the sabaw', ('M', '')),
    ('Tinola, with sabaw', '1 mangkok', ('M', ''), ('M', ''), ('M', ''), ('H', ''), 'patis; papaya or sayote, malunggay; soup', ('M', '')),
    ('Nilaga or bulalo, with sabaw', '1 mangkok', ('M', ''), ('H', ''), ('M', ''), ('H', ''), 'potato, saba, corn; bone broth', ('H', '')),
    ('Pinakbet', '1 sandok', ('H', ''), ('H', ''), ('L', ''), ('L', ''), 'bagoong; kalabasa 500 mg potassium per tasa (S)', ('L', '')),
    ('Ginisang monggo', '½ tasa', ('M', ''), ('H', '400 mg'), ('M', '200 mg'), ('M', ''), 'S; plant phosphorus is less absorbed', ('L', '50 mg')),
    ('Laing', '½ tasa', ('M', ''), ('H', ''), ('M', ''), ('L', ''), 'taro leaves and coconut milk', ('L', '')),
    ('Dinuguan', '1 sandok', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'pork blood and innards (organ meat)', ('H', '')),
    ('Paksiw na isda', '1 serving', ('M', ''), ('M', ''), ('M', ''), ('L', ''), 'vinegar, salt; fish', ('M', '')),
    ('t', 'Fish and eggs'),
    ('Bangus, steamed or grilled', '100 g', ('L', '60–80 mg'), ('M', '280 mg'), ('M', '170 mg'), ('L', ''), S, ('M', '90 mg')),
    ('Tilapia, steamed or grilled', '1 piece (100 g)', ('L', '60–80 mg'), ('M', ''), ('M', '175 mg'), ('L', ''), S, ('M', '80 mg')),
    ('Galunggong, fried', '1 to 2 pieces', ('M', ''), ('M', ''), ('M', ''), ('L', ''), 'small whole fish, often salted before frying', ('M', '')),
    ('Tuyo, daing, danggit, dilis', '1 piece or a handful', ('H', '600–1,000 mg'), ('M', ''), ('H', ''), ('L', ''), 'S (sodium); dried whole fish with bones', ('H', '')),
    ('Egg, boiled', '1 large', ('L', '70 mg'), ('L', '70 mg'), ('M', '95 mg'), ('L', ''), S, ('L', '<1 mg')),
    ('t', 'Canned and processed'),
    ('Corned beef', '¼ can', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'cured canned meat; phosphate additives', ('M', '')),
    ('Sardines in tomato sauce, undrained', '½ can', ('M', '380 mg'), ('M', ''), ('H', ''), ('L', ''), 'S (sodium); bones; rinsing lowers sodium', ('H', '480 mg')),
    ('Luncheon meat', '½ can (85 g)', ('H', '790 mg'), ('M', ''), ('H', ''), ('L', ''), 'S; phosphate additives', ('M', '')),
    ('Hotdog or longganisa', '1 piece', ('H', '500–700 mg'), ('L', ''), ('H', '120 mg'), ('L', ''), 'S; additive phosphorus is almost all absorbed', ('M', '')),
    ('Tocino', '2 to 3 slices', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'cured, sweetened pork; additives', ('M', '')),
    ('Instant noodles (mami, pancit canton)', '1 pack', ('H', '1,800–2,200 mg'), ('L', ''), ('M', '150 mg'), ('M', ''), 'S; soup counts as fluid', ('L', '')),
    ('t', 'Condiments'),
    ('Patis', '1 kutsara', ('H', '1,190 mg'), ('L', ''), ('L', ''), ('L', ''), S, ('L', '')),
    ('Toyo', '1 kutsara', ('H', '920 mg'), ('L', ''), ('L', ''), ('L', ''), S, ('L', '')),
    ('Bagoong', '1 kutsara', ('H', '1,600 mg'), ('L', ''), ('H', ''), ('L', ''), 'S', ('H', '')),
    ('Sabaw cube (bouillon)', '1 cube', ('H', '950 mg'), ('L', ''), ('L', ''), ('L', ''), S, ('M', '')),
    ('MSG (vetsin)', '½ kutsarita', ('M', ''), ('L', ''), ('L', ''), ('L', ''), 'monosodium glutamate contains sodium, less than table salt', ('L', '')),
    ('Banana ketchup', '1 kutsara', ('M', '190 mg'), ('L', ''), ('L', ''), ('L', ''), S, ('L', '')),
    ('t', 'Vegetables and fruit'),
    ('Kangkong, cooked', '1 tasa', ('L', ''), ('H', '350 mg'), ('L', '20–50 mg'), ('L', ''), S, ('L', '40 mg')),
    ('Malunggay, cooked', '1 tasa', ('L', ''), ('H', ''), ('L', ''), ('L', ''), 'dark leafy greens are potassium-rich', ('L', '')),
    ('Ampalaya, cooked', '1 tasa', ('L', ''), ('M', '270 mg'), ('L', ''), ('L', ''), S, ('L', '')),
    ('Sitaw, talong, okra, cooked', '1 tasa', ('L', ''), ('M', '220 mg (okra)'), ('L', '20–50 mg'), ('L', ''), 'S (okra, phosphorus)', ('L', '')),
    ('Sayote, upo, repolyo, pechay', '1 tasa', ('L', ''), ('M', '100–200 mg'), ('L', '20–50 mg'), ('L', ''), S, ('L', '')),
    ('Banana (lakatan)', '1 medium', ('L', ''), ('H', '422 mg'), ('L', ''), ('L', ''), S, ('L', '<15 mg')),
    ('Mango, ripe', '1 medium', ('L', ''), ('H', '320 mg'), ('L', ''), ('L', ''), S, ('L', '<15 mg')),
    ('Papaya', '½ tasa', ('L', ''), ('M', '180 mg'), ('L', ''), ('L', ''), S, ('L', '<15 mg')),
    ('Avocado', '½ fruit', ('L', ''), ('H', '487 mg'), ('L', ''), ('L', ''), S, ('L', '')),
    ('Calamansi juice', '1 tasa', ('L', '0 mg'), ('H', '300 mg'), ('L', ''), ('H', ''), S, ('L', '')),
    ('t', 'Merienda, street food and drinks'),
    ('Fishball or kikiam with sauce', '5 pieces', ('H', ''), ('L', ''), ('H', ''), ('L', ''), 'processed fish paste; salty dipping sauce', ('M', '')),
    ('Banana cue or turon', '1 piece', ('L', ''), ('H', '450 mg'), ('L', ''), ('L', ''), 'S (saba); fried in sugar', ('L', '')),
    ('Kamote cue', '1 stick', ('L', ''), ('H', '400 mg'), ('L', ''), ('L', ''), 'S (kamote)', ('L', '')),
    ('Siopao (asado)', '1 piece', ('M', ''), ('L', ''), ('M', ''), ('L', ''), 'processed, sweet-salty filling', ('M', '')),
    ('Taho', '1 baso', ('L', ''), ('M', ''), ('M', ''), ('M', ''), 'soy (tokwa 120 mg phosphorus per 100 g, S); syrup', ('L', '')),
    ('Softdrinks (cola)', '1 can', ('L', ''), ('L', ''), ('H', '40–50 mg'), ('H', ''), 'S; phosphate additive', ('L', 'fructose')),
    ('Buko water', '1 tasa', ('L', '10 mg'), ('H', '600 mg'), ('L', ''), ('H', ''), S, ('L', '')),
    ('3-in-1 coffee', '1 sachet', ('L', ''), ('L', ''), ('M', ''), ('M', ''), 'creamers may carry phosphate additives', ('L', '')),
    ('Fresh milk', '1 tasa', ('L', ''), ('M', ''), ('H', '230 mg'), ('M', ''), S, ('L', '<5 mg')),
    ('Beer', '1 bottle (330 mL)', ('L', '25 mg'), ('L', '90 mg'), ('L', ''), ('H', ''), S, ('H', 'trigger')),
]
WORD = {'H': 'High', 'M': 'Mod.', 'L': 'Low'}
CLS = {'H': 'h-hi', 'M': 'h-mid', 'L': 'h-lo'}


def cell(g):
    lv, num = g
    return '<td class="%s">%s%s</td>' % (CLS[lv], WORD[lv], ('<br>' + num) if num else '')


def heat_table(purine=False):
    cols = ['Food', 'Portion', 'Sodium', 'Potassium', 'Phosphorus', 'Fluid'] + (['Purine'] if purine else []) + ['Basis']
    head = '<thead><tr>' + ''.join('<th>%s</th>' % c for c in cols) + '</tr></thead>'
    rows = []
    n = len(cols)
    for r in EVERYDAY:
        if r[0] == 't':
            rows.append('<tr class="t-group"><td colspan="%d">%s</td></tr>' % (n, r[1]))
            continue
        food, por, na, k, ph, fl, basis, pur = r
        cells = cell(na) + cell(k) + cell(ph) + cell(fl) + (cell(pur) if purine else '')
        b = 'Value per portion from the site food guides' if basis == 'S' else basis
        rows.append('<tr><td><b>%s</b></td><td>%s</td>%s<td>%s</td></tr>' % (food, por, cells, b))
    # one table per food group (Dec 1 2026): smaller blocks paginate reliably on the fixed A4 pages
    tables, cur = [], []
    for r in rows:
        if r.startswith('<tr class="t-group"') and cur:
            tables.append(cur)
            cur = []
        cur.append(r)
    if cur:
        tables.append(cur)
    return '\n'.join('<table class="fl-t heat">' + head + '<tbody>' + ''.join(t) + '</tbody></table>' for t in tables)


HEAT_NOTE = ('<p class="fl-note">How to read it: <b>High</b> eat rarely and in a small portion · <b>Mod.</b> one small portion · '
             '<b>Low</b> usually fine within your plan. Numbers are approximate values per portion from the renalcarematters.com food guides, '
             'which draw on the Philippine Food Composition Tables (FNRI) and USDA FoodData Central. Grades without a number are qualitative, '
             'for the reason given. <b>Fluid</b> = a drink, soup or very watery food; it counts toward a dialysis fluid limit. '
             'Recipes and brands vary. Limit potassium or phosphorus only if your team has told you to.</p>')


# ------------------------------------------------------------------ fast-food heat map (generic items, no brands)
# (item, Na, K, P, fluid, basis, better order)
FASTFOOD = [
    ('Fried chicken (1 piece) with rice', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'commercial chicken is often pre-marinated (about 400–600 mg sodium per 100 g, S) and may be phosphate-injected (S)', 'Remove the skin; plain rice; no gravy'),
    ('Gravy', ('H', '650 mg'), ('L', ''), ('L', ''), ('M', ''), 'S, per serving', 'Skip it'),
    ('Burger, single patty', ('H', '~800 mg'), ('M', ''), ('M', ''), ('L', ''), 'S (chain burger)', 'Plain, no cheese, no pickles; half the bun'),
    ('Double-patty burger with cheese', ('H', '~1,040 mg'), ('M', ''), ('H', ''), ('L', ''), 'S; processed cheese is high in phosphorus (S)', 'Choose a single plain patty instead'),
    ('French fries, regular', ('M', '~300 mg'), ('H', ''), ('L', ''), ('L', ''), 'S (sodium); potatoes are potassium-rich', 'Skip or share a small order; no extra salt'),
    ('Filipino-style spaghetti', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'sweet tomato sauce, hotdog, cheese', 'Half portion; leave the hotdog and cheese'),
    ('Palabok', ('H', '~2,100 mg'), ('M', ''), ('M', ''), ('L', ''), 'S; shrimp sauce, chicharon, egg', 'Choose another dish'),
    ('Burger steak with rice', ('H', '650 mg+'), ('M', ''), ('M', ''), ('L', ''), 'gravy 650 mg (S) plus a processed patty', 'Gravy on the side; dip lightly'),
    ('Pancit canton (plate)', ('H', '~1,200 mg'), ('L', ''), ('M', ''), ('L', ''), 'S (1 tasa pancit)', 'Half a tasa; no extra toyo or calamansi-patis'),
    ('Siopao', ('M', ''), ('L', ''), ('M', ''), ('L', ''), 'processed sweet-salty filling', 'One piece; no extra sauce'),
    ('Siomai, steamed (4 pieces)', ('M', ''), ('L', ''), ('M', ''), ('L', ''), 'meat filling; salty soy dip', 'Steamed, not fried; calamansi instead of toyo dip'),
    ('Hotdog sandwich', ('H', '500–700 mg'), ('L', ''), ('H', ''), ('L', ''), 'hotdog value S; additive phosphorus', 'Choose grilled chicken instead'),
    ('Pizza, 1 slice', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'cheese and processed toppings (S: cheese, processed meat)', 'One slice, vegetable topping'),
    ('Milk tea, regular', ('L', ''), ('M', ''), ('M', ''), ('H', ''), 'milk or creamer; sugar; a drink', 'Small, less sugar, counted as fluid'),
    ('Softdrinks', ('L', ''), ('L', ''), ('H', '40–50 mg'), ('H', ''), 'S; phosphate additive', 'Water'),
    ('Iced tea, sweetened', ('L', ''), ('L', ''), ('L', ''), ('H', ''), 'sugar; a drink', 'Water, or a small unsweetened cup'),
    ('Sundae', ('L', ''), ('M', ''), ('M', ''), ('M', ''), 'dairy and syrup', 'Share a small one, rarely'),
]


def fastfood_table():
    head = '<thead><tr><th>Item (no brands)</th><th>Sodium</th><th>Potassium</th><th>Phosphorus</th><th>Fluid</th><th>Basis</th><th>Better order</th></tr></thead>'
    rows = ''.join('<tr><td><b>%s</b></td>%s%s%s%s<td>%s</td><td>%s</td></tr>' % (it, cell(na), cell(k), cell(ph), cell(fl), b, bo)
                   for it, na, k, ph, fl, b, bo in FASTFOOD)
    return ('<table class="fl-t heat">' + head + '<tbody>' + rows + '</tbody></table>'
            '<p class="fl-note">Values marked S are approximate values from the renalcarematters.com sodium, phosphorus and holiday food guides; '
            'others are qualitative, for the reason given. Chains and recipes differ; the fluid grade matters for people on dialysis.</p>')

# ------------------------------------------------------------------ eating out
EATOUT = ('<div class="fl-call info"><div class="ct">Eating out, deliveries and handaan: kidney-smart moves</div><ul>'
          '<li><b>Turo-turo or carinderia:</b> choose the dish first, then ask for the sauce on the side. Inihaw or steamed over prito.</li>'
          '<li><b>Fast-food chains:</b> grilled chicken without the skin, plain rice, water. Skip gravy, soup and extra sauce packets.</li>'
          '<li><b>Sabaw:</b> eat the meat and some vegetables; leave most of the soup (salt, leached potassium, fluid).</li>'
          '<li><b>Ask for</b> “less sauce, no extra patis or toyo”; take half the rice if your team limits it; skip extra condiments on the table.</li>'
          '<li><b>Fiesta, buffet or delivery app:</b> look at everything first, choose three or four dishes, small plate, one round; share one meal.</li>'
          '<li><b>Drinks:</b> water in a small cup; no softdrinks or juice refills.</li>'
          '<li><b>If you overdid it:</b> keep the next meals plain and low in salt, and follow your care team’s advice. On dialysis, do not wait for '
          'your next session if you are short of breath, have chest pain, weakness or a pounding or irregular heartbeat: go to the ER.</li>'
          '</ul></div>')


def tiles_table(slugs):
    if not slugs:
        return ''
    keys = [('egfr_ge60', 'eGFR ≥60'), ('egfr_30_59', '30–59'), ('egfr_15_29', '15–29'), ('egfr_lt15', '<15'), ('hd', 'Hemodialysis')]
    lvl = {'none': 'h-lo', 'adjust': 'h-mid', 'avoid': 'h-hi', 'nodata': 'h-neu', 'hide': 'h-neu'}
    rows = []
    for s in slugs:
        short = json.loads((DRUGDATA / 'renal-short' / (s + '.json')).read_text())
        full = json.loads((DRUGDATA / 'renal' / (s + '.json')).read_text())
        if short.get('review_status') != 'approved' or full.get('review_status') != 'approved':
            raise SystemExit('not approved: ' + s)
        it = short['items']
        cells = ''.join('<td class="%s">%s</td>' % (lvl.get(it[k].get('level'), ''), H.escape(it[k]['short'])) for k, _ in keys)
        rows.append('<tr><td><b><a href="%s/drugs/%s">%s</a></b></td>%s</tr>' % (SITE, s, H.escape(full['name']), cells))
    return ('<table class="fl-t heat tiles"><thead><tr><th>Drug (Drug Index)</th>' + ''.join('<th>%s</th>' % l for _, l in keys)
            + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table>'
            + '<p class="fl-note">Kidney tiles copied verbatim from the APPROVED renalcarematters.com Drug Index entries, which summarize the '
              'U.S. prescribing information (green no change · amber adjust or caution · red avoid · gray not studied or not applicable). '
              'Check the full entry and the local product label before prescribing.</p>')


# ------------------------------------------------------------------ per-handout content
COMMON_REFER = ('Refer to nephrology per KDIGO 2024 (practice points): sustained eGFR below 30, albuminuria A3 (albumin-to-creatinine ratio '
                '300 mg/g or more), progressive decline, persistent abnormal potassium, recurrent kidney stones, resistant hypertension. '
                'Refer to a renal dietitian for individualized medical nutrition therapy (KDOQI 2020).')

D = {
 'rcm-sodium-food-guide': dict(
    guide='guides/sodium-salt-reduction-ckd', drugs=['losartan', 'hydrochlorothiazide-losartan', 'spironolactone'],
    tools=[('guides/calc-sodium-intake', 'Sodium intake'), ('drugs/interactions', 'Interaction checker')],
    gl=['<b>KDIGO 2024 (CKD):</b> sodium intake below 2 g a day (below 90 mmol, or below 5 g of salt) in people with CKD (2C).',
        '<b>KDIGO 2021 (blood pressure):</b> sodium below 2 g a day for people with high blood pressure and CKD (2C); target systolic blood pressure below 120 mm Hg when tolerated (1B).',
        '<b>KDOQI 2020:</b> limit sodium to below 100 mmol (below 2.3 g) a day in adults with CKD 3–5 to lower blood pressure and improve volume control (1B; 1C on dialysis).'],
    mon=['Blood pressure at every visit; home readings when available.',
         'Weight and edema at each visit; on dialysis, interdialytic weight gain and pre-dialysis blood pressure each session.',
         'Blood pressure, creatinine and potassium within 2–4 weeks of starting or raising a RAS inhibitor (KDIGO 2024 practice point).'],
    pit=['“Lite” or low-sodium salt replaces sodium with potassium chloride: unsafe with hyperkalemia or a RAS blocker unless cleared.',
         'Most sodium is in condiments and processed food, not the salt shaker: ask about patis, toyo, bagoong, sabaw cubes and instant noodles.',
         'Thirst on dialysis follows salt intake: counsel on salt before fluid.'],
    faq=[('Is rock salt or pink salt healthier?', 'No. All salts are mainly sodium chloride. Use less of any salt.'),
         ('Can I use low-sodium (lite) salt?', 'Only if your doctor says so. Most replace sodium with potassium, which can be dangerous in kidney disease.'),
         ('Is MSG (vetsin) the same as salt?', 'It contains sodium, less than table salt. It still counts: use little or none.'),
         ('How fast will food taste normal with less salt?', 'Most people adjust within a few weeks of lower-salt cooking.')],
    teach=['Name three Filipino condiments that are very high in sodium.', 'What can you use instead of patis to flavor sinigang?', 'Why does less salt make it easier to drink less on dialysis?'],
    refs=['KDIGO24', 'KDIGOBP', 'IKIZLER', 'DRUGINDEX', 'RCM_FOOD']),
 'rcm-potassium-food-guide': dict(
    guide='guides/potassium-hyperkalemia-ckd', drugs=['calcium-polystyrene-sulfonate', 'spironolactone', 'losartan', 'sodium-bicarbonate'],
    tools=[('guides/calc-potassium-load', 'Potassium load calculator'), ('drugs/interactions', 'Interaction checker'), ('drugs/med-scheduler', 'Med Scheduler')],
    gl=['<b>KDIGO 2024 (CKD):</b> individualize dietary potassium to the serum potassium and its causes rather than restricting by stage (practice points, not graded); continue RAS inhibitors where possible, managing hyperkalemia with diet, diuretics, bicarbonate and potassium binders.',
        '<b>KDOQI 2020:</b> adjust dietary potassium to keep serum potassium within the normal range (opinion).',
        'Usual serum goal used in this handout: 3.5–5.0 mEq/L (CKD) and 3.5–5.5 mEq/L before dialysis.'],
    mon=['Creatinine and potassium within 2–4 weeks of starting or raising a RAS inhibitor (KDIGO 2024 practice point), and after starting a mineralocorticoid antagonist; then as clinically indicated.',
         'Dialysis: pre-dialysis potassium at the unit’s routine laboratory interval; repeat sooner after a missed session.',
         'Check bicarbonate, glucose control and constipation as causes of rising potassium.'],
    pit=['Potassium restriction applied to everyone with CKD: it removes fruits and vegetables people may need.',
         'Hidden potassium: lite salt, buko water, some herbal products and sports drinks.',
         'Pseudohyperkalemia from a hemolyzed or delayed sample: repeat before acting on an unexpected value without symptoms or ECG changes.'],
    faq=[('Do I need to stop all fruit?', 'No. Choose lower-potassium fruit in small portions, and only limit potassium if your team says so.'),
         ('Does boiling vegetables help?', 'Cutting them small, boiling in plenty of water and throwing the water away lowers potassium.'),
         ('Is buko water good for my kidneys?', 'Not if your potassium is high: one tasa has about 600 mg of potassium.'),
         ('Why is high potassium dangerous?', 'It can disturb the heartbeat, often without warning symptoms.')],
    teach=['Show me which three foods on your plate are highest in potassium.', 'Tell me the three steps to leach a vegetable.', 'Which symptoms mean you go to the ER now?'],
    refs=['KDIGO24', 'IKIZLER', 'DRUGINDEX', 'RCM_FOOD']),
 'rcm-phosphorus-food-guide': dict(
    guide='guides/phosphorus-ckd', drugs=['sevelamer'],
    tools=[('guides/calc-phosphorus-load', 'Phosphorus load calculator'), ('drugs/interactions', 'Interaction checker'), ('drugs/med-scheduler', 'Med Scheduler')],
    gl=['<b>KDIGO 2017 (CKD-MBD):</b> in CKD G3a–G5D, lower elevated phosphate toward the normal range (2C); limit dietary phosphate in the treatment of hyperphosphatemia (2D), considering its source (animal, vegetable, additives; not graded); restrict the dose of calcium-based binders (2B).',
        '<b>PTH:</b> in CKD G3a–G5 not on dialysis the optimal level is unknown; evaluate a rising or persistently high PTH for high phosphate, low calcium and vitamin D deficiency (2C). On dialysis, keep PTH at about 2–9 times the upper normal limit of the assay (2C).',
        '<b>KDOQI 2020:</b> adjust dietary phosphorus to keep serum phosphate in the normal range (1C).'],
    mon=['Calcium and phosphate: every 6–12 months in G3a–G3b, every 3–6 months in G4, every 1–3 months in G5 and on dialysis (KDIGO, ungraded suggestions).',
         'PTH: every 6–12 months in G4, every 3–6 months in G5 and on dialysis; alkaline phosphatase yearly in G4–G5D.',
         'Act on trends rather than a single value.'],
    pit=['Additive phosphorus (processed meat, colas, some creamers) is absorbed far more than plant phosphorus: target additives first.',
         'Binders taken apart from meals do not work: tie them to each meal and phosphorus-rich snack.',
         'Over-restricting protein on dialysis to lower phosphate risks malnutrition.'],
    faq=[('Why take the binder with the first bite?', 'It works only by catching phosphorus from food in the gut.'),
         ('Is monggo safe?', 'In small portions. Plant phosphorus is less absorbed than phosphorus from additives.'),
         ('Why avoid cola?', 'Its phosphoric acid is an additive that is almost fully absorbed.'),
         ('Can dialysis remove all the phosphorus I eat?', 'No. Diet and binders are both still needed.')],
    teach=['How do you spot phosphorus additives on a label?', 'When do you take your binder?', 'Name two processed foods you will cut down.'],
    refs=['KDIGOMBD', 'IKIZLER', 'DRUGINDEX', 'RCM_FOOD']),
 'rcm-cholesterol-diet-guide': dict(
    guide='guides/cholesterol-diet-guide', drugs=['atorvastatin', 'atorvastatin-ezetimibe'],
    tools=[('drugs/interactions', 'Interaction checker')],
    gl=['<b>KDIGO 2013 lipid guideline:</b> adults 50 years or older with eGFR below 60 not on dialysis or transplant: statin or statin plus ezetimibe (1A); 50 or older with eGFR 60 or more: statin (1B).',
        'Adults 18–49 with CKD not on dialysis: statin if coronary disease, diabetes, prior ischemic stroke or estimated 10-year coronary risk above 10% (2A).',
        'Dialysis: do not start a statin or statin/ezetimibe (2A); continue one already taken at dialysis start (2C). Follow-up lipid testing is not required for most (not graded).'],
    mon=['Lipid profile at CKD diagnosis (1C in the guideline); repeat when the result would change management.',
         'Muscle symptoms, and liver tests if clinically indicated, on statins.'],
    pit=['Chasing LDL targets with high statin doses in CKD: the guideline recommends a fire-and-forget approach.',
         'Starting statins in prevalent hemodialysis patients: not recommended.',
         'Interactions: clarithromycin, some antifungals and cyclosporine raise statin levels (Interaction checker).'],
    faq=[('Will diet alone fix my cholesterol?', 'It helps, but many people with CKD also need a statin, as their doctor decides.'),
         ('Are eggs allowed?', 'One egg a day fits most kidney diets; ask about yolks if phosphorus is high.'),
         ('Is coconut oil healthy?', 'It is mainly saturated fat: use small amounts; prefer vegetable oils.'),
         ('Do I need cholesterol tests every visit?', 'Usually not once you are on treatment; your doctor decides.')],
    teach=['Name two fats to use less and two to use more.', 'Which Filipino dishes are your “once in a while” foods?', 'Why should you not stop your statin on your own?'],
    refs=['WANNER', 'KDIGO24', 'DRUGINDEX', 'RCM_FOOD']),
 'rcm-fiber-food-guide': dict(
    guide='guides/fiber-patient-education', drugs=[],
    tools=[('drugs/interactions', 'Interaction checker')],
    gl=['<b>KDOQI 2020:</b> in adults with CKD 1–5 not on dialysis, a Mediterranean-type diet may improve lipid profiles (2C); more fruit and vegetables may lower body weight, blood pressure and net acid production (2C).',
        '<b>KDIGO 2024 (CKD):</b> encourage a healthy, diverse diet with more plant foods and fewer ultra-processed foods (practice point), with potassium advice individualized.'],
    mon=['Bowel habit and constipation at each visit (constipation also raises potassium).', 'Serum potassium when plant intake rises in CKD 4–5 or on dialysis.'],
    pit=['Fiber advice that ignores potassium: prunes, legumes and some fruits are potassium-rich.',
         'Phosphate- or magnesium-containing laxatives and enemas: avoid in advanced CKD.',
         'Adding fiber without enough fluid where fluid is not restricted causes bloating and constipation.'],
    faq=[('Is psyllium safe in kidney disease?', 'Plain psyllium is usually fine at all stages; ask your team, and take it with enough water unless your fluid is limited.'),
         ('Are prunes good for constipation?', 'They work, but they are high in potassium: not if your potassium is high or you are on dialysis.'),
         ('Does a big salad give enough fiber?', 'Less than you think; legumes, whole grains and vegetables together give more.'),
         ('Which laxatives should I avoid?', 'Phosphate and magnesium products, unless your doctor prescribes them.')],
    teach=['Name three Filipino foods high in fiber and low in potassium.', 'Why should you avoid phosphate enemas?', 'What will you change at breakfast to add fiber?'],
    refs=['IKIZLER', 'KDIGO24', 'RCM_FOOD']),
 'rcm-gout-uric-acid-guide': dict(
    guide='guides/gout-uric-acid', drugs=['allopurinol', 'febuxostat', 'colchicine'], purine=True,
    tools=[('guides/calc-uric-acid', 'Uric acid calculator'), ('drugs/interactions', 'Interaction checker'), ('drugs/med-scheduler', 'Med Scheduler')],
    gl=['<b>ACR 2020:</b> allopurinol is the preferred first-line urate-lowering therapy, including in CKD stage 3 or worse (strong); start at 100 mg a day or less, lower in CKD stage 3 or worse (strong); treat to a serum urate below 6 mg/dL (strong).',
        'Flare prophylaxis (colchicine, NSAIDs, prednisone or prednisolone) for 3–6 months when starting urate-lowering therapy (strong); HLA-B*58:01 testing before allopurinol in people of Southeast Asian descent (conditional).',
        'Asymptomatic hyperuricemia: do not start urate-lowering therapy (conditional); CKD-FIX and PERL (2020) showed no slowing of kidney decline with allopurinol.'],
    mon=['Serum urate every few weeks while titrating, then periodically once at target.',
         'Creatinine and eGFR when starting or titrating; skin rash at every contact on allopurinol.',
         'Blood counts and muscle symptoms on long-term colchicine in CKD.'],
    pit=['NSAIDs for flares in CKD 4–5 or with a RAS blocker plus diuretic.',
         'Colchicine with clarithromycin or other strong CYP3A4 or P-glycoprotein inhibitors in reduced kidney or liver function.',
         'Stopping allopurinol during a flare, or under-dosing it forever at the starting dose.'],
    faq=[('Should I stop allopurinol during a flare?', 'No. Keep taking it at the same dose.'),
         ('Can I still eat monggo?', 'Yes, in normal portions; plant purines have little effect on uric acid.'),
         ('Why did my doctor start such a low dose?', 'Kidney disease raises allopurinol levels; the dose goes up slowly to your target.'),
         ('What pain reliever is safe?', 'Ask your nephrologist; avoid NSAIDs such as mefenamic acid and ibuprofen in kidney disease.')],
    teach=['What uric acid level is your target?', 'Name two drinks that trigger gout.', 'What will you do in the first 24 hours of a flare?'],
    refs=['FITZGERALD', 'KDIGO24', 'DRUGINDEX', 'RCM_FOOD']),
 'rcm-holiday-kidney-syndrome-guide': dict(
    guide='guides/surviving-fiestas-holidays-ckd', drugs=['calcium-polystyrene-sulfonate', 'sevelamer'],
    tools=[('downloads/rcm-holiday-season-ckd-dialysis-diet.pdf', 'Holiday season eating (PDF)'), ('drugs/interactions', 'Interaction checker')],
    gl=['<b>KDIGO 2024 (CKD):</b> sodium below 2 g a day (2C); individualized potassium advice (practice points).',
        '<b>KDIGO 2017 (CKD-MBD):</b> lower high phosphate toward normal (2C); consider additive phosphate (not graded).',
        '<b>Dialysis schedule:</b> in a U.S. cohort, deaths and cardiovascular admissions were higher on the day after the long interdialytic interval (Foley 2011); holiday closures can lengthen it.'],
    mon=['First visit after the holidays: interdialytic weight gain, pre-dialysis blood pressure, potassium and phosphate, missed or shortened sessions.',
         'CKD: creatinine, eGFR and potassium after vomiting, diarrhea, alcohol or NSAID use; glucose in diabetes.'],
    pit=['Assuming the unit’s holiday schedule is known to the patient: confirm it in writing before December.',
         'Over-the-counter pain relievers for “hangover” in CKD.'],
    faq=[('Can I eat lechon?', 'One slice of the meat, no skin and no sarsa, fits most plans.'),
         ('My unit is closed on the 25th. What do I do?', 'Ask now for the rescheduled session; never skip one. If you miss one, contact your unit right away, even if you feel well.'),
         ('Is fruit salad a healthy dessert?', 'It is high in potassium and sugar: 2 kutsara, not a bowl.'),
         ('What if I ate too much?', 'Keep the next meals plain and low in salt; watch for red-flag symptoms.')],
    teach=['Name your three biggest holiday kidney traps.', 'When is your next dialysis session over the holidays?', 'Which symptoms mean the ER now?'],
    refs=['KDIGO24', 'KDIGOMBD', 'FOLEY', 'DRUGINDEX', 'RCM_FOOD']),
 'rcm-lpd-vlpd-diet-plan-ckd': dict(
    guide='guides/ketoanalogue-supplementation', drugs=['essential-amino-acids-ketoanalogues', 'sodium-bicarbonate'],
    tools=[('guides/calc-ketoanalogue-dose', 'Ketoanalogue dose calculator'), ('guides/calc-ketoanalogue-plan-check', 'Ketoanalogue plan check')],
    gl=['<b>KDOQI 2020:</b> in metabolically stable adults with CKD 3–5 not on dialysis, under close clinical supervision, protein restriction to reduce the risk of kidney failure or death (1A): LPD 0.55–0.6 g/kg/day, or VLPD 0.28–0.43 g/kg/day with ketoacid or amino acid analogues to meet needs.',
        'Diabetes with CKD not on dialysis: 0.6–0.8 g/kg/day (opinion). Dialysis: 1.0–1.2 g/kg/day (opinion). Energy 25–35 kcal/kg/day by status (1C).',
        '<b>KDIGO 2024 (CKD):</b> protein 0.8 g/kg/day in adults with CKD G3–G5 (2C); avoid high protein (above 1.3 g/kg/day) in those at risk of progression (practice point).'],
    mon=['Weight, appetite and nutritional assessment at each visit; serum albumin and bicarbonate periodically.',
         'Serum calcium: the ketoanalogue tablets contain calcium; hypercalcemia is listed on the product information.',
         'Urea and eGFR trends; stop or relax the plan if weight or intake falls.'],
    pit=['Prescribing VLPD without dietitian follow-up or enough calories.',
         'Ketoanalogues on a normal protein intake (no benefit) or on dialysis (outside the product indication).',
         'Calcium-based binders or antacids with ketoanalogues without checking calcium.'],
    faq=[('Can I take ketoanalogues and eat normally?', 'No. They work only with the low-protein plan and enough calories.'),
         ('How many tablets?', 'Your doctor sets it; the product information uses 1 tablet per 5 kg of body weight a day, with meals.'),
         ('What if I lose weight?', 'Tell your team: you may need more calories or a different plan.'),
         ('Will this delay dialysis?', 'In stable patients it can lower the risk of kidney failure; it needs close follow-up.')],
    teach=['How much protein is your daily target?', 'When do you take your tablets?', 'Which foods give you calories without protein?'],
    refs=['IKIZLER', 'KDIGO24', 'DRUGINDEX', 'RCM_FOOD']),
 'rcm-meal-prep-fastfood-ckd': dict(
    guide='guides/meal-prep-fastfood-ckd', drugs=['sevelamer', 'calcium-polystyrene-sulfonate'],
    tools=[('drugs/interactions', 'Interaction checker'), ('drugs/med-scheduler', 'Med Scheduler')],
    gl=['<b>KDIGO 2024 (CKD):</b> sodium below 2 g a day (2C); protein 0.8 g/kg/day in CKD G3–G5 (2C); individualized potassium advice (practice points).',
        '<b>KDOQI 2020:</b> medical nutrition therapy from a renal dietitian working with the physician for adults with CKD 1–5D; sodium below 100 mmol (2.3 g) a day (1B).'],
    mon=['Blood pressure, weight, potassium, phosphate and bicarbonate at intervals set by CKD stage or dialysis routine.',
         'Ask what the patient actually eats on workdays: fast food, carinderia, deliveries.'],
    pit=['Generic “low-salt diet” advice without naming the fast-food and carinderia choices patients really make.',
         'Phosphate-enhanced fast-food chicken and processed meats, invisible on menus.'],
    faq=[('Can I eat fast food at all?', 'Yes, with the right order: grilled, no skin, plain rice, water, no gravy.'),
         ('How long does batch-cooked food keep?', 'Follow food-safety advice for refrigerated meals and reheat thoroughly.'),
         ('Is carinderia food safe for kidneys?', 'Choose inihaw or steamed dishes with the sauce on the side and skip the sabaw.'),
         ('Do I take my binder with merienda?', 'If it has protein or phosphorus, ask your doctor; binders work with food.')],
    teach=['Order a kidney-smart fast-food meal for me.', 'What will you cook on Sunday for the week?', 'Which three items will you skip at the carinderia?'],
    refs=['KDIGO24', 'IKIZLER', 'DRUGINDEX', 'RCM_FOOD']),
 'rcm-diabetic-diet-guide': dict(
    guide='guides/filipino-diabetic-diet', drugs=['metformin', 'dapagliflozin', 'empagliflozin', 'linagliptin', 'gliclazide'],
    tools=[('drugs/interactions', 'Interaction checker'), ('drugs/med-scheduler', 'Med Scheduler')],
    gl=['<b>KDIGO 2022 (diabetes in CKD):</b> metformin when eGFR is 30 or more (1B); an SGLT2 inhibitor when eGFR is 20 or more (1A); a GLP-1 receptor agonist if targets are not met (1B).',
        'Individualized HbA1c target from below 6.5% to below 8.0% (1C); protein 0.8 g/kg/day in CKD not on dialysis (2C); sodium below 2 g a day (2C).'],
    mon=['HbA1c twice a year if stable, up to four times a year if not at target or after changes (practice point).',
         'eGFR and urine albumin-to-creatinine ratio at least yearly; more often in higher-risk stages.',
         'Hypoglycemia review at each visit, especially with insulin or sulfonylureas as eGFR falls.'],
    pit=['HbA1c is less reliable in advanced CKD and on dialysis (anemia, ESA, transfusion): use glucose monitoring.',
         'Sulfonylureas in advanced CKD raise hypoglycemia risk.',
         'Metformin continued below eGFR 30 or during acute illness (sick-day rules).'],
    faq=[('Is brown rice better than white rice?', 'It raises sugar more slowly; in advanced CKD it has more potassium and phosphorus. Ask your team.'),
         ('Can I skip meals to lower my sugar?', 'No. It can cause low sugar, especially on insulin or sulfonylureas.'),
         ('Are diabetic sweeteners safe?', 'Small amounts of most are; check labels for potassium or phosphate additives.'),
         ('Why does my doctor not trust my HbA1c?', 'Kidney disease and its treatments can make it read falsely low.')],
    teach=['Build a Filipino plate for your lunch.', 'What do you do if your sugar is low?', 'Which medicine do you stop on a sick day?'],
    refs=['KDIGO22DM', 'KDIGO24', 'DRUGINDEX', 'RCM_FOOD']),
}


def links_html(c):
    items = ['<a href="%s/%s">%s</a>' % (SITE, c['guide'], 'Full guide')]
    items += ['<a href="%s/%s">%s</a>' % (SITE, p, l) for p, l in c.get('tools', [])]
    items += ['<a href="%s/drugs/%s">%s</a>' % (SITE, s, s.replace('-', ' ')) for s in c['drugs']]
    return '<p class="fl-note"><b>Links for clinicians:</b> ' + ' · '.join(items) + '</p>'


def block(slug):
    c = D[slug]
    out = ['<!-- CLIN-DIET-START -->',
           '<h2 class="fl-h">Everyday Filipino food heat map</h2>', HEAT_NOTE, heat_table(c.get('purine', False)),
           '<h2 class="fl-h">Fast-food heat map</h2>', fastfood_table(), '<!-- VA-SLOT:fastfood-better-order.png -->',
           '<h2 class="fl-h">Eating out and family gatherings</h2>', EATOUT,
           '<h2 class="fl-h">Questions people ask</h2>',
           '<div class="fl-call"><div class="ct">FAQ</div>' + ''.join('<p><b>%s</b> %s</p>' % qa for qa in c['faq']) + '</div>',
           '<div class="fl-call good"><div class="ct">Teach-back: say it in your own words</div><ol>'
           + ''.join('<li>%s</li>' % t for t in c['teach']) + '</ol><p>Ask your nurse, dietitian or doctor to check your answers.</p></div>',
           '<div class="fl-pagebreak"></div>',
           '<h2 class="fl-h">For your clinician</h2>',
           '<p class="fl-note">This section is for doctors, nurses and dietitians. Grades are as stated in each guideline.</p>',
           '<div class="fl-call info"><div class="ct">Guideline position</div><ul>' + ''.join('<li>%s</li>' % g for g in c['gl']) + '</ul></div>',
           '<div class="fl-call"><div class="ct">Monitoring</div><ul>' + ''.join('<li>%s</li>' % g for g in c['mon']) + '</ul></div>']
    if c['drugs']:
        out += ['<h3 class="fl-h3">Kidney dosing tiles (Drug Index)</h3>', tiles_table(c['drugs'])]
    out += ['<div class="fl-call mid"><div class="ct">Common pitfalls</div><ul>' + ''.join('<li>%s</li>' % g for g in c['pit']) + '</ul></div>',
            '<div class="fl-call"><div class="ct">When to refer</div><p>%s</p></div>' % COMMON_REFER,
            links_html(c), '<!-- CLIN-DIET-END -->']
    return '\n'.join(out)


def apply(slug):
    p = SRC / (slug + '.html')
    s = p.read_text()
    s = re.sub(r'\n?<!-- CLIN-DIET-START -->.*?<!-- CLIN-DIET-END -->', '', s, flags=re.S)
    s = s.replace('\n</main>', '\n' + block(slug) + '\n</main>', 1)
    s = re.sub(r'\n?<!-- VA-SLOT:va-[^>]*-->', '', s)
    hs = [m.start() for m in re.finditer(r'\n<h2 class="fl-h"', s)]
    if len(hs) >= 2:
        s = s[:hs[1]] + '\n<!-- VA-SLOT:va-%s.png -->' % slug + s[hs[1]:]
    m = re.search(r'(?s)<script type="application/json" id="meta">(.*?)</script>', s)
    meta = json.loads(m.group(1))
    have = ' '.join(meta.get('refs', []))
    for k in D[slug]['refs']:
        r = REFS[k]
        key = re.search(r'doi\.org/([^"<]+)|renalcarematters\.com/(drugs|guides)/', r)
        probe = key.group(1) if key and key.group(1) else re.sub('<[^>]+>', '', r)[:60]
        if probe.lower() not in have.lower():
            meta.setdefault('refs', []).append(r)
    s = s.replace(m.group(1), '\n' + json.dumps(meta, ensure_ascii=False, indent=1) + '\n')
    p.write_text(s)
    print('ok', slug)


if __name__ == '__main__':
    for sl in (sys.argv[1:] or list(D)):
        apply(sl)
