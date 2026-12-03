// Run after installing jsdom: npm install --no-save --package-lock=false jsdom
const {JSDOM}=require('jsdom');
const fs=require('node:fs'),assert=require('node:assert/strict');
const html=fs.readFileSync('drugs/med-scheduler.html','utf8');
const script=fs.readFileSync('assets/med-scheduler-clinician.js','utf8');
const key='wgmr-ms-clinician';
function setup(saved){
 const dom=new JSDOM(html,{url:'https://renalcarematters.com/drugs/med-scheduler',runScripts:'outside-only'});
 const w=dom.window,d=w.document;
 if(saved)w.localStorage.setItem(key,saved);
 w.eval(script);
 return {w,d,field:name=>d.getElementById('ms-'+name),input:el=>el.dispatchEvent(new w.Event('input',{bubbles:true})),change:el=>el.dispatchEvent(new w.Event('change',{bubbles:true}))};
}
const a=setup();
assert(!a.field('remember-clinician').checked);
for(const [name,value] of Object.entries({clinician:'Dr. Example',clinic:'Example Clinic',contact:'0123456789',patient:'Private patient',instructions:'Private instructions'})){
 a.field(name).value=value;a.input(a.field(name));
}
assert.equal(a.w.localStorage.getItem(key),null);
a.field('remember-clinician').checked=true;a.change(a.field('remember-clinician'));
const profile=JSON.parse(a.w.localStorage.getItem(key));
assert.deepEqual(Object.keys(profile).sort(),['clinic','clinician','contact','version']);
assert.equal(profile.clinician,'Dr. Example');
assert(!JSON.stringify(profile).includes('Private'));
a.field('clinic').value='Updated Clinic';a.input(a.field('clinic'));
const saved=a.w.localStorage.getItem(key),b=setup(saved);
assert(b.field('remember-clinician').checked);
assert.equal(b.field('clinic').value,'Updated Clinic');
assert.equal(b.field('patient').value,'');
assert.equal(b.field('instructions').value,'');
b.field('remember-clinician').checked=false;b.change(b.field('remember-clinician'));
assert.equal(b.w.localStorage.getItem(key),null);
assert.equal(b.field('clinician').value,'Dr. Example');
const c=setup(saved);let clearEvents=0;
c.field('clinician').addEventListener('input',()=>clearEvents++);
c.field('forget-clinician').click();
assert.equal(c.w.localStorage.getItem(key),null);
assert.equal(c.field('clinician').value,'');assert.equal(c.field('clinic').value,'');
assert.equal(clearEvents,1);assert(!c.field('remember-clinician').checked);
const bad=setup('{broken');assert(!bad.field('remember-clinician').checked);
const blocked=setup();
blocked.w.Storage.prototype.setItem=function(){throw new Error('Storage blocked');};
blocked.field('clinician').value='Still usable';blocked.field('remember-clinician').checked=true;blocked.change(blocked.field('remember-clinician'));
assert(!blocked.field('remember-clinician').checked);
assert.equal(blocked.field('clinician').value,'Still usable');
assert(blocked.field('clinician-storage-status').textContent.includes('could not save'));
[a,b,c,bad,blocked].forEach(x=>x.w.close());
console.log('Passed: opt-in, clinician-only storage, updates, restore, opt-out, forget, corrupt and blocked storage.');
