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

function update(){ $('stage').textContent=`${stage+1} / 5`;$('score').textContent=score;$('lives').textContent='♥ '.repeat(lives);$('region').textContent=regions[stage].name;$('lesson').textContent=regions[stage].note;$('route').innerHTML=regions.map((r,i)=>`<li class="${i===stage?'active':i<stage?'done':''}">${r.name}</li>`).join('') }
function modal(html){$('panel').innerHTML=html;$('overlay').hidden=false;requestAnimationFrame(()=>$('panel').querySelector('button,select')?.focus())}
function play(){state='playing';$('overlay').hidden=true;$('pause').textContent='Pause';c.focus();last=performance.now()}
function reset(){stage=0;score=0;lives=3;steps=0;startStage();play();sfx('start')}
function startStage(){x=4;y=0;furthest=0;time=0;rows=lanes();inv=1;update()}
function save(){best=Math.max(best,score);$('best').textContent=best;try{localStorage.setItem('rcm-crossing-best',best)}catch{}}
function welcome(){state='welcome';update();modal(`<p class="eyebrow">RENAL ARCADE ORIGINAL</p><h2>One droplet.<br>Five discoveries.</h2><p>Hop to the glowing gate. Dodge molecular traffic and rest on green banks. Each gate opens with a kidney question.</p><p>Three hearts. No time limit. Wrong answers teach you and let you retry.</p><label for="pace">Choose your flow</label><select id="pace"><option value="standard">Standard flow</option><option value="gentle">Gentle flow · slower traffic</option></select><button id="start">Let’s cross</button>`);$('start').onclick=()=>{gentle=$('pace').value==='gentle';reset()}}
function objects(r){const lane=rows[r],period=840,offset=lane.offset+time*lane.speed*lane.dir;return Array.from({length:4},(_,j)=>((offset+j*280)%period+period)%period-140)}
function hit(){lives--;sfx(lives?'hit':'over');update();if(!lives){state='over';save();modal(`<p class="eyebrow">A GOOD PLACE TO TRY AGAIN</p><h2>Journey paused.</h2><p>You reached ${regions[stage].name} with ${score} points. Your field notes are always here to read.</p><button id="again">Try another crossing</button>`);$('again').onclick=reset}else{x=4;y=0;inv=1.6;$('status').textContent=`Bump! ${lives} hearts left. Back on the starting bank.`}}
function question(){state='question';sfx('gate');const r=regions[stage];modal(`<p class="eyebrow">SAFE BANK · ${r.name.toUpperCase()}</p><h2>${r.q}</h2><div id="answers">${r.a.map((a,i)=>`<button class="answer" data-a="${i}">${a}</button>`).join('')}</div><p id="feedback" role="status"></p>`);document.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{if(+b.dataset.a!==r.correct){$('feedback').textContent='Try again. '+r.why;b.disabled=true;sfx('wrong');return}score+=25;update();sfx('correct');$('answers').innerHTML='';$('feedback').textContent=r.why;let next=document.createElement('button');next.textContent=stage===4?'Finish journey':'Next crossing';next.onclick=()=>{if(stage===4){state='win';sfx('win');save();modal(`<p class="eyebrow">JOURNEY COMPLETE</p><h2>Small hops.<br>Big understanding.</h2><p>${score} points · ${steps} hops · Five kidney discoveries.</p><p>Reabsorption returns useful substances to blood. What remains in the tubular fluid contributes to urine.</p><button id="again">Play again</button><a href="/renal-arcade">Explore the arcade</a>`);$('again').onclick=reset}else{stage++;startStage();play();sfx('start');sfx('start')}};$('panel').append(next);next.focus()})}
function move(dx,dy){if(state!=='playing'||performance.now()-moveAt<120)return;moveAt=performance.now();let nx=x+dx,ny=y+dy;if(nx<0||nx>8||ny<0||ny>10)return;x=nx;y=ny;steps++;sfx('hop');if(y>furthest){score+=(y-furthest)*5;furthest=y;update()}if(y===10)question()}
function pause(){if(state==='playing'){state='paused';if(!document.hidden)sfx('pause');else silence();$('pause').textContent='Resume';modal('<p class="eyebrow">TAKE YOUR TIME</p><h2>Rest on the bank.</h2><p>The traffic will wait for you.</p><button id="resume">Resume crossing</button>');$('resume').onclick=()=>{play();sfx('resume')}}else if(state==='paused'){play();sfx('resume')}}
$('pause').onclick=pause;$('sound').onclick=()=>{sound=!sound;soundLabel();try{localStorage.setItem('rcm-crossing-sound',sound?'on':'off')}catch{}if(sound)sfx('toggle');else silence()};
document.querySelectorAll('[data-move]').forEach(b=>b.onclick=()=>move(...b.dataset.move.split(',').map(Number)));
document.addEventListener('keydown',e=>{if(e.target.matches('select,input'))return;let m={ArrowUp:[0,1],w:[0,1],ArrowDown:[0,-1],s:[0,-1],ArrowLeft:[-1,0],a:[-1,0],ArrowRight:[1,0],d:[1,0]}[e.key];if(m){e.preventDefault();move(...m)}else if(e.key.toLowerCase()==='p')pause()});document.addEventListener('visibilitychange',()=>{if(document.hidden){silence();if(state==='playing')pause()}});
let touch;c.addEventListener('pointerdown',e=>{touch=[e.clientX,e.clientY];c.setPointerCapture(e.pointerId)});c.addEventListener('pointerup',e=>{if(!touch)return;let dx=e.clientX-touch[0],dy=e.clientY-touch[1];touch=null;if(Math.max(Math.abs(dx),Math.abs(dy))<12)move(0,1);else if(Math.abs(dx)>Math.abs(dy))move(Math.sign(dx),0);else move(0,-Math.sign(dy))});c.addEventListener('pointercancel',()=>touch=null);
function round(x,y,w,h,r,color){ctx.fillStyle=color;ctx.beginPath();ctx.roundRect(x,y,w,h,r);ctx.fill()}
function draw(){ctx.clearRect(0,0,W,H);for(let r=0;r<11;r++){let yy=H-(r+1)*R,safe=rows[r].safe;ctx.fillStyle=safe?'#32695d':r%2?'#173d4b':'#12323f';ctx.fillRect(0,yy,W,R);if(safe){for(let j=0;j<9;j++){round(j*C+4,yy+4,62,52,7,r===10?'#548b72':'#3d7564');ctx.fillStyle='#84b88b';ctx.fillRect(j*C+12,yy+12,5,5)}if(r===10){ctx.fillStyle='#e3ffd0';ctx.font='bold 16px system-ui';ctx.textAlign='center';ctx.fillText('K N O W L E D G E   G A T E',W/2,yy+36)}}else{ctx.strokeStyle='#70a8aa33';ctx.setLineDash([8,15]);ctx.beginPath();ctx.moveTo(0,yy+58);ctx.lineTo(W,yy+58);ctx.stroke();ctx.setLineDash([]);objects(r).forEach((ox,j)=>{round(ox,yy+12,104,39,9,'#061f2a');round(ox,yy+6,104,39,9,j%2?'#ddb787':'#a5c9cb');round(ox+8,yy+10,21,27,4,j%2?'#bd946c':'#7ba7ae');ctx.fillStyle='#173b47';ctx.font='bold 17px system-ui';ctx.textAlign='center';ctx.fillText(['Na⁺','Cl⁻','K⁺','Urea'][(r+j)%4],ox+65,yy+32)})}}
let px=x*C+35,py=H-y*R-30;ctx.fillStyle='#0004';ctx.beginPath();ctx.ellipse(px,py+21,22,8,0,0,7);ctx.fill();if(inv<=0||Math.floor(inv*10)%2===0){ctx.save();ctx.translate(px,py);ctx.fillStyle='#9ffff0';ctx.beginPath();ctx.moveTo(0,-26);ctx.bezierCurveTo(-8,-12,-23,-3,-22,9);ctx.bezierCurveTo(-20,35,24,35,22,8);ctx.bezierCurveTo(21,-3,7,-15,0,-26);ctx.fill();ctx.fillStyle='#e5fff4';ctx.beginPath();ctx.ellipse(-8,0,4,8,.5,0,7);ctx.fill();ctx.fillStyle='#123d47';ctx.fillRect(-9,7,4,5);ctx.fillRect(7,7,4,5);ctx.fillRect(-3,18,8,3);ctx.restore()}}
function frame(now){let dt=Math.min((now-last)/1000,.04);last=now;if(state==='playing'){time+=dt;inv=Math.max(0,inv-dt);if(!rows[y].safe&&inv===0&&objects(y).some(ox=>x*C+35>ox-14&&x*C+35<ox+118))hit()}draw();requestAnimationFrame(frame)}welcome();requestAnimationFrame(frame);
})();
