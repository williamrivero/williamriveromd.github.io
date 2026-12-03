/* Time-based playback. Own the scroll clock rather than stacking native smooth-scroll requests. */
(function(scope){
'use strict';
function createPlayer(options){
 const request=options.requestFrame||requestAnimationFrame,cancel=options.cancelFrame||cancelAnimationFrame;
 const readY=options.readY||(()=>window.scrollY),writeY=options.writeY||(y=>window.scrollTo({top:y,left:0,behavior:'auto'}));
 const reduced=options.reduced||(()=>false),onState=options.onState||(()=>{}),onFrame=options.onFrame||(()=>{});
 let stops=[],index=0,phase='idle',state='idle',frame=0,origin=0,from=0,duration=0,lastTime=0,hold=0;
 const ease=t=>t*t*t*(t*(t*6-15)+10); // zero velocity and acceleration at both ends
 const target=()=>Math.max(0,Number(stops[index].y())||0);
 function emit(){onState({state,index,stop:stops[index]||null,phase});}
 function beginTravel(time){
  from=readY();origin=time;lastTime=time;phase='travel';
  duration=reduced()?0:Math.max(1400,Math.min(5200,Math.abs(target()-from)*2.2));
  emit();
 }
 function tick(time){
  frame=0;if(state!=='playing')return;
  const dt=lastTime?Math.max(0,Math.min(64,time-lastTime)):16.67;lastTime=time;
  if(phase==='travel'){
   const t=duration===0?1:Math.max(0,Math.min(1,(time-origin)/duration));
   writeY(from+(target()-from)*ease(t));
   onFrame({stop:stops[index],index,phase,progress:t,dt,time});
   if(t>=1){phase='hold';hold=0;emit();}
  }else if(phase==='hold'){
   hold+=dt;
   // Stable absolute coordinates also follow viewport changes without subpixel scrollBy loss.
   writeY(target());onFrame({stop:stops[index],index,phase,progress:1,dt,time});
   if(hold>=(stops[index].dwell||7000)){
    if(index+1>=stops.length){state='finished';phase='idle';emit();return;}
    index++;beginTravel(time);
   }
  }
  frame=request(tick);
 }
 function pause(){if(state!=='playing')return;state='paused';cancel(frame);frame=0;emit();}
 function start(nextStops){
  cancel(frame);stops=nextStops||options.getStops();index=0;
  if(!stops.length){state='idle';phase='idle';emit();return;}
  state='playing';beginTravel(options.now?options.now():performance.now());frame=request(tick);
 }
 function stop(){cancel(frame);frame=0;state='idle';phase='idle';emit();}
 return {start,pause,stop,getState:()=>state};
}
if(typeof module!=='undefined'&&module.exports)module.exports={createPlayer};else scope.KidneyJourneyPlayback={createPlayer};
})(typeof window!=='undefined'?window:this);
