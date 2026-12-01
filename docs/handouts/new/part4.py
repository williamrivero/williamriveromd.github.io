"""Holiday season eating for kidney patients (CKD not on dialysis, and dialysis), December 1, 2026.

Food grades come only from values already published on renalcarematters.com food guides
(Philippine Food Composition Tables / USDA FoodData Central, cited there) or are qualitative,
with the basis stated in the Basis column. No fixed fluid, potassium or phosphorus allowance:
the team's own numbers are written in by the reader.
"""
from common import Form, sec, box, ul, ol, p, two, steps, card, cardrow
from refs import refs

# grade, number shown (or ''), per food: (food, portion, Na, K, P, fluid, basis)
# basis: S = value from the renalcarematters.com food guides; otherwise a short qualitative reason.
MAINS = [
    ('Lechon, meat (no skin)', '1 slice (about 100 g)', ('M', '390 mg'), ('M', '290 mg'), ('M', ''), ('L', ''), 'S; phosphorus: meat'),
    ('Lechon skin (crackling)', 'a few pieces (30 g)', ('H', '500 mg'), ('L', '100 mg'), ('M', ''), ('L', ''), 'S'),
    ('Lechon sauce (sarsa)', '2 kutsara', ('H', ''), ('L', ''), ('M', ''), ('L', ''), 'liver-based, salted'),
    ('Hamon (Christmas ham)', '2 thin slices', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'cured with salt; cured meats often carry phosphate additives'),
    ('Queso de bola', '1 thin slice', ('H', ''), ('L', ''), ('H', ''), ('L', ''), 'aged salted cheese; S (cheese, phosphorus)'),
    ('Embutido or morcon', '1 slice', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'made with hotdog, ham, sausage or cheese'),
    ('Kaldereta, menudo, afritada', '1 sandok (about ½ tasa)', ('H', ''), ('H', ''), ('M', ''), ('M', ''), 'tomato sauce, potato, carrot, liver spread; sauce counts as fluid'),
    ('Pancit (bihon or canton)', '1 tasa', ('H', '1,200 mg'), ('L', '180 mg'), ('M', ''), ('L', ''), 'S; toyo, patis, cubes'),
    ('Filipino-style spaghetti', '1 tasa', ('H', ''), ('M', ''), ('H', ''), ('L', ''), 'tomato sauce, hotdog, cheese'),
    ('Macaroni salad', '½ tasa', ('M', ''), ('L', ''), ('M', ''), ('L', ''), 'mayonnaise, ham, cheese'),
    ('Plain white rice', '1 tasa', ('L', '0 mg'), ('L', '55 mg'), ('L', '68 mg'), ('L', ''), 'S'),
    ('Pandesal', '1 piece', ('M', '160 mg'), ('L', ''), ('L', '40 mg'), ('L', ''), 'S'),
    ('Bagoong alamang', '2 kutsara', ('H', '2,400 mg'), ('L', '80 mg'), ('H', ''), ('L', ''), 'S'),
    ('Patis', '1 kutsara', ('H', '1,190 mg'), ('L', ''), ('L', ''), ('L', ''), 'S'),
    ('Toyo (soy sauce)', '1 kutsara', ('H', '920 mg'), ('L', ''), ('L', ''), ('L', ''), 'S'),
]
SWEETS = [
    ('Leche flan', '1 slice', ('L', ''), ('L', ''), ('M', ''), ('L', ''), 'egg yolks and milk; very sweet'),
    ('Fruit salad (condensed milk or cream)', '½ tasa', ('L', '60 mg'), ('H', '400+ mg'), ('M', ''), ('M', ''), 'S; milk; syrup'),
    ('Buko pandan', '½ tasa', ('L', '50 mg'), ('H', '350 mg'), ('M', ''), ('M', ''), 'S; milk'),
    ('Bibingka', '1 piece', ('M', ''), ('L', ''), ('M', ''), ('L', ''), 'salted egg and cheese topping'),
    ('Puto bumbong', '1 serving', ('L', ''), ('L', ''), ('L', ''), ('L', ''), 'rice-based; small coconut and sugar topping'),
    ('Suman or other kakanin', '1 piece', ('L', ''), ('M', ''), ('L', ''), ('L', ''), 'rice and coconut milk'),
    ('Ube halaya', '2 kutsara', ('L', ''), ('M', ''), ('M', ''), ('L', ''), 'ube root crop, milk'),
    ('Castañas (roasted chestnuts)', '5 to 6 pieces', ('L', ''), ('H', ''), ('M', ''), ('L', ''), 'nuts are potassium-rich'),
    ('Grapes', '½ tasa', ('L', ''), ('M', '140 mg'), ('L', ''), ('L', ''), 'S'),
    ('Apple', '1 small', ('L', ''), ('M', '150 mg'), ('L', ''), ('L', ''), 'S'),
    ('Pineapple', '½ tasa', ('L', ''), ('M', '120 mg'), ('L', ''), ('L', ''), 'S'),
    ('Canned fruit in juice, drained', '½ tasa', ('L', ''), ('L', '80 mg'), ('L', ''), ('L', ''), 'S'),
    ('Ponkan, dalandan, orange', '1 piece', ('L', ''), ('M', ''), ('L', ''), ('M', ''), 'citrus; juicy'),
    ('Mango (ripe)', '1 medium', ('L', ''), ('H', '320 mg'), ('L', ''), ('L', ''), 'S'),
    ('Watermelon (pakwan)', '2 slices', ('L', ''), ('H', '320 mg'), ('L', ''), ('H', ''), 'S; mostly water'),
    ('Melon', '½ tasa', ('L', ''), ('H', '270 mg'), ('L', ''), ('M', ''), 'S'),
]
DRINKS = [
    ('Softdrinks (cola)', '1 can (330 mL)', ('L', ''), ('L', ''), ('H', '40–50 mg'), ('H', ''), 'S: phosphate additive, almost all absorbed'),
    ('Fruit juice', '1 tasa', ('L', ''), ('H', '300 mg'), ('L', ''), ('H', ''), 'S (calamansi juice); a drink'),
    ('Buko water', '1 tasa', ('L', '10 mg'), ('H', '600 mg'), ('L', ''), ('H', ''), 'S'),
    ('Beer', '1 bottle (330 mL)', ('L', '25 mg'), ('L', '90 mg'), ('L', ''), ('H', ''), 'S; alcohol'),
    ('3-in-1 coffee', '1 sachet in 1 tasa', ('L', ''), ('L', ''), ('M', ''), ('M', ''), 'creamers may carry phosphate additives'),
    ('Tsokolate or hot chocolate', '1 tasa', ('L', ''), ('H', ''), ('M', ''), ('M', ''), 'cocoa and milk'),
]
WORD = {'H': 'High', 'M': 'Moderate', 'L': 'Low'}


