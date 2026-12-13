/* Med Scheduler Medication Reminder: build a schedule in jsdom, then parse the calendar file with ical.js.
   Run: node tests/med-scheduler-reminders.cjs   (needs jsdom and ical.js: npm i jsdom ical.js) */
const {JSDOM}=require('jsdom');
const ICAL=require('ical.js');
const fs=require('node:fs');
const assert=require('node:assert/strict');
const html=fs.readFileSync('drugs/med-scheduler.html','utf8');
const REM=fs.readFileSync('assets/med-scheduler-reminders.js','utf8');
async function setup(){
 const dom=new JSDOM(html,{url:'https://renalcarematters.com/drugs/med-scheduler',runScripts:'outside-only'}),w=dom.window;
 w.HTMLElement.prototype.scrollIntoView=function(){};
 w.fetch=async url=>({ok:true,json:async()=>url.endsWith('data-v.json')?{}:JSON.parse(fs.readFileSync('.'+url,'utf8'))});
 w.eval(fs.readFileSync('drugs/drugdb.js','utf8'));w.eval(REM);
 await new Promise(r=>setTimeout(r,30));
 return {w,d:w.document,click:id=>w.document.getElementById(id).click()};
}
const START=new Date(2027,0,4,12);   /* a Monday */
function ics(w,o){const RD=w.rcmMedSchedule;const days=o.days||RD.meds.map(()=>o.len===undefined?30:o.len);
 return w.rcmMsReminders.buildIcs(RD,{start:START,now:new Date(Date.UTC(2027,0,4,1,2,3)),days,private:!!o.private});}
function checkRfc(text){
 assert(text.endsWith('\r\n'));assert(!/[^\r]\n/.test(text),'every line ends in CRLF');
 for(const line of text.split('\r\n'))assert(Buffer.byteLength(line,'utf8')<=75,'folded at 75 octets: '+line);
 const comp=new ICAL.Component(ICAL.parse(text));
 assert.equal(comp.getFirstPropertyValue('version'),'2.0');assert(comp.getFirstPropertyValue('prodid'));
 const ev=comp.getAllSubcomponents('vevent');const uids=new Set();
 for(const e of ev){const u=e.getFirstPropertyValue('uid');assert(!uids.has(u));uids.add(u);
  assert(/Z$/.test(e.getFirstProperty('dtstamp').toJSON()[3]),'DTSTAMP in UTC');
  assert(e.getFirstPropertyValue('dtstart').isDate===false);assert(e.getFirstPropertyValue('dtstart').timezone!=='Z','floating local time');
  const a=e.getFirstSubcomponent('valarm');assert(a,'every event has an alarm');assert.equal(a.getFirstPropertyValue('action'),'DISPLAY');
  assert.equal(a.getFirstPropertyValue('trigger').toSeconds(),0);
  assert(e.getFirstPropertyValue('description').includes("Reminders do not replace your prescriber's instructions."));}
 return ev;}
