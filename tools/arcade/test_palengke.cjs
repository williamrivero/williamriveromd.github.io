// Palengke Plate browser test. Run: ARCADE_URL=http://localhost:8765/palengke-plate/ NODE_PATH=/opt/npm-tools/node_modules node tools/arcade/test_palengke.cjs
// Chromium only; browser closed in finally; 120 s internal limit. Screenshots go to SHOTS_DIR when set.
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const {chromium}=require('playwright');
const URL=process.env.ARCADE_URL||'http://localhost:8765/palengke-plate/';
const SHOTS=process.env.SHOTS_DIR||'';
const fails=[];let checks=0;
function ok(cond,msg){checks++;if(!cond){fails.push(msg);console.log('FAIL: '+msg);}}
const root=path.resolve(__dirname,'../..');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync(path.join(root,'palengke-plate/assets/foods.js'),'utf8')+';this.FOODS=FOODS;',ctx);
vm.runInContext(fs.readFileSync(path.join(root,'palengke-plate/assets/profiles.js'),'utf8')+';this.PROFILES=PROFILES;',ctx);
const FOODS=ctx.FOODS,PROFILES=ctx.PROFILES;
const byId=Object.fromEntries(FOODS.map(f=>[f.id,f]));
const hardStop=setTimeout(()=>{console.log('FAIL: 120 s limit reached');process.exit(2);},120000);

async function launch(){
  try{return await chromium.launch({channel:'chrome'});}
  catch{try{return await chromium.launch();}catch{return await chromium.launch({executablePath:'/usr/bin/google-chrome'});}}
}
function track(page,errors){page.on('pageerror',e=>errors.push(String(e)));}
const noOverflow=page=>page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth+1);
const total=(page,m)=>page.$eval(`[data-meter=${m}]`,e=>Number(e.dataset.total));
const zone=(page,m)=>page.$eval(`[data-meter=${m}]`,e=>e.dataset.zone);

// Activation by tap or by keyboard only (Tab until the element has focus, then Enter).
async function act(page,sel,kb){
  if(!kb){await page.click(sel);return;}
  const is=()=>page.evaluate(s=>document.activeElement&&document.activeElement.matches(s),sel);
  if(!await is()){
    let found=false;
    for(let i=0;i<400&&!found;i++){await page.keyboard.press('Tab');found=await is();}
    for(let i=0;i<400&&!found;i++){await page.keyboard.press('Shift+Tab');found=await is();}
    if(!found)throw new Error('keyboard cannot reach '+sel);
  }
  await page.keyboard.press('Enter');
}
async function addFood(page,meal,stall,id,kb){
  await act(page,`[data-meal=${meal}]`,kb);
  await act(page,`[data-stall=${stall}]`,kb);
  await act(page,`[data-food=${id}]`,kb);
}
async function openMarket(page,patient,kb){
  await act(page,`[data-patient=${patient}]`,kb);
  await page.waitForSelector('#brief:not([hidden])');
  await act(page,'#start',kb);
  await page.waitForSelector('#market:not([hidden])');
}
async function fresh(browser,width,opts={}){
  const context=await browser.newContext({viewport:{width,height:Math.max(800,Math.round(width*1.6))},...opts});
  const page=await context.newPage();const errors=[];track(page,errors);
  return {context,page,errors};
}
async function setTheme(page,mode){await page.evaluate(m=>localStorage.setItem('wgmr-theme-mode',m),mode);await page.reload();await page.waitForSelector('#patients:not([hidden])');}


