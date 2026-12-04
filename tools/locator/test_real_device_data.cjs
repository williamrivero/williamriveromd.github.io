/* Final compact/shard regression against the production location indexer and hydration. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'../..');
const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
const source=fs.readFileSync(path.join(root,'assets/locator.js'),'utf8');
function fn(name){const a=source.indexOf('  function '+name+'(');assert(a>=0);return source.slice(a,source.indexOf('\n  }',a)+4);}
const ctx=vm.createContext({Math,Promise,state:{},faSub:{cswdo:true},el:{sector:{disabled:true}},
 fullRecords:d=>d.records,services:c=>[c._type],isPrecise:()=>false,
 displayName:c=>c.n,serviceKey:c=>c.n,zPackages:()=>''});
vm.runInContext(`var geographicNames=new Set(),searchAddresses={},compactMeta={},detailLoads={};
${fn('fold')}
${source.slice(source.indexOf('  var ALIASES ='),source.indexOf('  function expand('))}
${['regionKey','expand','indexGeography','hay','matches','normalizeOptional','decodeCompact','detailShard','loadDetails'].map(fn).join('\n')}`,ctx);
const dir='kidney-care/data/yakap/', manifest=read(dir+'yakap-first.json');
ctx.compactMeta={yakap:manifest};ctx.fetchJSON=async url=>read(url.slice(1));
const rows=ctx.decodeCompact(read(dir+'yakap-compact.json')).map(r=>ctx.normalizeOptional(r,'yakap'));
const expected={
 'yk-1086':['Luzviminda Health Center','Luzon St cor Cebu St Brgy 558','Sampaloc, Manila','City of Manila'],
 'yk-1517':['City Government of Taguig / Pitogo Health Center','502 Cebu St, Brgy Pitogo','Taguig','Taguig City'],
 'yk-3688':['President Roxas Provincial Community Hospital','New Cebu','President Roxas','North Cotabato']
};
(async()=>{
 assert(ctx.geographicNames.has('cebu'), 'Production index must recognize bare Cebu');
 for(const [id,fields] of Object.entries(expected)){
  const c=rows.find(r=>r.id===id);assert(c);assert.equal(c.n,fields[0]);
  assert.equal(ctx.matches(c,['cebu'],true),false,id+' compact must not match Cebu');
  await ctx.loadDetails(c);
  assert.deepEqual([c.n,c._publishedAddress,c.c,c.p],fields);
  assert.equal(ctx.matches(c,['cebu'],true),false,id+' hydrated must not match Cebu');
  assert(ctx.expand(c._publishedAddress).includes('cebu'));
 }
 const alcantara=rows.find(r=>r.id==='yk-2673');await ctx.loadDetails(alcantara);
 assert.equal(alcantara.email,'alcantaracebu.rhu@gmail.com');
 assert.equal(alcantara.phone,'(0922) 513-9386 / (032) 473-9328');
 assert.equal(alcantara._publishedAddress,'J. Templado Street, Poblacion,');
 assert.equal(alcantara.accredited_until,'12/31/2026');assert.equal(alcantara.sector,'G');
 for(const kind of ['yakap','gamot']){
  const m=read(`kidney-care/data/${kind}/${kind}-first.json`);
  assert.equal(m.counts.records,m.meta.count);
  assert.equal(Object.values(m.counts.by_region).reduce((a,b)=>a+b,0),m.meta.count);
  for(const [region,file] of Object.entries(m.regions))assert.equal(m.counts.by_activation_region[region],read(`kidney-care/data/${kind}/${file}`).records.length);
 }
 const counts=read('kidney-care/data/build-counts.json').services.assistance;
 assert.equal(counts.records,42);assert.equal(counts.standalone_pins+counts.hospital_badges+counts.lookup_only,counts.records);
 assert.equal(Object.values(counts.by_subtype).reduce((a,b)=>a+b,0),counts.records);
 console.log('PASS: three named final compact/shard regressions, production geographic alias fix, Alcantara hydration, national/region/assistance counts');
})().catch(e=>{console.error(e);process.exitCode=1;});
