/* Fixed-interval doses (Jan 1 2027): every 12, 8 or 6 hours keeps that spacing on screen, in the copied text, on the printed
   sheet and in the reminders, overnight and across dialysis days; what cannot be met is flagged, never moved silently.
   Also: reminders for doses after dialysis count dialysis days, not calendar days.
   Run: node tests/med-scheduler-intervals.cjs   (needs jsdom and ical.js) */
const {JSDOM}=require('jsdom');const ICAL=require('ical.js');const fs=require('node:fs');const assert=require('node:assert/strict');
const html=fs.readFileSync('drugs/med-scheduler.html','utf8');
async function setup(){const dom=new JSDOM(html,{url:'https://renalcarematters.com/drugs/med-scheduler',runScripts:'outside-only'}),w=dom.window;
 w.HTMLElement.prototype.scrollIntoView=function(){};w.fetch=async url=>({ok:true,json:async()=>url.endsWith('data-v.json')?{}:JSON.parse(fs.readFileSync('.'+url,'utf8'))});
 w.eval(fs.readFileSync('drugs/drugdb.js','utf8'));w.eval(fs.readFileSync('assets/med-scheduler-reminders.js','utf8'));await new Promise(r=>setTimeout(r,30));
 const d=w.document;return {w,d,build(rx,hd){if(hd){d.querySelector('input[name=ms-dx][value=hd]').checked=true;d.querySelectorAll('[data-hdday]').forEach(x=>x.checked=hd.days.includes(+x.value));d.querySelector('#ms-hs').value=hd.hs;d.querySelector('#ms-he').value=hd.he;d.querySelector('#ms-hold').checked=hd.hold!==false;}
  d.querySelector('#dd-ix-ta').value=rx;d.querySelector('#dd-ix-parse').click();d.querySelector('#ms-build').click();return w.rcmMedSchedule;}};}
const mod=t=>((t%1440)+1440)%1440;
function evenly(RD,k,step){const all=RD.plans.map(p=>p.t[k].map(x=>mod(x[0])).sort((a,b)=>a-b));
 all.forEach(ts=>{assert.equal(ts.length,1440/step);ts.forEach((t,i)=>assert.equal(mod(ts[(i+1)%ts.length]-t),step%1440,'spacing, overnight included: '+ts));assert.deepEqual(ts,all[0],'same clock times every day of the week');});}
