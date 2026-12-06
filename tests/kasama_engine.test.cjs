'use strict';
const assert = require('assert');
const KS = require('../kasama/assets/engine.js');

const story = { chapters: [
  { id: 'a', n: 1, beats: [{ type: 'line', text: 'a1' }, { type: 'line', text: 'a2' }] },
  { id: 'b', n: 2, beats: [{ type: 'line', text: 'b1' }] },
  { id: 'c', n: 3, beats: [{ type: 'line', text: 'c1' }, { type: 'line', text: 'c2' }] }
] };

// flatten keeps order
const flat = KS.flatten(story);
assert.deepStrictEqual(flat.map(f => f.beat.text), ['a1', 'a2', 'b1', 'c1', 'c2']);
assert.deepStrictEqual(flat.map(f => f.chapter), [1, 1, 2, 3, 3]);
assert.deepStrictEqual(flat.map(f => f.index), [0, 1, 0, 0, 1]);

// advance and guard
let t = 1000;
const run = KS.createRun(story, null, { now: () => t });
assert.strictEqual(run.chapter(), 1);
assert.strictEqual(run.beat().text, 'a1');
assert.ok(run.atChapterStart());
assert.strictEqual(run.advance(), true);
assert.strictEqual(run.beat().text, 'a2');
assert.ok(!run.atChapterStart());
t += 100;
assert.strictEqual(run.advance(), false, 'second call inside 250 ms is refused');
assert.strictEqual(run.beat().text, 'a2', 'no movement on a refused advance');
t += 200;
assert.strictEqual(run.advance(), true);
assert.strictEqual(run.beat().text, 'b1');
assert.strictEqual(run.chapter(), 2);
assert.ok(run.atChapterStart());

// goto and highest
run.goto(3);
assert.strictEqual(run.chapter(), 3);
assert.strictEqual(run.beat().text, 'c1');
assert.strictEqual(run.highest(), 3);
run.goto(1);
assert.strictEqual(run.beat().text, 'a1');
assert.strictEqual(run.highest(), 3, 'highest never decreases');

// finished
run.goto(3);
t += 300; assert.strictEqual(run.advance(), true);
assert.strictEqual(run.finished(), false);
t += 300; assert.strictEqual(run.advance(), true);
assert.strictEqual(run.finished(), true);
t += 300; assert.strictEqual(run.advance(), false, 'nothing after the last beat');

// resume from saved
const r2 = KS.createRun(story, { chapter: 2 }, { now: () => t });
assert.strictEqual(r2.chapter(), 2);
assert.strictEqual(r2.highest(), 2);
const r3 = KS.createRun(story, { chapter: 99 }, { now: () => t });
assert.strictEqual(r3.chapter(), 1, 'bad saved chapter is ignored');

// resolver
let c = 0;
const r = KS.resolver({ maxAttempts: 3, maxMs: 20000, now: () => c });
assert.strictEqual(r.done(), false);
assert.strictEqual(r.attempt(), false);
assert.strictEqual(r.attempt(), false);
assert.strictEqual(r.attempt(), true);
assert.strictEqual(r.done(), true);
c = 0;
const r4 = KS.resolver({ maxAttempts: 3, maxMs: 20000, now: () => c });
assert.strictEqual(r4.done(), false);
c = 20000;
assert.strictEqual(r4.expired(), true);
assert.strictEqual(r4.done(), true, 'done by time with zero attempts');
assert.throws(() => KS.resolver({ maxAttempts: 6 }));
assert.throws(() => KS.resolver({ maxAttempts: 2 }));
assert.throws(() => KS.resolver({ maxAttempts: 3, maxMs: 20001 }));

// storage
const bad = { getItem() { throw new Error('blocked'); }, setItem() { throw new Error('blocked'); } };
assert.deepStrictEqual(KS.load(bad), { chapter: 1, sound: true });
assert.strictEqual(KS.save(bad, { chapter: 2, sound: false }), false);
const mem = {}; const good = { getItem: k => (k in mem ? mem[k] : null), setItem: (k, v) => { mem[k] = v; } };
assert.strictEqual(KS.save(good, { chapter: 4, sound: false }), true);
assert.deepStrictEqual(KS.load(good), { chapter: 4, sound: false });
assert.deepStrictEqual(JSON.parse(mem['kasama-progress-v1']), { chapter: 4, sound: false });
mem['kasama-progress-v1'] = 'not json';
assert.deepStrictEqual(KS.load(good), { chapter: 1, sound: true });

console.log('kasama engine: all assertions passed');
