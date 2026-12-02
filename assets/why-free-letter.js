/* Optional progressive enhancement; all text and final numbers ship in HTML. */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)');
  var running = [];
  function still() { return reduce.matches || root.getAttribute('data-shade') === 'epaper'; }
  function finish() { running.forEach(function (a) { a.finish(); }); }
  reduce.addEventListener('change', finish);
  new MutationObserver(function () { if (still()) finish(); }).observe(root, { attributes: true, attributeFilter: ['data-shade'] });
  if ('IntersectionObserver' in window) {
    var proof = document.querySelector('.letter-proof');
    var counter = new IntersectionObserver(function (entries) {
      if (!entries.some(function (e) { return e.isIntersecting; })) return;
      counter.disconnect();
      if (still()) return;
      proof.querySelectorAll('.letter-reel').forEach(function (reel, i) {
        if (Number(reel.dataset.digit) === 0) return;
        running.push(reel.animate([{ transform: 'translateY(0)', opacity: .65 }, { transform: reel.style.transform, opacity: 1 }],
          { duration: 700 + i * 20, easing: 'cubic-bezier(.23,1,.32,1)' }));
      });
    }, { threshold: .25 });
    if (proof) counter.observe(proof);
    var sections = Array.from(document.querySelectorAll('.letter-act,#advocacy,#help'));
    var links = Array.from(document.querySelectorAll('.letter-nav a'));
    var spy = new IntersectionObserver(function () {
      var current = sections[0];
      sections.forEach(function (s) { if (s.getBoundingClientRect().top <= 180) current = s; });
      links.forEach(function (a) { if (a.hash === '#' + current.id) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current'); });
    }, { rootMargin: '-90px 0px -60% 0px', threshold: [0, 1] });
    sections.forEach(function (s) { spy.observe(s); });
  }
  var share = document.querySelector('[data-letter-share]');
  if (share) share.addEventListener('click', function (e) {
    if (!navigator.share) return; // Real anchor scrolls to the reserved hero share row.
    e.preventDefault();
    navigator.share({ title: document.title, url: 'https://renalcarematters.com/why-free' }).catch(function (error) {
      if (error.name !== 'AbortError') location.hash = 'letter-share';
    });
  });
})();
