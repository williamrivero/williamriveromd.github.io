/* Offline audit. Executes the current locator normalization/matcher read-only.
 * Tests full/lazy field parity and the production location scope. */
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '../..');
const read = p => JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
const source = fs.readFileSync(path.join(root,'assets/locator.js'),'utf8');
function fn(name) {
  const start = source.indexOf('  function '+name+'(');
  assert(start >= 0, name+' missing');
  return source.slice(start,source.indexOf('\n  }',start)+4);
}
const ctx = vm.createContext({});
vm.runInContext(`var state={},geographicNames=new Set(["cebu"]),faSub={cswdo:true},el={sector:{disabled:true}};
function services(c){return [c._type];} function isPrecise(){return false;}
function displayName(c){return c.n;} function zPackages(){return '';}
${fn('fold')}
${source.slice(source.indexOf('  var ALIASES ='),source.indexOf('  function expand('))}
${fn('isHdInquiry')} ${fn('regionKey')} ${fn('expand')} ${fn('hay')} ${fn('matches')}`,ctx);
const normalized = new Map();
const expand = s => { if(!normalized.has(s)) normalized.set(s,ctx.expand(s)); return normalized.get(s); };
const contains = (value,tokens) => tokens.every(t => (' '+expand(value)).includes(' '+t));
// Proposed reusable UI helper: also included verbatim in the review patch.
function searchScope(c,tokens) {
  const fields={city:c.c || c.m,province:c.p,region:c.r,name:c.n,address:c._publishedAddress || c.s || c.a};
  const matched=Object.keys(fields).filter(k=>contains(fields[k],tokens));
  return {fields:matched,rank:matched.some(k=>k==='city'||k==='province')?0:matched.includes('region')?1:2};
}
function select(records,query) {
  const tokens=expand(query).split(' ').filter(Boolean);
  return records.map(c=>({record:c,...searchScope(c,tokens)}))
    .filter(m=>m.fields.length).sort((a,b)=>a.rank-b.rank);
}
let checked=0;
for (const type of ['yakap','gamot','tbdots','assist-local']) {
  const records=read(`kidney-care/data/${type}/${type}.json`).records;
  const payload=read(`kidney-care/data/${type}/${type}-index.json`);
  const index=Array.isArray(payload)?payload:payload.records;
  assert.equal(index.length,records.length);
  records.forEach((r,i)=>assert.deepEqual(index[i].slice(0,7),[r.id,r.n,r.c,type,r.p,r.r,r.a]));
  const lazy=index.map(r=>({id:r[0],n:r[1],c:r[2],p:r[4],r:r[5],a:r[6]}));
  const queries=new Set(['Cebu',...records.flatMap(r=>[r.c,r.p]).filter(Boolean)]);
  for (const q of queries) {
    const full=select(records,q), compact=select(lazy,q);
    assert.deepEqual(compact.map(m=>[m.record.id,m.fields]),full.map(m=>[m.record.id,m.fields]));
    const tokens=expand(q).split(' ').filter(Boolean);
    // Queries occurring exclusively in city/province cannot escape that scope.
    const onlyLocation=full.length && full.every(m=>m.fields.every(f=>['city','province'].includes(f)));
    if (onlyLocation) {
      checked++;
      assert(full.every(m=>contains(m.record.c,tokens)||contains(m.record.p,tokens)));
    }
  }
  const tokens=['cebu'];
  const actual=records.filter(r=>{
    const c={...r,m:r.c,s:r.a,_type:type};c._h=ctx.hay(c);
    return ctx.matches(c,tokens,true);
  });
  const scoped=select(records,'Cebu');
  assert.deepEqual(actual.map(r=>r.id).sort(),scoped.filter(m=>m.rank===0 || m.fields.includes("region")).map(m=>m.record.id).sort());
  console.log(`${type}: ${actual.length} current Cebu matches; ${scoped.filter(m=>m.rank===0).length} city/province matches`);
  for(const m of scoped.filter(m=>m.rank!==0)) {
    console.log(JSON.stringify({id:m.record.id,name:m.record.n,city:m.record.c,province:m.record.p,matched:Object.fromEntries(m.fields.map(f=>[f,({name:'n',address:'a',region:'r'})[f] ? m.record[({name:'n',address:'a',region:'r'})[f]] : null]))}));
    assert(m.fields.includes('address')||m.fields.includes('name')||m.fields.includes('region'));
  }
  if(type==='yakap') for(const id of ['yk-1086','yk-1517','yk-3688']) {
    assert(!actual.some(r=>r.id===id),'A Cebu street address outside Cebu must not match a Cebu location search');
    assert.deepEqual(scoped.find(m=>m.record.id===id).fields,['address']);
  }
  if(type!=='assist-local') assert(scoped.some(m=>m.rank===0));
}
assert(checked>0);
console.log(`PASS: ${checked} location-only queries; full/lazy field parity; Cebu secondary matches explicitly labeled. production location scope excludes address-only Cebu matches.`);
module.exports={searchScope,select};

// Round 4: explicitly cover all four type contracts, including HD and the
// assistance pilot (which intentionally contains no Cebu offices).
const hd=read('kidney-care/data/'+fs.readdirSync(path.join(root,'kidney-care/data')).find(n=>/^fdc\..*\.json$/.test(n))).c;
const hdMatches=select(hd,'Cebu');
assert(hdMatches.some(m=>m.rank===0),'HD has Cebu city/province matches');
assert(hdMatches.every((m,i)=>!i || hdMatches[i-1].rank<=m.rank),'HD location matches rank first');
for(const type of ['HD','yakap','gamot','assist-local']) {
  const fixture=[{id:'street',n:'Health Office',c:'Taguig',p:'Metro Manila',a:'Cebu Street'},
    {id:'city',n:'Clinic',c:'Cebu City',p:'Cebu'},
    {id:'name',n:'Cebu Clinic',c:'Manila',p:'Metro Manila'}];
  assert.deepEqual(select(fixture,'Cebu').map(m=>m.record.id),['city','street','name'],type+' location fields rank before name/address');
  const normalized=fixture.map(r=>({...r,m:r.c,s:r.a,_type:type==='HD'?'hd':type,_sub:'cswdo'}));
  normalized.forEach(c=>c._h=ctx.hay(c));
  assert.deepEqual(normalized.filter(c=>ctx.matches(c,['cebu'],true)).map(c=>c.id),['city'],type+' production geographic scope');
}
console.log('PASS: Round 4 HD/YAKAP/GAMOT/assistance location-first ranking and production Cebu scope.');
