"""Renal shake swap (Dec 20 2026): type follows the plate, allergy/diet/halal blocks, label and grocery carry the shake.
Run from the repository root with a local server: python3 -m http.server 8765
Usage: python3 tools/kitchen/test_renal_shake.py [chromium path]"""
import json, re, sys
from playwright.sync_api import sync_playwright
BASE = 'http://localhost:8765'
fails = []
def check(cond, msg):
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond: fails.append(msg)
def prot(p):
    m = re.search(r'Protein\s+(?:at least\s+)?([\d.]+)\s*g', p.locator('#kk-label').text_content()); return float(m.group(1)) if m else None
def kidney(p, n):
    m = re.search(n + r'\s+(?:at least\s+)?([\d,]+)\s*mg', p.locator('#kk-label').text_content()); return float(m.group(1).replace(',', '')) if m else None
with sync_playwright() as pw:
    kw = {'executable_path': sys.argv[1]} if len(sys.argv) > 1 else {}
    b = pw.chromium.launch(**kw); ctx = b.new_context(); p = ctx.new_page(); errs = []
    p.on('pageerror', lambda e: errs.append(str(e)))
    # A recipe without the option has no switch
    p.goto(f'{BASE}/kidney-kitchen/tinolang-manok-sayote.html'); p.wait_for_timeout(400)
    check(p.locator('#kk-ons').count() == 0, 'no switch on a recipe without the option')
    for slug in ['overnight-oats-apple-cinnamon', 'knickerbocker-light', 'champorado-light']:
        p.goto(f'{BASE}/kidney-kitchen/{slug}.html'); p.evaluate("() => localStorage.clear()"); p.reload(); p.wait_for_timeout(400)
        check(p.locator('#kk-ons').count() == 1, slug + ': switch present')
        p.click('[data-plate="family"]'); p.wait_for_timeout(150)
        check(p.locator('#kk-ons').is_disabled(), slug + ': family plate disables the switch')
        p.click('[data-plate="hd"]'); p.wait_for_timeout(150)
        check(not p.locator('#kk-ons').is_disabled() and 'dialysis-type' in p.locator('#kk-onstype').text_content(), slug + ': dialysis plate offers the dialysis type')
        p0 = prot(p); p.check('#kk-ons'); p.wait_for_timeout(200); p1 = prot(p)
        ing = p.locator('#kk-ing').text_content()
        check(p1 is not None and p0 is not None and p1 > p0, f'{slug}: protein rises with the shake on the dialysis plate ({p0} -> {p1})')
        check('renal shake, dialysis type' in ing and ' mL' in ing, slug + ': ingredient list names the dialysis-type shake in mL')
        p.click('[data-plate="nd"]'); p.wait_for_timeout(200)
        check('not-on-dialysis' in p.locator('#kk-onstype').text_content() and 'not-on-dialysis type' in p.locator('#kk-ing').text_content(), slug + ': pre-dialysis plate switches to the lower-protein type')
        p.click('#kk-add'); p.wait_for_timeout(100)
        L = json.loads(p.evaluate("() => localStorage.getItem('rcm-kitchen-list')"))
        check(L and L[0].get('ons') == 'nd', slug + ': grocery entry remembers the shake type')
    # Grocery list shows the shake line with its pack price
    p.goto(f'{BASE}/kidney-kitchen/grocery-list.html'); p.wait_for_timeout(600)
    g = p.locator('main').inner_text()
    check('Renal shake, not-on-dialysis type' in g, 'grocery list has the shake line')
    # Visible text never names a brand
    p.goto(f'{BASE}/kidney-kitchen/champorado-light.html'); p.wait_for_timeout(400)
    vis = p.locator('body').inner_text()
    check(not re.search(r'Nepro|Suplena|Fresubin|Novasource|Abbott|Nestl|Fresenius', vis), 'no brand name in visible text')
    # Allergy, vegan and halal block the switch
    for diet, why in [({'allergies': ['dairy']}, 'milk'), ({'allergies': ['soy']}, 'soy'), ({'diet': 'vegan'}, 'milk'), ({'diet': 'halal'}, 'halal')]:
        x = {'allergies': [], 'diet': '', 'dislikes': '', 'conditions': {}, 'texture': 'regular'}; x.update(diet)
        p.evaluate("x => { localStorage.setItem('rcm-kitchen-diet', JSON.stringify(x)); localStorage.setItem('rcm-kitchen-ons', '1'); }", x)
        p.reload(); p.wait_for_timeout(400); p.click('[data-plate="hd"]'); p.wait_for_timeout(150)
        check(p.locator('#kk-ons').is_disabled() and not p.locator('#kk-ons').is_checked() and why in p.locator('#kk-onsnote').text_content(), f'{diet}: switch off with reason')
        check('renal shake' not in p.locator('#kk-ing').text_content(), f'{diet}: shake not in ingredients')
    check(not errs, 'no page errors: ' + '; '.join(errs[:3]))
    b.close()
print('\n' + ('PASS' if not fails else f'{len(fails)} FAIL'))
sys.exit(1 if fails else 0)
