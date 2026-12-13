"""Capture the Med Scheduler (drugs/med-scheduler.html) on a phone-sized screen for the explainer and the Reel (Dec 13 2026 re-cut).
Site served at http://localhost:8765. Fictional hemodialysis prescription sample-rx-hd-scanned.pdf (a scanned PDF, so the
on-device text reader runs for real). Covers the Dec 10 PDF/photo drop + review step and the Dec 13 Medication Reminder panel.
Usage: python3 capture.py <out dir>  -> <out>/<name>.png + meta.json (CSS size + boxes of the named controls)."""
import asyncio, sys, os, json, subprocess
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/msx/img'
RX = f'{HERE}/sample-rx-hd-scanned.pdf'
URL = 'http://localhost:8765/drugs/med-scheduler.html'; VW, VH = 390, 844; META = {}
os.makedirs(OUT, exist_ok=True)
HIDE0 = '.rcn-toast,.rcn-ui,.rcm-dock,.rcm-dock-item,.rcm-tb,.rcm-toc,.rcm-rp,.rcm-fx-toggle,.msl-explainer{visibility:hidden!important}'
HIDE = HIDE0 + ' .site-header,.nav-strip,.rcm-jt,.cb-tab{visibility:hidden!important} .nav-strip,.rcm-jt{position:static!important}'
def save(): json.dump(META, open(f'{OUT}/meta.json', 'w'), indent=0)
async def boxes(pg, hls, ox, oy):
    h = {}
    for k, l in (hls or {}).items():
        try: r = await l.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}", timeout=3000)
        except Exception: print('  MISSING', k); continue
        h[k] = [round(r[0] - ox), round(r[1] - oy), round(r[2]), round(r[3])]
    return h
async def _t(loc, d): return await ytop(loc) - d
async def ytop(loc): return await loc.first.evaluate("e=>e.getBoundingClientRect().top+scrollY")
async def shot(pg, name, loc, hls=None, pad=10, maxh=None, top=None):
    """element shot (page coords, full width of the phone). The viewport is first made as tall as the page, so the layout
    measured for the boxes is the layout in the picture (a full_page shot resizes the page and moved lower boxes ~25 px)."""
    H = await pg.evaluate('document.documentElement.scrollHeight'); await pg.set_viewport_size({'width': VW, 'height': H}); await pg.wait_for_timeout(500)
    if callable(top): top = await top()
    r = await loc.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}")
    y0 = (top if top is not None else r[1] - pad); h = r[1] + r[3] + pad - y0
    if maxh: h = min(h, maxh)
    await pg.screenshot(path=f'{OUT}/{name}.png', clip=dict(x=0, y=y0, width=VW, height=h))
    META[name] = dict(w=VW, h=round(h), hl=await boxes(pg, hls, 0, y0)); save(); print(name, round(h), list(META[name]['hl']))
    await pg.set_viewport_size({'width': VW, 'height': VH}); await pg.wait_for_timeout(200)
async def vshot(pg, name, hls=None, wait=500):
    await pg.wait_for_timeout(wait); await pg.screenshot(path=f'{OUT}/{name}.png')
    sy = await pg.evaluate('scrollY'); META[name] = dict(w=VW, h=VH, hl=await boxes(pg, hls, 0, sy)); save(); print(name, list(META[name]['hl']))
