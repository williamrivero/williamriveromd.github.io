/* Display and structural regressions; no browser or data build. */
const fs=require('node:fs'),assert=require('node:assert/strict'),cp=require('node:child_process');
const base=fs.readFileSync('tools/locator/test_center_details.cjs','utf8').split('(async()=>{')[0];
const fixture=new Function('require',base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,rowHtml,displayName,licenseHtml,markerSvg,')+'return fixture;')(require);
for(const width of [390,820]) {
 const f=fixture('preview.pages.dev',false,null,width),{w,t}=f;
 try {
  const c={id:'sample',n:'SAN JUAN/san PERFECTO of DOH RHU BHS CHO PHO TB PNP II III DSWD PCSO LGU MSWDO CSWDO de ng sa at the',_type:'yakap',types:['yakap'],m:'San Juan',p:'Metro Manila'};
  const original=JSON.stringify(c),name='San Juan / San Perfecto of DOH RHU BHS CHO PHO TB PNP II III DSWD PCSO LGU MSWDO CSWDO de ng sa at the';
  assert.equal(t.displayName(c),name);assert.equal(JSON.stringify(c),original);
  const root=w.document.createElement('div');root.innerHTML=t.cardHtml(c);
  assert.equal(root.querySelector('.lc-cn').textContent,name);
  assert(root.querySelector('.lc-directions').getAttribute('aria-label').includes(name));
  root.innerHTML=t.rowHtml(c);assert.equal(root.querySelector('.lc-rn').textContent,name);
  for(const type of ['yakap','gamot','tbdots','assist-local']) {
   root.innerHTML=t.licenseHtml({...c,_type:type,types:[type]});
   assert(!root.textContent.includes('DOH license'),type);
   assert.equal(root.querySelectorAll('.lc-confirm-toggle').length,type==='assist-local'?0:1);
  }
  for(const type of ['hd','pd','kt','hospitals','laboratories','blood','ambulance']) {
   root.innerHTML=t.licenseHtml({...c,_type:type,types:[type],philhealth_accredited:false});
   assert(root.textContent.includes('DOH license: Not listed in this extract'),type);
   assert.equal(root.querySelectorAll('.lc-confirm-toggle').length,0);
   root.innerHTML=t.licenseHtml({...c,_type:type,types:[type],philhealth_accredited:false,doh_licensed:true});
   assert.equal(root.querySelectorAll('.lc-confirm-toggle').length,1);
  }
  t.el.q.value='Cebu';t.state.q='Cebu';t.setTypes(['hd']);t.openCard(t.state.results.find(c=>c.p).id);
  const panel=w.document.querySelector('.lc-expanded-dialog'),header=panel.querySelector('.lc-panel-header');
  assert.equal(header.firstElementChild,panel.querySelector('.lc-panel-close'));
  assert.equal(header.children[1],panel.querySelector('.lc-facility-header'));
  assert.equal(w.document.getElementById(panel.getAttribute('aria-labelledby')),header.querySelector('.lc-cn'));
 } finally {f.close();}
}
const css=fs.readFileSync('assets/locator.css','utf8');
assert(css.includes('.lc-panel-header{display:block;min-height:44px}'));
assert(css.includes('.lc-panel-close{position:absolute;top:4px;right:12px;min-width:44px;min-height:44px'));
assert(css.includes('.lc-panel-header>.lc-facility-header{width:100%;box-sizing:border-box;padding-right:48px}'));
// Approved v3 is now the production identity.
const js=fs.readFileSync('assets/locator.js','utf8');
assert(js.includes('var markerArtwork = '));
assert(js.includes('"icon-anchor": "bottom"'));
assert(js.includes('element:selectedElement,anchor:"bottom"'));
console.log('PASS: display names, NHFR coverage, compact close control, approved v3 marker anchors.');
