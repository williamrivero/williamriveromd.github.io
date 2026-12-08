"""Render the clinical-usefulness content (content.py) for both handout pipelines (agent B, Dec 1 2026).

- nh_pages(slug, f)   -> list of (title, body) pages for docs/handouts/new (fixed .page layout)
- fl_blocks(slug)     -> list of top-level HTML blocks for docs/handouts/src (flow engine)
- heat_map()          -> the KDIGO 2024 GFR x albuminuria chart in HTML/CSS (classes in _companion-links.css)
- figure slots        -> fill themselves when images/handouts/<file> exists."""
import base64
import html as H
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import content as CT  # noqa: E402
from va_specs import figs_for  # noqa: E402

SITE = 'https://renalcarematters.com'
G = CT.G


def qr(path, cls='rcm-qr-s'):
    import segno
    url = SITE + '/' + path
    svg = segno.make(url, error='m').svg_inline(scale=1, border=2, dark='#0f1e2e', light='#ffffff', omitsize=True).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)  # img needs xmlns (Dec 8 2026)
    return ('<img class="%s" alt="QR code to %s" src="data:image/svg+xml;base64,%s">'
            % (cls, H.escape(url), base64.b64encode(svg.encode()).decode()))


def exists(path):
    p = path.split('#')[0].split('?')[0].strip('/')
    if p in ('drugs', 'guides', 'academy', ''):
        return True
    return (ROOT / (p + '.html')).exists() or (ROOT / p).is_file() or (ROOT / p / 'index.html').exists()


def links_row(e):
    links = []
    for path, label in e.get('links', []):
        if not exists(path):
            raise SystemExit('clinical_b: link target missing: %s' % path)
        links.append('<a href="%s/%s">%s</a>' % (SITE, path, H.escape(label)))
    qpath, qcap = e['qr']
    if not exists(qpath):
        raise SystemExit('clinical_b: QR target missing: %s' % qpath)
    return ('<table class="rcm-cl-links"><tr><td class="q">%s<div class="cap">%s</div></td><td><b>On the site:</b> %s</td></tr></table>'
            % (qr(qpath), H.escape(qcap), ' · '.join(links)))


# ------------------------------------------------------------------ KDIGO heat map
HEAT = [('G1', '≥90', 'Normal or high', ['rk-low', 'rk-mod', 'rk-high']),
        ('G2', '60–89', 'Mildly decreased', ['rk-low', 'rk-mod', 'rk-high']),
        ('G3a', '45–59', 'Mildly to moderately decreased', ['rk-mod', 'rk-high', 'rk-vhigh']),
        ('G3b', '30–44', 'Moderately to severely decreased', ['rk-high', 'rk-vhigh', 'rk-vhigh']),
        ('G4', '15–29', 'Severely decreased', ['rk-vhigh', 'rk-vhigh', 'rk-vhigh']),
        ('G5', '<15', 'Kidney failure', ['rk-vhigh', 'rk-vhigh', 'rk-vhigh'])]
LEG = [('rk-low', 'Low risk (no CKD if there are no other signs of kidney damage)'), ('rk-mod', 'Moderately increased risk'),
       ('rk-high', 'High risk'), ('rk-vhigh', 'Very high risk')]
WORD = {'rk-low': 'Low', 'rk-mod': 'Moderate', 'rk-high': 'High', 'rk-vhigh': 'Very high'}


def heat_map():
    head = ('<tr><th class="gh">eGFR category<span class="sub">mL/min/1.73 m²</span></th>'
            '<th>A1<span class="sub">Normal to mildly increased<br>UACR &lt;30 mg/g · &lt;3 mg/mmol</span></th>'
            '<th>A2<span class="sub">Moderately increased<br>UACR 30–300 mg/g · 3–30 mg/mmol</span></th>'
            '<th>A3<span class="sub">Severely increased<br>UACR &gt;300 mg/g · &gt;30 mg/mmol</span></th></tr>')
    rows = ''.join('<tr><th class="gh">%s · %s<span class="sub">%s</span></th>%s</tr>' % (
        g, H.escape(r), lab, ''.join('<td class="%s">%s</td>' % (c, WORD[c]) for c in cells)) for g, r, lab, cells in HEAT)
    leg = '<div class="rcm-heat-legend">' + ''.join('<span><i class="%s"></i>%s</span>' % (c, t) for c, t in LEG) + '</div>'
    cap = ('<div class="nh-small" style="font-size:9pt;color:#374151">Chart redrawn as HTML from the KDIGO 2024 classification of CKD by eGFR (G) and '
           'urine albumin-to-creatinine ratio (A) categories, colored by risk (Kidney Disease: Improving Global Outcomes [KDIGO] CKD Work Group, 2024). '
           'UACR = urine albumin-to-creatinine ratio.</div>')
    return '<table class="rcm-heat"><thead>%s</thead><tbody>%s</tbody></table>%s%s' % (head, rows, leg, cap)


