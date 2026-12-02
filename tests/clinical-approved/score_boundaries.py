"""Independent clinical point tables; no site engine imports. Run --phase before|after --port 8876|8875."""
import argparse,asyncio,json,re,math,hashlib,subprocess
from pathlib import Path
from playwright.async_api import async_playwright
A=argparse.ArgumentParser();A.add_argument('--phase',required=True);A.add_argument('--port',required=True);A.add_argument('--host',default='127.0.0.1');A.add_argument('--source-root',default=str(Path(__file__).resolve().parents[2]));A.add_argument('--output',default='work/clinical-approved');a=A.parse_args()
BASE='http://'+a.host+':'+a.port
O=Path(a.output);CASES=[]
def case(item,page,name,inputs,checks,run,options=None):CASES.append(dict(item=item,page='guides/calc-'+page,name=name,inputs=inputs,checks=checks,run=run,options=options or {}))
g={'gr-age':'68','gr-hr':'92','gr-sbp':'128','gr-scr':'1.2','gr-killip':'20','gr-arrest':False,'gr-st':False,'gr-bio':False}
case('01-grace','grace-acs','curated137',g,[('#gr-total',137),('#gr-inhosp','1 – 3%'),('#gr-6mo','Not estimated')],'calcGrace')
# Granger SBP lookup independently specified; other domains zero except SCr0.3=1.
for sbp,points in [(69,58),(70,58),(79.9,58),(80,53),(99.9,53),(100,43),(119.9,43),(120,34),(139.9,34),(140,24),(159.9,24),(160,10),(199.9,10),(200,0)]:
 case('01-grace','grace-acs','SBP'+str(sbp),dict(g,**{'gr-age':'20','gr-hr':'40','gr-sbp':str(sbp),'gr-scr':'.3','gr-killip':'0'}),[('#gr-total',points+1)],'calcGrace')
for target,vals,band in [(108,['20','210','130','5'],'< 1%'),(109,['20','170','110','5'],'1 – 3%'),(140,['35','210','60','5'],'1 – 3%'),(141,['55','170','130','5'],'> 3%')]:
 case('01-grace','grace-acs','riskband'+str(target),dict(g,**dict(zip(['gr-age','gr-hr','gr-sbp','gr-scr'],vals)),**{'gr-killip':'0'}),[('#gr-total',target),('#gr-inhosp',band)],'calcGrace')
rv={k:'0' for k in ['rv-etio','rv-renal','rv-male60','rv-hospital','rv-fc','rv-sbp','rv-hr','rv-6mwd','rv-bnp','rv-effusion','rv-dlco','rv-rap','rv-pvr']}
case('02-reveal','reveal-pah','full13baseline',rv,[('#rv-result .cmv',6)],'calcREVEAL')
for id,values in {'rv-etio':[(1,1),(2,2),(3,3)],'rv-hospital':[(1,1)],'rv-fc':[(-1,-1),(1,1),(2,2)],'rv-6mwd':[(-2,-2),(-1,-1),(1,1)],'rv-bnp':[(-2,-2),(1,1),(2,2)],'rv-dlco':[(1,1)],'rv-renal':[(1,1)],'rv-male60':[(2,2)],'rv-sbp':[(1,1)],'rv-hr':[(1,1)],'rv-effusion':[(1,1)],'rv-rap':[(1,1)],'rv-pvr':[(-1,-1)]}.items():
 for value,pts in values:case('02-reveal','reveal-pah',id+'='+str(value),dict(rv,**{id:str(value)}),[('#rv-result .cmv',6+pts)],'calcREVEAL')
case('02-reveal','reveal-pah','exact-category-boundaries',rv,[],'calcREVEAL',{'#rv-bnp':'BNP ≥800 OR NT-proBNP ≥1100 (+2)','label[for="rv-dlco"]':'DLCO <40% predicted'})
case('02-reveal','reveal-pah','publishedminimum0',dict(rv,**{'rv-fc':'-1','rv-6mwd':'-2','rv-bnp':'-2','rv-pvr':'-1'}),[('#rv-result .cmv',0)],'calcREVEAL')
case('02-reveal','reveal-pah','publishedmaximum23',dict(rv,**{'rv-etio':'3','rv-renal':'1','rv-male60':'2','rv-hospital':'1','rv-fc':'2','rv-sbp':'1','rv-hr':'1','rv-6mwd':'1','rv-bnp':'2','rv-effusion':'1','rv-dlco':'1','rv-rap':'1'}),[('#rv-result .cmv',23)],'calcREVEAL')
case('02-reveal','reveal-pah','all13-boundary-contract',rv,[],'calcREVEAL',{
 'label[for="rv-renal"]':'eGFR <60', 'label[for="rv-male60"]':'age >60', 'label[for="rv-hospital"]':'previous 6 months',
 'label[for="rv-sbp"]':'<110', 'label[for="rv-hr"]':'>96',
 '#rv-6mwd':'≥440 m (−2) 320 to <440 m (−1) 165 to <320 m (0) <165 m (+1)',
 '#rv-bnp':'BNP <50 OR NT-proBNP <300 (−2) BNP 50 to <200 OR NT-proBNP 300 to <1100 (0) BNP 200 to <800 (+1) BNP ≥800 OR NT-proBNP ≥1100 (+2)',
 'label[for="rv-dlco"]':'DLCO <40%', 'label[for="rv-rap"]':'RAP >20', 'label[for="rv-pvr"]':'PVR <5',
 '#rv-etio':'Portopulmonary hypertension (+3) Heritable / familial PAH (+2)', '#rv-fc':'Class I (−1) Class II (0) Class III (+1) Class IV (+2)'})
