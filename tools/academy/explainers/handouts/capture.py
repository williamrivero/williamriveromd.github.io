"""Capture the Handouts screens for the explainer (re-cut Dec 31 2026 for the simpler tiles): /downloads/ hero, list, tile, search
and filters, Select several + the packet page, a handout's own page, the QR box, and Prepare & print. Site served at :8765."""
import asyncio, sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from explainer_capture import *
from playwright.async_api import async_playwright
import explainer_capture
explainer_capture.HIDE += '.rcm-help-fab,[class*=help-fab]{visibility:hidden!important} '
def OUT_DIR(): return explainer_capture.OUT
U = 'http://localhost:8765'
async def vshot(pg, name, hls):
    """the screen as it stands (fixed and sticky bars where the reader sees them)"""
    import json
    await pg.screenshot(path=f'{OUT_DIR()}/{name}.png'); v = pg.viewport_size; h = {}
    for k, l in hls.items():
        r = await l.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}"); h[k] = [round(q) for q in r]
    explainer_capture.META[name] = dict(w=v['width'], h=v['height'], hl=h); json.dump(explainer_capture.META, open(OUT_DIR() + '/meta.json', 'w'), indent=0); print(name, list(h))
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
        # load every cover (lazy images) before shooting the list
        h = await pg.evaluate('document.body.scrollHeight')
        for y in range(0, h, 700): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(1200)
        tools = pg.locator('.ho-tools'); grid = pg.locator('#cat-basics .ho-grid'); card = grid.locator('.ho-card')
        await shot(pg, 'list', [tools, grid], {'c1': card.nth(0).locator('.ho-thumb'), 'title': card.nth(1).locator('h3'), 'dl': card.nth(1).locator('.ho-btn-main'), 'badge': card.nth(0).locator('.ho-badge'), 'tl': pg.locator('.ho-lsw button[data-l=tl]')}, pad=16, maxh=860)
        # one tile, close up
        await shot(pg, 'tile', [card.nth(0), card.nth(1)], {'dl': card.nth(0).locator('.ho-btn-main'), 'thumb': card.nth(0).locator('.ho-thumb'), 'title': card.nth(0).locator('h3')}, pad=6)
        # search with the For panel open
        await pg.locator('#ho-q').fill('potassium'); await pg.wait_for_timeout(600)
        await pg.locator('#ho-ddb-for').click(); await pg.wait_for_timeout(500)
        P = pg.locator('#ho-ddp-for')
        await shot(pg, 'search', [tools, P], {'q': pg.locator('#ho-q'), 'cat': pg.locator('#ho-ddb-cat'), 'for': pg.locator('#ho-ddb-for'), 'who': P.locator('.ho-chips').nth(0), 'fill': P.get_by_role('button', name='Fillable only'), 'lang': P.locator('.ho-chips').nth(2)}, pad=16)
        await pg.locator('#ho-ddb-for').click(); await pg.locator('#ho-q').fill(''); await pg.wait_for_timeout(500)
        # Select several: the tray is fixed to the screen, so it is set under the first tiles for the shot
        await pg.locator('#ho-sel').click(); await pg.wait_for_timeout(300)
        t = await rect(pg, tools)
        await pg.set_viewport_size({'width': 860, 'height': 660}); await pg.evaluate(f'scrollTo(0,{t[1]-14})'); await pg.wait_for_timeout(500)
        await vshot(pg, 'pick', {'sel': pg.locator('#ho-sel'), 'add': card.nth(0).locator('.ho-pk'), 'add2': card.nth(1).locator('.ho-pk')})
        for i in (0, 1, 2): await card.nth(i).locator('.ho-pk').click(); await pg.wait_for_timeout(150)
        await pg.mouse.move(2, 2); await pg.evaluate(f'scrollTo(0,{t[1]-14})'); await pg.wait_for_timeout(700)
        await vshot(pg, 'select', {'sel': pg.locator('#ho-sel'), 'add': card.nth(0).locator('.ho-pk'), 'open': pg.locator('#ho-pkl'), 'n': pg.locator('#ho-pks')})
        await pg.set_viewport_size({'width': 860, 'height': 900})
        await pg.goto(U + '/downloads/packet.html', wait_until='networkidle'); await pg.wait_for_timeout(3000); await hide_chrome(pg)
        await shot(pg, 'packet', [0, 56, 860, 1100], {}, pad=0)
        await pg.evaluate("localStorage.removeItem('rcm-packet')")
        # a handout's own page
        await pg.goto(U + '/handouts/potassium-food-guide.html', wait_until='networkidle'); await pg.wait_for_timeout(1500); await hide_chrome(pg)
        t = lambda s: pg.get_by_text(s, exact=False).first
        await shot(pg, 'page', [0, 80, 860, 860], {'pages': t('24 pages'), 'fill': t('Fillable on screen'), 'rev': t('Reviewed December'), 'dl': t('Download the PDF'), 'share': t('Share this booklet'), 'book': t('Print as a booklet'), 'prep': t('Prepare & print'), 'guide': t('Read the full guide')}, pad=0)
        # the QR box, from the printed PDF itself (page 23, rendered at 300 dpi; image is 2x the CSS size in meta)
        import subprocess, json as J; from PIL import Image
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..')
        subprocess.run(['pdftoppm', '-f', '23', '-l', '23', '-r', '300', '-png', '-singlefile', root + '/downloads/rcm-potassium-food-guide.pdf', '/tmp/hx-p23'], check=True)
        im = Image.open('/tmp/hx-p23.png'); im.crop((150, 1610, 1780, 1990)).save(OUT_DIR() + '/qr.png')
        import explainer_capture as ec
        ec.META['qr'] = dict(w=815, h=190, hl={'qr': [18, 18, 118, 116], 'guide': [146, 52, 628, 28]}); J.dump(ec.META, open(OUT_DIR() + '/meta.json', 'w'), indent=0)
        await pg.goto(U + '/downloads/prepare.html?h=rcm-potassium-food-guide', wait_until='networkidle'); await pg.wait_for_timeout(5000)
        await hide_chrome(pg)
        tb = {n: pg.get_by_role('button', name=n, exact=True) for n in ['Fill & select', 'Note', 'Text', 'Highlight', 'Pen', 'Eraser', 'Stamp']}
        hl = {'fill': tb['Fill & select'], 'note': tb['Note'], 'text': tb['Text'], 'hi': tb['Highlight'], 'pen': tb['Pen'], 'er': tb['Eraser'], 'stamp': tb['Stamp']}
        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(400)
        await shot(pg, 'prep', [0,60,860,1100], {**hl, 'title': pg.locator('h1').first, 'p': pg.get_by_text('Private.').locator('xpath=..')}, pad=0)
        # a stamp on page 1, with the toolbar in view above it
        await tb['Stamp'].click(); await pg.wait_for_timeout(400)
        pg1 = pg.locator('#hp-pages .hp-page').first
        await pg.set_viewport_size({'width': 860, 'height': 760}); r = await rect(pg, pg1); await pg.evaluate(f'scrollTo(0,{r[1]-190})'); await pg.wait_for_timeout(500)
        await pg.mouse.click(480, 420); await pg.wait_for_timeout(700)
        await vshot(pg, 'mark', {**hl, 'sel': pg.locator('select').filter(has_text='For you').first})
        await pg.set_viewport_size({'width': 860, 'height': 900})
        notes = pg.locator('#hp-notes-on'); sec = pg.locator('details.hp-card').filter(has=notes)
        await pg.add_style_tag(content='.hp-bar{position:static!important}')
        await sec.locator('summary').click(); await notes.check(); await pg.set_viewport_size({'width': 860, 'height': 1700}); await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(600)
        await shot(pg, 'notes', sec, {'on': notes.locator('xpath=..'), 'name': pg.locator('#hp-n-patient'), 'date': pg.locator('#hp-n-date'), 'targets': pg.locator('#hp-t-bp'), 'meds': pg.locator('#hp-n-meds'), 'next': pg.locator('#hp-n-next')}, pad=16)
        await pg.set_viewport_size({'width': 860, 'height': 900}); await sec.locator('summary').click(); await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(500)
        await shot(pg, 'out', [0,260,860,900], {'tick': pg.locator('#hp-thumbs input[type=checkbox]').nth(1), 'print': pg.locator('#hp-print'), 'save': pg.locator('#hp-save'), 'share': pg.locator('#hp-share')}, pad=0)
        await b.close()
asyncio.run(main())
