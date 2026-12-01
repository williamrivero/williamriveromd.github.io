#!/usr/bin/env python3
"""Clinical-usefulness additions to downloads/three-day-emergency-kidney-diet.html (approved v1.0, own stylesheet).
Adds, between <!-- CLIN-3DAY-START/END --> before the Sources lines: the visual abstract (when
images/handouts/va-three-day-emergency-kidney-diet.png exists), a relief-pack food heat map (site food-guide
values or qualitative grades), FAQ and teach-back, and a For your clinician box with APPROVED Drug Index tiles.
Idempotent. Then: python3 build_companion_pdfs.py three-day-emergency-kidney-diet"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).parent))
import clinical_diet_2026_12_01 as CD  # noqa: E402

P = ROOT / 'downloads' / 'three-day-emergency-kidney-diet.html'
VA = ROOT / 'images' / 'handouts' / 'va-three-day-emergency-kidney-diet.png'
PICK = ['Plain white rice (kanin)', 'Pandesal or white bread', 'Sardines in tomato sauce, undrained', 'Corned beef', 'Luncheon meat',
        'Hotdog or longganisa', 'Instant noodles (mami, pancit canton)', 'Egg, boiled', 'Softdrinks (cola)', 'Buko water', '3-in-1 coffee']
EXTRA = [('Canned fruit in juice, drained', '½ tasa', ('L', ''), ('L', '80 mg'), ('L', ''), ('L', ''), 'S', None)]
CSS = ('\n  .hm3 { width:100%; border-collapse:collapse; font-size:9.5pt; margin:1.5mm 0; }\n'
       '  .hm3 th { background:#1F3864; color:#fff; padding:1mm; text-align:left; }\n'
       '  .hm3 td { border:0.5pt solid #b8c2d0; padding:0.8mm 1mm; vertical-align:middle; }\n'
       '  .hm3 tr { break-inside:avoid; }\n'
       '  .hm3 td.h-hi { background:#fecaca; color:#7f1d1d; font-weight:700; text-align:center; }\n'
       '  .hm3 td.h-mid { background:#fde68a; color:#78350f; font-weight:700; text-align:center; }\n'
       '  .hm3 td.h-lo { background:#bbf7d0; color:#14532d; font-weight:700; text-align:center; }\n'
       '  .hm3 td.h-neu { background:#e5e7eb; color:#1f2937; text-align:center; }\n'
       '  .va3 { width:174mm; max-width:100%; height:auto; display:block; margin:2mm auto; }\n')


def heat():
    rows = [r for r in CD.EVERYDAY if r[0] in PICK] + EXTRA
    out = ['<table class="hm3"><tr><th>Food in a relief pack or evacuation center</th><th>Portion</th><th>Sodium</th><th>Potassium</th>'
           '<th>Phosphorus</th><th>Fluid</th><th>Basis</th></tr>']
    for r in rows:
        b = 'site food-guide value' if r[6] == 'S' else r[6]
        out.append('<tr><td><strong>%s</strong></td><td>%s</td>%s%s%s%s<td>%s</td></tr>'
                   % (r[0], r[1], CD.cell(r[2]), CD.cell(r[3]), CD.cell(r[4]), CD.cell(r[5]), b))
    return ''.join(out) + '</table>'


def block():
    va = ('<img class="va3" src="../images/handouts/print/va-three-day-emergency-kidney-diet.jpg" alt="Visual abstract: the three-day emergency kidney diet at a glance">'
          if VA.is_file() else '<!-- VA-SLOT:va-three-day-emergency-kidney-diet.png (rerun legacy_three_day_2026_12_01.py when the file exists) -->')
    tiles = CD.tiles_table(['calcium-polystyrene-sulfonate', 'sevelamer']).replace('class="fl-t heat tiles"', 'class="hm3"').replace('class="fl-note"', 'class="small"')
    return '\n'.join([
        '<!-- CLIN-3DAY-START -->', '<div class="pb"></div>', va,
        '<h2>Relief-pack foods: a heat map</h2>',
        '<p class="small">High = avoid or eat a very small portion · Mod. = one small portion · Low = usually fine. Numbers are approximate values per portion '
        'from the renalcarematters.com food guides (Philippine Food Composition Tables, USDA FoodData Central); other grades are qualitative. '
        'Rinse canned fish and drain canned fruit. Fluid = a drink or soup: it counts toward your limit.</p>', heat(),
        '<h2>Questions people ask</h2>',
        '<p><strong>Can I eat the relief goods?</strong> Choose rice, crackers, drained canned fruit and rinsed canned fish; skip instant-noodle soup and luncheon meat.</p>',
        '<p><strong>Can I drink coconut water or a sports drink if I am thirsty?</strong> No: they are high in potassium. Small sips of water within your limit.</p>',
        '<p><strong>My unit is closed. Do I wait?</strong> No. Call your unit the same day and ask for another unit that can dialyze you.</p>',
        '<p><strong>Do I still take my binder?</strong> Yes, with any meal that has protein, as prescribed.</p>',
        '<div class="box shade"><strong>Teach-back:</strong> 1. Name two relief foods you will skip. 2. How much fluid is in your plan today? 3. Which symptoms mean the ER now? '
        'Ask your nurse or doctor to check your answers.</div>',
        '<h2>For your clinician</h2>',
        '<div class="box"><p><strong>Basis.</strong> No graded guideline sets an emergency diet; this plan follows the National Kidney Foundation and Council on Renal '
        'Nutrition emergency meal-planning materials and the CMS/KCER patient guide listed below. Disaster-preparedness reviews advise patient education, '
        'a three-day food and medicine supply and pre-arranged alternate units (Sever 2024). Missed sessions after Hurricane Katrina were associated with '
        'hospitalization (Anderson 2009), and the long interdialytic interval with higher mortality (Foley 2011).</p>'
        '<p><strong>On return to dialysis.</strong> Weight gain, blood pressure, potassium and signs of fluid overload; restart held medicines as the plan says; '
        'consider an extra session when clinically indicated.</p>'
        '<p><strong>Pitfalls.</strong> Relief packs are salty and processed; coconut water and sports drinks are handed out; instant-noodle soup adds sodium and fluid; '
        'patients may not know an alternate unit. Fill in page 2 before typhoon season.</p></div>',
        '<p class="small"><strong>Kidney dosing tiles (Drug Index):</strong></p>', tiles,
        '<p class="small">References: Sever, M. S., Vanholder, R., &amp; Lameire, N. (2024). Disaster preparedness for people with kidney disease and kidney healthcare providers. '
        '<em>Current Opinion in Nephrology and Hypertension</em>, <em>33</em>(6), 613–620. https://doi.org/10.1097/MNH.0000000000001014 · '
        'Anderson, A. H., Cohen, A. J., Kutner, N. G., Kopp, J. B., Kimmel, P. L., &amp; Muntner, P. (2009). Missed dialysis sessions and hospitalization in hemodialysis '
        'patients after Hurricane Katrina. <em>Kidney International</em>, <em>75</em>(11), 1202–1208. https://doi.org/10.1038/ki.2009.5 · '
        + re.sub('<a [^>]*>([^<]*)</a>', r'\1', CD.REFS['FOLEY']) + ' · ' + re.sub('<a [^>]*>([^<]*)</a>', r'\1', CD.REFS['DRUGINDEX']) + '</p>',
        '<!-- CLIN-3DAY-END -->'])


def main():
    s = P.read_text()
    if '.hm3 {' not in s:
        s = s.replace('</style>', CSS + '</style>', 1)
    s = re.sub(r'\n?<!-- CLIN-3DAY-START -->.*?<!-- CLIN-3DAY-END -->', '', s, flags=re.S)
    anchor = s.rindex('<div class="box shade">', 0, s.index('<p class="src"><strong>Sources:'))
    s = s[:anchor] + block() + '\n' + s[anchor:]
    s = s.replace('<strong>Reviewed and approved by</strong> Version 1.0', 'Version 1.0, approved')
    P.write_text(s)
    print('ok')


if __name__ == '__main__':
    main()
