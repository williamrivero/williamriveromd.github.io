"""Carinderia Pocket Guide: What to Point At (December 17, 2026; eleven new handouts, pair 2).

One builder for build_carinderia_handout.py (no clinical_b pages on purpose: a short pocket card, like the catheter
card). Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: ordering at a carinderia or turo-turo with kidney disease: four ordering rules, a green/yellow/red dish list,
phrases to say, portions by hand, on-dialysis vs not-on-dialysis notes. Dish colors are rated from their usual
ingredients (salt and seasoning, broth, coconut milk, processed or cured meat, organ meat and blood, high-potassium
vegetables and legumes), NOT from measured dish values: no public Philippine table of cooked carinderia dishes is open
(FNRI PhilFCT needs an account). No peso prices: there is no public, citable carinderia price survey (Dr. Rivero's
rule: only verifiable data). Portions and condiment sodium link to the household-measures handout (same USDA table).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import sec, box, ul, p, two, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import refs_b  # noqa: E402

SLUG = 'rcm-carinderia-pocket-guide'
ROOT = Path(__file__).resolve().parents[3]


def fig(name, alt, cap):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def tbl(head, rows, widths=None, cls=None):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    return '<table class="nh-tbl" style="font-size:9pt">%s%s</table>' % ('<tr>%s</tr>' % th, body)


def builder():
    m = dict(slug=SLUG,
             title='Carinderia Pocket Guide: What to Point At',
             doc_title='Carinderia Pocket Guide',
             subject='A pocket guide for Filipinos with kidney disease eating at a carinderia or turo-turo: four ordering rules, a green, yellow and red list of common dishes, phrases to say to the server, portions by hand, and notes for people on dialysis and for people with diabetes.',
             keywords='carinderia, turo-turo, eating out, kidney diet, CKD, dialysis, salt, sodium, potassium, sabaw, ulam, Filipino food, Philippines',
             guide='guides/meal-prep-fastfood-ckd',
             more_guides=[('downloads/rcm-household-measures-portion-guide', 'Measuring portions at home (handout)'),
                          ('downloads/rcm-meal-prep-fastfood-ckd', 'Meal prep and fast food (handout)'),
                          ('downloads/rcm-sodium-food-guide', 'Sodium food guide (handout)'),
                          ('downloads/rcm-potassium-food-guide', 'Potassium food guide (handout)')],
             tools=[('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner')],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Pocket guide · Eating out', tag_color='teal', emoji='🍛',
             hero_title='Carinderia Pocket Guide:<br><em>What to Point At</em>',
             hero_sub='Eating out is part of life. Point at the right tray, say the right words, and keep your kidney plan.<br><em>Fold it and keep it in your wallet or bag.</em>',
             stats=[('Walang sabaw', 'the broth carries most of the salt and potassium of a soup dish'),
                    ('1 palm', 'of fish, chicken or meat per meal is a good start; your plan may differ'),
                    ('0 sawsawan', 'skip the patis, toyo and bagoong dip: 1 tablespoon of patis has about 1,410 mg sodium')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]
    m['tools'] = [x for x in m['tools'] if exists(x[0])]

    s1 = sec(1, 'Four rules <em>at the counter</em>',
             two(box('teal', 'Order this way', ul([
                     '<b>One protein ulam and one vegetable ulam</b>, not two meat dishes.',
                     '<b>Walang sabaw</b>: ask for the solid pieces without the broth or sauce.',
                     '<b>Rice by your plan</b>: one fist is about one cup. Ask for half rice if your plan says so.',
                     '<b>No sawsawan</b>: skip the patis, toyo and bagoong dip. Drink water, not soft drinks.'])),
                 box('amber', 'How the colors were chosen', ul([
                     'Dishes are rated by their <b>usual ingredients</b>: salt and seasoning, broth, coconut milk, cured or processed meat, organ meat and blood, and high-potassium vegetables and beans.',
                     'Each carinderia cooks differently, and no public table of cooked carinderia dishes exists, so treat the colors as a guide, not a lab result.',
                     'Your own limits come from your doctor or dietitian.']))),
             'teal', divider=False)
    s2 = sec(2, 'Green, yellow, red',
             fig('trays', 'A turo-turo counter with trays marked green, yellow and red: grilled fish, boiled egg and sauteed sayote in green; adobo and menudo in yellow; sinigang broth, dinuguan and processed meats in red.',
                 '<b>Point at the green trays first.</b>')
             + tbl(['', 'Dishes', 'Why'], [
                   ['<b style="color:#1f7a4d">GREEN</b><br>most days', 'Inihaw or prito na isda (fresh, not daing); nilagang itlog; tinolang manok, pieces only; ginisang sayote, upo or patola; chopsuey, small serving of sauce; pritong manok without the breading',
                    'Fresh fish, chicken or egg; low-potassium vegetables; little added sauce'],
                   ['<b style="color:#b7791f">YELLOW</b><br>small serving, no sauce', 'Adobo; afritada, menudo, mechado (go easy on the potato); pancit bihon; lumpiang sariwa; tortang talong; ginataang gulay',
                    'Toyo or tomato sauce adds salt; potato, coconut milk and some vegetables add potassium'],
                   ['<b style="color:#c0392b">RED</b><br>rarely', 'Sinigang, bulalo and other sabaw; dinuguan; kare-kare with bagoong; binagoongan; laing; ginisang monggo; longganisa, tocino, hotdog, tapa, corned beef; tuyo and daing; pancit canton; chicharon; halo-halo',
                    'Broth, bagoong, cured meat, organ meat and blood, coconut milk with taro leaves, beans: high in salt, potassium or phosphorus'],
               ], ['24mm', None, '52mm']),
             'green')
    s3 = sec(3, 'What to say',
             two(box('teal', 'Phrases for the server', ul([
                     '“<b>Walang sabaw po.</b>” (No broth, please.)',
                     '“<b>Kalahating kanin lang po.</b>” (Just half a rice, please.)',
                     '“<b>Huwag na pong lagyan ng sarsa.</b>” (No sauce on top, please.)',
                     '“<b>Ano po ang sahog nito?</b>” (What is in this dish?)',
                     '“<b>Tubig na lang po.</b>” (Just water, please.)'])),
                 box('blue', 'Portions by hand', ul([
                     '<b>Palm</b> (no fingers), as thick as your little finger: one serving of fish, chicken or meat.',
                     '<b>Fist</b>: about 1 cup of rice or vegetables.',
                     '<b>Thumb</b>: about 1 tablespoon; <b>fingertip</b>: about 1 teaspoon.',
                     'Measure at home once to train your eye (see the Measuring Portions handout).']))),
             'teal')
    s4 = sec(4, 'Notes for <em>your situation</em>',
             two(box('blue', 'Not on dialysis', ul([
                     'Your plan may keep protein moderate: <b>one palm-size piece</b> per meal is often enough.',
                     'Fill up with rice (as your plan allows) and green-list vegetables.',
                     'Skip red-list dishes most days; they add salt, potassium and phosphorus.'])),
                 box('amber', 'On dialysis', ul([
                     'You need <b>more protein</b>: a palm-size piece of fish, chicken or egg at every meal.',
                     '<b>Broth and soup count as fluid</b>; walang sabaw helps you stay within your fluid limit.',
                     'Take your phosphate binder with the meal, as prescribed.'])))
             + two(box('green', 'If you also have diabetes', ul([
                       'Half rice plus one more vegetable ulam.',
                       'No soft drinks, sweet juice or halo-halo.'])),
                   box('red', 'Ate a red dish?', ul([
                       'Do not panic. Make the next meals lower in salt.',
                       'On dialysis: watch your weight before the next session.',
                       'Muscle weakness or a slow or uneven heartbeat: go to the emergency room (potassium can be high).']))),
             'amber')
    pages = [('Rules and Colors', s1 + s2), ('What to Say; Your Situation', s3 + s4)]
    return m, pages, [refs_b.RB[k] for k in ('KDIGO24',)]
