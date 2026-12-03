/* CSS/DOM contracts supplement reg.js geometry checks; these are not device tests. */
const fs=require('node:fs'),assert=require('node:assert/strict'),{JSDOM}=require('jsdom');
const html=fs.readFileSync('kidney-care/index.html','utf8'),css=fs.readFileSync('assets/locator.css','utf8');
const dom=new JSDOM(html);const d=dom.window.document,style=d.createElement('style');style.textContent=css;d.head.append(style);d.getElementById('lc-list').innerHTML='<li class="lc-row"><button class="lc-open"><span class="lc-rn">Center name</span></button></li>';
function rules(list,w,h){return [...list].flatMap(r=>{
 if(!r.media)return r.selectorText?[r]:[];
 const m=r.media.mediaText;
 if(/print|prefers-reduced-motion/.test(m))return [];
 if(/orientation:portrait/.test(m)&&w>=h||/orientation:landscape/.test(m)&&h>=w)return [];
 if(![...m.matchAll(/(min|max)-(width|height):\s*(\d+)px/g)].every(([,side,axis,n])=>side==='min'?(axis==='width'?w:h)>=+n:(axis==='width'?w:h)<=+n))return [];
 return rules(r.cssRules,w,h);
});}
function value(selector,prop,w,h){let v='';for(const r of rules(style.sheet.cssRules,w,h))if(d.querySelector(selector).matches(r.selectorText)&&r.style.getPropertyValue(prop))v=r.style.getPropertyValue(prop);return v;}
try{
 assert.equal(value('#lc-app','--lc-portrait-column',390,844),'min(88vw,420px)');
 assert.equal(value('#lc-app','--lc-portrait-column',820,1180),'min(340px,42vw)');
 assert.equal(value('.lc-rn','-webkit-line-clamp',390,844),'2');
 assert.equal(value('.lc-hero','height',844,390),'48px');
 assert.equal(value('#lc-journey-menu','display',844,390),'block');
 assert.equal(value('#lc-journey-menu','display',390,844),'none');
 assert.equal(value('.lc-workspace','height',844,390),'calc(100dvh - var(--lc-header-height,56px))');
}finally{dom.window.close();}
assert(css.includes('-webkit-line-clamp:2'));
const base=fs.readFileSync('tools/locator/test_center_details.cjs','utf8').split('(async()=>{')[0];
const fixture=new Function('require',base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,CFG,typeMeta,typeLoads,typeErrors,')+'return fixture;')(require);
const f=fixture(),{w,t,jobs}=f;
try{
 const expected=JSON.parse(fs.readFileSync('kidney-care/data/build-counts.json')).services;
 function paint(){t.paintStatus();while(jobs.length)jobs.shift()();}
 for(const type of ['hospitals','laboratories','blood','ambulance']){const b=w.document.createElement('button');b.dataset.type=type;w.document.getElementById('lc-show').append(b);}
 paint();
 for(const type of ['yakap','gamot','tbdots','assist-local','hospitals','laboratories','blood','ambulance']){
  const node=w.document.querySelector(`[data-testid="locator-type-count-${type}"]`),total=expected[type==='assist-local'?'assistance':type].records;
  assert.equal(node.textContent,total.toLocaleString('en-US')+' national');assert.equal(node.dataset.scope,'national');
  t.typeLoads[type]=Promise.resolve();paint();assert.equal(node.textContent,'Loading…');
  t.typeErrors[type]='Failed';paint();assert.equal(node.textContent,'Retry');delete t.typeErrors[type];
  t.typeMeta[type]={};paint();assert.match(node.textContent,/^[\d,]+$/);assert.equal(node.dataset.scope,'view');
 }
 const menu=w.document.getElementById('lc-journey-menu');
 for(const journey of ['dialysis','travel','primary','financial','transplant']){
  let clicked=0;w.document.getElementById('lc-qs-'+journey).onclick=()=>clicked++;
  menu.value=journey;menu.dispatchEvent(new w.Event('change'));assert.equal(clicked,1);assert.equal(menu.value,'');
 }
 console.log('R9 phone: separate phone/tablet widths, national-to-view counts, Loading/Retry and five compact-menu actions passed');
}finally{f.close();}
