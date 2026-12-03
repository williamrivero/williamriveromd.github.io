const {JSDOM}=require('jsdom');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const html=fs.readFileSync('drugs/med-scheduler.html','utf8');
async function setup(){
 const dom=new JSDOM(html,{url:'https://renalcarematters.com/drugs/med-scheduler',runScripts:'outside-only'}),w=dom.window;
 w.HTMLElement.prototype.scrollIntoView=function(){};
 w.fetch=async url=>({ok:true,json:async()=>url.endsWith('data-v.json')?{}:JSON.parse(fs.readFileSync('.'+url,'utf8'))});
 w.eval(fs.readFileSync('drugs/drugdb.js','utf8'));
 await new Promise(r=>setTimeout(r,30));
 return {w,d:w.document,click:id=>w.document.getElementById(id).click()};
}
(async()=>{
 for(const sample of ['hd','ckd']){
  const {w,d,click}=await setup();
  d.querySelector('[data-ms-sample='+sample+']').click();
  assert(d.querySelector('#ms-sheet'));
  assert.equal(d.querySelectorAll('#ms-list tbody tr').length,sample==='hd'?11:10);
  assert.equal(d.querySelector('#mss-interactions').hidden,true);
  d.querySelector('#ms-print-interactions').checked=true;
  d.querySelector('#ms-print-interactions').dispatchEvent(new w.Event('input',{bubbles:true}));
  assert.equal(d.querySelector('#mss-interactions').hidden,false);
  assert(d.querySelector('#mss-interactions').textContent.includes('Levothyroxine'));
  d.querySelector('#ms-patient').value='Fictional Test <Patient>';
  d.querySelector('#ms-clinician').value='Dr. Example';w.onbeforeprint();
  assert(d.querySelector('#mss-details').textContent.includes('Fictional Test <Patient>'));
  assert.equal(d.querySelector('#mss-details patient'),null);
  for(const key of ['bf','lu','di']){
   d.querySelector('#ms-skip-'+key).checked=true;
   d.querySelector('#ms-skip-'+key).dispatchEvent(new w.Event('change',{bubbles:true}));
   assert.equal(d.querySelector('#ms-'+key).disabled,true);
  }
  click('ms-build');
  assert(d.querySelector('#ms-out').textContent.includes('doses not scheduled'));
  assert(d.querySelector('#ms-sheet').textContent.includes('doses not scheduled'));
  assert(d.querySelector('#ms-sheet').textContent.includes('Breakfast none'));
  assert(!/NaN|undefined/.test(d.querySelector('#ms-sheet').textContent));
  assert(d.querySelector('#ms-pcbody').textContent.includes('Pending review'));
  assert(d.querySelector('.dd-ms-text').value.includes('CLINICIAN REVIEW'));
  assert(d.querySelector('#mss-interactions').textContent.includes('Not assessed'));
  assert(!w.localStorage.getItem('wgmr-ms-routine').includes('Fictional'));
  console.log(sample+': sample, print opt-in, escaped details, skipped meals and pending counts passed');
  w.close();
 }
 for(const [code,expected] of [['1-1-1',[['B',1],['L',1],['D',1]]],['1-0-1',[['B',1],['D',1]]],['0-0-0-1',[['HS',1]]],['0-1/2-0',[['L',.5]]],['1-1/2-0-2',[['B',1],['L',.5],['HS',2]]]]){
  const {w,d,click}=await setup();
  d.querySelector('#dd-ix-ta').value='Losartan 50 mg '+code;click('dd-ix-parse');click('ms-build');
  const rows=[...d.querySelectorAll('#ms-list tbody tr')];assert.equal(rows.length,expected.length);
  rows.forEach((r,i)=>{assert.equal(r.querySelector('[data-k=slot]').value,expected[i][0]);assert(r.querySelector('[data-k=dose]').value.includes(expected[i][1]+' tab'));});
  assert(!d.querySelector('#ms-sheet').textContent.includes('NaN'));
  if(code==='0-1/2-0')assert(d.querySelector('#mss-pc').textContent.includes('15'));
  console.log(code+': parsed positions, fractions, schedule and pill counts passed');w.close();
 }
 {
  const {w,d,click}=await setup();d.querySelector('[data-ms-sample=hd]').click();
  d.querySelector('#ms-varied').checked=true;
  d.querySelector('#ms-hs-0').value='06:00';d.querySelector('#ms-he-0').value='10:00';
  d.querySelector('#ms-hs-2').value='12:00';d.querySelector('#ms-he-2').value='16:00';
  d.querySelector('#ms-hs-4').value='17:00';d.querySelector('#ms-he-4').value='21:00';
  d.querySelector('#ms-varied').dispatchEvent(new w.Event('change',{bubbles:true}));click('ms-build');
  assert.equal(d.querySelectorAll('.dd-ms-days2 .dd-ms-day').length,4);
  for(const value of ['Mon; session 6:00 AM to 10:00 AM','Wed; session 12:00 PM to 4:00 PM','Fri; session 5:00 PM to 9:00 PM']){
   assert(d.querySelector('#ms-sheet').textContent.includes(value));
   assert(d.querySelector('.dd-ms-text').value.includes(value));
  }
  assert(!/NaN|undefined/.test(d.querySelector('#ms-sheet').textContent));
  d.querySelector('#ms-he-2').value='11:00';click('ms-build');
  assert(d.querySelector('#ms-out').textContent.includes('valid start and end time'));
  console.log('weekday shifts: grouped screen/print/copy schedules and invalid-session validation passed');w.close();
 }
})().catch(e=>{console.error(e);process.exit(1);});
