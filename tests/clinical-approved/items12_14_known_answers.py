import asyncio,datetime as dt,json,math,re,argparse,tempfile,hashlib,subprocess
from pathlib import Path
from playwright.async_api import async_playwright
parser=argparse.ArgumentParser(description='Independent before/after checks for approved clinical fixes12/14. Start baseline910b307d611 on8876 and afterworktree on8875. Requires Playwright Chromium.')
parser.add_argument('--output',type=Path,default=None)
parser.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2])
parser.add_argument('--before-port',type=int,default=8876)
parser.add_argument('--after-port',type=int,default=8875)
args=parser.parse_args()
O=args.output or Path(tempfile.mkdtemp(prefix='clinical-items12-14-'));O.mkdir(parents=True,exist_ok=True)
print('Evidence output:',O,flush=True)
BASE={'followStart':'2025-01-01','followEnd':'2026-01-01','firstUseDate':'2025-07-01','procedures':[{'date':'2025-02-01'},{'date':'2025-07-01'},{'date':'2025-12-31'},{'date':'2026-01-01'}]}
ACCESS=[('separate_exposure',BASE),('first_use_at_start',{**BASE,'firstUseDate':'2025-01-01'}),('no_first_use',{**BASE,'firstUseDate':''}),('first_use_before_start',{**BASE,'firstUseDate':'2024-12-31'}),('first_use_at_end',{**BASE,'firstUseDate':'2026-01-01'}),('first_use_after_end',{**BASE,'firstUseDate':'2026-01-02'}),('no_events',{**BASE,'procedures':[]}),('leap_day',{'followStart':'2024-02-28','followEnd':'2024-03-01','firstUseDate':'2024-02-29','procedures':[{'date':'2024-02-29'}]}),('end_before_start',{**BASE,'followEnd':'2024-12-31'}),('same_day_bundle',{**BASE,'bundleSameDay':True,'procedures':[{'date':'2025-02-01','index':True},{'date':'2025-07-01'},{'date':'2025-07-01'},{'date':'2025-12-31'}]})]
KA=[('ideal_170_male',{'height':170,'weight':75,'sex':'m','wtype':'ideal','rate':'std'}),('ideal_170_female',{'height':170,'weight':75,'sex':'f','wtype':'ideal','rate':'std'})]+[('daily_'+str(n),{'height':170,'weight':n*5,'sex':'m','wtype':'actual','rate':'std'})for n in range(4,19)]+[('round_below_half',{'height':170,'weight':67.49,'sex':'m','wtype':'actual','rate':'std'}),('round_at_half',{'height':170,'weight':67.5,'sex':'m','wtype':'actual','rate':'std'}),('custom_11',{'height':170,'weight':70,'sex':'m','wtype':'actual','rate':'custom','custom':.1}),('custom_2',{'height':170,'weight':20,'sex':'m','wtype':'actual','rate':'custom','custom':.05})]
def access_expected(c):
 start=dt.date.fromisoformat(c['followStart']);end=dt.date.fromisoformat(c['followEnd'])
 if end<=start:return {'valid':False}
 first=dt.date.fromisoformat(c['firstUseDate'])if c['firstUseDate']else None; mat=maint=exc=0;seen=set()
 for p in c['procedures']:
  day=dt.date.fromisoformat(p['date'])
  if day<start or day>=end or p.get('index')or(c.get('bundleSameDay')and day in seen):exc+=1;continue
  seen.add(day)
  if p.get('phase')=='maintenance' or (not p.get('phase')and first and day>=first):maint+=1
  else:mat+=1
 days=(end-start).days;mdays=(end-first).days if first and start<=first<end else None
 return dict(valid=True,accessDays=days,maturation=mat,maintenance=maint,excluded=exc,ratePerYear=(mat+maint)*365.25/days,maintenanceDays=mdays,maintenanceRatePerYear=None if mdays is None else maint*365.25/mdays)
def ka_expected(c):
 ibw=(45.5 if c['sex']=='f' else 50)+2.3*(c['height']/2.54-60);wt=ibw if c['wtype']=='ideal'else c['weight'];n=max(1,math.floor((wt/5 if c['rate']=='std'else c['custom']*wt/.63)+.5));return n
async def identify(response, relative, stage):
 actual=hashlib.sha256(await response.body()).hexdigest()
 raw=subprocess.check_output(['git','show','910b307d611c07a2034c7e1f3e50d383e5c66e0a:'+relative],cwd=args.repo) if stage=='before' else (args.repo/relative).read_bytes()
 assert actual==hashlib.sha256(raw).hexdigest(),relative+' source mismatch'
 return actual

