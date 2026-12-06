const {chromium}=require(process.env.PLAYWRIGHT_MODULE || 'playwright');
(async()=>{
const browser=await chromium.launch({headless:true});
const page=await browser.newPage({viewport:{width:1440,height:1000}});
const errors=[]; page.on('pageerror',e=>errors.push(e.message));
await page.goto((process.env.RCM_BASE_URL || 'http://127.0.0.1:8769') + '/academy/');await page.waitForTimeout(1200);
await page.screenshot({path:'outputs/academy-desktop.png',fullPage:false});
console.log(await page.evaluate(()=>({title:getComputedStyle(document.querySelector('.rca-landing h1')).fontFamily,number:getComputedStyle(document.querySelector('.rca-count b')).fontFamily,width:document.documentElement.scrollWidth,inner:innerWidth})));
const assert=(x,m)=>{if(!x)throw Error(m)};
assert(await page.locator('.rca-count').count()===6,'six groups');
for(let i=1;i<=6;i++){await page.locator('#rca-next').click();assert(await page.locator('.rca-count[aria-current=true]').getAttribute('data-category')===String(i%6),'tile sync');assert(await page.locator('#rca-preview-label').textContent()===await page.locator('#rca-role').textContent(),'preview sync');}
await page.locator('#rca-prev').focus();await page.keyboard.press('Enter');assert(await page.locator('#rca-position').textContent()==='06 / 06','keyboard');
await page.keyboard.press('ArrowRight');assert(await page.locator('#rca-position').textContent()==='01 / 06','arrow');
await page.locator('#rca-pause').click();await page.locator('#rca-pause').evaluate(e=>e.blur());await page.mouse.move(1439,10);let before=await page.locator('#rca-position').textContent();await page.waitForTimeout(7300);assert(await page.locator('#rca-position').textContent()===before,'pause');
await page.locator('#rca-pause').click();await page.locator('#rca-pause').evaluate(e=>e.blur());await page.mouse.move(1439,10);await page.waitForTimeout(7300);assert(await page.locator('#rca-position').textContent()!==before,'auto');
await page.emulateMedia({reducedMotion:'reduce'});await page.waitForTimeout(150);assert(await page.locator('#rca-pause').isDisabled(),'reduced');
for(const width of [320,390,768,1440]){await page.setViewportSize({width,height:1000});await page.waitForTimeout(150);assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow '+width);if(width===390)await page.screenshot({path:'outputs/academy-phone.png',fullPage:false});}
await page.emulateMedia({reducedMotion:'no-preference'});await page.locator('[aria-controls=rc-appearance]:visible').first().click();await page.locator('[data-rc-theme=epaper]').click();await page.waitForTimeout(100);assert(await page.locator('#rca-pause').isDisabled(),'epaper');
assert((await page.locator('.rca-count b').allTextContents()).join(',')==='8,6,4,6,3,1','verified counts');
assert(!errors.length,errors.join(','));
const nojs=await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:900}});await nojs.goto((process.env.RCM_BASE_URL || 'http://127.0.0.1:8769') + '/academy/');assert(await nojs.locator('.rca-count').count()===6,'nojs');await nojs.locator('.rca-directory summary').click();assert(await nojs.locator('.rca-directory a.acad-track:visible').count()===28,'nojs directory');
console.log('PASS: six categories, synchronized preview/CTA/tiles, source counts, keyboard, pause/resume, reduced motion, E-paper, no-JS directory, 320/390/768/1440 layouts; no script exceptions.');
await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
