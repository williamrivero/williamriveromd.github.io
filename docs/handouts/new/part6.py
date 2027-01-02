"""Medicine-at-home handouts (December 1, 2026): EPO home injection, and insulin injection.

Every handling, storage, timing and site statement is quoted or faithfully summarized from the U.S. labels
(DailyMed / openFDA), the EU SmPC for epoetin beta, ADA Standards of Care 2026, KDIGO 2026 anemia, KDIGO 2022
diabetes and the FIT 2016 injection recommendations. Doses and schedules are write-ins: the doctor sets them."""
import sys
from pathlib import Path

from common import ROOT, Form, sec, box, ul, ol, p, two, steps, card, cardrow
from refs import refs, R, doi, url

sys.path.insert(0, str(ROOT / 'docs' / 'handouts' / 'engine'))
import clinical_diet_2026_12_01 as CD  # noqa: E402
import part5  # noqa: E402
from part5 import fig_block, pair_page  # noqa: E402

R.update({
 'KDIGO26AN': 'Kidney Disease: Improving Global Outcomes (KDIGO) Anemia Work Group. (2026). KDIGO 2026 clinical practice guideline for the management of anemia in chronic kidney disease (CKD). <em>Kidney International</em>, <em>109</em>(1S), S1–S99. ' + doi('10.1016/j.kint.2025.06.006'),
 'EPOGEN': 'Amgen Inc. (2026). <em>Epogen (epoetin alfa) injection</em> [Prescribing information, Medication Guide and Instructions for Use]. DailyMed, U.S. National Library of Medicine. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=Epogen'),
 'MIRCERAMY': 'Roche (Malaysia) Sdn. Bhd. (2024). <em>Mircera (methoxy polyethylene glycol-epoetin beta): Pack insert for Malaysia</em>. ' + url('https://assets.roche.com/f/171341/x/bdd8be42de/mircera.pdf'),
 'MIRCERA': 'Vifor (International) Inc. (2024). <em>Mircera (methoxy polyethylene glycol-epoetin beta) injection</em> [Prescribing information, Medication Guide and Instructions for Use]. DailyMed, U.S. National Library of Medicine. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=Mircera'),
 'NEORECORMON': 'European Medicines Agency. (2025). <em>NeoRecormon (epoetin beta): Summary of product characteristics and package leaflet</em>. ' + url('https://www.ema.europa.eu/en/documents/product-information/neorecormon-epar-product-information_en.pdf'),
 'ADA6': 'American Diabetes Association Professional Practice Committee for Diabetes. (2026). 6. Glycemic goals, hypoglycemia, and hyperglycemic crises: Standards of Care in Diabetes—2026. <em>Diabetes Care</em>, <em>49</em>(Suppl. 1), S132–S149. ' + doi('10.2337/dc26-S006'),
 'ADA9': 'American Diabetes Association Professional Practice Committee for Diabetes. (2026). 9. Pharmacologic approaches to glycemic treatment: Standards of Care in Diabetes—2026. <em>Diabetes Care</em>, <em>49</em>(Suppl. 1), S183–S215. ' + doi('10.2337/dc26-S009'),
 'HIRSCH19': 'Hirsch, L. J., &amp; Strauss, K. W. (2019). The injection technique factor: What you don\'t know or teach can make a difference. <em>Clinical Diabetes</em>, <em>37</em>(3), 227–233. ' + doi('10.2337/cd18-0076'),
 'FRID': 'Frid, A. H., Kreugel, G., Grassi, G., Halimi, S., Hicks, D., Hirsch, L. J., Smith, M. J., Wellhoener, R., Bode, B. W., Hirsch, I. B., Kalra, S., Ji, L., &amp; Strauss, K. W. (2016). New insulin delivery recommendations. <em>Mayo Clinic Proceedings</em>, <em>91</em>(9), 1231–1255. ' + doi('10.1016/j.mayocp.2016.06.010'),
 'LANTUS': 'sanofi-aventis U.S. LLC. (2025). <em>Lantus (insulin glargine) injection</em> [Prescribing information and Instructions for Use]. DailyMed. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=Lantus'),
 'ASPART': '<em>Insulin aspart injection</em> [Prescribing information]. (2025). DailyMed. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=insulin+aspart'),
 'LISPRO': '<em>Insulin lispro injection</em> [Prescribing information]. (2025). DailyMed. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=insulin+lispro'),
 'HUMULINR': 'Eli Lilly and Company. (2023). <em>Humulin R (insulin human) injection, U-100</em> [Prescribing information]. DailyMed. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=Humulin+R+U-100'),
 'HUMULINN': 'Eli Lilly and Company. (2025). <em>Humulin N (isophane insulin human) suspension</em> [Prescribing information and Instructions for Use]. DailyMed. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=Humulin+N'),
 'HUMULIN7030': 'Eli Lilly and Company. (2025). <em>Humulin 70/30 (isophane insulin human and insulin human) suspension</em> [Prescribing information and Instructions for Use]. DailyMed. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=Humulin+70%2F30'),
 'NOVOMIX': 'Novo Nordisk. (2025). <em>NovoLog Mix 70/30 (insulin aspart protamine and insulin aspart) suspension</em> [Prescribing information]. DailyMed. ' + url('https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=NovoLog+Mix+70%2F30'),
})