// Web Audio stub: counts oscillator and noise-source starts.
const AUDIO_STUB=()=>{
  window.__starts=0;
  const param=()=>({value:0,setValueAtTime(){},linearRampToValueAtTime(){},exponentialRampToValueAtTime(){},setTargetAtTime(){}});
  const node=extra=>Object.assign({connect(){},disconnect(){}},extra);
  window.AudioContext=class{constructor(){this.state='running';this.currentTime=0;this.sampleRate=44100;this.destination=node({});}
    resume(){return Promise.resolve();}
    createGain(){return node({gain:param()});}
    createOscillator(){return node({type:'sine',frequency:param(),start(){window.__starts++;},stop(){}});}
    createBiquadFilter(){return node({type:'lowpass',frequency:param(),Q:param()});}
    createBuffer(c,n){return {getChannelData:()=>new Float32Array(n)};}
    createBufferSource(){return node({buffer:null,start(){window.__starts++;},stop(){}});}};
};
async function soundTests(browser){
  const starts=page=>page.evaluate(()=>window.__starts);
  let {context,page,errors}=await fresh(browser,390);
  try{
    await page.addInitScript(AUDIO_STUB);
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
    ok(await page.$eval('#sound',b=>b.getAttribute('aria-pressed'))==='false','sound: off by default');
    ok(/Sound off/.test(await page.textContent('#sound')),'sound: label says Sound off');
    const box=await page.$eval('#sound',b=>{const r=b.getBoundingClientRect();return [r.width,r.height];});
    ok(box[0]>=44&&box[1]>=44,'sound: toggle is a 44 px target '+box);
    await openMarket(page,'ckd3a');
    await addFood(page,'breakfast','karinderya','kanin');
    ok(await starts(page)===0,'sound: nothing plays while the toggle is off');
    await page.click('#sound');
    ok(await page.$eval('#sound',b=>b.getAttribute('aria-pressed'))==='true'&&/Sound on/.test(await page.textContent('#sound')),'sound: toggle on');
    ok(await page.evaluate(()=>localStorage.getItem('pp-sound-v1'))==='on','sound: choice stored');
    const before=await starts(page);
    await page.click('[data-food=kanin]');
    ok(await starts(page)>before,'sound: an add starts at least one voice');
    await page.click('[data-stall=sarisari]');await page.click('[data-flip=hotdog]');
    ok(await starts(page)>before+1,'sound: tab and flip play');
    await page.reload();await page.waitForSelector('#patients:not([hidden])');
    ok(await page.$eval('#sound',b=>b.getAttribute('aria-pressed'))==='true','sound: toggle state survives reload');
    await openMarket(page,'ckd3a');
    await page.click('#sound');
    const off=await starts(page);
    await addFood(page,'breakfast','karinderya','kanin');
    ok(await starts(page)===off,'sound: toggling off silences the game');
    ok(errors.length===0,'sound: no page errors '+errors.join('|'));
  }catch(e){ok(false,'sound threw '+e.message);}finally{await context.close();}
  // full round with no Web Audio at all, sound on
  ({context,page,errors}=await fresh(browser,390));
  try{
    await page.addInitScript(()=>{try{localStorage.setItem('pp-sound-v1','on');}catch{}delete window.AudioContext;delete window.webkitAudioContext;});
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
    await openMarket(page,'ckd3a');
    await addFood(page,'breakfast','karinderya','kanin');await addFood(page,'lunch','isdaan','tilapia');await addFood(page,'dinner','gulayan','petsay');
    await page.click('[data-list=lunch] [data-prep=noSauce]');
    await page.click('#serve');await page.waitForSelector('#result:not([hidden])');
    await page.waitForTimeout(1500);
    ok(errors.length===0,'sound: full round without AudioContext has no errors '+errors.join('|'));
  }catch(e){ok(false,'no-audio round threw '+e.message);}finally{await context.close();}
}

