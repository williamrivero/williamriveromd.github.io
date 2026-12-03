/* Optional progressive enhancement; all text and final numbers ship in HTML. */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)');
  var running = [];
  var stopWind = function () {};
  var signatureObserver;
  function still() { return reduce.matches || root.getAttribute('data-shade') === 'epaper'; }
  function finish() { stopWind(); root.classList.remove('letter-pen-play', 'letter-pen-wait'); if (signatureObserver) signatureObserver.disconnect(); running.forEach(function (a) { a.finish(); }); }
  reduce.addEventListener('change', finish);
  // The signature defaults to its complete state; never replay on theme,
  // motion-setting, print, scroll or back/forward changes within this document.
  window.addEventListener('beforeprint', finish);
  document.addEventListener('animationend', function (event) {
    if (event.animationName === 'letter-signature-write') root.classList.remove('letter-pen-play');
  });
  new MutationObserver(function () { if (still()) finish(); }).observe(root, { attributes: true, attributeFilter: ['data-shade'] });
  // Draw the closing signature once, when the reader reaches the sign-off.
  var signature = document.querySelector('.letter-signoff .letter-pen-signature');
  if (signature && !still() && 'IntersectionObserver' in window) {
    root.classList.add('letter-pen-wait');
    signatureObserver = new IntersectionObserver(function (entries) {
      if (!entries.some(function (entry) { return entry.isIntersecting; })) return;
      signatureObserver.disconnect();
      root.classList.remove('letter-pen-wait');
      if (!still()) root.classList.add('letter-pen-play');
    }, { threshold: .3 });
    signatureObserver.observe(signature);
  } else {
    root.classList.remove('letter-pen-wait');
  }
  // One nonrepeating flight per visit. Smooth airflow + drag/inertia, sampled into
  // compositor-only keyframes; no layout reads or random jitter during animation.
  function startLeafWind() {
    var layer = document.querySelector('.letter-autumn');
    if (!layer || still() || !Element.prototype.animate) return;
    var leaves = Array.from(layer.querySelectorAll('.autumn-leaf'));
    var width = layer.clientWidth, height = layer.clientHeight;
    var sx = Math.max(.45, Math.min(1, width / 1180));
    var sy = Math.max(.8, Math.min(1.4, height / 700));
    var seed = Math.floor(Math.random() * 4294967296), flights = [], ended = false;
    function random() { seed += 0x6D2B79F5; var n = seed; n = Math.imul(n ^ n >>> 15, n | 1); n ^= n + Math.imul(n ^ n >>> 7, n | 61); return ((n ^ n >>> 14) >>> 0) / 4294967296; }
    function between(a, b) { return a + (b - a) * random(); }
    function smooth(x) { x = Math.max(0, Math.min(1, x)); return x * x * x * (x * (x * 6 - 15) + 10); }
    function hash(n, salt) { n = Math.imul(n ^ salt, 0x45d9f3b); n = Math.imul(n ^ n >>> 16, 0x45d9f3b); return ((n ^ n >>> 16) >>> 0) / 2147483648 - 1; }
    function noise(t, salt) { var i = Math.floor(t), a = hash(i, salt), b = hash(i + 1, salt); return a + (b - a) * smooth(t - i); }
    function pulse(t, start, duration) { var p = (t - start) / duration; return p > 0 && p < 1 ? Math.pow(Math.sin(Math.PI * p), 2) : 0; }
    var gusts = [], next = between(.8, 2.8);
    while (next < 32) {
      gusts.push({ at: next, length: between(3.5, 6.5), strength: between(9, 19), direction: random() < .28 ? -1 : 1, y: between(.1, .8) });
      next += between(3.3, 6.9);
    }
    function air(t, x, y) {
      var wx = 3 + 10 * noise(t * .13 + x * .58 + y * .29, 9381) + 5 * noise(t * .29 - y * .63, 7429);
      var lift = 4 * noise(t * .19 + x * .47, 4567);
      gusts.forEach(function (g) {
        var strength = g.strength * pulse(t, g.at + x * .9, g.length) * Math.exp(-Math.pow(y - g.y, 2) / .65);
        wx += strength * g.direction;
        lift -= strength * .9;
      });
      return { x: wx, y: lift };
    }
    leaves.forEach(function (leaf, index) {
      var originalStyle = leaf.getAttribute('style');
      var baseX = parseFloat(leaf.style.left) / 100 * width;
      var baseY = parseFloat(leaf.style.top) / 100 * height;
      var duration = between(24, 29), delay = between(0, 2.4);
      var salt = Math.floor(random() * 1000000), phase = between(0, 8);
      var response = between(.85, 1.9), settling = between(10, 19), amplitude = between(2, 5);
      var flutterRate = between(.7, 1.35), liftAt = between(3, 9), liftLength = between(3, 5.2);
      var secondLift = liftAt + between(8, 13), rollRest = between(-65, 65);
      var tumbleAt = between(10, 17), tumbleLength = between(4, 6);
      var tumble = index === 2 || index === 5 ? between(95, 145) * (random() < .5 ? -1 : 1) : 0;
      var x = between(-25, 10), y = between(-110, -45), vx = between(-3, 4), vy = between(3, 9);
      var roll = rollRest, spin = 0, pitch = between(-20, 20), yaw = between(-15, 15), frames = [];
      var dt = 1 / 120, steps = Math.ceil(duration / dt), fade = between(.22, .27);
      for (var step = 0; step <= steps; step++) {
        var t = Math.min(duration, step * dt);
        var wind = air(t + delay, (baseX + x) / width, (baseY + y) / height);
        var eddy = 6 * noise(t * .31 + phase, salt + 17);
        var updraft = -betweenFixed(salt, 23, 35) * (pulse(t, liftAt, liftLength) + .7 * pulse(t, secondLift, liftLength * 1.2));
        var targetX = (wind.x + eddy) * sx;
        var targetY = (settling + wind.y + updraft + 3 * noise(t * .47 + phase, salt + 91)) * sy;
        var drag = 1 - Math.exp(-dt / response);
        vx += (targetX - vx) * drag; vy += (targetY - vy) * drag;
        x += vx * dt; y += vy * dt;
        var turn = tumble * smooth((t - tumbleAt) / tumbleLength);
        var targetRoll = rollRest + 21 * noise(t * .16 + phase, salt + 31) + wind.x * .55;
        spin += ((targetRoll - roll) * 1.1 - spin * 2.15) * dt;
        spin = Math.max(-28, Math.min(28, spin)); roll += spin * dt;
        var targetPitch = 29 * noise(t * .18 + phase, salt + 41) + Math.min(18, Math.abs(wind.x) * .6);
        var targetYaw = 38 * noise(t * .14 + phase, salt + 61);
        pitch += (targetPitch - pitch) * (1 - Math.exp(-dt / 1.1));
        yaw += (targetYaw - yaw) * (1 - Math.exp(-dt / 1.7));
        var flutter = Math.sin(t * flutterRate * Math.PI * 2 + phase + .4 * noise(t * .5, salt + 8));
        var wobble = Math.sin(t * flutterRate * 1.37 * Math.PI * 2 + phase * 1.7);
        if (step % 4 === 0 || step === steps) {
          var opacity = fade * smooth(t / 1.5) * (1 - smooth((t - duration + 2.5) / 2.5));
          opacity *= .88 + .12 * Math.abs(Math.cos((pitch + turn) * Math.PI / 180));
          frames.push({ offset: t / duration,
            transform: 'perspective(700px) translate3d(' + x.toFixed(3) + 'px,' + y.toFixed(3) + 'px,0) rotateZ(' + (roll + flutter * amplitude * .6).toFixed(3) + 'deg) rotateY(' + (yaw + wobble * amplitude).toFixed(3) + 'deg) rotateX(' + (pitch + turn + flutter * amplitude).toFixed(3) + 'deg)',
            opacity: opacity.toFixed(4) });
        }
      }
      var animation = leaf.animate(frames, { duration: duration * 1000, delay: delay * 1000, fill: 'both', easing: 'linear' });
      flights.push({ leaf: leaf, animation: animation, originalStyle: originalStyle });
    });
    function betweenFixed(salt, a, b) { return a + (hash(7, salt) + 1) / 2 * (b - a); }
    var inView = true, pausedByReader = false;
    var toggle = document.createElement('button');
    toggle.type = 'button'; toggle.className = 'leaf-motion-toggle';
    toggle.setAttribute('aria-label', 'Pause leaf motion'); toggle.setAttribute('aria-pressed', 'false');
    toggle.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7 5h3v14H7zM14 5h3v14h-3z"/></svg>';
    layer.parentElement.appendChild(toggle);
    toggle.addEventListener('click', function () {
      pausedByReader = !pausedByReader;
      toggle.setAttribute('aria-pressed', String(pausedByReader));
      toggle.setAttribute('aria-label', pausedByReader ? 'Resume leaf motion' : 'Pause leaf motion');
      toggle.querySelector('path').setAttribute('d', pausedByReader ? 'm8 5 11 7-11 7z' : 'M7 5h3v14H7zM14 5h3v14h-3z');
      pauseOutside();
    });
    function pauseOutside() {
      flights.forEach(function (f) {
        if (ended || f.animation.playState === 'finished') return;
        if (document.hidden || !inView || pausedByReader) f.animation.pause(); else f.animation.play();
      });
    }
    var observer;
    if ('IntersectionObserver' in window) {
      observer = new IntersectionObserver(function (entries) { inView = entries[0].isIntersecting; pauseOutside(); });
      observer.observe(layer);
    }
    document.addEventListener('visibilitychange', pauseOutside);
    var resized;
    if ('ResizeObserver' in window) {
      resized = new ResizeObserver(function () {
        // Font settling can change height; keep the breeze alive through that.
        // A different available width finishes it safely without replay.
        if (Math.abs(layer.clientWidth - width) > 1) stopWind();
      }); resized.observe(layer);
    }
    function cleanup() {
      if (observer) observer.disconnect(); if (resized) resized.disconnect();
      document.removeEventListener('visibilitychange', pauseOutside); toggle.remove();
    }
    stopWind = function () {
      if (ended) return; ended = true;
      flights.forEach(function (f) { f.animation.cancel(); f.leaf.setAttribute('style', f.originalStyle); });
      cleanup();
    };
    Promise.all(flights.map(function (f) { return f.animation.finished; })).then(function () { cleanup(); }).catch(function () {});
  }
  startLeafWind();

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
