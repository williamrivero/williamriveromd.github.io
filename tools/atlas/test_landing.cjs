/* Catalog and browser regression checks for the overview and five section pages.
 * --static checks catalog integrity without launching a browser.
 * Screenshots use Chromium; every context/browser closes in finally. */
const fs=require('fs'),path=require('path'),assert=require('assert');
const root=path.resolve(__dirname,'../..');
const shots=process.env.ATLAS_SHOTS||'/Volumes/Lexar/GitHub/atlas-sections-landing-shots';
const slugs=['illustrations','3d','pathology','radiology','videos'];
const pages=[{slug:'overview',file:'atlas/index.html',url:'/atlas/',total:365},...slugs.map((slug,i)=>({slug,file:`guides/nephrology-atlas-${slug}.html`,url:`/guides/nephrology-atlas-${slug}`,total:[219,20,48,36,42][i]}))];
function json(html,id){const m=html.match(new RegExp(`<script type="application/json" id="${id}">([\\s\\S]*?)</script>`));assert(m,id);return JSON.parse(m[1])}
for(const item of pages){
 const raw=fs.readFileSync(path.join(root,item.file),'utf8'),html=raw.replace(/<template[\s\S]*?<\/template>/g,'');
 const cats=json(html,'at-categories');item.cats=cats;
 assert.equal(cats.reduce((n,c)=>n+c.count,0),item.total,item.slug+' total');
 assert.equal((html.match(/class="at-hero"/g)||[]).length,1);
 assert.equal((html.match(/<h1\b/g)||[]).length,1);
 assert.equal((html.match(/class="at-count(?: is-active)?"/g)||[]).length,cats.length);
 assert.equal((html.match(/class="at-scenario-grid"/g)||[]).length,1);
 for(const c of cats){assert(c.count>0);if(c.image.startsWith('/'))assert(fs.existsSync(path.join(root,c.image.split('?')[0])),c.image);
  if(item.slug!=='overview')assert.equal(c.href,c.sampleUrl);
 }
 if(['pathology','radiology','videos'].includes(item.slug)){
  const d=json(raw,item.slug==='videos'?'va-data':'rx-data');
  for(const c of cats){const members=d.cases.filter(v=>v.g===c.key);assert.equal(c.count,members.length);assert(members.some(v=>'#'+v.id===c.href));}
 }
 if(item.slug==='3d'){
  const src=fs.readFileSync(path.join(root,'assets/atlas-3d.src.js'),'utf8');
  const models=[...src.matchAll(/id: '([^']+)', set: '([^']+)', title:/g)];
  for(const c of cats){assert.equal(c.count,models.filter(m=>m[2]===c.title).length);assert(models.some(m=>'#'+m[1]===c.href));}
 }
 if(item.slug==='illustrations'){
  const cards=[...raw.matchAll(/class="al-cat" data-tab="([^"]+)"[\s\S]*?class="al-cat-n">(\d+)/g)];
  for(const c of cats){assert.equal(c.count,+cards.find(m=>m[1]===c.key)[2]);assert(raw.includes("id:'"+c.href.slice(1)+"'"));}
  assert(html.includes('id="al-hero-search"'));assert(html.includes('Recently added'));assert(html.includes('/assets/atlas-app.'));
 }
 assert(html.includes('canonical'));assert(html.includes('og:image'));
 console.log('PASS catalog',item.slug,cats.length+' categories',item.total+' items');
}
if(process.argv.includes('--static'))process.exit(0);
const {chromium}=require(process.env.PLAYWRIGHT_PATH||path.join(require('os').homedir(),'.cache/kc-shots/node_modules/playwright'));
(async()=>{
 let browser;const contexts=new Set();let timedOut=false;
 const limit=setTimeout(()=>{timedOut=true;browser?.close()},240000);
 async function context(options={}){
  const c=await browser.newContext({viewport:{width:1440,height:1000},...options});contexts.add(c);
  await c.route('https://renalcarematters.com/**',async r=>{
   let pathname=new URL(r.request().url()).pathname;
   let file=path.join(root,pathname.endsWith('/')?pathname+'index.html':pathname);
   if(!path.extname(file))file+='.html';
   if(fs.existsSync(file)&&fs.statSync(file).isFile())return r.fulfill({path:file});
   return r.continue();
  });return c;
 }
 try{
  browser=await chromium.launch({headless:true});fs.mkdirSync(shots,{recursive:true});
  for(const item of pages){
   const c=await context(),p=await c.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));
   await p.addInitScript(()=>localStorage.setItem('wgmr-theme-mode','light'));
   await p.goto('https://renalcarematters.com'+item.url,{waitUntil:'domcontentloaded'});
   await p.locator('.rcm-fx-matrix').waitFor();await p.evaluate(()=>document.fonts.ready);
   for(const width of [1440,375]){
    await p.setViewportSize({width,height:1000});await p.waitForTimeout(200);
    const layout=await p.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth,matrices:document.querySelectorAll('.rcm-fx-matrix').length,particles:document.querySelectorAll('.rcm-fx-particles').length,gradient:getComputedStyle(document.querySelector('.at-hero h1 em')).backgroundImage,fill:getComputedStyle(document.querySelector('.at-hero h1 em')).webkitTextFillColor}));
    assert(!layout.overflow,item.slug+' overflow '+width);assert.equal(layout.matrices,1);assert.equal(layout.particles,1);assert(layout.gradient.includes('linear-gradient'));assert.equal(layout.fill,'rgba(0, 0, 0, 0)');
    if(item.slug!=='overview'){
     const footer=await p.locator('.at-section-footer').evaluate(e=>({z:+getComputedStyle(e).zIndex,bg:getComputedStyle(e).backgroundColor}));
     assert(footer.z>0);assert.equal(footer.bg,'rgb(16, 42, 55)');
    }
    if(item.slug==='illustrations'){
     const input=p.locator('#al-hero-search');
     assert.equal(await input.getAttribute('aria-label'),'Search the whole Atlas');
     assert.equal(await input.getAttribute('placeholder'),width===375?'Search 219 illustrations':'Search all 219 illustrations: a structure, disease, drug or trial');
    }
    if(item.slug!=='overview')await p.screenshot({path:path.join(shots,item.slug+(width===1440?'-desktop':'-phone')+'.png'),fullPage:false});
   }
   await p.setViewportSize({width:1440,height:1000});
   await p.locator('#at-next').focus();await p.keyboard.press('Enter');assert.equal(await p.locator('#at-category').textContent(),item.cats[1].title);
   assert.equal(await p.locator('#at-selected').getAttribute('href'),item.cats[1].href);
   await p.locator('#at-prev').click();assert.equal(await p.locator('#at-category').textContent(),item.cats[0].title);
   await p.locator('#at-pause').click();assert.equal(await p.locator('#at-pause').getAttribute('aria-pressed'),'true');
   await p.locator('.rcm-fx-toggle').click();assert.equal(await p.locator('.rcm-fx-toggle').getAttribute('aria-pressed'),'true');
   await p.locator('.rcm-fx-toggle').click();assert.equal(await p.locator('.rcm-fx-toggle').getAttribute('aria-pressed'),'false');
   for(let i=0;i<item.cats.length;i++){
    assert.equal(await p.locator('#at-image').getAttribute('src'),item.cats[i].image);
    await p.waitForFunction(()=>{const i=document.getElementById('at-image');return i.complete&&i.naturalWidth>0});
    await p.locator('#at-next').click();
   }
   if(item.slug!=='overview'){
    await p.locator('#at-sample-link').click();assert.equal(new URL(p.url()).hash,item.cats[0].sampleUrl);
   }
   await p.evaluate(()=>window.rcTheme.set('dim'));await p.waitForFunction(()=>document.querySelector('.at-hero').classList.contains('rcm-fx-still'));
   await p.evaluate(()=>window.rcTheme.set('light'));
   await p.evaluate(()=>document.documentElement.dataset.motion='off');await p.waitForFunction(()=>document.querySelector('.at-hero').classList.contains('rcm-fx-still'));
   await p.evaluate(()=>delete document.documentElement.dataset.motion);
   await p.emulateMedia({reducedMotion:'reduce'});await p.locator('#at-pause').click();await p.locator('#at-next').click();
   const current=await p.locator('#at-category').textContent();await p.mouse.move(1400,950);await p.locator('.at-hero h1').click();await p.waitForTimeout(7200);assert.equal(await p.locator('#at-category').textContent(),current);
   await p.evaluate(()=>window.rcTheme.set('epaper'));assert.equal(await p.locator('.rcm-fx-matrix').evaluate(e=>getComputedStyle(e).display),'none');
   await p.emulateMedia({media:'print'});assert.equal(await p.locator('.at-controls').evaluate(e=>getComputedStyle(e).display),'none');
   assert.deepEqual(errors,[],item.slug+' JS errors');await c.close();contexts.delete(c);
   const plain=await context({javaScriptEnabled:false,viewport:{width:375,height:900}}),n=await plain.newPage();await n.goto('https://renalcarematters.com'+item.url,{waitUntil:'domcontentloaded'});
   assert.equal(await n.locator('.at-count').count(),item.cats.length);assert.equal(await n.locator('.at-scenario-grid a').count(),3);assert(await n.locator('#at-image').isVisible());await plain.close();contexts.delete(plain);
   console.log('PASS browser',item.slug);
  }
 }finally{clearTimeout(limit);for(const c of contexts)await c.close().catch(()=>{});await browser?.close();}
 assert(!timedOut,'Browser checks exceeded internal time limit');
})().catch(e=>{console.error(e);process.exitCode=1});
