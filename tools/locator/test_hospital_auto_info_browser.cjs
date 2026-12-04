const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {closeAll}=require(path.join(os.homedir(),'.cache/kc-shots/perf/guard.js'));
const {webkit}=require(path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.LOCATOR_TEST_URL||'http://127.0.0.1:8793/kidney-care/';
(async()=>{const browser=await webkit.launch();try{for(const initial of [false,true]){
 const context=await browser.newContext({viewport:{width:820,height:1180}}),page=await context.newPage();let contextRequests=0;
 await page.route('**/*',r=>{if(r.request().url().includes('/hospital-context/context.'))contextRequests++;return new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort()});
 for(const stem of ['locator','locator-hospital-context'])await page.route(new RegExp('/assets/'+stem+'\\.[a-f0-9]+\\.js$'),r=>r.fulfill({contentType:'application/javascript',body:fs.readFileSync('assets/'+stem+'.js','utf8')}));
 await page.goto(base+'?show='+(initial?'hospitals':'hd'),{waitUntil:'domcontentloaded'});await page.locator('#lc-app.lc-ready').waitFor();assert.equal(await page.locator('#lc-kidney-layers button').filter({hasText:'Hospital info'}).count(),0);
 const selectedEvents=[];await page.exposeFunction('recordHospitalSelection',v=>selectedEvents.push(v));await page.evaluate(()=>window.addEventListener('lc:hospital-selection',e=>window.recordHospitalSelection(e.detail.selected)));
 assert.equal(await page.evaluate(()=>RCMLocator.isServiceSelected('hospitals')),initial);
 if(await page.locator('#lc-tab-r').getAttribute('aria-expanded')!=='true'){if(await page.locator('.atl-x').isVisible())await page.locator('.atl-x').click();await page.locator('#lc-tab-r').click()}
 const hospital=page.locator('#lc-show [data-type="hospitals"]');await hospital.scrollIntoViewIfNeeded();await hospital.click();assert.equal(await hospital.getAttribute('aria-pressed'),String(!initial));
 await hospital.focus();await hospital.press('Space');assert.equal(await hospital.getAttribute('aria-pressed'),String(initial));
 await page.waitForTimeout(100);assert.deepEqual(selectedEvents,[!initial,initial]);
 assert.equal(contextRequests,0,'selection alone does not fetch hospital classification data');
 await context.close();console.log('PASS initial/restoredURL,click,keyboard,selectionON/OFF,no manual layer,lazydata',initial);
}
 const page=await browser.newPage();const contextData=JSON.parse(fs.readFileSync('kidney-care/data/hospital-context/'+fs.readdirSync('kidney-care/data/hospital-context').find(f=>/^context\.[a-f0-9]+\.json$/.test(f))));
 await page.setContent('<script id="lc-cfg" type="application/json">{"hospitalContext":"/kidney-care/data/hospital-context/context.0123456789ab.json"}</script><div id="lc-hospital-context"></div><div id="lc-kidney-layers"></div>');
 await page.evaluate(data=>{window.lcFormatDate=v=>v;window.requests=0;window.fetch=()=>{window.requests++;return Promise.resolve({ok:true,json:()=>Promise.resolve(data)})};window.RCMLocator={isServiceSelected:()=>false,onCard:f=>window.testCard=f,onLayers:()=>{},setOverlayCredit:()=>{}}},contextData);
 await page.addScriptTag({path:'assets/locator-hospital-context.js'});await page.evaluate(()=>window.testCard({id:'432563ba',z:1,h:1}));assert.equal(await page.evaluate(()=>window.requests),0);
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('lc:hospital-selection',{detail:{selected:true}})));await page.getByText('Hospital level: Level 3 · Ownership: Government',{exact:true}).waitFor();assert.equal(await page.evaluate(()=>window.requests),1);
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('lc:hospital-selection',{detail:{selected:false}})));assert(await page.locator('#lc-hospital-context').isHidden());
 await page.evaluate(()=>window.dispatchEvent(new CustomEvent('lc:hospital-selection',{detail:{selected:true}})));assert(await page.locator('#lc-hospital-context').isVisible());assert.equal(await page.evaluate(()=>window.requests),1);assert.equal(await page.locator('#lc-kidney-layers button').count(),0);await page.close();console.log('PASS automatic matched card level/ownership, hiddenonOFF, cachedON, no manual switch');
 }finally{await browser.close();await closeAll()}})().catch(e=>{console.error(e);process.exitCode=1});
