"""Regression: Sample/Clear restores both an empty and a preexisting QAPI result."""
import asyncio,json,argparse
from pathlib import Path
from playwright.async_api import async_playwright
P=argparse.ArgumentParser();P.add_argument('--repo',required=True);P.add_argument('--out',required=True);A=P.parse_args()
STATE="""()=>{const e=document.getElementById('qs-results');return {html:e.innerHTML,style:e.getAttribute('style'),hidden:e.hidden};}"""
async def main():
 rows=[];scenario=json.loads((Path(A.repo)/'data/calculator-samples.json').read_text())['guides/calc-dialysis-qapi-scorecard'][0]
 async with async_playwright() as p:
  b=await p.chromium.launch()
  for w in [1280,390]:
   c=await b.new_context(viewport={'width':w,'height':900},service_workers='block');q=await c.new_page();errs=[];q.on('pageerror',lambda e:errs.append(str(e)))
   await c.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:8765') else r.abort())
   await q.goto('http://127.0.0.1:8765/guides/calc-dialysis-qapi-scorecard.html');await q.wait_for_timeout(100)
   for prior in ['empty','valid']:
    if prior=='valid':
     for f in scenario['values']:
      if 'id' not in f:continue
      await q.locator('#'+f['id']).evaluate('(e,v)=>{if(e.type==="checkbox"||e.type==="radio")e.checked=!!v;else e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}));e.dispatchEvent(new Event("change",{bubbles:true}));}', f['value'])
     await q.locator('#qs-unit').evaluate('(e)=>e.value="Prior facility"')
     await q.get_by_role('button',name='Compute scorecard',exact=True).evaluate('(e)=>e.click()');await q.wait_for_timeout(150)
    before=await q.evaluate(STATE);summary=await q.locator('.cv-sum').inner_text()
    await q.locator('.cs-fill').evaluate('(e)=>e.click()');await q.wait_for_timeout(150)
    assert '94' in await q.locator('.cv-sum').inner_text()
    await q.locator('.cs-clear').evaluate('(e)=>e.click()');await q.wait_for_timeout(500)
    after=await q.evaluate(STATE);restored=await q.locator('.cv-sum').inner_text()
    assert before==after,(w,prior,'result differs');assert summary==restored,(w,prior,summary,restored);assert not errs,errs
    rows.append({'width':w,'prior_result':prior,'result_exactly_restored':True,'summary_restored':True,'errors':errs})
   await c.close()
  await b.close()
 Path(A.out).write_text(json.dumps(rows,indent=2));print('QAPI result/summary restoration:',len(rows),'cases pass')
asyncio.run(main())
