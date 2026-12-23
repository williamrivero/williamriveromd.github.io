/* Shared decorative motion for RCM landing compositions. No content or data changes. */
(() => {
  'use strict';
  if (window.rcmHeroEffects) return;
  window.rcmHeroEffects = true;
  const style = document.createElement('link');
  style.rel = 'stylesheet'; style.href = '/assets/rcm-hero-effects.css?v=5-master';
  if (!document.querySelector('link[href*="rcm-hero-effects.css"]')) document.head.append(style);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const fine = matchMedia('(hover: hover) and (pointer: fine)');
  const configurations = [
    ['.dm-hero', '.dm-map-scene'], ['.rca-landing', '.rca-visual'],
    ['.al-hero', '.al-stage'], ['.gl-hero', '.gl-visual'],
    ['.cl-hero', '.cl-scene'], ['.dl-hero', '.dl-visual'],
    ['.hl-hero', '.hl-preview'], ['.rl-hero', '.rl-visual'],
    ['.rr-hero', '.rl-board'],
    // Overview and all five catalog-backed Atlas section heroes use a halo.
    ['.at-hero', '.at-visual'],
    ['.pl-hero', '.pl-visual'],
    ['.msl-hero', '.msl-visual'], ['.er-hero', '.er-visual'],
    ['.jl-hero', '.jl-visual'],
    ['.ul-hero', '.ul-visual'], ['.lil-hero', '.lil-visual'],
    ['.cnh-hero', '.cnh-visual'],
    ['.wl-hero', '.wl-visual']
  ];
  configurations.forEach(([selector, visualSelector]) => {
    const hero = document.querySelector(selector);
    if (!hero) return;
    const visual = hero.dataset.particles === 'off' || hero.querySelector('.bkf') ? null : hero.querySelector(visualSelector);
    hero.classList.add('rcm-fx-hero');
    if (typeof getComputedStyle === 'function' && getComputedStyle(hero).position === 'static') hero.style.position = 'relative';
    const rays = document.createElement('div');
    rays.className = 'rcm-fx-rays'; rays.setAttribute('aria-hidden', 'true');
    hero.prepend(rays);
    const toggle = document.createElement('button');
    toggle.type = 'button'; toggle.className = 'rcm-fx-toggle';
    toggle.textContent = 'Pause animation'; toggle.setAttribute('aria-pressed', 'false');
    const bookFooter=hero.querySelector('.bkf-foot');
    if(bookFooter){toggle.classList.add('rcm-fx-inline');bookFooter.append(toggle);}else hero.append(toggle);
    let paused = false, visible = true, hovered = false, frame = 0, previous = 0;
    // Existing controllers retain their own navigation and reduced-motion behavior.
    // One visible master operates their pause buttons, checking state after each click
    // so mirrored controls never toggle a shared controller twice.
    const pauseSelector = 'button[id$="-pause"],button[class*="-pause"],button[class*="-ppause"],button[data-pause],button[data-msl-pause],button[data-er-pause]';
    function contentControls() { return [...hero.querySelectorAll(pauseSelector)].filter(button => button !== toggle); }
    function discoverControls() {
      contentControls().forEach(button => button.setAttribute('data-rcm-secondary-pause', ''));
      if (hero.querySelector('.bkf')) hero.classList.add('rcm-book-controls');
    }
    function pauseContent(wanted) {
      contentControls().forEach(button => {
        if (!button.disabled && (button.getAttribute('aria-pressed') === 'true') !== wanted) button.click();
      });
    }
    discoverControls();
    new MutationObserver(discoverControls).observe(hero, {childList:true, subtree:true});
    let blend = 0, width = 1, height = 1, particles = [], sampled = false, source = null;
    const canvas = document.createElement('canvas');
    canvas.className = 'rcm-fx-particles'; canvas.setAttribute('aria-hidden', 'true');
    // Out of the page flow even before rcm-hero-effects.css arrives: an in-flow canvas sized from its container
    // grows that container, which resizes the canvas again (unbounded loop; froze /updates, Dec 11 2026).
    canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;pointer-events:none';
    const ctx = canvas.getContext('2d');
    const sprites = new Map();
    function softParticle(color) {
      if (sprites.has(color)) return sprites.get(color);
      const sprite = document.createElement('canvas');
      sprite.width = sprite.height = 32;
      const paint = sprite.getContext('2d');
      const core = paint.createRadialGradient(16, 16, 0, 16, 16, 16);
      core.addColorStop(0, color);
      core.addColorStop(.18, color);
      core.addColorStop(1, 'transparent');
      paint.fillStyle = core;
      paint.fillRect(0, 0, 32, 32);
      sprites.set(color, sprite);
      return sprite;
    }
    // The Finder's central halftone wave, shared by every landing hero.
    const matrix = document.createElement('canvas');
    matrix.className = 'rcm-fx-matrix'; matrix.setAttribute('aria-hidden', 'true');
    matrix.style.cssText = 'position:absolute;top:0;left:0;height:100%;pointer-events:none;z-index:-1';
    const ink = matrix.getContext('2d');
    if (ink) hero.prepend(matrix);
    // Perf (Dec 10 2026): the canvas covers only the dot band (not the whole hero) at 1x, draws at most
    // 25 times a second, and starts once the page has loaded. Touch-only screens (no mouse) show the wave as a
    // still frame and animate it only for the ripple after a tap: the endless loop kept phones' main thread busy.
    let matrixFrame = 0, matrixLast = 0, mw = 0, mh = 0, bx = 0, bw = 0, ready = document.readyState === 'complete';
    const touchOnly = () => !fine.matches && !matchMedia('(any-hover: hover)').matches;
    let pointer = {x:-999, y:-999}, ripples = [];
    function drawMatrix(time) {
      if (!ink || !mw || !mh) return;
      ink.clearRect(bx,0,bw,mh);
      const seconds=time/1000, center=mw*(mw<700?.86:.53);
      const dot=softParticle('rgb(155,242,224)');
      for (let y=0;y<mh;y+=8) {
        const bend=Math.sin(y/140-seconds*.32)*22+Math.sin(y/280+seconds*.2)*15;
        const wave=.66+.34*Math.sin(y/80-seconds*.65);
        const fade=Math.max(0,Math.min(1,y/50,(mh-y)/70));
        for (let x=Math.max(0,center-160);x<Math.min(mw,center+170);x+=8) {
          const dx=x-center-bend,core=Math.exp(-dx*dx/1500),halo=Math.exp(-dx*dx/12000);
          const near=Math.hypot(x-pointer.x,y-pointer.y);
          const shimmer=near<85?Math.sin(x*.04+y*.02-seconds)*.06*(1-near/85):0;
          ink.globalAlpha=Math.max(0,(core*.58+halo*.15)*wave+shimmer)*.75*fade;
          if (ink.globalAlpha<.012) continue;
          let px=x,py=y;
          for (const r of ripples) {
            const age=(time-r.t)/1000,d=Math.hypot(x-r.x,y-r.y);
            const force=Math.exp(-Math.pow((d-age*180)/30,2))*Math.exp(-age)*12;
            px+=(x-r.x)/Math.max(1,d)*force;py+=(y-r.y)/Math.max(1,d)*force;
          }
          const radius=(.45+core*.65)*1.65;
          ink.drawImage(dot,px-radius,py-radius,radius*2,radius*2);
        }
      }
      ripples=ripples.filter(r=>time-r.t<2600);
    }
    function matrixTick(time) {
      matrixFrame=0;
      if (!enabled() || !ink) return;
      if (!matrixLast || time-matrixLast>=40) { drawMatrix(time); matrixLast=time; }
      if (touchOnly() && !ripples.length) return;
      matrixFrame=requestAnimationFrame(matrixTick);
    }
    function resizeMatrix() {
      const rect=hero.getBoundingClientRect();mw=rect.width;mh=rect.height;
      // Dots sit within center-160..center+170 (+ up to ~20 px of ripple push); size the canvas to that band.
      const center=mw*(mw<700?.86:.53);
      bx=Math.max(0,Math.floor(center-184));bw=Math.max(1,Math.min(mw,Math.ceil(center+194))-bx);
      matrix.style.left=bx+'px';matrix.style.width=bw+'px';matrix.style.right='auto';
      matrix.width=Math.max(1,Math.round(bw));matrix.height=Math.max(1,Math.round(mh));
      ink?.setTransform(1,0,0,1,-bx,0);drawMatrix(0);
    }
    if (visual && ctx) { visual.classList.add('rcm-fx-visual'); visual.append(canvas); }
    const low = () => reduced.matches || ['dim', 'epaper'].includes(document.documentElement.dataset.shade) || document.documentElement.dataset.motion === 'off' || navigator.connection?.saveData;
    const enabled = () => !paused && !low() && visible && !document.hidden;
    function resize() {
      if (!visual || !ctx) return;
      const rect = visual.getBoundingClientRect(); width = rect.width; height = rect.height;
      const dpr = Math.min(devicePixelRatio || 1, 2);
      canvas.width = Math.max(1, width * dpr); canvas.height = Math.max(1, height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      particles = []; sampled = false; sprites.clear();
      source?.style.removeProperty('opacity'); source = null;
      // Only dissolve editorial imagery, never logos, geographic evidence, or text.
      const img = visual.querySelector('#gl-image, .rca-visual img:not([src*="brand"]):not([src*="logo"]), .hl-paper img');
      if (img?.complete && img.naturalWidth && !/brand|logo|care-loop/.test(img.currentSrc)) {
        try {
          const off = document.createElement('canvas'); off.width = 72; off.height = 48;
          const oc = off.getContext('2d'); oc.drawImage(img, 0, 0, 72, 48);
          const data = oc.getImageData(0, 0, 72, 48).data;
          const box = img.getBoundingClientRect();
          for (let y = 0; y < 48; y += 2) for (let x = 0; x < 72; x += 2) {
            const i = (y * 72 + x) * 4;
            if (data[i + 3] < 80) continue;
            particles.push({x:box.left-rect.left+x/72*box.width,y:box.top-rect.top+y/48*box.height,
              color:`rgb(${data[i]},${data[i+1]},${data[i+2]})`,seed:Math.random()*Math.PI*2,size:Math.min(2,Math.max(.75,box.width/220))});
          }
          source = img; sampled = true;
        } catch (_) { /* Cross-origin images keep their native presentation. */ }
      }
      if (!sampled) for (let i = 0; i < 100; i++) {
        const angle = i / 100 * Math.PI * 2;
        particles.push({x:width/2+Math.cos(angle)*width*.45,y:height/2+Math.sin(angle)*height*.42,color:i%4?'#8edbd0':'#f0ca85',seed:angle,size:.8});
      }
    }
    function draw(time) {
      frame = 0;
      if (!enabled() || !ctx || !visual) return;
      const dt = Math.min(40, previous ? time-previous : 16); previous = time;
      const target = hovered && fine.matches ? 1 : 0;
      blend += (target-blend)*Math.min(1,dt/180);
      ctx.clearRect(0,0,width,height);
      if (source) source.style.opacity = String(1-blend*.88);
      particles.forEach(p => {
        const drift = blend * (sampled ? 38 : 24);
        const x = p.x + Math.cos(p.seed+time*.0004)*drift;
        const y = p.y + Math.sin(p.seed+time*.0003)*drift;
        ctx.globalAlpha = sampled ? blend*.9 : .15+blend*.65;
        // Cached radial sprites give a small luminous core a smooth, feathered edge.
        const radius = p.size * 1.65;
        ctx.drawImage(softParticle(p.color),x-radius,y-radius,radius*2,radius*2);
      });
      if (target || blend > .005) frame=requestAnimationFrame(draw);
      else { source?.style.removeProperty('opacity'); ctx.clearRect(0,0,width,height); }
    }
    function sync() {
      cancelAnimationFrame(frame); frame=0; previous=0;
      cancelAnimationFrame(matrixFrame); matrixFrame=0; matrixLast=0;
      if (enabled() && ink && ready) matrixFrame=requestAnimationFrame(matrixTick);
      hero.classList.toggle('rcm-fx-still',!enabled());
      // Stillness must never freeze an entrance halfway (text left blurred and faint): finish every animation that has an end.
      if(!enabled())hero.getAnimations?.({subtree:true}).forEach(a=>{try{if(Number.isFinite(a.effect?.getComputedTiming().endTime))a.finish();}catch(_){}});
      toggle.hidden=!!low();
      toggle.textContent=paused?'Resume animation':'Pause animation';
      toggle.setAttribute('aria-label',paused?'Resume all hero animation':'Pause all hero animation');
      toggle.setAttribute('aria-pressed',String(paused));
      if (!enabled()) { blend=0; source?.style.removeProperty('opacity'); ctx?.clearRect(0,0,width,height); }
      else if (hovered || blend>0) frame=requestAnimationFrame(draw);
    }
    toggle.addEventListener('click',()=>{
      paused=!paused;
      if(paused) pauseContent(true);
      sync();
      // Let controllers which observe the shared effects button clear their disabled
      // state before resuming. Re-read state: a second quick click may have paused again.
      if(!paused) queueMicrotask(()=>{if(!paused)pauseContent(false);});
    });
    if (visual && ctx) {
      visual.addEventListener('pointerenter',()=>{hovered=true;resize();sync();});
      visual.addEventListener('pointerleave',()=>{hovered=false;sync();});
      visual.addEventListener('focusin',()=>{hovered=false;sync();});
      new ResizeObserver(()=>{resize();sync();}).observe(visual);
      visual.addEventListener('load',()=>{resize();sync();},true);
    }
    hero.addEventListener('pointermove',e=>{
      if(e.pointerType==='touch'||!enabled())return;
      const rect=hero.getBoundingClientRect();pointer={x:e.clientX-rect.left,y:e.clientY-rect.top};
    });
    hero.addEventListener('pointerleave',()=>{pointer={x:-999,y:-999};});
    hero.addEventListener('pointerdown',e=>{
      if(!enabled()||e.target.closest('a,button,input,select,textarea'))return;
      const rect=hero.getBoundingClientRect();
      ripples.push({x:e.clientX-rect.left,y:e.clientY-rect.top,t:performance.now()});ripples=ripples.slice(-3);
      if(!matrixFrame&&ready&&ink)matrixFrame=requestAnimationFrame(matrixTick);
    });
    new ResizeObserver(()=>{resizeMatrix();sync();}).observe(hero);
    new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();}).observe(hero);
    new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade','data-motion']});
    reduced.addEventListener('change',sync); fine.addEventListener('change',sync);
    document.addEventListener('visibilitychange',sync);
    window.addEventListener('beforeprint',()=>{hero.classList.add('rcm-fx-still');cancelAnimationFrame(frame);cancelAnimationFrame(matrixFrame);source?.style.removeProperty('opacity');});
    window.addEventListener('afterprint',sync);
    if (!ready) window.addEventListener('load',()=>{ready=true;(window.requestIdleCallback||setTimeout)(sync,{timeout:1200});},{once:true});
    if (ink) resizeMatrix();   // size the dot band before the first paint, so it never moves on screen (layout shift, Dec 22 2026)
    resize();sync();
  });
})();
