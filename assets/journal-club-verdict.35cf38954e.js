/* Journal Club: "My verdict" recorder (Nov 30 2026, Dr. Rivero: appraise it first, then compare).
   The form is written into each appraisal's "Appraise it first" box (#appraise-first) by
   tools/journal_club/apply_study_tools.py, so nothing moves when this script loads. Before reading the appraisal,
   the reader records a verdict (the section's own labels), an optional certainty and an optional one-line reason.
   Saved in this browser's localStorage only (key rcm-jc-verdict:<slug>); nothing is sent anywhere.
   After saving, a side-by-side comparison shows the reader's verdict next to the verdict and certainty ratings
   ALREADY STATED ON THE PAGE (read from the hero badge and the certainty table at run time; nothing is hard-coded).

   Source file: edit assets/journal-club-verdict.js, then run python3 tools/journal_club/apply_study_tools.py,
   which writes the fingerprinted copy (assets/journal-club-verdict.<hash>.js) and tags the appraisal pages.
   Never link the unhashed file. */
(function () {
  'use strict';
  var box = document.getElementById('appraise-first');
  var form = box && box.querySelector('form.jcv-form');
  if (!form || !window.localStorage) return;

  var SLUG = location.pathname.split('/').pop().replace(/\.html$/, '') || 'index';
  var KEY = 'rcm-jc-verdict:' + SLUG;
  var LABEL = { chg: 'Practice-changing', inf: 'Practice-informing', pro: 'Promising, not ready', hyp: 'Hypothesis-generating', ew: 'Evidence watch' };
  var CERT = { h: 'High', m: 'Moderate', l: 'Low', vl: 'Very low' };
  var sum = box.querySelector('.jcv-sum'), sumT = box.querySelector('.jcv-sum-t'), cmp = box.querySelector('.jcv-cmp');
  var msg = form.querySelector('.jcv-msg');

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function txt(n) { return n ? n.textContent.replace(/\s+/g, ' ').trim() : ''; }
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } }
  function fmtDate(iso) {
    try { return new Date(iso).toLocaleDateString('en-US', { month: 'long', day: 'numeric', year: 'numeric' }); } catch (e) { return ''; }
  }

  /* Our verdict and certainty, as already written on the page */
  function ours() {
    var badge = document.querySelector('.a-hero .vd');
    var key = '';
    if (badge) Object.keys(LABEL).forEach(function (k) { if (badge.classList.contains(k)) key = k; });
    var scope = badge && badge.parentElement.getAttribute('data-primary-verdict-scope') || '';
    var additional = [];
    document.querySelectorAll('.a-hero .vd[data-verdict-scope]').forEach(function (b) {
      if (b !== badge) additional.push({ label: txt(b), cls: b.className, scope: b.getAttribute('data-verdict-scope') });
    });
    var certs = [];
    document.querySelectorAll('main .cert').forEach(function (c) {
      if (c.closest('#appraise-first')) return;
      var tr = c.closest('tr');
      if (tr) {
        var first = tr.querySelector('td,th');
        certs.push({ what: txt(first), level: txt(c), cls: c.className });
      } else {                                   // an inline rating: "<span class=cert>Low certainty</span> for ...;"
        var after = '', n = c.nextSibling;
        while (n && after.length < 160) { after += n.textContent; if (/[;.]/.test(n.textContent)) break; n = n.nextSibling; }
        after = after.split(/[;]|\.\s/)[0].replace(/\s+/g, ' ').trim();
        certs.push({ what: after.replace(/^for\s+/i, ''), level: txt(c), cls: c.className });
      }
    });
    var trust = document.getElementById('trust') || document.getElementById('lessons') || document.getElementById('bottom-line');
    return { key: key, label: badge ? txt(badge) : '', badge: badge, scope: scope, additional: additional, certs: certs, trust: trust };
  }

  function summaryText(v) {
    return 'Your verdict: ' + (LABEL[v.v] || '') + (v.c ? ' · ' + CERT[v.c] + ' certainty' : '') + (v.at ? ' · ' + fmtDate(v.at) : '');
  }

  function renderCmp(v) {
    var o = ours();
    var same = o.key && v.v === o.key;
    var ourCerts = o.certs.length
      ? '<ul class="jcv-cl">' + o.certs.map(function (c) {
          return '<li><span class="' + esc(c.cls) + '">' + esc(c.level) + '</span>' + (c.what ? ' <span class="jcv-cw">' + esc(c.what) + '</span>' : '') + '</li>';
        }).join('') + '</ul>'
      : '<p class="jcv-none">This page gives no certainty rating.</p>';
    var trustLink = o.trust ? ' <a href="#' + o.trust.id + '">' + (o.trust.id === 'trust' ? 'See How far to trust it' : 'See the reasoning') + '</a>.' : '';
    cmp.innerHTML =
      '<h3 class="jcv-h" tabindex="-1">Your verdict and ours</h3>' +
      '<div class="jcv-grid">' +
        '<div class="jcv-col"><p class="jcv-who">You</p>' +
          '<p><span class="jcv-badge jcv-' + esc(v.v) + '">' + esc(LABEL[v.v] || '') + '</span></p>' +
          '<p class="jcv-lab">Certainty</p><p>' + (v.c ? '<span class="jcv-badge jcv-c">' + CERT[v.c] + '</span>' : '<span class="jcv-none">Not recorded</span>') + '</p>' +
          (v.r ? '<p class="jcv-lab">Your reason</p><p class="jcv-r">' + esc(v.r) + '</p>' : '') +
        '</div>' +
        '<div class="jcv-col"><p class="jcv-who">This appraisal</p>' +
          '<p>' + (o.label ? '<span class="vd ' + esc(o.key) + '">' + esc(o.label) + '</span>' : '<span class="jcv-none">No verdict label</span>') + '</p>' +
          (o.scope ? '<p>' + esc(o.scope) + '</p>' : '') +
          o.additional.map(function (b) { return '<p><span class="' + esc(b.cls) + '">' + esc(b.label) + '</span></p><p>' + esc(b.scope) + '</p>'; }).join('') +
          '<p class="jcv-lab">Certainty, as rated on this page</p>' + ourCerts +
        '</div>' +
      '</div>' +
      '<p class="jcv-note2">' + (same ? 'You chose the same label. ' : 'You chose a different label. ') +
        'Disagreement is fine: the reasons matter more than the label. Compare your reasoning with ours.' + trustLink + '</p>' +
      '<div class="jcv-act"><button type="button" class="jcv-btn" data-jcv-act="edit">Change my verdict</button>' +
      '<button type="button" class="jcv-btn jcv-ghost" data-jcv-act="hide">Hide comparison</button>' +
      '<button type="button" class="jcv-btn jcv-ghost jcv-del" data-jcv-act="del">Delete my verdict</button></div>';
    cmp.hidden = false;
    box.classList.add('jcv-open');
  }

  function showSaved(v, open) {
    box.classList.add('jcv-has');
    sumT.textContent = summaryText(v);
    if (open) { renderCmp(v); var h = cmp.querySelector('.jcv-h'); if (h) h.focus({ preventScroll: true }); }
    else { cmp.hidden = true; box.classList.remove('jcv-open'); }
  }
  function showForm(v) {
    box.classList.remove('jcv-has', 'jcv-open');
    cmp.hidden = true;
    form.reset();
    if (v) {
      var a = form.querySelector('input[name="jcv-v"][value="' + v.v + '"]'); if (a) a.checked = true;
      var b = form.querySelector('input[name="jcv-c"][value="' + v.c + '"]'); if (b) b.checked = true;
      form.querySelector('input[name="jcv-r"]').value = v.r || '';
    }
    msg.textContent = '';
    var first = form.querySelector('input[name="jcv-v"]:checked') || form.querySelector('input[name="jcv-v"]');
    if (first) first.focus({ preventScroll: true });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = form.querySelector('input[name="jcv-v"]:checked');
    if (!v) { msg.textContent = 'Pick a verdict first. Certainty and the reason are optional.'; form.querySelector('input[name="jcv-v"]').focus(); return; }
    var c = form.querySelector('input[name="jcv-c"]:checked');
    var rec = { v: v.value, c: c ? c.value : '', r: form.querySelector('input[name="jcv-r"]').value.trim().slice(0, 160), at: new Date().toISOString() };
    try { localStorage.setItem(KEY, JSON.stringify(rec)); }
    catch (x) { msg.textContent = 'Could not save: this browser’s storage is full or blocked.'; return; }
    showSaved(rec, true);
  });

  box.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-jcv-act]');
    if (!b) return;
    var act = b.getAttribute('data-jcv-act'), v = load();
    if (act === 'show') { if (v) { renderCmp(v); cmp.querySelector('.jcv-h').focus({ preventScroll: true }); } }
    else if (act === 'hide') { cmp.hidden = true; box.classList.remove('jcv-open'); box.querySelector('[data-jcv-act="show"]').focus({ preventScroll: true }); }
    else if (act === 'edit') showForm(v);
    else if (act === 'del') {
      if (!b.getAttribute('data-armed')) {               // two-tap confirm instead of a blocking dialog
        b.setAttribute('data-armed', '1'); b.textContent = 'Tap again to delete';
        setTimeout(function () { b.removeAttribute('data-armed'); b.textContent = 'Delete my verdict'; }, 3000);
        return;
      }
      try { localStorage.removeItem(KEY); } catch (x) {}
      showForm(null);
    }
  });

  var saved = load();
  if (saved && LABEL[saved.v]) showSaved(saved, false);
  else box.classList.remove('jcv-has');
})();
