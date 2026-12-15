"""Generated Dosis pilot checks. Run from repo root with a local HTTP server."""
import json
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright, expect

records = json.loads(Path('drugs/medication-review.json').read_text())['records']
assert 'kidney' not in records['insulin-glargine']
assert records['insulin-glargine']['pendingReview']
assert 'kidney' not in records['amlodipine-valsartan']
assert not any(row['s'] == 'insulin-glargine' for row in json.loads(Path('drugs/rx-check-data.json').read_text())['drugs'])
ix = json.loads(Path('drugs/interactions.json').read_text())
rx = {d['s'] for d in json.loads(Path('drugs/rx-check-data.json').read_text())['drugs']}
for path in Path('data/drugs/renal').glob('*.json'):
    doc = json.loads(path.read_text())
    if isinstance(doc,dict) and 'delegated' in str(doc.get('reviewed_by')).lower():
        slug = doc['slug']
        assert slug not in rx and slug not in ix['k'], slug
        assert records[slug].get('pendingReview') and 'kidney' not in records[slug], slug
        assert 'id="kd-hd"' not in Path(f'drugs/{slug}.html').read_text()
for slug, record in records.items():
    if 'kidney' in record:
        source = json.loads(Path(f'data/drugs/renal/{slug}.json').read_text())
        missing = [key for key in ('hd','pd','crrt','pirrt')
                   if isinstance(source.get(key),dict) and source[key].get('level')=='nodata']
        assert record['kidney']['noData'] == missing, slug
        for key in record['kidney']['settings']:
            if isinstance(source.get(key),dict):
                assert record['kidney']['levels'][key] == source[key].get('level',''), slug

with sync_playwright() as pw:
    page = pw.chromium.launch().new_page(service_workers='block', viewport={'width':390,'height':844})
    page.set_default_timeout(15000)
    expect.set_options(timeout=15000)
    page.route('**/*',lambda route: route.continue_() if route.request.url.startswith(sys.argv[1].rstrip('/')+'/') else route.abort())
    base = sys.argv[1].rstrip('/') + '/drugs/'
    page.goto(base+'insulin-glargine.html',wait_until='domcontentloaded')
    expect(page.locator('#clinical-overview')).to_contain_text('No matching U-300')
    for brand in ['Lantus XR', 'Toujeo']:
        group = page.locator('.dd-formulation').filter(has_text=brand)
        expect(group).to_contain_text('U-300 · No matching reference label')
        expect(group).not_to_contain_text('Reference label matches')
    expect(page.locator('#dosage-forms > ul.dd-uselist > li')).to_have_count(2)
    page.goto(base,wait_until='domcontentloaded')
    page.click('[data-ml=open]')
    for slug in ['apixaban','meropenem','empagliflozin','tacrolimus','insulin-glargine','metformin','morphine']:
        page.fill('#ml-query',slug.replace('-',' '))
        page.click(f'[data-pick="{slug}"]')
    page.evaluate("""() => new MutationObserver(() => {
        const frame=document.querySelector('.ml-print');
        if(frame) frame.contentWindow.print=()=>{window.printed=frame.contentDocument.body.innerText;};
    }).observe(document.body,{childList:true})""")
    page.click('[data-ml=print]')
    page.wait_for_function('window.printed')
    printed = page.evaluate('window.printed')
    for text in ['Hemodialysis · NO DATA','Peritoneal dialysis · NO DATA','CRRT · NO DATA',
                 'No clinician-reviewed kidney guidance']:
        assert text in printed, text
    assert 'Kidney guidance available' not in printed
    for setting in ['Hemodialysis','Peritoneal dialysis','CRRT']:
        assert setting+' · Avoid' in printed
    page.click('[data-ml=kidney]')
    for slug in ['apixaban','meropenem','empagliflozin','tacrolimus']:
        for key in records[slug]['kidney']['noData']:
            expect(page.locator(f'.ml-body a[href="/drugs/{slug}#kd-{key}"]')).to_contain_text('NO DATA')
    page.evaluate('window.printed=null')
    page.click('[data-ml=print]')
    page.wait_for_function('window.printed')
    assert page.evaluate('window.printed') == printed
    for a,b,category in [('amlodipine-valsartan','losartan','Angiotensin receptor blockers'),
                         ('amlodipine-telmisartan','nifedipine','Calcium channel blockers'),
                         ('apixaban','warfarin','Oral anticoagulants')]:
        page.goto(base+f'interactions.html?d={a},{b}',wait_until='domcontentloaded')
        expect(page.locator('#dd-ix-out')).to_contain_text('Shared class · '+category)
        page.evaluate("ids=>sessionStorage.setItem('dosis-medication-list-v1',JSON.stringify(ids))",[a,b])
        page.goto(base,wait_until='domcontentloaded')
        page.click('[data-ml=open]')
        expect(page.locator('.ml-alert')).to_contain_text('Shared class · '+category)
    for slug,count in [('meropenem',2),('tacrolimus',3)]:
        page.goto(base+slug+'.html',wait_until='domcontentloaded')
        expect(page.locator('.dc-choices a')).to_have_count(count)
        page.locator('.dc-choices a').first.click()
        expect(page.locator('.dc-overview .dd-dose-context')).to_be_visible()
    print('Pilot safety checks passed')
