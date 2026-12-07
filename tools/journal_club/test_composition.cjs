const assert = require('node:assert/strict');
let pw; try { pw = require(require('node:path').join(require('node:os').homedir(), '.cache/kc-shots/node_modules/playwright')); } catch (_) { pw = require('playwright'); }
const {chromium} = pw;
const launch = () => chromium.launch(process.env.JC_CHROME ? {channel:'chrome'} : {});
const base = process.env.JC_TEST_ORIGIN || 'http://127.0.0.1:8893';
(async () => {
 const browser = await launch();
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
  // Physiology walkthrough: one row at a time, then the appraisal; Pause, keyboard, hover hold, complete flowcharts when still.
  const papers = await page.locator('.jlpf-paper').count();
  assert(papers >= 4);
  const pos = () => page.locator('.jlpf-paper[data-on="true"]').evaluate(e => [e.getAttribute('data-title'), e.getAttribute('data-step')].join('|'));
  await page.locator('.jlpf-pause').click();
  assert.equal(await page.locator('.jlpf-pause').getAttribute('aria-pressed'),'true');
  const first = await pos();
  assert(first.endsWith('|0'));
  await page.locator('.jlpf-next').click();
  assert.equal(await pos(), first.replace(/\|0$/,'|1'));
  assert.equal(await page.locator('.jlpf-paper[data-on="true"] .jlpf-row[data-k="2"]').evaluate(e => getComputedStyle(e).visibility),'hidden');
  await page.locator('.jlpf-stage').focus();
  await page.keyboard.press('ArrowLeft');
  assert.equal(await pos(), first);
  assert.equal(await page.locator('.jlpf-paper:not([aria-hidden])').count(), 1);
  for (let i=0;i<5;i++) await page.locator('.jlpf-next').click();
  assert.notEqual((await pos()).split('|')[0], first.split('|')[0]);
  assert.match(await page.locator('.jlpf-open').getAttribute('href'), /#physiology$/);
  await page.locator('.jlpf-pause').click();
  await page.locator('.rcm-fx-toggle').click();
  assert(await page.locator('.jlpf').evaluate(e => e.classList.contains('is-still')));
  assert((await pos()).endsWith('|4'));
  assert.equal(await page.locator('.jlpf-pause').isVisible(), false);
  await page.locator('.rcm-fx-toggle').click();
  assert(!(await page.locator('.jlpf').evaluate(e => e.classList.contains('is-still'))));
  await page.locator('.jlpf-stage').hover();
  const held = await pos();
  await page.waitForTimeout(6000);
  assert.equal(await pos(), held);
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
  assert(await reduced.locator('.jlpf').evaluate(e => e.classList.contains('is-still')));
  assert.match(await reduced.locator('.jlpf-count').textContent(),/Appraisal$/);
  const staticPage = await browser.newPage({javaScriptEnabled:false,viewport:{width:390,height:900}});
  await staticPage.goto(base+'/journal-club/');
  assert(await staticPage.locator('.jlpf-open').isVisible());
  assert(await staticPage.locator('.jlpf-paper').first().locator('.jlpf-cap-vd').isVisible());
  assert.equal(await staticPage.locator('.jc-item').count(),data.reduce((n,t)=>n+t.count,0));
  assert(await staticPage.evaluate(() => document.documentElement.scrollWidth<=innerWidth+1));
  assert.deepEqual(errors,[]);
  console.log('PASS all topic previews and filters, physiology walkthrough, source totals, keyboard, effects, four widths, themes, reduced motion, no-JS, runtime errors');
 } finally { await browser.close(); }
})().catch(e => {console.error(e);process.exitCode=1});
