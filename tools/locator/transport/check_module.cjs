/* Lifecycle checks with a DOM and a MapLibre interface double; no remote services. */
const {JSDOM} = require('jsdom');
const fs = require('fs');
const assert = require('node:assert/strict');
const dom = new JSDOM('<div id="lc-layers"><div id="lc-transport-layers"></div></div><div class="lc-transport-card"></div>', {runScripts:'outside-only',url:'https://renalcarematters.com/kidney-care/'});
const w = dom.window;
let callback, credit, requests=[], pending=false, aborted=false;
const layers=new Map([['clusters',{}]]), sources=new Map(), events={};
const map={getLayer:id=>layers.get(id),getSource:id=>sources.get(id),addSource:(id,s)=>sources.set(id,s),
 addLayer:(l,before)=>{assert.equal(before,'clusters');layers.set(l.id,l)},removeLayer:id=>layers.delete(id),removeSource:id=>sources.delete(id),
 on:(event,...args)=>{events[event+':'+(typeof args[0]==='string'?args[0]:'')]=args.at(-1)},
 setPaintProperty:()=>{}, getZoom:()=>10, easeTo:()=>{}};
w.RCMLocator={onLayers:fn=>{callback=fn;fn(map)},setOverlayCredit:(key,value)=>{assert.equal(key,'transport');credit=value}};
const manifest={snapshot:'2026-12-01T20:58:13Z',tiles:'https://tiles.renalcarematters.com/transport-2026-12-01.pmtiles',nearby:'nearby.test.json'};
w.fetch=(url,options={})=>{
 requests.push(url);
 if(pending)return new Promise((_,reject)=>{options.signal.addEventListener('abort',()=>{aborted=true;reject(Object.assign(new Error(),{name:'AbortError'}))})});
 return Promise.resolve({ok:true,json:()=>Promise.resolve(url.endsWith('manifest.json')?manifest:{snapshot:manifest.snapshot,centers:{precise:[{id:'n1',n:'Station <script>',t:'rail',m:130}]}})});
};
w.eval(fs.readFileSync('assets/locator-transport.js','utf8'));
const tick=()=>new Promise(r=>setTimeout(r,0));
const card=q=>w.dispatchEvent(new w.CustomEvent('rcm:locator-card',{detail:{id:'precise',q}}));
(async()=>{
 assert.equal(requests.length,0); assert.equal(sources.size,0);
 card('barangay');assert.match(w.document.querySelector('.lc-transport-card').textContent,/Confirm the center's exact location/);
 card('facility');assert.equal(requests.length,0);assert.match(w.document.querySelector('.lc-transport-card').textContent,/Check nearby transport/);
 const toggle=w.document.querySelector('#lc-transport-toggle');
 assert.equal(toggle.getAttribute('role'),'switch'); assert.equal(toggle.getAttribute('aria-checked'),'false');
 pending=true;toggle.click();assert.match(w.document.querySelector('[role=status]').textContent,/Loading/);toggle.click();await tick();assert.ok(aborted);assert.equal(sources.size,0);
 pending=false;toggle.click();await tick();await tick();
 assert.equal(toggle.getAttribute('aria-checked'),'true'); assert.equal(sources.size,1);assert.equal(layers.size,11);assert.match(credit,/2026-12-01/);
 let content=w.document.querySelector('.lc-transport-card');assert.match(content.textContent,/Station <script>/);assert.equal(content.querySelector('script'),null);assert.match(content.textContent,/130 m/);
 assert.match(content.textContent,/Routes, schedules and accessibility are not confirmed/);
 toggle.click();assert.equal(sources.size,0);assert.equal(layers.size,1);assert.equal(credit,null);
 const count=requests.length;toggle.click();await tick();assert.equal(requests.length,count);assert.equal(layers.size,11);
 // Style reload reinstalls the optional layer through the hook.
 sources.clear();layers.clear();layers.set('clusters',{});callback(map);assert.equal(layers.size,11);
 console.log('PASS: zero data before opt-in, precision guard, cancellation, loading, all five clustered types, safe card text, credits, cached toggle, style restoration.');
 w.close();
})().catch(e=>{console.error(e);w.close();process.exit(1)});
