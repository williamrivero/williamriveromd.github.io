'use strict';
// Short, locally synthesized effects; no downloads or autoplay.
window.StoneAudio=(()=>{
  const patterns={
    start:[[392,0,.09],[523,.10,.09],[784,.21,.18]],
    water:[[880,0,.045],[1175,.035,.055]],
    shield:[[523,0,.1],[659,.09,.1],[784,.18,.1],[1047,.27,.18]],
    repel:[[330,0,.06],[660,.06,.07],[990,.13,.10]],
    hit:[[180,0,.12],[120,.10,.18]],
    checkpoint:[[523,0,.12],[698,.14,.18]],
    correct:[[659,0,.10],[784,.10,.10],[1047,.21,.18]],
    learn:[[392,0,.10],[440,.13,.15]],
    win:[[523,0,.12],[659,.13,.12],[784,.26,.12],[1047,.40,.30]],
    over:[[392,0,.15],[330,.17,.15],[262,.34,.28]]
  };
  let enabled=false,context=null,master=null;
  const voices=new Set();
  try{enabled=localStorage.getItem('rcm-stone-run-sound')==='on'}catch{}
  const button=document.querySelector('#sound');
  function render(){button.textContent='Sound: '+(enabled?'on':'off');button.setAttribute('aria-pressed',String(enabled))}
  function stop(){for(const voice of voices){try{voice.stop()}catch{}}voices.clear()}
  async function unlock(){
    if(!enabled)return;
    try{
      const Audio=window.AudioContext||window.webkitAudioContext;
      if(!Audio)return;
      if(!context){context=new Audio();master=context.createGain();master.gain.value=.12;master.connect(context.destination)}
      if(context.state==='suspended')await context.resume();
    }catch{/* Unavailable audio must never interrupt a run. */}
  }
  function play(name){
    if(!enabled||!context||context.state!=='running'||document.hidden)return;
    try{
      for(const [frequency,delay,duration] of patterns[name]||[]){
        const oscillator=context.createOscillator(),gain=context.createGain(),time=context.currentTime+delay;
        oscillator.type=name==='hit'?'triangle':'sine';
        oscillator.frequency.setValueAtTime(frequency,time);
        gain.gain.setValueAtTime(0,time);
        gain.gain.linearRampToValueAtTime(.65,time+.006);
        gain.gain.exponentialRampToValueAtTime(.001,time+duration);
        oscillator.connect(gain);gain.connect(master);voices.add(oscillator);
        oscillator.onended=()=>{voices.delete(oscillator);oscillator.disconnect();gain.disconnect()};
        oscillator.start(time);oscillator.stop(time+duration+.02);
      }
    }catch{/* Visual feedback remains available. */}
  }
  button.onclick=async()=>{enabled=!enabled;try{localStorage.setItem('rcm-stone-run-sound',enabled?'on':'off')}catch{}render();if(enabled){await unlock();play('water')}else stop()};
  document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
  render();return {unlock,play,stop};
})();
