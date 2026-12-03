/* Time-based playback. Own the scroll clock rather than stacking native smooth-scroll requests. */
(function(scope){
'use strict';
function readingDuration(text,wpm=200,study=4000){
 const words=String(text||'').trim().split(/\s+/).filter(Boolean).length;
 const pace=Math.max(100,Math.min(300,Number(wpm)||200));
 return Math.max(8000,Math.ceil(words/pace*60000)+study);
}
function createPlayer(options){
 const request=options.requestFrame||requestAnimationFrame,cancel=options.cancelFrame||cancelAnimationFrame;
 const readY=options.readY||(()=>window.scrollY),writeY=options.writeY||(y=>window.scrollTo({top:y,left:0,behavior:'auto'}));
 const reduced=options.reduced||(()=>false),onState=options.onState||(()=>{}),onFrame=options.onFrame||(()=>{});
 let stops=[],index=0,phase='idle',state='idle',frame=0,origin=0,from=0,duration=0,lastTime=0,hold=0,holdLimit=7000,currentSpeed=1;
 const ease=t=>t*t*t*(t*(t*6-15)+10); // zero velocity and acceleration at both ends
 const target=()=>Math.max(0,Number(stops[index].y())||0);
 function emit(){onState({state,index,stop:stops[index]||null,phase});}
 function beginTravel(time){
  from=readY();origin=time;lastTime=time;phase='travel';
  currentSpeed=Math.max(.5,Math.min(3,Number(options.getSpeed?.())||1));
  duration=reduced()?0:Math.max(1400,Math.min(5200,Math.abs(target()-from)*2.2))/currentSpeed;
  emit();
 }
 function tick(time){
  frame=0;if(state!=='playing')return;
  const dt=lastTime?Math.max(0,Math.min(64,time-lastTime)):16.67;lastTime=time;
  if(phase==='travel'){
   const t=duration===0?1:Math.max(0,Math.min(1,(time-origin)/duration));
   writeY(from+(target()-from)*ease(t));
   onFrame({stop:stops[index],index,phase,progress:t,dt,time});
   if(t>=1){phase='hold';hold=0;holdLimit=typeof stops[index].dwell==='function'?stops[index].dwell():stops[index].dwell;holdLimit=Number(holdLimit)||7000;emit();}
  }else if(phase==='hold'){
   hold+=dt;
   // Stable absolute coordinates also follow viewport changes without subpixel scrollBy loss.
   writeY(target());onFrame({stop:stops[index],index,phase,progress:1,dt,time});
   if(hold>=holdLimit){
    if(index+1>=stops.length){state='finished';phase='idle';emit();return;}
    index++;beginTravel(time);
   }
  }
  frame=request(tick);
 }
 function refreshTiming(){
  const nextSpeed=Math.max(.5,Math.min(3,Number(options.getSpeed?.())||1));
  if(state==='playing'&&phase==='travel'){
   const now=options.now?options.now():performance.now(),ratio=currentSpeed/nextSpeed;
   origin=now-(now-origin)*ratio;duration*=ratio;
  }else if(state==='playing'&&phase==='hold'){
   const limit=Number(typeof stops[index].dwell==='function'?stops[index].dwell():stops[index].dwell)||7000;
   hold*=limit/holdLimit;holdLimit=limit;
  }
  currentSpeed=nextSpeed;
 }
 function pause(){if(state!=='playing')return;state='paused';cancel(frame);frame=0;emit();}
 function start(nextStops){
  cancel(frame);stops=nextStops||options.getStops();index=0;
  if(!stops.length){state='idle';phase='idle';emit();return;}
  state='playing';beginTravel(options.now?options.now():performance.now());frame=request(tick);
 }
 function stop(){cancel(frame);frame=0;state='idle';phase='idle';emit();}
 return {start,pause,stop,refreshTiming,getState:()=>state};
}
if(typeof module!=='undefined'&&module.exports)module.exports={createPlayer,readingDuration};else scope.KidneyJourneyPlayback={createPlayer,readingDuration};
})(typeof window!=='undefined'?window:this);
