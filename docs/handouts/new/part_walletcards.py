"""My Kidney Wallet Cards (December 17, 2026; Dr. Rivero asked for fillable wallet-card templates: dialysis identity,
transplant identity, vascular access, allergies and more, as ONE combined kit under Handouts & Booklets).

Pilot (this build): Dialysis ID for hemodialysis, Dialysis ID for peritoneal dialysis, Transplant ID. Later cards in the
plan (catheter and save-my-veins variants of the arm card, allergies and medicines, Kidney Alert refresh, steroid
alert) join the same kit; the cards that already live inside other handouts stay there and are linked.

Each card is a fold-over pair of 86 x 54 mm panels (card()/cardrow(fold=True), .nh-card in _companion-new.css):
front = pre-printed asks for staff, tick boxes only; back = the patient's own details. Folded it is credit-card size.

Data minimization (plan doc, Dec 16 2026): no ID numbers, address, birth date, diagnosis list, infection status,
blood type or donor details on any card.

Card wording sources: KDOQI vascular access 2019 (Lok 2020), ISPD peritonitis 2022 (Li 2022), MHRA icodextrin glucose
meter warning, KDIGO transplant recipient 2009, ESE/Endocrine Society 2024 glucocorticoid-induced adrenal
insufficiency (Beuschlein 2024), KDIGO 2024 CKD (NSAIDs, drug dosing).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import Form, sec, box, ul, p, steps, card, cardrow as _cardrow  # noqa: E402
from refs import R as REFS, doi, url  # noqa: E402

SLUG = 'rcm-kidney-wallet-cards'

XREFS = {
    'TX_KDIGO09': 'Kidney Disease: Improving Global Outcomes (KDIGO) Transplant Work Group. (2009). KDIGO clinical practice guideline for the care of kidney transplant recipients. <em>American Journal of Transplantation</em>, <em>9</em>(Suppl 3), S1–S155. ' + doi('10.1111/j.1600-6143.2009.02834.x'),
    'ESE24': 'Beuschlein, F., Else, T., Bancos, I., Hahner, S., Hamidi, O., van Hulsteijn, L., Husebye, E. S., Karavitaki, N., Prete, A., Vaidya, A., Yedinak, C., &amp; Dekkers, O. M. (2024). European Society of Endocrinology and Endocrine Society joint clinical guideline: Diagnosis and therapy of glucocorticoid-induced adrenal insufficiency. <em>European Journal of Endocrinology</em>, <em>190</em>(5), G25–G51. ' + doi('10.1093/ejendo/lvae029'),
    'MHRA_ICO': 'Medicines and Healthcare products Regulatory Agency. (2014). <em>Extraneal and products that contain (or are metabolised to) maltose, xylose, or galactose: False blood glucose readings</em> [Drug Safety Update]. ' + url('https://www.gov.uk/drug-safety-update/extraneal-and-products-that-contain-or-are-metabolised-to-maltose-xylose-or-galactose-false-blood-glucose-readings'),
}

def cardrow(left, right, fold=True):
    """Shared cardrow, but the table shrinks to the two 86 mm panels so the fold sits exactly on their shared edge."""
    return _cardrow(left, right, fold=True).replace('<table class="nh-cardrow">',
                                                    '<table class="nh-cardrow" style="width:auto;margin-left:auto;margin-right:auto">', 1)


CHK = 'width:2.8mm;height:2.8mm;margin:0 .6mm 0 0;vertical-align:-.5mm'

# One hue per card (design pass, Dec 17 2026): the hue runs through the header, the key ask and the sheet label.
HUE = {'hd': ('#b42318', '#fdecea'), 'pd': ('#0e6f86', '#e3f2f6'), 'tx': ('#1f7a4d', '#e6f3ec')}
NAVY = '#0c2452'
LOGO = '../images/brand-rcm-logo-pdf.png'

STYLE = """<style>
.wc .nh-card{position:relative;padding:0;border-color:#9aa3ad;background:#fff;font-family:Inter,'Segoe UI',Arial,sans-serif}
.wc .wc-hd{padding:1.6mm 3mm 1.3mm;color:#fff}
.wc .fold-l .wc-hd{border-top-left-radius:2.8mm}
.wc .fold-r .wc-hd{border-top-right-radius:2.8mm}
.wc .wc-hd .t{font-size:8.6pt;font-weight:800;letter-spacing:.02em;line-height:1.1}
.wc .wc-hd .s{font-size:6.6pt;font-weight:500;opacity:.92;letter-spacing:.04em;margin-top:.3mm}
.wc .wc-bd{padding:1.3mm 3mm 0}
.wc .wc-row{font-size:7.2pt;line-height:1.25;margin:0 0 .55mm;color:#1f2a37}
.wc .wc-row b{display:inline-block;min-width:15mm;font-size:6.4pt;letter-spacing:.05em;text-transform:uppercase;color:#5b6472}
.wc .wc-rows{border-collapse:collapse;width:100%}
.wc .wc-rows td{padding:0 0 .5mm;vertical-align:top;font-size:7.2pt;line-height:1.25;color:#1f2a37}
.wc .wc-rows td.l{font-size:6.3pt;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#5b6472;padding-top:.25mm}
.wc .wc-key{font-size:7.4pt;font-weight:700;line-height:1.22;padding:.9mm 1.6mm;border-radius:1.2mm;margin:.9mm 0 .7mm}
.wc .wc-asks{margin:0;padding:0;list-style:none}
.wc .wc-asks li{font-size:7pt;line-height:1.22;margin:0 0 .45mm;padding-left:2.4mm;position:relative;color:#1f2a37}
.wc .wc-asks li:before{content:"";position:absolute;left:0;top:1.1mm;width:1.1mm;height:1.1mm;border-radius:50%;background:currentColor}
.wc .wc-ft{position:absolute;left:0;right:0;bottom:0;height:6mm;padding:0 3mm;border-top:.5pt solid #e3e7ec;font-size:6.4pt;color:#5b6472}
.wc .wc-ft table{width:100%;height:6mm;border-collapse:collapse}
.wc .wc-ft td{vertical-align:middle;padding:0}
.wc .wc-911{display:inline-block;font-weight:800;color:#fff;background:#b42318;border-radius:.9mm;padding:.35mm 1.2mm;letter-spacing:.04em}
.wc .wc-ft img{height:3.6mm;vertical-align:middle}
.wc .wc-fields{width:100%;border-collapse:collapse;margin-top:.2mm}
.wc .wc-fields td{padding:0;vertical-align:bottom}
.wc .wc-fields td.l{font-size:5.9pt;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#5b6472;white-space:nowrap;padding:0 1.4mm 0 0;width:1%;height:4.35mm}
.wc .wc-fields input.rcm-in{height:3.9mm;font-size:7.8pt;border:none;border-bottom:.5pt solid #b8c0ca;background:#f7f9fb}
.wc .wc-tag{display:inline-block;font-size:7.4pt;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#fff;border-radius:3mm;padding:.5mm 2.6mm;margin:3mm 0 .8mm}
.wc .nh-foldtip{font-size:7pt;margin-top:.3mm}
.wc .wc-tiles{width:100%;border-collapse:separate;border-spacing:2.5mm 0;margin:1mm -2.5mm 0}
.wc .wc-tile{vertical-align:top;border-radius:2.5mm;padding:0;overflow:hidden;width:33%}
.wc .wc-tile .h{color:#fff;padding:2mm 3mm;font-weight:800;font-size:10.5pt;line-height:1.15}
.wc .wc-tile .h small{display:block;font-weight:500;font-size:8pt;opacity:.92;margin-top:.4mm}
.wc .wc-tile .b{padding:2mm 3mm 2.4mm;font-size:9pt;line-height:1.35;color:#1f2a37}
.wc .wc-tile .b b{color:#0c2452}
.wc .wc-also{font-size:9pt;color:#374151;margin:2.2mm 0 0;padding:1.8mm 3mm;background:#f3f5f8;border-radius:2mm}
</style>"""


def ticks(f, labels, hint):
    """Inline tick boxes with short labels, sized for a card."""
    return ' '.join('<span style="white-space:nowrap;margin-right:.4mm">%s%s</span>'
                    % (f.c(hint, '3mm').replace('style="width:3mm;height:3mm"', 'style="%s"' % CHK), lab) for lab in labels)


def foot(left):
    return ('<div class="wc-ft"><table><tr><td>%s</td><td style="text-align:right"><img src="%s" alt="Renal Care Matters"></td>'
            '</tr></table></div>' % (left, LOGO))


def front(key, title, sub, rows, keyask, asks, lw='16mm'):
    hue, tint = HUE[key]
    body = ('<div class="wc-hd" style="background:%s"><div class="t">%s</div><div class="s">%s</div></div>' % (hue, title, sub)
            + '<div class="wc-bd">'
            + '<table class="wc-rows">%s</table>' % ''.join('<tr><td class="l" style="width:%s">%s</td><td>%s</td></tr>' % (lw, a, b) for a, b in rows)
            + '<div class="wc-key" style="background:%s;color:%s">%s</div>' % (tint, hue, keyask)
            + '<ul class="wc-asks" style="color:%s">%s</ul></div>' % (hue, ''.join('<li><span style="color:#1f2a37">%s</span></li>' % a for a in asks))
            + foot('<span class="wc-911">EMERGENCY 911</span>'))
    return card(body, 'fold-l')


def back(f, title, rows):
    trs = ''.join('<tr><td class="l">%s</td><td>%s</td></tr>' % (lab, f.i(h)) for lab, h in rows)
    body = ('<div class="wc-hd" style="background:%s"><div class="t">%s</div><div class="s">AKING DETALYE · KEEP THIS SIDE UP-TO-DATE</div></div>' % (NAVY, title)
            + '<div class="wc-bd" style="padding-top:.8mm"><table class="wc-fields">%s</table></div>' % trs)
    return card(body, 'fold-r')


SHARED_TOP = [('Name', 'name'), ('Nephrologist, phone', 'neph')]
SHARED_END = [('Allergies', 'allergy'), ('Emergency contact', 'ec'), ('Updated', 'upd')]


def hd_card(f):
    fr = front('hd', 'I AM ON HEMODIALYSIS', 'NAGDA-DIALYSIS AKO', [
        ('Days', ticks(f, ['M', 'T', 'W', 'Th', 'F', 'Sa'], 'hdday')),
        ('Shift', ticks(f, ['AM', 'Noon', 'PM', 'Night'], 'hdshift')),
        ('Access', ticks(f, ['fistula', 'graft', 'catheter'], 'hdacc')),
        ('Side', ticks(f, ['left arm', 'right arm', 'neck/chest'], 'hdside'))],
        'Do not use my access arm for BP, blood draws, IV lines or injections.',
        ['Missed dialysis or weak? <b>Check my potassium and ECG.</b>',
         'I have a fluid limit: ask before IV fluids.',
         'Dose all medicines for kidney failure.'])
    bk = back(f, 'MY DIALYSIS DETAILS', SHARED_TOP + [('Dialysis unit, phone', 'unit'), ('After-hours number', 'ah'),
                                                     ('Dry weight, date', 'dw')] + SHARED_END)
    return cardrow(fr, bk, fold=True)


def pd_card(f):
    fr = front('pd', 'I AM ON PERITONEAL DIALYSIS', 'NAGPE-PD AKO', [
        ('Type', ticks(f, ['CAPD (bags)', 'APD (cycler)'], 'pdtype')),
        ('Icodextrin', ticks(f, ['yes (Extraneal)', 'no'], 'pdico'))],
        'Cloudy bag or belly pain = peritonitis until proven otherwise. Call my PD team now, even at night. Keep the cloudy bag.',
        ['<b>On icodextrin:</b> check glucose by lab or a glucose-specific meter; some meters read falsely high.',
         'Do not cut, pull or uncap my PD catheter.',
         'Dose all medicines for kidney failure.'])
    bk = back(f, 'MY PD DETAILS', SHARED_TOP + [('PD unit, phone', 'unit'), ('After-hours number', 'ah'),
                                               ('PD supplier hotline', 'sup'),
                                               ('Bags or cycler plan', 'plan')] + SHARED_END)
    return cardrow(fr, bk, fold=True)


def tx_card(f):
    fr = front('tx', 'I HAVE A KIDNEY TRANSPLANT', 'MAY TRANSPLANT AKO SA BATO', [
        ('I take', ticks(f, ['tacrolimus', 'cyclosporine', 'prednisone'], 'txmed') + '<br>'
         + ticks(f, ['mycophenolate', 'azathioprine', 'sirolimus/everolimus'], 'txmed'))],
        'Do not stop my anti-rejection medicines. Cannot keep them down? Call my transplant team now, even at night.',
        ['Check drug interactions first (clarithromycin, azoles, rifampicin).',
         '<b>No live vaccines. No NSAIDs.</b>',
         'On prednisone: I may need a stress dose in severe illness or surgery.'], lw='10mm')
    bk = back(f, 'MY TRANSPLANT DETAILS', [('Name', 'name'), ('Transplant date', 'txdate'),
                                           ('Center, phone', 'center'), ('24-hour number', 'ah'),
                                           ('Transplant doctor', 'txdoc')] + SHARED_END)
    return cardrow(fr, bk, fold=True)


RULER = ('<div style="margin:2mm 0 0;font-size:7.5pt;color:#4b5563">Size check: this bar must measure 85.6 mm (a bank card) on paper.'
         '<table style="width:85.6mm;table-layout:fixed;border-collapse:collapse;margin-top:.8mm"><tr>'
         + ''.join('<td style="width:%smm;height:3mm;padding:0;border:0.6pt solid #13315a;background:%s"></td>'
                   % (w, '#13315a' if k % 2 == 0 else '#ffffff') for k, w in enumerate([10] * 8 + [5.6]))
         + '</tr></table></div>')


def builder():
    f = Form('wc')
    m = dict(slug=SLUG,
             title='My Kidney Wallet Cards: Dialysis and Transplant ID Cards to Fill In and Carry',
             doc_title='My Kidney Wallet Cards',
             subject='Fillable, credit-card-size wallet cards for Filipino kidney patients to show nurses, doctors, laboratories and pharmacies: a hemodialysis ID card (days, shift, access arm), a peritoneal dialysis ID card (peritonitis warning, icodextrin glucose-meter warning) and a kidney transplant ID card (anti-rejection medicines, drug interactions, no live vaccines). Fill in on screen or by hand, print at actual size, cut, fold and laminate.',
             keywords='kidney wallet card, dialysis ID card, hemodialysis card, peritoneal dialysis card, transplant ID card, medical alert card, access arm, icodextrin, tacrolimus, Philippines',
             guide='guides/hemodialysis-access-lifeline',
             more_guides=[('downloads/rcm-av-fistula-graft-self-care', 'Arm-alert card: AV fistula or graft (handout)'),
                          ('downloads/rcm-contrast-nsaid-alert-card', 'Kidney Alert card: contrast and NSAIDs (handout)'),
                          ('downloads/rcm-medication-list-wallet-card', 'Medicine list and wallet card (handout)'),
                          ('downloads/rcm-emergency-red-flag-card', 'Emergency red-flag card (handout)'),
                          ('downloads/rcm-pd-exchange-exit-site-log', 'PD exchange and exit-site log (handout)'),
                          ('downloads/rcm-kidney-transplant-first-100-days', 'My first 100 days with a transplant (handout)'),
                          ('guides/peritoneal-dialysis-ckd', 'Peritoneal dialysis'),
                          ('guides/kidney-transplant', 'Kidney transplant')],
             tools=[],
             reviewed='December 17, 2026', reviewed_iso='2026-12-17',
             tag='Patient form · Wallet cards to fill in', tag_color='teal', emoji='🪪',
             hero_title='My Kidney<br><em>Wallet Cards</em>',
             hero_sub='Credit-card-size cards that speak for you when you cannot.<br><em>Fill in, print at actual size, cut, fold and carry.</em>',
             no_reflow=True,
             disclaimer='You and your own care team fill in these cards; they do not replace their advice. Prepare &amp; print on renalcarematters.com fills them on your device; the site keeps no copy.',
             stats=[('HD', 'hemodialysis ID card'), ('PD', 'peritoneal dialysis ID card'), ('Tx', 'kidney transplant ID card')])

    def tile(key, name, sub, who, what):
        hue, tint = HUE[key]
        return ('<td class="wc-tile" style="background:%s"><div class="h" style="background:%s">%s<small>%s</small></div>'
                '<div class="b"><b>For:</b> %s<br><b>On the front:</b> %s</div></td>' % (tint, hue, name, sub, who, what))
    tiles = ('<table class="wc-tiles"><tr>'
             + tile('hd', 'Hemodialysis ID', 'Nagda-dialysis ako', 'everyone on hemodialysis',
                    'dialysis days and shift, access and side, protect the access arm, check potassium')
             + tile('pd', 'Peritoneal dialysis ID', 'Nagpe-PD ako', 'everyone on CAPD or APD',
                    'peritonitis warning, icodextrin and glucose meters, catheter care')
             + tile('tx', 'Transplant ID', 'May transplant ako sa bato', 'every kidney transplant recipient',
                    'anti-rejection medicines, drug interactions, no live vaccines, steroid stress dose')
             + '</tr></table>'
             + '<div class="wc-also"><b>Living with CKD, not on dialysis?</b> Carry the Kidney Alert card (contrast dye and NSAIDs). '
               '<b>Everyone:</b> the medicine card and the emergency red-flag card. Both are separate handouts on renalcarematters.com.</div>')
    how = steps(['<b>Fill in the back</b> on screen with Prepare &amp; print, or by hand in block letters with a black pen. Your doctor or nurse can help.',
                 '<b>Print at Actual size (100%)</b>, not “Fit to page”. The size bar below must measure 85.6 mm, the width of a bank card.',
                 '<b>Cut</b> on the dashed line, <b>fold</b> on the dotted line, then laminate or cover with clear tape.',
                 '<b>Carry it behind your ID</b> and show it before any needle, scan or new medicine. Take a photo for a family member’s phone.',
                 '<b>Make a new card</b> when your unit, schedule, medicines or emergency contact change.'], 'teal')
    keepoff = ul(['No PhilHealth, SSS, GSIS, senior or PWD numbers, and no home address or birth date.',
                  'No list of illnesses, test results or infection status: only what changes care in the first hour.',
                  'For a transplant from a living donor: never the donor’s name.'])
    s1 = sec(1, 'Pick <em>your card</em>', tiles, 'teal', divider=False)
    s2 = sec(2, 'Make it <em>in five steps</em>', how + RULER, 'blue')
    s3 = sec(3, 'What we <em>leave off</em> on purpose',
             keepoff + p('A lost card should help a stranger help you, without telling your whole story. Filled in on screen, '
                         'the cards stay on your device: the site does not receive or keep what you type.', 'nh-small'), 'green')
    note = '<div class="nh-cutnote">Print at actual size · fill in · cut on the dashed line · fold on the dotted line · laminate</div>'

    def tag(key, label):
        return '<div class="wc-tag" style="background:%s">%s</div>' % (HUE[key][0], label)
    s4 = sec(4, 'Your <em>ID cards</em>',
             note + tag('hd', 'Hemodialysis') + hd_card(f) + tag('pd', 'Peritoneal dialysis') + pd_card(f)
             + tag('tx', 'Kidney transplant') + tx_card(f), 'teal', divider=False)
    s5 = sec(5, 'Check your card <em>before you laminate</em>',
             f.chklist(['My name is spelled as on my government ID.',
                        'My unit confirmed the after-hours number on my card, and I called it once and someone answered.',
                        'The access side ticked on my card is the arm my dialysis team uses.',
                        'The medicines ticked match what I take today.',
                        'My emergency contact knows they are on my card.',
                        'I wrote today’s date on the back.',
                        'My doctor or nurse looked it over (optional).'])
             + p('Bring the card to your next clinic or dialysis visit and ask the team to check it with you.', 'nh-small'), 'green', divider=False)
    W = lambda x: '<div class="wc">%s</div>' % x
    pages = [('Pick, Make and Carry Your Card', STYLE + W(s1 + s2 + s3)), ('Your ID Cards', W(s4)),
             ('Check Before You Laminate', W(s5))]
    return m, pages, [REFS['LOK'], REFS['LI'], XREFS['MHRA_ICO'], XREFS['TX_KDIGO09'], XREFS['ESE24'], REFS['KDIGO24']]