HEAT_EXPLAIN = [
    '<b>eGFR</b> (estimated glomerular filtration rate) is worked out from a blood test (creatinine) and shows <b>how well your kidneys filter</b>. Lower means less filtering.',
    '<b>UACR</b> (urine albumin-to-creatinine ratio) is a urine test that shows <b>how much albumin, a protein, leaks</b> through the kidney filters. Higher means more damage.',
    '<b>Find your box:</b> go down to your eGFR row, then across to your UACR column. <b>The color shows your risk</b> of your kidneys getting worse and of heart problems, not just your "stage number".',
    '<b>One test is not enough.</b> CKD means the change has lasted <b>more than 3 months</b>, so your stage is set from at least 2 results, 3 or more months apart.',
    '<b>Albumin in the urine matters even when eGFR is normal.</b> A person in G1 or G2 with A3 is already at high risk, and treatment can lower that risk.',
    '<b>Your team decides how often to test you.</b> The higher the risk color, the more often your blood and urine are usually checked.']


# ------------------------------------------------------------------ figures
def print_copy(fname):
    """~300 dpi print copy at 174 mm (2055 px wide JPEG q85) in images/handouts/print/; returns the path under images/handouts/."""
    from PIL import Image
    src = ROOT / 'images' / 'handouts' / fname
    out = ROOT / 'images' / 'handouts' / 'print' / (Path(fname).stem + '.jpg')
    if src.is_file() and (not out.is_file() or out.stat().st_mtime < src.stat().st_mtime):
        out.parent.mkdir(exist_ok=True)
        im = Image.open(src).convert('RGB')
        im = im.resize((2055, round(im.height * 2055 / im.width)), Image.LANCZOS)
        im.save(out, quality=85, optimize=True, dpi=(300, 300))
    return 'print/' + out.name if out.is_file() else fname


def fig_sections_nh(slug):
    """Figures for the fixed-page handouts as flowing sections (title, html), only for art that exists.
    hook.pack() places them inline with text under them, so no figure gets a half-empty page of its own."""
    out = []
    for f in figs_for(slug):
        if not (ROOT / 'images' / 'handouts' / f['file']).is_file():
            continue
        cap = {'va': '<b>At a glance.</b> The key messages of this handout in one picture.', 'howto': '<b>How to fill this in.</b>'}.get(f['figtype'], '<b>%s.</b>' % H.escape(f['title']))
        out.append((f['title'], '<div class="sec"><figure style="margin:1.5mm 0 1mm"><img src="../images/handouts/%s" alt="%s" '
                    'style="display:block;width:174mm;max-width:100%%;height:auto;margin:0 auto">'
                    '<figcaption class="nh-small" style="margin-top:1mm">%s</figcaption></figure></div>' % (print_copy(f['file']), H.escape(f['title']), cap)))
    return out


def fig_slots_nh(slug):  # kept for compatibility: figures no longer get pages of their own
    return []


def fig_blocks_fl(slug):
    out = []
    for f in figs_for(slug):
        cap = {'va': '<b>At a glance.</b> The key messages of this handout in one picture.', 'howto': '<b>How to fill this in.</b>'}.get(f['figtype'], '')
        out.append('<figure class="fl-fig w174" data-if-exists="images/handouts/%s"><img src="../images/handouts/%s" alt="%s">'
                   '<figcaption>%s</figcaption></figure>' % (f['file'], print_copy(f['file']), H.escape(f['title']), cap))
    return out


# ------------------------------------------------------------------ shared pieces
def numbers_table(rows, inp, chk=None):
    body = ''.join('<tr><td><b>%s</b>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        lab, ('<br><span style="font-size:9pt;color:#4b5563">%s</span>' % hint) if hint else '', inp('my'), inp('tg'), inp('dt'))
        for lab, hint in rows)
    return body


