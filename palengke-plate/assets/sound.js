/* Palengke Plate sound effects: synthesized with Web Audio only (no files, no network). Off by default like Dry Weight Detective;
   the AudioContext is created lazily on the first play, which only ever happens from a user gesture. Every call is wrapped so a
   missing or blocked Web Audio never breaks play. */
window.PP_SOUND=(function(){
  'use strict';
  const KEY='pp-sound-v1';
  let enabled=false,ctx=null,master=null,noiseBuf=null;
  try{enabled=localStorage.getItem(KEY)==='on';}catch(e){}
  function ensure(){
    if(!enabled)return false;
    try{
      const A=window.AudioContext||window.webkitAudioContext;if(!A)return false;
      if(!ctx){ctx=new A();master=ctx.createGain();master.gain.value=.15;master.connect(ctx.destination);}
      if(ctx.state==='suspended'&&ctx.resume){const p=ctx.resume();if(p&&p.catch)p.catch(function(){});}
      return true;
    }catch(e){return false;}
  }
  // One soft voice: quick attack, exponential decay, optional pitch glide.
  function tone(t,freq,dur,vol,type,to){
    const o=ctx.createOscillator(),g=ctx.createGain();
    o.type=type||'sine';o.frequency.setValueAtTime(freq,t);
    if(to)o.frequency.exponentialRampToValueAtTime(to,t+dur);
    g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(vol,t+.008);g.gain.exponentialRampToValueAtTime(.0001,t+dur);
    o.connect(g);g.connect(master);o.start(t);o.stop(t+dur+.02);
  }
  // A short burst of filtered noise (water, paper).
  function noise(t,dur,vol,type,freq,q){
    if(!noiseBuf){const n=Math.floor(ctx.sampleRate?ctx.sampleRate*.25:11025),b=ctx.createBuffer(1,n,ctx.sampleRate||44100),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=Math.random()*2-1;noiseBuf=b;}
    const s=ctx.createBufferSource(),f=ctx.createBiquadFilter(),g=ctx.createGain();
    s.buffer=noiseBuf;f.type=type;f.frequency.value=freq;f.Q.value=q||1;
    g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(vol,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+dur);
    s.connect(f);f.connect(g);g.connect(master);s.start(t);s.stop(t+dur+.02);
  }
  const FX={
    add:function(t){tone(t,660,.14,.5,'triangle');tone(t,1320,.07,.12,'sine');},
    remove:function(t){tone(t,330,.15,.5,'triangle',250);},
    prep:function(t){noise(t,.16,.5,'bandpass',1800,1.2);tone(t,1200,.1,.12,'sine',800);},
    flip:function(t){noise(t,.04,.5,'highpass',3500,.7);noise(t+.07,.04,.4,'highpass',3000,.7);},
    amber:function(t){tone(t,523,.3,.45,'sine');},
    red:function(t){tone(t,392,.16,.5,'sine');tone(t+.14,294,.22,.5,'sine');},
    tab:function(t){tone(t,880,.03,.14,'sine');},
    serve:function(t){[392,494,587,784].forEach(function(f,i){tone(t+i*.1,f,i===3?.5:.16,.4,'triangle');});},
    star:function(t){tone(t,1047,.35,.4,'sine');tone(t,2093,.2,.1,'sine');},
    zero:function(t){tone(t,349,.38,.35,'sine',330);}
  };
  function play(name){
    try{if(!enabled||!FX[name]||!ensure())return;FX[name](ctx.currentTime);}catch(e){}
  }
  function setEnabled(on){
    enabled=!!on;
    try{localStorage.setItem(KEY,enabled?'on':'off');}catch(e){}
    if(enabled)ensure();
  }
  return {play:play,setEnabled:setEnabled,isEnabled:function(){return enabled;}};
})();
