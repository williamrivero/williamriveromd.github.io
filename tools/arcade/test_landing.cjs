const {chromium}=require('playwright');
(async()=>{
const browser=await chromium.launch({headless:true,...(process.env.ARCADE_BROWSER?{executablePath:process.env.ARCADE_BROWSER}:{})});
const page=await browser.newPage({viewport:{width:1440,height:1000}});
const errors=[];page.on('pageerror',e=>errors.push(e.message));
await page.goto((process.env.ARCADE_URL || 'http://127.0.0.1:8765/renal-arcade.html'));
await page.waitForTimeout(900);
const assert=(x,m)=>{if(!x)throw Error(m)};
assert(await page.locator('.game-card').count()===13,'13 game cards');
assert(await page.locator('.favorite-game').count()===13,'favorites intact');
assert(await page.locator('.al-number').allTextContents().then(x=>x.join(',')==='5,4,2,2'),'counts');
for(let i=0;i<4;i++){
 await page.locator('#al-next').click();
 const preview=page.locator('.al-preview:not([hidden])');
 assert(await preview.count()===1,'one preview');
 const key=await preview.getAttribute('data-category');
 assert(await page.locator('.al-count[aria-current]').getAttribute('data-category-link')===key,'synchronized tile');
}
await page.locator('#al-prev').focus();await page.keyboard.press('Enter');
assert(await page.locator('#al-position').textContent()==='04 / 04','keyboard previous');
await page.locator('#al-pause').click();await page.mouse.move(1439,999);await page.locator('#al-pause').evaluate(e=>e.blur());
const before=await page.locator('#al-position').textContent();await page.waitForTimeout(7200);assert(await page.locator('#al-position').textContent()===before,'pause holds');
await page.locator('#al-pause').click();await page.locator('#al-pause').evaluate(e=>e.blur());await page.mouse.move(1439,999);await page.waitForTimeout(7300);assert(await page.locator('#al-position').textContent()!==before,'auto advances');
await page.emulateMedia({reducedMotion:'reduce'});await page.waitForTimeout(150);assert(await page.locator('#al-pause').isDisabled(),'reduced motion');
for(const width of [390,320,768,1440]){
 await page.setViewportSize({width,height:900});
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'no overflow '+width);
}
await page.evaluate(()=>document.documentElement.dataset.shade='epaper');await page.waitForTimeout(100);assert(await page.locator('#al-pause').isDisabled(),'epaper');
assert(!errors.length,'console errors '+errors.join(','));
const nojs=await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:900}});await nojs.goto((process.env.ARCADE_URL || 'http://127.0.0.1:8765/renal-arcade.html'));assert(await nojs.locator('.game-card').count()===13,'nojs games');assert(await nojs.locator('.al-preview:visible').count()===1,'nojs preview');
console.log('PASS: categories, counts, favorites, keyboard, pause/resume, reduced motion, E-paper, no-JS, widths 320/390/768/1440; no JS errors.');
await browser.close();
})();
