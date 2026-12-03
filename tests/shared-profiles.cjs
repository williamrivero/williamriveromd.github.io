// npm install --no-save --package-lock=false jsdom
const {JSDOM}=require('jsdom'),fs=require('node:fs'),assert=require('node:assert/strict');
const patient=fs.readFileSync('assets/patient-profile.js','utf8'),handout=fs.readFileSync('assets/handout-prepare.js','utf8');
const clinicianKey='wgmr-ms-clinician',patientKey='rcm-patient-profile';
const clinician={version:1,clinician:'Dr. Fictional',clinic:'Test Clinic',contact:'0123456789'};
function dom(html,url,storage={}){
 const d=new JSDOM(html,{url,runScripts:'outside-only'});for(const [k,v]of Object.entries(storage))d.window.localStorage.setItem(k,typeof v==='string'?v:JSON.stringify(v));return d;
}
function input(w,id,value){const e=w.document.getElementById(id);e.value=value;e.dispatchEvent(new w.Event('input',{bubbles:true}));}
function check(w,id,value){const e=w.document.getElementById(id);e.checked=value;e.dispatchEvent(new w.Event('change',{bubbles:true}));}
function prepare(storage={}){
 const d=dom(fs.readFileSync('downloads/prepare.html','utf8'),'https://renalcarematters.com/downloads/prepare?h=test',storage);
 const config=d.window.document.getElementById('hp-config');const c=JSON.parse(config.textContent);c.handouts.test={t:'Fictional handout',pdf:'/fake.pdf',lang:['en']};config.textContent=JSON.stringify(c);
 d.window.eval(handout);return d;
}
(async()=>{
 const a=dom(fs.readFileSync('drugs/med-scheduler.html','utf8'),'https://renalcarematters.com/drugs/med-scheduler');a.window.eval(patient);
 input(a.window,'ms-patient','Fictional Patient A');input(a.window,'ms-dob','1980-02-01');input(a.window,'ms-patient-id','TEST-A');input(a.window,'ms-sex','female');input(a.window,'ms-instructions','DO NOT STORE');
 assert.equal(a.window.localStorage.getItem(patientKey),null);
 check(a.window,'rcm-remember-patient',true);
 const profile=JSON.parse(a.window.localStorage.getItem(patientKey));assert.equal(profile.name,'Fictional Patient A');assert.equal(profile.sex,'female');assert(!JSON.stringify(profile).includes('DO NOT STORE'));
 const b=prepare({[patientKey]:profile,[clinicianKey]:clinician});b.window.eval(patient);
 assert.equal(b.window.document.getElementById('hp-n-patient').value,profile.name);
 assert.equal(b.window.__hp.S.notes.patient,profile.name);
 assert.equal(b.window.document.getElementById('hp-n-clin').value,clinician.clinician);
 input(b.window,'hp-n-clinic','Updated Test Clinic');
 assert.equal(JSON.parse(b.window.localStorage.getItem(clinicianKey)).contact,clinician.contact);
 input(b.window,'hp-n-patient','Fictional Patient B');
 const switched=JSON.parse(b.window.localStorage.getItem(patientKey));assert.equal(switched.dob,'');assert.equal(switched.patientId,'');assert.equal(switched.sex,'');
 check(b.window,'rcm-remember-patient',false);assert.equal(b.window.localStorage.getItem(patientKey),null);assert(b.window.localStorage.getItem(clinicianKey));
 check(b.window,'hp-remember',false);assert.equal(b.window.localStorage.getItem(clinicianKey),null);
 const migrated=prepare({'rcm-hp-remember':'1','rcm-hp-clinician':{clin:'Legacy clinician',clinic:'Legacy clinic'}});
 assert.equal(JSON.parse(migrated.window.localStorage.getItem(clinicianKey)).clinician,'Legacy clinician');assert.equal(migrated.window.localStorage.getItem('rcm-hp-clinician'),null);
 const conflict=prepare({[patientKey]:profile});input(conflict.window,'hp-n-patient','Existing different patient');conflict.window.eval(patient);assert.equal(conflict.window.document.getElementById('hp-n-patient').value,'Existing different patient');assert(!conflict.window.document.getElementById('rcm-remember-patient').checked);
 const calc=dom('<main class="calc-wrap"><input id="test-age" type="number" min="0" max="120"><select id="test-sex"><option value=""></option><option value="F">Female</option><option value="M">Male</option></select><input id="test-scr"></main>','https://renalcarematters.com/guides/calc-test',{[patientKey]:profile,'wgmr-rx-patient':{age:'20',sex:'M',scrMgdl:'1.9'}});
 calc.window.eval(fs.readFileSync('assets/calc-handoff.js','utf8'));calc.window.eval(patient);
 assert.equal(calc.window.document.getElementById('test-sex').value,'F');assert.notEqual(calc.window.document.getElementById('test-age').value,'20');assert.equal(calc.window.document.getElementById('test-scr').value,'1.9');
 const before=calc.window.localStorage.getItem(patientKey);calc.window.__rcmSampleActive=true;input(calc.window,'test-age','99');assert.equal(calc.window.localStorage.getItem(patientKey),before);
 calc.window.__rcmSampleActive=false;input(calc.window,'test-age','42');const changed=JSON.parse(calc.window.localStorage.getItem(patientKey));assert.equal(changed.age,'42');assert.equal(changed.dob,'');assert.equal(changed.scrMgdl,undefined);
 calc.window.document.getElementById('rcm-forget-patient').click();assert.equal(calc.window.localStorage.getItem(patientKey),null);assert.equal(JSON.parse(calc.window.localStorage.getItem('wgmr-rx-patient')).scrMgdl,'1.9');
 await new Promise(r=>setTimeout(r,10));[a,b,migrated,conflict,calc].forEach(d=>d.window.close());
 console.log('Passed: opt-in only; scheduler to handout; clinician contact preservation; patient switching; opt-out; legacy migration; existing patient protection; calculator demographics and separate labs; sample exclusion.');
})().catch(e=>{console.error(e);process.exit(1);});
