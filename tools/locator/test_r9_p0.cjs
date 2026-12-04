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
   panel.classList.add('atl-drw-'+(side==='l'?'r':'l'));panel.style.left='0px';panel.style.right='0px';panel.style.transform='none';
   if(width<1180){tab.click();assert(panel.classList.contains('atl-open'));assert(!panel.inert);assert.equal(panel.dataset.side,side);assert.equal(panel.style.left,'');assert.equal(panel.style.right,'');assert.equal(panel.style.transform,'');}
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
 for (const [id,side,shift] of [['centers','l','-104'],['details','r','104']]) {
  assert(css.includes('#lc-app #lc-'+id+'[data-side="'+side+'"].atl-drw{'+(side==='l'?'left:0!important;right:auto!important':'left:auto!important;right:0!important')+';transform:translateX('+shift+'%)!important}'));
 }
 assert(!css.includes('inset:0 auto 0 0!important'));
 assert(drawers.includes('el.dataset.side = k'));
 assert(drawers.includes('requestAnimationFrame(function() { requestAnimationFrame(apply); })'));
 assert(drawers.includes('setTimeout(apply, 300)'));
 const scope=vm.createContext({located:c=>!!c.x,state:{region:''}});
 vm.runInContext(fn('chipInScope'),scope);
 assert(!scope.chipInScope({},[],null)); assert(scope.chipInScope({},['Manila'],null));
 scope.state.region='NCR'; assert(scope.chipInScope({},[],null));
 assert(!scope.chipInScope({x:1},[],{contains:()=>false}));
 assert(scope.chipInScope({x:1},[],{contains:()=>true}));
 const status=fn('paintStatus');
 assert(status.includes('var bounds = map && mapReady ? map.getBounds() : null;'));
 assert(status.includes('visibleCounts[t] = (visibleCounts[t] || 0) + 1'));
 assert(!status.includes('visibleCounts[t] || 0) + ((c.record_ids'));
 const fixtures=[{id:'inside',x:1,services:['tbdots','ambulance'],record_ids:{ambulance:['a','b','c']}},{id:'outside',x:2,services:['ambulance']},{id:'unmapped',services:['ambulance']},{id:'excluded',x:1,services:['ambulance']}];
 fixtures.push(fixtures[0]); // Repeated IDs and multiple source records still represent one card.
 const scan=vm.createContext({mapMoving:false,$:()=>true,queryTokens:()=>[],map:{getBounds:()=>({contains:xy=>xy[0]===1})},mapReady:true,statusVersion:0,EVERY:fixtures,state:{region:''},located:c=>!!c.x,matches:c=>c.id!=='excluded',services:c=>c.services,chunkRows:(rows,visit)=>rows.forEach(visit)});
 vm.runInContext(fn('chipInScope')+status.replace('var visibleCounts = {}, resultCounts = {}, countedCards = new Set();','visibleCounts = {}; var resultCounts = {}, countedCards = new Set();')+';paintStatus();',scan);
 assert.equal(scan.visibleCounts.ambulance,1);assert.equal(scan.visibleCounts.tbdots,1);
 scan.queryTokens=()=>['match'];vm.runInContext('paintStatus()',scan);assert.equal(scan.visibleCounts.ambulance,2);
 scan.queryTokens=()=>[];scan.state.region='NCR';vm.runInContext('paintStatus()',scan);assert.equal(scan.visibleCounts.ambulance,2);

 assert(js.includes('idleJob("status", paintStatus);\n      if (detailsExpanded) return;'));
 assert(!built.includes('Load to count')); assert(built.includes(' national')); assert(!built.includes(' source records')); assert(!js.includes(' + " source records"'));assert(js.includes('var count = visibleCounts[t] || 0;'));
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
