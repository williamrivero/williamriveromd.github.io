/* Exercise the production decoder, hashing, regional selection and lazy cache. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'../..'), source=fs.readFileSync(path.join(root,'assets/locator.js'),'utf8');
function fn(name){const a=source.indexOf('  function '+name+'(');assert(a>=0);return source.slice(a,source.indexOf('\n  }',a)+4);}
const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
const ctx=vm.createContext({Math,Promise,fullRecords:d=>d.records, state:{},map:null});
vm.runInContext(fn('decodeCompact')+fn('detailShard')+fn('firstRegion'),ctx);
assert.equal(ctx.firstRegion(),'NCR');
for(const [x,y,region] of [[120,16,'Luzon'],[123.9,10.3,'Visayas'],[125.6,7.1,'Mindanao']]) {ctx.state.here={x,y};assert.equal(ctx.firstRegion(),region);}
(async()=>{
for(const type of ['yakap','gamot']){
 const dir=`kidney-care/data/${type}/`, full=read(dir+type+'.json'),manifest=read(dir+type+'-first.json'),compact=read(dir+type+'-compact.json');
 const shardCache=new Map(); const rows=ctx.decodeCompact(compact);assert.equal(rows.length,full.records.length);
 const regional=Object.values(manifest.regions).flatMap(f=>ctx.decodeCompact(read(dir+f)));
 assert.equal(new Set(regional.map(r=>r.id)).size,rows.length);
 const expected=new Map(full.records.map(r=>[r.id,r]));
 for(const row of regional){const raw=expected.get(row.id);assert(raw);for(const k of ['id','n','c','p','r','pr','type'])assert.equal(row[k],raw[k]);// Compact quick-call contacts may be a landline subset; full PDF contacts must hydrate from details.
 if(row.phone)for(const phone of row.phone.split(' / '))assert(raw.phone.includes(phone));for(const k of ['x','y'])raw[k]===null?assert.equal(row[k],null):assert(Math.abs(row[k]-raw[k])<=0.00000501);assert(!('a' in row));const file=dir+manifest.details[ctx.detailShard(row.id)];if(!shardCache.has(file))shardCache.set(file,read(file));const shard=shardCache.get(file);assert.deepEqual(shard.records.find(r=>r.id===row.id),raw);}
 let requests=0;
 ctx.compactMeta={[type]:manifest};ctx.detailLoads={};ctx.fetchJSON=async url=>{requests++;return read(url.slice(1));};ctx.normalizeOptional=r=>({...r});
 vm.runInContext(fn('loadDetails'),ctx);
 rows.forEach(r=>r._type=type); const a=rows[0];assert.equal(requests,0);await ctx.loadDetails(a);assert.equal(requests,1);assert.equal(a.a,expected.get(a.id).a);await ctx.loadDetails(a);assert.equal(requests,1);
 const b=rows.find(r=>r.id!==a.id&&ctx.detailShard(r.id)===ctx.detailShard(a.id));await ctx.loadDetails(b);assert.equal(requests,1);
 console.log(type+': compact parity, all regional IDs, 64 detail shards, on-open cache passed');
}
assert(source.includes('types.forEach(function(t)')&&source.includes('state[t] = true; loadType(t);'));
assert(fs.readFileSync('assets/locator-card.js','utf8').includes('height:560px;overflow:auto;contain:layout'));
assert(fs.readFileSync('assets/locator-card.js','utf8').includes('Loading details'));
assert(source.includes('c._publishedAddress || [c.s, displayName({n:c.barangay})]') && source.includes('[c.m || c.c, c.p].reduce'));
})().catch(e=>{console.error(e);process.exitCode=1;});
