/* Progressive enhancement: all destinations and final counts exist without JavaScript. */
(() => {
  'use strict';
  const hero = document.querySelector('.pl-hero');
  if (!hero) return;
  const paths = [...hero.querySelectorAll('[data-path]')];
  const scenes = [...hero.querySelectorAll('[data-scene]')];
  const tiles = [...hero.querySelectorAll('[data-count-path]')];
  const controls = hero.querySelector('.pl-controls');
  const pause = hero.querySelector('[data-pause]');
  const status = hero.querySelector('[role=status]');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0, paused = false, visible = true, hover = false, timer = 0, frame = 0;
  const lowMotion = () => reduced.matches || ['dim','epaper'].includes(document.documentElement.dataset.shade) || document.documentElement.dataset.motion === 'off' || navigator.connection?.saveData;
  const blocked = () => paused || !visible || document.hidden || lowMotion() || hover || hero.contains(document.activeElement);
  function schedule() {
    clearTimeout(timer);
    if (!blocked()) timer = setTimeout(() => { select(index + 1); }, 6500);
  }
  function finishCounts() {
    cancelAnimationFrame(frame);
    tiles.forEach(tile => { const n=tile.querySelector('[data-total]'); n.textContent=n.dataset.total.padStart(2,'0'); });
  }
  function select(next, manual = false) {
    index = (next + paths.length) % paths.length;
    paths.forEach((p,i) => { p.hidden = i !== index; });
    scenes.forEach((p,i) => { p.hidden = i !== index; });
    tiles.forEach((p,i) => p.classList.toggle('is-active', i === index));
    hero.querySelector('.pl-progress').textContent = String(index+1).padStart(2,'0') + ' / 03';
    if (manual) status.textContent = paths[index].querySelector('h2').textContent;
    finishCounts();
    if (!lowMotion() && !document.hidden && visible && !paused) {
      const n = tiles[index].querySelector('[data-total]'), total=Number(n.dataset.total), start=performance.now();
      n.textContent = '00';
      function tick(now) { const t=Math.min(1,(now-start)/650);n.textContent=String(Math.round(total*(1-(1-t)**3))).padStart(2,'0');if(t<1)frame=requestAnimationFrame(tick); }
      frame=requestAnimationFrame(tick);
    }
    schedule();
  }
  controls.hidden = false;
  hero.querySelector('[data-prev]').addEventListener('click', () => select(index-1,true));
  hero.querySelector('[data-next]').addEventListener('click', () => select(index+1,true));
  controls.addEventListener('keydown', e => {
    if (!['ArrowUp','ArrowDown','Home','End'].includes(e.key)) return;
    e.preventDefault();
    select(e.key==='Home'?0:e.key==='End'?paths.length-1:index+(e.key==='ArrowDown'?1:-1),true);
  });
  pause.addEventListener('click', () => {
    paused=!paused;pause.setAttribute('aria-pressed',String(paused));pause.textContent=paused?'Resume paths':'Pause paths';finishCounts();schedule();
  });
  hero.addEventListener('pointerenter', e => {if(e.pointerType!=='touch'){hover=true;schedule();}});
  hero.addEventListener('pointerleave', () => {hover=false;schedule();});
  hero.addEventListener('focusin', schedule);
  hero.addEventListener('focusout', () => setTimeout(schedule,0));
  const sync = () => {finishCounts();pause.hidden=!!lowMotion();schedule();};
  reduced.addEventListener('change',sync);
  new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-shade','data-motion']});
  new IntersectionObserver(entries => {visible=entries[0].isIntersecting;if(!visible)finishCounts();schedule();}).observe(hero);
  document.addEventListener('visibilitychange',sync);
  window.addEventListener('beforeprint',()=>{clearTimeout(timer);finishCounts();});
  window.addEventListener('afterprint',schedule);
  sync();select(0);
})();
/* Use the shared matrix/rays renderer; the course information panel receives a halo. */
(()=>{if(document.querySelector('script[data-rcm-hero-effects]'))return;const s=document.createElement('script');s.src='/assets/rcm-hero-effects.js?v=4-physiology';s.dataset.rcmHeroEffects='';document.head.append(s);})();
