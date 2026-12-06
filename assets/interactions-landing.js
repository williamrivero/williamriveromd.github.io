/* Progressive enhancement: links, source totals and the first task work without JS. */
(function(){
'use strict';
const root=document.getElementById('rcm-drugs-landing');if(!root)return;
const tasks=JSON.parse(document.getElementById('dl-data').textContent);
const q=s=>root.querySelector(s), panels=[...root.querySelectorAll('[data-preview]')], tiles=[...root.querySelectorAll('[data-tile]')];
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
let index=0,paused=false,hover=false,focused=false,visible=true,elapsed=0,last=0,raf=0,counts=[];
const still=()=>reduced.matches||['epaper','dim'].includes(document.documentElement.dataset.shade)||navigator.connection?.saveData||document.documentElement.dataset.motion==='off';
const stopped=()=>paused||hover||focused||document.hidden||!visible||still();
function finishCounts(){counts.forEach(c=>c.el.textContent=c.total.toLocaleString('en-US'));counts=[];}
function paint(manual){
finishCounts();const t=tasks[index];q('#dl-task').textContent=t.name;q('#dl-caption').textContent=t.caption;q('#dl-position').textContent=(index+1)+' / '+tasks.length;
q('#dl-action').textContent=t.action;q('#dl-action').setAttribute('href',t.href);
panels.forEach((p,i)=>p.hidden=i!==index);
tiles.forEach(tile=>{const active=tile.dataset.tile===t.tile;tile.classList.toggle('is-active',active);if(active&&!stopped()){const el=tile.querySelector('[data-total]'),total=Number(el.dataset.total);el.textContent='0';counts.push({el,total,start:performance.now()});}});
if(manual)q('#dl-status').textContent=t.name+'. '+t.caption;
elapsed=0;q('.dl-progress span').style.transform='scaleX(0)';
}
function tick(now){raf=0;if(stopped()){last=0;finishCounts();return;}if(last)elapsed+=Math.min(now-last,100);last=now;
counts=counts.filter(c=>{const p=Math.min(1,(now-c.start)/850);c.el.textContent=Math.round(c.total*(1-Math.pow(1-p,3))).toLocaleString('en-US');return p<1;});
if(elapsed>=6500){index=(index+1)%tasks.length;paint(false);}q('.dl-progress span').style.transform='scaleX('+elapsed/6500+')';raf=requestAnimationFrame(tick);
}
function sync(){q('#dl-pause').textContent=paused?'Resume motion':still()?'Motion off':'Pause motion';q('#dl-pause').setAttribute('aria-pressed',String(paused));q('#dl-pause').disabled=still();if(stopped()){if(raf)cancelAnimationFrame(raf);raf=0;last=0;finishCounts();}else if(!raf)raf=requestAnimationFrame(tick);}
function step(n){index=(index+n+tasks.length)%tasks.length;paint(true);sync();}
q('.dl-controls').hidden=false;q('#dl-prev').addEventListener('click',()=>step(-1));q('#dl-next').addEventListener('click',()=>step(1));q('#dl-pause').addEventListener('click',()=>{paused=!paused;sync();});
q('.dl-explorer').addEventListener('keydown',e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();step(e.key==='ArrowDown'?1:-1);}});
root.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'){hover=true;sync();}});root.addEventListener('pointerleave',()=>{hover=false;sync();});
root.addEventListener('focusin',()=>{focused=true;sync();});root.addEventListener('focusout',()=>setTimeout(()=>{focused=root.contains(document.activeElement);sync();},0));
document.addEventListener('visibilitychange',sync);reduced.addEventListener('change',sync);
new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade','data-theme','data-motion']});
new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();},{threshold:.05}).observe(q('.dl-hero'));
document.querySelectorAll('a[href="#dd-ix"],a[href="#dd-ix-kf"],a[href="#dd-ix-ta"]').forEach(a=>a.addEventListener('click',()=>{
const target=document.querySelector(a.getAttribute('href')==='#dd-ix'?'#dd-ix-q':a.getAttribute('href'));
if(target){const details=target.closest('details');if(details)details.open=true;setTimeout(()=>target.focus({preventScroll:true}),0);}
}));
// The rotating action changes its destination; delegate to its current href.
q('#dl-action').addEventListener('click',()=>{const href=q('#dl-action').getAttribute('href');const target=document.querySelector(href==='#dd-ix'?'#dd-ix-q':href);if(target){const details=target.closest('details');if(details)details.open=true;setTimeout(()=>target.focus({preventScroll:true}),0);}});
paint(false);sync();
})();

/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=5-scheduler";s.dataset.rcmHeroEffects="";document.head.append(s);})();
