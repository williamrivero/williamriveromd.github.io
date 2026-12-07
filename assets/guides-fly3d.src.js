/* Guides hero: 3D page flythrough, WebGL layer (Dec 7 2026, Dr. Rivero: Canva-style "3D elements").
   Source file. Bundled with three.js by `python3 tools/guides/flythrough.py --bundle` (needs THREE_DIR with
   node_modules/three and esbuild) into assets/guides-fly3d.<hash>.js. Never edit the hashed copy.

   The flat CSS cards in .glfly stay in the page: they are the no-JavaScript, still (reduced motion, Dim, E-paper,
   data saver, print) and keyboard view, and the inline controller in guides/index.html owns the position P,
   timing, Pause, hold-on-hover and off-screen pausing. This layer only draws: every time the controller places
   the cards it calls r._3d(P), and this file renders one frame of real 3D pages (paper with a slight curl,
   lit and shaded) at the same positions. A click on a page opens its guide. */
import {
  WebGLRenderer, Scene, PerspectiveCamera, Color, Fog, Group, Mesh, PlaneGeometry, MeshStandardMaterial,
  MeshBasicMaterial, CanvasTexture, SRGBColorSpace, DirectionalLight, HemisphereLight, AmbientLight, Raycaster,
  Vector2, BackSide, PMREMGenerator, ACESFilmicToneMapping
} from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

