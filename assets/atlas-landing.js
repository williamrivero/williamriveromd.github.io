/* Catalog-driven Atlas selector; native links and previews remain useful without JS. */
(() => {
  'use strict';
  const hero=document.querySelector('.at-hero');
  if(!hero)return;
  const data=JSON.parse(document.getElementById('at-categories').textContent);
  const get=id=>document.getElementById(id), tiles=[...document.querySelectorAll('.at-count')];
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  let printing=false;
  let index=0,paused=false,hover=false,focus=false,visible=true,timer=0,start=0,elapsed=0;
  const counts=new Map();
  const lowMotion=()=>printing||reduced.matches||['dim','epaper'].includes(document.documentElement.dataset.shade)||document.documentElement.dataset.motion==='off'||navigator.connection?.saveData;
  function stopCounts(){counts.forEach((frame,el)=>{cancelAnimationFrame(frame);el.textContent=el.dataset.total});counts.clear()}
  function count(tile){const el=tile.querySelector('strong'),total=+el.dataset.total;if(counts.has(el))cancelAnimationFrame(counts.get(el));if(lowMotion()||paused){el.textContent=total;return}let began;el.textContent='0';function step(t){began??=t;const p=Math.min(1,(t-began)/650);el.textContent=Math.round(total*(1-Math.pow(1-p,3)));if(p<1)counts.set(el,requestAnimationFrame(step));else counts.delete(el)}counts.set(el,requestAnimationFrame(step))}
  function render(manual=false){const c=data[index];get('at-category').textContent=c.title;get('at-description').textContent=c.description;if(get('at-image')){get('at-visual-category').textContent=c.title;get('at-image').src=c.image;get('at-image').alt=c.sample;document.querySelector('.at-visual-note').textContent=c.previewNote||'Section preview. Open an item for its labels, teaching points, sources and questions.';get('at-sample').textContent=c.sample;get('at-sample-link').href=c.sampleUrl;}get('at-selected').href=c.href;get('at-selected').textContent='Explore '+c.title.toLowerCase()+' →';tiles.forEach((t,i)=>t.classList.toggle('is-active',i===index));count(tiles[index]);elapsed=0;start=0;get('at-pause').textContent=paused?'Resume':'Pause';get('at-pause').setAttribute('aria-pressed',String(paused));if(manual)get('at-status').textContent=c.title+' selected.'}
  function active(){return !paused&&!hover&&!focus&&visible&&!document.hidden&&!lowMotion()}
  function tick(t){timer=0;if(!active())return;if(start)elapsed+=t-start;start=t;document.querySelector('.at-progress i').style.width=Math.min(100,elapsed/70)+'%';if(elapsed>=7000){index=(index+1)%data.length;render()}timer=requestAnimationFrame(tick)}
  function sync(){cancelAnimationFrame(timer);timer=0;start=0;if(lowMotion()||paused||document.hidden||!visible)stopCounts();if(active())timer=requestAnimationFrame(tick)}
  document.querySelector('.at-controls').hidden=false;
  for(const [id,delta] of [['at-prev',-1],['at-next',1]])get(id).addEventListener('click',()=>{index=(index+delta+data.length)%data.length;render(true)});
  get('at-pause').addEventListener('click',()=>{paused=!paused;get('at-pause').textContent=paused?'Resume':'Pause';get('at-pause').setAttribute('aria-pressed',String(paused));sync()});
  hero.addEventListener('mouseenter',()=>{hover=true;sync()});hero.addEventListener('mouseleave',()=>{hover=false;sync()});hero.addEventListener('focusin',()=>{focus=true;sync()});hero.addEventListener('focusout',()=>{queueMicrotask(()=>{focus=hero.contains(document.activeElement);sync()})});
  tiles.forEach((tile,i)=>{tile.addEventListener('mouseenter',()=>{hover=true;index=i;render();sync()});tile.addEventListener('mouseleave',()=>{hover=false;sync()});tile.addEventListener('focus',()=>{focus=true;index=i;render();sync()});tile.addEventListener('blur',()=>{focus=false;sync()})});
  document.addEventListener('visibilitychange',sync);reduced.addEventListener('change',sync);new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade','data-motion']});new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync()}).observe(hero);
  addEventListener('beforeprint',()=>{printing=true;sync()});addEventListener('afterprint',()=>{printing=false;sync()});
  // Use the viewers' existing controls, including when the same hash is opened twice.
  document.addEventListener('click',event=>{
    const link=event.target.closest('.at-hero a[href^="#"],.at-count[href^="#"],.at-scenarios a[href^="#"]');
    if(!link||event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
    const id=link.getAttribute('href').slice(1);
    const pick=[...document.querySelectorAll('.rx-pick,.va-pick,.m3-pick')].find(el=>el.dataset.id===id);
    if(!pick)return;
    event.preventDefault();
    document.querySelector('.rx-modes [data-m="explore"]')?.click();
    pick.click();
    const stage=document.querySelector('.rx-stage,.va-stage,.m3-stage');
    if(stage){stage.tabIndex=-1;stage.focus({preventScroll:true});stage.scrollIntoView({behavior:'auto',block:'start'})}
  });
  render();sync();
})();
/* The shared renderer uses a halo here: teaching images and labels stay intact. */
(()=>{if(document.querySelector('script[data-rcm-hero-effects]'))return;const s=document.createElement('script');s.src='/assets/rcm-hero-effects.js?v=6-atlas-sections';s.dataset.rcmHeroEffects='';document.head.append(s)})();
