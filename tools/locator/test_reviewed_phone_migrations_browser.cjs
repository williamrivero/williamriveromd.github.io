const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),os=require('node:os');
const {closeAll}=require(path.join(os.homedir(),'.cache/kc-shots/perf/guard.js'));
const {webkit}=require(path.join(os.homedir(),'.cache/kc-shots/node_modules/playwright'));
const reviewed=JSON.parse(fs.readFileSync('data/locator/reviewed-phone-migrations.json'));
const immediateBody=fs.readFileSync('assets/locator.js','utf8').split('  function immediatePhone(c) {')[1].split('  function immediateActions(c) {')[0].replace(/}\s*$/, '');
const immediatePhone=new Function('c',immediateBody);
for(const item of reviewed.approved)assert.equal(immediatePhone({phone:'+63 02 '+item.legacy,phone_migrations:[item]}),item.tel);
console.log('PASS245 immediate/row Call targets without optional phone chunk');
const base=process.env.LOCATOR_TEST_URL||'http://127.0.0.1:8793/kidney-care/';
(async()=>{const browser=await webkit.launch();try{
 const unit=await browser.newPage();await unit.setContent('<body></body>');await unit.addScriptTag({path:'assets/locator-phone.js'});await unit.addScriptTag({path:'assets/locator-card.js'});
 const checked=await unit.evaluate(reviewed=>{const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');const module=RCMLocatorCard(()=>({esc,displayName:c=>c.n,address:()=>'',META:{as_of:'2026-12-04'},ZMETA:{},fmtDate:v=>v,SITE:'https://renalcarematters.com/kidney-care/',today:'2026-12-04'}));let count=0;for(const item of reviewed.approved){const c={id:item.id,n:'Reviewed facility',m:'Quezon City',p:'Metro Manila',phone:'+63 02 '+item.legacy,phone_migrations:[item]};const value=module.phoneValue(c.phone,c);if(value[1]!==item.tel)throw Error(JSON.stringify(value));if(!module.phoneHtml(value).includes('Historical migration; active line unverified.'))throw Error('Missing note');if(!module.phoneHtml(value).includes(c.phone))throw Error('Missing original');if(!module.contactBlock(c).includes('active line unverified'))throw Error('Missing share note');if(!module.phoneValue(c.phone+' loc. 123',c)[0].includes('local 123'))throw Error('Lost extension');const quick=module.phoneValue(item.tel,c);if(!quick[3])throw Error('Missing compact provenance');count++}for(const item of reviewed.review){const value=module.phoneValue('+63 02 '+item.legacy,{id:item.id,m:'Quezon City',p:'Metro Manila'});if(value[1])throw Error('Disputed conversion became callable')}return count},reviewed);assert.equal(checked,245);await unit.close();console.log('PASS245 reviewed pairs display/tel/provenance/original/share;2disputed remain unresolved');
 const fdc=JSON.parse(fs.readFileSync(fs.readdirSync('kidney-care/data').filter(f=>/^fdc\..*\.json$/.test(f)).map(f=>'kidney-care/data/'+f)[0]));const samples=[fdc.c.find(c=>c.phone_migrations)];
 for(const type of ['hospitals','laboratories','blood']){const dir='kidney-care/data/'+type,m=JSON.parse(fs.readFileSync(dir+'/'+type+'-first.json'));samples.push(m.details.flatMap(f=>JSON.parse(fs.readFileSync(dir+'/'+f)).records).find(c=>c.phone_migrations))}
 for(const [i,c] of samples.entries()){
  const type=['hd','hospitals','laboratories','blood'][i],context=await browser.newContext({viewport:{width:820,height:1180}}),page=await context.newPage();await page.route('**/*',r=>new URL(r.request().url()).hostname===new URL(base).hostname?r.continue():r.abort());
  await page.goto(base+'?show='+type+'&c='+c.id+'&card=1',{waitUntil:'domcontentloaded'});await page.locator('#lc-expanded-dialog').waitFor();await page.locator('#lc-expanded-dialog .lc-published-details .lc-phone-published').filter({hasText:'Historical migration; active line unverified.'}).first().waitFor();
  assert(await page.locator('#lc-expanded-dialog a[href="tel:'+c.phone_migrations[0].tel+'"]').count()>0);assert((await page.locator('#lc-expanded-dialog').textContent()).includes('Published:'));
  await context.close();console.log('PASS actual hydratedcard migratedCall/provenance/publishedoriginal',type,c.id);
 }
}finally{await browser.close();await closeAll()}})().catch(e=>{console.error(e);process.exitCode=1});
