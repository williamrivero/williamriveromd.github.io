#!/usr/bin/env python3
"""
tests/symptom_checker_parity.py — the flyout's triage must equal the full page's, always.

Loads guides/symptom-checker.html in Chromium (Playwright), injects the flyout engine (the SC-ENGINE block of
assets/symptom-checker-widget.js) and data/symptom-checker.json, and compares:

  1. Rule level, exhaustive: every symptom x every modifier combination (radio: none or one option; checkbox: every
     subset) x all 256 context combinations: the page's own RULES[key](s, ctx) against the engine (band AND reason).
  2. Page level, through the page's real controls (checkboxes, radios, onCtxChange/recompute, the banner and the
     "What triggered this" list): every symptom x every modifier combination x 12 representative context sets, every
     pair of symptoms x 12 context sets, and 4,000 random multi-symptom scenarios. Compared: band and the ordered
     list of triggers (tier label + reason), which also covers the combo escalations and hidden (context-only) cards.

Exit 1 on any mismatch. Usage: python3 tests/symptom_checker_parity.py   (serves the repo on a free local port)
"""
import functools
import http.server
import json
import re
import sys
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SRC = (ROOT / "assets" / "symptom-checker-widget.js").read_text(encoding="utf-8")
ENGINE = re.search(r"/\*SC-ENGINE-START\*/(.*?)/\*SC-ENGINE-END\*/", SRC, re.S).group(1)
DATA = json.loads((ROOT / "data" / "symptom-checker.json").read_text(encoding="utf-8"))

