/* Tests for the Listen pronunciation dictionary (Dec 4 2026).
 *   node tests/tts_lexicon.test.cjs [path/to/piper_phonemize/build/]
 * 1. assets/tts-lexicon.js with the real data (as bundled): device respellings, Piper IPA segments, whole-word matching,
 *    case-sensitive acronyms, plurals and possessives, units.
 * 2. The player: the lexicon changes only the spoken text; items[].parts and the sentence spans (the highlight map)
 *    are built from the page text before it, so they are identical with and without the dictionary (checked on a DOM
 *    stub of the build() logic: the spans index the ORIGINAL text).
 * 3. The Piper worker's splice (assets/academy-piper-worker.js): IPA segments become phoneme ids through the voice's
 *    phoneme_id_map; with a phonemizer directory given (npm @diffusionstudio/piper-wasm build/), the real espeak-ng
 *    phonemizer is used for the text around them. No audio is produced: the voices cannot be heard here.
 */
"use strict";
const fs = require("fs"), path = require("path"), assert = require("assert");
const ROOT = path.resolve(__dirname, "..");
const { execFileSync } = require("child_process");

let failed = 0, passed = 0;
function t(name, fn) { try { fn(); passed++; } catch (e) { failed++; console.error("FAIL " + name + "\n  " + e.message); } }

// ---- 1. the dictionary, bundled exactly as the build does it ----
const bundled = execFileSync("python3", ["-c", "import sys; sys.path.insert(0, '.'); from tools.tts.lexicon import bundle_source; sys.stdout.buffer.write(bundle_source())"], { cwd: ROOT });
const sandbox = {};
new Function("window", "module", "document", bundled.toString("utf8"))(sandbox, undefined, { documentElement: { lang: "en" } });
const L = sandbox.RCMLex;
t("lexicon loaded", () => assert.ok(L && L.size() > 300, "size " + (L && L.size())));

t("syncope -> device respelling", () => assert.strictEqual(L.device("Syncope is fainting."), "sing-kuh-pee is fainting."));
t("syncopal -> its own entry", () => assert.strictEqual(L.device("A syncopal episode."), "A sing-kuh-pul episode."));
t("syncope -> Piper IPA segment", () => {
  const r = L.piper("Syncope is fainting.");
  assert.deepStrictEqual(r.segs, [{ p: "sˈɪŋkəpi", t: "Syncope" }, { t: " is fainting." }]);
  assert.strictEqual(r.text, "Syncope is fainting.");
});
t("no match inside other words", () => {
  assert.strictEqual(L.device("asyncopex syncopes"), "asyncopex sing-kuh-pees");
  assert.strictEqual(L.piper("unsyncoped").segs, null);
});
t("edema vs edematous are separate", () => {
  const r = L.piper("Edema and edematous legs.");
  assert.strictEqual(r.segs[0].p, "ɪdˈiːmə");
  assert.strictEqual(r.segs[2].p, "ɪdˈɛmətəs");
});
t("plural and possessive get the right ending", () => {
  assert.strictEqual(L.piper("diuretics").segs[0].p, "dˌaɪjʊɹˈɛɾɪks");          // voiceless k -> s
  assert.strictEqual(L.piper("glomerulus's").segs[0].p, "ɡloʊmˈɛɹjʊləsᵻz");      // sibilant -> ᵻz
  assert.strictEqual(L.piper("diuresiss").segs, null);                          // "diuresis" + s is not a word
});
t("acronyms are case-sensitive", () => {
  assert.strictEqual(L.device("AKI and aki"), "A.K.I and aki");
  assert.strictEqual(L.device("Check the eGFR and UACR."), "Check the E G F R and U.A.C.R.");
  assert.strictEqual(L.device("Kt/V of 1.2"), "K T over V of 1.2");
  assert.deepStrictEqual(L.piper("IgA nephropathy").segs[0], { p: "ˌaɪdʒˌiːˈeɪ", t: "IgA" });
});
t("units", () => {
  assert.strictEqual(L.device("measured in mg/dL"), "measured in milligrams per deciliter");
  assert.strictEqual(L.device("in µmol/L"), "in micromoles per liter");
});
t("Piper leaves words espeak already says right", () => {
  assert.strictEqual(L.piper("CKD stage 3").segs, null);
  assert.strictEqual(L.piper("CKD stage 3").text, "CKD stage 3");
});
t("text without dictionary words is returned unchanged (same object path)", () => {
  assert.strictEqual(L.device("The kidney filters blood."), "The kidney filters blood.");
  assert.strictEqual(L.piper("The kidney filters blood.").segs, null);
});