def chip(g):
    lv, num = g
    return '<td class="hx %s">%s%s</td>' % (lv.lower(), WORD[lv], ('<br><span class="hn">%s</span>' % num) if num else '')


def heat(rows, title):
    head = ('<table class="nh-heat"><tr><th class="f">%s</th><th class="por">Portion</th><th>Sodium</th>'
            '<th>Potassium</th><th>Phosphorus</th><th>Fluid</th><th class="b">Basis</th></tr>' % title)
    body = ''.join('<tr><td class="f">%s</td><td class="por">%s</td>%s%s%s%s<td class="b">%s</td></tr>'
                   % (f, por, chip(na), chip(k), chip(ph), chip(fl), b) for f, por, na, k, ph, fl, b in rows)
    return head + body + '</table>'


KEY = ('<div class="nh-small"><b>How to read it:</b> <span class="hk h">High</span> eat rarely and in a small portion, '
       '<span class="hk m">Moderate</span> one small portion, <span class="hk l">Low</span> usually fine within your plan. '
       '<b>Basis S</b> = an approximate value per portion from the renalcarematters.com food guides, which draw on the Philippine Food '
       'Composition Tables (FNRI) and USDA FoodData Central. Other grades are qualitative, for the reason given. Recipes and brands vary: '
       'treat every grade as a guide, not a lab value. <b>Fluid</b> means the food is a drink, a soup or sauce, or mostly water: '
       'on dialysis, it counts toward your fluid limit.</div>')


