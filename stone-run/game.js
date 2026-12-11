'use strict';
const $=s=>document.querySelector(s),canvas=$('#game'),ctx=canvas.getContext('2d');
const map=[
'###################',
'#o.......#.......o#',
'#.##.###.#.###.##.#',
'#.................#',
'#.##.#.#####.#.##.#',
'#....#...#...#....#',
'####.###.#.###.####',
'#....#.......#....#',
'#.##.#.##.##.#.##.#',
'#......#...#......#',
'#.##.#.##.##.#.##.#',
'#....#.......#....#',
'####.###.#.###.####',
'#....#...#...#....#',
'#.##.#.#####.#.##.#',
'#.................#',
'#.##.###.#.###.##.#',
'#o.......#.......o#',
'###################'];
const size=34,dirs={up:[0,-1],down:[0,1],left:[-1,0],right:[1,0]},questions=[
{q:'For most people with kidney stones, which habit helps prevent another stone?',a:['Drink enough water throughout the day','Avoid all dietary calcium','Drink only when very thirsty'],correct:0,why:'Adequate fluid intake dilutes urine, reducing the concentration of stone-forming substances. Fluid goals are individualized, especially if you have a fluid restriction.'},
{q:'Calcium oxalate stones: should you cut out calcium-rich foods?',a:['Yes, remove all calcium','No—keep appropriate dietary calcium','Replace meals with calcium supplements'],correct:1,why:'Calcium in food can bind oxalate in the gut, reducing its absorption. A low-calcium diet can increase stone risk. Supplement decisions need individual advice.'},
{q:'Why can reducing sodium help prevent calcium stones?',a:['It dissolves every existing stone','It makes calcium disappear from food','High sodium can increase urinary calcium'],correct:2,why:'Higher sodium intake can increase calcium excretion in urine. Prevention also depends on stone type and metabolic evaluation.'}];
let player,enemies,pellets,score,lives,collected,total,shield,playing=false,started=false,timer=0,ticks=0,dir=null,queued=null,quizIndex=0,pendingQuiz=false,invulnerable=0;
function reset(){player={x:9,y:9};enemies=[{x:1,y:1,color:'#f38376',name:'SODIUM'},{x:17,y:17,color:'#c39cfa',name:'LOW VOLUME'},{x:17,y:1,color:'#f8bd69',name:'OXALATE'}];pellets=new Map();map.forEach((row,y)=>[...row].forEach((v,x)=>{if(v!== '#'&&(x!==9||y!==9))pellets.set(x+','+y,v==='o'?'power':'water')}));score=0;lives=5;collected=0;total=pellets.size;shield=0;invulnerable=0;quizIndex=0;ticks=0;dir=queued=null;pendingQuiz=false;last=performance.now();update();draw()}
function open(x,y){return map[y]?.[x]&&map[y][x]!=='#'}
function update(){$('#score').textContent=String(score).padStart(4,'0');$('#drops').textContent=collected+' / '+total;$('#lives').textContent='♥ '.repeat(lives);$('#status').textContent=shield>0?'CITRATE SHIELD ACTIVE':playing?'KEEP IT FLOWING':'READY WHEN YOU ARE';$('#pause').textContent=!started?'Start':playing?'Pause':'Resume';$('#steering').textContent=!started?'Ready to flow':!playing?'Paused':queued?'Next turn: '+queued:dir?'Moving '+dir:'Tap an arrow to move'}
function start(){StoneAudio.stop();StoneAudio.unlock().then(()=>{if(playing)StoneAudio.play('start')});reset();started=true;playing=true;$('#overlay').hidden=true;canvas.focus();update()}
function pause(){if(pendingQuiz)return;if(!started){start();return;}playing=!playing;if(!playing){StoneAudio.stop();stopJoystick();}$('#overlay').hidden=playing;if(!playing){$('#overlay').innerHTML='<div class="mini">TAKE A BREATHER</div><h2>Run paused.</h2><p>Your maze will be here.</p><button class="primary" id="resume">Resume run ▶</button>';$('#resume').onclick=pause}update()}
function checkpoint(){stopJoystick();StoneAudio.play('checkpoint');playing=false;pendingQuiz=true;const q=questions[quizIndex];$('#quizlabel').textContent='QUICK CHECK / '+(quizIndex+1);$('#question').textContent=q.q;$('#feedback').textContent='';$('#continue').hidden=true;$('#answers').replaceChildren();q.a.forEach((a,i)=>{const b=document.createElement('button');b.textContent=a;b.onclick=()=>{$('#answers').querySelectorAll('button').forEach(x=>x.disabled=true);StoneAudio.play(i===q.correct?'correct':'learn');if(i===q.correct){score+=100;b.style.borderColor='#c7fa72'}$('#feedback').textContent=(i===q.correct?'Correct! +100 points. ':'The best answer: '+q.a[q.correct]+'. ')+q.why;$('#continue').hidden=false;update()};$('#answers').append(b)});$('#quiz').showModal()}
$('#continue').onclick=()=>{$('#quiz').close();quizIndex++;pendingQuiz=false;playing=true;canvas.focus();update()};$('#quiz').addEventListener('cancel',e=>e.preventDefault());
function finish(won){stopJoystick();StoneAudio.stop();StoneAudio.play(won?'win':'over');playing=false;started=false;$('#overlay').hidden=false;$('#overlay').innerHTML='<div class="mini">'+(won?'MAZE CLEARED':'RUN COMPLETE')+'</div><h2>'+(won?'Flow state achieved.':'Every run teaches.')+'</h2><p>'+score+' points · '+collected+' drops collected<br>'+quizIndex+' / 3 learning checks completed</p><button class="primary" id="again">Play again ▶</button>';$('#again').onclick=start;update()}
function step(){if(!dir&&!queued){update();return}ticks++;if(shield>0)shield--;if(invulnerable>0)invulnerable--;let d=dirs[queued];if(d&&open(player.x+d[0],player.y+d[1])){dir=queued;queued=null}d=dirs[dir];if(d&&open(player.x+d[0],player.y+d[1])){player.x+=d[0];player.y+=d[1]}
const key=player.x+','+player.y;if(pellets.has(key)){const power=pellets.get(key)==='power';pellets.delete(key);collected++;score+=power?50:10;StoneAudio.play(power?'shield':'water');if(power)shield=45}
function collision(){if(invulnerable)return;for(const e of enemies)if(e.x===player.x&&e.y===player.y){if(shield){StoneAudio.play('repel');score+=150;e.x=17;e.y=17;invulnerable=2}else{StoneAudio.play('hit');lives--;player={x:9,y:9};invulnerable=20;queued=dir=null;if(!lives){finish(false);return}}}}
collision();if(!playing)return;
if(ticks%(Number($('#pace').value)>=300?5:3)===0){for(const e of enemies){const options=Object.values(dirs).map(([x,y])=>({x:e.x+x,y:e.y+y})).filter(p=>open(p.x,p.y));options.sort((a,b)=>(Math.abs(a.x-player.x)+Math.abs(a.y-player.y))-(Math.abs(b.x-player.x)+Math.abs(b.y-player.y)));const p=options[(shield||Math.random()<.3)?Math.floor(Math.random()*options.length):0];if(p){e.x=p.x;e.y=p.y}}collision()}
if(!playing)return;if(collected===total){finish(true);return}if(quizIndex<3&&collected>=Math.ceil(total*(quizIndex+1)/4))checkpoint();update()}
function draw(){ctx.clearRect(0,0,646,646);ctx.fillStyle='#07151e';ctx.fillRect(0,0,646,646);map.forEach((row,y)=>[...row].forEach((v,x)=>{if(v==='#'){ctx.fillStyle='#113744';ctx.strokeStyle='#236073';ctx.lineWidth=1;ctx.beginPath();ctx.roundRect(x*size+4,y*size+4,size-8,size-8,6);ctx.fill();ctx.stroke()}}));pellets.forEach((v,k)=>{const [x,y]=k.split(',').map(Number);ctx.fillStyle=v==='power'?'#c7fa72':'#50dcc7';ctx.beginPath();ctx.arc(x*size+17,y*size+17,v==='power'?7:2.8,0,Math.PI*2);ctx.fill();if(v==='power'){ctx.strokeStyle='#c7fa7255';ctx.beginPath();ctx.arc(x*size+17,y*size+17,11,0,Math.PI*2);ctx.stroke()}});
for(const e of enemies){const x=e.x*size+17,y=e.y*size+17;ctx.fillStyle=shield?'#416774':e.color;ctx.beginPath();ctx.moveTo(x,y-12);ctx.lineTo(x+12,y-4);ctx.lineTo(x+9,y+10);ctx.lineTo(x-7,y+12);ctx.lineTo(x-13,y-2);ctx.closePath();ctx.fill();ctx.fillStyle='#112633';ctx.fillRect(x-6,y-2,3,4);ctx.fillRect(x+3,y-2,3,4)}
const x=player.x*size+17,y=player.y*size+17;if(shield){ctx.strokeStyle='#c7fa72';ctx.lineWidth=2;ctx.beginPath();ctx.arc(x,y,16,0,Math.PI*2);ctx.stroke()}ctx.globalAlpha=invulnerable&&ticks%2?.4:1;ctx.fillStyle='#c7fa72';ctx.beginPath();ctx.arc(x,y,11,0,Math.PI*2);ctx.fill();ctx.fillStyle='#0b2830';const d=dirs[dir]||dirs.right;ctx.beginPath();ctx.arc(x+d[0]*5-3*d[1],y+d[1]*5+3*d[0],2.5,0,7);ctx.arc(x+d[0]*5+3*d[1],y+d[1]*5-3*d[0],2.5,0,7);ctx.fill();ctx.globalAlpha=1}
let last=0;function frame(now){if(playing&&now-last>Number($('#pace').value)){step();last=now}draw();requestAnimationFrame(frame)}
const keymap={ArrowUp:'up',w:'up',ArrowDown:'down',s:'down',ArrowLeft:'left',a:'left',ArrowRight:'right',d:'right'};
function steer(direction){if(!playing||pendingQuiz)return;queued=direction;update()}
function stopMoving(){dir=queued=null;update()}
document.querySelectorAll('[data-direction]').forEach(button=>{button.onclick=()=>steer(button.dataset.direction)});
$('#stop').onclick=stopMoving;
document.addEventListener('keydown',e=>{
  if(pendingQuiz||$('#quiz').open||e.altKey||e.ctrlKey||e.metaKey)return;
  if(e.target.closest?.('input,select,textarea,[contenteditable="true"]'))return;
  const direction=keymap[e.key]||keymap[e.key.toLowerCase()];
  if(e.key==='Escape'&&playing){e.preventDefault();stopMoving();return}
  if(direction&&started){e.preventDefault();steer(direction)}
  if(e.code==='Space'&&!e.target.closest?.('button,a,summary')){e.preventDefault();if(!e.repeat)pause()}
});
const joystick=$('#joystick'),knob=$('#stick-knob');let stickPointer=null;
function stopJoystick(){
  if(stickPointer!==null){const id=stickPointer;stickPointer=null;if(joystick.hasPointerCapture(id))joystick.releasePointerCapture(id);dir=queued=null}
  knob.style.transform='translate(0px,0px)';joystick.classList.remove('engaged');
}
function moveJoystick(e){
  if(e.pointerId!==stickPointer)return;
  const rect=joystick.getBoundingClientRect(),dx=e.clientX-rect.left-rect.width/2,dy=e.clientY-rect.top-rect.height/2;
  const distance=Math.hypot(dx,dy),limit=rect.width*.27,scale=distance>limit?limit/distance:1;
  knob.style.transform=`translate(${dx*scale}px,${dy*scale}px)`;
  if(distance<12){dir=queued=null;update();return}
  steer(Math.abs(dx)>Math.abs(dy)?dx>0?'right':'left':dy>0?'down':'up');
}
joystick.addEventListener('pointerdown',e=>{if(!playing||stickPointer!==null||e.button!==0)return;e.preventDefault();stickPointer=e.pointerId;joystick.setPointerCapture(e.pointerId);joystick.classList.add('engaged');moveJoystick(e)});
joystick.addEventListener('pointermove',moveJoystick);
for(const event of ['pointerup','pointercancel','lostpointercapture'])joystick.addEventListener(event,e=>{if(e.pointerId===stickPointer){stopJoystick();update()}});
let swipe=null;
canvas.addEventListener('pointerdown',e=>{if(!playing)return;swipe={id:e.pointerId,x:e.clientX,y:e.clientY};canvas.setPointerCapture(e.pointerId)});
canvas.addEventListener('pointerup',e=>{if(!swipe||swipe.id!==e.pointerId)return;const dx=e.clientX-swipe.x,dy=e.clientY-swipe.y;swipe=null;if(Math.hypot(dx,dy)<18){stopMoving();return}steer(Math.abs(dx)>Math.abs(dy)?dx>0?'right':'left':dy>0?'down':'up')});
canvas.addEventListener('pointercancel',()=>{swipe=null});
window.addEventListener('blur',()=>{stopJoystick();if(playing)pause()});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing)pause()});
$('#start').onclick=$('#play').onclick=start;$('#pause').onclick=pause;
$('#help').onclick=()=>{if(playing)pause();$('#quizlabel').textContent='HOW TO PLAY';$('#question').textContent='Keep the maze flowing.';$('#answers').replaceChildren();$('#feedback').textContent='Tap an arrow once to keep moving. Tap another arrow before a junction to queue your turn. Tap Stop (or press Escape) to stop and plan; risks wait while you are stopped. You can also swipe on the maze, use arrow keys or WASD, or hold the optional joystick. Space pauses or resumes. Gentle pace gives you slower movement and slower risks. Collect all drops. Green citrate pickups give a temporary shield. Avoid roaming crystals; a collision costs a life. Answer three checkpoints for bonus points. This is a prevention metaphor, not a treatment simulation.';$('#continue').hidden=false;const old=$('#continue').onclick;$('#continue').onclick=()=>{$('#quiz').close();$('#continue').onclick=old};$('#quiz').showModal()};reset();requestAnimationFrame(frame);
