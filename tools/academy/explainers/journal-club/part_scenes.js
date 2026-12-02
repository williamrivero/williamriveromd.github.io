/* ---------- Journal Club explainer scenes (Nov 30 2026, Dr. Rivero: an explainer that guides the reader through the
   section). Female guide in teal scrubs, Lessac voice. Mock screens follow the live Journal Club pages; placeholder
   bars stand in for prose, and no number, verdict or citation is invented.
   Re-cut Dec 2 2026 for the new landing layout: appraisals first (search, topic and verdict-label filters in a left
   sidebar, appraisal tiles), then the Appraise it yourself checklist, then the folded How this Journal Club works;
   appraisal pages gained a visual abstract that opens full screen. Topic and label counts are the ones on the page that
   day. ---------- */
window.plates = 0; window.NIMG = 0;
var JCP = '#4B3280', JCT = '#1a6b72', NAV2 = '#1f3864', AMB = '#c2410c', SLATE = '#475569', LINE = '#dfe6f0';
var VERD = [['Practice-changing', '#15803d', '#dcfce7'], ['Practice-informing', '#1d4ed8', '#dbeafe'],
            ['Promising, not ready', '#b45309', '#fef3c7'], ['Hypothesis-generating', '#6d28d9', '#ede9fe'],
            ['Evidence watch', '#b91c1c', '#fee2e2']];

function hl(lt, a, b, X, Y, w, h, col) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return;
  x.save(); x.globalAlpha = u; box(X - 4, Y - 4, w + 8, h + 8, 12, null, col || ORANGE, 3.5); x.restore(); }
function btn(X, Y, label, w, act, col) { col = col || JCP; box(X, Y, w, 32, 16, act ? col : '#fff', act ? col : '#cbd5e1', 1.5);
  txt(label, X + w / 2, Y + 16, 12.5, act ? '#fff' : NAVY, 800, 'center'); }
function tag(X, Y, label, fg, bg, sz) { sz = sz || 12; x.font = '800 ' + sz + 'px ' + F; var w = x.measureText(label).width + 20;
  box(X, Y, w, sz + 12, (sz + 12) / 2, bg); txt(label, X + w / 2, Y + (sz + 12) / 2, sz, fg, 800, 'center'); return w; }
function pillrow(X, Y, labels, act) { var cx = X; labels.forEach(function (l, i) { x.font = '700 12px ' + F; var w = x.measureText(l).width + 22;
  box(cx, Y, w, 26, 13, i === act ? 'rgba(75,50,128,.14)' : '#fff', i === act ? JCP : '#cbd5e1', 1.4);
  txt(l, cx + w / 2, Y + 13, 12, i === act ? JCP : SLATE, i === act ? 800 : 700, 'center'); cx += w + 6; }); return cx; }
/* the Journal Club hero band */
function jcHero(X, Y, w, h) { x.save(); rr(X, Y, w, h, 14); x.clip();
  var g = x.createLinearGradient(X, Y, X + w, Y + h); g.addColorStop(0, '#efeaf8'); g.addColorStop(.5, '#e7f1f0'); g.addColorStop(1, '#f6f1e6');
  x.fillStyle = g; x.fillRect(X, Y, w, h);
  x.fillStyle = 'rgba(75,50,128,.10)'; x.font = '800 15px ' + F;
  ['appraise', 'certainty', 'bias', 'GRADE', 'evidence', 'verdict'].forEach(function (s, i) { x.fillText(s, X + 24 + (i % 3) * 230, Y + 34 + Math.floor(i / 3) * (h - 60)); });
  x.restore(); }
/* a mock appraisal page body */
function appraisal(X, Y, w, h, title) { screen(X, Y, w, h, 'renalcarematters.com/journal-club');
  txt(title || 'An appraisal', X + 22, Y + 62, 17, NAVY, 800); }


