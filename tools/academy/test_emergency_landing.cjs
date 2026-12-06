const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:1100}}), errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 const base=process.env.RCM_BASE_URL || 'http://127.0.0.1:8777';
 await page.addInitScript(()=>{localStorage.setItem('wgmr-theme-mode','light');localStorage.setItem('rcm-notes-tip','1');});
 await page.goto(base+'/academy/emergency-readiness.html');await page.waitForTimeout(1200);
 assert.equal(await page.locator('.rcm-fx-matrix').count(),1);assert.equal(await page.locator('.rcm-fx-particles').count(),1);
 assert.deepEqual(await page.locator('.er-number').allTextContents(),['19','13','12','1','1']);
 for(let i=0;i<5;i++){
  assert.equal(await page.locator('.er-preview:visible h2').textContent(),await page.locator('#er-current').textContent());
  assert.equal(await page.locator('.er-preview:visible a').getAttribute('href'),await page.locator('#er-selected-link').getAttribute('href'));
  await page.locator('[data-er-next]').click();
 }
 await page.locator('[data-er-prev]').focus();await page.keyboard.press('Enter');assert.equal(await page.locator('#er-position').textContent(),'05 / 05');
 await page.locator('[data-er-next]').click();
 await page.locator('[data-er-pause]').click();await page.locator('[data-er-pause]').evaluate(e=>e.blur());await page.mouse.move(1400,0);
 await page.waitForTimeout(6800);assert.equal(await page.locator('#er-position').textContent(),'01 / 05');
 await page.locator('[data-er-pause]').click();await page.locator('[data-er-pause]').evaluate(e=>e.blur());await page.mouse.move(1400,0);
 await page.waitForTimeout(6800);assert.equal(await page.locator('#er-position').textContent(),'02 / 05');
 await page.emulateMedia({reducedMotion:'reduce'});await page.locator('[data-er-prev]').click();
 await page.screenshot({path:'outputs/emergency-desktop.png'});
 for(const width of [320,390,768,1440]){await page.setViewportSize({width,height:1000});await page.waitForTimeout(100);assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow '+width);if(width===390)await page.screenshot({path:'outputs/emergency-phone.png',fullPage:true});}
 await page.locator('[data-er-next]').evaluate(e=>e.blur());await page.mouse.move(1400,0);await page.waitForTimeout(6800);assert.equal(await page.locator('#er-position').textContent(),'01 / 05');
 for(const shade of ['dim','epaper']){await page.evaluate(s=>document.documentElement.dataset.shade=s,shade);await page.waitForTimeout(100);assert(await page.locator('.rcm-fx-toggle').isHidden());}
 assert.deepEqual(errors,[]);
 const links=await page.locator('.er-hero a,.er-library a,.er-scenarios a').evaluateAll(as=>as.map(a=>a.getAttribute('href')));
 const fs=require('fs'),path=require('path');for(const href of links){if(!href || /^(https?:|mailto:|viber:|javascript:)/.test(href))continue;if(href.startsWith('#')){assert(await page.locator(href).count(),href);continue;}const local=href.startsWith('/')?href.slice(1):'academy/'+href;assert(fs.existsSync(local)||fs.existsSync(path.join(local,'index.html')),href);}
 const nojs=await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:900}});await nojs.goto(base+'/academy/emergency-readiness.html');assert.equal(await nojs.locator('.er-count').count(),5);assert.equal(await nojs.locator('.er-preview:visible').count(),1);assert(await nojs.locator('[data-er-next]').isHidden());
 await page.goto(base+'/paratus/');assert.equal(await page.locator('.er-hero').count(),1);
 console.log('PASS category/preview/CTA sync, counts, keyboard, pause/resume, reduced motion, Dim/E-paper, links, no-JS, Paratus, 320–1440px layouts, no JS errors');await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
