"""Clinical-usefulness pages for the new-set DIET handouts (December 1, 2026): everyday Filipino food heat map,
fast-food heat map, eating out, FAQ and teach-back, a "For your clinician" page, and the visual-abstract page.

Food grades and drug tiles come from docs/handouts/engine/clinical_diet_2026_12_01.py (site food-guide values,
qualitative grades with their basis, APPROVED Drug Index tiles only)."""
import html as H
import sys
from pathlib import Path

from common import ROOT, sec, box, ul, p, two

sys.path.insert(0, str(ROOT / 'docs' / 'handouts' / 'engine'))
import clinical_diet_2026_12_01 as CD  # noqa: E402

WORD = {'H': 'High', 'M': 'Mod.', 'L': 'Low'}


def chip(g):
    lv, num = g
    return '<td class="hx %s">%s%s</td>' % (lv.lower(), WORD[lv], ('<br><span class="hn">%s</span>' % num) if num else '')


def everyday_parts():
    """Split the everyday table into three page-sized parts at group titles."""
    groups, cur = [], None
    for r in CD.EVERYDAY:
        if r[0] == 't':
            cur = [r[1], []]
            groups.append(cur)
        else:
            cur[1].append(r)
    return [groups[0:2], groups[2:5], groups[5:7]]


def everyday_table(groups, cols=('Na', 'K', 'P', 'F')):
    names = {'Na': 'Sodium', 'K': 'Potassium', 'P': 'Phosphorus', 'F': 'Fluid'}
    idx = {'Na': 2, 'K': 3, 'P': 4, 'F': 5}
    head = ('<table class="nh-heat"><tr><th class="f">Food</th><th class="por">Portion</th>'
            + ''.join('<th>%s</th>' % names[c] for c in cols) + '<th class="b">Basis</th></tr>')
    rows = []
    for title, items in groups:
        rows.append('<tr class="grp"><td colspan="%d">%s</td></tr>' % (3 + len(cols), title))
        for r in items:
            b = 'Site food-guide value' if r[6] == 'S' else r[6]
            rows.append('<tr><td class="f">%s</td><td class="por">%s</td>%s<td class="b">%s</td></tr>'
                        % (r[0], r[1], ''.join(chip(r[idx[c]]) for c in cols), b))
    return head + ''.join(rows) + '</table>'


def fastfood_table():
    head = ('<table class="nh-heat ff"><tr><th class="f">Item (no brands)</th><th>Sodium</th><th>Potassium</th><th>Phosphorus</th>'
            '<th>Fluid</th><th class="b">Basis</th><th class="b">Better order</th></tr>')
    rows = ''.join('<tr><td class="f">%s</td>%s%s%s%s<td class="b">%s</td><td class="b">%s</td></tr>'
                   % (it, chip(na), chip(k), chip(ph), chip(fl), b, bo) for it, na, k, ph, fl, b, bo in CD.FASTFOOD)
    return head + rows + '</table>'


KEY = ('<div class="nh-small"><b>How to read it:</b> <span class="hk h">High</span> eat rarely, small portion · '
       '<span class="hk m">Mod.</span> one small portion · <span class="hk l">Low</span> usually fine within your plan. Numbers are approximate '
       'values per portion from the renalcarematters.com food guides (Philippine Food Composition Tables, USDA FoodData Central); grades '
       'without a number are qualitative, for the reason given. Fluid = a drink, soup or very watery food. Limit potassium or phosphorus '
       'only if your team has told you to.</div>')

EATOUT_NH = box('teal', 'Eating out, deliveries and handaan', ul([
    '<b>Turo-turo or carinderia:</b> choose the dish first, then ask for the sauce on the side; inihaw or steamed over prito.',
    '<b>Fast-food chains:</b> grilled chicken without the skin, plain rice, water; skip gravy, soup and extra sauce packets.',
    '<b>Sabaw:</b> eat the meat and some vegetables; leave most of the soup.',
    '<b>Ask for</b> “less sauce, no extra patis or toyo”; take half the rice if your team limits it; share one meal.',
    '<b>Drinks:</b> water in a small cup; no softdrinks or juice refills.',
    '<b>If you overdid it:</b> keep the next meals plain; on dialysis, breathlessness, chest pain, weakness or a pounding heartbeat means the ER now.']))