/* the landing's left sidebar: filter box, topics, labels */
var TOPICS = [['All topics', 26], ['Dialysis', 5], ['Glomerular disease', 6], ['CKD & diabetes', 4], ['Blood pressure', 2], ['AKI & critical care', 3]];
var VCOUNT = [0, 18, 3, 4, 1];
function sideFilter(X, Y, w, typed, act) {
  box(X, Y, w, 34, 10, '#fff', '#cbd5e1', 1.5); ic('search', X + 18, Y + 17, .38, SLATE);
  txt(typed || 'Filter appraisals', X + 34, Y + 17, 12, typed ? NAVY : '#94a3b8', typed ? 700 : 600);
  box(X, Y + 44, w, 30 + TOPICS.length * 27, 12, '#fff', LINE, 1.5);
  txt('TOPICS', X + 12, Y + 60, 10.5, JCP, 800);
  TOPICS.forEach(function (t, i) { var by = Y + 72 + i * 27, sel = i === act;
    if (sel) box(X + 6, by, w - 12, 24, 8, JCP);
    txt(t[0], X + 14, by + 12, 11.5, sel ? '#fff' : NAVY, 700);
    box(X + w - 34, by + 4, 24, 16, 8, sel ? 'rgba(255,255,255,.25)' : '#eef2f7'); txt(String(t[1]), X + w - 22, by + 12, 10, sel ? '#fff' : SLATE, 800, 'center'); });
}
/* one appraisal tile (placeholder title bars, a verdict tag) */
function tile(X, Y, w, h, vi, feat) {
  box(X, Y, w, h, 12, '#fff', feat ? 'rgba(75,50,128,.35)' : LINE, feat ? 2 : 1.4);
  var tw2 = feat ? 150 : 56; box(X + 10, Y + 10, tw2, h - 20, 9, '#efeaf8');
  ic('book', X + 10 + tw2 / 2, Y + h / 2, feat ? .9 : .45, 'rgba(75,50,128,.35)');
  var cx = X + tw2 + 24, v = VERD[vi];
  if (feat) { txt('NEWEST', cx, Y + 26, 10.5, JCP, 800); box(cx, Y + 42, w - tw2 - 60, 12, 6, '#cfd8e6'); box(cx, Y + 62, (w - tw2 - 60) * .7, 12, 6, '#cfd8e6'); bars(cx, Y + 88, w - tw2 - 60, 3, '#e8edf4'); tag(cx, Y + h - 34, v[0], v[1], v[2], 10.5); }
  else { tag(cx, Y + 10, v[0], v[1], v[2], 10); box(cx, Y + 34, (w - tw2 - 60) * .85, 10, 5, '#cfd8e6'); box(cx, Y + 52, 140, 7, 3.5, '#e8edf4'); }
}

