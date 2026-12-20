import glob
"""Run with python3 tools/kitchen/test_profile_carryover.py. Uses Playwright without network access.
William's report (Dec 20 2026): he changed his kidney profile to hemodialysis, 65 kg, 146 cm, female, lightly active,
age blank, and My Kidney-fit Score still showed the old CKD G3a profile. The profile now saves itself on every edit;
this test fills that exact profile and checks every recipe card, a recipe page open in another tab, and all 152 pages."""
import os
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
URL = 'https://kitchen.test/kidney-kitchen/'
CHROMIUM = os.environ.get('KK_CHROMIUM') or ('/opt/pw-browsers/chromium' if Path('/opt/pw-browsers/chromium').exists() else None)


def local(route):
    path = (ROOT / urlparse(route.request.url).path.lstrip('/')).resolve()
    if path.is_dir():
        path /= 'index.html'
    elif not path.suffix and path.with_suffix('.html').is_file():
        path = path.with_suffix('.html')
    if ROOT not in path.parents or path.suffix not in ('.js', '.html', '.css', '.json') or not path.is_file():
        route.fulfill(status=204)
    else:
        route.fulfill(path=path)


def fill(page, pairs):
    page.evaluate('''pairs => { const f = document.getElementById('kk-pform');
      for (const [id, v] of pairs) { const e = f.querySelector(id); e.value = v;
        e.dispatchEvent(new Event('input', {bubbles: true})); e.dispatchEvent(new Event('change', {bubbles: true})); } }''', pairs)
    page.wait_for_timeout(700)


def test_profile_carryover():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=CHROMIUM) if CHROMIUM else pw.chromium.launch()
        try:
            ctx = browser.new_context(viewport={'width': 1280, 'height': 900})
            ctx.route('**/*', local)
            errors = []
            ctx.on('page', lambda pg: pg.on('pageerror', lambda e: errors.append(str(e))))
            home = ctx.new_page(); home.goto(URL)
            recipe = ctx.new_page(); recipe.goto(URL + 'tinolang-manok-sayote.html')
            # The old profile: CKD G3a with the same body.
            fill(home, [['#p-stage', '3a'], ['#p-wt', '65'], ['#p-ht', '146'], ['#p-sex', 'F'], ['#p-act', 'light']])
            assert 'CKD G3a' in recipe.locator('.kk-kid .who').inner_text()
            # William's change: hemodialysis, no Save press, age left blank.
            fill(home, [['#p-stage', 'HD']])
            stored = home.evaluate("JSON.parse(localStorage.getItem('rcm-ckd-nutri-profile')).p")
            assert stored['stage'] == 'hd' and stored['weight'] == 65 and stored['height'] == 146 and stored['sex'] == 'F' and 'age' not in stored, stored
            who = recipe.locator('.kk-kid .who').inner_text()
            assert who.startswith('Your profile: Hemodialysis, 54.1 kg adjusted body weight (from 65 kg, BMI 30.5)'), who
            cards = home.locator('[data-kk-card]')
            n = cards.count()
            assert n == len(glob.glob(str(Path(__file__).resolve().parent / 'recipes' / '*.json'))), n
            texts = cards.locator('.kk-fitbox').all_inner_texts()
            assert all('Based on a sample profile' not in t for t in texts)
            assert all(('Dialysis plate' in t) or ('per serving' in t) or ('Personalized' in t) for t in texts), [t[:80] for t in texts if 'Dialysis plate' not in t][:3]
            # Every recipe page reads the same saved profile.
            slugs = home.evaluate("Object.keys(window.RCMKitchenData.recipes)")
            page = ctx.new_page()
            for slug in slugs:
                page.goto(URL + slug + '.html')
                assert page.locator('.kk-kid .who').inner_text().startswith('Your profile: Hemodialysis'), slug
                assert page.locator('.kk-kid .mkf').count() == 1, slug
            assert not errors, errors
            print(f'Passed: profile autosaves, other tab updates, {n} cards and {len(slugs)} recipe pages use the hemodialysis profile')
        finally:
            browser.close()


if __name__ == '__main__':
    test_profile_carryover()
