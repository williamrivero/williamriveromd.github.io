"""Vascular Access Passport (December 22, 2026; Dr. Rivero asked for a patient + dialysis-unit handoff "passport": access
card and symptom tracker with maturity checks, needle-site rotation, catheter dwell and line care, arm and
venipuncture alerts, useful in the ER and in non-nephrology visits).

Nine fixed A4 pages, ordered for two-sided printing. Pages 1-2 are one laminated sheet (front: who I am and what not to do;
back: first steps for ER staff). Page 3 = wallet cards, backed by page 4 (how to use, sources), so cutting loses nothing.
Pages 5-8 are filled in by the dialysis unit. Page 9 = the patient's daily tracker, reprinted monthly.
The how-to-live-with-it teaching stays in the fistula and catheter handouts; this one is the record that travels.

The QR code on pages 1 and 3 opens /access-passport, the on-device card maker and the same ER steps for phones.

Data minimization as in part_walletcards.py: no ID numbers, address, birth date, diagnosis list or infection status.

Sources checked Dec 22 2026: KDOQI 2019 statements 6.10, 10.1, 10.10, 10.11, 11.1-11.4, 11.9-11.12, 11.17, 12.1, 13.1;
ERBP 2019 (6.1-6.5 first needling, 9.1-9.2 technique, 11.1-11.2 declotting); UK Kidney Association 2025 (3.7, 3.9, 3.12,
3.14, 5.4, 5.5 and the maturation rationale: >4 mm with >500 mL/min; "rule of 6s" has no clear evidence base);
Oxford University Hospitals and Kidney Care UK bleed advice (point pressure, bottle top, no towel, no tourniquet);
HSSIB 2023 (air embolism after a non-dialysis clinician uncapped and unclamped a dialysis catheter); San Diego County
EMS S-131 2025 (EJ/IO before a dialysis catheter; aspirate 5 mL of lock first); CDC dialysis BSI practices.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, qr_img, SITE  # noqa: E402
from refs import R as REFS, doi, url  # noqa: E402
from part_walletcards import STYLE as WC_STYLE, cardrow, ticks, NAVY, LOGO, card  # noqa: E402

SLUG = 'rcm-vascular-access-passport'
LIVE = SITE + '/access-passport'
RED, BLUE, TEAL, GREEN = '#b42318', '#1d4e89', '#0e6f86', '#1f7a4d'

XREFS = [
    REFS['LOK'],
    'Gallieni, M., Hollenbeck, M., Inston, N., Kumwenda, M., Powell, S., Tordoir, J., Al Shakarchi, J., Berger, P., Bolignano, D., Cassidy, D., et al. (2019). Clinical practice guideline on peri- and postoperative care of arteriovenous fistulas and grafts for haemodialysis in adults. <em>Nephrology Dialysis Transplantation</em>, <em>34</em>(Suppl 2), ii1–ii42. ' + doi('10.1093/ndt/gfz072'),
    'Aitken, E., Anijeet, H., Ashby, D., Barrow, W., Calder, F., Dowds, B., et al. (2025). UK Kidney Association clinical practice guideline on vascular access for haemodialysis. <em>BMC Nephrology</em>, <em>26</em>, 461. ' + doi('10.1186/s12882-025-04374-y'),
    'Healthcare Safety Investigation Branch. (2023). <em>Safety risks associated with central venous catheters used for haemodialysis treatment</em>. ' + url('https://hssib.org.uk/patient-safety-investigations/safety-risks-associated-with-central-venous-catheters-used-for-haemodialysis-treatment/investigation-report'),
    'Kidney Care UK. (n.d.). <em>Controlling bleeds from a fistula or graft: Put a lid on it</em>. ' + url('https://www.kidneycareuk.org/about-kidney-health/treatments/dialysis/put-lid-on-it/'),
    'Centers for Disease Control and Prevention. (n.d.). <em>Best practices for bloodstream infection prevention in dialysis settings</em>. ' + url('https://www.cdc.gov/dialysis-safety/hcp/infection-control/bloodstream-infection.html'),
    'County of San Diego Emergency Medical Services. (2025). <em>Treatment protocol S-131: Hemodialysis patient</em>. ' + url('https://www.sandiegocounty.gov/content/dam/sdc/ems/Policies_Protocols/2025/100/CoSD%20EMS%20S-131%202025.pdf'),
]

STYLE = """<style>
.ap{padding:2.2mm 14mm 0;font-family:Inter,'Segoe UI',Arial,sans-serif;color:#1f2937}
.ap table{border-collapse:collapse;width:100%}
.ap .lead{font-size:10pt;line-height:1.35;margin:0 0 1.6mm}
.ap .h{font-size:11.5pt;font-weight:800;color:#0c2452;margin:2.4mm 0 1mm;line-height:1.15}
.ap .h small{font-size:8.6pt;font-weight:500;color:#5b6472;margin-left:1.5mm}
.ap .alert{background:#b42318;color:#fff;border-radius:2.5mm;padding:3mm 4mm}
.ap .alert b,.ap .alert strong{color:#fff}
.ap .alert .a1{font-size:18pt;font-weight:800;line-height:1.15}
.ap .alert .a1 span{white-space:nowrap;margin-left:3mm}
.ap .alert .a2{font-size:11.5pt;font-weight:700;margin-top:1mm}
.ap .alert .a3{font-size:9.6pt;line-height:1.35;margin-top:.8mm}
.ap .alert input.rcm-chk{background:#fff;border-color:#fff}
.ap .pn{border:.7pt solid #b8c2d0;border-radius:2mm;padding:2mm 3mm 1.6mm;background:#fff}
.ap .pn .ph{font-size:8.6pt;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#0c2452;margin:0 0 .8mm}
.ap .f td{padding:0;vertical-align:bottom;height:7.9mm;font-size:9.8pt}
.ap .f td.l{white-space:nowrap;width:1%;padding-right:2mm;color:#374151;font-weight:600}
.ap .f input.rcm-in{height:5.2mm;font-size:10pt}
.ap .tk{font-size:9.8pt;line-height:1.75;margin:0}
.ap .tk b{display:inline-block;min-width:16mm;color:#374151}
.ap .tk span{white-space:nowrap;margin-right:2mm}
.ap .two>tbody>tr>td{width:50%;vertical-align:top;padding:0}
.ap .two>tbody>tr>td+td{padding-left:3mm}
.ap .er{table-layout:fixed}
.ap .er th{background:#0c2452;color:#fff;font-size:9pt;text-align:left;padding:1.3mm 2mm}
.ap .er td{border-bottom:.7pt solid #cfd6df;padding:1.25mm 2.2mm;font-size:10pt;line-height:1.3;vertical-align:top}
.ap .er td.s{font-weight:800;color:#8f1c13;font-size:10.6pt;background:#fdf1ef}
.ap .er td.s small{display:block;font-weight:500;color:#5b4744;font-size:8.3pt;margin-top:.5mm;line-height:1.25}
.ap .er td.n{color:#8f1c13;background:#fffaf9}
.ap .er tr.y td.s{color:#7a4a06;background:#fdf6e7}
.ap .t{table-layout:fixed}
.ap .t th{background:#0c2452;color:#fff;font-size:8pt;line-height:1.15;font-weight:700;text-align:left;padding:1.1mm 1.2mm;border:.6pt solid #0c2452;vertical-align:bottom}
.ap .t td{border:.6pt solid #b8c2d0;padding:.5mm 1.2mm;font-size:8.8pt;line-height:1.2;height:8.6mm;vertical-align:middle}
.ap .t td.lb{background:#f1f5f9;font-weight:700;color:#0f1e2e}
.ap .t td.lb small{display:block;font-weight:400;color:#4b5563;font-size:7.9pt}
.ap .t input.rcm-in{border:none;background:transparent;height:5.2mm;font-size:9pt}
.ap .t td.c{text-align:center;padding:0}
.ap .t th.ar{background:#b42318;border-color:#b42318}.ap .t th.ve{background:#1d4e89;border-color:#1d4e89}
.ap .rule{border-left:2.4pt solid #0e6f86;background:#eef6f8;padding:1.8mm 3mm;font-size:9.4pt;line-height:1.36;margin:2mm 0 0}
.ap .rule.red{border-color:#b42318;background:#fdf1ef}
.ap .rule b{color:#0c2452}.ap .rule.red b{color:#8f1c13}
.ap ul{margin:0;padding:0 0 0 4.2mm;font-size:9.4pt;line-height:1.36}
.ap li{margin:0 0 .6mm}
.ap .who{display:inline-block;font-size:8.2pt;font-weight:700;color:#fff;background:#0e6f86;border-radius:3mm;padding:.4mm 2.6mm;margin-bottom:1.2mm}
.ap .who.p{background:#1f7a4d}
.ap .sg td{padding:0 3mm 0 0;font-size:9pt;height:7mm;vertical-align:bottom;white-space:nowrap}
.ap .qr td{vertical-align:middle;padding:0}
.ap .qr img.rcm-qr{width:25mm;height:25mm;display:block}
.ap .qr .c{padding-left:3mm;font-size:9pt;line-height:1.35}
</style>"""


def flds(f, rows):
    return '<table class="f">%s</table>' % ''.join('<tr><td class="l">%s</td><td>%s</td></tr>' % (a, f.i(h)) for a, h in rows)


def tk(f, label, opts, hint, w='16mm'):
    return '<p class="tk">%s%s</p>' % ('<b style="min-width:%s">%s</b>' % (w, label or '&nbsp;'), ' '.join(
        '<span>%s %s</span>' % (f.c(hint, '3.2mm'), o) for o in opts))


def pn(head, body, st=''):
    return '<div class="pn" style="%s"><div class="ph">%s</div>%s</div>' % (st, head, body)


def two(a, b):
    return '<table class="two"><tr><td>%s</td><td>%s</td></tr></table>' % (a, b)


def h(t, small=''):
    return '<div class="h">%s%s</div>' % (t, '<small>%s</small>' % small if small else '')


def ap(x):
    return '<div class="ap">%s</div>' % x


def p1(f):
    big = lambda n: f.c(n, '5mm')
    alert = ('<div class="alert"><div class="a1">DO NOT USE MY <span>%s LEFT</span> <span>%s RIGHT</span> ARM</div>'
             '<div class="a2">No blood pressure · no blood draw · no IV line · no injection · no tourniquet</div>'
             '<div class="a3">Huwag gamitin ang brasong ito sa BP, pagkuha ng dugo, swero, o iniksiyon.</div>'
             '<div class="a3"><b>Use instead:</b> my other arm, back of the hand first. Please ask my kidney doctor before any PICC '
             'or subclavian line. If both arms are ticked, take my BP on the leg.</div></div>' % (big('noL'), big('noR')))
    me = pn('Who I am', flds(f, [('Name', 'name'), ('Allergies', 'alg'), ('Blood thinner', 'thin'), ('Emergency contact', 'ec'), ('Their phone', 'ecp')])
            + '<p class="tk" style="margin-top:1mm">Allergic to: %s</p>' % ' '.join('<span>%s %s</span>' % (f.c('al', '3.2mm'), o) for o in
              ['heparin', 'chlorhexidine', 'tape', 'contrast dye', 'latex']))
    team = pn('Whom to call', flds(f, [('Dialysis unit', 'unit'), ('Unit phone', 'unitp'), ('After-hours number', 'ah'),
                                       ('Kidney doctor, phone', 'neph'), ('Access surgeon, phone', 'surg')])
              + '<p class="tk" style="margin-top:1mm">Days: %s</p>' % ' '.join('<span style="margin-right:1.2mm">%s %s</span>' % (f.c('day', '2.8mm'), o)
                for o in ['M', 'T', 'W', 'Th', 'F', 'Sa', 'Su']))
    acc = pn('My access today', two(
        tk(f, 'Type', ['fistula', 'graft'], 'ty') + tk(f, '', ['tunneled catheter'], 'ty') + tk(f, '', ['temporary catheter'], 'ty')
        + tk(f, 'Side', ['left', 'right'], 'sd'),
        tk(f, 'Where', ['forearm', 'upper arm', 'thigh'], 'wh') + tk(f, '', ['neck or chest', 'groin'], 'wh')
        + tk(f, 'Status', ['in use', 'maturing', 'not working'], 'st'))
        + flds(f, [('Date made or inserted', 'dm'), ('Old, clotted or removed access (side and place)', 'old')]), 'margin-top:2.4mm')
    facts = ('<ul><li><b>Have a dialysis catheter?</b> Only dialysis-trained staff open it. It is not for routine IV fluids or blood tests.</li>'
             '<li><b>Missed dialysis, or weak?</b> Check my potassium and ECG early.</li>'
             '<li><b>New medicine or contrast?</b> Dose for kidney failure, and call my kidney doctor.</li>'
             '<li><b>IV fluids?</b> I may pass little or no urine. Give what the emergency needs, then recheck me.</li></ul>')
    qr = ('<table class="qr" style="margin-top:2.6mm"><tr><td style="width:26mm">%s</td><td class="c"><b style="font-size:10.5pt">Emergency? Turn this sheet over.</b><br>'
          'Or scan for the same first steps on a phone:<br><b>renalcarematters.com/access-passport</b><br>'
          'Checked and updated by my unit on (date): <span style="display:inline-block;width:42mm">%s</span></td></tr></table>' % (qr_img(LIVE), f.i('upd')))
    return STYLE + WC_STYLE + ap(alert + '<div style="height:2.4mm"></div>' + two(me, team) + acc + h('Four things to know before you treat me') + facts + qr)


def p2(f):
    rows = [
        ('', 'Bleeding from the fistula, graft or needle site', 'High-pressure blood. A person can bleed out in minutes.',
         '<b>Heavy (spurting, pouring or soaking through)? Call 911 now.</b> In a hospital, call the emergency team. '
         '<b>Press hard on the exact spot</b> with one or two fingers, or the hollow side of a clean bottle cap, and keep pressing until help takes over. '
         'Lie the patient flat, arm raised. Then call the access surgeon.<br>'
         '<b>Only light oozing?</b> Press 10 minutes without lifting. Not stopped, or heavier: call as above.',
         'Do not wait 10 minutes if it is heavy. No towels or bulky dressings: they hide the bleed and spread the pressure. No tourniquet, except as a last resort when life is at risk.'),
        ('', 'Catheter open, cracked or uncapped, or sudden breathlessness after it was handled', 'Think air embolism.',
         '<b>Clamp between the break and the patient. Lay flat, on the left side, head down.</b> <b>Call 911 now.</b> High-flow oxygen. Then call the dialysis team.',
         'Never uncap or unclamp a dialysis catheter with the patient sitting up. Never open a cap before the clamp is closed.'),
        ('', 'Catheter fell out', '',
         '<b>Call 911 now. Lay flat. Press on the skin exit and on the neck vein above it,</b> at least 10 minutes and until the bleeding has stopped, then an airtight dressing. For a groin catheter, press the groin.',
         'Do not push it back in. Do not sit the patient up early.'),
        ('', 'Fever, chills or unexplained low BP with a catheter or graft', 'Bloodstream infection until proven otherwise, even if the skin looks clean.',
         '<b>Blood cultures before antibiotics,</b> then treat without delay. Ask the dialysis team to draw the catheter cultures; take the peripheral set from the back of the hand on the free arm.',
         'Do not flush the catheter. Do not wait for the next dialysis day.'),
        ('', 'No buzz (thrill) and no whoosh (bruit)', 'The access has probably clotted.',
         '<b>Call the kidney doctor and access surgeon now.</b> Aim to declot as soon as possible, before the next dialysis. Check BP, and check potassium if dialysis was missed.',
         'Do not massage it, needle it, or send the patient home to wait. A delay of days can still be worth treating: refer anyway.'),
        ('y', 'Thin, shiny skin, a sore, or a scab that keeps returning over the access', 'A warning of a major bleed.',
         '<b>Access surgeon today.</b> Cover lightly. Before the patient leaves, teach: heavy bleeding means call 911 first, then press with a finger until help arrives.',
         'Do not pick the scab. Do not discharge without a named surgeon and a plan.'),
        ('y', 'Cold, painful, numb or weak hand; or a swollen arm, neck or face', 'Steal, or a narrowed or blocked central vein.',
         '<b>Same-day call to the access team.</b> Compare both hands: warmth, pulse, movement. New weakness, sores or constant pain is urgent.',
         'Do not call it arthritis or a sprain before the access has been checked.'),
    ]
    body = ''.join('<tr class="%s"><td class="s">%s%s</td><td>%s</td><td class="n">%s</td></tr>' % (c, a, '<small>%s</small>' % s if s else '', d, n)
                   for c, a, s, d, n in rows)
    tbl = '<table class="er"><colgroup><col style="width:25%%"><col style="width:48%%"><col style="width:27%%"></colgroup><tr><th>What you see</th><th>Do this first</th><th>Avoid</th></tr>%s</table>' % body
    iv = ('<div class="rule"><b>Need a line?</b> Free arm, back of the hand first. In a life-threatening emergency with no vein: external jugular or '
          'intraosseous (not in the access limb) before the dialysis catheter. If the catheter is the only way: strict asepsis, patient flat, clamp closed before '
          'the cap comes off, then <b>draw back and discard 5 mL from the lumen first</b>. It holds a concentrated lock such as heparin. '
          'Tell the dialysis unit it was used.</div>')
    who = ('<div class="rule red"><b>Before the patient leaves or is transferred:</b> feel the buzz and write it down, confirm the catheter is capped, clamped and dry, '
           'and call the dialysis unit with what was done and when the next dialysis is due.</div>')
    return ap('<p class="lead">For emergency, ward, laboratory and imaging staff. These are first steps, not a full protocol; your hospital’s protocol and the treating doctor decide. <b>“Call 911” inside a hospital means: call your emergency team.</b></p>' + tbl + iv + who)


def _front(hue, tint, title, sub, rows, key, asks, qr=False):
    body = ('<div class="wc-hd" style="background:%s"><div class="t">%s</div><div class="s">%s</div></div><div class="wc-bd"><table class="wc-rows">%s</table>'
            '<div class="wc-key" style="background:%s;color:%s">%s</div><ul class="wc-asks" style="color:%s">%s</ul></div>'
            % (hue, title, sub, ''.join('<tr><td class="l" style="width:11mm">%s</td><td>%s</td></tr>' % r for r in rows), tint, hue, key, hue,
               ''.join('<li><span style="color:#1f2a37">%s</span></li>' % a for a in asks))
            + '<div class="wc-ft"><table><tr><td><span class="wc-911">EMERGENCY 911</span></td><td style="text-align:right"><img src="%s" alt="Renal Care Matters"></td></tr></table></div>' % LOGO)
    return card(body, 'fold-l')


def _back(f, title, rows):
    trs = ''.join('<tr><td class="l">%s</td><td>%s</td></tr>' % (a, f.i(x)) for a, x in rows)
    body = ('<div class="wc-hd" style="background:%s"><div class="t">%s</div><div class="s">AKING DETALYE</div></div>'
            '<div class="wc-bd" style="padding-top:.8mm"><table class="wc-fields">%s</table>'
            '<table style="margin-top:1mm"><tr><td style="width:15.5mm;padding:0">%s</td><td style="vertical-align:middle;padding:0 0 0 1.5mm;font-size:6.8pt;line-height:1.3">'
            '<b>ER or clinic staff:</b> scan for first steps.<br>renalcarematters.com/access-passport</td></tr></table></div>'
            % (NAVY, title, trs, qr_img(LIVE).replace('class="rcm-qr"', 'class="rcm-qr" style="width:15mm;height:15mm;display:block"')))
    return card(body, 'fold-r')


def p3(f):
    side = lambda n: ticks(f, ['LEFT', 'RIGHT'], n)
    det = [('Name', 'cn'), ('Unit, phone', 'cu'), ('After-hours', 'ca'), ('Family, phone', 'cf'), ('Allergies', 'cal'), ('Updated', 'cd')]
    av = cardrow(_front(RED, '#fdecea', 'DIALYSIS ACCESS ARM', 'BRASO PARA SA DIALYSIS', [
        ('Type', ticks(f, ['fistula', 'graft'], 'avt')), ('Arm', side('avs'))],
        'No BP, blood draw, IV or injection on this arm.<br>Huwag gamitin sa BP, kuha ng dugo, swero o iniksiyon.',
        ['<b>Heavy bleeding? Call 911 now.</b> Press hard on the exact spot until help comes. No towel.<br><b>Malakas na pagdurugo? Tumawag na sa 911.</b> Diinan ang butas.',
         '<b>No buzz?</b> It may be clotted. Call my team now.',
         'Use my other arm, back of the hand first.']), _back(f, 'MY ACCESS CARD', det))
    cv = cardrow(_front(BLUE, '#e6eef7', 'DIALYSIS CATHETER', 'MAY DIALYSIS CATHETER AKO', [
        ('Kind', ticks(f, ['tunneled', 'temporary'], 'cvt')), ('Side', ticks(f, ['left', 'right', 'neck/chest', 'groin'], 'cvs'))],
        'Only dialysis staff open the caps and clamps.<br>Dialysis staff lamang ang maaaring magbukas nito.',
        ['<b>Fever or chills?</b> Blood cultures first, then antibiotics now.',
         '<b>Open, cracked or out? Call 911 now.</b> Clamp it if open. Lay me flat, on my left side.',
         'Air can enter my heart if it is opened while I sit up.']), _back(f, 'MY CATHETER CARD', det))
    sv = cardrow(_front(GREEN, '#e6f3ec', 'SAVE MY VEINS', 'INGATAN ANG AKING MGA UGAT', [
        ('Why', 'I have kidney disease and may need a fistula.'), ('Save', side('svs') + ' arm')],
        'Please draw blood from the back of my hand.<br>Sa likod ng kamay po kumuha ng dugo.',
        ['No needles in the forearm or elbow crease of the arm ticked.',
         'No PICC or subclavian line before you call my kidney doctor.',
         'Combine blood tests into one draw when you can.']), _back(f, 'MY VEIN CARD', det))
    tag = lambda c, t: '<div class="wc-tag" style="background:%s">%s</div>' % (c, t)
    return ('<div class="ap wc"><span class="who p">Patient and family</span><p class="lead">Choose the card that fits you. Print at actual size (100%), fill in, cut on the dashed line, fold, and laminate. '
            'Keep it behind your ID and send a photo of it to a family member.</p>'
            + tag(RED, 'Fistula or graft') + av + tag(BLUE, 'Dialysis catheter') + cv + tag(GREEN, 'CKD, before dialysis') + sv + '</div>')


def row(f, lab, n, hint, small=''):
    return '<tr><td class="lb">%s%s</td>%s</tr>' % (lab, '<small>%s</small>' % small if small else '', ''.join('<td>%s</td>' % f.i(hint) for _ in range(n)))


def p4(f):
    a = pn('Fistula or graft: how to needle it', flds(f, [('Made on, by, where', 'made'), ('Artery to vein (e.g., radial–cephalic)', 'cfg'), ('First used on', 'fu')])
           + tk(f, 'Kind', ['fistula', 'graft', 'early-use graft'], 'k') + tk(f, 'Shape', ['straight', 'loop'], 'shp')
           + tk(f, 'Method', ['rope ladder', 'buttonhole'], 'me')
           + tk(f, 'Art. needle', ['toward hand', 'toward heart'], 'dir', '20mm')
           + flds(f, [('Depth and angle', 'dep'), ('Needle gauge and length', 'gau'), ('Hold time after needles', 'hold')])
           + tk(f, 'Needs', ['ultrasound', 'expert only'], 'nd') + tk(f, '', ['numbing cream', 'arm band'], 'nd'))
    b = pn('Catheter: what is in place', tk(f, 'Kind', ['tunneled', 'temporary'], 'ck') + tk(f, 'Vein', ['neck (IJ)', 'groin'], 'cv') + tk(f, 'Side', ['right', 'left'], 'cv')
           + flds(f, [('Inserted on, by, where', 'cin'), ('Brand and length', 'cbr'), ('Tip position checked (date)', 'ctip'),
                      ('Fill volume: red lumen (mL)', 'cva'), ('Fill volume: blue lumen (mL)', 'cvv'), ('Lock solution and strength', 'clk'),
                      ('Skin antiseptic', 'cas'), ('Dressing type and change day', 'cdr'), ('Stitches out on', 'cst')]))
    base = ('<table class="t"><tr><th style="width:44mm">Usual on a good day</th><th>Date</th><th>Blood flow (mL/min)</th><th>Arterial pressure</th><th>Venous pressure</th><th>Kt/V or URR</th><th>Access flow, if measured</th></tr>'
            + row(f, 'Baseline', 6, 'bl') + row(f, 'Latest review', 6, 'bl') + '</table>')
    proc = ('<table class="t"><tr><th style="width:22mm">Date</th><th>Procedure or problem (angioplasty, declotting, infection, big bleed, infiltration)</th><th style="width:44mm">Where, by whom</th><th style="width:36mm">Result</th></tr>'
            + ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % f.i('pr') for _ in range(4)) for _ in range(5)) + '</table>')
    hand = '<div style="height:1mm"></div>' + two(flds(f, [('Filled in by, date', 's1')]), flds(f, [('Received by, date', 's2')]))
    say = ('<div class="rule"><b>Say it in one minute when you hand over:</b> which access and which side, how to needle it or what is in the lumens, '
           'the last problem and what fixed it, today’s buzz or catheter flow, what is still pending, and whom to call.</div>')
    return ap('<span class="who">Dialysis unit fills this in</span><p class="lead">Review it every 3 months, after any access procedure, and before travel or transfer. Cross out what does not apply.</p>'
              + two(a, b) + h('Numbers to compare against') + base + h('What has been done to this access') + proc + say + hand)


def p5(f):
    cols = ['By week 2', 'Week 4', 'Week 6', 'Week 8', 'First needles']
    g = ('<table class="t"><tr><th style="width:52mm">Check</th>%s</tr>' % ''.join('<th>%s</th>' % c for c in cols)
         + row(f, 'Date and examiner', 5, 'm')
         + row(f, 'Look', 5, 'm', 'Healed? Vein easy to see, straight, long enough for two needles?')
         + row(f, 'Feel', 5, 'm', 'Soft continuous buzz = good. Strong pulse only = look for a narrowing downstream.')
         + row(f, 'Listen', 5, 'm', 'Low, continuous whoosh = good. High-pitched or short = suspect a narrowing.')
         + row(f, 'Raise the arm', 5, 'm', 'Vein should soften and flatten. If it stays full: outflow problem.')
         + row(f, 'Press the vein briefly', 5, 'm', 'Pulse between your finger and the surgical join should get stronger. If not: inflow problem.')
         + row(f, 'Hand', 5, 'm', 'Warm, pink, moves well, no new numbness?')
         + row(f, 'Ultrasound: vein width (mm)', 5, 'm')
         + row(f, 'Ultrasound: flow (mL/min)', 5, 'm')
         + row(f, 'Ultrasound: depth (mm)', 5, 'm')
         + row(f, 'Decision', 5, 'm', 'Wait, refer, or ready to needle') + '</table>')
    dates = pn('Key dates', two(flds(f, [('Date of operation', 'op'), ('2-week check due', 'd2')]), flds(f, [('4 to 6-week check due', 'd6'), ('Catheter out by', 'co')])), 'margin-bottom:2.2mm')
    left = ('<b>When can we needle it?</b><ul style="margin-top:1mm">'
            '<li><b>Fistula:</b> not before 2 weeks. From 4 weeks if the examination says it is ready. Between 2 and 4 weeks only to avoid a catheter.</li>'
            '<li><b>Standard graft:</b> not before 2 weeks. <b>Early-use graft:</b> once the wound allows, per the maker.</li>'
            '<li><b>First needles:</b> the most skilled cannulator on duty.</li></ul>')
    right = ('<b>Not ready at 6 weeks? Do not just wait.</b><ul style="margin-top:1mm">'
             '<li>Order an ultrasound and call the surgeon. Look for a narrowing, a side branch, or a vein that is too deep.</li>'
             '<li>A vein wider than 4 mm with flow above 500 mL/min favors readiness. The older “rule of 6s” (6 mm wide, 6 mm deep, 600 mL/min) is stricter and has little evidence behind it.</li>'
             '<li>Numbers guide; the examining hand decides.</li></ul>')
    pt = ('<div class="rule"><b>Patient’s part:</b> feel the buzz every morning and night. Keep the arm clean, warm and free of tight sleeves. '
          'Do hand exercises only as your surgeon advises. Avoid getting dizzy or dehydrated: low blood pressure can clot a new fistula. If the buzz stops, go now.</div>')
    return ap('<span class="who">Surgeon, nephrologist or access nurse</span><p class="lead">For a new fistula or graft. A graft does not need to mature, so for a graft use only the first and last columns.</p>'
              + dates + g + '<div style="height:2.4mm"></div>'
              + two('<div class="rule" style="margin:0">%s</div>' % left, '<div class="rule" style="margin:0">%s</div>' % right) + pt)


def arm_svg():
    """Arm, palm up, thumb on top; forearm and upper-arm fistulas with numbered needle rungs."""
    def rungs(xs, ys, col, pre):
        return ''.join('<circle cx="%.0f" cy="%.0f" r="13" fill="#fff" stroke="%s" stroke-width="3"/><text x="%.0f" y="%.1f" font-size="14" font-weight="700" text-anchor="middle" fill="%s">%s%d</text>'
                       % (x, y, col, x, y + 5, col, pre, k + 1) for k, (x, y) in enumerate(zip(xs, ys)))
    up_a = [374 - 33 * k for k in range(5)]
    up_v = [199 - 33 * k for k in range(4)]
    fo_a = [674 - 32 * k for k in range(4)]
    fo_v = [538 - 32 * k for k in range(4)]
    uy = lambda x: 84 - 10 * (1 - abs(x - 220) / 180)
    fy = lambda x: 96 - 6 * (1 - abs(x - 560) / 160)
    return ('<svg viewBox="0 0 900 214" xmlns="http://www.w3.org/2000/svg" style="width:182mm;height:43.3mm;display:block" font-family="Inter,Arial,sans-serif">'
            '<path d="M0,42 C110,34 250,46 408,58 C520,54 630,70 706,82 C722,70 742,46 768,38 C786,34 794,48 782,62 C770,76 766,84 776,90 '
            'L868,92 C884,93 884,107 868,108 L876,108 C892,110 890,124 874,124 L868,124 C882,127 880,140 864,140 L842,140 C850,144 846,155 832,154 L770,152 '
            'C744,152 724,146 704,142 C620,158 520,176 408,172 C260,186 110,190 0,184 Z" fill="#f6e3d3" stroke="#c9a88d" stroke-width="2"/>'
            '<path d="M408,66 C400,100 400,132 408,166" fill="none" stroke="#d9b99f" stroke-width="2" stroke-dasharray="5 5"/>'
            '<path d="M398,98 C300,64 170,62 60,86" fill="none" stroke="#9db9d6" stroke-width="17" stroke-linecap="round"/>'
            '<path d="M700,106 C620,86 510,86 424,104" fill="none" stroke="#9db9d6" stroke-width="15" stroke-linecap="round"/>'
            '<path d="M0,130 C160,126 300,122 398,122 C520,122 620,118 704,112" fill="none" stroke="#d98a80" stroke-width="7"/>'
            '<circle cx="399" cy="110" r="9" fill="#0c2452"/><circle cx="703" cy="109" r="9" fill="#0c2452"/>'
            + rungs(up_a, map(uy, up_a), RED, 'A') + rungs(up_v, map(uy, up_v), BLUE, 'V')
            + rungs(fo_a, map(fy, fo_a), RED, 'A') + rungs(fo_v, map(fy, fo_v), BLUE, 'V')
            + '<g font-size="15" fill="#1f2937"><text x="60" y="30" font-weight="700">Upper-arm fistula</text><text x="440" y="30" font-weight="700">Forearm fistula</text>'
              '<text x="8" y="208">shoulder</text><text x="376" y="208">elbow</text><text x="680" y="208">wrist</text><text x="742" y="24">thumb side</text></g>'
              '<g stroke="#0c2452" stroke-width="2.5" fill="none"><path d="M330,150 L230,152"/><path d="M241,146 L230,152 L241,158"/><path d="M640,140 L560,146"/><path d="M570,139 L560,146 L572,151"/></g>'
              '<text x="196" y="172" font-size="13" fill="#0c2452">vein flows toward the heart</text></svg>')


def p6(f):
    n = 12
    log = ('<table class="t"><tr><th style="width:19mm">Date</th><th class="ar" style="width:14mm">A site</th><th class="ve" style="width:14mm">V site</th>'
           '<th style="width:16mm">Buzz and skin OK</th><th style="width:16mm">Extra needle tries</th><th style="width:19mm">Venous pressure</th><th style="width:19mm">Minutes to stop bleeding</th>'
           '<th>Problem: lump, pain, scab, clot, redness</th><th style="width:19mm">Nurse</th></tr>'
           + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td class="c">%s</td>%s</tr>' % (f.i('n'), f.i('n'), f.i('n'), f.c('nk', '3.6mm'),
                     ''.join('<td>%s</td>' % f.i('n') for _ in range(5))) for _ in range(n)) + '</table>')
    rules = two('<b class="h" style="font-size:10.4pt">Move the ladder every session</b><ul>'
                '<li>Next session, next rung: A1 then A2, V1 then V2. At the end, start again.</li>'
                '<li>Skip a rung that is scabbed, bruised, thin, shiny or red, and write why.</li>'
                '<li>Never use the same small area each time. It weakens the wall and forms bulges.</li></ul>',
                '<b class="h" style="font-size:10.4pt">Stop and tell the doctor</b><ul>'
                '<li><b>Lump during dialysis:</b> stop, take the needle out if the lump is large, press, and use ice for at least 10 minutes.</li>'
                '<li><b>A trend:</b> venous pressure climbing at the same blood flow, longer bleeding, or more failed needles.</li>'
                '<li><b>Graft:</b> rope ladder only. No buttonhole.</li></ul>')
    draw = ('<table style="margin:1.6mm 0"><tr><td style="border:.8pt dashed #8a94a3;border-radius:2mm;height:26mm;vertical-align:top;padding:1mm 2mm;font-size:8.6pt;color:#4b5563">'
            'Loop graft, basilic vein or different shape? Draw it here and number the sites. Mark spots to avoid with an X.</td></tr></table>')
    return ap('<span class="who">Dialysis nurse · reprint this page every 12 sessions</span>' + arm_svg() + draw + rules
              + '<div style="height:1.4mm"></div>' + log)


def p7(f):
    dwell = pn('How long has it been in?', two(
        flds(f, [('Inserted on', 'ins'), ('Next “still needed?” review', 'rev')]),
        flds(f, [('Fistula or graft planned for', 'plan'), ('Target date to remove', 'rem')]))
        + '<ul style="margin-top:1.4mm"><li><b>Temporary catheter:</b> plan to remove or replace it within 2 weeks. Write the target date on day 1.</li>'
          '<li><b>Tunneled catheter:</b> no fixed limit, but ask at every monthly review why it is still in and what is holding up the fistula, graft or PD.</li></ul>')
    care = two('<div class="rule" style="margin:0"><b>Every session (staff)</b><ul style="margin-top:.8mm"><li>Clean hands and gloves. Masks on staff and patient while the line is open.</li>'
               '<li>Clamps closed before any cap comes off.</li><li>Scrub each hub with antiseptic after the cap is off and before connecting. Let it dry.</li>'
               '<li>Look at the exit site and record it below.</li><li>Lock each lumen to its printed fill volume. New sterile caps.</li></ul></div>',
               '<div class="rule" style="margin:0"><b>Every week, and whenever wet, loose or dirty</b><ul style="margin-top:.8mm"><li>Change the dressing at least once a week, using a chlorhexidine-based skin cleanser (povidone-iodine if allergic).</li></ul>'
               '<b>Every day (patient)</b><ul style="margin-top:.8mm"><li>Dry, covered, taped flat. No scissors near it.</li><li>No swimming or soaking. Shower only if your unit allows it.</li>'
               '<li>Fever or chills: go now, even at night.</li></ul></div>')
    log = ('<table class="t"><tr><th style="width:19mm">Date</th><th style="width:15mm">Temp °C</th><th style="width:27mm">Exit site: clean, red, pus, sore</th><th style="width:17mm">Dressing changed</th>'
           '<th style="width:17mm">Cuff hidden, stitches OK</th><th style="width:22mm">Blood flow (mL/min)</th><th>Problem or action</th><th style="width:19mm">Nurse</th></tr>'
           + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td class="c">%s</td><td class="c">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                     % (f.i('c'), f.i('c'), f.i('c'), f.c('ck', '3.6mm'), f.c('ck', '3.6mm'), f.i('c'), f.i('c'), f.i('c')) for _ in range(12)) + '</table>')
    return ap('<span class="who">Dialysis nurse and patient · reprint this page every 12 sessions</span>' + dwell + '<div style="height:2.4mm"></div>' + care
              + h('Catheter log', '12 sessions') + log)


def p8(f):
    def half(a, b):
        return ('<table class="t"><tr><th style="width:9mm">Day</th><th style="width:13mm">Buzz felt</th><th style="width:13mm">Skin normal</th><th style="width:13mm">Hand warm</th><th style="width:15mm">Dressing dry</th><th>Fever, bleeding, other</th></tr>'
                + ''.join('<tr><td class="lb" style="height:7.3mm;text-align:center">%d</td>%s<td style="height:7.3mm">%s</td></tr>'
                          % (d, ''.join('<td class="c" style="height:7.3mm">%s</td>' % f.c('d', '3.2mm') for _ in range(4)), f.i('dn')) for d in range(a, b + 1)) + '</table>')
    act = ('<table class="er" style="margin-top:2mm"><colgroup><col style="width:27%"><col></colgroup>'
           '<tr><td class="s">Call 911 or go to the ER now</td><td><b>Call 911 first:</b> heavy bleeding (spurting, pouring or soaking through): press on the exact spot until help arrives, do not wait 10 minutes · light oozing not stopped after 10 minutes of pressing · catheter open, cracked or out · sudden breathlessness<br><i>Tumawag muna sa 911: malakas na pagdurugo (diinan ang mismong butas hanggang dumating ang tulong), kaunting tagas na ayaw tumigil matapos ang 10 minutong diin, bukas o natanggal na catheter, biglang hirap huminga.</i><br><b>ER now:</b> fever or chills with a catheter or graft<br><i>ER agad: lagnat o panginginig.</i></td></tr>'
           '<tr><td class="s">Call or go to the unit now, day or night</td><td>No buzz · a much weaker buzz · fever with a fistula. No answer? Go to the ER.<br><i>Walang ugong o humina ang ugong: tumawag agad, kahit gabi.</i></td></tr>'
           '<tr class="y"><td class="s">Tell the unit the same day</td><td>Red, sore or shiny skin · a new bulge or scab · cold, numb or painful hand · swollen arm · wet or loose dressing<br><i>May bago o kakaiba sa balat, kamay o dressing: sabihin sa unit sa araw ding iyon.</i></td></tr></table>')
    top = two(flds(f, [('Month and year', 'mo')]), flds(f, [('Unit phone', 'up')]))
    return ap('<span class="who p">Patient · one page a month</span><p class="lead">Tick what is <b>normal</b>. An empty box is your reason to call. Fistula or graft: use the first three. Catheter: use “skin” and “dressing.” '
              'Take your temperature whenever you feel unwell. Bring this page to dialysis.</p>' + top + '<div style="height:1.4mm"></div>' + two(half(1, 16), half(17, 31)) + act)


def builder():
    f = Form('vap')
    m = dict(slug=SLUG,
             title='Vascular Access Passport: Emergency Sheet, Wallet Cards and Dialysis Unit Handoff',
             doc_title='Vascular Access Passport',
             subject='Fillable passport for a dialysis fistula, graft or catheter: a sheet that tells any ER, clinic or laboratory which arm not to use and what to do first for bleeding, clotting, fever or an open catheter; wallet cards in English and Tagalog; and records for the dialysis unit covering maturity checks, needle-site rotation, catheter line care and handoff, plus a daily symptom tracker.',
             keywords='vascular access passport, dialysis access card, AV fistula card, graft, dialysis catheter card, arm restriction, no blood pressure, venipuncture, fistula maturation checklist, cannulation log, rope ladder, buttonhole, catheter care log, dialysis handoff, emergency room, Philippines',
             guide='guides/hemodialysis-access-lifeline',
             more_guides=[('downloads/rcm-av-fistula-graft-self-care', 'AV fistula and graft self-care (handout)'),
                          ('downloads/rcm-dialysis-catheter-care', 'Caring for my dialysis catheter (handout)'),
                          ('downloads/rcm-kidney-wallet-cards', 'Kidney wallet cards (handout)'),
                          ('downloads/rcm-travel-transient-dialysis-checklist', 'Travel and transient dialysis checklist (handout)')],
             tools=[('access-passport', 'Access card maker with QR code')],
             reviewed='January 2, 2027', reviewed_iso='2027-01-02',
             tag='Patient and unit record · Dialysis access', tag_color='red', emoji='🩸',
             hero_title='Vascular Access Passport', hero_sub='Show this page first, in any clinic, laboratory or emergency room. <em>Ipakita muna ito.</em>',
             no_reflow=True, links_page=4,
             disclaimer='The patient’s own care team fills in and updates this record; it does not replace their judgment or your hospital’s protocol.')
    pages = [('Show This Page First', p1(f)), ('For Emergency and Non-Dialysis Staff', p2(f)), ('Wallet Cards', p3(f)), ('How to Use and Sources', p9()),
             ('Dialysis Unit Handoff', p4(f)), ('Is the New Fistula Ready?', p5(f)), ('Needle-Site Map and Log', p6(f)), ('Catheter: Dwell Time and Line Care', p7(f)), ('My Daily Access Check', p8(f))]
    return m, pages, XREFS


def p9():
    return ap(h('Which pages do I need?')
              + '<table class="t"><tr><th style="width:46mm">You have</th><th>Carry every day</th><th>Keep at the dialysis unit</th></tr>'
                '<tr><td class="lb">A working fistula or graft</td><td>Pages 1 and 2, red card</td><td>Pages 5 and 7</td></tr>'
                '<tr><td class="lb">A new fistula and a catheter</td><td>Pages 1 and 2, both cards</td><td>Pages 5, 6 and 8</td></tr>'
                '<tr><td class="lb">A catheter only</td><td>Pages 1 and 2, blue card</td><td>Pages 5 and 8</td></tr>'
                '<tr><td class="lb">CKD, not yet on dialysis</td><td>The green card</td><td>Not needed yet</td></tr></table>'
              + h('Make it work in real life')
              + '<ul style="font-size:10.4pt;line-height:1.42"><li><b>Fill it in with your nurse,</b> not alone. Ask them to read the arm and side back to you.</li>'
                '<li><b>Call the after-hours number once</b> to be sure someone answers.</li>'
                '<li><b>Give copies</b> to one family member and to your dialysis unit. Keep the ER sheet in your go-bag.</li>'
                '<li><b>Replace it the same week</b> after a new access, a procedure, or a change of unit. An old passport can send a needle to the wrong arm.</li>'
                '<li><b>Leave out</b> PhilHealth, SSS and other ID numbers, your address, birth date and infection results. </li>'
                '<li><b>Going to another unit?</b> Bring page 5 and the latest page 7 or 8.</li></ul>'
              + h('Why these rules')
              + '<ul style="font-size:9.8pt;line-height:1.4"><li><b>The arm.</b> A fistula works because fast artery blood has widened the vein. A cuff or tourniquet stops that flow, and stopped blood clots. A needle outside dialysis can scar or infect the one vein that keeps you on dialysis.</li>'
                '<li><b>The catheter.</b> Its tip lies near the heart. When you sit up and breathe in, an open line can pull in air. In one UK investigation, a patient’s heart stopped minutes after ward staff opened a dialysis catheter without clamping it.</li>'
                '<li><b>The ladder.</b> Each needle hole heals with a small scar. Spreading the holes keeps any one spot from thinning into a bulge.</li></ul>'
              + '<p class="lead" style="font-size:8.6pt;color:#4b5563;margin-top:2mm">Strength of the advice: the 2-week minimum for fistulas and avoiding catheters opened by untrained staff are strong recommendations. Most other timing, needling and line-care advice rests on expert opinion or limited studies, so your unit’s policy may differ.</p>')
