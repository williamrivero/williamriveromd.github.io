"""Pure invalid-selection regression; sodium ceilings and calculations are untouched."""
import argparse,asyncio,json,hashlib,subprocess
from pathlib import Path
from playwright.async_api import async_playwright
P=argparse.ArgumentParser();P.add_argument('--repo',type=Path,required=True);P.add_argument('--out',type=Path,required=True);A=P.parse_args();A.out.mkdir(parents=True,exist_ok=True)
async def main():
 rows=[]
 async with async_playwright() as pw:
  b=await pw.chromium.launch()
  for phase,port in [('before',8876),('after',8875)]:
   for width in [1280,390]:
    for id in ['tk-dir','tk-proto']:
     c=await b.new_context(viewport={'width':width,'height':900},service_workers='block');q=await c.new_page();errors=[];q.on('pageerror',lambda e:errors.append(str(e)));base=f'http://127.0.0.1:{port}';await c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
     rel='guides/calc-sodium-trajectory-tracker.html';response=await q.goto(base+'/'+rel);actual_sha=hashlib.sha256(await response.body()).hexdigest();expected=subprocess.check_output(['git','show','910b307d611c07a2034c7e1f3e50d383e5c66e0a:'+rel],cwd=A.repo) if phase=='before' else (A.repo/rel).read_bytes();assert actual_sha==hashlib.sha256(expected).hexdigest()
     await q.locator('.cs-fill').first.evaluate('(e)=>e.click()');await q.locator('#'+id).evaluate('(e)=>{e.value="";e.dispatchEvent(new Event("change",{bubbles:true}));}')
     try:await q.evaluate('tkRun()')
     except Exception as e:errors.append(str(e).splitlines()[0])
     state=await q.evaluate('()=>({message:document.getElementById("tk-err").textContent,resultHidden:document.getElementById("tk-result").style.display==="none",copyDisabled:document.getElementById("tk-copy").disabled})');ok=not errors and 'Choose' in state['message'] and state['resultHidden'] and state['copyDisabled'];rows.append(dict(phase=phase,width=width,cleared=id,state=state,errors=errors,source_sha256=actual_sha,source_matches=True,pass_=ok));await c.close()
  await b.close()
 for phase in ['before','after']:(A.out/(phase+'-validation.json')).write_text(json.dumps([x for x in rows if x['phase']==phase],indent=2))
 assert all(x['pass_'] for x in rows if x['phase']=='after');print('Sodium trajectory invalid-choice guard:4/4 after cases pass')
asyncio.run(main())
