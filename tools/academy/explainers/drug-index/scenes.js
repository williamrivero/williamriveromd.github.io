/* ---------- Drug Reference + Dosis intro scenes (re-cut Dec 17 2026) ---------- */
var R = 400, PURPLE = '#6b46c1', AMBER = '#b45309', GREEN = '#2e6b3e', RED = '#b91c1c', GRAY = '#64748b';
function chip(X, Y, label, bg, fg, sz, h) { sz = sz || 15; h = h || 30; x.font = '700 ' + sz + 'px ' + F; var w = x.measureText(label).width + 24; box(X, Y, w, h, h / 2, bg); txt(label, X + w / 2, Y + h / 2, sz, fg, 700, 'center'); return w; }
function pill(X, Y, col, s) { s = s || 1; x.save(); x.translate(X, Y); x.scale(s, s); rr(-22, -10, 44, 20, 10); x.fillStyle = '#fff'; x.fill(); x.strokeStyle = col; x.lineWidth = 2.5; x.stroke();
  x.beginPath(); x.moveTo(0, -10); x.lineTo(0, 10); x.stroke(); rr(-22, -10, 22, 20, 10); x.fillStyle = col; x.fill(); x.restore(); }
function kidney(X, Y, s, col) { x.save(); x.translate(X, Y); x.scale(s, s); x.fillStyle = col; x.beginPath();
  x.moveTo(0, -60); x.bezierCurveTo(50, -64, 62, -10, 48, 30); x.bezierCurveTo(36, 64, -6, 70, -20, 44); x.bezierCurveTo(-30, 26, -6, 18, -8, 0);
  x.bezierCurveTo(-10, -16, -34, -20, -30, -38); x.bezierCurveTo(-26, -54, -14, -60, 0, -60); x.fill(); x.restore(); }
function wrapTxt(s, X, Y, maxW, size, color, weight, lh) { x.font = (weight || 600) + ' ' + size + 'px ' + F; var wds = s.split(' '), line = '', yy = Y;
  wds.forEach(function (w) { var t = line ? line + ' ' + w : w; if (x.measureText(t).width > maxW && line) { txt(line, X, yy, size, color, weight); line = w; yy += lh; } else line = t; }); if (line) txt(line, X, yy, size, color, weight); return yy; }
function bars(X, Y, w, n, col, gap) { gap = gap || 14; for (var i = 0; i < n; i++) box(X, Y + i * gap, w * (i === n - 1 ? .62 : (i % 3 === 1 ? .92 : 1)), 7, 3.5, col || '#e2e8f0'); }
/* the Dosis app icon: teal tile, white capsule */
function dosisIcon(X, Y, s) { x.save(); x.translate(X, Y); x.scale(s, s); box(-50, -50, 100, 100, 24, TEAL);
  x.rotate(-Math.PI / 4.5); rr(-36, -15, 72, 30, 15); x.fillStyle = '#fff'; x.fill(); rr(0, -15, 36, 30, 15); x.fillStyle = '#9fd3d6'; x.fill(); x.fillRect(0, -15, 15, 30);
  x.strokeStyle = '#fff'; x.lineWidth = 3; rr(-36, -15, 72, 30, 15); x.stroke(); x.restore(); }
