/* Delayed responses must only replace reserved contents, never reposition a tile.
   Actual CLS and rectangles require a rendering browser. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const {JSDOM} = require('jsdom');
const source = fs.readFileSync('assets/locator.js', 'utf8');
(async () => {
 for (const width of [390, 768, 820, 1024]) {
  for (const expanded of [false, true]) {
   const dom = new JSDOM('<div id="list"><div id="lc-card"><h2>Center</h2><div class="lc-expanded-context"></div><div class="lc-transport-card"></div><p>Before you go</p></div></div>');
   const d = dom.window.document, card = d.getElementById('lc-card');
   let root = card;
   if (expanded) { root = card.cloneNode(true); root.id = 'lc-expanded-dialog'; d.body.append(root); }
   const slot = root.querySelector('.lc-expanded-context'), tail = root.lastChild;
   root.scrollTop = 85; d.getElementById('list').scrollTop = 192;
   const pending = [];
   const context = {document:d, $:id=>d.getElementById(id), el:{card}, state:{selected:'center'},
    faEnabled:true, NHFR_TYPES:[], services:()=>[], loadType:()=>new Promise(resolve=>pending.push(resolve)),
    EVERY:[], typeErrors:{}, fold:x=>x, serviceKey:x=>x, esc:x=>x, TYPE_NAMES:{},
    measureExpanded:()=>assert.fail('late context must not remeasure/reveal the tile')};
   vm.createContext(context);
   vm.runInContext(source.slice(source.indexOf('  function loadExpandedContext('), source.indexOf('  var selectionFrame')), context);
   context.loadExpandedContext({id:'center'});
   assert.equal(pending.length,3);
   assert.equal(slot.childElementCount,0,'no insertion while requests are pending');
   pending.forEach(resolve=>resolve());
   await new Promise(resolve=>setImmediate(resolve));
   assert.equal(root.querySelector('.lc-expanded-context'),slot,'retain reserved viewport');
   assert.match(slot.textContent,/Near this center/);
   assert.equal(root.lastChild,tail,'no insertion outside the reserved slot');
   assert.equal(root.scrollTop,85,`${width}: preserve card scroll`);
   assert.equal(d.getElementById('list').scrollTop,192,`${width}: preserve list scroll`);
   dom.window.close();
  }
 }
 const open = source.slice(source.indexOf('  function openCard('),source.indexOf('  function closeCard('));
 assert.equal((open.match(/revealRow\(/g)||[]).length,1,'one reveal before extension callbacks');
 assert.ok(open.indexOf('revealRow(') < open.indexOf('idleJob("card-extensions"'));
 assert.ok(!source.includes('scrollIntoView('));
 console.log('PASS: delayed empty/matching-help viewport lifecycle and one-time reveal at phone/iPad widths.');
})().catch(error=>{console.error(error);process.exitCode=1;});
