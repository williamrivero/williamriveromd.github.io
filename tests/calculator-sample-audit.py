"""Re-runnable calculator browser inventory/audit. Python 3 + playwright.
Usage: python calc_audit.py --repo REPO --out DIR --phase before --start 0 --count 25
Serve repo separately: python3 -m http.server 8765 --directory REPO
"""
import argparse, asyncio, json, re, hashlib, subprocess
from pathlib import Path
from playwright.async_api import async_playwright

ROOTS = """() => {
 const U='.calc-wrap, .calc-card, .kapc-tool, .mgc-panel, [data-calc-unit], section.calc';
 let roots=[...document.querySelectorAll('main '+U.split(', ').join(', main '))].filter(e=>!e.parentElement.closest(U));
 if(!roots.length) roots=[...document.querySelectorAll('main #calculator, main #toolkit')].slice(0,1);
 if(!roots.length) roots=[...document.querySelectorAll('main section, main > div')].filter(e=>e.querySelector('input,select,textarea')).slice(0,1);
 roots.forEach((e,i)=>e.dataset.auditUnit=i); return roots.map((e,i)=>({index:i,id:e.id,title:(e.closest('.cx-unit')?.querySelector('.cx-title')||e.querySelector('h2,h3,h4'))?.textContent||''}));
}"""
STATE = """i => {
 const r=document.querySelector('[data-audit-unit="'+i+'"]');
 const visible=e=>!!e.getClientRects().length && getComputedStyle(e).visibility!=='hidden';
 const label=e=>(e.id&&document.querySelector('label[for="'+CSS.escape(e.id)+'"]')||e.closest('label')||e.closest('.calc-field,.field,.qs-field')?.querySelector('label'))?.textContent?.trim()||e.name||e.id;
 const fields=[...r.querySelectorAll('input,select,textarea')].filter(e=>!e.closest('.cs-bar')).map(e=>({id:e.id,name:e.name,type:e.type,value:e.value,checked:e.checked,visible:visible(e),disabled:e.disabled,readonly:e.readOnly,placeholder:e.placeholder,label:label(e),min:e.min,max:e.max,options:e.options?[...e.options].map(o=>({v:o.value,t:o.textContent})):undefined}));
 let res=[...r.querySelectorAll('.calc-result-box,[id$="result"],[id*="-result"],[id$="Result"],.calc-result,.result-box,[class*="result"],[aria-live],[id$="out"],[id$="output"],.out,.mgc-out,#mg-table-body,.fmea-rpn,[id$="-score"],[id$="-interp"]')];

 res=res.filter(e=>!e.querySelector('input,select,textarea')&&!res.some(o=>o!==e&&o.contains(e)));
 const unresolved=[...r.querySelectorAll('.cmv,.result-value')].filter(e=>/^(?:—|–|NaN|Infinity|undefined)$/.test(e.textContent.trim())).map(e=>e.id||e.className);
 return {fields,unresolved,results:res.map(e=>({id:e.id,visible:visible(e),text:e.innerText||e.textContent})),buttons:[...r.querySelectorAll('button')].map(e=>({id:e.id,text:e.textContent.trim(),onclick:e.getAttribute('onclick'),visible:visible(e)}))};
}"""

