"""Medicines That Protect My Kidneys and Heart (December 11, 2026; Dr. Rivero's priority 5 of six new handouts, built fourth).

One builder for build_protectmeds_handout.py, plus its clinical-usefulness content, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when imported. Kept unpublished (data/handouts.json published:false,
tile only in NEW-TILES.md) until Dr. Rivero signs off.

Brief (Dr. Rivero): why these medicines are prescribed even when you feel well; the protective pillars (ACE inhibitor
or ARB, SGLT2 inhibitor, finerenone, GLP-1 medicine, statin); for each what it protects, the benefit in real numbers,
what is monitored (potassium, creatinine, the expected early eGFR dip), side effects, when to pause (Sick-Day Card),
affordability, and a fill-in "My protective medicines" table. Sick-day rules stay in rcm-sick-day-medicine-card and
GLP-1 detail in guides/glp1-ozempic-ckd.

Facts and where they were checked (December 11, 2026):
- KDIGO 2024 CKD: RASi titrated to the maximum tolerated dose with albuminuria; SGLT2i for eGFR >= 20 (continue below
  20 until dialysis or transplant if tolerated); nonsteroidal MRA (finerenone) in T2D with ACR >= 30 mg/g and normal K;
  statin for adults >= 50 with CKD; continue RASi unless creatinine rises > 30% within 4 weeks; monitor K and creatinine
  2-4 weeks after starting or raising the dose.
- RENAAL (losartan, T2D nephropathy): 28% lower risk of ESKD, 16% lower primary composite (Brenner et al., 2001).
- DAPA-CKD (dapagliflozin, with or without diabetes): primary composite HR 0.61; NNT 19 over 2.4 years (Heerspink 2020).
- EMPA-KIDNEY (empagliflozin): kidney progression or CV death HR 0.72 (EMPA-KIDNEY Collaborative Group, 2023).
- FIDELIO-DKD (finerenone): kidney composite HR 0.82 (Bakris 2020). FIGARO-DKD: CV composite HR 0.87 (Pitt 2021).
- FLOW (semaglutide 1 mg weekly, T2D + CKD): major kidney events HR 0.76 (Perkovic et al., 2024).
- SHARP (simvastatin + ezetimibe in CKD): 17% fewer major atherosclerotic events (Baigent et al., 2011).
- SGLT2i expected initial eGFR dip of a few mL/min, then slower decline; finerenone and RASi raise potassium.
- PH registrations from the site's Drug Index (December 2026): losartan (Cozaar and many generics), telmisartan
  (Micardis and generics), dapagliflozin (Forxiga and over 100 generics), empagliflozin (several generics),
  finerenone (Firialta), semaglutide (Ozempic injection, Rybelsus tablets), atorvastatin (Lipitor and generics),
  rosuvastatin (Crestor and generics). All are prescription medicines and VAT-exempt.
- Senior citizen and PWD 20% discount plus VAT exemption on medicines (RA 9994, RA 10754).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps, lang4  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-kidney-heart-protective-medicines'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'KDIGO24CKD': 'Kidney Disease: Improving Global Outcomes (KDIGO) CKD Work Group. (2024). KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. <em>Kidney International</em>, <em>105</em>(4S), S117–S314. ' + doi('10.1016/j.kint.2023.10.018'),
 'RENAAL01': 'Brenner, B. M., Cooper, M. E., de Zeeuw, D., Keane, W. F., Mitch, W. E., Parving, H.-H., Remuzzi, G., Snapinn, S. M., Zhang, Z., &amp; Shahinfar, S. (2001). Effects of losartan on renal and cardiovascular outcomes in patients with type 2 diabetes and nephropathy. <em>New England Journal of Medicine</em>, <em>345</em>(12), 861–869. ' + doi('10.1056/NEJMoa011161'),
 'DAPACKD20': 'Heerspink, H. J. L., Stefánsson, B. V., Correa-Rotter, R., Chertow, G. M., Greene, T., Hou, F.-F., Mann, J. F. E., McMurray, J. J. V., Lindberg, M., Rossing, P., Sjöström, C. D., Toto, R. D., Langkilde, A.-M., &amp; Wheeler, D. C. (2020). Dapagliflozin in patients with chronic kidney disease. <em>New England Journal of Medicine</em>, <em>383</em>(15), 1436–1446. ' + doi('10.1056/NEJMoa2024816'),
 'EMPAK23': 'The EMPA-KIDNEY Collaborative Group. (2023). Empagliflozin in patients with chronic kidney disease. <em>New England Journal of Medicine</em>, <em>388</em>(2), 117–127. ' + doi('10.1056/NEJMoa2204233'),
 'FIDELIO20': 'Bakris, G. L., Agarwal, R., Anker, S. D., Pitt, B., Ruilope, L. M., Rossing, P., Kolkhof, P., Nowack, C., Schloemer, P., Joseph, A., &amp; Filippatos, G. (2020). Effect of finerenone on chronic kidney disease outcomes in type 2 diabetes. <em>New England Journal of Medicine</em>, <em>383</em>(23), 2219–2229. ' + doi('10.1056/NEJMoa2025845'),
 'FIGARO21': 'Pitt, B., Filippatos, G., Agarwal, R., Anker, S. D., Bakris, G. L., Rossing, P., Joseph, A., Kolkhof, P., Nowack, C., Schloemer, P., &amp; Ruilope, L. M. (2021). Cardiovascular events with finerenone in kidney disease and type 2 diabetes. <em>New England Journal of Medicine</em>, <em>385</em>(24), 2252–2263. ' + doi('10.1056/NEJMoa2110956'),
 'FLOW24': 'Perkovic, V., Tuttle, K. R., Rossing, P., Mahaffey, K. W., Mann, J. F. E., Bakris, G., Baeres, F. M. M., Idorn, T., Bosch-Traberg, H., Lausvig, N. L., &amp; Pratley, R. (2024). Effects of semaglutide on chronic kidney disease in patients with type 2 diabetes. <em>New England Journal of Medicine</em>, <em>391</em>(2), 109–121. ' + doi('10.1056/NEJMoa2403347'),
 'SHARP11': 'Baigent, C., Landray, M. J., Reith, C., Emberson, J., Wheeler, D. C., Tomson, C., Wanner, C., Krane, V., Cass, A., Craig, J., Neal, B., Jiang, L., Hooi, L. S., Levin, A., Agodoa, L., Gaziano, M., Kasiske, B., Walker, R., Massy, Z. A., … SHARP Investigators. (2011). The effects of lowering LDL cholesterol with simvastatin plus ezetimibe in patients with chronic kidney disease (Study of Heart and Renal Protection): A randomised placebo-controlled trial. <em>The Lancet</em>, <em>377</em>(9784), 2181–2192. ' + doi('10.1016/S0140-6736(11)60739-3'),
}
refs_b.RB.update(R)


def _dl(slug):
    return (ROOT / 'downloads' / (slug + '.html')).is_file()


def _more_guides():
    out = [('guides/slowing-ckd-progression', 'Slowing CKD progression'),
           ('guides/cardio-kidney-metabolic-syndrome', 'Heart, kidneys and metabolism'),
           ('guides/glp1-ozempic-ckd', 'GLP-1 medicines and the kidneys'),
           ('guides/medicines-and-your-kidneys', 'Medicines and your kidneys'),
           ('downloads/rcm-sick-day-medicine-card', 'Sick-day medicine card (handout)'),
           ('downloads/rcm-medication-list-wallet-card', 'Medication list and wallet card (handout)')]
    if _dl('rcm-ckd-what-now'):
        out.append(('downloads/rcm-ckd-what-now', 'I have CKD: what do I do now? (handout)'))
    return out


def fig(name, alt, cap):
    """A full-width picture block (1536 x 1024 art at 164 mm); floats as one block in the reflow."""
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:164mm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, cap))


def builder():
    f = Form('pm')
    m = dict(slug=SLUG,
             title='Medicines That Protect My Kidneys and Heart',
             doc_title='Medicines That Protect My Kidneys and Heart',
             subject='A plain-language guide for Filipino patients with chronic kidney disease and their families on the medicines that protect the kidneys and heart even when you feel well: ACE inhibitors and ARBs, SGLT2 inhibitors, finerenone, GLP-1 medicines and statins, with what each protects, the benefit in real numbers, the checks and side effects, when to pause, how to afford them, and a fill-in medicine table.',
             keywords='kidney protective medicines, ACE inhibitor, ARB, losartan, telmisartan, SGLT2 inhibitor, dapagliflozin, empagliflozin, finerenone, semaglutide, GLP-1, statin, atorvastatin, rosuvastatin, eGFR dip, potassium, sick day rules, CKD, diabetes, Philippines',
             guide='guides/slowing-ckd-progression',
             more_guides=_more_guides(),
             tools=[('guides/calc-sglt2i-eligibility', 'SGLT2 inhibitor eligibility check')],
             reviewed='December 11, 2026', reviewed_iso='2026-12-11',
             tag='Patient guide · Medicines', tag_color='green', emoji='💊',
             hero_title='Medicines That Protect<br><em>My Kidneys and Heart</em>',
             hero_sub='Why carry an umbrella when the sky is clear? Because the storm is coming whether you feel it or not.<br><em>These medicines work quietly, for years.</em>',
             stats=[('5', 'families of protective medicines'),
                    ('1 in 19', 'people with CKD spared a major kidney event or death over 2.4 years by dapagliflozin'),
                    ('2–4', 'weeks after starting: check potassium and creatinine')])

    why = two(ul([
        'In CKD, the filters work under <b>too much pressure</b>. Protein (albumin) leaks into the urine, and scarring slowly builds up, usually without symptoms.',
        'The same high pressure, sugar, and inflammation also damage the <b>heart and blood vessels</b>. People with CKD are more likely to have a heart attack or stroke than to need dialysis.']),
        ul([
        'Protective medicines <b>lower the pressure inside the filters</b>, reduce the leak, calm inflammation and protect the heart.',
        'You will not feel them working. The proof is in your numbers: <b>urine albumin going down</b>, eGFR holding steady, blood pressure on target.',
        'They work best when started early and <b>taken every day, for years</b>.']))
    s1 = sec(1, 'Why take medicines <em>when I feel well?</em>', why, 'green', divider=False)
    tbl = ('<table class="nh-tbl"><tr><th style="width:34mm">Medicine family</th><th style="width:46mm">Examples (Philippine brands)</th><th>What it protects</th><th style="width:38mm">Main checks</th></tr>'
           '<tr><td class="lbl">ACE inhibitor or ARB</td><td>losartan (Cozaar), telmisartan (Micardis), and many generics</td><td>Lowers filter pressure and the albumin leak; lowers blood pressure.</td><td>Potassium, creatinine; dizziness; cough (ACE inhibitors)</td></tr>'
           '<tr class="alt"><td class="lbl">SGLT2 inhibitor</td><td>dapagliflozin (Forxiga and over 100 generics), empagliflozin (generics)</td><td>Slows CKD with or without diabetes; fewer heart failure admissions.</td><td>Genital hygiene; fluids; pause when sick</td></tr>'
           '<tr><td class="lbl">Finerenone</td><td>finerenone (Firialta)</td><td>For type 2 diabetes with albumin in the urine: calms inflammation and scarring in kidney and heart.</td><td>Potassium</td></tr>'
           '<tr class="alt"><td class="lbl">GLP-1 medicine</td><td>semaglutide (Ozempic injection, Rybelsus tablets)</td><td>For type 2 diabetes: kidney and heart protection, lower sugar and weight.</td><td>Nausea; eat slowly; pause with vomiting</td></tr>'
           '<tr><td class="lbl">Statin</td><td>atorvastatin (Lipitor), rosuvastatin (Crestor), and generics</td><td>Lowers LDL cholesterol; fewer heart attacks and strokes.</td><td>Muscle aches</td></tr></table>')
    s2 = sec(2, 'The protective <em>medicine families</em>',
             p('Not everyone needs all five. Your doctor chooses based on your urine albumin, eGFR, diabetes, blood pressure, potassium and heart risk.') + tbl, 'teal')
    page1 = (s1 + fig('pillars', 'Five protective medicine families shown as pillars holding up a roof over the kidney and heart: ACE inhibitor or ARB, SGLT2 inhibitor, finerenone, GLP-1 medicine and statin.',
                      '<b>The protective pillars.</b> Each one holds up a different part of the roof.')
             + s2 + fig('how-they-work', 'How each medicine works: ARB relaxes the outflow vessel of the filter, SGLT2 inhibitor narrows the inflow, finerenone calms inflammation and scarring, GLP-1 medicine lowers sugar and weight, statin stabilizes plaque.',
                        '<b>How they work.</b> Different targets, so they add up.'))

    nums = ('<table class="nh-tbl"><tr><th style="width:42mm">Study (medicine)</th><th>Who took part</th><th>What happened</th></tr>'
            '<tr><td class="lbl">RENAAL (losartan)</td><td>Type 2 diabetes with kidney disease</td><td><b>28% lower</b> risk of reaching kidney failure.</td></tr>'
            '<tr class="alt"><td class="lbl">DAPA-CKD (dapagliflozin)</td><td>CKD with or without diabetes</td><td><b>39% lower</b> risk of major kidney decline, kidney failure or death. Treating <b>19 people for 2.4 years</b> prevented one such event.</td></tr>'
            '<tr><td class="lbl">EMPA-KIDNEY (empagliflozin)</td><td>CKD with or without diabetes</td><td><b>28% lower</b> risk of kidney progression or death from heart disease.</td></tr>'
            '<tr class="alt"><td class="lbl">FIDELIO and FIGARO (finerenone)</td><td>Type 2 diabetes with albumin in the urine</td><td><b>18% lower</b> risk of kidney decline; <b>13% lower</b> risk of heart events.</td></tr>'
            '<tr><td class="lbl">FLOW (semaglutide)</td><td>Type 2 diabetes with CKD</td><td><b>24% lower</b> risk of major kidney events.</td></tr>'
            '<tr class="alt"><td class="lbl">SHARP (statin plus ezetimibe)</td><td>CKD, including dialysis</td><td><b>17% fewer</b> heart attacks, strokes and artery procedures.</td></tr></table>')
    s3 = sec(3, 'The benefit <em>in real numbers</em>',
             p('These are results from large trials, on top of usual care. A lower risk does not mean zero risk; it means many people are spared a bad outcome they would otherwise have had.') + nums, 'blue')
    dip = two(ul([
        'When you start an ACE inhibitor, ARB or SGLT2 inhibitor, your <b>eGFR often drops a little</b> in the first weeks.',
        'This is <b>expected</b>: the filters are working under less pressure. After the dip, the eGFR usually falls <b>more slowly</b> than before.']),
        ul([
        'Your doctor checks your <b>creatinine and potassium 2 to 4 weeks</b> after starting or raising the dose.',
        'A small dip is <b>not a reason to stop</b>. A large rise in creatinine (more than about 30%) needs a check for dehydration, other medicines or a narrowed kidney artery.',
        '<b>Do not stop on your own</b> because a lab result looks worse. Call your doctor.']))
    s4 = sec(4, 'The <em>expected early dip</em>', dip, 'amber')
    page2 = (s3 + fig('numbers', 'Picture of the trial results: groups of people with fewer reaching kidney failure or heart events on each protective medicine.',
                      '<b>The benefit in real numbers.</b> Results from large trials of each medicine family.')
             + s4 + fig('dip', 'A graph of eGFR over time: a small early dip after starting the medicine, then a flatter line than without it.',
                        '<b>The early dip is expected.</b> The line that matters is the long one.'))

    side = ('<table class="nh-tbl"><tr><th style="width:36mm">Medicine</th><th>Common side effects</th><th>What to do</th></tr>'
            '<tr><td class="lbl">ACE inhibitor or ARB</td><td>Dizziness on standing; dry cough (ACE inhibitors); high potassium</td><td>Stand up slowly. Report a cough. Follow your potassium food advice and get your blood test.</td></tr>'
            '<tr class="alt"><td class="lbl">SGLT2 inhibitor</td><td>More urination; genital yeast infection; dizziness; rarely ketoacidosis</td><td>Wash daily and keep dry. Drink to thirst. Stop 3 days before planned surgery and on sick days.</td></tr>'
            '<tr><td class="lbl">Finerenone</td><td>High potassium</td><td>Get your potassium checked as scheduled; avoid salt substitutes (potassium chloride).</td></tr>'
            '<tr class="alt"><td class="lbl">GLP-1 medicine</td><td>Nausea, fullness, constipation or diarrhea</td><td>Eat small meals slowly; the dose is raised step by step. Pause and call if vomiting.</td></tr>'
            '<tr><td class="lbl">Statin</td><td>Muscle aches (uncommon)</td><td>Report aches; your doctor can change the dose or the statin.</td></tr></table>')
    s5 = sec(5, 'Checks and <em>side effects</em>', side, 'teal')
    sick = two(box('red', 'Pause these when you are sick', ul([
                   'If you have <b>vomiting, diarrhea or fever</b> and cannot eat or drink normally: pause your ACE inhibitor or ARB, SGLT2 inhibitor, finerenone, diuretic (water pill) and metformin.',
                   'Also pause your <b>GLP-1 medicine</b> if you are vomiting.',
                   '<b>Restart</b> 24 to 48 hours after you are eating and drinking normally again.',
                   'Call your doctor if you are not better in 48 hours, or if you are dizzy or passing very little urine.'])),
               box('green', 'Keep taking', ul([
                   'Your <b>statin</b> and most other medicines, unless your doctor says otherwise.',
                   'Insulin: <b>do not stop it</b>; check your sugar more often and ask about the dose.',
                   'Use the <b>Sick-Day Medicine Card</b> to write your own list. Keep it with your medicines.'])))
    s6 = sec(6, 'When to <em>pause</em>', sick, 'red')
    page3 = (s5 + fig('checks', 'The checks for each medicine: potassium and creatinine blood tests, blood pressure at home, genital hygiene, eating slowly, and reporting muscle aches.',
                      '<b>Checks and side effects.</b> Most are mild and manageable.')
             + s6 + fig('sick-day', 'Sick-day rules: when vomiting, diarrhea or fever stop you eating and drinking, pause certain medicines, then restart after 24 to 48 hours of eating normally.',
                        '<b>Sick-day rules.</b> Pause, drink, call, and restart.'))

    well = two(box('teal', 'Taking them well, every day', ul([
                   'Take them at the <b>same time each day</b>; link them to a habit such as breakfast or brushing your teeth.',
                   'Use a <b>pill box</b> with days of the week, and refill it once a week.',
                   'Watch for <b>combination pills</b> (for example losartan with a water pill, or dapagliflozin with metformin) so you do not take the same medicine twice.',
                   'Check your <b>blood pressure at home</b> and bring the log to each visit.',
                   'Missed a dose? Take it when you remember the same day; never take two doses together.'])),
               box('green', 'Tell every doctor, dentist and pharmacist', ul([
                   '“I have kidney disease and I take these protective medicines.” Show your <b>medicine list</b> or wallet card.',
                   'Ask before any <b>painkiller</b>: NSAIDs such as mefenamic acid, ibuprofen and naproxen can undo the protection and raise potassium.',
                   'Ask before <b>contrast dye</b>, surgery or a procedure: some medicines are paused for a few days.',
                   'Ask before any <b>potassium supplement, salt substitute or herbal product</b>.'])))
    s6b = sec(7, 'Taking them <em>well</em>', well, 'teal')
    cost = two(box('blue', 'Making them affordable', ul([
                   'Ask for the <b>generic</b>. Losartan, telmisartan, dapagliflozin, atorvastatin and rosuvastatin all have many generics in the Philippines.',
                   'Seniors and persons with disability get a <b>20% discount and VAT exemption</b> on medicines; bring your ID and booklet.',
                   'Ask your doctor about <b>samples, patient programs</b> and the hospital or LGU pharmacy, and the Malasakit Center for hospital medicines.',
                   'If you can afford only some, <b>ask: “Which one matters most for me?”</b> Do not skip or split doses on your own.'])),
               box('amber', 'Myths and facts', ul([
                   '<b>Myth:</b> blood pressure pills damage the kidneys. <b>Fact:</b> ACE inhibitors and ARBs protect them; the early creatinine rise is expected.',
                   '<b>Myth:</b> “diabetes pills” are only for diabetes. <b>Fact:</b> SGLT2 inhibitors protect the kidneys and heart in people without diabetes too.',
                   '<b>Myth:</b> I feel fine, so I can stop. <b>Fact:</b> the protection stops when the medicine stops.',
                   '<b>Myth:</b> herbal products are safer. <b>Fact:</b> many are untested and some harm the kidneys.'])))
    s7 = sec(8, 'Affordability, <em>myths and facts</em>', cost, 'blue')
    tab = ('<table class="nh-tbl"><tr><th style="width:44mm">Medicine and dose</th><th style="width:40mm">What it protects</th><th>When I take it</th><th style="width:34mm">Next lab check</th></tr>'
           + ''.join('<tr%s><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (' class="alt"' if k % 2 else '', f.i('m'), f.i('w'), f.i('t'), f.i('l')) for k in range(6))
           + '</table>')
    s8 = sec(9, 'My <em>protective medicines</em>', tab, 'green')
    qs = f.chklist(['Which protective medicines are right for me, and why?', 'What is my urine albumin now, and my target?',
                    'When is my next potassium and creatinine check?', 'What should I pause on sick days?',
                    'Is there a generic or a cheaper option?', 'If I can afford only one, which one?'])
    s9 = sec(10, 'Questions to ask <em>your doctor</em>', qs, 'teal')
    s10 = sec(11, 'Remember', lang4('Take your protective medicines every day, even when you feel well. Pause them only on sick days, and restart when you are eating again.',
                                    'Inumin araw-araw ang iyong gamot na pamprotekta, kahit maayos ang pakiramdam. Itigil lamang kapag may sakit, at ituloy muli kapag nakakakain na.',
                                    'Imna adlaw-adlaw ang imong tambal nga panalipod, bisan maayo ang imong pamati. Hunonga lang kung nasakit, ug ipadayon pag makakaon na.',
                                    'Inuman mu aldo-aldo ding gamot mu a pamanyaga, agyang masalese ya ing pamakiramdam mu. Pundatan mu mu nung masakit ka, at ituloy mu pasibayu nung makapangan ka na.'),
                'blue')
    page4 = (s6b + fig('every-day', 'Taking protective medicines well: same time each day, a weekly pill box, a home blood pressure log, and showing the medicine list to every doctor and pharmacist.',
                         '<b>Taking them well.</b> A daily habit and a list you always carry.') + s7 + s8 + s9 + s10)
    pages = [('Why and Which Medicines', page1), ('The Benefit and the Early Dip', page2),
             ('Checks, Side Effects and Sick Days', page3), ('Affordability and My Medicines', page4)]
    return m, pages, [refs_b.RB[k] for k in ('KDIGO24CKD', 'RENAAL01', 'DAPACKD20', 'EMPAK23', 'FIDELIO20', 'FIGARO21', 'FLOW24', 'SHARP11')]


CT.C[SLUG] = dict(
    example=('A worked example: Mang Lito, 55',
             '<p>Lito, a tricycle driver in Iloilo, has type 2 diabetes and high blood pressure. His eGFR was <b>52</b> and his urine albumin <b>610 mg/g</b>. He felt well and wondered why he needed more pills.</p>'
             '<ul><li>His doctor raised his <b>losartan</b> to the full dose and added a generic <b>dapagliflozin</b>. Two weeks later his eGFR was <b>47</b> and his potassium <b>4.9</b>: the expected dip. Both were continued.</li>'
             '<li>At three months his urine albumin had fallen to <b>240 mg/g</b> and his home blood pressure averaged 128/78. Finerenone was added, with a potassium check after 4 weeks.</li>'
             '<li>When he had diarrhea after a fiesta, he used his Sick-Day Card: he paused losartan, dapagliflozin, finerenone and metformin for two days and restarted once eating normally.</li>'
             '<li>A year later his eGFR was <b>46</b>, stable after the early dip, and he had no hospital stays.</li></ul>'),
    faq=[('Will these medicines lower my blood pressure too much?', 'They can cause dizziness on standing at first. Check your blood pressure at home and tell your doctor if it is often below 100 or you feel faint.'),
         ('Can I take them if I am not diabetic?', 'Yes. ACE inhibitors or ARBs and SGLT2 inhibitors protect the kidneys with or without diabetes. Finerenone and semaglutide were tested in type 2 diabetes.'),
         ('Do I stop them when I start dialysis?', 'Some are continued, some are stopped. Your nephrologist reviews each one when dialysis starts.'),
         ('Why did my creatinine go up after starting?', 'A small rise is expected and shows the medicine is lowering pressure in the filters. Your doctor checks that it stays within the expected range.')],
    clin=[('Guideline positions', [
            'KDIGO 2024 CKD: RASi titrated to maximum tolerated dose for A2–A3 albuminuria (with or without diabetes; A2 in diabetes); SGLT2i for eGFR ≥ 20 with ACR ≥ 200 mg/g or heart failure, and reasonable at lower ACR; continue SGLT2i below eGFR 20 until KRT if tolerated; ns-MRA (finerenone) in T2D with ACR ≥ 30 mg/g and normal potassium despite RASi; statin (± ezetimibe) for adults ≥ 50 with eGFR < 60.',
            'Monitoring: K and creatinine 2–4 weeks after starting or titrating RASi or finerenone; continue RASi unless creatinine rises > 30% within 4 weeks; manage hyperkalemia (diet, diuretic, potassium binder) before stopping RASi. The SGLT2i acute eGFR dip of ~3–5 mL/min is hemodynamic and not a reason to stop.',
            'GLP-1 RA (semaglutide) in T2D + CKD: FLOW, major kidney events HR 0.76. Combination therapy (CONFIDENCE, 2025: finerenone + empagliflozin) gave greater albuminuria reduction than either alone.']),
          ('Practical points (Philippines)', [
            'Generic dapagliflozin (over 100 registrations), losartan, telmisartan, atorvastatin and rosuvastatin are widely available; finerenone (Firialta) and semaglutide (Ozempic, Rybelsus) are costlier. Prioritize RASi + SGLT2i + statin when cost-limited, and document the reason when a pillar is deferred.',
            'Write a sick-day plan (SADMANS) for every patient started on these medicines; hold SGLT2i 3 days before elective surgery.'])],
    links=[('guides/slowing-ckd-progression', 'Slowing CKD progression'), ('guides/glp1-ozempic-ckd', 'GLP-1 medicines in CKD'),
           ('guides/calc-sglt2i-eligibility', 'SGLT2i eligibility check'), ('guides/cardio-kidney-metabolic-syndrome', 'Cardio-kidney-metabolic syndrome')],
    qr=('guides/slowing-ckd-progression', 'Read the Slowing CKD Progression guide'),
    refs=[])
