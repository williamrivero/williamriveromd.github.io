"""Capture the Kidney Kitchen for its explainer and Reels (Dec 21 2026; retaken Dec 22 2026 for 365 recipes and seven Learn tracks). One made-up profile (fictional: woman, 58, CKD stage 4,
54 kg, 152 cm, potassium 5.2 mmol/L, diabetes, shellfish allergy), Light mode, Metro Manila prices. A short week is seeded in
the planner's own storage (rcm-kitchen-plan) so the grid, tray and grocery list have dishes. Native selects are opened as list
boxes (size=N) so their choices can be filmed.
Usage: python3 capture.py OUT_IMG_DIR   (site served at http://localhost:8765)"""
import asyncio, sys, os, json, traceback
from playwright.async_api import async_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/kkx/img'; os.makedirs(OUT, exist_ok=True)
B = 'http://localhost:8765/kidney-kitchen/'
META = {}
HIDE = (".rcn-toast,.float-controls,.rcm-btt,.scroll-top-btn,button.sc-fab,.rcm-lf,.rcm-dock,.rcm-rail,.rcm-drawer,.rcm-fw-theme,"
        ".kk-tray,.xpl{visibility:hidden!important}")
HIDE_TOP = "header.site-header,.site-header,.kk-jump,nav.kk-jump{visibility:hidden!important}#kk-searchbar{position:static!important}"
WEEK = {'days': [['tinolang-manok-sayote', 'misua-patola-manok'], ['arroz-caldo-manok', 'pancit-bihon-manok'],
                 ['chicken-giniling-sayote', 'sinigang-na-isda-sampalok'], ['thai-basil-chicken-green-beans'], [], [], []], 'people': 4, 'hd': 0}
async def rect(loc):
    return await loc.first.evaluate("e=>{const r=e.getBoundingClientRect();return [r.left+scrollX,r.top+scrollY,r.width,r.height]}")
async def union(locs):
    rs = [await rect(l) for l in locs]
    x0 = min(r[0] for r in rs); y0 = min(r[1] for r in rs); x1 = max(r[0] + r[2] for r in rs); y1 = max(r[1] + r[3] for r in rs)
    return [x0, y0, x1 - x0, y1 - y0]
async def shot(pg, name, clip, hls=None, pad=16, maxh=None, view=False):
    try:
        if not isinstance(clip, list): clip = [clip]
        if isinstance(clip[0], (int, float)): c = list(clip)
        else:
            await clip[0].first.scroll_into_view_if_needed(); c = await union(clip)
        sy = await pg.evaluate("scrollY") if view else 0  # view: clip in viewport coordinates, no full-page resize (it closes open menus)
        c = [max(0, c[0] - pad), max(0, c[1] - pad), c[2] + 2 * pad, c[3] + 2 * pad]
        if maxh: c[3] = min(c[3], maxh)
        await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'{OUT}/{name}.png', full_page=not view, clip=dict(x=c[0], y=c[1], width=c[2], height=c[3]))
        h = {}
        for k, l in (hls or {}).items():
            try: r = await union(l if isinstance(l, list) else [l])
            except Exception as e: print('  MISSING', name, k); continue
            h[k] = [round(r[0] - c[0]), round(r[1] - sy - c[1]), round(r[2]), round(r[3])]
        META[name] = dict(w=round(c[2]), h=round(c[3]), hl=h); json.dump(META, open(f'{OUT}/meta.json', 'w'), indent=0)
        print(name, META[name]['w'], META[name]['h'], list(h))
    except Exception:
        print('FAILED', name); traceback.print_exc(limit=1)
async def openlist(pg, el, n):
    await el.evaluate("(e,n)=>{e.dataset.css=e.style.cssText;e.size=n;for(const [k,v] of [['height','auto'],['max-height','none'],['background-image','none'],['padding','6px'],['font-size','15px'],['width','max-content'],['max-width','none'],['position','relative'],['z-index','5']])e.style.setProperty(k,v,'important')}", n)