def tiles_nh(slugs):
    t = CD.tiles_table(slugs)
    return t.replace('class="fl-t heat tiles"', 'class="nh-tbl nh-tiles"').replace('class="fl-note"', 'class="nh-small"')


def clin_page(c):
    body = (box('blue', 'Guideline position (grades as stated)', ul(c['gl']))
            + box('teal', 'Monitoring', ul(c['mon'])))
    if c.get('drugs'):
        body += '<div class="nh-bh" style="margin:2mm 0 1mm">Kidney dosing tiles (Drug Index)</div>' + tiles_nh(c['drugs'])
    body += two(box('amber', 'Common pitfalls', ul(c['pit'])), box('green', 'When to refer', p(c.get('refer', CD.COMMON_REFER))))
    body += p('<b>Links:</b> ' + ' · '.join('<a href="%s/%s">%s</a>' % (CD.SITE, a, H.escape(b)) for a, b in c['links']), 'nh-small')
    return body


def faq_block(c, num):
    return sec(num, 'Questions people ask', ''.join('<p class="nh-p"><b>%s</b> %s</p>' % qa for qa in c['faq'])
               + box('green', 'Teach-back: say it in your own words', '<ol class="nh-ol">' + ''.join('<li>%s</li>' % t for t in c['teach'])
                     + '</ol>' + p('Ask your nurse, dietitian or doctor to check your answers.', 'nh-small')), 'green', divider=False)


def _pick(stem):
    j = ROOT / 'images' / 'handouts' / 'print' / (stem + '.jpg')
    return ('print/%s.jpg' if j.is_file() else '%s.png') % stem


def fig_block(title, sub, stem, alt):
    """A full-width (174 mm) figure with a compact head; '' until images/handouts/<stem>.png exists."""
    if not (ROOT / 'images' / 'handouts' / (stem + '.png')).is_file():
        return ''
    return ('<div class="nh-figblk"><div class="fig-head"><div class="fig-title">%s</div><div class="fig-sub">%s</div></div>'
            '<img class="fig-w174" src="../images/handouts/%s" alt="%s"></div>' % (title, sub, _pick(stem), alt))


def pair_page(title, blocks):
    """Two landscape figures on one page (Dec 1 2026: no half-empty figure pages)."""
    blocks = [b for b in blocks if b]
    return (title, ''.join(blocks)) if blocks else None


def va_page(slug):
    f = ROOT / 'images' / 'handouts' / ('va-%s.png' % slug)
    if not f.is_file():
        return None
    return ('At a Glance', '<div class="fig-head"><div class="fig-title">At a <em>glance</em></div>'
            '<div class="fig-sub">The key messages of this handout in one picture.</div></div>'
            '<img class="fig-w174" src="../images/handouts/%s" alt="Visual abstract: the key messages of this handout at a glance">' % _pick('va-%s' % slug))


def extra_pages(slug, c, start_num, everyday=True, fastfood=True, faq=True, clinician=True, eatout=True):
    """Return (pages, n_sections_used). Each tuple is (title, body)."""
    out = []
    n = start_num
    va = pair_page('At a Glance; Order Smarter', [
        fig_block('At a <em>glance</em>', 'The key messages of this handout in one picture.', 'va-%s' % slug,
                  'Visual abstract: the key messages of this handout at a glance'),
        fig_block('Order <em>smarter</em>', 'The same fast-food counter: a usual order and a kidney-smarter one.', 'fastfood-better-order',
                  'A kidney-smarter fast-food order next to a usual order') if fastfood else ''])
    if va:
        out.append(va)
    if everyday:
        for k, part in enumerate(everyday_parts()):
            head = (KEY if k == 0 else '')
            out.append(('Everyday Filipino Food Heat Map (%d of 3)' % (k + 1),
                        sec(n, 'Everyday Filipino food heat map <em>(%d of 3)</em>' % (k + 1), head + everyday_table(part), 'amber', divider=False)))
            n += 1
    if fastfood:
        out.append(('Fast-Food Heat Map',
                    sec(n, 'Fast-food heat map <em>(generic items, no brands)</em>', fastfood_table()
                        + p('Values marked with a number come from the site food guides; others are qualitative. Chains and recipes differ.', 'nh-small'),
                        'amber', divider=False)))
        n += 1
    if clinician:
        out.append(('For Your Clinician', sec(n, 'For your <em>clinician</em>', p('For doctors, nurses and dietitians.', 'nh-small') + clin_page(c), 'blue', divider=False)))
        n += 1
    if faq:
        out.append(('Eating Out, Questions and Teach-Back' if eatout else 'Questions and Teach-Back', (EATOUT_NH if eatout else '') + faq_block(c, n)))
        n += 1
    return out, n


