"""One Pot, Two Plates: Cooking for a Family With a Kidney Patient (December 17, 2026; eleven new handouts, pair 3).

One builder for build_familycooking_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: the person who cooks for a household that includes someone with CKD (not on dialysis, on dialysis, or with a
transplant). Core method: cook one pot without salt, take the patient's portion out, then season the family's pot.
Dish-by-dish changes for 12 everyday Filipino dishes, leaching, flavor without salt, sabaw and fluid, portions of
protein, children and older relatives, food safety after a transplant, and a weekly menu planner.
Numbers only from USDA FoodData Central SR Legacy (site food table): patis 1 Tbsp about 1,410 mg sodium, toyo
1 Tbsp about 880 mg, salt 1 tsp about 2,325 mg, bouillon cube about 2,390 mg. No numbers for packaged mixes (labels
vary: read the label). KDIGO 2024 sodium < 2 g/day; the same habit helps family members with high blood pressure.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import url  # noqa: E402

SLUG = 'rcm-family-cooking-kidney-patient'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'FC_USDA': 'U.S. Department of Agriculture, Agricultural Research Service. (2019). <em>FoodData Central: SR Legacy</em> (fish sauce; soy sauce, shoyu; salt, table; bouillon, dry) [Data set; values used in the Renal Care Matters food table]. ' + url('https://fdc.nal.usda.gov/'),
 'FC_WHO': 'World Health Organization. (2023). <em>Sodium reduction</em> [Fact sheet]. ' + url('https://www.who.int/news-room/fact-sheets/detail/salt-reduction'),
}
refs_b.RB.update(R)

DISHES = [
 ('Sinigang', 'Use fresh sampalok (skip kamias: very high in oxalate); skip or halve the mix; gabi and kangkong are higher in potassium', 'Take out before the mix and patis. Leach gabi; more labanos and sitaw. Limit sabaw on dialysis.'),
 ('Tinola', 'Ginger, garlic, onion; season at the end', 'Take out before patis. Sayote or green papaya (leached); skip malunggay and sili leaves if potassium is high.'),
 ('Adobo', 'Vinegar, garlic, bay leaf, pepper; use less toyo', 'Take out after the vinegar simmer, before the toyo goes in; add 1 tsp low-sodium toyo at most if allowed.'),
 ('Nilaga', 'Boil meat; vegetables in last', 'Take out before salt. Repolyo and Baguio beans; leach the potatoes and saba or leave them out.'),
 ('Ginisang monggo', 'Monggo is high in potassium and phosphorus', 'Give ½ cup cooked, not a bowl, if potassium or phosphorus is high; no chicharon or tinapa topping.'),
 ('Pinakbet', 'Bagoong carries most of the salt', 'Take out before the bagoong. Ampalaya, talong, sitaw are fine; leach kalabasa.'),
 ('Paksiw na isda', 'Vinegar and ginger already give flavor', 'Take out before any patis. A good dish for kidney diets.'),
 ('Pritong isda or manok', 'Salt the family portion only', 'Rub with calamansi, garlic and pepper instead of salt. Serve with vinegar dip, not toyo.'),
 ('Torta', 'Egg with talong or giniling', 'Season the patient’s egg mix without salt; ketchup only 1 Tbsp.'),
 ('Pancit', 'Canton noodles and toyo are salty', 'Bihon, sotanghon or plain canton; take out before toyo and patis; more repolyo and carrot.'),
 ('Ginataan dishes', 'Coconut milk is fine; the vegetables decide', 'Choose sitaw, sayote, upo; leach kalabasa and gabi; skip squash flower and dahon ng gabi (laing) if potassium is high.'),
 ('Lugaw and arroz caldo', 'Good soft food', 'No patis in the bowl; garlic and calamansi instead. Counts as fluid on dialysis.'),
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


def builder():
    f = Form('fc')
    m = dict(slug=SLUG,
             title='One Pot, Two Plates: Cooking for a Family With a Kidney Patient',
             doc_title='Cooking for a Family With a Kidney Patient',
             subject='A plain-language guide for the person who cooks for a Filipino household that includes someone with chronic kidney disease, on dialysis or with a kidney transplant: cook one pot, take the patient’s portion out before the salt, then season the family’s pot; changes for twelve everyday dishes; leaching; flavor without salt; sabaw and fluid; protein portions; children and older relatives; food safety after a transplant; and a weekly menu planner.',
             keywords='family cooking kidney disease, kidney diet recipes Filipino, low salt cooking, sinigang, tinola, adobo, leaching vegetables, potassium, sodium, dialysis diet, caregiver, Philippines',
             guide='guides/nutrition-kidney-patients',
             more_guides=[('downloads/rcm-kidney-meal-plans-on-a-budget', 'Kidney Meals on a Budget (handout)'),
                          ('downloads/rcm-household-measures-portion-guide', 'Measuring Portions at Home (handout)'),
                          ('downloads/rcm-potassium-food-guide', 'Potassium food guide (handout)'),
                          ('downloads/rcm-sodium-food-guide', 'Sodium food guide (handout)'),
                          ('downloads/rcm-caring-for-someone-with-kidney-disease', 'Caring for Someone With Kidney Disease (handout)'),
                          ('downloads/rcm-kidney-transplant-first-100-days', 'Transplant: the first 100 days (handout)')],
             tools=[('guides/ckd-recipe-analyzer', 'Recipe Analyzer'), ('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner')],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Family guide · Diet', tag_color='teal', emoji='🍲',
             hero_title='One Pot, Two Plates:<br><em>Cooking for a Family With a Kidney Patient</em>',
             hero_sub='You do not need to cook twice. Cook one pot, take the patient’s share out before the salt, then season the rest.<br><em>Less salt helps the whole family, not only the patient.</em>',
             stats=[('1 Tbsp', 'of patis has about 1,410 mg sodium, most of a day’s 2,000 mg limit'),
                    ('1 cube', 'of bouillon has about 2,390 mg sodium, more than a whole day’s limit'),
                    ('2 minutes', 'is all it takes to scoop out the patient’s portion before seasoning')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'One pot, two plates',
             fig('overview', 'One pot on the stove; a ladle moves a portion into a small bowl before patis is added to the family pot.',
                 '<b>Take out, then season.</b> The patient’s food is the same dish, minus the salt.')
             + steps(['<b>Cook the base</b>: garlic, onion, ginger, vinegar, meat or fish, vegetables. No patis, toyo, salt, bouillon or mix yet.',
                      '<b>Take out the patient’s portion</b> into a small pot or bowl (measure it: see the portion guide).',
                      '<b>Season the family pot</b> as usual, or a little less each week.',
                      '<b>Flavor the patient’s portion</b> with calamansi, vinegar, garlic, pepper, onion leaves or herbs.'], 'teal'),
             divider=False)
    s2 = sec(2, 'Where the salt hides',
             fig('salt', 'A spoon of patis, a spoon of toyo, a teaspoon of salt, a bouillon cube, a sinigang mix packet and instant noodles, each with a salt shaker icon.',
                 '<b>Most of the salt comes from bottles and packets</b>, not from the food itself.')
             + two(box('red', 'Count these (USDA food table)', ul([
                       '1 Tbsp <b>patis</b>: about 1,410 mg sodium.',
                       '1 Tbsp <b>toyo</b>: about 880 mg.',
                       '1 tsp <b>salt</b>: about 2,325 mg.',
                       '1 <b>bouillon cube</b>: about 2,390 mg.',
                       'Kidney limit: <b>less than 2,000 mg a day</b> from everything (KDIGO 2024).'])),
                   box('amber', 'Read the label', ul([
                       'Sinigang, kare-kare and gravy mixes, seasoning granules, oyster sauce, bagoong, tuyo, tinapa, longganisa, tocino, hotdog, corned beef and canned soups are salty; amounts vary by brand.',
                       'Look for “sodium” on the Nutrition Facts box. Compare per serving.',
                       '“Lite salt” or salt substitutes contain <b>potassium</b>: do not use them unless your doctor says so.']))),
             'red')
    s3 = sec(3, 'Twelve everyday dishes',
             p('What changes in the family pot, and what changes on the patient’s plate.')
             + tbl(['Dish', 'Family pot', 'Patient’s plate'], [list(r) for r in DISHES], ['26mm', '58mm', None], small=True),
             'teal')
    s4 = sec(4, 'Potassium: <em>leach it out</em>',
             fig('leach', 'Four steps to leach vegetables: peel, cut small, soak or boil in plenty of water, throw the water away, then cook as usual.',
                 '<b>The water carries the potassium away.</b> Never use that water for sabaw.')
             + two(box('green', 'How to leach (for the patient’s portion)', ul([
                       '<b>Peel</b> and <b>cut small</b> or slice thin.',
                       '<b>Boil</b> in plenty of water (at least 5 times the vegetables) for a few minutes.',
                       '<b>Throw the water away</b>; rinse; then cook as usual.',
                       'Works best for potatoes, gabi, kamote, kalabasa, saba and leafy greens.'])),
                   box('blue', 'Lower-potassium choices', ul([
                       'Sayote, upo, repolyo, pipino, sitaw, Baguio beans, togue, talong.',
                       'Higher: kalabasa, gabi, patatas, saba, malunggay, dahon ng gabi, kamote tops, tomatoes in large amounts.',
                       'Your blood test decides how strict to be: see the Potassium food guide.']))),
             'green')
    s5 = sec(5, 'Flavor without salt',
             two(box('teal', 'Use more', ul([
                       'Garlic, onion, ginger, lemongrass (tanglad), bay leaf (laurel), black pepper.',
                       'Calamansi, vinegar, fresh sampalok (in small amounts).',
                       'Toasted garlic, onion leaves, kinchay.',
                       'Browning: sear fish and meat well before stewing.'])),
                 box('amber', 'Sabaw and fluid', ul([
                       'Sabaw holds the salt and the potassium that cooked out of the vegetables.',
                       '<b>On dialysis</b>: sabaw counts as fluid. Serve a small cup, or none on days with a big weight gain.',
                       'Not on dialysis: enjoy sabaw from the unsalted portion.',
                       'See the How Much Can I Drink? handout.'])))
             + box('green', 'Protein: the right amount, not the most', ul([
                   '<b>Not on dialysis</b>: usually a palm-size piece of fish, chicken or meat per meal, or less if your doctor set a low-protein plan.',
                   '<b>On dialysis</b>: more protein: often a palm-size piece at each meal plus an egg.',
                   'Give the patient their protein first, before the family serves itself, so the right amount is not “used up.”'])),
             'teal')
    s6 = sec(6, 'Everyone at the table',
             two(box('blue', 'Children and older relatives', ul([
                       'Less salt is good for everyone: children get used to it within a few weeks.',
                       'Family members with high blood pressure or diabetes benefit from the same pot.',
                       'Put the patis and toyo bottles away from the table; offer calamansi and vinegar instead.'])),
                 box('red', 'After a kidney transplant', ul([
                       'Cook meat, fish and eggs <b>well done</b>; no kinilaw, raw oysters or soft-boiled eggs.',
                       'Wash hands, boards and knives after raw meat; keep leftovers cold and reheat until steaming.',
                       'Ask the transplant team about <b>suha (pomelo)</b> and grapefruit: they can raise anti-rejection medicine levels.',
                       'See the Transplant: the First 100 Days handout.']))),
             'blue')
    s7 = sec(7, 'My weekly menu',
             p('Plan the family’s ulam for the week; mark the patient’s change for each.')
             + '<div class="nh-lines">' + ''.join(f.line('%s: ulam ___   patient’s change ___' % d) for d in ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')) + '</div>',
             'teal')
    s8 = sec(8, 'Our kitchen rule <em>in four languages</em>',
             lang4('We cook one pot. We take out the patient’s portion before adding patis, toyo, salt or mix. We leach high-potassium vegetables for the patient. We use calamansi, vinegar, garlic and pepper for flavor. We do not use salt substitutes.',
                   'Isang kaldero lang ang niluluto namin. Inihihiwalay namin ang parte ng pasyente bago lagyan ng patis, toyo, asin o mix. Inilalaga muna namin at itinatapon ang tubig ng gulay na mataas sa potassium para sa pasyente. Calamansi, suka, bawang at paminta ang pampalasa namin. Hindi kami gumagamit ng salt substitute.',
                   'Usa ra ka kaldero among lutoon. Ilain namo ang bahin sa pasyente sa dili pa butangan og patis, toyo, asin o mix. Lat-an namo ug ilabay ang tubig sa utanon nga taas og potassium para sa pasyente. Calamansi, suka, ahos ug paminta ang among panimpla. Dili mi mogamit og salt substitute.',
                   'Metung yang kaldero ing lulutuan mi. Ibukud mi ing kayang parti ning pasyenti bayu mi lagyan patis, toyo, asin o mix. Ilaga mi muna at itapun ing danum ning gule a matas ing potassium para king pasyenti. Calamansi, suka, bawang at paminta ing pamagsanting mi. Ali kami gagamit salt substitute.'),
             'teal')
    pages = [('One Pot, Two Plates; Hidden Salt', s1 + s2), ('Twelve Everyday Dishes', s3), ('Leaching and Flavor', s4 + s5),
             ('Everyone at the Table; Weekly Menu', s6 + s7 + s8)]
    return m, pages, [refs_b.RB[k] for k in ('FC_USDA', 'KDIGO24', 'FC_WHO')]


CT.C[SLUG] = dict(
    example=('A composite story: the Villanueva kitchen',
             '<p><i>A composite of several families, with details changed; not real people.</i> Ate Grace, 41, cooks for six in Iloilo, including her father, 70, with CKD stage G4 and high blood pressure.</p>'
             '<ul><li>She cooked separate “no-salt” food for him; he found it tasteless and ate from the family pot anyway. His potassium was 5.9 mmol/L and his BP 162/94.</li>'
             '<li>She switched to one pot: base cooked plain, his bowl scooped out first, then patis for the family. She leached the gabi and kalabasa for him and served calamansi and toasted garlic on the side.</li>'
             '<li>She cut the family’s patis by a third over a month; no one complained.</li>'
             '<li>Two months later his potassium was 4.8 mmol/L and his BP 138/84; her husband’s BP improved too.</li></ul>'),
    faq=[('Do I have to cook two meals?', 'No. Cook one pot and take the patient’s portion out before the salt and seasoning go in.'),
         ('Is low-sodium toyo safe?', 'It has less sodium but still a lot; use a teaspoon, not a pour. Avoid salt substitutes, which contain potassium.'),
         ('Does leaching remove all the potassium?', 'No, it lowers it. Portion size still matters.'),
         ('What about MSG?', 'MSG contains sodium too. Use less, and count it with the other seasonings.'),
         ('The patient misses the taste. What can I do?', 'Taste buds adjust in a few weeks. Use sour, garlic, ginger and pepper; let them add one measured teaspoon of a sauce they love.')],
    clin=[('Method and sources', [
            'Sodium values from USDA FoodData Central SR Legacy (site food table): patis 7,851 mg/100 g, toyo 5,493 mg/100 g, salt 38,758 mg/100 g, bouillon cube 23,875 mg/100 g; no values for packaged mixes (brand labels vary).',
            'KDIGO 2024: sodium &lt; 2 g/day in CKD; WHO: &lt; 2 g/day for adults.',
            'Leaching steps follow the site Potassium food guide; no percent reduction is claimed here.']),
          ('Practical points', [
            'Ask who cooks; teach that person, not only the patient.',
            'Salt substitutes (KCl) are a hyperkalemia risk in CKD and with RAAS blockers.',
            'Transplant recipients: food-safety rules and pomelo/grapefruit interaction with calcineurin inhibitors.'])],
    links=[('downloads/rcm-potassium-food-guide', 'Potassium food guide'), ('guides/ckd-recipe-analyzer', 'Recipe Analyzer')],
    qr=('guides/ckd-recipe-analyzer', 'Check your recipe in the Recipe Analyzer'),
    refs=[])