(function () {
  var r = document.querySelector('.glfly');
  if (!r || r._3dReady) return;
  r._3dReady = true;
  var st = r.querySelector('.glfly-stage');
  var cards = [].slice.call(r.querySelectorAll('.glfly-card'));
  var N = cards.length;
  var renderer;
  try {
    renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'low-power' });
  } catch (e) { return; }
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.75));
  renderer.outputColorSpace = SRGBColorSpace;
  renderer.toneMapping = ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  var cv = renderer.domElement;
  cv.className = 'glfly-3d';
  cv.setAttribute('aria-hidden', 'true');

  var scene = new Scene();
  scene.fog = new Fog(new Color('#0d2532'), 7, 17);
  var pm = new PMREMGenerator(renderer);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.add(new HemisphereLight(0xdff7f3, 0x0b1f2b, 0.55));
  scene.add(new AmbientLight(0xffffff, 0.15));
  var key = new DirectionalLight(0xfff2dc, 1.9);
  key.position.set(-3, 4, 6);
  scene.add(key);
  var rim = new DirectionalLight(0x8edbd0, 1.1);
  rim.position.set(4, -1, -3);
  scene.add(rim);

  var cam = new PerspectiveCamera(36, 1, 0.1, 60);
  cam.position.set(0, 0, 2.9);

  /* page: portrait sheet 1 x 1.32, curled a little along its width */
  var PW = 1.0, PH = 1.32, GAP = 2.6;
  function sheet() {
    var g = new PlaneGeometry(PW, PH, 24, 1);
    var p = g.attributes.position;
    for (var i = 0; i < p.count; i++) {
      var x = p.getX(i);
      p.setZ(i, -0.10 * Math.pow(x / (PW / 2), 2) + 0.03 * Math.sin((x / PW + 0.5) * Math.PI));
    }
    g.computeVertexNormals();
    return g;
  }
  var geo = sheet();
  var backMat = new MeshStandardMaterial({ color: 0xe9e4d8, roughness: 0.92, metalness: 0, side: BackSide });
  var shadowTex = (function () {
    var c = document.createElement('canvas'); c.width = c.height = 128;
    var x = c.getContext('2d'), gr = x.createRadialGradient(64, 64, 8, 64, 64, 62);
    gr.addColorStop(0, 'rgba(0,0,0,.55)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    x.fillStyle = gr; x.fillRect(0, 0, 128, 128);
    var t = new CanvasTexture(c); return t;
  })();

  function wrapLines(ctx, text, maxW) {
    var words = text.split(' '), lines = [], line = '';
    words.forEach(function (w) {
      var t = line ? line + ' ' + w : w;
      if (ctx.measureText(t).width > maxW && line) { lines.push(line); line = w; } else line = t;
    });
    if (line) lines.push(line);
    return lines;
  }
  var logo = new Image(); logo.src = '/brand/care-loop-v2/master/rcm-horizontal-color.svg';

  function paint(card, tex) {
    var W = 600, H = 792, c = tex.image, x = c.getContext('2d');
    x.fillStyle = '#fbfaf6'; x.fillRect(0, 0, W, H);
    var img = card.querySelector('img');
    var m = 34, iw = W - m * 2, ih = Math.round(iw * 252 / 480);
    x.fillStyle = '#dfe7e9'; x.fillRect(m, m, iw, ih);
    if (img && img.complete && img.naturalWidth) x.drawImage(img, m, m, iw, ih);
    var tag = card.querySelector('.glfly-tag small'), ttl = card.dataset.title || '';
    var y = m + ih + 46;
    x.fillStyle = '#1a6b72';
    x.font = '800 19px Inter, system-ui, sans-serif';
    x.fillText(((tag && tag.textContent) || '').toUpperCase().split('').join(String.fromCharCode(8202)), m, y);
    y += 44;
    x.fillStyle = '#0f2233';
    x.font = '800 38px Inter, system-ui, sans-serif';
    wrapLines(x, ttl, iw).slice(0, 3).forEach(function (l) { x.fillText(l, m, y); y += 46; });
    y += 8;
    x.fillStyle = '#d6dde2';
    for (var i = 0; i < 4 && y < H - 120; i++) { x.fillRect(m, y, i === 3 ? iw * 0.55 : iw, 11); y += 26; }
    x.fillStyle = '#c9a227'; x.fillRect(m, H - 86, 64, 6);
    if (logo.complete && logo.naturalWidth) {
      var lh = 34, lw = lh * logo.naturalWidth / logo.naturalHeight;
      x.drawImage(logo, m, H - 62, lw, lh);
    }
    x.fillStyle = '#1a6b72'; x.font = '800 22px Inter, system-ui, sans-serif';
    var rd = 'Read guide →'; x.fillText(rd, W - m - x.measureText(rd).width, H - 36);
    tex.needsUpdate = true;
  }

  var pages = cards.map(function (card) {
    var c = document.createElement('canvas'); c.width = 600; c.height = 792;
    var tex = new CanvasTexture(c);
    tex.colorSpace = SRGBColorSpace;
    tex.anisotropy = Math.min(4, renderer.capabilities.getMaxAnisotropy());
    var front = new Mesh(geo, new MeshStandardMaterial({ map: tex, roughness: 0.78, metalness: 0, envMapIntensity: 0.6 }));
    var back = new Mesh(geo, backMat);
    var sh = new Mesh(new PlaneGeometry(PW * 1.5, PH * 1.4), new MeshBasicMaterial({ map: shadowTex, transparent: true, depthWrite: false, opacity: 0.6 }));
    sh.position.set(0.08, -0.1, -0.22);
    var g = new Group(); g.add(sh); g.add(back); g.add(front);
    g.userData = { card: card, tex: tex, front: front };
    scene.add(g);
    paint(card, tex);
    var im = card.querySelector('img');
    if (im && !im.complete) im.addEventListener('load', function () { paint(card, tex); need(); }, { once: true });
    if (im && im.loading === 'lazy') im.loading = 'eager';
    return g;
  });
  logo.onload = function () { pages.forEach(function (g) { paint(g.userData.card, g.userData.tex); }); need(); };
  if (document.fonts && document.fonts.load) {
    Promise.all([document.fonts.load('800 38px Inter'), document.fonts.load('800 19px Inter')]).then(function () {
      pages.forEach(function (g) { paint(g.userData.card, g.userData.tex); }); need();
    }).catch(function () {});
  }

  var P = 0, t0 = performance.now(), dirty = true, hover = -1;
  function wrap(d) { d = ((d % N) + N) % N; return d > N - 1.2 ? d - N : d; }
  function layout(now) {
    var s = (now - t0) / 1000, still = r.classList.contains('is-paused') || (r.closest('.gl-hero') || r).classList.contains('rcm-fx-still');
    var n = ((Math.round(P) % N) + N) % N;
    pages.forEach(function (g, i) {
      var d = wrap(i - P), side = i % 2 ? 1 : -1, up = (i % 3 - 1), k;
      var bob = still ? 0 : Math.sin(s * 0.9 + i * 1.7) * 0.035;
      if (d < 0) {
        k = -d;
        g.position.set(side * k * 2.4, up * 0.25 - k * 0.2 + bob, k * GAP * 0.9);
        g.rotation.set(0.05, side * (0.15 + k * 0.9), side * k * 0.08);
      } else {
        var f = Math.min(1, d);
        g.position.set(side * (0.95 * f + 0.22 * Math.max(0, d - 1)), up * 0.32 * f + bob, -d * GAP);
        g.rotation.set(-0.04 * f, side * -0.42 * f + (still ? 0 : Math.sin(s * 0.6 + i) * 0.04), side * 0.035 * f);
      }
      g.visible = d < 4.2 && d > -1.05;
      var on = i === n && Math.abs(P - Math.round(P)) < 0.08;
      var tgt = on ? 1.06 : (i === hover ? 1.03 : 1);
      g.scale.setScalar(g.scale.x + (tgt - g.scale.x) * 0.2);
      g.userData.front.material.emissive && g.userData.front.material.emissive.setRGB(on ? 0.04 : 0, on ? 0.035 : 0, on ? 0.02 : 0);
    });
    cam.position.x = Math.sin(s * 0.23) * (still ? 0 : 0.12);
    cam.position.y = 0.08 + Math.sin(s * 0.31) * (still ? 0 : 0.06);
    cam.lookAt(0, 0, -2);
  }
  var f = 0;
  function frame(now) {
    f = 0;
    layout(now);
    renderer.render(scene, cam);
    dirty = false;
  }
  function need() { if (!f) f = requestAnimationFrame(frame); }
  function size() {
    var w = st.clientWidth, h = st.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    cam.aspect = w / h;
    cam.fov = w < 420 ? 40 : 36;
    cam.updateProjectionMatrix();
    need();
  }
  if ('ResizeObserver' in window) new ResizeObserver(size).observe(st); else addEventListener('resize', size);

  /* clicks and hover: raycast to the page meshes */
  var ray = new Raycaster(), v = new Vector2();
  function hit(e) {
    var b = cv.getBoundingClientRect();
    v.set(((e.clientX - b.left) / b.width) * 2 - 1, -((e.clientY - b.top) / b.height) * 2 + 1);
    ray.setFromCamera(v, cam);
    var hs = ray.intersectObjects(pages.filter(function (g) { return g.visible; }).map(function (g) { return g.userData.front; }));
    for (var i = 0; i < hs.length; i++) {
      var g = hs[i].object.parent;
      if (wrap(pages.indexOf(g) - P) < 2.6 && wrap(pages.indexOf(g) - P) > -0.4) return pages.indexOf(g);
    }
    return -1;
  }
  cv.addEventListener('pointermove', function (e) { var h = hit(e); if (h !== hover) { hover = h; cv.style.cursor = h > -1 ? 'pointer' : ''; need(); } });
  cv.addEventListener('pointerleave', function () { hover = -1; cv.style.cursor = ''; need(); });
  cv.addEventListener('click', function (e) { var h = hit(e); if (h > -1) location.href = cards[h].href; });

  /* hand-off from the CSS layer */
  r._3d = function (p) { P = p; need(); };
  r._3dOff = function () { r.classList.remove('is-3d'); };
  r._3dOn = function () { r.classList.add('is-3d'); size(); };
  st.appendChild(cv);
  r.classList.add('is-3d');
  size();
  if (typeof r._3dSync === 'function') r._3dSync();
})();