async def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True);p.add_argument('--out',required=True);p.add_argument('--phase',default='before');p.add_argument('--start',type=int,default=0);p.add_argument('--count',type=int,default=25);p.add_argument('--only');p.add_argument('--base',default='http://127.0.0.1:8765');p.add_argument('--source-ref',help='Immutable git ref for a baseline server; otherwise compare worktree bytes');a=p.parse_args()
 repo=Path(a.repo);out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
 pages=sorted(str(f.relative_to(repo)) for f in repo.rglob('*.html') if '.git' not in f.parts and ('assets/calc-ui.' in f.read_text(errors='ignore') or 'assets/calc-ui.js' in f.read_text(errors='ignore')))
 (out/'pages.json').write_text(json.dumps(pages,indent=2))
 async with async_playwright() as pw:
  browser=await pw.chromium.launch()
  for number,path in list(enumerate(pages))[a.start:a.start+a.count]:
   if a.only and number not in json.loads(Path(a.only).read_text()): continue
   record={'page':path,'number':number,'viewports':{}}
   for width in [1280,390]:
    ctx=await browser.new_context(viewport={'width':width,'height':900},service_workers='block',timezone_id='Asia/Manila',reduced_motion='reduce')
    await ctx.route('**/*',lambda route:route.continue_() if route.request.url.startswith(a.base) else route.abort())
    page=await ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    try:
     response=await page.goto(a.base+'/'+path,wait_until='load',timeout=20000)
     actual_hash=hashlib.sha256(await response.body()).hexdigest()
     expected_bytes=subprocess.check_output(['git','show',a.source_ref+':'+path],cwd=repo) if a.source_ref else (repo/path).read_bytes()
     expected_hash=hashlib.sha256(expected_bytes).hexdigest()
     record.setdefault('source_identity',{})[str(width)]={'actual_sha256':actual_hash,'expected_sha256':expected_hash,'matches':actual_hash==expected_hash,'git_ref':a.source_ref}
     assert actual_hash==expected_hash, 'Served HTML does not match the intended source: '+path
     await page.wait_for_timeout(120)
     await page.evaluate("document.querySelectorAll('.cx-unit').forEach(e=>e.classList.add('cx-open'))")
     units=await page.evaluate(ROOTS); data=[]
     for unit in units:
      i=unit['index'];before=await page.evaluate(STATE,i)
      store_before=await page.evaluate("localStorage.getItem('wgmr-rx-patient')")
      sample=page.locator(f'[data-audit-unit="{i}"] .cs-fill')
      examples=page.locator(f'[data-audit-unit="{i}"] button').filter(has_text=re.compile(r'\b(example|sample)\b',re.I)).filter(has_not_text=re.compile(r'Sample data|Clear sample',re.I))
      action='none'
      if await sample.count() and a.phase!='native':
       await sample.evaluate('(e)=>e.click()');action='sample'
      elif await examples.count():
       await examples.first.evaluate('(e)=>e.click()');action='example'
      await page.wait_for_timeout(350 if 'icd10' in path else 80)
      after=await page.evaluate(STATE,i)
      missing=[f['id'] or f['label'] for f in after['fields'] if f['visible'] and not f['disabled'] and not f['readonly'] and f['type'] not in ['checkbox','radio','button','submit','hidden','file','range','color','search'] and f['id'] not in ['rms-filter','dic-search'] and f['value']=='']
      text='\n'.join(r['text'] for r in after['results'])
      issues=[]
      if action=='none':issues.append('no sample control')
      if missing:issues.append('blank inputs: '+', '.join(missing))
      if not text.strip():issues.append('no result located')
      if re.search(r'No sessions logged yet',text,re.I):issues.append('unworked log result')
      if after.get('unresolved'):issues.append('unresolved metrics: '+', '.join(after['unresolved']))
      if re.search(r'NaN|Infinity|undefined|(?:^|\n)\s*[—–]\s*(?:\n|$)|[—–]\s*(?:mg|mmol|mL|%|g/|m²|per\b)',text):issues.append('unresolved result token')
      unit['store_unchanged']=store_before==await page.evaluate("localStorage.getItem('wgmr-rx-patient')")
      unit.update(before=before,after=after,action=action,issues=issues,errors=list(errors))
      if width==390:
       await page.locator(f'[data-audit-unit=\"{i}\"] .cv-sum').evaluate_all('(es)=>es.forEach(e=>{if(e.getAttribute(\"aria-expanded\")!==\"true\")e.click()})')
       shot=out/'screenshots'/a.phase;shot.mkdir(parents=True,exist_ok=True)
       await page.screenshot(path=str(shot/(('' if Path(path).parts[0]=='guides' else Path(path).parts[0]+'-')+Path(path).stem+f'-{i}.png')),full_page=True,animations='disabled')
      clear=page.locator(f'[data-audit-unit="{i}"] .cs-clear')
      if action=='sample' and await clear.count():
       await clear.evaluate('(e)=>e.click()');restored=await page.evaluate(STATE,i)
       orig={f['id']:(f['value'],f['checked']) for f in before['fields'] if f['id']}
       unit['restore_changed']=[f['id'] for f in restored['fields'] if f['id'] in orig and (f['value'],f['checked'])!=orig[f['id']]]
      if a.phase in ['after','final','verified'] and action=='sample':
       # A second activation catches added-row counter and detached-node restoration bugs.
       await sample.evaluate('(e)=>e.click()');await page.wait_for_timeout(40)
       repeated=await page.evaluate(STATE,i)
       unit['repeat_issues']=[f['id'] for f in repeated['fields'] if f['visible'] and f['type'] not in ['checkbox','radio','hidden','button','submit','file','search'] and f['id'] not in ['rms-filter','dic-search'] and not f['disabled'] and not f['readonly'] and f['value']=='']
       field=page.locator(f'[data-audit-unit="{i}"] input[type=number]:not([readonly]):not([disabled]), [data-audit-unit="{i}"] select:not([disabled])').first
       if await field.count():
        await field.evaluate('''e=>{if(e.tagName==='SELECT'){const a=[...e.options].filter(o=>o.value!==''&&o.value!==e.value&&!o.disabled);if(a.length)e.value=a[0].value;}else{const n=Number(e.value);e.value=String(n+(Math.abs(n)>10?5:0.5));}e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}''')
        await page.evaluate('''i=>{const r=document.querySelector('[data-audit-unit="'+i+'"]');const b=[...r.querySelectorAll('button')].find(e=>!e.closest('.cs-bar,.cv-out')&&(e.hasAttribute('data-run')||/\b(calculate|compute|assess|score|check|interpret|analyze|classify|plot|generate|recommend|count|sort|project|convert|compare|build|plan|summarize|balance)\b/i.test(e.textContent))&&!/reset|clear|print|copy|share|example|sample|add|remove/i.test(e.textContent));if(b)b.click();}''',i)
        await page.wait_for_timeout(30);changed=await page.evaluate(STATE,i)
        unit['edit_observation']={'result_changed':changed['results']!=repeated['results'],'errors':list(errors)}
        await field.evaluate('''e=>{e.value='';e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}''')
        await page.evaluate('''i=>{const r=document.querySelector('[data-audit-unit="'+i+'"]');const b=[...r.querySelectorAll('button')].find(e=>!e.closest('.cs-bar,.cv-out')&&(e.hasAttribute('data-run')||/\b(calculate|compute|assess|score|check|interpret|analyze|classify|plot|generate|recommend|count|sort|project|convert|compare|build|plan|summarize|balance)\b/i.test(e.textContent))&&!/reset|clear|print|copy|share|example|sample|add|remove/i.test(e.textContent));if(b)b.click();}''',i)
        await page.wait_for_timeout(30);empty=await page.evaluate(STATE,i)
        unit['empty_observation']={'results':empty['results'],'errors':list(errors)}
      if a.phase in ['after','final','verified'] and action=='sample' and await clear.count():
       await clear.evaluate('(e)=>e.click()')
      data.append(unit)
     record['viewports'][str(width)]={'units':data,'errors':errors}
    except Exception as e:record['viewports'][str(width)]={'exception':str(e),'errors':errors}
    await ctx.close()
   (out/(a.phase+'-'+str(number).zfill(3)+'.json')).write_text(json.dumps(record,indent=2))
   units=record['viewports'].get('390',{}).get('units',[])
   print(f"{number+1}/{len(pages)} {path}: "+'; '.join(f"unit {u['index']} {','.join(u['issues']) or 'candidate pass'}" for u in units),flush=True)
  await browser.close()
asyncio.run(main())
