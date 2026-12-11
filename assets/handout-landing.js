(function () {
  'use strict';
  const root = document.getElementById('handout-landing');
  if (!root) return;
  const data = JSON.parse(document.getElementById('hl-data').textContent);
  const get = id => document.getElementById(id);
  const tiles = Array.from(root.querySelectorAll('.hl-tile'));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const pause = get('hl-pause');
  let coverIndex = 0;
  const coverPositions = data.map(() => 0);
  let index = 0, paused = false, hovered = false, focused = false, visible = true, timer, frame;
  const lowMotion = () => reduce.matches || document.documentElement.dataset.shade === 'epaper' || !!(navigator.connection && navigator.connection.saveData);
  const stopped = () => paused || hovered || focused || !visible || document.hidden || lowMotion();
  const canvas = get('hl-genie');
  let motion = 0, activeImage = null;
  function genie(src, animate, manual = false) {
    if (!canvas) return;
    cancelAnimationFrame(motion);
    const old = activeImage, incoming = new Image();
    incoming.onload = () => {
      if (get('hl-cover').getAttribute('src') !== src) return;
      activeImage = incoming;
      if (!animate || !old) { canvas.hidden=true; return; }
      const ctx=canvas.getContext('2d'), W=480,H=678;
      canvas.width=W;canvas.height=H;canvas.hidden=false;
      const started=performance.now();
      function sheet(img, offset, pinch) {
        for(let y=0;y<H;y+=3) {
          const t=y/H, curve=Math.sin(Math.PI*t), width=W*(1-pinch*(.22+.66*curve));
          const x=(W-width)/2 + pinch*24*Math.sin(t*Math.PI*2);
          ctx.drawImage(img,0,y/H*img.height,img.width,Math.min(3,H-y)/H*img.height,x,y+offset,width,3.5);
        }
      }
      function draw(now) {
        if(manual ? (paused || lowMotion() || document.hidden) : stopped()) {canvas.hidden=true;return;}
        const t=Math.min(1,(now-started)/2000), e=t*t*(3-2*t);
        ctx.clearRect(0,0,W,H);ctx.fillStyle='#09232e';ctx.fillRect(0,0,W,H);
        sheet(old,-e*(H+32),Math.sin(t*Math.PI)*.35);
        sheet(incoming,(1-e)*(H+32),Math.sin(t*Math.PI)*.35);
        if(t<1)motion=requestAnimationFrame(draw);else canvas.hidden=true;
      }
      motion=requestAnimationFrame(draw);
    };
    incoming.src=src;
  }
  function finishCounts() {
    cancelAnimationFrame(frame);
    tiles.forEach(tile => { const el = tile.querySelector('.hl-number'); el.textContent = String(el.dataset.total).padStart(2, '0'); });
  }
  function count(tile) {
    finishCounts();
    if (stopped()) return;
    const el = tile.querySelector('.hl-number'), total = Number(el.dataset.total), start = performance.now();
    el.textContent = '00';
    function tick(now) {
      const progress = Math.min(1, (now - start) / 650);
      el.textContent = String(Math.round(total * (1 - Math.pow(1 - progress, 3)))).padStart(2, '0');
      if (progress < 1) frame = requestAnimationFrame(tick);
    }
    frame = requestAnimationFrame(tick);
  }
  function schedule() {
    clearTimeout(timer);
    pause.textContent = paused ? 'Resume motion' : lowMotion() ? 'Motion off' : 'Pause motion';
    pause.setAttribute('aria-pressed', String(paused));
    pause.disabled = lowMotion();
    if (stopped()) { finishCounts(); return; }
    timer = setTimeout(() => { coverPositions[index] = (coverIndex + 1) % Math.max(1, (data[index].covers || []).length); select(index + 1, false); }, 3000);
  }
  function select(next, manual, preview = false) {
    const nextIndex = (next + data.length) % data.length;
    coverIndex = coverPositions[nextIndex];
    index = nextIndex;
    const category = data[index];
    const c = Object.assign({}, category, category.covers?.[coverIndex] || {});
    get('hl-category').textContent = c.label;
    get('hl-description').textContent = c.desc;
    get('hl-position').textContent = String(index + 1).padStart(2, '0') + ' / ' + String(data.length).padStart(2, '0');
    get('hl-category-link').href = '?cat=' + c.key + '#browse';
    get('hl-preview-kind').textContent = c.label;
    get('hl-preview-title').textContent = c.title;
    get('hl-preview-meta').textContent = (c.pages ? c.pages + ' pages' : 'Printable resource') + (c.fillable ? ' · Fillable' : '');
    genie(c.thumb, preview ? !lowMotion() && !paused : !manual && !stopped(), preview);
    get('hl-cover').src = c.thumb;
    get('hl-cover').alt = 'First page of ' + c.title;
    get('hl-preview-link').href = c.pdf;
    get('hl-preview-link').setAttribute('aria-label', 'Open ' + c.title);
    root.querySelector('.hl-progress span').style.width = ((index + 1) / data.length * 100) + '%';
    tiles.forEach((tile, i) => tile.classList.toggle('active', i === index));
    if (manual) get('hl-status').textContent = c.label + '. ' + c.count + ' handouts.';
    schedule();
    count(tiles[index]);
  }
  get('hl-preview-transition')?.addEventListener('click', () => { coverPositions[index] = (coverIndex + 1) % Math.max(1, (data[index].covers || []).length); select(index, false, true); });
  root.querySelector('.hl-controls').hidden = false;
  pause.hidden = false;
  get('hl-prev').addEventListener('click', () => select(index - 1, true));
  get('hl-next').addEventListener('click', () => select(index + 1, true));
  root.querySelector('.hl-selector').addEventListener('keydown', e => {
    if (e.key !== 'ArrowUp' && e.key !== 'ArrowDown') return;
    e.preventDefault(); select(index + (e.key === 'ArrowUp' ? -1 : 1), true);
  });
  pause.addEventListener('click', () => { paused = !paused; schedule(); });
  root.addEventListener('mouseenter', () => { hovered = true; schedule(); });
  root.addEventListener('mouseleave', () => { hovered = false; schedule(); });
  root.addEventListener('focusin', () => { focused = true; schedule(); });
  root.addEventListener('focusout', e => { if (!root.contains(e.relatedTarget)) { focused = false; schedule(); } });
  document.addEventListener('visibilitychange', schedule);
  reduce.addEventListener('change', schedule);
  new MutationObserver(schedule).observe(document.documentElement, {attributes:true, attributeFilter:['data-shade']});
  if ('IntersectionObserver' in window) new IntersectionObserver(entries => { visible = entries[0].isIntersecting; schedule(); }).observe(root);
  const requested = new URLSearchParams(location.search).get('cat');
  const initial = data.findIndex(c => c.key === requested);
  select(initial < 0 ? 0 : initial, false);
})();

/* Shared RCM hero light and particle enhancement. */
(()=>{if(document.querySelector("script[data-rcm-hero-effects]"))return;const s=document.createElement("script");s.src="/assets/rcm-hero-effects.js?v=6-particle-optout";s.dataset.rcmHeroEffects="";document.head.append(s);})();
