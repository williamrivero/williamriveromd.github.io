const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const source=fs.readFileSync('assets/locator.js','utf8');
function fn(name){const a=source.indexOf('  function '+name+'(');return source.slice(a,source.indexOf('\n  }',a)+4)}
const ctx=vm.createContext({state:{},geographicNames:new Set(['cebu']),faSub:{cswdo:true},el:{sector:{disabled:true}},services:c=>[c._type||'hd'],isPrecise:()=>false,searchAddresses:{}});
vm.runInContext(fn('fold')+source.slice(source.indexOf('  var ALIASES ='),source.indexOf('  function expand('))+fn('expand')+fn('matches')+fn('locationRank'),ctx);
for(const type of ['hd','yakap','gamot','assist-local']){
 ctx.state[type]=true;
 const good={_type:type,c:'CONSOLACION',p:'CEBU',r:'Region VII',_sub:'cswdo',_h:' real center cebu'};
 const bad={_type:type,c:'TAGUIG',p:'Metro Manila',r:'NCR',_sub:'cswdo',_h:' cebu street center taguig'};
 assert(ctx.matches(good,['cebu'])); assert(!ctx.matches(bad,['cebu']));
 assert.equal(ctx.locationRank(good,['cebu']),0); assert.equal(ctx.locationRank(bad,['cebu']),2);
 assert.doesNotThrow(()=>ctx.matches({_type:type,_h:' clinic',_sub:'cswdo'},['cebu']));
 ctx.state[type]=false;
}
let fixtureCode=fs.readFileSync('tools/locator/test_patient_journeys.cjs','utf8').split('(async()=>{')[0];
fixtureCode=fixtureCode.replace('w.matchMedia=()=>({matches:true','w.matchMedia=()=>({matches:host!=="desktop.local"');
const fixture=new Function('require',fixtureCode+'return fixture;')(require);
(async()=>{
 for(const phone of [true,false]){
  const f=fixture(phone?'preview.pages.dev':'desktop.local'),{w,t}=f,d=w.document;
  w.matchMedia=()=>({matches:phone,addEventListener(){}});
  // Fixture constructs phoneMq before this point; both paths use the same panel engine.
  t.setTypes(['hd'],true);t.el.q.value='Cebu';t.state.q='Cebu';t.setTypes(['hd'],true);
  const opener=d.querySelector('#lc-list .lc-open');opener.focus();
  const scroll=d.querySelector('.lc-scroll');scroll.scrollTop=37;
  t.openCard(opener.dataset.id);
  const panel=d.querySelector('[data-testid="locator-details-panel"]');assert(panel);
  assert.equal(panel.getAttribute('role'),'dialog');
  for(const action of ['close','call','directions','share'])assert(panel.querySelector(`[data-testid="locator-details-${action}"]`),action);
  assert(d.querySelector('#lc-centers').inert);assert.equal(scroll.scrollTop,37);
  assert(!d.querySelector('#lc-list .lc-card'));
  const before=t.state.results.map(c=>c.id).join(',');
  w.history.back();for(let i=0;i<200 && d.querySelector('[data-testid="locator-details-panel"]');i++)await new Promise(r=>w.setTimeout(r,15));
  assert(!d.querySelector('[data-testid="locator-details-panel"]'));
  assert.equal(t.state.q,'Cebu');assert.equal(t.el.q.value,'Cebu');assert(t.state.hd);
  assert.equal(t.state.results.map(c=>c.id).join(','),before);assert.equal(scroll.scrollTop,37);
  assert.equal(d.activeElement,opener);assert(new URL(w.location).searchParams.has('c'));
  t.openCard(opener.dataset.id);assert(d.querySelector('[data-testid="locator-details-panel"]'));
  w.history.back();for(let i=0;i<200 && d.querySelector('[data-testid="locator-details-panel"]');i++)await new Promise(r=>w.setTimeout(r,15));
  assert(!d.querySelector('[data-testid="locator-details-panel"]'),'repeat open/back closes without leaving finder');
  f.close();
 }
 console.log('PASS: HD/YAKAP/GAMOT/assistance location scope and missing fields; panel actions, fixed index, Back/filter/scroll/focus/?c preservation.');
})().catch(e=>{console.error(e);process.exitCode=1});