def faq_html(faq):
    return '<dl class="rcm-faq">' + ''.join('<dt>%s</dt><dd>%s</dd>' % (q, a) for q, a in faq) + '</dl>'


def clin_items(e):
    return ''.join('<div class="rcm-cl-sub"><b>%s</b><ul>%s</ul></div>' % (h, ''.join('<li>%s</li>' % i for i in items)) for h, items in e['clin'])


# ================================================================== NEW SET (fixed pages)
def nh_pages(slug, f, start_num):
    """Return added SECTIONS (title, html) for a new handout; hook.py packs them into full pages.
    f = common.Form; start_num = next section number."""
    from common import sec, box, ul, two, p
    e = CT.C[slug]
    n = start_num
    out = []
    if e.get('custom') == 'bp':
        bp = bp_pages(f, n)
        out += bp
        n += len(bp)
    if e.get('example'):
        t, h = e['example']
        out.append(('Worked Example', sec(n, t, h, 'teal'))); n += 1
    if e.get('numbers'):
        tb = ('<table class="nh-tbl"><tr><th style="width:62mm">What to write</th><th>My number</th><th>My team\'s target</th><th style="width:26mm">Date</th></tr>'
              + numbers_table(e['numbers'], lambda h: f.i(h)) + '</table>'
              + p('Your team writes your targets. This handout gives no target of its own.', 'nh-small'))
        out.append(('My Numbers', sec(n, 'What your numbers mean <em>(write them in)</em>', tb, 'blue'))); n += 1
    if e.get('today') or e.get('er'):
        out.append(('When to Get Help', sec(n, 'Call today, or go to the <em>emergency room now</em>',
                    two(box('amber', 'Call your team today', ul(e.get('today', []))),
                        box('red', 'Go to the emergency room now', ul(e.get('er', [])))), 'red'))); n += 1
    if e.get('teach'):
        out.append(('Teach-Back', sec(n, 'Teach-back: <em>say it in your own words</em>',
                     p('Tick each question you can answer in your own words. Ask your team about any you cannot.', 'nh-small') + f.chklist(e['teach']), 'green'))); n += 1
    if e.get('faq'):
        out.append(('Questions People Ask', sec(n, 'Questions people ask', faq_html(e['faq']), 'teal'))); n += 1
    # clinician content in pieces, so pages can be filled (each piece is its own box)
    parts = e['clin']
    first = ('<div class="nh-box clin"><span class="rcm-cl-tag">For your clinician</span>' + clin_items(dict(clin=parts[:1])) + '</div>')
    out.append(('For Your Clinician', sec(n, 'For your <em>clinician</em>', first, 'blue'))); n += 1
    for part in parts[1:]:
        out.append(('For Your Clinician', '<div class="sec"><div class="nh-box clin">%s</div></div>' % clin_items(dict(clin=[part]))))
    out.append(('For Your Clinician', '<div class="sec"><div class="nh-box clin">%s</div></div>' % links_row(e)))
    out.append(('My Notes', sec(n, 'My questions for my next visit',
                ''.join(f.line('Question:', 'q') for _ in range(4)) + f.line('Answer and plan:', 'a') + f.line('Next tests and date:', 'nx'), 'blue')))
    return out


