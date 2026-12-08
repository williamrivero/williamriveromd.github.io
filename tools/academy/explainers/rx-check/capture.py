"""Capture the Rx Check screens for the explainer (Dec 8 2026): the CKD stage 3b sample, read and checked; site served at :8765."""
import asyncio, sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from explainer_capture import *
from playwright.async_api import async_playwright
def fs(pg, t): return pg.locator('fieldset').filter(has=pg.locator('legend', has_text=t))
async def main():
    setout(sys.argv[1] if len(sys.argv) > 1 else '/tmp/rx-check/img')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={'width':860,'height':900}, device_scale_factor=2)
        await pg.goto('http://localhost:8765/drugs/rx-check.html', wait_until='networkidle'); await pg.wait_for_timeout(2500)
        await shot(pg, 'hero', [0,0,860,640], {'eyebrow': pg.locator('.dl-eyebrow').first, 'start': pg.get_by_role('link',name='Start a check')}, pad=0)
        await hide_chrome(pg)
        note = pg.get_by_text('What Renal Rx Check checks, and what it does not.').locator('xpath=..')
        await shot(pg, 'note', note, {'only': note.get_by_text('It checks kidney suitability only', exact=False).first})
        imp = pg.locator('#rxc-import')
        await pg.get_by_role('button',name='CKD stage 3b').click(); await pg.wait_for_timeout(600)
        await shot(pg, 'start', imp, {'sample': pg.get_by_role('button',name='CKD stage 3b'), 'text': pg.locator('#rxc-rx'), 'drop': pg.get_by_text('Drop a PDF or JPG here'), 'read': pg.get_by_role('button',name='Read the prescription')})
        await pg.get_by_role('button',name='Read the prescription').click(); await pg.wait_for_timeout(2500)
        await shot(pg, 'kidney', fs(pg,'Kidney function'), {'scr': pg.locator('#rxc-scr'), 'age': pg.locator('#rxc-age'), 'sex': pg.locator('#rxc-sex'), 'wt': pg.locator('#rxc-wt'), 'direct': pg.get_by_text('Or enter eGFR / CrCl directly'), 'kf': pg.locator('#rxc-kf')})
        await shot(pg, 'setting', [fs(pg,'Liver function'), fs(pg,'Setting')], {'liver': fs(pg,'Liver function').locator('legend'), 'set': fs(pg,'Setting').locator('legend'), 'hd': fs(pg,'Setting').get_by_text('Hemodialysis',exact=True), 'tx': fs(pg,'Setting').get_by_text('Kidney transplant',exact=True), 'aki': fs(pg,'Setting').get_by_text('Acute kidney injury')})
        meds = fs(pg,'Medicines, herbs')
        await shot(pg, 'meds', meds, {'q': pg.locator('#rxc-q'), 'star': meds.get_by_text('Star fruit (balimbing)').first, 'sambong': meds.get_by_text('Sambong').first, 'newcur': meds.get_by_text('Current',exact=True).first}, maxh=820)
        out = pg.locator('#rxc-out')
        await shot(pg, 'summary', out, {'bottom': out.get_by_text('Bottom line:').first, 'avoid': pg.locator('.rxc-act-i').first, 'adjust': pg.locator('.rxc-act-i').nth(1)}, maxh=760)
        card = pg.locator('.rxc-act-i').filter(has_text='Spironolactone').first
        await shot(pg, 'card', card, {'dose': card.get_by_text('HF eGFR').first, 'ix': card.get_by_text('Adjust or monitor with Losartan').first, 'dec': card.get_by_text('Your decision').first, 'why': card.get_by_text('Why, and all adjustments').first})
        await card.get_by_text('Why, and all adjustments').first.click(); await pg.wait_for_timeout(700)
        det = card.locator('details').filter(has_text='Why, and all adjustments').last
        await shot(pg, 'why', det, {}, maxh=520)
        await card.get_by_text('Why, and all adjustments').first.click(); await pg.wait_for_timeout(300)
        await card.get_by_text('Adjust the dose').first.click(); await pg.wait_for_timeout(500)
        await card.locator('input[type=text]').first.fill('25 mg every other day'); await card.locator('input[type=text]').first.press('Tab'); await pg.wait_for_timeout(600)
        await shot(pg, 'decision', card, {'dec': card.get_by_text('Adjust the dose').first, 'keep': card.get_by_text('Keep both and monitor').first}, maxh=760)
        arx = pg.locator('.rxc-arx')
        if await arx.count(): await shot(pg, 'arx', arx, {})
        combo = out.locator('.rxc-combo')
        await shot(pg, 'combo', combo, {'herb': combo.get_by_text('Herbs to avoid').first, 'k': combo.get_by_text('Potassium:').first, 'tw': combo.get_by_text('Triple whammy').first, 'aki': combo.get_by_text('kidney injury warning').first})
        btns = [pg.locator('#rxc-send'), pg.locator('#rxc-clear')]
        await shot(pg, 'buttons', [out.locator('.rxc-foot').first, pg.locator('#rxc-clear')], {'send': pg.locator('#rxc-send'), 'pdf': pg.locator('#rxc-print'), 'copy': pg.locator('#rxc-copy')}, pad=20)
        await b.close()
asyncio.run(main())
