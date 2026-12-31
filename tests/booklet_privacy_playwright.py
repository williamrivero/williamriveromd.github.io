"""Folded booklet keeps patient entries off the outside cover.
Needs a static server: python3 tests/booklet_privacy_playwright.py http://127.0.0.1:8765"""
import base64, io, re, sys
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
base = sys.argv[1] if len(sys.argv) > 1 else 'http://127.0.0.1:8765'
fails = 0
def ok(name, good, extra=''):
    global fails; fails += 0 if good else 1; print(('ok   ' if good else 'FAIL ') + name, extra)
JS = """async ([n, o]) => {
  const L = PDFLib, d = await L.PDFDocument.create(), f = await d.embedFont('Helvetica');
  for (let i = 1; i <= n; i++) d.addPage([612, 792]).drawText('PAGE' + i + 'X', {x: 80, y: 400, size: 40, font: f});
  const r = await rcmBooklet.impose(await d.save(), Object.assign({paper: 'letter', title: 'Test handout'}, o));
  const b = r.bytes || r; let s = ''; for (const c of new Uint8Array(b)) s += String.fromCharCode(c); return btoa(s); }"""
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); g = b.new_page()
    g.goto(base + '/downloads/prepare.html?h=ckd-top5-mistakes-checklist', wait_until='load'); g.wait_for_timeout(1500)
    if not g.evaluate('!!window.PDFLib'):
        g.add_script_tag(path=__import__('glob').glob('assets/**/pdf-lib*.js', recursive=True)[0])
    g.wait_for_function('window.rcmBooklet && window.PDFLib')
    def imp(n, **o):
        r = PdfReader(io.BytesIO(base64.b64decode(g.evaluate(JS, [n, o]))))
        return [re.findall(r'PAGE(\d+)X', x.extract_text()) for x in r.pages]
    for n in (5, 8, 9, 12, 13):
        for flip in ('short', 'long'):
            s = imp(n, notesLast=True, flip=flip); every = sorted(int(x) for q in s for x in q)
            ok(f'{n} pages, notes last, {flip}: notes not on the outside sheet', str(n) not in s[0], s[0])
            ok(f'{n} pages, notes last, {flip}: every page once', every == list(range(1, n + 1)))
            s = imp(n, wrap=True, flip=flip); every = sorted(int(x) for q in s for x in q)
            ok(f'{n} pages, wrapped, {flip}: no handout page outside', s[0] == [], s[0])
            ok(f'{n} pages, wrapped, {flip}: every page once', every == list(range(1, n + 1)))
    s = imp(8); ok('plain 8 pages unchanged: 8 and 1 outside', sorted(s[0]) == ['1', '8'], s[0])
    b.close()
print('failed:', fails); sys.exit(1 if fails else 0)
