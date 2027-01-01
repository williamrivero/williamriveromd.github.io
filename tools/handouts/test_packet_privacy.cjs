// Packet builder (/downloads/packet): no patient detail may outlive "Clear the packet". Fictional details only.
// Run from the repo root: node tools/handouts/test_packet_privacy.cjs   (needs playwright and python3 with pypdf; about 30 s)
const { chromium } = require(process.env.PW || 'playwright'), TMP = require('path').join(require('os').tmpdir(), 'packet-privacy.pdf'); const fs=require('fs'), http=require('http'), path=require('path'), {execFileSync}=require('child_process');
const ROOT=path.resolve(__dirname, '../..'), OLD=/Fictional|Zzyzx|OLDTITLE|OLDCLINIC/;
const T={'.html':'text/html','.js':'text/javascript','.css':'text/css','.pdf':'application/pdf','.png':'image/png','.webp':'image/webp','.json':'application/json'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);let f=path.join(ROOT,p);if(!path.extname(f))f+='.html';fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':T[path.extname(f)]||'application/octet-stream'});r.end(b||'');});});
let bad=0; const ok=(n,c,x)=>{if(!c)bad++;console.log((c?'PASS ':'FAIL ')+n+(c||x===undefined?'':'  -> '+JSON.stringify(x)));};
const pdf=b=>{fs.writeFileSync(TMP,Buffer.from(b));return JSON.parse(execFileSync('python3',['-I','-c','import pypdf,json,sys;r=pypdf.PdfReader(sys.argv[1]);print(json.dumps({"title":r.metadata.title,"text":r.pages[0].extract_text(),"n":len(r.pages)}))',TMP]));};
(async()=>{await new Promise(r=>srv.listen(0,r));const U='http://localhost:'+srv.address().port+'/downloads/packet';
const b=await chromium.launch({channel:'chrome'}).catch(()=>chromium.launch());
const cx=await b.newContext({acceptDownloads:true});await cx.route(u=>u.hostname!=='localhost',r=>r.abort());
await cx.addInitScript(()=>{navigator.canShare=()=>true;window.__shares=[];navigator.share=d=>{window.__shares.push({title:d.title,file:d.files&&d.files[0]});return Promise.resolve();};
 localStorage.getItem('wgmr-ms-clinician')||localStorage.setItem('wgmr-ms-clinician',JSON.stringify({version:1,clinic:'Remembered Clinic',clinician:'Dr. Remembered'}));});
const open=async(q='')=>{const p=await cx.newPage();p.on('pageerror',e=>ok('no page error',false,String(e)));await p.goto(U+q);await p.waitForSelector('#pk:not([hidden])');return p;};
const add=(p,i)=>p.locator('.pk-add[aria-pressed=false]').nth(i).click();
const fill=async p=>{await p.fill('#pk-title','OLDTITLE Fictional');await p.fill('#pk-name','Fictional Zzyzx');await p.fill('#pk-msg','Zzyzx instructions');await p.fill('#pk-clinic','OLDCLINIC');await p.fill('#pk-date','2020-01-02');};
const vals=p=>p.evaluate(()=>['title','name','msg','clinic','clin','date'].map(k=>document.getElementById('pk-'+k).value).join('|'));
const save=async p=>{const [d]=await Promise.all([p.waitForEvent('download'),p.click('#pk-save')]);return pdf(fs.readFileSync(await d.path()));};
const A=await open();await add(A,3);await fill(A);
let r=await save(A);ok('typed cover prints',/OLDTITLE/.test(r.text)&&/Fictional Zzyzx/.test(r.text)&&/Zzyzx instructions/.test(r.text)&&/January 2, 2020/.test(r.text));
ok('typed title not in PDF properties',!OLD.test(r.title),r.title);
await A.uncheck('#pk-cover');r=await save(A);ok('cover off: properties generic',!OLD.test(r.title),r.title);
await A.click('#pk-link');let h=await A.evaluate(()=>[...document.querySelectorAll('.hs-pop,.hs-pop a')].map(e=>decodeURIComponent(e.href||e.textContent)).join('\n'));ok('WhatsApp/Viber/email text generic',h.includes('wa.me')&&h.includes('viber:')&&h.includes('mailto:')&&!OLD.test(h),h.match(OLD));
await A.keyboard.press('Escape');await A.check('#pk-cover');
await A.click('#pk-book');ok('booklet heading generic',!OLD.test(await A.textContent('#hb-h')));await A.keyboard.press('Escape');
// file waiting on "Share now"
const wait=async()=>{await A.evaluate(()=>Object.defineProperty(navigator,'userActivation',{configurable:true,value:{isActive:false}}));await A.click('#pk-file');await A.waitForSelector('#pk-ready:not([hidden])');};
await wait();
const other=await open();ok('other tab shares the list',await other.evaluate(()=>__pk.items().length)===1);await fill(other);
const shared=await open('?h='+await A.evaluate(()=>__pk.items()[0].s.replace(/^rcm-/,'')));await shared.check('#pk-cover');await fill(shared);
await A.click('#pk-clear');ok('clear empties cover fields',!OLD.test(await vals(A)),await vals(A));
ok('remembered clinic restored, date today',/Remembered Clinic\|Dr\. Remembered\|202[^0]/.test(await vals(A)),await vals(A));
await other.waitForTimeout(200);ok('other open tab emptied too',!OLD.test(await vals(other)),await vals(other));
ok('tab opened from a link emptied too',!OLD.test(await vals(shared)),await vals(shared));
await add(A,5);ok('old finished PDF not offered',await A.isHidden('#pk-ready'));
r=await save(A);ok('next PDF has no old details',!OLD.test(JSON.stringify(r)),r.text.slice(0,300));
// an edit after the PDF is ready also withdraws it
await fill(A);await wait();await A.fill('#pk-name','Fictional Second');ok('edit withdraws finished PDF',await A.isHidden('#pk-ready'));
// clear while a PDF is being made
let got=0;A.on('download',()=>got++);
await A.evaluate(()=>{document.getElementById('pk-save').click();document.getElementById('pk-clear').click();});await A.waitForTimeout(2500);ok('PDF in progress at clear is dropped',got===0,got);
// a booklet still being made when the dialog is closed must not turn up in the next patient's dialog
await A.evaluate(()=>__pk.set([{s:'rcm-diabetic-diet-guide',p:''}]));await fill(A);await A.click('#pk-book');
await A.evaluate(()=>{window.__late=0;const m=URL.createObjectURL;URL.createObjectURL=b=>{window.__late++;return m.call(URL,b);};document.getElementById('hb-make').click();document.getElementById('hb-dlg').close();document.getElementById('pk-clear').click();__pk.set([{s:'rcm-diabetic-diet-guide',p:'1-2'}]);document.getElementById('pk-book').click();});
await A.waitForSelector('#hb-make:not([disabled])',{timeout:30000});ok('old booklet not offered to the next patient',await A.isHidden('#hb-open')&&await A.evaluate(()=>__late)===0);
await A.click('#hb-make');await A.waitForSelector('#hb-open:not([hidden])',{timeout:30000});ok('next booklet still works',true);await A.click('#hb-dlg .hb-x button');
// removing the last handout one by one
await A.evaluate(()=>__pk.set([]));await add(A,1);await fill(A);await A.click('[data-rm]');await add(A,2);ok('removing last handout empties cover',!OLD.test(await vals(A)),await vals(A));
// cleared elsewhere while asleep: no storage event, only the stamp
await fill(A);await A.evaluate(()=>{localStorage.setItem('rcm-packet-cleared','x1');dispatchEvent(new PageTransitionEvent('pageshow',{persisted:true}));});ok('woken tab catches up',!OLD.test(await vals(A)),await vals(A));
// normal use keeps the details
await A.evaluate(()=>__pk.set([]));await add(A,1);await fill(A);await add(A,2);await A.locator('[data-rm]').first().click();ok('swapping one of several handouts keeps the cover',/Fictional Zzyzx/.test(await vals(A)));
ok('nothing typed is stored or linked',!OLD.test(await A.evaluate(()=>JSON.stringify(localStorage)+__pk.link())));
await b.close();srv.close();console.log(bad?bad+' failed':'all passed');process.exit(bad?1:0);})().catch(e=>{console.error(e);process.exit(2);});
