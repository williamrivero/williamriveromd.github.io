/* PHYSIOLOGY_ORIGIN=http://127.0.0.1:8873 PLAYWRIGHT_MODULE=/path/to/playwright node tools/physiology/test_landing.cjs */
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'../..'),base=process.env.PHYSIOLOGY_ORIGIN||'http://127.0.0.1:8873';
(async()=>{const browser=await chromium.launch();try{
const p=await browser.newPage({viewport:{width:1440,height:1000}});const errors=[];p.on('pageerror',e=>errors.push(e.message));
await p.addInitScript(()=>localStorage.setItem('wgmr-theme-mode','light'));
await p.goto(base+'/guides/normal-kidney-physiology.html');await p.locator('.rcm-fx-matrix').waitFor();
assert.equal(await p.locator('.rcm-fx-matrix').count(),1);assert.equal(await p.locator('.rcm-fx-particles').count(),1);
await p.locator('[data-next]').click();assert.equal(await p.locator('[data-path="1"]').isVisible(),true);assert.equal(await p.locator('[data-scene="1"]').isVisible(),true);assert.equal(await p.locator('.pl-count.is-active').getAttribute('data-count-path'),'1');
await p.waitForTimeout(750);assert.equal(await p.locator('.pl-count.is-active .pl-number').textContent(),'07');
await p.locator('[data-next]').press('End');assert.equal(await p.locator('[data-path="2"]').isVisible(),true);await p.locator('[data-next]').press('Home');assert.equal(await p.locator('[data-path="0"]').isVisible(),true);
await p.locator('[data-pause]').click();await p.locator('[data-pause]').evaluate(e=>e.blur());await p.mouse.move(0,0);await p.waitForTimeout(6800);assert.equal(await p.locator('[data-path="0"]').isVisible(),true);
await p.locator('[data-pause]').click();await p.locator('[data-pause]').evaluate(e=>e.blur());await p.mouse.move(0,0);await p.waitForTimeout(6800);assert.equal(await p.locator('[data-path="1"]').isVisible(),true);
await p.locator('[data-next]').focus();await p.waitForTimeout(6800);assert.equal(await p.locator('[data-path="1"]').isVisible(),true,'focus pauses rotation');
await p.locator('.rcm-fx-toggle').click();assert.equal(await p.locator('.rcm-fx-toggle').getAttribute('aria-pressed'),'true');await p.locator('.rcm-fx-toggle').click();
await p.locator('.pl-visual').hover();assert.equal(await p.locator('.pl-scene:not([hidden]) img').evaluate(e=>e.style.opacity),'','clinical artwork is never dissolved');await p.mouse.move(0,0);
for(const width of [320,390,768,1280,1440]){await p.setViewportSize({width,height:1000});assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'overflow at '+width);}
for(const mode of ['dim','dark','epaper','light']){await p.locator('#darkToggle').click();await p.locator('[data-rc-theme="'+mode+'"]').click();await p.locator('[data-rc-close]').click();if(['dim','epaper'].includes(mode))assert.equal(await p.locator('[data-pause]').isHidden(),true);}
await p.emulateMedia({reducedMotion:'reduce'});await p.locator('[data-pause]').waitFor({state:'hidden'});assert.deepEqual(await p.locator('.pl-number').allTextContents(),['04','07','02']);assert.equal(await p.locator('[data-pause]').isHidden(),true);await p.locator('[data-next]').click();assert.equal(await p.locator('.pl-count.is-active').getAttribute('data-count-path'),'2');
const links=await p.locator('.pl-hero a,.pl-scenarios a').evaluateAll(es=>es.map(e=>e.getAttribute('href')).filter(Boolean));for(const href of links){if(href.startsWith('#'))assert(await p.locator(href).count());else if(!/^[a-z][a-z0-9+.-]*:/i.test(href)){const local=path.resolve(root,'guides',href);assert(fs.existsSync(local)||fs.existsSync(local+'.html'),href);}}
assert.equal(await p.locator('link[rel=canonical]').getAttribute('href'),'https://renalcarematters.com/guides/normal-kidney-physiology');assert((await p.locator('meta[property="og:image"]').getAttribute('content')).endsWith('normal-kidney-physiology-landing.jpg'));
assert.equal(await p.locator('#modules .kp-mc').count(),13);assert.deepEqual(errors,[]);
const nojs=await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:1000}});await nojs.goto(base+'/guides/normal-kidney-physiology.html');assert.deepEqual(await nojs.locator('.pl-number').allTextContents(),['04','07','02']);assert.equal(await nojs.locator('.pl-controls').isHidden(),true);assert.equal(await nojs.locator('.pl-count').count(),3);
console.log('PASS: synchronized selector/artwork/counts; keyboard; pause/resume; focus pause; halo preserves diagram; 320–1440px; appearance modes; reduced motion; no-JS; links; canonical/OG; 13 modules; no runtime errors');
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exit(1)});
