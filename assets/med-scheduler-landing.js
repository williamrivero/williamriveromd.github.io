/* Presentation only: never reads or changes a prescription or patient profile. */
(() => {
  'use strict';
  const hero = document.querySelector('.msl-hero');
  if (!hero) return;
  const steps = [
    ["The patient's day", "Wake, meals and bedtime: build around the patient's routine.", "Set the patient's day", '#dd-ms-r-h', 'The routine comes first', "Start with the times that fit the patient's real day."],
    ['The medicines', 'Search one by one or paste a prescription. Confirm what was read.', 'Add the medicines', '#dd-ms-m-h', 'From prescription to timetable', 'Confirm the medicine, dose and frequency before building the schedule.'],
    ['Dialysis days', 'Set the days and session times, including different shifts.', 'Set dialysis times', '#msl-dialysis', 'Give dialysis its own day', 'Review the dialysis and non-dialysis timetables after building.'],
    ['Review and print', 'Check placement reasons and warnings before sharing the patient sheet.', 'Review the schedule', '#ms-build', 'A clear plan to take home', 'Review first. Then copy the remarks or print the patient sheet.']
  ];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0, paused = false, hovered = false, visible = true, timer;
  const pause = hero.querySelector('[data-msl-pause]');
  const low = () => reduced.matches || ['dim','epaper'].includes(document.documentElement.dataset.shade) || document.documentElement.dataset.motion === 'off' || navigator.connection?.saveData;
  function schedule() {
    clearTimeout(timer);
    if (!paused && !hovered && !hero.contains(document.activeElement) && visible && !document.hidden && !low()) timer = setTimeout(() => select(index+1), 6500);
  }
  function select(next, announce = false) {
    index = (next + steps.length) % steps.length;
    const [title, caption, action, href, label, note] = steps[index];
    hero.querySelector('#msl-current').textContent = title;
    hero.querySelector('#msl-caption').textContent = caption;
    const link = hero.querySelector('#msl-action');
    link.textContent = action; link.setAttribute('href', href);
    hero.querySelector('#msl-visual-label').textContent = label;
    hero.querySelector('#msl-visual-note').textContent = note;
    hero.querySelectorAll('[data-msl-stage]').forEach((row, i) => row.classList.toggle('is-active', i === index));
    hero.querySelector('.msl-progress span').style.width = `${(index+1)/steps.length*100}%`;
    if (announce) hero.querySelector('#msl-announcement').textContent = `${title}. ${caption}`;
    schedule();
  }
  hero.querySelector('.msl-controls').hidden = false;
  hero.querySelector('[data-msl-prev]').addEventListener('click', () => select(index-1, true));
  hero.querySelector('[data-msl-next]').addEventListener('click', () => select(index+1, true));
  pause.addEventListener('click', () => { paused = !paused; pause.textContent = paused ? 'Resume steps' : 'Pause steps'; pause.setAttribute('aria-pressed', String(paused)); schedule(); });
  hero.addEventListener('pointerenter', e => { if(e.pointerType !== 'touch') { hovered = true; schedule(); } });
  hero.addEventListener('pointerleave', () => { hovered = false; schedule(); });
  hero.addEventListener('focusin', schedule);
  hero.addEventListener('focusout', () => setTimeout(schedule, 0));
  document.addEventListener('visibilitychange', schedule);
  reduced.addEventListener('change', schedule);
  navigator.connection?.addEventListener('change', schedule);
  new MutationObserver(schedule).observe(document.documentElement, {attributes:true, attributeFilter:['data-shade','data-motion']});
  if ('IntersectionObserver' in window) new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; schedule(); }).observe(hero);
  select(0);
  if (!document.querySelector('script[data-rcm-hero-effects]')) {
    const script = document.createElement('script'); script.src = '/assets/rcm-hero-effects.js?v=5-scheduler'; script.dataset.rcmHeroEffects = ''; document.head.append(script);
  }
})();
