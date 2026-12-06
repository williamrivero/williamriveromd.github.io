'use strict';
const assert = require('assert');
const A = require('../kasama/assets/art.js');
const IDS = 'title glass bottle pillbox scale kitchen table jeepney unitdoor chair clock crossword callbutton nurse stairs classroom evening dawn pile waiting hands tomorrow'.split(' ');
const OK = ['#1f3864','#1a6b72','#c55a11','#2e6b3e','#92710a','#faf7f0','#e9d8a6','#f3c9a8','#bfd9d2'];
assert.deepStrictEqual(A.ids, IDS);
const count = (s, re) => (s.match(re) || []).length;
for (const id of IDS) {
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
console.log('kasama_art: ' + IDS.length + ' scenes ok');
