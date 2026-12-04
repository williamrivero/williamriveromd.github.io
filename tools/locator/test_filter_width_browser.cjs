/* Serve the repository locally. Source CSS is routed directly to avoid a full build. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {closeAll}=require(path.join(os.homedir(),'.cache/kc-shots/perf/guard.js'));
const {webkit}=require(path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.LOCATOR_TEST_URL||'http://127.0.0.1:8793/kidney-care/';
(async()=>{const browser=await webkit.launch();try{
 for(const [width,height,expected] of [[820,1180,340],[1180,820,340],[882,1280,340],[1280,882,340],[768,1024,322.56],[1024,768,322.56],[390,844,343.2],[844,390,343.2],[1440,900,340]]){
  const context=await browser.newContext({viewport:{width,height}}),page=await context.newPage();
  await page.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());
  await page.route(/\/assets\/locator\.[a-f0-9]+\.css$/,r=>r.fulfill({contentType:'text/css',body:fs.readFileSync('assets/locator.css','utf8')}));
  await page.goto(base+'?fa=1&show=hd,pd,kt',{waitUntil:'domcontentloaded'});await page.locator('#lc-app.lc-ready').waitFor();
  if(await page.locator('#lc-tab-r').isVisible() && !await page.locator('#lc-details').evaluate(e=>e.classList.contains('atl-open'))){if(await page.locator('.atl-x').isVisible())await page.locator('.atl-x').click();await page.locator('#lc-tab-r').click();}
  const panel=page.locator('#lc-details');const box=await panel.boundingBox();assert(Math.abs(box.width-expected)<1,`${width}x${height}: width ${box.width}, expected ${expected}`);
  for(const selected of [true,false]){
   for(const tile of await page.locator('#lc-show button[data-type]').all()){
    await tile.scrollIntoViewIfNeeded();if((await tile.getAttribute('aria-pressed')==='true')!==selected){await tile.focus();await tile.press('Space')}
    const fit=await tile.evaluate(e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return{w:r.width,h:r.height,scroll:e.scrollWidth,client:e.clientWidth,children:[...e.querySelectorAll('.lc-show-label,.lc-show-count')].map(c=>{const b=c.getBoundingClientRect();return{left:b.left-r.left,right:r.right-b.right,scroll:c.scrollWidth,client:c.clientWidth}}),padding:parseFloat(s.paddingRight)}});
    assert(fit.w>=44&&fit.h>=44);assert(fit.scroll<=fit.client+1);for(const c of fit.children){assert(c.left>=fit.padding-1&&c.right>=fit.padding-1,JSON.stringify({width,height,fit}));assert(c.scroll<=c.client+1)}
   }
  }
  const fit=await panel.evaluate(e=>({scroll:e.scrollWidth,client:e.clientWidth}));assert(fit.scroll<=fit.client+1);
  await context.close();console.log('PASS portrait-matched Filters, padded labels/counts, selected/unselected, keyboard,44px',width,height,box.width);
 }
}finally{await browser.close();await closeAll()}})().catch(e=>{console.error(e);process.exitCode=1});
