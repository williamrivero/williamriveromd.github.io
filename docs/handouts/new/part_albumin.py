"""Low Albumin on Dialysis: What It Means and What Helps (December 11, 2026; Dr. Rivero asked: "handout for dialysis
patient with low albumin").

One builder for build_albumin_handout.py, plus its clinical-usefulness content and references, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when this module is imported. Kept unpublished (data/handouts.json
published:false, tile only in NEW-TILES.md) until Dr. Rivero signs off.

Scope: why albumin runs low on dialysis (inflammation more than intake), what the number does and does not mean, the
protein and energy targets, protein without the phosphate trap, potassium-aware choices, eating on dialysis days and
oral nutrition supplements, when to call the team, a weekly tracker and questions to ask. General eating after starting
dialysis stays in rcm-dialysis-not-a-free-pass; phosphorus and potassium food lists stay in their own handouts. This
handout links to them rather than repeating them.

Facts and where they were checked (December 11, 2026):
- KDOQI 2020 nutrition guideline (Ikizler et al., 2020): protein 1.0-1.2 g/kg/day in metabolically stable HD (1C) and
  PD (opinion); energy 25-35 kcal/kg/day; serum albumin may be used as a nutrition marker in HD, interpreted with
  inflammation in mind; 7-point SGA for nutrition status; ONS for at least 3 months when diet alone does not meet needs
  in those at risk of or with PEW (2D); serum bicarbonate kept at 24-26 mmol/L (opinion).
- ISRNM PEW criteria (Fouque et al., 2008): albumin < 3.8 g/dL (bromocresol green) is one criterion, with BMI < 23,
  unintended weight loss 5% in 3 months or 10% in 6 months, low muscle mass, intake < 0.8 g/kg protein or
  < 25 kcal/kg energy. PEW prevalence 28-54% on dialysis (Carrero et al., 2018).
- Inflammation (CRP) explains more of the variation in albumin than protein intake, and lowers albumin synthesis
  (Kaysen et al., 2002, HEMO study cohort).
- 6.1-8.0 g amino acids lost per HD session (Ikizler et al., 1994). PD: about 5-15 g of protein a day into the PD fluid,
  more with peritonitis (KDOQI 2020 rationale; Kistler et al., 2018 ISRNM consensus).
- Lower albumin is one of the strongest predictors of death in HD (Lowrie and Lew, 1990).
- Eating during HD is reasonable for most stable patients, watching for low blood pressure and choking (Kistler et al.,
  2018).
- Albumin infusions are not a nutrition treatment: no guideline recommends them to raise a low albumin in stable
  dialysis patients; albumin half-life is about 3 weeks, so diet changes show slowly.
- Nepro (Abbott) is sold in the Philippines (Watsons PH listing, checked December 11, 2026).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-low-albumin-dialysis'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'ALB_IKIZLER20': 'Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., Campbell, K. L., Carrero, J.-J., Chan, W., Fouque, D., Friedman, A. N., Ghaddar, S., Goldstein-Fuchs, D. J., Kaysen, G. A., Kopple, J. D., Teta, D., Wang, A. Y.-M., &amp; Cuppari, L. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <em>American Journal of Kidney Diseases</em>, <em>76</em>(3, Suppl. 1), S1–S107. ' + doi('10.1053/j.ajkd.2020.05.006'),
 'ALB_FOUQUE08': 'Fouque, D., Kalantar-Zadeh, K., Kopple, J., Cano, N., Chauveau, P., Cuppari, L., Franch, H., Guarnieri, G., Ikizler, T. A., Kaysen, G., Lindholm, B., Massy, Z., Mitch, W., Pineda, E., Stenvinkel, P., Treviño-Becerra, A., &amp; Wanner, C. (2008). A proposed nomenclature and diagnostic criteria for protein-energy wasting in acute and chronic kidney disease. <em>Kidney International</em>, <em>73</em>(4), 391–398. ' + doi('10.1038/sj.ki.5002585'),
 'ALB_KAYSEN02': 'Kaysen, G. A., Dubin, J. A., Müller, H.-G., Rosales, L., Levin, N. W., Mitch, W. E., &amp; HEMO Study Group. (2002). Relationships among inflammation nutrition and physiologic mechanisms establishing albumin levels in hemodialysis patients. <em>Kidney International</em>, <em>61</em>(6), 2240–2249. ' + doi('10.1046/j.1523-1755.2002.00076.x'),
 'ALB_LOWRIE90': 'Lowrie, E. G., &amp; Lew, N. L. (1990). Death risk in hemodialysis patients: The predictive value of commonly measured variables and an evaluation of death rate differences between facilities. <em>American Journal of Kidney Diseases</em>, <em>15</em>(5), 458–482. ' + doi('10.1016/S0272-6386(12)70364-5'),
 'ALB_KISTLER18': 'Kistler, B. M., Benner, D., Burrowes, J. D., Campbell, K. L., Fouque, D., Garibotto, G., Kopple, J. D., Kovesdy, C. P., Rhee, C. M., Steiber, A., Stenvinkel, P., ter Wee, P., Teta, D., Wang, A. Y. M., &amp; Kalantar-Zadeh, K. (2018). Eating during hemodialysis treatment: A consensus statement from the International Society of Renal Nutrition and Metabolism. <em>Journal of Renal Nutrition</em>, <em>28</em>(1), 4–12. ' + doi('10.1053/j.jrn.2017.10.003'),
}
refs_b.RB.update(R)
for _k in ('FP_IKIZLER94', 'FP_CARRERO18'):  # shared with the Free Pass handout when it is imported; else define here
    if _k not in refs_b.RB:
        refs_b.RB[_k] = {
            'FP_IKIZLER94': 'Ikizler, T. A., Flakoll, P. J., Parker, R. A., &amp; Hakim, R. M. (1994). Amino acid and albumin losses during hemodialysis. <em>Kidney International</em>, <em>46</em>(3), 830–837. ' + doi('10.1038/ki.1994.339'),
            'FP_CARRERO18': 'Carrero, J. J., Thomas, F., Nagy, K., Arogundade, F., Avesani, C. M., Chan, M., Chmielewski, M., Cordeiro, A. C., Espinosa-Cuevas, A., Fiaccadori, E., Guebre-Egziabher, F., Hand, R. K., Hung, A. M., Ikizler, T. A., Johansson, L. R., Kalantar-Zadeh, K., Karupaiah, T., Lindholm, B., Marckmann, P., … Kovesdy, C. P. (2018). Global prevalence of protein-energy wasting in kidney disease: A meta-analysis of contemporary observational studies from the International Society of Renal Nutrition and Metabolism. <em>Journal of Renal Nutrition</em>, <em>28</em>(6), 380–392. ' + doi('10.1053/j.jrn.2018.08.006'),
        }[_k]


def fig(name, alt, cap):
    """A full-width picture block (1536 x 1024 art at 164 mm); floats as one block in the reflow."""
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def builder():
    f = Form('al')
    m = dict(slug=SLUG,
             title='Low Albumin on Dialysis: What It Means and What Helps',
             doc_title='Low Albumin on Dialysis',
             subject='A plain-language guide for Filipino patients on hemodialysis or peritoneal dialysis, and their families, about a low blood albumin: what albumin is, why it runs low on dialysis (inflammation and infection more often than food alone, protein lost into dialysis or PD fluid, extra water, acid build-up, too little dialysis, teeth, stomach and mood), what the number does and does not mean, protein 1.0 to 1.2 g per kg and energy 25 to 35 kcal per kg (KDOQI 2020), protein without the phosphate trap, potassium-aware choices, eating on dialysis days and oral nutrition supplements, why albumin drips are not the fix, when to call the team, a weekly tracker and questions to ask.',
             keywords='low albumin, hypoalbuminemia, dialysis, hemodialysis, peritoneal dialysis, protein-energy wasting, malnutrition, inflammation, CRP, protein intake, egg white, fish, chicken, phosphorus, phosphate binder, potassium, oral nutrition supplement, Nepro, intradialytic meal, KDOQI 2020, Philippines',
             guide='guides/eating-on-dialysis',
             more_guides=[('guides/dialysis-not-a-free-pass', 'Dialysis is not a free pass'),
                          ('guides/nutrition-kidney-patients', 'Nutrition for kidney patients'),
                          ('guides/phosphorus-ckd', 'Phosphorus in CKD'),
                          ('clinical-reasoning/hemodialysis-wasting-filipino-plate', 'Renal Rounds case: wasting on a Filipino plate'),
                          ('downloads/rcm-dialysis-not-a-free-pass', 'Dialysis Is Not a Free Pass (handout)'),
                          ('downloads/rcm-phosphorus-food-guide', 'Phosphorus food guide (handout)'),
                          ('downloads/rcm-potassium-food-guide', 'Potassium food guide (handout)'),
                          ('downloads/rcm-hyperkalemia-filipino-food-swaps', 'Filipino food swaps for high potassium (handout)')],
             tools=[('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner'),
                    ('guides/calc-nutrition-screening', 'Malnutrition screening (SGA, MIS)'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter')],
             reviewed='December 11, 2026', reviewed_iso='2026-12-11',
             tag='Patient guide · Dialysis and food', tag_color='green', emoji='🥚',
             hero_title='Low Albumin<br><em>on Dialysis</em>',
             hero_sub='What the number really means, why eating more is only part of the answer, and what you and your team can do.<br><em>Bring this handout to your next visit.</em>',
             stats=[('1.0–1.2 g', 'protein per kg body weight a day on dialysis (KDOQI 2020)'),
                    ('3 weeks', 'about how long albumin takes to turn over, so changes show slowly'),
                    ('1 in 3', 'about this many people on dialysis have protein-energy wasting')])

    s1 = sec(1, 'What albumin <em>is</em>',
             p('<b>Albumin</b> is the main protein in your blood. Your liver makes about 10 to 15 grams of it every day. It keeps water inside the blood vessels, carries medicines and hormones, and is a rough sign of how well your body is fed and how much <b>inflammation</b> (the body fighting something) is going on.')
             + two(box('teal', 'Reading your number', ul([
                       'Your lab may report it in <b>g/dL</b> (for example 3.4) or <b>g/L</b> (34). They mean the same thing.',
                       'Many dialysis units aim for about <b>3.8 to 4.0 g/dL (38 to 40 g/L) or higher</b>. Ask your team for your unit’s target, because labs use different methods.',
                       'One low result is a <b>signal</b>. The <b>trend</b> over months matters more.'])),
                   box('amber', 'Why your team cares', ul([
                       'People on dialysis with low albumin are more likely to be admitted to the hospital and to die early (Lowrie and Lew, 1990).',
                       'It is often the first lab sign of <b>protein-energy wasting</b>: losing muscle and body stores.',
                       'It is a <b>warning light</b>, not the engine. The job is to find out why it is on.']))),
             divider=False)
    s2 = sec(2, 'What it does <em>and does not</em> mean',
             two(box('green', 'Low albumin CAN mean', ul([
                     'You are not eating enough protein or calories.',
                     'Your body is fighting an <b>infection</b> or <b>inflammation</b> somewhere.',
                     'You are losing protein into the dialysis or PD fluid.',
                     'You are carrying <b>extra water</b>, which dilutes the blood.'])),
                 box('red', 'Low albumin does NOT mean', ul([
                     'That you are lazy or “not trying”. Most often it is not about willpower.',
                     'That you need an <b>albumin drip</b>. Albumin infusions do not feed you and do not fix the cause; the number drops again within weeks.',
                     'That more food alone will fix it. If inflammation is the cause, it must be found and treated too.']))),
             'amber')
    page1 = (fig('overview', 'Overview: what albumin is, why it runs low on dialysis, protein and energy targets, protein without phosphorus, dialysis-day eating, and when to call the team.',
                 '<b>Low albumin at a glance.</b> Each panel is explained in the sections that follow.')
             + s1 + s2)

    why = ('<table class="nh-tbl"><tr><th style="width:44mm">Why albumin runs low</th><th>What happens</th><th style="width:54mm">What your team may check or do</th></tr>'
           '<tr><td class="lbl">Inflammation and infection (the most common)</td><td>When the body is fighting something, the liver makes <b>less</b> albumin and breaks it down faster, even if you eat well.</td><td>CRP blood test; check the catheter, fistula, feet, teeth, gums and lungs</td></tr>'
           '<tr class="alt"><td class="lbl">Not eating enough</td><td>Poor appetite, nausea, food that tastes like metal, fear of eating, money, or nobody to cook.</td><td>Diet history, weight trend, dietitian, a supplement</td></tr>'
           '<tr><td class="lbl">Losses into dialysis fluid</td><td>Each hemodialysis session washes out about 6 to 8 g of protein building blocks. PD fluid carries out about 5 to 15 g of protein every day, more during peritonitis.</td><td>Extra protein on dialysis days; check for peritonitis in PD</td></tr>'
           '<tr class="alt"><td class="lbl">Extra water in the body</td><td>Swelling and high weight gains dilute the blood, so albumin reads lower.</td><td>Dry weight review, fluid and salt plan</td></tr>'
           '<tr><td class="lbl">Acid build-up</td><td>Too much acid in the blood breaks down muscle and protein.</td><td>Bicarbonate (CO<sub>2</sub>) level, kept about 24 to 26</td></tr>'
           '<tr class="alt"><td class="lbl">Too little dialysis</td><td>Toxins that are not cleared kill the appetite.</td><td>Kt/V, missed or shortened sessions, catheter flow</td></tr>'
           '<tr><td class="lbl">Teeth, stomach and mood</td><td>Loose dentures, painful gums, slow stomach (diabetes), constipation, and sadness all cut intake.</td><td>Dental check, medicines for nausea or bowels, ask about mood</td></tr>'
           '<tr class="alt"><td class="lbl">Liver disease or protein in the urine</td><td>Less albumin made, or more lost in the urine before kidney function is gone.</td><td>Liver tests, urine protein</td></tr></table>')
    s3 = sec(3, 'Why it runs low <em>on dialysis</em>',
             p('Albumin is usually low for <b>more than one reason at once</b>. In a large U.S. dialysis study, signs of inflammation explained more of the low albumin than food intake did (Kaysen et al., 2002). That is why your team looks for a hidden infection before simply telling you to eat more.')
             + why, 'blue', divider=False)
    s4 = sec(4, 'Your <em>targets</em>',
             two(box('green', 'Protein: 1.0 to 1.2 g per kg a day', ul([
                     'This is the KDOQI 2020 guideline for adults on hemodialysis and PD. <b>More</b> than before dialysis, not less.',
                     'For a <b>60 kg</b> adult: about <b>60 to 72 g</b> of protein a day.',
                     'Roughly: <b>1 egg</b> = 6 g · <b>1 egg white</b> = 4 g · a <b>palm-size</b> piece of fish or chicken = about 20 g · a palm-size piece of tokwa (about 100 g) = about 12 g.',
                     'Spread it over <b>3 meals and a snack</b>; the body uses protein better in portions.'])),
                 box('teal', 'Energy: 25 to 35 kcal per kg a day', ul([
                     'For 60 kg: about <b>1,500 to 2,100 kcal</b> a day. Your dietitian picks the number by your age, activity and weight goal.',
                     'Without enough calories, the body <b>burns protein for fuel</b> instead of building with it.',
                     'Rice, pandesal, bihon and sotanghon, cooking oil and kakanin (if your sugar allows) are good energy helpers.',
                     'Losing weight without trying (about 2 kg in a month, or 5% in 3 months) is a warning sign.'])))
             + p('Your own numbers are in the plan on the last page. The <b>Nutrition Calculator &amp; Meal Planner</b> on renalcarematters.com builds a week of Filipino meals for your weight.', 'nh-small'),
             'green')
    page2 = (s3 + fig('why-low', 'Eight reasons albumin runs low on dialysis, with inflammation and infection the largest.',
                      '<b>Many reasons, often together.</b> Inflammation and infection are the most common, so they are checked first.')
             + s4 + fig('protein-plate', 'A Filipino dialysis-day plate: rice, a palm-size piece of fish, an egg, and low-potassium vegetables, with protein grams for each.',
                        '<b>Your plate.</b> A palm-size protein at each meal, plus an egg or egg whites, gets most adults close to their goal.'))

    best = ('<table class="nh-tbl"><tr><th style="width:42mm">Choose often</th><th>Why</th><th style="width:44mm">Limit</th></tr>'
            '<tr><td class="lbl">Egg white</td><td>Almost pure protein with very little phosphorus or potassium. Two whites in a torta or lugaw add about 7 g of protein.</td><td>Many whole yolks a day</td></tr>'
            '<tr class="alt"><td class="lbl">Fresh fish: galunggong, tilapia, bangus, tulingan</td><td>High-quality protein, home-cooked without salty sauce.</td><td>Tuyo, daing, tinapa, canned sardines in sauce</td></tr>'
            '<tr><td class="lbl">Chicken, home-cooked pork or beef</td><td>Good protein. Boil, grill or stew with little salt.</td><td>Hotdog, longganisa, tocino, ham, corned beef, luncheon meat</td></tr>'
            '<tr class="alt"><td class="lbl">Tokwa (tofu)</td><td>Affordable plant protein; moderate phosphorus that the body absorbs less of.</td><td>Large servings of mongo or other beans if your potassium is high</td></tr>'
            '<tr><td class="lbl">Rice, pandesal, noodles</td><td>Energy so protein can build muscle.</td><td>Softdrinks, powdered drinks, processed cheese, milk powder</td></tr></table>')
    s5 = sec(5, 'Protein without the <em>phosphate trap</em>',
             p('Most protein foods also carry phosphorus. The trick is to pick protein with <b>less phosphorus per gram</b>, and to avoid <b>phosphate additives</b> (“phos” on the label), which the gut absorbs almost completely.')
             + best
             + box('blue', 'Your phosphate binder makes protein possible', ul([
                 'Take it <b>with</b> the meal or snack that has protein, not before bed and not on an empty stomach.',
                 'More protein on dialysis days may need a binder with the snack too. Ask your doctor.',
                 'Do not cut protein to fix a high phosphorus. Cut the processed food and fix the binder timing first.'])),
             'teal', divider=False)
    s6 = sec(6, 'Watch the <em>potassium</em> too',
             two(ul([
                 'Protein foods are fine for potassium in normal portions. The big potassium loads come from <b>fruit, vegetables, beans, coconut water and salt substitutes</b>.',
                 'Lower-potassium vegetables: sayote, upo, pipino, repolyo, togue, string beans. Slice and boil, then throw the water away.']),
                 ul([
                 'Go easy on: saging, buko juice, kamote and gabi, malunggay in large amounts, avocado, dried fruit, and “low-sodium” salt.',
                 'Never eat <b>balimbing</b> (star fruit) or kamias: they can be poisonous on dialysis.',
                 'The Potassium Food Guide and Filipino Food Swaps handouts have the full lists.'])),
             'amber')
    budget = ('<table class="nh-tbl"><tr><th style="width:46mm">Food (one protein portion)</th><th style="width:20mm">Protein</th><th style="width:22mm">Phosphorus</th><th style="width:22mm">Potassium</th><th>Budget and kitchen tip</th></tr>'
              '<tr><td class="lbl">2 egg whites</td><td>about 7 g</td><td>very low</td><td>low</td><td>Cheapest clean protein. Keep the yolks for family members, or use 1 whole egg plus 2 whites.</td></tr>'
              '<tr class="alt"><td class="lbl">1 whole egg</td><td>about 6 g</td><td>medium</td><td>low</td><td>Fine daily; boiled, torta or in lugaw.</td></tr>'
              '<tr><td class="lbl">Galunggong, tilapia or bangus, palm-size</td><td>about 20 g</td><td>medium</td><td>medium</td><td>Buy fresh at the palengke and freeze in portions; sinigang with sayote, not gabi.</td></tr>'
              '<tr class="alt"><td class="lbl">Chicken (breast, thigh or leg), palm-size</td><td>about 20–25 g</td><td>medium</td><td>medium</td><td>Tinola with sayote or upo; skip the extra patis.</td></tr>'
              '<tr><td class="lbl">Lean pork or beef cooked at home, palm-size</td><td>about 20–25 g</td><td>medium</td><td>medium</td><td>Giniling is soft for weak teeth; season with garlic, onion, calamansi.</td></tr>'
              '<tr class="alt"><td class="lbl">Tokwa, palm-size (about 100 g)</td><td>about 12 g</td><td>medium (less absorbed)</td><td>medium</td><td>Tokwa’t baboy with less toyo; a cheap way to stretch meat.</td></tr>'
              '<tr><td class="lbl">Canned tuna in water, ½ small can, rinsed</td><td>about 15 g</td><td>medium</td><td>low</td><td>Rinse to remove salt; avoid “spicy” and sauced flavors.</td></tr>'
              '<tr class="alt"><td class="lbl">Dialysis formula, 1 bottle</td><td>about 19 g</td><td>low</td><td>low</td><td>Prescribed supplement; counts toward your fluid limit.</td></tr>'
              '<tr><td class="lbl">Hotdog, longganisa, tocino, corned beef</td><td>low for the salt</td><td>high (additives)</td><td>medium</td><td>Expensive protein for the kidneys: salt and phosphate additives. Rarely.</td></tr></table>'
              + p('Protein amounts are rounded from food tables and vary with size and cooking. Levels compare foods with each other; your blood tests decide how much you can have.', 'nh-small'))
    s5b = sec(7, 'Affordable protein, <em>Filipino style</em>', budget, 'green')
    week = ('<table class="nh-tbl"><tr><th style="width:24mm">Meal</th><th>Dialysis day (for example Mon, Wed, Fri)</th><th>Non-dialysis day</th></tr>'
            '<tr><td class="lbl">Breakfast</td><td>Garlic rice (with little salt), egg-white torta with onion, coffee within your fluid limit</td><td>Pandesal with 1 boiled egg; small apple or pear</td></tr>'
            '<tr class="alt"><td class="lbl">During or after dialysis</td><td>Chicken pandesal or dialysis formula early in the session; binder if prescribed</td><td>(no session)</td></tr>'
            '<tr><td class="lbl">Lunch</td><td>Rice, fried galunggong (palm-size), ginisang sayote</td><td>Rice, tinolang manok with upo, a little sabaw</td></tr>'
            '<tr class="alt"><td class="lbl">Snack</td><td>Bihon guisado with chicken strips</td><td>Puto or kutsinta (if sugar allows), or crackers</td></tr>'
            '<tr><td class="lbl">Dinner</td><td>Rice, pork giniling with string beans</td><td>Rice, tokwa’t baboy with less toyo, boiled repolyo</td></tr>'
            '<tr class="alt"><td class="lbl">Protein portions</td><td><b>about 5</b> (about 80 g for a 60–70 kg adult)</td><td><b>about 4</b> (about 65 g)</td></tr></table>'
            + p('A sample only. Your dietitian adjusts portions, rice, fruit and fluid to your weight, sugar, potassium and phosphorus. Take your binder with every protein meal.', 'nh-small'))
    s7b = sec(9, 'A sample <em>day</em>', week, 'teal')
    page3 = (s5 + fig('phos-smart', 'Protein foods sorted by phosphorus: egg white, fresh fish and chicken to choose often; processed meats, cheese and softdrinks to limit; binder taken with the meal.',
                      '<b>Smart protein.</b> Same protein, much less phosphorus: choose fresh, home-cooked food and take the binder with it.')
             + s6 + s5b)

    dday = ('<table class="nh-tbl"><tr><th style="width:36mm">When</th><th>What to eat</th></tr>'
            '<tr><td class="lbl">Before you leave</td><td>A real breakfast: rice or pandesal with egg or egg-white torta. Do not come to dialysis hungry.</td></tr>'
            '<tr class="alt"><td class="lbl">During the session</td><td>If your unit allows and your blood pressure is stable: a small protein snack (egg-white sandwich, chicken pandesal) or your supplement in the <b>first hour</b>. Stop if you feel dizzy or sleepy.</td></tr>'
            '<tr><td class="lbl">Right after</td><td>A protein meal within about an hour. Your levels are lowest now, so this is your best meal of the day.</td></tr>'
            '<tr class="alt"><td class="lbl">Non-dialysis days</td><td>Protein at each meal, low salt, fluid within your limit.</td></tr></table>')
    ons = box('green', 'Oral nutrition supplements (ONS)', ul([
        'If food alone does not reach your goal, your team may prescribe a <b>dialysis formula</b> (for example <b>Nepro</b>, sold in Philippine drugstores) once or twice a day, usually for <b>at least 3 months</b> (KDOQI 2020).',
        'Dialysis formulas are lower in potassium, phosphorus and water than regular milk drinks. Ordinary milk or diabetic formulas may not be right; <b>ask first</b>.',
        'Count the drink as part of your <b>fluid</b> limit, and take your binder with it if your doctor says so.',
        'If you cannot afford it every day, use it on dialysis days and ask about PhilHealth, Malasakit Center or your LGU for help.']))
    tips = box('teal', 'When appetite is poor', ul([
        'Small meals every 3 to 4 hours; eat the protein <b>first</b>.',
        'Metal taste: try calamansi, ginger, garlic, onion, or a cold dish; rinse the mouth before eating.',
        'Loose dentures or painful gums: soft protein such as lugaw with egg, sinabawang isda (strained), or giniling.',
        'Nausea, vomiting or constipation for more than a few days: tell your team. It may be the dialysis dose or a medicine.',
        'Feeling sad or not caring about food: say so. Low mood is common on dialysis and can be treated.']))
    s7 = sec(8, 'Eating on <em>dialysis days</em>', dday + two(ons, tips), 'green', divider=False)
    s8a = sec(10, 'Low albumin and <em>low blood pressure</em> on dialysis',
             p('Albumin holds water inside the blood vessels. During dialysis, the machine pulls water out of the <b>blood</b>, and the body refills the blood from the tissues. With a low albumin, that <b>refill is slower</b>, so your blood pressure can drop, you cramp or feel faint, and the team cannot remove fluid safely.')
             + two(box('amber', 'Signs to report', ul([
                     'Dizziness, yawning, cramps or blurred vision during dialysis.',
                     'A low blood pressure <b>before</b> the session even starts.',
                     'Feeling washed out for hours after dialysis.',
                     'A <b>low urea and creatinine</b> on your lab sheet. On dialysis this is not always good news: it can mean you are eating too little and losing muscle.'])),
                   box('teal', 'What your team may change', ul([
                       '<b>Re-check your dry weight.</b> Losing muscle and fat changes your true dry weight. If your pressure drops while your lungs are clear and your legs are not swollen, the target may be set too low and need raising.',
                       '<b>Blood pressure pills on dialysis mornings:</b> some people should take them after the session, not before. Never change this on your own; ask.',
                       '<b>The dialysis bath:</b> if your potassium before dialysis is already on the low side, the team may use a bath with more potassium.',
                       '<b>Eating well is treatment.</b> As intake and albumin improve, dialysis usually gets easier.']))),
             'amber', divider=False)
    s8 = sec(11, 'What your <em>team</em> will do', ul([
        '<b>Look for inflammation:</b> CRP, the access or catheter, feet, teeth and gums, and any hidden infection.',
        '<b>Check the dialysis dose (Kt/V)</b> and make sure sessions are not missed or shortened.',
        '<b>Correct acid build-up</b> with a bicarbonate tablet if your CO<sub>2</sub> is low.',
        '<b>Review your dry weight</b>: extra water makes albumin read lower.',
        '<b>Screen your nutrition</b> with a short questionnaire and exam (SGA or MIS) and refer you to a renal dietitian.',
        '<b>Recheck albumin in 1 to 3 months.</b> It changes slowly; weight, appetite and strength often improve first.']), 'blue')
    page4 = (s7 + fig('dialysis-day', 'A dialysis-day timeline: breakfast before leaving, a small protein snack or supplement early in the session, a protein meal right after, and protein at each meal on other days.',
                      '<b>Your dialysis day.</b> Never arrive hungry, and make the meal after dialysis your best of the day.')
             + s7b + s8a + fig('refill', 'How albumin holds water in the blood: during dialysis water is pulled from the blood and refilled from the tissues; with low albumin the refill is slow and blood pressure drops.',
                         '<b>Why low albumin makes dialysis harder.</b> Albumin pulls water back into the blood while the machine removes it.')
             + s8)

    s9 = sec(12, 'When to <em>call your team</em>',
             two(box('red', 'Call or tell the dialysis nurse soon', ul([
                     'You lose about <b>2 kg or more</b> in a month without trying, or your clothes feel loose.',
                     'You have eaten <b>less than half</b> your usual meals for a week.',
                     'Vomiting, diarrhea or constipation for more than 3 days.',
                     'Mouth sores, toothache or dentures that do not fit.'])),
                 box('red', 'Go the same day', ul([
                     '<b>Fever or chills</b>, especially during or after dialysis, or redness or pus at the access or catheter.',
                     'Cloudy PD fluid or belly pain (PD).',
                     'New shortness of breath or swelling that is getting worse.',
                     'Confusion or too weak to stand.']))),
             'red', divider=False)
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    track = ('<table class="nh-tbl"><tr><th style="width:24mm">Day</th><th>Weight (kg)</th><th>Appetite: good, fair, poor</th>'
             '<th>Protein portions (palms + eggs)</th><th>Supplement taken</th><th>Binder with meals</th></tr>'
             + ''.join('<tr%s><td class="lbl">%s</td>%s</tr>' % (' class="alt"' if k % 2 else '', d,
                                                               ''.join('<td>%s</td>' % f.i('t') for _ in range(5)))
                       for k, d in enumerate(days)) + '</table>'
             + p('Aim for about <b>3 to 4 protein portions</b> a day (a palm-size piece of fish, chicken or meat, or 2 eggs, counts as one). Bring this page to your next visit.', 'nh-small'))
    s10 = sec(13, 'My <em>weekly tracker</em>', track, 'teal')
    trend = ('<table class="nh-tbl"><tr><th style="width:24mm">Month</th><th>Albumin</th><th>Dry weight / weight after dialysis</th><th>CRP</th><th>Bicarbonate</th><th>Kt/V</th><th>Phosphorus</th><th>Potassium</th></tr>'
             + ''.join('<tr%s><td>%s</td>%s</tr>' % (' class="alt"' if k % 2 else '', f.i('m'), ''.join('<td>%s</td>' % f.i('v') for _ in range(7)))
                       for k in range(12)) + '</table>'
             + p('Copy these from your monthly dialysis labs. Ask your nurse to circle the ones that are off target. A rising albumin with a steady weight is the goal; a falling one is a reason to ask “why?” at your next visit.', 'nh-small'))
    s10b = sec(14, 'My <em>monthly lab log</em>', trend, 'blue')
    plan = ('<table class="nh-tbl"><tr><th style="width:62mm">My numbers and plan</th><th>Written with my team</th></tr>'
            + ''.join('<tr%s><td class="lbl">%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', lab, f.i('pl'))
                      for k, lab in enumerate(['My albumin today and its date (g/dL or g/L)', 'My albumin target', 'My CRP, bicarbonate and Kt/V',
                                               'My dry weight / my usual weight', 'My protein goal (grams a day)', 'My energy goal (kcal a day)',
                                               'My supplement: name and how often', 'My binder: name, dose, with which meals',
                                               'Next albumin check', 'My dietitian and how to reach them']))
            + '</table>')
    qs = f.chklist(['Why do you think my albumin is low: food, inflammation, losses or extra water?', 'Do I have an infection or inflammation that needs checking (CRP)?',
                    'Is my dialysis dose (Kt/V) enough, and is my dry weight right?', 'How many grams of protein should I eat each day?',
                    'Should I take a supplement, which one, and for how long?', 'Is my phosphate binder timed right with my protein meals?',
                    'Can I eat during dialysis in this unit?', 'When will you recheck my albumin, and what else will you watch?'])
    s11 = sec(15, 'My <em>plan</em>', plan
              + lang4('A low albumin is a warning light, not a verdict. Eat enough protein, take your binder with it, never skip dialysis, and tell your team about fever, weight loss or poor appetite.',
                      'Ang mababang albumin ay babala, hindi hatol. Kumain ng sapat na protina, inumin ang binder kasabay nito, huwag lumiban sa dialysis, at sabihin sa iyong team kung may lagnat, pagbaba ng timbang o walang ganang kumain.',
                      'Ang ubos nga albumin usa ka pasidaan, dili hukom. Kaon ug igong protina, inom sa binder uban niini, ayaw palta sa dialysis, ug sultihi ang imong team kung naa kay hilanat, pagkunhod sa timbang o walay gana mokaon.',
                      'Ing mababang albumin babala ya, ali ya hatul. Mangan kang sapat a protina, inuman me ing binder kayabe na, e ka lumiban king dialysis, at sabian me ing team mu nung atin kang lagnat, mibabang timbang o ala kang ganang mangan.'),
              'teal')
    s12 = sec(16, 'Questions to ask <em>at your next visit</em>', qs, 'blue')
    page5 = (s9 + fig('call-team', 'When to call your team: weight loss, eating less than half for a week, stomach problems and mouth pain; go the same day for fever, chills, cloudy PD fluid or worsening breathlessness.',
                      '<b>When to call.</b> Fever or chills on dialysis are never “just a cold”: say so the same day.')
             + s10 + s10b + s11 + s12)
    pages = [('What Albumin Means', page1), ('Why It Runs Low and Your Targets', page2), ('Protein Without the Phosphate Trap', page3),
             ('Dialysis Days, Supplements and Your Team', page4), ('When to Call, Tracker and My Plan', page5)]
    return m, pages, [refs_b.RB[k] for k in ('ALB_IKIZLER20', 'ALB_FOUQUE08', 'ALB_KAYSEN02', 'ALB_LOWRIE90', 'ALB_KISTLER18', 'FP_IKIZLER94', 'FP_CARRERO18')]


CT.C[SLUG] = dict(
    example=('A composite story: Mang Andoy, in his 70s',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Andoy has been on hemodialysis for a few years. He lives with his daughter, has lost weight, and eats only a few spoonfuls of lugaw at a time.</p>'
             '<ul><li>One morning his blood pressure was <b>too low to start dialysis</b>, and the unit sent him to the emergency room.</li>'
             '<li>He had no swelling and his lungs were clear. His <b>albumin was a little under 3 g/dL</b>, and his <b>urea and creatinine were surprisingly low</b> for someone on dialysis. That was not “good dialysis”: it meant he was eating very little and losing muscle.</li>'
             '<li>His potassium before dialysis was already on the <b>low side</b>, and his hemoglobin was fine.</li>'
             '<li>The team <b>raised his dry weight</b>, moved his morning blood pressure pill to after dialysis on dialysis days, used a dialysis bath with more potassium, and checked for infection.</li>'
             '<li>The dietitian started a <b>dialysis formula</b> on dialysis days, egg-white lugaw, and soft fish he could chew. Over the next months his sessions became calmer and he stopped cramping.</li></ul>'),
    faq=[('My urea and creatinine are low. Is my dialysis working very well?', 'Not always. On dialysis, low urea and creatinine together with low albumin can mean you are eating too little and losing muscle. Tell your team about your appetite.'),
         ('Can I just get an albumin drip?', 'No. Albumin infusions do not feed the body, do not treat the cause, and the level falls again within weeks. They are used only for specific hospital problems.'),
         ('I eat a lot. Why is my albumin still low?', 'Inflammation or a hidden infection is the most common reason. Extra water and losses into the dialysis fluid also lower it. Ask your team to check.'),
         ('My phosphorus is high. Should I eat less protein?', 'Usually no. Choose protein low in phosphorus (egg white, fresh fish, chicken), avoid processed food, and take your binder with the meal.'),
         ('How fast will my albumin go up?', 'Slowly. Albumin turns over in about 3 weeks, so it is rechecked after 1 to 3 months. Weight, appetite and strength often improve first.')],
    clin=[('Guideline positions', [
            'KDOQI 2020 (Ikizler et al.): DPI 1.0–1.2 g/kg/day in metabolically stable HD (1C) and PD (opinion); DEI 25–35 kcal/kg/day; 7-point SGA for nutritional assessment; serum albumin may be used in MHD as a marker, interpreted alongside inflammation; ONS for ≥ 3 months when intake is inadequate in those at risk of or with PEW (2D); bicarbonate 24–26 mmol/L (opinion).',
            'ISRNM PEW criteria (Fouque et al., 2008): albumin < 3.8 g/dL (BCG) or prealbumin < 30 mg/dL; BMI < 23 or unintended weight loss 5%/3 mo or 10%/6 mo; reduced muscle mass; DPI < 0.8 g/kg/day or DEI < 25 kcal/kg/day. PEW prevalence 28–54% on dialysis (Carrero et al., 2018).',
            'Albumin reflects inflammation (negative acute-phase reactant; Kaysen et al., 2002), hydration (dilution) and losses (HD 6–8 g amino acids per session; PD 5–15 g/day protein) as much as intake. BCP assays read lower than BCG; state the method when applying thresholds.']),
          ('Practical points (Philippines)', [
            'Work-up before “eat more”: CRP, access and catheter exit site, dentition and periodontal disease, diabetic foot, failed graft, occult TB; delivered spKt/V and missed or shortened treatments; predialysis bicarbonate; dry weight; nPCR; depression screen.',
            'Do not use albumin infusions to treat hypoalbuminemia in stable dialysis patients. Low albumin slows plasma refill during UF (low oncotic pressure), so IDH and intolerance of fluid removal follow; low pre-HD urea/creatinine with low albumin points to poor intake and low muscle mass, not adequacy. Reassess dry weight (often upward when hypotensive with clear lungs and no edema), defer morning antihypertensives on HD days, and avoid a 1-2 mmol/L K bath when pre-HD K is low-normal. Prescribe intradialytic protein (food or ONS early in the session, IDH and aspiration permitting; Kistler et al., 2018), time binders with protein, steer from phosphate additives, and coordinate ONS access (Nepro is available locally; check cost and diabetic suitability).'])],
    links=[('guides/eating-on-dialysis', 'Eating on dialysis'), ('guides/dialysis-not-a-free-pass', 'Dialysis is not a free pass'),
           ('guides/calc-nutrition-screening', 'Malnutrition screening'), ('clinical-reasoning/hemodialysis-wasting-filipino-plate', 'Renal Rounds: wasting case')],
    qr=('guides/eating-on-dialysis', 'Read the Eating on Dialysis guide'),
    refs=[])
