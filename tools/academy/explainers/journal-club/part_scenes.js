/* ---------- Journal Club explainer scenes (Nov 30 2026, Dr. Rivero: an explainer that guides the reader through the
   section). Female guide in teal scrubs, Lessac voice. Mock screens follow the live Journal Club pages; placeholder
   bars stand in for prose, and no number, verdict or citation is invented. ---------- */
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

var scenes = [

/* 1 · welcome ------------------------------------------------------------- */
function (lt) {
  var X = 430, Y = 110, w = 790, h = 300;
  fade(lt, .3, function () { jcHero(X, Y, w, h);
    tag(X + 24, Y + 24, 'JOURNAL CLUB', '#fff', JCP, 12);
    txt('Reading the evidence,', X + 24, Y + 92, 40, NAVY, 800);
    txt('one study at a time', X + 24, Y + 136, 40, JCP, 800);
    txt('Dated appraisals: what a study found, how far to trust it,', X + 24, Y + 182, 17, SLATE, 600);
    txt('and what it changes for care in the Philippines.', X + 24, Y + 208, 17, SLATE, 600); });
  var chips = [['12', 'appraisals'], ['5', 'verdict labels'], ['Dec 2026', 'Kidney International']];
  chips.forEach(function (c, i) { popIn(lt, .9 + i * .25, X + 24 + i * 180, Y + 250, function () {
    box(X + 24 + i * 180, Y + 236, 166, 44, 22, '#fff', '#d9d3ea', 1.6);
    txt(c[0], X + 42 + i * 180, Y + 258, 17, JCP, 800); x.font = '700 12px ' + F;
    txt(c[1], X + 42 + i * 180 + x.measureText(c[0]).width + 26, Y + 259, 12, SLATE, 700); }); });
  hl(lt, tw('how far to trust it'), tw('and what it changes'), X + 24, Y + 236, 166, 44, JCP);
},

/* 2 · the menu, and the guides it updates --------------------------------- */
function (lt) {
  var X = 430, Y = 90, w = 800, h = 320;
  screen(X, Y, w, h, 'renalcarematters.com');
  ['HOME', 'LEARN', 'BROADEN', 'REVIEW', 'CONNECT'].forEach(function (l, i) {
    var on2 = l === 'BROADEN' && lt > tw('Broaden');
    txt(l, X + 40 + i * 118, Y + 56, 13, on2 ? GOLD : NAVY, 800); });
  tap(lt, tw('Broaden'), X + 40 + 2 * 118 + 30, Y + 56);
  fade(lt, tw('Broaden') + .4, function () {
    box(X + 230, Y + 76, 420, 190, 14, '#fff', LINE, 2);
    box(X + 246, Y + 92, 388, 72, 10, '#faf7ff', '#e6e0f3', 1.5);
    txt('Guides', X + 262, Y + 118, 15, NAVY, 800); txt('The library: curated topics', X + 262, Y + 140, 12, SLATE, 600);
    box(X + 246, Y + 174, 388, 76, 10, '#f6f2fb', JCP, 2);
    txt('Journal Club', X + 262, Y + 198, 15, JCP, 800);
    pillrow(X + 262, Y + 216, ['Latest appraisals', 'Appraise it yourself', 'Verdict labels'], -1); });
  hl(lt, tw('next to the Guides'), tw('The guides are the library'), X + 246, Y + 174, 388, 76, JCP);
  fade(lt, tw('lists the guides'), function () {
    box(X + 60, Y + 236, 300, 66, 12, '#fff', LINE, 2);
    txt('What we changed on the site', X + 76, Y + 258, 12.5, JCP, 800);
    tag(X + 76, Y + 272, 'Done · Nov 30, 2026', '#15803d', '#dcfce7', 11);
    tag(X + 212, Y + 272, 'Planned', '#b45309', '#fef3c7', 11); });
},

/* 3 · appraise it yourself ------------------------------------------------ */
function (lt) {
  var X = 420, Y = 96, w = 810, h = 310;
  screen(X, Y, w, h, 'Before you use a study in practice');
  var qs = ['Can I believe it?', 'What did it show?', 'Does it apply to my patient?', 'Check your own biases'];
  var cue = ['Can I believe it?', 'What did it show?', 'Does it apply', 'check your own biases'];
  qs.forEach(function (q, i) { var bx = X + 28 + (i % 2) * 390, by = Y + 56 + Math.floor(i / 2) * 104;
    box(bx, by, 362, 86, 12, '#fff', i === 3 ? JCP : LINE, i === 3 ? 2 : 1.6);
    x.fillStyle = i === 3 ? JCP : JCT; x.beginPath(); x.arc(bx + 26, by + 26, 14, 0, Math.PI * 2); x.fill();
    txt(String(i + 1), bx + 26, by + 27, 13, '#fff', 800, 'center');
    txt(q, bx + 50, by + 26, 14.5, NAVY, 800); bars(bx + 50, by + 46, 280, 2, '#e8edf4');
    hl(lt, tw(cue[i]), tw(cue[i]) + 1.9, bx, by, 362, 86, i === 3 ? JCP : ORANGE); });
  fade(lt, tw('decide what would convince you'), function () {
    btn(X + 28, Y + 268, 'Print the checklist', 170, false); });
},

/* 4 · appraise it first --------------------------------------------------- */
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
  txt('Record your own verdict', bx + 18, by + 110, 13.5, NAVY, 800);
  txt('before you read ours.', bx + 18, by + 132, 13.5, NAVY, 700);
  btn(bx + 18, by + 156, 'My verdict', 130, true);
  hl(lt, tw('record your own verdict'), tw('record your own verdict') + 2.4, bx, by, 290, 210, JCP);
},