def fig_page(stem, title, sub):
    if not (ROOT / 'images' / 'handouts' / (stem + '.png')).is_file():
        return None
    return (title.replace('<em>', '').replace('</em>', ''), '<div class="fig-head"><div class="fig-title">%s</div><div class="fig-sub">%s</div></div>'
            '<img class="fig-w174" src="../images/handouts/%s" alt="%s">' % (title, sub, part5._pick(stem), sub))


def with_figs(pages, figs, after=1):
    figs = [f for f in figs if f]
    return pages[:after] + figs + pages[after:]


def faq(num, items, teach):
    return sec(num, 'Questions people ask', ''.join('<p class="nh-p"><b>%s</b> %s</p>' % qa for qa in items)
               + box('green', 'Teach-back: say it in your own words', '<ol class="nh-ol">' + ''.join('<li>%s</li>' % t for t in teach)
                     + '</ol>' + p('Ask your nurse, pharmacist or doctor to check your answers.', 'nh-small')), 'green', divider=False)


def log_table(f, cols, rows, hint):
    head = '<tr>' + ''.join('<th>%s</th>' % c for c in cols) + '</tr>'
    body = ''.join('<tr>' + ''.join('<td>%s</td>' % f.i(hint) for _ in cols) + '</tr>' for _ in range(rows))
    return '<table class="nh-tbl log">' + head + body + '</table>'


