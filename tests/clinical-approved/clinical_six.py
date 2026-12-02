import asyncio,json,sys,pathlib,argparse,tempfile,hashlib,subprocess
from playwright.async_api import async_playwright
OUT=pathlib.Path('/Users/williamgregoryriveromd/Downloads/Codex Handoffs Dec 2/calc-audit/clinical-fixes')
PAGES={'05-rai':'renal-angina-index','07-charlson':'charlson-comorbidity','08-eag':'eag-hba1c','09-sodium':'sodium-glucose-correction','10-muscle':'egfr-cystatin','11-sofa':'qsofa-sofa'}
async def run(phase,port):
 data=[]
 async with async_playwright() as p:
  b=await p.chromium.launch()
  for width in (1280,390):
   for item,slug in PAGES.items():
    ctx=await b.new_context(viewport={'width':width,'height':900},service_workers='block')
    base=f'http://127.0.0.1:{port}'
    await ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else r.abort())
    pg=await ctx.new_page();errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
    relative='guides/calc-'+slug+'.html';response=await pg.goto(base+'/'+relative,wait_until='domcontentloaded')
    actual_sha=hashlib.sha256(await response.body()).hexdigest()
    expected_raw=subprocess.check_output(['git','show',ARGS.source_ref+':'+relative],cwd=ARGS.repo) if phase=='before' else (ARGS.repo/relative).read_bytes()
    expected_sha=hashlib.sha256(expected_raw).hexdigest();assert actual_sha==expected_sha,(relative,'source mismatch')
    await pg.wait_for_timeout(100)
    async def ev(js,arg=None):return await pg.evaluate(js,arg)
    rows=[]
    if item=='05-rai':
     for x in (0,.001,24.999,25,25.001,49.999,50,50.001,74.999,75,100):
      actual=await ev('(x)=>{document.getElementById("rai-fo").value="";document.getElementById("rai-eccl").value=x;calcRAI();return {tier:raiInjuryFromEccl(x),hint:document.getElementById("rai-injury-hint").textContent}}',x)
      exp=1 if x==0 else 2 if x<25 else 4 if x<50 else 8
      rows.append({'decline':x,'expected':exp,'actual':actual,'pass':actual['tier']==exp})
     for x,exp in [(0,1),(4.999,1),(5,2),(9.999,2),(10,4),(14.999,4),(15,8)]:
      a=await ev('(x)=>raiInjuryFromFO(x)',x); rows.append({'FO':x,'expected':exp,'actual':a,'pass':a==exp})
    elif item=='07-charlson':
     await ev('()=>document.querySelectorAll(".calc-wrap input[type=checkbox],.calc-card input[type=checkbox]").forEach(x=>x.checked=false)')
     # Clear all ch checkboxes independently of wrapper migration.
     await ev('()=>document.querySelectorAll("input[id^=ch-][type=checkbox]").forEach(x=>x.checked=false)')
     for age in (49,50,59,60,69,70,79,80,89,90,100,120):
      for renal in (False,True):
       a=await ev('([age,renal])=>{document.getElementById("ch-age").value=age;document.getElementById("ch-renal").checked=renal;calcCharlson();return {cci:document.getElementById("ch-cci").textContent,total:document.getElementById("ch-total").textContent,age:document.getElementById("ch-total-t").textContent}}',[age,renal]); exp=min(max(age//10-4,0),4)+2*renal
       rows.append({'age':age,'renal':renal,'expected':exp,'actual':a,'pass':a['total']==str(exp)})
    elif item=='08-eag':
     for a1c in (5.7,6.3,7,8.1,12):
      a=await ev('(a)=>{document.getElementById("eag-dir").value="a2e";onEagDirChange();document.getElementById("eag-a1c").value=a;calcEag();return [document.getElementById("eag-mgdl").textContent,document.getElementById("eag-mmol").textContent]}',a1c); mg=28.7*a1c-46.7; exp=[f'{int(mg+.5)} mg/dL',f'{mg/18:.1f} mmol/L']; rows.append({'A1c':a1c,'expected':exp,'actual':a,'pass':a==exp})
     for unit in ('mgdl','mmol'):
      for a1c in (6.3,7,8.1):
       g=(28.7*a1c-46.7)/(18 if unit=='mmol' else 1)
       a=await ev('([unit,g])=>{document.getElementById("eag-dir").value="e2a";onEagDirChange();switchEagGlucUnit(unit);document.getElementById("eag-glu").value=g;calcEag();return document.getElementById("eag-a1cout").textContent}',[unit,g]); exp=f'{a1c:.1f}%'; rows.append({'unit':unit,'glucose':g,'expected':exp,'actual':a,'pass':a==exp})
    elif item=='09-sodium':
     for unit in ('conv','si'):
      for glucose in (50,99.999,100,100.001,150,600):
       a=await ev('([unit,g])=>{switchNaGlucoseUnit(unit);document.getElementById("ng-na").value=130;document.getElementById("ng-glu").value=g;calcNaGlucose();return [document.getElementById("ng-hillier-val").textContent,document.getElementById("ng-katz-val").textContent]}',[unit,glucose/(18 if unit=='si' else 1)])
       exp=[f'{130+f*max(glucose-100,0)/100:.1f}' for f in (2.4,1.6)];rows.append({'unit':unit,'glucose_mgdl':glucose,'expected':exp,'actual':a,'pass':a==exp})
    elif item=='10-muscle':
     a=await ev('()=>{document.getElementById("cyc-age").value=60;document.getElementById("cyc-sex").value="female";document.getElementById("cyc-scr").value=1.2;document.getElementById("cyc-cys").value=1.2;calcCKDEPIcys();return {text:[...document.querySelectorAll("p")].find(x=>x.textContent.includes("Creatinine is generated")).textContent,metrics:[...document.querySelectorAll(".cmv")].map(x=>x.textContent)}}');rows.append({'actual':a,'pass':'underestimate GFR in highly muscular' in a['text'] and 'overestimate it in the sarcopenic' in a['text']})
    else:
     for score in range(5):
      a=await ev('(score)=>{["resp","coag","liver","cardio","cns"].forEach(k=>document.getElementById("s-"+k).value=0);document.getElementById("s-renal").value=score;calcScores();switchCreatUnit("si");let si=[...document.getElementById("s-renal").options].map(x=>x.textContent);let val=document.getElementById("s-val").textContent;switchCreatUnit("conv");let back=document.getElementById("s-val").textContent;return {si,val,back}}',score)
      exp=['<110 (0)','110–170 (1)','171–299 (2)','300–440, or UO <500 mL/d (3)','>440, or UO <200 mL/d (4)']; rows.append({'score':score,'actual':a,'pass':[v.replace(' ', '') for v in a['si']]==[v.replace(' ', '') for v in exp] and a['val']==str(score) and a['back']==str(score)})
    d=OUT/item;d.mkdir(parents=True,exist_ok=True);(d/f'{phase}-{width}.json').write_text(json.dumps(rows,indent=2));data.extend([dict(item=item,width=width,source_sha256=actual_sha,source_matches=True,**r) for r in rows]);assert not errors,errors;await ctx.close()
  await b.close()
 (OUT/f'six-{phase}.json').write_text(json.dumps(data,indent=2)); print(phase,len(data),'checks',sum(r['pass'] for r in data),'pass')
if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument('phase',choices=['before','after']);parser.add_argument('port',type=int);parser.add_argument('--output',type=pathlib.Path);parser.add_argument('--repo',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[2]);parser.add_argument('--source-ref',default='910b307d611c07a2034c7e1f3e50d383e5c66e0a');ARGS=parser.parse_args();OUT=ARGS.output or pathlib.Path(tempfile.mkdtemp(prefix='clinical-six-'));OUT.mkdir(parents=True,exist_ok=True);asyncio.run(run(ARGS.phase,ARGS.port))