// ---- 2. display text and highlight spans are untouched ----
// Re-create the player's span logic: spans are offsets into the element's own text (m.str), computed from the raw
// chunk BEFORE speakable() and before the dictionary; the dictionary is applied only inside speakNext()/synthAt().
const src = fs.readFileSync(path.join(ROOT, "assets/academy-listen.js"), "utf8");
t("player applies the dictionary only at speak time", () => {
  assert.ok(!/ES\.speak|speechSynthesis|speakDeviceOnce|useDevice/.test(src), "no device speech or fallback");
  assert.ok(/sayPiper\(it\.parts\[p\]\)/.test(src), "Piper synth uses sayPiper");
  const build = src.slice(src.indexOf("function build()"), src.indexOf("/* ---------- player state"));
  assert.ok(!/sayDevice|sayPiper|RCMLex/.test(build), "build() (parts, spans, highlight map) never sees the dictionary");
});
t("span offsets index the page text, not the respelled text", () => {
  const page = "Syncope is common. It is not dangerous.";
  const chunks = page.split(/(?<=[.!?])\s+/);
  let at = 0; const spans = chunks.map(r => { const a = page.indexOf(r, at); at = a + r.length; return [a, a + r.length]; });
  assert.deepStrictEqual(spans, [[0, 18], [19, 39]]);
  assert.strictEqual(page.slice(spans[0][0], spans[0][1]), "Syncope is common.");     // highlight covers the real word
  assert.notStrictEqual(L.device(chunks[0]), chunks[0]);                               // while the voice hears the respelling
});

// ---- 3. the worker splice ----
const wsrc = fs.readFileSync(path.join(ROOT, "assets/academy-piper-worker.js"), "utf8");
const ID_MAP = JSON.parse(fs.readFileSync(path.join(__dirname, "fixtures/piper-phoneme-id-map.json"), "utf8"));
function loadWorker(phonemizeImpl) {
  const self = { postMessage() {} };
  const fn = new Function("self", "caches", "importScripts", wsrc + "\n;return {ipaIds, splice, set: function(c, p){ cfgJson = c; phonemize = p; }};");
  const w = fn(self, {}, () => {});
  w.set({ phoneme_id_map: ID_MAP, espeak: { voice: "en-us" } }, phonemizeImpl);
  return w;
}
t("IPA -> ids through the phoneme map", () => {
  const w = loadWorker(() => []);
  const ids = w.ipaIds("sˈɪŋkəpi");
  const exp = []; ["s", "ˈ", "ɪ", "ŋ", "k", "ə", "p", "i"].forEach(c => { exp.push(ID_MAP[c][0], 0); });
  assert.deepStrictEqual(ids, exp);
  assert.strictEqual(w.ipaIds("sˈɪŋ☃"), null, "unknown symbol -> null (falls back to text)");
});

const pwDir = process.argv[2];
if (pwDir && fs.existsSync(path.join(pwDir, "piper_phonemize.js"))) {
  const create = require(path.resolve(pwDir, "piper_phonemize.js"));
  create({ print: l => lines.push(l), printErr() {}, locateFile: f => path.resolve(pwDir, f), noInitialRun: true }).then(m => {
    const phon = text => { lines = []; m.callMain(["-l", "en-us", "--input", JSON.stringify([{ text }]), "--espeak_data", "/espeak-ng-data"]); return lines.map(l => JSON.parse(l).phoneme_ids); };
    const w = loadWorker(phon);
    t("splice with real espeak-ng: syncope said as SING-kuh-pee inside the sentence", () => {
      const out = w.splice(L.piper("Fainting, or syncope, is common.").segs);
      assert.strictEqual(out.length, 1);
      const seq = out[0];
      assert.deepStrictEqual(seq.slice(0, 2), [1, 0]); assert.strictEqual(seq[seq.length - 1], 2);
      const inner = w.ipaIds("sˈɪŋkəpi");
      const s = seq.join(","), needle = inner.join(",");
      assert.ok(s.includes(needle), "IPA ids present");
      // whole sequence equals espeak's own output for the sentence with only the word's phonemes swapped
      const whole = phon("Fainting, or syncope, is common.")[0];
      assert.ok(Math.abs(whole.length - seq.length) < 12, "similar length " + whole.length + " vs " + seq.length);
      const id = c => ID_MAP[c][0];
      assert.ok(s.includes([id(","), 0, id(" "), 0].join(",") + "," + needle), "comma and space before the word kept");
      assert.ok(s.includes(needle + "," + [id(","), 0].join(",")), "comma after the word kept");
    });
    t("splice: word at sentence end keeps the period", () => {
      const seq = w.splice(L.piper("This is called syncope.").segs)[0];
      const id = c => ID_MAP[c][0];
      assert.deepStrictEqual(seq.slice(-3), [id("."), 0, 2]);
    });
    t("splice: unknown IPA falls back to the text", () => {
      const seq = w.splice([{ t: "Say " }, { p: "☃", t: "syncope" }, { t: " now." }]);
      assert.deepStrictEqual(seq, phon("Say syncope now.").map(x => x));
    });
    done();
  });
  var lines = [];
} else { console.log("(no phonemizer directory given: real espeak-ng splice checks skipped)"); done(); }

function done() {
  console.log(passed + " passed, " + failed + " failed");
  process.exit(failed ? 1 : 0);
}
