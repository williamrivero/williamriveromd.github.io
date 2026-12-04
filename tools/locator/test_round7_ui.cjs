/* Production UI and generated NHFR payloads; rendering metrics require a browser. */
const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm'),zlib=require('node:zlib');
const {JSDOM}=require('jsdom');
const source=fs.readFileSync('assets/locator.js','utf8');
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const core=read('kidney-care/data/'+fs.readdirSync('kidney-care/data').find(n=>/^fdc\..*json$/.test(n)));
const dom=new JSDOM(fs.readFileSync('kidney-care/index.html','utf8'),{url:'https://renalcarematters.com/kidney-care/?show=hd',runScripts:'outside-only',pretendToBeVisual:true});
const w=dom.window,d=w.document,requests=[],idle=[],frames=[];
const observers=[];const NativeObserver=w.MutationObserver;w.MutationObserver=class extends NativeObserver {constructor(fn){super(fn);observers.push(this)}};
w.matchMedia=q=>({matches:q.includes('max-width'),addEventListener(){},addListener(){}});
w.requestAnimationFrame=fn=>{frames.push(fn);return frames.length};w.cancelAnimationFrame=()=>{};
w.requestIdleCallback=fn=>{idle.push(fn);return idle.length};w.cancelIdleCallback=()=>{};
w.fetch=async url=>{requests.push(url);try {const data=read('.'+url);return {ok:true,json:async()=>structuredClone(data)}}catch(e){throw Error('Unexpected request '+url)}};
const cfg=d.getElementById('lc-cfg');const conf=JSON.parse(cfg.textContent);conf.optional={};cfg.textContent=JSON.stringify(conf);
const expose='window.testLocator={boot,state,el,idleJobs,setTypes,loadType,loadNeededRegions,neededRegions,loadDetails,decodeCompact,detailShard,normalizeOptional,licenseHtml,precText,cardHtml,optionalCard,hay,matches,compute,geojson,paintStatus,loadIndexes,initNHFRAbout,refreshListViewport,markerSvg,spriteTypes,getAll:()=>EVERY,getMeta:()=>compactMeta,setMap:m=>{map=m;mapReady=true;}};';
for (const chunk of ['card','population','drive']) w.eval(fs.readFileSync('assets/locator-'+chunk+'.js','utf8'));
 w.eval(source.slice(0,source.indexOf('  phoneDrawers();\n  fetch(CFG.data)'))+'  phoneDrawers();\n'+expose+'})();');
