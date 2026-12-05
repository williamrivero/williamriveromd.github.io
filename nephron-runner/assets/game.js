/* Nephron Runner — standalone, browser-local arcade game. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const stages = [
    {name:'Proximal tubule',short:'Proximal',sub:'Reclaim the essentials',cargo:'Glucose',symbol:'G',other:['NaCl','H₂O'],title:'The great return',note:'In normal conditions, the proximal tubule returns nearly all filtered glucose to the blood. It also reabsorbs much of the filtered salt and water.',fact:'Glucose is a useful fuel. Normally, almost all filtered glucose is reclaimed in the proximal tubule.',question:'Where is nearly all filtered glucose normally reabsorbed?',answers:['Proximal tubule','Collecting duct','Urinary bladder'],correct:0},
    {name:'Descending limb',short:'Descending',sub:'Water takes a shortcut',cargo:'Water',symbol:'H₂O',other:['NaCl','G'],title:'Follow the water',note:'The thin descending limb lets water leave the tubule into the surrounding tissue, concentrating the fluid that remains.',fact:'Water leaves the thin descending limb by osmosis. The surrounding medulla helps draw it out.',question:'What readily leaves the thin descending limb?',answers:['Red blood cells','Water','Large proteins'],correct:1},
    {name:'Thick ascending limb',short:'Ascending',sub:'Salt out. Water stays.',cargo:'Sodium chloride',symbol:'NaCl',other:['H₂O','G'],title:'The salt elevator',note:'The thick ascending limb reabsorbs salt while remaining essentially impermeable to water. The tubular fluid becomes more dilute.',fact:'The thick ascending limb moves salt out without water following. Loop diuretics inhibit its NKCC2 salt transporter.',question:'What makes the thick ascending limb distinctive?',answers:['It moves only water','It returns blood cells','It reabsorbs salt without water following'],correct:2},
    {name:'Early distal tubule',short:'Distal',sub:'Fine-tune the salt',cargo:'Sodium chloride',symbol:'NaCl',other:['H₂O','G'],title:'Small adjustments matter',note:'The early distal convoluted tubule reabsorbs sodium chloride through the NCC transporter and has low water permeability.',fact:'The early distal tubule fine-tunes sodium chloride transport. Thiazide diuretics inhibit NCC here.',question:'Which transporter do thiazide diuretics inhibit?',answers:['NCC in the early distal tubule','NKCC2 in the thick ascending limb','A glucose transporter in the bladder'],correct:0},
    {name:'Collecting duct',short:'Collecting',sub:'The final water decision',cargo:'Water',symbol:'H₂O',other:['NaCl','G'],title:'A hormone opens the way',note:'In this round, antidiuretic hormone (ADH) is high. It increases water permeability in the collecting duct, allowing more water to return to the body.',fact:'ADH increases collecting-duct water permeability through aquaporin-2 channels. This helps produce a smaller volume of more concentrated urine.',question:'With more ADH, what generally happens in the collecting duct?',answers:['Water reabsorption stops','More water is reabsorbed','Glucose is made into urine'],correct:1}
  ];
  const canvas=$('world'), ctx=canvas.getContext('2d'), overlay=$('overlay'), panel=$('panel');
  let mode='ready', stage=0, score=0, best=0, lane=1, px=.5, elapsed=0, spawn=0, items=[], particles=[], last=0, hits=0, misses=0, rescued=0, streak=0, rightAnswers=0, relaxed=false, muted=true, audio=null, pointer=null, toastTimer;
  let width=600,height=450,dpr=1,flow=0,chosen=false;
  const reduced=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  try {best=Number(localStorage.getItem('rcm-nephron-best'))||0;} catch {}
  $('best').textContent=best?best.toLocaleString():'—';
  $('route').innerHTML=stages.map((s,i)=>`<li data-stage="${i}"${i===0?' class="active" aria-current="step"':''}>${s.short}<small>${s.sub}</small></li>`).join('');
  function resize(){const r=canvas.getBoundingClientRect();width=r.width;height=r.height;dpr=Math.min(window.devicePixelRatio||1,2);canvas.width=Math.round(width*dpr);canvas.height=Math.round(height*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);draw();}
  new ResizeObserver(resize).observe(canvas);
  // Quiet synthesized effects, alongside an original native-media score.
  const music=new Audio('assets/tubule-express.wav?v=1');music.loop=true;music.preload='none';music.volume=.17;music.setAttribute('playsinline','');
  let musicBlocked=false;
  function syncMusic(){if(!muted&&mode==='playing'&&!document.hidden){if(music.paused&&!musicBlocked){musicBlocked=true;music.play().then(()=>{musicBlocked=false;}).catch(()=>{});}}else if(!music.paused)music.pause();}
  const voices = new Set();
  let audioEpoch = 0, lastMoveSound = -Infinity;
  try { muted = localStorage.getItem('rcm-nephron-sound') === 'off'; } catch { muted = false; }
  function soundLabel(){
    $('sound').textContent = muted ? 'Sound off' : 'Sound on';
    $('sound').setAttribute('aria-pressed', String(!muted));
  }
  function silence(){
    audioEpoch++;
    for(const voice of voices){try{voice.stop();voice.disconnect();}catch{}}
    voices.clear();
  }
  function effect(name){
    if(muted || document.hidden) return;
    try {
      const Audio = window.AudioContext || window.webkitAudioContext;
      if(!Audio) return;
      audio = audio || new Audio();
      const epoch = audioEpoch;
      const play = () => {
        if(muted || document.hidden || epoch !== audioEpoch) return;
        if(name === 'move' && audio.currentTime - lastMoveSound < .075) return;
        if(name === 'move') lastMoveSound = audio.currentTime;
        // [frequency, offset, duration, end frequency, waveform, gain]
        const cues = {
          move: [[310,0,.055,420,'sine',.018]],
          pickup: [[740,0,.12,1050,'sine',.055],[1120,.055,.14,1320,'sine',.035]],
          other: [[230,0,.14,160,'triangle',.045]],
          streak: [[660,0,.14,660,'sine',.045],[880,.09,.15,880,'sine',.045],[1320,.18,.25,1320,'sine',.045]],
          start: [[440,0,.12,440,'sine',.04],[660,.1,.12,660,'sine',.04],[880,.2,.22,880,'sine',.045]],
          enter: [[390,0,.2,780,'sine',.04]],
          resume: [[440,0,.1,550,'sine',.035],[660,.075,.14,660,'sine',.035]],
          stage: [[523,0,.18,523,'sine',.045],[659,.12,.18,659,'sine',.045],[784,.24,.3,784,'sine',.045]],
          correct: [[660,0,.13,660,'sine',.045],[990,.1,.25,990,'sine',.045]],
          incorrect: [[330,0,.14,290,'sine',.035],[260,.13,.18,240,'sine',.03]],
          finish: [[523,0,.2,523,'sine',.045],[659,.13,.2,659,'sine',.045],[784,.26,.2,784,'sine',.045],[1047,.4,.45,1047,'sine',.045]],
          enabled: [[660,0,.12,880,'sine',.04]]
        };
        const notes = cues[name] || [];
        const now = audio.currentTime + .008;
        notes.forEach(([freq,offset,duration,end,type,volume]) => {
          const osc = audio.createOscillator(), gain = audio.createGain();
          const at = now + offset;
          osc.type = type;
          osc.frequency.setValueAtTime(freq,at);
          osc.frequency.exponentialRampToValueAtTime(end,at+duration);
          gain.gain.setValueAtTime(.0001,at);
          gain.gain.exponentialRampToValueAtTime(volume,at+.008);
          gain.gain.exponentialRampToValueAtTime(.0001,at+duration);
          osc.connect(gain);gain.connect(audio.destination);
          voices.add(osc);
          osc.onended=()=>{voices.delete(osc);osc.disconnect();gain.disconnect();};
          osc.start(at);osc.stop(at+duration+.015);
        });
      };
      if(audio.state === 'suspended') audio.resume().then(play).catch(()=>{});
      else if(audio.state === 'running') play();
    } catch { /* Audio failure never interrupts a journey. */ }
  }
  soundLabel();
  function toast(text){clearTimeout(toastTimer);$('toast').textContent=text;toastTimer=setTimeout(()=>$('toast').textContent='',1500);}
  function show(html){panel.innerHTML=html;overlay.hidden=false;requestAnimationFrame(()=>{const first=panel.querySelector('button,select,a');if(first)first.focus({preventScroll:true});});}
  function hide(){overlay.hidden=true;canvas.focus({preventScroll:true});}
  function update(){syncMusic();const s=stages[stage];$('stage-number').textContent=`${stage+1} / 5`;$('stage-name').textContent=s.name;$('score').textContent=score.toLocaleString();$('note-title').textContent=s.title;$('note-copy').textContent=s.note;$('target-name').textContent=s.cargo;document.querySelector('.sample.target').textContent=s.symbol;$('mission').textContent=`Rescue ${s.cargo.toLowerCase()}${stage===4?' · ADH is high':''} · let other cargo pass`;document.querySelectorAll('#route li').forEach((el,i)=>{el.className=i===stage?'active':i<stage?'done':'';if(i===stage)el.setAttribute('aria-current','step');else el.removeAttribute('aria-current');});const percent=Math.min(100,elapsed/28*100);$('progress').style.width=percent+'%';document.querySelector('.progress').setAttribute('aria-valuenow',Math.round(percent));$('pause').disabled=mode!=='playing'&&mode!=='paused';$('pause').textContent=mode==='paused'?'Resume':'Pause';}
  function welcome(){mode='ready';update();show(`<p class="eyebrow">FIVE STAGES · ONE-FINGER PLAY</p><h2>Ride the stream.<br>Rescue the essentials.</h2><p>Steer your glowing courier into the <strong>mint-ringed cargo</strong>. Leave other cargo in the stream. Each stage reveals a different job of the nephron.</p><label for="pace">Choose your pace</label><select id="pace"><option value="normal">Flow · standard speed</option><option value="relaxed">Gentle · slower, no point penalties</option></select><br><button class="primary" id="start">Start the journey</button><p>Drag, tap a lane, or use ← →.<br>Pause anytime. Each stage lasts 28 seconds.</p>`);$('start').onclick=()=>{effect('start');relaxed=$('pace').value==='relaxed';score=0;stage=0;hits=0;misses=0;rescued=0;rightAnswers=0;startStage();};}
  function startStage(){elapsed=0;spawn=0;items=[];particles=[];streak=0;lane=1;px=.5;mode='brief';update();const s=stages[stage];show(`<p class="eyebrow">STAGE ${stage+1} OF 5</p><h2>${s.name}</h2><p>${s.note}</p><p><span class="sample target" style="display:inline-grid;width:52px;height:52px">${s.symbol}</span></p><p>Your mission: rescue <strong>${s.cargo.toLowerCase()}</strong>.</p><button class="primary" id="go">Enter the stream</button>`);$('go').onclick=()=>{musicBlocked=false;try{if(navigator.audioSession)navigator.audioSession.type='playback';}catch{}effect('enter');mode='playing';hide();update();};}
  function pause(){if(mode==='paused'){effect('resume');mode='playing';hide();update();return;}if(mode!=='playing')return;silence();mode='paused';update();show(`<p class="eyebrow">TAKE YOUR TIME</p><h2>The stream can wait.</h2><p>Your progress is right here.</p><button class="primary" id="resume">Resume journey</button><button class="secondary" id="restart">Restart journey</button>`);$('resume').onclick=pause;$('restart').onclick=confirmRestart;}
  function confirmRestart(){show('<h2>Start a new journey?</h2><p>This run’s progress will be cleared.</p><button class="primary" id="confirm">Start again</button><button class="secondary" id="cancel">Keep playing</button>');$('confirm').onclick=welcome;$('cancel').onclick=()=>{mode='playing';hide();update();};}
  function checkpoint(){silence();effect('stage');mode='checkpoint';update();chosen=false;const s=stages[stage];show(`<p class="eyebrow">STREAM COMPLETE · TAKE A BREATHER</p><h2>${s.title}</h2><p>${s.fact}</p><p><strong>${s.question}</strong></p><div class="answers">${s.answers.map((a,i)=>`<button data-answer="${i}">${a}</button>`).join('')}</div><p class="feedback" id="feedback" role="status"></p>`);panel.querySelectorAll('[data-answer]').forEach(b=>b.onclick=()=>{if(chosen)return;chosen=true;const correct=Number(b.dataset.answer)===s.correct;if(correct){score+=100;rightAnswers++;effect('correct');}else effect('incorrect');panel.querySelectorAll('[data-answer]').forEach((a,i)=>{a.disabled=true;if(i===s.correct){a.style.borderColor='#6ee7cf';a.textContent+=' ✓';}});$('feedback').textContent=correct?'Exactly. +100 learning bonus':`Good to know: ${s.answers[s.correct]}.`;const next=document.createElement('button');next.className='primary';next.textContent=stage===4?'See your journey':'Continue downstream';next.onclick=()=>{if(stage===4)finish();else{stage++;startStage();}};panel.append(next);next.focus({preventScroll:true});update();});}
  function finish(){silence();effect('finish');mode='finished';if(score>best){best=score;try{localStorage.setItem('rcm-nephron-best',String(best));}catch{}}$('best').textContent=best.toLocaleString();update();show(`<p class="eyebrow">JOURNEY COMPLETE</p><h2>Small filter.<br>Extraordinary work.</h2><div class="result-score">${score.toLocaleString()}</div><p>${rescued} cargo rescued · ${rightAnswers} / 5 learning bonuses<br>${relaxed?'Gentle flow':'Standard flow'} · Best ${best.toLocaleString()}</p><p>From reclaiming glucose to adjusting water, you’ve followed five parts of the nephron’s daily work.</p><button class="primary" id="again">Play again</button><button class="secondary" id="review">Review the science</button>`);$('again').onclick=welcome;$('review').onclick=science;}
  function info(kind){const prior=mode;const saved=Array.from(panel.childNodes);if(prior==="playing"){silence();mode="info";update();}const close=()=>{mode=prior;panel.replaceChildren(...saved);if(prior==="playing")hide();else {overlay.hidden=false;const first=panel.querySelector("button,select,a");if(first)first.focus({preventScroll:true});}update();};
    if(kind==='help')show(`<p class="eyebrow">HOW TO PLAY</p><h2>Follow the mint ring.</h2><ul><li>Tap a lane, drag across the stream, use the lane buttons, or press ← → / A and D.</li><li>Rescue the current target: +20 points. Five in a row earns +30.</li><li>Other cargo: −10 points in standard flow. It is not harmful; it simply isn’t this round’s target.</li><li>Sound switches Tubule Express music and the game effects on or off.</li><li>Five 28-second stages, with untimed learning breaks. There are no lives to lose.</li><li>Press P or Escape to pause. Leaving the tab pauses the stream automatically.</li></ul><p>Gentle flow slows the stream and removes point penalties. The same best-score list covers both paces.</p><button class="primary" id="close-info">Back to journey</button>`);
    else show(`<p class="eyebrow">THE SCIENCE</p><h2>A courier, not a molecule.</h2><p>You control an imaginary courier helping return useful cargo to the blood. Collecting a token represents reabsorption—not a real collision inside a kidney.</p><p>This simplified game highlights one transport process per stage. It doesn’t model quantities, all nephron functions, secretion, or a person’s kidney health. ADH means antidiuretic hormone.</p><p>Educational sources: <a href="https://www.niddk.nih.gov/health-information/kidney-disease/kidneys-how-they-work" target="_blank" rel="noopener">NIDDK: Your Kidneys & How They Work</a>; <a href="https://www.ncbi.nlm.nih.gov/books/NBK554411/" target="_blank" rel="noopener">NCBI: Histology, Nephron</a>; <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2709207/" target="_blank" rel="noopener">The Physiology of Urinary Concentration</a>.</p><p>For entertainment and education, not medical assessment or treatment advice.</p><button class="primary" id="close-info">Back to journey</button>`);$('close-info').onclick=close;}
  function science(){info('science');}
  $('help').onclick=()=>info('help');$('learn').onclick=science;$('pause').onclick=pause;
  $('sound').onclick=()=>{muted=!muted;silence();soundLabel();try{localStorage.setItem('rcm-nephron-sound',muted?'off':'on');}catch{}if(!muted)effect('enabled');musicBlocked=false;syncMusic();};
  function move(n){if(mode!=='playing')return;const next=Math.max(0,Math.min(2,n));if(next!==lane)effect('move');lane=next;}
  $('left').onclick=()=>move(lane-1);$('right').onclick=()=>move(lane+1);
  document.addEventListener('keydown',e=>{if(e.target.matches('select,input,textarea'))return;if(mode==='playing'&&['ArrowLeft','ArrowRight','a','A','d','D'].includes(e.key)){e.preventDefault();move(lane+(['ArrowLeft','a','A'].includes(e.key)?-1:1));}if((e.key==='Escape'||e.key.toLowerCase()==='p')&&(mode==='playing'||mode==='paused')){e.preventDefault();pause();}});
  function point(e){const r=canvas.getBoundingClientRect();move(Math.floor((e.clientX-r.left)/r.width*3));}
  canvas.addEventListener('pointerdown',e=>{if(mode!=='playing')return;pointer=e.pointerId;canvas.setPointerCapture(pointer);point(e);});canvas.addEventListener('pointermove',e=>{if(pointer===e.pointerId)point(e);});const release=()=>{pointer=null;};canvas.addEventListener('pointerup',release);canvas.addEventListener('pointercancel',release);canvas.addEventListener('lostpointercapture',release);
  document.addEventListener('visibilitychange',()=>{if(document.hidden){silence();if(mode==='playing')pause();}});window.addEventListener('blur',()=>{silence();if(mode==='playing')pause();});
  function addRow(){const s=stages[stage],targetLane=Math.floor(Math.random()*3);for(let i=0;i<3;i++){items.push({lane:i,y:-.12,target:i===targetLane,label:i===targetLane?s.symbol:s.other[(i+Math.floor(Math.random()*2))%s.other.length],handled:false});}}
  function tick(dt){if(mode!=='playing')return;elapsed+=dt;flow+=dt;const speed=relaxed?.255:.34;spawn+=dt;if(spawn>1.75){spawn=0;if(elapsed<24)addRow();}px+=( ((lane+.5)/3)-px)*Math.min(1,dt*16);for(const item of items){item.y+=dt*speed;const dy=Math.abs(item.y-.82),dx=Math.abs((item.lane+.5)/3-px);if(!item.handled&&dy<.048&&dx<.09){item.handled=true;if(item.target){rescued++;hits++;streak++;score+=20;effect('pickup');burst((item.lane+.5)/3*width,item.y*height,'#6ee7cf');if(streak%5===0){score+=30;effect('streak');toast('Five in a row · +30');}else toast('+20 · returned to the blood');}else{misses++;streak=0;if(!relaxed)score=Math.max(0,score-10);effect('other');burst((item.lane+.5)/3*width,item.y*height,'#c4b2e9');toast(relaxed?'Let other cargo pass':'Other cargo · −10');}update();}if(item.y>.9&&!item.handled){item.handled=true;if(item.target)streak=0;}}items=items.filter(i=>i.y<1.15);particles.forEach(p=>{p.x+=p.vx*dt;p.y+=p.vy*dt;p.life-=dt;});particles=particles.filter(p=>p.life>0);if(elapsed>=28)checkpoint();else update();}
  function burst(x,y,color){if(reduced)return;for(let i=0;i<10;i++){const a=Math.random()*Math.PI*2;particles.push({x,y,vx:Math.cos(a)*70,vy:Math.sin(a)*70,life:.5,color});}}
  function circle(x,y,r,fill,stroke){ctx.beginPath();ctx.arc(x,y,r,0,Math.PI*2);ctx.fillStyle=fill;ctx.fill();if(stroke){ctx.strokeStyle=stroke;ctx.lineWidth=1.5;ctx.stroke();}}
  function draw(){ctx.clearRect(0,0,width,height);const g=ctx.createLinearGradient(0,0,0,height);g.addColorStop(0,'#082638');g.addColorStop(1,'#0c3940');ctx.fillStyle=g;ctx.fillRect(0,0,width,height);
    // Tubular walls and three navigable lanes.
    for(let side=0;side<2;side++){ctx.fillStyle='#155064';for(let i=0;i<12;i++){const y=i*height/10-30;ctx.beginPath();ctx.ellipse(side?width+10:-10,y,25,height/24,0,0,Math.PI*2);ctx.fill();}}
    ctx.setLineDash([3,12]);ctx.strokeStyle='#71bab71e';ctx.lineWidth=1;for(let i=1;i<3;i++){ctx.beginPath();ctx.moveTo(width*i/3,0);ctx.lineTo(width*i/3,height);ctx.stroke();}ctx.setLineDash([]);
    for(let i=0;i<24;i++){const x=((i*73.71)%100)/100*width,y=((i*43.9+flow*(reduced?0:24))%height);circle(x,y,1,'#9ce5dc35');}
    ctx.font='11px "DM Sans",sans-serif';ctx.fillStyle='#a4cbc180';ctx.textAlign='center';ctx.fillText('TUBULAR STREAM',width/2,24);
    for(const item of items){if(item.handled)continue;const x=(item.lane+.5)/3*width,y=item.y*height,r=Math.min(23,width*.06);if(item.target&&!reduced){ctx.shadowColor='#6ee7cf';ctx.shadowBlur=14;}circle(x,y,r,item.target?'#144b4d':'#2b354d',item.target?'#80f9d8':'#a89fc4');ctx.shadowBlur=0;ctx.fillStyle=item.target?'#c0ffe9':'#e3ddf3';ctx.font=`600 ${item.label==='NaCl'?12:14}px "Space Grotesk",sans-serif`;ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(item.label,x,y);ctx.textBaseline='alphabetic';if(item.target){ctx.fillStyle='#82fbd7';ctx.font='9px sans-serif';ctx.fillText('RESCUE',x,y+r+14);}}
    const x=px*width,y=.82*height;if(!reduced){ctx.strokeStyle='#6ee7cf22';ctx.lineWidth=18;ctx.beginPath();ctx.moveTo(x,y+22);ctx.lineTo(x,y+72);ctx.stroke();ctx.shadowColor='#6ee7cf';ctx.shadowBlur=24;}ctx.save();ctx.translate(x,y);ctx.beginPath();ctx.moveTo(0,-24);ctx.bezierCurveTo(8,-12,22,0,22,10);ctx.bezierCurveTo(22,39,-22,39,-22,10);ctx.bezierCurveTo(-22,0,-8,-12,0,-24);ctx.fillStyle='#a2ffe1';ctx.fill();ctx.shadowBlur=0;circle(-6,9,3,'#0b4145');circle(6,9,3,'#0b4145');ctx.strokeStyle='#0b4145';ctx.lineWidth=2;ctx.beginPath();ctx.arc(0,14,5,0,Math.PI);ctx.stroke();ctx.restore();ctx.shadowBlur=0;
    particles.forEach(p=>{ctx.globalAlpha=Math.max(0,p.life*2);circle(p.x,p.y,3,p.color);});ctx.globalAlpha=1;
  }
  function frame(t){const dt=Math.min((t-last)/1000||0,.04);last=t;tick(dt);draw();requestAnimationFrame(frame);}
  welcome();resize();requestAnimationFrame(frame);
})();
