"""My Kidney Care Plan (December 16, 2026; Dr. Rivero asked for a fillable personal plan with: diagnosis and stage;
latest creatinine, eGFR and urine albumin; blood pressure target; target weight and fluid allowance; dietary
instructions; medicines started, stopped or changed; laboratory tests requested; warning signs; next appointment;
clinic contact details; QR codes to relevant RCM guides).

A blank form: the doctor or nurse fills it with the patient, on screen in Prepare & print (/downloads/prepare?h=<slug>,
which fills the PDF's own form boxes in the browser and stamps the clinic logo) or by pen. The site stores nothing:
Prepare & print keeps a draft only on the user's own device, and only when "Keep this draft on this device" is ticked.

Fixed text follows KDIGO 2024 CKD (heat map, sodium < 2 g/day, protein 0.8 g/kg/day in G3-G5 not on dialysis),
KDIGO 2021 blood pressure (SBP < 120 mm Hg when tolerated, standardized measurement) and the site's Emergency
Red-Flag Card (seven signs, 911). Every QR code points at a guide that exists in the repo (checked at build).
"""
import html as H
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, two, exists, qr_img, SITE  # noqa: E402
from refs import R as REFS  # noqa: E402


class InlineForm(Form):
    """Form whose sized text boxes sit inline with the words around them ("About __ g a day")."""

    def i(self, hint='f', w=None, extra=''):
        out = Form.i(self, hint, w, extra)
        return out.replace('style="width:', 'style="display:inline-block;vertical-align:-1mm;height:5.2mm;width:', 1) if w else out

SLUG = 'rcm-my-kidney-care-plan'

GUIDES = [  # (path, label) for the QR grid; each must exist
    ('guides/slowing-ckd-progression', 'Slowing CKD'),
    ('guides/ckd-blood-pressure-target-standardized', 'My blood pressure target'),
    ('guides/sodium-salt-reduction-ckd', 'Less salt, Filipino style'),
    ('guides/kain-pa-rin', 'Kain Pa Rin: eating with CKD'),
    ('guides/potassium-hyperkalemia-ckd', 'Potassium'),
    ('guides/phosphorus-ckd', 'Phosphorus'),
    ('guides/medicines-and-your-kidneys', 'Medicines and my kidneys'),
    ('guides/understanding-lab-results', 'Understanding my labs'),
    ('guides/diabetes-kidneys', 'Diabetes and my kidneys'),
    ('guides/anemia-management', 'Anemia'),
    ('guides/fluid-management-dialysis', 'Fluid on dialysis'),
    ('handouts/ckd-what-now', 'I have CKD: what now? (handout)'),
]