ci={'ci-egfr':'90','ci-cr':'1.8','ci-wt':'62','ci-vol':'0',**{k:'0' for k in ['ci-htn','ci-iabp','ci-chf','ci-age','ci-anemia','ci-dm']}}
for score,band,risk in [(5,'Low','7.5%'),(6,'Moderate','14%'),(10,'Moderate','14%'),(11,'High','26.1%'),(15,'High','26.1%'),(16,'Very High','57.3%')]:
 case('03-mehran','ci-aki-mehran','score'+str(score),dict(ci,**{'ci-vol':str(score*100)}),[('#ci-score-val',score),('#ci-risk-val',band+' ('+risk+')')],'calcCI')
case('03-mehran','ci-aki-mehran','contrast200renal38',dict(ci,**{'ci-egfr':'38','ci-vol':'200'}),[('#ci-score-val',6)],'calcCI')
for wt,cr,expected in [(60,1,300),(120,1.8,300),(62,1.8,172)]:case('04-cigarroa','ci-aki-mehran','wt'+str(wt)+'cr'+str(cr),dict({k:v for k,v in ci.items() if k!='ci-vol'},**{'ci-wt':str(wt),'ci-cr':str(cr)}),[('#ci-maxvol-val',expected)],'calcCI')
sp={'sp-age':'65','sp-egfr':'50','sp-sex':'0','sp-dur':'4.5',**{k:False for k in ['sp-alb','sp-emerg','sp-dm','sp-raas','sp-hypoalb','sp-anemia','sp-hypona']}}
for score,cls in [(19.5,'A'),(20,'B'),(39.5,'B'),(40,'C'),(59.5,'C'),(60,'D')]:
 case('06-spark','spark-aki','raw'+str(score),dict(sp,**{'sp-dur':str((score-17)/5)}),[('#sp-score-val',score),('#sp-class',cls)],'calcSPARK')
case('06-spark','spark-aki','excluded-eGFR14',dict(sp,**{'sp-egfr':'14'}),[('#sp-verdict','Outside validated population')],'calcSPARK')
async def main():
 rows=[]
 async with async_playwright() as pw:
  b=await pw.chromium.launch()
  for width in [1280,390]:
   ctx=await b.new_context(viewport={'width':width,'height':900},service_workers='block',reduced_motion='reduce');await ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(BASE) else r.abort());p=await ctx.new_page();p.set_default_timeout(1200)
   for c in CASES:
    errors=[];p.on('pageerror',lambda e:errors.append(str(e)));rec=dict(c,width=width,phase=a.phase,results=[],missing=[])
    response=await p.goto(BASE+'/'+c['page']+'.html',wait_until='domcontentloaded',timeout=10000)
    rec['base_url']=BASE;rec['response_sha256']=hashlib.sha256((await response.text()).encode()).hexdigest()
    source_path=c['page']+'.html';expected_bytes=subprocess.check_output(['git','show','910b307d611:'+source_path],cwd=a.source_root) if a.phase=='before' else (Path(a.source_root)/source_path).read_bytes();rec['expected_source_sha256']=hashlib.sha256(expected_bytes).hexdigest();rec['source_matches_expected']=rec['response_sha256']==rec['expected_source_sha256']
    rec['missing']=await p.evaluate('o=>{let missing=[];let cv=document.getElementById("ci-vol");if(cv)cv.value="0";for(let[id,v]of Object.entries(o)){let e=document.getElementById(id);if(!e){missing.push(id);continue;}if(e.type==="checkbox"||e.type==="radio")e.checked=v;else e.value=v;}return missing;}',c['inputs'])
    await p.evaluate('fn=>window[fn]()',c['run']);await p.wait_for_timeout(40)
    for sel,expected in c['checks']:
     loc=p.locator(sel).first;txt=(await loc.text_content()).strip();m=re.search(r'-?\d+(?:\.\d+)?',txt);actual=float(m.group()) if m else None;ok=(actual==expected) if isinstance(expected,(int,float)) else expected in txt;rec['results'].append(dict(selector=sel,expected=expected,observed=txt,passed=ok))
    for sel,expected in c['options'].items():
     txt=' '.join((await p.locator(sel).inner_text()).split()) if await p.locator(sel).count() else '[missing element]';rec['results'].append(dict(selector=sel,expected=expected,observed=txt,passed=expected in txt))
    rec['errors']=errors;rec['passed']=all(x['passed'] for x in rec['results']) and not rec['missing'] and not errors and rec['source_matches_expected'];rows.append(rec)
    folder=O/c['item'];folder.mkdir(parents=True,exist_ok=True)
    if width==390 and c['name'] in ['curated137','full13baseline','contrast200renal38','wt120cr1.8','raw39.5','excluded-eGFR14']:await p.screenshot(path=str(folder/(a.phase+'-'+c['name']+'-390.png')),full_page=True)
   await ctx.close()
  await b.close()
 for item in {r['item'] for r in rows}:
  rr=[r for r in rows if r['item']==item];(O/item/(a.phase+'-checks.json')).write_text(json.dumps(rr,indent=2))
 print(a.phase,len(rows),'passed',sum(r['passed'] for r in rows),'failed',sum(not r['passed'] for r in rows));print([(r['name'],r['width'],r['missing'],[(x['expected'],x['observed']) for x in r['results'] if not x['passed']]) for r in rows if not r['passed']])
 if a.phase=='after' and any(not r['passed'] for r in rows):raise SystemExit(1)
asyncio.run(main())
