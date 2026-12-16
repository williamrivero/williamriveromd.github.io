"""Living With Polycystic Kidney Disease (December 17, 2026; eleven new handouts, pair 5).

One builder for build_pkd_handout.py, plus its clinical-usefulness content (content.C) and references (refs_b.RB).
Unpublished (data/handouts.json published:false) until Dr. Rivero signs off.

Scope: adults with autosomal dominant PKD (ADPKD) and their families: what it is, inheritance (50% per child),
how it is found, how fast it moves (total kidney volume / Mayo class), what slows it (BP, water, salt, weight,
tolvaptan for rapid progressors), pain, bleeding, infection and stones, outside the kidney (liver cysts, brain
aneurysm screening by risk), family screening, pregnancy, and a checkup log. Aligned with the site PKD guide
(reconciled to KDIGO 2025, Nov 2026 review).
Facts (checked December 17, 2026):
- KDIGO 2025 ADPKD guideline (Torres et al., Kidney Int 107:234-254, doi 10.1016/j.kint.2024.07.010).
- HALT-PKD (Schrier et al., NEJM 2014): BP target 95/60-110/75 slowed TKV growth in 15-49 y with eGFR > 60.
- Water: adults not on tolvaptan, eGFR >= 30, no contraindication: spread toward about 2-3 L/day (KDIGO 2025
  practice point, per site guide); not for hyponatremia risk, heart failure, advanced CKD.
- Tolvaptan: adults with eGFR >= 25 at risk of rapid progression (KDIGO 2025, per site guide); 3 products
  registered with the PH FDA (site Drug Reference data/drugs/generics.json); liver tests needed.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, lang4, exists  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import content as CT  # noqa: E402
import refs_b  # noqa: E402
from refs import doi  # noqa: E402

SLUG = 'rcm-living-with-pkd'
ROOT = Path(__file__).resolve().parents[3]

R = {
 'PKD_KDIGO25': 'Torres, V. E., Ahn, C., Barten, T. R. M., Brosnahan, G., Cadnapaphornchai, M. A., Chapman, A. B., Cornec-Le Gall, E., Drenth, J. P. H., Gansevoort, R. T., Harris, P. C., Harris, T., Horie, S., Liebau, M. C., Liew, M., Mallett, A. J., Mei, C., Mekahli, D., Odland, D., Ong, A. C. M., … Devuyst, O. (2025). KDIGO 2025 clinical practice guideline for the evaluation, management, and treatment of autosomal dominant polycystic kidney disease (ADPKD): Executive summary. <em>Kidney International</em>, <em>107</em>(2), 234–254. ' + doi('10.1016/j.kint.2024.07.010'),
 'PKD_HALT14': 'Schrier, R. W., Abebe, K. Z., Perrone, R. D., Torres, V. E., Braun, W. E., Steinman, T. I., Winklhofer, F. T., Brosnahan, G., Czarnecki, P. G., Hogan, M. C., Miskulin, D. C., Rahbari-Oskoui, F. T., Grantham, J. J., Harris, P. C., Flessner, M. F., Bae, K. T., Moore, C. G., &amp; Chapman, A. B. (2014). Blood pressure in early autosomal dominant polycystic kidney disease. <em>The New England Journal of Medicine</em>, <em>371</em>(24), 2255–2266. ' + doi('10.1056/NEJMoa1402685'),
}
refs_b.RB.update(R)


def fig(name, alt, cap, w=164):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (SLUG, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:%dmm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (SLUG, name, alt, w, cap))


def builder():
    f = Form('pkd')
    m = dict(slug=SLUG,
             title='Living With Polycystic Kidney Disease',
             doc_title='Living With PKD',
             subject='A plain-language guide for Filipino adults with autosomal dominant polycystic kidney disease (ADPKD) and their families: what PKD is, how it runs in families, how it is found, how fast it moves, what slows it (blood pressure, water, salt, weight and tolvaptan for some), pain, bleeding, infection and stones, liver cysts and brain aneurysm screening, testing family members, pregnancy, and a checkup log.',
             keywords='polycystic kidney disease, PKD, ADPKD, kidney cysts, tolvaptan, total kidney volume, Mayo class, family screening, Philippines',
             guide='guides/polycystic-kidney-disease',
             more_guides=[('downloads/rcm-high-blood-pressure-and-my-kidneys', 'High Blood Pressure and My Kidneys (handout)'),
                          ('downloads/rcm-blood-in-my-urine', 'Why Is There Blood in My Urine? (handout)'),
                          ('drugs/tolvaptan', 'Tolvaptan (Drug Reference)')],
             tools=[],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient guide · Kidney conditions', tag_color='blue', emoji='🫧',
             hero_title='Living With<br><em>Polycystic Kidney Disease</em>',
             hero_sub='PKD fills the kidneys with fluid sacs called cysts, slowly, over many years. What you do with your blood pressure, water and salt can slow it.<br><em>Your family may want to be checked too.</em>',
             stats=[('1 in 2', 'chance that each child of a parent with ADPKD inherits it'),
                    ('110/75', 'the lower blood pressure goal that slowed kidney growth in young adults (HALT-PKD)'),
                    ('2–3 liters', 'of water a day, spread out, for many adults unless your doctor limits fluids')])
    m['more_guides'] = [x for x in m['more_guides'] if exists(x[0])]

    s1 = sec(1, 'What PKD is',
             fig('overview', 'A healthy kidney beside a polycystic kidney filled with many fluid-filled cysts; a family tree shows each child has a one-in-two chance of inheriting ADPKD.',
                 '<b>Many cysts, slowly growing.</b> The kidneys get bigger as the working part shrinks.')
             + two(box('teal', 'The basics', ul([
                       '<b>ADPKD</b> (autosomal dominant PKD) is the common adult form, caused by a change in the <b>PKD1</b> or <b>PKD2</b> gene.',
                       'Each child of an affected parent has a <b>1 in 2 chance</b> of inheriting it, boy or girl.',
                       'Cysts grow over decades. Many people keep good kidney function into middle age; PKD2 usually moves more slowly than PKD1.',
                       'A rarer form found in babies and children (ARPKD) is different and needs a pediatric specialist.'])),
                   box('blue', 'How it is found', ul([
                       'An <b>ultrasound</b> showing many cysts in both kidneys, often with a family history.',
                       'High blood pressure at a young age, blood in the urine, side or back pain, or kidney stones.',
                       '<b>MRI</b> measures total kidney volume, which shows how fast it is likely to move.',
                       'Genetic testing helps when the family history or scan is unclear.']))),
             divider=False)
    s2 = sec(2, 'What slows PKD',
             fig('slow', 'Four things that slow PKD: blood pressure on target, water through the day, less salt, healthy weight; tolvaptan for some people.',
                 '<b>Blood pressure first.</b> It has the strongest evidence.')
             + two(box('green', 'For everyone with PKD', ul([
                       '<b>Blood pressure</b>: ACE inhibitor or ARB first. Young adults with good function may be given a lower goal, about <b>110/75</b> (HALT-PKD).',
                       '<b>Water</b>: if your doctor agrees, spread about <b>2–3 liters</b> of plain water through the day, including one glass at night.',
                       '<b>Salt</b>: less than 2,000 mg sodium a day; less patis, toyo and processed food.',
                       '<b>Weight and smoking</b>: a healthy weight and no smoking.'])),
                   box('blue', 'Tolvaptan (for some)', ul([
                       'For adults with eGFR 25 or more who are at risk of <b>fast progression</b> (by kidney size, Mayo class, or falling eGFR).',
                       'It makes you pass large amounts of urine and feel thirsty; you must drink to thirst.',
                       '<b>Monthly liver blood tests</b> at first; stop and call if you get yellow eyes, dark urine or belly pain.',
                       'Registered with the Philippine FDA; ask about cost and access.'])))
             + p('Avoid water loading if you have low sodium, heart failure or advanced kidney disease; your doctor will set your amount.', 'nh-small'),
             'green')
    s3 = sec(3, 'Pain, bleeding, infection and stones',
             two(box('amber', 'Pain', ul([
                       'Back or side pain is common. Paracetamol first; avoid regular ibuprofen or mefenamic acid.',
                       'Heat packs, gentle exercise and a firm mattress help.',
                       'New severe pain may be bleeding into a cyst, infection or a stone: call your doctor.'])),
                 box('red', 'Blood in the urine', ul([
                       'Often from a cyst that bled; usually stops in 2 to 7 days with rest and water.',
                       'Go to the hospital if there are <b>clots, you cannot pass urine, you feel faint</b>, or it lasts more than a week.',
                       'Read the Blood in My Urine handout.'])))
             + two(box('teal', 'Infection', ul([
                       'Fever with side pain can be a cyst or kidney infection: see a doctor the same day.',
                       'It may need longer antibiotics that reach inside cysts.'])),
                   box('blue', 'Stones', ul([
                       'More common in PKD. Water, less salt and less animal protein help.',
                       'Severe colicky pain with vomiting: emergency room.']))),
             'amber')
    s4 = sec(4, 'Outside the kidney',
             ul(['<b>Liver cysts</b>: common, usually harmless; very large livers can cause fullness. Estrogen pills can make them grow: ask before taking hormones.',
                 '<b>Brain aneurysm</b>: screening (an MRI of the brain blood vessels) is offered by risk, for example a family history of aneurysm or brain bleeding, or a high-risk job.',
                 '<b>Sudden worst-ever headache</b>: emergency room now.',
                 '<b>Heart valves and hernias</b> are more common; your doctor listens and examines.'])
             + box('green', 'Family, pregnancy and children', ul([
                   'Adult relatives can choose an ultrasound after counseling; a result can affect insurance, work and kidney donation plans.',
                   'Women with PKD can have healthy pregnancies; blood pressure needs closer checks. Some medicines (ACE inhibitors, ARBs, tolvaptan) must be stopped before pregnancy.',
                   'Children of affected parents: blood pressure checks; testing decisions are made with the family.'])),
             'blue')
    s5 = sec(5, 'My PKD log',
             '<div class="nh-lines">' + f.line('PKD type (if known): ___   Mayo class: ___   Total kidney volume: ___ mL')
             + f.line('My blood pressure goal: ___   My water goal: ___ liters a day')
             + f.line('Date ___  BP ___  eGFR ___  urine ACR ___') + f.line('Date ___  BP ___  eGFR ___  urine ACR ___')
             + f.line('Date ___  BP ___  eGFR ___  urine ACR ___') + f.line('Family members checked: ___') + '</div>'
             + lang4('I have polycystic kidney disease. I keep my blood pressure on target, drink water through the day if my doctor allows, and eat less salt. I avoid regular ibuprofen and mefenamic acid. My children and siblings can ask about being checked.',
                     'May polycystic kidney disease ako. Pinapanatili ko sa target ang aking blood pressure, umiinom ng tubig buong araw kung payag ang doktor, at nagbabawas ng asin. Iniiwasan ko ang madalas na ibuprofen at mefenamic acid. Puwedeng magpasuri ang aking mga anak at kapatid.',
                     'Naa koy polycystic kidney disease. Gipadayon nako sa target ang akong blood pressure, moinom og tubig sa tibuok adlaw kung motugot ang doktor, ug mobawas og asin. Likayan nako ang kanunay nga ibuprofen ug mefenamic acid. Mahimong magpasusi ang akong mga anak ug igsoon.',
                     'Atin kung polycystic kidney disease. Pananatilian ku king target ing blood pressure ku, minum danum king aldo nung payag ing doktor, at mag-awas asin. Iwasan ku ing madalas a ibuprofen at mefenamic acid. Malyaring magpasuri deng anak at kapatad ku.'),
             'teal')
    pages = [('What PKD Is', s1), ('What Slows PKD', s2), ('Pain, Bleeding, Infection, Stones', s3), ('Outside the Kidney', s4), ('My PKD Log', s5)]
    return m, pages, [refs_b.RB[k] for k in ('PKD_KDIGO25', 'PKD_HALT14', 'KDIGO24')]


CT.C[SLUG] = dict(
    example=('A composite story: Ate Marissa, 34',
             '<p><i>A composite of several patients, with details changed; not a real person.</i> Ate Marissa, 34, a call-center agent in Cebu, had back pain and a BP of 148/96. Her late father had been on dialysis.</p>'
             '<ul><li>Ultrasound showed many cysts in both kidneys; MRI total kidney volume put her at Mayo class 1D. eGFR 78.</li>'
             '<li>She started an ARB with a goal of 110/75, a water bottle on her desk (about 2.5 liters through her shift) and less instant food.</li>'
             '<li>With her nephrologist she chose tolvaptan, with monthly liver tests for the first 18 months.</li>'
             '<li>Her two younger brothers had counseling; one chose an ultrasound. Two years on, her eGFR is 74.</li></ul>'),
    faq=[('Will I need dialysis?', 'Not everyone with PKD reaches kidney failure. Your kidney size, PKD type and eGFR trend help predict it; controlling blood pressure slows it.'),
         ('Should I drink lots of water?', 'Many adults are advised about 2–3 liters a day, spread out. Ask first if you have low sodium, heart failure or advanced kidney disease.'),
         ('Can I drink coffee?', 'Moderate coffee is generally fine. Focus on water, salt and blood pressure.'),
         ('Can I donate a kidney to my relative with PKD?', 'Only after testing shows you do not have PKD. The transplant team decides.'),
         ('Should my children be tested?', 'Testing children without symptoms is a family decision made with your doctor; blood pressure checks are advised.')],
    clin=[('Evidence', [
            'KDIGO 2025 ADPKD guideline: diagnosis, Mayo imaging classification, BP, water intake, tolvaptan for rapid progressors (eGFR ≥ 25), targeted aneurysm screening.',
            'HALT-PKD (Schrier 2014): BP 95/60–110/75 vs 120/70–130/80 slowed TKV growth in 15–49 y with eGFR > 60.',
            'Tolvaptan: 3 PH FDA-registered products (site Drug Reference); hepatotoxicity monitoring required.']),
          ('Practical points', [
            'Classify with MRI/US TKV (Mayo 1A–1E); consider genetics when atypical.',
            'ACEi/ARB first; sodium &lt; 2 g; individualized water; avoid chronic NSAIDs; estrogen caution with liver cysts.',
            'Cyst infection: lipophilic antibiotics (e.g., fluoroquinolone, TMP-SMX) per culture; hemorrhage usually self-limited.'])],
    links=[('guides/polycystic-kidney-disease', 'PKD guide')],
    qr=('guides/polycystic-kidney-disease', 'Read the full PKD guide'),
    refs=[])