def bp_pages(f, n):
    from common import sec, box, ul, two, p
    X = CT.BP_EXTRA
    pr = (ul(X['proper'])
          + box('teal', 'Why technique matters', 'Talking, a full bladder, a crossed leg, an unsupported arm or the wrong cuff size can each change the reading. '
                'The American Heart Association lists these steps for home measurement (Muntner et al., 2019).'))
    s_a = sec(n, 'The proper way to take your <em>blood pressure</em> at home', pr, 'teal')
    rows = ''.join('<tr%s><td class="lbl">%s</td><td>%s</td><td>%s</td><td>%s</td><td class="c"><b>%s</b></td></tr>' % (
        ' class="alt"' if k % 2 else '', a, b, c, d, e_) for k, (a, b, c, d, e_) in enumerate(X['devices']))
    dev = ('<table class="nh-tbl"><tr><th style="width:34mm">Device</th><th>Good points</th><th>Drawbacks</th><th style="width:30mm">Who it suits</th><th style="width:22mm" class="c">Verdict</th></tr>'
           + rows + '</table>'
           + ul(['<b>Choose a validated upper-arm monitor.</b> Look up the model on <b>validatebp.org</b> (US Validated Device Listing) or <b>stridebp.org</b> (STRIDE BP) before you buy. Devices are not interchangeable even within one brand (Muntner et al., 2019).',
                 '<b>Irregular heartbeat (atrial fibrillation)?</b> Automatic monitors give a valid top (systolic) number but are less reliable for the bottom (diastolic) number. Tell your doctor; some monitors can detect atrial fibrillation (Muntner et al., 2019).']))
    s_b = sec(n + 1, 'Digital or manual? <em>Choosing a monitor</em>', dev, 'blue')
    chk = ul(['<b>Bring your monitor and cuff to the clinic.</b> Staff compare it with a manual reading: one after the other on the same arm, or at the same time on both arms, repeated 3 times.',
              '<b>Your clinic will compare the readings and tell you if the device is accurate.</b> There is no standard protocol for checking a home monitor once it leaves the factory, and the American Heart Association suggests this check for people whose home readings may be inaccurate (Muntner et al., 2019).',
              '<b>Check it once a year</b> (manufacturers usually advise recalibration every 1 or 2 years; follow yours), <b>after a drop</b>, and when the <b>cuff is worn</b>. <b>Replace the batteries</b> when the screen warns you.'])
    rows2 = ''.join('<tr><td>%s</td><td>%s</td>%s<td>%s</td><td>%s</td></tr>' % (
        f.i('cd', extra=' style="height:6mm"'), f.i('cm'),
        ''.join('<td>%s</td><td>%s</td>' % (f.i('h%d' % k), f.i('c%d' % k)) for k in (1, 2, 3)), f.i('res'), f.i('ini')) for _ in range(3))
    rec = ('<table class="nh-tbl log"><tr><th style="width:18mm">Date</th><th style="width:26mm">Device model</th>'
           + ''.join('<th>Home %d</th><th>Clinic %d</th>' % (k, k) for k in (1, 2, 3)) + '<th style="width:22mm">Result</th><th style="width:14mm">Staff</th></tr>' + rows2 + '</table>'
           + p('Write each pair as top/bottom number (for example 132/78). Result: "accurate" or "replace / recalibrate", as your clinic decides.', 'nh-small'))
    s_c = sec(n + 2, 'If you doubt your <em>digital monitor</em>', chk, 'amber')
    s_d = sec(n + 3, 'Device check record <em>(clinic fills in)</em>', rec, 'blue')
    cats = [('rk-low', 'Normal', '&lt;120', 'and &lt;80', 'Keep healthy habits.'),
            ('rk-mod', 'Elevated', '120–129', 'and &lt;80', 'Healthy habits now; your doctor checks again.'),
            ('rk-high', 'Stage 1 hypertension', '130–139', 'or 80–89', 'Your doctor decides on habits alone or medicines too, based on your overall risk.'),
            ('rk-vhigh', 'Stage 2 hypertension', '≥140', 'or ≥90', 'Usually habits plus medicines; your doctor sets the plan.')]
    trs = ''.join('<tr><td class="%s" style="font-weight:800">%s</td><td class="c">%s</td><td class="c">%s</td><td>%s</td></tr>' % c for c in cats)
    cat_tbl = ('<table class="nh-tbl"><tr><th style="width:44mm">Category (office reading, 2025 AHA/ACC)</th><th class="c" style="width:26mm">Top number (systolic)</th>'
               '<th class="c" style="width:28mm">Bottom number (diastolic)</th><th>What it generally means</th></tr>' + trs + '</table>'
               + p('If your top and bottom numbers fall in different rows, the higher row is your category. The category is set from the average of 2 or more careful readings on 2 or more occasions. '
                   'Categories from the 2025 AHA/ACC guideline (Jones et al., 2025), unchanged from the 2017 ACC/AHA guideline. '
                   'Some Philippine clinicians use the ESH/ISH 2020 grades, which use different cut-offs, and the 2020 Philippine guideline defines hypertension at an office reading of 140/90 or more.', 'nh-small'))
    home = ('<table class="nh-tbl"><tr><th>Office reading</th><th>Matching home reading (average)</th></tr>'
            + ''.join('<tr><td class="c">%s</td><td class="c"><b>%s</b></td></tr>' % r for r in [('120/80', '120/80'), ('130/80', '130/80'), ('140/90', '135/85'), ('160/100', '145/90')])
            + '</table>' + p('Home and office levels that correspond, as published (Muntner et al., 2019, adapted from the 2017 ACC/AHA guideline). These do not apply to readings taken in the dialysis unit.', 'nh-small'))
    mine = (two(f.line('My home average (top/bottom):', 'hav'), f.line('Over how many days:', 'hdays'))
            + two(f.line('My category (my doctor writes):', 'hcat'), f.line('Date:', 'hdt'))
            + f.line('My target (my doctor writes):', 'htg'))
    red = two(box('amber', 'Call your doctor today', ul(['Your home average is above the target your doctor wrote', 'Readings much higher than usual, with no symptoms'])),
              box('red', 'Go to the emergency room now', ul(['A very high reading <b>with</b> chest pain, breathlessness, a severe headache, confusion, vision changes, or weakness of the face, arm or leg'])))
    return [('Measuring Blood Pressure the Right Way', s_a), ('Choosing a Monitor', s_b), ('Checking Your Monitor', s_c), ('Device Check Record', s_d),
            ('Your Blood Pressure Category', sec(n + 4, 'Your blood pressure <em>category</em>', cat_tbl, 'blue')),
            ('Home Readings', sec(n + 5, 'Home readings and their <em>office match</em>', home + mine, 'teal')),
            ('High Readings', sec(n + 6, 'High readings: <em>call or go?</em>', red, 'red'))]


