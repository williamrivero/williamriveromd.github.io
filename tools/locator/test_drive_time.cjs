/* Exercise the actual lazy layer functions against DOM/MapLibre doubles. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {JSDOM} = require('jsdom');
const dom = new JSDOM('<div id="lc-population-layers"></div><div id="card"><div class="lc-drive-slot"></div></div>');
const document = dom.window.document;
const sources = new Map(), layers = new Map([['clusters',{}]]), filters = new Map(), paints = new Map();
let hook, credit, top = 0;
const state = {selected:null};
const map = {getLayer:id=>layers.get(id),getSource:id=>sources.get(id),addSource:(id,v)=>sources.set(id,v),
 addLayer:(v,before)=>{assert.equal(before,'clusters');layers.set(v.id,v);},removeLayer:id=>layers.delete(id),removeSource:id=>sources.delete(id),
 setFilter:(id,f)=>filters.set(id,f),setPaintProperty:(id,key,value)=>paints.set(id+key,value)};
const context = {driveModule:null,document,map,state,CFG:{driveTime:'https://tiles.renalcarematters.com/ph-drivetime-2026-12-03.pmtiles'},
 window:{RCMLocator:{onLayers:fn=>{hook=fn;fn();}}}, $:id=>document.getElementById(id),
 el:{card:document.getElementById('card')},BYID:{approx:{q:'barangay'},exact:{_drivePrecision:'building'}},
 isDark:()=>document.documentElement.dataset.theme==='dark',topLayers:()=>top++,setOverlayCredit:(key,value)=>{assert.equal(key,'drive');credit=value;},measureExpanded:()=>{},
 fetch:()=>{throw Error('Unexpected network request');}};
const source = fs.readFileSync('assets/locator.js','utf8');
context.queueMapWrite=(key,fn)=>fn(); context.stats={setFilter:0};
vm.createContext(context);
vm.runInContext(source.slice(source.indexOf('  // Drive-time archive'),source.indexOf('  // POPCEN overlay:')),context);
context.window.RCMLocatorDrive=vm.runInNewContext(fs.readFileSync('assets/locator-drive.js','utf8')+';window.RCMLocatorDrive',{window:{},document});
context.driveModule=context.window.RCMLocatorDrive(()=>context);
context.initDriveTime();
assert.equal(sources.size,0);assert.equal(layers.size,1);
const toggle = document.getElementById('lc-drive-toggle');
assert.equal(toggle.getAttribute('role'),'switch'); assert.equal(toggle.getAttribute('aria-checked'),'false');
state.selected='approx';toggle.click();
assert.equal(toggle.getAttribute('aria-checked'),'true');assert.equal(sources.size,1);
assert.equal(sources.get('drive').url,'pmtiles://'+context.CFG.driveTime);
assert.deepEqual([...layers.keys()],['clusters','drive-90','drive-90-outline','drive-60','drive-60-outline','drive-30','drive-30-outline']);
assert.match(document.getElementById('card').textContent,/available only for clinics with exact locations/);
assert.match(credit,/openrouteservice 9.10 on OpenStreetMap \(ODbL\)/);assert.equal(top,1);
state.selected='exact';context.paintDriveTime();assert.equal(filters.get('drive-30')[1][2],'exact');
assert.equal(context.driveTimeNote(context.BYID.exact),'');
state.selected=null;context.paintDriveTime();assert.equal(filters.get('drive-30')[1][2],'');
const palettes=[];
for(const [theme,shade] of [['light',''],['dark','dim'],['dark',''],['light','epaper']]) {
 document.documentElement.dataset.theme=theme;document.documentElement.dataset.shade=shade;context.paintDriveTime();
 palettes.push(JSON.stringify(context.drivePalette()));assert.equal(new Set(context.drivePalette()).size,3);
}
assert.equal(new Set(palettes).size,4);
sources.clear();layers.clear();layers.set('clusters',{});hook();assert.equal(layers.size,7);
toggle.click();assert.equal(sources.size,0);assert.equal(layers.size,1);assert.equal(credit,null);
assert.equal(document.getElementById('lc-drive-legend').hidden,true);assert.equal(document.querySelector('.lc-drive-note'),null);
console.log('PASS: lazy drive-time source, selected-only filters, order, four palettes, notes, credit, removal and style restoration.');
dom.window.close();
