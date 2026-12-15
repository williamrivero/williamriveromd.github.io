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
for slug, record in records.items():
    if 'kidney' in record:
        source = json.loads(Path(f'data/drugs/renal/{slug}.json').read_text())
        missing = [key for key in ('hd','pd','crrt','pirrt')
                   if isinstance(source.get(key),dict) and source[key].get('level')=='nodata']
        assert record['kidney']['noData'] == missing, slug

with sync_playwright() as pw:
    page = pw.chromium.launch().new_page(service_workers='block', viewport={'width':390,'height':844})
    page.set_default_timeout(8000)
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
    for slug in ['apixaban','meropenem','empagliflozin','tacrolimus','insulin-glargine']:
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
    page.click('[data-ml=kidney]')
    for slug in ['apixaban','meropenem','empagliflozin','tacrolimus']:
        for key in records[slug]['kidney']['noData']:
            expect(page.locator(f'.ml-body a[href="/drugs/{slug}#kd-{key}"]')).to_contain_text('NO DATA')
    print('Pilot safety checks passed')