async function playThrough(browser,width,kb){
  const tag=`[${width}px ${kb?'keyboard':'tap'}]`;
  const {context,page,errors}=await fresh(browser,width);
  const bad=[];const origin=new globalThis.URL(URL).origin;
  page.on('response',r=>{if(r.url().startsWith(origin)&&r.status()>=400)bad.push(r.status()+' '+r.url());});
  page.on('requestfailed',r=>{if(r.url().startsWith(origin))bad.push('failed '+r.url());});
  try{
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
    ok(await noOverflow(page),`${tag} no horizontal overflow on patients`);
    ok(await page.$$eval('[data-patient]',n=>n.length)===6,`${tag} six patient cards`);
    ok((await page.textContent('#patients')).includes('Fictional patient'),`${tag} patient cards say Fictional patient`);
    await act(page,'[data-patient=ckd3a]',kb);await page.waitForSelector('#brief:not([hidden])');
    ok(await noOverflow(page),`${tag} no overflow on brief`);
    ok((await page.textContent('#brief')).includes('Fictional patient'),`${tag} brief says Fictional patient`);
    await act(page,'#start',kb);await page.waitForSelector('#market:not([hidden])');
    ok(await noOverflow(page),`${tag} no overflow on market`);
    ok(await page.$$eval('[data-stall]',n=>n.length)===5,`${tag} five stall tabs`);
    ok(await page.$$eval('[data-meal]',n=>n.length)===4,`${tag} four meal slots`);
    ok(await page.$$eval('[data-meter]',n=>n.length)===5,`${tag} five meters`);
    ok(await page.$eval('#serve',b=>b.disabled),`${tag} Serve disabled on empty plate`);
    let hint=await page.textContent('#serve-hint');
    ok(/breakfast/i.test(hint)&&/lunch/i.test(hint)&&/dinner/i.test(hint),`${tag} hint names all missing meals: ${hint}`);

    await addFood(page,'breakfast','karinderya','kanin',kb);
    await addFood(page,'lunch','isdaan','tilapia',kb);
    ok(await page.$eval('#serve',b=>b.disabled),`${tag} Serve still disabled with no dinner`);
    hint=await page.textContent('#serve-hint');
    ok(/dinner/i.test(hint)&&!/breakfast|lunch/i.test(hint),`${tag} hint names only dinner: ${hint}`);
    const naBefore=await total(page,'na');
    await act(page,'[data-list=lunch] [data-prep=noSauce]',kb);
    ok(await total(page,'na')<naBefore,`${tag} skipping the sauce lowers sodium`);
    ok((await page.textContent('[data-list=lunch] [data-item=tilapia]')).includes('Skip the patis'),`${tag} noSauce labeled with the sauce`);
    await addFood(page,'dinner','gulayan','petsay',kb);
    ok(!await page.$eval('#serve',b=>b.disabled),`${tag} Serve enabled with three main meals`);
    // meters change on add and on leach
    const kBefore=await total(page,'k');
    await addFood(page,'merienda','gulayan','kamote',kb);
    const kAdded=await total(page,'k');
    ok(kAdded>kBefore,`${tag} potassium meter rises on add`);
    await act(page,'[data-list=merienda] [data-prep=leach]',kb);
    const kLeached=await total(page,'k');
    ok(kLeached<kAdded&&kLeached>kBefore,`${tag} leach lowers potassium (${kAdded} -> ${kLeached})`);
    // label flip
    await act(page,'[data-stall=sarisari]',kb);
    await act(page,'[data-flip=hotdog]',kb);
    ok(await page.isVisible('[data-label=hotdog]'),`${tag} label panel visible after flip`);
    const lbl=await page.textContent('[data-label=hotdog]');
    ok(lbl.includes('Illustrative label')&&/Sodium phosphate/.test(lbl),`${tag} label shows additive line`);
    ok(await page.$$eval('[data-label=hotdog] .phos-hit',n=>n.length)>=1,`${tag} phos ingredient highlighted`);
    ok(await noOverflow(page),`${tag} no overflow with label open`);
    if(width===390&&!kb&&SHOTS){await page.evaluate(()=>window.scrollTo(0,0));}
    await act(page,'#serve',kb);
    await page.waitForSelector('#result:not([hidden])');
    ok(await noOverflow(page),`${tag} no overflow on result`);
    const rt=await page.textContent('#result');
    ok(/of 3 stars/.test(rt),`${tag} result shows stars`);
    ok(rt.includes(PROFILES[0].lesson),`${tag} result shows the lesson`);
    ok(rt.includes(PROFILES[0].contrast),`${tag} result shows the contrast`);
    ok(/Why this plate works|What to adjust/.test(rt),`${tag} result explains`);
    ok(await page.$('#try-again')&&await page.$('#next-patient'),`${tag} result buttons`);
    if(SHOTS&&width===390&&!kb)await page.screenshot({path:path.join(SHOTS,'result-390.png'),fullPage:true});
    const stored=await page.evaluate(()=>JSON.parse(localStorage.getItem('pp-progress-v1')||'null'));
    ok(stored&&stored.stars&&typeof stored.stars.ckd3a==='number',`${tag} progress saved per patient`);
    ok(!/name|weight|dob/i.test(JSON.stringify(stored).replace(/stars|ckd3a/g,'')),`${tag} only stars stored`);
    const stars=stored.stars.ckd3a;
    await page.reload();await page.waitForSelector('#patients:not([hidden])');
    const card=await page.textContent('[data-patient=ckd3a]');
    ok(card.includes(`${stars} of 3 stars`),`${tag} reload keeps stars (${stars})`);
    ok(bad.length===0,`${tag} full round makes no failed requests: ${bad.join(' | ')}`);
    ok(errors.length===0,`${tag} no page errors: ${errors.join('|')}`);
  }catch(e){ok(false,`${tag} threw ${e.message}`);}
  finally{await context.close();}
}

