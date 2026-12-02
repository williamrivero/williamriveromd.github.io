"""Independent fixtures: original published integer strata + Dr. Rivero's proportional contrast convention.
Run: python mehran_proportional_checks.py --phase after --port 8875 --output /path/to/item03
Requires Playwright Chromium. Does not import any site engine.
"""
import argparse,asyncio,json,math,re,hashlib,subprocess
from pathlib import Path
from playwright.async_api import async_playwright
ap=argparse.ArgumentParser();ap.add_argument('--phase',required=True);ap.add_argument('--port',required=True);ap.add_argument('--host',default='127.0.0.1');ap.add_argument('--source-root',default=str(Path(__file__).resolve().parents[2]));ap.add_argument('--output',default='work/clinical-approved/03-mehran');a=ap.parse_args();BASE='http://'+a.host+':'+a.port;O=Path(a.output);O.mkdir(parents=True,exist_ok=True)
CASES=[]
for vol in [0,50,99,100,101,150,199,200]:CASES.append(dict(name='volume'+str(vol),vol=vol,base=0,expected=vol/100))
for total in [5,5.5,6,10,10.5,11,15,15.5,16]:CASES.append(dict(name='total'+str(total),vol=total*100,base=0,expected=total))
CASES += [dict(name='renal38_DM_150',vol=150,base=7,expected=8.5,egfr=38,dm=True),dict(name='all8factors_150',vol=150,base=29,expected=30.5,egfr=38,age=78,dm=True,htn=True,iabp=True,chf=True,anemia=True)]
def expected_band(score):
 # Independently specified approved continuous extension of integer categories.
 if score<6:return ('Low','7.5%','0.04%')
 if score<11:return ('Moderate','14%','0.12%')
 if score<16:return ('High','26.1%','1.09%')
 return ('Very High','57.3%','12.6%')
def inputs(c):
 eg=c.get('egfr',90);age=c.get('age',50)
 ci={'ci-egfr':str(eg),'ci-cr':'1.8','ci-wt':'62','ci-vol':str(c['vol']),'ci-age':'4' if age>75 else'0'}
 mh={'mh-renal-mode':'egfr','mh-renal-val':str(eg),'mh-age':str(age),'mh-vol':str(c['vol'])}
 for id,pts in [('htn',5),('iabp',5),('chf',5),('anemia',3),('dm',3)]:ci['ci-'+id]=str(pts if c.get(id,False) else 0);mh['mh-'+id]=c.get(id,False)
 return dict(ci,**mh)
async def main():
 rows=[]
 async with async_playwright() as pw:
  b=await pw.chromium.launch()
  for width in [1280,390]:
   ctx=await b.new_context(viewport={'width':width,'height':900},service_workers='block',reduced_motion='reduce');await ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(BASE) else r.abort());p=await ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
   for c in CASES:
    errors.clear();response=await p.goto(BASE+'/guides/calc-ci-aki-mehran.html',wait_until='domcontentloaded',timeout=10000)
    response_hash=hashlib.sha256((await response.text()).encode()).hexdigest();source_path='guides/calc-ci-aki-mehran.html';expected_bytes=subprocess.check_output(['git','show','910b307d611:'+source_path],cwd=a.source_root) if a.phase=='before' else (Path(a.source_root)/source_path).read_bytes();expected_hash=hashlib.sha256(expected_bytes).hexdigest();ins=inputs(c);missing=await p.evaluate('o=>{let missing=[];for(let[id,v]of Object.entries(o)){let e=document.getElementById(id);if(!e){missing.push(id);continue;}if(e.type==="checkbox")e.checked=v;else e.value=v;}calcCI();calcMehran();return missing;}',ins);await p.wait_for_timeout(50)
    band,cin,dial=expected_band(c['expected']);values={}
    for id in ['ci-score-val','ci-risk-val','ci-risk-badge','mh-score-val','mh-score-badge','mh-cin-val','mh-dial-val']:values[id]=(await p.locator('#'+id).text_content()).strip()
    def num(id):
     m=re.search(r'-?\d+(?:\.\d+)?',values[id]);return float(m.group()) if m else None
    first=num('ci-score-val');second=num('mh-score-val')
    checks={'first_score':first is not None and math.isclose(first,c['expected'],abs_tol=1e-9),'second_score':second is not None and math.isclose(second,c['expected'],abs_tol=1e-9),'parity':first==second,'first_cin':values['ci-risk-val']==band+' ('+cin+')','first_dialysis':dial+' dialysis' in values['ci-risk-badge'],'second_band':values['mh-score-badge']==band+' risk','second_cin':values['mh-cin-val']==cin,'second_dialysis':values['mh-dial-val']==dial}
    rec=dict(c,width=width,phase=a.phase,base_url=BASE,response_sha256=response_hash,expected_source_sha256=expected_hash,source_matches_expected=response_hash==expected_hash,inputs=ins,expected_band=band,expected_CIN=cin,expected_dialysis=dial,observed=values,missing=missing,checks=checks,page_errors=list(errors));rec['passed']=all(checks.values()) and not missing and not errors and rec['source_matches_expected'];rows.append(rec)
    if width==390 and c['name'] in ['volume150','total5.5','total15.5']:
     bar=p.locator('.cx-bar button')
     if await bar.count():await bar.evaluate('(e)=>{if(e.textContent.includes("Expand"))e.click()}')
     for id in ['ci-result','mh-result']:
      target=p.locator('#'+id)
      if await target.is_visible():await target.scroll_into_view_if_needed();await p.screenshot(path=str(O/(a.phase+'-'+c['name']+'-'+id+'-390.png')))
   await ctx.close()
  await b.close()
 (O/(a.phase+'-proportional-checks.json')).write_text(json.dumps(rows,indent=2));print(a.phase,len(rows),'passed',sum(x['passed'] for x in rows));print([(r['name'],r['width'],r['missing'],[k for k,v in r['checks'].items() if not v])for r in rows if not r['passed']])
 if a.phase=='after' and any(not r['passed'] for r in rows):raise SystemExit(1)
asyncio.run(main())
