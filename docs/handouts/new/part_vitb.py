"""B vitamins in kidney disease: when you need them and when you do not (December 8, 2026; Dr. Rivero asked).

One builder for build_vitb_handout.py, plus its clinical-usefulness content and references, registered into
docs/handouts/clinical_b (content.C, refs_b.RB) when this module is imported. Kept unpublished (no tile, no
data/handouts.json entry) until Dr. Rivero signs off.

Facts and where they were checked (December 8, 2026):
- KDOQI 2020 nutrition guideline (Ikizler et al., 2020): folate, vitamin B12 and/or B-complex to correct deficiency or
  insufficiency based on clinical signs (2B); do NOT routinely give folic acid with or without B-complex for
  hyperhomocysteinemia, because it does not reduce vascular events (1A); a multivitamin with all water-soluble vitamins is
  reasonable for people with inadequate intake (opinion); vitamin C intake to the recommended amount (opinion).
- HOST (Jamison et al., 2007, PMID 17848650): 2,056 adults, advanced CKD or dialysis; folic acid 40 mg, B6 100 mg,
  B12 2 mg; homocysteine fell 25.8%; deaths 448 vs 436 (HR 1.04, 0.91-1.18).
- FAVORIT (Bostom et al., 2011, PMID 21482964): 4,110 transplant recipients, high- vs low-dose folic acid/B6/B12;
  composite CVD HR 0.99 (0.84-1.17); deaths HR 1.04; dialysis-dependent kidney failure HR 1.15.
- DIVINe (House et al., 2010, PMID 20424250): 238 with diabetic nephropathy; folic acid 2.5 mg, B6 25 mg, B12 1 mg;
  GFR fell 16.5 vs 10.7 mL/min/1.73 m2 at 36 months; vascular composite HR 2.0 (1.0-4.0).
- Metformin and B12: DPPOS (Aroda et al., 2016, PMID 26900641): low or borderline B12 (<= 298 pg/mL) 20.3% vs 15.6% at
  13 years; ADA Standards of Care 2026, section 9 (PMID 41358900): periodic B12 measurement on long-term metformin,
  especially with peripheral neuropathy.
- Vitamin B6: Australian TGA safety alert (rules from March 1, 2023): neuropathy warning above 10 mg/day, can occur below
  50 mg/day; maximum adult dose per product cut from 200 to 100 mg. Philippine B1-B6-B12 products in the Drug Index are
  registered at 5 to 300 mg of B6 per tablet (drugs/b12-b6-thiamine, cyanocobalamin-pyridoxine-thiamine).
- Site guides used: tuberculosis-kidney-disease (pyridoxine 25-50 mg/day with isoniazid), filipino-diabetic-diet
  (B12 on long-term metformin), ckd-and-pregnancy (folic acid before conception), dialysis-cramps-stasis-pigmentation and
  eating-on-dialysis (renal B-complex with C, no vitamin A), vitamin-b1-niacin-kidney-care (thiamine, niacin).
- No renal-specific B-complex brand was verified as registered with the FDA Philippines, so none is named.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi, url  # noqa: E402

VB = 'wgmr-vitamin-b-kidney-disease'

R = {
 'KDOQI20': 'Ikizler, T. A., Burrowes, J. D., Byham-Gray, L. D., Campbell, K. L., Carrero, J.-J., Chan, W., Fouque, D., Friedman, A. N., Ghaddar, S., Goldstein-Fuchs, D. J., Kaysen, G. A., Kopple, J. D., Teta, D., Yee-Moon Wang, A., &amp; Cuppari, L. (2020). KDOQI clinical practice guideline for nutrition in CKD: 2020 update. <em>American Journal of Kidney Diseases</em>, <em>76</em>(3 Suppl 1), S1–S107. ' + doi('10.1053/j.ajkd.2020.05.006'),
 'HOST07': 'Jamison, R. L., Hartigan, P., Kaufman, J. S., Goldfarb, D. S., Warren, S. R., Guarino, P. D., Gaziano, J. M., &amp; Veterans Affairs Site Investigators. (2007). Effect of homocysteine lowering on mortality and vascular disease in advanced chronic kidney disease and end-stage renal disease: A randomized controlled trial. <em>JAMA</em>, <em>298</em>(10), 1163–1170. ' + doi('10.1001/jama.298.10.1163'),
 'FAVORIT11': 'Bostom, A. G., Carpenter, M. A., Kusek, J. W., Levey, A. S., Hunsicker, L., Pfeffer, M. A., Selhub, J., Jacques, P. F., Cole, E., Gravens-Mueller, L., House, A. A., Kew, C., McKenney, J. L., Pacheco-Silva, A., Pesavento, T., Pirsch, J., Smith, S., Solomon, S., &amp; Weir, M. (2011). Homocysteine-lowering and cardiovascular disease outcomes in kidney transplant recipients: Primary results from the Folic Acid for Vascular Outcome Reduction in Transplantation trial. <em>Circulation</em>, <em>123</em>(16), 1763–1770. ' + doi('10.1161/CIRCULATIONAHA.110.000588'),
 'DIVINE10': 'House, A. A., Eliasziw, M., Cattran, D. C., Churchill, D. N., Oliver, M. J., Fine, A., Dresser, G. K., &amp; Spence, J. D. (2010). Effect of B-vitamin therapy on progression of diabetic nephropathy: A randomized controlled trial. <em>JAMA</em>, <em>303</em>(16), 1603–1609. ' + doi('10.1001/jama.2010.490'),
 'ARODA16': 'Aroda, V. R., Edelstein, S. L., Goldberg, R. B., Knowler, W. C., Marcovina, S. M., Orchard, T. J., Bray, G. A., Schade, D. S., Temprosa, M. G., White, N. H., Crandall, J. P., &amp; Diabetes Prevention Program Research Group. (2016). Long-term metformin use and vitamin B12 deficiency in the Diabetes Prevention Program Outcomes Study. <em>The Journal of Clinical Endocrinology &amp; Metabolism</em>, <em>101</em>(4), 1754–1761. ' + doi('10.1210/jc.2015-3754'),
 'ADA26S9': 'American Diabetes Association Professional Practice Committee for Diabetes. (2026). 9. Pharmacologic approaches to glycemic treatment: Standards of care in diabetes—2026. <em>Diabetes Care</em>, <em>49</em>(Suppl 1), S183–S215. ' + doi('10.2337/dc26-S009'),
 'JANKOWSKA17': 'Jankowska, M., Lichodziejewska-Niemierko, M., Rutkowski, B., Dębska-Ślizień, A., &amp; Małgorzewicz, S. (2017). Water soluble vitamins and peritoneal dialysis: State of the art. <em>Clinical Nutrition</em>, <em>36</em>(6), 1483–1489. ' + doi('10.1016/j.clnu.2016.12.021'),
 'KEDZIERSKA23': 'Kędzierska-Kapuza, K., Szczuko, U., Stolińska, H., Bakaloudi, D. R., Wierzba, W., &amp; Szczuko, M. (2023). Demand for water-soluble vitamins in a group of patients with CKD versus interventions and supplementation: A systematic review. <em>Nutrients</em>, <em>15</em>(4), 860. ' + doi('10.3390/nu15040860'),
 'TGAB6': 'Therapeutic Goods Administration. (2023). <em>Health supplements containing vitamin B6 can cause peripheral neuropathy</em> [Safety alert]. ' + url('https://www.tga.gov.au/news/safety-alerts/health-supplements-containing-vitamin-b6-can-cause-peripheral-neuropathy'),
}
refs_b.RB.update(R)


def refs(*keys):
    return [refs_b.RB[k] for k in keys]


def builder():
    f = Form('vb')
    m = dict(slug=VB,
             title='B Vitamins and Your Kidneys: When You Need Them and When You Do Not',
             doc_title='B Vitamins and Your Kidneys',
             subject='A plain-language guide to B vitamins in kidney disease for Filipino patients and families: who needs a renal B-complex with vitamin C (dialysis), when to test vitamin B12 and folate (metformin, anemia, numbness), vitamin B6 with isoniazid, folic acid before pregnancy, why ordinary multivitamins with vitamin A and high-dose vitamin B6 can harm, and why high-dose B vitamins to lower homocysteine did not protect the heart or kidneys in large trials (KDOQI 2020).',
             keywords='vitamin B, B-complex, renal vitamin, dialysis vitamins, vitamin B12, folic acid, folate, vitamin B6, pyridoxine, thiamine, homocysteine, metformin, isoniazid, vitamin A, chronic kidney disease, hemodialysis, peritoneal dialysis, Philippines',
             guide='guides/vitamin-b1-niacin-kidney-care',
             more_guides=[('guides/anemia-management', 'Anemia in kidney disease'), ('guides/eating-on-dialysis', 'Eating well on dialysis'),
                          ('guides/filipino-diabetic-diet', 'Filipino diabetic diet (metformin and B12)'), ('guides/tuberculosis-kidney-disease', 'Tuberculosis and the kidney (B6 with isoniazid)'),
                          ('guides/ckd-and-pregnancy', 'Pregnancy and CKD (folic acid)'), ('guides/herbal-nephropathy', 'Herbs and supplements that harm kidneys'),
                          ('downloads/wgmr-medication-list-wallet-card', 'Medication list and wallet card')],
             tools=[('drugs/vitamin-b-complex', 'Drug Index: vitamin B-complex'), ('drugs/folic-acid', 'Drug Index: folic acid'),
                    ('drugs/cyanocobalamin', 'Drug Index: vitamin B12'), ('drugs/pyridoxine', 'Drug Index: vitamin B6'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter')],
             reviewed='December 8, 2026', reviewed_iso='2026-12-08',
             tag='Patient guide · Vitamins', tag_color='teal', emoji='💊',
             hero_title='B Vitamins and Your Kidneys:<br><em>When You Need Them, When You Don’t</em>',
             hero_sub='Who needs a kidney-safe B-complex, which tests to ask for, and why more B vitamins are not better.<br><em>Bring every vitamin box to your clinic</em> before you buy another.',
             stats=[('Daily', 'renal B-complex with vitamin C for most people on dialysis'), ('Test', 'vitamin B12 on long-term metformin'),
                    ('0', 'heart or kidney benefit from high-dose B vitamins in 3 large trials')])

    if exists('downloads/wgmr-vitamin-d-kidney-disease'):  # sibling handout (vitamin D thread, Dec 8 2026)
        m['more_guides'].insert(0, ('downloads/wgmr-vitamin-d-kidney-disease', 'Vitamin D handout'))

    what = ('<table class="nh-tbl"><tr><th style="width:36mm">Vitamin</th><th>What it does</th><th style="width:52mm">Filipino food sources*</th></tr>'
            '<tr><td class="lbl">B1 (thiamine)</td><td>Turns food into energy for the brain, heart and nerves.</td><td>Pork, eggs, monggo</td></tr>'
            '<tr class="alt"><td class="lbl">B6 (pyridoxine)</td><td>Helps make blood and brain chemicals; protects nerves.</td><td>Chicken, fish, banana</td></tr>'
            '<tr><td class="lbl">Folate (B9, folic acid)</td><td>Builds new red blood cells and a baby’s spine.</td><td>Malunggay, kangkong, monggo, eggs</td></tr>'
            '<tr class="alt"><td class="lbl">B12 (cobalamin)</td><td>Builds red blood cells; keeps nerves and memory working.</td><td>Fish, eggs, meat, milk (not in plants)</td></tr>'
            '</table>'
            + p('*Banana, monggo and green leafy vegetables are high in potassium, and monggo and eggs carry phosphorus. Your dietitian sets the portions that fit your stage.', 'nh-small'))
    need = box('green', 'Usually needed', ul([
        '<b>On hemodialysis or peritoneal dialysis:</b> one <b>renal B-complex with vitamin C</b> every day, as your nephrologist prescribes.',
        '<b>A blood test shows low B12 or folate</b>, often with large red blood cells on the complete blood count (CBC).',
        '<b>Long-term metformin</b>, or numbness of the feet: ask for a <b>B12 test</b> first.',
        '<b>Isoniazid for tuberculosis (TB):</b> vitamin B6 is given with it.',
        '<b>Planning a pregnancy:</b> folic acid, at the dose your doctor sets.',
        '<b>Hardly eating</b>, vomiting for days, or after weight-loss surgery: vitamin B1 may be needed.',
        '<b>No meat, fish, eggs or milk</b> (strict vegetarian): B12.']))
    notneed = box('amber', 'Usually not needed', ul([
        '<b>“For the heart”</b> or to lower homocysteine: large trials found no benefit (section 7).',
        '<b>“Pampalakas”</b> or for energy, when you eat well and your blood tests are normal.',
        '<b>Early CKD with a good diet:</b> food gives enough. Supplements are for a real need.',
        '<b>Niacin (B3) pills</b> for cholesterol: no longer used with a statin.',
        '<b>“Nerve vitamin” tablets with 100 mg or more of B6</b>, month after month, unless your doctor prescribes them for a reason.']))
    page1 = (sec(1, 'What B vitamins <em>do</em>', what, divider=False)
             + sec(2, 'Needed or not? <em>The short answer</em>', two(need, notneed), 'teal'))

    why_dial = ul([
        'B vitamins and vitamin C <b>dissolve in water</b>. Your kidneys used to keep them; now <b>dialysis washes some out</b> with each session or exchange, B1, B6, folate and vitamin C most of all.',
        'The kidney diet limits many fruits, vegetables, beans and whole grains for potassium and phosphorus, so <b>you eat less of them</b>.',
        'Poor appetite, nausea and missed meals on dialysis days lower intake further.',
        'For people whose diet falls short, kidney nutrition guidelines advise a supplement with all the water-soluble vitamins (KDOQI, Ikizler et al., 2020).'])
    how = ul([
        '<b>One tablet a day</b>, or as your nephrologist prescribes. On dialysis days, take it <b>after</b> your session.',
        'A <b>renal vitamin</b> has the B vitamins, folic acid and modest vitamin C, with <b>no vitamin A</b>. Not every drugstore here sells one.',
        'Many nephrologists here prescribe a <b>B-complex with iron</b>. Take it only as prescribed (your iron is checked first), add no other iron, and take it <b>apart from binders, calcium or antacids</b>. Check any product in the <b>Drug Index</b> first.'])
    label = ('<table class="nh-tbl"><tr><th style="width:50mm">On the label</th><th>What to do</th></tr>'
             '<tr><td class="lbl">Vitamin A (retinol)</td><td><b>Avoid on dialysis</b> unless your doctor says yes: the kidneys can no longer clear it, and it builds up.</td></tr>'
             '<tr class="alt"><td class="lbl">Vitamin C 500 mg or more</td><td><b>Ask first.</b> High doses turn into oxalate, which can form crystals in the kidneys and vessels.</td></tr>'
             '<tr><td class="lbl">Potassium, phosphorus, magnesium</td><td><b>Ask first.</b> These are the minerals your diet already limits.</td></tr>'
             '<tr class="alt"><td class="lbl">Vitamin B6 100 mg or more</td><td><b>Ask first.</b> Taken for months, high-dose B6 can itself cause numbness and burning feet.</td></tr>'
             '<tr><td class="lbl">Iron (ferrous ...)</td><td><b>Only if prescribed:</b> your doctor checks your iron first.</td></tr>'
             '<tr class="alt"><td class="lbl">Herbs, “kidney cleanse”, “detox”</td><td><b>Avoid</b>, or show your nephrologist first.</td></tr></table>')
    page2 = (sec(3, 'On dialysis: why a <em>renal vitamin</em>', why_dial + box('teal', 'How to take it', how), divider=False)
             + sec(4, 'Read the label <em>before you buy</em>', label
                   + p('Ordinary multivitamins (the kind sold for energy, beauty or seniors) often contain vitamin A and minerals. They are not made for kidney failure.', 'nh-small'), 'amber'))

    b12 = ul([
        '<b>Signs of low B12:</b> tiredness and paleness, numbness or tingling of the feet and hands, unsteady walking, a sore red tongue, poor memory or low mood.',
        '<b>Metformin</b> lowers B12 over the years. In a large U.S. study, <b>1 in 5</b> people on metformin for 13 years had a low or borderline B12 level (Aroda et al., 2016). Diabetes guidelines advise checking B12 from time to time, especially with numb feet (American Diabetes Association, 2026).',
        '<b>Do not stop metformin on your own.</b> Your doctor checks the dose against your kidney function (eGFR).',
        '<b>Folic acid can hide low B12.</b> It can fix the blood count while nerve damage from low B12 goes on. That is why your doctor checks B12 before giving high-dose folic acid.',
        '<b>If B12 or folate is low,</b> your doctor prescribes tablets or injections and rechecks the level. Treat the deficiency; do not guess.'])
    special = ul([
        '<b>Isoniazid for TB</b> (including preventive treatment) uses up B6. Take the vitamin B6 your doctor prescribes with it, usually 25 to 50 mg a day in kidney disease.',
        '<b>Before pregnancy:</b> start folic acid before you try to conceive; CKD often needs a higher dose than the usual prenatal tablet. Your doctor sets it.',
        '<b>Thiamine (B1):</b> if you cannot eat for days, vomit often, or had weight-loss surgery, tell your doctor. Low B1 can cause belly pain, confusion or heart failure, and is quickly treated.'])
    sec_b12 = sec(5, 'B12 and folate: <em>test, don’t guess</em>', b12, 'teal')
    sec_special = sec(6, 'Special cases: <em>TB medicine, pregnancy, not eating</em>', special, 'blue', divider=False)
    page3 = sec_b12 + sec_special

    trials = ('<table class="nh-tbl"><tr><th style="width:44mm">Study</th><th>Who and what</th><th style="width:58mm">Result</th></tr>'
              '<tr><td class="lbl">HOST (Jamison et al., 2007)</td><td>2,056 people with advanced CKD or on dialysis; folic acid 40 mg, B6 100 mg and B12 2 mg daily for about 3 years</td>'
              '<td>Homocysteine fell by a quarter, but deaths, heart attacks and strokes did <b>not</b> fall (448 vs 436 deaths).</td></tr>'
              '<tr class="alt"><td class="lbl">FAVORIT (Bostom et al., 2011)</td><td>4,110 kidney transplant recipients; high-dose vs low-dose folic acid, B6 and B12 for 4 years</td>'
              '<td><b>No</b> fewer heart events, deaths or transplant failures.</td></tr>'
              '<tr><td class="lbl">DIVINe (House et al., 2010)</td><td>238 people with diabetic kidney disease; folic acid 2.5 mg, B6 25 mg and B12 1 mg daily</td>'
              '<td>Kidney function fell <b>faster</b> (16.5 vs 10.7 mL/min over 3 years), and heart attacks, strokes and deaths were about <b>twice as common</b>.</td></tr></table>')
    plan = ('<table class="nh-tbl"><tr><th style="width:62mm">My B vitamin plan</th><th>Write here</th></tr>'
            + ''.join('<tr><td class="lbl">%s</td><td>%s</td></tr>' % (lab, f.i(h)) for lab, h in [
                ('Vitamin product my doctor prescribed', 'prod'), ('Dose and when I take it', 'dose'), ('Why I take it', 'why'),
                ('Other vitamins or supplements I take', 'oth'), ('My last B12 and folate test (date, result)', 'lab'), ('Stop or ask before buying', 'stop')])
            + '</table>')
    page4 = (sec(7, 'Why more is <em>not better</em>', p('People with kidney disease have high <b>homocysteine</b>, a blood protein building block linked to heart disease. B vitamins lower it, so doctors hoped high doses would protect the heart. Three large trials tested this:') + trials
                 + p('Kidney nutrition guidelines now advise <b>against routine high-dose folic acid or B-complex to lower homocysteine</b> (KDOQI, Ikizler et al., 2020). Take the dose that treats a real need, not more.', 'nh-small'), 'red')
             + sec(8, 'My B vitamin <em>plan</em>', plan, 'green')
             + box('red', 'See your doctor soon', 'New <b>numbness, tingling or burning</b> in the hands or feet, <b>unsteady walking</b>, or <b>new confusion or memory loss</b>. '
                   'Go to the emergency room if confusion comes with <b>double vision, trouble walking or a fast heartbeat</b> after days of vomiting or not eating.'))
    pages = [('What B Vitamins Do', page1), ('Renal Vitamins, Labels and B12', page2 + sec_b12),
             ('Special Cases and Why More Is Not Better', sec_special + page4)]
    return m, pages, refs('KDOQI20', 'HOST07', 'FAVORIT11', 'DIVINE10', 'ARODA16', 'ADA26S9', 'JANKOWSKA17', 'KEDZIERSKA23', 'TGAB6')


CT.C[VB] = dict(
    example=('A worked example: Lola Cora, 68',
             '<p>Cora has diabetes and has been on hemodialysis for a year. She takes metformin from before her dialysis days, a “nerve vitamin” her neighbor recommended, and a multivitamin “for seniors”. Her feet burn at night.</p>'
             '<ul><li>At clinic her granddaughter brings <b>every box</b>. The nephrologist stops the metformin, which is not used on dialysis, and orders a <b>B12 test</b>.</li>'
             '<li>The senior multivitamin has <b>vitamin A</b>, and the nerve vitamin has <b>200 mg of B6</b>: both are stopped.</li>'
             '<li>She starts <b>one renal B-complex with vitamin C</b> after each dialysis, plus B12 because her level is low.</li>'
             '<li>Three months later her B12 is normal, and she spends less on vitamins.</li></ul>'),
    numbers=[('My vitamin B12 level', 'value and date'), ('My folate level', 'value and date'), ('My hemoglobin and MCV (red cell size)', 'value and date'), ('My eGFR', 'if I take metformin')],
    teach=['Why do people on dialysis need a renal vitamin?', 'Why should I avoid vitamin A on dialysis?', 'Why should I ask for a B12 test if I take metformin?',
           'Why can folic acid alone hide low B12?', 'Why do high-dose B vitamins not protect my heart?'],
    faq=[('Can I just take any B-complex?', 'Show it to your nephrologist first. Many contain vitamin A, minerals, high-dose B6 or high-dose vitamin C that do not suit kidney failure.'),
         ('Is the injection better than tablets?', 'For low B12, both work for most people; injections are used when the body cannot absorb B12 or the level is very low. Your doctor decides.'),
         ('I have early CKD and eat well. Should I take vitamins?', 'Usually not. Take a supplement when a blood test or your situation shows a real need.'),
         ('Will vitamins give me energy?', 'Only if you were low. Tiredness in kidney disease is often anemia, poor sleep or low activity; ask your team to check.')],
    clin=[('Guideline positions', [
            'KDOQI 2020 (Ikizler et al., 2020), adults with CKD 1–5D or post-transplant: prescribe folate, vitamin B12 and/or B-complex to correct deficiency or insufficiency based on clinical signs and symptoms (2B); do not routinely supplement folate with or without B-complex for hyperhomocysteinemia, since adverse vascular outcomes are not reduced (1A); consider a multivitamin containing all water-soluble vitamins and essential trace elements when dietary intake is inadequate (opinion).',
            'Homocysteine trials: HOST (n = 2,056; mortality HR 1.04, 95% CI 0.91–1.18), FAVORIT (n = 4,110 transplant recipients; composite cardiovascular HR 0.99, 0.84–1.17) and DIVINe (n = 238; GFR decline −16.5 vs −10.7 mL/min/1.73 m² at 36 months; vascular composite HR 2.0, 1.0–4.0).',
            'ADA Standards of Care 2026, section 9: periodic B12 measurement on long-term metformin, especially with peripheral neuropathy. DPPOS: low or borderline B12 (≤ 298 pg/mL) 20.3% vs 15.6% at 13 years (Aroda et al., 2016).']),
          ('Practical points', [
            'Dialysis removes thiamine, pyridoxine, folate and vitamin C; B12 is largely protein-bound and removed less (Jankowska et al., 2017; Kędzierska-Kapuza et al., 2023). Give the renal vitamin after hemodialysis. With B-complex–iron combinations, check iron indices, avoid duplicate iron and separate from binders.',
            'Avoid preformed vitamin A in kidney failure (retinol and retinol-binding protein accumulate). Keep vitamin C near the recommended intake; high doses raise oxalate.',
            'Philippine B1–B6–B12 products are registered at 5 to 300 mg of pyridoxine per tablet (Drug Index). Australia’s TGA requires a neuropathy warning above 10 mg/day and notes neuropathy below 50 mg/day; reconcile every “nerve vitamin” by dose.',
            'Pyridoxine 25–50 mg/day with isoniazid in CKD; folic acid before conception in CKD (see the site guides). Check B12 before high-dose folate in macrocytosis.'])],
    links=[('guides/vitamin-b1-niacin-kidney-care', 'Vitamin B1 and niacin guide'), ('guides/anemia-management', 'Anemia in kidney disease'), ('guides/epo-resistant-renal-anemia', 'EPO-resistant anemia'),
           ('guides/dialysis-cramps-stasis-pigmentation', 'Dialysis cramps'), ('drugs/pyridoxine', 'Drug Index: pyridoxine')],
    qr=('drugs/vitamin-b-complex', 'Check a B-complex in the Drug Index'),
    refs=[])
