/* Safari keyboard/browser chrome resize must not dismiss a locator drawer. */
const assert=require('node:assert/strict'),fs=require('node:fs');
const fixtureSource=fs.readFileSync('tools/locator/test_patient_journeys.cjs','utf8').split('(async()=>{')[0]
 .replace('w.matchMedia=','w.innerWidth=width;w.innerHeight=height;w.visualViewport=new w.EventTarget();w.matchMedia=');
const atlas=fs.readFileSync('assets/locator-drawers.js','utf8');
(async()=>{
 for(const [width,height] of [[390,844],[820,1180]]) {
  const fixture=new Function('require','width','height',fixtureSource+'return fixture;')(require,width,height);
  const f=fixture(),{w,t,frames}=f,d=w.document;
  try {
   w.eval(atlas);d.dispatchEvent(new w.Event('DOMContentLoaded'));
   const flush=()=>{for(let round=0;round<10&&frames.length;round++)frames.splice(0).forEach(fn=>fn());};
   d.getElementById('lc-tab-l').click();
   assert.equal(d.activeElement.id,'lc-listhead','tab opens results without automatic keyboard');
   const entry=JSON.stringify(w.history.state);
   for(let i=0;i<3;i++){w.visualViewport.dispatchEvent(new w.Event('resize'));flush();}
   assert(d.getElementById('lc-centers').classList.contains('atl-open'),'tab stays open after viewport changes');
   assert.equal(JSON.stringify(w.history.state),entry,'layout preserves drawer history');
   for(const journey of ['travel','primary','transplant','dialysis','financial']) {
    d.getElementById('lc-qs-'+journey).click();flush();
    const focus=d.activeElement;
    for(let i=0;i<3;i++){w.visualViewport.dispatchEvent(new w.Event('resize'));flush();}
    assert(d.getElementById('lc-centers').classList.contains('atl-open'),journey+' stays open after keyboard/chrome resize');
    assert.equal(d.getElementById('lc-centers').getAttribute('aria-hidden'),'false');
    assert.equal(d.activeElement,focus,journey+' retains intended focus');
    assert.equal(d.getElementById('lc-centers').inert,false);
   }
   d.getElementById('lc-tab-r').click();flush();
   const focus=d.activeElement;
   w.visualViewport.dispatchEvent(new w.Event('resize'));flush();
   assert(d.getElementById('lc-details').classList.contains('atl-open'),'Filters also survives viewport change');
   assert.equal(d.activeElement,focus);
   w.dispatchEvent(new w.CustomEvent('lc:close-drawers'));
   assert(!d.querySelector('.atl-drw.atl-open'),'explicit close still dismisses');
   await new Promise(resolve=>setImmediate(resolve));
  }finally{f.close();}
 }
 console.log('PASS: iPhone/iPad Centers tab and all five journeys survive repeated visualViewport resize; focus/history/inertness preserved; Filters survives; explicit close works.');
})().catch(e=>{console.error(e);process.exitCode=1});