var scenes = [

/* 1 · welcome: the hero ---------------------------------------------------- */
function (lt) {
  var X = 430, Y = 96, w = 790, h = 340;
  fade(lt, .3, function () { jcHero(X, Y, w, h);
    tag(X + 26, Y + 24, 'BROADEN · JOURNAL CLUB', JCP, '#e4dcf3', 11.5);
    txt('Journal', X + 26, Y + 92, 54, NAVY, 800); x.font = '800 54px ' + F; txt('Club', X + 26 + x.measureText('Journal ').width, Y + 92, 54, JCP, 800);
    box(X + 26, Y + 124, 80, 5, 2.5, GOLD);
    txt('Careful readings of new kidney research: what each study found,', X + 26, Y + 156, 15.5, SLATE, 600);
    txt('how far to trust it, and what it changes in the Philippines.', X + 26, Y + 180, 15.5, SLATE, 600); });
  hl(lt, tw('how far to trust it'), tw('and what it changes') + .6, X + 22, Y + 168, 420, 24, JCP);
  popIn(lt, .9, X + 210, Y + 228, function () { box(X + 26, Y + 210, 380, 38, 19, '#fff', '#cfc6e4', 1.6);
    ic('search', X + 48, Y + 229, .4, SLATE); txt('Search every appraisal', X + 66, Y + 229, 13, SLATE, 600); });
  [['26', 'appraisals'], ['', 'New entries every month'], ['', 'Free · physician-written']].forEach(function (c, i) {
    popIn(lt, 1.3 + i * .25, X + 120 + i * 200, Y + 284, function () {
      var lbl = c[0] ? c[0] + ' ' + c[1] : c[1]; x.font = '700 12px ' + F; var ww = x.measureText(lbl).width + 26, bx = X + 26 + [0, 128, 320][i];
      box(bx, Y + 268, ww, 32, 16, '#fff', '#d9d3ea', 1.4); txt(lbl, bx + 13, Y + 284, 12, i ? SLATE : JCP, i ? 700 : 800); }); });
},

/* 2 · the menu ------------------------------------------------------------- */
function (lt) {
  var X = 430, Y = 90, w = 800, h = 320;
  screen(X, Y, w, h, 'renalcarematters.com');
  ['HOME', 'LEARN', 'BROADEN', 'REVIEW', 'CONNECT'].forEach(function (l, i) {
    var on2 = l === 'BROADEN' && lt > tw('Broaden');
    txt(l, X + 40 + i * 118, Y + 56, 13, on2 ? GOLD : NAVY, 800); });
  tap(lt, tw('Broaden'), X + 40 + 2 * 118 + 30, Y + 56);
  fade(lt, tw('Broaden') + .4, function () {
    box(X + 230, Y + 76, 440, 216, 14, '#fff', LINE, 2);
    box(X + 246, Y + 92, 408, 64, 10, '#faf7ff', '#e6e0f3', 1.5);
    txt('Guides', X + 262, Y + 114, 15, NAVY, 800); txt('The library: curated topics', X + 262, Y + 136, 12, SLATE, 600);
    box(X + 246, Y + 166, 408, 112, 10, '#f6f2fb', JCP, 2);
    txt('Journal Club', X + 262, Y + 188, 15, JCP, 800); txt('Appraise new kidney research before you use it', X + 262, Y + 208, 11.5, SLATE, 600);
    pillrow(X + 262, Y + 222, ['Latest appraisals', 'Appraise it yourself'], -1);
    pillrow(X + 262, Y + 250, ['How we appraise', 'Verdict labels'], -1); });
  hl(lt, tw('next to the Guides'), tw('The guides are the library'), X + 246, Y + 166, 408, 112, JCP);
  fade(lt, tw('dated reading'), function () { tag(X + 530, Y + 177, 'One study · dated', '#fff', JCP, 11); });
},

/* 3 · appraisals first: search and topics ----------------------------------- */
function (lt) {
  var X = 410, Y = 78, w = 830, h = 380;
  screen(X, Y, w, h, 'renalcarematters.com/journal-club');
  txt('APPRAISALS', X + 24, Y + 56, 10.5, JCP, 800);
  txt('All appraisals, newest first', X + 24, Y + 80, 20, NAVY, 800);
  hl(lt, tw('come first'), tw('Type a word'), X + 20, Y + 66, 300, 28, JCP);
  var typed = '', q = 'dialysis', t0 = tw('Type a word');
  if (lt > t0) typed = q.slice(0, Math.min(q.length, Math.floor((lt - t0) / .09)));
  var act = lt > tw('pick a topic') + .3 ? 1 : 0;
  if (lt > tw('pick a topic') + .3) typed = '';
  sideFilter(X + 24, Y + 104, 220, typed, act);
  tap(lt, tw('pick a topic') + .2, X + 80, Y + 176 + 27 + 12);
  var narrowed = lt > tw('narrows to match');
  txt(narrowed ? '5 appraisals' : (typed ? 'Filtering…' : '26 appraisals'), X + 266, Y + 116, 12, SLATE, 800);
  if (!narrowed) { tile(X + 266, Y + 130, 540, 128, 1, true); tile(X + 266, Y + 266, 540, 80, 1); }
  else fade(lt, tw('narrows to match'), function () { [1, 1, 1].forEach(function (v, i) { tile(X + 266, Y + 130 + i * 76, 540, 68, v); }); }, .3);
},

/* 4 · the verdict labels in the sidebar ------------------------------------ */
function (lt) {
  var X = 430, Y = 84, w = 800;
  box(X, Y, 360, 360, 14, '#fff', LINE, 2);
  txt('WHAT THE LABELS MEAN', X + 18, Y + 26, 11, JCP, 800);
  var cue = ['Practice-changing', 'Evidence watch'], picked = lt > tw('Tap a label') + .3;
  VERD.forEach(function (v, i) { var by = Y + 46 + i * 60;
    var lit = (lt > tw(cue[0]) && lt < tw(cue[1]) + .8) ? fadeIn(lt, tw(cue[0]) + i * .35, .3) : 0;
    if (lit > 0 || (picked && i === 2)) box(X + 10, by - 4, 340, 54, 10, (picked && i === 2) ? 'rgba(180,83,9,.10)' : 'rgba(75,50,128,' + (.06 * lit) + ')', (picked && i === 2) ? '#b45309' : null, 2);
    tag(X + 20, by + 2, v[0], v[1], v[2], 11);
    box(X + 312, by + 4, 28, 18, 9, '#eef2f7'); txt(String(VCOUNT[i]), X + 326, by + 13, 10.5, SLATE, 800, 'center');
    bars(X + 20, by + 32, 280, 1, '#e8edf4'); });
  hl(lt, tw('with how many'), tw('Tap a label'), X + 308, Y + 46, 36, 290, ORANGE);
  tap(lt, tw('Tap a label') + .2, X + 80, Y + 46 + 2 * 60 + 12);
  box(X + 384, Y, 416, 360, 14, '#fff', LINE, 2);
  txt(picked ? '3 appraisals' : '26 appraisals', X + 402, Y + 26, 12, SLATE, 800);
  if (!picked) { tile(X + 400, Y + 44, 384, 70, 1); tile(X + 400, Y + 122, 384, 70, 3); tile(X + 400, Y + 200, 384, 70, 2); tile(X + 400, Y + 278, 384, 70, 1); }
  else fade(lt, tw('Tap a label') + .3, function () { [0, 1, 2].forEach(function (i) { tile(X + 400, Y + 44 + i * 78, 384, 70, 2); }); }, .3);
},

/* 5 · appraise it yourself ------------------------------------------------- */
function (lt) {
  var X = 420, Y = 96, w = 810, h = 330;
  screen(X, Y, w, h, 'Appraise it yourself');
  txt('Before you use a study in practice', X + 28, Y + 56, 15, NAVY, 800);
  var qs = ['Can I believe it?', 'What did it actually show?', 'Does it apply to my patient?', 'Check your own biases'];
  var cue = ['Can I believe it?', 'What did it show?', 'Does it apply', 'check your own biases'];
  qs.forEach(function (q, i) { var bx = X + 28 + (i % 2) * 390, by = Y + 76 + Math.floor(i / 2) * 100;
    box(bx, by, 362, 86, 12, i === 3 ? '#fffaf0' : '#fff', i === 3 ? '#e2c27a' : LINE, i === 3 ? 2 : 1.6);
    x.fillStyle = i === 3 ? '#a16207' : JCT; x.beginPath(); x.arc(bx + 26, by + 26, 14, 0, Math.PI * 2); x.fill();
    txt(String(i + 1), bx + 26, by + 27, 13, '#fff', 800, 'center');
    txt(q, bx + 50, by + 26, 14.5, i === 3 ? '#854d0e' : NAVY, 800); bars(bx + 50, by + 46, 280, 2, '#e8edf4');
    hl(lt, tw(cue[i]), tw(cue[i]) + 1.9, bx, by, 362, 86, i === 3 ? JCP : ORANGE); });
  fade(lt, tw('before you read the results'), function () {
    bars(X + 28, Y + 290, 520, 1, '#e8edf4'); btn(X + 580, Y + 280, 'Print the checklist', 170, true); });
},

/* 6 · how this Journal Club works (folded) --------------------------------- */
function (lt) {
  var X = 430, Y = 110, w = 790;
  var open = lt > tw('open How this') + .5, u = ease(fadeIn(lt, tw('open How this') + .5, .5));
  var hh = 92 + u * 200;
  box(X, Y, w, hh, 14, '#fff', LINE, 2);
  txt(open ? '▾' : '▸', X + 30, Y + 36, 16, JCP, 800); txt('How this Journal Club works', X + 50, Y + 36, 18, JCP, 800);
  txt('Why it exists, how it differs from the Guides, the eight steps, and how we keep it honest', X + 50, Y + 64, 12.5, SLATE, 600);
  tap(lt, tw('open How this') + .3, X + 200, Y + 36);
  if (u > 0) { x.save(); x.globalAlpha = u;
    var parts = [['What it is', 'why it exists'], ['Journal Club and Guides', 'how it differs'], ['Eight steps', 'how it differs'], ['How we keep it honest', 'keep it honest']];
    parts.forEach(function (p, i) { var bx = X + 30 + (i % 2) * 370, by = Y + 100 + Math.floor(i / 2) * 92;
      box(bx, by, 350, 80, 12, '#fbfbfe', LINE, 1.5); txt(p[0], bx + 16, by + 24, 13.5, NAVY, 800); bars(bx + 16, by + 44, 300, 2, '#e8edf4');
      hl(lt, tw(p[1]), tw(p[1]) + 1.6, bx, by, 350, 80, JCP); });
    x.restore(); }
},

/* 7 · appraise it first ---------------------------------------------------- */
function (lt) {
  var X = 430, Y = 86, w = 790, h = 330;
  appraisal(X, Y, w, h, 'An appraisal of one study');
  box(X + 22, Y + 80, 150, 26, 13, '#e2e8f0'); txt('verdict', X + 97, Y + 93, 11.5, '#94a3b8', 800, 'center');
  fade(lt, .4, function () { x.save(); x.translate(X + 150, Y + 76); x.rotate(-.12);
    box(0, 0, 150, 42, 8, '#fef3c7', '#d6b45f', 2); txt('decide first', 75, 21, 13, '#92400e', 800, 'center'); x.restore(); });
  bars(X + 22, Y + 124, 420, 3, '#e8edf4');
  txt('doi.org/10.xxxx/example', X + 22, Y + 176, 13, '#1d4ed8', 700);
  dotted(X + 22, Y + 186, 170, '#1d4ed8');
  tap(lt, tw('Open the paper'), X + 120, Y + 176);
  var bx = X + 470, by = Y + 70;
  box(bx, by, 290, 210, 14, '#f6f2fb', JCP, 2.5);
  txt('Appraise it first', bx + 18, by + 28, 15, JCP, 800);
  bars(bx + 18, by + 52, 250, 3, '#e3dcf2');
  txt('YOUR VERDICT', bx + 18, by + 108, 11, JCP, 800);
  ['', '', ''].forEach(function (_, i) { box(bx + 18 + i * 84, by + 120, 76, 24, 12, '#fff', '#cbd5e1', 1.2); });
  btn(bx + 18, by + 160, 'Save my verdict', 140, true);
  hl(lt, tw('record your own verdict'), tw('record your own verdict') + 2.4, bx, by, 290, 210, JCP);
},

/* 8 · record, save, then compare ------------------------------------------- */
function (lt) {
  var X = 470, Y = 90, w = 700, h = 330, tc = tw('Then compare');
  if (lt < tc) {
    box(X, Y, w, h, 16, '#f6f2fb', JCP, 2.5);
    txt('YOUR VERDICT', X + 26, Y + 30, 12.5, JCP, 800);
    var cx = X + 26, pick = 2;
    VERD.slice(0, 4).forEach(function (v, i) { x.font = '700 12px ' + F; var ww = x.measureText(v[0]).width + 22;
      var sel = i === pick && lt > tw('Pick a label');
      box(cx, Y + 46, ww, 30, 15, sel ? JCP : '#fff', sel ? JCP : '#cbd5e1', 1.5);
      txt(v[0], cx + ww / 2, Y + 61, 12, sel ? '#fff' : NAVY, 700, 'center');
      if (i === pick) tap(lt, tw('Pick a label'), cx + ww / 2, Y + 61); cx += ww + 7; });
    txt('YOUR CERTAINTY (optional)', X + 26, Y + 104, 12, JCP, 800);
    ['High', 'Moderate', 'Low', 'Very low'].forEach(function (l, i) { var ww = 88, bx2 = X + 26 + i * 96;
      var sel = i === 2 && lt > tw('add your certainty');
      box(bx2, Y + 118, ww, 30, 15, sel ? JCT : '#fff', sel ? JCT : '#cbd5e1', 1.5);
      txt(l, bx2 + ww / 2, Y + 133, 12, sel ? '#fff' : NAVY, 700, 'center');
      if (i === 2) tap(lt, tw('add your certainty'), bx2 + ww / 2, Y + 133); });
    txt('YOUR MAIN REASON, IN ONE LINE (optional)', X + 26, Y + 176, 12, JCP, 800);
    box(X + 26, Y + 190, 640, 44, 10, '#fff', '#cbd5e1', 1.5);
    fade(lt, tw('a reason'), function () { txt('Short follow-up, surrogate endpoint.', X + 40, Y + 212, 13, NAVY, 600); });
    btn(X + 26, Y + 256, 'Save my verdict', 160, lt > tw('tap Save my verdict'), JCP);
    tap(lt, tw('tap Save my verdict') + .3, X + 106, Y + 272);
    fade(lt, tw('stays on this device'), function () { ic('lock', X + 220, Y + 272, .5, JCT);
      txt('Saved on this device only. Nothing is sent.', X + 240, Y + 272, 13, JCT, 700); });
    return;
  }
  box(X, Y, w, h, 16, '#fff', LINE, 2);
  txt('YOUR VERDICT, BESIDE OURS', X + 26, Y + 30, 12.5, JCP, 800);
  [['You', JCT, 'Promising, not ready', 'Low'], ['This appraisal', JCP, 'Practice-informing', 'Moderate']].forEach(function (c, i) {
    var bx = X + 26 + i * 336;
    fade(lt, tc + .2 + i * .4, function () {
      box(bx, Y + 50, 312, 110, 12, i ? '#f6f2fb' : '#eef6f5', c[1], 2);
      txt(c[0], bx + 18, Y + 74, 13, c[1], 800);
      txt(c[2], bx + 18, Y + 104, 15, NAVY, 800);
      txt('Certainty: ' + c[3], bx + 18, Y + 130, 12.5, SLATE, 700); }); });
  ['Outcome 1', 'Outcome 2', 'Safety'].forEach(function (l, i) {
    fade(lt, tc + 1 + i * .3, function () {
      txt(l, X + 26, Y + 196 + i * 30, 12.5, SLATE, 700);
      box(X + 130, Y + 190 + i * 30, 70, 12, 6, '#e8edf4'); }); });
  fade(lt, tw('Disagreeing is fine'), function () {
    txt('Disagreeing is fine.', X + 300, Y + 200, 15, NAVY, 800);
    txt('The reasons matter more than the label.', X + 300, Y + 226, 14, NAVY, 700); });
  fade(lt, tw('reasons matter more'), function () { dotted(X + 300, Y + 240, 290, JCP); btn(X + 300, Y + 262, 'Change my verdict', 150, false); });
},

/* 9 · the visual abstract and its lightbox --------------------------------- */
function (lt) {
  var X = 430, Y = 80, w = 790, h = 360;
  appraisal(X, Y, w, h, 'An appraisal of one study');
  box(X + 22, Y + 84, w - 44, 54, 10, '#e9f6f2', '#bfe3d8', 1.5); txt('IN PLAIN WORDS', X + 36, Y + 100, 10.5, GREEN, 800); bars(X + 36, Y + 114, 600, 2, '#cfe9e0');
  function va(X0, Y0, s) { x.save(); x.translate(X0, Y0); x.scale(s, s);
    box(0, 0, 400, 225, 10, '#fff', '#d9d3ea', 2);
    box(0, 0, 400, 40, 10, '#efeaf8'); txt('JOURNAL CLUB · VISUAL ABSTRACT', 14, 13, 8.5, JCP, 800); box(14, 24, 300, 8, 4, '#c9bde4');
    ['WHO AND WHAT', 'WHAT THEY FOUND', 'HOW FAR TO TRUST IT'].forEach(function (t, i) { var cx = 14 + i * 128;
      txt(t, cx, 54, 7.5, JCP, 800);
      if (i === 1) { [0, 1, 2].forEach(function (k) { box(cx, 64 + k * 42, 116, 36, 6, '#e6f3f1'); box(cx + 8, 72 + k * 42, 60, 10, 5, '#7fb8b2'); box(cx + 8, 88 + k * 42, 90, 5, 2.5, '#cfe5e2'); }); }
      else bars(cx, 66, 112, 7, '#e8edf4', 12); });
    box(270, 150, 118, 50, 6, '#e6f3f1'); txt('What it means', 278, 162, 8.5, NAVY, 800); bars(278, 174, 100, 2, '#cfe5e2', 9);
    box(14, 206, 260, 6, 3, '#e2e8f0'); txt('© renalcarematters.com', 386, 210, 7, NAVY, 800, 'right');
    x.restore(); }
  var lbOpen = lt > tw('Tap it') + .35, u = ease(fadeIn(lt, tw('Tap it') + .35, .45));
  txt('VISUAL ABSTRACT', X + 22, Y + 160, 10.5, JCP, 800);
  va(X + 22, Y + 172, .8);
  hl(lt, tw('a visual abstract'), tw('Tap it'), X + 22, Y + 172, 320, 180, JCP);
  tap(lt, tw('Tap it'), X + 180, Y + 260);
  fade(lt, tw('on one page'), function () { txt('The study on one page:', X + 370, Y + 190, 14, NAVY, 800);
    ['the question', 'who was studied', 'what was found', 'how far to trust it', 'what it means'].forEach(function (s, i) { txt('• ' + s, X + 370, Y + 218 + i * 24, 13, SLATE, 650); }); });
  if (u > 0) { x.save(); x.globalAlpha = u; x.fillStyle = 'rgba(10,15,28,.9)'; x.fillRect(330, 0, W - 330, H);
    va(400 + (1 - u) * 20, 90 + (1 - u) * 60, .9 + .55 * u);
    var px = 1010, py = 90;
    fade(lt, tw('with its abbreviations'), function () { box(px, py, 220, 170, 12, 'rgba(255,255,255,.08)', 'rgba(255,255,255,.25)', 1.2);
      txt('Abbreviations', px + 16, py + 24, 13, '#fff', 800);
      ['HR · Hazard ratio', 'CI · Confidence interval', 'RCT · Randomized trial'].forEach(function (a, i) { txt(a, px + 16, py + 56 + i * 30, 12, 'rgba(255,255,255,.85)', 650); }); });
    fade(lt, tw('full screen'), function () { box(px, py + 190, 220, 34, 17, 'rgba(255,255,255,.12)'); txt('✕  Close', px + 110, py + 207, 12.5, '#fff', 800, 'center'); });
    x.restore(); }
},

/* 10 · how an appraisal reads ---------------------------------------------- */
function (lt) {
  var X = 430, Y = 80, w = 790, h = 350;
  screen(X, Y, w, h, 'One appraisal, in order');
  var secs = [['Bottom line', 'bottom line'], ['In plain words', 'plain words'], ['The question', 'the question'],
              ['Physiology first', 'the physiology'], ['What they found', 'the results'],
              ['How far to trust it', 'how far to trust it'], ['What it means in the Philippines', 'what it means here at home']];
  secs.forEach(function (s, i) { var by = Y + 120 + i * 30;
    fade(lt, tw(s[1]), function () { box(X + 26, by, 420, 25, 7, i === 0 ? '#f6f2fb' : '#fff', i === 0 ? JCP : LINE, 1.5);
      txt(s[0], X + 38, by + 12.5, 12.5, i === 0 ? JCP : NAVY, 800);
      if (i === 5) { tag(X + 470, by + 1, 'certainty by outcome', '#b45309', '#fef3c7', 10.5); }
      else bars(X + 470, by + 4, 280, 2, '#eaeff6'); }); });
  var labels = ['Search', 'Bottom line', 'Question', 'Physiology', 'Methods', 'Results', 'Trust', 'In the Philippines', 'Discuss', 'Site updates'];
  fade(lt, .2, function () { pillrow(X + 26, Y + 52, labels.slice(0, 7), lt > tw('jump to any part') + .3 ? 6 : -1); pillrow(X + 26, Y + 84, labels.slice(7), -1); });
  var px = X + 26; labels.slice(0, 6).forEach(function (l) { x.font = '700 12px ' + F; px += x.measureText(l).width + 28; });
  hl(lt, tw('buttons under the title'), tw('buttons under the title') + 2, X + 26, Y + 52, 620, 58, ORANGE);
  tap(lt, tw('jump to any part'), px + 20, Y + 65);
  hl(lt, tw('jump to any part') + .5, tw('jump to any part') + 2.2, X + 26, Y + 120 + 5 * 30, 420, 25, JCP);
},

/* 11 · the study tools ----------------------------------------------------- */
function (lt) {
  var X = 420, Y = 100, w = 800, h = 300;
  box(X, Y, w, h, 16, '#fff', LINE, 2);
  txt('Tap an underlined term', X + 28, Y + 34, 12.5, JCT, 800);
  txt('an SGLT2 inhibitor slows', X + 28, Y + 64, 15, NAVY, 650);
  dotted(X + 28, Y + 74, 48, JCT);
  tap(lt, tw('underlined term'), X + 50, Y + 64);
  fade(lt, tw('for its meaning'), function () { box(X + 28, Y + 84, 250, 56, 10, '#f1f8f7', JCT, 1.8);
    txt('SGLT2 inhibitor', X + 42, Y + 104, 12.5, JCT, 800); bars(X + 42, Y + 118, 200, 2, '#d8e9e7'); });
  fade(lt, tw('select text'), function () { txt('Highlight or add a note', X + 300, Y + 34, 12.5, AMB, 800);
    box(X + 300, Y + 56, 230, 18, 4, 'rgba(250,204,21,.45)');
    box(X + 300, Y + 84, 190, 32, 16, '#fff', '#cbd5e1', 1.5);
    ['#facc15', '#86efac', '#93c5fd', '#f9a8d4'].forEach(function (c, i) { x.fillStyle = c; x.beginPath(); x.arc(X + 322 + i * 30, Y + 100, 9, 0, Math.PI * 2); x.fill(); });
    txt('Note', X + 452, Y + 100, 12, NAVY, 800, 'center'); });
  fade(lt, tw('bookmark a section'), function () { ic('ribbon', X + 300, Y + 150, .5, AMB); txt('Bookmark a section', X + 320, Y + 150, 12.5, SLATE, 700); });
  fade(lt, tw('Listen reads'), function () { box(X + 560, Y + 48, 210, 44, 22, '#fff', JCT, 2);
    ic('headphones', X + 588, Y + 70, .5, JCT); txt('Listen to this appraisal', X + 610, Y + 70, 12.5, JCT, 800); });
  fade(lt, tw('Focus mode'), function () { ic('focus', X + 590, Y + 132, .7, JCP); txt('Focus mode', X + 620, Y + 132, 13, JCP, 800);
    txt('hides everything but the text', X + 620, Y + 152, 12, SLATE, 650); });
  fade(lt, tw('Search looks'), function () { box(X + 28, Y + 184, 500, 44, 10, '#f8fafc', '#cbd5e1', 1.5);
    ic('search', X + 54, Y + 206, .5, SLATE); txt('hyperkalemia', X + 80, Y + 206, 13.5, NAVY, 650);
    box(X + 28, Y + 236, 500, 40, 10, '#fff', LINE, 1.5); bars(X + 44, Y + 248, 300, 2, '#eaeff6');
    txt('across every appraisal', X + 560, Y + 206, 12.5, SLATE, 700); });
},

/* 12 · discussion questions, then what we changed --------------------------- */
function (lt) {
  var X = 450, Y = 84, w = 740;
  box(X, Y, w, 96, 16, '#fff', LINE, 2);
  txt('Questions for discussion', X + 28, Y + 32, 16, JCP, 800);
  bars(X + 28, Y + 52, 620, 3, '#e8edf4');
  hl(lt, tw('questions for discussion'), tw('What we changed'), X, Y, w, 96, JCP);
  var Y2 = Y + 116;
  fade(lt, tw('What we changed') - .2, function () { box(X, Y2, w, 236, 16, '#fff', LINE, 2);
    txt('What we changed on the site', X + 28, Y2 + 34, 18, JCP, 800);
    txt('The guides this study updated.', X + 28, Y2 + 58, 13, SLATE, 650);
    [['Done · Dec 1, 2026', '#15803d', '#dcfce7', 'done'], ['Planned', '#b45309', '#fef3c7', 'planned'], ['Done · Dec 1, 2026', '#15803d', '#dcfce7', 'done']]
      .forEach(function (c, i) { var by = Y2 + 78 + i * 50;
        box(X + 28, by, 684, 42, 12, '#fbfbfe', LINE, 1.6); bars(X + 46, by + 12, 300, 2, '#e8edf4');
        var u = fadeIn(lt, tw(c[3]), .3) * (1 - fadeIn(lt, tw(c[3]) + 1.8, .4));
        x.save(); x.translate(X + 600, by + 21); x.scale(1 + .06 * u, 1 + .06 * u); x.translate(-(X + 600), -(by + 21));
        tag(X + 540, by + 11, c[0], c[1], c[2], 11.5); x.restore(); }); });
},

/* 13 · close --------------------------------------------------------------- */
function (lt) {
  var X = 470, Y = 150;
  fade(lt, .3, function () { box(X, Y, 660, 200, 18, '#fff', JCP, 2.5);
    txt('Journal Club', X + 40, Y + 48, 26, JCP, 800);
    txt('For learning and discussion.', X + 40, Y + 90, 16, NAVY, 700);
    txt('Never a replacement for your own doctor’s advice.', X + 40, Y + 116, 16, SLATE, 650); });
  fade(lt, tw('Find it under Broaden'), function () {
    var cx = X + 40; cx += tag(cx, Y + 142, 'Broaden', '#fff', JCP, 12.5) + 10;
    txt('›', cx, Y + 155, 16, SLATE, 800); cx += 18;
    tag(cx, Y + 142, 'Journal Club', JCP, '#f1ecfa', 12.5); });
  fade(lt, tw('dot com'), function () { txt('renalcarematters.com', X + 420, Y + 155, 15, JCT, 800); });
},
];
