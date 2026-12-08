"""Dialysis is not a free pass: eating after you start dialysis (December 8, 2026; Dr. Rivero asked).

Companion handout to guides/dialysis-not-a-free-pass (same facts, same sources; tools/dialysis_freepass/refs.json).
One builder for build_freepass_handout.py, plus its clinical-usefulness content registered into
docs/handouts/clinical_b (content.C, refs_b.RB) on import. Kept unpublished (data/handouts.json published:false,
no tile) until Dr. Rivero signs off on the preview.

Facts (PubMed-verified December 8, 2026):
- Foley et al., 2011 (PMID 21992122): 32,065 thrice-weekly HD patients; day after the long interval: all-cause death
  22.1 vs 18.0 per 100 person-years; any cardiovascular event 44.2 vs 19.7.
- Kalantar-Zadeh et al., 2009 (PMID 19171851): 34,107 HD patients; IDWG >= 4.0 kg HR 1.25 for CV death vs 1.5-2.0 kg.
- Ikizler et al., 2020 (KDOQI): protein 1.0-1.2 g/kg/day on HD (1C) and PD (opinion); energy 25-35 kcal/kg/day;
  sodium < 2.3 g/day; potassium and phosphorus adjusted to keep blood levels normal.
- Ikizler et al., 1994 (PMID 7996804): 6.1-8.0 g amino acids lost per HD session.
- Carrero et al., 2018 (PMID 30348259): PEW interquartile range 28-54% across 90 dialysis studies.
- Kalantar-Zadeh et al., 2010 (PMID 20093346): additive phosphate absorbed more completely.
- Szeto et al., 2005 (PMID 15983966): 20.3% of 266 PD patients hypokalemic.
- Neto et al., 2003 (PMID 12480969): star fruit intoxication in 32 uremic patients.
- Arithmetic: 12 of 168 hours; 8 g salt holds about 1 L of water at 140 mmol/L sodium.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

FP = 'wgmr-dialysis-not-a-free-pass'

R = {
 'FP_FOLEY11': 'Foley, R. N., Gilbertson, D. T., Murray, T., &amp; Collins, A. J. (2011). Long interdialytic interval and mortality among patients receiving hemodialysis. <em>The New England Journal of Medicine</em>, <em>365</em>(12), 1099–1107. ' + doi('10.1056/NEJMoa1103313'),
 'FP_KZ09': 'Kalantar-Zadeh, K., Regidor, D. L., Kovesdy, C. P., Van Wyck, D., Bunnapradist, S., Horwich, T. B., &amp; Fonarow, G. C. (2009). Fluid retention is associated with cardiovascular mortality in patients undergoing long-term hemodialysis. <em>Circulation</em>, <em>119</em>(5), 671–679. ' + doi('10.1161/CIRCULATIONAHA.108.807362'),
 'FP_IKIZLER94': 'Ikizler, T. A., Flakoll, P. J., Parker, R. A., &amp; Hakim, R. M. (1994). Amino acid and albumin losses during hemodialysis. <em>Kidney International</em>, <em>46</em>(3), 830–837. ' + doi('10.1038/ki.1994.339'),
 'FP_CARRERO18': 'Carrero, J. J., Thomas, F., Nagy, K., Arogundade, F., Avesani, C. M., Chan, M., Chmielewski, M., Cordeiro, A. C., Espinosa-Cuevas, A., Fiaccadori, E., Guebre-Egziabher, F., Hand, R. K., Hung, A. M., Ikizler, T. A., Johansson, L. R., Kalantar-Zadeh, K., Karupaiah, T., Lindholm, B., Marckmann, P., ... Kovesdy, C. P. (2018). Global prevalence of protein-energy wasting in kidney disease: A meta-analysis of contemporary observational studies from the International Society of Renal Nutrition and Metabolism. <em>Journal of Renal Nutrition</em>, <em>28</em>(6), 380–392. ' + doi('10.1053/j.jrn.2018.08.006'),
 'FP_KZ10': 'Kalantar-Zadeh, K., Gutekunst, L., Mehrotra, R., Kovesdy, C. P., Bross, R., Shinaberger, C. S., Noori, N., Hirschberg, R., Benner, D., Nissenson, A. R., &amp; Kopple, J. D. (2010). Understanding sources of dietary phosphorus in the treatment of patients with chronic kidney disease. <em>Clinical Journal of the American Society of Nephrology</em>, <em>5</em>(3), 519–530. ' + doi('10.2215/CJN.06080809'),
 'FP_SZETO05': 'Szeto, C.-C., Chow, K.-M., Kwan, B. C.-H., Leung, C.-B., Chung, K.-Y., Law, M.-C., &amp; Li, P. K.-T. (2005). Hypokalemia in Chinese peritoneal dialysis patients: Prevalence and prognostic implication. <em>American Journal of Kidney Diseases</em>, <em>46</em>(1), 128–135. ' + doi('10.1053/j.ajkd.2005.03.015'),
 'FP_NETO03': 'Neto, M. M., da Costa, J. A. C., Garcia-Cairasco, N., Netto, J. C., Nakagawa, B., &amp; Dantas, M. (2003). Intoxication by star fruit (<em>Averrhoa carambola</em>) in 32 uraemic patients: Treatment and outcome. <em>Nephrology Dialysis Transplantation</em>, <em>18</em>(1), 120–125. ' + doi('10.1093/ndt/18.1.120'),
}
refs_b.RB.update(R)


def refs(*keys):
    return [refs_b.RB[k] for k in keys]


def builder():
    f = Form('fp')
    m = dict(slug=FP,
             title='Dialysis Is Not a Free Pass: How to Eat After You Start',
             doc_title='Dialysis Is Not a Free Pass',
             subject='A plain-language guide for Filipino patients and families on eating after starting dialysis: why the returning appetite is real, why dialysis is a part-time kidney, how water, salt, potassium and phosphorus build up between sessions and most over the weekend, why protein needs go up (KDOQI 2020), practical swaps for lechon, sabaw, fruit and softdrinks, and a weekly eating rhythm.',
             keywords='dialysis diet, eating after starting dialysis, hemodialysis, peritoneal dialysis, interdialytic weight gain, long interdialytic interval, potassium, phosphorus, protein, lechon, sinigang, buko juice, softdrinks, star fruit, Philippines',
             guide='guides/dialysis-not-a-free-pass',
             more_guides=[('guides/eating-on-dialysis', 'Eating on dialysis: the evidence'), ('guides/fluid-management-dialysis', 'Fluid management and weight gain'),
                          ('guides/potassium-hyperkalemia-ckd', 'Potassium and hyperkalemia'), ('guides/phosphorus-ckd', 'Phosphorus and the kidneys'),
                          ('downloads/wgmr-potassium-food-guide', 'Potassium food guide'), ('downloads/wgmr-phosphorus-food-guide', 'Phosphorus food guide'),
                          ('downloads/wgmr-sodium-food-guide', 'Sodium food guide'), ('downloads/wgmr-holiday-season-ckd-dialysis-diet', 'Holiday season diet'),
                          ('downloads/wgmr-fluid-weight-log-dialysis', 'Fluid and weight log')],
             tools=[('guides/calc-ckd-nutrition-rx', 'Nutrition Prescription Calculator'), ('guides/ckd-recipe-analyzer', 'Recipe Analyzer'),
                    ('guides/ckd-label-scanner', 'Food Label Scanner'), ('guides/calc-idwg-fluid', 'Weight gain between sessions')],
             reviewed='December 8, 2026', reviewed_iso='2026-12-08',
             tag='Patient guide · Dialysis and food', tag_color='teal', emoji='🍽️',
             hero_title='Dialysis Is Not a Free Pass:<br><em>How to Eat After You Start</em>',
             hero_sub='Your appetite is back. Here is what the machine cannot clean up, why the weekend matters most, and why you need <em>more</em> protein, not less.',
             stats=[('12 of 168', 'hours a week the machine works for you'), ('68 h', 'the long weekend gap: your strictest days'),
                    ('1.0–1.2 g', 'protein per kg body weight per day on dialysis')])

    why = ul([
        'Before dialysis, waste products in the blood switch off hunger. Dialysis clears part of them, so <b>your appetite comes back</b>. That is recovery, not greed.',
        'After months of feeling sick and hearing “bawal”, wanting to enjoy food again is human. You deserve some joy at the table.',
        'The catch: <b>dialysis gives back your appetite, not your kidneys.</b> The machine cleans up three times a week; between visits, what you eat piles up.'])
    build = ('<table class="nh-tbl"><tr><th style="width:34mm">What builds up</th><th>Why it matters</th><th style="width:58mm">Where it comes from</th></tr>'
             '<tr><td class="lbl">Water and salt</td><td>Swelling, breathlessness, high blood pressure; a big gain forces fast fluid removal, cramps and low blood pressure on the machine.</td><td>Sabaw, drinks, ice, salty food (salt makes you thirsty)</td></tr>'
             '<tr class="alt"><td class="lbl">Potassium</td><td>Can slow or stop the heart <b>with no warning</b>.</td><td>Saging, buko juice, mango, durian, gabi, kamote, sinigang mix</td></tr>'
             '<tr><td class="lbl">Phosphorus</td><td>No pain now; over years it thins the bones, hardens blood vessels and causes itch.</td><td>Softdrinks (dark colas), processed meat, instant noodles</td></tr></table>')
    page1 = (sec(1, 'Why it feels like <em>freedom</em>', why, divider=False)
             + sec(2, 'A <em>part-time kidney</em>: what builds up', p('Healthy kidneys work all 168 hours of the week. Hemodialysis works about 12. In between, three things climb:') + build
                   + box('amber', 'The weekend is the longest climb', 'On a Monday–Wednesday–Friday schedule, Friday to Monday is about <b>68 hours</b> with no dialysis. In more than 32,000 people on hemodialysis, deaths and heart problems were more common on the day after this long gap (Foley et al., 2011).'), 'teal'))

    protein = ul([
        'Before dialysis you may have eaten <b>less</b> protein to protect the kidneys. <b>Now that advice flips.</b>',
        'Each hemodialysis session washes out protein building blocks (about 6 to 8 g in one study); PD fluid carries protein out every day.',
        'Guidelines advise about <b>1.0 to 1.2 g of protein per kg</b> of body weight a day (KDOQI 2020). For 60 kg, that is about 60 to 72 g: an egg, plus a palm-sized piece of fish or chicken at lunch and at dinner.',
        'Up to half of people on dialysis lose muscle and body stores (protein-energy wasting). <b>Eating too little is as dangerous as eating carelessly.</b>'])
    choose = two(box('green', 'Better protein', ul(['Egg (the white is very low in phosphorus)', 'Fresh fish', 'Chicken', 'Lean pork or beef cooked at home'])),
                 box('amber', 'Less helpful protein', ul(['Hotdog, longganisa, tocino', 'Corned beef, luncheon meat', 'Tuyo, daing', 'Instant noodles with “meat”'])))
    swaps = ('<table class="nh-tbl"><tr><th style="width:42mm">At the table</th><th style="width:40mm">What it brings</th><th>A better way</th></tr>'
             '<tr><td class="lbl">Lechon, crispy pata, sisig</td><td>Salt (sauce, skin), fat</td><td>One palm-sized piece, little or no sauce, more rice and a low-potassium vegetable</td></tr>'
             '<tr class="alt"><td class="lbl">Sabaw: sinigang, bulalo, nilaga</td><td>Fluid, salt, potassium</td><td>Eat the meat and vegetables; a few spoonfuls of broth; less mix, calamansi at the table</td></tr>'
             '<tr><td class="lbl">Fruit platter, buko juice</td><td>Potassium, fluid</td><td>A small serving of apple, pear, grapes or pineapple; <b>never balimbing</b></td></tr>'
             '<tr class="alt"><td class="lbl">Softdrinks, iced tea, milk tea</td><td>Fluid, sugar, phosphorus</td><td>A small cup of water within your limit; ice chips; sour candy for a dry mouth</td></tr>'
             '<tr><td class="lbl">Tuyo, bagoong, patis, toyo</td><td>A lot of salt</td><td>Fresh fish; garlic, onion, ginger, calamansi, vinegar, pepper</td></tr>'
             '<tr class="alt"><td class="lbl">Beer at the inuman</td><td>Fluid that is easy to miss</td><td>Count every glass toward your limit</td></tr></table>')
    page2 = (sec(3, 'More protein, <em>not less</em>', protein + choose, 'green', divider=False)
             + sec(4, 'Fiesta, lechon, sabaw and softdrinks: <em>swaps</em>', swaps, 'amber'))

    week = ('<table class="nh-tbl"><tr><th style="width:42mm">Days (Mon–Wed–Fri schedule)</th><th>What is happening</th><th style="width:66mm">How to eat</th></tr>'
            '<tr><td class="lbl">Monday, Wednesday</td><td>Lowest levels after dialysis; a short gap (about 44 h) follows</td><td>Good protein meal after the session. <b>The safest day for a planned special meal.</b></td></tr>'
            '<tr class="alt"><td class="lbl">Tuesday, Thursday</td><td>Steady build-up</td><td>Your usual plan: protein at each meal, low salt, fluid within your limit</td></tr>'
            '<tr><td class="lbl">Friday night to Sunday</td><td>About 68 h with no dialysis; the week’s highest weight and potassium arrive Monday</td><td><b>Strictest days:</b> least sabaw, no fruit platters or buko juice, little salty food, weigh every morning</td></tr></table>'
            + p('On a Tuesday–Thursday–Saturday schedule, move everything one day: the long gap runs Saturday to Tuesday. <b>Never skip or shorten a session</b> for a party; ask your unit early to move your shift.', 'nh-small'))
    star = box('red', 'Never eat balimbing (star fruit)', 'It carries a toxin that failed kidneys cannot remove. It has caused nonstop hiccups, vomiting, confusion, seizures and death in people with kidney failure (Neto et al., 2003). There is no safe amount.')
    pd = box('teal', 'On peritoneal dialysis (PD)', 'Cleaning happens every day, so levels swing less. Potassium is more often too <b>low</b>: about 1 in 5 people on PD in one study (Szeto et al., 2005). Do not cut fruit and vegetables unless your blood test and team say so.')
    plan = ('<table class="nh-tbl"><tr><th style="width:70mm">My plan</th><th>Write here</th></tr>'
            + ''.join('<tr><td class="lbl">%s</td><td>%s</td></tr>' % (lab, f.i(h)) for lab, h in [
                ('My dry weight', 'dry'), ('Most I may gain between sessions', 'gain'), ('Most I may gain over the weekend', 'wkend'),
                ('My daily fluid limit', 'fluid'), ('My protein goal (grams a day)', 'prot'), ('My binder: name, dose, with which meals', 'bind')])
            + '</table>')
    page3 = (sec(6, 'Your <em>weekly rhythm</em>', week, 'teal', divider=False)
             + two(star, pd)
             + sec(7, 'My <em>numbers</em>', plan, 'green')
             + box('red', 'Get help now', '<b>Breathless lying flat</b> or at rest, <b>chest pain</b>, a <b>slow or irregular heartbeat</b>, or <b>sudden weakness</b> of the arms or legs, especially after a weekend or a feast.'))
    def alg(name, alt, h_mm):
        return ('<figure style="margin:2mm 0 1mm"><img src="../images/dialysis-not-a-free-pass-alg-%s.svg" alt="%s" '
                'style="display:block;width:174mm;height:%smm;margin:0 auto"></figure>' % (name, alt, h_mm))
    page4 = (sec(9, 'Before a <em>fiesta</em> or family party', alg('fiesta-day', 'Flowchart: plan a party around your dialysis week.', 162), 'amber', divider=False))
    page5 = (sec(10, 'Your <em>morning weight</em> check', alg('morning-weight', 'Flowchart: your morning weight check and when to get help.', 143), 'teal', divider=False))
    def pic(stem, alt, cap, w_mm):
        return ('<figure style="margin:0;text-align:center"><img src="../images/handouts/print/dialysis-not-a-free-pass-%s.jpg" alt="%s" '
                'style="display:block;width:%smm;height:auto;margin:0 auto;border-radius:2mm"><figcaption class="nh-small" '
                'style="margin:1mm 2mm 0;text-align:left">%s</figcaption></figure>' % (stem, alt, w_mm, cap))
    def grid(*cells):
        return ('<table style="width:100%%;border-collapse:collapse;margin:1mm 0"><tr>%s</tr></table>'
                % ''.join('<td style="width:50%%;vertical-align:top;padding:0 1.5mm 2mm">%s</td>' % c for c in cells))
    pics1 = sec(5, 'What builds up, <em>in pictures</em>',
                grid(pic('pt-water', 'Water and salt: salt makes you thirsty; everything wet counts as fluid; weigh every morning.',
                         '<b>Water and salt.</b> About 8 g of salt holds about 1 liter of water. Cut the salt first; weigh every morning.', 82),
                     pic('pt-potassium', 'Potassium: higher-potassium foods beside usually lower ones.',
                         '<b>Potassium.</b> You cannot feel it rising. Choose the lower-potassium side, most of all over the weekend.', 82))
                + grid(pic('pt-phosphorus', 'Phosphorus: hidden in processed meat, instant noodles and dark softdrinks.',
                           '<b>Phosphorus.</b> Slow damage to bones and blood vessels. Fresh food over processed; binder with each meal.', 82),
                       pic('pt-protein', 'More protein, not less: an egg and a palm-sized piece of fish or chicken.',
                           '<b>Protein.</b> About 1.0 to 1.2 g per kg a day: about 60 to 72 g for a 60 kg adult.', 82)), 'teal', divider=False)
    pics2 = sec(8, 'Swaps and your week, <em>in pictures</em>',
                grid(pic('pt-swaps', 'Fiesta swaps: lechon, sabaw, buko juice and softdrinks, each with a better way.',
                         '<b>Fiesta swaps.</b> Keep the party; change the portion, the sauce and the drink.', 82),
                     pic('pt-week', 'Your weekly rhythm on a Monday-Wednesday-Friday schedule.',
                         '<b>Your week.</b> Plan special meals after an early-week session; the long gap is the strictest stretch.', 82))
                + pic('overview', 'Overview poster: the whole guide on one page.',
                      '<b>The whole guide on one page.</b> Why appetite returns, what builds up, why the weekend is riskiest, and why protein goes up.', 150),
                'amber', divider=False)
    pages = [('Why It Feels Like Freedom', page1), ('More Protein, Better Choices', page2), ('What Builds Up, in Pictures', pics1),
             ('Your Weekly Rhythm', page3), ('Swaps and Your Week, in Pictures', pics2),
             ('Before a Fiesta', page4), ('Your Morning Weight Check', page5)]
    return m, pages, refs('IKIZLER', 'FP_FOLEY11', 'FP_KZ09', 'FP_IKIZLER94', 'FP_CARRERO18', 'FP_KZ10', 'FP_SZETO05', 'FP_NETO03')


CT.C[FP] = dict(
    example=('A worked example: Rodel, 54',
             '<p>Rodel, a tricycle driver from Laguna, started hemodialysis three months ago and feels better than he has in years. “The machine cleans it all out,” he tells his wife, who brings lechon and buko juice from every Sunday lunch.</p>'
             '<ul><li>On Mondays he gains <b>4.6 kg</b>; his Monday potassium is <b>6.4</b>.</li>'
             '<li>His nurse shows him the saw-tooth week. He keeps his Sunday plate simple: one piece of lechon without sauce, rice and repolyo, a few spoonfuls of sabaw, <b>no buko juice</b>.</li>'
             '<li>The family moves the big lunch to <b>Monday night</b>, after his session.</li>'
             '<li>He adds an egg at breakfast and takes his binder with each meal. Six weeks later his Monday gain is 2.4 kg and his potassium is normal.</li></ul>'),
    numbers=[('My dry weight', 'kg'), ('My weight gain on Monday', 'kg, before the session'), ('My potassium on Monday', 'value and date'), ('My phosphorus', 'value and date'), ('My albumin', 'value and date')],
    teach=['Why is dialysis called a part-time kidney?', 'Why is the weekend the riskiest stretch?', 'Why does salt make me thirsty?',
           'Why do I need more protein now than before dialysis?', 'When should I take my phosphate binder?', 'Which fruit must I never eat?'],
    faq=[('Can I eat more during the session itself?', 'Follow your unit’s rule. Food eaten during the session is not “free”: most of it is absorbed after the machine stops.'),
         ('My potassium was normal last month. Can I relax?', 'Keep the weekend strict. A single weekend of buko juice and fruit can push potassium up between monthly tests.'),
         ('I am afraid to eat. Is eating less safer?', 'No. Losing muscle on dialysis is linked with infection and earlier death. Eat enough protein every day and tell your team if you are losing weight.'),
         ('Can I have a cheat day?', 'A planned special meal after a Monday or Wednesday session is reasonable for many people. A whole day without limits is not.')],
    clin=[('Key numbers', [
            'Long interdialytic interval (Foley et al., 2011; n = 32,065): all-cause mortality 22.1 vs 18.0 per 100 person-years on the day after; any cardiovascular event 44.2 vs 19.7.',
            'IDWG (Kalantar-Zadeh et al., 2009; n = 34,107): ≥ 4.0 kg vs 1.5–2.0 kg, hazard ratio 1.25 (1.12–1.39) for cardiovascular death.',
            'KDOQI 2020: protein 1.0–1.2 g/kg/day (HD 1C, PD opinion); energy 25–35 kcal/kg/day; sodium < 2.3 g/day; potassium and phosphorus adjusted to keep serum levels normal (phosphorus 1C; potassium opinion).',
            'Protein-energy wasting prevalence 28–54% (interquartile range, 90 studies; Carrero et al., 2018); 6.1–8.0 g amino acids lost per HD session (Ikizler et al., 1994).']),
          ('Counseling points', [
            'Retire the predialysis low-protein prescription explicitly at dialysis start.',
            'Place planned special meals after an early-week session; make the long gap the strictest stretch; never trade a session for an event.',
            'Choose protein by phosphorus-to-protein ratio and avoid additive phosphate; prescribe binders with each meal.',
            'Review nondietary hyperkalemia (constipation, acidosis, drugs, missed time); check for hypokalemia on PD; ask about star fruit by name.'])],
    links=[('guides/dialysis-not-a-free-pass', 'Full guide: Dialysis Is Not a Free Pass'), ('guides/eating-on-dialysis', 'Eating on dialysis'),
           ('guides/calc-ckd-nutrition-rx', 'Nutrition Prescription Calculator'), ('guides/calc-idwg-fluid', 'Weight gain between sessions')],
    qr=('guides/dialysis-not-a-free-pass', 'Read the full guide'),
    refs=[])
