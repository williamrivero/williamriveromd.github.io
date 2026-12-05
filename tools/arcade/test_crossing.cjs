const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
let now=1000,frame;const elements={},events={},storage={};
function el(){return{innerHTML:'',textContent:'',hidden:false,value:'standard',dataset:{},focus(){},matches(){return false},addEventListener(){},setAttribute(){},append(e){this.next=e},querySelector(){return el()},getContext(){return new Proxy({},{get:(_,k)=>k==='createLinearGradient'?()=>({addColorStop(){}}):()=>{}})}}}
const choices=[0,1,2].map(n=>Object.assign(el(),{dataset:{a:String(n)}}));
const document={hidden:false,getElementById:id=>elements[id]??=el(),querySelectorAll:s=>s==='[data-a]'?choices:[],addEventListener:(k,f)=>events[k]=f,createElement:el};
const tones=[];let audioInstances=0;
class AudioContext{constructor(){audioInstances++;this.state='running';this.currentTime=0;this.destination={}}createOscillator(){const tone={frequency:{setValueAtTime(f){tone.hz=f},exponentialRampToValueAtTime(f){tone.endHz=f}},connect(){},disconnect(){},start(){tones.push(tone)},stop(){tone.stopped=true}};return tone}createGain(){return{gain:{setValueAtTime(){},exponentialRampToValueAtTime(){}},connect(){},disconnect(){}}}}
const sandbox={document,window:{AudioContext},performance:{now:()=>now},localStorage:{getItem:k=>storage[k],setItem:(k,v)=>storage[k]=v},requestAnimationFrame:f=>{if(f.name==='frame')frame=f},console};
vm.createContext(sandbox);vm.runInContext(fs.readFileSync('nephron-crossing/game.js','utf8'),sandbox);
assert.equal(audioInstances,0,'no audio before a gesture');
elements.start.onclick();
function key(k){now+=150;events.keydown({target:el(),key:k,preventDefault(){}})}
key('ArrowUp');assert.equal(elements.score.textContent,5);
elements.pause.onclick();key('ArrowUp');assert.equal(elements.score.textContent,5,'pause blocks moves');elements.resume.onclick();
for(let s=0;s<5;s++){
 for(let j=s===0?1:0;j<10;j++)key('ArrowUp');
 assert(elements.panel.innerHTML.includes('SAFE BANK'));
 const correct=[0,1,2,0,1][s];choices[(correct+1)%3].onclick();assert(elements.feedback.textContent.startsWith('Try again.'));
 choices[correct].onclick();elements.panel.next.onclick();
}
assert(elements.panel.innerHTML.includes('JOURNEY COMPLETE'));assert.equal(storage['rcm-crossing-best'],375);
elements.again.onclick();assert.equal(elements.score.textContent,0);assert.equal(elements.lives.textContent,'♥ ♥ ♥ ');
// Run real frame updates on a traffic lane until all lives are lost.
for(let n=0;n<20000&&!elements.panel.innerHTML.includes('Journey paused.');n++){if(n%600===0)key('ArrowUp');now+=40;frame(now)}
assert(elements.panel.innerHTML.includes('Journey paused.'),'collisions end the run');
console.log('PASS: movement, pause, all five gates, wrong-answer feedback, completion, best score, restart, collision/game-over');

(async()=>{
 await Promise.resolve();
 assert(tones.some(t=>t.endHz===820),'bubbly hop pitch sweep');
 assert(tones.some(t=>t.hz===1047),'correct answer / victory chime');
 assert(tones.some(t=>t.hz===247),'wrong-answer cue');
 assert(tones.some(t=>t.endHz===55),'collision pitch fall');
 assert(tones.some(t=>t.hz===196),'game-over cue');
 elements.sound.onclick();const muted=tones.length;
 elements.again.onclick();key('ArrowUp');await Promise.resolve();assert.equal(tones.length,muted,'mute blocks all effects');assert.equal(storage['rcm-crossing-sound'],'off');assert(tones.every(t=>t.stopped),'mute stops active voices');
 elements.sound.onclick();await Promise.resolve();assert(tones.length>muted,'unmute plays confirmation');assert.equal(storage['rcm-crossing-sound'],'on');
 document.hidden=true;const before=tones.length;elements.pause.onclick();await Promise.resolve();assert.equal(tones.length,before,'background is silent');
 console.log('PASS: gesture-only audio, distinct cues, instant mute, persisted preference, unmute and background silence');
})().catch(e=>{console.error(e);process.exitCode=1});
