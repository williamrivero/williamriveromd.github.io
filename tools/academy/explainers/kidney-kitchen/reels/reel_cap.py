"""Phone-width screen grabs for the five food-first Kidney Kitchen Reels (Dec 22 2026). Light mode, made-up sample profile
(woman, 58, CKD stage 4, 54 kg, 152 cm, potassium 5.2, diabetes). Site served at http://localhost:8765.
Usage: python3 reel_cap.py OUT_DIR"""
import asyncio, sys, os
from playwright.async_api import async_playwright
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); B = 'http://localhost:8765/kidney-kitchen/'
HIDE = (".rcn-toast,.float-controls,.rcm-btt,.scroll-top-btn,button.sc-fab,.rcm-lf,.rcm-dock,.rcm-rail,.rcm-drawer,.rcm-fw-theme,"
        ".kk-tray,.xpl,.kk-dtab,header.site-header,.kk-jump,.rcm-tabbar,.rcm-pbar{visibility:hidden!important}#kk-searchbar{position:static!important}")
PROFILE = ("localStorage.setItem('wgmr-theme-mode','light');")
async def el(pg, name, loc, pad=12):
    await loc.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
    r = await loc.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}")
    await pg.screenshot(path=f'{OUT}/{name}.png', full_page=True, clip=dict(x=max(0, r[0]-pad), y=max(0, r[1]-pad), width=r[2]+2*pad, height=r[3]+2*pad))
    print(name, round(r[2]), round(r[3]))
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={'width': 430, 'height': 900}, device_scale_factor=3)
        await ctx.add_init_script("try{localStorage.setItem('wgmr-theme-mode','light')}catch(e){}")
        pg = await ctx.new_page(); L = pg.locator
        # profile through the real form
        await pg.goto(B + 'index.html', wait_until='networkidle'); await pg.wait_for_timeout(1200)
        await L('.kk-dtab').first.click(); await pg.wait_for_timeout(700)
        await pg.select_option('#p-stage', '4'); await pg.select_option('#p-sex', 'F')
        for k, v in [('#p-wt', '54'), ('#p-ht', '152'), ('#p-age', '58'), ('#p-sk', '5.2')]: await pg.fill(k, v)
        await pg.check('#p-dm'); await L('#kk-pform button').filter(has_text='Save my profile').click(); await pg.wait_for_timeout(1000)
        await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1500); await pg.add_style_tag(content=HIDE)
        cards = L('[data-kk-card]')
        for i in range(3): await el(pg, f'card{i}', cards.nth(i), 6)
        for i in (0, 2): await el(pg, f'fit{i}', cards.nth(i).locator('.kk-fit').first, 14)
        # sinigang
        await pg.goto(B + 'sinigang-na-isda-sampalok.html', wait_until='networkidle'); await pg.wait_for_timeout(1200); await pg.add_style_tag(content=HIDE)
        h = lambda t: L('h2').filter(has_text=t).first
        await el(pg, 'sin-why', h('Why it works').locator('xpath=..'))
        await el(pg, 'sin-swaps', h('Kidney swaps').locator('xpath=..'))
        await el(pg, 'sin-fluid', L('.kk-swaps > div').filter(has_text='Fluid limit on dialysis').first)
        await el(pg, 'sin-fit', L('.kk-fitbox, .kk-kid').filter(has_text='For your kidneys').first)
        # flavor lesson 1
        await pg.goto(B + 'learn-flavor.html', wait_until='networkidle'); await pg.wait_for_timeout(1200); await pg.add_style_tag(content=HIDE)
        await el(pg, 'salt-table', L('table').first)
        await el(pg, 'salt-warn', L('.alert').filter(has_text='more potassium').first)
        bl = L('section, .kkl-lesson').filter(has_text='Dried alamang instead of bagoong').last
        await el(pg, 'bag-table', bl.locator('table').filter(has_text='raw paste').first)
        await el(pg, 'bag-steps', L('ol, .steps').filter(has_text='Soak in hot water').first)
        # portions
        await pg.goto(B + 'learn-portions.html', wait_until='networkidle'); await pg.wait_for_timeout(1200); await pg.add_style_tag(content=HIDE)
        await el(pg, 'palm', L('.kkl-hands').first)
        await el(pg, 'plates', L('.kkl-plates').first)
        await el(pg, 'dialysis', L('section.kkl-lesson').filter(has_text='Dialysis removes protein').first)
        await b.close()
asyncio.run(main())
