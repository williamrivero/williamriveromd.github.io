/* Presentation only: never changes ratings, form values or quote permission. */
(()=>{
  'use strict';
  const hero=document.querySelector('.rl-hero');if(!hero)return;
  const choices=[...hero.querySelectorAll('[data-review-choice]')],panels=[...hero.querySelectorAll('[data-review-panel]')];
  const captions=['Start with an overall rating. Every other question is optional.','Tell the site team what could work better. This field stays private.','Describe what helped you. Public comments appear only after review.'];
  const ctas=['Rate the site','Suggest an improvement','Share what helped'];
  const reduce=matchMedia('(prefers-reduced-motion: reduce)'),pause=hero.querySelector('#rl-pause');
  let active=0,paused=false,hover=false,focused=false,visible=true,timer;
  const lowMotion=()=>reduce.matches||document.documentElement.dataset.shade==='epaper';
  function sync(){clearInterval(timer);const stopped=paused||lowMotion();pause.textContent=stopped?'Resume motion':'Pause motion';pause.setAttribute('aria-pressed',String(stopped));pause.disabled=lowMotion();if(!stopped&&!hover&&!focused&&visible&&!document.hidden)timer=setInterval(()=>select((active+1)%choices.length,false),6000);}
  function select(n,announce){active=n;choices.forEach((a,i)=>{if(i===n)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')});panels.forEach((p,i)=>p.classList.toggle('is-active',i===n));hero.querySelector('#rl-caption').textContent=captions[n];const cta=hero.querySelector('#rl-cta');cta.textContent=ctas[n];cta.href=choices[n].getAttribute('href');hero.querySelector('.rl-progress i').style.width=((n+1)/choices.length*100)+'%';if(announce)hero.querySelector('#rl-status').textContent=choices[n].textContent;sync();}
  choices.forEach((a,i)=>{a.addEventListener('focus',()=>select(i,false));a.addEventListener('pointerenter',()=>select(i,false));a.addEventListener('click',()=>select(i,false));});
  hero.querySelector('#rl-prev').addEventListener('click',()=>select((active+2)%3,true));hero.querySelector('#rl-next').addEventListener('click',()=>select((active+1)%3,true));pause.addEventListener('click',()=>{paused=!paused;sync()});
  hero.addEventListener('pointerenter',()=>{hover=true;sync()});hero.addEventListener('pointerleave',()=>{hover=false;sync()});hero.addEventListener('focusin',()=>{focused=true;sync()});hero.addEventListener('focusout',()=>{setTimeout(()=>{focused=hero.contains(document.activeElement);sync()},0)});
  document.addEventListener('visibilitychange',sync);reduce.addEventListener('change',sync);new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade']});new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync()}).observe(hero);
  hero.querySelector('.rl-controls').hidden=false;select(0,false);
})();