function occ(r,name,days){const c=new ICAL.Component(ICAL.parse(r.text)),out=[];c.getAllSubcomponents('vevent').filter(e=>new RegExp('^Take:.*'+name).test(e.getFirstPropertyValue('summary'))).forEach(e=>{const it=new ICAL.Event(e).iterator();let n,i=0;while((n=it.next())&&i++<(days||60))out.push(n.toJSDate());});return out.sort((a,b)=>a-b);}
(async()=>{
 for(const [line,step] of [['Every 12 hours',720],['every 12 hrs',720],['q12h',720],['q 12 hours',720],['every twelve hours',720],['12-hourly',720],['kada 12 oras',720],['Every 8 hours',480],['q8',480],['every 6 hours',360]]){
  const {w,d,build}=await setup();const RD=build('Amoxicillin 500 mg 1 cap '+line);assert.equal(RD.meds[0].freq,'q'+step/60,line+' read as '+RD.meds[0].freq);evenly(RD,0,step);
  const text=d.querySelector('.dd-ms-text').value,sheet=d.querySelector('#ms-sheet').textContent,screen=d.querySelector('.dd-ms-days2').textContent;
  RD.plans[0].t[0].forEach(x=>{const t=mod(x[0]),h=Math.floor(t/60),s=(h%12||12)+':'+String(t%60).padStart(2,'0')+' '+(h<12?'AM':'PM');[text,sheet,screen].forEach(z=>assert(z.includes(s),line+' '+s+' printed'));});
  const r=w.rcmMsReminders.buildIcs(RD,{start:new Date(2027,0,4,12),days:[7]}),o=occ(r,'Amoxicillin');assert.equal(o.length,7*1440/step);for(let i=1;i<o.length;i++)assert.equal((o[i]-o[i-1])/6e4,step,'reminders keep the spacing overnight');w.close();}
 console.log('Every 12, 8 and 6 hours: wording, screen, copied text, printed sheet and reminders passed');
 {const {w,d,build}=await setup();d.querySelector('#ms-out').textContent='';const RD=build('Amoxicillin 500 mg 1 cap every 4 hours');assert(!RD,'no schedule for an interval the tool cannot place');assert(/marked in step 3/.test(d.querySelector('#ms-out').textContent));assert(d.querySelector('#ms-list').textContent.includes('every 4 hours'));w.close();}
 for(const rx of ['Metformin 500 mg 1 tab every 12 hours','Levothyroxine 50 mcg 1 tab every 12 hours before breakfast']){const {w,build}=await setup();evenly(build(rx),0,720);w.close();}
 {const HD={days:[0,2,4],hs:'06:00',he:'10:00'},{w,d,build}=await setup();const RD=build('Carvedilol 6.25 mg 1 tab every 12 hours\nAmoxicillin 500 mg 1 cap q12h\nAmoxicillin 500 mg 1 cap every 8 hours',HD);
  evenly(RD,0,720);evenly(RD,1,720);evenly(RD,2,480);
  w.close();}
 {const HD={days:[0,2,4],hs:'11:00',he:'15:00'},{w,d,build}=await setup();const RD=build('Carvedilol 6.25 mg 1 tab every 6 hours',HD);evenly(RD,0,360);
  assert(d.querySelector('.dd-ms-ivwarn'),'a dose due in the hold window or session is flagged');assert(/CLINICIAN REVIEW: Carvedilol every 6 hours/.test(d.querySelector('.dd-ms-text').value));assert(/fixed-interval/.test(d.querySelector('#ms-sheet').textContent));w.close();}
 console.log('Unsupported intervals and dialysis conflicts: flagged before export, times never moved silently');
 /* finding 11: start Saturday Jan 2 2027, dialysis Mon-Wed-Fri */
 const HD={days:[0,2,4],hs:'06:00',he:'10:00'},iso=x=>x.getFullYear()+'-'+(x.getMonth()+1)+'-'+x.getDate();
 for(const [q,want] of [[2,['2027-1-4','2027-1-6']],[1,['2027-1-4']],[3,['2027-1-4','2027-1-6','2027-1-8']]]){const {w,build}=await setup();const RD=build('Calcitriol 0.25 mcg 1 cap post-HD #'+q,HD),start=new Date(2027,0,2,12);
  const a=w.rcmMsReminders.autoSupply(RD,0,start),r=w.rcmMsReminders.buildIcs(RD,{start,days:[a.days]});assert.deepEqual(occ(r,'Calcitriol').map(iso),want,'#'+q+' post-HD from Saturday');w.close();}
 {const {w,d,build}=await setup();const RD=build('Calcitriol 0.25 mcg 1 cap post-HD #1',HD);const s=d.querySelector('#ms-remind-start');s.value='2027-01-02';s.dispatchEvent(new w.Event('change',{bubbles:true}));
  assert.equal(d.querySelector('[data-msr="0"]').value,'3','the panel counts to Monday');assert(!d.querySelector('#ms-remind-dl').disabled);
  const i=d.querySelector('[data-msr="0"]');i.value='1';i.dispatchEvent(new w.Event('input',{bubbles:true}));assert(d.querySelector('#ms-remind-dl').disabled,'no download when no dose falls in the chosen days');assert(/no dose day/i.test(d.querySelector('#ms-remind-sum').textContent));w.close();}
 {const {w,build}=await setup();const RD=build('Losartan 50 mg 1 tab BID #60',null);assert.equal(w.rcmMsReminders.autoSupply(RD,0,new Date(2027,0,2,12)).days,30);w.close();}
 console.log('Doses after dialysis: eligible days counted from the start date; an empty calendar is never offered');
 /* finding 13: insulin product and concentration */
 for(const [line,prod,conc] of [['Lantus 20 units HS','Lantus',''],['Toujeo 20 units HS','Toujeo',''],['Lantus XR 20 units HS','Lantus XR',''],['Toujeo U-300 20 units HS','Toujeo','300'],['Insulin glargine 100 units/mL 20 units HS','','100']]){
  const {w,d,build}=await setup();const RD0=build(line);assert.equal(d.querySelector('[data-k=prod]').value,prod,line);assert.equal(d.querySelector('[data-k=conc]').value,conc,line);assert(/20 units/.test(d.querySelector('[data-k=dose]').value),line+' dose');
  const set=(k,v)=>{const e=d.querySelector('[data-k='+k+']');e.value=v;e.dispatchEvent(new w.Event('input',{bubbles:true}));e.dispatchEvent(new w.Event('change',{bubbles:true}));};
  if(!(prod&&conc)){assert(!RD0,line+' is not scheduled before confirmation');assert(/not interchangeable/.test(d.querySelector('#ms-out').textContent));}
  if(/Toujeo|XR/.test(prod)){set('conc','100');d.querySelector('#ms-build').click();assert(!w.rcmMedSchedule||RD0);assert(/is 300 units\/mL, not 100/.test(d.querySelector('#ms-out').textContent),line+' mismatch is stopped');}
  if(!prod)set('prod','Basaglar KwikPen');set('conc',/Toujeo|XR/.test(prod)?'300':'100');d.querySelector('#ms-build').click();
  const want=/Toujeo|XR/.test(prod)?'300 units/mL':'100 units/mL';assert(w.rcmMedSchedule.meds[0].name.includes(want));assert(d.querySelector('.dd-ms-text').value.includes(want));assert(d.querySelector('#ms-sheet').textContent.includes(want));w.close();}
 console.log('Insulin: product and concentration confirmed before scheduling and printed on every output');
})().catch(e=>{console.error(e);process.exit(1);});
