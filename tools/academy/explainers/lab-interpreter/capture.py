"""Capture the Lab Interpreter screens for the explainer (Dec 8 2026). Two typewritten sample reports for a made-up patient
(make_sample_reports.py) are read by the tool itself; its PDFs are rendered to pictures with pdftoppm. Site served at :8765."""
import asyncio, sys, os, subprocess, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import explainer_capture as ec
from explainer_capture import *
from playwright.async_api import async_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/lab-interpreter/img'
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.dirname(OUT)
URL = 'http://localhost:8765/guides/lab-interpreter-guide.html'
def pdfpage(pdf, name, page=1, w=860):
    subprocess.run(['pdftoppm', '-png', '-r', '110', '-f', str(page), '-l', str(page), '-singlefile', pdf, f'{OUT}/{name}'], check=True)
    from PIL import Image; im = Image.open(f'{OUT}/{name}.png')
    ec.META[name] = dict(w=w, h=round(im.height * w / im.width), hl={}); json.dump(ec.META, open(f'{OUT}/meta.json', 'w'), indent=0)
async def main():
    setout(OUT); subprocess.run([sys.executable, f'{HERE}/make_sample_reports.py', WORK], check=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={'width': 860, 'height': 900}, device_scale_factor=2, accept_downloads=True)
        pg = await ctx.new_page()
        await pg.goto(URL, wait_until='networkidle'); await pg.wait_for_timeout(2500)
        await pg.add_style_tag(content='.rcn-toast{display:none!important}')
        await shot(pg, 'hero', [0, 0, 860, 640], {}, pad=0)
        await hide_chrome(pg); await pg.add_style_tag(content='.nav-strip{display:none!important}')
        await shot(pg, 'upload', pg.locator('#uploadCard'), {'drop': pg.locator('#uploadCard').get_by_text('Drop one or several').first, 'browse': pg.get_by_role('button', name='Browse files'), 'photo': pg.get_by_role('button', name='Take photo')})
        await pg.locator('#pdfFileInput').set_input_files([f'{WORK}/report-dec.pdf']); await pg.wait_for_timeout(5000)
        ur = pg.locator('#uploadResults')
        await shot(pg, 'read', [pg.locator('#uploadCard'), ur], {'title': ur.locator('.upload-results-title'), 'verify': ur.get_by_text('Always verify').first}, maxh=900)
        await pg.select_option('#ctx-diag', label='CKD + Diabetes'); await pg.wait_for_timeout(300)
        await pg.select_option('#ctx-stage', index=4); await pg.wait_for_timeout(800)
        ctxbox = pg.get_by_text('Patient Info', exact=False).first.locator('xpath=ancestor::div[contains(@class,"card") or contains(@class,"ctx")][1]')
        await shot(pg, 'context', [pg.locator('#pt-name'), pg.locator('#ctx-clinic')], {'name': pg.locator('#pt-name'), 'date': pg.locator('#pt-date'), 'diag': pg.locator('#ctx-diag'), 'stage': pg.locator('#ctx-stage'), 'esa': pg.locator('#ctx-esa')}, pad=40)
        await shot(pg, 'badges', [pg.locator('#li-root h1').first, pg.locator('#summary-badges')], {'b': pg.locator('#summary-badges')}, pad=30)
        kid = pg.locator('#panel-kidney')
        await shot(pg, 'kidney', [pg.locator('#tab-bar'), kid], {'tabs': pg.locator('#tab-bar'), 'flag': kid.get_by_text('Flag', exact=True).first, 'note': kid.get_by_text('Elevated — assess for uremia').first}, maxh=820)
        await pg.locator('#tab-bar').get_by_text('Diabetes').click(); await pg.wait_for_timeout(600)
        await shot(pg, 'diabetes', [pg.locator('#tab-bar'), pg.locator('#panel-diabetes')], {'tab': pg.locator('#tab-bar').get_by_text('Diabetes'), 'a1c': pg.locator('#panel-diabetes').get_by_text('HbA1c').first}, maxh=760)
        await pg.locator('#tab-derived').click(); await pg.wait_for_timeout(800)
        await shot(pg, 'derived', [pg.locator('#tab-bar'), pg.locator('#panel-derived')], {'tab': pg.locator('#tab-derived')}, maxh=820)
        btn = pg.locator('#panel-derived .pdf-btn').first
        if not await btn.count(): btn = pg.locator('.pdf-btn:visible').first
        await shot(pg, 'pdfbtn', btn.locator('xpath=..'), {'btn': btn}, pad=20)
        async with pg.expect_download() as d: await btn.click()
        dl = await d.value; await dl.save_as(f'{WORK}/report.pdf'); pdfpage(f'{WORK}/report.pdf', 'reportpdf')
        # compare over time: both reports
        pg2 = await ctx.new_page(); await pg2.goto(URL, wait_until='networkidle'); await pg2.wait_for_timeout(1500); await hide_chrome(pg2)
        await pg2.locator('#pdfFileInput').set_input_files([f'{WORK}/report-sep.pdf', f'{WORK}/report-dec.pdf']); await pg2.wait_for_timeout(6000)
        await shot(pg2, 'twofiles', pg2.locator('.pdf-mode-toggle'), {'cmp': pg2.locator('#pdf-mode-compare')}, pad=16)
        await pg2.click('#pdf-mode-compare'); await pg2.wait_for_timeout(1200)
        cp = pg2.locator('#comparePanel')
        await shot(pg2, 'compare', cp, {'trend': cp.get_by_text('Trend', exact=True).first, 'flow': cp.get_by_text('Download Lab Flow Sheet').first}, maxh=900)
        async with pg2.expect_download() as d: await cp.get_by_text('Download Lab Flow Sheet').first.click()
        dl = await d.value; await dl.save_as(f'{WORK}/flow.pdf'); pdfpage(f'{WORK}/flow.pdf', 'flowpdf')
        note = pg.get_by_text('Decision support for patients and clinicians').first
        await shot(pg, 'disclaimer', note.locator('xpath=..'), {}, pad=16)
        await b.close()
asyncio.run(main())