# ================================================================== EPO
def epo():
    f = Form('epo')
    m = dict(slug='rcm-epo-home-injection', video='epo-injection',
             title='How to Inject Your Epoetin (EPO) at Home',
             doc_title='How to Inject Your EPO at Home',
             subject='Step-by-step home injection of epoetin (an erythropoiesis-stimulating agent, ESA) for anemia of kidney disease: the ESA types in the Drug Index, prefilled syringe steps, injection sites, storage and travel, side effects, a blood pressure check, a write-in schedule, an injection log and a clinician box (KDIGO 2026).',
             keywords='epoetin, EPO, ESA, erythropoietin, anemia, CKD, dialysis, prefilled syringe, subcutaneous injection, storage, sharps disposal',
             guide='guides/anemia-management',
             more_guides=[('downloads/ckd-anemia-kdigo-2026-handout.pdf', 'Understanding your anemia (PDF)')],
             tools=[('drugs/epoetin-alfa', 'Epoetin alfa (Drug Index)'), ('drugs/epoetin-beta', 'Epoetin beta (Drug Index)'),
                    ('drugs/methoxy-polyethylene-glycol-epoetin-beta', 'Methoxy PEG-epoetin beta (Drug Index)'), ('drugs/med-scheduler', 'Med Scheduler')],
             tag='Patient guide · Medicines at home', tag_color='red', emoji='💉',
             hero_title='How to Inject Your<br><em>Epoetin (EPO)</em> at Home',
             hero_sub='Epoetin helps your body make red blood cells. <em>Your doctor sets the dose and schedule</em>;<br>this guide shows how to give it safely, store it and keep a record.')
    page1 = (
        sec(1, 'What EPO is, and which one you have', two(
            ul(['EPO is short for <b>erythropoietin</b>, a hormone the kidneys make to tell the bone marrow to make red blood cells. In kidney disease, an injected <b>erythropoiesis-stimulating agent (ESA)</b> replaces it.',
                'ESAs in the renalcarematters.com Drug Index: <b>epoetin alfa</b>, <b>epoetin beta</b>, and <b>methoxy polyethylene glycol-epoetin beta</b> (a long-acting form). Each brand has its own leaflet: follow it.',
                'ESAs work only if your body has enough <b>iron</b>: your team checks iron before and during treatment.']),
            box('teal', 'My ESA', f.line('Name on the box:', 'n') + f.line('Strength:', 's') + f.line('Dose and how often (from my doctor):', 'd')
                + f.line('Day(s) I inject:', 'w') + f.line('Given at the dialysis unit or at home?', 'u'))), divider=False)
        + sec(2, 'Before every injection: <em>check your blood pressure</em>', two(
            p('ESAs can raise blood pressure, and the labels say to control blood pressure before and during treatment. Check it before each dose and write it in your log.'),
            box('amber', 'My blood pressure rule', f.line('Do not inject and call my team if my BP is above:', 'bp')
                + p('Also call before injecting if you have a severe headache, chest pain, or new weakness.', 'nh-small'))), 'amber')
        + sec(3, 'How EPO is <em>given</em>', p('In the Philippines, EPO is <b>usually injected under the skin (subcutaneous)</b>, at home or at the clinic, whether or not you are on dialysis. If you are on <b>hemodialysis</b>, the unit may instead give it <b>into the dialysis line (intravenous, IV)</b> during your session. Your team decides which route you use.'), 'blue')
    )
    page2 = sec(4, 'Giving the injection: <em>step by step</em>', two(
        steps(['<b>Wash your hands</b> with soap and water and dry them.',
               '<b>Check the box and syringe:</b> right medicine and strength, before the expiry date; the liquid clear and colorless with no particles. Never use a syringe that was frozen or shaken.',
               '<b>Let it rest about 30 minutes.</b> Take it out of the refrigerator and leave it at room temperature, cap on, in its box or away from light. Never heat it with hot water, a microwave or the sun. If your brand’s leaflet gives a different time, follow the leaflet.',
               '<b>Choose a site</b> (box on the right) and clean the skin with an alcohol swab; let it dry.',
               '<b>Pinch a fold of skin</b> and insert the needle with a quick, dart-like motion: <b>straight in (90°)</b>, or at <b>45°</b> if your leaflet allows it.',
               '<b>Push the plunger slowly</b> all the way down; on syringes with a needle guard, the guard covers the needle only after the full dose.',
               '<b>Press a cotton ball</b> on the site for a few seconds. Do not rub.',
               '<b>Put the syringe straight into a sharps container</b>. Never recap, reuse or share.']),
        box('teal', 'Where to inject', ul(['<b>Abdomen</b>, but not within <b>5 cm (2 inches)</b> of the navel',
                                           '<b>Front of the middle thighs</b>', '<b>Outer upper arms</b>', '<b>Upper outer buttocks</b>'])
            + p('Your leaflet may list fewer sites: follow it. Use a new spot each time, <b>at least 2.5 cm (1 inch)</b> from the last one. Avoid skin that is tender, red, bruised, hard or scarred. Write the site in your log.', 'nh-small'))
        + box('amber', 'Sharps container', p('A hard plastic bottle with a screw cap (for example, an empty detergent bottle), labeled “SHARPS”. When it is three-quarters full, close it, tape it and ask your clinic or dialysis unit how to dispose of it. Never throw needles in household trash.'))), divider=False)
    page3 = (
        sec(5, 'Storing your ESA', two(
            ul(['<b>Refrigerator, 2–8 °C</b>, in the original carton to protect it from light; not in the freezer or against the back wall where it may freeze.',
                '<b>Do not freeze. Do not shake.</b> Do not use a syringe that has been frozen or shaken.',
                '<b>Travel:</b> carry it in its carton in an insulated cooler bag with a cold pack, not touching the ice directly. Never leave it in a parked car.']),
            box('amber', 'If it was left out of the refrigerator', ul([
                '<b>Methoxy PEG-epoetin beta (Mircera)</b> (Malaysian label): may be kept at room temperature, not above 30 °C, in its carton, one time only, for up to 1 month. Use it within that month; after that, throw it away.',
                '<b>Epoetin beta</b> (EU product information): may be kept at room temperature, not above 25 °C, for one single period of up to 3 days.',
                '<b>Epoetin alfa:</b> the U.S. label gives no room-temperature allowance. <b>Ask your pharmacist</b> before using it.',
                'For any other brand, follow its leaflet, or ask your pharmacist.']))), divider=False)
        + sec(6, 'Side effects: <em>when to call, when to go</em>', two(
            box('amber', 'Call your doctor', ul(['Blood pressure higher than your rule, or hard to control', 'Headache that does not go away',
                                                 'Unusual tiredness, lack of energy, dizziness or fainting (the labels list these as signs of antibodies to the medicine)',
                                                 'Pain, swelling or no “buzz” in your dialysis access', 'Redness or a lump at the injection site that does not settle'])),
            box('red', 'Go to the ER now (call 911)', ul(['A seizure, or confusion', 'Chest pain or trouble breathing',
                                                         'Weakness or numbness of one side of the body, trouble speaking, a drooping face',
                                                         'Pain and swelling of one leg']))), 'red')
        + p('Why these matter: the labels warn that ESAs raise the risk of death, heart attack, stroke, blood clots and clotting of the dialysis access when used to reach a higher hemoglobin. That is why your team uses the lowest dose that avoids transfusions.', 'nh-small')
    )
    log = log_table(f, ['Date', 'Time', 'BP before', 'Dose given', 'Site', 'Notes'], 14, 'l')
    page4 = sec(7, 'My injection log', p('Bring this log to every clinic visit and to your dialysis unit.', 'nh-small') + log, divider=False)
    c = dict(drugs=['epoetin-alfa', 'epoetin-beta'],
             gl=['<b>KDIGO 2026 (anemia in CKD):</b> address iron deficiency and other reversible causes first; in adults on hemodialysis or peritoneal dialysis, consider starting an ESA when hemoglobin (Hb) is about 9–10 g/dL; in non-dialysis CKD, individualize the start (Hb below 10 alone is not an automatic start).',
                 'Maintenance: an individualized Hb target <b>below 11.5 g/dL (115 g/L)</b>; use the lowest effective dose; generally avoid dose changes more often than every 4 weeks.',
                 'U.S. labels: in controlled trials, targeting Hb above 11 g/dL increased death, cardiovascular events and stroke.',
                 '<b>Route:</b> subcutaneous is the usual route in Philippine practice; IV through the hemodialysis circuit is an option (the epoetin alfa U.S. label recommends IV for patients on hemodialysis).'],
             mon=['Hb at least weekly after starting or changing the dose until stable, then at least monthly (labels).',
                  'Ferritin and transferrin saturation every 3 months in non-dialysis CKD and peritoneal dialysis, every 1–3 months on hemodialysis (KDIGO 2026).',
                  'Blood pressure at every visit; access function; reticulocytes and an antibody work-up if Hb falls with a low reticulocyte count (possible pure red cell aplasia).'],
             pit=['Starting or raising an ESA before correcting iron deficiency.',
                  'Chasing a normal Hb: higher targets raised cardiovascular risk in trials.',
                  'Let the syringe reach room temperature on its own, about 30 minutes (Mircera and epoetin beta leaflets); never heat it. Where an epoetin alfa leaflet is silent, this is extrapolated. Room-temperature storage limits differ by product: check the brand dispensed.'],
             refer='Refer for hematology input when anemia is out of proportion to CKD, with other cytopenias, or with suspected pure red cell aplasia.',
             links=[('guides/anemia-management', 'Anemia guide'), ('downloads/ckd-anemia-kdigo-2026-reference.pdf', 'KDIGO 2026 anemia clinician reference'),
                    ('drugs/epoetin-alfa', 'Epoetin alfa'), ('drugs/epoetin-beta', 'Epoetin beta'), ('drugs/methoxy-polyethylene-glycol-epoetin-beta', 'Methoxy PEG-epoetin beta')])
    page5 = sec(8, 'For your <em>clinician</em>', p('For doctors, nurses and pharmacists.', 'nh-small') + part5.clin_page(c), 'blue', divider=False)
    page6 = faq(9, [('Can I inject through clothes?', 'No. Inject into clean, bare skin.'),
                    ('I missed a dose. Should I double the next one?', 'No. Call your team for what to do.'),
                    ('Why do I still need iron?', 'EPO needs iron to make red blood cells; without enough iron it works poorly.'),
                    ('Can I keep my syringes in the door of the fridge?', 'Yes, in their carton, as long as that spot stays cold and does not freeze.')],
                ['Show me how you choose and clean an injection site.', 'What blood pressure means you call your team before injecting?', 'What do you do if the syringe was left out overnight?'])
    pages = [('What EPO Is; Blood Pressure First', page1), ('Giving the Injection', page2), ('Storage and Side Effects', page3),
             ('My Injection Log', page4), ('For Your Clinician', page5), ('Questions and Teach-Back', page6)]
    pages = with_figs(pages, [pair_page('At a Glance; Sites and Steps', [
        fig_block('EPO at home, <em>at a glance</em>', 'The key messages of this handout in one picture.', 'va-rcm-epo-home-injection',
                  'Visual abstract: EPO at home at a glance'),
        fig_block('Sites and <em>steps</em>', 'Where to inject, and the steps in order.', 'epo-injection-sites-steps',
                  'Injection sites on the body and the injection steps in order')])])
    return m, pages, refs('KDIGO26AN', 'EPOGEN', 'MIRCERA', 'MIRCERAMY', 'NEORECORMON', 'DRUGINDEX')