async def closelist(el):
    await el.evaluate("e=>{e.size=0;e.style.cssText=e.dataset.css||''}")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={'width': 1100, 'height': 860}, device_scale_factor=2)
        await ctx.add_init_script("try{localStorage.setItem('wgmr-theme-mode','light')}catch(e){}")
        pg = await ctx.new_page(); L = pg.locator
        await pg.goto(B + 'index.html', wait_until='networkidle'); await pg.wait_for_timeout(1500)
        await pg.evaluate("localStorage.clear();localStorage.setItem('wgmr-theme-mode','light')")
        await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1500)
        await pg.add_style_tag(content=HIDE + '.rcn-toast{display:none!important}')
        # ---- hero and menu
        await shot(pg, 'hero', [0, 0, 1100, 640], {'title': L('h1'), 'ctas': L('.kk-ctas'), 'lang': L('.kk-lang, [class*=lang-switch]').first}, pad=0)
        try:
            ex = L('button.rcm-dt').filter(has_text='Explore').first
            await pg.mouse.move(5, 500); await ex.click(); await pg.wait_for_timeout(900)
            if await ex.get_attribute('aria-expanded') != 'true': await ex.click(); await pg.wait_for_timeout(900)
            kit = L('a:visible').filter(has_text='Kidney Kitchen').first
            await shot(pg, 'menu', [0, 0, 1100, 760], {'explore': ex, 'kitchen': kit}, pad=0, view=True)
            await pg.keyboard.press('Escape'); await pg.mouse.click(5, 800); await pg.wait_for_timeout(400)
        except Exception: traceback.print_exc(limit=1)
        jb = L('.kk-jump').first
        await shot(pg, 'jump', jb, {'recipes': jb.get_by_text('Recipes', exact=True), 'week': jb.get_by_text('Plan my week'), 'grocery': jb.get_by_text('Grocery list'),
                   'rice': jb.get_by_text('Rice swaps'), 'learn': jb.get_by_text('Learn to cook'), 'how': jb.get_by_text('How the numbers work')}, pad=10)
        # ---- profile drawer
        await L('.kk-dtab').first.click(); await pg.wait_for_timeout(800)
        dr = L('[data-kk-drawer]').filter(has=L('#kk-pform')).first
        grp = lambda sel: L(sel).locator('xpath=ancestor::label[1] | ancestor::div[1]').first
        await pg.select_option('#p-stage', '4'); await pg.select_option('#p-sex', 'F')
        for k, v in [('#p-wt', '54'), ('#p-ht', '152'), ('#p-age', '58'), ('#p-sk', '5.2')]: await pg.fill(k, v)
        await pg.check('#p-dm')
        await shot(pg, 'drawer1', [0, 0, 480, 860], {'tab': L('.kk-dtab'), 'stage': grp('#p-stage'), 'wt': grp('#p-wt'), 'ht': grp('#p-ht'), 'age': grp('#p-age'), 'sex': grp('#p-sex')}, pad=0, view=True)
        await L('#p-sk').scroll_into_view_if_needed(); await pg.evaluate("document.querySelector('#p-sk').scrollIntoView({block:'start'})"); await pg.wait_for_timeout(300)
        await pg.check('input[name=allergy][value=shellfish]')
        await shot(pg, 'drawer2', [0, 0, 480, 860], {'labs': [grp('#p-sk'), grp('#p-sp')], 'pstrat': grp('#p-pstrat'), 'dm': grp('#p-dm'), 'allergy': L('input[name=allergy][value=shellfish]').locator('xpath=..')}, pad=0, view=True)
        await pg.evaluate("document.querySelector('#p-dietsel').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(300)
        await shot(pg, 'drawer3', [0, 0, 480, 860], {'diet': grp('#p-dietsel'), 'dislike': grp('#p-dislike'), 'save': L('#kk-pform button').filter(has_text='Save my profile')}, pad=0, view=True)
        await L('#kk-pform button').filter(has_text='Save my profile').click(); await pg.wait_for_timeout(1200)
        await pg.evaluate("document.querySelector('#p-targets').scrollIntoView({block:'start'})"); await pg.wait_for_timeout(300)
        tg = L('#p-targets')
        await shot(pg, 'targets', [0, 0, 480, 860], {'cards': tg, 'energy': tg.get_by_text('Energy').first.locator('xpath=..'), 'protein': tg.get_by_text('Protein').first.locator('xpath=..'),
                   'na': tg.get_by_text('Sodium').first.locator('xpath=..'), 'k': tg.get_by_text('Potassium').first.locator('xpath=..')}, pad=0, view=True)
        await L('.kk-dclose').first.click(); await pg.wait_for_timeout(600)
        # ---- recipe cards
        await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1500); await pg.add_style_tag(content=HIDE + HIDE_TOP)
        cards = L('[data-kk-card]')
        await shot(pg, 'cards', [cards.nth(0), cards.nth(5)], {'grade': cards.nth(0).locator('.kk-fitbox'), 'grade2': cards.nth(1).locator('.kk-fitbox'), 'add': cards.nth(0).locator('[data-kk-addweek]'),
                   'no': cards.nth(0).locator('.kk-no')}, pad=14, maxh=1500)
        sb = L('#kk-searchbar input, #kk-searchbar [type=search]').first
        await shot(pg, 'filters', [L('#kk-searchbar'), L('#kk-filters')], {'search': sb, 'plate': L('select[name=plate]'), 'cuisine': L('select[name=cuisine]'), 'meal': L('select[name=meal]'),
                   'style': L('select[name=style]'), 'tier': L('select[name=tier]'), 'method': L('select[name=method]'), 'more': L('#kk-filters summary, #kk-filters details').first,
                   'fit': L('#kk-fitonly').locator('xpath=..'), 'halal': L('#kk-halal').locator('xpath=..'), 'count': L('#kk-count')}, pad=14)
        await sb.fill('42'); await pg.wait_for_timeout(900)
        await shot(pg, 'search42', [L('#kk-searchbar'), L('[data-kk-card]:visible').first], {'search': sb, 'hit': L('[data-kk-card]:visible').first, 'count': L('#kk-count')}, pad=14)
        await sb.fill(''); await pg.wait_for_timeout(600)
        try:
            await L('#kk-filters details').first.evaluate("d=>d.open=true"); await pg.wait_for_timeout(400)
            await shot(pg, 'more', [L('#kk-filters details').first], {'k': L('select[name=kmax]'), 'p': L('select[name=pmax]'), 'na': L('select[name=namax]'), 't': L('select[name=tmax]')}, pad=14)
        except Exception: traceback.print_exc(limit=1)
        await pg.check('#kk-fitonly'); await pg.wait_for_timeout(800)
        lst = L('select[name=list]'); await openlist(pg, lst, 5)
        await shot(pg, 'fit', [lst, L('#kk-fitonly').locator('xpath=..'), L('#kk-count')], {'fit': L('#kk-fitonly').locator('xpath=..'), 'count': L('#kk-count'), 'list': lst}, pad=20)
        await closelist(lst); await pg.uncheck('#kk-fitonly')
        # ---- week (seeded) + learn
        await pg.evaluate("w=>localStorage.setItem('rcm-kitchen-plan',JSON.stringify(w))", WEEK)
        await pg.goto(B + 'index.html#week', wait_until='networkidle'); await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(1800); await pg.add_style_tag(content=HIDE + HIDE_TOP)
        wk = L('#kk-week')
        await shot(pg, 'week', [L('#week h2'), wk], {'grid': L('#kk-wgrid'), 'mon': L('#kk-wgrid > *').nth(0), 'tot': L('.kk-wtot').first, 'amber': L('.kk-wm.caution, .kk-wm.high').first,
                   'list': L('#kk-wlist'), 'ics': L('[data-kk-ics]'), 'sample': L('.kkw-promo'), 'people': L('#kk-wpeople')}, pad=14, maxh=1300)
        mi = lambda n: L('#learn .kkl-mini a').nth(n)
        await shot(pg, 'learn', L('#learn'), {'tracks': mi(0), 'air': mi(1), 'por': mi(2), 'care': mi(3), 'salt': mi(4), 'prep': mi(5), 'pres': mi(6),
                   'res': [mi(7), mi(11)]}, pad=14)
        try:
            await pg.evaluate("document.querySelector('.kk-tray').style.visibility='visible';scrollTo(0,300)"); await pg.wait_for_timeout(500)
            await pg.evaluate("document.querySelector('.kk-tray').click()"); await pg.wait_for_timeout(900)
            sh = L('.kk-sheet').first
            await shot(pg, 'tray', sh, {'sheet': sh, 'ics': sh.get_by_text('calendar', exact=False).first, 'list': sh.get_by_text('Grocery', exact=False).first}, pad=10, maxh=1400)
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(400)
        except Exception: traceback.print_exc(limit=1)
        # calendar box
        try:
            await pg.add_style_tag(content=HIDE)
            await L('[data-kk-ics]').first.click(); await pg.wait_for_timeout(700)
            await shot(pg, 'ics', [L('#kk-week')], {'box': L('#kk-week [role=status]').first.locator('xpath=..'), 'date': L('#kk-week input[type=date]').first}, pad=14, maxh=1300)
        except Exception: traceback.print_exc(limit=1)
        # ---- recipe page
        await pg.goto(B + 'tinolang-manok-sayote.html', wait_until='networkidle'); await pg.wait_for_timeout(1500)
        await shot(pg, 'rtop', [0, 0, 1100, 700], {'title': L('h1'), 'chips': L('.kk-chips, .kk-tags').first, 'tl': L('a').filter(has_text='Basahin sa Tagalog').first}, pad=0)
        await pg.add_style_tag(content=HIDE + HIDE_TOP)
        bar = L('[data-plate=nd]').locator('xpath=ancestor::*[contains(@class,"kk-")][3]').first
        ctl = [L('[data-plate=nd]'), L('#kk-serv'), L('#kk-cook'), L('#kk-stars')]
        await shot(pg, 'controls', ctl, {'nd': L('[data-plate=nd]'), 'hd': L('[data-plate=hd]'), 'fam': L('[data-plate=family]'), 'mine': L('[data-plate=mine]'),
                   'serv': [L('#kk-minus'), L('#kk-plus')], 'rice': L('#kk-l-rice').locator('xpath=..'), 'swap': L('#kk-swap'), 'cook': L('#kk-cook'), 'save': L('#kk-fav'), 'stars': L('#kk-stars')}, pad=24)
        lab = L('#kk-label')
        kid = L('.kk-fitbox, .kk-kid, [class*=kidney]').filter(has_text='For your kidneys').first
        await pg.click('[data-plate=nd]'); await pg.wait_for_timeout(600)
        await shot(pg, 'label', [lab, kid], {'label': lab, 'fmt': lab.get_by_text('International').first.locator('xpath=..'), 'grade': kid.get_by_text('My Kidney-fit Score', exact=False).first.locator('xpath=..'),
                   'bars': kid.get_by_text('Potassium').first.locator('xpath=../..'), 'how': kid.get_by_text('How this grade', exact=False).first}, pad=14, maxh=1500)
        try:
            await kid.get_by_text('How this grade', exact=False).first.click(); await pg.wait_for_timeout(500)
            await shot(pg, 'gradehow', kid, {'how': kid.locator('details').first}, pad=14, maxh=1400)
        except Exception: traceback.print_exc(limit=1)
        await pg.click('[data-plate=hd]'); await pg.wait_for_timeout(600)
        await shot(pg, 'labelhd', [L('[data-plate=nd]'), kid], {'hd': L('[data-plate=hd]'), 'grade': kid.get_by_text('My Kidney-fit Score', exact=False).first.locator('xpath=..')}, pad=14, maxh=1500)
        await pg.click('[data-plate=mine]'); await pg.wait_for_timeout(600)
        sw = L('#kk-swap'); await openlist(pg, sw, 11)
        await shot(pg, 'swaplist', [L('[data-plate=nd]'), sw], {'rice': L('#kk-l-rice').locator('xpath=..'), 'brown': sw.locator('option[value=brown]'), 'adlai': sw.locator('option[value=adlai]'),
                   'corn': sw.locator('option[value=corn]'), 'cauli': sw.locator('option[value=cauliflower]')}, pad=20)
        await closelist(sw); await pg.select_option('#kk-swap', 'adlai'); await pg.wait_for_timeout(800)
        await shot(pg, 'swapnote', [L('[data-plate=nd]'), L('#kk-swapnote'), L('#kk-stars')], {'swap': sw, 'note': L('#kk-swapnote')}, pad=20)
        await shot(pg, 'labelswap', [lab], {'serving': lab.get_by_text('1 plate', exact=False).first, 'energy': lab.get_by_text('Energy').first.locator('xpath=..')}, pad=14, maxh=900)
        await pg.select_option('#kk-swap', 'white'); await pg.click('[data-plate=nd]'); await pg.wait_for_timeout(500)
        hs = lambda t: L('h2').filter(has_text=t).first
        await shot(pg, 'why', [hs('Why it works'), hs('Ingredients')], {'why': hs('Why it works'), 'flavor': hs('Where the flavor')}, pad=14, maxh=1300)
        price = L('#kk-regbox, .kk-price').first
        await shot(pg, 'price', [L('.kk-cost, .kk-price').first.locator('xpath=..')], {'range': L('.kk-cost, .kk-price').first, 'region': L('select[id^=kk-reg]').first, 'loc': L('button').filter(has_text='Use my location').first,
                   'add': L('#kk-add'), 'print': L('#kk-print')}, pad=14, maxh=1400)
        secs = ['Softer textures', 'Allergies and special diets', 'Kidney swaps', 'Leftovers']
        await shot(pg, 'sections', [hs('Softer textures'), hs('Leftovers')], {k: hs(t) for k, t in zip(['soft', 'allergy', 'swaps', 'left'], secs)}, pad=14, maxh=1600)
        # cook mode
        await pg.click('#kk-cook'); await pg.wait_for_timeout(900)
        await shot(pg, 'cook0', [0, 0, 1100, 860], {}, pad=0, view=True)
        await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(600)
        await shot(pg, 'cook1', [0, 0, 1100, 860], {'look': L('.kk-cm, [role=dialog]').get_by_text('Look for', exact=False).first, 'note': L('[role=dialog], .kk-cm').get_by_text('Chef note', exact=False).first,
                   'next': L('button:visible').filter(has_text='Next step').first, 'step': L('[role=dialog], .kk-cm').get_by_text('Step 1', exact=False).first}, pad=0, view=True)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
        await pg.click('#kk-fav'); await pg.click('#kk-stars button >> nth=4'); await pg.wait_for_timeout(400)
        await shot(pg, 'saved', [L('#kk-cook'), L('#kk-stars')], {'save': L('#kk-fav'), 'stars': L('#kk-stars')}, pad=20)
        # Tagalog page
        await pg.goto('http://localhost:8765/tl/kidney-kitchen/tinolang-manok-sayote.html', wait_until='networkidle'); await pg.wait_for_timeout(1500)
        await shot(pg, 'tl', [0, 0, 1100, 700], {'pill': L('a, span').filter(has_text='Tagalog').first, 'title': L('h1')}, pad=0)
        await pg.goto(B + 'tinolang-manok-sayote.html', wait_until='networkidle'); await pg.wait_for_timeout(1000)
        await shot(pg, 'en', [0, 0, 1100, 700], {'pill': L('a, span').filter(has_text='Tagalog').first}, pad=0)
        # ---- grocery list (built from the week)
        await pg.goto(B + 'index.html', wait_until='networkidle'); await pg.wait_for_timeout(1500)
        async with pg.expect_navigation(timeout=15000):
            await pg.evaluate("document.querySelector('#kk-wlist').click()")
        await pg.goto(B + 'grocery-list.html', wait_until='networkidle'); await pg.wait_for_timeout(1800); await pg.add_style_tag(content=HIDE + HIDE_TOP)  # local server has no clean URLs
        print('grocery url', pg.url)
        gh = L('h2').filter(has_text='What you are cooking').first
        await shot(pg, 'grocery', [gh, L('#kk-gsum')], {'dishes': L('#kk-plans'), 'sum': L('#kk-gsum'), 'packs': L('#kk-gsum').get_by_text('packs', exact=False).first.locator('xpath=..'),
                   'print': L('#kk-gprint'), 'notes': L('#kk-gsend'), 'share': L('button:visible').filter(has_text='Viber').first}, pad=14, maxh=1600)
        vb = L('button:visible').filter(has_text='Viber').first
        await shot(pg, 'gbtn', [L('#kk-gprint'), L('#kk-gsend'), vb], {'print': L('#kk-gprint'), 'notes': L('#kk-gsend'), 'share': vb}, pad=30)
        sec = L('main h3:visible, main h4:visible').nth(0)
        try:
            ticks = L('main input[type=checkbox]:visible'); await ticks.nth(1).check(); await ticks.nth(3).check()
        except Exception: traceback.print_exc(limit=1)
        await shot(pg, 'gsec', [sec, L('main input[type=checkbox]:visible').nth(8)], {'tick': L('main input[type=checkbox]:visible').nth(1).locator('xpath=..'), 'sec': sec}, pad=14, maxh=1300)
        # ---- sample week + dairy
        await pg.goto(B + 'sample-week.html', wait_until='networkidle'); await pg.wait_for_timeout(1200)
        await shot(pg, 'sample', [0, 0, 1100, 700], {'title': L('h1'), 'btn': L('button, a').filter(has_text='Put this week').first}, pad=0)
        await pg.goto(B + 'learn.html', wait_until='networkidle'); await pg.wait_for_timeout(1200)
        await shot(pg, 'learnpage', [0, 0, 1100, 700], {'title': L('h1')}, pad=0)
        await pg.goto(B + 'dairy.html', wait_until='networkidle'); await pg.wait_for_timeout(1200)
        await shot(pg, 'dairy', [0, 0, 1100, 700], {'title': L('h1')}, pad=0)
        await pg.goto(B + 'fruits-drinks.html', wait_until='networkidle'); await pg.wait_for_timeout(1200)
        await shot(pg, 'fruits', [0, 0, 1100, 700], {'title': L('h1')}, pad=0)
        await pg.goto(B + 'beverages.html', wait_until='networkidle'); await pg.wait_for_timeout(1200)
        await shot(pg, 'drinks', [0, 0, 1100, 700], {'title': L('h1')}, pad=0)
        await b.close()
asyncio.run(main())
