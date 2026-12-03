/* Production rendering in JSDOM; no browser or data build. */
const fs=require('node:fs'),assert=require('node:assert/strict');
const base=fs.readFileSync('tools/locator/test_center_details.cjs','utf8').split('(async()=>{')[0];
const fixture=new Function('require',base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,rowHtml,contacts,normalizeOptional,')+'return fixture;')(require);
const f=fixture(),{w,t}=f;
w.eval(fs.readFileSync('assets/locator-phone.js','utf8'));
try {
 const c={id:'tb-0895',facility_id:'ph-07790',n:'SAN PERFECTO HEALTH CENTER',_type:'tbdots',m:'San Juan City',p:'Metro Manila',r:'NCR',barangay:'San Perfecto',s:'F. Blumentritt Street',q:'barangay',x:121.02,y:14.60,phone:'8807-3891'};
 const root=w.document.createElement('div');
 const published=JSON.parse(fs.readFileSync('kidney-care/data/tbdots/tbdots.json')).records.find(v=>v.id==='tb-0895');
 assert.equal(published.facility_id,'ph-07790');
 root.innerHTML=t.cardHtml(t.normalizeOptional({...published},'tbdots'));
 assert(root.textContent.includes('+63 2 8807 3891'));assert.equal(root.querySelector('.lc-call').getAttribute('href'),'tel:+63288073891');
 root.innerHTML=t.cardHtml(c);
 assert(root.textContent.includes('Shown at the center of Barangay San Perfecto.'));
 assert(root.querySelector('.lc-approx-explanation').hidden);
 assert.equal(root.querySelector('[data-act="approx-info"]').getAttribute('aria-expanded'),'false');
 assert.equal(root.querySelector('[data-act="approx-info"]').getAttribute('aria-controls'),root.querySelector('.lc-approx-explanation').id);
 assert(root.textContent.includes('+63 2 8807 3891'));assert(root.textContent.includes('Published: 8807-3891'));
 assert.equal(root.querySelector('.lc-call').getAttribute('href'),'tel:+63288073891');
 assert(t.rowHtml(c).includes('tel:+63288073891'));
 root.innerHTML=t.cardHtml({...c,phone:'8807-3891; 8123-4567'});
 assert(root.querySelector('.lc-more-numbers').textContent.includes('+63 2 8123 4567'));
 assert.equal(root.querySelectorAll('.lc-more-numbers a')[1].getAttribute('href'),'tel:+63281234567');
 for(const [q,phrase] of [['street',"On F. Blumentritt Street; the exact building isn't marked."],['city_center',"Shown at the center of San Juan City; the exact location isn't published yet."]]) {
  root.innerHTML=t.cardHtml({...c,q});assert(root.textContent.includes(phrase));
 }
 for(const change of [{q:'building'},{x:null,y:null}]) {root.innerHTML=t.cardHtml({...c,...change});assert(!root.querySelector('.lc-approx-explanation'));}
 for(const value of ['8123-4567 loc. 210','8123-4567 local 210','8123-4567 ext 210','8123-4567 x 210','8123-4567 local 210/211']) {
  const phone=t.contacts({...c,phone:value}).phones;assert.equal(phone.length,1);assert.equal(phone[0][1],'+63281234567');assert(phone[0][0].includes(value.endsWith('211')?'locals 210, 211':'local 210'));
 }
 assert(w.document.querySelector('#lc-approx-about').textContent.includes('Why some pins are approximate'));
 assert.equal(t.contacts({...c,p:'Unknown',m:'Unknown',phone:'791-1234'}).phones[0][0],'791-1234');
 console.log('PASS: San Perfecto contact, call, tile, more numbers, original number, precision context and About.');
} finally {f.close();}
