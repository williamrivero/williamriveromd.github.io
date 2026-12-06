'use strict';
const assert = require('assert');
const fs = require('fs'), path = require('path');
const A = require('../kasama/assets/art.js');
let SC = { ids: [] };
try { SC = require('../kasama/assets/scenes.js'); } catch (e) { /* no pictures yet */ }
const SCENES = path.join(__dirname, '..', 'kasama', 'assets', 'scenes');
const IDS = 'title glass bottle pillbox scale kitchen table jeepney unitdoor chair clock crossword callbutton nurse stairs classroom evening dawn pile waiting hands tomorrow'.split(' ');
const OK = ['#1f3864','#1a6b72','#c55a11','#2e6b3e','#92710a','#faf7f0','#e9d8a6','#f3c9a8','#bfd9d2'];
const OVERLAY = 'glass pillbox kitchen table jeepney unitdoor chair clock crossword evening dawn pile'.split(' ');
const TWIN_OK = 'title bottle scale callbutton nurse stairs classroom waiting hands tomorrow'.split(' ');
assert.deepStrictEqual(A.ids, IDS);
assert.deepStrictEqual(A.overlays.slice().sort(), OVERLAY.slice().sort(), 'overlay scenes');
const TW = SC.twins || [];
TW.forEach(id => assert.ok(TWIN_OK.includes(id) && SC.ids.includes(id), 'twin is a people scene with a picture: ' + id));
const count = (s, re) => (s.match(re) || []).length;
SC.ids.forEach(id => assert.ok(IDS.includes(id), 'scenes.js lists a known id: ' + id));
for (const id of IDS) {
  const raster = SC.ids.includes(id);
  assert.strictEqual(A.isRaster(id), raster, id + ' isRaster');
  if (raster) {
    for (const f of [id + '.webp', id + '-line.webp']) {
      const p = path.join(SCENES, f);
      assert.ok(fs.existsSync(p), f + ' exists');
      assert.ok(fs.statSync(p).size < 200 * 1024, f + ' under 200 KB');
    }
    for (const color of [0, 1, 2]) {
      const s = A.svg(id, { color });
      assert.ok(s.startsWith('<svg') && s.includes('viewBox="0 0 400 300"') && s.includes('role="img"') && /class="k-raster( k-twin)?"/.test(s), id + ' raster svg shell');
      assert.ok(/aria-label="[^"]+"/.test(s), id + ' aria-label');
      const twin = TW.includes(id);
      assert.strictEqual(A.isTwin(id), twin, id + ' isTwin');
      const imgs = s.match(/<image [^>]*>/g) || [];
      const n1 = color === 0 ? 1 : 2;
      assert.strictEqual(imgs.length, twin ? 2 * n1 : n1, id + ' image count at color ' + color);
      assert.ok(imgs[n1 - 1].includes('class="k-ink k-img') && imgs[n1 - 1].includes('href="assets/scenes/' + id + '-line.webp"'), id + ' line layer last of frame A');
      if (color) {
        assert.ok(imgs[0].includes('href="assets/scenes/' + id + '.webp"') && imgs[0].includes('k-wash k-img'), id + ' wash layer');
        assert.strictEqual(imgs[0].includes('k-half'), color === 1, id + ' k-half only at color 1');
      }
      assert.ok(imgs.every(t => t.includes('width="400"') && t.includes('height="300"') && t.includes('preserveAspectRatio="xMidYMid meet"')), id + ' image box');
      assert.strictEqual(twin, s.includes('k-twin'), id + ' k-twin class only on twins');
      if (twin) {
        imgs.slice(0, n1).forEach(t => assert.ok(t.includes('k-fa') && /\shref=/.test(t), id + ' frame A loads at once'));
        const b = imgs.slice(n1);
        b.forEach(t => assert.ok(t.includes('k-fb') && !/\shref=/.test(t) && /data-href="assets\/scenes\/[a-z]+-b(-line)?\.webp"/.test(t), id + ' frame B has no href until armed'));
        assert.ok(b[b.length - 1].includes('-b-line.webp') && (color === 0 || b[0].includes('-b.webp')), id + ' frame B layers');
      } else assert.ok(!/k-fa|k-fb/.test(s), id + ' no frame classes without a twin');
      const groups = s.match(/<g class="k-move k-ov[^>]*>/g) || [];
      assert.strictEqual(groups.length, OVERLAY.includes(id) ? 1 : 0, id + ' overlay group count');
      if (groups.length) {
        assert.ok(groups[0].includes('k-ov-' + id), id + ' overlay class');
        const g = s.slice(s.indexOf('<g class="k-move'));
        assert.ok(g.endsWith('</g></svg>') && count(g, /<g[ >]/g) === (id === 'clock' ? 2 : 1), id + ' overlay is the last element');
        assert.ok(Buffer.byteLength(g) < 1500, id + ' overlay size ' + Buffer.byteLength(g));
        assert.ok(!/<(image|use|filter|animate|set)/.test(g), id + ' overlay is plain shapes');
        assert.ok(/stroke-width="(0\.[6-9]|1(\.\d+)?)"/.test(g), id + ' overlay has a thin ink stroke');
        (g.match(/#[0-9a-fA-F]{3,8}\b/g) || []).forEach(c => assert.ok(OK.includes(c.toLowerCase()), id + ' overlay color ' + c));
        if (color === 0) (g.match(/#[0-9a-fA-F]{3,8}\b/g) || []).forEach(c => assert.strictEqual(c.toLowerCase(), '#1f3864', id + ' overlay is ink only at color 0'));
      }
      assert.ok(!/<style|<script|<text|\sid=/i.test(s), id + ' raster forbidden markup');
      const rest = s.replace(/<g class="k-move[\s\S]*<\/g><\/svg>$/, '</svg>');
      assert.ok(!/<path|<g[ >]|<circle|<ellipse/.test(rest), id + ' raster has no shapes outside the overlay');
    }
    continue;
  }
  for (const color of [0, 1, 2]) {
    const s = A.svg(id, { color });
    assert.ok(s.startsWith('<svg'), id + ' starts with <svg');
    assert.ok(s.includes('viewBox="0 0 400 300"'), id + ' viewBox');
    assert.ok(/aria-label="[^"]+"/.test(s), id + ' aria-label');
    assert.ok(s.includes('role="img"'), id + ' role');
    const ink = s.match(/<[^>]*class="k-ink"[^>]*>/g) || [];
    assert.ok(ink.length >= 4, id + ' has >=4 k-ink');
    ink.forEach(t => assert.ok(t.includes('pathLength="1"'), id + ' pathLength'));
    const wash = count(s, /class="k-wash"/g);
    if (color === 0) assert.strictEqual(wash, 0, id + ' color 0 has no wash');
    if (color === 1) assert.strictEqual(wash, 1, id + ' color 1 has one wash');
    if (color === 2) assert.ok(wash >= 2, id + ' color 2 has >=2 washes');
    assert.ok(count(s, /class="k-move"/g) <= 1, id + ' at most one k-move');
    assert.ok(!/<style|<script|<image|<text|\sid=/i.test(s), id + ' forbidden markup');
    (s.match(/#[0-9a-fA-F]{3,8}\b/g) || []).forEach(c => assert.ok(OK.includes(c.toLowerCase()), id + ' color ' + c));
    assert.ok(Buffer.byteLength(s) < 6144, id + ' size ' + Buffer.byteLength(s));
  }
  assert.strictEqual(count(A.svg(id, { color: 2 }), /class="k-move"/g), 1, id + ' has its move');
}
assert.throws(() => A.svg('nope', { color: 0 }));
console.log('kasama_art: ' + IDS.length + ' scenes ok (' + SC.ids.length + ' raster, ' + OVERLAY.length + ' overlays, ' + TW.length + ' twins)');
