// Kasama browser test. Run: NODE_PATH=/opt/npm-tools/node_modules node tools/arcade/test_kasama.cjs
// Chromium only; browser closed in finally; 180 s internal limit. SHOTS_DIR set => screenshots written there.
const http=require('node:http'),fs=require('node:fs'),path=require('node:path');
const {chromium}=require('playwright');
const root=path.resolve(__dirname,'../..');
const SHOTS=process.env.SHOTS_DIR||'';
const fails=[];let checks=0;
function ok(c,m){checks++;if(!c){fails.push(m);console.log('FAIL: '+m);}}
const hardStop=setTimeout(()=>{console.log('FAIL: 180 s limit reached');process.exit(2);},180000);
const MIME={'.html':'text/html','.js':'text/javascript','.css':'text/css','.svg':'image/svg+xml','.json':'application/json','.webp':'image/webp'};
const server=http.createServer((req,res)=>{
  const p=decodeURIComponent(req.url.split('?')[0]);let f=path.join(root,p);
  if(!f.startsWith(root)){res.writeHead(403).end();return;}
  try{if(fs.statSync(f).isDirectory())f=path.join(f,'index.html');const b=fs.readFileSync(f);res.writeHead(200,{'content-type':MIME[path.extname(f)]||'application/octet-stream'}).end(b);}
  catch(e){res.writeHead(404).end('nf');}
});
const CUES='tap page sip glass pour rattle lid scale chop sizzle engine coins door hum chime tick pencil bell step sigh birds buzz water hold motifthin motiffull'.split(' ');
async function launch(){
  const o={args:['--no-sandbox']};
  try{return await chromium.launch({...o,channel:'chrome'});}
  catch{try{return await chromium.launch(o);}catch{return await chromium.launch({...o,executablePath:'/usr/bin/google-chrome'});}}
}
let browser,origin;const errors=[],external=[];
async function open(opts,q,init){
  const ctx=await browser.newContext({viewport:{width:390,height:844},serviceWorkers:'block',...opts});
  if(init)await ctx.addInitScript(init);
  const page=await ctx.newPage();
  page.on('pageerror',e=>errors.push(String(e)));
  page.on('console',m=>{if(m.type()==='error')errors.push(m.text());});
  page.on('request',r=>{if(!r.url().startsWith(origin)&&!r.url().startsWith('data:')&&!r.url().startsWith('blob:'))external.push(r.url());});
  await page.goto(origin+'/kasama/?'+q);
  return {ctx,page};
}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const scr=p=>p.evaluate(()=>document.body.dataset.screen);
const chap=p=>p.evaluate(()=>Number(document.body.dataset.chapter));
const bi=p=>p.evaluate(()=>window.KASAMA_DEBUG.beatIndex());
const noOver=p=>p.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1);
async function press(page,kb,i){
  if(!kb){await page.click('#cont');return;}
  await page.keyboard.press(i%2?'Space':'Enter');
}
async function begin(page,kb){
  if(kb){for(let i=0;i<30&&!(await page.evaluate(()=>document.activeElement&&document.activeElement.id==='begin'));i++)await page.keyboard.press('Tab');await page.keyboard.press('Enter');}
  else await page.click('#begin');
}
// plays until screen === target (or chapter reaches stopChapter as a card)
async function play(page,kb,until,opts){
  opts=opts||{};let waited=false,tasks=0;
  for(let i=0;i<500;i++){
    const s=await scr(page);
    if(until(s,await chap(page)))return {tasks};
    if(s==='play'&&await page.evaluate(()=>document.body.dataset.task==='1')){
      tasks++;
      if(opts.waitFirst&&!waited){waited=true;
        await page.waitForSelector('#taskbox[data-done="1"]',{timeout:5000}).catch(()=>ok(false,'task did not resolve on its own'));
      }
    }
    await press(page,kb,i);await sleep(55);
  }
  return {tasks};
}
(async()=>{
  await new Promise(r=>server.listen(0,'127.0.0.1',r));origin='http://127.0.0.1:'+server.address().port;
  browser=await launch();
  try{
    // (a) Continue only, finishing on the closing screen; first task left to resolve by itself
    {const {ctx,page}=await open({},'fast=1&debug=1');
     ok(await page.$eval('#begin',e=>/Begin/.test(e.textContent)),'a: Begin shown on a fresh start');
     await begin(page,false);
     const r=await play(page,false,s=>s==='closing',{waitFirst:true});
     ok(await scr(page)==='closing','a: reached closing');ok(r.tasks>=11,'a: saw the task beats ('+r.tasks+')');
     await ctx.close();}
    // (b) keyboard only
    {const {ctx,page}=await open({},'fast=1&debug=1');
     await begin(page,true);
     ok(await page.evaluate(()=>document.activeElement.id==='cont'),'b: focus lands on Continue after Begin');
     await play(page,true,s=>s==='closing');
     ok(await scr(page)==='closing','b: keyboard play reached closing');
     await ctx.close();}
    // (c) rapid taps never skip or double advance (normal speed)
    {const {ctx,page}=await open({},'debug=1');
     await begin(page,false);await page.click('#cont');
     await page.evaluate(()=>KASAMA_DEBUG.jump(1,2));
     const before=await bi(page);
     await page.evaluate(()=>{for(let i=0;i<20;i++)document.getElementById('cont').click();});
     const after=await bi(page);
     ok(after-before===1,'c: 20 instant taps advanced by '+(after-before));
     ok(await page.evaluate(()=>document.body.dataset.task==='1'),'c: landed on the task, not past it');
     await page.evaluate(()=>{for(let i=0;i<20;i++)document.getElementById('cont').click();});
     ok(await bi(page)===after,'c: taps on an active task do not advance');
     await ctx.close();}
    // (d) storage blocked
    {const {ctx,page}=await open({},'fast=1&debug=1',()=>{Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked');}});});
     await begin(page,false);await play(page,false,(s,c)=>s==='card'&&c===2);
     ok(await chap(page)===2,'d: plays to chapter 2 with storage blocked');await ctx.close();}
    // (e) no AudioContext
    {const {ctx,page}=await open({},'fast=1&debug=1',()=>{delete window.AudioContext;delete window.webkitAudioContext;window.AudioContext=undefined;window.webkitAudioContext=undefined;});
     const a=await page.getAttribute('#mute','aria-pressed');await page.click('#mute');
     ok(await page.getAttribute('#mute','aria-pressed')!==a,'e: mute toggles without audio');
     await begin(page,false);await play(page,false,(s,c)=>s==='card'&&c===2);
     ok(await chap(page)===2,'e: plays to chapter 2 without audio');await ctx.close();}
    // (e2) every cue plays, none after mute
    {const {ctx,page}=await open({},'fast=1&debug=1');
     ok(await page.evaluate(()=>KASAMA_AUDIO.played().length)===0,'e2: silent before the first gesture');
     await begin(page,false);await play(page,false,s=>s==='closing');
     const got=await page.evaluate(()=>KASAMA_AUDIO.played());
     CUES.forEach(c=>ok(got.indexOf(c)>=0,'e2: cue played: '+c));
     await page.click('#mute');const n=await page.evaluate(()=>KASAMA_AUDIO.played().length);
     await page.click('#to-title');await page.click('#begin');await sleep(120);
     ok(await page.evaluate(()=>KASAMA_AUDIO.played().length)===n,'e2: no new cue after muting');
     await ctx.close();}
    // (f) layout across widths and themes
    for(const w of [320,390,768,1440])for(const th of ['light','dim','dark']){
      const {ctx,page}=await open({viewport:{width:w,height:w<500?740:900}},'fast=1&debug=1',`try{localStorage.setItem('wgmr-theme-mode','${th}')}catch(e){}`);
      const tag=w+'/'+th;ok(await noOver(page),'f: no overflow on title '+tag);
      await page.click('#begin');await sleep(80);ok(await noOver(page),'f: no overflow on card '+tag);
      for(const [c,i] of [[1,2],[1,3],[2,2],[4,2],[10,8]]){
        await page.evaluate(([c,i])=>KASAMA_DEBUG.jump(c,i),[c,i]);await sleep(60);
        ok(await noOver(page),'f: no overflow on '+c+'.'+i+' '+tag);}
      const ratio=await page.evaluate(()=>{
        const rgb=s=>s.match(/[\d.]+/g).slice(0,3).map(Number),lum=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4);};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2]);};
        const bg=rgb(getComputedStyle(document.body).backgroundColor);
        const r=sel=>{const e=document.querySelector(sel);const l1=lum(rgb(getComputedStyle(e).color)),l2=lum(bg);return (Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05);};
        return Math.min(r('#caption'),r('.footnote'));});
      ok(ratio>=4.5,'f: caption contrast '+ratio.toFixed(2)+' '+tag);
      await ctx.close();}
    // (g) rotate mid-task
    {const {ctx,page}=await open({},'fast=1&debug=1');
     await page.click('#begin');await page.click('#cont');
     await page.evaluate(()=>KASAMA_DEBUG.jump(1,3));await sleep(60);
     await page.setViewportSize({width:844,height:390});await sleep(100);
     ok(await noOver(page),'g: no overflow after rotation');
     for(let i=0;i<4;i++){await page.click('#taskbox .task button');await sleep(60);}
     ok(await page.$('#taskbox[data-done="1"]')!==null,'g: task finishes after rotation');
     await ctx.close();}
    // (h) reduced motion: nothing runs
    {const {ctx,page}=await open({reducedMotion:'reduce'},'debug=1');
     const run=()=>page.evaluate(()=>document.getAnimations().filter(a=>a.playState==='running').length);
     await sleep(150);ok(await run()===0,'h: no animation on title');
     await page.click('#begin');await sleep(150);ok(await run()===0,'h: no animation on chapter card');
     await page.evaluate(()=>KASAMA_DEBUG.jump(1,3));await sleep(150);ok(await run()===0,'h: no animation on a task');
     await page.click('#taskbox .task button');await sleep(150);ok(await run()===0,'h: no animation after an attempt');
     ok(await page.evaluate(()=>[...document.querySelectorAll('.k-ink')].every(e=>getComputedStyle(e).strokeDashoffset==='0px')),'h: drawings finished and still');
     await ctx.close();}
    // (h2) motion allowed, normal speed
    {const {ctx,page}=await open({},'debug=1');
     await page.click('#begin');await page.click('#cont');await sleep(300);
     await page.evaluate(()=>KASAMA_DEBUG.jump(1,3));await sleep(500);
     ok(await page.evaluate(()=>document.getAnimations().some(a=>a.playState==='running')),'h2: idle life runs while a panel is on screen');
     await page.click('#taskbox .task button');await sleep(300);
     ok((await page.$$('.k-scribble path')).length>0,'h2: scribble after the first failed attempt');
     for(let i=0;i<3;i++){await page.click('#taskbox .task button');await sleep(120);}
     await page.waitForSelector('#taskbox[data-done="1"]',{timeout:3000});await sleep(1100);
     ok((await page.$$('.k-scribble path')).length===0,'h2: scribble cleared after the task ends');
     await page.evaluate(()=>KASAMA_DEBUG.jump(4,2));await sleep(300);
     ok(await page.$('.panel.flood')!==null,'h2: flashback panel carries the flood class');
     await page.click('#taskbox .task button');await sleep(200);
     ok((await page.$$('.k-scribble path')).length===0,'h2: no scribble in a then task');
     await sleep(1200);await page.click('#cont');await sleep(300);await page.click('#cont');await sleep(1000);
     ok(await page.evaluate(()=>{const cur=document.querySelector('.panel:not(.leaving)');
       return document.getAnimations().every(a=>{const t=a.effect&&a.effect.target,p=t&&t.closest&&t.closest('.panel');return a.playState!=='running'||!p||p===cur;});}),'h2: nothing from a left scene keeps running');
     ok(await page.evaluate(()=>document.querySelectorAll('.panel').length===1),'h2: old panels removed');
     await ctx.close();}
    // (i) resume
    {const {ctx,page}=await open({},'fast=1&debug=1');
     await page.click('#begin');await play(page,false,(s,c)=>s==='card'&&c===4);
     await page.reload();
     ok(await page.$eval('#begin',e=>/Continue/.test(e.textContent)),'i: Continue offered after reload');
     await page.click('#begin');
     ok(await scr(page)==='card'&&await chap(page)===4,'i: resumes at chapter 4');
     const st=await page.evaluate(()=>JSON.parse(localStorage.getItem('kasama-progress-v1')));
     ok(Object.keys(st).sort().join()==='chapter,sound'&&st.chapter===4,'i: saved state is only chapter and sound');
     await ctx.close();}
    // (j) raster scenes: both layers load, no wash at color 0; code-drawn kitchen flashback still works
    {const {ctx,page}=await open({},'fast=1&debug=1');
     await page.click('#begin');
     const loaded=async()=>{await sleep(500);return page.evaluate(async()=>{
       const imgs=[...document.querySelectorAll('.panel:not(.leaving) image:not(.k-fb)')];
       const r=await Promise.all(imgs.map(i=>fetch(i.getAttribute('href')).then(x=>x.ok&&x.headers.get('content-type')==='image/webp')));
       return {n:imgs.length,allOk:r.every(Boolean),wash:document.querySelectorAll('.panel:not(.leaving) .k-wash:not(.k-fb)').length};});};
     await page.evaluate(()=>KASAMA_DEBUG.jump(3,4));
     const sc=await loaded();
     ok(sc.n===1&&sc.allOk,'j: scale scene loads its line image ('+sc.n+')');ok(sc.wash===0,'j: color 0 scene shows no wash image');
     await page.evaluate(()=>KASAMA_DEBUG.jump(8,4));
     const cl=await loaded();
     ok(cl.n===2&&cl.allOk,'j: classroom flashback loads picture and line');ok(cl.wash===1,'j: classroom flashback shows the wash image');
     ok(await page.evaluate(()=>!!document.querySelector('.panel.flood .k-raster')),'j: flood panel holds the raster scene');
     await page.evaluate(()=>KASAMA_DEBUG.jump(4,2));await sleep(400);
     ok(await page.evaluate(()=>{const r=KASAMA_ART.isRaster('kitchen');return document.querySelector('.panel.flood .k-ink')!==null&&(r||(document.querySelector('.panel.flood .k-ink[pathLength]')!==null&&!document.querySelector('.panel.flood .k-img')));}),'j: kitchen flashback still draws (code-drawn until its picture arrives)');
     await ctx.close();}
    // (k) overlays: the clock scene's second hand starts after the picture has faded in, stops when the scene is left
    {const {ctx,page}=await open({},'debug=1');
     const ovRun=()=>page.evaluate(()=>document.getAnimations().filter(a=>a.playState==='running'&&a.effect&&a.effect.target&&a.effect.target.closest&&a.effect.target.closest('.panel:not(.leaving) .k-ov')).map(a=>a.animationName));
     await page.click('#begin');await page.click('#cont');
     await page.evaluate(()=>KASAMA_DEBUG.jump(6,2));await sleep(250);
     ok(await page.evaluate(()=>!!document.querySelector('.panel:not(.leaving) svg.k-raster .k-ov-clock .o-sec')),'k: clock scene carries its overlay');
     ok(await page.evaluate(()=>getComputedStyle(document.querySelector('.k-ov-clock')).opacity==='0'),'k: overlay waits for the picture to fade in');
     await sleep(3200);
     ok(await page.evaluate(()=>getComputedStyle(document.querySelector('.k-ov-clock')).opacity==='1'),'k: overlay shown after fade-in');
     ok((await ovRun()).includes('tick'),'k: second hand is animating after fade-in');
     ok(await page.evaluate(()=>{const a=document.getAnimations().find(a=>a.animationName==='tick');return !!a&&a.effect.getKeyframes().some(k=>/steps/.test(k.easing))||/steps/.test(a.effect.getTiming().easing);}),'k: second hand steps once a second');
     await page.evaluate(()=>KASAMA_DEBUG.jump(3,4));await sleep(900);
     ok(await page.evaluate(()=>document.querySelectorAll('.k-ov').length===0&&document.querySelectorAll('.panel').length===1),'k: overlay gone with the left scene');
     ok(await page.evaluate(()=>document.getAnimations().every(a=>!(a.effect&&a.effect.target&&a.effect.target.closest&&a.effect.target.closest('.k-ov')))),'k: no overlay animation runs after leaving the scene');
     await page.evaluate(()=>KASAMA_DEBUG.jump(6,2));await sleep(3200);
     await page.evaluate(()=>{const p=document.querySelector('.panel:not(.leaving)');p.classList.add('leaving');});
     ok((await ovRun()).length===0,'k: a leaving panel runs no overlay loop');
     await ctx.close();}
    // (k2) overlays under reduced motion: shown, still. A saved E-paper choice (retired Dec 23 2026) opens in Daylight.
    for(const [lbl,opts,init] of [['reduced motion',{reducedMotion:'reduce'},null],['E-paper',{},"try{localStorage.setItem('wgmr-theme-mode','epaper')}catch(e){}"]]){
      const {ctx,page}=await open(opts,'debug=1',init||undefined);
      await page.click('#begin');await page.click('#cont');
      await page.evaluate(()=>{KASAMA_DEBUG.jump(6,2);});await sleep(400);
      if(lbl==='E-paper'){ok(await page.evaluate(()=>!document.documentElement.dataset.shade&&!document.documentElement.dataset.theme),'k2: saved E-paper opens in Daylight');await ctx.close();continue;}
      ok(await page.evaluate(()=>!!document.querySelector('.k-ov-clock')),'k2: overlay present ('+lbl+')');
      ok(await page.evaluate(()=>getComputedStyle(document.querySelector('.k-ov-clock')).opacity==='1'),'k2: overlay visible at once ('+lbl+')');
      ok(await page.evaluate(()=>document.getAnimations().filter(a=>a.playState==='running').length===0),'k2: overlay not animating ('+lbl+')');
      await ctx.close();}
    // (l) twin frames (runs when the second frames exist): B not requested before A is shown; then alternation; none when reduced
    {const {ctx,page}=await open({},'debug=1');
     const tw=await page.evaluate(()=>{const T=KASAMA_SCENES.twins||[];for(const ch of KASAMA_STORY.chapters)for(let i=0;i<ch.beats.length;i++)if(T.indexOf(ch.beats[i].scene)>=0)return [ch.n,i,ch.beats[i].scene];return null;});
     if(!tw){console.log('note: no twin frames on disk yet; twin browser checks skipped');}
     else{
       await page.click('#begin');await page.click('#cont');
       await page.evaluate(([n,i])=>KASAMA_DEBUG.jump(n,i),tw);await sleep(500);
       ok(await page.evaluate(()=>document.querySelectorAll('.panel:not(.leaving) .k-fb').length>0&&[...document.querySelectorAll('.panel:not(.leaving) .k-fb')].every(e=>!e.getAttribute('href'))),'l: frame B is not requested before frame A has been shown');
       await page.waitForSelector('.panel:not(.leaving) svg.k-twinon',{timeout:6000}).catch(()=>ok(false,'l: alternation never started'));
       ok(await page.evaluate(()=>[...document.querySelectorAll('.panel:not(.leaving) .k-fb')].every(e=>!!e.getAttribute('href'))),'l: frame B requested after frame A');
       ok(await page.evaluate(()=>document.getAnimations().some(a=>a.playState==='running'&&a.animationName==='twB')),'l: frame B alternates');
       const seen=new Set();for(let t=0;t<9;t++){seen.add(await page.evaluate(()=>{const a=document.querySelector('.panel:not(.leaving) .k-ink.k-fa'),b=document.querySelector('.panel:not(.leaving) .k-ink.k-fb');return +getComputedStyle(a).opacity>.9?'A':(+getComputedStyle(b).opacity>.9?'B':'x');}));await sleep(450);}
       ok(seen.has('A')&&seen.has('B'),'l: both frames get shown ('+[...seen]+')');
       await page.evaluate(()=>KASAMA_DEBUG.jump(3,4));await sleep(900);
       ok(await page.evaluate(()=>document.getAnimations().every(a=>a.animationName!=='twA'&&a.animationName!=='twB')),'l: no twin animation after leaving');
     }
     await ctx.close();}
    // screenshots
    if(SHOTS){
      const {ctx,page}=await open({},'fast=1&debug=1',"try{localStorage.setItem('wgmr-theme-mode','light')}catch(e){}");
      await sleep(2300);await page.screenshot({path:path.join(SHOTS,'kasama_shot_1.png')});
      await page.click('#begin');await sleep(1800);await page.screenshot({path:path.join(SHOTS,'kasama_shot_2.png')});
      await page.evaluate(()=>KASAMA_DEBUG.jump(1,3));await sleep(300);await page.click('#taskbox .task button');await sleep(1000);await page.screenshot({path:path.join(SHOTS,'kasama_shot_3.png')});
      await page.evaluate(()=>KASAMA_DEBUG.jump(4,2));await sleep(2300);await page.screenshot({path:path.join(SHOTS,'kasama_shot_4.png')});
      await page.evaluate(()=>KASAMA_DEBUG.jump(10,9));await sleep(300);await play(page,false,s=>s==='felt');await sleep(300);await page.screenshot({path:path.join(SHOTS,'kasama_shot_5.png')});
      await ctx.close();}
  }catch(e){fails.push('exception: '+(e&&e.stack||e));console.log(e);}
  finally{try{await browser.close();}catch(e){}server.close();}
  ok(errors.length===0,'no console or page errors: '+errors.slice(0,3).join(' | '));
  ok(external.length===0,'no request leaves the origin: '+external.slice(0,3).join(' '));
  clearTimeout(hardStop);
  console.log(fails.length?fails.length+' FAILED of '+checks:'PASS: '+checks+' checks');
  process.exit(fails.length?1:0);
})();