/* 5 · the recorder -------------------------------------------------------- */
function (lt) {
  var X = 470, Y = 90, w = 700, h = 330;
  box(X, Y, w, h, 16, '#fff', JCP, 2.5);
  txt('MY VERDICT', X + 26, Y + 30, 12.5, JCP, 800);
  txt('Your verdict', X + 26, Y + 64, 12, SLATE, 800);
  var cx = X + 26, pick = 2;
  VERD.forEach(function (v, i) { x.font = '700 12px ' + F; var ww = x.measureText(v[0]).width + 22;
    var sel = i === pick && lt > tw('Pick one');
    box(cx, Y + 78, ww, 30, 15, sel ? JCP : '#fff', sel ? JCP : '#cbd5e1', 1.5);
    txt(v[0], cx + ww / 2, Y + 93, 12, sel ? '#fff' : NAVY, 700, 'center');
    if (i === pick) tap(lt, tw('Pick one'), cx + ww / 2, Y + 93); cx += ww + 7; });
  txt('Your certainty', X + 26, Y + 132, 12, SLATE, 800);
  ['High', 'Moderate', 'Low', 'Very low'].forEach(function (l, i) { var ww = 88, bx2 = X + 26 + i * 96;
    var sel = i === 2 && lt > tw('add your certainty');
    box(bx2, Y + 146, ww, 30, 15, sel ? JCT : '#fff', sel ? JCT : '#cbd5e1', 1.5);
    txt(l, bx2 + ww / 2, Y + 161, 12, sel ? '#fff' : NAVY, 700, 'center');
    if (i === 2) tap(lt, tw('add your certainty'), bx2 + ww / 2, Y + 161); });
  txt('One line, if you like', X + 26, Y + 200, 12, SLATE, 800);
  box(X + 26, Y + 212, 640, 44, 10, '#f8fafc', '#cbd5e1', 1.5);
  fade(lt, tw('a one-line reason'), function () {
    txt('Short follow-up, surrogate endpoint.', X + 40, Y + 234, 13, NAVY, 600); });
  btn(X + 26, Y + 272, 'Save my verdict', 160, lt > tw('Save my verdict'), JCP);
  tap(lt, tw('Save my verdict'), X + 106, Y + 288);
  fade(lt, tw('nothing is sent'), function () { ic('lock', X + 220, Y + 288, .5, JCT);
    txt('Saved on this device only. Nothing is sent.', X + 240, Y + 288, 13, JCT, 700); });
},

/* 6 · compare ------------------------------------------------------------- */
function (lt) {
  var X = 450, Y = 100, w = 740, h = 300;
  box(X, Y, w, h, 16, '#fff', LINE, 2);
  txt('YOUR VERDICT, BESIDE OURS', X + 26, Y + 30, 12.5, JCP, 800);
  [['You', JCT, 'Promising, not ready', 'Low'], ['This appraisal', JCP, 'Practice-informing', 'Moderate']].forEach(function (c, i) {
    var bx = X + 26 + i * 352;
    fade(lt, tw('beside ours') + i * .3, function () {
      box(bx, Y + 50, 336, 110, 12, i ? '#f6f2fb' : '#eef6f5', c[1], 2);
      txt(c[0], bx + 18, Y + 74, 13, c[1], 800);
      txt(c[2], bx + 18, Y + 104, 15, NAVY, 800);
      txt('Certainty: ' + c[3], bx + 18, Y + 130, 12.5, SLATE, 700); }); });
  ['Primary outcome', 'Kidney outcomes', 'Safety'].forEach(function (l, i) {
    fade(lt, tw('each outcome') + i * .3, function () {
      txt(l, X + 26, Y + 190 + i * 28, 12.5, SLATE, 700);
      tag(X + 220, Y + 178 + i * 28, ['Moderate', 'Low', 'Low'][i], '#b45309', '#fef3c7', 11); }); });
  fade(lt, tw('The reasons matter more'), function () {
    txt('Disagreeing is fine — the reasons matter more than the label.', X + 400, Y + 218, 14, NAVY, 700);
    dotted(X + 400, Y + 232, 300, JCP);
    btn(X + 400, Y + 250, 'Change my verdict', 150, false); });
},

