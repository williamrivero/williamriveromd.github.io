/* kidney-kitchen-tl.js: Tagalog for the interactive parts of Kidney Kitchen pages under /tl/kidney-kitchen/.
 * Source file (Dec 20 2026). The page's static text is already Tagalog (tools/kitchen/tl_build.py); this script
 * translates the text that kidney-kitchen.js writes at run time (labels, plate checks, cook mode, planner, grocery
 * list) from the dictionary inlined in the page (<script id="kk-tl-dict" type="application/json">):
 *   node: exact text -> Tagalog;  pat: [regex source, replacement] tried in order on text that has no exact match;
 *   sub: [regex source, replacement] phrase swaps inside a longer run-time line (cost lines), used only when node and pat
 *   have no answer;  tl: names of Kitchen pages built in Tagalog ('index' = landing), for run-time links.
 * Numbers are never translated, only the words around them. Text with no entry stays English.
 */
(function () {
  'use strict';
  var el = document.getElementById('kk-tl-dict');
  if (!el) return;
  var D;
  try { D = JSON.parse(el.textContent); } catch (e) { return; }
  var NODE = D.node || {}, PATS = (D.pat || []).map(function (p) { return [new RegExp('^' + p[0] + '$'), p[1]]; });
  var TLP = {}; (D.tl || []).forEach(function (n) { TLP[n] = 1; });
  var SUBS = (D.sub || []).map(function (p) { return [new RegExp(p[0], 'g'), p[1]]; });
  var ATTR = ['aria-label', 'title', 'placeholder', 'alt'];
  var SKIP = {SCRIPT: 1, STYLE: 1, TEXTAREA: 1, CODE: 1, svg: 1};
  // pattern replacement: $1..$9 take the captured text, itself translated when it is in the dictionary
  // (or, failing that, by a pattern of its own: egg phrases inside the egg-count notes)
  function fill(tpl, m, d) {
    return tpl.replace(/\$(\d)/g, function (_, n) {
      var g = m[+n] || '';
      if (NODE[g] != null) return NODE[g];
      if (g && (d || 0) < 6 && g !== m[0]) { var w = pat(g, (d || 0) + 1); if (w != null) return w; }
      return g;
    });
  }
  function pat(k, d) { for (var i = 0; i < PATS.length; i++) { var m = k.match(PATS[i][0]); if (m) return fill(PATS[i][1], m, d); } return null; }
  function one(k) {
    var v = NODE[k];
    if (v != null) return v;
    return pat(k, 0);
  }
  function tr(s) {
    var k = s.replace(/\s+/g, ' ').trim();
    if (!k || !/[A-Za-z]{2}/.test(k)) return null;
    var v = NODE[k];
    if (v == null) {
      for (var i = 0; i < PATS.length; i++) {
        var m = k.match(PATS[i][0]);
        if (m) { v = fill(PATS[i][1], m, 0); break; }
      }
    }
    if (v == null && /[.!?] +[*A-Z]/.test(k)) {  // several sentences in one text: translate each one that is known
      var parts = k.split(/(?<=[.!?]) +(?=[*A-Z(])/), done = 0;
      for (var p = 0; p < parts.length; p++) { var w = one(parts[p]); if (w != null) { parts[p] = w; done++; } }
      if (done) v = parts.join(' ');
    }
    if (v == null && SUBS.length) {  // phrase swaps (cost lines built from many parts)
      var w = k;
      for (var j = 0; j < SUBS.length; j++) w = w.replace(SUBS[j][0], SUBS[j][1]);
      if (w !== k) v = w;
    }
    if (v == null || v === k) return null;
    var lead = s.match(/^\s*/)[0], tail = s.match(/\s*$/)[0];
    return lead + v + tail;
  }
  function skipped(n) {
    for (var p = n.parentNode; p && p.nodeType === 1; p = p.parentNode) {
      if (SKIP[p.nodeName] || p.getAttribute('translate') === 'no' || p.id === 'kk-tl-dict') return true;
    }
    return false;
  }
  function doText(n) {
    if (skipped(n)) return;
    var v = tr(n.nodeValue);
    if (v != null) n.nodeValue = v;
  }
  function doEl(e) {
    if (e.nodeType !== 1 || SKIP[e.nodeName]) return;
    for (var i = 0; i < ATTR.length; i++) {
      var a = e.getAttribute(ATTR[i]);
      if (a) { var v = tr(a); if (v != null) e.setAttribute(ATTR[i], v.trim()); }
    }
    if (e.nodeName === 'INPUT' && (e.type === 'button' || e.type === 'submit') && e.value) { var w = tr(e.value); if (w != null) e.value = w.trim(); }
    // run-time links to English Kitchen pages that also exist in Tagalog (planner, sample week). A link marked hreflang="en"
    // is a deliberate way back to English (the English | Tagalog switch): rewriting it left readers stuck in Tagalog (Dec 23 2026).
    if (e.nodeName === 'A' && e.getAttribute('hreflang') !== 'en') {
      var h = e.getAttribute('href'), m = h && h.match(/^\/kidney-kitchen\/([a-z0-9-]*)(#.*)?$/);
      if (m && TLP[m[1] || 'index']) e.setAttribute('href', '/tl/kidney-kitchen/' + m[1] + (m[2] || ''));
    }
  }
  function walk(root) {
    if (root.nodeType === 3) { doText(root); return; }
    if (root.nodeType !== 1 || SKIP[root.nodeName]) return;
    doEl(root);
    var tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT, null);
    var n;
    while ((n = tw.nextNode())) { if (n.nodeType === 3) doText(n); else doEl(n); }
  }
  var busy = false;
  var mo = new MutationObserver(function (list) {
    if (busy) return;
    busy = true;
    for (var i = 0; i < list.length; i++) {
      var m = list[i];
      if (m.type === 'characterData') doText(m.target);
      else if (m.type === 'attributes') doEl(m.target);
      else for (var j = 0; j < m.addedNodes.length; j++) walk(m.addedNodes[j]);
    }
    mo.takeRecords();
    busy = false;
  });
  function start() {
    walk(document.body);
    mo.observe(document.body, {childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTR});
  }
  // alert/confirm/prompt text and copied grocery text pass through window.RCMKitchenTL.t
  window.RCMKitchenTL = {t: function (s) { var v = tr(String(s)); return v == null ? s : v; }};
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
