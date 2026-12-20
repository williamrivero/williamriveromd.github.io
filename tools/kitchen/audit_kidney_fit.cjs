const {chromium}=require('playwright');
const PROFS={
 sample:null,
 g3a:{stage:'3a',weight:60,height:160,sex:'F',age:55},
 g4:{stage:'4',weight:60,height:160,sex:'M',age:60,serumK:'5.6',serumP:'5.0'},
 g5:{stage:'5',weight:60,height:160,sex:'M',age:60,serumK:'5.6',serumP:'5.5'},
 hdW:{stage:'hd',weight:65,height:146,sex:'F'},
 hdM:{stage:'hd',weight:70,height:165,sex:'M',age:55,serumK:'5.6',serumP:'5.8',activity:'light',urineOutput:400},
 pd:{stage:'pd',weight:60,height:160,sex:'F',age:55},
};
const only=process.argv[2]?process.argv[2].split(','):Object.keys(PROFS);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const out={};
for(const k of only){const prof=PROFS[k];const c=await b.newContext();
 if(prof)await c.addInitScript(p=>{localStorage.setItem('rcm-ckd-nutri-profile',JSON.stringify({v:1,at:Date.now(),p}))},prof);
 const p=await c.newPage();await p.goto('http://localhost:8765/kidney-kitchen/index.html');await p.waitForTimeout(2500);
 out[k]=await p.evaluate(()=>[...document.querySelectorAll('[data-kk-card]')].map(el=>{const f=el.querySelector('.kk-fitbox');const t=f?f.innerText.replace(/\s+/g,' '):'';const a=f&&f.querySelector('.mkf');const g=(a&&(a.getAttribute('aria-label')||'').match(/grade ([A-E])/)||[])[1]||'?';return [el.getAttribute('data-kk-card'),g,(t.match(/[A-Z][a-z]+(?:,? (?:and )?[A-Z][a-z]+)* above budget[^·]*/)||t.match(/Consider adjustments|Too low[^·]*|below[^·]*/)||[''])[0]]}));
 await c.close()}
require('fs').writeFileSync('/tmp/ctl/audit.json',JSON.stringify(out));
for(const k in out){const cnt={};out[k].forEach(([s,g])=>cnt[g]=(cnt[g]||0)+1);console.log(k,JSON.stringify(cnt))}
await b.close()})();
