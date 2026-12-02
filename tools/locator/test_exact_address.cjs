const assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm'),{JSDOM}=require('jsdom');
const source=fs.readFileSync('assets/locator.js','utf8'),dom=new JSDOM('<main></main>');
const c={document:dom.window.document,window:{location:{href:""}},esc:s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;'),isPrecise:c=>['facility','building'].includes(c.q),EVERY:[]};
vm.createContext(c);vm.runInContext(source.slice(source.indexOf('  function exactAddressHref'),source.indexOf('  function reportHref')),c);
for(const type of ['hd','pd','kt','yakap','gamot','assist-local']) {
 const record={n:'Center & Name',id:type+'-123',_type:type,q:'barangay',x:121,y:14};
 const root=dom.window.document.createElement('div');root.innerHTML=c.exactAddressRequest(record);
 assert.equal(root.querySelector('button').textContent,'Send your exact address');assert.equal(root.querySelector('button').dataset.exactAddress,record.id);
 assert(root.textContent.includes(type==='assist-local'?'Is this your office?':'Is this your center?'));
 c.EVERY.push(record);dom.window.document.body.appendChild(root);root.querySelector('button').click();
 const href=c.window.location.href,params=new URL(href).searchParams;
 assert.equal(href,c.exactAddressHref(record));assert.equal(new URL(href).pathname,'admin@renalcarematters.com');
 assert.equal(params.get('subject'),`Exact location: ${record.n} (${record.id})`);
 const body=params.get('body');
 for(const text of ['Full street address (building, floor or unit, street, barangay, city or municipality, province)','A Google Maps link or plus code for the entrance','The PhilHealth accreditation number','Main phone number and clinic hours (optional)','Your name and role at the '+(type==='assist-local'?'office':'center'),'We confirm every update by calling your published number before it appears on the map.']) assert(body.includes(text));
 assert(!body.replace(/\r\n/g,'').includes('\n'));
 for(const q of ['facility','building']) assert.equal(c.exactAddressRequest({...record,q}),'');
 assert.equal(c.exactAddressRequest({...record,x:null}),'');
}
console.log('PASS: exact-address DOM, all types, precision, subject/body, CRLF, office wording');dom.window.close();

// Exercise the shared tile/card renderer and the expanded dialog with real fixture data.
const fixtureCode=fs.readFileSync('tools/locator/test_patient_journeys.cjs','utf8').split('(async()=>{')[0];
const fixture=new Function('require',fixtureCode+'return fixture;')(require);
(async()=>{
const f=fixture(),t=f.t,d=f.w.document;
const approximate=t.state.results.find(c=>!['facility','building'].includes(c.q));
t.openCard(approximate.id);
assert.equal(t.el.card.querySelectorAll('[data-exact-address="'+approximate.id+'"]').length,1);
t.setExpanded(true);
assert.equal(d.getElementById('lc-expanded-dialog').querySelectorAll('[data-exact-address="'+approximate.id+'"]').length,1);
t.setExpanded(false,true);
for(const type of ['yakap','gamot','assist-local']) {
 const record={id:'optional-test',n:'Test',_type:type,_pending:true,pr:'a',q:'city_center',x:121,y:14};
 const root=d.createElement('div');root.innerHTML=t.optionalCard(record);
 assert.equal(root.querySelectorAll('[data-exact-address]').length,1);
 assert(root.querySelector('[data-detail-id] [data-exact-address]'),'request stays inside reserved hydration slot');
 record._pending=false;root.innerHTML=t.optionalCard(record);
 assert.equal(root.querySelectorAll('[data-exact-address]').length,1);
 record.q='building';root.innerHTML=t.optionalCard(record);assert.equal(root.querySelectorAll('[data-exact-address]').length,0);
}
await new Promise(resolve=>setImmediate(resolve));
f.close();
})().catch(error=>{console.error(error);process.exitCode=1});
