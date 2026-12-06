/* Capture the first model in each catalog category. Run before build_atlas.py. */
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_PATH||path.join(require('os').homedir(),'.cache/kc-shots/node_modules/playwright'));
const root=path.resolve(__dirname,'../..'),out=path.join(root,'images/atlas-thumbs');
const source=fs.readFileSync(path.join(root,'assets/atlas-3d.src.js'),'utf8');
const groups=new Map();
for(const m of source.matchAll(/id: '([^']+)', set: '([^']+)', title:/g))if(!groups.has(m[2]))groups.set(m[2],m[1]);
if(!groups.size)throw Error('No model categories found');
(async()=>{
 let browser,context,page,timedOut=false;
 const limit=setTimeout(()=>{timedOut=true;browser?.close().catch(()=>{});},180000);
 try{
  browser=await chromium.launch({headless:true,timeout:30000});
  if(timedOut)throw Error('Preview time limit exceeded');
  context=await browser.newContext({viewport:{width:1440,height:1000},deviceScaleFactor:1});
  page=await context.newPage();page.setDefaultTimeout(25000);
  await page.route('https://renalcarematters.com/**',async r=>{
   let p=new URL(r.request().url()).pathname;
   let f=path.join(root,p.endsWith('/')?p+'index.html':p);if(!path.extname(f))f+='.html';
   if(fs.existsSync(f)&&fs.statSync(f).isFile())return r.fulfill({path:f});
   return r.continue();
  });
  await page.goto('https://renalcarematters.com/guides/nephrology-atlas-3d',{waitUntil:'domcontentloaded'});
  await page.locator('.m3-canvas canvas').waitFor();
  // Capture the viewer, including numbered labels; reserve a separate identity strip.
  fs.mkdirSync(out,{recursive:true});
  for(const [group,id] of groups){
   await page.locator(`.m3-pick[data-id="${id}"]`).click();
   await page.waitForFunction(id=>document.querySelector('.m3-pick.on')?.dataset.id===id && !document.querySelector('[data-loading]') && document.querySelectorAll('.m3-dot').length>0,id);
   await page.locator('.m3-stage').scrollIntoViewIfNeeded();
   await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
   const png=await page.locator('.m3-stage').screenshot({animations:'disabled'});
   const logo=fs.readFileSync(path.join(root,'brand/care-loop-v2/master/rcm-symbol-color.svg'),'base64');
   const data=await page.evaluate(async ({png,logo})=>{
    async function img(src){const i=new Image();i.src=src;await i.decode();return i;}
    const scene=await img('data:image/png;base64,'+png),mark=await img('data:image/svg+xml;base64,'+logo);
    const c=document.createElement('canvas');c.width=960;c.height=540;
    const g=c.getContext('2d');g.fillStyle='#eef1f0';g.fillRect(0,0,960,540);
    const scale=Math.min(960/scene.width,492/scene.height),w=scene.width*scale,h=scene.height*scale;
    g.drawImage(scene,(960-w)/2,(492-h)/2,w,h);
    g.fillStyle='#FAF7F0';g.fillRect(0,492,960,48);g.drawImage(mark,12,500,32,32);
    g.fillStyle='#071B42';g.font='16px sans-serif';g.fillText('Renal Care Matters · 3D model preview · Not to scale',56,522);
    return c.toDataURL('image/webp',.82);
   },{png:png.toString('base64'),logo});
   if(!data.startsWith('data:image/webp;base64,'))throw Error('WebP encoding unavailable');
   const bytes=Buffer.from(data.split(',')[1],'base64');
   if(bytes.length>300*1024)throw Error(id+' preview exceeds 300 KB');
   const hash=crypto.createHash('sha1').update(bytes).digest('hex').slice(0,8);
   fs.writeFileSync(path.join(out,`model-${id}.${hash}.webp`),bytes);
   console.log(`${group}: model-${id}.${hash}.webp (${Math.round(bytes.length/1024)} KB)`);
  }
 }finally{
  clearTimeout(limit);
  await page?.close().catch(()=>{});
  await context?.close().catch(()=>{});
  await browser?.close().catch(()=>{});
 }
 if(timedOut)throw Error('Preview time limit exceeded');
})().catch(e=>{console.error(e);process.exitCode=1});
