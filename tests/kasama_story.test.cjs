'use strict';
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const KS = require('../kasama/assets/engine.js');
const story = require('../kasama/assets/story.js');

const SCENES = 'title glass bottle pillbox scale kitchen table jeepney unitdoor chair clock crossword callbutton nurse stairs classroom evening dawn pile waiting hands tomorrow'.split(' ');
const TASKS = 'glass pills scale cook ride clock crossword call stairs mark pile wait hold'.split(' ');
const GUIDES = ['fluid-management-dialysis', 'sodium-salt-reduction-ckd', 'dry-weight-determination', 'kidney-brain-axis-cognitive-dysfunction-ckd', 'dialysis-cramps-stasis-pigmentation', 'post-dialysis-fatigue', 'ckd-mental-health-sleep', 'caregiver-guide-ckd', 'starting-dialysis-new-beginning'];
const CUES = 'tap page sip glass pour rattle lid scale chop sizzle engine coins door hum chime tick pencil bell step sigh birds buzz water hold motifthin motiffull'.split(' ');

assert.deepStrictEqual(KS.validate(story, SCENES, TASKS, GUIDES, CUES), []);

const expected = [
  ['umaga', 'Umaga', 'Morning', 'ising'], ['gamot', 'Gamot', 'Pills', 'ising'],
  ['timbangan', 'Timbangan', 'The scale', 'ising'], ['noon', 'Noon', 'Before', 'ising'],
  ['biyahe', 'Biyahe', 'The ride', 'ising'], ['makina', 'Makina', 'The machine', 'ising'],
  ['pulikat', 'Pulikat', 'The cramp', 'ising'], ['hagdan', 'Hagdan', 'The stairs', 'ising'],
  ['kasama', 'Kasama', 'Companion', 'liza'], ['bukas', 'Bukas', 'Tomorrow', 'liza']];
assert.strictEqual(story.chapters.length, 10);
expected.forEach((e, i) => {
  const ch = story.chapters[i];
  assert.deepStrictEqual([ch.id, ch.title, ch.sub, ch.player], e);
  assert.strictEqual(ch.n, i + 1);
  assert.ok(ch.beats.length >= 6 && ch.beats.length <= 16, ch.id + ' has ' + ch.beats.length + ' beats');
  assert.ok(ch.beats.some(b => b.type === 'task'), ch.id + ' has a task');
});

// modes: "then" only in the noon chapter and the classroom flashback
story.chapters.slice(0, 8).forEach(ch => ch.beats.forEach(b => {
  if (b.type !== 'task') return;
  const then = ch.id === 'noon' || b.scene === 'classroom';
  assert.strictEqual(b.mode, then ? 'then' : 'now', ch.id + ' ' + b.task);
}));
const noon = story.chapters[3];
assert.ok(noon.beats.filter(b => b.type === 'task').every(b => b.mode === 'then'));

// Liza is never named in chapters 1 to 8
story.chapters.slice(0, 8).forEach(ch => ch.beats.forEach(b => assert.notStrictEqual(b.who, 'liza', ch.id)));

// cards
assert.deepStrictEqual(story.cards.map(c => c.id), ['thirst', 'weight', 'thinking', 'pills', 'session', 'cramps', 'after', 'mood', 'partners']);
story.chapters.slice(0, 8).forEach(ch => assert.ok(story.cards.some(c => c.chapters.includes(ch.id)), 'no card for ' + ch.id));
story.cards.forEach(c => {
  assert.ok(c.guide === null || GUIDES.includes(c.guide));
  if (c.guide) assert.ok(fs.existsSync(path.join(__dirname, '..', 'guides', c.guide + '.html')), c.guide);
});

// bukas choice
const bukas = story.chapters[9];
const choices = bukas.beats.filter(b => b.type === 'choice');
assert.strictEqual(choices.length, 1);
assert.strictEqual(choices[0].pick, 2);
assert.strictEqual(choices[0].options.length, 5);
story.chapters.slice(0, 9).forEach(ch => assert.ok(!ch.beats.some(b => b.type === 'choice')));

// cues
story.chapters.forEach((ch, i) => {
  const cues = ch.beats.map(b => b.cue).filter(Boolean);
  assert.ok(new Set(cues).size >= 2, ch.id + ' needs two different cues');
  const n = i + 1;
  if ([1, 2, 3, 5, 6, 7, 8].includes(n)) assert.strictEqual(ch.beats[0].cue, 'motifthin', ch.id + ' opens on motifthin');
  if (ch.id === 'noon' || ch.id === 'bukas') assert.strictEqual(ch.beats[ch.beats.length - 1].cue, 'motiffull', ch.id + ' ends on motiffull');
});

// text rules and size
const texts = [];
story.chapters.forEach(ch => ch.beats.forEach(b => {
  ['text', 'prompt', 'sr', 'done'].forEach(k => { if (b[k]) texts.push(b[k]); });
  if (b.options) b.options.forEach(o => texts.push(o.text));
}));
const beatWords = texts.join(' ').split(/\s+/).filter(Boolean).length;
assert.ok(beatWords >= 900 && beatWords <= 1800, 'word count ' + beatWords);
const all = JSON.stringify(story);
assert.ok(!/\d+(\.\d+)?\s?(mL|L|kg|g|mg|mcg|mmol|mEq|lbs?)\b/.test(all), 'unit figure found');
assert.ok(!/roger|stranger|non-?compliant/i.test(all), 'banned word');
assert.ok(story.note === 'A story about living with dialysis. Ten short chapters, about 25 minutes. Some moments are meant to feel frustrating.');
assert.ok(story.fiction && story.closing.title && story.closing.text);

console.log('kasama story: all assertions passed; ' + beatWords + ' beat words');
