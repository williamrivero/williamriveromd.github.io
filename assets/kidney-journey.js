/* Module 0 — one lightweight SVG, native scrolling, no WebGL dependency. */
(() => {
  'use strict';
  const root=document.documentElement;
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const epaper=root.dataset.theme==='epaper'||root.dataset.shade==='epaper';
  const modeButton=document.getElementById('mode-toggle');
  document.querySelector('.journey-tools').prepend(modeButton);
  const pauseButton=document.getElementById('journey-pause');
  const playButton=document.getElementById('cinema-btn');
  const world=document.querySelector('.dev-world');
  const kidney=document.querySelector('.dev-kidney');
  const organ=document.querySelector('.dev-organ');
  const capsule=document.querySelector('.dev-capsule');
  const rim=document.querySelector('.dev-inner-rim');
  const pyramids=document.querySelector('.dev-pyramids');
  const branches=[...document.querySelectorAll('.dev-branch')];
  const trunk=document.querySelector('.dev-trunk');
  const nephrons=[...document.querySelectorAll('.dev-nephron')];
  const vessels=[...document.querySelectorAll('.dev-vessel')];
  const flow=document.querySelector('.dev-flow');
  const arc=document.querySelector('.origins-arc');
  const acts=[...document.querySelectorAll('.journey-act')];
  const stageButtons=[...document.querySelectorAll('[data-stage]')];
  const chapterButtons=[...document.querySelectorAll('.sec-dot')];
  const chapters=chapterButtons.map(b=>document.querySelector(b.dataset.target));
  const names=['Origin','Branching','Assembly','First flow','A lifetime of balance'];
  const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
  const smooth=x=>{x=clamp(x);return x*x*(3-2*x);};
  let reading=false,paused=false,active=-1,frame=0,lastTime=0,progress=0;
  let playing=false;
  let player=null,captionTimer=0,shownAct=-1;
  let pref=null;
  try{pref=localStorage.getItem('kidney-physiology-mode');}catch(e){}
  const urlMode=new URLSearchParams(location.search).get('mode');
  function setMode(value,persist=false){
    reading=value||reduced.matches||epaper;
    root.classList.toggle('journey-reading',reading);
    root.classList.toggle('lite-mode',reading);
    document.getElementById('mode-label').textContent=reading?'Reading view':'Immersive';
    modeButton.setAttribute('aria-label',reading?'Switch to immersive view':'Switch to reading view');
    modeButton.title=reading?'Reading view: all five stages, without scroll animation':'Immersive view: scroll to develop the kidney';
    if(persist){try{localStorage.setItem('kidney-physiology-mode',reading?'lite':'full');}catch(e){}}
    if(reading)stopPlayback();
    schedule();
  }
  modeButton.addEventListener('click',()=>setMode(!reading,true));
  // Start without hidden content; only opt into pinned storytelling once wired.
  root.classList.add('journey-ready');
  setMode(urlMode==='lite'||(urlMode!=='full'&&pref==='lite'));
  if(reduced.addEventListener)reduced.addEventListener('change',()=>setMode(reading));
  else if(reduced.addListener)reduced.addListener(()=>setMode(reading));
  const observer=new IntersectionObserver(entries=>entries.forEach(e=>{
    if(e.isIntersecting){e.target.classList.add('in');observer.unobserve(e.target);}
  }),{threshold:.10});
  document.querySelectorAll('[data-reveal]').forEach(el=>observer.observe(el));
  const audioButton=document.getElementById('sound-toggle');
  let audio=null,master=null,sounding=false;
  audioButton.setAttribute('aria-label','Enable meditative sound');
  audioButton.title='Meditative tones and soft beacon piano · tap to turn on or off';
  audioButton.addEventListener('click',async()=>{
    try{
      if(!audio){
        const AudioContext=window.AudioContext||window.webkitAudioContext;
        if(!AudioContext)throw new Error('Audio unavailable');
        audio=new AudioContext();master=audio.createGain();master.gain.value=0;master.connect(audio.destination);
        // Continuous oscillators sustain the original quiet, meditative chord.
        // They run until the page closes: no audio file or loop boundary can leave gaps.
        [110,164.81,220].forEach((hz,i)=>{
          const oscillator=audio.createOscillator(),gain=audio.createGain();
          oscillator.type='sine';oscillator.frequency.value=hz;
          gain.gain.value=[.07,.025,.012][i];
          oscillator.connect(gain);gain.connect(master);oscillator.start();
        });
      }
      await audio.resume();sounding=!sounding;
      master.gain.setTargetAtTime(sounding?.45:0,audio.currentTime,.4);
      audioButton.setAttribute('aria-pressed',String(sounding));
      audioButton.setAttribute('aria-label',sounding?'Disable meditative sound':'Enable meditative sound');
      audioButton.querySelector('.sound-label').textContent=sounding?'Sound on':'Sound off';
    }catch(e){audioButton.querySelector('.sound-label').textContent='Sound unavailable';audioButton.disabled=true;}
  });
  let lastPianoStop=null,pianoStep=0;
  function cueBeaconPiano(stop){
    // One key per destination, never one key per animation frame.
    if(stop===lastPianoStop)return;
    lastPianoStop=stop;
    if(!stop||!sounding||!audio||audio.state!=='running'||document.hidden)return;
    const notes=[220,261.626,329.628,391.995,440,329.628,261.626,293.665];
    const frequency=notes[pianoStep++%notes.length],now=audio.currentTime;
    // A rounded hammer attack and faster-decaying upper partials suggest a felt piano.
    // All voices end and disconnect; there is no timer or looping sample to drift from the beacon.
    [1,.32,.12,.045].forEach((level,partial)=>{
      const key=audio.createOscillator(),envelope=audio.createGain();
      key.type='sine';key.frequency.value=frequency*(partial+1);
      envelope.gain.setValueAtTime(0,now);
      envelope.gain.linearRampToValueAtTime(.12*level,now+.025);
      envelope.gain.exponentialRampToValueAtTime(.0001,now+3.8/(1+partial*.45));
      key.connect(envelope);envelope.connect(master);
      key.onended=()=>{key.disconnect();envelope.disconnect();};
      key.start(now);key.stop(now+4);
    });
  }
  const fullscreenButton=document.getElementById('journey-fullscreen');
  let expanded=false;
  const fullscreenElement=()=>document.fullscreenElement||document.webkitFullscreenElement;
  function syncFullscreen(){
    const native=!!fullscreenElement(),enabled=native||expanded;
    root.classList.toggle('journey-expanded',enabled);
    fullscreenButton.setAttribute('aria-pressed',String(enabled));
    fullscreenButton.setAttribute('aria-label',enabled?(native?'Exit fullscreen':'Exit expanded view'):'Enter fullscreen');
    fullscreenButton.title=fullscreenButton.getAttribute('aria-label');
    fullscreenButton.querySelector('span').textContent=enabled?'↙':'⛶';
    schedule();
  }
  fullscreenButton.addEventListener('click',async()=>{
    if(fullscreenElement()){
      const exit=document.exitFullscreen||document.webkitExitFullscreen;
      try{await exit.call(document);}catch(e){}syncFullscreen();return;
    }
    if(expanded){expanded=false;syncFullscreen();return;}
    const request=root.requestFullscreen||root.webkitRequestFullscreen;
    if(request){
      try{await request.call(root);syncFullscreen();return;}catch(e){}
    }
    expanded=true;syncFullscreen();
    fullscreenButton.title='Expanded view — browser fullscreen is unavailable on this device';
  });
  ['fullscreenchange','webkitfullscreenchange'].forEach(event=>document.addEventListener(event,syncFullscreen));
  window.addEventListener('keydown',event=>{if(event.key==='Escape'&&expanded){expanded=false;syncFullscreen();}});
  function setActive(i){
    if(i===active)return;
    active=i;clearTimeout(captionTimer);
    const reveal=()=>{
      acts.forEach((act,j)=>{act.classList.remove('is-leaving');act.classList.toggle('is-active',j===i);act.setAttribute('aria-hidden',String(!reading&&j!==i));});
      shownAct=i;
    };
    // Fade out first, then bring the new text in: labels never overlap.
    if(shownAct>=0&&!reading&&!paused&&!reduced.matches){acts[shownAct].classList.add('is-leaving');captionTimer=setTimeout(reveal,140);}
    else reveal();
    stageButtons.forEach((button,j)=>button.setAttribute('aria-pressed',String(j===i)));
    document.getElementById('journey-stage-title').textContent=names[i];
  }
  function jumpStage(i){
    stopPlayback();
    if(reading){acts[i].scrollIntoView({behavior:'auto',block:'start'});return;}
    const top=arc.getBoundingClientRect().top+scrollY;
    const total=arc.offsetHeight-innerHeight;
    scrollTo({top:top+total*(i/4),behavior:reduced.matches?'auto':'smooth'});
  }
  stageButtons.forEach(b=>b.addEventListener('click',()=>jumpStage(+b.dataset.stage)));
  document.querySelector('.origins-skip').addEventListener('click',()=>{stopPlayback();document.querySelector('.capabilities').scrollIntoView({behavior:reduced.matches?'auto':'smooth'});});
  chapterButtons.forEach((b,i)=>b.addEventListener('click',()=>{stopPlayback();chapters[i]?.scrollIntoView({behavior:reduced.matches?'auto':'smooth'});}));
  pauseButton.addEventListener('click',()=>{
    paused=!paused;root.classList.toggle('motion-paused',paused);
    pauseButton.setAttribute('aria-pressed',String(paused));
    pauseButton.textContent=paused?'Resume motion':'Pause motion';
    if(paused)stopPlayback();
    schedule();
  });
  const guide=document.createElement('div');
  guide.className='journey-guide';guide.setAttribute('aria-hidden','true');document.body.appendChild(guide);
  const announcement=document.createElement('span');announcement.className='journey-playback-status';announcement.setAttribute('role','status');document.querySelector('.journey-tools').appendChild(announcement);
  let orbX=0,orbY=0,announced='';
  const viewport=()=>window.innerHeight;
  const maxScroll=()=>Math.max(0,root.scrollHeight-viewport());
  const sectionY=el=>Math.max(0,Math.min(maxScroll(),el.getBoundingClientRect().top+window.scrollY-115));
  function organPoint(stage){
    const paths=[trunk,branches[3]||trunk,branches[branches.length-4]||trunk,vessels[0],vessels[1]];
    const path=paths[stage],point=path.getPointAtLength(path.getTotalLength()*.72),svg=path.ownerSVGElement;
    const p=svg.createSVGPoint();p.x=point.x;p.y=point.y;
    const matrix=path.getScreenCTM();return matrix?p.matrixTransform(matrix):{x:innerWidth*.3,y:viewport()*.4};
  }
  function buildStops(){
    const stops=[];
    function addElement(el,label,dwell=6500){
      stops.push({label,dwell,y:()=>sectionY(el),guidePoint:()=>{const r=el.getBoundingClientRect();return{x:Math.max(18,r.left+14),y:Math.max(133,Math.min(viewport()-135,r.top+35))};}});
    }
    const sections=[...document.querySelectorAll('main > section')];
    sections.forEach(section=>{
      if(section.classList.contains('origins')){
        addElement(section.querySelector('.origins-intro')||section,'Development begins',7000);
        acts.forEach((act,i)=>stops.push({label:names[i],dwell:9000,y:()=>reading?sectionY(act):Math.max(0,arc.getBoundingClientRect().top+window.scrollY+(arc.offsetHeight-viewport())*i/4),guidePoint:()=>reading?{x:24,y:150}:organPoint(i)}));
        const atlas=section.querySelector('.development-atlas');
        if(atlas?.open)[...atlas.querySelectorAll('figure')].forEach((figure,i)=>addElement(figure,'Development plate '+(i+1),8000));
        return;
      }
      const title=section.querySelector('h1,h2,h3')?.textContent.trim().replace(/\s+/g,' ')||'Further reading';
      addElement(section,title,section.matches('.hero')?3500:6000);
      // Tall sections get additional reading positions; every card and lower paragraph is visited.
      const height=section.getBoundingClientRect().height,step=Math.max(260,viewport()*.65);
      for(let offset=step;offset<height-viewport()*.5;offset+=step){
        const position=offset;
        stops.push({label:title,dwell:6000,y:()=>Math.min(maxScroll(),sectionY(section)+position),guidePoint:()=>({x:Math.max(20,section.getBoundingClientRect().left+28),y:155})});
      }
    });
    const current=window.scrollY;
    if(player?.getState()==='finished'||current>=maxScroll()-160)return stops;
    // Start or resume from the reader's current location, never jumping backwards.
    return stops.filter((stop,i)=>i===0&&current<160||stop.y()>=current-45);
  }
  function stopPlayback(){if(player)player.pause();}
  player=window.KidneyJourneyPlayback.createPlayer({
    getStops:buildStops,reduced:()=>reduced.matches||epaper,
    onState:({state,stop})=>{
      playing=state==='playing';root.classList.toggle('journey-playing',playing);
      playButton.setAttribute('aria-pressed',String(playing));
      document.getElementById('cinema-label').textContent=playing?'Pause journey':state==='paused'?'Resume journey':state==='finished'?'Replay journey':'Start journey';
      playButton.setAttribute('aria-label',playing?'Pause automatic journey':state==='paused'?'Resume automatic journey':state==='finished'?'Replay the complete journey':'Start automatic journey through every stage and section');
      if(stop&&playing&&(announced!==stop.label||announcement.textContent==='Journey paused')){announced=stop.label;announcement.textContent='Journey: '+stop.label;}
      else if(!playing)announcement.textContent=state==='finished'?'Journey complete':'Journey paused';
    },
    onFrame:({stop,dt,time})=>{
      if(reduced.matches||epaper)return;
      cueBeaconPiano(stop);
      const point=stop.guidePoint();
      const blend=1-Math.exp(-dt/300),x=Math.max(16,Math.min(innerWidth-20,point.x)),y=Math.max(120,Math.min(viewport()-100,point.y));
      orbX+=(x-orbX)*blend;orbY+=(y-orbY)*blend;
      const drift=Math.sin(time/1800)*3;
      guide.style.transform='translate3d('+orbX.toFixed(2)+'px,'+(orbY+drift).toFixed(2)+'px,0)';
    }
  });
  playButton.addEventListener('click',()=>{
    if(playing){player.pause();return;}
    if(paused){paused=false;root.classList.remove('motion-paused');pauseButton.textContent='Pause motion';pauseButton.setAttribute('aria-pressed','false');}
    const button=playButton.getBoundingClientRect();orbX=button.left+button.width/2;orbY=button.top;guide.style.transform='translate3d('+orbX+'px,'+orbY+'px,0)';
    // Expand the complete lesson before measuring it; all plates, answers, and sources join the tour.
    document.querySelectorAll('main details').forEach(details=>details.open=true);
    player.start(buildStops());
  });
  playButton.setAttribute('aria-label','Start automatic journey through every stage and section');
  document.getElementById('cinema-label').textContent='Start journey';
  // Touching Start must not cancel its own click. Real interaction elsewhere pauses playback.
  ['wheel','touchstart','pointerdown'].forEach(name=>window.addEventListener(name,e=>{
    if(!document.querySelector('.journey-tools').contains(e.target))stopPlayback();
  },{passive:true}));
  window.addEventListener('keydown',e=>{
    if(['ArrowDown','ArrowUp','PageDown','PageUp','Home','End','Escape',' '].includes(e.key)&&!document.querySelector('.journey-tools').contains(e.target))stopPlayback();
  });
  // iPadOS resizes the visual viewport as its browser bars collapse during scrolling.
  // Targets are live geometry functions, so playback adapts without pausing itself.
  function render(p,inArc,hero){
    const stage=clamp(p*4,0,4);
    setActive(Math.round(stage));
    // Scene is continuous. Chapters annotate it without crossfading plates/labels.
    const growth=hero?1:(.55+.45*smooth(stage/3));
    const draw=hero?1:clamp(.12+stage*.53);
    organ.style.transform=`translate(0px,${(1-growth)*75}px) scale(${growth})`;
    capsule.style.opacity=hero?'.82':(.16+.70*smooth(stage/2)).toFixed(3);
    rim.style.opacity=(.1+.35*smooth(stage/2)).toFixed(3);
    pyramids.style.opacity=smooth((stage-1.5)/1.4).toFixed(3);
    trunk.style.strokeDasharray='1';trunk.style.strokeDashoffset=(1-clamp(draw*3)).toFixed(4);
    branches.forEach(path=>{const n=clamp((draw-(+path.dataset.order)*.55)*2);path.style.strokeDasharray='1';path.style.strokeDashoffset=(1-n).toFixed(4);path.style.opacity=n.toFixed(3);});
    nephrons.forEach(g=>g.style.opacity=(hero?.8:smooth((stage-1.2-(+g.dataset.order)*.6)/.9)).toFixed(3));
    vessels.forEach(path=>{path.style.strokeDasharray='1';path.style.strokeDashoffset=(hero?0:1-smooth((stage-2.25)/.75)).toFixed(3);});
    flow.style.opacity=(hero?.55:smooth((stage-2.5)/.5)).toFixed(3);
    const mobile=innerWidth<=760;
    if(inArc&&!reading){
      kidney.style.left=mobile?'9%':'5%';kidney.style.top=mobile?'16%':'12%';kidney.style.width=mobile?'82%':'57%';kidney.style.height=mobile?'40%':'72%';
      world.style.opacity='1';world.querySelector('.dev-world-caption').style.opacity='0';
    }else{
      kidney.style.left=mobile?'30%':'54%';kidney.style.top=mobile?'24%':'14%';kidney.style.width=mobile?'67%':'42%';kidney.style.height=mobile?'53%':'78%';
      world.style.opacity=hero?'1':'.30';world.querySelector('.dev-world-caption').style.opacity=hero?'1':'0';
    }
  }
  function update(time){
    frame=0;
    const bounds=arc.getBoundingClientRect();
    const total=arc.offsetHeight-innerHeight;
    const target=total>0?clamp(-bounds.top/total):0;
    const inArc=bounds.top<innerHeight*.28&&bounds.bottom>innerHeight*.75;
    const hero=document.querySelector('.hero').getBoundingClientRect().bottom>innerHeight*.25;
    let chapter=0;
    chapters.forEach((section,i)=>{if(section&&section.getBoundingClientRect().top<innerHeight*.48)chapter=i;});
    const dt=lastTime?Math.min(64,time-lastTime):16.67;lastTime=time;
    progress=reading||paused||reduced.matches?target:progress+(target-progress)*(1-Math.exp(-dt/100));
    const moving=Math.abs(progress-target)>.0001;
    if(!moving)progress=target;
    root.classList.toggle("journey-cinematic",(hero||inArc)&&!reading);
    root.classList.toggle("journey-hero",hero&&!inArc);
    render(progress,inArc,hero);
    if(reading)acts.forEach(act=>act.removeAttribute('aria-hidden'));
    chapterButtons.forEach((button,i)=>{button.classList.toggle('is-active',chapter===i);if(chapter===i)button.setAttribute('aria-current','step');else button.removeAttribute('aria-current');});
    const range=root.scrollHeight-innerHeight;
    document.getElementById('scroll-bar').style.width=`${range>0?clamp(scrollY/range)*100:0}%`;
    if(moving&&!document.hidden)frame=requestAnimationFrame(update);else lastTime=0;
  }
  function schedule(){if(!frame&&!document.hidden)frame=requestAnimationFrame(update);}
  window.addEventListener('scroll',schedule,{passive:true});window.addEventListener('resize',schedule,{passive:true});
  document.addEventListener('visibilitychange',()=>{
    if(document.hidden){cancelAnimationFrame(frame);frame=0;lastTime=0;stopPlayback();if(audio)audio.suspend();}
    else{if(audio&&sounding)audio.resume();schedule();}
  });
  window.addEventListener('pageshow',schedule);schedule();
})();