def tbl(head, rows, widths, cls='nh-tbl'):
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % w if w else '', h) for h, w in zip(head, widths))
    return '<table class="%s"><tr>%s</tr>%s</table>' % (cls, th, ''.join(
        '<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '', r) for k, r in enumerate(rows)))


def heat(f):
    """KDIGO 2024 risk grid (GFR category x albuminuria category) with a tick box in every cell."""
    col = {'g': '#c9ecd2', 'y': '#fdf0b5', 'o': '#fdd3a6', 'r': '#f6b3b3'}
    grid = [('G1', '90 or more', 'gyo'), ('G2', '60 to 89', 'gyo'), ('G3a', '45 to 59', 'yor'),
            ('G3b', '30 to 44', 'orr'), ('G4', '15 to 29', 'rrr'), ('G5', 'under 15', 'rrr')]
    rows = ''.join('<tr><td class="lbl">%s <span class="nh-small">(eGFR %s)</span></td>%s</tr>'
                   % (g, rng, ''.join('<td class="c" style="background:%s">%s</td>' % (col[c], f.c('hm')) for c in cs))
                   for g, rng, cs in grid)
    return ('<table class="nh-tbl"><tr><th style="width:44mm">Kidney function (G)</th><th class="c">A1: urine albumin under 30</th>'
            '<th class="c">A2: 30 to 300</th><th class="c">A3: over 300</th></tr>' + rows + '</table>'
            + p('Tick your box. Green = low risk, yellow = moderate, orange = high, red = very high (KDIGO 2024). Urine albumin is the '
                'urine albumin-to-creatinine ratio (UACR) in mg/g. Your box can move toward green with treatment.', 'nh-small'))


def qr_grid(f):
    cells = []
    for path, label in GUIDES:
        if not exists(path):
            raise SystemExit('care plan QR target missing: ' + path)
        url = '%s/%s' % (SITE, path)
        cells.append('<td style="text-align:center;vertical-align:top;padding:1.2mm .8mm">%s'
                     '<div class="nh-small" style="line-height:1.15;margin-top:.6mm">%s %s</div></td>'
                     % (qr_img(url).replace('<img ', '<img style="width:19mm;height:19mm" ', 1), f.c('qr', '3mm'), H.escape(label)))
    rows = ''.join('<tr>%s</tr>' % ''.join(cells[k:k + 6]) for k in range(0, len(cells), 6))
    return ('<table style="width:100%;table-layout:fixed;border-collapse:collapse">' + rows + '</table>'
            + p('Your doctor ticks the guides meant for you. Scan a code with your phone camera to open the guide on renalcarematters.com. '
                'They are free and need no sign-up.', 'nh-small'))


def builder():
    f = InlineForm('cp')
    m = dict(slug=SLUG,
             title='My Kidney Care Plan: My Numbers, Targets, Medicines and Next Steps',
             doc_title='My Kidney Care Plan',
             subject='A fillable personal kidney care plan for Filipino patients with chronic kidney disease, to be completed with the doctor or nurse: diagnosis and CKD stage on the KDIGO 2024 risk grid, latest creatinine, eGFR and urine albumin, blood pressure target, target weight and fluid allowance, individual diet instructions, medicines started, stopped or changed, laboratory tests requested, warning signs, next appointment, clinic contacts, and QR codes to the matching renalcarematters.com guides.',
             keywords='kidney care plan, CKD care plan, chronic kidney disease, eGFR, creatinine, urine albumin, UACR, blood pressure target, dry weight, fluid allowance, kidney diet, medicine changes, laboratory tests, warning signs, follow-up appointment, Philippines',
             guide='guides/slowing-ckd-progression',
             more_guides=[('handouts/ckd-what-now', 'I Have CKD: What Do I Do Now? (handout)'),
                          ('downloads/rcm-medication-list-wallet-card', 'Medication wallet card (handout)'),
                          ('downloads/rcm-sick-day-medicine-card', 'Sick-day medicine card (handout)'),
                          ('downloads/rcm-emergency-red-flag-card', 'Emergency red-flag card (handout)'),
                          ('downloads/rcm-home-bp-weight-log', 'Home blood pressure and weight log (handout)')],
             tools=[('guides/lab-interpreter-guide', 'Lab Interpreter'), ('guides/calc-ckd-nutrition-rx', 'Nutrition Calculator & Meal Planner')],
             reviewed='December 16, 2026', reviewed_iso='2026-12-16',
             tag='Patient form · Fill in with your care team', tag_color='teal', emoji='📋',
             hero_title='My Kidney<br><em>Care Plan</em>',
             hero_sub='My numbers, my targets, my medicines and my next steps, on one page I can bring to every visit.<br><em>Fill it in with your doctor or nurse.</em>',
             disclaimer='This plan is filled in by you and your own care team and does not replace their advice. Prepare &amp; print on renalcarematters.com fills it on your device; the site keeps no copy.',
             stats=[('eGFR', 'how well your kidneys filter (higher is better)'),
                    ('UACR', 'how much albumin leaks into your urine (lower is better)'),
                    ('BP', 'the pressure that protects or wears out your kidneys')])

    me = ('<table class="nh-tbl"><tr><td class="lbl" style="width:30mm">Name</td><td>%s</td><td class="lbl" style="width:24mm">Date</td><td style="width:38mm">%s</td></tr>'
          '<tr class="alt"><td class="lbl">Doctor</td><td>%s</td><td class="lbl">Age / sex</td><td>%s</td></tr>'
          '<tr><td class="lbl">Clinic</td><td colspan="3">%s</td></tr></table>' % (f.i('name'), f.i('date'), f.i('doc'), f.i('age'), f.i('clinic')))
    s1 = sec(1, 'My kidney <em>diagnosis and stage</em>',
             me
             + '<table class="nh-tbl"><tr><td class="lbl" style="width:42mm">Cause of my kidney disease</td><td>%s</td></tr>'
               '<tr class="alt"><td class="lbl">My treatment now</td><td>%s</td></tr>'
               '<tr><td class="lbl">Other conditions</td><td>%s</td></tr></table>'
             % (f.chklist(['Diabetes', 'High blood pressure', 'Glomerulonephritis or lupus', 'Polycystic kidneys', 'Stones or blockage',
                           'Not yet known', 'Other: ' + f.i('cause', '38mm')], cols2=True),
                f.chklist(['Kidney care, no dialysis', 'Hemodialysis', 'Peritoneal dialysis', 'Kidney transplant', 'Supportive (conservative) care'], cols2=True),
                f.i('other'))
             + heat(f), 'teal', divider=False)
    labrow = lambda name, means: ('<td class="lbl">%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td class="nh-small">%s</td>'
                                  % (name, f.i('v'), f.i('d'), f.i('pv'), f.i('t'), means))
    s2 = sec(2, 'My <em>latest numbers</em>',
             tbl(['Test', 'Today', 'Date', 'Last time', 'My target', 'What it means'], [
                 labrow('Creatinine', 'A waste the kidneys clear. Rising = filtering less.'),
                 labrow('eGFR', 'Kidney filtering, from creatinine. The trend matters most.'),
                 labrow('Urine albumin (UACR)', 'Protein leak. Under 30 mg/g is normal; lower is better.'),
                 labrow('Potassium', 'Too high can upset the heartbeat.'),
                 labrow('Hemoglobin', 'Low = anemia, a cause of tiredness.'),
                 labrow('HbA1c (if diabetes)', 'Average sugar over 3 months.'),
                 labrow(f.i('o1', '24mm'), ''),
             ], ['34mm', '20mm', '18mm', '18mm', '20mm', None])
             + p('Write the units your lab uses (for example creatinine in mg/dL or µmol/L, UACR in mg/g or mg/mmol). '
                 'Ask your doctor to circle any number that is off target.', 'nh-small'), 'blue')

    s3 = sec(3, 'My <em>blood pressure</em> target',
             two('<div class="nh-field"><table><tr><td><b>My target:</b> below</td><td class="fill">%s</td><td>/</td><td class="fill">%s</td><td>mm Hg</td></tr></table></div>'
                 '<div class="nh-field"><table><tr><td>Today in clinic:</td><td class="fill">%s</td><td>Check at home:</td><td class="fill">%s</td></tr></table></div>'
                 % (f.i('bp1'), f.i('bp2'), f.i('bpt'), f.i('bpf'))
                 + p('For many adults with CKD the goal is a top number <b>below 120</b> when it is measured the standard way and you feel well on it '
                     '(KDIGO 2021). Your own target may differ; your doctor writes it above.', 'nh-small'),
                 box('teal', 'Measuring at home', ul([
                     'Sit for 5 minutes, back supported, feet flat, arm resting at heart level.',
                     'No coffee, smoking or exercise for 30 minutes before.',
                     'Take 2 readings 1 minute apart, morning and evening; write both down.',
                     'Bring your log or your machine to the next visit.']))), 'blue')
    s4 = sec(4, 'My <em>weight and fluid</em> <span class="nh-small">(if my doctor sets these)</span>',
             '<table class="nh-tbl"><tr><td class="lbl" style="width:62mm">My target weight / dry weight</td><td>%s kg</td></tr>'
             '<tr class="alt"><td class="lbl">My fluid allowance a day (all drinks, soup and ice)</td><td>%s mL = about %s glasses of 250 mL</td></tr>'
             '<tr><td class="lbl">Call my team if my weight goes up by</td><td>%s kg in %s days</td></tr>'
             '<tr class="alt"><td class="lbl">On dialysis: most I may gain between sessions</td><td>%s kg</td></tr></table>'
             % (f.i('tw', '30mm'), f.i('fa', '28mm'), f.i('fg', '14mm'), f.i('wg', '16mm'), f.i('wd', '14mm'), f.i('idwg', '30mm'))
             + p('Weigh yourself every morning after the toilet and before breakfast, in light clothes, on the same scale.', 'nh-small'), 'teal')
    s5 = sec(5, 'My <em>food plan</em>',
             '<table class="nh-tbl"><tr><td class="lbl" style="width:42mm">Salt (sodium)</td><td>%s</td></tr>'
             '<tr class="alt"><td class="lbl">Protein</td><td>%s</td></tr>'
             '<tr><td class="lbl">Potassium</td><td>%s</td></tr>'
             '<tr class="alt"><td class="lbl">Phosphorus</td><td>%s</td></tr>'
             '<tr><td class="lbl">Sugar and rice</td><td>%s</td></tr>'
             '<tr class="alt"><td class="lbl">My other instructions</td><td>%s%s%s</td></tr></table>'
             % (f.chklist(['Less than 2 g sodium a day: about 1 teaspoon of salt in all, counting patis, toyo, bagoong and instant noodles (KDIGO 2024)']),
                f.chklist(['About ' + f.i('prot', '16mm') + ' g a day (for many adults with CKD not on dialysis, 0.8 g per kg; on dialysis, more)']),
                f.chklist(['No limit for now', 'Limit high-potassium foods: ' + f.i('kfood', '70mm')]),
                f.chklist(['No limit for now', 'Avoid processed meats, soft drinks and foods with phosphate additives', 'Binder with meals: ' + f.i('bind', '50mm')]),
                f.chklist(['Diabetes plan: ' + f.i('dm', '90mm')]),
                f.i('d1'), f.i('d2'), f.i('d3')), 'green')

    medrows = ['<td>%s</td><td>%s</td><td class="c">%s</td><td class="c">%s</td><td class="c">%s</td><td>%s</td>'
               % (f.i('mn'), f.i('md'), f.c('ms'), f.c('mx'), f.c('mc'), f.i('mw')) for _ in range(8)]
    s6 = sec(6, 'Medicines <em>started, stopped or changed</em> today',
             tbl(['Medicine (generic and brand)', 'Dose and when to take it', 'Start', 'Stop', 'Change', 'Why'], medrows,
                 ['48mm', '44mm', '11mm', '11mm', '13mm', None], 'nh-tbl log')
             + two(box('red', 'Do not take without asking', ul([
                       '<b>Pain relievers called NSAIDs</b>: ibuprofen, mefenamic acid, naproxen, diclofenac, celecoxib.',
                       'Herbal remedies, teas and supplements, including “kidney cleansers”.',
                       'Tell any doctor or dentist you have kidney disease before a new medicine or a scan with dye.'])),
                   box('amber', 'On a sick day', ul([
                       'Vomiting, diarrhea or fever with poor intake: some medicines may need a pause.',
                       'Mine to pause on sick days: ' + f.i('sick', '40mm'),
                       'Restart them when eating and drinking normally for 24 to 48 hours, or as your team says.']))), 'blue')

    labs = f.chklist(['Creatinine and eGFR', 'Urine albumin-to-creatinine ratio (UACR)', 'Urinalysis', 'Complete blood count (CBC)',
                      'Potassium and sodium', 'Bicarbonate (CO<sub>2</sub>)', 'Calcium, phosphorus, PTH', 'Albumin',
                      'HbA1c or fasting blood sugar', 'Lipid profile', 'Uric acid', 'Iron studies (ferritin, TSAT)',
                      'Hepatitis B and C tests', 'Kidney ultrasound', 'Other: ' + f.i('lo1', '40mm'), 'Other: ' + f.i('lo2', '40mm')], cols2=True)
    s7 = sec(7, 'Laboratory tests <em>requested</em>',
             labs + '<div class="nh-field"><table><tr><td>Do them on or before:</td><td class="fill">%s</td><td>Fasting needed?</td><td>%s yes %s no</td>'
                    '<td>Where:</td><td class="fill">%s</td></tr></table></div>' % (f.i('ld'), f.c('fy'), f.c('fn'), f.i('lw')), 'teal')

    s8 = sec(8, 'Warning signs <em>to watch for</em>',
             two(box('red', 'Call 911 or go to the ER now', ul([
                     'Severe or worsening breathlessness, or cannot lie flat.', 'Chest pain or pressure.', 'Fainting or collapse.',
                     'New confusion, severe drowsiness or trouble speaking.', 'New weakness of the face, arm or leg.',
                     'Heavy bleeding from a dialysis access.', 'Seizure.'])),
                 box('amber', 'Call my clinic the same day', ul([
                     'Passing very little urine, or swelling with weight gain over my limit.',
                     'Vomiting or diarrhea so I cannot keep fluids or medicines down.',
                     'Fever of 38 °C or higher (on dialysis, transplant or lupus medicines: always).',
                     'Blood pressure above ' + f.i('bphi', '16mm') + ' or below ' + f.i('bplo', '16mm') + ' twice.',
                     'My own sign: ' + f.i('ws', '42mm')])))
             + p('No website or chat is watched in real time: never wait for an online reply in an emergency.', 'nh-small'), 'red')
    s9 = sec(9, 'My <em>next appointment</em>',
             '<table class="nh-tbl"><tr><td class="lbl" style="width:28mm">Date and time</td><td>%s</td><td class="lbl" style="width:22mm">With</td><td>%s</td></tr>'
             '<tr class="alt"><td class="lbl">Where</td><td colspan="3">%s</td></tr></table>' % (f.i('ad'), f.i('aw'), f.i('ap'))
             + '<div class="nh-small" style="margin-top:1mm"><b>Bring:</b></div>'
             + f.chklist(['This plan', 'All my medicines, in their boxes', 'My blood pressure and weight log', 'My new lab results', 'My questions', 'A family member'], cols2=True),
             'teal')
    s10 = sec(10, 'My <em>clinic contacts</em>',
              '<table class="nh-tbl"><tr><td class="lbl" style="width:38mm">Clinic or unit</td><td colspan="3">%s</td></tr>'
              '<tr class="alt"><td class="lbl">Phone</td><td>%s</td><td class="lbl" style="width:28mm">Viber</td><td>%s</td></tr>'
              '<tr><td class="lbl">Clinic hours</td><td>%s</td><td class="lbl">Nurse or staff</td><td>%s</td></tr>'
              '<tr class="alt"><td class="lbl">Nearest emergency room</td><td colspan="3">%s</td></tr></table>'
              % (f.i('cn'), f.i('cph'), f.i('cvb'), f.i('chr'), f.i('cst'), f.i('cer'))
              + p('Messages are answered during clinic hours. For an emergency, call 911 or go to the ER.', 'nh-small'), 'blue')
    s11 = sec(11, 'My <em>guides</em> on renalcarematters.com', qr_grid(f), 'teal')
    trend = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '', ''.join('<td>%s</td>' % f.i('tr') for _ in range(8))) for k in range(5))
    s12 = sec(12, 'My <em>numbers over time</em>',
              '<table class="nh-tbl log"><tr><th style="width:22mm">Date</th><th>Creatinine</th><th>eGFR</th><th>UACR</th><th>Potassium</th>'
              '<th>Hemoglobin</th><th>Blood pressure</th><th>Weight</th></tr>' + trend + '</table>'
              + p('Copy each new result here. A steady eGFR and a falling urine albumin mean the plan is working.', 'nh-small'), 'blue')
    priv = box('green', 'Your privacy', ul([
        'Filled in on screen with <b>Prepare &amp; print</b>, this plan stays on your device. The site does not receive or keep what you type.',
        'A copy stays on your device only if you tick “Keep this draft on this device” or “Remember” for your details, and you can clear it at any time.',
        'Keep the printed plan with your medicines, and bring it to every visit.']))
    pages = [('My Diagnosis and Numbers', s1 + s2), ('Blood Pressure, Weight, Fluid and Food', s3 + s4 + s5),
             ('Medicines and Tests', s6 + s7), ('Warning Signs, Next Visit and My Guides', s8 + s9 + s10 + s11 + s12 + priv)]
    return m, pages, [REFS['KDIGO24'], REFS['KDIGOBP']]