/* 7 · the five labels ----------------------------------------------------- */
function (lt) {
  var X = 430, Y = 96, cue = ['Practice-changing', 'Practice-informing', 'Promising, not ready', 'Hypothesis-generating', 'Evidence watch'];
  var note = ['Strong evidence on outcomes that matter; our guides change now.',
              'It refines how we use the care we already have.',
              'A real signal, but small, short, or a surrogate endpoint.',
              'A good question, not yet an answer.',
              'A change in the evidence itself, such as a retraction.'];
  VERD.forEach(function (v, i) { var by = Y + i * 62;
    var u = fadeIn(lt, tw(cue[i]) - .2, .3), big = 1 + .04 * u * (1 - fadeIn(lt, tw(cue[i]) + 1.6, .4));
    x.save(); x.translate(X + 400, by + 24); x.scale(big, big); x.translate(-(X + 400), -(by + 24));
    box(X, by, 800, 48, 12, i % 2 ? '#fff' : '#fbfbfe', v[1], u > .05 ? 2.4 : 1.2);
    tag(X + 16, by + 12, v[0], v[1], v[2], 12.5);
    txt(note[i], X + 230, by + 25, 13.5, SLATE, 650); x.restore(); });
},

/* 8 · how an appraisal reads ---------------------------------------------- */
function (lt) {
  var X = 430, Y = 84, w = 790, h = 340;
  screen(X, Y, w, h, 'One appraisal, in order');
  var secs = [['Bottom line', 'the bottom line'], ['In plain words', 'in plain words'], ['The question', 'the question'],
              ['Physiology first', 'the physiology'], ['What they found', 'the results'],
              ['How far to trust it', 'how far to trust it'], ['What it means here', 'what it means here at home']];
  secs.forEach(function (s, i) { var by = Y + 96 + i * 32;
    fade(lt, tw(s[1]), function () { box(X + 26, by, 420, 26, 7, i === 0 ? '#f6f2fb' : '#fff', i === 0 ? JCP : LINE, 1.5);
      txt(s[0], X + 38, by + 13, 12.5, i === 0 ? JCP : NAVY, 800); bars(X + 470, by + 4, 280, 2, '#eaeff6'); }); });
  fade(lt, .2, function () { pillrow(X + 26, Y + 56, ['Bottom line', 'Question', 'Physiology', 'Results', 'Trust', 'Philippines'], -1); });
  var px = X + 26; ['Bottom line', 'Question', 'Physiology', 'Results'].forEach(function (l) { x.font = '700 12px ' + F; px += x.measureText(l).width + 28; });
  hl(lt, tw('row of buttons'), tw('row of buttons') + 2.2, X + 26, Y + 56, 470, 26, ORANGE);
  tap(lt, tw('jumps to any part'), px + 24, Y + 69);
},

