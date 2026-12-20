/* Kidney Kitchen: sample week page (/kidney-kitchen/sample-week).
   Day totals use the Kitchen's own label math (window.RCMKitchen.compute) and daily targets (window.RCMNutri.targets),
   so they match the recipe labels and the "Plan my week" planner. "Put this week in My week" writes rcm-kitchen-plan
   ({days:[[slug x3] x7], people, hd}; Monday first; breakfast, lunch, dinner = the planner's calendar meal slots),
   keeps the previous plan in rcm-kitchen-plan-prev for undo, and opens /kidney-kitchen/#week. */
(function () {
  var PLAN_KEY = 'rcm-kitchen-plan', PREV_KEY = 'rcm-kitchen-plan-prev', PROF_KEY = 'rcm-ckd-nutri-profile';
  var EX = {
    nd: { stage: 'g4', weight: 60, height: 158, sex: 'F', age: 58, serumK: 5.6, serumP: 5.0 },
    hd: { stage: 'hd', weight: 60, height: 158, sex: 'F', age: 58, serumK: 5.6, serumP: 5.8, urineOutput: 200 }
  };
  var box = document.querySelector('[data-kkw-week]'); if (!box) return;
  var WEEK = JSON.parse(box.getAttribute('data-kkw-week'));
  function jget(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }
  function jset(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  function fmt(n) { return Math.round(n).toLocaleString('en-US'); }
  function myProfile() { var o = jget(PROF_KEY); return o && o.p && o.p.stage ? o.p : null; }
  function plateOf(p) { return p && /^(hd|pd)$/i.test(String(p.stage)) ? 'hd' : 'nd'; }
  var mine = myProfile(), plate = mine ? plateOf(mine) : 'nd';

  function render() {
    var K = window.RCMKitchen, N = window.RCMNutri, D = window.RCMKitchenData;
    document.querySelectorAll('[data-kkw-plate]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-kkw-plate') === plate)); });
    if (!K || !N || !D) return;
    var prof = (mine && plateOf(mine) === plate) ? mine : EX[plate], t = K.targets ? K.targets(prof) : N.targets(prof);
    var lim = { potassium: t.potassium && t.potassium.restrict ? t.potassium.max : null, phosphorus: t.phosphorus && t.phosphorus.restrict ? t.phosphorus.max : null,
      sodium: t.sodium ? t.sodium.max : null, protein: t.protein ? t.protein.hi : null };
    WEEK.forEach(function (list, d) {
      var tot = { potassium: 0, phosphorus: 0, sodium: 0, protein: 0 }, unk = false;
      list.forEach(function (slug) {
        var r = D.recipes[slug]; if (!r) { unk = true; return; }
        var c = K.compute(r, plate, true);
        Object.keys(tot).forEach(function (k) { tot[k] += c.t[k]; if (c.unk[k] && c.unk[k].length) unk = true; });
      });
      var el = document.querySelector('[data-kkw-day="' + d + '"] [data-kkw-tot]'); if (!el) return;
      el.innerHTML = [['potassium', 'K', 'mg'], ['phosphorus', 'P', 'mg'], ['sodium', 'Na', 'mg'], ['protein', 'Protein', 'g']].map(function (x) {
        var v = tot[x[0]], L = lim[x[0]], pct = L ? v / L : 0, cls = !L ? '' : pct > 0.85 ? 'high' : pct > 0.6 ? 'caution' : 'ok';
        return '<span class="kk-wm ' + cls + '" title="' + (L ? 'Daily target ' + fmt(L) + ' ' + x[2] : 'No set limit') + '"><b>' + x[1] + '</b> ' + (unk ? 'at least ' : '') + fmt(v) + (L ? ' / ' + fmt(L) : '') + ' ' + x[2] + '</span>';
      }).join('');
    });
    var n = document.querySelector('[data-kkw-note]');
    if (n) n.textContent = 'Each day adds up one ' + (plate === 'hd' ? 'dialysis' : 'pre-dialysis') + ' plate of each dish with 1 cup of rice, against ' +
      (prof === mine ? 'your daily targets from your kidney profile' : 'the daily targets of an example patient (' + (plate === 'hd' ? 'on hemodialysis' : 'CKD stage 4') + ', 60 kg, potassium 5.6)') +
      '. Same numbers as the recipe labels. Amber means over 60% of a daily target, red over 85%, so leave room for snacks and drinks.';
  }

  function msg(t) { document.querySelectorAll('[data-kkw-msg]').forEach(function (m) { m.innerHTML = t; }); }
  function count(p) { return p && Array.isArray(p.days) ? p.days.reduce(function (a, d) { return a + (d ? d.length : 0); }, 0) : 0; }
  function syncUndo() { var pv = jget(PREV_KEY); document.querySelectorAll('[data-kkw-undo]').forEach(function (b) { b.hidden = !(pv && count(pv)); }); }
  function load() {
    var cur = jget(PLAN_KEY), people = cur && cur.people || 2, hd = cur && cur.hd || 0;
    if (count(cur)) jset(PREV_KEY, cur);
    if (!jset(PLAN_KEY, { days: WEEK.map(function (d) { return d.slice(); }), people: people, hd: hd })) { msg('Could not save on this device. Private browsing may block saving.'); return; }
    location.href = '/kidney-kitchen/#week';
  }
  function undo() {
    var pv = jget(PREV_KEY); if (!pv) return;
    jset(PLAN_KEY, pv); localStorage.removeItem(PREV_KEY); syncUndo();
    msg('Your previous week is back. <a href="/kidney-kitchen/#week">Open My week</a>');
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-kkw-load],[data-kkw-undo],[data-kkw-plate]'); if (!b) return;
    if (b.hasAttribute('data-kkw-load')) load();
    else if (b.hasAttribute('data-kkw-undo')) undo();
    else { plate = b.getAttribute('data-kkw-plate'); render(); }
  });
  var cur = jget(PLAN_KEY);
  if (count(cur)) msg('You already have ' + count(cur) + ' dish' + (count(cur) === 1 ? '' : 'es') + ' in My week. Putting this week in replaces them; you can bring them back from this page.');
  syncUndo(); render();
})();
