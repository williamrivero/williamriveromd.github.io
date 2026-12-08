"""Capture the Handouts screens for the explainer (re-cut Dec 8 2026 for the new illustrated covers): /downloads/, a card,
search and chips, a companion page's QR code, and Prepare & print with the Potassium guide. Site served at :8765."""
import asyncio, sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from explainer_capture import *
from playwright.async_api import async_playwright
import explainer_capture
def OUT_DIR(): return explainer_capture.OUT
U = 'http://localhost:8765'
async def main():
    setout(sys.argv[1] if len(sys.argv) > 1 else '/tmp/handouts/img')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={'width':860,'height':900}, device_scale_factor=2)
        await pg.emulate_media(reduced_motion='reduce')
        await pg.goto(U + '/downloads/', wait_until='networkidle'); await pg.wait_for_timeout(2500)
        await hide_chrome(pg)
        await pg.add_style_tag(content='.ho-tools{position:static!important} #handout-landing .xpl{visibility:hidden!important}')
        hero = pg.locator('section.w-hero')
        await shot(pg, 'hero', [hero.locator('.hl-copy'), hero.locator('.hl-preview')], {'next': pg.locator('#hl-next'), 'browse': pg.locator('#hl-category-link'), 'cover': pg.locator('#hl-preview-link'), 'cat': pg.locator('#hl-category')}, pad=16, maxh=820)
        # load every cover (lazy images) before shooting the grid
        h = await pg.evaluate('document.body.scrollHeight')
        for y in range(0, h, 700): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(1200)
        grid = pg.locator('#cat-diet .ho-grid')
        await shot(pg, 'covers', grid, {'c1': grid.locator('.ho-thumb').nth(0), 'c2': grid.locator('.ho-thumb').nth(1), 'c3': grid.locator('.ho-thumb').nth(4)}, maxh=900)
        card = pg.locator('.ho-card').filter(has=pg.locator('.b-lang')).filter(has_text='Potassium').first
        if not await card.count(): card = pg.locator('.ho-card').filter(has=pg.locator('.b-lang')).first
        await card.scroll_into_view_if_needed(); await card.locator('img').evaluate('i=>i.decode?i.decode().catch(()=>0):0'); await pg.wait_for_timeout(800)
        hl = {'thumb': card.locator('.ho-thumb'), 'desc': card.locator('.ho-desc'), 'pages': card.locator('.ho-badges li').first, 'fill': card.locator('.b-fill'), 'lang': card.locator('.b-lang'), 'rev': card.locator('.ho-badges li').last,
              'dl': card.locator('.ho-btn-main'), 'prep': card.locator('.ho-btn-ghost')}
        await shot(pg, 'card', card, hl, pad=16)
        tools = pg.locator('.ho-tools')
        await pg.locator('#ho-q').fill('potassium'); await pg.wait_for_timeout(600)
        await shot(pg, 'search', tools, {'q': pg.locator('#ho-q'), 'cat': tools.locator('.ho-chips').first, 'for': tools.get_by_role('button', name='Patients & caregivers'), 'fill': tools.get_by_role('button', name='Fillable only'), 'lang': tools.get_by_role('button', name='Tagalog')}, pad=16)
        await pg.locator('#ho-q').fill('')
        # the QR box, from the printed PDF itself (page 23, rendered at 300 dpi; image is 2x the CSS size in meta)
        import subprocess, json as J; from PIL import Image
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')
        subprocess.run(['pdftoppm', '-f', '23', '-l', '23', '-r', '300', '-png', '-singlefile', root + '/downloads/wgmr-potassium-food-guide.pdf', '/tmp/hx-p23'], check=True)
        im = Image.open('/tmp/hx-p23.png'); im.crop((150, 1610, 1780, 1990)).save(OUT_DIR() + '/qr.png')
        import explainer_capture as ec
        ec.META['qr'] = dict(w=815, h=190, hl={'qr': [18, 18, 118, 116], 'guide': [146, 52, 628, 28]}); J.dump(ec.META, open(OUT_DIR() + '/meta.json', 'w'), indent=0)
        await pg.goto(U + '/downloads/prepare.html?h=wgmr-potassium-food-guide', wait_until='networkidle'); await pg.wait_for_timeout(5000)
        await hide_chrome(pg)
        top = pg.locator('.hp-wrap').first
        bar = pg.get_by_role('button', name='Fill & select').locator('xpath=ancestor::div[contains(@class,"hp-")][1]')
        tb = {n: pg.get_by_role('button', name=n, exact=True) for n in ['Fill & select', 'Note', 'Text', 'Highlight', 'Pen', 'Eraser', 'Stamp']}
        hl = {'fill': tb['Fill & select'], 'note': tb['Note'], 'text': tb['Text'], 'hi': tb['Highlight'], 'pen': tb['Pen'], 'er': tb['Eraser'], 'stamp': tb['Stamp'], 'title': pg.locator('h1').first}
        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(400)
        await shot(pg, 'prep', [0,60,860,820], hl, pad=0)
        # place a stamp on page 1
        await tb['Stamp'].click(); await pg.wait_for_timeout(400)
        pg1 = pg.locator('#hp-pages .hp-page').first
        r = await rect(pg, pg1)
        await pg.mouse.click(r[0] + r[2] * .62 - (await pg.evaluate('scrollX')), r[1] + r[3] * .42 - (await pg.evaluate('scrollY'))); await pg.wait_for_timeout(600)
        await tb['Stamp'].click(); await pg.wait_for_timeout(300)
        await pg1.scroll_into_view_if_needed(); r = await rect(pg, pg1)
        await shot(pg, 'mark', [0, r[1] + r[3]*.42 - 430, 860, 820], {'stampsel': pg.locator('select').filter(has_text='For you').first, 'stamp': tb['Stamp'], 'hi': tb['Highlight'], 'note': tb['Note']}, pad=0)
        notes = pg.locator('#hp-notes-on')
        await notes.check(); await pg.wait_for_timeout(600)
        sec = pg.locator('#hp-side .hp-card').first
        await shot(pg, 'notes', sec, {'on': notes.locator('xpath=..'), 'name': pg.locator('#hp-n-patient'), 'date': pg.locator('#hp-n-date'), 'meds': pg.locator('#hp-n-meds'), 'next': pg.locator('#hp-n-next')}, pad=16, maxh=780)
        await shot(pg, 'out', [pg.locator('#hp-thumbs'), pg.locator('#hp-share')], {'tick': pg.locator('#hp-thumbs input[type=checkbox]').nth(1), 'print': pg.locator('#hp-print'), 'save': pg.locator('#hp-save'), 'share': pg.locator('#hp-share')}, pad=16, maxh=700)
        priv = pg.get_by_text('Private by design.').locator('xpath=..')
        await shot(pg, 'private', priv, {'p': pg.get_by_text('Private by design.')}, pad=20)
        await b.close()
asyncio.run(main())