/* 9 · the study tools ----------------------------------------------------- */
function (lt) {
  var X = 420, Y = 100, w = 800, h = 300;
  box(X, Y, w, h, 16, '#fff', LINE, 2);
  /* 9a tap to define */
  txt('Tap an underlined term', X + 28, Y + 34, 12.5, JCT, 800);
  txt('an SGLT2 inhibitor slows', X + 28, Y + 64, 15, NAVY, 650);
  dotted(X + 28, Y + 74, 48, JCT);
  tap(lt, tw('underlined term'), X + 50, Y + 64);
  fade(lt, tw('for its meaning'), function () { box(X + 28, Y + 84, 250, 56, 10, '#f1f8f7', JCT, 1.8);
    txt('SGLT2 inhibitor', X + 42, Y + 104, 12.5, JCT, 800); bars(X + 42, Y + 118, 200, 2, '#d8e9e7'); });
  /* 9b highlight + note + ribbon */
  fade(lt, tw('Select any text'), function () { txt('Highlight or add a note', X + 300, Y + 34, 12.5, AMB, 800);
    box(X + 300, Y + 56, 230, 18, 4, 'rgba(250,204,21,.45)');
    box(X + 300, Y + 84, 190, 32, 16, '#fff', '#cbd5e1', 1.5);
    ['#facc15', '#86efac', '#93c5fd', '#f9a8d4'].forEach(function (c, i) { x.fillStyle = c; x.beginPath(); x.arc(X + 322 + i * 30, Y + 100, 9, 0, Math.PI * 2); x.fill(); });
    txt('Note', X + 452, Y + 100, 12, NAVY, 800, 'center'); });
  fade(lt, tw('ribbon'), function () { ic('ribbon', X + 300, Y + 150, .5, AMB); txt('Bookmark a section', X + 320, Y + 150, 12.5, SLATE, 700); });
  /* 9c listen */
  fade(lt, tw('Listen reads'), function () { box(X + 560, Y + 48, 210, 44, 22, '#fff', JCT, 2);
    ic('headphones', X + 588, Y + 70, .5, JCT); txt('Listen to this appraisal', X + 610, Y + 70, 12.5, JCT, 800); });
  /* 9d focus */
  fade(lt, tw('Focus mode'), function () { ic('focus', X + 590, Y + 132, .7, JCP); txt('Focus mode', X + 620, Y + 132, 13, JCP, 800);
    txt('hides everything but the text', X + 620, Y + 152, 12, SLATE, 650); });
  /* 9e search */
  fade(lt, tw('Search finds'), function () { box(X + 28, Y + 184, 500, 44, 10, '#f8fafc', '#cbd5e1', 1.5);
    ic('search', X + 54, Y + 206, .5, SLATE); txt('hyperkalemia', X + 80, Y + 206, 13.5, NAVY, 650);
    box(X + 28, Y + 236, 500, 40, 10, '#fff', LINE, 1.5); bars(X + 44, Y + 248, 300, 2, '#eaeff6');
    txt('across every appraisal', X + 560, Y + 206, 12.5, SLATE, 700); });
},

/* 10 · what we changed ---------------------------------------------------- */
function (lt) {
  var X = 450, Y = 110, w = 740, h = 280;
  box(X, Y, w, h, 16, '#fff', LINE, 2);
  txt('What we changed on the site', X + 28, Y + 36, 18, JCP, 800);
  txt('The guides this study updated.', X + 28, Y + 62, 13, SLATE, 650);
  [['Done · Nov 30, 2026', '#15803d', '#dcfce7', 'done'], ['Planned', '#b45309', '#fef3c7', 'planned'], ['Done · Nov 30, 2026', '#15803d', '#dcfce7', 'done']]
    .forEach(function (c, i) { var by = Y + 88 + i * 58;
      fade(lt, .3 + i * .4, function () { box(X + 28, by, 684, 48, 12, '#fbfbfe', LINE, 1.6);
        bars(X + 46, by + 14, 300, 2, '#e8edf4');
        var u = fadeIn(lt, tw(c[3]), .3) * (1 - fadeIn(lt, tw(c[3]) + 1.8, .4));
        x.save(); x.translate(X + 600, by + 24); x.scale(1 + .06 * u, 1 + .06 * u); x.translate(-(X + 600), -(by + 24));
        tag(X + 520, by + 14, c[0], c[1], c[2], 12); x.restore(); }); });
},

/* 11 · close -------------------------------------------------------------- */
function (lt) {
  var X = 470, Y = 150;
  fade(lt, .3, function () { box(X, Y, 660, 200, 18, '#fff', JCP, 2.5);
    txt('Journal Club', X + 40, Y + 48, 26, JCP, 800);
    txt('For learning and discussion.', X + 40, Y + 90, 16, NAVY, 700);
    txt('It never replaces your own doctor’s advice.', X + 40, Y + 116, 16, SLATE, 650); });
  fade(lt, tw('Find it under Broaden'), function () {
    var cx = X + 40; cx += tag(cx, Y + 142, 'Broaden', '#fff', JCP, 12.5) + 10;
    txt('›', cx, Y + 155, 16, SLATE, 800); cx += 18;
    tag(cx, Y + 142, 'Journal Club', JCP, '#f1ecfa', 12.5); });
  fade(lt, tw('dot com'), function () { txt('renalcarematters.com', X + 420, Y + 155, 15, JCT, 800); });
},
];