# ================================================================== insulin
def insulin():
    f = Form('ins')
    m = dict(slug='rcm-insulin-injection-guide', video='insulin-injection',
             title='How to Inject Insulin: Pen and Syringe',
             doc_title='How to Inject Insulin',
             subject='Step-by-step insulin injection with a pen or a vial and syringe: priming, sites and rotation, lumps, needle length, timing by insulin type from the U.S. labels, mixing NPH and regular insulin, storage in Philippine heat, low blood sugar and the 15-15 rule, sick days and dialysis days, sharps disposal, travel, a write-in insulin plan, a log and a clinician box.',
             keywords='insulin, insulin pen, syringe, priming, injection sites, lipohypertrophy, NPH, regular insulin, glargine, aspart, lispro, premixed, hypoglycemia, CKD, dialysis',
             guide='guides/filipino-diabetic-diet',
             more_guides=[('downloads/rcm-diabetic-diet-guide.pdf', 'Filipino diabetic diet guide (PDF)')],
             tools=[('drugs/insulin-glargine', 'Insulin glargine (Drug Index)'), ('drugs/insulin-aspart', 'Insulin aspart (Drug Index)'),
                    ('drugs/isophane-insulin-human', 'NPH insulin (Drug Index)'), ('drugs/med-scheduler', 'Med Scheduler')],
             tag='Patient guide · Medicines at home', tag_color='blue', emoji='💉',
             hero_title='How to Inject <em>Insulin</em>:<br>Pen and Syringe',
             hero_sub='Right insulin, right time, right site, every day. <em>Your doctor sets the type, dose and time</em>;<br>this guide shows how. Tandaan: never share pens or needles.')
    timing = ('<table class="nh-tbl"><tr><th style="width:44mm">Insulin type (examples)</th><th>When to inject (from the label)</th></tr>'
              '<tr><td class="lbl">Rapid-acting: insulin aspart</td><td>Within <b>5–10 minutes before</b> a meal</td></tr>'
              '<tr class="alt"><td class="lbl">Rapid-acting: insulin lispro</td><td>Within <b>15 minutes before</b> a meal or <b>right after</b> a meal</td></tr>'
              '<tr><td class="lbl">Short-acting: regular human insulin</td><td>About <b>30 minutes before</b> a meal</td></tr>'
              '<tr class="alt"><td class="lbl">Intermediate: NPH (isophane)</td><td>At the times your doctor sets (often once or twice a day); the label sets no meal timing</td></tr>'
              '<tr><td class="lbl">Long-acting: insulin glargine</td><td><b>Once a day, at any time of day, but at the same time every day</b></td></tr>'
              '<tr class="alt"><td class="lbl">Premixed human 70/30</td><td>About <b>30–45 minutes before</b> a meal</td></tr>'
              '<tr><td class="lbl">Premixed aspart 70/30</td><td>Within <b>15 minutes before</b> the meal starts</td></tr></table>')
    page1 = (
        sec(1, 'Know your insulin', timing + p('Premixed insulin is usually given before breakfast and before dinner, as your doctor prescribes. Check the name on your pen or vial against this table. Always eat the meal you injected for.', 'nh-small'), divider=False)
        + sec(2, 'My insulin plan <em>(from my doctor)</em>',
              '<table class="nh-tbl"><tr><th>Insulin name</th><th>Dose</th><th>When</th><th>Pen or vial?</th></tr>'
              + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (f.i('n'), f.i('d'), f.i('t'), f.i('p')) for _ in range(4)) + '</table>'
              + f.line('Correction or sick-day instructions:', 's'), 'blue')
    )
    page2 = sec(3, 'Using an insulin <em>pen</em>', two(
        steps(['<b>Wash your hands.</b> Check the insulin name and the expiry date.',
               '<b>Cloudy insulin (NPH or premixed)?</b> Roll the pen between your hands 10 times, then tip it up and down 10 times, until evenly cloudy (Humulin labels).',
               '<b>Attach a new pen needle.</b> Shortest needles (4 mm) are recommended for most adults (FIT 2016).',
               '<b>Prime (safety test):</b> dial <b>2 units</b>, needle pointing up, press until a drop appears (insulin glargine pen leaflet). Repeat if no drop.',
               '<b>Dial your dose.</b>',
               '<b>Insert the needle straight in (90°)</b>; very thin people may need a pinched skin fold, as your nurse shows.',
               '<b>Press the button all the way and hold</b>, counting slowly to 10 (insulin glargine pen leaflet), then pull out.',
               '<b>Remove the needle</b> into the sharps container. Never store the pen with the needle on.']),
        box('red', 'Never share', p('“Pens should never be shared between patients, even if the needle is changed” (insulin aspart label). Hindi pwedeng ipahiram ang pen.'))
        + box('teal', 'Where to inject', ul(['<b>Abdomen</b> (away from the navel)', '<b>Thighs</b>', '<b>Upper arms</b>', '<b>Buttocks</b>'])
              + p('Rotate within the same area (insulin glargine label), each injection <b>at least 1 cm, about one adult finger-width, from the last</b> (FIT 2016). <b>Feel for lumps</b> (lipohypertrophy) each week: do not inject into them; insulin is absorbed unevenly there (FIT 2016).', 'nh-small'))), divider=False)
    page3 = (
        sec(4, 'Using a <em>vial and syringe</em>', two(
            steps(['Wash your hands; clean the vial top with alcohol.', 'Draw air into the syringe equal to your dose and inject it into the vial.',
                   'Turn the vial upside down and draw your dose; tap out air bubbles.',
                   '<b>Mixing NPH with regular?</b> Draw the <b>clear regular insulin first, then the cloudy NPH</b> (“clear before cloudy”, Humulin N label), and inject right away.',
                   'Inject straight in; leave the needle in about 10 seconds (insulin glargine label), then remove.']),
            box('amber', 'Do not mix these', p('Insulin glargine must not be mixed or diluted with any other insulin (label). Ask before mixing any insulins.'))), divider=False)
        + sec(5, 'Storing insulin in Philippine heat', two(
            ul(['<b>Unopened:</b> refrigerator, 2–8 °C. <b>Never freeze</b>; do not use insulin that was frozen.',
                '<b>In use:</b> at room temperature <b>up to 30 °C</b>, away from heat and light. Many Philippine rooms are hotter than 30 °C: keep it in the coolest spot, or in an insulated pouch.',
                '<b>Never</b> in a parked car, in direct sun, or near the stove.']),
            '<table class="nh-tbl"><tr><th>Insulin (label)</th><th>Use within, once opened</th></tr>'
            '<tr><td>Insulin aspart, insulin lispro, insulin glargine (vials and pens)</td><td>28 days</td></tr>'
            '<tr class="alt"><td>Human NPH: vial / pen</td><td>31 days / 14 days</td></tr>'
            '<tr><td>Human 70/30: vial / pen</td><td>31 days / 10 days</td></tr>'
            '<tr class="alt"><td>Aspart 70/30: vial / pen</td><td>28 days / 14 days</td></tr></table>'
            + p('Other brands: follow the leaflet. Write the date you opened it on the pen or vial.', 'nh-small')), 'amber')
    )
    page4 = (
        sec(6, 'Low blood sugar and the <em>15-15 rule</em>', two(
            ul(['<b>Signs:</b> shaking, sweating, fast heartbeat, hunger, headache, confusion. Below 70 mg/dL is low (ADA).',
                '<b>Take 15–20 g of fast sugar</b> (glucose tablets are preferred), <b>recheck after 15 minutes</b>, repeat if still low, then eat a meal or snack (ADA).',
                '<b>Cannot swallow or unconscious:</b> nothing by mouth; family gives glucagon if prescribed and calls 911.']),
            box('amber', 'Kidney disease raises the risk', p('Insulin is cleared partly by the kidneys, so it lasts longer as kidney function falls; insulin needs often drop (KDIGO 2022). Lows are more common on dialysis days and when meals are skipped. Tell your doctor about every low.'))), 'red', divider=False)
        + sec(7, 'Sick days, dialysis days and travel', ul([
            '<b>Sick day</b> (fever, vomiting, not eating): do not stop basal insulin on your own; check your sugar more often and call your team for dose changes.',
            '<b>Dialysis day:</b> your doctor may change the dose; check your sugar before and after the session.',
            '<b>Travel:</b> insulin, pen needles, meter and snacks in your hand luggage, in a cool pouch; a copy of “My insulin plan”.',
            '<b>Sharps:</b> used needles into a hard plastic bottle with a screw cap; ask your clinic how to dispose of it when full.']), 'teal')
        + sec(8, 'My insulin log', log_table(f, ['Date', 'Time', 'Sugar', 'Insulin and dose', 'Site', 'Notes / lows'], 9, 'g'), 'blue')
    )
    c = dict(drugs=[],
             gl=['<b>KDIGO 2022 (diabetes in CKD):</b> metformin (eGFR 30 or more) and an SGLT2 inhibitor (eGFR 20 or more) form the base; add a GLP-1 receptor agonist if targets are not met (1B); insulin when needed, with an individualized HbA1c target from below 6.5% to below 8.0% (1C).',
                 'Insulin clearance falls as kidney function declines; the insulin labels state that frequent glucose monitoring and dose adjustment may be necessary in renal impairment.',
                 '<b>ADA 2026:</b> hypoglycemia below 70 mg/dL is treated with 15–20 g of glucose, rechecked at 15 minutes; prescribe glucagon for people at risk of level 2 or 3 hypoglycemia.'],
             mon=['Glucose logs or CGM at each visit; HbA1c with its limits in advanced CKD and dialysis (KDIGO 2022).',
                  'Injection sites for lipohypertrophy at least yearly, more often if glucose is erratic (FIT 2016).',
                  'Review insulin doses after any fall in eGFR, a dialysis start or a change in dialysis schedule.'],
             pit=['Injecting into lipohypertrophy: erratic absorption and unexplained lows or highs.',
                  'Storing in-use pens in hot rooms or cars: loss of potency.',
                  'Not reducing doses as eGFR falls or on dialysis days.'],
             refer='Refer to diabetes education for injection technique and to endocrinology for recurrent hypoglycemia or unstable glucose despite adjustment.',
             links=[('drugs/insulin-glargine', 'Insulin glargine'), ('drugs/insulin-aspart', 'Insulin aspart'), ('drugs/insulin-lispro', 'Insulin lispro'),
                    ('drugs/isophane-insulin-human', 'NPH insulin'), ('drugs/regular-insulin-human', 'Regular insulin'), ('drugs/interactions', 'Interaction checker')])
    page5 = sec(9, 'For your <em>clinician</em>', p('For doctors, nurses and pharmacists. The Drug Index insulin pages carry the U.S. label text; their kidney tiles are not yet approved.', 'nh-small') + part5.clin_page(c), 'blue', divider=False)
    page6 = faq(10, [('Kailangan ko bang i-prime ang pen tuwing gagamit?', 'Yes. A 2-unit prime before every dose clears air and checks the needle (insulin glargine pen leaflet).'),
                     ('Can I reuse a pen needle?', 'No. A used needle is blunt and can carry germs; use a new one each time.'),
                     ('My insulin felt warm after a brownout. Is it OK?', 'If it was above 30 °C for a long time or looks different, ask your pharmacist before using it.'),
                     ('Why are my lows more frequent now?', 'Falling kidney function makes insulin last longer. Tell your doctor; the dose may need lowering.')],
                 ['Show me how you prime your pen.', 'What do you do if your sugar is 60 mg/dL?', 'Where will you keep your in-use pen at home?'])
    pages = [('Know Your Insulin; My Plan', page1), ('Using an Insulin Pen', page2), ('Vial and Syringe; Storage', page3),
             ('Lows, Sick Days and My Log', page4), ('For Your Clinician', page5), ('Questions and Teach-Back', page6)]
    rot_text = (box('teal', 'How to use the rotation map', ol([
        'Pick one area (for example, your belly) and divide it into <b>four parts</b> around the navel, as on the map.',
        'Use <b>one part for a week</b>, then move to the next part, always in the same direction (for example, clockwise) (Hirsch &amp; Strauss 2019, from the FIT 2016 recommendations).',
        'Inside that part, put each injection <b>at least 1 cm, about one adult finger-width, from the last one</b> (FIT 2016).',
        'Stay away from the navel, scars and bruised skin.']))
        + two(box('amber', 'Check for lumps', p('Look at and feel your injection areas. A rubbery, swollen or hard spot is a lump (lipohypertrophy): do not inject there, and tell your team. Insulin in a lump is absorbed slowly and unevenly. When you move to healthy skin, your doctor may <b>lower your dose</b> to prevent lows (FIT 2016; Hirsch &amp; Strauss 2019).')),
              box('blue', 'My rotation record', '<table class="nh-tbl"><tr><th>Week of</th><th>Area and part used</th></tr>'
                  + ''.join('<tr><td>%s</td><td>%s</td></tr>' % (f.i('wk'), f.i('ar')) for _ in range(4)) + '</table>')))
    rmap = fig_block('Where to inject and <em>how to rotate</em>', 'Injection sites and a rotation grid.', 'insulin-sites-rotation-map',
                     'Insulin injection sites on the body and a four-part rotation grid on the belly')
    figs = [pair_page('At a Glance; Pen Steps', [
        fig_block('Insulin, <em>at a glance</em>', 'The key messages of this handout in one picture.', 'va-rcm-insulin-injection-guide',
                  'Visual abstract: insulin injections at a glance'),
        fig_block('Using an insulin <em>pen</em>', 'The pen steps in order.', 'insulin-pen-steps', 'The insulin pen steps in order')]),
            ('Rotating Your Sites', rmap + '<div style="padding:1mm 14mm 0">' + rot_text + '</div>') if rmap else None]
    pages = with_figs(pages, figs)
    return m, pages, refs('KDIGO22DM', 'ADA6', 'ADA9', 'FRID', 'HIRSCH19', 'LANTUS', 'ASPART', 'LISPRO', 'HUMULINR', 'HUMULINN', 'HUMULIN7030', 'NOVOMIX', 'DRUGINDEX')
