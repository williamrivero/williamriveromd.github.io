import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import '../../assets/academy-curriculum-core.js';
import {catalog,banks} from '../../functions-lib/curriculum-catalog.js';
import {validateCurriculum} from '../../functions-lib/curriculum.js';
import {publicRecord} from '../../functions-lib/certs.js';
const core=globalThis.RCMCurriculum;
const track='nephrology-nursing',ver=catalog.tracks[track],t=catalog.versions[ver];
const a=core.normalize({v:1,catalog:ver,track,modules:['01','03','07','08','12','14','15'],perModule:3,title:'Custom Hemodialysis Nurse Curriculum',assignedBy:'Dr. Test',facility:'Test Facility',readMinutes:{'01':0}},catalog);
assert.equal(a.readMinutes['01'],t.modules.find(m=>m.id==='01').minutes,'reading-time overrides must be ignored');
assert.deepEqual(core.normalize(core.decode(core.encode(a)),catalog),a);
assert.equal(await core.id(a),await core.id(core.normalize({...a,modules:a.modules.slice().reverse()},catalog)));
assert.notEqual(await core.id(a),await core.id(core.normalize({...a,perModule:2},catalog)));
assert.throws(()=>core.normalize({...a,modules:['01','01']},catalog));
assert.throws(()=>core.normalize({...a,modules:['99']},catalog));
assert.throws(()=>core.normalize({...a,assignedBy:'<script>'},catalog));
for (const value of [undefined, '', '   ']) {
 const unsigned=core.normalize({...a,assignedBy:value},catalog);
 assert.equal(unsigned.assignedBy,'');
 assert.deepEqual(core.normalize(core.decode(core.encode(unsigned)),catalog),unsigned);
}

assert.throws(()=>core.decode('not valid'));
for(let n=0;n<5;n++) {
 const tooShort={...a,modules:a.modules.slice(0,n)};
 assert.throws(()=>core.normalize(tooShort,catalog),/at least 5/);
 await assert.rejects(validateCurriculum({curriculum:tooShort}),/at least 5/);
}
assert.equal(core.normalize({...a,modules:a.modules.slice(0,5)},catalog).modules.length,5);
const mods=core.selected(a,catalog),bank=banks[ver].modules.filter(m=>a.modules.includes(m.id));
const results=mods.map(m=>({id:m.id,score:5,total:5,passed:true,date:'2026-12-03',seconds:m.minutes*60}));
const answers=bank.flatMap(m=>{const critical=m.questions.filter(q=>q.critical),rest=m.questions.filter(q=>!q.critical);return critical.concat(rest.slice(0,Math.max(0,Math.min(a.perModule,m.questions.length)-critical.length))).map(q=>({module:m.id,question:q.id,answer:q.correct}));});
const body={curriculum:a,results,final_test:{answers,minutes:1},score:0,total:1};
const good=await validateCurriculum(body);assert.equal(good.score,answers.length);assert.equal(good.modules,7);
assert.equal(good.snapshot.modules.length,7);assert.equal(good.study_min,mods.reduce((n,m)=>n+m.minutes,0));
const clone=()=>structuredClone(body);
let bad=clone();bad.results[0].seconds--;await assert.rejects(validateCurriculum(bad),/reading_time/);
bad=clone();bad.results.pop();await assert.rejects(validateCurriculum(bad),/modules/);
bad=clone();bad.results[0].passed=false;await assert.rejects(validateCurriculum(bad),/modules/);
bad=clone();bad.results[0].score=3;await assert.rejects(validateCurriculum(bad),/modules/);
bad=clone();bad.final_test.answers.pop();await assert.rejects(validateCurriculum(bad),/final_test/);
bad=clone();bad.final_test.answers[0]={...bad.final_test.answers[1]};await assert.rejects(validateCurriculum(bad),/final_test/);
bad=clone();bad.final_test.answers.forEach(x=>x.answer=-1);await assert.rejects(validateCurriculum(bad),/not_passed/);
bad=clone();delete bad.final_test;await assert.rejects(validateCurriculum(bad),/final_test/);
assert.notEqual((await validateCurriculum({...body,curriculum:{...a,title:'Another curriculum'}})).exam,good.exam);
assert.equal(publicRecord({curriculum:JSON.stringify(good.snapshot)}).curriculum.final_test.answers,undefined);
assert.equal(publicRecord({}).curriculum,null);
// Existing v1 links keep their exact identifier; a v2 assignment without extra modules collapses to v1.
assert.equal(core.canonical(a),JSON.stringify({v:1,catalog:a.catalog,track:a.track,modules:a.modules,perModule:3,completeBy:'',title:a.title,assignedBy:a.assignedBy,facility:a.facility}));
assert.deepEqual(core.normalize({...a,v:2,extra:[]},catalog),a);
// Modules from several tracks: same two-digit ids stay apart, and every gate applies to each module.
const rl=catalog.tracks['resuscitation-lab'],dp=catalog.tracks['disaster-preparedness'];
const mix=core.normalize({...a,v:2,modules:['01','03'],extra:[[rl,['03','01']],[dp,['02']]]},catalog);
assert.equal(mix.v,2);assert.deepEqual(mix.extra,[[dp,['02']],[rl,['01','03']]]);
assert.deepEqual(core.normalize(core.decode(core.encode(mix)),catalog),mix);
assert.deepEqual(core.normalize(JSON.parse(JSON.stringify(mix)),catalog),mix);
assert.deepEqual(core.selected(mix,catalog).map(m=>m.id),['01','03','disaster-preparedness/02','resuscitation-lab/01','resuscitation-lab/03']);
const mx=extra=>core.normalize({...a,v:2,extra},catalog);
assert.throws(()=>mx([[ver,['02']]]),/twice/);assert.throws(()=>mx([[rl,['01']],[rl,['02']]]),/twice/);
assert.throws(()=>mx([[rl,['99']]]),/unknown/);assert.throws(()=>mx([['nope',['01']]]),/unavailable/);assert.throws(()=>mx([[rl,['01','01']]]));
const patients=catalog.tracks['patients-care-partners'];
assert.throws(()=>mx([[patients,catalog.versions[patients].modules.slice(0,44).map(m=>m.id)]]),/up to 50/);
{
 const ms=core.selected(mix,catalog),qs=core.questions(mix,catalog,banks);
 const b={curriculum:mix,results:ms.map(m=>({id:m.id,score:5,total:5,passed:true,date:'2026-12-26',seconds:m.minutes*60})),final_test:{minutes:1,answers:qs.flatMap(m=>{const k=m.questions.filter(q=>q.critical),r=m.questions.filter(q=>!q.critical);return k.concat(r.slice(0,Math.max(0,Math.min(3,m.questions.length)-k.length))).map(q=>({module:m.id,question:q.id,answer:q.correct}));})}};
 const ok=await validateCurriculum(b);assert.equal(ok.modules,5);assert.equal(ok.snapshot.modules[3].track_name,'Dialysis Team Resuscitation Lab');assert.equal(ok.snapshot.modules[3].module,'01');assert.equal(ok.snapshot.modules[0].track_name,undefined);
 const swap=structuredClone(b);swap.results[3].id='01';await assert.rejects(validateCurriculum(swap),/modules/);
 const short=structuredClone(b);short.results[4].seconds--;await assert.rejects(validateCurriculum(short),/reading_time/);
 const miss=structuredClone(b);miss.final_test.answers=miss.final_test.answers.filter(x=>x.module!=='resuscitation-lab/01');await assert.rejects(validateCurriculum(miss),/final_test/);
}
console.log('Passed mixed-track curriculum checks.');
let n=0;
for(const [id,version] of Object.entries(catalog.tracks)){
 const t=catalog.versions[version],b=banks[version];assert.equal(t.id,id);assert.equal(t.modules.length,b.modules.length);
 for(const m of t.modules){assert.equal(m.minutes,Math.max(1,Math.ceil(m.words/238+m.images/4)));assert(m.words>0);assert(b.modules.find(x=>x.id===m.id).questions.length>0);n++;}
}
console.log(`Passed curriculum validation and completion-gate tests across ${Object.keys(catalog.tracks).length} tracks and ${n} modules.`);