HARNESS = ENGINE + r"""
window.__parity = function (D, nRandom) {
  var CTX = D.contexts.map(function (c) { return c.id; });
  var KEYS = []; D.groups.forEach(function (g) { KEYS = KEYS.concat(g.symptoms); });
  var NAME = {1:'ROUTINE',2:'URGENT',3:'SAMEDAY',4:'ER'};
  var fails = [], counts = {rule: 0, page: 0}, bands = {0:0,1:0,2:0,3:0,4:0};

  function subsets(arr) { var out = [[]]; arr.forEach(function (x) { out = out.concat(out.map(function (s) { return s.concat([x]); })); }); return out; }
  function modCombos(key) {          // every way to answer the modifier questions of one symptom
    var combos = [{}];
    D.symptoms[key].mods.forEach(function (m) {
      var vals = m.options.map(function (o) { return o.value; });
      var choices = m.type === 'radio' ? [[]].concat(vals.map(function (v) { return [v]; })) : subsets(vals);
      var next = [];
      combos.forEach(function (c) { choices.forEach(function (ch) { var d = JSON.parse(JSON.stringify(c)); if (ch.length) d[m.name] = ch; next.push(d); }); });
      combos = next;
    });
    return combos;
  }
  function ctxFromMask(mask) { var c = {}; CTX.forEach(function (id, i) { if (mask & (1 << i)) c[id] = true; }); return c; }

  // ── 1. rule level ──
  KEYS.forEach(function (key) {
    modCombos(key).forEach(function (mods) {
      for (var mask = 0; mask < 256; mask++) {
        var ctx = ctxFromMask(mask);
        var vals = {}; Object.keys(mods).forEach(function (k) { vals[k] = mods[k].slice(); });
        var page = RULES[key]({ mods: vals }, ctx);
        var picked = {}; picked[key] = { mods: mods };
        var eng = scTriage(D, ctx, picked).results.filter(function (r) { return r.key === key; })[0];
        var show = D.symptoms[key].showIf;
        if (show && !show.some(function (c) { return ctx[c]; })) { if (eng) fails.push(['rule-hidden', key, mods, ctx]); continue; }
        counts.rule++;
        if (!eng || eng.tier !== page.tier || eng.reason !== page.reason)
          fails.push(['rule', key, mods, ctx, page, eng]);
      }
    });
  });

  // ── 2. page level, through the real controls ──
  var MODINPUT = {};   // modName -> value -> input element
  document.querySelectorAll('.sym-mod-row').forEach(function (row) {
    var m = row.dataset.modName; MODINPUT[m] = {};
    row.querySelectorAll('input').forEach(function (i) { MODINPUT[m][i.value] = i; });
  });
  function runPage(ctx, picked) {
    document.querySelectorAll('#checker input').forEach(function (i) { i.checked = false; });
    document.querySelectorAll('.ctx-check input').forEach(function (cb) { cb.checked = !!ctx[cb.dataset.ctx]; });
    Object.keys(picked).forEach(function (key) {
      document.getElementById('sym-' + key + '-cb').checked = true;
      var mods = picked[key].mods;
      Object.keys(mods).forEach(function (m) { mods[m].forEach(function (v) { MODINPUT[m][v].checked = true; }); });
    });
    onCtxChange();                     // the page's own: unticks hidden cards, then recompute()
    var b = document.getElementById('triageBanner');
    var detail = document.getElementById('outDetail');
    var tier = !detail.innerHTML ? 0 : b.classList.contains('tb-er') ? 4 : b.classList.contains('tb-sameday') ? 3 :
               b.classList.contains('tb-urgent') ? 2 : 1;
    var trig = [].map.call(detail.querySelectorAll('.out-triggers > div'), function (d) { return d.textContent; });
    return { tier: tier, trig: trig };
  }
  function check(ctx, picked, tag) {
    var copy = JSON.parse(JSON.stringify(picked));
    var p = runPage(ctx, copy);
    var e = scTriage(D, ctx, picked);
    var et = e.results.slice().sort(function (a, b) { return b.tier - a.tier; }).map(function (r) { return NAME[r.tier] + ' — ' + r.reason; });
    counts.page++; bands[e.tier]++;
    if (p.tier !== e.tier || JSON.stringify(p.trig) !== JSON.stringify(et)) fails.push([tag, ctx, picked, p, { tier: e.tier, trig: et }]);
  }
  var CTXSETS = [[], ['hd'], ['pd'], ['ckd'], ['dm'], ['htn'], ['hf'], ['tx'], ['preg'], ['hd', 'dm'], ['pd', 'dm', 'tx'], CTX]
    .map(function (l) { var c = {}; l.forEach(function (x) { c[x] = true; }); return c; });
  KEYS.forEach(function (key) {
    modCombos(key).forEach(function (mods) {
      CTXSETS.forEach(function (ctx) { var p = {}; p[key] = { mods: mods }; check(ctx, p, 'single'); });
    });
  });
  for (var i = 0; i < KEYS.length; i++) for (var j = i + 1; j < KEYS.length; j++) {
    CTXSETS.forEach(function (ctx) { var p = {}; p[KEYS[i]] = { mods: {} }; p[KEYS[j]] = { mods: {} }; check(ctx, p, 'pair'); });
  }
  var seed = 12345; function rnd() { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; }
  for (var n = 0; n < nRandom; n++) {
    var ctx = ctxFromMask(Math.floor(rnd() * 256)), picked = {};
    var k = 1 + Math.floor(rnd() * 6);
    for (var q = 0; q < k; q++) {
      var key = KEYS[Math.floor(rnd() * KEYS.length)], combos = modCombos(key);
      picked[key] = { mods: combos[Math.floor(rnd() * combos.length)] };
    }
    check(ctx, picked, 'random');
  }
  return { fails: fails.slice(0, 20), nfail: fails.length, counts: counts, bands: bands };
};
"""


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main():
    srv = serve()
    url = f"http://127.0.0.1:{srv.server_address[1]}/guides/symptom-checker.html"
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda r: r.abort())   # no network beyond the local server
        page.goto(url, wait_until="domcontentloaded")
        page.add_script_tag(content=HARNESS)
        out = page.evaluate("([D, n]) => window.__parity(D, n)", [DATA, 4000])
        b.close()
    srv.shutdown()
    c = out["counts"]
    print(f"rule level: {c['rule']:,} symptom x modifier x context checks")
    print(f"page level: {c['page']:,} scenarios through the page's own controls; bands reached {out['bands']}")
    if errors:
        print("page errors:", errors[:5])
    if out["nfail"]:
        print(f"FAIL: {out['nfail']} mismatches; first ones:")
        for f in out["fails"]:
            print("  ", json.dumps(f, ensure_ascii=False)[:600])
        sys.exit(1)
    print("PASS: the flyout engine matches the page 100%")


if __name__ == "__main__":
    main()