def holiday_diet():
    f = Form('hol')
    m = dict(slug='wgmr-holiday-season-ckd-dialysis-diet',
             title='Holiday Season Eating for Kidney Patients: CKD and Dialysis',
             doc_title='Holiday Season Eating: CKD and Dialysis',
             subject='A two-track holiday food guide for Filipinos with chronic kidney disease (not on dialysis) and on hemodialysis or peritoneal dialysis, from Simbang Gabi to Noche Buena, Media Noche and the January handaan: a heat map of holiday food, plate building, fluid and potassium safety, eating out, saying no politely, checklists, red flags and a clinician box.',
             keywords='Noche Buena, Media Noche, Christmas, New Year, handaan, Simbang Gabi, lechon, hamon, queso de bola, fruit salad, potassium, sodium, phosphorus, fluid, CKD, hemodialysis, peritoneal dialysis, Filipino food',
             guide='guides/surviving-fiestas-holidays-ckd',
             more_guides=[('downloads/wgmr-holiday-kidney-syndrome-guide.pdf', 'Holiday Kidney Syndrome handout (PDF)'),
                          ('guides/potassium-hyperkalemia-ckd', 'Potassium and hyperkalemia'),
                          ('guides/sodium-salt-reduction-ckd', 'Sodium and salt'),
                          ('guides/phosphorus-ckd', 'Phosphorus')],
             tools=[('downloads/wgmr-sick-day-medicine-card.pdf', 'Sick-day medicine card (PDF)'),
                    ('downloads/wgmr-hyperkalemia-filipino-food-swaps.pdf', 'High potassium food swaps (PDF)'),
                    ('downloads/wgmr-fluid-weight-log-dialysis.pdf', 'Fluid and weight log (PDF)'),
                    ('guides/calc-potassium-load', 'Potassium load calculator'),
                    ('drugs/interactions', 'Interaction checker')],
             tag='Patient guide · Holiday food', tag_color='red', emoji='🎄',
             hero_title='Holiday Season Eating<br>for <em>Kidney Patients</em>',
             hero_sub='From Simbang Gabi to Noche Buena, Media Noche and the January handaan.<br>'
                      'Two tracks: <em>CKD, not on dialysis</em> and <em>on dialysis</em> (hemodialysis or peritoneal dialysis).',
             stats=[('2 tracks', 'CKD not on dialysis · On dialysis'), ('37 foods', 'graded for salt, potassium, phosphorus, fluid'),
                    ('0 skipped', 'dialysis sessions, all season'), ('Write-in', 'your team’s own limits')])

    tracks = two(
        box('teal trk-ckd', 'CKD, not on dialysis',
            ul(['<b>Salt is the big one.</b> Holiday food is salty: it raises blood pressure and swelling.',
                'Limit potassium or phosphorus <b>only if your team has told you to</b>. Many people with CKD do not need to.',
                '<b>No NSAID pain relievers</b> for headache or “hangover” (ibuprofen, mefenamic acid, naproxen).',
                'Diabetes: desserts and juices raise blood sugar fast. Check it as your team advises.'])),
        box('blue trk-hd', 'On dialysis (hemodialysis or PD)',
            ul(['<b>Never skip or shorten a session.</b> Confirm the holiday schedule with your unit now.',
                '<b>Fluid</b> includes soup, sabaw, juice, softdrinks, beer, coffee, fruit salad and watermelon.',
                '<b>Potassium</b> traps: fruit salad, buko, mango, kaldereta potatoes, tsokolate.',
                '<b>Phosphorus</b> traps: hamon, queso de bola, embutido, softdrinks. Take binders with the meal as prescribed.'])))
    page1 = (
        sec(1, 'Two tracks: find <em>yours</em>', tracks
            + p('This handout lists Filipino holiday food and how it affects salt (sodium), potassium, phosphorus and fluid. '
                'It does not set your limits: <b>your kidney team does</b>, from your blood tests and your treatment. Write their numbers in the boxes on page 5.'), divider=False)
        + sec(2, 'The holiday kidney traps, <em>in one look</em>', ul([
            '<b>Salt:</b> lechon sarsa, hamon, queso de bola, pancit, bagoong, patis, toyo. Salt makes you thirsty, so it also drives fluid gain.',
            '<b>Potassium:</b> fruit salad, buko pandan, buko water, mango, watermelon, melon, castañas, kaldereta and menudo with potatoes.',
            '<b>Phosphorus:</b> processed and cured meat, cheese, softdrinks, and creamers with phosphate additives (look for “phos” on the label).',
            '<b>Fluid:</b> every drink plus soups, sauces, gelatin desserts and very watery fruit.',
            '<b>Schedule:</b> long weekends and unit closures stretch the time between dialysis sessions.'], cols2=False), 'red')
    )

    page2 = (sec(3, 'Holiday food heat map · <em>main dishes, rice and sauces</em>', KEY + heat(MAINS, 'Main dishes and sauces'), 'amber', divider=False))
    page3 = (sec(4, 'Holiday food heat map · <em>desserts, fruit and drinks</em>',
                 heat(SWEETS, 'Desserts and fruit') + heat(DRINKS, 'Drinks')
                 + p('<b>The 12 round fruits for Media Noche:</b> buy them for the table, but eat a few lower-potassium ones (apple, grapes in a small portion, pineapple, pear, canned fruit drained). Leave melon, watermelon and many oranges for the display.', 'nh-small'),
                 'amber', divider=False))

    plate = two(
        box('teal', 'Build your Noche Buena or Media Noche plate', steps([
            '<b>Start with plain rice</b>, a normal portion (1 tasa), not fried rice or spaghetti as your base.',
            '<b>One protein portion</b>: 1 slice of lechon meat (skip the skin) <b>or</b> grilled fish or chicken. Not three kinds.',
            '<b>A small taste</b> of one salty or processed dish: 1 thin slice of hamon <b>or</b> embutido <b>or</b> queso de bola.',
            '<b>Vegetables</b>: lower-potassium ones (sayote, upo, repolyo, pipino), boiled and drained if your team limits potassium.',
            '<b>One dessert</b>, small: a slice of leche flan or 1 piece of puto bumbong rather than a bowl of fruit salad.',
            '<b>Drink</b>: water in a small cup, counted if you are on dialysis.'])),
        box('green', 'Smart swaps and portion moves', ul([
            'Sarsa on the side; dip, don’t pour.',
            'Kaldereta or menudo: take the meat, leave the potatoes and most of the sauce.',
            'Pancit: half a tasa, no extra toyo or calamansi-patis.',
            'Spaghetti: skip the extra hotdog and grated cheese.',
            'Fruit salad: 2 kutsara instead of a bowl, or a few pieces of drained canned fruit.',
            'Softdrinks: water, or a small cup of calamansi in water if your potassium is fine.',
            'Use a <b>small plate</b>, eat slowly, and go back only for vegetables.',
            '<b>Plan the next meal lower</b>: if lunch was salty, keep dinner plain.'])))
    twoplates = ('<table class="nh-tbl"><tr><th style="width:30mm">On the plate</th><th class="trkc">CKD, not on dialysis</th><th class="trkd">On dialysis</th></tr>'
        '<tr><td class="lbl">Rice</td><td>1 tasa plain rice</td><td>1 tasa plain rice</td></tr>'
        '<tr class="alt"><td class="lbl">Protein</td><td>1 slice lechon meat <b>or</b> grilled fish; the portion your team advises</td><td>1 to 2 slices lechon meat or chicken: dialysis needs more protein, but no skin and no sarsa</td></tr>'
        '<tr><td class="lbl">Salty or processed</td><td>1 thin slice hamon or queso de bola, or none</td><td>1 thin slice at most: also high in phosphorus; binder with the meal</td></tr>'
        '<tr class="alt"><td class="lbl">Vegetables</td><td>Generous, any kind unless potassium is limited</td><td>Lower-potassium ones, boiled and drained</td></tr>'
        '<tr><td class="lbl">Dessert</td><td>1 small piece; less if you have diabetes</td><td>Leche flan slice or puto bumbong; fruit salad 2 kutsara</td></tr>'
        '<tr class="alt"><td class="lbl">Drink</td><td>Water; skip softdrinks and juice</td><td>Small cup of water, counted in your fluid</td></tr></table>')
    page4 = (sec(5, 'Plate building for <em>Noche Buena and Media Noche</em>', plate
                 + box('amber', 'A typical handaan sinigang or nilaga',
                       'Enjoy the meat and a few vegetables, but <b>skip most of the sabaw</b>: it carries salt, the potassium that leached out of the vegetables, and fluid. '
                       'Season with calamansi, ginger and garlic instead of extra patis.')
                 + '<div class="nh-bh" style="margin-top:2mm">The same table, two plates</div>' + twoplates, divider=False))

    write = ('<table class="nh-tbl"><tr><th>My limits from my kidney team</th><th style="width:62mm">Write in</th></tr>'
             '<tr><td>Fluid a day (dialysis), including soups and fruit</td><td>%s</td></tr>'
             '<tr class="alt"><td>Weight gain between sessions my team wants me under</td><td>%s</td></tr>'
             '<tr><td>Potassium: do I need to limit it? Latest potassium and date</td><td>%s</td></tr>'
             '<tr class="alt"><td>Phosphate binder: name, how many with each meal or snack</td><td>%s</td></tr>'
             '<tr><td>My holiday dialysis schedule (dates, times, unit)</td><td>%s</td></tr>'
             '<tr class="alt"><td>Blood pressure target (CKD) and sugar target (diabetes)</td><td>%s</td></tr></table>'
             % tuple(f.i('w') for _ in range(6)))
    days = ['Dec 23', 'Dec 24', 'Dec 25', 'Dec 26', 'Dec 30', 'Dec 31', 'Jan 1', 'Jan 2']
    hlog = ('<table class="nh-tbl log"><tr><th style="width:20mm">Date</th><th>Dialysis or PD done?</th><th>Morning weight</th><th>Blood pressure</th><th>Notes (party, symptoms)</th></tr>'
            + ''.join('<tr><td class="lbl">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (d, f.i('d'), f.i('w'), f.i('b'), f.i('n')) for d in days) + '</table>')
    page5 = (
        sec(6, 'On dialysis: <em>fluid, potassium, phosphorus and schedule</em>', two(
            ul(['<b>Confirm your Christmas and New Year schedule</b> with your unit now. Units often move sessions around holidays.',
                '<b>Never skip or shorten a session</b>, even on the 24th or 31st. In a large study, deaths and heart admissions were highest after the longest gap between sessions.',
                'Over a long weekend, <b>be strictest on the day before dialysis</b>: little salt, little fluid, no high-potassium food.',
                'Weigh yourself each morning; write it in your fluid and weight log.']),
            ul(['<b>Fluid:</b> salt makes you thirsty. Less salt is the easiest way to drink less. Use small cups; suck ice or a frozen grape if allowed.',
                '<b>Binders</b> work only with food: take them with the meal or merienda as prescribed. At a long handaan, ask your doctor how to time them.',
                '<b>PD:</b> keep exchanges on time; do not skip one to attend a party. Report a cloudy bag or belly pain the same day.',
                '<b>Potassium:</b> some medicines also raise it; never stop one on your own.'])), 'blue', divider=False)
        + sec(7, 'My limits <em>(write in)</em>', write, 'blue')
        + sec(8, 'Holiday week log', hlog, 'teal')
    )
    page6 = (
        sec(9, 'CKD, not on dialysis: <em>salt, blood pressure, pain relievers</em>', two(
            ul(['<b>Salt:</b> the holiday menu can reach several days’ worth of salt in one meal. Keep sarsa, bagoong, patis and toyo off the plate.',
                '<b>Blood pressure:</b> keep taking your medicines on time, including on party days. Check your blood pressure if you have a monitor.',
                '<b>Swelling or fast weight gain</b> after the holidays: call your doctor.']),
            ul(['<b>“Sakit ng ulo” or hangover:</b> <b>no NSAIDs</b> (ibuprofen, mefenamic acid, naproxen, diclofenac). Ask your doctor which pain reliever is safe for you.',
                '<b>Alcohol:</b> ask your doctor if any is safe for you; it also adds fluid and can raise blood pressure and sugar.',
                '<b>Diabetes:</b> keep desserts small and check your sugar as advised. Do not skip meals to “save room”, especially on insulin or sulfonylureas.',
                '<b>Vomiting, diarrhea or not eating:</b> follow your sick-day medicine card and call your doctor.'])), 'teal', divider=False)
        + sec(10, 'Eating out, deliveries and family gatherings', two(
            ul(['<b>Turo-turo or carinderia:</b> choose the dish first, then ask for the sauce on the side. Prefer inihaw or steamed over prito, sinigang meat without sabaw.',
                '<b>Fast-food chains:</b> grilled chicken without skin, plain rice, water. Skip gravy, soup, fries and the extra sauce packets.',
                '<b>Buffets and handaan:</b> walk around the table first, then choose 3 or 4 things. Small plate, one round.',
                '<b>Delivery apps:</b> order one meal to share, ask for “less sauce, no extra patis or toyo”, and take half the rice.']),
            ul(['<b>Drinks:</b> carry your own small water bottle; say no to refills of softdrinks and juice.',
                '<b>Split a meal</b> with someone, or take half home.',
                '<b>If you overdid it:</b> keep the next meals plain and low in salt. On dialysis, watch for the red flags on the next page and do not wait for your next session if you have them.'])), 'green')
    )
    scripts = ('<table class="nh-tbl"><tr><th style="width:52%">When Tita says…</th><th>You can say (Taglish)</th></tr>'
               '<tr><td>“Kain ka pa! Konti lang ’yan.”</td><td>“Salamat po, Tita! Busog na po ako. Bawal po sa kidney ko ang marami.”</td></tr>'
               '<tr class="alt"><td>“Tikman mo ’tong fruit salad ko.”</td><td>“Isang kutsara lang po, ang sarap! Mataas po kasi sa potassium para sa akin.”</td></tr>'
               '<tr><td>“Isang baso lang ng softdrinks.”</td><td>“Tubig na lang po, may limit po ako sa iinumin dahil sa dialysis.”</td></tr>'
               '<tr class="alt"><td>“Hindi ka na kumakain ng lechon?”</td><td>“Kumakain po, isang slice lang, walang balat at walang sarsa.”</td></tr>'
               '<tr><td>“Mag-uwi ka ng handa.”</td><td>“Salamat po! Konti lang po, para sa bukas na tanghalian.”</td></tr></table>')
    page7 = (
        sec(11, 'Saying no politely <em>to Tita</em>', scripts
            + __import__('part5').fig_block('A kind “no, thank you”', 'Smile, thank the host, and keep a glass of water in your hand.', 'handout-holiday-saying-no-to-tita',
                                            'At a Filipino Christmas table, a man smiles and raises his hand to politely decline a second serving of fruit salad from his aunt, saying “Salamat po, Tita! Busog na po ako.”')
            + p('Tell one family member your plan before the party, so someone can back you up. Bring a dish you can eat, such as grilled fish or a vegetable dish without bagoong.', 'nh-small'), 'purple', divider=False)
        + sec(12, 'Before and after the holidays', two(
            box('teal', 'Pre-holiday checklist', f.chklist([
                'Holiday dialysis schedule confirmed with the unit, in writing',
                'Medicines and binders refilled to last past January 6',
                'PD supplies delivered before the holidays',
                'Recent labs done, or the next lab date set',
                'Fluid and weight log and this handout on the refrigerator',
                'Family told about my food and fluid plan',
                'Emergency numbers and the nearest dialysis unit saved'])),
            box('green', 'Post-holiday reset', f.chklist([
                'Back to my usual meals: plain rice, fresh food, little salt',
                'Leftover hamon, queso de bola and fruit salad given away or frozen',
                'Weight and blood pressure checked and written down',
                'First labs after the holidays done as scheduled',
                'Questions written down for my next clinic visit',
                'Any missed session, NSAID or new medicine reported to my team']))), 'teal')
    )
    flags = two(
        box('amber', 'Call your doctor or unit today if', ul([
            'Your weight is up much more than your team allows, or your legs or face are more swollen',
            'You are passing much less urine than usual (CKD)',
            'Vomiting, diarrhea or you cannot keep food or medicines down',
            'Your blood pressure or sugar is much higher than usual',
            'You missed a dialysis session or PD exchange for any reason'])),
        box('red', 'Go to the ER now (call 911) if', ul([
            'Shortness of breath, or you cannot lie flat',
            'Chest pain or pressure',
            'New muscle weakness, a very slow, pounding or irregular heartbeat (possible high potassium)',
            'Fainting, confusion or unusual sleepiness',
            'Very little or no urine with swelling or breathlessness'])))
    clin = box('navy', 'For your clinician', ul([
        '<b>Guideline basis.</b> KDIGO 2024 CKD: dietary sodium below 2 g a day for people with CKD (2C); potassium advice individualized to serum potassium and its causes, rather than blanket restriction (practice point); avoid prolonged NSAID use; the NSAID plus RAS blocker plus diuretic combination is associated with acute kidney injury (Lapi 2013). KDIGO 2021: systolic blood pressure below 120 mm Hg when tolerated (1B). KDOQI 2020: individualized nutrition counseling by a renal dietitian. KDIGO 2017 CKD-MBD: lower high phosphate toward normal; limit additive phosphate.',
        '<b>Dialysis schedule.</b> In a U.S. hemodialysis cohort (Foley 2011), mortality and cardiovascular admissions were higher on the day after the long interdialytic interval; holiday closures can lengthen it. We found no peer-reviewed study of a post-holiday surge in Philippine admissions, so none is quoted.',
        '<b>First post-holiday visit.</b> Interdialytic weight gains and pre-dialysis blood pressure; pre-dialysis potassium and phosphate; missed or shortened sessions and PD exchanges; glucose control in diabetes; in CKD, creatinine, eGFR and potassium if there was vomiting, diarrhea, alcohol or NSAID use; new over-the-counter or herbal products (Drug Index and Interaction checker).',
        '<b>Before the season.</b> Confirm the unit’s holiday schedule, refill binders and potassium-lowering therapy, and write each patient’s own fluid, potassium and binder plan into page 5.']))
    page8 = (sec(13, 'Red flags: <em>call or go now</em>', flags, 'amber', divider=False) + clin)

    def wallet(lang):
        if lang == 'en':
            return card('<div class="band red">MY HOLIDAY KIDNEY RULES</div><ul>'
                        '<li>Never skip or shorten dialysis</li><li>Sarsa on the side; skip the sabaw</li>'
                        '<li>One slice, no skin; small plate, one round</li><li>Water in a small cup; no softdrinks</li>'
                        '<li>Fruit salad: 2 kutsara only</li><li>No NSAIDs for headache</li>'
                        '<li>Short of breath, chest pain, weak or racing heart: ER now</li></ul>'
                        '<div class="cf">renalcarematters.com · Holiday Season Eating</div>', 'fold-l')
        return card('<div class="band red">PANUNTUNAN KO SA HANDAAN</div><ul>'
                    '<li>Huwag lumiban o paikliin ang dialysis</li><li>Sarsa sa gilid; huwag nang higupin ang sabaw</li>'
                    '<li>Isang slice, walang balat; maliit na plato, isang balik lang</li><li>Tubig sa maliit na baso; walang softdrinks</li>'
                    '<li>Fruit salad: 2 kutsara lang</li><li>Walang NSAID para sa sakit ng ulo</li>'
                    '<li>Hirap huminga, sakit sa dibdib, mahina o mabilis ang tibok: ER agad</li></ul>'
                    '<div class="cf">renalcarematters.com · Holiday Season Eating</div>', 'fold-r')
    page9 = sec(14, 'Wallet tips card <em>(English and Tagalog)</em>',
                '<div class="nh-cutnote">Cut out, fold and keep it in your wallet or on your phone case during the season.</div>'
                + cardrow(wallet('en'), wallet('tl'), fold=True), divider=False)
    m['figure'] = dict(file='handout-holiday-plate-two-tracks.png', plain_title='The Holiday Plate, Two Ways',
                       title='The Holiday Plate, <em>Two Ways</em>', sub='CKD not on dialysis, and on dialysis: the same Noche Buena table, two smart plates.',
                       alt='Two plates from the same Noche Buena table: one for CKD not on dialysis, one for dialysis, with portions and swaps labeled',
                       cap='Portions are examples. Your kidney team sets your own limits.')
    pages = [('Two Tracks and the Holiday Traps', page1), ('Heat Map: Main Dishes and Sauces', page2),
             ('Heat Map: Desserts, Fruit and Drinks', page3), ('Plate Building for Noche Buena and Media Noche', page4),
             ('On Dialysis: Fluid, Potassium, Phosphorus, Schedule', page5), ('CKD Track and Eating Out', page6),
             ('Saying No Politely; Before and After', page7), ('Red Flags and For Your Clinician', page8),
             ('Wallet Tips Card', page9)]
    import part5
    pages = part5.wire(m, pages, m['slug'], part5.HOLSEASON, 15, everyday=False, clinician=False, eatout=False)
    return m, pages, refs('KDIGO24', 'KDIGOBP', 'IKIZLER', 'KDIGOMBD', 'KDIGO22DM', 'FOLEY', 'LAPI', 'RCM_HOL', 'RCM_K', 'RCM_NA', 'RCM_P')
