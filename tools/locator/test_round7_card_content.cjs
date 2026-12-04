/* Production rendering in JSDOM; no browser or data build. */
const fs=require('node:fs'),assert=require('node:assert/strict');
const base=fs.readFileSync('tools/locator/test_center_details.cjs','utf8').split('(async()=>{')[0];
const fixture=new Function('require',base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,rowHtml,contacts,normalizeOptional,formatAddress,directionsAddress,address,immediatePhone,')+'return fixture;')(require);
const f=fixture(),{w,t}=f;
w.eval(fs.readFileSync('assets/locator-phone.js','utf8'));
try {
 const c={id:'tb-0895',facility_id:'ph-07790',n:'SAN PERFECTO HEALTH CENTER',_type:'tbdots',m:'San Juan City',p:'Metro Manila',r:'NCR',barangay:'San Perfecto',s:'F. Blumentritt Street',q:'barangay',x:121.02,y:14.60,phone:'8807-3891'};
 const root=w.document.createElement('div');
 for (const q of ['building','facility','street','barangay','city_center']) {
  root.innerHTML=t.cardHtml({...c,q});
  const link=root.querySelector('[data-map-choice="Street View"]');
  assert.equal(!!link,['building','facility'].includes(q),'Street View precision gate: '+q);
  assert.deepEqual(Array.from(root.querySelectorAll('[data-map-choice]')).slice(0,3).map(a=>a.dataset.mapChoice),['Google Maps','Apple Maps','Waze']);
  if(link) {
   const url=new URL(link.href);
   assert.equal(url.origin,'https://www.google.com');
   assert.equal(url.searchParams.get('api'),'1');assert.equal(url.searchParams.get('map_action'),'pano');
   assert.equal(url.searchParams.get('viewpoint'),'14.6,121.02');
   assert.equal(link.target,'_blank');assert.equal(link.rel,'noopener');
   assert(link.getAttribute('aria-label').includes('nearby Street View'));
   assert(root.textContent.includes('different entrance'));
  }
  assert(!root.querySelector('iframe'));
 }
 root.innerHTML=t.cardHtml({...c,q:'building',x:null,y:null});
 assert(!root.querySelector('[data-map-choice="Street View"]'));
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
 assert.equal(t.contacts({...c,p:'Unknown',m:'Unknown',phone:'791-1234'}).unresolvedPhones[0][0],'791-1234');
 for (const [raw,expected] of [
  ['UNIT 5A, 2ND FLOOR, SM BLDG., J.P. RIZAL ST., BRGY. SAN JOSE, QUEZON CITY 1104','Unit 5A, 2nd Floor, SM Bldg., J.P. Rizal St., Brgy. San Jose, Quezon City 1104'],
  ['123 McArthur HWY., DE LA PAZ, NCR','123 McArthur Hwy., De la Paz, NCR'],
  ["O'BRIEN ROAD, PHASE III, BGC","O'Brien Road, Phase III, BGC"]
 ]) assert.equal(t.formatAddress(raw),expected);
 assert.equal(t.directionsAddress({...c,va:'BLK 4 LOT 5, BRGY. SAN PERFECTO',m:'SAN JUAN CITY',p:'METRO MANILA'}),'Blk 4 Lot 5, Brgy. San Perfecto, San Juan City, Metro Manila');
 for (const separator of [', ',' / ',' & ',' or ','\n',' | ']) {
  const value=t.contacts({...c,phone:'09171234567'+separator+'09201234567'});
  assert.equal(value.phones.length,2);assert.equal(value.phones[1][0],'+63 920 123 4567');
 }
 root.innerHTML=t.cardHtml({...c,p:'Unknown',m:'Unknown',phone:'791-1234'});
 assert(root.textContent.includes('791-1234'));assert(root.textContent.includes('Confirm dialing details with the facility'));
 assert(!root.querySelector('a.lc-call'));
 assert.equal(t.immediatePhone({...c,phone:'09171234567 / 09201234567'}),'+639171234567');
 assert.equal(t.immediatePhone({...c,phone:'02 1234567'}),'');
 const extensions=t.contacts({...c,phone:'8123-4567 ext 210; 8123-4567 ext 211'}).phones;
 assert.equal(extensions.length,2);assert(extensions[1][0].includes('local 211'));
 assert.equal(t.contacts({...c,phone:'09171234567; +63 917 123 4567'}).phones.length,1);
 const normalizer=w.normalizePhone;delete w.normalizePhone;
 assert.equal(t.immediatePhone({phone:'(032) 234-5678'}),'+63322345678');
 assert.equal(t.immediatePhone({phone:'02 1234567'}),'');
 w.normalizePhone=normalizer;
 console.log('PASS: San Perfecto contact, call, tile, more numbers, original number, precision context and About.');
} finally {f.close();}
