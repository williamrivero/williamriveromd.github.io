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

/* The real panel dissolves into sampled text and surface particles, then reforms. */
(()=>{
  'use strict';
  const panel=document.querySelector('.rl-sheet');if(!panel)return;
  const reduce=matchMedia('(prefers-reduced-motion: reduce)'),fine=matchMedia('(hover: hover) and (pointer: fine)');
  const pause=document.querySelector('#rl-pause'),canvas=document.createElement('canvas');
  canvas.className='rl-particles';canvas.setAttribute('aria-hidden','true');panel.append(canvas);
  const ctx=canvas.getContext('2d');if(!ctx){canvas.remove();return;}
  const pad=64;let particles=[],width=0,height=0,amount=0,target=0,frame=0,last=0,onScreen=true;
  const allowed=()=>fine.matches&&!reduce.matches&&document.documentElement.dataset.shade!=='epaper'&&pause.getAttribute('aria-pressed')!=='true'&&!document.hidden&&onScreen;
  function reset(){cancelAnimationFrame(frame);frame=0;last=0;amount=target=0;panel.classList.remove('rl-dissolving');panel.style.removeProperty('--rl-solid');ctx.clearRect(0,0,canvas.width,canvas.height);}
  function sample(){
    // Measure without the decorative tilt, restoring it before the next paint.
    const old=panel.style.transform;panel.style.transform='none';
    const rect=panel.getBoundingClientRect();width=rect.width;height=rect.height;
    const source=document.createElement('canvas');source.width=Math.ceil(width);source.height=Math.ceil(height);
    const ink=source.getContext('2d');ink.fillStyle='#426875';ink.fillRect(0,0,width,height);ink.strokeStyle='#9edbd5';ink.lineWidth=1;ink.strokeRect(1,1,width-2,height-2);
    const walker=document.createTreeWalker(panel,NodeFilter.SHOW_TEXT);let node;
    while((node=walker.nextNode())){
      if(!node.textContent.trim()||canvas.contains(node))continue;
      const style=getComputedStyle(node.parentElement);ink.font=style.font;ink.fillStyle=style.color;ink.textBaseline='middle';
      for(let i=0;i<node.length;i++){
        if(!node.textContent[i].trim())continue;
        const range=document.createRange();range.setStart(node,i);range.setEnd(node,i+1);const r=range.getBoundingClientRect();
        ink.fillText(node.textContent[i],r.left-rect.left,r.top-rect.top+r.height/2);
      }
    }
    panel.style.transform=old;
    const data=ink.getImageData(0,0,source.width,source.height).data;particles=[];
    const step=Math.max(5,Math.ceil(Math.sqrt(width*height/1900)));
    for(let y=3;y<source.height;y+=step)for(let x=3;x<source.width;x+=step){
      const i=(y*source.width+x)*4,r=data[i],g=data[i+1],b=data[i+2];
      const bright=r+g+b>390,angle=Math.random()*Math.PI*2,distance=18+Math.random()*42;
      particles.push({x:x+pad,y:y+pad,dx:Math.cos(angle)*distance,dy:Math.sin(angle)*distance-12,r:bright?1.8:1.1,color:`rgb(${r},${g},${b})`,alpha:bright?.95:.45});
    }
    const dpr=Math.min(devicePixelRatio||1,2);canvas.width=Math.ceil((width+pad*2)*dpr);canvas.height=Math.ceil((height+pad*2)*dpr);ctx.setTransform(dpr,0,0,dpr,0,0);
  }
  function draw(time){
    frame=0;if(!allowed()){reset();return;}
    const dt=Math.min(40,last?time-last:16);last=time;
    const delta=dt/(target?1000:650);amount=target?Math.min(1,amount+delta):Math.max(0,amount-delta);
    const ease=amount*amount*(3-2*amount);ctx.clearRect(0,0,width+pad*2,height+pad*2);
    panel.style.setProperty('--rl-solid',String(1-Math.min(1,amount*2.3)));
    for(const p of particles){ctx.globalAlpha=p.alpha*Math.min(1,amount*3);ctx.fillStyle=p.color;ctx.beginPath();ctx.arc(p.x+p.dx*ease,p.y+p.dy*ease,p.r,0,Math.PI*2);ctx.fill();}
    ctx.globalAlpha=1;
    if(amount!==target)frame=requestAnimationFrame(draw);else{last=0;if(!amount)reset();}
  }
  function animate(next){target=next;if(!frame){last=0;frame=requestAnimationFrame(draw);}}
  panel.addEventListener('pointerenter',e=>{if(e.pointerType==='touch'||!allowed())return;if(!amount)sample();panel.classList.add('rl-dissolving');animate(1);});
  panel.addEventListener('pointerleave',()=>{if(amount||frame)animate(0);});
  panel.addEventListener('focusin',reset);
  const settings=()=>{if(!allowed())reset();};
  reduce.addEventListener('change',settings);fine.addEventListener('change',settings);document.addEventListener('visibilitychange',settings);
  new MutationObserver(settings).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade']});
  new MutationObserver(settings).observe(pause,{attributes:true,attributeFilter:['aria-pressed']});
  new IntersectionObserver(entries=>{onScreen=entries[0].isIntersecting;if(!onScreen)reset();}).observe(panel);
  new ResizeObserver(()=>{reset();}).observe(panel);
})();

/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=5-scheduler";s.dataset.rcmHeroEffects="";document.head.append(s);})();
