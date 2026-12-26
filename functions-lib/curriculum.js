/* Validation for custom curricula. Regrades the reported final answers against the versioned bank.
 * Activity and module quiz evidence remain browser-reported, as in the existing Academy.
 */
import '../assets/academy-curriculum-core.js';
import {catalog,banks} from './curriculum-catalog.js';
const core=globalThis.RCMCurriculum;
export async function validateCurriculum(body){
  const a=core.normalize(body.curriculum,catalog),id=await core.id(a),mods=core.selected(a,catalog);
  if(!Array.isArray(body.results)||body.results.length!==mods.length)throw Error('modules');
  const seen=new Set();let active=0;
  const results=mods.map(m=>{
    const r=body.results.find(x=>x.id===m.id);
    if(!r||seen.has(r.id)||!core.passing({s:r.score,t:r.total,p:r.passed},m)||!/^\d{4}-\d{2}-\d{2}$/.test(r.date||''))throw Error('modules');
    if(!Number.isInteger(r.seconds)||r.seconds<a.readMinutes[m.id]*60||r.seconds>6000000)throw Error('reading_time');
    seen.add(r.id);active+=r.seconds;
    return {id:m.id,...(m.id===m.mid?{}:{module:m.mid,track_name:m.trackName}),title:m.title,href:m.href,minimum_minutes:m.minutes,words:m.words,images:m.images,score:r.score,total:r.total,date:r.date,active_seconds:r.seconds};
  });
  const final=body.final_test;
  if(!final||!Array.isArray(final.answers)||final.answers.length>5000||!Number.isInteger(final.minutes)||final.minutes<1||final.minutes>5000)throw Error('final_test');
  const bank=core.questions(a,catalog,banks);
  const questions=new Set(),counts={};let score=0,safe=true;
  for(const answer of final.answers){
    const m=bank.find(m=>m.id===answer.module),q=m&&m.questions.find(q=>q.id===answer.question);
    const key=answer.module+':'+answer.question;
    if(!q||questions.has(key)||!Number.isInteger(answer.answer)||answer.answer < -1||answer.answer>=q.options.length)throw Error('final_test');
    questions.add(key);counts[m.id]=(counts[m.id]||0)+1;
    if(answer.answer===q.correct)score++;else if(q.critical)safe=false;
  }
  for(const m of bank){
    const critical=m.questions.filter(q=>q.critical),required=Math.max(Math.min(a.perModule,m.questions.length),critical.length);
    if(counts[m.id]!==required||critical.some(q=>!questions.has(m.id+':'+q.id)))throw Error('final_test');
  }
  const total=final.answers.length;
  if(!total||score<Math.ceil(total*.8)||!safe||final.minutes>total)throw Error('not_passed');
  return {id,assignment:a,track:a.title,exam:'custom-'+id+'-final-exam',score,total,modules:mods.length,active_min:Math.round(active/60),exam_min:final.minutes,study_min:mods.reduce((n,m)=>n+m.minutes,0),snapshot:{id,title:a.title,track:a.track,track_name:[...new Set(mods.map(m=>m.trackName))].join(' + '),catalog:a.catalog,complete_by:a.completeBy,assigned_by:a.assignedBy,facility:a.facility,policy:catalog.versions[a.catalog].policy,per_module:a.perModule,modules:results,final_test:{score,total,minutes:final.minutes,answers:final.answers}}};
}
