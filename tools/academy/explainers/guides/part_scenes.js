/* ---------- Guides explainer scenes (Dr. Rivero, Nov 29 2026) ---------- */
var CATS = [['Nephrology & Kidney Disease', '#1a6b72'], ['Dialysis', '#1f3864'], ['AKI & Critical Care', '#b91c1c'], ['Internal Medicine', '#c55a11'],
  ['Infections & the Kidney', '#0e7490'], ['Medicines & Supplements', '#9d174d'], ['Nutrition & Diet', '#2e6b3e'], ['Lifestyle & Rehabilitation', '#7c3aed'],
  ['Advanced & Emerging', '#6b46c1'], ['Philippine Access & Coverage', '#c2410c'], ['Downloads', '#92710a']];
function tile(X, Y, w, title, col, sub) { box(X, Y, w, 58, 12, '#fff', '#dfe6f0', 1.5); box(X + 12, Y + 14, 30, 30, 8, col); x.save(); x.globalAlpha = .9; ic('book', X + 27, Y + 29, .38, '#fff'); x.restore();
  txt(title, X + 54, Y + (sub ? 22 : 29), 15, NAVY, 800); if (sub) txt(sub, X + 54, Y + 41, 12, GRAY, 600); }
function rib(X, Y, onp, col) { ic(onp ? 'ribbon' : 'ribbonO', X, Y, .5, onp ? '#C55A11' : (col || '#94a3b8')); }
function fab(X, Y, col, kind, scale) { x.save(); x.shadowColor = 'rgba(0,0,0,.25)'; x.shadowBlur = 10; x.beginPath(); x.arc(X, Y, 22 * (scale || 1), 0, Math.PI * 2); x.fillStyle = col; x.fill(); x.restore(); ic(kind, X, Y, .45 * (scale || 1), '#fff'); }

