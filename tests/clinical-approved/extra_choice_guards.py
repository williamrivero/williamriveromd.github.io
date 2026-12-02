"""Additional pure selector validation; all existing equations, doses and limits stay intact."""
import argparse,asyncio,json,hashlib,subprocess,ast
from pathlib import Path
from playwright.async_api import async_playwright
P=argparse.ArgumentParser();P.add_argument('--repo',type=Path,required=True);P.add_argument('--out',type=Path,required=True);A=P.parse_args();A.out.mkdir(parents=True,exist_ok=True)
module=ast.parse((A.repo/'tests/calculator-sample-audit.py').read_text());ROOTS=next(ast.literal_eval(x.value) for x in module.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='ROOTS' for t in x.targets))
CASES=[('pediatric-egfr','.peds-units','.peds-egfr-result'),('pediatric-egfr','.peds-sex','.peds-egfr-result'),('vasopressor-inotrope','#vp-drug','#vp-result-rate'),('nephritic-toolkit','#ps-type','#ps-result')]
async def main():
 rows=[]
 async with async_playwright() as pw:
  b=await pw.chromium.launch()
  for phase,port in [('before',8876),('after',8875)]:
   for width in [1280,390]:
    for slug,selector,result in CASES:
     base=f'http://127.0.0.1:{port}';c=await b.new_context(viewport={'width':width,'height':900},service_workers='block');await c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort());q=await c.new_page();errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
     rel='guides/calc-'+slug+'.html';response=await q.goto(base+'/'+rel);sha=hashlib.sha256(await response.body()).hexdigest();raw=subprocess.check_output(['git','show','910b307d611c07a2034c7e1f3e50d383e5c66e0a:'+rel],cwd=A.repo) if phase=='before' else (A.repo/rel).read_bytes();assert sha==hashlib.sha256(raw).hexdigest()
     await q.evaluate(ROOTS);idx=await q.locator(selector).evaluate('(e)=>e.closest("[data-audit-unit]").dataset.auditUnit');await q.locator('[data-audit-unit="'+idx+'"] .cs-fill').evaluate('(e)=>e.click()')
     await q.locator(selector).evaluate('(e)=>{e.value="";e.dispatchEvent(new Event("input",{bubbles:true}));e.dispatchEvent(new Event("change",{bubbles:true}));}')
     if slug=='pediatric-egfr':await q.locator('[data-peds-action="calc"]').evaluate('(e)=>e.click()')
     text=await q.locator(result).text_content();ok=not errors and 'Choose' in text;rows.append(dict(phase=phase,width=width,page=rel,cleared=selector,message=text,errors=errors,source_sha256=sha,source_matches=True,pass_=ok));await c.close()
  await b.close()
 for phase in ['before','after']:(A.out/(phase+'-extra-validation.json')).write_text(json.dumps([r for r in rows if r['phase']==phase],indent=2))
 assert all(r['pass_'] for r in rows if r['phase']=='after');print('Additional selector guards:8/8 after cases pass')
asyncio.run(main())
