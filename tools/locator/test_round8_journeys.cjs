/* Five cold journey contracts, without idle callbacks or presentation chunks. */
const fs=require('node:fs'),assert=require('node:assert/strict');
let base=fs.readFileSync('tools/locator/test_round8_loading.cjs','utf8').split('(async()=>{')[0];
base=base.replace("url:'https://renalcarematters.com/kidney-care/'+query", "url:'https://preview.pages.dev/kidney-care/'+query");
base=base.replace("for(const chunk of ['card','phone'])w.eval(fs.readFileSync('assets/locator-'+chunk+'.js','utf8'));",'');
base=base.replace('state,el,setTypes,loadIndexes,openCard,geojson,idleJobs,getAll:()=>EVERY','state,el,setTypes,loadIndexes,openCard,geojson,idleJobs,getAll:()=>EVERY,setMoving:()=>{mapMoving=true;},calls:[],watch:()=>{var original=loadType;loadType=function(t){window.testLocator.calls.push(t);return original.apply(null,arguments);};}');
const fixture=new Function('require',base+'return fixture;')(require);
const flush=async()=>{for(let i=0;i<20;i++)await new Promise(setImmediate)};
(async()=>{
 const journeys={dialysis:['hd','pd'],travel:['hd'],primary:['yakap','gamot','tbdots'],financial:['assist-local'],transplant:['kt','laboratories','blood']};
 for(const [journey,types] of Object.entries(journeys)){
  const f=await fixture('?show=&fa=1');
  try{
   f.t.watch();f.t.setMoving();f.d.querySelector('[data-journey="'+journey+'"]').click();
   assert.deepEqual(Array.from(f.t.calls).slice(0,types.length),types,journey+': loaders run in handler before returning');
   assert(f.d.querySelector('script[src]'),'card presentation requested on chip tap');
   await flush();
   await f.work();
   if(journey==='travel') assert(!f.requests.some(url=>/index|drive|transport/.test(url)), 'travel has no index, drive-time or transport prerequisite');
   if(journey==='financial'){
    const select=f.d.getElementById('lc-home-city');assert(select.options.length>1);
    let found=false;
    for(const option of Array.from(select.options).slice(1)){
     select.value=option.value;select.dispatchEvent(new f.w.Event('change',{bubbles:true}));
     if(f.d.querySelector('#lc-home-results a.lc-call[href^="tel:"]')){found=true;break;}
    }
    assert(found,'financial city renders Call without card code');
   }else{
    assert(f.d.querySelector('#lc-list [data-testid="locator-tile-directions"]'),journey+': first tiles have Directions');
    if(Array.from(f.d.querySelectorAll('#lc-list > .lc-row')).some(row=>{const c=f.t.getAll().find(c=>c.id===row.dataset.id);return c&&((c.t||[]).length||c.phone)})) assert(f.d.querySelector('#lc-list [data-testid="locator-tile-call"][href^="tel:"]'),journey+': published phones have Call');
    const call=f.d.querySelector('#lc-list [data-testid="locator-tile-call"]');
    if(call){const event=new f.w.MouseEvent('click',{bubbles:true,cancelable:true});call.addEventListener('click',e=>e.preventDefault(),{once:true});call.dispatchEvent(event);assert(!call.hasAttribute('aria-busy'),'published Call does not wait for formatting');}
    const row=f.d.querySelector('#lc-list .lc-open');assert(row);row.click();
    assert(f.d.querySelector('.lc-expanded-dialog .lc-facility-header'),journey+': synchronous header');
    assert(f.d.querySelector('.lc-expanded-dialog a.lc-directions'),journey+': synchronous actions');
   }
   assert.deepEqual(f.messages,[],journey+': no script errors');
  }finally{f.close()}
 }
 console.log('PASS: five synchronous journey loaders, first tile actions, immediate expanded actions and financial city Call without lazy scripts or idle jobs.');
})().catch(e=>{console.error(e);process.exitCode=1});
