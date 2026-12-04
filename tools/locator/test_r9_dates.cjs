/* Inspect rendered text, including closed disclosures; machine attributes are allowed. */
const fs=require('node:fs'),assert=require('node:assert/strict');
const {JSDOM}=require('jsdom');
const base=fs.readFileSync('tools/locator/test_center_details.cjs','utf8').split('(async()=>{')[0];
const fixture=new Function('require',base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,formatDate,')+'return fixture;')(require);
const f=fixture(),{w,t}=f;
const check=node=>{const copy=node.cloneNode(true);copy.querySelectorAll('script,style').forEach(e=>e.remove());assert(!/\d{4}-\d{2}-\d{2}/.test(copy.textContent),copy.textContent.match(/.{0,60}\d{4}-\d{2}-\d{2}.{0,60}/)?.[0]);};
try {
 assert.equal(t.formatDate('2026-12-03'),'December 3, 2026');
 assert.equal(t.formatDate('2026-01-01T00:00:00Z'),'January 1, 2026');
 check(new JSDOM(fs.readFileSync('kidney-care/index.html','utf8')).window.document.body);
 for(const type of ['hd','pd','kt','yakap','gamot','tbdots','hospitals','laboratories','blood','ambulance','assist-local']) {
  const c=t.state.results.find(c=>type==='hd'&&!c._type&&!c.z)||t.state.results[0];
  const record={...c,id:'date-'+type,_type:type==='hd'?undefined:type,checked:'2026-12-03',source_date:'2026-09-30',license_validity:'2026-12-31',_meta:{published:'2026-09-30',extracted:'2026-12-03'}};
  const box=w.document.createElement('div');box.innerHTML=t.optionalCard(record);check(box);
 }
 console.log('R9 dates: static HTML, all card types, disclosures and UTC-safe long dates passed');
}finally{f.close();}
