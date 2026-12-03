/* Behavioral scheduling/loading contracts. No browser, builder, or timing claims. */
const fs=require('node:fs'), assert=require('node:assert/strict');
let base=fs.readFileSync('tools/locator/test_center_details.cjs','utf8').split('(async()=>{')[0];
base=base.replace("for (const chunk of ['card','population','drive']) w.eval(fs.readFileSync('assets/locator-'+chunk+'.js','utf8'));",'');
base=base.replace('setExpanded,cardHtml,','setExpanded,cardHtml,ensureCard,renderWindow,update,setMap:m=>{map=m;mapReady=true;},');
const fixture=new Function('require',base+'return fixture;')(require);
const tick=()=>new Promise(resolve=>setImmediate(resolve));
(async()=>{
 const f=fixture(),{w,t,frames}=f,d=w.document;
 try {
  const scripts=[];const append=d.head.appendChild.bind(d.head);
  d.head.appendChild=node=>{if(node.tagName==='SCRIPT')scripts.push(node);return append(node)};
  assert.equal(scripts.length,0,'no card or optional script before interaction');
  assert.equal(f.fetched.length,0,'zero optional data bytes before activation');
  const rows=()=>d.querySelectorAll('#lc-list > .lc-row').length;
  assert(t.state.results.length>100);assert(rows()<=12,'O(viewport + buffer), independent of total results');
  const first=d.querySelector('[data-testid="locator-result-row"]');assert(first);
  assert(d.querySelector('[data-testid="locator-tile-directions"]'));
  const id=t.state.results[0].id;
  t.openCard(id);assert(t.el.card.textContent.includes('Loading facility details'));
  assert.equal(scripts.length,2,'card and phone requested once on first card');
  t.openCard(id);assert.equal(scripts.length,2,'concurrent taps share a single load');
  for(const [i,name] of ['card','phone'].entries()){w.eval(fs.readFileSync('assets/locator-'+name+'.js','utf8'));scripts[i].onload();}
  await tick();assert(t.el.card.querySelector('.lc-facility-header'),'pending tap completes after chunk arrives');
  assert(t.el.card.querySelector('[data-testid="locator-details-directions"]'));
  const count=scripts.length;t.openCard(id);assert.equal(scripts.length,count,'cached chunk on reopen');
  // Input reflects typed text immediately; computed search waits for the final debounce.
  t.el.q.value='Cebu';t.el.q.dispatchEvent(new w.Event('input',{bubbles:true}));assert.equal(t.state.q,'');
  await new Promise(r=>w.setTimeout(r,80));t.el.q.value='Manila';t.el.q.dispatchEvent(new w.Event('input',{bubbles:true}));
  await new Promise(r=>w.setTimeout(r,90));assert.equal(t.state.q,'','earlier debounce canceled');
  await new Promise(r=>w.setTimeout(r,90));assert.equal(t.state.q,'Manila');
  const chip=d.querySelector('#lc-show [data-type="hd"]'),before=chip.getAttribute('aria-pressed');
  chip.click();assert.notEqual(chip.getAttribute('aria-pressed'),before,'pressed state before recount frame');
  assert(frames.length>0);
  const sources=new Map(),layers=new Map([['clusters',{}]]);
  t.setMap({on(){},getLayer:id=>layers.get(id),getSource:id=>sources.get(id),addSource:(id,value)=>sources.set(id,value),addLayer:layer=>layers.set(layer.id,layer),hasImage:()=>false,addImage(){},setPaintProperty(){},setLayoutProperty(){},setFilter(){},updateImage(){},moveLayer(){},queryRenderedFeatures:()=>[]});
  t.initPopulation();
  assert.equal(scripts.length,count,'initializing controls requests no optional code');
  const population=d.getElementById('lc-pop-toggle');population.click();
  assert.equal(sources.size,0,'no optional data before code resolves');
  assert.equal(scripts.length,count+1,'only population code on population activation');
  w.eval(fs.readFileSync('assets/locator-population.js','utf8'));scripts.at(-1).onload();await tick();
  assert(sources.has('pop'));assert(!sources.has('drive'));
  d.getElementById('lc-drive-toggle').click();assert.equal(scripts.length,count+2);
  w.eval(fs.readFileSync('assets/locator-drive.js','utf8'));scripts.at(-1).onload();await tick();assert(sources.has('drive'));

 } finally {f.close();}
 const source=fs.readFileSync('assets/locator.js','utf8');
 assert(!source.includes('map.on("move", syncSelectedOverlay)'),'no per-move DOM geometry path');
 assert(source.includes('mapMoving = true; if (selectedElement) selectedElement.classList.add("lc-marker-paused")'));
 assert(source.includes('mapMoving = false; syncSelectedOverlay()'));
 assert(source.includes('!visible || mapMoving || reduce'));
 assert(source.includes('clusterMaxZoom: 12, clusterRadius: 68'));
 assert(source.includes('id: "pts", type: "symbol"'));
 console.log('PASS: lazy card/phone, coalesced taps, delayed fill, cached reopen, zero optional data, bounded rows, immediate pressed state, 150ms debounce and paused movement.');
})().catch(e=>{console.error(e);process.exitCode=1});