function occurrences(e,limit=400){const ev=new ICAL.Event(e),it=ev.iterator(),out=[];let n;while((n=it.next())&&out.length<limit)out.push(n.toJSDate());return out;}
(async()=>{
 /* 1. hemodialysis sample: weekly dialysis-day patterns, 30-day default, no patient details */
 {const {w,d}=await setup();
  d.querySelector('#ms-patient').value='Fictional Patient Zed';
  d.querySelector('[data-ms-sample=hd]').click();
  assert(d.querySelector('#ms-remind'),'panel shown after the schedule');
  assert(d.querySelector('#ms-remind').compareDocumentPosition(d.querySelector('.dd-ms-days2'))&w.Node.DOCUMENT_POSITION_PRECEDING,'panel right after the day tables');
  const r=ics(w,{});assert(!r.text.includes('Fictional'),'no patient name in the file');
  const ev=checkRfc(r.text);
  const rr=ev.filter(e=>e.getFirstPropertyValue('rrule')).map(e=>e.getFirstPropertyValue('rrule').toString());
  assert(rr.some(x=>x.includes('BYDAY=MO,WE,FR')),'dialysis-day events');assert(rr.some(x=>x.includes('BYDAY=TU,TH,SA,SU')),'non-dialysis-day events');
  assert(rr.every(x=>/UNTIL=20270202T235959(;|$)/.test(x)),'30 days: Jan 4 through Feb 2');
  const calc=ev.find(e=>e.getFirstPropertyValue('summary').includes('Calcitriol'));assert(calc,'post-HD calcitriol reminded');
  assert(calc.getFirstPropertyValue('rrule').toString().includes('BYDAY=MO,WE,FR'));
  assert(calc.getFirstPropertyValue('description').includes('after dialysis'));
  assert(!ev.some(e=>/Epoetin|Iron sucrose/i.test(e.getFirstPropertyValue('summary'))),'unit-given injections are not reminded');
  /* sevelamer TID: 3 a day x 30 days, on dialysis days too */
  const sev=ev.filter(e=>/^Take:/.test(e.getFirstPropertyValue('summary'))&&e.getFirstPropertyValue('summary').includes('Sevelamer')).reduce((a,e)=>a+occurrences(e).length,0);
  assert.equal(sev,90,'sevelamer 3 a day for 30 days');
  const refill=ev.filter(e=>/^Refill and review/.test(e.getFirstPropertyValue('summary')));
  assert.equal(refill.length,1);assert.equal(refill[0].getFirstPropertyValue('dtstart').toString().slice(0,10),'2027-01-30','3 days before Feb 2');
  assert(d.querySelector('#ms-remind-sum').textContent.includes('refill-and-review'));
  assert(d.querySelector('#ms-remind').textContent.includes('Given at the dialysis unit'));
  console.log('HD sample: RFC 5545 structure, dialysis-day weekdays, 30-day supply, refill reminder, no patient details passed');w.close();}
 /* 2. supply from the prescription: #60 BID = 30 days, #90 OD = 90 days, "for 7 days" course, dose code with # */
 {const {w,d,click}=await setup();
  d.querySelector('#dd-ix-ta').value=['Losartan 50 mg 1 tab BID #60','Atorvastatin 40 mg 1 tab OD #90','Amoxicillin 500 mg 1 cap TID for 7 days','Metformin 500 mg 1-0-1 #60'].join('\n');
  click('dd-ix-parse');click('ms-build');
  const RD=w.rcmMedSchedule,S=i=>w.rcmMsReminders.autoSupply(RD,i);
  const idx=n=>RD.meds.findIndex(m=>m.name.toLowerCase().startsWith(n));
  assert.equal(S(idx('losartan')).days,30);assert.equal(S(idx('atorvastatin')).days,90);assert.equal(S(idx('amoxicillin')).days,7);
  RD.meds.forEach((m,i)=>{if(/metformin/i.test(m.name))assert.equal(S(i).days,30,'dose code 1-0-1 with #60');});
  const inputs=[...d.querySelectorAll('[data-msr]')].map(x=>x.value);assert(inputs.includes('90')&&inputs.includes('7'),'prefilled from the prescription');
  const days=RD.meds.map((m,i)=>S(i).days);const r=ics(w,{days});const ev=checkRfc(r.text);
  const amox=ev.filter(e=>/^Take:/.test(e.getFirstPropertyValue('summary'))&&e.getFirstPropertyValue('summary').includes('Amoxicillin'));
  assert.equal(amox.reduce((a,e)=>a+occurrences(e).length,0),21,'TID for 7 days = 21 reminders');
  assert(amox.every(e=>e.getFirstPropertyValue('summary').includes('Amoxicillin 500 mg')));
  const refills=ev.filter(e=>/^Refill/.test(e.getFirstPropertyValue('summary'))).map(e=>e.getFirstPropertyValue('summary'));
  assert(!refills.some(x=>x.includes('Amoxicillin')),'short course: no refill reminder');
  assert(refills.some(x=>x.includes('Atorvastatin')));
  /* the changed-supply rows have their own end dates */
  const ends=new Set(ev.filter(e=>e.getFirstPropertyValue('rrule')).map(e=>e.getFirstPropertyValue('rrule').until&&e.getFirstPropertyValue('rrule').until.toString()));
  assert(ends.size>=3);
  console.log('Supply from the prescription: #60 BID, #90 OD, 7-day course, dose code, own end dates passed');w.close();}
 /* 3. ongoing and private titles; the panel's own choice and download */
 {const {w,d}=await setup();
  d.querySelector('[data-ms-sample=ckd]').click();
  const ong=d.querySelector('input[name=ms-remind-len][value=ongoing]');ong.checked=true;ong.dispatchEvent(new w.Event('change',{bubbles:true}));
  assert(d.querySelector('#ms-remind').textContent.includes('No end date (ongoing)'));
  const r=ics(w,{len:null,private:true});const ev=checkRfc(r.text);
  assert(ev.every(e=>!e.getFirstPropertyValue('rrule')||!e.getFirstPropertyValue('rrule').until),'ongoing: no UNTIL');
  assert(!ev.some(e=>/^Refill/.test(e.getFirstPropertyValue('summary'))),'ongoing: no refill date');
  assert(ev.every(e=>/^Medicine time/.test(e.getFirstPropertyValue('summary'))),'private titles');
  assert(ev.every(e=>e.getFirstSubcomponent('valarm').getFirstPropertyValue('description').startsWith('Medicine time')));
  assert(ev.some(e=>e.getFirstPropertyValue('description').includes('Losartan')),'names stay inside the event');
  assert(ev.every(e=>e.getFirstPropertyValue('rrule').toString().startsWith('FREQ=DAILY')),'no dialysis: every day');
  assert.equal(JSON.parse(w.localStorage.getItem('wgmr-ms-remind')).len,'ongoing');
  assert(!w.localStorage.getItem('wgmr-ms-remind').includes('Losartan'),'stores no medicines');
  console.log('Ongoing, private titles, preference storage passed');w.close();}
 /* 4. line folding and escaping with long, comma- and semicolon-laden text */
 {const {w}=await setup();
  const RD={v:1,hd:false,hdDays:[],meds:[{name:'Sodium bicarbonate',dose:'650 mg, 2 tabs; crushed',freq:'od',how:'with food',note:'Pañuelo test, ünïcödé ✓ '.repeat(8),unit:false,qty:null,sup:null,per:2,pend:false}],
   plans:[{days:[0,1,2,3,4,5,6],hd:false,b:420,post:null,t:[[[1430,'at bedtime']]]}]};
  const r=w.rcmMsReminders.buildIcs(RD,{start:START,days:[30],now:new Date()});const ev=checkRfc(r.text);
  assert.equal(ev[0].getFirstPropertyValue('summary'),'Take: Sodium bicarbonate 650 mg, 2 tabs; crushed');
  assert(ev[0].getFirstPropertyValue('description').includes('ünïcödé ✓'));
  assert.equal(ev[0].getFirstPropertyValue('dtend').toString(),'2027-01-05T00:05:00','end crosses midnight');
  console.log('Escaping, UTF-8 folding and midnight crossing passed');w.close();}
})().catch(e=>{console.error(e);process.exit(1);});
