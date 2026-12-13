"""Capture the CKD Nutrition Calculator & Meal Planner for its own explainer (Dec 13 2026). One made-up patient (fictional,
"Sample Patient": woman, 58, on hemodialysis Mon/Wed/Fri, dry weight 54 kg, diabetes, K 5.6, P 6.1 mg/dL), Cebuano/Visayan
cuisine. The protein-strategy shot is taken with CKD stage 4 selected (the row only shows before dialysis). Native selects are
opened as list boxes (size=N) so their choices can be filmed. The calculator's own PDF is rendered with pdftoppm.
Usage: python3 capture.py OUT_IMG_DIR   (site served at http://localhost:8765)"""
import asyncio, sys, os, subprocess, json
from playwright.async_api import async_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/nutrition-rx/img'; WORK = os.path.dirname(OUT); os.makedirs(OUT, exist_ok=True)
URL = 'http://localhost:8765/guides/calc-ckd-nutrition-rx.html'
META = {}
HIDE = (".rcn-toast,header.site-header,.site-header,.float-controls,.rcm-btt,.scroll-top-btn,button.sc-fab,.rcm-lf,.rcm-dock,"
        ".calc-nav-pill,.cv-rbar,.nav-strip,.cv-rail,.cv-dock,.cv-fbar,#rcm-nav,.rcm-nav,.rc-nav,.rcm-tabbar{visibility:hidden!important}")
async def rect(loc):
    return await loc.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}")
async def union(locs):
    rs = [await rect(l) for l in locs]
    x0 = min(r[0] for r in rs); y0 = min(r[1] for r in rs); x1 = max(r[0] + r[2] for r in rs); y1 = max(r[1] + r[3] for r in rs)
    return [x0, y0, x1 - x0, y1 - y0]
async def shot(pg, name, clip, hls=None, pad=16, maxh=None):
    if not isinstance(clip, list): clip = [clip]
    if isinstance(clip[0], (int, float)): c = list(clip)
    else:
        await clip[0].first.scroll_into_view_if_needed(); c = await union(clip)
    c = [c[0] - pad, max(0, c[1] - pad), c[2] + 2 * pad, c[3] + 2 * pad]
    if maxh: c[3] = min(c[3], maxh)
    await pg.wait_for_timeout(350)
    await pg.screenshot(path=f'{OUT}/{name}.png', full_page=True, clip=dict(x=c[0], y=c[1], width=c[2], height=c[3]))
    h = {}
    for k, l in (hls or {}).items():
        try: r = await union(l if isinstance(l, list) else [l])
        except Exception as e: print('  MISSING', k, e); continue
        h[k] = [round(r[0] - c[0]), round(r[1] - c[1]), round(r[2]), round(r[3])]
    META[name] = dict(w=round(c[2]), h=round(c[3]), hl=h); json.dump(META, open(f'{OUT}/meta.json', 'w'), indent=0)
    print(name, META[name]['w'], META[name]['h'], list(h))
async def openlist(pg, i, n):
    await pg.evaluate("([i,n])=>{const e=document.getElementById(i);e.dataset.css=e.style.cssText;e.size=n;e.style.setProperty('height','auto','important');e.style.setProperty('max-height','none','important');e.style.setProperty('background-image','none','important');e.style.setProperty('padding','6px','important');e.style.setProperty('font-size','15px','important');e.style.setProperty('width','max-content','important');e.style.setProperty('max-width','none','important');e.style.setProperty('position','relative','important');e.style.setProperty('z-index','5','important')}", [i, n])
async def closelist(pg, i):
    await pg.evaluate("i=>{const e=document.getElementById(i);e.size=0;e.style.cssText=e.dataset.css||''}", i)
