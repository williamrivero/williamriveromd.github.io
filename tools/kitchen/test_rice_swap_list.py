"""Rice swap carries into the recipe's ingredient list, steps, cook mode and grocery list (William, Dec 20 2026).
Run from the repository root with a local server: python3 -m http.server 8765"""
import json, sys
from playwright.sync_api import sync_playwright
BASE = 'http://localhost:8765'
SLUG = 'tinolang-manok-sayote'
fails = []
def check(cond, msg):
    if not cond: fails.append(msg)
with sync_playwright() as pw:
    kw = {'executable_path': sys.argv[1]} if len(sys.argv) > 1 else {}
    b = pw.chromium.launch(**kw); p = b.new_page(); errs = []
    p.on('pageerror', lambda e: errs.append(str(e)))
    p.goto(f'{BASE}/kidney-kitchen/{SLUG}.html'); p.wait_for_timeout(500)
    step0 = p.locator('.kk-steps .kk-rice').first.text_content()
    check('1 cup' in step0 and 'rice' in step0, 'white rice step text: ' + step0)
    check('1 cup cooked white rice' in p.locator('#kk-ing').text_content(), 'white rice ingredient line')
    p.select_option('#kk-swap', 'adlai'); p.wait_for_timeout(200)
    ing = p.locator('#kk-ing').text_content()
    check('Adlai per plate, instead of 1 cup white rice' in ing and '56 g dry' in ing, 'adlai ingredient line: ' + ing[-200:])
    check(p.locator('.kk-steps .kk-rice').first.text_content() == 'adlai cooked from 56 g dry', 'adlai step text')
    p.select_option('#kk-swap', 'brown'); p.wait_for_timeout(200)
    check(p.locator('.kk-steps .kk-rice').first.text_content() == '1 cup cooked brown rice', 'brown step text')
    check('Brown rice per plate' in p.locator('#kk-ing').text_content(), 'brown ingredient line')
    p.evaluate("() => document.getElementById('kk-cook').click()"); p.wait_for_timeout(400)
    body = ''
    for _ in range(12):
        if not p.locator('.kk-cook-body').count(): break
        body += p.locator('.kk-cook-body').text_content()
        if '1 cup cooked brown rice' in body: break
        nx = p.locator('.kk-cook [data-go="1"]').first
        if not nx.count() or nx.is_disabled(): break
        nx.click(); p.wait_for_timeout(80)
    check('1 cup cooked brown rice' in body, 'cook mode shows brown rice')
    if p.locator('.kk-cook-x').count(): p.click('.kk-cook-x'); p.wait_for_timeout(200)
    p.click('[data-rice="0"]'); p.wait_for_timeout(200)
    check('No rice: dish only' in p.locator('#kk-ing').text_content(), 'dish only line')
    check(p.locator('.kk-steps .kk-rice').first.text_content() == step0, 'dish only restores step text')
    p.click('[data-rice="1"]'); p.select_option('#kk-swap', 'adlai'); p.wait_for_timeout(200)
    p.evaluate("s => localStorage.setItem('rcm-kitchen-list', JSON.stringify([{slug: s, servings: 4, hd: 0}]))", SLUG)
    p.goto(f'{BASE}/kidney-kitchen/grocery-list.html'); p.wait_for_timeout(600)
    g = p.locator('#kk-glist').text_content()
    check('Adlai' in g and 'priced as white rice' in g and 'Rice, uncooked' not in g, 'grocery list adlai: ' + g[:300])
    p.evaluate("() => localStorage.setItem('rcm-kitchen-riceswap', 'konjac')"); p.reload(); p.wait_for_timeout(600)
    g = p.locator('#kk-glist').text_content()
    check('Konjac rice' in g and 'enough for 632 g cooked' in g, 'grocery list konjac: ' + g[:300])
    p.evaluate("() => localStorage.setItem('rcm-kitchen-riceswap', 'white')"); p.reload(); p.wait_for_timeout(600)
    check('Rice, uncooked (well-milled)' in p.locator('#kk-glist').text_content(), 'grocery list white rice')
    check(not errs, 'page errors: ' + '; '.join(errs))
    b.close()
if fails: print('FAILED:\n- ' + '\n- '.join(fails)); sys.exit(1)
print('Passed: rice swap shows in ingredients, steps, cook mode and the grocery list; Dish only and white rice restore')
