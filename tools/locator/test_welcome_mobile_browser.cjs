const assert=require('node:assert/strict');
const {webkit,chromium}=require(require('node:path').join(require('node:os').homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.LOCATOR_TEST_URL||'http://127.0.0.1:8793/kidney-care/';
(async()=>{const b=await webkit.launch();try{
 for(const [w,h] of [[320,740],[390,844],[430,932],[820,1180],[1180,820],[1440,900]]){
  const c=await b.newContext({viewport:{width:w,height:h},hasTouch:true}),p=await c.newPage();let errors=[];p.on('pageerror',e=>errors.push(e.message));
  await p.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());
  await p.goto(base);await p.locator('#lc-needs[open]').waitFor();await p.locator('#lc-app.lc-ready').waitFor();
  assert.equal(await p.locator('[data-journey]').count(),5);await p.keyboard.press('Tab');assert(await p.locator('#lc-needs').evaluate(e=>e.contains(document.activeElement)));
  await p.getByRole('button',{name:'Skip to map',exact:true}).click();assert(!await p.locator('#lc-needs').evaluate(e=>e.open));
  const hero=await p.locator('.lc-hero').boundingBox();assert(hero.height<=90,JSON.stringify({w,hero}));assert(await p.locator('#lc-app .lc-map-brand').count());
  const app=await p.locator('#lc-app').boundingBox();const nav=await p.locator('.site-header').boundingBox();assert(app.y<=nav.y+nav.height+1,JSON.stringify({w,app,nav}));if(w<=1180&&h>w)assert(app.x<=2&&app.width>=w-3,JSON.stringify({w,app}));
  const expand=p.getByRole('button',{name:'Expand map',exact:true});assert(await expand.isVisible());await expand.click();
  const expanded=await p.locator('#lc-app').boundingBox();assert(expanded.width>=w-2&&expanded.height>=h-2,JSON.stringify({w,expanded}));
  await p.getByRole('button',{name:'Exit expanded map',exact:true}).click();
  if(await p.locator('#lc-centers.atl-open').count())await p.getByRole('button',{name:'Close centers',exact:true}).click();await p.locator('#lc-tab-r').click();await p.locator('#lc-details.atl-open').waitFor();
  const drawer=await p.locator('#lc-details').boundingBox();if(w<=1180&&h>w)assert(drawer.width>=Math.min(420,w-16)-1,JSON.stringify({w,drawer}));
  assert.equal(await p.locator('#lc-show button[data-type]').count(),11);
  await p.getByRole('button',{name:'Close filters',exact:true}).click();await p.locator('#lc-needs-open').click();await p.keyboard.press('Escape');assert(!await p.locator('#lc-needs').evaluate(e=>e.open));assert.equal(await p.locator('#lc-details').evaluate(e=>e.classList.contains('atl-open')),false);
  await p.locator('#lc-needs-open').click();await p.locator('#lc-qs-primary').click();await p.locator('#lc-centers.atl-open').waitFor();assert(!await p.locator('#lc-needs').evaluate(e=>e.open));
  await p.locator('#lc-list .lc-row').first().waitFor();
  const fit=await p.locator('#lc-list .lc-row').first().evaluate(e=>{const b=e.getBoundingClientRect(),a=e.querySelector('.lc-tile-actions').getBoundingClientRect(),n=e.querySelector('.lc-rn').getBoundingClientRect();return{b:{h:b.height,b:b.bottom},a:{top:a.top,bottom:a.bottom},n:{top:n.top,bottom:n.bottom},overflow:e.scrollWidth>e.clientWidth+1}});
  assert(!fit.overflow&&fit.a.bottom<=fit.b.b+1&&fit.n.bottom<=fit.a.top+1,JSON.stringify({w,fit}));
  if(w===390||w===820){if(await p.locator('#lc-centers.atl-open').count())await p.getByRole('button',{name:'Close centers',exact:true}).click();await p.locator('#darkToggle').click();await p.locator('[data-rc-theme=dark]').click();await p.locator('[data-rc-size=\"130\"]').click();await p.locator('[data-rc-close]').click();await p.locator('#lc-needs-open').click();const box=await p.locator('#lc-needs').boundingBox();assert(box.x>=-1&&box.x+box.width<=w+1&&box.height<=h+1);assert(await p.locator('#lc-needs').evaluate(e=>e.scrollWidth<=e.clientWidth+1));await p.getByRole('button',{name:'Skip to map',exact:true}).click();}await p.reload();await p.locator('#lc-app.lc-ready').waitFor();assert(!await p.locator('#lc-needs').evaluate(e=>e.open));
  assert(!errors.length,errors.join('\n'));await p.screenshot({path:`/tmp/kcf-mobile-${w}.png`});console.log('PASS',w,h,JSON.stringify({hero:hero.height,drawer:drawer.width,row:fit.b.h}));await c.close();
 }
 // Fresh direct links preserve their state and bypass the introduction.
 const c=await b.newContext(),p=await c.newPage();await p.goto(base+'?show=hospitals');await p.locator('#lc-app.lc-ready').waitFor();assert(!await p.locator('#lc-needs').evaluate(e=>e.open));assert.equal(await p.locator('#lc-show button[data-type="hospitals"]').getAttribute('aria-pressed'),'true');await c.close();console.log('PASS direct-link bypass');
}finally{await b.close()}
const cb=await chromium.launch();try{const p=await cb.newPage({viewport:{width:820,height:1180}});await p.goto(base+'?show=hd');await p.locator('#lc-app.lc-ready').waitFor();await p.getByRole('button',{name:'Expand map',exact:true}).click();await p.getByRole('button',{name:'Enter fullscreen',exact:true}).click();assert(await p.evaluate(()=>document.fullscreenElement?.id==='lc-app'));await p.getByRole('button',{name:'Exit fullscreen',exact:true}).click();assert(await p.locator('#lc-app').evaluate(e=>e.classList.contains('lc-touch-fullscreen')));console.log('PASS optional native fullscreen');}finally{await cb.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
