"""Capture Cibus (the Food Label Scanner, guides/ckd-label-scanner.html) on a phone-sized screen for the explainer (Dec 12 2026).
Site served at http://localhost:8765. Open Food Facts is not reachable from the sandbox, so its answers are replayed from
offdata/*.json: real responses fetched Dec 12 2026 (product 4807770600043 and a Philippine "lucky me" name search).
Camera: Chrome's fake camera plays a still of a printed label (labels/*.y4m, made by labels/make_labels.py from the page's
own fictional hotdog sample text and an EAN-13 of the same barcode), so the viewfinder, barcode reader and on-device OCR run for real.
Usage: python3 capture.py <out dir>  -> <out>/<name>.png + meta.json (CSS size + boxes of the named controls)."""
import asyncio, sys, os, json
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/cibus/img'
LAB = sys.argv[2] if len(sys.argv) > 2 else '/tmp/cibus/labels'
HOTDOG = '4800000123459'  # made-up barcode for the fictional sample hotdog (not in any database)
URL = 'http://localhost:8765/guides/ckd-label-scanner.html'; VW, VH = 390, 844; META = {}
os.makedirs(OUT, exist_ok=True)
HIDE0 = '.rcn-toast,.rcn-ui,.rcm-dock,.rcm-dock-item,.rcm-tb,.rcm-toc,.rcm-rp,.rcm-fx-toggle{visibility:hidden!important}'
HIDE = HIDE0 + ' .site-header,.nav-strip,.rcm-jt,.cb-tab{visibility:hidden!important} .nav-strip,.rcm-jt{position:static!important}'
async def routes(ctx):
    async def prod(r):
        if '4807770600043' in r.request.url: await r.fulfill(path=f'{HERE}/offdata/product.json', content_type='application/json')
        else: await r.fulfill(status=404, body='{"status":0}', content_type='application/json')
    async def srch(r): await r.fulfill(path=f'{HERE}/offdata/search.json', content_type='application/json')
    async def no(r): await r.fulfill(status=404, body='{}', content_type='application/json')
    await ctx.route('**/world.openfoodfacts.org/api/v2/product/**', prod)
    await ctx.route('**/search.openfoodfacts.org/**', srch)
    await ctx.route('**/api/cibus/search**', no); await ctx.route('**/api/cibus?code=**', no)
    await ctx.route('**/images.openfoodfacts.org/**', no)
def save(): json.dump(META, open(f'{OUT}/meta.json', 'w'), indent=0)
async def boxes(pg, hls, ox, oy):
    h = {}
    for k, l in (hls or {}).items():
        try: r = await l.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}", timeout=3000)
        except Exception: print('  MISSING', k); continue
        h[k] = [round(r[0] - ox), round(r[1] - oy), round(r[2]), round(r[3])]
    return h
async def shot(pg, name, loc, hls=None, pad=10, maxh=None, top=None):
    """element shot (page coords, full width of the phone)"""
    await loc.first.scroll_into_view_if_needed(); await pg.wait_for_timeout(400)
    r = await loc.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}")
    y0 = (top if top is not None else r[1] - pad); h = r[1] + r[3] + pad - y0
    if maxh: h = min(h, maxh)
    await pg.screenshot(path=f'{OUT}/{name}.png', full_page=True, clip=dict(x=0, y=y0, width=VW, height=h))
    META[name] = dict(w=VW, h=round(h), hl=await boxes(pg, hls, 0, y0)); save(); print(name, round(h), list(META[name]['hl']))
async def vshot(pg, name, hls=None, wait=500):
    """what the phone screen shows right now (fixed sheets, camera)"""
    await pg.wait_for_timeout(wait); await pg.screenshot(path=f'{OUT}/{name}.png')
    sy = await pg.evaluate('scrollY'); META[name] = dict(w=VW, h=VH, hl=await boxes(pg, hls, 0, sy)); save(); print(name, list(META[name]['hl']))
async def phone(p, cam, hero=False):
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', f'--use-file-for-fake-video-capture={LAB}/{cam}.y4m'])
    ctx = await b.new_context(viewport={'width': VW, 'height': VH}, device_scale_factor=3, is_mobile=True, has_touch=True, permissions=['camera'])
    await routes(ctx); pg = await ctx.new_page()
    await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(2000); await pg.add_style_tag(content=HIDE0 if hero else HIDE)
    return b, pg
async def profile(pg):
    await pg.select_option('#cnp-stage', label='Hemodialysis')
    for k, v in [('#cnp-wt', '58'), ('#cnp-ht', '155'), ('#cnp-k', '5.6'), ('#cnp-p', '6.1')]: await pg.fill(k, v)
    await pg.click('#cnp-apply'); await pg.wait_for_timeout(500)
