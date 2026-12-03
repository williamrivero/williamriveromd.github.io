/* Behavioral DOM tests; JSDOM cannot measure rendering geometry or timing. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const {JSDOM} = require('jsdom');
const source = fs.readFileSync('assets/locator.js','utf8');
const html = fs.readFileSync('kidney-care/index.html','utf8');
const core = JSON.parse(fs.readFileSync('kidney-care/data/'+fs.readdirSync('kidney-care/data').find(n=>/^fdc\..*json$/.test(n))));
const optional = Object.fromEntries(['yakap','gamot','assist-local'].map(t=>[t,JSON.parse(fs.readFileSync(`kidney-care/data/${t}/${t}.json`))]));
function fixture(host='preview.pages.dev', storageThrows=false, saved=null, width=390) {
 const dom = new JSDOM(html,{url:`https://${host}/kidney-care/`,runScripts:'outside-only',pretendToBeVisual:true});
 const w=dom.window; const observers=[]; const NativeObserver=w.MutationObserver; w.MutationObserver=class extends NativeObserver {constructor(fn){super(fn);observers.push(this)}}; const jobs=[]; const frames=[]; const fetched=[];
 w.matchMedia=()=>({matches:width<=640,addEventListener(){}});
 w.requestIdleCallback=fn=>{jobs.push(fn);return jobs.length}; w.cancelIdleCallback=()=>{};
 w.requestAnimationFrame=fn=>{frames.push(fn);return frames.length}; w.cancelAnimationFrame=()=>{};
 w.fetch=async url=>{fetched.push(url); const type=['yakap','gamot','assist-local'].find(t=>url.includes('/'+t+'/')); return {ok:true,json:async()=>type?optional[type]:{shards:[]}}};
 w.navigator.geolocation={getCurrentPosition(){throw Error('Quick start requested geolocation')}};
 if(saved) w.localStorage.setItem('rcm-locator-centers',saved);
 if(storageThrows) Object.defineProperty(w,'localStorage',{get(){throw Error('Storage denied')}});
 const exports='window.testLocator={openHomeLookup,closeHomeLookup,boot,state,el,setTypes,openCard,closeCard,setExpanded,cardHtml,optionalCard,cardNextSteps,saveCenter,shareCenter,paintSaved,rememberList,restoreList,paintPopulation,initPopulation,setPopulationOn:value=>popOn=value,hiddenMatches,getMemory:()=>listMemory,geographicNames,compute,paintStatus};';
 for (const chunk of ['card','population','drive']) w.eval(fs.readFileSync('assets/locator-'+chunk+'.js','utf8'));
 w.eval(source.slice(0,source.indexOf('  phoneDrawers();\n  fetch(CFG.data)'))+'  phoneDrawers();\n'+exports+'})();');
 w.testLocator.boot(structuredClone(core));
 return {dom,w,t:w.testLocator,jobs,frames,fetched,close(){observers.forEach(o=>o.disconnect());w.close()}};
}
(async()=>{
 for (const width of [390,820,1024,1180,1366,1440]) {
  const {w,t,close,frames,jobs}=fixture('preview.pages.dev',false,null,width); const d=w.document;
  w.innerWidth=width;
  t.el.q.value='Cebu'; t.state.q='Cebu';
  t.setTypes(['hd']);
  const center=t.state.results.find(c=>c.p);
  assert(center);
  const opener=d.querySelector('.lc-open[data-id="'+center.id+'"]');
  assert(opener); opener.focus();
  const list=t.el.list.parentElement; list.scrollTop=128;
  const filtersPanel=d.getElementById("lc-details");
  filtersPanel.scrollTop=93;
  const filterClass=filtersPanel.className;
  const filters=new URL(w.location).searchParams.get('show');
  assert(d.querySelector('[data-testid="locator-tile-details"]'));
  frames.splice(0).forEach(fn=>fn());
  d.querySelector(".site-header").getBoundingClientRect=()=>{throw Error("tap forced header layout")};
  opener.click();
  // Focus is scheduled after the panel has a paint opportunity.
  for(let phase=0;phase<3;phase++){
   frames.splice(0).forEach(fn=>fn());
   await new Promise(r=>w.setTimeout(r,5));
   jobs.splice(0).forEach(fn=>fn());
  }
  const panel=d.querySelector('[data-testid="locator-details-panel"]');
  assert(panel);assert.equal(panel.getAttribute('role'),'dialog');assert.equal(panel.getAttribute('aria-modal'),'true');
  const name=d.getElementById(panel.getAttribute('aria-labelledby'));
  assert(name.textContent);assert.equal(name.closest('.lc-panel-header').className,'lc-panel-header');
  const x=panel.querySelector('[data-testid="locator-details-close"]');
  assert.equal(x.parentElement,name.closest('.lc-panel-header'));assert.equal(d.activeElement,x);
  // Tablet regression: a closed fold's action must not become the wrap target.
  panel.insertAdjacentHTML('beforeend','<details id="focus-regression"><summary>Sources</summary><button>Hidden source action</button></details><button disabled>Unavailable</button>');
  const fold=panel.querySelector('#focus-regression');
  x.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',shiftKey:true,bubbles:true,cancelable:true}));
  assert.equal(d.activeElement,fold.querySelector('summary'),'reverse Tab reaches a real summary at '+width);
  d.activeElement.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Tab',bubbles:true,cancelable:true}));
  assert.equal(d.activeElement,x,'Tab after final summary wraps to close, never BODY at '+width);
  fold.remove();panel.lastElementChild.remove();

  for(const action of ['call','directions','share']) assert(panel.querySelector('[data-testid="locator-details-'+action+'"]'));
  assert.equal(d.getElementById('lc-centers').inert,true);
  const waitBack=()=>new Promise(resolve=>w.addEventListener('popstate',resolve,{once:true}));
  let popped=waitBack();
  d.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Escape',bubbles:true}));await popped;
  function closed() {
   assert.equal(d.querySelector('[data-testid="locator-details-panel"]'),null);
   assert.equal(d.activeElement,opener);assert.equal(t.el.q.value,'Cebu');
   assert.equal(new URL(w.location).searchParams.get('show'),filters);
   assert.equal(new URL(w.location).searchParams.get('c'),center.id);
   assert.equal(list.scrollTop,128);
   assert.equal(filtersPanel.scrollTop,93);assert.equal(filtersPanel.className,filterClass);
  }
  closed();
  d.querySelector('[data-testid="locator-tile-details"][data-id="'+center.id+'"]').click();
  assert(d.querySelector('[data-testid="locator-details-panel"]'));
  t.setExpanded(false, true);
  t.paintStatus();
  for (const count of d.querySelectorAll(".lc-show-count")) assert.notEqual(count.textContent, "—");
  assert.match(d.getElementById("lc-area").closest("label").textContent, /Only results/);
  t.setExpanded(true);popped=waitBack();w.history.back();await popped;closed();
  t.setExpanded(true);popped=waitBack();d.querySelector('[data-testid="locator-details-close"]').click();await popped;closed();
  close();
 }
 const pendingFixture=fixture();
 const pending=pendingFixture.t.optionalCard({_type:'yakap',id:'pending',n:'Test RHU',_pending:true,c:'Alcantara',p:'Cebu',r:'Region VII',pr:'a',x:123,y:10});
 assert.match(pending,/Loading details/);
 assert(!pending.includes('Email: Not published.'));
 assert(!pending.includes('Call: Not published.'));
 pendingFixture.close();
 const css=fs.readFileSync('assets/locator.css','utf8');
 assert.match(source,/--lc-header-height/);
 assert.match(css,/\.lc-workspace\{display:flex;flex-direction:column;height:calc\(100dvh - var\(--lc-header-height,56px\)\);min-height:0/);
 assert.match(css,/\.lc-panel-header\{position:sticky/);
 const page=new JSDOM(html).window.document;
 assert.equal(page.querySelector('link[rel="preload"][href*="/data/fdc."]'),null);
 page.defaultView.close();
 console.log('PASS: details panel actions, persistent header, close/Escape/Back, focus and filter/list preservation.');
})().catch(error=>{console.error(error);process.exitCode=1});
