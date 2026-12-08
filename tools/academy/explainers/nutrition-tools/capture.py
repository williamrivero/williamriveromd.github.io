"""Capture the three CKD nutrition tools for the explainer (Dec 8 2026): the Nutrition Prescription Calculator for a made-up
CKD G3b patient with diabetes, then the Recipe Analyzer (sinigang example) and the Food Label Scanner (instant noodles sample)
reading the same saved profile. The calculator's own PDF is rendered with pdftoppm. Site served at :8765."""
import asyncio, sys, os, subprocess, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import explainer_capture as ec
from explainer_capture import *
from playwright.async_api import async_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/nutrition-tools/img'; WORK = os.path.dirname(OUT)
B = 'http://localhost:8765/guides/'
def pdfpage(pdf, name, page=1, w=860):
    subprocess.run(['pdftoppm', '-png', '-r', '110', '-f', str(page), '-l', str(page), '-singlefile', pdf, f'{OUT}/{name}'], check=True)
    from PIL import Image; im = Image.open(f'{OUT}/{name}.png')
    ec.META[name] = dict(w=w, h=round(im.height * w / im.width), hl={}); json.dump(ec.META, open(f'{OUT}/meta.json', 'w'), indent=0)
async def main():
    setout(OUT)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={'width': 860, 'height': 900}, device_scale_factor=2, accept_downloads=True)
        pg = await ctx.new_page(); await pg.set_viewport_size({'width': 1100, 'height': 900})
        await pg.goto(B + 'calc-ckd-nutrition-rx.html', wait_until='networkidle'); await pg.wait_for_timeout(2500)
        await pg.add_style_tag(content='.rcn-toast{display:none!important}')
        await shot(pg, 'hero', [0, 0, 1100, 800], {}, pad=0)
        await hide_chrome(pg); await pg.add_style_tag(content='.nav-strip,.cv-rail,.cv-dock{display:none!important}')
        for k, v in [('#f-wt', '62'), ('#f-ht', '165'), ('#f-age', '62'), ('#f-sk', '5.4'), ('#f-sp', '5.1')]: await pg.fill(k, v)
        await pg.select_option('#f-sex', 'M'); await pg.select_option('#f-stage', '3b'); await pg.select_option('#f-act', 'light')
        await pg.check('#c-dm'); await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{WORK}/calc-full.png', full_page=True)
        await shot(pg, 'form', [pg.locator('#f-name'), pg.locator('#f-pstrat')], {'wt': pg.locator('#f-wt'), 'stage': pg.locator('#f-stage'), 'labs': pg.locator('#f-sk'), 'pstrat': pg.locator('#f-pstrat')}, pad=60, maxh=900)
        await shot(pg, 'mods', [pg.locator('#c-dm'), pg.locator('#c-ka'), pg.get_by_role('button', name='Calculate My Daily Targets →')], {'dm': pg.locator('#c-dm').locator('xpath=..'), 'calc': pg.get_by_role('button', name='Calculate My Daily Targets →')}, pad=40)
        await pg.get_by_role('button', name='Calculate My Daily Targets →').click(); await pg.wait_for_timeout(2000)
        await pg.screenshot(path=f'{WORK}/calc-res.png', full_page=True)
        macro = pg.locator('#macro-tbody').locator('xpath=ancestor::table[1]')
        await shot(pg, 'macro', [pg.locator('#res-h3'), macro], {'prot': pg.locator('#macro-tbody tr').filter(has_text='Protein').first, 'energy': pg.locator('#macro-tbody tr').filter(has_text='Energy').first}, maxh=900)
        await shot(pg, 'meals', pg.locator('#meal-strip'), {}, pad=20)
        mineral = pg.locator('#mineral-tbody').locator('xpath=ancestor::table[1]')
        await shot(pg, 'minerals', mineral, {'na': pg.locator('#mineral-tbody tr').filter(has_text='Sodium').first, 'k': pg.locator('#mineral-tbody tr').filter(has_text='Potassium').first, 'p': pg.locator('#mineral-tbody tr').filter(has_text='Phosphorus').first}, maxh=900)
        await shot(pg, 'dietrx', pg.locator('#diet-rx-box'), {'prot': pg.locator('#diet-rx-box').get_by_text('PROTEIN', exact=True).first.locator('xpath=..'), 'k': pg.locator('#diet-rx-box').get_by_text('POTASSIUM', exact=True).first.locator('xpath=..'), 'pdf': pg.locator('#diet-rx-box').get_by_role('button', name='⬇ PDF').first}, maxh=900)
        await shot(pg, 'mealplan', pg.locator('#meal-plan-wrap'), {}, maxh=800)
        pdfb = pg.locator('#results-panel').get_by_role('button', name='⬇ PDF').first
        await shot(pg, 'pdfbtn', pdfb.locator('xpath=..'), {'pdf': pdfb, 'print': pg.locator('#results-panel').get_by_role('button', name='⎙ Print / Save').first}, pad=20)
        try:
            async with pg.expect_download(timeout=20000) as d: await pdfb.click()
            dl = await d.value; await dl.save_as(f'{WORK}/rx.pdf'); pdfpage(f'{WORK}/rx.pdf', 'rxpdf')
        except Exception as e: print('PDF download failed', e)
        # Recipe Analyzer, same saved profile
        p2 = await ctx.new_page(); await p2.goto(B + 'ckd-recipe-analyzer.html', wait_until='networkidle'); await p2.wait_for_timeout(2000); await hide_chrome(p2)
        await p2.add_style_tag(content='.nav-strip{display:none!important}')
        await shot(p2, 'rprof', p2.locator('#cnr-prof'), {'who': p2.locator('#cnr-prof').get_by_text('Whose targets?').first}, maxh=600)
        await p2.locator('[data-ex="sinigang"]').click(); await p2.wait_for_timeout(600)
        await shot(p2, 'ring', [p2.locator('#cnr-name'), p2.locator('#cnr-go'), p2.locator('#cnr-ing')], {'ex': p2.locator('[data-ex="sinigang"]'), 'ing': p2.locator('#cnr-ing'), 'leach': p2.locator('#cnr-leach').locator('xpath=..'), 'go': p2.locator('#cnr-go')}, pad=30, maxh=900)
        await p2.locator('#cnr-go').click(); await p2.wait_for_timeout(2000)
        out = p2.locator('#cnr-out')
        open(f'{WORK}/recipe.txt', 'w').write(await out.inner_text())
        await shot(p2, 'rout', out, {'verdict': out.get_by_text('Use with changes').first, 'na': out.get_by_text('ABOVE BUDGET', exact=False).first.locator('xpath=..'), 'nc': out.get_by_text('Not counted').first}, maxh=1000)
        await shot(p2, 'rhelp', out.get_by_text('Changes that would help').first.locator('xpath=..'), {}, maxh=700)
        # Label Scanner
        p3 = await ctx.new_page(); await p3.goto(B + 'ckd-label-scanner.html', wait_until='networkidle'); await p3.wait_for_timeout(2000); await hide_chrome(p3)
        await p3.add_style_tag(content='.nav-strip{display:none!important}')
        await shot(p3, 'lstart', [p3.locator('#cnl-prof'), p3.locator('#cnl-drop')], {'drop': p3.locator('#cnl-drop'), 'cam': p3.locator('#cnl-cam')}, maxh=900)
        await p3.locator('[data-sample="noodles"]').click(); await p3.wait_for_timeout(1500)
        open(f'{WORK}/label.txt', 'w').write(await p3.locator('#cnl-out').inner_text())
        await shot(p3, 'lfields', p3.locator('#cnl-fields'), {'k': p3.locator('#cnl-fields').get_by_text('Potassium (mg)').first, 'ingl': p3.locator('#cnl-ing')}, maxh=900)
        lo = p3.locator('#cnl-out')
        await shot(p3, 'lout', lo, {'verdict': lo.get_by_text('Not a good fit').first, 'unk': lo.get_by_text('Not known', exact=False).first.locator('xpath=..'), 'ing': lo.get_by_text('Ingredient list check').first}, maxh=1100)
        await b.close()
asyncio.run(main())
