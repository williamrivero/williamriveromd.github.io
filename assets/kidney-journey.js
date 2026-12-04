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
  const captionStack=document.createElement('div');captionStack.className='journey-caption-stack';
  acts[0].before(captionStack);acts.forEach(act=>captionStack.appendChild(act));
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
  let audio=null,master=null,ambientLayer=null,pianoLayer=null,sounding=false,fingerActive=false;
  let lightboxOpen=false,wasLightboxOpen=false,lightboxFadeTimer=0;
  function syncLightboxAudio(){
    const overlay=document.getElementById('img-lb'),open=!!overlay?.classList.contains('open');
    if(open){clearTimeout(lightboxFadeTimer);if(overlay.classList.contains('journey-lb-fading'))overlay.classList.remove('journey-lb-fading');}
    else if(wasLightboxOpen&&overlay){
      overlay.classList.add('journey-lb-fading');clearTimeout(lightboxFadeTimer);
      lightboxFadeTimer=setTimeout(()=>overlay.classList.remove('journey-lb-fading'),600);
    }
    wasLightboxOpen=open;lightboxOpen=open||!!overlay?.classList.contains('journey-lb-fading');
    if(master&&audio){
      master.gain.cancelScheduledValues(audio.currentTime);
      master.gain.setTargetAtTime(sounding&&!lightboxOpen?.7:0,audio.currentTime,lightboxOpen?.045:.35);
    }
  }
  let observedLightbox=null;
  const lightboxAudioObserver=new MutationObserver(syncLightboxAudio);
  function watchLightboxAudio(){
    const overlay=document.getElementById('img-lb');
    if(!overlay||overlay===observedLightbox)return;
    lightboxAudioObserver.disconnect();observedLightbox=overlay;
    lightboxAudioObserver.observe(overlay,{attributes:true,attributeFilter:['class']});
    syncLightboxAudio();
  }
  new MutationObserver(watchLightboxAudio).observe(document.body,{childList:true});
  watchLightboxAudio();
  audioButton.setAttribute('aria-label','Enable meditative sound');
  audioButton.title='Soft flowing water with sparse beacon piano';
  let waterSource=null;
  // The loop runs on the audio clock; no timers, pulses, heartbeat, or low drone.
  function stopCirculation(){}
  function scheduleCirculation(){}
  function createWaterBuffer(context){
    const rate=context.sampleRate,fade=Math.floor(rate*2),length=Math.floor(rate*32);
    const raw=new Float32Array(length);let low=0,slow=0;
    const lowAlpha=1-Math.exp(-2*Math.PI*274/rate),slowAlpha=1-Math.exp(-2*Math.PI*21/rate);
    for(let i=0;i<length;i++){
      const w=Math.random()*2-1,t=i/rate;
      low+=lowAlpha*(w-low);slow+=slowAlpha*(w-slow);
      raw[i]=(low*.38+slow*.55)*(.7+.13*Math.sin(2*Math.PI*.37*t)+.1*Math.sin(2*Math.PI*.83*t));
    }
    const buffer=context.createBuffer(1,length-fade,rate),samples=buffer.getChannelData(0);
    samples.set(raw.subarray(fade));
    // Overlap the tail with the pre-roll; the loop seam follows adjacent samples.
    for(let i=0;i<fade;i++){
      const mix=.5-.5*Math.cos(Math.PI*i/(fade-1)),at=samples.length-fade+i;
      samples[at]=raw[length-fade+i]*(1-mix)+raw[i]*mix;
    }
    return buffer;
  }
  audioButton.addEventListener('click',async()=>{
    try{
      if(!audio){
        const AudioContext=window.AudioContext||window.webkitAudioContext;
        if(!AudioContext)throw new Error('Audio unavailable');
        audio=new AudioContext();master=audio.createGain();master.gain.value=0;master.connect(audio.destination);
        ambientLayer=audio.createGain();pianoLayer=audio.createGain();
        ambientLayer.gain.value=fingerActive?0:1;pianoLayer.gain.value=fingerActive?0:1;
        ambientLayer.connect(master);pianoLayer.connect(master);
        waterSource=audio.createBufferSource();waterSource.buffer=createWaterBuffer(audio);
        waterSource.loop=true;const waterGain=audio.createGain();waterGain.gain.value=.75;waterSource.connect(waterGain);waterGain.connect(ambientLayer);waterSource.start();

      }
      await audio.resume();sounding=!sounding;
      syncLightboxAudio();
      if(sounding)scheduleCirculation();else stopCirculation();
      audioButton.setAttribute('aria-pressed',String(sounding));
      audioButton.setAttribute('aria-label',sounding?'Disable meditative sound':'Enable meditative sound');
      audioButton.querySelector('.sound-label').textContent=sounding?'Sound on':'Sound off';
    }catch(e){audioButton.querySelector('.sound-label').textContent='Sound unavailable';audioButton.disabled=true;}
  });
  const panelPitches=[440,523.25,587.33,698.46];
  let lastPanelTime=-Infinity,lastPanel=-1;
  async function playPanelChime(index){
    if(!sounding||!audio||document.hidden)return;
    const time=performance.now();
    if(lastPanel===index&&time-lastPanelTime<350)return;
    lastPanel=index;lastPanelTime=time;
    try{await audio.resume();}catch(e){return;}
    if(!sounding||document.hidden)return;
    const now=audio.currentTime,frequency=panelPitches[index];
    [[1,.16,2.6,'sine'],[2,.05,1.2,'sine'],[3.01,.025,.7,'triangle']].forEach(([multiple,peak,duration,type])=>{
      const tone=audio.createOscillator(),gain=audio.createGain();
      tone.type=type;tone.frequency.value=frequency*multiple;
      gain.gain.setValueAtTime(.0001,now);
      gain.gain.exponentialRampToValueAtTime(peak,now+.012);
      gain.gain.exponentialRampToValueAtTime(.0001,now+duration);
      tone.connect(gain);gain.connect(master);
      tone.onended=()=>{tone.disconnect();gain.disconnect();};
      tone.start(now);tone.stop(now+duration+.05);
    });
  }
  document.querySelectorAll('.cap-card').forEach((card,index)=>{
    const speaker=card.querySelector('.cap-sound');
    card.title='Tap for a chime when Sound is on';
    card.addEventListener('click',()=>playPanelChime(index));
    card.addEventListener('pointerenter',event=>{if(event.pointerType==='mouse')playPanelChime(index);});

  });
  function setFinger(active){
    if(active===fingerActive)return;
    fingerActive=active;root.classList.toggle('journey-finger',active);
    if(audio){
      [ambientLayer,pianoLayer].forEach(layer=>{if(layer)layer.gain.setTargetAtTime(active?0:1,audio.currentTime,active?.045:.35);});
    }
  }
  const processPanels=[...document.querySelectorAll('.cap-card')];
  let lastPianoStop=null,lastPianoBeat=-1,pianoStep=0;
  function cueBeaconPiano(stop,progress){
    // Three spacious single-key cues follow departure, flight, and arrival.
    const beat=Math.min(2,Math.floor(progress*3));
    if(stop!==lastPianoStop){lastPianoStop=stop;lastPianoBeat=-1;}
    if(beat===lastPianoBeat)return;
    lastPianoBeat=beat;
    if(!stop||!sounding||!audio||audio.state!=='running'||document.hidden)return;
    const notes=[329.628,440,493.883,554.365,659.255,554.365,493.883,440,369.994,493.883,659.255,880];
    const frequency=notes[pianoStep++%notes.length],now=audio.currentTime;
    // A rounded hammer attack and faster-decaying upper partials suggest a felt piano.
    // All voices end and disconnect; there is no timer or looping sample to drift from the beacon.
    [1,.32,.12,.045].forEach((level,partial)=>{
      const key=audio.createOscillator(),envelope=audio.createGain();
      key.type='sine';key.frequency.value=frequency*(partial+1);
      envelope.gain.setValueAtTime(0,now);
      envelope.gain.linearRampToValueAtTime(.09*level,now+.035);
      envelope.gain.exponentialRampToValueAtTime(.0001,now+4.8/(1+partial*.45));
      key.connect(envelope);envelope.connect(pianoLayer);
      key.onended=()=>{key.disconnect();envelope.disconnect();};
      key.start(now);key.stop(now+5.1);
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
    schedule();requestAnimationFrame(centerStageCopy);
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
    const previous=shownAct;
    active=i;clearTimeout(captionTimer);
    const animate=previous>=0&&previous!==i&&!reading&&!paused&&!reduced.matches;
    acts.forEach((act,j)=>{
      act.classList.toggle('is-active',j===i);
      act.classList.toggle('is-leaving',animate&&j===previous);
      act.setAttribute('aria-hidden',String(!reading&&j!==i));
    });
    shownAct=i;requestAnimationFrame(centerStageCopy);
    if(animate)captionTimer=setTimeout(()=>acts.forEach(act=>act.classList.remove('is-leaving')),1100);
    stageButtons.forEach((button,j)=>button.setAttribute('aria-pressed',String(j===i)));
    document.getElementById('journey-stage-title').textContent=names[i];
  }
  let imageOpenTimer=0,imageCloseTimer=0,ownedLightbox=false;
  function closeGuidedImage(){
    clearTimeout(imageOpenTimer);clearTimeout(imageCloseTimer);
    if(ownedLightbox)document.querySelector('#img-lb.open .lb-close')?.click();
    ownedLightbox=false;guide.classList.remove('image-tapping');
  }
  function showGuidedImage(img){
    if(document.querySelector('#img-lb.open')||!img)return;
    guide.classList.add('image-tapping');
    imageOpenTimer=setTimeout(()=>{
      if(!playing)return;
      img.click();ownedLightbox=true;
      imageCloseTimer=setTimeout(()=>{closeGuidedImage();setFinger(false);},5600);
    },450);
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
  guide.className='journey-guide';guide.setAttribute('aria-hidden','true');guide.innerHTML='<span class=journey-finger-shape>☝</span>';document.body.appendChild(guide);
  const focus=document.createElement('div');focus.className='journey-focus';focus.setAttribute('aria-hidden','true');document.body.appendChild(focus);
  const fairyTrail=Array.from({length:9},(_,i)=>{
    const mote=document.createElement('i');mote.className='journey-mote';mote.setAttribute('aria-hidden','true');
    mote.style.setProperty('--mote',i);document.body.appendChild(mote);return{element:mote,x:0,y:0};
  });
  let flightStop=null,flightX=0,flightY=0;
  const announcement=document.createElement('span');announcement.className='journey-playback-status';announcement.setAttribute('role','status');document.querySelector('.journey-tools').appendChild(announcement);
  let orbX=0,orbY=0,announced='',featuredPassage=null;
  const viewport=()=>window.visualViewport?.height||window.innerHeight;
  const viewTop=()=>window.visualViewport?.offsetTop||0;
  const viewCenter=()=>viewTop()+viewport()/2;
  function centerStageCopy(){
    if(reading)return;
    const act=acts[active],copy=act?.querySelector('.act-copy');
    if(!copy)return;
    const stack=captionStack.getBoundingClientRect(),text=copy.getBoundingClientRect(),pin=act.closest('.origins-pin').getBoundingClientRect();
    if(pin.bottom<viewTop()||pin.top>viewTop()+viewport())return;
    const story=act.closest('.journey-story');
    story.style.setProperty('--caption-anchor',(text.top-stack.top+text.height/2)+'px');
    story.style.setProperty('--reading-center',(viewCenter()-pin.top)+'px');
  }
  function centeredSubjectY(el){
    if(innerWidth<=viewport())return centeredY(el);
    const container=el.closest('.cap-card,.kidney-role,.nephron-scene')||el;
    const room=viewport()-(root.classList.contains('journey-expanded')?135:220);
    const target=container.getBoundingClientRect().height<=room?container:el;
    return centeredY(target);
  }
  function centeredY(el){
    return Math.max(0,Math.min(maxScroll(),scrollY+el.getBoundingClientRect().top+el.getBoundingClientRect().height/2-viewCenter()));
  }
  const maxScroll=()=>Math.max(0,root.scrollHeight-viewport());
  window.visualViewport?.addEventListener('resize',()=>{centerStageCopy();schedule();});
  const sectionY=el=>Math.max(0,Math.min(maxScroll(),el.getBoundingClientRect().top+window.scrollY-115));
  function organPoint(stage){
    const paths=[trunk,branches[3]||trunk,branches[branches.length-4]||trunk,vessels[0],vessels[1]];
    const path=paths[stage],point=path.getPointAtLength(path.getTotalLength()*.72),svg=path.ownerSVGElement;
    const p=svg.createSVGPoint();p.x=point.x;p.y=point.y;
    const matrix=path.getScreenCTM();return matrix?p.matrixTransform(matrix):{x:innerWidth*.3,y:viewport()*.4};
  }
  function featuredText(section,offset=0){
    const caption=section.matches('figure')?section.querySelector('figcaption'):null;
    if(caption)return caption;
    const target=sectionY(section)+offset+155;
    const passages=[...section.querySelectorAll('h1,h2,h3,p,figcaption,summary,li')].filter(el=>{
      const r=el.getBoundingClientRect();return r.width>0&&r.height>0&&!el.closest('[aria-hidden="true"]');
    });
    return passages.reduce((best,el)=>{
      const distance=Math.abs(el.getBoundingClientRect().top+scrollY-target);
      return !best||distance<best.distance?{element:el,distance}:best;
    },null)?.element||null;
  }
  const paceControl=document.getElementById('journey-reading-pace');
  const journeySpeed=()=>Number(paceControl.value)||1.5;
  function readingTime(el,study=4000,whole=false){
    if(whole)return window.KidneyJourneyPlayback.readingDuration(el.textContent,200,study)/journeySpeed();
    // Count the text visible at this stop, rather than charging every screen for the whole section.
    const paragraphs=[...el.querySelectorAll('h1,h2,h3,p,summary,li')].filter(node=>!node.parentElement.closest('p,li,summary'));
    let words=0;
    paragraphs.forEach(node=>{
      const r=node.getBoundingClientRect();
      if(!r.width||!r.height||node.closest('[aria-hidden="true"]'))return;
      const visible=Math.max(0,Math.min(r.bottom,innerHeight-120)-Math.max(r.top,115));
      words+=node.textContent.trim().split(/\s+/).filter(Boolean).length*Math.min(1,visible/r.height);
    });
    return Math.max(8000,Math.ceil(words/200*60000)+study)/journeySpeed();
  }
  function buildStops(){
    const stops=[];
    function addElement(el,label,study=4000){
      stops.push({label,dwell:()=>readingTime(el,el.matches('figure')?6500:study,el.matches('figure')),focusText:()=>featuredText(el),y:()=>innerWidth>viewport()?centeredSubjectY(featuredText(el)||el):sectionY(el),guidePoint:()=>{const r=el.getBoundingClientRect();return{x:Math.max(18,r.left+14),y:Math.max(133,Math.min(viewport()-135,r.top+35))};}});
    }
    const sections=[...document.querySelectorAll('main > section')];
    sections.forEach(section=>{
      if(section.classList.contains('origins')){
        addElement(section.querySelector('.origins-intro')||section,'Development begins',4000);
        acts.forEach((act,i)=>{
          const stageStop={label:names[i],dwell:()=>readingTime(act,6500,true),focusText:()=>act.querySelector('.act-copy')||act,y:()=>reading?sectionY(act):Math.max(0,arc.getBoundingClientRect().top+window.scrollY+(arc.offsetHeight-viewport())*i/4),guidePoint:()=>reading?{x:24,y:150}:organPoint(i)};
          stageStop.y=()=>reading?centeredY(act.querySelector('.act-copy')):Math.max(0,arc.getBoundingClientRect().top+window.scrollY+(arc.offsetHeight-viewport())*i/4);
          stops.push(stageStop);
          const img=act.querySelector('.stage-plate img');
          if(img)stops.push({label:names[i]+' — closer look',autoImage:img,dwell:()=>Math.max(7500,8500/journeySpeed()),focusText:()=>act.querySelector('.act-copy'),y:stageStop.y,guidePoint:()=>{const r=img.getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2};}});
        });
        const atlas=section.querySelector('.development-atlas');
        if(atlas?.open)[...atlas.querySelectorAll('figure')].forEach((figure,i)=>addElement(figure,'Development plate '+(i+1),6500));
        return;
      }
      if(section.classList.contains('nephron-journey')){
        [...section.querySelectorAll('.nephron-caption')].forEach((caption,nephronPhase)=>stops.push({label:caption.querySelector('h3').textContent,nephronPhase,dwell:()=>readingTime(caption,6500,true),focusText:()=>caption.querySelector('p:last-child'),y:()=>innerWidth>viewport()?centeredSubjectY(caption):sectionY(section.querySelector('.nephron-scene')),guidePoint:()=>{const r=section.querySelector('.tracer-drop').getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2};}}));return;
      }
      if(section.classList.contains('capabilities')){
        addElement(section.querySelector('.kp-section-head')||section,'Follow the filtered fluid',4000);
        processPanels.forEach((card,panelIndex)=>{
          const button=card.querySelector('.cap-sound');
          stops.push({label:card.querySelector('.cap-num').textContent.trim(),panelIndex,dwell:()=>readingTime(card,6500,true),focusText:()=>card.querySelector('.cap-body'),y:()=>centeredSubjectY(card.querySelector('.cap-body')),guidePoint:()=>{const r=button.getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2};}});
        });return;
      }
      if(section.id==='kidney-superpowers'){
        addElement(section.querySelector('.kp-section-head'),'Twenty kidney roles',4000);
        section.querySelectorAll('.kidney-role').forEach(card=>stops.push({label:card.querySelector('h3').textContent,dwell:()=>readingTime(card,3000,true),focusText:()=>card.querySelector('.kidney-role-description'),y:()=>centeredSubjectY(card.querySelector('.kidney-role-description')),guidePoint:()=>{const r=card.querySelector('.kidney-role-number').getBoundingClientRect();return{x:r.left+r.width/2,y:r.top+r.height/2};}}));
        return;
      }
      const title=section.querySelector('h1,h2,h3')?.textContent.trim().replace(/\s+/g,' ')||'Further reading';
      addElement(section,title,4000);
      // Tall sections get additional reading positions; every card and lower paragraph is visited.
      const height=section.getBoundingClientRect().height,step=Math.max(260,viewport()*.65);
      for(let offset=step;offset<height-viewport()*.5;offset+=step){
        const position=offset;
        stops.push({label:title,dwell:()=>readingTime(section),focusText:()=>featuredText(section,position),y:()=>Math.min(maxScroll(),sectionY(section)+position),guidePoint:()=>({x:Math.max(20,section.getBoundingClientRect().left+28),y:155})});
      }
    });
    const current=window.scrollY;
    if(player?.getState()==='finished'||current>=maxScroll()-160)return stops;
    // Start or resume from the reader's current location, never jumping backwards.
    return stops.filter((stop,i)=>i===0&&current<160||stop.y()>=current-45);
  }
  function stopPlayback(){if(player)player.pause();}
  player=window.KidneyJourneyPlayback.createPlayer({
    getSpeed:journeySpeed,getStops:buildStops,reduced:()=>reduced.matches||epaper,
    onState:({state,stop,phase})=>{
      if(stop?.nephronPhase!==undefined)window.dispatchEvent(new CustomEvent('kidney-nephron-phase',{detail:stop.nephronPhase}));
      if(stop){const role=[...document.querySelectorAll('.kidney-role')].findIndex(card=>card.querySelector('h3').textContent===stop.label);if(role>=0)window.dispatchEvent(new CustomEvent('kidney-feature-role',{detail:role}));}
      const imageTapping=state==='playing'&&phase==='hold'&&!!stop?.autoImage;
      if(!imageTapping)closeGuidedImage();
      if(imageTapping)showGuidedImage(stop.autoImage);
      const tapping=state==='playing'&&phase==='hold'&&(Number.isInteger(stop?.panelIndex)||imageTapping)&&!reduced.matches&&!epaper;
      setFinger(tapping);
      processPanels.forEach((card,index)=>{card.classList.toggle('is-guided-panel',tapping&&index===stop.panelIndex);card.classList.toggle('is-invited',tapping&&index===stop.panelIndex&&index%2===1);});
      if(tapping&&Number.isInteger(stop?.panelIndex))playPanelChime(stop.panelIndex);
      playing=state==='playing';root.classList.toggle('journey-playing',playing);
      playButton.setAttribute('aria-pressed',String(playing));
      document.getElementById('cinema-label').textContent=playing?'Pause journey':state==='paused'?'Resume journey':state==='finished'?'Replay journey':'Start journey';
      playButton.setAttribute('aria-label',playing?'Pause automatic journey':state==='paused'?'Resume automatic journey':state==='finished'?'Replay the complete journey':'Start automatic journey through every stage and section');
      if(stop&&playing&&(announced!==stop.label||announcement.textContent==='Journey paused')){announced=stop.label;announcement.textContent='Journey: '+stop.label;}
      else if(!playing)announcement.textContent=state==='finished'?'Journey complete':'Journey paused';
    },
    onFrame:({stop,dt,time,progress:travel})=>{
      centerStageCopy();
      if(reduced.matches||epaper)return;
      if(!fingerActive)cueBeaconPiano(stop,travel);
      const point=stop.guidePoint();
      const x=clamp(point.x,22,innerWidth-22),y=clamp(point.y,125,viewport()-130);
      if(flightStop!==stop){flightStop=stop;flightX=orbX;flightY=orbY;}
      // A bowed flight path eases into a small, living hover at the destination.
      const t=clamp(travel),ease=t*t*(3-2*t),bow=Math.sin(Math.PI*t);
      const dx=x-flightX,dy=y-flightY,length=Math.max(1,Math.hypot(dx,dy));
      const arcSize=Math.min(65,length*.2);
      const tx=flightX+dx*ease-dy/length*bow*arcSize;
      const ty=flightY+dy*ease+dx/length*bow*arcSize;
      const blend=1-Math.exp(-dt/130);
      orbX+=(tx-orbX)*blend;orbY+=(ty-orbY)*blend;
      const hoverX=fingerActive?0:Math.sin(time/1350)*7+Math.sin(time/620)*1.5;
      const hoverY=fingerActive?0:Math.cos(time/1700)*6;
      const px=clamp(orbX+hoverX,16,innerWidth-16),py=clamp(orbY+hoverY,115,viewport()-100);
      guide.style.transform='translate3d('+px.toFixed(2)+'px,'+py.toFixed(2)+'px,0)';
      let previous={x:px,y:py};
      fairyTrail.forEach((mote,i)=>{
        const follow=1-Math.exp(-dt/(65+i*13));
        mote.x+=(previous.x-mote.x)*follow;mote.y+=(previous.y-mote.y)*follow;
        mote.element.style.transform='translate3d('+(mote.x+Math.sin(time/650+i)*i*.55).toFixed(2)+'px,'+(mote.y+Math.cos(time/800+i)*i*.55).toFixed(2)+'px,0)';
        previous=mote;
      });
      // The highlight belongs to the passage itself, so it cannot drift across a neighboring panel.
      const text=stop.focusText?.();
      if(text!==featuredPassage){
        featuredPassage?.classList.remove('journey-featured-passage');
        featuredPassage=text;featuredPassage?.classList.add('journey-featured-passage');
      }

    }
  });
  playButton.addEventListener('click',()=>{
    if(playing){player.pause();return;}
    if(paused){paused=false;root.classList.remove('motion-paused');pauseButton.textContent='Pause motion';pauseButton.setAttribute('aria-pressed','false');}
    const button=playButton.getBoundingClientRect();orbX=button.left+button.width/2;orbY=button.top;flightStop=null;fairyTrail.forEach(mote=>{mote.x=orbX;mote.y=orbY;});guide.style.transform='translate3d('+orbX+'px,'+orbY+'px,0)';
    // Expand lesson details; the full embryology atlas remains an explicit reader choice.
    document.querySelectorAll('main details:not(.development-atlas)').forEach(details=>details.open=true);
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
    if(document.hidden){cancelAnimationFrame(frame);frame=0;lastTime=0;stopPlayback();stopCirculation();if(audio)audio.suspend();}
    else{if(audio&&sounding)audio.resume().then(scheduleCirculation).catch(()=>{});schedule();}
  });
  const languageControl=document.getElementById('development-language');
  const translatedDescriptions=[...acts.map(act=>act.querySelector('.act-copy')),...document.querySelectorAll('.development-plates figcaption p')];
  const originalDescriptions=translatedDescriptions.map(el=>[...el.childNodes].map(node=>node.cloneNode(true)));
  function setDescriptionLanguage(){
    stopPlayback();
    const language=languageControl.value,copy=window.KidneyDevelopmentLanguages?.[language];
    translatedDescriptions.forEach((el,index)=>{
      el.replaceChildren();
      if(copy){
        el.appendChild(document.createTextNode(copy[index]+' '));
        originalDescriptions[index].filter(node=>node.nodeType===1&&node.matches('a')).forEach(node=>el.appendChild(node.cloneNode(true)));
        el.lang=language;
      }else{originalDescriptions[index].forEach(node=>el.appendChild(node.cloneNode(true)));el.lang='en';}
    });
    document.getElementById('development-language-status').textContent='Development descriptions: '+languageControl.selectedOptions[0].textContent+'. Journey paused; press Resume journey when ready.';
    schedule();
  }
  languageControl.addEventListener('change',setDescriptionLanguage);
  paceControl.addEventListener('change',()=>{player.refreshTiming();document.getElementById('development-language-status').textContent='Journey speed: '+paceControl.value+' times. '+(playing?'Journey continues.':'');});
  window.addEventListener('pageshow',schedule);schedule();
})();
