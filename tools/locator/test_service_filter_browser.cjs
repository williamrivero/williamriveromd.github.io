/* Start a local static server, then run this WebKit regression with KC_TIMEOUT_MS=120000. */
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {closeAll}=require(path.join(os.homedir(),'.cache/kc-shots/perf/guard.js'));
const {webkit}=require(path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.LOCATOR_TEST_URL || 'http://127.0.0.1:8793/kidney-care/';
const palette=JSON.parse(fs.readFileSync('assets/locator.js','utf8').match(/var markerColors = (\{[^;]+\});/)[1]);
const rgb=hex=>'rgb('+hex.slice(1).match(/../g).map(v=>parseInt(v,16)).join(', ')+')';
function contrast(a,b){const l=s=>{const c=s.match(/[\d.]+/g).slice(0,3).map(Number).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4});return .2126*c[0]+.7152*c[1]+.0722*c[2]};return(Math.max(l(a),l(b))+.05)/(Math.min(l(a),l(b))+.05)}
(async()=>{const browser=await webkit.launch();try{
 for(const width of [390,820,1440]){
  const context=await browser.newContext({viewport:{width,height:1180}}),page=await context.newPage();
  await page.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());
  await page.goto(base+'?fa=1&show=hd,pd,kt',{waitUntil:'domcontentloaded'});
  await page.locator('#lc-app.lc-ready').waitFor();
  if(await page.locator('#lc-tab-r').isVisible()) await page.locator('#lc-tab-r').click();
  assert.equal(await page.locator('#lc-details button').filter({hasText:/^Only$/}).count(),0);
  assert.equal(await page.locator('#lc-show .lc-linkbtn').count(),0);
  assert.equal(await page.locator('#lc-area').isChecked(),true);
  assert((await page.locator('label').filter({has:page.locator('#lc-area')}).textContent()).includes('Only results'));
  const tiles=page.locator('#lc-show button[data-type]');assert.equal(await tiles.count(),11);
  for(const tile of await tiles.all())if(await tile.getAttribute('aria-pressed')!=='true'){await tile.scrollIntoViewIfNeeded();await tile.focus();await tile.press('Space')}
  assert.equal(await page.locator('#lc-show [aria-pressed="true"]').count(),11,'selection remains multi-select');
  const hd=page.locator('#lc-show [data-type="hd"]');await hd.focus();await hd.press('Space');assert.equal(await hd.getAttribute('aria-pressed'),'false');assert.equal(await page.locator('#lc-show [data-type="pd"]').getAttribute('aria-pressed'),'true');await hd.press('Space');
  for(const [theme,shade] of [['light',''],['dark',''],['dark','dim'],['light','epaper']]){
   await page.evaluate(({theme,shade})=>window.rcTheme.set(shade || theme),{theme,shade});
   const states=await tiles.evaluateAll(elements=>elements.map(e=>{const s=getComputedStyle(e),l=getComputedStyle(e.querySelector('.lc-show-label')),c=getComputedStyle(e.querySelector('.lc-show-count')),r=e.getBoundingClientRect();return{type:e.dataset.type,fill:s.backgroundColor,label:l.color,count:c.color,labelOpacity:l.opacity,countOpacity:c.opacity,check:getComputedStyle(e,'::before').content,width:r.width,height:r.height}}));
   for(const state of states){assert.equal(state.fill,shade==='epaper'?'rgb(17, 17, 17)':rgb(palette[state.type]),`${width} ${theme}/${shade} ${state.type} fill`);assert(contrast(state.fill,state.label)>=4.5,JSON.stringify(state));assert(contrast(state.fill,state.count)>=4.5,JSON.stringify(state));assert.equal(state.labelOpacity,'1');assert.equal(state.countOpacity,'1');assert(state.check.includes('✓'));assert(state.width>=44&&state.height>=44)}
  }
  await page.evaluate(()=>window.rcTheme.set('light'));
  const fit=await page.locator('.lc-filter-body').evaluate(e=>({scroll:e.scrollWidth,client:e.clientWidth}));assert(fit.scroll<=fit.client+1);
  if(width===820&&process.env.LOCATOR_TEST_SCREENSHOT){await hd.scrollIntoViewIfNeeded();await page.screenshot({path:process.env.LOCATOR_TEST_SCREENSHOT})}
  await context.close();console.log('PASS no Only, multi-select, pin fills, label/count contrast, 44px targets, themes',width);
 }
 const context=await browser.newContext(),page=await context.newPage();
 await page.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());await page.route(/\/assets\/locator\.[a-f0-9]+\.js$/,r=>r.abort());
 await page.goto(base+'?fa=1',{waitUntil:'domcontentloaded'});assert.equal(await page.locator('#lc-show button[data-type]').count(),11);assert.equal(await page.locator('#lc-show .lc-linkbtn').count(),0);
 for(const type of ['hd','pd','kt'])assert.equal(await page.locator('#lc-show [data-type="'+type+'"]').evaluate(e=>getComputedStyle(e).backgroundColor),rgb(palette[type]));
 await context.close();console.log('PASS server-rendered selected palette before hydration');
}finally{await browser.close();await closeAll()}})().catch(error=>{console.error(error);process.exitCode=1});
