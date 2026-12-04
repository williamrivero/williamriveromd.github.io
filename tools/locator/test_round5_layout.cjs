/* CSS cascade and DOM contracts. Pixel bounds/CLS still require a browser. */
const assert=require('node:assert/strict'),fs=require('node:fs'),{JSDOM}=require('jsdom');
const dom=new JSDOM(fs.readFileSync('kidney-care/index.html','utf8'));
try {
 const d=dom.window.document,style=d.createElement('style');
 style.textContent=fs.readFileSync('assets/locator.css','utf8');d.head.append(style);
 function rules(list,width){return [...list].flatMap(r=>{
  if(!r.media)return r.selectorText?[r]:[];
  if(/print|prefers-reduced-motion|max-height/.test(r.media.mediaText))return [];
  // These existing workspace assertions describe landscape; portrait has overlays.
  if(/orientation:portrait/.test(r.media.mediaText))return [];
  return [...r.media.mediaText.matchAll(/(min|max)-width:\s*(\d+)px/g)].every(([,k,n])=>k==='min'?width>=+n:width<=+n)?rules(r.cssRules,width):[];
 });}
 function value(node,prop,width){let result='';for(const r of rules(style.sheet.cssRules,width))if(node.matches(r.selectorText)&&r.style.getPropertyValue(prop))result=r.style.getPropertyValue(prop);return result;}
 for(const task of ['dialysis','travel','primary','financial','transplant'])assert.equal(d.querySelectorAll(`[data-testid="locator-qs-${task}"]`).length,1);
 const workspace=d.querySelector('.lc-workspace'),app=d.querySelector('#lc-app');
 assert.equal(workspace.querySelector('.lc-hero').nextElementSibling,app);
 assert(!workspace.contains(d.querySelector('#lc-about-tool')));
 assert.match(workspace.querySelector('script').textContent,/getBoundingClientRect\(\).height/);
 const panel=d.createElement('div');panel.className='lc-expanded-dialog';app.append(panel);
 for(const width of [820,1180,1366]){
  assert.equal(value(workspace,'height',width),'calc(100dvh - var(--lc-header-height,56px))');
  assert.equal(parseFloat(value(workspace,'min-height',width)),0);
  assert.equal(value(app,'flex-grow',width),'1');
  app.classList.add('lc-card-expanded');
  assert.equal(value(app,'grid-template-areas',width),'"panel map"');
  assert.equal(value(app,'grid-template-columns',width),'clamp(520px,42vw,580px) minmax(0,1fr)');
  for(const id of ['lc-centers','lc-details'])assert.equal(value(d.getElementById(id),'visibility',width),'hidden');
  app.classList.remove('lc-card-expanded');
  assert.equal(value(d.getElementById('lc-centers'),'position',width),'static');
 }
 assert.equal(value(workspace,'display',390),'contents','phone layout is preserved');
 const chip=d.querySelector('[data-testid="locator-qs-transplant"]');
 assert.equal(value(chip,'min-height',390),'44px');
 for(const p of ['hyphens','overflow-wrap','word-break'])assert.equal(value(chip,p,390),p==='hyphens'?'none':'normal');
 assert.equal(value(d.querySelector('.lc-quick'),'align-items',390),'center');
 const src=fs.readFileSync('assets/locator.js','utf8');
 assert(src.includes('new ResizeObserver(measureSiteHeader).observe(siteHeader)'));
 assert(src.includes('if (!window.ResizeObserver) requestAnimationFrame(measureSiteHeader)'));
 console.log('PASS: Round 5 workspace bounds contracts, tablet replacement/restoration, measured header lifecycle, five stable chips and 44px targets.');
}finally{dom.window.close()}
