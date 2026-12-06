/* Run against a plain static server. All review requests are intercepted. */
const assert=require('node:assert/strict'),path=require('node:path'),os=require('node:os');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.REVIEW_TEST_ORIGIN||'http://127.0.0.1:8769';
(async()=>{const browser=await chromium.launch();try{
const page=await browser.newPage({viewport:{width:1280,height:900}}),errors=[];let posted;
page.on('pageerror',e=>errors.push(e.message));
await page.route('**/api/reviews',r=>{if(r.request().method()==='POST'){posted=r.request().postDataJSON();return r.fulfill({json:{ok:true}})}return r.fulfill({json:{count:2,average:4.5,distribution:[0,0,0,1,1],comments:[]}})});
await page.goto(base+'/review.html');assert(await page.locator('#learn-row').isHidden());assert.match(await page.locator('#sum-body').textContent(),/2 ratings/);
for(const width of [320,390,768,1280]){await page.setViewportSize({width,height:900});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'overflow at '+width)}
await page.locator('#rl-next').click();assert.equal(await page.locator('#rl-cta').getAttribute('href'),'#improve');await page.locator('#rl-next').press('Enter');assert.equal(await page.locator('#rl-cta').getAttribute('href'),'#comment');
await page.waitForTimeout(6200);assert.equal(await page.locator('#rl-cta').getAttribute('href'),'#comment','focus pauses autoplay');
await page.locator('#rl-pause').click();assert.equal(await page.locator('#rl-pause').getAttribute('aria-pressed'),'true');
await page.locator('#role').selectOption('clinician');assert(await page.locator('#learn-row').isVisible());await page.locator('#role').selectOption('patient');assert(await page.locator('#learn-row').isHidden());
await page.locator('.stars-in.big button').first().focus();await page.keyboard.press('End');await page.locator('#improve').fill('Make the topic search easier to find.');assert.equal(await page.locator('#quote-ok').isChecked(),false);await page.locator('#submit').click();await page.locator('.thanks').waitFor();assert.equal(posted.stars,5);assert.equal(posted.quote_ok,false);assert.equal(posted.improve,'Make the topic search easier to find.');
await page.emulateMedia({reducedMotion:'reduce'});await page.reload();await page.waitForTimeout(6200);assert.equal(await page.locator('[data-review-choice="0"]').getAttribute('aria-current'),'true');assert(await page.locator('#rl-pause').isDisabled());
for(const mode of ['light','dim','dark','epaper']){await page.evaluate(m=>localStorage.setItem('wgmr-theme-mode',m),mode);await page.reload();assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1))}
for(const href of await page.locator('.rl-hero a,.rl-scenarios a').evaluateAll(as=>as.map(a=>a.getAttribute('href'))))assert(await page.locator(href).count(),'missing '+href);
const staticPage=await browser.newPage({javaScriptEnabled:false});await staticPage.goto(base+'/review.html');assert.equal(await staticPage.locator('.rl-reel a').count(),3);assert(await staticPage.locator('#rl-cta').isVisible());assert(await staticPage.locator('.rl-controls').isHidden());assert.deepEqual(errors,[]);
console.log('PASS desktop/phone layouts, selector keyboard controls and focus pause, live summary, optional fields, mocked submission and consent, reduced motion, appearance, anchors, no-JS landing, no runtime errors');
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
