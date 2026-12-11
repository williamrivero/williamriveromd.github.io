// Renal Arcade "feels native on a phone" check (mobile-native skill rules), landing + every on-site game.
// Run: python3 -m http.server 8765 --bind 127.0.0.1 &  then
//      ARCADE_BASE=http://127.0.0.1:8765/ NODE_PATH=/opt/npm-tools/node_modules node tools/arcade/test_mobile.cjs
// Emulates a touch phone at 390x844, 320x640 and 844x390 (landscape). Checks: no tap highlight, zoom never
// disabled, form fields >= 16 px (no iOS zoom on focus), buttons not selectable on long-press and free of the
// tap delay, every :hover rule in Arcade CSS gated by (hover:hover) and (pointer:fine), theme-color matches the
// top of the page, viewport-fit=cover on games, no sideways overflow, no JS errors.
// Shared site chrome (site-nav.js, theme.js) is not checked here. Emulation cannot prove touch feel:
// confirm on a real phone after changes.
const {chromium}=require('playwright');
const BASE=process.env.ARCADE_BASE||'http://127.0.0.1:8765/';
const PAGES=[...(process.env.ARCADE_PATHS?process.env.ARCADE_PATHS.split(','): ['renal-arcade.html','kasama/','stone-run/','nephron-runner/','palengke-plate/','acid-base-escape/','nephron-crossing/','dry-weight-detective/','christmas-live/'])];
const OWN=/\/(assets\/(renal-arcade|arcade-landing)\.css|(kasama|stone-run|nephron-runner|palengke-plate|acid-base-escape|nephron-crossing|dry-weight-detective|christmas-live)\/)/;
const hex=c=>'#'+c.match(/\d+/g).slice(0,3).map(x=>(+x).toString(16).padStart(2,'0')).join('');
const hardStop=setTimeout(()=>{console.log('FAIL: 120 s limit reached');process.exit(2);},120000);
async function launch(){
  try{return await chromium.launch({channel:'chrome'});}
  catch{try{return await chromium.launch();}catch{return await chromium.launch({executablePath:'/usr/bin/google-chrome'});}}
}
(async()=>{
  const browser=await launch();let fails=0;
  try{
    for(const vp of [{width:390,height:844},{width:320,height:640},{width:844,height:390}]){
      const ctx=await browser.newContext({viewport:vp,isMobile:true,hasTouch:true});
      for(const p of PAGES){
        const page=await ctx.newPage();const errs=[];page.on('pageerror',e=>errs.push(String(e)));
        await page.goto(BASE+p,{waitUntil:'load'});await page.waitForTimeout(250);
        const r=await page.evaluate((own)=>{
          const OWN=new RegExp(own),out=[],H=document.documentElement;
          if(getComputedStyle(H).webkitTapHighlightColor!=='rgba(0, 0, 0, 0)')out.push('tap highlight not transparent');
          const vpm=(document.querySelector('meta[name=viewport]')||{}).content||'';
          if(/user-scalable\s*=\s*no|maximum-scale/.test(vpm))out.push('zoom disabled');
          for(const x of document.querySelectorAll('input,select,textarea')){
            if(['hidden','checkbox','radio','range'].includes(x.type))continue;
            const fs=parseFloat(getComputedStyle(x).fontSize);if(fs<16)out.push(`field ${x.id||x.tagName} is ${fs}px`);
          }
          for(const x of document.querySelectorAll('button')){
            if(x.closest('.site-header,.rsn-host,.rcm-dock,.float-controls,.rcm-btt,[class^=rsn-],[class^=rcm-]'))continue; // shared site chrome
            const s=getComputedStyle(x);
            if(s.userSelect!=='none'&&s.webkitUserSelect!=='none')out.push('button text selectable: '+(x.id||x.className));
            if(!/manipulation|none/.test(s.touchAction))out.push('button tap delay: '+(x.id||x.className));
          }
          const walk=(rules,gated,src)=>{for(const r of rules){
            if(r.media)walk(r.cssRules,gated||(/hover:\s*hover/.test(r.media.mediaText)&&/pointer:\s*fine/.test(r.media.mediaText)),src);
            else if(r.cssRules&&!r.selectorText)walk(r.cssRules,gated,src);
            else if(r.selectorText&&r.selectorText.includes(':hover')&&!gated)out.push(`ungated ${r.selectorText.slice(0,60)} (${src})`);
          }};
          for(const ss of document.styleSheets){if(ss.href&&OWN.test(new URL(ss.href).pathname)){try{walk(ss.cssRules,false,ss.href.split('/').pop())}catch(e){}}}
          const top=document.elementFromPoint(innerWidth/2,1);let e=top,bg='';
          while(e){const c=getComputedStyle(e).backgroundColor;if(c&&!/rgba\(.*,\s*0\)$/.test(c)){bg=c;break}e=e.parentElement}
          const tc=(document.querySelector('meta[name=theme-color]')||{}).content||'';
          return {out:[...new Set(out)],bg,tc,tag:top&&top.tagName,sw:H.scrollWidth,vw:innerWidth,vpm};
        },OWN.source);
        const out=r.out;
        if(r.sw>r.vw+1)out.push(`sideways overflow ${r.sw}px > ${r.vw}px`);
        if(!r.tc)out.push('no theme-color');
        else if(r.tag!=='DIALOG'&&r.bg&&hex(r.bg)!==r.tc.toLowerCase())out.push(`theme-color ${r.tc} does not match top ${hex(r.bg)}`);
        if(p!=='renal-arcade.html'&&!/viewport-fit=cover/.test(r.vpm))out.push('no viewport-fit=cover');
        if(errs.length)out.push('JS error: '+errs[0]);
        if(out.length){fails++;console.log(`FAIL ${vp.width}x${vp.height} ${p}: ${out.join(' | ')}`);}
        await page.close();
      }
      await ctx.close();
    }
  }finally{await browser.close();clearTimeout(hardStop);}
  if(fails){console.log(`FAIL: ${fails} page/viewport combinations`);process.exit(1);}
  console.log(`PASS: mobile-native rules on ${PAGES.length} pages at 390, 320 and 844x390 (landscape)`);
})();
