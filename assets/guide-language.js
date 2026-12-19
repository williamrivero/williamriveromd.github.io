// Preserve the internal chip IDs and expose the selected language to assistive technology.
(() => {
  const codes = { en: 'en', tl: 'tl', ceb: 'ceb', kap: 'pam' };
  const root = document.documentElement;
  function sync() {
    const key = Object.keys(codes).find(k => document.getElementById('glb-' + k)?.classList.contains('active'));
    const lang = document.body.classList.contains('physician-mode') ? 'en' : codes[key];
    if (lang && root.lang !== lang) root.lang = lang;
  }
  const observer = new MutationObserver(sync);
  for (const element of [document.body, ...document.querySelectorAll('[id^="glb-"]')]) {
    observer.observe(element, { attributes: true, attributeFilter: ['class'] });
  }
  observer.observe(root, { attributes: true, attributeFilter: ['lang'] });
  document.addEventListener('click', sync);
  window.addEventListener('load', sync);
  sync();
})();