# ------------------------------------------------------------------ per-handout clinician content
SWAPS = dict(CD.D['wgmr-potassium-food-guide'])
SWAPS['links'] = [('guides/potassium-hyperkalemia-ckd', 'Full guide'), ('guides/calc-potassium-load', 'Potassium load calculator'),
                  ('drugs/interactions', 'Interaction checker'), ('drugs/med-scheduler', 'Med Scheduler')]

STONES = dict(
    drugs=['potassium-citrate', 'allopurinol'],
    gl=['<b>AUA 2014 (medical management of kidney stones):</b> fluid intake to reach a urine volume of at least 2.5 liters a day for stone formers (Standard; evidence grade B) — in heart failure, advanced CKD or dialysis, the kidney team sets fluids instead.',
        'Calcium stones with high urine calcium: limit sodium and keep dietary calcium at 1,000–1,200 mg a day (Standard; B). Calcium oxalate stones with high urine oxalate: limit oxalate-rich foods and keep calcium normal (Expert Opinion).',
        'Recurrent calcium stones: thiazide for high or high-normal urine calcium; potassium citrate for low urine citrate; allopurinol for hyperuricosuria with normal urine calcium (Standard; B).'],
    mon=['Initial screening: diet and medical history, serum electrolytes, calcium, creatinine and uric acid, urinalysis (Standard; B); stone analysis at least once when available (Standard; C).',
         '24-hour urine for high-risk or recurrent stone formers (Standard; B); a single 24-hour urine within 6 months of starting treatment, then yearly or as stone activity requires (Expert Opinion).',
         'Potassium during potassium citrate; potassium and sodium during thiazides.'],
    pit=['Cutting dietary calcium raises oxalate absorption and stone risk.',
         'Potassium citrate in reduced kidney function: contraindicated in chronic renal failure on the label (see tiles).',
         'Generic “drink more water” advice for a patient with heart failure, advanced CKD or on dialysis.'],
    refer='Refer for recurrent or extensive stones (KDIGO 2024 practice point), stones with obstruction, infection or a solitary kidney, and for metabolic evaluation when 24-hour urine testing is not available locally.',
    links=[('guides/managing-kidney-stones', 'Full guide'), ('drugs/potassium-citrate', 'Potassium citrate'), ('drugs/allopurinol', 'Allopurinol'),
           ('drugs/interactions', 'Interaction checker')],
    faq=[('Should I stop milk and cheese?', 'No. Normal calcium from food helps prevent the common calcium oxalate stones.'),
         ('How do I know I drink enough?', 'Pale urine through the day, unless your team limits your fluids.'),
         ('Does calamansi juice help?', 'Citrus provides citrate; ask your team, especially if your potassium is high.'),
         ('Will I need tests?', 'A stone analysis and urine tests help your doctor choose the right prevention.')],
    teach=['What color should your urine be?', 'Name two salty foods you will cut down.', 'Why should you keep eating calcium?'])

HOLSEASON = dict(
    faq=[('Can I eat lechon?', 'One slice of the meat, without the skin and the sarsa, fits most plans.'),
         ('My unit is closed on a holiday. What do I do?', 'Ask now for the rescheduled session; never skip one.'),
         ('Is fruit salad healthy?', 'It is high in potassium and sugar: 2 kutsara, not a bowl.'),
         ('Can I take a pain reliever for a hangover?', 'Not an NSAID. Ask your doctor which one is safe for you.')],
    teach=['Name your three biggest holiday kidney traps.', 'When is your next dialysis session over the holidays?', 'Which symptoms mean the ER now?'])


def wire(m, pages, slug, c, start, **kw):
    """Insert the visual-abstract page as page 2 and append the extra pages (FAQ last, where the links box lands)."""
    extra, _ = extra_pages(slug, c, start, **kw)
    va = [e for e in extra if e[0] == 'At a Glance']
    rest = [e for e in extra if e[0] != 'At a Glance']
    pages = list(pages) + rest
    if va:
        pages = pages[:1] + va + pages[1:]
    return pages