def pdfpage(pdf, name, page=1, w=860):
    subprocess.run(['pdftoppm', '-png', '-r', '130', '-f', str(page), '-l', str(page), '-singlefile', pdf, f'{OUT}/{name}'], check=True)
    from PIL import Image; im = Image.open(f'{OUT}/{name}.png')
    META[name] = dict(w=w, h=round(im.height * w / im.width), hl={}); json.dump(META, open(f'{OUT}/meta.json', 'w'), indent=0)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={'width': 1100, 'height': 900}, device_scale_factor=2, accept_downloads=True)
        pg = await ctx.new_page(); await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(2500)
        await pg.evaluate("localStorage.clear()")
        await pg.add_style_tag(content='.rcn-toast{display:none!important} .xpl{visibility:hidden!important}')
        await shot(pg, 'hero', [0, 0, 1100, 820], {}, pad=0)
        await pg.add_style_tag(content=HIDE)
        L = pg.locator; grp = lambda sel: L(sel).locator('xpath=ancestor::div[contains(@class,"form-group")][1]')
        for k, v in [('#f-name', 'Sample Patient'), ('#f-wt', '54'), ('#f-ht', '152'), ('#f-age', '58'), ('#f-sk', '5.6'), ('#f-sp', '6.1')]: await pg.fill(k, v)
        await pg.select_option('#f-sex', 'F'); await pg.select_option('#f-act', 'light')
        # protein strategy (shown before dialysis): CKD stage 4, list opened
        await pg.select_option('#f-stage', '4'); await pg.wait_for_timeout(400)
        await openlist(pg, 'f-pstrat', 4)
        opts = lambda sel, v: L(f'{sel} option[value="{v}"]')
        await shot(pg, 'pstrat', [L('#prot-strat-row'), L('#f-pstrat')], {'kdigo': opts('#f-pstrat', 'kdigo'), 'low': [opts('#f-pstrat', 'lpd'), opts('#f-pstrat', 'vlpd')], 'dm': opts('#f-pstrat', 'dm')}, pad=30)
        await closelist(pg, 'f-pstrat')
        await pg.select_option('#f-stage', 'HD'); await pg.select_option('#f-uo', 'low'); await pg.wait_for_timeout(400)
        await shot(pg, 'form', [L('#f-name'), grp('#f-sp')], {'wt': grp('#f-wt'), 'ht': grp('#f-ht'), 'age': grp('#f-age'), 'sex': grp('#f-sex'), 'stage': grp('#f-stage'),
                   'act': grp('#f-act'), 'uo': grp('#f-uo'), 'labs': [grp('#f-sk'), grp('#f-sp')]}, pad=24)
        for c in ['#c-dm', '#c-hk', '#c-hp']: await pg.check(c)
        await shot(pg, 'mods', [L(f'#{i}').locator('xpath=..') for i in ['c-dm','c-hk','c-hp','c-pew','c-prot','c-htn','c-huc','c-ka','a-fish','a-shellfish','a-egg','a-dairy','a-nuts','a-soy','a-gluten','a-pork','a-beef','a-veg']] + [L('#f-allergy-other')], {'dm': L('#c-dm').locator('xpath=..'), 'hk': L('#c-hk').locator('xpath=..'),
                   'allergy': [L('#a-fish').locator('xpath=..'), L('#a-beef').locator('xpath=..')], 'veg': L('#a-veg').locator('xpath=..')}, pad=30)
        # cuisine list opened
        await openlist(pg, 'mp-cuisine', 21)
        cz = lambda v: opts('#mp-cuisine', v)
        await shot(pg, 'cuisine', [L('label[for=mp-cuisine]'), L('#mp-cuisine')], {'ph': cz('ph'), 'regional': [cz('tagalog'), cz('moro')], 'ilocano': cz('ilocano'), 'moro': cz('moro'),
                   'intl': [cz('chinese'), cz('latin')], 'thai': [cz('thai'), cz('vietnamese')]}, pad=40)
        await closelist(pg, 'mp-cuisine')
        await pg.select_option('#mp-cuisine', 'cebuano'); await pg.wait_for_timeout(300)
        calc = pg.get_by_role('button', name='Calculate My Daily Targets →')
        await shot(pg, 'setup', [L('#mp-setup'), calc], {'budget': grp('#mp-budget'), 'hd': L('#mp-hd-row'), 'session': grp('#mp-session'), 'texture': grp('#mp-texture'),
                   'cuisine': grp('#mp-cuisine'), 'calc': calc}, pad=30)
        await calc.click(); await pg.wait_for_timeout(2500)
        macro = L('#macro-tbody').locator('xpath=ancestor::table[1]'); row = lambda tb, t: L(tb + ' tr').filter(has_text=t).first
        await shot(pg, 'macro', [L('#res-h3'), macro], {'prot': row('#macro-tbody', 'Protein'), 'energy': row('#macro-tbody', 'Energy'), 'fluid': row('#macro-tbody', 'Fluid')}, maxh=1100)
        mineral = L('#mineral-tbody').locator('xpath=ancestor::table[1]')
        await shot(pg, 'minerals', mineral, {'na': row('#mineral-tbody', 'Sodium'), 'k': row('#mineral-tbody', 'Potassium'), 'p': row('#mineral-tbody', 'Phosphorus')}, maxh=760)
        await shot(pg, 'dietrx', L('#diet-rx-box'), {'grid': L('#rx-grid'), 'notes': L('#rx-notes')}, maxh=1000)
        mp = L('#meal-plan-wrap')
        day1 = mp.get_by_text('DAY 1', exact=False).first
        await shot(pg, 'mpday', mp, {'tags': mp.locator('.mp-tag, [class*=chip]').first, 'dialysis': mp.get_by_text('AT DIALYSIS', exact=False).first.locator('xpath=..'),
                   'totals': mp.get_by_text('Energy', exact=False).first.locator('xpath=..'), 'swap': mp.locator('.mp-swap').first}, maxh=1000)
        how = mp.get_by_text('How to Use This Meal Plan', exact=False).first
        await shot(pg, 'mphow', [how, L('.mp-new')], {'swap': mp.get_by_text('Follow each day as a whole', exact=False).first.locator('xpath=..'),
                   'caut': mp.get_by_text('kitchen: kidney cautions', exact=False).first.locator('xpath=..'), 'new': L('.mp-new')}, maxh=1500)
        for k, v in [('#f-validator', 'Sample Clinician, MD'), ('#f-prc', '0000000'), ('#f-remarks', 'Recheck potassium and phosphorus in 2 weeks. Dietitian follow-up on the next dialysis day.')]: await pg.fill(k, v)
        dl = L('#rx-sign').get_by_role('button', name='Download PDF')
        await shot(pg, 'sign', L('#rx-sign'), {'who': [L('#f-validator'), L('#f-prc')], 'rem': L('#f-remarks'), 'pdf': dl}, pad=16)
        try:
            async with pg.expect_download(timeout=30000) as d: await dl.click()
            dd = await d.value; await dd.save_as(f'{WORK}/rx.pdf')
            n = int(subprocess.run(['bash', '-c', f"pdfinfo {WORK}/rx.pdf | awk '/Pages/{{print $2}}'"], capture_output=True, text=True).stdout or 1); print('PDF pages', n)
            pdfpage(f'{WORK}/rx.pdf', 'rxpdf', 1); pdfpage(f'{WORK}/rx.pdf', 'rxpdf2', 4 if n >= 5 else n)
        except Exception as e: print('PDF download failed', e)
        open(f'{WORK}/results.txt', 'w').write(await L('#results-panel').inner_text())
        await b.close()
asyncio.run(main())
