const assert=require('node:assert/strict');
const {createPlayer}=require('../assets/kidney-journey-playback.js');
function clock(hz=60,reduced=false){
 let time=0,y=0,id=0;const queue=new Map(),writes=[],visited=[];
 const stops=[0,700,1400,2100,2800,3500,6000,9500].map((v,i)=>({label:'Section '+i,y:()=>v,dwell:80}));
 const player=createPlayer({getStops:()=>stops,readY:()=>y,writeY:v=>{y=Math.round(v);writes.push(y);},now:()=>time,reduced:()=>reduced,
 requestFrame:fn=>{queue.set(++id,fn);return id},cancelFrame:id=>queue.delete(id),onState:s=>{if(s.state==='playing'&&s.phase==='hold')visited.push(s.index);}});
 function step(){time+=1000/hz;const work=[...queue.values()];queue.clear();work.forEach(fn=>fn(time));}
 return {player,stops,queue,writes,visited,step,getY:()=>y};
}
for(const hz of [30,60,120]){
 const c=clock(hz);c.player.start();let frames=0;while(c.queue.size&&frames++<hz*70)c.step();
 assert.equal(c.player.getState(),'finished');assert.deepEqual(c.visited,[0,1,2,3,4,5,6,7]);
 assert.equal(c.getY(),9500,'playback must continue past development into all following sections');
 assert.equal(c.queue.size,0,'completion must stop the animation clock');
 assert.ok(c.writes.some(y=>y>0&&y<100),'absolute interpolation must accumulate movement despite integer scroll rounding');
}
{
 const c=clock();c.player.start(c.stops.slice(1));for(let i=0;i<60;i++)c.step();
 assert.ok(c.getY()>0,'Start must move without another user gesture');
 c.player.pause();const y=c.getY();for(let i=0;i<60;i++)c.step();assert.equal(c.getY(),y);assert.equal(c.queue.size,0);
 c.player.start(c.stops.slice(2));for(let i=0;i<200;i++)c.step();assert.ok(c.getY()>y);c.player.stop();assert.equal(c.queue.size,0);
}
{
 const c=clock(60,true);c.player.start();for(let i=0;i<1000&&c.queue.size;i++)c.step();assert.equal(c.getY(),9500);assert.equal(c.player.getState(),'finished');
}
{
 const fs=require('node:fs'),js=fs.readFileSync(require.resolve('../assets/kidney-journey.js'),'utf8'),css=fs.readFileSync(require.resolve('../assets/kidney-journey.css'),'utf8');
 assert.ok(!js.includes('scrollBy('),'do not reintroduce fractional relative scrolling');
 assert.match(css,/html\.journey-playing[^}]*scroll-behavior:auto!important/,'playback must override CSS smooth scrolling on Safari');
 assert.match(js,/querySelectorAll\('main details:not\(\.development-atlas\)'\)\.forEach\(details=>details.open=true\)/,'lesson details expand while the atlas remains optional');
 assert.ok(!js.includes("resize',()=>{if(playing)player.pause()"),'Safari browser-bar resize must not cancel playback');
 assert.ok(js.includes('reduced.addListener'),'older iPadOS needs MediaQueryList listener fallback');
}
console.log('Whole-tour playback, 30/60/120 Hz, rounded scrolling, pause/resume, reduced motion, expanded disclosures, and iPad safeguards passed.');
