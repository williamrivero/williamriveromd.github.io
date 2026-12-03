/* Timed final assessment, stratified across the exact assigned module set. */
(function(){
 "use strict";
 var assignment,ident,mods,catalog,host,notify,bank,attempt=null,timer=null;
 var core=window.RCMCurriculum,EXAMS="rcm-custom-exams";
 function get(k){try{return JSON.parse(localStorage.getItem(k)||"{}")||{};}catch(e){return {};}}
 function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
 function eligible(){var p=get("rcm-cert-progress")[assignment.track]||{},tm=get("rcm-cert-time")[assignment.track]||{};return mods.every(function(m){return core.passing(p[m.id],m)&&Number(tm[m.id])>=assignment.readMinutes[m.id]*60;});}
 function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var n=new Uint32Array(1);crypto.getRandomValues(n);var j=n[0]%(i+1),v=a[i];a[i]=a[j];a[j]=v;}return a;}
 function saved(){var r=get(EXAMS)[ident];return r&&grade(r).passed?r:null;}
 function grade(r){
   if(!r||!Array.isArray(r.answers))return {passed:false};
   var score=0,total=0,safe=true,seen=new Set(),counts={};
   for(var a of r.answers){var m=bank.modules.find(function(m){return m.id===a.module;}),q=m&&m.questions.find(function(q){return q.id===a.question;});if(!q||seen.has(a.module+":"+a.question))return {passed:false};seen.add(a.module+":"+a.question);counts[a.module]=(counts[a.module]||0)+1;total++;if(a.answer===q.correct)score++;else if(q.critical)safe=false;}
   var coverage=bank.modules.every(function(m){return counts[m.id]===Math.max(Math.min(assignment.perModule,m.questions.length),m.questions.filter(function(q){return q.critical;}).length)&&m.questions.filter(function(q){return q.critical;}).every(function(q){return seen.has(m.id+":"+q.id);});});
   return {passed:coverage&&total>0&&score>=Math.ceil(total*.8)&&safe,score:score,total:total};
 }
 function render(){
   if(attempt)return;
   var r=saved();
   if(r){host.innerHTML='<p class="cc-status">Custom final test passed: '+r.score+'/'+r.total+' ('+Math.round(r.score/r.total*100)+'%).</p><p class="cc-note">Saved on this browser. Minimum reading times and module quiz passes must also remain satisfied.</p>';return;}
   host.innerHTML='<p>'+assignment.perModule+' questions per selected module (or all available if fewer), plus any additional tagged safety-critical questions. Pass at 80% with all safety-critical answers correct. One minute per question. Only the first submission of each set counts; a retake draws a new set.</p><button type="button" id="cc-exam-start"'+(eligible()?'':' disabled')+'>Start custom final test</button>'+(eligible()?'':'<p class="cc-note">Complete every selected module’s reading time and quiz before starting.</p>');
   document.getElementById("cc-exam-start").onclick=start;
 }
 function start(){
   if(!eligible())return;
   var qs=[];bank.modules.forEach(function(m){var critical=m.questions.filter(function(q){return q.critical;}),others=shuffle(m.questions.filter(function(q){return !q.critical;})),take=Math.max(0,Math.min(assignment.perModule,m.questions.length)-critical.length);critical.concat(others.slice(0,take)).forEach(function(q){qs.push({module:m.id,q:q});});});
   qs=shuffle(qs);attempt={questions:qs,start:Date.now(),deadline:Date.now()+qs.length*60000};
   host.innerHTML='<p id="cc-exam-clock" role="timer" aria-live="off"></p><form id="cc-final-form">'+qs.map(function(x,i){return '<fieldset><legend>'+(i+1)+'. '+esc(x.q.stem)+'</legend>'+shuffle(x.q.options.map(function(v,j){return {v:v,j:j};})).map(function(o){return '<label><input type="radio" name="final-'+i+'" value="'+o.j+'"> '+esc(o.v)+'</label>';}).join('')+'</fieldset>';}).join('')+'<button type="submit">Submit final test</button></form><p class="cc-note">Reloading abandons this attempt. Leaving the page does not pause the clock.</p>';
   document.getElementById("cc-final-form").addEventListener("change",function(){if(attempt&&Date.now()>=attempt.deadline)finish();});
   document.getElementById("cc-final-form").onsubmit=function(e){e.preventDefault();finish();};tick();timer=setInterval(tick,1000);
 }
 function tick(){if(!attempt)return;var left=Math.max(0,Math.ceil((attempt.deadline-Date.now())/1000));document.getElementById("cc-exam-clock").textContent=Math.floor(left/60)+":"+String(left%60).padStart(2,"0")+" remaining";if(left<=0)finish();}
 function finish(){
   if(!attempt)return;
   clearInterval(timer);var now=Date.now(),r={answers:attempt.questions.map(function(x,i){var el=host.querySelector('input[name="final-'+i+'"]:checked');return {module:x.module,question:x.q.id,answer:el?Number(el.value):-1};}),minutes:Math.max(1,Math.min(attempt.questions.length,Math.ceil((now-attempt.start)/60000))),date:new Date().toISOString().slice(0,10)};
   var verdict=grade(r);r.score=verdict.score;r.total=verdict.total;r.passed=verdict.passed;
   if(r.passed){try{var all=get(EXAMS);all[ident]=r;localStorage.setItem(EXAMS,JSON.stringify(all));}catch(e){host.innerHTML='<p role="alert">Your test passed, but this browser cannot save the result. Enable browser storage and take a new test.</p>';attempt=null;return;}}
   var detail=attempt.questions.map(function(x,i){var a=r.answers[i];return '<li>'+esc(x.q.stem)+'<br><strong>'+(a.answer===x.q.correct?'Correct':'Incorrect or unanswered')+'</strong> · Correct answer: '+esc(x.q.options[x.q.correct])+'</li>';}).join('');
   attempt=null;host.innerHTML='<p class="'+(r.passed?'cc-status':'cc-error')+'">'+(r.passed?'Passed':'Not yet passed')+': '+r.score+'/'+r.total+' ('+Math.round(r.score/r.total*100)+'%). '+(!r.passed?'Reach 80% and answer every safety-critical question correctly.':'')+'</p><details><summary>Review answers</summary><ol>'+detail+'</ol></details>'+(!r.passed?'<button type="button" id="cc-exam-again">Draw a new test</button>':'');
   if(!r.passed)document.getElementById("cc-exam-again").onclick=render;else notify();
 }
 window.RCMCustomExam={init:async function(a,id,m,c,fn){assignment=a;ident=id;mods=m;catalog=c;notify=fn;host=document.getElementById("cc-exam");try{var response=await fetch(c.versions[a.catalog].bank);if(!response.ok)throw Error("The custom final-test bank could not load. Reconnect and reload.");var source=await response.json();bank={modules:source.modules.filter(function(m){return a.modules.includes(m.id);})};if(bank.modules.length!==a.modules.length||bank.modules.some(function(m){return !m.questions.length;}))throw Error("A selected module has no final-test questions.");render();window.addEventListener("rcm-curriculum-progress",render);}catch(e){host.innerHTML='<p class="cc-error" role="alert">'+esc(e.message)+'</p>';throw e;}},result:function(){return saved();}};
})();