async def main():
    async with async_playwright() as p:
        # 1 · hero, app drawer, profile, the three checks, barcode camera -> Open Food Facts, search by name
        b, pg = await phone(p, 'bc', hero=True)
        await pg.evaluate('scrollTo(0,0)'); await vshot(pg, 'hero')
        await pg.add_style_tag(content='.site-header,.nav-strip,.rcm-jt{visibility:hidden!important}')
        await pg.evaluate("location.hash='#cibus-app'"); await pg.wait_for_timeout(900)
        await vshot(pg, 'drawer', {'install': pg.locator('#cibus-app').get_by_text('Home Screen').first, 'dl': pg.locator('#cibus-app button').filter(has_text='ownload').first})
        await pg.screenshot(path=f'{OUT}/drawer-full.png', full_page=False)
        open(f'{OUT}/drawer.txt', 'w').write(await pg.locator('#cibus-app').inner_text())
        await pg.keyboard.press('Escape'); await pg.evaluate("history.replaceState(null,'',location.pathname)"); await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1500); await pg.add_style_tag(content=HIDE)
        await profile(pg)
        prof = pg.locator('#cnl-prof')
        await shot(pg, 'prof', prof, {'stage': pg.locator('#cnp-stage'), 'wt': pg.locator('#cnp-wt'), 'k': pg.locator('#cnp-k'), 'p': pg.locator('#cnp-p'), 'budget': prof.get_by_text('per meal').first.locator('xpath=..')})
        open(f'{OUT}/prof.txt', 'w').write(await prof.inner_text())
        await pg.locator('#cnc-prefs summary').click(); await pg.wait_for_timeout(300)
        await shot(pg, 'checks', pg.locator('#cnc-nav').locator('xpath=..'), {'pills': pg.locator('#cnc-nav'), 'prefs': pg.locator('#cnc-prefs'), 'lookup': pg.locator('#cnc-lookup')}, maxh=900)
        await pg.locator('#cnc-prefs summary').click()
        await shot(pg, 'bcform', pg.locator('#cnc-barcode'), {'scan': pg.locator('#cnb-scan'), 'code': pg.locator('#cnb-code'), 'q': pg.locator('#cnb-q'), 'ph': pg.locator('#cnb-ph')}, maxh=760)
        await pg.click('#cnb-scan'); await pg.wait_for_timeout(350); await vshot(pg, 'bccam', wait=0)
        for i in range(30):
            await pg.wait_for_timeout(500)
            if await pg.get_by_role('button', name='Look it up').count(): break
        await shot(pg, 'bcask', pg.locator('#cnb-out'), {'ask': pg.get_by_role('button', name='Look it up'), 'num': pg.locator('#cnb-out').get_by_text('Only the barcode number').first}, top=None)
        await pg.get_by_role('button', name='Look it up').click(); await pg.wait_for_timeout(2500)
        out = pg.locator('#cnb-out'); open(f'{OUT}/bcout.txt', 'w').write(await out.inner_text())
        await shot(pg, 'bcout', out, {'name': out.get_by_text('Pancit Canton').first, 'src': out.get_by_text('not checked against this pack').first, 'filled': out.get_by_text('Filled in').first, 'nova': out.get_by_text('NOVA').first.locator('xpath=../..'), 'apart': out.get_by_text('These scores are for the general public').first})
        ing = pg.locator('#ingredients'); open(f'{OUT}/ing-pancit.txt', 'w').write(await pg.locator('#cnl-ingout').inner_text())
        io = pg.locator('#cnl-ingout')
        await shot(pg, 'ingpancit', io, {'counts': io.get_by_text('1 Avoid').first.locator('xpath=..'), 'phos': io.get_by_text('Phosphate additives').first.locator('xpath=../..'), 'salt': io.get_by_text('Salt and salty').first.locator('xpath=../..')}, maxh=1500)
        nf = pg.locator('#cnl-out'); open(f'{OUT}/nf-pancit.txt', 'w').write(await nf.inner_text())
        await shot(pg, 'nfpancit', nf, {'verdict': nf.get_by_text('Not a good fit').first, 'na': nf.get_by_text('WELL ABOVE').first.locator('xpath=../..'), 'k': nf.get_by_text('UNKNOWN').first.locator('xpath=../..'), 'add': nf.get_by_text('Phosphate additive in the').first}, maxh=1300)
        sm = pg.locator('#cnl-sum'); await shot(pg, 'sumpancit', sm, {'list': pg.locator('#cnl-sumlist'), 'save': sm.get_by_role('button', name='Save to my scans'), 'note': pg.locator('#cnl-sumnote')})
        await sm.get_by_role('button', name='Save to my scans').click(); await pg.wait_for_timeout(500)
        # search by name
        await pg.click('#cnl-clear'); await pg.wait_for_timeout(600)
        await pg.fill('#cnb-q', 'lucky me'); await pg.locator('#cnb-find button').click(); await pg.wait_for_timeout(2000)
        open(f'{OUT}/search.txt', 'w').write(await pg.locator('#cnb-res').inner_text())
        await shot(pg, 'search', pg.locator('#cnb-find'), {'q': pg.locator('#cnb-q'), 'ph': pg.locator('#cnb-ph'), 'res': pg.locator('#cnb-res')}, maxh=1100)
        st = await pg.context.storage_state(); await b.close()
        # 2 · a pack with no database entry: Nutrition Facts photo through the camera, then the ingredient list photo
        b, pg = await phone(p, 'panel'); await profile(pg)
        await pg.fill('#cnb-code', HOTDOG); await pg.locator('#cnb-form button').click(); await pg.wait_for_timeout(800)
        await pg.get_by_role('button', name='Look it up').click(); await pg.wait_for_timeout(1500)
        open(f'{OUT}/bcnone.txt', 'w').write(await pg.locator('#cnb-out').inner_text())
        await shot(pg, 'bcnone', pg.locator('#cnb-out'), {'msg': pg.locator('#cnb-out').locator('xpath=./*[1]')})
        await pg.click('#cnl-snap'); await pg.wait_for_timeout(1800); await vshot(pg, 'nfcam', {'snap': pg.locator('.lc-snap')})
        await pg.locator('.lc-snap').click(); await pg.wait_for_timeout(1200); await vshot(pg, 'nfreview', {'use': pg.get_by_role('button', name='Use this photo')})
        await pg.get_by_role('button', name='Use this photo').click(); await pg.wait_for_timeout(1200)
        await shot(pg, 'nfreading', pg.locator('#cnc-nf'), {'st': pg.locator('#cnl-status')}, maxh=700)
        for i in range(60):
            await pg.wait_for_timeout(1000)
            if (await pg.locator('#cnl-out').inner_text()).strip(): break
        fl = pg.locator('#cnl-fields'); open(f'{OUT}/nf-hotdog.txt', 'w').write(await fl.inner_text() + '\n----\n' + await pg.locator('#cnl-out').inner_text())
        await shot(pg, 'nffields', fl, {'na': pg.locator('#cnl-sodium'), 'k': pg.locator('#cnl-potassium'), 'p': pg.locator('#cnl-phosphorus')}, maxh=1100)
        await pg.locator('#cni-file').set_input_files(f'{LAB}/ing_photo.jpg')
        for i in range(60):
            await pg.wait_for_timeout(1000)
            t = await pg.locator('#cnl-ingout').inner_text()
            if 'Found' in t: break
        await pg.wait_for_timeout(800)
        io = pg.locator('#cnl-ingout'); open(f'{OUT}/ing-hotdog.txt', 'w').write(await pg.locator('#cnl-ing').input_value() + '\n----\n' + await io.inner_text())
        gen = io.get_by_text('GENERAL HEALTH AND CANCER FLAGS', exact=False).first
        await shot(pg, 'inghotdog', io, {'counts': io.locator('xpath=./*[2]'), 'phos': io.get_by_text('Phosphate additives').first.locator('xpath=../..'), 'gen': gen}, maxh=2400)
        iarc = io.get_by_text('IARC', exact=False)
        hl = {'gen': gen}
        for i in range(min(3, await iarc.count())): hl[f'iarc{i}'] = iarc.nth(i).locator('xpath=../..')
        await shot(pg, 'iarc', gen.locator('xpath=..'), hl, top=None, maxh=1200) if False else None
        r = await gen.evaluate("e=>e.getBoundingClientRect().top+scrollY")
        await pg.evaluate(f"scrollTo(0,{r}-60)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{OUT}/iarc.png', full_page=True, clip=dict(x=0, y=r - 20, width=VW, height=900))
        META['iarc'] = dict(w=VW, h=900, hl=await boxes(pg, hl, 0, r - 20)); save(); print('iarc', list(META['iarc']['hl']))
        nf = pg.locator('#cnl-out'); await shot(pg, 'nfhotdog', nf, {'verdict': nf.locator('xpath=./*[1]'), 'na': nf.get_by_text('Sodium', exact=True).first.locator('xpath=../..'), 'k': nf.get_by_text('UNKNOWN').first.locator('xpath=../..')}, maxh=1100)
        sm = pg.locator('#cnl-sum'); open(f'{OUT}/sum-hotdog.txt', 'w').write(await sm.inner_text())
        await shot(pg, 'sumhotdog', sm, {'list': pg.locator('#cnl-sumlist'), 'save': sm.get_by_role('button', name='Save to my scans'), 'share': pg.locator('#cnl-share'), 'print': pg.locator('#cnl-print')})
        sb = pg.locator('#cnl-share button').first
        if await sb.count():
            await sb.click(); await pg.wait_for_timeout(700); await pg.fill('#cs-name', 'Jumbo hotdog (sample label)')
            open(f'{OUT}/share.txt', 'w').write(await pg.locator('#cnl-share').inner_text())
            await shot(pg, 'share', pg.locator('#cnl-share'), {'consent': pg.locator('#cnl-share input[type=checkbox]').first.locator('xpath=..'), 'off': pg.locator('#cnl-share input[type=checkbox]').nth(1).locator('xpath=..')}, maxh=1100)
        await sm.get_by_role('button', name='Save to my scans').click(); await pg.wait_for_timeout(500)
        await sm.get_by_role('button', name='My scans', exact=True).click(); await pg.wait_for_timeout(900)
        open(f'{OUT}/history.txt', 'w').write(await pg.locator('#cibus-history').inner_text())
        await vshot(pg, 'history', {'list': pg.locator('#cibus-history li').first})
        await b.close()
asyncio.run(main())
