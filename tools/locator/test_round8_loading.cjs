/* Real startup request graph, without a browser or generated-page mutation. */
const fs=require('node:fs'),assert=require('node:assert/strict'),{JSDOM,VirtualConsole}=require('jsdom');
const source=fs.readFileSync('assets/locator.js','utf8');
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const manifest=read('kidney-care/data/kidney-lazy-manifest.json');
const flush=async()=>{for(let i=0;i<15;i++)await new Promise(setImmediate)};
async function fixture(query=''){
 const messages=[],vc=new VirtualConsole();for(const name of ['error','warn','jsdomError'])vc.on(name,e=>messages.push(e));
 const dom=new JSDOM(fs.readFileSync('kidney-care/index.html','utf8'),{url:'https://renalcarematters.com/kidney-care/'+query,runScripts:'outside-only',pretendToBeVisual:true,virtualConsole:vc});
 const w=dom.window,requests=[],idle=[],frames=[];
 w.matchMedia=()=>({matches:true,addEventListener(){}});
 w.requestAnimationFrame=fn=>{frames.push(fn);return frames.length};w.cancelAnimationFrame=()=>{};
 w.requestIdleCallback=(fn,options)=>{idle.push({fn,options});return idle.length};w.cancelIdleCallback=()=>{};
 w.fetch=async url=>{requests.push(url);return {ok:true,json:async()=>read('.'+url)}};
 for(const chunk of ['card','phone'])w.eval(fs.readFileSync('assets/locator-'+chunk+'.js','utf8'));
 w.eval(source.replace('  CFG.data = CFG.counts', '  window.testLocator={state,el,setTypes,loadIndexes,openCard,geojson,idleJobs,getAll:()=>EVERY};\n  CFG.data = CFG.counts'));
 await flush();
 const work=async()=>{for(let round=0;round<3000;round++){
  const keys=Object.keys(w.testLocator.idleJobs).filter(k=>k.startsWith('chunk-')||k==='update-list');
  if(!keys.length)break;
  for(const key of keys){const job=idle[w.testLocator.idleJobs[key]-1];if(job)job.fn();}
  await flush();
 }};
 await work();return {work,w,d:w.document,t:w.testLocator,requests,idle,frames,messages,close:()=>w.close()};
}
(async()=>{
 let f=await fixture('?show=');
 try{
  assert.deepEqual(f.requests,['/kidney-care/data/build-counts.json'],'no enabled types: counts are the only startup data');
  f.t.setTypes(['pd'],true);await flush();await f.work();assert(f.t.state.results.length>0);
  assert(f.requests.includes('/kidney-care/data/'+manifest.layers.pd.file));assert(!f.requests.some(u=>/kidney-hd|kidney-kt/.test(u)));
 }finally{f.close()}
 f=await fixture();
 try{
  assert.deepEqual(f.requests,['/kidney-care/data/build-counts.json','/kidney-care/data/kidney-lazy-manifest.json','/kidney-care/data/'+manifest.layers.pd.file],'counts plus smallest default layer only before idle');
  assert(f.t.state.results.length>0);assert(f.t.geojson().features.length>0,'first payload supplies map and list');
  assert(!f.requests.some(u=>/fdc\.|nhfr-counts|index.json/.test(u)));
  const c=f.t.state.results[0];f.t.openCard(c.id);await flush();
  assert(f.d.querySelector('.lc-facility-header'),'kidney details preserved in lazy card payload');
  assert(!f.requests.some(u=>/kidney-hd/.test(u)),'card opening does not load unrelated HD');
  f.t.setTypes(['hd'],true);await flush();assert(f.requests.includes('/kidney-care/data/'+manifest.layers.hd.file));
  f.t.setTypes(['kt'],true);await flush();assert(f.requests.includes('/kidney-care/data/'+manifest.layers.kt.file));
  f.t.setTypes(['hospitals'],true);await flush();f.t.state.q='Cebu';await f.t.loadIndexes();await flush();
  assert(f.requests.some(u=>u.includes('/hospitals/hospitals-index.json')));
  assert(!f.requests.some(u=>/\/(yakap|gamot|financial-assistance)\/.*index/.test(u)),'search only requests enabled indexes: '+f.requests.join(','));
  const water=f.d.getElementById('lc-water-labs');water.open=true;water.dispatchEvent(new f.w.Event('toggle'));await flush();
  assert(f.requests.includes('/kidney-care/data/nhfr-water-labs-about.json'));
  assert(!f.requests.some(u=>u.endsWith('/nhfr-counts.json')));
  assert.deepEqual(f.messages,[]);
 }finally{f.close()}
 f=await fixture('?show=pd');try{
  f.t.el.q.value='Manila';f.t.el.q.form.dispatchEvent(new f.w.Event('submit',{cancelable:true}));await flush();
  assert(!f.requests.some(u=>/kidney-hd|kidney-kt|-index/.test(u)),'PD search needs only PD');
  while(f.frames.length)f.frames.shift()();
  // Run only the kidney idle job; map resources are outside this data test.
  const rest=f.idle[f.t.idleJobs["kidney-rest"]-1];assert(rest);rest.fn();await flush();
  assert(!f.requests.some(u=>/kidney-hd|kidney-kt/.test(u)),'idle respects a single selected type');
 }finally{f.close()}
 f=await fixture();try{
  while(f.frames.length)f.frames.shift()();
  const rest=f.idle[f.t.idleJobs["kidney-rest"]-1];assert(rest);rest.fn();await flush();
  assert(f.requests.includes('/kidney-care/data/'+manifest.layers.hd.file));assert(f.requests.includes('/kidney-care/data/'+manifest.layers.kt.file));
  const before=f.requests.length;await f.t.loadIndexes();await flush();assert.equal(f.requests.length,before,'loaded kidney search uses its records without refetch');
  assert.deepEqual(f.messages,[]);
 }finally{f.close()}
 const hd=read('kidney-care/data/'+manifest.layers.hd.file).c[0];
 f=await fixture('?show=pd&c='+hd.id);try{
  await flush();assert.equal(f.t.state.selected,hd.id,'direct link waits for inactive kidney payload');
  assert(f.d.querySelector('.lc-facility-header'));assert(f.requests.includes('/kidney-care/data/'+manifest.layers.hd.file));assert.deepEqual(f.messages,[]);
 }finally{f.close()}
 console.log('PASS: counts/minimum startup, first list/map, lazy kidney details, type/search activation, About-only water labs and inactive direct center link.');
})().catch(e=>{console.error(e);process.exitCode=1});
