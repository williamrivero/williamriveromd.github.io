const assert = require('node:assert/strict');
const {chromium} = require(require('node:path').join(require('node:os').homedir(), '.cache/kc-shots/node_modules/playwright'));
const base = process.env.JC_TEST_ORIGIN || 'http://127.0.0.1:8893';
(async () => {
 const browser = await chromium.launch();
 try {
  const page = await browser.newPage({viewport:{width:1440,height:1100},reducedMotion:'no-preference'});
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  await page.goto(base + '/journal-club/');
  await page.locator('.rcm-fx-matrix').waitFor();
  await page.locator('#darkToggle').click();
  await page.locator('[data-rc-theme="light"]').click();
  await page.locator('[data-rc-close]').click();
  await page.addStyleTag({content:'html{scroll-behavior:auto!important}'});
  await page.screenshot({path:'../journal-club-initial.png'});
  const data = await page.locator('#jl-data').evaluate(e => JSON.parse(e.textContent));
  assert.equal(await page.locator('.rcm-fx-matrix').count(), 1);
  assert.equal(await page.locator('.rcm-fx-particles').count(), 1);
  assert.equal(data.reduce((n,t) => n+t.count,0), await page.locator('.jc-item').count());
  await page.locator('#jl-pause').click();
  for (const t of data) {
   assert.equal(await page.locator('#jl-topic').textContent(),t.label);
   assert.equal(await page.locator('#jl-paper-title').textContent(),t.title);
   assert.equal(await page.locator('#jl-paper-link').getAttribute('href'),t.href);
   await page.locator('#jl-topic-link').click();
   assert.equal(await page.locator('.jc-item:not(.is-out)').count(),t.count);
   await page.locator('#jl-next').click();
  }
  await page.locator('.jl-primary').click();
  assert.equal(await page.locator('.jc-item:not(.is-out)').count(),data.reduce((n,t) => n+t.count,0));
  await page.locator('#jl-prev').focus();
  await page.keyboard.press('Enter');
  assert.equal(await page.locator('#jl-topic').textContent(), data.at(-1).label);
  console.log(await page.evaluate(() => ({dataset:{...document.documentElement.dataset},reduce:matchMedia('(prefers-reduced-motion:reduce)').matches,saveData:navigator.connection?.saveData})));
  await page.evaluate(() => scrollTo(0,0));
  await page.screenshot({path:'../journal-club-initial.png'});
  await page.locator('.rcm-fx-toggle').click();
  assert.equal(await page.locator('.rcm-fx-toggle').getAttribute('aria-pressed'),'true');
  await page.locator('.rcm-fx-toggle').click();
  await page.locator('.jl-visual').hover();
  assert.equal(await page.locator('#jl-paper-title').isVisible(),true);
  await page.mouse.move(0,0);
  await page.locator('#jl-next').click();
  for (const width of [1440,768,390,320]) {
   await page.setViewportSize({width,height:1100});
   await page.evaluate(() => scrollTo(0,0));
   await page.waitForTimeout(250);
   assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth+1), 'overflow at '+width);
   await page.screenshot({path:'../journal-club-'+width+'.png'});
  }
  for (const shade of ['light','dark','dim','epaper']) {
   await page.evaluate(s => {document.documentElement.dataset.shade=s; document.documentElement.dataset.theme=s==='light'?'light':'dark'},shade);
   assert(await page.locator('#jl-title').isVisible());
  }
  const reduced = await browser.newPage({reducedMotion:'reduce'});
  await reduced.goto(base+'/journal-club/');
  assert.equal(await reduced.locator('#jl-topic-count strong').textContent(),String(data[0].count));
  await reduced.waitForTimeout(7200);
  assert.equal(await reduced.locator('#jl-topic').textContent(),data[0].label);
  const staticPage = await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:900}});
  await staticPage.goto(base+'/journal-club/');
  assert(await staticPage.locator('#jl-paper-link').isVisible());
  assert.equal(await staticPage.locator('.jc-item').count(),data.reduce((n,t)=>n+t.count,0));
  assert(await staticPage.evaluate(() => document.documentElement.scrollWidth<=innerWidth+1));
  assert.deepEqual(errors,[]);
  console.log('PASS all topic previews and filters, source totals, keyboard, effects, four widths, themes, reduced motion, no-JS, runtime errors');
 } finally { await browser.close(); }
})().catch(e => {console.error(e);process.exitCode=1});