const {onRequestPost}=await import('../../functions/api/certs.js');
let insert=null;
const database={prepare(sql){return {bind(...values){this.values=values;return this;},async all(){return {results:[]};},async first(){return sql.includes('COUNT')?{n:0}:null;},async run(){if(sql.startsWith('INSERT'))insert={sql,values:this.values};return {success:true};}};}};
const ctx=b=>({request:new Request('https://test.invalid/api/certs',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}),env:{REVIEWS_DB:database},waitUntil(){}});
let response=await onRequestPost(ctx({...body,name:'Test Learner',exam:'custom-curriculum'}));
assert.equal(response.status,200,await response.clone().text());
assert.equal((insert.sql.match(/\?/g)||[]).length,insert.values.length);
const recordOf=i=>i.values.find(v=>typeof v==='string'&&v.startsWith('{')&&v.includes('"modules"'))??null;
const snapshot=JSON.parse(recordOf(insert));assert.equal(snapshot.modules.length,7);
response=await onRequestPost(ctx({name:'Test Learner',track:'Hemodialysis Nurse',exam:'nephrology-nursing-final-exam',score:34,total:40,modules:17,modules_passed:17,exam_min:40,study_min:450}));
assert.equal(response.status,200,await response.clone().text());assert.equal(recordOf(insert),null,'full-track certificate must remain unchanged');
response=await onRequestPost(ctx({name:'Test Learner',track:'Custom',exam:good.exam,score:40,total:40}));assert.equal(response.status,400);
console.log('Passed certificate API integration, SQL binding, custom-record persistence, and full-track regression checks.');

const withDue=core.normalize({...a,completeBy:'2026-12-20'},catalog);
assert.equal(withDue.completeBy,'2026-12-20');
assert.notEqual(await core.id(a),await core.id(withDue));
assert.equal((await validateCurriculum({...body,curriculum:withDue})).snapshot.complete_by,'2026-12-20');
assert.throws(()=>core.normalize({...a,completeBy:'2026-02-30'},catalog));
assert.throws(()=>core.normalize({...a,completeBy:'<script>'},catalog));
console.log('Passed completion-date validation and assignment-version checks.');

const {spawnSync}=await import('node:child_process');
const searchCheck=spawnSync('python3',['-c',`from pathlib import Path
from tools.academy import apply_search as s
names=sorted(p.name for p in Path('academy').glob('*.html'))
assert s.SKIP.search('custom-curriculum.html')
assert 'custom-curriculum' not in s.hubs(names)
for name in names:
 if not s.SKIP.search(name):s.record(Path('academy')/name,s.hero_names(),s.hubs(names))`],{encoding:'utf8'});
assert.equal(searchCheck.status,0,searchCheck.stderr);
console.log('Passed Academy search-index compatibility check.');