async def main():
    subprocess.run(['pdftoppm', '-png', '-r', '110', '-f', '1', '-l', '1', '-singlefile', RX, f'{OUT}/rxpaper'], check=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        ctx = await b.new_context(viewport={'width': VW, 'height': VH}, device_scale_factor=3, is_mobile=True, has_touch=True, color_scheme=os.environ.get('MS_SCHEME','light'))
        pg = await ctx.new_page()
        await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(2000); await pg.add_style_tag(content=HIDE0)
        await pg.evaluate('scrollTo(0,0)'); await vshot(pg, 'hero')
        await pg.add_style_tag(content=HIDE)
        # 1 · the patient's day, hemodialysis Mon/Wed/Fri 6-10 AM, hold BP medicines
        await pg.check('input[name=ms-dx][value=hd]'); await pg.click('[data-preset="0,2,4"]'); await pg.check('#ms-hold'); await pg.wait_for_timeout(300)
        day = pg.locator('#dd-ms-r-h').locator('xpath=..')
        await shot(pg, 'day', day, {'wake': pg.locator('#ms-wake').locator('xpath=..'), 'meals': pg.locator('#ms-bf').locator('xpath=../..'),
            'bed': pg.locator('#ms-bed').locator('xpath=..'), 'hd': pg.locator('input[name=ms-dx][value=hd]').locator('xpath=..'),
            'days': pg.locator('.dd-ms-days').first, 'preset': pg.locator('[data-preset="0,2,4"]'), 'sess': pg.locator('#ms-hs').locator('xpath=../..'),
            'hold': pg.locator('#ms-hold').locator('xpath=..')}, top=lambda: _t(pg.locator('#dd-ms-r-h'), 14), maxh=1400)
        # 2 · drop zone, camera, privacy note
        await shot(pg, 'drop', pg.locator('#ms-import-help'), {'drop': pg.locator('#ms-rx-drop'), 'cam': pg.locator('.dd-ms-cam label'), 'help': pg.locator('#ms-import-help')},
                   top=lambda: _t(pg.locator('#dd-ms-m-h'), 14))
        await pg.locator('#ms-rx-file').set_input_files(RX)
        for i in range(60):
            await pg.wait_for_timeout(1000)
            if 'Read 6' in await pg.locator('#dd-ix-pmsg').inner_text(): break
        await pg.wait_for_timeout(600)
        await shot(pg, 'read', pg.locator('#dd-ix-pmsg'), {'status': pg.locator('#ms-import-status'), 'ta': pg.locator('#dd-ix-ta'), 'pmsg': pg.locator('#dd-ix-pmsg')},
                   top=lambda: _t(pg.locator('#ms-import-status'), 14), maxh=1200)
        # 3 · check each medicine
        lst = pg.locator('#ms-list'); rows = lst.locator('tbody tr')
        await shot(pg, 'review', lst, {'bar': lst.locator('.dd-ms-revbar'), 'okall': pg.locator('#ms-ok-all'), 'src': lst.locator('.dd-ms-src').first,
            'ok': lst.locator('.dd-ms-ok').first, 'dose': rows.nth(0).locator('[data-k=dose]'), 'freq': rows.nth(0).locator('[data-k=freq]'), 'slot': rows.nth(0).locator('[data-k=slot]')},
            top=lambda: _t(pg.locator('#ms-review-h'), 14), maxh=1300)
        await lst.locator('.ms-ok').first.click(); await pg.wait_for_timeout(500)
        await shot(pg, 'review1', lst, {'row': rows.nth(0), 'ok': lst.locator('.dd-ms-ok').first, 'next': rows.nth(1)}, top=lambda: _t(rows.nth(0), 14), maxh=900)
        await pg.click('#ms-ok-all'); await pg.wait_for_timeout(500)
        await shot(pg, 'reviewed', pg.locator('#ms-build'), {'last': rows.nth(5), 'build': pg.locator('#ms-build')}, top=lambda: _t(rows.nth(4), 14))
        await pg.click('#ms-build'); await pg.wait_for_timeout(2000)
        out = pg.locator('#ms-out'); days = out.locator('section.dd-ms-day')
        open(f'{OUT}/out.txt', 'w').write(await out.inner_text())
        d0, d1 = days.nth(0), days.nth(1)
        await shot(pg, 'nonhd', d0, {'h': d0.locator('h3'), 'r0': d0.locator('tr').nth(0), 'r1': d0.locator('tr').nth(1), 'r2': d0.locator('tr').nth(2), 'r3': d0.locator('tr').nth(3)})
        await shot(pg, 'hdday', d1, {'h': d1.locator('h3'), 'r0': d1.locator('tr').nth(0), 'r1': d1.locator('tr').nth(1), 'r2': d1.locator('tr').nth(2)})
        # Medication Reminder
        rm = pg.locator('#ms-remind'); rt = rm.locator('.dd-msr-tab tbody tr')
        await shot(pg, 'remind', rm.locator('.dd-msr-tab'), {'h': pg.locator('#ms-remind-h'), 'intro': rm.locator('p').first, 'start': pg.locator('#ms-remind-start').locator('xpath=..'),
            'len': rm.locator('.dd-msr-len'), 'row0': rt.nth(0), 'why0': rm.locator('[data-msr-why="0"]'), 'end0': rm.locator('[data-msr-end="0"]'), 'row1': rt.nth(1), 'why1': rm.locator('[data-msr-why="1"]')},
            top=lambda: _t(rm, 10), maxh=2200)
        await shot(pg, 'remind2a', rm, {'priv': pg.locator('#ms-remind-private').locator('xpath=..'), 'sum': pg.locator('#ms-remind-sum'), 'dl': pg.locator('#ms-remind-dl')},
            top=lambda: _t(rt.nth(4), 10))
        async with pg.expect_download() as dl: await pg.click('#ms-remind-dl')
        await (await dl.value).save_as(f'{OUT}/reminders-named.ics')
        await pg.check('#ms-remind-private'); await pg.wait_for_timeout(400)
        await shot(pg, 'remind2', rm, {'priv': pg.locator('#ms-remind-private').locator('xpath=..'), 'sum': pg.locator('#ms-remind-sum'), 'dl': pg.locator('#ms-remind-dl'), 'help': rm.locator('.dd-msr-help summary')},
            top=lambda: _t(rt.nth(4), 10))
        async with pg.expect_download() as dl: await pg.click('#ms-remind-dl')
        d = await dl.value; await d.save_as(f'{OUT}/reminders.ics')
        # why + interactions
        wh = pg.get_by_role('heading', name='Why each medicine is where it is').locator('xpath=..')
        await shot(pg, 'why', wh, {'h': wh.locator('h3').first, 'lab': wh.get_by_text('Label', exact=True).first, 'pd': wh.get_by_text('Practice default', exact=True).first,
            'you': wh.get_by_text('Set by you', exact=True).first, 'ix': pg.get_by_text('Absorption interactions').first.locator('xpath=..')}, maxh=1500)
        # pill count, remarks text, print
        pc = pg.locator('.dd-pc'); await shot(pg, 'pills', pc, {'burden': pc.locator('.dd-pc-burden'), 'days': pg.locator('#ms-pcdays'), 'tab': pc.locator('table')})
        cp = pg.get_by_role('button', name='Copy text'); pr = pg.get_by_role('button', name='Print patient sheet')
        tx = pg.get_by_text('Text for the prescription remarks').first
        await shot(pg, 'finish', pr, {'rem': tx, 'copy': cp, 'print': pr}, top=lambda: _t(tx, 14))
        # the printed tick-box sheet: print media at A4 width, first page
        await pg.set_viewport_size({'width': 794, 'height': 1123}); await pg.emulate_media(media='print'); await pg.wait_for_timeout(800)
        await pg.evaluate('scrollTo(0,0)'); await pg.screenshot(path=f'{OUT}/sheet.png', clip=dict(x=0, y=0, width=794, height=1123))
        await b.close()
asyncio.run(main())