function icon(kind, X, Y, s, col) { x.save(); x.translate(X, Y); x.scale(s, s); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = 5; x.lineCap = 'round'; x.lineJoin = 'round';
  if (kind === 'search') { x.beginPath(); x.arc(-5, -5, 14, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(6, 6); x.lineTo(20, 20); x.stroke(); }
  else if (kind === 'book') { box(-22, -18, 44, 36, 4, null, col, 5); x.beginPath(); x.moveTo(0, -18); x.lineTo(0, 18); x.stroke(); }
  else if (kind === 'kidney') { x.restore(); kidney(X, Y, s * .38, col); return; }
  else if (kind === 'offline') { [[-16, 10], [-6, 2], [4, -6], [14, -14]].forEach(function (b, i) { box(b[0] - 3, b[1], 7, 18 - b[1] + 2, 2, col); }); }
  else if (kind === 'sun') { x.beginPath(); x.arc(0, 0, 8, 0, Math.PI * 2); x.fill(); for (var k = 0; k < 8; k++) { var a = k * Math.PI / 4; x.beginPath(); x.moveTo(Math.cos(a) * 13, Math.sin(a) * 13); x.lineTo(Math.cos(a) * 19, Math.sin(a) * 19); x.stroke(); } }
  else if (kind === 'meal') { x.lineWidth = 4; x.beginPath(); x.arc(0, 2, 13, 0, Math.PI * 2); x.stroke(); x.beginPath(); x.moveTo(-20, -12); x.lineTo(-20, 16); x.moveTo(20, -12); x.lineTo(20, 16); x.stroke(); }
  else if (kind === 'moon') { x.beginPath(); x.arc(0, 0, 14, 0.6, Math.PI * 2 - 0.6); x.arc(8, 0, 11, Math.PI * 2 - 0.9, 0.9, true); x.fill(); }
  else if (kind === 'shield') { x.beginPath(); x.moveTo(0, -24); x.lineTo(20, -16); x.quadraticCurveTo(20, 12, 0, 24); x.quadraticCurveTo(-20, 12, -20, -16); x.closePath(); x.fill();
    x.strokeStyle = '#fff'; x.lineWidth = 4.5; x.beginPath(); x.moveTo(-9, 0); x.lineTo(-2, 8); x.lineTo(10, -8); x.stroke(); }
  x.restore(); }
function count(target, u) { var v = Math.round(target * ease(u) / 100) * 100; return v.toLocaleString('en-US'); }

/* tw('phrase'): when the phrase starts in this scene's line (its place in the text, scaled to the speech) */
var SC = null;
function tw(p) { var t = SC.text, k = t.indexOf(p); if (k < 0) return 0; return SC.lead + k / t.length * SC.speech; }
function card(X, Y, w, h, top) { box(X, Y, w, h, 18, '#fff', '#dfe6f0', 2); if (top) box(X, Y, w, 8, 4, top); }
function popIn(u, cx, cy) { x.translate(cx, cy); x.scale(u, u); x.translate(-cx, -cy); }
var scenes = [
  function title(lt, T) {
    var a = pop(fadeIn(lt, .2, .7)); x.save(); x.globalAlpha = Math.min(1, a); x.translate(0, (1 - a) * 30);
    box(R + 10, 66, 500, 58, 29, 'rgba(26,107,114,.12)'); txt('RENAL CARE MATTERS  ·  DOSIS', R + 40, 95, 18, TEAL, 800);
    txt('Drug Reference', R + 30, 196, 74, NAVY, 800); txt('and Dosis, its app', R + 32, 262, 34, GOLD, 800); x.restore();
    var b = pop(fadeIn(lt, 1.3, .6)); if (b > 0) { x.save(); x.translate(R + 770, 180); x.scale(b * 1.15, b * 1.15); dosisIcon(0, 0, 1); x.restore(); }
    [['search', 'Find', 'every registered product', NAVY], ['book', 'Read', 'official label text', TEAL], ['kidney', 'Dose', 'by kidney function', GREEN], ['offline', 'Carry', 'offline, as an app', GOLD]].forEach(function (p, i) {
      var u = pop(fadeIn(lt, 3.2 + i * .45, .5)); if (u <= 0) return; var X = R + 20 + i * 212, Y = 340;
      x.save(); popIn(u, X + 98, Y + 85);
      box(X, Y, 196, 170, 18, '#fff', '#dfe6f0', 2); box(X, Y, 196, 8, 4, p[3]);
      icon(p[0], X + 42, Y + 58, p[0] === 'kidney' ? 1 : 1.1, p[3]); txt(p[1], X + 76, Y + 58, 30, INK, 800);
      wrapTxt(p[2], X + 22, Y + 110, 160, 17, '#475569', 600, 22); x.restore(); });
    var c = fadeIn(lt, 5.4, .5); if (c > 0) { x.save(); x.globalAlpha = c; chip(R + 20, 548, 'Free', 'rgba(46,107,62,.12)', GREEN, 16, 32); chip(R + 98, 548, 'For clinicians in the Philippines', 'rgba(31,56,100,.10)', NAVY, 16, 32); x.restore(); }
  },
  function stats(lt, T) {
    var a = fadeIn(lt, .2, .5); x.save(); x.globalAlpha = a;
    chip(R + 20, 70, 'FDA PHILIPPINES REGISTRY', 'rgba(31,56,100,.10)', NAVY, 15, 32); txt('Every registered product, one reference', R + 20, 140, 38, NAVY, 800); x.restore();
    var cards = [[37000, 'drug products', 'registered in the Philippines', TEAL, tw('That is')], [2300, 'generic names', 'one page per generic', NAVY, tw('under about')],
      [1100, 'drug classes', 'from the registry', PURPLE, tw('generic names') + .6], [6000, 'supplement & nutrition brands', 'food supplements, FSMP, FSDU', GOLD, tw('Over six')]];
    cards.forEach(function (c, i) { var u = pop(fadeIn(lt, c[4], .5)); if (u <= 0) return; var X = R + 20 + (i % 2) * 422, Y = 190 + Math.floor(i / 2) * 200;
      x.save(); popIn(u, X + 200, Y + 90);
      box(X, Y, 400, 180, 20, '#fff', '#dfe6f0', 2); box(X, Y + 20, 8, 140, 4, c[3]);
      pill(X + 340, Y + 44, c[3], 1.1); txt(count(c[0], fadeIn(lt, c[4], 1.6)) + '+', X + 36, Y + 62, 52, c[3], 800);
      txt(c[1], X + 36, Y + 116, 22, INK, 800); txt(c[2], X + 36, Y + 148, 16, '#64748b', 600); x.restore(); });
  },
  function search(lt, T) {
    // search comes first; a condition query returns label-matched medicines
    var a = ease(fadeIn(lt, .1, .5)); x.save(); x.globalAlpha = a;
    chip(R + 20, 70, 'SEARCH COMES FIRST', 'rgba(26,107,114,.12)', TEAL, 15, 32); x.restore();
    card(R + 10, 120, 850, 470);
    var t0 = tw('such as CKD') + .3, word = 'secondary hyperparathyroidism', n = Math.max(0, Math.min(word.length, Math.floor((lt - t0) / .07)));
    var typed = word.slice(0, n);
    box(R + 40, 146, 790, 56, 28, '#f8fafc', TEAL, 2.5); icon('search', R + 74, 174, .8, TEAL);
    txt(typed ? typed + (Math.floor(T * 2) % 2 ? '|' : '') : 'Drug, brand or indication', R + 104, 175, 20, typed ? INK : '#94a3b8', 600);
    var kinds = [['Brand', tw('a brand')], ['Generic', tw('a generic')], ['Drug class', tw('a drug class')], ['Condition', tw('or a condition')]], xx = R + 40;
    txt('Type', R + 40, 236, 15, '#64748b', 800); xx = R + 90;
    kinds.forEach(function (k) { var on = lt > k[1]; var w = chip(xx, 221, k[0], on ? (k[0] === 'Condition' ? TEAL : 'rgba(26,107,114,.14)') : '#f1f5f9', on ? (k[0] === 'Condition' ? '#fff' : TEAL) : '#94a3b8', 14, 30); xx += w + 8; });
    var r0 = t0 + word.length * .07 + .3;
    var h = fadeIn(lt, r0, .3); if (h > 0) { x.save(); x.globalAlpha = h; txt('Secondary hyperparathyroidism in CKD · label matches', R + 40, 290, 17, NAVY, 800); x.restore(); }
    var rows = ['Calcifediol', 'Cinacalcet', 'Paricalcitol'];
    rows.forEach(function (r, i) { var v = fadeIn(lt, r0 + .4 + i * .35, .3); if (v <= 0) return; var Y = 314 + i * 62; x.save(); x.globalAlpha = v; x.translate((1 - v) * 20, 0);
      box(R + 40, Y, 790, 50, 12, i === 0 ? '#ecfeff' : '#fff', '#e2e8f0', 1.5); pill(R + 72, Y + 25, TEAL, .6); txt(r, R + 100, Y + 25, 18, INK, 800);
      bars(R + 260, Y + 21, 260, 1, '#e2e8f0'); chip(R + 690, Y + 11, 'label match', 'rgba(184,134,11,.14)', '#8a6408', 13, 28); x.restore(); });
    var nt = fadeIn(lt, tw('prescribing label'), .4); if (nt > 0) { x.save(); x.globalAlpha = nt;
      box(R + 40, 512, 790, 54, 12, '#fff7ed', '#fdba74', 1.5); txt('From the label\u2019s indication wording. Not a treatment list.', R + 64, 540, 16, '#9a3412', 700); x.restore(); }
  },
  function explore(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a; txt('Explore', R + 20, 100, 38, NAVY, 800); txt('twelve tiles below the search', R + 190, 100, 20, '#64748b', 700); x.restore();
    var tiles = [['Medicines', NAVY, 'Philippine products'], ['Conditions', TEAL, 'condition'], ['Drug classes', PURPLE, 'drug class'], ['Kidney dosing', GREEN, 'kidney dosing'],
      ['Dialysis', RED, 'dialysis'], ['Drug safety', AMBER, 'drug safety'], ['Antimicrobials', '#0f766e', 'antimicrobials'], ['Special populations', '#7c3aed', 'special populations'],
      ['Reference tables', GRAY, 'Philippine products'], ['Calculators', NAVY, 'Philippine products'], ['Philippine products', TEAL, 'Philippine products'], ['Drug prices', GOLD, 'and prices']];
    tiles.forEach(function (t, i) { var at = .9 + i * .12; var u = pop(fadeIn(lt, at, .4)); if (u <= 0) return;
      var X = R + 20 + (i % 4) * 210, Y = 140 + Math.floor(i / 4) * 150, lit = lt > tw(t[2]) && lt < tw(t[2]) + 1.4 && t[0] !== 'Reference tables' && t[0] !== 'Calculators' && t[0] !== 'Medicines';
      x.save(); popIn(u, X + 98, Y + 66);
      box(X, Y, 196, 132, 16, lit ? t[1] : '#fff', lit ? t[1] : '#dfe6f0', 2); box(X + 18, Y + 20, 38, 38, 10, lit ? 'rgba(255,255,255,.25)' : t[1]);
      pill(X + 37, Y + 39, lit ? t[1] : '#fff', .55);
      wrapTxt(t[0], X + 18, Y + 88, 165, 19, lit ? '#fff' : INK, 800, 24); x.restore(); });
  },
  function monograph(lt, T) {
    var a = ease(fadeIn(lt, .1, .5)); x.save(); x.globalAlpha = a; x.translate(0, (1 - a) * 24);
    box(R + 10, 70, 850, 530, 18, '#fff', '#dfe6f0', 2); rr(R + 10, 70, 850, 92, 18); x.save(); x.clip(); x.fillStyle = NAVY; x.fillRect(R + 10, 70, 850, 92); x.restore();
    txt('Losartan potassium', R + 40, 104, 30, '#fff', 800); txt('Angiotensin II receptor blocker', R + 40, 138, 16, '#c7d2fe', 600);
    var cw = chip(R + 560, 96, 'U.S. FDA label', 'rgba(255,255,255,.16)', '#fff', 14, 28); chip(R + 568 + cw, 96, 'verbatim', GOLD, '#fff', 14, 28);
    var toc = ['Use', 'Dosing', 'Kidney dosing', 'Warnings', 'Interactions', 'Adverse reactions', 'Pharmacokinetics', 'References'];
    toc.forEach(function (s, i) { var on = Math.floor((lt - 1.2) / .5) === i; txt(s, R + 40, 196 + i * 40, 16, on ? TEAL : '#475569', on ? 800 : 600); if (on) box(R + 28, 186 + i * 40, 4, 20, 2, TEAL); });
    x.fillStyle = '#e2e8f0'; x.fillRect(R + 210, 180, 2, 400);
    txt('Dosage and administration', R + 236, 196, 18, NAVY, 800);
    box(R + 236, 216, 340, 150, 10, '#f8fafc'); txt('\u201c', R + 246, 236, 40, 'rgba(184,134,11,.5)', 800); bars(R + 270, 236, 290, 8, '#cbd5e1');
    txt('Text from the official label,', R + 236, 394, 15, '#64748b', 700); txt('laid out, never reworded.', R + 236, 416, 15, '#64748b', 700);
    var p = fadeIn(lt, tw('with the Philippine'), .5); if (p > 0) { x.save(); x.globalAlpha = p; x.translate((1 - p) * 30, 0);
      box(R + 600, 180, 240, 400, 14, '#f8fafc', '#e2e8f0', 1.5); txt('Philippine products', R + 618, 208, 17, NAVY, 800);
      var grp = [['Tablet', 'oral', 3], ['Film-coated tablet', 'oral', 2]], Y = 232, k = 0;
      grp.forEach(function (g, gi) { var gv = fadeIn(lt, tw('dosage forms') + gi * .5, .3);
        if (gv > 0) { x.save(); x.globalAlpha = gv * p; chip(R + 614, Y, g[0] + ' · ' + g[1], 'rgba(26,107,114,.14)', TEAL, 12, 24); x.restore(); }
        Y += 32;
        for (var i = 0; i < g[2]; i++) { var v = fadeIn(lt, tw('Philippine brands') + k * .25, .3); k++; if (v > 0) { x.save(); x.globalAlpha = v * p;
          box(R + 614, Y, 212, 52, 10, '#fff', '#e2e8f0', 1.5); txt('Brand', R + 628, Y + 16, 12, '#94a3b8', 700); box(R + 676, Y + 11, 90 + (k * 23) % 50, 9, 4.5, '#cbd5e1');
          txt('Reg. no.', R + 628, Y + 36, 12, '#94a3b8', 700); box(R + 690, Y + 31, 80, 9, 4.5, 'rgba(26,107,114,.35)'); x.restore(); }
          Y += 58; }
      });
      x.restore(); }
    x.restore();
  },
  function kidneyDose(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a;
    txt('Kidney dosing, by kidney function', R + 20, 100, 36, NAVY, 800); chip(R + 20, 128, 'Example layout', 'rgba(100,116,139,.12)', GRAY, 14, 28); x.restore();
    var bands = [['\u2265 60', 'mL/min', GREEN, 'color coded'], ['30\u201359', 'mL/min', AMBER, 'color coded'], ['15\u201329', 'mL/min', AMBER, 'by kidney'], ['< 15', 'mL/min', RED, 'by kidney'], ['HD', 'hemodialysis', RED, 'hemodialysis'], ['PD', 'peritoneal', '#94a3b8', 'peritoneal'], ['CRRT', 'continuous', '#94a3b8', 'CRRT']];
    bands.forEach(function (b, i) { var u = pop(fadeIn(lt, tw(b[3]) + (i % 2) * .2, .4)); if (u <= 0) return; var X = R + 20 + i * 120, Y = 180;
      x.save(); popIn(u, X + 55, Y + 70);
      box(X, Y, 110, 140, 14, b[2]); txt(b[0], X + 55, Y + 58, 28, '#fff', 800, 'center'); txt(b[1], X + 55, Y + 96, 14, 'rgba(255,255,255,.9)', 700, 'center'); x.restore(); });
    var lg = [['No change', GREEN, 'no change'], ['Adjust', AMBER, 'adjust,'], ['Avoid', RED, 'avoid,'], ['No data', '#94a3b8', 'no data']], xx = R + 20;
    lg.forEach(function (l) { var v = pop(fadeIn(lt, tw(l[2]), .35)); x.font = '700 17px ' + F; var w = x.measureText(l[0]).width + 52; if (v > 0) { x.save(); x.globalAlpha = Math.min(1, v);
      box(xx, 350, w, 40, 20, '#fff', '#e2e8f0', 1.5); x.fillStyle = l[1]; x.beginPath(); x.arc(xx + 22, 370, 8, 0, Math.PI * 2); x.fill(); txt(l[0], xx + 38, 371, 17, INK, 700); x.restore(); } xx += w + 12; });
    var k = ease(fadeIn(lt, tw('Medicines that'), .5)); if (k <= 0) return; x.save(); x.globalAlpha = k; x.translate(0, (1 - k) * 24);
    box(R + 20, 420, 830, 160, 18, '#fff7ed', '#fdba74', 2); kidney(R + 88, 500, .78, '#c2410c');
    txt('Kidney injury risk', R + 150, 462, 26, '#9a3412', 800); txt('Flagged from the label, grouped by mechanism', R + 150, 496, 17, '#7c2d12', 600);
    xx = R + 150; ['tubular', 'hemodynamic', 'interstitial nephritis', 'crystal'].forEach(function (s) { xx += chip(xx, 524, s, 'rgba(194,65,12,.12)', '#9a3412', 14, 30) + 8; });
    x.restore();
  },
  function calc(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a; txt('Inline kidney calculator', R + 20, 100, 36, NAVY, 800); x.restore();
    var b = pop(fadeIn(lt, tw('the equation'), .4)); if (b > 0) { x.save(); x.globalAlpha = Math.min(1, b); chip(R + 20, 122, 'Same equation as the label', 'rgba(184,134,11,.14)', '#8a6408', 15, 32); x.restore(); }
    // left: Cockcroft-Gault form on a drug page
    var t0 = tw('Cockcroft-Gault'), l = pop(fadeIn(lt, t0 - .3, .5)); if (l > 0) { var X = R + 20, Y = 172; x.save(); x.globalAlpha = Math.min(1, l);
      box(X, Y, 520, 312, 18, '#fff', '#dfe6f0', 2); box(X, Y, 520, 8, 4, TEAL);
      txt('Gabapentin \u00b7 kidney dosing', X + 24, Y + 36, 15, '#64748b', 700); txt('Cockcroft\u2013Gault CrCl', X + 24, Y + 66, 22, TEAL, 800);
      var rows = [['Clinical setting', 'Stable adult, no dialysis'], ['Age (years)', '70'], ['Sex for equation', 'Male'], ['Serum creatinine', '1.6 mg/dL'], ['Weight for CrCl (kg)', '60']];
      rows.forEach(function (r, i) { var v = fadeIn(lt, t0 + .2 + i * .45, .3); var yy = Y + 92 + i * 34;
        txt(r[0], X + 24, yy + 14, 15, '#475569', 700); box(X + 230, yy, 266, 28, 8, '#f8fafc', v > 0 ? TEAL : '#e2e8f0', 1.5);
        if (v > 0) { x.save(); x.globalAlpha = v; txt(r[1], X + 244, yy + 14, 15, INK, 700); x.restore(); } });
      var o = pop(fadeIn(lt, t0 + .2 + 5 * .45, .4)); if (o > 0) { x.save(); x.globalAlpha = Math.min(1, o); box(X + 24, Y + 266, 472, 34, 10, 'rgba(26,107,114,.12)');
        txt('Cockcroft\u2013Gault CrCl \u2248 36.46 mL/min', X + 40, Y + 283, 17, TEAL, 800); x.restore(); }
      x.restore(); }
    // right top: CKD-EPI for indexed-label medicines
    var e = pop(fadeIn(lt, tw('CKD-EPI'), .4)); if (e > 0) { var X2 = R + 560, Y2 = 172; x.save(); x.globalAlpha = Math.min(1, e); popIn(Math.min(1, e), X2 + 145, Y2 + 60);
      box(X2, Y2, 290, 120, 18, '#fff', '#dfe6f0', 2); box(X2, Y2, 290, 8, 4, PURPLE);
      txt('Metformin', X2 + 22, Y2 + 36, 15, '#64748b', 700); txt('CKD-EPI 2021 eGFR', X2 + 22, Y2 + 66, 20, PURPLE, 800); txt('mL/min/1.73 m\u00b2 \u00b7 as the label states', X2 + 22, Y2 + 94, 13, '#64748b', 700); x.restore(); }
    // right bottom: apixaban criteria
    var p = pop(fadeIn(lt, tw('For apixaban'), .4)); if (p > 0) { var X3 = R + 560, Y3 = 308; x.save(); x.globalAlpha = Math.min(1, p); popIn(Math.min(1, p), X3 + 145, Y3 + 88);
      box(X3, Y3, 290, 176, 18, '#fff', '#dfe6f0', 2); box(X3, Y3, 290, 8, 4, NAVY);
      txt('Apixaban \u00b7 adult NVAF', X3 + 22, Y3 + 34, 15, '#64748b', 700);
      [['Age \u2265 80', '82', true], ['Weight \u2264 60 kg', '58', true], ['Creatinine \u2265 1.5', '1.1', false]].forEach(function (c, i) { var v = fadeIn(lt, tw('it counts') + i * .4, .3); if (v <= 0) return; var yy = Y3 + 62 + i * 30;
        x.save(); x.globalAlpha = v; x.fillStyle = c[2] ? GREEN : '#cbd5e1'; x.beginPath(); x.arc(X3 + 32, yy, 9, 0, Math.PI * 2); x.fill();
        txt(c[0], X3 + 50, yy + 1, 15, INK, 700); txt(c[1], X3 + 262, yy + 1, 15, '#64748b', 700, 'right'); x.restore(); });
      var r = fadeIn(lt, tw('dose-reduction'), .3); if (r > 0) { x.save(); x.globalAlpha = r; txt('2 of 3 criteria met', X3 + 22, Y3 + 156, 16, NAVY, 800); x.restore(); }
      x.restore(); }
    var n = ease(fadeIn(lt, tw('It gives an estimate'), .4)); if (n > 0) { x.save(); x.globalAlpha = n; x.translate(0, (1 - n) * 16);
      box(R + 20, 504, 830, 60, 14, '#fff7ed', '#fdba74', 2); txt('An estimate, never the dose. Verify the product, indication and cutoffs.', R + 44, 535, 17, '#9a3412', 800); x.restore(); }
  },
  function prices(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a; txt('Also on every drug page', R + 20, 100, 36, NAVY, 800); x.restore();
    var cs = [
      ['Price-capped', 'Legal maximum retail price', 'where the government sets one', RED, tw('the legal maximum'), 'cap'],
      ['Retail listing range', 'Low to high across pharmacy listings', 'number of pharmacies \u00b7 date checked', TEAL, tw('the range of prices'), 'range'],
      ['If a reaction happens', 'How to report a side effect', 'to the FDA Philippines', GOLD, tw('how to report'), 'report']];
    cs.forEach(function (c, i) { var u = pop(fadeIn(lt, c[4], .5)); if (u <= 0) return; var X = R + 20, Y = 140 + i * 150;
      x.save(); x.globalAlpha = Math.min(1, u); x.translate((1 - Math.min(1, u)) * 40, 0);
      box(X, Y, 830, 132, 18, '#fff', '#dfe6f0', 2); box(X, Y + 18, 8, 96, 4, c[3]);
      txt(c[0], X + 40, Y + 40, 24, c[3], 800); txt(c[1], X + 40, Y + 76, 18, INK, 700); txt(c[2], X + 40, Y + 104, 15, '#64748b', 600);
      var GX = X + 560;
      if (c[5] === 'cap') { box(GX, Y + 30, 240, 72, 14, 'rgba(185,28,28,.07)', 'rgba(185,28,28,.3)', 1.5); txt('MRP', GX + 24, Y + 66, 18, RED, 800); txt('\u20b1', GX + 84, Y + 66, 22, RED, 800); box(GX + 108, Y + 61, 96, 10, 5, 'rgba(185,28,28,.3)'); }
      else if (c[5] === 'range') { var g = ease(fadeIn(lt, c[4] + .4, .8)); box(GX, Y + 60, 240, 12, 6, '#e2e8f0'); box(GX + 30, Y + 60, 170 * g, 12, 6, TEAL);
        x.fillStyle = TEAL; [GX + 30, GX + 30 + 170 * g].forEach(function (px) { x.beginPath(); x.arc(px, Y + 66, 9, 0, Math.PI * 2); x.fill(); });
        txt('low', GX + 30, Y + 40, 14, '#64748b', 700, 'center'); txt('high', GX + 200, Y + 40, 14, '#64748b', 700, 'center'); chip(GX + 70, Y + 86, '3 pharmacies', 'rgba(26,107,114,.12)', TEAL, 12, 24); }
      else { icon('shield', GX + 40, Y + 66, 1.1, GOLD); box(GX + 80, Y + 46, 150, 40, 20, GOLD); txt('Report', GX + 155, Y + 66, 16, '#fff', 800, 'center'); }
      x.restore(); });
  },
  function tools(lt, T) {
    var a = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = a; txt('Three tools, one data set', R + 20, 100, 36, NAVY, 800); x.restore();
    // my list + compare
    var l = pop(fadeIn(lt, tw('Save medicines'), .5)); if (l > 0) { x.save(); x.globalAlpha = Math.min(1, l);
      box(R + 20, 130, 830, 96, 18, '#fff', '#dfe6f0', 2); txt('My list', R + 48, 162, 20, NAVY, 800);
      var meds = [['Losartan', NAVY], ['Furosemide', TEAL], ['Metformin', PURPLE], ['Sevelamer', GOLD]];
      meds.forEach(function (m, i) { var v = pop(fadeIn(lt, tw('Save medicines') + .3 + i * .25, .3)); if (v <= 0) return; x.save(); x.globalAlpha = Math.min(1, v);
        box(R + 48 + i * 150, 180, 138, 34, 17, '#fff', m[1], 2.5); pill(R + 70 + i * 150, 197, m[1], .5); txt(m[0], R + 130 + i * 150, 198, 13, INK, 800, 'center'); x.restore(); });
      var cp = fadeIn(lt, tw('compare them'), .3); if (cp > 0) { x.save(); x.globalAlpha = cp; box(R + 680, 150, 146, 44, 22, NAVY); txt('Compare', R + 753, 172, 16, '#fff', 800, 'center'); x.restore(); }
      x.restore(); }
    var cards = [['Renal Rx Check', 'kidney check of the whole prescription', GREEN, tw('Renal Rx Check'), 'rx'], ['Interaction Checker', 'every pair of medicines graded', PURPLE, tw('the Interaction Checker'), 'ix'], ['Med Scheduler', 'one daily timetable, meals and dialysis', TEAL, tw('the Med Scheduler'), 'ms']];
    cards.forEach(function (c, i) { var u = pop(fadeIn(lt, c[3], .5)); var X = R + 20 + i * 282, Y = 262;
      var f = ease(fadeIn(lt, tw('send them to'), .7)); if (f > 0 && f < 1) { x.save(); x.globalAlpha = 1 - f; x.strokeStyle = TEAL; x.lineWidth = 3; x.setLineDash([6, 6]); x.beginPath(); x.moveTo(R + 435, 226); x.lineTo(X + 133, 226 + 36 * f); x.stroke(); x.restore(); }
      if (u <= 0) return; x.save(); popIn(u, X + 133, Y + 160);
      box(X, Y, 266, 316, 18, '#fff', '#dfe6f0', 2); box(X, Y, 266, 8, 4, c[2]); wrapTxt(c[0], X + 22, Y + 44, 230, 22, c[2], 800, 28); wrapTxt(c[1], X + 22, Y + 100, 230, 15, '#475569', 600, 20);
      var cx = X + 133, cy = Y + 222;
      if (c[4] === 'rx') { ['Losartan', 'Furosemide', 'Metformin'].forEach(function (m, j) { var cols = [GREEN, AMBER, RED]; box(X + 22, cy - 66 + j * 46, 222, 38, 10, '#f8fafc', '#e2e8f0', 1.5); txt(m, X + 40, cy - 46 + j * 46, 14, INK, 800);
          x.strokeStyle = '#94a3b8'; x.lineWidth = 2.5; x.beginPath(); x.arc(X + 222, cy - 47 + j * 46, 8, 0, Math.PI * 2); x.stroke(); }); chip(X + 22, cy + 72, 'Example layout', 'rgba(100,116,139,.12)', GRAY, 12, 24); }
      else if (c[4] === 'ix') { var P = [[cx - 60, cy - 40, NAVY], [cx + 60, cy - 40, TEAL], [cx, cy + 50, PURPLE]];
        [[0, 1], [0, 2], [1, 2]].forEach(function (e) { x.strokeStyle = AMBER; x.lineWidth = 3; x.setLineDash([7, 6]); x.lineDashOffset = -T * 30; x.beginPath(); x.moveTo(P[e[0]][0], P[e[0]][1]); x.lineTo(P[e[1]][0], P[e[1]][1]); x.stroke(); x.setLineDash([]); });
        P.forEach(function (p) { x.fillStyle = '#fff'; x.beginPath(); x.arc(p[0], p[1], 24, 0, Math.PI * 2); x.fill(); x.strokeStyle = p[2]; x.lineWidth = 3; x.stroke(); pill(p[0], p[1], p[2], .55); }); }
      else { var X0 = X + 26, w = 214, hx = function (h) { return X0 + (h - 5) / 18 * w; }; box(X0, cy - 60, w, 8, 4, '#e2e8f0'); box(hx(13), cy - 66, hx(17) - hx(13), 20, 6, 'rgba(26,107,114,.25)');
        [['7:00 AM', [TEAL, RED]], ['5:30 PM', [NAVY]], ['7:00 PM', [TEAL, PURPLE]]].forEach(function (rw, j) { var y = cy - 14 + j * 40; box(X + 22, y - 16, 222, 32, 8, '#f8fafc', '#e2e8f0', 1.5); txt(rw[0], X + 36, y, 13, INK, 800); rw[1].forEach(function (cc, k) { pill(X + 160 + k * 46, y, cc, .65); }); }); }
      x.restore(); });
  },
  function offline(lt, T) {
    // a drug page with Install Dosis in its toolbar; the panel slides out
    box(R + 10, 70, 520, 530, 18, '#fff', '#dfe6f0', 2); txt('Drug Reference', R + 40, 108, 20, NAVY, 800);
    var pulse = 1 + (lt > .4 && lt < 1.6 ? .08 * Math.sin((lt - .4) * 12) : 0);
    x.save(); x.translate(R + 430, 107); x.scale(pulse, pulse); box(-78, -19, 156, 38, 19, TEAL); txt('Install Dosis', 0, 1, 15, '#fff', 800, 'center'); x.restore();
    bars(R + 40, 150, 460, 3); bars(R + 40, 210, 460, 4); bars(R + 40, 290, 460, 3);
    var d = ease(fadeIn(lt, 1.4, .6)); if (d > 0) { var DX = R + 10 - 340 * (1 - d); x.save(); rr(R + 10, 70, 520, 530, 18); x.clip();
      box(DX, 70, 340, 530, 0, '#f0fdfa'); x.fillStyle = 'rgba(26,107,114,.25)'; x.fillRect(DX + 338, 70, 2, 530); dosisIcon(DX + 60, 130, .55);
      txt('Dosis', DX + 100, 118, 22, TEAL, 800); txt('the Drug Reference app', DX + 100, 144, 14, '#475569', 700);
      box(DX + 28, 186, 284, 48, 24, TEAL); txt('Install Dosis', DX + 170, 210, 17, '#fff', 800, 'center');
      txt('Offline library', DX + 28, 274, 16, NAVY, 800); txt('The complete library, one download', DX + 28, 298, 14, '#475569', 600);
      var pr = ease(fadeIn(lt, tw('download the complete'), 2.2)); box(DX + 28, 322, 284, 16, 8, '#ccfbf1'); if (pr > 0) box(DX + 28, 322, 284 * pr, 16, 8, TEAL);
      txt(pr < 1 ? 'Saving ' + Math.round(pr * 100) + '%' : 'Saved \u00b7 ready offline \u2713', DX + 28, 362, 15, pr < 1 ? '#475569' : GREEN, 800);
      x.restore(); }
    var p = pop(fadeIn(lt, tw('Then every page'), .5)); if (p > 0) { x.save(); x.translate(R + 700, 330); x.scale(p, p);
      box(-120, -250, 240, 470, 34, '#0f172a'); box(-108, -234, 216, 438, 26, '#e6f2f2'); box(-30, -228, 60, 12, 6, '#0f172a');
      icon('offline', -60, -190, .7, '#94a3b8'); x.strokeStyle = RED; x.lineWidth = 4; x.lineCap = 'round'; x.beginPath(); x.moveTo(-80, -204); x.lineTo(-42, -176); x.stroke();
      txt('No signal', 6, -190, 15, RED, 800, 'center');
      dosisIcon(0, -70, .9); txt('Dosis', 0, 2, 20, INK, 800, 'center');
      var ok = fadeIn(lt, tw('works with no signal'), .4); if (ok > 0) { x.save(); x.globalAlpha = ok; box(-90, 50, 180, 44, 22, GREEN); txt('Works offline', 0, 72, 17, '#fff', 800, 'center'); x.restore(); }
      var m = pop(fadeIn(lt, tw('The labels'), .5)); if (m > 0) { x.save(); x.globalAlpha = Math.min(1, m); box(-96, 116, 192, 64, 12, '#fff', '#cbd5e1', 1.5); box(-96, 116, 192, 20, 12, NAVY); x.fillStyle = NAVY; x.fillRect(-96, 126, 192, 10);
        txt('Every Monday', 0, 160, 16, NAVY, 800, 'center'); txt('labels refreshed', 0, 127, 11, '#fff', 800, 'center'); x.restore(); }
      x.restore(); }
  },
  function end(lt, T) {
    var a = pop(fadeIn(lt, .2, .6)); x.save(); x.globalAlpha = Math.min(1, a); x.translate(0, (1 - a) * 24);
    box(R + 20, 70, 830, 76, 16, '#fff7ed', '#fdba74', 2); txt('Condition matches come from label wording. Not a treatment list.', R + 48, 108, 19, '#9a3412', 800); x.restore();
    var s = pop(fadeIn(lt, tw('Dosis supports'), .6)); if (s > 0) { x.save(); x.globalAlpha = Math.min(1, s); x.translate(0, (1 - Math.min(1, s)) * 24);
      box(R + 20, 164, 830, 130, 18, '#fff', '#dfe6f0', 2); icon('shield', R + 82, 229, 1.4, TEAL);
      txt('Supports your clinical judgment,', R + 140, 206, 26, NAVY, 800); txt('it does not replace it.', R + 140, 242, 26, NAVY, 800); x.restore(); }
    var b = pop(fadeIn(lt, tw('Find Dosis'), .6)); if (b <= 0) return; x.save(); x.globalAlpha = Math.min(1, b); x.translate(0, (1 - b) * 24);
    box(R + 20, 314, 830, 270, 22, 'rgba(26,107,114,.08)', 'rgba(26,107,114,.25)', 2); dosisIcon(R + 130, 449, 1.25);
    txt('Dosis', R + 230, 404, 64, TEAL, 800); txt('The Drug Reference app', R + 232, 456, 24, GOLD, 800);
    txt('renalcarematters.com/drugs', R + 232, 514, 28, INK, 800); x.restore();
  }
];