async function extras(browser){
  // Review focus 2 and 4, meter detail, transplant, themes, motion, noscript, storage
  let {context,page,errors}=await fresh(browser,390);
  try{
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
    await openMarket(page,'ckd3a');
    await page.click('[data-stall=sarisari]');
    let prev=0,mono=true;
    for(let i=0;i<12;i++){await page.click('[data-food=noodles]');const n=await total(page,'na');if(n<prev)mono=false;prev=n;}
    ok(mono&&prev>10000,`focus2: sodium keeps summing past red (${prev})`);
    ok((await page.textContent('[data-list=breakfast] [data-item=noodles] .count')).includes('12'),'focus2: count badge shows 12');
    ok(await zone(page,'na')==='red','focus2: sodium red');
    ok((await page.textContent('[data-meter=na]')).includes('Over'),'meter text says Over');
    ok(await noOverflow(page),'focus2: no overflow');
    // focus 4
    await page.click('[data-stall=gulayan]');await page.click('[data-meal=lunch]');await page.click('[data-food=gabi]');
    await page.click('[data-list=lunch] [data-prep=leach]');
    ok(await page.$eval('[data-list=lunch] [data-prep=leach]',b=>b.getAttribute('aria-pressed'))==='true','focus4: prep on');
    await page.click('[data-list=lunch] [data-remove=gabi]');
    ok(await page.$('[data-list=lunch] [data-item=gabi]')===null,'focus4: removed');
    await page.click('[data-food=gabi]');
    ok(await page.$eval('[data-list=lunch] [data-prep=leach]',b=>b.getAttribute('aria-pressed'))==='false','focus4: re-added food is unprepared');
    // stand-in label only for proxy foods; portion notes shown for those that have one
    await page.click('[data-stall=gulayan]');
    const cardTxt=id=>page.$eval(`[data-food=${id}]`,b=>b.closest('.food').textContent);
    ok((await cardTxt('petsay')).includes('Stand-in: ')&&!(await cardTxt('talong')).includes('Stand-in'),'stand-in shown only for proxy foods');
    ok((await cardTxt('repolyo')).includes('Portion note: ')&&!(await cardTxt('repolyo')).includes('Stand-in'),'portion note shown, not a stand-in');
    ok(await page.evaluate(()=>Array.isArray(window.PP_ART)||typeof PP_ART!=='undefined'),'PP_ART manifest loaded');
    // prep offered only when the food lists it; noSauce only with sauceNa
    ok(await page.$('[data-list=lunch] [data-prep=rinse]')===null,'prep not offered when food does not list it');
    // announcements: a prep toggle that moves a zone is announced through #live
    await page.reload();await page.waitForSelector('#patients:not([hidden])');await openMarket(page,'ckd3a');
    await page.click('[data-stall=sarisari]');await page.click('[data-meal=breakfast]');
    for(const id of ['noodles','luncheon','crackers'])await page.click(`[data-food=${id}]`);
    ok(await zone(page,'na')==='red','announce setup: sodium red');
    await page.click('[data-list=breakfast] [data-item=luncheon] [data-prep=rinse]');
    await page.waitForFunction(()=>/Sodium: near the limit\./.test(document.querySelector('#live').textContent),null,{timeout:3000}).catch(()=>{});
    ok(/Sodium: near the limit\./.test(await page.textContent('#live')),'prep toggle announces the changed meter only: '+await page.textContent('#live'));
    ok(!/Fluid|Potassium/.test(await page.textContent('#live')),'announcement leaves out unchanged meters');
    ok((await page.textContent('#modal')).length>=0&&await page.$eval('#modal',d=>d.getAttribute('aria-labelledby'))==='modal-title','dialog labelled');
    ok(await page.$$eval('.prep,.flip',els=>els.every(e=>e.getBoundingClientRect().height>=43.5)),'prep and flip buttons are 44px tall');
    ok((await page.textContent('#market')).includes('Per portion, about:'),'visible about lead-in');
    // meter detail
    await page.click('[data-meter=k]');
    const det=await page.textContent('#meter-detail');
    ok(/No limit for this patient/.test(det),'ckd3a potassium: no limit message');
    await page.click('[data-meter=fluid]');
    const fd=await page.textContent('#meter-detail');
    ok(fd.includes(PROFILES[0].fluidNote)&&/about/i.test(fd),'fluid detail shows fluidNote and "about"');
    await page.click('[data-meter=phos]');
    const pd=await page.textContent('#meter-detail');
    ok(/listed/i.test(pd)&&/absorbed/i.test(pd),'phos detail shows listed and absorbed');
    ok(errors.length===0,'extras: no page errors '+errors.join('|'));
  }catch(e){ok(false,'extras threw '+e.message);}finally{await context.close();}

  // transplant: raw fish can be added, scores zero, explained without scolding
  ({context,page,errors}=await fresh(browser,390));
  try{
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
    await openMarket(page,'ktx');
    await addFood(page,'breakfast','isdaan','bangus_hilaw');
    ok(await page.$('[data-list=breakfast] [data-item=bangus_hilaw]')!==null,'ktx: raw fish can still be added');
    await addFood(page,'lunch','karinderya','kanin');await addFood(page,'dinner','gulayan','petsay');
    await page.click('#serve');await page.waitForSelector('#result:not([hidden])');
    const t=await page.textContent('#result');
    ok(/0 of 3 stars/.test(t)&&/raw/i.test(t),'ktx: result explains zero stars because of raw food');
    ok(!/forbidden|bawal|not allowed|never eat/i.test(t),'ktx: no scolding or forbidden wording');
    await page.click('#next-patient');await page.waitForSelector('#brief:not([hidden])');
    ok((await page.textContent('#brief')).includes('Aling Remedios'),'next patient wraps to the first patient');
  }catch(e){ok(false,'ktx threw '+e.message);}finally{await context.close();}

  // themes
  const modes=['auto','light','dim','dark','epaper'];
  for(const m of modes){
    ({context,page,errors}=await fresh(browser,390));
    try{
      await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
      await setTheme(page,m);await openMarket(page,'ckd4k');
      await addFood(page,'breakfast','karinderya','kanin');
      const z=await page.evaluate(()=>{
        const s=[...document.querySelectorAll('[data-meter=na] [data-seg]')].map(e=>{const c=getComputedStyle(e);return{z:e.dataset.seg,bg:c.backgroundColor,img:c.backgroundImage,w:e.getBoundingClientRect().width};});
        return s;});
      const g=z.find(s=>s.z==='green'),a=z.find(s=>s.z==='amber'),r=z.find(s=>s.z==='red');
      ok(g&&a&&r&&g.w>0&&a.w>0&&r.w>0,`theme ${m}: meter has three visible zones`);
      ok(g.bg!==a.bg&&a.bg!==r.bg&&g.bg!==r.bg,`theme ${m}: zone colors differ`);
      ok(a.img!=='none'&&r.img!=='none'&&a.img!==r.img,`theme ${m}: amber and red carry patterns`);
      ok(await noOverflow(page),`theme ${m}: no overflow`);
      const attrs=await page.evaluate(()=>[document.documentElement.dataset.theme||'',document.documentElement.dataset.shade||'']);
      if(m==='dark')ok(attrs[0]==='dark'&&attrs[1]==='','theme dark attrs '+attrs);
      if(m==='dim')ok(attrs[0]==='dark'&&attrs[1]==='dim','theme dim attrs '+attrs);
      if(m==='epaper')ok(attrs[0]!=='dark'&&attrs[1]==='epaper','theme epaper attrs '+attrs);
      if(m==='light')ok(attrs[0]!=='dark','theme light attrs '+attrs);
      if(SHOTS&&m==='light')await page.screenshot({path:path.join(SHOTS,'market-390-light.png'),fullPage:true});
      if(SHOTS&&m==='dark')await page.screenshot({path:path.join(SHOTS,'market-390-dark.png'),fullPage:true});
      ok(errors.length===0,`theme ${m}: no page errors`);
    }catch(e){ok(false,`theme ${m} threw ${e.message}`);}finally{await context.close();}
  }

  // Review focus 5: longest food name at 320 in E-paper
  ({context,page,errors}=await fresh(browser,320));
  try{
    const longest=[...FOODS].sort((a,b)=>(b.name+b.english+b.portion).length-(a.name+a.english+a.portion).length)[0];
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
    await setTheme(page,'epaper');await openMarket(page,'hd');
    await page.click(`[data-stall=${longest.stall}]`);await page.click(`[data-food=${longest.id}]`);
    ok(await noOverflow(page),`focus5: longest name (${longest.id}) no overflow at 320 in e-paper`);
    const vis=await page.$$eval('[data-meter]',els=>els.every(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.left>=-1&&r.right<=window.innerWidth+1;}));
    ok(vis,'focus5: meters visible inside viewport');
    const clipped=await page.$$eval('#market *',els=>els.filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.right>window.innerWidth+1;}).length);
    ok(clipped===0,'focus5: no element extends past the viewport ('+clipped+')');
  }catch(e){ok(false,'focus5 threw '+e.message);}finally{await context.close();}

  // reduced motion
  ({context,page,errors}=await fresh(browser,390,{reducedMotion:'reduce'}));
  try{
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');await openMarket(page,'ckd3a');
    const dur=await page.$$eval('[data-meter] *, .food-add, #serve',els=>els.map(e=>getComputedStyle(e).transitionDuration+'|'+getComputedStyle(e).animationName));
    ok(dur.every(d=>/^(0s,? ?)+\|none$/.test(d)),'reduced motion: no transitions or animations ('+[...new Set(dur)].join(' ; ')+')');
  }catch(e){ok(false,'motion threw '+e.message);}finally{await context.close();}

  // noscript
  ({context,page,errors}=await fresh(browser,390));
  try{
    await page.goto(URL);
    const ns=await page.$eval('noscript',n=>n.textContent);
    ok(/renal-arcade/.test(ns),'noscript links to the arcade');
    ok((await page.$eval('footer',f=>f.textContent)).includes('Fictional patients. Real food choices.'),'footer line');
    await page.click('#about');await page.waitForSelector('dialog[open]');
    const d=await page.textContent('dialog');
    ok(/approximate/i.test(d)&&/FoodData Central/.test(d)&&/kidney care team/i.test(d),'learning notes dialog content');
    ok(!/sign-?off|reviewed by|Dr\./i.test(await page.textContent('body')),'no sign-off badge or doctor name');
    await page.click('#close-modal');
  }catch(e){ok(false,'noscript threw '+e.message);}finally{await context.close();}

  // blocked or corrupt storage
  ({context,page,errors}=await fresh(browser,390));
  try{
    await page.addInitScript(()=>{Storage.prototype.getItem=function(){throw new Error('blocked');};Storage.prototype.setItem=function(){throw new Error('blocked');};});
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
    await openMarket(page,'ckd3a');await addFood(page,'breakfast','karinderya','kanin');await addFood(page,'lunch','karinderya','kanin');await addFood(page,'dinner','karinderya','kanin');
    await page.click('#serve');await page.waitForSelector('#result:not([hidden])');
    ok(errors.length===0,'focus3: blocked storage, no errors '+errors.join('|'));
  }catch(e){ok(false,'blocked storage threw '+e.message);}finally{await context.close();}
  ({context,page,errors}=await fresh(browser,390));
  try{
    await page.addInitScript(()=>{try{localStorage.setItem('pp-progress-v1','{not json');}catch{}});
    await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
    ok((await page.textContent('[data-patient=ckd3a]')).includes('Not played yet'),'focus3: corrupt JSON starts fresh');
    ok(errors.length===0,'focus3: corrupt JSON no errors '+errors.join('|'));
  }catch(e){ok(false,'corrupt storage threw '+e.message);}finally{await context.close();}

  if(SHOTS){
    ({context,page,errors}=await fresh(browser,390));
    try{
      await page.goto(URL);await setTheme(page,'light');
      await page.screenshot({path:path.join(SHOTS,'final-patients-390.png'),fullPage:true});
      await openMarket(page,'ckd3a');await page.click('[data-stall=sarisari]');await page.click('[data-food=hotdog]');await page.click('[data-flip=hotdog]');
      await page.screenshot({path:path.join(SHOTS,'final-market-390.png'),fullPage:true});
    }finally{await context.close();}
  }
  // desktop screenshot
  if(SHOTS){
    ({context,page,errors}=await fresh(browser,1440));
    try{
      await page.goto(URL);await page.waitForSelector('#patients:not([hidden])');
      await page.screenshot({path:path.join(SHOTS,'patients-1440.png'),fullPage:true});
      await openMarket(page,'hd');
      await addFood(page,'breakfast','karinderya','kanin');await addFood(page,'lunch','isdaan','bangus');await addFood(page,'dinner','gulayan','petsay');
      await page.click('[data-stall=sarisari]');await page.click('[data-flip=hotdog]');
      await page.screenshot({path:path.join(SHOTS,'market-1440.png'),fullPage:true});
    }finally{await context.close();}
  }
}

(async()=>{
  let browser;
  try{
    browser=await launch();
    for(const w of [320,390,768,1440]){await playThrough(browser,w,false);await playThrough(browser,w,true);}
    await extras(browser);
    await soundTests(browser);
  }catch(e){ok(false,'runner threw '+e.message);}
  finally{if(browser)await browser.close();clearTimeout(hardStop);}
  console.log(fails.length?`FAILED ${fails.length} of ${checks} checks`:`PASS ${checks} checks`);
  process.exit(fails.length?1:0);
})();