# ================================================================== ENGINE (flow blocks)
def fl_blocks(slug):
    e = CT.C[slug]
    B = []
    staff = e.get('staff')
    if staff:
        inner = ''.join('<div class="rcm-cl-sub"><b>%s</b><ul>%s</ul></div>' % (h, ''.join('<li>%s</li>' % i for i in items)) for h, items in staff)
        B.append('<h2 class="fl-h">How to use these data</h2>')
        B.append('<p class="fl-p">A short guide for the staff who fill in and review this form.</p>')
        B.append('<div class="fl-call clin"><div class="ct">How to use it · what the data mean · thresholds as the sources state them</div>%s</div>' % inner)
        return B
    if e.get('heat'):
        B.append('<h2 class="fl-h">Know your CKD stage: the KDIGO chart</h2>')
        B.append('<p class="fl-p">Two numbers tell your kidney story: eGFR from a blood test and urine albumin from a urine test. Read them together on this chart.</p>')
        B.append(heat_map())
        B.append('<ul class="fl-ul">' + ''.join('<li>%s</li>' % x for x in HEAT_EXPLAIN) + '</ul>')
    if e.get('numbers'):
        n = [0]

        def inp(h):
            n[0] += 1
            return '<input type="text" class="rcm-in" name="b_%s_%s%d" style="height:6mm">' % (slug[:10].replace('-', ''), h, n[0])
        B.append('<h2 class="fl-h">My numbers (write them in)</h2>')
        B.append('<p class="fl-p">Write your own results and the targets your team gives you.</p>')
        B.append('<table class="fl-t"><thead><tr><th style="width:62mm">What to write</th><th>My number</th><th>My team\'s target</th><th style="width:26mm">Date</th></tr></thead><tbody>'
                 + numbers_table(e['numbers'], inp) + '</tbody></table>')
        B.append('<p class="fl-p" style="font-size:9.5pt">Your team writes your targets. This handout gives no target of its own.</p>')
    if e.get('teach'):
        B.append('<h3 class="fl-h3">Teach-back: say it in your own words</h3>')
        B.append('<ul class="fl-ul rcm-tb" style="list-style:none;margin-left:0">' + ''.join(
            '<li><input type="checkbox" class="rcm-chk" name="b_%s_tb%d" style="width:3.4mm;height:3.4mm;display:inline-block;vertical-align:middle"> %s</li>' % (slug[:10].replace('-', ''), k, t)
            for k, t in enumerate(e['teach'])) + '</ul>')
    if e.get('faq'):
        B.append('<h3 class="fl-h3">Questions people ask</h3>')
        B.append('<div class="fl-call info">' + faq_html(e['faq']) + '</div>')
    B.append('<h2 class="fl-h">For your clinician</h2>')
    B.append('<p class="fl-p">Guideline positions, monitoring, drug points and links for the doctor or nurse who sees this handout. Grades are quoted only as the source states them.</p>')
    for h, items in e['clin']:
        B.append('<div class="fl-call clin"><div class="ct">%s</div><ul>%s</ul></div>' % (h, ''.join('<li>%s</li>' % i for i in items)))
    B.append('<div class="fl-call clin">%s</div>' % links_row(e))
    return B
