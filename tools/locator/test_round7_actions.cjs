/* No browser: exercise production URL/action builders and request behavior in JSDOM. */
const fs=require('node:fs'),assert=require('node:assert/strict');
const base=fs.readFileSync('tools/locator/test_center_details.cjs','utf8').split('(async()=>{')[0];
const fixture=new Function('require',base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,dirLinks,rowHtml,contacts,directionsChooser,panelActions,')+'return fixture;')(require);
(async()=>{
for(const storageThrows of [false,true]) {
 const f=fixture('preview.pages.dev',storageThrows),{w,t,fetched}=f,d=w.document;
 try {
 const record={id:'action-test',n:'ST. MARY & JOSÉ #2',s:'12 A/B Street',barangay:'San José',m:'City & Town',p:'Province',r:'Region',x:121.1,y:14.2,q:'building',pr:'p',t:[['First','+6321234567'],['Second','09171234567']],e:[['office@example.org',true]]};
 for(const type of ['hd','pd','kt','yakap','gamot','tbdots','assist-local','hospitals','laboratories','blood','ambulance']) {
  const c={...record,...(type==='hd'?{}:{_type:type})};
  for(const q of ['building','facility','street','barangay','city_center']) {
   c.q=q; const links=t.dirLinks(c).map(v=>new URL(v[1])),precise=['building','facility'].includes(q);
   const query='St. Mary & José #2, 12 A/B Street, San José, City & Town, Province';
   assert.equal(links[0].searchParams.get('query'),precise?'14.2,121.1':query);
   assert.equal(links[0].searchParams.get('api'),'1');assert(!links[0].searchParams.has('query_place_id'));
   assert.equal(links[1].searchParams.get('q'),'St. Mary & José #2');assert.equal(links[1].searchParams.get('address'),'12 A/B Street, San José, City & Town, Province');
   assert.equal(links[1].searchParams.get('ll'),precise?'14.2,121.1':null);
   assert.equal(links[2].origin,'https://waze.com');assert.equal(links[2].searchParams.get('navigate'),'yes');
   assert.equal(links[2].searchParams.get(precise?'ll':'q'),precise?'14.2,121.1':query);
   const root=d.createElement('div');root.innerHTML=t.panelActions(c);d.body.append(root);
   assert.equal(root.querySelectorAll('a[href^="tel:"]').length,2);assert(root.querySelector('.lc-more-numbers'));
   assert.equal(root.querySelector('a[href^="mailto:"]').getAttribute('href'),'mailto:office@example.org');
   const chooser=root.querySelector('.lc-map-choice');chooser.open=true;chooser.dispatchEvent(new w.Event('toggle'));
   assert.equal(chooser.textContent.includes('check the result before you go.'),!precise);
   const apple=chooser.querySelector('[data-map-choice="Apple Maps"]');apple.dispatchEvent(new w.MouseEvent('click',{bubbles:true,cancelable:true}));assert.equal(chooser.open,false);
   chooser.open=true;chooser.dispatchEvent(new w.Event('toggle'));if(!storageThrows)assert(apple.classList.contains('lc-map-preferred'));
   for(const control of root.querySelectorAll('button,a,summary')) assert(control.getAttribute('aria-label'),'action has accessible name');
   root.remove();
  }
  assert(t.rowHtml(c).includes('lc-marker-icon'));
 }
 for(const theme of ['light','dim','dark','epaper']) {
  d.documentElement.setAttribute('data-shade',theme);
  const root=d.createElement('div');root.innerHTML=t.cardHtml({...record,_type:'yakap',_services:['yakap','gamot','tbdots'],q:'barangay',_publishedAddress:'Published address',source_url:'https://facility.example/list',checked:'2026-12-03',doh_licensed:true,license_validity:'2026-12-31',accredited_until:'2027-12-31'});
  assert.equal(root.querySelectorAll('.lc-facility-header .lc-service').length,3);
  assert(!root.querySelector('.lc-facility-header').textContent.includes('DOH-licensed (NHFR)'), 'program-only records do not imply NHFR coverage');
  assert(root.querySelector('.lc-license').textContent.includes('December 31, 2027'));
  assert.equal(root.querySelector('.lc-precision-chip').textContent,'Barangay center');
  assert(root.querySelector('.lc-facility-header').nextElementSibling.matches('.lc-panel-actions'));
  for(const heading of ['Address','Contact','Services/programs','Before you go','Source & date','Report a correction']) assert([...root.querySelectorAll('h3')].some(h=>h.textContent.includes(heading)));
  assert(!root.textContent.includes('Hours: Not published'));assert(!root.textContent.includes('Email: Not published'));
 }
 const empty=d.createElement('div');empty.innerHTML=t.panelActions({id:'empty',n:'Empty'});
 assert(!empty.querySelector('.lc-call'));assert(!empty.querySelector('[href^="mailto:"]'));assert(!empty.querySelector('.lc-map-choice'));
 const nullPin={...record,x:null,y:null,q:'building'};assert.notEqual(new URL(t.dirLinks(nullPin)[0][1]).searchParams.get('query'),'null,null');
 assert(!new URL(t.dirLinks({...record,_type:'yakap',source_kind:'osm',q:'street'})[0][1]).searchParams.get('query').startsWith('14.2'));
 // Building controls and opening choosers never requests third-party data.
 assert.equal(fetched.length,0);
 t.openCard(t.state.results[0].id);t.setExpanded(true);
 assert(fetched.every(url=>!/(google|gstatic|googleapis|goo\.gl|maps\.app)/i.test(url)));
 assert(!/fetch\s*\([^)]*(?:google|gstatic|googleapis)/i.test(fs.readFileSync('assets/locator.js','utf8')));
 } finally {await new Promise(resolve=>setImmediate(resolve));f.close();}
}
console.log('PASS: every type, encoded map URLs, building-only coordinates, no place ID, contact menus, remembered choice/storage denial, no Google fetches.');
})().catch(e=>{console.error(e);process.exitCode=1});
