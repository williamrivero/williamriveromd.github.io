"""Vitamin D and kidney disease handout, Philippine practice (December 8, 2026; Dr. Rivero asked).

Companion to guides/vitamin-d-philippines-kidney-disease. One builder for build_vitd_handout.py, plus its
clinical-usefulness content and references, registered into docs/handouts/clinical_b (content.C, refs_b.RB) when this
module is imported. Kept unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Facts and where they were checked (December 8, 2026):
- KDIGO 2017 CKD-MBD update (in refs as KDIGOMBD): 25(OH)D measured in G3a-G5D and corrected as in the general
  population (3.1.3, 4.1.7); calcitriol and analogs not routinely used in G3a-G5 not on dialysis, reasonable to reserve
  for G4-G5 with severe and progressive hyperparathyroidism (4.2.2); G5D PTH-lowering therapy = calcimimetics,
  calcitriol or vitamin D analogs, or a combination (4.2.3); PTH kept at about 2 to 9 times the upper normal limit in
  G5D (3.2.3); avoid hypercalcemia (4.1.4); monitoring intervals (3.1.3).
- Endocrine Society 2024 (Demay et al.): no routine 25(OH)D screening in healthy adults; no universal 30 ng/mL target.
- IOM 2011 (Ross et al.): RDA 600 IU (age 1-70), 800 IU (over 70); upper level 4,000 IU a day for adults;
  below 12 ng/mL = risk of deficiency, 20 ng/mL covers the bone needs of nearly everyone.
- Philippine brands: FDA Philippines product registrations as listed in the site's Drug Index (drugs/calcitriol,
  drugs/cholecalciferol, drugs/alfacalcidol, drugs/paricalcitol, drugs/calcifediol, drugs/cinacalcet), December 8, 2026.
- Discounts: RA 9994 (senior citizens) and RA 10754 (persons with disability): 20% discount and VAT exemption on medicines.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, steps  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi, url  # noqa: E402

VD = 'wgmr-vitamin-d-kidney-disease'
VB = 'wgmr-vitamin-b-kidney-disease'
BONE = 'wgmr-ckd-bone-loss-height-loss'  # sibling bone handout; linked only once its page exists  # sibling handout (vitamin B thread); linked only once its page exists

# ------------------------------------------------------------------ references (APA 7)
R = {
 'DEMAY24': 'Demay, M. B., Pittas, A. G., Bikle, D. D., Diab, D. L., Kiely, M. E., Lazaretti-Castro, M., Lips, P., Mitchell, D. M., Murad, M. H., Powers, S., Rao, S. D., Scragg, R., Tayek, J. A., Valent, A. M., Walsh, J. M. E., &amp; McCartney, C. R. (2024). Vitamin D for the prevention of disease: An Endocrine Society clinical practice guideline. <em>The Journal of Clinical Endocrinology &amp; Metabolism</em>, <em>109</em>(8), 1907–1947. ' + doi('10.1210/clinem/dgae290'),
 'SHAH24': 'Shah, V. P., Nayfeh, T., Alsawaf, Y., Saadi, S., Farah, M., Zhu, Y., Firwana, M., Seisa, M., Wang, Z., Scragg, R., Kiely, M. E., Lips, P., Mitchell, D. M., Demay, M. B., Pittas, A. G., &amp; Murad, M. H. (2024). A systematic review supporting the Endocrine Society clinical practice guidelines on vitamin D. <em>The Journal of Clinical Endocrinology &amp; Metabolism</em>, <em>109</em>(8), 1961–1974. ' + doi('10.1210/clinem/dgae312'),
 'ROSS11': 'Ross, A. C., Manson, J. E., Abrams, S. A., Aloia, J. F., Brannon, P. M., Clinton, S. K., Durazo-Arvizu, R. A., Gallagher, J. C., Gallo, R. L., Jones, G., Kovacs, C. S., Mayne, S. T., Rosen, C. J., &amp; Shapses, S. A. (2011). The 2011 report on dietary reference intakes for calcium and vitamin D from the Institute of Medicine: What clinicians need to know. <em>The Journal of Clinical Endocrinology &amp; Metabolism</em>, <em>96</em>(1), 53–58. ' + doi('10.1210/jc.2010-2704'),
 'AGDEPPA20': 'Angeles-Agdeppa, I., &amp; Custodio, M. R. S. (2020). Food sources and nutrient intakes of Filipino working adults. <em>Nutrients</em>, <em>12</em>(4), 1009. ' + doi('10.3390/nu12041009'),
 'AGDEPPA21': 'Angeles-Agdeppa, I., &amp; Tanda, K. V. (2021). Vitamin D status and usual nutrient intake of Filipino children aged 6–12 years in selected areas in the Philippines: A 2018 National Nutrition Survey. <em>Journal of Nutrition and Metabolism</em>, <em>2021</em>, 8515607. ' + doi('10.1155/2021/8515607'),
 'FDAPH': 'Food and Drug Administration Philippines. (2026). <em>Verification portal: Registered drug products</em> [Calcitriol, cholecalciferol, alfacalcidol, paricalcitol, calcifediol and cinacalcet registrations, accessed through the renalcarematters.com Drug Index, December 8, 2026]. ' + url('https://verification.fda.gov.ph/'),
 'RA9994': 'Republic Act No. 9994. (2010). <em>Expanded Senior Citizens Act of 2010</em>. ' + url('https://lawphil.net/statutes/repacts/ra2010/ra_9994_2010.html'),
 'RA10754': 'Republic Act No. 10754. (2016). <em>An act expanding the benefits and privileges of persons with disability (PWD)</em>. ' + url('https://lawphil.net/statutes/repacts/ra2016/ra_10754_2016.html'),
}
refs_b.RB.update(R)


def refs(*keys):
    return [refs_b.RB[k] for k in keys]


def _more_guides():
    out = [('guides/ckd-mbd', 'CKD-MBD guide (bone and minerals)'), ('guides/phosphorus-ckd', 'Phosphorus in CKD'),
           ('downloads/wgmr-phosphorus-food-guide', 'Phosphorus food guide (handout)')]
    dl = Path(__file__).resolve().parents[3] / 'downloads'
    if (dl / (VB + '.html')).is_file():
        out.append(('downloads/' + VB, 'Vitamin B handout'))
    if (dl / (BONE + '.html')).is_file():
        out.append(('downloads/' + BONE, 'Bone loss and height loss handout'))
    return out


# ================================================================== VITAMIN D AND KIDNEY DISEASE
def vitamin_d():
    f = Form('vd')
    m = dict(slug=VD,
             title='Vitamin D and Your Kidneys: A Guide for Filipino Patients and Families',
             doc_title='Vitamin D and Kidney Disease',
             subject='A plain-language guide to vitamin D for Filipino patients with kidney disease and their families: why levels can be low despite the sun, the difference between vitamin D3 (cholecalciferol) and active vitamin D (calcitriol, alfacalcidol, paricalcitol) with Philippine brands, who should be tested, how to read 25(OH)D with calcium, phosphate and PTH by CKD stage (KDIGO), food and sun, dialysis, the warning signs of too much vitamin D, and a fillable record.',
             keywords='vitamin D, kidney disease, CKD, dialysis, cholecalciferol, vitamin D3, calcitriol, alfacalcidol, paricalcitol, 25-hydroxyvitamin D, PTH, CKD-MBD, hypercalcemia, KDIGO, D-Cure, Rocaltrol, Philippines',
             guide='guides/vitamin-d-philippines-kidney-disease',
             more_guides=_more_guides(),
             tools=[('guides/calc-vitamin-d-dose', 'Vitamin D dose calculator (for clinicians)'), ('guides/calc-corrected-calcium', 'Corrected calcium'),
                    ('guides/lab-interpreter-guide', 'Lab Interpreter'), ('drugs/calcitriol', 'Calcitriol (Drug Index)'), ('drugs/cholecalciferol', 'Cholecalciferol (Drug Index)')],
             reviewed='December 8, 2026', reviewed_iso='2026-12-08',
             tag='Patient guide · Bone and minerals', tag_color='teal', emoji='☀️',
             hero_title='Vitamin D<br><em>and Your Kidneys</em>',
             hero_sub='Why a sunny country still has low results, which vitamin D you are taking, and how to keep it safe with kidney disease.<br><em>Never start, stop or repeat a vitamin D dose on your own.</em>',
             stats=[('25(OH)D', 'the right blood test for your vitamin D stores'), ('2 kinds', 'vitamin D3 (needs your kidneys) and active vitamin D (does not)'),
                    ('Calcium', 'the number to watch: too much vitamin D raises it')])

    why_low = ul([
        '<b>Sun is not the same as UVB on your skin.</b> Indoor work, night shifts, a covered commute, umbrellas, shade and staying in when it is hot all cut the vitamin D your skin makes.',
        '<b>Skin and body.</b> Darker skin and older skin make less vitamin D from the same sun, and a larger body spreads it out.',
        '<b>Food.</b> Few everyday Filipino foods are rich in vitamin D.',
        '<b>Gut and liver.</b> Poor fat absorption, bariatric surgery and chronic liver disease lower it.',
        '<b>Kidneys.</b> Kidney disease weakens the last step that makes the active hormone, and heavy protein in the urine carries vitamin D out with it.'])
    chain = steps([
        '<b>Skin:</b> sunlight (UVB) makes vitamin D3. Food and tablets add D2 or D3.',
        '<b>Liver:</b> turns it into <b>25-hydroxyvitamin D, 25(OH)D</b>: the storage form, and the blood test for your stores.',
        '<b>Kidney:</b> turns 25(OH)D into <b>calcitriol</b>, the active hormone. This step weakens as kidney disease advances.',
        '<b>Gut, bone and parathyroid glands:</b> calcitriol helps absorb calcium and keeps the parathyroid hormone (PTH) in check.'], 'teal')
    page1 = (sec(1, 'The <em>sunshine paradox</em>: why levels can be low', p('We have sun all year, yet low vitamin D results are common in people who get tested. Any of these can be the reason:') + why_low, divider=False)
             + sec(2, 'Vitamin D is a <em>chain</em>, and the kidney is the last link', chain
                   + box('teal', 'Why this matters to you', 'If your kidneys are weak, more sun or more vitamin D3 cannot always finish the job. That is why some people with kidney disease need <b>active vitamin D</b> as a prescription medicine, and why the two kinds are never the same.'), 'teal'))

    kinds = ('<table class="nh-tbl"><tr><th style="width:40mm">Kind</th><th>What it is</th><th style="width:50mm">Examples sold in the Philippines</th></tr>'
             '<tr><td class="lbl">Nutritional vitamin D<br>(vitamin D3, cholecalciferol)</td><td>The raw material. It still needs your liver and kidneys to become active. Used to correct a low 25(OH)D.</td>'
             '<td>D-Cure (oral solution), Forti-D, D-Vit, Rani-D, Cholevit, Nat-D, Calzur; many calcium + D3 tablets such as Calvit Gold and Caltradin</td></tr>'
             '<tr class="alt"><td class="lbl">Calcifediol</td><td>25(OH)D itself. Still needs the kidney step. Prescription only.</td><td>Hidroferol</td></tr>'
             '<tr><td class="lbl">Active vitamin D<br>(calcitriol)</td><td>The finished hormone. Works <b>without</b> the kidney. Used to control a high PTH. Prescription only.</td>'
             '<td>Rocaltrol, Rentrol, Renatrol, Caltri, Osteomeg, Vitadol (0.25 mcg capsules)</td></tr>'
             '<tr class="alt"><td class="lbl">Active vitamin D analogs<br>(alfacalcidol, paricalcitol)</td><td>Alfacalcidol is activated by the liver, not the kidney. Paricalcitol is given into the vein at dialysis. Prescription only.</td>'
             '<td>Medi-Alpha, Philvita Alfa D (alfacalcidol); Parical (paricalcitol injection)</td></tr></table>'
             + p('Brands from FDA Philippines registrations, as listed in the renalcarematters.com Drug Index (December 8, 2026). Listing a brand is not a recommendation; your doctor and pharmacist choose. '
                 'Doses differ by about 1,000 times: vitamin D3 is counted in <b>IU</b>, calcitriol in <b>micrograms (mcg)</b>.', 'nh-small'))
    page2 = (sec(3, 'Two kinds of vitamin D: <em>D3 is not calcitriol</em>', kinds, divider=False)
             + box('red', 'Never swap or double up on your own', 'Vitamin D3 and calcitriol are not interchangeable. Some patients need both, but only with a doctor who checks your calcium and phosphate. '
                   'Do not start, stop or repeat a dose of either one on your own, and do not add a second vitamin D or calcium product without asking.'))

    test = two(
        box('green', 'Testing makes sense when', ul([
            'You have kidney disease (CKD stage G3a or worse, or dialysis) with abnormal calcium, phosphate or PTH, or a rising PTH.',
            'You lose a lot of protein in the urine.',
            'You have low calcium, weak or broken bones (osteoporosis, a fracture from a small fall), soft bones (osteomalacia) or rickets in a child.',
            'You have poor absorption, bariatric surgery or liver disease, or take medicines that lower vitamin D (some seizure medicines, steroids, rifampicin).'])),
        box('amber', 'Testing usually does not help when', ul([
            'You are a healthy adult with no symptoms: the 2024 Endocrine Society guideline does not advise routine screening.',
            'The only reason is tiredness, body aches or low mood. These are real, but a vitamin D result should not stop the search for other causes.',
            'The result would not change what your doctor does.'])))
    read = ul([
        'Ask for <b>total 25(OH)D</b>. The <b>1,25-dihydroxyvitamin D</b> (calcitriol) test is <b>not</b> the test for your stores.',
        'Units: <b>nmol/L = ng/mL × 2.5</b>. Labs use different methods and cut-offs.',
        'Below <b>12 ng/mL (30 nmol/L)</b> is deficient by almost any standard; about <b>20 ng/mL (50 nmol/L)</b> covers the bone needs of nearly all healthy people (Institute of Medicine, Ross et al., 2011). There is no single proven “best” number for preventing other diseases, and the old 30 ng/mL target for everyone is no longer endorsed.',
        'With kidney disease, your doctor reads 25(OH)D <b>together with calcium, phosphate, PTH and alkaline phosphatase (ALP)</b>, and looks at the trend over time, not one result.'])
    page3 = (sec(4, 'Should I be <em>tested</em>?', test, divider=False)
             + sec(5, 'Reading your <em>result</em>', read, 'blue'))

    stage = ('<table class="nh-tbl"><tr><th style="width:30mm">Your stage</th><th>What KDIGO suggests about vitamin D</th><th style="width:46mm">Common lab checks</th></tr>'
             '<tr><td class="lbl">G1–G2</td><td>Same as for people without kidney disease.</td><td>As your doctor advises</td></tr>'
             '<tr class="alt"><td class="lbl">G3a–G3b</td><td>Check 25(OH)D when appropriate and correct a low level the usual way (food, sensible sun, vitamin D3 if prescribed). Active vitamin D is <b>not</b> used routinely.</td><td>Calcium and phosphate every 6–12 months; PTH as your first result guides</td></tr>'
             '<tr><td class="lbl">G4–G5, not on dialysis</td><td>Active vitamin D is <b>not</b> for everyone. It is kept for a PTH that is high and still rising after low vitamin D, high phosphate and diet are fixed, under a nephrologist.</td><td>Calcium and phosphate every 3–6 months; PTH every 6–12 months</td></tr>'
             '<tr class="alt"><td class="lbl">G5D, on dialysis</td><td>To control PTH your nephrologist may use calcitriol, paricalcitol, a calcimimetic (cinacalcet), or a mix, guided by calcium, phosphate and PTH trends. PTH is usually kept at about 2 to 9 times the lab’s upper normal limit.</td><td>Calcium and phosphate every 1–3 months; PTH every 3–6 months</td></tr>'
             '<tr><td class="lbl">Kidney transplant</td><td>Steroids, bone health and a lingering high PTH matter. Vitamin D is handled by your transplant team.</td><td>As your transplant team orders</td></tr></table>'
             + p('KDIGO 2017 CKD-MBD guideline update. Your doctor may test more often after starting or changing a vitamin D medicine.', 'nh-small'))
    page4 = sec(6, 'Vitamin D by <em>kidney stage</em> (KDIGO)', stage, divider=False)

    food = ul([
        '<b>Fish:</b> bangus, tuna, salmon and sardines give some vitamin D. With kidney disease, choose fresh fish over canned or salted (tuyo, daing) to limit salt.',
        '<b>Egg yolk</b> has a little. Your dietitian tells you how many eggs fit your phosphorus and protein plan.',
        '<b>Fortified milk, cereals and drinks:</b> read the label. Many add phosphate, potassium or sugar; ask your renal dietitian which ones fit.',
        '<b>Food alone rarely fixes a low level.</b> That is normal and not your fault.'])
    sun = ul([
        'Safe, everyday time outdoors helps: walking to the market, gardening, a morning walk in the plaza.',
        'There is no one “right” number of minutes for everyone. <b>Never aim for sunburn</b>, and keep using sun protection for long exposure.',
        'Sunlight cannot cause vitamin D overdose: your skin stops making it when it has enough.'])
    supp = ul([
        'When vitamin D3 is needed, doctors usually prefer a <b>steady daily or weekly dose</b> to repeated very large doses.',
        'For healthy adults the upper limit is <b>4,000 IU a day</b> from all sources (Institute of Medicine). Do not go above it unless your doctor prescribes and monitors it.',
        'High-strength products such as <b>D-Cure 25,000 IU</b> are taken only on the exact schedule your doctor writes. <b>Never repeat a high dose</b> without a new blood test.',
        'Many calcium tablets also contain D3. Count them in your total, and ask before adding calcium: some kidney patients already get a lot from phosphate binders such as calcium carbonate.'])
    money = ul([
        'Seniors and persons with disability get a <b>20% discount and no VAT</b> on medicines (RA 9994, RA 10754). Bring your ID and the prescription.',
        'Ask your doctor whether a <b>generic</b> is fine for you. Buy only <b>FDA-registered</b> products from a licensed pharmacy; check at verification.fda.gov.ph.'])
    page5 = (sec(7, 'Food, sun and <em>supplements</em>', two(box('green', 'Food', food), box('amber', 'Sun', sun)) + box('blue', 'Supplements', supp), divider=False)
             + sec(8, 'Saving on <em>vitamin D medicines</em>', money, 'teal'))

    dial = ul([
        'Calcitriol may be given as <b>capsules at home</b> or as an <b>injection during your dialysis session</b> (paricalcitol, or calcitriol). Ask which one you get so you never take a home dose on top of it by mistake.',
        'It lowers PTH, but it also raises <b>calcium and phosphate</b>. That is why your monthly labs matter and doses change often.',
        'Keep taking your <b>phosphate binder with meals</b> and follow your phosphorus diet. High phosphate can stop your doctor from using active vitamin D.',
        'If PTH falls too low, bone can become “sleepy” (adynamic bone disease). More is not better.',
        'Tell your team about every vitamin, calcium tablet, herbal product and milk drink you take.'])
    safety = two(
        box('amber', 'Call your doctor the same day', ul(['Nausea, vomiting or poor appetite', 'Constipation that is new', 'Very thirsty or passing a lot of urine', 'Weakness, unusual tiredness',
                                                          'A lab result showing <b>high calcium</b>'])),
        box('red', 'Go to the emergency room now', ul(['Confusion, extreme sleepiness or fainting', 'A fast or irregular heartbeat', 'Vomiting so you cannot keep fluids down',
                                                       'Very little or no urine, or severe flank pain'])))
    page6 = (sec(9, 'If you are on <em>dialysis</em>', dial, divider=False)
             + sec(10, 'Too much vitamin D: <em>warning signs</em>', p('Too much vitamin D raises blood calcium (hypercalcemia). It almost always comes from tablets or drops, not food or sunlight, and it can cause dehydration, kidney stones and sudden kidney injury.')
                   + safety
                   + p('Risk is higher if you take more than one vitamin D product, calcium tablets plus calcium binders, a thiazide water pill (such as hydrochlorothiazide), or have sarcoidosis or tuberculosis.', 'nh-small'), 'red'))

    rec = ('<table class="nh-tbl"><tr><th style="width:46mm">My vitamin D record</th><th>Write here</th></tr>'
           + ''.join('<tr><td class="lbl">%s</td><td>%s</td></tr>' % (lab, f.i(h)) for lab, h in [
               ('My CKD stage or dialysis', 'stg'), ('Vitamin D product, brand and dose', 'p1'), ('Active vitamin D, brand and dose', 'p2'),
               ('Calcium tablets or binders', 'p3'), ('Who prescribed it, and until when', 'rx')])
           + '</table>'
           + '<table class="nh-tbl" style="margin-top:2mm"><tr><th>Date</th><th>25(OH)D</th><th>Calcium</th><th>Phosphate</th><th>PTH</th><th>ALP</th></tr>'
           + ''.join(f.row_inputs(6, 'lab') for _ in range(4)) + '</table>')
    today = f.chklist([
        'I listed every vitamin D and calcium product I take, including over-the-counter brands.',
        'I checked that my last test was 25(OH)D, not 1,25-dihydroxyvitamin D.',
        'I know whether I take vitamin D3, active vitamin D, or both, and why.',
        'I asked when my calcium, phosphate and PTH will be checked next.',
        'I will not repeat a high dose without a new blood test.'])
    page7 = (sec(11, 'My <em>vitamin D record</em>', rec, divider=False)
             + sec(12, 'What to do <em>today</em> (tick when done)', today, 'green'))

    pages = [('Why Vitamin D Can Be Low', page1), ('Two Kinds of Vitamin D', page2), ('Testing and Your Result', page3),
             ('Vitamin D by Kidney Stage', page4), ('Food, Sun and Supplements', page5), ('Dialysis and Safety', page6), ('My Record', page7)]
    return m, pages, refs('KDIGOMBD', 'DEMAY24', 'SHAH24', 'ROSS11', 'AGDEPPA20', 'AGDEPPA21', 'FDAPH', 'RA9994', 'RA10754')


# ------------------------------------------------------------------ clinical-usefulness content (clinical_b)
CT.C[VD] = dict(
    example=('A worked example: Aling Nena’s two bottles',
             '<p>Nena, 66, a retired teacher from Bulacan, has CKD stage G4. She buys a 2,000 IU vitamin D3 tablet because a friend said it helps tiredness. Her nephrologist has already prescribed calcitriol 0.25 mcg, and she takes a calcium tablet too.</p>'
             '<ul><li>Her calcium comes back high, and she has been thirsty and constipated.</li>'
             '<li>She brings every bottle to her visit. Her doctor stops the extra D3 and the calcium tablet and rechecks her labs in a few weeks.</li>'
             '<li>Now she keeps one list of all her vitamins and medicines, and asks before adding anything.</li></ul>'),
    numbers=[('My 25(OH)D', 'value, unit and date'), ('My calcium', 'value and date'), ('My phosphate', 'value and date'), ('My PTH', 'value and date')],
    teach=['Which blood test shows my vitamin D stores?', 'Am I taking vitamin D3, active vitamin D, or both?', 'Why can my kidneys make vitamin D3 less useful?',
           'Which signs of high calcium mean I call my doctor the same day?', 'Why must I not repeat a high dose on my own?'],
    faq=[('Can I have low vitamin D even in the Philippines?', 'Yes. Indoor life, covered commuting, skin tone, body size, and kidney or liver disease can all lower it.'),
         ('Should everyone take vitamin D?', 'No. Healthy adults do not need routine testing or supplements; your doctor decides based on your condition.'),
         ('Can vitamin D damage the kidneys?', 'Too much, almost always from supplements, raises calcium and can cause stones and sudden kidney injury.')],
    clin=[('Guidelines', [
            'KDIGO 2017 CKD-MBD update: measure 25(OH)D in G3a–G5D (repeat per baseline and interventions) and correct deficiency as in the general population (2C); do not routinely use calcitriol or analogs in G3a–G5 not on dialysis (2C), reserving them for G4–G5 with severe and progressive SHPT (not graded); in G5D use calcimimetics, calcitriol, analogs or combinations (2B); PTH about 2–9 times ULN in G5D; avoid hypercalcemia (2C).',
            'Endocrine Society 2024 (Demay et al.): no routine 25(OH)D screening in healthy adults; no universal 30 ng/mL target; empiric supplementation suggested for ages 1–18, 75 and older, pregnancy and high-risk prediabetes.',
            'IOM 2011: RDA 600 IU (1–70 years) and 800 IU (over 70); UL 4,000 IU a day; 25(OH)D 20 ng/mL meets the needs of 97.5% of the population.']),
          ('Practical points', [
            'Order total 25(OH)D, not 1,25(OH)2D, for status. Interpret with calcium, phosphate, PTH and ALP trends.',
            'Reconcile all D and calcium sources (OTC D3, calcium + D3 combinations, calcium-based binders) before escalating; stacking is the usual route to hypercalcemia.',
            'In nephrotic-range proteinuria, urinary loss of vitamin D-binding protein lowers total 25(OH)D independently of renal activation.',
            'After starting or changing calcitriol or an analog, recheck calcium and phosphate early; hold or reduce for hypercalcemia, hyperphosphatemia or PTH oversuppression (adynamic bone risk).'])],
    links=[('guides/vitamin-d-philippines-kidney-disease', 'Vitamin D guide'), ('guides/ckd-mbd', 'CKD-MBD guide'), ('guides/calc-vitamin-d-dose', 'Vitamin D dose calculator'),
           ('guides/calc-ckd-mbd', 'CKD-MBD calculator'), ('drugs/calcitriol', 'Calcitriol (Drug Index)'), ('drugs/paricalcitol', 'Paricalcitol (Drug Index)'), ('drugs/cinacalcet', 'Cinacalcet (Drug Index)')],
    qr=('guides/vitamin-d-philippines-kidney-disease', 'Vitamin D guide'),
    refs=[])
