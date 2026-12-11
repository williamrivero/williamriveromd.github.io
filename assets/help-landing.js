/* Help landing reel: presentation only. */
(()=>{
  'use strict';
  const hero=document.querySelector('.hpl.rl-hero');if(!hero)return;
  const choices=[...hero.querySelectorAll('[data-help-choice]')],panels=[...hero.querySelectorAll('[data-help-panel]')];
  const captions=['Eight short answers: saving pages, printing, sample data, an old-looking page, themes, language and more.','Ten useful things many visitors never find, each with a link to try it.','Short cartoon explainers show the tools in one to three minutes.','Something broken or confusing? Tell us. Your report goes privately to the site team.'];
  const ctas=['Find an answer','See hidden features','Watch a video','Report a problem'];
  const reduce=matchMedia('(prefers-reduced-motion: reduce)'),pause=hero.querySelector('#rl-pause'),N=choices.length;
  let active=0,paused=false,hover=false,focused=false,visible=true,timer;
  const low=()=>reduce.matches||document.documentElement.dataset.shade==='epaper';
  function sync(){clearInterval(timer);const stopped=paused||low();pause.textContent=stopped?'Resume motion':'Pause motion';pause.setAttribute('aria-pressed',String(stopped));pause.disabled=low();if(!stopped&&!hover&&!focused&&visible&&!document.hidden)timer=setInterval(()=>select((active+1)%N,false),6000);}
  function select(n,say){active=n;choices.forEach((a,i)=>{if(i===n)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')});panels.forEach((p,i)=>p.classList.toggle('is-active',i===n));hero.querySelector('#rl-caption').textContent=captions[n];const c=hero.querySelector('#rl-cta');c.textContent=ctas[n];c.href=choices[n].getAttribute('href');hero.querySelector('.rl-progress i').style.width=((n+1)/N*100)+'%';if(say)hero.querySelector('#rl-status').textContent=choices[n].textContent;sync();}
  choices.forEach((a,i)=>{a.addEventListener('focus',()=>select(i,false));a.addEventListener('pointerenter',()=>select(i,false));a.addEventListener('click',()=>select(i,false));});
  hero.querySelector('#rl-prev').addEventListener('click',()=>select((active+N-1)%N,true));hero.querySelector('#rl-next').addEventListener('click',()=>select((active+1)%N,true));pause.addEventListener('click',()=>{paused=!paused;sync()});
  hero.addEventListener('pointerenter',()=>{hover=true;sync()});hero.addEventListener('pointerleave',()=>{hover=false;sync()});hero.addEventListener('focusin',()=>{focused=true;sync()});hero.addEventListener('focusout',()=>{setTimeout(()=>{focused=hero.contains(document.activeElement);sync()},0)});
  document.addEventListener('visibilitychange',sync);reduce.addEventListener('change',sync);new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade']});new IntersectionObserver(e=>{visible=e[0].isIntersecting;sync()}).observe(hero);
  hero.querySelector('.rl-controls').hidden=false;select(0,false);
  /* Hidden-feature buttons open the site's own panels. */
  document.querySelectorAll('[data-hf-open]').forEach(b=>b.addEventListener('click',e=>{
    const k=b.dataset.hfOpen,W=window;
    if(k==='search'&&W.rcmSearch){e.preventDefault();W.rcmSearch.open();}
    else if(k==='pages'&&W.rcmYourPages){e.preventDefault();W.rcmYourPages.open();}
    else if(k==='theme'&&W.rcTheme&&W.rcTheme.open){e.preventDefault();W.rcTheme.open(b);}
  }));
})();
/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=5-scheduler";s.dataset.rcmHeroEffects="";document.head.append(s);})();
