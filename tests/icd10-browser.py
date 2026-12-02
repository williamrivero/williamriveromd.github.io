"""ICD-10 lookup interaction checks. Requires Playwright Chromium and WebKit."""
import asyncio,json,time,argparse
from pathlib import Path
from playwright.async_api import async_playwright
P=argparse.ArgumentParser();P.add_argument('--base',default='http://127.0.0.1:8765');P.add_argument('--out',type=Path,required=True);P.add_argument('--legacy-script',action='store_true');A=P.parse_args();BASE=A.base;O=A.out;O.mkdir(parents=True,exist_ok=True)
async def main():
 rows=[]
 async with async_playwright() as p:
  for engine in [p.chromium,p.webkit]:
   b=await engine.launch()
   for width in [390,882,1280]:
    c=await b.new_context(viewport={'width':width,'height':1100},service_workers='block');await c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(BASE) else r.abort());q=await c.new_page()
    if A.legacy_script:
     async def legacy(route):await route.fulfill(response=await route.fetch(url=BASE+'/assets/icd10-search-widget.js'))
     await q.route('**/assets/icd10-search-widget.*.js',legacy)
    q.set_default_timeout(10000);errs=[];requests=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:requests.append(r.url));await q.goto(BASE+'/guides/calc-icd10-search.html');assert not any('/icd10-' in u and '.json' in u for u in requests),'data eagerly fetched'
    host=q.locator('.icd10-search-mount');inp=host.locator('.icd10-input');ref=host.locator('.icd10-reference');chapter=host.locator('.icd10-chapter-filter');out=host.locator('.icd10-results');
    async def search(s):
     await inp.fill(s);await q.wait_for_timeout(400)
    await inp.focus();await host.locator('.icd10-count').filter(has_text='14,376').wait_for();assert not any('icd10-who.' in u for u in requests)
    for query in ['chronic kidney disease','ckd']:
     await search(query);codes=await out.locator('.icd10-code').all_text_contents();assert all(c in codes for c in ['N18.1','N18.2','N18.3','N18.4','N18.5','N18.9']),(query,codes)
    await search('anemia of ckd');assert await out.locator('.icd10-code').first.text_content()=='D63.8';assert 'stage 3' in await out.inner_text();assert 'Not accepted as principal' in await out.inner_text()
    await search('N180');assert await out.locator('.icd10-code').first.text_content()=='N18.0';await out.locator('summary').first.click();await out.get_by_text('Principal diagnosis: Yes',exact=False).wait_for()
    await ref.select_option('who');await out.get_by_text('No matching codes',exact=False).wait_for();await search('N183');assert (await out.locator('.icd10-code').all_text_contents())==['N18.3'];await out.locator('summary').click();await out.get_by_text('30-59 mL/min',exact=False).wait_for()
    await search('CKD stage 3');assert await out.locator('.icd10-code').first.text_content()=='N18.3'
    await search('anemia of ckd');assert await out.locator('.icd10-code').first.text_content()=='D63.8*';assert 'stage 3' in await out.inner_text()
    await search('U10.9');assert 'Multisystem inflammatory' in await out.inner_text()
    await search('S525');assert (await out.locator('.icd10-code').all_text_contents())==['S52.5'];await out.locator('summary').click();await out.get_by_text('WHO modifier definitions',exact=False).first.wait_for()
    if engine.name=='chromium' and width==882:await host.screenshot(path=str(O/'who-subdivision-tablet.png'))
    await search('');await chapter.select_option('22');assert all(x.startswith('U') for x in await out.locator('.icd10-code').all_text_contents());assert await host.locator('.icd10-chapter-filter option').count()==23
    await ref.select_option('philhealth');await chapter.select_option('all');await search('U820');assert 'Not accepted as principal' in await out.inner_text()
    await search('A510');await out.locator('summary').click();await out.locator('.icd10-code-notes p').nth(2).wait_for();assert len([t for t in await out.locator('.icd10-code-notes p').all_text_contents() if t.startswith('Row ')])==2
    await host.locator('[data-mode="batch"]').click();await host.locator('.icd10-batch-input').fill('N183\nanemia of ckd\nCOVID-19\nzzzzzzzz');await host.locator('[data-act="match"]').click();await q.wait_for_timeout(300);assert await host.locator('.icd10-batch-group').count()==4;assert 'D63.8' in await host.locator('.icd10-batch-group').nth(1).inner_text();assert 'N18.3' in await host.locator('.icd10-batch-group').first.inner_text();assert 'No matching codes' in await host.locator('.icd10-batch-group').last.inner_text()
    assert not errs,errs
    rows.append(dict(engine=engine.name,width=width,checks='lazy loading; both editions; exact/dotless/stage search; source notes; modifiers; 22 chapters; principal status; duplicate rows; batch',errors=errs));await c.close()
   await b.close()
 (O/'browser-checks.json').write_text(json.dumps(rows,indent=2));print('PASS:',len(rows),'engine/viewport combinations')
asyncio.run(main())
