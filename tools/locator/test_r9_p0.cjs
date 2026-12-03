/* Built-asset contracts and fake-DOM lifecycle checks; no real-device claims. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {JSDOM} = require('jsdom');
const html = fs.readFileSync('kidney-care/index.html','utf8');
const asset = (stem,ext='js') => fs.readFileSync('.'+html.match(new RegExp('/assets/'+stem+'\\.[a-f0-9]+\\.'+ext))[0],'utf8');
const built=asset('locator'),js=fs.readFileSync('assets/locator.js','utf8'),css=asset('locator','css'),drawers=asset('locator-drawers');
const fn = name => {const start=js.indexOf('  function '+name+'('); return js.slice(start,js.indexOf('\n  }',start)+4);};
(async()=>{
 for(const [width,height] of [[390,844],[820,1180],[1180,820]]) {
  const dom=new JSDOM(html,{url:'https://example.test/kidney-care/',runScripts:'outside-only',pretendToBeVisual:true});
  const w=dom.window,d=w.document;
  Object.defineProperty(w,'innerWidth',{value:width,writable:true});Object.defineProperty(w,'innerHeight',{value:height,writable:true});
  w.matchMedia=()=>({matches:width<820,addEventListener(){}});
  w.eval(drawers);d.dispatchEvent(new w.Event('DOMContentLoaded'));
  for(let cycle=0;cycle<5;cycle++) for(const side of ['l','r']) {
   const tab=d.getElementById('lc-tab-'+side),panel=d.getElementById(side==='l'?'lc-centers':'lc-details');
   if(width<1180){tab.click();assert(panel.classList.contains('atl-open'));assert(!panel.inert);}
   w.dispatchEvent(new w.Event('lc:close-drawers'));
   assert(!d.querySelector('.atl-scrim.atl-open'));assert(!d.documentElement.classList.contains('atl-lock'));
   assert(!d.querySelector('.lc-mapwrap').inert);
   for(const node of [tab,d.getElementById('lc-near'),d.getElementById('lc-map')].filter(Boolean)) {
    let hits=0;node.addEventListener('click',()=>hits++,{once:true});node.click();assert.equal(hits,1);
   }
   w.dispatchEvent(new w.Event('lc:close-drawers'));
  }
  dom.window.close();
 }
 // Simulate a history traversal that never delivers popstate. Cleanup must already run.
 const collapse=js.match(/  function collapseExpanded\(\) \{[^\n]+/)[0];
 let expanded=true,backs=0,syncs=0;
 const context=vm.createContext({pendingExpandClose:false,history:{state:{lcTile:true},back(){backs++;}},setExpanded(value){expanded=value;},window:{lcSyncDrawers(){syncs++;}}});
 vm.runInContext(collapse+';collapseExpanded();',context);
 assert.equal(expanded,false);assert.equal(backs,1);assert.equal(syncs,1);
 assert.match(css,/#lc-app button,#lc-app a,#lc-app summary,#lc-app \[role="button"\].*touch-action:manipulation/);
 assert(!/maximum-scale|user-scalable\s*=\s*no/.test(html));
 assert.match(css,/#lc-app #lc-details\{inset:0 0 0 auto!important;transform:translateX\(104%\)!important/);
 assert(built.includes('Load to count')); assert(!built.includes(' source records')); assert(!js.includes(' + " source records"'));assert(js.includes('var count = visibleCounts[t] || 0;'));
 assert.match(css,/#lc-app #lc-show\{align-content:start;grid-auto-rows:max-content\}/);
 assert.match(js,/aria-expanded="false" aria-controls=/);assert(js.includes('act === "approx-info"'));
 const names=js.slice(js.indexOf('  var acronyms ='),js.indexOf('  var numberFormat'));
 const ctx=vm.createContext({});vm.runInContext(names+fn('precText'),ctx);
 assert.equal(ctx.displayName({n:'LAGING HANDA'}),'Laging Handa');
 assert.equal(ctx.displayName({n:'BF HOMES II SA TABI NG ILOG'}),'BF Homes II sa Tabi ng Ilog');
 ctx.located=()=>true;
 assert.equal(ctx.precText({q:'barangay',barangay:'LAGING HANDA'}),'Approximate: barangay center (Laging Handa). Call ahead to confirm the address.');
 console.log('PASS: R9 P0 built contracts, five drawer cycles, immediate close independent of popstate, count scope, disclosure and display case.');
})().catch(e=>{console.error(e);process.exitCode=1;});
