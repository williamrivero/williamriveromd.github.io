/* Shared decorative motion for RCM landing compositions. No content or data changes. */
(() => {
  'use strict';
  if (window.rcmHeroEffects) return;
  window.rcmHeroEffects = true;
  const style = document.createElement('link');
  style.rel = 'stylesheet'; style.href = '/assets/rcm-hero-effects.css?v=2';
  document.head.append(style);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const fine = matchMedia('(hover: hover) and (pointer: fine)');
  const configurations = [
    ['.dm-hero', '.dm-map-scene'], ['.rca-landing', '.rca-visual'],
    ['.al-hero', '.al-stage'], ['.gl-hero', '.gl-visual'],
    ['.cl-hero', '.cl-scene'], ['.dl-hero', '.dl-visual'],
    ['.hl-hero', '.hl-preview'], ['.rl-hero', '.rl-visual'],
    ['.rr-hero', '.rl-board']
  ];
  configurations.forEach(([selector, visualSelector]) => {
    const hero = document.querySelector(selector);
    if (!hero) return;
    const visual = hero.querySelector(visualSelector);
    hero.classList.add('rcm-fx-hero');
    const rays = document.createElement('div');
    rays.className = 'rcm-fx-rays'; rays.setAttribute('aria-hidden', 'true');
    hero.prepend(rays);
    const toggle = document.createElement('button');
    toggle.type = 'button'; toggle.className = 'rcm-fx-toggle';
    toggle.textContent = 'Pause hero effects'; toggle.setAttribute('aria-pressed', 'false');
    hero.append(toggle);
    let paused = false, visible = true, hovered = false, frame = 0, previous = 0;
    let blend = 0, width = 1, height = 1, particles = [], sampled = false, source = null;
    const canvas = document.createElement('canvas');
    canvas.className = 'rcm-fx-particles'; canvas.setAttribute('aria-hidden', 'true');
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
      hero.classList.toggle('rcm-fx-still',!enabled());
      toggle.hidden=!!low();
      toggle.textContent=paused?'Resume hero effects':'Pause hero effects';
      toggle.setAttribute('aria-pressed',String(paused));
      if (!enabled()) { blend=0; source?.style.removeProperty('opacity'); ctx?.clearRect(0,0,width,height); }
      else if (hovered || blend>0) frame=requestAnimationFrame(draw);
    }
    toggle.addEventListener('click',()=>{paused=!paused;sync();});
    if (visual && ctx) {
      visual.addEventListener('pointerenter',()=>{hovered=true;resize();sync();});
      visual.addEventListener('pointerleave',()=>{hovered=false;sync();});
      visual.addEventListener('focusin',()=>{hovered=false;sync();});
      new ResizeObserver(()=>{resize();sync();}).observe(visual);
      visual.addEventListener('load',()=>{resize();sync();},true);
    }
    new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();}).observe(hero);
    new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade','data-motion']});
    reduced.addEventListener('change',sync); fine.addEventListener('change',sync);
    document.addEventListener('visibilitychange',sync);
    window.addEventListener('beforeprint',()=>{hero.classList.add('rcm-fx-still');cancelAnimationFrame(frame);source?.style.removeProperty('opacity');});
    window.addEventListener('afterprint',sync);
    resize();sync();
  });
})();
