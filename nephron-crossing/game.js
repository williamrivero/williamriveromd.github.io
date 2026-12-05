(()=>{'use strict';
const $=id=>document.getElementById(id),c=$('game'),ctx=c.getContext('2d'),W=630,H=660,C=70,R=60;
const regions=[
{name:'The filter',note:'The glomerulus filters water and small dissolved substances from blood. Blood cells and most proteins normally stay in the circulation.',q:'What normally stays in the blood at the glomerular filter?',a:['Blood cells and most proteins','All water','All glucose'],correct:0,why:'The filtration barrier normally retains blood cells and most proteins, while water and small solutes can enter the filtrate.'},
{name:'Proximal tubule',note:'The proximal tubule returns most filtered sodium and water, and normally nearly all filtered glucose, to the blood.',q:'Under normal conditions, what happens to most filtered glucose?',a:['It is all lost in urine','It is reabsorbed in the proximal tubule','It becomes a blood cell'],correct:1,why:'At normal blood glucose levels, nearly all filtered glucose is reclaimed in the proximal tubule.'},
{name:'Descending loop',note:'The thin descending limb lets water leave by osmosis. The surrounding medulla becomes increasingly concentrated deeper in the kidney.',q:'Which substance readily leaves the thin descending limb?',a:['Red blood cells','Large proteins','Water'],correct:2,why:'The thin descending limb is water-permeable. Water moves into the concentrated surrounding tissue by osmosis.'},
{name:'Ascending loop',note:'The thick ascending limb reabsorbs salts but is essentially impermeable to water. This helps build the medullary concentration gradient.',q:'What makes the thick ascending limb different?',a:['Salt leaves, but water cannot follow here','Only water leaves','It filters whole blood'],correct:0,why:'The thick ascending limb reabsorbs sodium, potassium and chloride without water following, helping dilute the tubular fluid.'},
{name:'Collecting duct',note:'Antidiuretic hormone (ADH) increases water permeability in the collecting duct, helping the body conserve water when needed.',q:'What does ADH help the collecting duct do?',a:['Make red blood cells','Reabsorb more water','Stop all urine formation'],correct:1,why:'ADH increases water-channel availability so more water can return to the blood. Urine becomes more concentrated.'}
];
let stage=0,score=0,lives=3,best=0,x=4,y=0,furthest=0,time=0,state='welcome',gentle=false,last=0,inv=0,steps=0,sound=true,audio,moveAt=0;
try{best=Number(localStorage.getItem('rcm-crossing-best'))||0}catch{}$('best').textContent=best;
const lanes=()=>Array.from({length:11},(_,i)=>({safe:i===0||i===4||i===8||i===10,dir:i%2?1:-1,speed:(gentle?42:66)+stage*7+(i%3)*12,offset:(i*173+stage*91)%850}));let rows=lanes();
// Original, locally synthesized arcade cues. No audio downloads or autoplay.
const voices=new Set();
const cues={
 hop:[[0,520,.08,'sine',.045,820]],
 gate:[[0,523,.12],[.10,659,.12],[.20,784,.22]],
 correct:[[0,659,.13],[.10,880,.13],[.20,1047,.25]],
 wrong:[[0,294,.12,'triangle'],[.13,247,.18,'triangle']],
 hit:[[0,180,.22,'sawtooth',.035,55],[.06,95,.25,'triangle']],
 over:[[0,392,.18],[.18,330,.18],[.36,262,.18],[.54,196,.4]],
 start:[[0,392,.12],[.10,523,.12],[.20,784,.22]],
 resume:[[0,440,.09],[.08,660,.12]],
 pause:[[0,660,.09],[.08,440,.12]],
 win:[[0,523,.14],[.14,659,.14],[.28,784,.14],[.42,1047,.4],[.42,659,.4]],
 toggle:[[0,740,.12]]
};
function silence(){for(const voice of voices){try{voice.stop()}catch{}}voices.clear()}
function sfx(name){if(!sound||document.hidden)return;try{
 audio??=new(window.AudioContext||window.webkitAudioContext)();
 const ready=audio.state==='suspended'?audio.resume():Promise.resolve();
 Promise.resolve(ready).then(()=>{if(!sound||document.hidden)return;const at=audio.currentTime;
 for(const [delay,freq,duration,type='sine',volume=.045,end] of cues[name]||[]){
 const o=audio.createOscillator(),g=audio.createGain(),t=at+delay;o.type=type;
 o.frequency.setValueAtTime(freq,t);if(end)o.frequency.exponentialRampToValueAtTime(end,t+duration);
 g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(volume,t+.008);g.gain.exponentialRampToValueAtTime(.0001,t+duration);
 o.connect(g);g.connect(audio.destination);voices.add(o);o.onended=()=>{voices.delete(o);o.disconnect();g.disconnect()};o.start(t);o.stop(t+duration+.015);
 }
 }).catch(()=>{});
 }catch{}}
try{const saved=localStorage.getItem('rcm-crossing-sound');if(saved!==null&&saved!==undefined)sound=saved==='on'}catch{}
function soundLabel(){$('sound').textContent=sound?'Sound on':'Sound off';$('sound').setAttribute('aria-pressed',String(sound))}soundLabel();

function update(){ $('stage').textContent=`${stage+1} / 5`;$('score').textContent=score;$('lives').textContent='♥ '.repeat(lives);$('region').textContent=regions[stage].name;$('board-region').textContent=regions[stage].name;$('lesson').textContent=regions[stage].note;$('route').innerHTML=regions.map((r,i)=>`<li aria-current="${i===stage?'step':'false'}" class="${i===stage?'active':i<stage?'done':''}">${r.name}</li>`).join('') }
function modal(html){$('pause').disabled=state!=='paused';$('panel').innerHTML=html.replace('<h2>','<h2 id="prompt-title">');$('panel').setAttribute('role','dialog');$('panel').setAttribute('aria-labelledby','prompt-title');$('overlay').hidden=false;requestAnimationFrame(()=>$('panel').querySelector('button')?.focus({preventScroll:true}))}
function play(){$('pause').disabled=false;state='playing';$('overlay').hidden=true;$('pause').textContent='Pause';c.focus({preventScroll:true});if(window.matchMedia?.('(min-width:761px)').matches)$('cabinet').scrollIntoView?.({block:'start',behavior:'instant'});last=performance.now()}
function reset(){stage=0;score=0;lives=3;steps=0;startStage();play();sfx('start')}
function startStage(){x=4;y=0;furthest=0;time=0;rows=lanes();inv=1;update()}
function save(){best=Math.max(best,score);$('best').textContent=best;try{localStorage.setItem('rcm-crossing-best',best)}catch{}}
function welcome(){state='welcome';update();modal(`<div class="welcome-mark" aria-hidden="true"><svg viewBox="0 0 80 90"><path d="M40 4C32 24 13 38 13 58a27 27 0 0 0 54 0C67 38 48 24 40 4Z" fill="#b8ffe1"/><ellipse cx="28" cy="40" rx="5" ry="10" fill="#fff" opacity=".7" transform="rotate(25 28 40)"/><circle cx="31" cy="58" r="3" fill="#123e44"/><circle cx="49" cy="58" r="3" fill="#123e44"/><path d="M33 69q7 6 14 0" fill="none" stroke="#123e44" stroke-width="3" stroke-linecap="round"/></svg><span>✦</span></div><h2>Ready to cross?</h2><p>Hop past the traffic to the glowing gate.<br>Unlock each crossing with kidney knowledge.</p><p class="welcome-meta">5 crossings <span>·</span> 3 hearts <span>·</span> No timer</p><label for="pace">Traffic speed</label><select id="pace"><option value="standard">Standard</option><option value="gentle">Gentle · slower traffic</option></select><button id="start">Start crossing</button>`);$('start').onclick=()=>{gentle=$('pace').value==='gentle';reset()}}
function objects(r){const lane=rows[r],period=840,offset=lane.offset+time*lane.speed*lane.dir;return Array.from({length:4},(_,j)=>((offset+j*280)%period+period)%period-140)}
function hit(){lives--;sfx(lives?'hit':'over');update();if(!lives){state='over';save();modal(`<p class="eyebrow">A GOOD PLACE TO TRY AGAIN</p><h2>Journey paused.</h2><p>You reached ${regions[stage].name} with ${score} points. Your field notes are always here to read.</p><button id="again">Try another crossing</button>`);$('again').onclick=reset}else{x=4;y=0;inv=1.6;$('status').textContent=`Bump! ${lives} hearts left. Back on the starting bank.`}}
function question(){state='question';sfx('gate');const r=regions[stage];modal(`<p class="eyebrow">SAFE BANK · ${r.name.toUpperCase()}</p><h2>${r.q}</h2><div id="answers">${r.a.map((a,i)=>`<button class="answer" data-a="${i}">${a}</button>`).join('')}</div><p id="feedback" role="status"></p>`);document.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{if(+b.dataset.a!==r.correct){$('feedback').textContent='Try again. '+r.why;b.disabled=true;sfx('wrong');return}score+=25;update();sfx('correct');$('answers').innerHTML='';$('feedback').textContent=r.why;let next=document.createElement('button');next.textContent=stage===4?'Finish journey':'Next crossing';next.onclick=()=>{if(stage===4){state='win';sfx('win');save();modal(`<p class="eyebrow">JOURNEY COMPLETE</p><h2>Small hops.<br>Big understanding.</h2><p>${score} points · ${steps} hops · Five kidney discoveries.</p><p>Reabsorption returns useful substances to blood. What remains in the tubular fluid contributes to urine.</p><button id="again">Play again</button><a href="/renal-arcade">Explore the arcade</a>`);$('again').onclick=reset}else{stage++;startStage();play();sfx('start');sfx('start')}};$('panel').append(next);next.focus()})}
function move(dx,dy){if(state!=='playing'||performance.now()-moveAt<120)return;moveAt=performance.now();let nx=x+dx,ny=y+dy;if(nx<0||nx>8||ny<0||ny>10)return;x=nx;y=ny;steps++;sfx('hop');if(y>furthest){score+=(y-furthest)*5;furthest=y;update()}if(y===10)question()}
function pause(){if(state==='playing'){state='paused';if(!document.hidden)sfx('pause');else silence();$('pause').textContent='Resume';modal('<p class="eyebrow">TAKE YOUR TIME</p><h2>Rest on the bank.</h2><p>The traffic will wait for you.</p><button id="resume">Resume crossing</button>');$('resume').onclick=()=>{play();sfx('resume')}}else if(state==='paused'){play();sfx('resume')}}
$('pause').onclick=pause;$('sound').onclick=()=>{sound=!sound;soundLabel();try{localStorage.setItem('rcm-crossing-sound',sound?'on':'off')}catch{}if(sound)sfx('toggle');else silence()};
document.querySelectorAll('[data-move]').forEach(b=>b.onclick=()=>move(...b.dataset.move.split(',').map(Number)));
document.addEventListener('keydown',e=>{if(e.target.matches('select,input'))return;let m={ArrowUp:[0,1],w:[0,1],ArrowDown:[0,-1],s:[0,-1],ArrowLeft:[-1,0],a:[-1,0],ArrowRight:[1,0],d:[1,0]}[e.key];if(m&&state==='playing'){e.preventDefault();move(...m)}else if(e.key.toLowerCase()==='p')pause()});document.addEventListener('visibilitychange',()=>{if(document.hidden){silence();if(state==='playing')pause()}});
let touch;c.addEventListener('pointerdown',e=>{touch=[e.clientX,e.clientY];c.setPointerCapture(e.pointerId)});c.addEventListener('pointerup',e=>{if(!touch)return;let dx=e.clientX-touch[0],dy=e.clientY-touch[1];touch=null;if(Math.max(Math.abs(dx),Math.abs(dy))<12)move(0,1);else if(Math.abs(dx)>Math.abs(dy))move(Math.sign(dx),0);else move(0,-Math.sign(dy))});c.addEventListener('pointercancel',()=>touch=null);
function round(x,y,w,h,r,color){ctx.fillStyle=color;ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fill()}
c.width=W*2;c.height=H*2;ctx.scale(2,2);
const palettes=[['#326e62','#234e48','#72a381'],['#42755e','#2d5748','#94b57d'],['#356e76','#24525c','#8cbdaf'],['#5b647c','#3c465d','#a5a3bf'],['#3d7371','#285557','#90beb0']];
function circle(x,y,r,color){ctx.fillStyle=color;ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fill()}
function draw(){
 const [grass,edge,leaf]=palettes[stage];
 ctx.clearRect(0,0,W,H);
 for(let r=0;r<11;r++){
 const yy=H-(r+1)*R,safe=rows[r].safe;
 ctx.fillStyle=safe?edge:r%2?'#153b49':'#10323f';ctx.fillRect(0,yy,W,R);
 if(safe){
 round(0,yy,W,49,0,grass);ctx.fillStyle='#b6efd51c';ctx.fillRect(0,yy,W,2);
 for(let j=0;j<18;j++){
 const xx=(j*83+r*37)%W,ty=yy+9+(j*13)%29;
 // Little clusters of grass and pale river stones stay out of the player's silhouette.
 if(j%3){ctx.strokeStyle=leaf;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(xx,ty+5);ctx.lineTo(xx-3,ty);ctx.moveTo(xx,ty+5);ctx.lineTo(xx+3,ty-3);ctx.stroke()}
 else{round(xx,ty,11,5,3,'#b9d7b42b')}
 }
 if(r===10){
 round(144,yy+8,342,38,18,'#102f36cc');ctx.strokeStyle='#a9f0bd';ctx.lineWidth=2;ctx.beginPath();ctx.roundRect(144,yy+8,342,38,18);ctx.stroke();
 ctx.fillStyle='#d4f8ce';ctx.font='700 15px system-ui';ctx.textAlign='center';ctx.fillText('✦   KNOWLEDGE GATE   ✦',W/2,yy+33);
 }else{
 ctx.fillStyle='#d8f5d24d';ctx.font='600 10px system-ui';ctx.textAlign='right';ctx.fillText(r===0?'START HERE':'SAFE BANK',W-12,yy+40);
 }
 }else{
 // Fine currents provide direction cues without extra decorative motion.
 ctx.strokeStyle='#87cbd414';ctx.lineWidth=1;
 for(let j=0;j<6;j++){let xx=j*118+(r%2)*35;ctx.beginPath();ctx.moveTo(xx,yy+17);ctx.lineTo(xx+40,yy+17);ctx.moveTo(xx+12,yy+44);ctx.lineTo(xx+65,yy+44);ctx.stroke()}
 ctx.fillStyle='#9ec9c349';ctx.font='15px system-ui';ctx.textAlign='left';ctx.fillText(rows[r].dir>0?'› ›':'‹ ‹',8,yy+35);
 objects(r).forEach((ox,j)=>{
 const warm=(r+j)%2===0,top=warm?'#f0bf81':'#a2d4dc',side=warm?'#a8744c':'#568c9d';
 round(ox+3,yy+17,104,36,12,'#001a2670');round(ox,yy+12,104,36,11,side);round(ox,yy+5,104,36,11,top);
 round(ox+6,yy+8,92,3,2,warm?'#ffdfad':'#c9edf1');
 // Molecule badge, with a rounded readable label.
 circle(ox+19,yy+23,10,warm?'#d49e62':'#7fb7c4');circle(ox+16,yy+19,3,warm?'#f9d49d':'#bde4e9');circle(ox+24,yy+26,3,warm?'#f9d49d':'#bde4e9');
 ctx.fillStyle='#193c48';ctx.font='750 17px system-ui';ctx.textAlign='center';ctx.fillText(['Na⁺','Cl⁻','K⁺','Urea'][(r+j)%4],ox+65,yy+30);
 });
 }
 }
 const px=x*C+35,py=H-y*R-30;
 ctx.fillStyle='#001b3470';ctx.beginPath();ctx.ellipse(px,py+21,22,7,0,0,Math.PI*2);ctx.fill();
 {
 ctx.save();ctx.globalAlpha=inv>0?.75:1;ctx.translate(px,py);
 ctx.shadowColor='#9effd966';ctx.shadowBlur=16;
 let fill=ctx.createLinearGradient(0,-25,8,29);fill.addColorStop(0,'#e0ffec');fill.addColorStop(.5,'#a4f5db');fill.addColorStop(1,'#50b9b7');ctx.fillStyle=fill;
 ctx.beginPath();ctx.moveTo(0,-27);ctx.bezierCurveTo(-8,-12,-24,-1,-23,10);ctx.bezierCurveTo(-21,37,25,37,23,9);ctx.bezierCurveTo(22,-3,7,-16,0,-27);ctx.fill();ctx.shadowBlur=0;
 ctx.strokeStyle='#c9ffe5';ctx.lineWidth=1.5;ctx.stroke();
 ctx.fillStyle='#ffffffb3';ctx.beginPath();ctx.ellipse(-9,-1,4,9,.5,0,Math.PI*2);ctx.fill();
 circle(-8,10,3,'#123d47');circle(8,10,3,'#123d47');circle(-9,9,1,'#fff');circle(7,9,1,'#fff');
 circle(-15,17,3,'#ecb3a780');circle(15,17,3,'#ecb3a780');
 ctx.strokeStyle='#123d47';ctx.lineWidth=2;ctx.lineCap='round';ctx.beginPath();ctx.arc(0,16,5,.2,Math.PI-.2);ctx.stroke();ctx.restore();
 }
}

function frame(now){let dt=Math.min((now-last)/1000,.04);last=now;if(state==='playing'){time+=dt;inv=Math.max(0,inv-dt);if(!rows[y].safe&&inv===0&&objects(y).some(ox=>x*C+35>ox-14&&x*C+35<ox+118))hit()}draw();requestAnimationFrame(frame)}welcome();requestAnimationFrame(frame);
})();
