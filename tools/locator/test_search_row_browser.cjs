const assert=require('node:assert/strict'),path=require('node:path'),os=require('node:os');
const {closeAll}=require(path.join(os.homedir(),'.cache/kc-shots/perf/guard.js'));
const {webkit}=require(path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.LOCATOR_TEST_URL||'http://127.0.0.1:8793/kidney-care/';
(async()=>{const browser=await webkit.launch();try{
 for(const [width,height] of [[320,568],[568,320],[390,844],[844,390],[820,1180],[1180,820],[1440,900]]){
  const context=await browser.newContext({viewport:{width,height}}),page=await context.newPage();
  await page.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());
  await page.goto(base+'?show=hd,pd,kt',{waitUntil:'domcontentloaded'});await page.locator('#lc-app.lc-ready').waitFor();
  if(await page.locator('#lc-tab-l').isVisible() && await page.locator('#lc-tab-l').getAttribute('aria-expanded')!=='true')await page.locator('#lc-tab-l').click();
  const near=page.locator('#lc-near');assert.equal(await near.getAttribute('aria-label'),'Near me');assert.equal(await near.getAttribute('title'),'Near me');assert.equal((await near.textContent()).trim(),'');assert.equal(await near.locator('svg').count(),1);assert.equal(await near.getAttribute('aria-pressed'),'false');
  const fit=await page.locator('.lc-search').evaluate(e=>{const r=e.getBoundingClientRect(),q=e.querySelector('input').getBoundingClientRect(),b=e.querySelector('button').getBoundingClientRect();return{scroll:e.scrollWidth,client:e.clientWidth,left:r.left,right:r.right,q,b}});
  assert(fit.scroll<=fit.client+1);assert(fit.b.width>=44&&fit.b.height>=44);assert(fit.q.width>100);assert(fit.b.left>=fit.q.right);assert(Math.abs(fit.b.top-fit.q.top)<1);assert(fit.b.right<=fit.right+1);
  await near.focus();assert.equal(await near.evaluate(e=>e===document.activeElement),true);
  await context.close();console.log('PASS icon-only trailing Near me, accessible name,44px, input fit',width,height);
 }
}finally{await browser.close();await closeAll()}})().catch(e=>{console.error(e);process.exitCode=1});
