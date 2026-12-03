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
  let playing=false,playFrame=0,playTime=0;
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
  reduced.addEventListener('change',()=>setMode(reading));
  const observer=new IntersectionObserver(entries=>entries.forEach(e=>{
    if(e.isIntersecting){e.target.classList.add('in');observer.unobserve(e.target);}
  }),{threshold:.10});
  document.querySelectorAll('[data-reveal]').forEach(el=>observer.observe(el));
  const audioButton=document.getElementById('sound-toggle');
  let audio=null,master=null,sounding=false;
  audioButton.setAttribute('aria-label','Enable ambient sound');
  audioButton.addEventListener('click',async()=>{
    try{
      if(!audio){
        const AudioContext=window.AudioContext||window.webkitAudioContext;
        if(!AudioContext)throw new Error('Audio unavailable');
        audio=new AudioContext();master=audio.createGain();master.gain.value=0;master.connect(audio.destination);
        [110,164.81,220].forEach((hz,i)=>{const oscillator=audio.createOscillator(),gain=audio.createGain();oscillator.type='sine';oscillator.frequency.value=hz;gain.gain.value=[.07,.025,.012][i];oscillator.connect(gain);gain.connect(master);oscillator.start();});
      }
      await audio.resume();sounding=!sounding;
      master.gain.setTargetAtTime(sounding?.45:0,audio.currentTime,.4);
      audioButton.setAttribute('aria-pressed',String(sounding));
      audioButton.setAttribute('aria-label',sounding?'Disable ambient sound':'Enable ambient sound');
      audioButton.querySelector('.sound-label').textContent=sounding?'Sound on':'Sound off';
    }catch(e){audioButton.querySelector('.sound-label').textContent='Sound unavailable';audioButton.disabled=true;}
  });
  function setActive(i){
    if(i===active)return;
    active=i;
    acts.forEach((act,j)=>{act.classList.toggle('is-active',j===i);act.setAttribute('aria-hidden',String(!reading&&j!==i));});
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
  function stopPlayback(){
    playing=false;cancelAnimationFrame(playFrame);playFrame=0;playTime=0;
    playButton.setAttribute('aria-pressed','false');
    document.getElementById('cinema-label').textContent='Play journey';
  }
  function playTick(time){
    if(!playing)return;
    if(playTime){const speed=innerHeight*.10;scrollBy(0,Math.min(time-playTime,50)/1000*speed);}
    playTime=time;
    const end=document.querySelector('.capabilities').getBoundingClientRect().top;
    if(end<=110){stopPlayback();return;}
    playFrame=requestAnimationFrame(playTick);
  }
  playButton.addEventListener('click',()=>{
    if(playing){stopPlayback();return;}
    if(reading||reduced.matches)return;
    if(paused){paused=false;root.classList.remove('motion-paused');pauseButton.textContent='Pause motion';pauseButton.setAttribute('aria-pressed','false');}
    const end=document.querySelector('.capabilities').getBoundingClientRect().top;
    if(end<=110)scrollTo({top:0,behavior:'instant'});
    playing=true;playButton.setAttribute('aria-pressed','true');document.getElementById('cinema-label').textContent='Stop journey';playFrame=requestAnimationFrame(playTick);
  });
  ['wheel','touchstart','pointerdown','keydown'].forEach(name=>window.addEventListener(name,e=>{
    if(!playButton.contains(e.target))stopPlayback();
  },{passive:true}));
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