async def main():
 out=[]
 async with async_playwright()as pw:
  b=await pw.chromium.launch()
  for stage,port in [('before',args.before_port),('after',args.after_port)]:
   for width in [1280,390]:
    ctx=await b.new_context(service_workers='block',viewport={'width':width,'height':900},timezone_id='Asia/Manila');p=await ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
    await p.route('**/*',lambda r:r.continue_()if r.request.url.startswith('http://127.0.0.1:'+str(port))else r.abort())
    response=await p.goto(f'http://127.0.0.1:{port}/guides/calc-access-intervention-burden.html');source_sha=await identify(response,'guides/calc-access-intervention-burden.html',stage);await p.wait_for_timeout(100);await p.evaluate("document.querySelectorAll('.cx-unit').forEach(e=>e.classList.add('cx-open'))")
    for name,c in ACCESS:
     expected=access_expected(c)
     actual=await p.evaluate('''c=>{document.getElementById('ib-rows').innerHTML='';ibN=0;document.getElementById('ib-s').value=c.followStart;document.getElementById('ib-e').value=c.followEnd;document.getElementById('ib-fu').value=c.firstUseDate;document.getElementById('ib-b').value=c.bundleSameDay?'1':'0';c.procedures.forEach(x=>{ibAdd();document.getElementById('ib-d-'+ibN).value=x.date;document.getElementById('ib-p-'+ibN).value=x.phase||'';document.getElementById('ib-x-'+ibN).checked=!!x.index;});calcIB();return {model:HDAccessCalc.interventionBurden(c),verdict:document.getElementById('ib-verdict').textContent,flags:document.getElementById('ib-flags').textContent,overall:document.getElementById('ib-rate').textContent}}''',c)
     model=actual['model'];checks={}
     if not expected['valid']:checks['reject_reversed_dates']=not model['ok']
     else:
      for k in ['accessDays','maturation','maintenance','excluded','ratePerYear']:
       checks[k]=math.isclose(model[k],expected[k],abs_tol=1e-9)
      got=model['maintenanceRatePerYear'];want=expected['maintenanceRatePerYear'];checks['approved_maintenance_rate']=got is None if want is None else got is not None and math.isclose(got,want,abs_tol=1e-9)
      if stage=='after':checks['exposure_label']=('not calculated'in actual['verdict'])if want is None else f"{expected['maintenanceDays']:,} days"in actual['verdict']
     out.append(dict(item=12,stage=stage,width=width,source_sha256=source_sha,source_matches=True,case=name,inputs=c,independent_expected=expected,observed=actual,checks=checks,errors=list(errors)))
     if name=='separate_exposure':
      await p.screenshot(path=str(O/f'item12-{stage}-{width}.png'),full_page=True)
      if width==390:
       await p.locator('.cv-sum').first.evaluate('e=>e.click()');await p.wait_for_timeout(100);await p.screenshot(path=str(O/f'item12-{stage}-{width}-details.png'));await p.locator('.cv-sum').first.evaluate('e=>e.click()')
    response=await p.goto(f'http://127.0.0.1:{port}/guides/calc-ketoanalogue-dose.html');source_sha=await identify(response,'guides/calc-ketoanalogue-dose.html',stage);await p.wait_for_timeout(100);await p.evaluate("document.querySelectorAll('.cx-unit').forEach(e=>e.classList.add('cx-open'))")
    for name,c in KA:
     n=ka_expected(c)
     actual=await p.evaluate('''c=>{document.getElementById('ka-plan-ok').checked=true;document.getElementById('ka-age').value='60';document.getElementById('ka-sex').value=c.sex;document.getElementById('ka-height').value=c.height;document.getElementById('ka-weight').value=c.weight;document.getElementById('ka-diet').value='vlpd035';document.getElementById('ka-wtype').value=c.wtype;document.getElementById('ka-rate').value=c.rate;document.getElementById('ka-custom').value=c.custom||'.1';calcKa();return {daily:document.getElementById('ka-tabs').textContent,schedule:document.getElementById('ka-sched').textContent,note:document.getElementById('ka-sched-note').textContent,verdict:document.getElementById('ka-verdict').textContent}}''',c)
     schedule=actual['schedule'];vals=list(map(int,re.findall(r'\d+',schedule)));scheduled=sum(vals)if '+'in schedule or '/day'in schedule else vals[0]*(3 if 'TID'in schedule else 4 if 'QID'in schedule else 1)
     checks=dict(daily_formula=int(actual['daily'])==n,schedule_sums_to_daily=scheduled==n)
     if name=='ideal_170_male'and stage=='after':checks['approved_4_4_5']=schedule=='4 + 4 + 5 tabs/day'
     out.append(dict(item=14,stage=stage,width=width,source_sha256=source_sha,source_matches=True,case=name,inputs=c,independent_expected={'tablets_per_day':n,'schedule_total':n},observed={**actual,'scheduled_total':scheduled},checks=checks,errors=list(errors)))
     if name=='ideal_170_male':
      await p.screenshot(path=str(O/f'item14-{stage}-{width}.png'),full_page=True)
      if width==390:
       await p.locator('.cv-sum').first.evaluate('e=>e.click()');await p.wait_for_timeout(100);await p.screenshot(path=str(O/f'item14-{stage}-{width}-details.png'));await p.locator('.cv-sum').first.evaluate('e=>e.click()')
    await ctx.close()
  await b.close()
 (O/'items12-14-before-after.json').write_text(json.dumps(out,indent=2))
 for stage in ['before','after']:
  for item in [12,14]:
   rr=[r for r in out if r['stage']==stage and r['item']==item];print(stage,item,len(rr),'passing',sum(all(r['checks'].values())and not r['errors']for r in rr),'expected deficiencies',[r['case']for r in rr if not all(r['checks'].values())])
 assert all(all(r['checks'].values())and not r['errors']for r in out if r['stage']=='after')
asyncio.run(main())
