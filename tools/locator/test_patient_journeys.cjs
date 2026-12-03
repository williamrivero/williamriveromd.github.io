/* Behavioral DOM tests; JSDOM cannot measure rendering geometry or timing. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {JSDOM} = require('jsdom');
const source = fs.readFileSync('assets/locator.js','utf8');
const html = fs.readFileSync('kidney-care/index.html','utf8');
const core = JSON.parse(fs.readFileSync('kidney-care/data/'+fs.readdirSync('kidney-care/data').find(n=>/^fdc\..*json$/.test(n))));
const optional = Object.fromEntries(['yakap','gamot','tbdots','assist-local'].map(t=>[t,JSON.parse(fs.readFileSync(`kidney-care/data/${t}/${t}.json`))]));
function fixture(host='preview.pages.dev', storageThrows=false, saved=null, queued=null) {
 const dom = new JSDOM(html,{url:`https://${host}/kidney-care/`,runScripts:'outside-only',pretendToBeVisual:true});
 const w=dom.window; const observers=[]; const NativeObserver=w.MutationObserver; w.MutationObserver=class extends NativeObserver {constructor(fn){super(fn);observers.push(this)}}; const jobs=[]; const frames=[]; const fetched=[];
 w.matchMedia=()=>({matches:true,addEventListener(){}});
 w.requestIdleCallback=fn=>{jobs.push(fn);return jobs.length}; w.cancelIdleCallback=()=>{};
 w.requestAnimationFrame=fn=>{frames.push(fn);return frames.length}; w.cancelAnimationFrame=()=>{};
 w.fetch=async url=>{fetched.push(url); const type=['yakap','gamot','tbdots','assist-local'].find(t=>url.includes('/'+t+'/')); return {ok:true,json:async()=>type?optional[type]:{shards:[]}}};
 w.navigator.geolocation={getCurrentPosition(){throw Error('Quick start requested geolocation')}};
 if(saved) w.localStorage.setItem('rcm-locator-centers',saved);
 if(storageThrows) Object.defineProperty(w,'localStorage',{get(){throw Error('Storage denied')}});
 if (queued) {
  const template=fs.readFileSync('tools/locator/build_locator.py','utf8');
  const inline=template.match(/<script id="lc-quick-start">([\s\S]*?)<\/script>/)[1].replace(/\{\{/g,'{').replace(/\}\}/g,'}');
  w.eval(inline);
  assert.equal(fetched.length,0);
  const b=w.document.querySelector('[data-testid="locator-qs-'+queued+'"]');
  b.querySelector('span') || b.insertAdjacentHTML('beforeend','<span></span>');
  b.querySelector('span').click();
  assert.equal(w.lcQueuedJourney,queued);
  assert.equal(b.getAttribute('aria-pressed'),'true');
  assert.equal(b.getAttribute('aria-busy'),'true');
  assert.equal(fetched.length,0,'Inline activation queues without fetching optional data');
 }
 const exports='window.testLocator={openHomeLookup,closeHomeLookup,boot,state,el,setTypes,openCard,closeCard,setExpanded,cardHtml,optionalCard,cardNextSteps,saveCenter,shareCenter,paintSaved,rememberList,restoreList,paintPopulation,initPopulation,setPopulationOn:value=>popOn=value,hiddenMatches,getMemory:()=>listMemory,geographicNames,compute,paintStatus};';
 for (const chunk of ['card','population','drive']) w.eval(fs.readFileSync('assets/locator-'+chunk+'.js','utf8'));
 w.eval(source.slice(0,source.indexOf('  phoneDrawers();\n  fetch(CFG.data)'))+'  phoneDrawers();\n'+exports+'})();');
 w.testLocator.boot(structuredClone(core));
 return {dom,w,t:w.testLocator,jobs,frames,fetched,close(){observers.forEach(o=>o.disconnect());w.close()}};
}
(async()=>{
 for (const journey of ['dialysis','travel','primary','financial','transplant']) {
  const f=fixture('preview.pages.dev',false,null,journey), d=f.w.document;
  const b=d.querySelector('[data-testid="locator-qs-'+journey+'"]');
  assert.equal(f.w.lcQueuedJourney,undefined,'queue consumed');
  assert.equal(f.w.lcQuickStart,undefined,'inline listener released');
  assert.equal(b.hasAttribute('aria-busy'),false);
  assert.equal(b.getAttribute('aria-pressed'),'true');
  assert.equal(new URL(f.w.location).searchParams.get('show'),{dialysis:'hd,pd',travel:'hd',primary:'yakap,gamot,tbdots',financial:'assist-local',transplant:'kt,laboratories,blood'}[journey]);
  let clicks=0;b.addEventListener('click',()=>clicks++);b.click();assert.equal(clicks,1,'one hydrated action');
  await new Promise(resolve=>setImmediate(resolve));
  f.close();
 }
 const {w,t,dom,fetched,close,jobs}=fixture(); const d=w.document;
 t.paintStatus();while(jobs.length) jobs.shift()();assert.equal(d.querySelector('#lc-show [data-type="yakap"] .lc-show-count').textContent,"4,138 national");
 assert.equal(fetched.length,0,'No optional download before activation');
 for(const [journey,types] of Object.entries({dialysis:['hd','pd'],travel:['hd'],primary:['yakap','gamot','tbdots'],financial:['assist-local'],transplant:['kt','laboratories','blood']})) {
   const b=d.getElementById('lc-qs-'+journey);assert.equal(b.tagName,'BUTTON');
   b.click(); assert.deepEqual(Object.keys(t.state).filter(k=>['hd','pd','kt','yakap','gamot','tbdots','assist-local','laboratories','blood'].includes(k)&&t.state[k]).sort(),types.sort());
   assert.equal(b.getAttribute('aria-pressed'),'true');
   assert.deepEqual(new URL(w.location).searchParams.get('show').split(',').sort(),types.sort());
   if(journey==='dialysis') assert.equal(d.activeElement,t.el.near);
   if(journey==='travel') {assert.equal(t.el.q.placeholder,'Destination city'); assert.equal(d.activeElement,t.el.q);}
 }
 await new Promise(resolve=>setImmediate(resolve));
 t.paintStatus();
 while (jobs.length) jobs.shift()();
 for (const type of ["yakap","gamot","assist-local"]) {
  const count=d.querySelector('#lc-show [data-type="'+type+'"] .lc-show-count');
  assert.match(count.textContent,/^[\d,]+$/,type+" has a numeric count after loading");
 }
 t.setTypes(['hd'],true);
 t.el.q.value='Cebu'; t.state.q='Cebu'; t.compute();
 assert(t.state.results.length>0);
 const center=t.state.results[0]; const list=d.querySelector('.lc-scroll');
 list.scrollTop=128;t.openCard(center.id);
 assert.equal(t.getMemory().scrollTop,128); assert.equal(w.history.state.lcList.q,'Cebu');
 for(const root of [t.el.card]) {
  assert(root.querySelector('.lc-call'));assert(root.querySelector('summary.lc-directions'));
  const precedes=(a,b)=>assert(a.compareDocumentPosition(b)&w.Node.DOCUMENT_POSITION_FOLLOWING);
  const name=root.querySelector('.lc-cn'), badges=root.querySelector('.lc-badges');
  assert(badges.querySelector('.lc-service'),'header includes all service badges');
  assert.equal(root.querySelectorAll('.lc-cardtop').length,1);
  const actions=root.querySelector('.lc-panel-actions'), checklist=root.querySelector('.lc-before');
  precedes(actions,checklist);
  for(const selector of ['.lc-fa-slot','.lc-transport-card','.lc-expanded-context']) {
   const slot=root.querySelector(selector); if(slot) precedes(checklist,slot);
  }
  assert(root.querySelector('.lc-published-details').lastElementChild.textContent.includes('Report a correction'));
  precedes(root.querySelector('[data-act="share"]'),root.querySelector('[data-act="expand"]'));
  precedes(root.querySelector('[data-act="share"]'),root.querySelector('[data-act="save-primary"]'));

  assert.match(root.textContent,/Before you go/);assert.match(root.textContent,/hepatitis results/);
  assert(root.querySelector('[data-act="share"]'));assert(root.querySelector('[data-act="save-primary"]'));assert(root.querySelector('a[href^="mailto:"]'));
 }
 t.setExpanded(true); assert(d.getElementById('lc-expanded-dialog').querySelector('.lc-call'));
 const modal=d.getElementById('lc-expanded-dialog');
 modal.insertAdjacentHTML('beforeend','<details id="focus-fold"><summary>Extra details</summary><button>Hidden action</button></details>');
 const summary=modal.querySelector('#focus-fold summary'), first=modal.querySelector('button');
 first.focus();d.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',shiftKey:true,bubbles:true,cancelable:true}));assert.equal(d.activeElement,summary,'reverse Tab reaches summary, skips its hidden action');
 d.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',bubbles:true,cancelable:true}));assert.equal(d.activeElement,first,'forward Tab wraps to a real control instead of BODY');
 modal.querySelector('#focus-fold').open=true;
 first.focus();d.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',shiftKey:true,bubbles:true,cancelable:true}));assert.equal(d.activeElement,modal.querySelector('#focus-fold button'),'open fold action is reachable');
 modal.querySelector('#focus-fold').remove();

 let historyEvent=new Promise(resolve=>w.addEventListener('popstate',resolve,{once:true}));
 d.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Escape',bubbles:true}));await historyEvent;assert.equal(d.getElementById('lc-expanded-dialog'),null);assert.equal(t.state.selected,center.id);
 historyEvent=new Promise(resolve=>w.addEventListener('popstate',resolve,{once:true}));
 w.history.forward();await historyEvent;assert(d.getElementById('lc-expanded-dialog'));
 historyEvent=new Promise(resolve=>w.addEventListener('popstate',resolve,{once:true}));
 w.history.back();await historyEvent;
 historyEvent=new Promise(resolve=>w.addEventListener('popstate',resolve,{once:true}));
 w.history.back();await historyEvent;assert.equal(t.state.selected,null);
 assert.equal(list.scrollTop,128);assert.equal(t.el.q.value,'Cebu');assert.equal(t.state.hd,true);
 let shared;w.navigator.share=async value=>{shared=value}; t.shareCenter(center);await Promise.resolve();
 assert.equal(shared.title,center._name);assert.equal(new URL(shared.url).searchParams.get('c'),center.id);
 delete w.navigator.share;let copied;
 Object.defineProperty(w,'isSecureContext',{value:true});w.navigator.clipboard={writeText:async value=>{copied=value}};
 t.shareCenter(center);await Promise.resolve();assert.equal(new URL(copied).searchParams.get('c'),center.id);assert.equal(d.getElementById('lc-toast').textContent,'Link copied');
 t.saveCenter('primary',center);t.saveCenter('backup',center);
 assert.equal(d.querySelectorAll('#lc-saved a.lc-call').length,2);assert.match(w.localStorage.getItem('rcm-locator-centers'),/primary/);
 for(const type of ['yakap','gamot','tbdots','assist-local']) {
  const record={...optional[type].records[0],_type:type,_publishedAddress:optional[type].records[0].a,q:'city_center',m:optional[type].records[0].c};
  const card=d.createElement('div');card.innerHTML=t.optionalCard(record);
  assert.match(card.textContent,/Before you go/);assert.match(card.textContent,/Report a correction/);assert.match(card.textContent,/Published:/);assert(card.querySelector('[data-act="share"]'));
  if(type==='assist-local') assert.match(card.textContent,/residency/);
 }
 t.openHomeLookup();assert.equal(t.el.lookup.hidden,false);t.closeHomeLookup();assert.equal(t.el.lookup.hidden,true);assert.equal(t.el.lookup.childElementCount,0);
 for (const id of ['lc-centers','lc-details']) {
 const panel=d.getElementById(id);panel.classList.add('atl-drw');panel.classList.remove('atl-open');w.lcSyncDrawers();assert.equal(panel.inert,true);assert.equal(panel.getAttribute('aria-hidden'),'true');
 panel.classList.add('atl-open');w.lcSyncDrawers();assert.equal(panel.inert,false);
 panel.classList.remove('atl-open');w.lcSyncDrawers();assert.equal(panel.inert,true);assert.equal(panel.getAttribute('aria-hidden'),'true');
 }
 const css=fs.readFileSync('assets/locator.css','utf8');
 assert.match(css,/\.lc-quick\{[^}]*height:44px[^}]*overflow-x:auto/);
 assert.match(css,/#lc-app \.lc-show-choice\{grid-template-columns:minmax\(0,1fr\) 44px/);
 // No geometry assertions against JSDOM's zero rectangles. Browser check:
 // at 390px assert page AND each open drawer scrollWidth <= clientWidth.
 t.setPopulationOn(true);t.paintPopulation();assert.equal(d.getElementById('lc-pop-map-legend').hidden,false);
 const legend=d.getElementById('lc-pop-map-ranges').innerHTML;t.setTypes(['kt'],true);t.paintPopulation();assert.equal(d.getElementById('lc-pop-map-ranges').innerHTML,legend);
 for(const [theme,shade] of [['light',''],['dark','dim'],['dark',''],['light','epaper']]) {d.documentElement.setAttribute('data-theme',theme);d.documentElement.setAttribute('data-shade',shade);t.paintPopulation();assert.equal(d.getElementById('lc-pop-map-legend').hidden,false);assert.equal(d.querySelectorAll('#lc-pop-map-ranges i').length,5);}
 t.setPopulationOn(false);t.paintPopulation();assert.equal(d.getElementById('lc-pop-map-legend').hidden,true);
 assert(d.getElementById('lc-pop-map-legend'));assert.match(d.getElementById('lc-pop-map-legend').textContent,/People per listed HD clinic/);
 const saved=w.localStorage.getItem('rcm-locator-centers');close();
 const restored=fixture('localhost',false,saved);assert.equal(restored.w.document.querySelectorAll('#lc-saved a.lc-call').length,2);restored.close();
 const blocked=fixture('localhost',true);const c=blocked.t.state.results[0];blocked.t.saveCenter('primary',c);assert.match(blocked.w.document.getElementById('lc-saved').textContent,/Primary/);assert.match(blocked.w.document.getElementById('lc-toast').textContent,/storage is unavailable/);blocked.close();
 const publicPage=fixture('renalcarematters.com');assert.equal(publicPage.w.document.getElementById('lc-qs-financial'),null);publicPage.close();
 console.log('PASS: five journeys/URL/focus, no automatic geolocation, lazy data, card actions/checklists, history/scroll, native share/copy, saved centers with blocked storage, drawer inertness, public gating.');
})().catch(e=>{console.error(e);process.exitCode=1});
