const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
function run({reduced=false,shade='',sample=true,content=false}={}) {
 const raf=new Map(),media={},observers=[],elements=[]; let id=0;
 class El {
  constructor(){this.children=[];this.events={};this.attrs={};this.style={removeProperty(k){delete this[k]}};this.dataset={};this.classList={values:new Set(),add(x){this.values.add(x)},toggle(x,b){b?this.values.add(x):this.values.delete(x)}};elements.push(this)}
  append(e){this.children.push(e)} prepend(e){this.children.unshift(e)} setAttribute(k,v){this.attrs[k]=v} getAttribute(k){return this.attrs[k]} click(){this.events.click?.()}
  addEventListener(k,f){this.events[k]=f} getBoundingClientRect(){return {width:400,height:300,left:0,top:0}}
  getContext(){return {setTransform(){},clearRect(){},drawImage:(...args)=>{(this.draws ||= []).push(args)},createRadialGradient:()=>({addColorStop:(...args)=>{(this.stops ||= []).push(args)}}),fillRect(){},getImageData(){return {data:new Uint8Array(72*48*4).fill(255)}},beginPath(){},arc(){},fill(){}}}
 }
 const hero=new El(),visual=new El(),img=new El(); img.complete=true;img.naturalWidth=1200;img.currentSrc='/images/editorial.webp';
 hero.querySelector=s=>s.startsWith('.bkf')?null:visual;
 const controls=content?[new El(),new El(),new El()]:[];
 controls.forEach(e=>{e.setAttribute('aria-pressed','false');e.clicks=0});
 controls.forEach((e,i)=>e.events.click=()=>{e.clicks++;const next=e.getAttribute('aria-pressed')!=='true';(i<2?controls.slice(0,2):[e]).forEach(b=>b.setAttribute('aria-pressed',String(next)))});
 hero.querySelectorAll=()=>controls;visual.querySelector=()=>sample?img:null;
 const html=new El();html.dataset.shade=shade;
 const doc={head:new El(),documentElement:html,hidden:false,readyState:'complete',events:{},querySelector:s=>s==='.gl-hero'?hero:null,createElement:()=>new El(),addEventListener(k,f){this.events[k]=f}};
 const context={document:doc,window:{addEventListener(){}},navigator:{connection:{}},devicePixelRatio:3,matchMedia(q){return media[q]={matches:q.includes('reduced')?reduced:true,addEventListener(k,f){this.change=f}}},requestAnimationFrame:f=>{raf.set(++id,f);return id},cancelAnimationFrame:i=>raf.delete(i),ResizeObserver:class{constructor(f){this.f=f}observe(){this.f()}},MutationObserver:class{constructor(f){observers.push(f)}observe(){}},IntersectionObserver:class{constructor(f){this.f=f}observe(){this.f([{isIntersecting:true}])}},Math,queueMicrotask:f=>f()};
 vm.runInNewContext(fs.readFileSync('assets/rcm-hero-effects.js','utf8'),context);
 const button=hero.children.find(e=>e.className==='rcm-fx-toggle');
 function tick(t=16){const jobs=[...raf.values()];raf.clear();jobs.forEach(f=>f(t))}
 return {hero,visual,img,button,doc,raf,media,observers,tick,controls};
}
let a=run();assert.equal(a.button.textContent,'Pause animation');
a.tick();const matrix=a.hero.children.find(e=>e.className==='rcm-fx-matrix');assert.ok(matrix.draws.length>0,'matrix appears without hover');
const initialDraws=matrix.draws.length;a.tick(60);assert.ok(matrix.draws.length>initialDraws,'matrix animates independently');
a.visual.events.pointerenter();a.tick();assert.ok(+a.img.style.opacity<1,'hover converts artwork');assert.ok(a.raf.size>0);
const particleCanvas=a.visual.children.find(e=>e.className==='rcm-fx-particles');
assert.ok(particleCanvas.draws.every(args=>args[3]<=6.6),'smaller particle footprint');
assert.deepEqual(particleCanvas.draws[0][0].stops.map(s=>s[0]),[0,.18,1],'smooth radial core and edge');
a.button.events.click();assert.equal(a.raf.size,0);assert.equal(a.img.style.opacity,undefined);assert.equal(a.button.attrs['aria-pressed'],'true');
a.button.events.click();a.tick();assert.ok(a.raf.size>0);
a.visual.events.pointerleave();for(let i=0;i<100;i++)a.tick(32+i*16);assert.equal(a.raf.size,1,'ambient matrix keeps running after hover ends');assert.equal(a.img.style.opacity,undefined);
a.visual.events.pointerenter();a.tick();a.doc.hidden=true;a.doc.events.visibilitychange();assert.equal(a.raf.size,0);assert.equal(a.img.style.opacity,undefined);
for(const opts of [{reduced:true},{shade:'epaper'},{shade:'dim'}]){a=run(opts);a.visual.events.pointerenter();a.tick();assert.equal(a.raf.size,0);assert.ok(a.button.hidden);assert.equal(a.img.style.opacity,undefined)}
a=run({sample:false});a.visual.events.pointerenter();a.tick();assert.equal(a.img.style.opacity,undefined,'halo preserves information panels');
console.log('PASS hover/reform, pause/resume, hidden tab, reduced motion, Dim/E-paper, halo fallback');
// A mirrored pair and an independent content controller all follow one master.
a=run({content:true});assert(a.controls.every(e=>'data-rcm-secondary-pause' in e.attrs));
a.button.events.click();assert(a.controls.every(e=>e.getAttribute('aria-pressed')==='true'));
assert.deepEqual(a.controls.map(e=>e.clicks),[1,0,1]);
a.button.events.click();assert(a.controls.every(e=>e.getAttribute('aria-pressed')==='false'));
assert.deepEqual(a.controls.map(e=>e.clicks),[2,0,2]);
console.log('PASS master controls independent and mirrored content without double toggling');
// Calculo must fetch current effect assets online and keep a saved offline fallback.
(async()=>{
 const listeners={};let offline=false;
 const cached=new Response('saved effects');
 const scope={self:{location:{origin:'https://renalcarematters.com'},addEventListener:(name,fn)=>{listeners[name]=fn}},URL,Response,setTimeout,
  fetch:async()=>{if(offline)throw new Error('offline');return new Response('current effects')},
  caches:{match:async()=>cached.clone(),open:async()=>({put:async()=>{}})}};
 vm.runInNewContext(fs.readFileSync('guides/calc-sw.js','utf8'),scope);
 for(const name of ['calc-landing.js','rcm-hero-effects.js','rcm-hero-effects.css']){
  let response;const event={request:new Request('https://renalcarematters.com/assets/'+name+'?v=3'),waitUntil:()=>{},respondWith:p=>{response=p}};
  offline=false;listeners.fetch(event);assert.equal(await (await response).text(),'current effects');
  offline=true;listeners.fetch(event);assert.equal(await (await response).text(),'saved effects');
 }
 console.log('PASS current hero assets online; saved fallback offline');
})().catch(error=>{console.error(error);process.exitCode=1});
