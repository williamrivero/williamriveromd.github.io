/* Real jsdom history traversal and Atlas close handlers; no rendering browser. */
const assert=require('node:assert/strict');
const fs=require('node:fs');
let fixtureCode=fs.readFileSync('tools/locator/test_patient_journeys.cjs','utf8').split('(async()=>{')[0];
fixtureCode=fixtureCode.replace('boot,state,el,setTypes,','boot,state,el,geojson,clusterColor,update,setTestMap:value=>{map=value;mapReady=true;},setTypes,');
const fixture=new Function('require',fixtureCode+'return fixture;')(require);
const atlas=fs.readFileSync('assets/locator-drawers.js','utf8');
const css=fs.readFileSync('assets/locator.css','utf8');
const types=['hd','pd','kt','yakap','gamot','assist-local'];
const tick=w=>new Promise(resolve=>w.setTimeout(resolve,15));
// History traversal is asynchronous; wait for its observable state, not one timer tick.
async function drawerClosed(w) {
 for(let attempt=0;attempt<200;attempt++) {
  if(!w.document.querySelector('.atl-drw.atl-open') && !(w.history.state && w.history.state.lcDrawer)) return;
  await tick(w);
 }
 assert.fail('drawer/history did not close within 3 seconds');
}
(async()=>{
 for(const width of [390,768,820,1024,1180,1440]) {
  const f=fixture(),{w,t}=f,d=w.document;
  w.innerWidth=width;w.matchMedia=()=>({matches:true,addEventListener(){}});
  w.eval(atlas);d.dispatchEvent(new w.Event('DOMContentLoaded'));
  let boundsChecks=0;
  t.setTestMap({fitBounds(){},getSource:()=>null,getBounds:()=>({contains:()=>{boundsChecks++;return true;}})});
  const choices=types.map(type=>[type]).concat([['hd','yakap'],['hd','gamot'],['yakap','gamot']]);
  for(const choice of choices) for(const close of ['button','back','map','results']) for(let round=0;round<2;round++) {
   d.querySelector('#lc-tab-r').click();assert.equal(w.history.state.lcDrawer,true);
   const queuedBefore=f.frames.length;
   if(choice.length===1) d.querySelector(`#lc-show [data-type="${choice[0]}"]`).parentElement.querySelector('.lc-linkbtn').click();
   else {
    t.setTypes([choice[0]],true);
    for(const type of choice.slice(1)) d.querySelector(`#lc-show [data-type="${type}"]`).click();
   }
   if(f.frames.length>queuedBefore) f.frames.pop()();
   await tick(w);
   while(f.jobs.length) f.jobs.shift()();
   await tick(w);
   while(f.jobs.length) f.jobs.shift()();
   t.paintStatus();
   while(f.jobs.length) f.jobs.shift()();
   const before={count:d.getElementById('lc-count').textContent,list:d.getElementById('lc-list').innerHTML,features:JSON.stringify(t.geojson()),ids:t.state.results.map(c=>c.id).join(',')};
   assert(t.state.results.length>0,choice+' has results');
   const scroll=d.querySelector('.lc-scroll');scroll.scrollTop=64;t.rememberList();scroll.scrollTop=128;
   if(close==='results') d.getElementById('lc-apply').click();
   else if(close==='back') w.history.back();
   else if(close==='map') w.dispatchEvent(new w.CustomEvent('lc:close-drawers'));
   else d.querySelector('.atl-x').click();
   await drawerClosed(w);assert.equal(scroll.scrollTop,128,'drawer close preserves live list position');
   scroll.scrollTop=0;t.update({keepMap:true});t.paintStatus();
   assert.deepEqual(types.filter(type=>t.state[type]).sort(),choice.slice().sort(),`${width}/${close}/${round}`);
   assert.deepEqual(new URL(w.location).searchParams.get('show').split(',').sort(),choice.slice().sort());
   assert.equal(d.getElementById('lc-count').textContent,before.count);
   assert.equal(d.getElementById('lc-list').innerHTML,before.list);
   assert.equal(t.state.results.map(c=>c.id).join(','),before.ids);
   assert.equal(JSON.stringify(t.geojson()),before.features,'source survives close/recount');
   for(const feature of t.geojson().features) assert(choice.includes('assist-local') || choice.includes(feature.properties.markerType),'cluster input contains active types only');
   assert(!d.getElementById('lc-details').classList.contains('atl-open'));
   for(const c of t.state.results) assert(c._services.some(type=>choice.includes(type)));
  }
  assert(boundsChecks>0,'viewport recount checks current records against map bounds');
  t.state.q='Cebu';t.el.q.value='Cebu';t.update({keepMap:true});
  d.querySelector('#lc-tab-r').click();w.history.back();await drawerClosed(w);
  assert.equal(t.state.q,'Cebu');assert.equal(t.el.q.value,'Cebu');
  t.state.q='';t.el.q.value='';
  // Cached optional services remain selected after another close.
  d.querySelector('#lc-tab-r').click();t.setTypes(['yakap','gamot'],true);
  w.dispatchEvent(new w.CustomEvent('lc:close-drawers'));await drawerClosed(w);
  assert.equal(t.state.yakap,true);assert.equal(t.state.gamot,true);
  // Explicit non-UI history entries still restore filter navigation.
  w.history.replaceState({},'', '?show=yakap,gamot');
  w.history.pushState({},'', '?show=hd');
  let traversal=new Promise(resolve=>w.addEventListener('popstate',resolve,{once:true}));
  w.history.back();await traversal;
  assert.equal(t.state.yakap,true);assert.equal(t.state.gamot,true);
  traversal=new Promise(resolve=>w.addEventListener('popstate',resolve,{once:true}));
  w.history.forward();await traversal;assert.equal(t.state.hd,true);assert.equal(t.state.yakap,false);
  assert.equal(d.querySelector('#lc-about-tool').open,false);
  assert(d.querySelector('#lc-about-tool .lc-about'));
  assert.equal(d.querySelector('.atl-x').parentElement.id,'lc-app');
  assert.equal(d.querySelector('.atl-scrim').parentElement.id,'lc-app');
  assert.match(JSON.stringify(t.clusterColor()),/#E0AC00/);
  t.setTypes(['yakap','gamot'],true);
  d.getElementById('lc-clear').click();
  assert.deepEqual(types.filter(type=>t.state[type]),['hd','pd','kt'],'Reset restores default services');
  assert.equal(t.state.q,'','Reset clears search');
  f.close();
  // Close while both optional fetches are pending, then finish them out of order.
  const delayed=fixture(),dw=delayed.w,dt=delayed.t;
  dw.matchMedia=()=>({matches:true,addEventListener(){}});dw.eval(atlas);
  dw.document.dispatchEvent(new dw.Event('DOMContentLoaded'));
  const fetchNow=dw.fetch,pending=[];
  dw.fetch=url=>new Promise(resolve=>pending.push(()=>fetchNow(url).then(resolve)));
  dw.document.querySelector('#lc-tab-r').click();dt.setTypes(['yakap','gamot'],true);
  dw.dispatchEvent(new dw.CustomEvent('lc:close-drawers'));await tick(dw);
  assert.equal(pending.length,2);pending.reverse().forEach(finish=>finish());await tick(dw);
  dt.update({keepMap:true});assert.equal(dt.state.yakap,true);assert.equal(dt.state.gamot,true);
  assert(dt.state.results.length>0);assert(dt.state.results.every(c=>c._services.some(type=>['yakap','gamot'].includes(type))));
  assert.equal(new URL(dw.location).searchParams.get('show'),'yakap,gamot');delayed.close();
 }
 assert.match(css,/#lc-app #lc-show\{grid-template-columns:repeat\(2,minmax\(0,1fr\)\)\}/);
 assert.match(css,/#lc-centers,#lc-details\{position:absolute!important;top:0!important;bottom:0!important;height:100%!important/);
 assert.match(css,/height:calc\(100vh - 56px - var\(--lc-hero-height\)\);height:calc\(100dvh - 56px - var\(--lc-hero-height\)\)/);
 assert.match(css,/-webkit-fill-available/);
 console.log('PASS: all six widths; every Only and HD+YAKAP/HD+GAMOT/YAKAP+GAMOT; repeated button, Back, map closes; results/count/URL/source; explicit history; prepaint CSS contracts.');
})().catch(error=>{console.error(error);process.exitCode=1});
