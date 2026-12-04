/* tts-lexicon.js: medical pronunciation dictionary for the Listen player (Dec 4 2026, Dr. Rivero: the reader said
 * "syncope" wrong; he asked for a medical pronunciation dictionary so the voices say medical words correctly).
 *
 * The data is data/pronunciation-lexicon.json (built by tools/tts/build_lexicon.py from data/pronunciation-house.json
 * and the Telnyx open medical pronunciation dictionary, CC BY 4.0). The Listen builds (tools/academy/apply_listen.py,
 * tools/journal_club/apply_study_tools.py) bundle this file and write the compact data into the placeholder below, so
 * the dictionary travels inside the fingerprinted player script and works offline wherever the player does.
 *
 * Only the SPOKEN text is changed, at the moment a sentence is spoken: the page text, the sentence map and the
 * highlights are never touched.
 *   RCMLex.device(text)  -> text for the device voices (Web Speech): words replaced by a respelling ("sing-kuh-pee")
 *   RCMLex.piper(text)   -> {text, segs} for the natural (Piper) voices: segs is [{t:"plain text"} | {p:"IPA", t:"fallback"}];
 *                           the Piper worker turns {p} into phonemes directly (espeak-ng IPA), so the model hears the
 *                           exact pronunciation; {t} goes through the normal espeak phonemizer
 * Matching: whole words only (never inside another word), case-insensitive unless the entry is case-sensitive
 * (acronyms), plus a plain plural or possessive ("-s", "'s") unless the entry says not to.
 * Source file: edit this, then run tools/academy/apply_listen.py and tools/journal_club/apply_study_tools.py.
 *
 * Data credit: includes data from the Telnyx Medical Pronunciation Dictionary
 * (https://github.com/team-telnyx/medical-pronunciation-dictionary), (c) 2026 Telnyx, Inc., licensed CC BY 4.0
 * (https://creativecommons.org/licenses/by/4.0/); filtered and converted for this site (see data/pronunciation/NOTICE.md).
 */
(function (root) {
  "use strict";
  var DATA = "__RCM_TTS_LEXICON__";   // replaced at build time by the compact lexicon {v, langs:{en:[[term, flags, device, ipa, piperText]]}}

  var BOUND = "[\\p{L}\\p{N}]";
  function esc(s) { return s.replace(/[.*+?^${}()|[\]\\\/]/g, "\\$&"); }

  function compile(rows) {
    var byKey = {}, ci = [], cs = [];
    (rows || []).forEach(function (r) {
      var e = { term: r[0], cs: !!(r[1] & 1), noPl: !!(r[1] & 2), dev: r[2] || null, ipa: r[3] || null, ptext: r[4] || null };
      if (!e.dev && !e.ipa && !e.ptext) return;
      var key = e.cs ? e.term : e.term.toLowerCase();
      byKey[(e.cs ? "s:" : "i:") + key] = e;
      (e.cs ? cs : ci).push(e.term);
    });
    function rx(list, flags) {
      if (!list.length) return null;
      list.sort(function (a, b) { return b.length - a.length; });      // longest first: "hemodiafiltration" before "hemodia..."
      // (?<!letter|digit) term (plural/possessive)? (?!letter|digit)
      return new RegExp("(?<!" + BOUND + ")(" + list.map(esc).join("|") + ")((?:['’]s|s)?)(?!" + BOUND + ")", flags);
    }
    return { byKey: byKey, ci: rx(ci, "giu"), cs: rx(cs, "gu") };
  }

  var LANGS = {}, cur = null;
  function load(data) {
    LANGS = {}; cur = null;
    if (!data || typeof data !== "object" || !data.langs) return;
    Object.keys(data.langs).forEach(function (l) { LANGS[l] = compile(data.langs[l]); });
  }
  function lang() {
    if (cur) return cur;
    var l = "en";
    try { l = (document.documentElement.lang || "en").toLowerCase().split("-")[0]; } catch (e) {}
    return LANGS[l] || LANGS.en || null;
  }

  // Every dictionary hit in text, left to right, overlaps resolved in favor of the earlier (then longer) match.
  function hits(text, L) {
    var out = [];
    [L.cs, L.ci].forEach(function (re) {
      if (!re) return;
      re.lastIndex = 0;
      var m;
      while ((m = re.exec(text))) {
        var e = L.byKey[(re === L.cs ? "s:" : "i:") + (re === L.cs ? m[1] : m[1].toLowerCase())];
        if (!e) continue;
        var suf = m[2] || "";
        // a plural "s" only when the entry allows it and the word does not already end in s ("diuresis" + "s" is no word)
        if (/^s$/i.test(suf) && (e.noPl || /s$/i.test(e.term))) continue;   // "diuresiss": not ours
        out.push({ a: m.index, b: m.index + m[0].length, e: e, suf: suf });
      }
    });
    out.sort(function (x, y) { return x.a - y.a || (y.b - y.a) - (x.b - x.a); });
    var res = [], end = -1;
    out.forEach(function (h) { if (h.a >= end) { res.push(h); end = h.b; } });
    return res;
  }

  var VOICELESS = /(?:p|t|k|f|θ)$/;
  var SIBILANT = /(?:s|z|ʃ|ʒ|tʃ|dʒ)$/;
  function ipaSuffix(ipa, suf) {                                    // cat -> cats /s/, dog -> dogs /z/, dose -> doses /ᵻz/
    if (!suf) return ipa;
    var base = ipa.replace(/[ˈˌː]+$/, "");
    return ipa + (SIBILANT.test(base) ? "ᵻz" : VOICELESS.test(base) ? "s" : "z");
  }
  function textSuffix(t, suf) { return suf ? t + (suf.length > 1 ? "'s" : "s") : t; }

  function device(text) {
    var L = lang(); if (!L || !text) return text;
    var out = "", at = 0;
    hits(text, L).forEach(function (h) {
      if (!h.e.dev) return;
      out += text.slice(at, h.a) + textSuffix(h.e.dev, h.suf); at = h.b;
    });
    return at ? out + text.slice(at) : text;
  }

  function piper(text) {
    var L = lang(); if (!L || !text) return { text: text, segs: null };
    var segs = [], flat = "", at = 0, any = false;
    function plain(s) { if (!s) return; flat += s; if (segs.length && segs[segs.length - 1].t !== undefined && !segs[segs.length - 1].p) segs[segs.length - 1].t += s; else segs.push({ t: s }); }
    hits(text, L).forEach(function (h) {
      var e = h.e;
      if (!e.ipa && !e.ptext) return;
      plain(text.slice(at, h.a)); at = h.b; any = true;
      var fallback = e.ptext ? textSuffix(e.ptext, h.suf) : text.slice(h.a, h.b);
      if (e.ipa) { segs.push({ p: ipaSuffix(e.ipa, h.suf), t: fallback }); flat += fallback; }
      else plain(fallback);
    });
    if (!any) return { text: text, segs: null };
    plain(text.slice(at));
    var hasIpa = segs.some(function (s) { return s.p; });
    return { text: flat, segs: hasIpa ? segs : null };
  }

  load(typeof DATA === "object" ? DATA : (root && root.RCM_TTS_LEX) || null);
  var api = { load: load, device: device, piper: piper, setLang: function (l) { cur = LANGS[l] || null; }, size: function () {
    var n = 0; Object.keys(LANGS).forEach(function (l) { n += Object.keys(LANGS[l].byKey).length; }); return n; } };
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.RCMLex = api;
})(typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : this);
