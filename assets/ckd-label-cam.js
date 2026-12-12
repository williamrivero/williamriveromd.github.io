/* Label Scanner camera (guides/ckd-label-scanner.html, Cibus app). Edit this file.
   One focused shot per check: a full-screen viewfinder with a framing guide shaped for what is being read
   (barcode, ingredient list, Nutrition Facts panel), then Retake or Use this photo. Only the part inside the
   guide is kept, so a shot of the panel is not mixed with the ingredient list beside it.
   Barcodes are read on this device: the browser's own BarcodeDetector where it has one (Chrome on Android),
   else the self-hosted zxing-wasm build (assets/vendor/barcode-detector-3.2.6, about 1 MB, loaded on first use;
   iPhone Safari has no BarcodeDetector). Nothing here goes over the network except loading those files.
   window.RCMLabelCam = { supported, open(opts), detectIn(source), validCode(code) } */
(function () {
  'use strict';
  var BD = location.origin + '/assets/vendor/barcode-detector-3.2.6/';
  var FORMATS = ['ean_13', 'ean_8', 'upc_a', 'upc_e'];
  var MODES = {
    barcode: { title: 'Barcode Check', guide: 'Fill the box with the barcode only. Hold still; it reads by itself.', w: 0.84, ar: 2.3 },
    ing: { title: 'Ingredients Check', guide: 'Fit the ingredient list inside the box, flat and close. Leave out the Nutrition Facts panel.', w: 0.92, ar: 1.25 },
    nf: { title: 'Nutrition Facts Check', guide: 'Fit the Nutrition Facts panel inside the box, top to bottom. Avoid glare.', w: 0.74, ar: 0.62 }
  };

  // ── barcodes ──
  function validCode(s) {
    s = String(s || '').replace(/\D/g, '');
    if (!/^(\d{8}|\d{12}|\d{13}|\d{14})$/.test(s)) return false;
    var d = s.split('').map(Number), chk = d.pop(), t = 0;
    d.reverse().forEach(function (x, i) { t += x * (i % 2 === 0 ? 3 : 1); });
    return (10 - t % 10) % 10 === chk;
  }
  var detP = null;
  function detector() {
    if (detP) return detP;
    detP = Promise.resolve().then(function () {
      if ('BarcodeDetector' in window && window.BarcodeDetector.getSupportedFormats) {
        return window.BarcodeDetector.getSupportedFormats().then(function (f) {
          if (f.indexOf('ean_13') >= 0) return new window.BarcodeDetector({ formats: FORMATS.filter(function (x) { return f.indexOf(x) >= 0; }) });
          return null;
        }).catch(function () { return null; });
      }
      return null;
    }).then(function (native) {
      if (native) return native;
      return new Promise(function (res, rej) {
        if (window.BarcodeDetectionAPI) return res();
        var s = document.createElement('script'); s.src = BD + 'barcode-detector.min.js'; s.onload = res;
        s.onerror = function () { rej(new Error('The barcode reader could not load. Check the connection once; after that it works offline.')); };
        document.head.appendChild(s);
      }).then(function () {
        var A = window.BarcodeDetectionAPI;
        A.setZXingModuleOverrides({ locateFile: function (p, pre) { return /\.wasm$/.test(p) ? BD + 'zxing_reader.wasm' : pre + p; } });
        return new A.BarcodeDetector({ formats: FORMATS });
      });
    }).catch(function (e) { detP = null; throw e; });
    return detP;
  }
  function detectIn(src) {
    return detector().then(function (d) { return d.detect(src); }).then(function (list) {
      var c = (list || []).map(function (b) { return String(b.rawValue || '').replace(/\D/g, ''); }).filter(validCode);
      return c[0] || null;
    });
  }

  // ── viewfinder ──
  var sheet, stream, timer, busy, cur;
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function build() {
    sheet = el('div', 'lc-sheet');
    sheet.setAttribute('role', 'dialog'); sheet.setAttribute('aria-modal', 'true'); sheet.setAttribute('aria-labelledby', 'lc-title'); sheet.hidden = true;
    sheet.innerHTML =
      '<div class="lc-top"><b id="lc-title"></b><button type="button" class="lc-x" aria-label="Close camera">×</button></div>' +
      '<div class="lc-stage"><video playsinline muted autoplay></video><canvas class="lc-shot" hidden></canvas><div class="lc-frame" aria-hidden="true"><i></i><i></i><i></i><i></i></div>' +
      '<div class="lc-found" hidden></div></div>' +
      '<p class="lc-guide" aria-live="polite"></p>' +
      '<div class="lc-bar">' +
      '<button type="button" class="lc-alt">Choose a photo</button>' +
      '<button type="button" class="lc-snap" aria-label="Take photo"><span></span></button>' +
      '<button type="button" class="lc-torch" hidden aria-pressed="false">Light</button></div>' +
      '<div class="lc-bar lc-review" hidden><button type="button" class="lc-retake">Retake</button><button type="button" class="lc-use">Use this photo</button></div>';
    document.body.appendChild(sheet);
    sheet.querySelector('.lc-x').addEventListener('click', function () { close(); });
    sheet.querySelector('.lc-alt').addEventListener('click', function () { var o = cur; close(); if (o && o.onFallback) o.onFallback(); });
    sheet.querySelector('.lc-snap').addEventListener('click', snap);
    sheet.querySelector('.lc-retake').addEventListener('click', retake);
    sheet.querySelector('.lc-use').addEventListener('click', function () {
      var c = sheet.querySelector('.lc-shot'), o = cur, copy = document.createElement('canvas');
      copy.width = c.width; copy.height = c.height; copy.getContext('2d').drawImage(c, 0, 0);
      close(); if (o && o.onPhoto) o.onPhoto(copy);
    });
    sheet.querySelector('.lc-torch').addEventListener('click', function (e) {
      var t = stream && stream.getVideoTracks()[0], on = e.currentTarget.getAttribute('aria-pressed') !== 'true';
      if (t) t.applyConstraints({ advanced: [{ torch: on }] }).then(function () { e.currentTarget.setAttribute('aria-pressed', String(on)); }).catch(function () {});
    });
    sheet.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  }
  function frameRect() {
    // the guide box, in stage pixels (kept in step with the CSS sizes set in open())
    var st = sheet.querySelector('.lc-stage'), f = sheet.querySelector('.lc-frame');
    var sr = st.getBoundingClientRect(), fr = f.getBoundingClientRect();
    return { W: sr.width, H: sr.height, x: fr.left - sr.left, y: fr.top - sr.top, w: fr.width, h: fr.height };
  }
  // Copy the part of the video inside the guide (plus a small margin) at the camera's full resolution.
  function grab(margin, maxLong) {
    var v = sheet.querySelector('video'), vw = v.videoWidth, vh = v.videoHeight;
    if (!vw || !vh) return null;
    var r = frameRect(), s = Math.max(r.W / vw, r.H / vh), ox = (r.W - vw * s) / 2, oy = (r.H - vh * s) / 2;
    var m = margin || 0, x = (r.x - ox) / s - r.w / s * m, y = (r.y - oy) / s - r.h / s * m, w = r.w / s * (1 + 2 * m), h = r.h / s * (1 + 2 * m);
    x = Math.max(0, x); y = Math.max(0, y); w = Math.min(vw - x, w); h = Math.min(vh - y, h);
    var k = maxLong && Math.max(w, h) > maxLong ? maxLong / Math.max(w, h) : 1;
    var c = document.createElement('canvas'); c.width = Math.round(w * k); c.height = Math.round(h * k);
    c.getContext('2d').drawImage(v, x, y, w, h, 0, 0, c.width, c.height);
    return c;
  }
  function say(t) { sheet.querySelector('.lc-guide').textContent = t; }
  function scanLoop() {
    var last = null;
    function tick() {
      if (!cur || cur.mode !== 'barcode' || busy) return;
      var c = grab(0.08, 1280);
      if (!c) { timer = setTimeout(tick, 200); return; }
      busy = true;
      detectIn(c).then(function (code) {
        busy = false;
        if (!cur) return;
        // the same number twice in a row before accepting it: one frame can misread a bar
        if (code && code === last) {
          var f = sheet.querySelector('.lc-found'); f.textContent = code; f.hidden = false;
          if (navigator.vibrate) navigator.vibrate(60);
          var o = cur; setTimeout(function () { close(); if (o.onCode) o.onCode(code); }, 450);
          return;
        }
        last = code;
        timer = setTimeout(tick, code ? 60 : 180);
      }).catch(function (e) { busy = false; say(e.message || String(e)); });
    }
    say(MODES.barcode.guide + ' Loading the barcode reader…');
    detector().then(function () { if (cur) { say(MODES.barcode.guide); tick(); } }).catch(function (e) { say(e.message || String(e)); });
  }
  function snap() {
    var c = grab(0.04, 2400); if (!c) return;
    var shot = sheet.querySelector('.lc-shot'); shot.width = c.width; shot.height = c.height; shot.getContext('2d').drawImage(c, 0, 0);
    shot.hidden = false; sheet.querySelector('video').hidden = true; sheet.querySelector('.lc-frame').hidden = true;
    sheet.querySelector('.lc-bar').hidden = true; sheet.querySelector('.lc-review').hidden = false;
    say('Is the text sharp and complete inside the box? If not, retake.');
    sheet.querySelector('.lc-use').focus();
  }
  function retake() {
    sheet.querySelector('.lc-shot').hidden = true; sheet.querySelector('video').hidden = false; sheet.querySelector('.lc-frame').hidden = false;
    sheet.querySelector('.lc-bar').hidden = false; sheet.querySelector('.lc-review').hidden = true;
    say(MODES[cur.mode].guide);
  }
  function close() {
    clearTimeout(timer); timer = null; busy = false;
    if (stream) stream.getTracks().forEach(function (t) { t.stop(); }); stream = null;
    if (sheet) { sheet.hidden = true; sheet.querySelector('video').srcObject = null; }
    document.documentElement.classList.remove('lc-open');
    var o = cur; cur = null;
    if (o && o.returnFocus && o.returnFocus.focus) o.returnFocus.focus();
  }
  function supported() { return !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.isSecureContext); }
  // opts: { mode: 'barcode'|'ing'|'nf', onCode(code), onPhoto(canvas), onFallback(), returnFocus }
  function open(opts) {
    if (!supported()) { if (opts.onFallback) opts.onFallback(); return; }
    if (!sheet) build();
    cur = opts; var M = MODES[opts.mode];
    sheet.querySelector('#lc-title').textContent = M.title;
    sheet.querySelector('.lc-found').hidden = true;
    var f = sheet.querySelector('.lc-frame');
    f.className = 'lc-frame lc-' + opts.mode;
    sheet.style.setProperty('--lc-w', M.w); sheet.style.setProperty('--lc-ar', M.ar);
    sheet.querySelector('.lc-snap').hidden = opts.mode === 'barcode';
    sheet.querySelector('.lc-alt').textContent = opts.mode === 'barcode' ? 'Photo of the barcode' : 'Choose a photo';
    retake(); sheet.hidden = false; document.documentElement.classList.add('lc-open');
    sheet.querySelector('.lc-x').focus();
    say('Starting the camera…');
    navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: { ideal: 'environment' }, width: { ideal: 1920 }, height: { ideal: 1080 } } })
      .then(function (s) {
        if (!cur) { s.getTracks().forEach(function (t) { t.stop(); }); return; }
        stream = s; var v = sheet.querySelector('video'); v.srcObject = s;
        var t = s.getVideoTracks()[0], caps = t.getCapabilities ? t.getCapabilities() : {};
        sheet.querySelector('.lc-torch').hidden = !caps.torch;
        if (caps.focusMode && caps.focusMode.indexOf('continuous') >= 0) t.applyConstraints({ advanced: [{ focusMode: 'continuous' }] }).catch(function () {});
        return v.play().catch(function () {}).then(function () {
          say(M.guide);
          if (opts.mode === 'barcode') scanLoop();
        });
      })
      .catch(function (e) {
        var o = cur; close();
        if (o && o.onError) o.onError(e && e.name === 'NotAllowedError' ? 'Camera permission was not given. Allow the camera for this site in the browser settings, or choose a photo instead.' : 'The camera could not start. Choose a photo instead.');
        if (o && o.onFallback) o.onFallback();
      });
  }
  window.RCMLabelCam = { supported: supported, open: open, close: close, detectIn: detectIn, validCode: validCode, modes: MODES };
})();