var scenes = [
  /* 1 · welcome */
  function welcome(lt, T) {
    popIn(lt, .4, R + 430, 150, function () { chip(R + 300, 96, 'RENAL CARE MATTERS', 'rgba(26,107,114,.12)', TEAL, 14, 30); txt('The Guides', R + 430, 170, 64, NAVY, 800, 'center'); });
    fade(lt, tw('More than two hundred'), function () { txt('200+ free guides & printable handouts', R + 430, 236, 26, TEAL, 800, 'center'); });
    // a fan of guide cards
    var cards = [['Understanding CKD', '#1a6b72'], ['Eating on dialysis', '#2e6b3e'], ['Lupus nephritis', '#1a6b72'], ['Hemodialysis access', '#1f3864'], ['PhilHealth & HMO coverage', '#c2410c']];
    cards.forEach(function (c, i) { popIn(lt, tw('on kidney health') + i * .18, R + 130 + i * 160, 380, function () {
      var X = R + 58 + i * 160, Y = 300 + (i % 2) * 24; box(X, Y, 150, 170, 14, '#fff', '#dfe6f0', 2); x.save(); rr(X, Y, 150, 170, 14); x.clip(); x.fillStyle = c[1]; x.fillRect(X, Y, 150, 56); x.restore();
      ic('book', X + 75, Y + 28, .55, '#fff'); wrapTxt(c[0], X + 14, Y + 82, 124, 15, NAVY, 800, 20); bars(X + 14, Y + 128, 120, 2, '#e2e8f0', 14); }); });
    [['Patients', '#2e6b3e', 'patients'], ['Families', '#0e7490', 'families'], ['Clinicians', '#3b4fb8', 'clinicians']].forEach(function (p, i) {
      popIn(lt, tw(p[2]), R + 290 + i * 150, 530, function () { chip(R + 230 + i * 150, 515, p[0], p[1], '#fff', 16, 34); }); });
  },
  /* 2 · finding a guide */
  function find(lt, T) {
    screen(R + 10, 50, 850, 540, 'renalcarematters.com/guides');
    var ts = tw('Type in the search'), tc = tw('Or open a category'), th = tw('Start Here');
    box(R + 40, 100, 790, 52, 26, '#f1f5f9', TEAL, 2); ic('search', R + 70, 126, .5, TEAL);
    var q = 'potassium', n = Math.max(0, Math.min(q.length, Math.floor((lt - ts - .3) * 8)));
    if (n === 0) txt('Search guides, terms, medicines…', R + 96, 126, 17, GRAY, 600); else txt(q.slice(0, n) + (n < q.length && (T * 2 % 1) < .5 ? '|' : ''), R + 96, 126, 18, INK, 700);
    var res = ['Potassium and your kidneys', 'Eating on dialysis', 'Hyperkalemia: high potassium'];
    var resA = 1 - ease(fadeIn(lt, tc - .2, .4));
    if (resA > 0) { x.save(); x.globalAlpha = resA; res.forEach(function (r, i) { fade(lt, ts + 1.6 + i * .25, function () { tile(R + 40, 176 + i * 72, 560, r, ['#1a6b72', '#2e6b3e', '#b91c1c'][i], i ? 'Found inside the guide' : 'Title match'); }); });
      fade(lt, tw('not just the titles') - .1, function () { box(R + 630, 186, 200, 120, 14, '#fff7ed', '#fdba74', 2); wrapTxt('Search reads every guide, not only its title', R + 646, 218, 170, 15, '#9a3412', 800, 22); }); x.restore(); }
    // categories
    CATS.forEach(function (c, i) { fade(lt, tc + .1 + i * .12, function () { var col = i % 2, row = Math.floor(i / 2), X = R + 40 + col * 400, Y = 180 + row * 52;
      box(X, Y, 380, 42, 10, '#fff', '#e2e8f0', 1.5); box(X + 12, Y + 11, 5, 20, 2, c[1]); txt(c[0], X + 28, Y + 21, 15, NAVY, 800); txt('›', X + 360, Y + 21, 18, GRAY, 800, 'right'); }); });
    popIn(lt, th, R + 640, 512, function () { box(R + 440, 490, 380, 56, 14, '#3b4fb8'); ic('map', R + 474, 518, .55, '#fff'); txt('Start Here: guided pathways', R + 500, 518, 17, '#fff', 800); });
    tap(lt, th + .3, R + 630, 518);
  },
  /* 3 · two tabs */
  function tabs(lt, T) {
    var tc = tw('Clinicians adds'), clin = on(lt, tc + .3);
    screen(R + 10, 50, 850, 540, 'Lupus nephritis');
    var mint = '#e7f5ef', peri = '#eceffd';
    box(R + 12, 84, 846, 504, 0, clin ? peri : mint);
    // audience tabs
    [['Patients & Families', !clin], ['Clinicians', clin]].forEach(function (t, i) { var X = R + 40 + i * 260; txt(t[0], X + 120, 112, 17, t[1] ? NAVY : GRAY, 800, 'center'); if (t[1]) box(X + 20, 128, 200, 4, 2, clin ? '#3b4fb8' : '#2e6b3e'); });
    tap(lt, tc + .1, R + 420, 112);
    if (!clin) {
      fade(lt, tw('Patients and Families'), function () { txt('Lupus nephritis', R + 40, 180, 34, '#173a3e', 800); wrapTxt('When your immune system attacks your kidneys: what it means, and what helps.', R + 40, 226, 520, 18, '#42595d', 600, 26);
        box(R + 620, 160, 210, 210, 105, '#d1ece2'); bean(R + 690, 266, .55, TEAL); bean(R + 770, 266, -.55, TEAL);
        tile(R + 40, 300, 520, 'Signs to watch for', '#2e6b3e', 'Foamy urine, swelling, high blood pressure'); tile(R + 40, 372, 520, 'Questions for your doctor', '#2e6b3e'); });
    } else {
      txt('Lupus nephritis', R + 40, 180, 34, '#1f3864', 800);
      fade(lt, tw('a short summary'), function () { box(R + 40, 210, 470, 230, 14, '#fff', '#c7cff5', 2); txt('SUMMARY', R + 60, 236, 13, '#3b4fb8', 800);
        [['Diagnosis.', 'Biopsy class guides treatment.'], ['Treatment.', 'Induction, then maintenance.'], ['Practice.', 'Track proteinuria and eGFR.']].forEach(function (r, i) { txt(r[0], R + 60, 276 + i * 50, 16, NAVY, 800); txt(r[1], R + 160, 276 + i * 50, 16, INK, 600); }); });
      fade(lt, tw('an evidence scorecard'), function () { box(R + 540, 160, 290, 280, 16, '#fff', '#c7cff5', 2); txt('EVIDENCE SCORECARD', R + 560, 186, 13, '#3b4fb8', 800);
        [0, 1, 2].forEach(function (i) { var Y = 222 + i * 70; box(R + 560, Y - 16, 90 - i * 14, 30, 8, 'rgba(59,79,184,.18)'); box(R + 560, Y + 26, 230 - i * 30, 9, 4.5, '#e2e8f0'); if (i < 2) box(R + 560, Y + 50, 250, 1.5, 0, '#e2e8f0'); }); });
      fade(lt, tw('guideline positions'), function () { chip(R + 40, 470, 'Guideline positions', '#3b4fb8', '#fff', 15, 34); chip(R + 250, 470, 'References', 'rgba(59,79,184,.12)', '#3b4fb8', 15, 34); });
    }
  },
  /* 4 · four languages */
  function langs(lt, T) {
    screen(R + 10, 50, 850, 540, 'Understanding CKD');
    var L = [['EN', 'English', 'reading'], ['TL', 'Tagalog', 'Tagalog'], ['CEB', 'Cebuano', 'Cebuano'], ['KAP', 'Kapampangan', 'Kapampangan']], k = 0;
    L.forEach(function (l, i) { if (i && on(lt, tw(l[2]))) k = i; });
    box(R + 12, 84, 846, 56, 0, '#1f3864'); txt('Renal Care Matters', R + 36, 112, 16, '#fff', 800);
    L.forEach(function (l, i) { var X = R + 560 + i * 72, act = i === k; box(X, 96, 62, 32, 16, act ? '#0e4a50' : 'rgba(255,255,255,.12)', act ? '#7fd1d6' : 'rgba(255,255,255,.3)', 1.5); txt(l[0], X + 31, 112, 14, '#fff', 800, 'center'); });
    var tb = tw('Tap the buttons'); var hl = Math.max(0, Math.min(1, (lt - tb) * 3)) * (1 - fadeIn(lt, tw('English') + .3, .3)); if (hl > 0) { x.save(); x.globalAlpha = hl; box(R + 552, 90, 296, 44, 12, null, ORANGE, 3); x.restore(); }
    if (k) tap(lt, tw(L[k][2]), R + 591 + k * 72, 112);
    var u = k ? fadeIn(lt, tw(L[k][2]), .35) : 1;
    x.save(); x.globalAlpha = u; txt(L[k][1], R + 40, 200, 44, NAVY, 800); bars(R + 40, 250, 760, 7, '#e2e8f0', 26); x.restore();
    box(R + 40, 446, 790, 110, 14, '#f8fafc', '#e2e8f0'); txt('The same guide, in four languages', R + 70, 486, 20, TEAL, 800); txt('Your choice is remembered on every guide.', R + 70, 520, 16, GRAY, 700);
  },
  /* 5 · tap-to-define + figures */
  function define(lt, T) {
    screen(R + 10, 50, 850, 540, 'Understanding CKD');
    var tt = tw('Tap it to see'), tf = tw('Tap any figure');
    txt('What the blood test shows', R + 40, 120, 26, NAVY, 800);
    x.font = '500 19px ' + F; var a = 'Your doctor checks ', wa = x.measureText(a).width, wd = x.measureText('creatinine').width;
    txt(a, R + 40, 172, 19, INK, 500); txt('creatinine', R + 40 + wa, 172, 19, '#0e4a50', 700); dotted(R + 40 + wa, 186, wd, TEAL); txt(' to see how well the kidneys filter.', R + 40 + wa + wd, 172, 19, INK, 500);
    var hl = fadeIn(lt, tw('dotted underline'), .3) * (1 - fadeIn(lt, tt, .3)); if (hl > 0) { x.save(); x.globalAlpha = hl; box(R + 32 + wa, 154, wd + 16, 40, 8, null, ORANGE, 3); x.restore(); }
    bars(R + 40, 218, 760, 3, '#e2e8f0', 26);
    tap(lt, tt, R + 40 + wa + wd / 2, 172);
    var cardA = fadeIn(lt, tt + .3, .3) * (1 - fadeIn(lt, tf - .3, .3));
    if (cardA > 0) { x.save(); x.globalAlpha = cardA; box(R + 80 + wa - 120, 200, 430, 150, 14, '#fff', TEAL, 2);
      txt('creatinine', R + wa - 20, 230, 18, '#0e4a50', 800); wrapTxt('A waste product from muscle. The kidneys filter it out, so its blood level shows how well they work.', R + wa - 20, 262, 390, 15, INK, 600, 22);
      txt('See in glossary ›', R + wa - 20, 330, 14, TEAL, 800); x.restore(); }
    // a figure
    box(R + 40, 300, 330, 230, 14, '#e6f4f2'); bean(R + 150, 415, .6, TEAL); bean(R + 260, 415, -.6, TEAL); txt('Figure 1', R + 56, 322, 13, NAVY, 800);
    tap(lt, tf + .1, R + 205, 415);
    popIn(lt, tf + .4, R + 435, 320, function () { box(R + 10, 50, 850, 540, 16, 'rgba(10,16,28,.9)');
      box(R + 180, 90, 510, 320, 14, '#e6f4f2'); bean(R + 345, 250, 1.05, TEAL); bean(R + 525, 250, -1.05, TEAL);
      wrapTxt('Your two kidneys sit below the ribs, on either side of the spine. Each filters blood all day long.', R + 180, 446, 510, 17, '#fff', 700, 26);
      box(R + 790, 70, 50, 50, 25, 'rgba(255,255,255,.15)'); ic('close', R + 815, 95, .45, '#fff'); });
  },
  /* 6 · Focus mode */
  function focusmode(lt, T) {
    var tf = tw('tap the teal Focus'), ts = tw('Make the text larger'), tsf = tw('switch the font'), td = tw('dim all but');
    var f = ease(fadeIn(lt, tf + .6, .7));
    screen(R + 10, 50, 850, 540, 'Eating on dialysis');
    x.save(); x.globalAlpha = 1 - f;
    box(R + 12, 84, 846, 48, 0, '#f1f5f9'); var px = R + 30; ['Search', 'Overview', 'Protein', 'Potassium', 'Phosphorus', 'Fluids'].forEach(function (p) { x.font = '700 14px ' + F; var w = x.measureText(p).width + 26; box(px, 93, w, 30, 15, '#fff', '#cbd5e1', 1.5); txt(p, px + w / 2, 108, 14, NAVY, 700, 'center'); px += w + 8; });
    box(R + 600, 160, 230, 150, 12, '#e7f5ef'); bean(R + 680, 235, .45, GREEN); bean(R + 750, 235, -.45, GREEN);
    fab(R + 800, 540, '#1f3864', 'ecg', .9);
    x.restore();
    // the floating buttons, bottom left of the page: Focus above the bookmark button
    var pulse = lt > tf && lt < tf + 1.2 ? 1 + .1 * Math.max(0, Math.sin((lt - tf) * 10)) : 1;
    if (f < 1) { x.save(); x.globalAlpha = 1 - f; fab(R + 50, 480, '#1A6B72', 'focus', pulse); fab(R + 50, 536, '#C55A11', 'ribbon', .9); x.restore(); }
    var ht = fadeIn(lt, tf - .2, .3) * (1 - fadeIn(lt, tf + .5, .3)); if (ht > 0) { x.save(); x.globalAlpha = ht; box(R + 82, 466, 150, 28, 8, 'rgba(31,56,100,.92)'); txt('Focus mode (F)', R + 157, 480, 13, '#fff', 700, 'center'); x.restore(); }
    tap(lt, tf + .2, R + 50, 480);
    var big = ease(fadeIn(lt, ts + .4, .5)), serif = on(lt, tsf + .3), dim = ease(fadeIn(lt, td + .5, .5));
    var colX = R + 40 + f * 110, sz = 17 + big * 3, lh = 30 + big * 4, fam = serif ? 'Georgia, "Times New Roman", serif' : F, top = 170;
    txt('Potassium', colX, top - 10, 26 + big * 2, NAVY, 800);
    var paras = [['Potassium keeps the heart beating steadily,', 'but on dialysis it can build up between sessions.'], ['Bananas, coconut water and dried fish', 'are high in potassium. Ask how much is right.'], ['Boiling vegetables and draining the water', 'lowers their potassium.']], y = top + 34;
    paras.forEach(function (p, i) { x.save(); x.globalAlpha = i === 1 ? 1 : 1 - .68 * dim; if (i === 1 && dim > 0) box(colX - 12, y - 18, 560, lh * 2 + 6, 8, 'rgba(26,107,114,' + (.07 * dim) + ')');
      p.forEach(function (l, j) { x.font = '500 ' + sz + 'px ' + fam; x.fillStyle = INK; x.textAlign = 'left'; x.textBaseline = 'middle'; x.fillText(l, colX, y + j * lh); }); x.restore(); y += lh * 2 + 18; });
    if (f > 0) { x.save(); x.globalAlpha = f; box(R + 12, 84, 846, 52, 0, '#0f2a44'); txt('Eating on dialysis', R + 34, 102, 13, 'rgba(255,255,255,.7)', 700); txt('Potassium', R + 34, 122, 16, '#fff', 800);
      var pr = Math.min(.55, .2 + Math.max(0, lt - tf) * .04); box(R + 12, 133, 846, 3, 0, 'rgba(255,255,255,.15)'); box(R + 12, 133, 846 * pr, 3, 0, '#f59e0b');
      txt(Math.max(3, Math.round(11 - pr * 10)) + ' min left', R + 700, 111, 14, '#fde68a', 800, 'right'); box(R + 730, 94, 60, 34, 17, 'rgba(255,255,255,.14)'); txt('Aa', R + 760, 111, 15, '#fff', 800, 'center');
      box(R + 802, 94, 34, 34, 17, 'rgba(255,255,255,.14)'); ic('close', R + 819, 111, .42, '#fff'); fab(R + 50, 536, '#C55A11', 'ribbon', .9); x.restore(); }
    var sp = ease(fadeIn(lt, ts - .1, .4)); tap(lt, ts - .3, R + 760, 111);
    if (sp > 0) { x.save(); x.globalAlpha = sp; var X = R + 586, Y = 148; box(X, Y, 262, 176, 14, '#fff', '#cbd5e1', 2); txt('Reading settings', X + 18, Y + 26, 15, NAVY, 800);
      txt('Text size', X + 18, Y + 60, 13, GRAY, 700); ['A−', 'A', 'A+'].forEach(function (a, i) { var act = (i === 2 && big > .5) || (i === 1 && big <= .5); box(X + 100 + i * 52, Y + 46, 46, 28, 14, act ? TEAL : '#f1f5f9', act ? TEAL : '#cbd5e1'); txt(a, X + 123 + i * 52, Y + 60, 14, act ? '#fff' : NAVY, 800, 'center'); });
      txt('Font', X + 18, Y + 104, 13, GRAY, 700); [['Sans', !serif], ['Serif', serif]].forEach(function (a, i) { box(X + 100 + i * 76, Y + 90, 70, 28, 14, a[1] ? TEAL : '#f1f5f9', a[1] ? TEAL : '#cbd5e1'); txt(a[0], X + 135 + i * 76, Y + 104, 14, a[1] ? '#fff' : NAVY, 800, 'center'); });
      txt('Paragraph focus', X + 18, Y + 148, 13, GRAY, 700); box(X + 190, Y + 134, 52, 28, 14, dim > .5 ? TEAL : '#cbd5e1'); x.beginPath(); x.arc(X + (dim > .5 ? 228 : 204), Y + 148, 11, 0, Math.PI * 2); x.fillStyle = '#fff'; x.fill();
      x.restore(); tap(lt, ts + .3, R + 790, 208); tap(lt, tsf + .2, R + 797, 252); tap(lt, td + .3, R + 802, 296); }
  },
  /* 7 · Listen + figure slideshow */
  function listen(lt, T) {
    screen(R + 10, 50, 850, 540, 'Lupus nephritis');
    txt('Lupus nephritis', R + 40, 112, 32, NAVY, 800); txt('Published Jun 25, 2026 · Read time ~34 min', R + 40, 148, 15, GRAY, 700);
    var tl = tw('Tap Listen'), tsl = tw('Figure slideshow');
    var btn = 1 + 0.06 * Math.max(0, Math.sin((lt - tl) * 9)) * (lt > tl && lt < tl + 1.2 ? 1 : 0);
    x.save(); x.translate(R + 140, 196); x.scale(btn, btn); box(-100, -20, 200, 40, 20, '#1F3864'); ic('headphones', -76, 0, .45, '#fff'); txt('Listen to this guide', -56, 0, 15, '#fff', 800); x.restore();
    box(R + 260, 176, 210, 40, 20, '#fff', '#1F3864', 2); txt('Figure slideshow (10)', R + 365, 196, 15, '#1F3864', 800, 'center');
    tap(lt, tl + .1, R + 140, 196);
    var sentences = [[R + 40, 250, 780], [R + 40, 282, 520], [R + 580, 282, 240], [R + 40, 314, 700], [R + 40, 346, 460]];
    var k = on(lt, tl + .6) && !on(lt, tsl) ? Math.min(4, Math.floor((lt - tl - .6) / 1.3)) : -1;
    sentences.forEach(function (s, i) { if (i === k) box(s[0] - 6, s[1] - 13, s[2] + 12, 26, 6, 'rgba(250,204,21,.45)'); box(s[0], s[1] - 4, s[2], 9, 4.5, i === k ? '#a16207' : '#cbd5e1'); });
    fade(lt, tw('in English'), function () { chip(R + 520, 120, 'English', 'rgba(26,107,114,.12)', TEAL, 14, 28); });
    var pb = ease(fadeIn(lt, tl + .5, .5)); if (pb > 0) { var Y = 610 - pb * 100;
      x.save(); rr(R + 12, 380, 846, 208, 0); x.clip(); box(R + 30, Y, 810, 74, 16, '#0f2a44');
      [['prev', R + 80], [on(lt, tl + .6) ? 'pause' : 'play', R + 140], ['next', R + 200]].forEach(function (b, i) { x.beginPath(); x.arc(b[1], Y + 37, 23, 0, Math.PI * 2); x.fillStyle = i === 1 ? '#f0a81e' : 'rgba(255,255,255,.14)'; x.fill(); ic(b[0], b[1], Y + 37, .72, i === 1 ? '#13233f' : '#fff'); });
      box(R + 250, Y + 20, 70, 34, 17, 'rgba(255,255,255,.14)'); txt('1×', R + 285, Y + 37, 15, '#fff', 800, 'center');
      box(R + 336, Y + 20, 210, 34, 17, 'rgba(255,255,255,.14)'); txt('Natural voice · Ryan', R + 441, Y + 37, 14, '#fff', 700, 'center');
      txt(on(lt, tsl) ? 'Figure 3 of 10' : 'Introduction', R + 820, Y + 37, 14, 'rgba(255,255,255,.75)', 700, 'right'); x.restore(); }
    tap(lt, tsl, R + 365, 196);
    popIn(lt, tsl + .4, R + 435, 300, function () { box(R + 10, 50, 850, 450, 16, 'rgba(10,16,28,.9)');
      box(R + 200, 80, 470, 280, 14, '#eceffd'); bean(R + 360, 225, .95, '#3b4fb8'); bean(R + 510, 225, -.95, '#3b4fb8');
      txt('Figure 3', R + 435, 106, 15, NAVY, 800, 'center'); wrapTxt('Each picture stays on screen while its description is read aloud.', R + 200, 400, 470, 17, '#fff', 700, 26); });
  },
  /* 8 · bookmarks + resume */
  function marks(lt, T) {
    screen(R + 10, 50, 850, 540, 'Hemodialysis access');
    var tr = tw('Tap the ribbon'), tb = tw('The orange bookmark'), tc = tw('when you come back');
    var heads = ['What a fistula is', 'Caring for your access', 'Warning signs'];
    heads.forEach(function (h, i) { var Y = 112 + i * 140; txt(h, R + 40, Y, 24, NAVY, 800); x.font = '800 24px ' + F; var w = x.measureText(h).width;
      var onp = i === 1 && on(lt, tr + .5); rib(R + 64 + w, Y, onp); bars(R + 40, Y + 36, 740, 3, '#e2e8f0', 24); if (i === 1) tap(lt, tr + .3, R + 64 + w, Y); });
    var ty = fadeIn(lt, tr + .7, .3) * (1 - fadeIn(lt, tr + 2.6, .3)); if (ty > 0) { x.save(); x.globalAlpha = ty; box(R + 260, 520, 360, 44, 10, '#1F3864'); txt('Bookmarked.', R + 440, 542, 16, '#fff', 800, 'center'); x.restore(); }
    fab(R + 50, 536, '#C55A11', 'ribbon', 1 + (lt > tb && lt < tb + 1 ? .1 * Math.max(0, Math.sin((lt - tb) * 10)) : 0)); tap(lt, tb + .2, R + 50, 536);
    var dr = ease(fadeIn(lt, tb + .5, .45)) * (1 - ease(fadeIn(lt, tc - .3, .4)));
    if (dr > 0) { x.save(); rr(R + 10, 50, 850, 540, 16); x.clip(); var X = R + 860 - 330 * dr; box(X, 50, 330, 540, 0, '#fff', '#cbd5e1', 2); box(X, 50, 330, 70, 0, '#1F3864');
      txt('My bookmarks', X + 20, 80, 20, '#fff', 800); txt('Saved on this device only', X + 20, 104, 12, 'rgba(255,255,255,.8)', 600);
      txt('BOOKMARKS', X + 20, 150, 12, TEAL, 800); rib(X + 34, 186, true); txt('Caring for your access', X + 56, 186, 16, NAVY, 800);
      ['Back up all', 'Restore', 'Forget where I left off'].forEach(function (b, i) { box(X + 20, 430 + i * 44, 200 + (i === 2 ? 60 : 0), 34, 8, '#fff', '#cbd5e1'); txt(b, X + 34, 447 + i * 44, 14, i === 2 ? '#C00000' : NAVY, 700); }); x.restore(); }
    popIn(lt, tc + .3, R + 435, 520, function () { box(R + 130, 490, 610, 70, 14, '#1F3864'); txt('Pick up where you left off?', R + 156, 514, 17, '#fff', 800); txt('Warning signs · 42% through', R + 156, 538, 14, 'rgba(255,255,255,.85)', 600);
      box(R + 600, 505, 110, 40, 10, '#C55A11'); txt('Resume', R + 655, 525, 16, '#fff', 800, 'center'); });
    tap(lt, tc + 1.6, R + 655, 525);
  },
  /* 9 · sources + side rail */
  function sources(lt, T) {
    screen(R + 10, 50, 850, 540, 'Lupus nephritis');
    var tp = tw('the date it was published'), tr = tw('the side rail');
    txt('Lupus nephritis', R + 40, 112, 30, NAVY, 800);
    fade(lt, tp - .2, function () { chip(R + 40, 140, 'Published Jun 25, 2026', 'rgba(31,56,100,.1)', NAVY, 14, 30); chip(R + 260, 140, 'References: 10', 'rgba(26,107,114,.12)', TEAL, 14, 30); });
    bars(R + 40, 200, 640, 8, '#e2e8f0', 26);
    // end of the guide: references
    fade(lt, tw('lists its sources'), function () { box(R + 40, 420, 640, 140, 12, '#f8fafc', '#e2e8f0'); txt('References', R + 60, 448, 17, NAVY, 800);
      [0, 1].forEach(function (i) { txt((i + 1) + '.', R + 60, 482 + i * 30, 14, TEAL, 800); bars(R + 84, 478 + i * 30, 560, 1, '#cbd5e1'); }); });
    // side rail (computers)
    var items = [['Summary', 'cards'], ['Graphics', 'book'], ['References', 'test'], ['Glossary', 'search'], ['Share', 'next']];
    var ra = fadeIn(lt, tr - .2, .4); if (ra > 0) { x.save(); x.globalAlpha = ra; box(R + 790, 120, 56, 300, 14, '#fff', '#cbd5e1', 2);
      items.forEach(function (it, i) { var Y = 150 + i * 56, act = i === 2 && on(lt, tw('references') + .2); if (act) box(R + 796, Y - 22, 44, 44, 10, 'rgba(26,107,114,.14)'); ic(it[1], R + 818, Y, .42, act ? TEAL : NAVY); }); x.restore();
      items.forEach(function (it, i) { var t0 = tw(it[0].toLowerCase() === 'graphics' ? 'figures' : (it[0] === 'Share' ? 'sharing' : it[0].toLowerCase())); var a = fadeIn(lt, t0, .2) * (1 - fadeIn(lt, t0 + .9, .3)); if (a > 0) { x.save(); x.globalAlpha = a; box(R + 690, 136 + i * 56, 92, 28, 8, 'rgba(31,56,100,.92)'); txt(it[0], R + 736, 150 + i * 56, 13, '#fff', 700, 'center'); x.restore(); } }); }
    var tref = tw('references'); tap(lt, tref + .1, R + 818, 262);
    var dr = ease(fadeIn(lt, tref + .4, .45)); if (dr > 0) { x.save(); rr(R + 10, 50, 780, 540, 16); x.clip(); var X = R + 790 - 380 * dr; box(X, 84, 380, 500, 0, '#fff', '#cbd5e1', 2);
      txt('References (10)', X + 20, 114, 18, NAVY, 800); for (var i = 0; i < 6; i++) { txt((i + 1) + '.', X + 20, 156 + i * 60, 14, TEAL, 800); bars(X + 44, 150 + i * 60, 300, 2, '#e2e8f0', 16); } x.restore(); }
  },
  /* 10 · closing */
  function close(lt, T) {
    popIn(lt, .3, R + 430, 200, function () { box(R + 110, 100, 640, 200, 22, '#fff', '#dfe6f0', 2); x.save(); rr(R + 110, 100, 640, 200, 22); x.clip(); x.fillStyle = TEAL; x.fillRect(R + 110, 100, 640, 8); x.restore();
      ic('book', R + 180, 200, .9, TEAL); wrapTxt('Understand your kidneys. Bring good questions to your visit.', R + 240, 180, 470, 22, NAVY, 800, 32); });
    fade(lt, tw('do not replace'), function () { box(R + 110, 320, 640, 70, 16, '#fff7ed', '#fdba74', 2); txt('They do not replace your own doctor’s advice.', R + 430, 355, 19, '#9a3412', 800, 'center'); });
    popIn(lt, tw('Find them all'), R + 430, 450, function () { box(R + 150, 420, 560, 64, 32, NAVY); txt('renalcarematters.com/guides', R + 430, 452, 24, '#fff', 800, 'center'); });
    fade(lt, tw('Thank you'), function () { txt('Thank you for reading.', R + 430, 530, 26, TEAL, 800, 'center'); });
  }
];
