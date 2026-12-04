const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {closeAll}=require(path.join(os.homedir(),'.cache/kc-shots/perf/guard.js'));
const {webkit,chromium}=require(path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.LOCATOR_TEST_URL||'http://127.0.0.1:8793/kidney-care/';
(async()=>{try{for(const [engine,emulated] of [[chromium,false],[webkit,true]]){const browser=await engine.launch();try{for(const [width,height] of [[820,1180],[1180,820]]){
 const context=await browser.newContext({viewport:{width,height}}),page=await context.newPage();await page.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());
 await page.goto(base+'?show=hd',{waitUntil:'domcontentloaded'});await page.locator('#lc-app.lc-ready').waitFor();const id=await page.locator('#lc-list .lc-row').first().getAttribute('data-id');
 await page.goto(base+'?show=hd&c='+id+'&card=1',{waitUntil:'domcontentloaded'});await page.locator('#lc-expanded-dialog').waitFor();
 const normal=await page.locator('#lc-expanded-name').boundingBox();
 if(emulated){await page.addStyleTag({content:fs.readFileSync('assets/locator.css','utf8').split('\n').filter(l=>l.includes(':fullscreen')).join('\n').replaceAll(':fullscreen','.test-fullscreen')});await page.locator('#lc-app').evaluate(e=>e.classList.add('test-fullscreen'));}
 else{await page.locator('#lc-app').evaluate(e=>e.requestFullscreen());assert(await page.evaluate(()=>document.fullscreenElement?.id==='lc-app'));}
 const geom=await page.locator('#lc-expanded-dialog').evaluate(e=>{const app=document.querySelector('#lc-app').getBoundingClientRect(),name=e.querySelector('.lc-cn').getBoundingClientRect(),close=e.querySelector('.lc-panel-close').getBoundingClientRect(),star=e.querySelector('.lc-favorite').getBoundingClientRect();return{top:app.top,name:name.top,close:close.top,star:star.top,cw:close.width,ch:close.height,sw:star.width,sh:star.height}});
 assert(await page.locator('#lc-centers').evaluate(e=>parseFloat(getComputedStyle(e).paddingTop)>=64));
 assert(geom.name-geom.top>=64,JSON.stringify(geom));assert(geom.close-geom.top>=64);assert(geom.star-geom.top>=64);assert(geom.cw>=44&&geom.ch>=44&&geom.sw>=44&&geom.sh>=44);
 await page.locator('#lc-expanded-dialog').evaluate(e=>e.scrollTop=200);await page.waitForTimeout(100);const sticky=await page.locator('#lc-expanded-name').boundingBox();assert(sticky.y-geom.top>=64-1);
 if(emulated)await page.locator('#lc-app').evaluate(e=>e.classList.remove('test-fullscreen'));else await page.evaluate(()=>document.exitFullscreen());await page.locator('#lc-expanded-dialog').evaluate(e=>e.scrollTop=0);await page.waitForTimeout(100);assert(Math.abs((await page.locator('#lc-expanded-name').boundingBox()).y-normal.y)<2);
 await context.close();console.log('PASS fullscreen header/Close/Star clearance, sticky scroll, normalview restored',emulated?'WebKit selector emulation':'Chromium real fullscreen',width,height);
 }}finally{await browser.close()}}}finally{await closeAll()}})().catch(e=>{console.error(e);process.exitCode=1});
