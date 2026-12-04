/* Exercise locator credits with the pinned MapLibre control implementation. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {JSDOM} = require('jsdom');
const vendor = fs.readFileSync('assets/vendor/maplibre-gl-5.24.1/maplibre-gl.js','utf8');
const source = fs.readFileSync('assets/locator.js','utf8');
for (const [width, coarse] of [[390,false],[820,false],[1180,false],[1440,true],[1440,false]]) {
 const dom = new JSDOM('<div id="map"></div>');
 const d = dom.window.document;
 const context = vm.createContext({g:{create(tag,cls,parent){const el=d.createElement(tag);el.className=cls;if(parent)parent.append(el);return el;}},rs:{}});
 vm.runInContext(vendor.slice(vendor.indexOf('class ss{'),vendor.indexOf('class ns{'))+';this.Control=ss;',context);
 let frame, added=0;
 const sources={base:{attribution:'<a href="https://protomaps.com">Protomaps</a> © <a href="https://openstreetmap.org/copyright">OpenStreetMap</a> (ODbL)'}};
 const map={getStyle:()=>({sources}),getSource:key=>sources[key],getCanvasContainer:()=>({offsetWidth:width}),
  on(){},off(){},_getUIString:()=> 'Toggle attribution',addControl(control){added++;d.getElementById('map').append(control.onAdd(this));}};
 Object.assign(context,{map,CFG:{attribution:'Clinics: PhilHealth (Sep 30, 2026) ·'},BASEMAP:{credit:sources.base.attribution},
  window:{requestAnimationFrame:fn=>{frame=fn;return 1;},matchMedia:()=>({matches:width<=1180||coarse}),maplibregl:{AttributionControl:context.Control}}});
 vm.runInContext(source.slice(source.indexOf('  var overlayCredits ='),source.indexOf('  function addOverlays()')),context);
 context.setAttribution();frame();
 const control=d.querySelector('details'),summary=control.querySelector('summary');
 assert.equal(control.classList.contains('maplibregl-compact-show'),width>1180&&!coarse);
 assert.ok(summary.getAttribute('aria-label'));
 if(width<=1180||coarse){summary.click();assert.ok(control.classList.contains('maplibregl-compact-show'));}
 assert(d.body.textContent.includes('OpenStreetMap contributors'));
 assert(d.body.textContent.includes('ODbL'));
 context.setOverlayCredit('drive','Drive times: openrouteservice 9.10 on OpenStreetMap (ODbL)');frame();
 assert.equal(added,1,'metadata and layers update the existing control');
 assert.ok(control.classList.contains('maplibregl-compact-show'),'preserve user expansion');
 let text=control.querySelector('div').textContent;
 assert.equal((text.match(/Protomaps/g)||[]).length,1);assert.match(text,/Sep 30, 2026/);assert.match(text,/Drive times:/);
 assert.doesNotMatch(text,/^[\s·|]|[·|]\s*[·|]|[·|]\s*$/);
 assert(d.body.textContent.includes('OpenStreetMap contributors'));
 assert(d.body.textContent.includes('ODbL'));
 context.setOverlayCredit('drive',null);frame();assert.doesNotMatch(control.textContent,/Drive times:/);
 dom.window.close();
}
console.log('PASS: compact credits start collapsed on phones/tablets/coarse pointers; tap expands; metadata and drive credits update once.');
