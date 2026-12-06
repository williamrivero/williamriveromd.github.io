/* Kasama sound: every effect is synthesized with Web Audio (no files). Quiet and soft by design.
   Nothing starts before the first user gesture (start()). Every method is safe when audio is missing or refused. */
(function(root){
  'use strict';
  let ctx=null,master=null,started=false,muted=false,noiseBuf=null;
  const log=[],beds=[];
  function start(){
    if(started) return;
    started=true;
    try{
      const AC=root.AudioContext||root.webkitAudioContext;
      if(!AC) return;
      ctx=new AC();
      master=ctx.createGain();master.gain.value=0.25;master.connect(ctx.destination);
      if(ctx.state==='suspended'&&ctx.resume) ctx.resume().catch(function(){});
    }catch(e){ ctx=null;master=null; }
  }
  function noise(){
    if(!noiseBuf){
      noiseBuf=ctx.createBuffer(1,ctx.sampleRate,ctx.sampleRate);
      const d=noiseBuf.getChannelData(0);
      for(let i=0;i<d.length;i++) d[i]=Math.random()*2-1;
    }
    return noiseBuf;
  }
  function env(g,t,a,dur,v){
    g.gain.setValueAtTime(0.0001,t);
    g.gain.linearRampToValueAtTime(v,t+a);
    g.gain.exponentialRampToValueAtTime(0.0001,t+Math.max(a+0.02,dur));
  }
  function tone(f,dur,o){
    o=o||{};
    const t=ctx.currentTime+(o.at||0),os=ctx.createOscillator(),g=ctx.createGain();
    os.type=o.type||'sine';os.frequency.setValueAtTime(f,t);
    if(o.to) os.frequency.exponentialRampToValueAtTime(o.to,t+dur);
    env(g,t,o.a||0.012,dur,o.v||0.15);
    os.connect(g);g.connect(master);os.start(t);os.stop(t+dur+0.05);
  }
  function nz(dur,o){
    o=o||{};
    const t=ctx.currentTime+(o.at||0),s=ctx.createBufferSource(),f=ctx.createBiquadFilter(),g=ctx.createGain();
    s.buffer=noise();s.loop=true;
    f.type=o.type||'bandpass';f.frequency.setValueAtTime(o.f||1000,t);f.Q.value=o.q||0.9;
    if(o.to) f.frequency.exponentialRampToValueAtTime(o.to,t+dur);
    env(g,t,o.a||0.01,dur,o.v||0.12);
    s.connect(f);f.connect(g);g.connect(master);s.start(t);s.stop(t+dur+0.05);
  }
  function bed(name,build){
    stopBeds();
    const g=ctx.createGain(),t=ctx.currentTime;
    g.gain.setValueAtTime(0.0001,t);g.gain.linearRampToValueAtTime(1,t+0.8);
    g.connect(master);
    const nodes=build(g);
    const b={g:g,nodes:nodes,name:name};
    beds.push(b);
    b.timer=setTimeout(function(){ stopBed(b); },9000);
  }
  function stopBed(b){
    clearTimeout(b.timer);
    try{
      const t=ctx.currentTime;
      b.g.gain.cancelScheduledValues(t);b.g.gain.setValueAtTime(Math.max(b.g.gain.value,0.0001),t);
      b.g.gain.linearRampToValueAtTime(0.0001,t+0.4);
      b.nodes.forEach(function(n){ try{ n.stop(t+0.45); }catch(e){} });
    }catch(e){}
    const i=beds.indexOf(b);if(i>=0) beds.splice(i,1);
  }
  function stopBeds(){ beds.slice().forEach(stopBed); }
  function osc(type,f,g,v){
    const o=ctx.createOscillator(),vg=ctx.createGain();
    o.type=type;o.frequency.value=f;vg.gain.value=v;o.connect(vg);vg.connect(g);o.start();return o;
  }

  const N={g4:392,a4:440,f4:349,e4:330,b4:494,d5:587,g3:196};
  const CUE={
    tap:function(){ tone(440,0.09,{v:0.1});tone(660,0.07,{v:0.06,at:0.03}); },
    page:function(){ nz(0.35,{type:'highpass',f:2600,v:0.05,a:0.08});tone(330,0.5,{v:0.04,a:0.1}); },
    sip:function(){ nz(0.28,{type:'lowpass',f:500,to:900,v:0.12,a:0.06});tone(190,0.14,{to:110,v:0.08,at:0.22}); },
    glass:function(){ tone(1560,0.5,{v:0.06});tone(2340,0.3,{v:0.03}); },
    pour:function(){ nz(1.0,{f:900,to:1600,q:0.7,v:0.09,a:0.15}); },
    rattle:function(){ [0,0.09,0.17,0.3,0.38,0.5].forEach(function(a){ nz(0.05,{f:2800+a*900,q:2,v:0.07,at:a}); }); },
    lid:function(){ nz(0.05,{f:1800,q:1.5,v:0.12});tone(220,0.09,{v:0.07}); },
    scale:function(){ nz(0.04,{f:1600,v:0.1});tone(300,0.28,{to:200,v:0.06,at:0.04});tone(250,0.2,{to:210,v:0.04,at:0.3}); },
    chop:function(){ [0,0.18,0.33].forEach(function(a){ tone(160,0.09,{to:90,v:0.12,at:a});nz(0.05,{f:900,v:0.07,at:a}); }); },
    sizzle:function(){ nz(1.2,{type:'highpass',f:4200,v:0.05,a:0.2}); },
    engine:function(){ bed('engine',function(g){ const a=osc('sawtooth',52,g,0.05),b=osc('sawtooth',78,g,0.025),l=ctx.createBiquadFilter();l.type='lowpass';l.frequency.value=220; return [a,b]; }); },
    coins:function(){ [0,0.07,0.15].forEach(function(a,i){ tone(i%2?3200:2400,0.14,{type:'triangle',v:0.06,at:a}); }); },
    door:function(){ tone(110,0.26,{to:70,v:0.12});nz(0.2,{type:'lowpass',f:400,v:0.1}); },
    hum:function(){ bed('hum',function(g){ return [osc('sine',100,g,0.05),osc('sine',100.8,g,0.04),osc('sine',200,g,0.015)]; }); },
    chime:function(){ tone(880,0.9,{v:0.08,a:0.02});tone(1318,0.9,{v:0.06,at:0.35,a:0.02}); },
    tick:function(){ nz(0.03,{type:'highpass',f:3000,v:0.1});tone(1200,0.03,{v:0.05}); },
    pencil:function(){ [0,0.14,0.26].forEach(function(a){ nz(0.1,{f:4500,to:5600,q:1.2,v:0.05,at:a}); }); },
    bell:function(){ tone(1040,1.0,{v:0.09,a:0.01});tone(1560,0.8,{v:0.04}); },
    step:function(){ [0,0.32].forEach(function(a){ tone(110,0.13,{to:60,v:0.12,at:a});nz(0.1,{type:'lowpass',f:300,v:0.08,at:a}); }); },
    sigh:function(){ nz(1.2,{f:900,to:400,q:0.6,v:0.06,a:0.4}); },
    birds:function(){ [[0,3100,4100],[0.22,3600,3000],[0.5,2900,4200],[0.78,3800,3300]].forEach(function(c){ tone(c[1],0.1,{to:c[2],v:0.04,at:c[0]}); }); },
    buzz:function(){ tone(140,0.14,{type:'triangle',v:0.07});tone(140,0.14,{type:'triangle',v:0.07,at:0.22}); },
    water:function(){ nz(0.9,{f:700,to:1400,q:0.8,v:0.08,a:0.12});tone(900,0.08,{to:1300,v:0.03,at:0.5});tone(1100,0.07,{to:1500,v:0.03,at:0.7}); },
    hold:function(){ tone(220,1.2,{to:330,v:0.07,a:0.5}); },
    motifthin:function(){ [N.g4,N.a4,N.f4,N.e4].forEach(function(f,i){ tone(f,0.45,{v:0.05,a:0.03,at:i*0.28}); }); },
    motiffull:function(){
      [N.g4,N.b4,N.d5].forEach(function(f,i){ tone(f,0.5,{v:0.06,a:0.03,at:i*0.25});tone(f/2,0.5,{type:'triangle',v:0.03,at:i*0.25}); });
      [N.g4,N.b4,N.d5].forEach(function(f){ tone(f,0.7,{v:0.04,a:0.05,at:0.75}); });tone(N.g3,0.7,{type:'triangle',v:0.04,at:0.75});
    }
  };
  const NAMES=Object.keys(CUE);

  function cue(name){
    if(!started||muted||CUE[name]===undefined) return;
    log.push(name);
    if(!ctx) return;
    try{ CUE[name](); }catch(e){}
  }
  function setMuted(b){ muted=!!b; if(muted&&ctx) stopBeds(); }

  root.KASAMA_AUDIO={start:start,cue:cue,setMuted:setMuted,muted:function(){ return muted; },stopBeds:function(){ if(ctx) stopBeds(); },played:function(){ return log.slice(); },names:NAMES};
})(typeof window!=='undefined'?window:globalThis);
