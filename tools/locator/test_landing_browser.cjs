const assert=require('node:assert/strict'),path=require('node:path'),os=require('node:os');
const {chromium}=require(path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const base=process.env.KC_TEST_ORIGIN||'http://127.0.0.1:8768';
(async()=>{const browser=await chromium.launch();try{const page=await browser.newPage({viewport:{width:1280,height:900}});const errors=[];page.on('pageerror',e=>errors.push(e.message));
await page.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());
await page.route('https://tiles.renalcarematters.com/styles/**',r=>r.fulfill({contentType:'application/json',body:JSON.stringify({version:8,sources:{},layers:[{id:'background',type:'background',paint:{'background-color':'#dce8e5'}}]})}));
await page.goto(base+'/kidney-care/');await page.locator('.dm-chip').last().waitFor();assert.equal(await page.locator('.dm-chip').count(),11);await page.getByRole('button',{name:'Pause motion',exact:true}).click();
// Focus synchronously starts at zero, increases, then settles on source records.
const total=await page.locator('#kc-landing-data').evaluate(e=>JSON.parse(e.textContent).totals[3]);const tile=page.locator('.dm-chip').nth(3);await tile.scrollIntoViewIfNeeded();
const start=await tile.evaluate(e=>{e.focus();return e.querySelector('.dm-tile-count').textContent});assert.equal(start,'0');await page.waitForTimeout(450);const interim=Number((await tile.locator('.dm-tile-count').textContent()).replaceAll(',',''));assert(interim>0&&interim<total);await page.waitForTimeout(1400);assert.equal(await tile.locator('.dm-tile-count').textContent(),total.toLocaleString('en-US'));console.log('PASS count starts at zero, increases and settles at source total');
for(const role of ['Patients & care partners','Dialysis nurses','Unit heads & owners','Nephrologists']){await page.getByRole('tab',{name:role,exact:true}).click();assert.equal(await page.locator('.dm-scenario').count(),3)}
for(const mode of ['light','dim','dark','epaper']){await page.locator('#darkToggle').click();await page.locator('[data-rc-theme="'+mode+'"]').click();await page.locator('[data-rc-close]').click();assert.equal(await page.locator('#darkToggle').count(),1)}
await page.locator('#darkToggle').click();await page.locator('[data-rc-theme="light"]').click();await page.locator('[data-rc-close]').click();
for(const width of [390,768,1280]){await page.setViewportSize({width,height:900});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));}console.log('PASS roles, appearance, responsive widths');
await page.goto(base+'/kidney-care/?show=yakap');await page.waitForURL('**/kidney-care/map/?show=yakap');await page.locator('#lc-app.lc-ready').waitFor();console.log('PASS old filtered URLs preserved');
const cases=[['travel','hd'],['dialysis','hd,pd'],['primary','yakap,gamot,tbdots'],['financial','assist-local'],['transplant','kt,laboratories,blood']];
for(const [journey,expected] of cases){await page.goto(base+'/kidney-care/map/');await page.locator('#lc-app.lc-ready').waitFor();await page.locator('[data-pathway="'+journey+'"]').click();await page.waitForFunction(types=>{const got=new URL(location.href).searchParams.get('show');return got&&got.split(',').sort().join(',')===types.split(',').sort().join(',')},expected);}
console.log('PASS five finder pathways');assert.deepEqual(errors,[]);console.log('PASS no browser runtime errors');
const reduced=await browser.newPage({reducedMotion:'reduce'});await reduced.goto(base+'/kidney-care/');await reduced.locator('.dm-chip').nth(3).focus();assert.equal(await reduced.locator('.dm-chip').nth(3).locator('.dm-tile-count').textContent(),total.toLocaleString('en-US'));console.log('PASS reduced-motion static totals');
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
