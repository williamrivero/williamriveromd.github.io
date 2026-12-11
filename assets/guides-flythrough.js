(()=>{'use strict';const root=document.querySelector('.glf');if(!root)return;
const stage=root.querySelector('.glm-stage'),slides=[...stage.querySelectorAll('.glm-slide')],dots=[...root.querySelectorAll('.glm-dots span')],pause=root.querySelector('.glm-pause'),hero=root.closest('.gl-hero'),de=document.documentElement,reduce=matchMedia('(prefers-reduced-motion: reduce)');
let current=0,paused=false,hover=false,focused=false,visible=true,timer=0;
const low=()=>reduce.matches||['dim','epaper'].includes(de.dataset.shade)||de.dataset.motion==='off'||navigator.connection?.saveData;
const running=()=>!paused&&!hover&&!focused&&visible&&!document.hidden&&!low()&&!hero?.classList.contains('rcm-fx-still');
function schedule(){clearTimeout(timer);if(running())timer=setTimeout(()=>show(current+1),5200)}
function show(index,manual=false){current=(index+slides.length)%slides.length;root.classList.toggle('is-instant',manual||low());
slides.forEach((s,i)=>{let depth=(i-current+slides.length)%slides.length;let past=depth===slides.length-1;const active=depth===0;
s.classList.toggle('is-on',active);s.tabIndex=active?0:-1;s.setAttribute('aria-hidden',String(!active));s.style.pointerEvents=active?'auto':'none';
s.style.zIndex=String(active?5:past?6:Math.max(1,5-depth));
s.style.opacity=active?'1':depth<4?String(.85-depth*.16):'0';
s.style.transform=active?'translate3d(0,32px,0) rotateX(0deg)':past?'translate3d(0,300px,330px) rotateX(42deg)':`translate3d(${depth%2?22:-22}px,${-depth*100+15}px,${-depth*190}px) rotateX(56deg)`;
if(low()&&!active)s.style.opacity='0';});
dots.forEach((d,i)=>d.classList.toggle('is-on',i===current));const s=slides[current];root.querySelector('.glm-title').textContent=s.dataset.title;root.querySelector('.glm-go').href=s.getAttribute('href');
if(manual)root.querySelector('.glm-live').textContent=s.dataset.title;schedule();}
function sync(){root.classList.toggle('is-still',!!low());schedule()}
root.querySelector('.glm-next').onclick=()=>show(current+1,true);root.querySelector('.glm-prev').onclick=()=>show(current-1,true);
pause.onclick=()=>{paused=!paused;root.classList.toggle('is-paused',paused);pause.setAttribute('aria-pressed',String(paused));pause.querySelector('.glm-lbl').textContent=paused?'Play':'Pause';stage.querySelectorAll('.glm-slide').forEach(s=>s.getAnimations().forEach(a=>paused?a.pause():a.play()));schedule()};
stage.addEventListener('keydown',e=>{if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();show(current+(e.key==='ArrowRight'?1:-1),true);slides[current].focus()}});
root.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'){hover=true;schedule()}});root.addEventListener('pointerleave',()=>{hover=false;schedule()});root.addEventListener('focusin',()=>{focused=true;schedule()});root.addEventListener('focusout',()=>setTimeout(()=>{focused=root.contains(document.activeElement);schedule()},0));
document.addEventListener('gl-topic',e=>{const i=slides.findIndex(s=>s.dataset.glKey===e.detail);if(i>=0)show(i,true)});
document.addEventListener('visibilitychange',sync);reduce.addEventListener('change',()=>{show(current,true);sync()});new MutationObserver(sync).observe(de,{attributes:true,attributeFilter:['data-shade','data-motion']});if(hero)new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['class']});new IntersectionObserver(e=>{visible=e[0].isIntersecting;sync()},{threshold:.1}).observe(stage);show(0,true);sync();})();
