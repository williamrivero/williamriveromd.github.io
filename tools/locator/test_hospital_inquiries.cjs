const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.resolve(__dirname,'../..'),source=fs.readFileSync(path.join(root,'assets/locator.js'),'utf8');
function fn(name){const start=source.indexOf('  function '+name+'(');assert(start>=0);return source.slice(start,source.indexOf('\n  }',start)+4);}
const ctx=vm.createContext({});
vm.runInContext(`var state={hd:true},faSub={},el={sector:{disabled:true}},geographicNames=new Set();
function services(c){return c._services || [c._type || 'hd'];} function displayName(c){return c.n;} function isPrecise(){return false;}
${fn('fold')} ${fn('regionKey')} ${fn('isHdInquiry')}
${source.slice(source.indexOf('  var ALIASES ='),source.indexOf('  function expand('))}
${fn('expand')} ${fn('hay')} ${fn('matches')}`,ctx);
const data=JSON.parse(fs.readFileSync(path.join(root,'kidney-care/data',fs.readdirSync(path.join(root,'kidney-care/data')).find(n=>/^hospital-inquiries\..*\.json$/.test(n)))));
const manifest=JSON.parse(fs.readFileSync(path.join(root,'kidney-care/data/hospitals/hospitals-first.json')));
const records=manifest.details.flatMap(n=>JSON.parse(fs.readFileSync(path.join(root,'kidney-care/data/hospitals',n))).records);
function match(c,q){c={...c,m:c.c,_type:'hospitals',hospital_level:data.levels[c.id]};c._h=ctx.hay(c);return ctx.matches(c,ctx.expand(q).split(' ').filter(Boolean),false);}
for(const q of ['UST','SLMC','MMC','NKTI','PGH','PCMC','PHC','EAMC','VMMC','SPMC','BGHMC','JRRMMC','CGHMC','CSMC']){
 const found=records.filter(c=>match(c,q));assert(found.length,q+' must find a Level 3 hospital');
 console.log(q+': '+found.map(c=>c.n).join(' | '));
}
assert(records.some(c=>match(c,'slmc quezon')),'branch/location query');
assert(records.some(c=>match(c,'UST Manila')),'UST with location');
for(const level of ['Level 1','Level 2','Level 3']){
 const c={id:'test',n:'Test hospital',hospital_level:level,_type:'hospitals',_h:' test hospital '};
 assert.equal(ctx.matches(c,[],false),level==='Level 3');
 assert.deepEqual(Array.from(ctx.services(c)),['hospitals'],'inquiry must never become a confirmed HD service');
 c._services=['hospitals','hd'];assert(ctx.matches(c,[],false));assert(!ctx.isHdInquiry(c));
}
assert(data.records.every(r=>data.levels[r.id]==='Level 3'));
assert.equal(data.records.length,records.filter(r=>data.levels[r.id]==='Level 3').length);
const index=JSON.parse(fs.readFileSync(path.join(root,'kidney-care/data/hospitals/hospitals-index.json'))).records;
for(const query of ['UST','SLMC','MMC','slmc quezon']) {
 const tokens=ctx.expand(query).split(' ');
 const unloaded=index.filter(row=>tokens.every(t=>(' '+ctx.expand(row.slice(1).flat().join(' '))).includes(' '+t))).map(r=>r[0]);
 const loaded=records.filter(r=>match(r,query)).map(r=>r.id);
 assert(loaded.every(id=>unloaded.includes(id)),query+' lazy index parity');
}
console.log('PASS: aliases, branch search, lazy indexes, Level 1/2 exclusion, Level 3 inclusion, and separate HD identity.');
vm.runInContext(`var markerColors={hd:'',hospitals:'',pd:''}; ${fn('spriteTypes')}`,ctx);
assert(ctx.spriteTypes(true).includes('hospitals'),'HD filter must load hospital pin artwork');
vm.runInContext(`var EVERY=[],BYID={},searchNarrow=null; function located(c){return Number.isFinite(c.x)&&Number.isFinite(c.y);} function isPrecise(c){return c.q==='facility';} function applyPin(){} function facilityKey(){return '';} function nearEnough(){return true;} function pinRank(){return 1;} function fold(s){return String(s).toLowerCase();} ${fn('mergeServices')}`,ctx);
for(const [hdId,hospitalId] of Object.entries(data.kidney_links)) {
 const hospital=data.records.find(r=>r.id===hospitalId); assert(hospital,'linked hospital in inquiry activation payload');
 ctx.EVERY=[{...hospital,_type:'hospitals',facility_id:hospitalId,_h:' hospital '},
   {id:hdId,n:hospital.n,facility_id:hospitalId,x:0,y:0,q:'facility',a:'2026-12-31',_h:' hd '}];
 ctx.mergeServices();assert.equal(ctx.EVERY.length,1);
 const merged=ctx.EVERY[0];assert(!ctx.isHdInquiry(merged));assert(ctx.services(merged).includes('hd'));
 assert.equal(merged.x,hospital.x);assert.equal(merged.y,hospital.y);
 assert(merged._optional.some(r=>r.id===hdId),'preserve original HD source for accreditation');
 assert.equal(ctx.BYID[hdId].id,hospitalId,'old HD deep link resolves to consolidated hospital');
 ctx.state.year='2026';assert(ctx.matches(merged,[],false),'HD year filter uses retained source');ctx.state.year='';
}
console.log('PASS: hospital sprites in HD-only mode; exact-identity consolidation preserves HD provenance and hospital location.');