const t=w.testLocator,tJobs=()=>t.idleJobs,flush=async()=>{for(let i=0;i<12;i++)await new Promise(setImmediate)};
(async()=>{
 t.boot(structuredClone(core));await flush();
 assert.equal(requests.length,0,'zero optional layer/index/manifest bytes before activation');
 assert(!d.getElementById('lc-more-services'),'no service disclosure');
 for(const type of ['hospitals','laboratories','blood','ambulance']) {
  const chip=d.querySelector('#lc-show [data-type='+type+']');
  assert(chip,'every service has a visible choice before activation');
  assert(!chip.closest('details'),'service choices are never folded');
 }
 assert.equal(requests.filter(u=>/\/(hospitals|laboratories|blood|ambulance)\//.test(u)).length,0,'visible controls do not fetch optional datasets');
 const names=['hospitals','laboratories','blood','ambulance'];
 for(const type of names){
  const start=requests.length;t.setTypes([type],true);await flush();
  for(let round=0;round<3000;round++) {const keys=Object.keys(tJobs()).filter(k=>k.startsWith('chunk-')||k==='update-list');if(!keys.length)break;for(const key of keys)idle[tJobs()[key]-1]();await flush();}
  const fetched=requests.slice(start).filter(u=>u.includes('/'+type+'/'));
  assert.equal(fetched.length,2,type+' only manifest plus one regional compact');
  assert(fetched[0].endsWith('-first.json'));assert(!fetched.some(u=>u.endsWith('-compact.json')));
  assert(t.state.results.length>0,type+' standalone results');
  const manifest=read('kidney-care/data/'+type+'/'+type+'-first.json');
  const budget=zlib.gzipSync(JSON.stringify(manifest)).length+zlib.gzipSync(fs.readFileSync('.'+fetched[1])).length;
  assert(budget<100*1024,type+' activation <100 KiB gzip');
  for(const file of Object.values(manifest.regions))assert(zlib.gzipSync(JSON.stringify(manifest)).length+zlib.gzipSync(fs.readFileSync('kidney-care/data/'+type+'/'+file)).length<100*1024,type+' every regional activation budget');
  console.log(type,'activation gzip',budget);
  const sampled=new Set();
  for(const file of Object.values(manifest.regions))for(const c of t.decodeCompact(read('kidney-care/data/'+type+'/'+file))){
   const shard=t.detailShard(c.id);if(sampled.has(shard))continue;sampled.add(shard);
   const normalized=t.normalizeOptional(c,type);await t.loadDetails(normalized);
   assert(!normalized._pending);assert(t.licenseHtml(normalized).includes('DOH-licensed (NHFR)'));
   assert(t.licenseHtml(normalized).includes('DOH license, validity as published'));
   assert(t.licenseHtml(normalized).includes('PhilHealth accreditation not listed'));
   if(type==='hospitals'){const html=t.optionalCard(normalized);assert(html.includes('Bed capacity'));assert(html.includes('Ownership'));}
  }
  assert.equal(sampled.size,new Set(Object.values(manifest.details).map((_,i)=>i).filter(i=>read('kidney-care/data/'+type+'/'+manifest.details[i]).records.length)).size);
 }
 // Map navigation requests another regional payload, with a cached manifest.
 const labRequests=()=>requests.filter(u=>u.includes('/laboratories/')).length;const before=labRequests();t.state.q='';t.setMap({getCenter:()=>({lng:125.6,lat:7.2}),getBounds:()=>({contains:()=>true})});
 await t.loadNeededRegions('laboratories');assert.equal(labRequests(),before+1);
 await t.loadNeededRegions('laboratories');assert.equal(labRequests(),before+1,'cached region does not refetch');
 // Source region labels differ; filters must still join NHFR and PhilHealth.
 t.el.region.value='Region III (Central Luzon)';t.state.region=t.el.region.value;await t.loadNeededRegions('laboratories');
 t.setTypes(['laboratories'],true);await flush();t.compute();
 assert(t.state.results.length>0);assert(t.state.results.every(c=>/REGION III/.test(c.r)));
 t.state.region='';t.el.region.value='';
 // Search finds aliases, barangay, postal code, even outside the first region.
 t.setTypes(['laboratories'],true);t.state.q='3305';await t.loadIndexes();await flush();t.compute();
 assert(t.state.results.some(c=>c.zip==='3305'),'zip search fetches the matching region');
 const alias=t.getAll().find(c=>c._type==='laboratories'&&c.old_names?.length);
 assert(alias);t.state.q=alias.old_names[0];t.compute();assert(t.state.results.some(c=>c.id===alias.id),'old name search');
 t.state.q=alias.barangay;t.compute();assert(t.state.results.some(c=>c.id===alias.id),'barangay search');
 // Null coordinates stay in the list, count annotation and search, never GeoJSON.
 const manifest=t.getMeta().laboratories;
 let unmapped;
 for(const file of Object.values(manifest.regions)){unmapped=t.decodeCompact(read('kidney-care/data/laboratories/'+file)).find(c=>c.x===null);if(unmapped)break;}
 assert(unmapped);t.state.q=unmapped.n;await t.loadIndexes();await flush();t.compute();
 const listed=t.state.results.find(c=>c.id===unmapped.id);assert(listed,'unmapped row searchable');
 assert.equal(t.precText(listed),'Location not mapped');assert(!t.geojson().features.some(f=>f.properties.id===unmapped.id));
 assert(d.getElementById('lc-count').textContent.includes('not on map'));
 const nhfrHD=core.c.find(c=>c.philhealth_accredited===false);assert(nhfrHD);
 const hd=t.cardHtml(nhfrHD);assert(hd.includes('DOH-licensed (NHFR)'));assert(hd.includes('PhilHealth accreditation not listed'));assert(!hd.includes('PhilHealth-accredited until'));
 assert.equal(t.precText({q:'barangay',x:121,y:14,source_kind:'nhfr'}),'Approximate: barangay center. Call ahead to confirm the address.');
 // Opening Centers after a zero-height initialization repaints its virtual rows.
 t.setTypes(['hd'],true);t.state.q='';t.compute();d.getElementById('lc-list').replaceChildren();
 w.eval(fs.readFileSync('assets/locator-drawers.js','utf8'));d.dispatchEvent(new w.Event('DOMContentLoaded'));assert(d.querySelector('#lc-centers.atl-open'));w.dispatchEvent(new w.CustomEvent('lc:centers-open'));assert(d.querySelectorAll('#lc-list .lc-open').length>=4);
 const water=d.getElementById('lc-water-labs');assert(!requests.some(u=>u.includes('water-labs')));
 water.open=true;water.dispatchEvent(new w.Event('toggle'));await flush();
 assert.equal(d.querySelectorAll('#lc-water-labs-list li').length,6);assert(!t.getAll().some(c=>c.type==='water_labs'));
 const colors=vm.runInNewContext('('+source.match(/var markerColors = (\{[^;]+\});/)[1]+')');
 const lum=h=>h.slice(1).match(/../g).map(v=>parseInt(v,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((n,v,i)=>n+v*[.2126,.7152,.0722][i],0);
 const ratio=(a,b)=>(Math.max(lum(a),lum(b))+.05)/(Math.min(lum(a),lum(b))+.05);
 for(const theme of ['light','dim','dark','epaper']){
  d.documentElement.setAttribute('data-shade',theme);const shapes=new Set();
  for(const type of names){const svg=t.markerSvg(type,false);shapes.add(svg.match(/<ellipse.*?<\/(?:text|svg)>/s)?.[0]||svg);const color=theme==='epaper'?'#111111':JSON.parse(source.match(/var markerArtwork = (\{[^\n]+\});/)[1])[type].outline;assert(ratio(color,'#ffffff')>=4.5);assert(svg.includes('aria-label="'+({hospitals:'Hospitals',laboratories:'Clinical laboratories',blood:'Blood service facilities',ambulance:'Ambulance providers'}[type])));}
  assert.equal(shapes.size,4,'shapes and letters distinguish services in '+theme);
 }
 console.log('PASS: Round 7 deferred bytes, regional budgets/cache/search, every nonempty detail shard, independent licensing, unmapped counts/map, drawer repaint, water list and four-theme glyph contrast.');
 observers.forEach(o=>o.disconnect());w.close();
})().catch(e=>{console.error(e);observers.forEach(o=>o.disconnect());w.close();process.exitCode=1});
