"""Independent July2025 Acetadote Table2 fixtures, not imported site code.
Serve baseline at8766 and changed worktree at8765; pass --phase before|after.
"""
import argparse,asyncio,json,re,hashlib,subprocess
from pathlib import Path
from playwright.async_api import async_playwright
P=argparse.ArgumentParser();P.add_argument('--phase',choices=['before','after'],required=True);P.add_argument('--out',required=True);P.add_argument('--repo',type=Path,default=Path(__file__).resolve().parents[2]);P.add_argument('--before-port',default='8876');P.add_argument('--after-port',default='8875');A=P.parse_args();OUT=Path(A.out);OUT.mkdir(parents=True,exist_ok=True)
URL='http://127.0.0.1:'+(A.before_port if A.phase=='before' else A.after_port)
SOURCE='https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/021539s021lbl.pdf'
# Manually authored dose/diluent fixtures derived from labelTable2.
CASES=[(5,[750,250,500],[15,35,70]),(15,[2250,750,1500],[45,105,210]),(20,[3000,1000,2000],[60,140,280]),(20.5,[3075,1025,2050],[100,250,500]),(21,[3150,1050,2100],[100,250,500]),(40,[6000,2000,4000],[100,250,500]),(40.5,[6075,2025,4050],[200,500,1000]),(41,[6150,2050,4100],[200,500,1000]),(60,[9000,3000,6000],[200,500,1000]),(99,[14850,4950,9900],[200,500,1000]),(100,[15000,5000,10000],[200,500,1000]),(120,[15000,5000,10000],[200,500,1000])]
def number(x):return float(re.search(r'-?\d[\d,]*(?:\.\d+)?',x).group().replace(',',''))
async def main():
 rows=[]
 async with async_playwright() as p:
  b=await p.chromium.launch()
  for w in [1280,390]:
   c=await b.new_context(viewport={'width':w,'height':900},service_workers='block',timezone_id='Asia/Manila');await c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(URL) else r.abort());q=await c.new_page();errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
   response=await q.goto(URL+'/guides/calc-acetaminophen-nac.html');source_sha=hashlib.sha256(await response.body()).hexdigest()
   raw=subprocess.check_output(['git','show','910b307d611c07a2034c7e1f3e50d383e5c66e0a:guides/calc-acetaminophen-nac.html'],cwd=A.repo) if A.phase=='before' else (A.repo/'guides/calc-acetaminophen-nac.html').read_bytes()
   assert source_sha==hashlib.sha256(raw).hexdigest(),'NAC source mismatch'
   await q.evaluate("document.querySelectorAll('.cx-unit').forEach(e=>e.classList.add('cx-open'))")
   for wt,doses,vol in CASES:
    await q.locator('#nac-wt').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}));}',str(wt));await q.wait_for_timeout(80)
    texts=await q.locator('#nac-result .result-value').all_text_contents();actual_doses=[number(x) for x in texts[1:4]];actual_total=number(texts[0])
    if await q.locator('[data-nac-diluent]').count():actual_vol=[number(x) for x in await q.locator('[data-nac-diluent]').all_text_contents()]
    else:actual_vol=[float(x.replace(',','')) for x in re.findall(r'in\s+([\d,]+)\s*mL',await q.locator('#nac-result').text_content())]
    ok=actual_doses==doses and actual_total==sum(doses) and actual_vol==vol
    row={'item':13,'phase':A.phase,'width':w,'source_sha256':source_sha,'source_matches':True,'weight_kg':wt,'expected':{'doses_mg':doses,'total_mg':sum(doses),'diluents_mL':vol},'observed':{'doses_mg':actual_doses,'total_mg':actual_total,'diluents_mL':actual_vol},'pass':ok,'source':SOURCE+' (Table2,p8)','provenance':'Independent synthetic label-based arithmetic; not a published patient case','fractional_band_note':'20<weight<=40 uses the middle dilution band without rounding weight'}
    if w==390 and wt in [5,15,40,120]:
     await q.locator('.cv-sum').last.evaluate('(e)=>{if(e.getAttribute("aria-expanded")!=="true")e.click()}');path=OUT/(A.phase+'-phone-'+str(wt)+'kg.png');await q.screenshot(path=str(path),full_page=True);row['screenshot']=path.name
    rows.append(row)
   for wt in [0,4.99,301]:
    await q.locator('#nac-wt').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}));}',str(wt));text=await q.locator('#nac-result').inner_text();ok=('Enter a patient weight' in text and 'mg</' not in await q.locator('#nac-result').inner_html());rows.append({'item':13,'phase':A.phase,'width':w,'invalid_weight':wt,'observed_text':text,'pass':ok})
   assert not errors,errors
   await c.close()
  await b.close()
 (OUT/(A.phase+'-known-answers.json')).write_text(json.dumps(rows,indent=2));good=sum(x['pass'] for x in rows);print(A.phase,good,'/',len(rows),'cases match approved label')
 if A.phase=='after':assert good==len(rows)
asyncio.run(main())
