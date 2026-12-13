/* Cibus explainer (Dec 12 2026, Dr. Rivero: "the animated explainer video for Cibus and the Food Label Scanner").
   Real phone-size screens of guides/ckd-label-scanner.html captured by capture.py (img/*.png + META boxes). No drawn guide:
   the phone is the stage. Left column = step kicker, title and keyword chips that pop as the voice names them; the camera
   inside the phone glides to each cue's box, rings it, and for key cues lifts a magnified "lens" of it out of the screen.
   Logical canvas 1280x720, drawn at 1.5x (1920x1080). Every number on screen is what the tool printed. */
var W = 1280, H = 720, S = 1.5;
var c = document.getElementById('c'), x = c.getContext('2d');
var F = 'Inter, system-ui, sans-serif';
var NAVY = '#071B42', GREEN = '#3E7B35', LIME = '#9ed68f', IVORY = '#FAF7F0', AMBER = '#f5a524', MUTE = '#9fb3c8', TEAL = '#008C82';
var TL = null, SC = null, LENSUP = 0;
var IM = {}, LOGO = new Image(), ICON = new Image(); window.imgsReady = 0;
(function () { var names = Object.keys(META), left = names.length + 2; function done() { if (--left === 0) window.imgsReady = 2; }
  names.forEach(function (n) { var im = new Image(); im.onload = done; im.src = 'img/' + n + '.png'; IM[n] = im; });
  LOGO.onload = done; LOGO.src = 'img/logo.svg'; ICON.onload = done; ICON.src = 'img/cibus-icon.svg'; })();

function rr(X, Y, w, h, r) { x.beginPath(); x.moveTo(X + r, Y); x.arcTo(X + w, Y, X + w, Y + h, r); x.arcTo(X + w, Y + h, X, Y + h, r); x.arcTo(X, Y + h, X, Y, r); x.arcTo(X, Y, X + w, Y, r); x.closePath(); }
function box(X, Y, w, h, r, fill, stroke, lw) { rr(X, Y, w, h, r); if (fill) { x.fillStyle = fill; x.fill(); } if (stroke) { x.strokeStyle = stroke; x.lineWidth = lw || 2; x.stroke(); } }
function txt(s, X, Y, size, color, weight, align, ls) { x.font = (weight || 600) + ' ' + size + 'px ' + F; x.fillStyle = color; x.textAlign = align || 'left'; x.textBaseline = 'middle'; if (ls) x.letterSpacing = ls + 'px'; x.fillText(s, X, Y); x.letterSpacing = '0px'; }
function clamp(u) { return Math.max(0, Math.min(1, u)); }
function ease(u) { u = clamp(u); return u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; }
function back(u) { u = clamp(u); var c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(u - 1, 3) + c1 * Math.pow(u - 1, 2); }
function fadeIn(lt, at, d) { return clamp((lt - at) / (d || .35)); }
/* when a phrase is spoken in the current line (seconds from the line's start) */
function tw(p) { var s = SC.text, k = s.indexOf(p); if (k < 0) { console.log('PHRASE?', p); k = 0; } return SC.lead + SC.speech * k / s.length; }

/* ---------- backdrop ---------- */
function backdrop(T) {
  var g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#06173a'); g.addColorStop(.55, '#0a2433'); g.addColorStop(1, '#0d2b1f'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  var gx = 880 + Math.sin(T * .25) * 40, gy = 330 + Math.cos(T * .2) * 30, rg = x.createRadialGradient(gx, gy, 10, gx, gy, 420);
  rg.addColorStop(0, 'rgba(62,123,53,.38)'); rg.addColorStop(1, 'rgba(62,123,53,0)'); x.fillStyle = rg; x.fillRect(0, 0, W, H);
  x.fillStyle = 'rgba(158,214,143,.07)'; for (var i = 0; i < 32; i++) for (var j = 0; j < 18; j++) { x.beginPath(); x.arc(20 + i * 40, 20 + j * 40, 1.3, 0, 6.3); x.fill(); }
}
function brandBar() {   // small logo top-left on every content scene
  var h = 30, w = h * 759.14 / 170; x.drawImage(LOGO, 60, 30, w, h);
}

/* ---------- the phone ---------- */
var PX = 736, PY = 22, PW = 290, PH = 612, SB = 30;    // screen rect (logical px); SB = status bar; CSS scale = PW / 390
function phoneBody() {
  x.save(); x.shadowColor = 'rgba(0,0,0,.55)'; x.shadowBlur = 40; x.shadowOffsetY = 18; box(PX - 11, PY - 11, PW + 22, PH + 22, 44, '#0b0f17'); x.restore();
  box(PX - 11, PY - 11, PW + 22, PH + 22, 44, null, '#2a3546', 2);
  box(PX - 5, PY - 5, PW + 10, PH + 10, 38, null, '#000', 4);
}
function notch() { x.save(); rr(PX, PY, PW, PH, 34); x.clip(); x.fillStyle = '#0b1220'; x.fillRect(PX, PY, PW, SB); x.restore();
  txt('9:41', PX + 34, PY + 16, 12.5, '#fff', 700); box(PX + PW / 2 - 46, PY + 6, 92, 20, 10, '#000');
  for (var i = 0; i < 4; i++) box(PX + PW - 74 + i * 5, PY + 19 - (i + 1) * 2.4, 3.2, (i + 1) * 2.4, 1, '#fff');
  box(PX + PW - 46, PY + 10, 22, 11, 3, null, '#fff', 1.4); box(PX + PW - 44, PY + 12, 15, 7, 1.5, '#fff'); }
/* frame of the shot for a given camera centre (css px) and zoom; returns the transform */
function camXf(m, cx, cy, z) {
  var k = PW / 390 * z, hw = PW / k / 2, hh = (PH - SB) / k / 2;
  cx = m.w <= 2 * hw ? m.w / 2 : Math.max(hw, Math.min(m.w - hw, cx)); cy = m.h <= 2 * hh ? Math.min(m.h / 2, hh) : Math.max(hh, Math.min(m.h - hh, cy));
  if (m.h <= 2 * hh) cy = hh;   // short shots sit at the top of the screen
  return { k: k, ox: PX + PW / 2 - cx * k, oy: PY + SB + (PH - SB) / 2 - cy * k };
}
/* sp: {cues: [[key, phrase, opts]], from: y, zoom, pan, top} ; opts: 'lens', 'notap', 'nomove', 'stay' */
function shotView(name, lt, sp, alpha) {
  var m = META[name], im = IM[name]; if (!m) return null;
  var cues = (sp.cues || []).filter(function (q) { return m.hl[q[0]]; }), z = 1;
  var cam = [195, sp.from != null ? sp.from : 0];
  if (sp.pan) { var u = ease((lt - .5) / Math.max(1, SC.speech - .6)); cam[1] = u * m.h; }
  cues.forEach(function (q) { var o = q[2] || ''; if (o.indexOf('nomove') >= 0) return; var r = m.hl[q[0]], t = tw(q[1]) - .45, u = ease((lt - t) / .8); if (u <= 0) return;
    cam = [cam[0] + (r[0] + r[2] / 2 - cam[0]) * u, cam[1] + (r[1] + r[3] / 2 - cam[1]) * u]; z = z + ((q[3] || sp.zoom || 1) - z) * u; });
  var f = camXf(m, cam[0], cam[1], z);
  x.save(); rr(PX, PY, PW, PH, 34); x.clip(); x.globalAlpha = alpha == null ? 1 : alpha;
  x.fillStyle = '#0f1a2b'; x.fillRect(PX, PY, PW, PH);
  x.imageSmoothingQuality = 'high'; x.drawImage(im, f.ox, f.oy, m.w * f.k, m.h * f.k);
  var out = [];
  cues.forEach(function (q, i) { var r = m.hl[q[0]], a = tw(q[1]), b = i + 1 < cues.length ? Math.max(tw(cues[i + 1][1]), a + 1.6) : a + 3.6, o = q[2] || '';
    if (o.indexOf('stay') >= 0) b = 999;
    var X0 = f.ox + r[0] * f.k, Y0 = f.oy + r[1] * f.k, w = r[2] * f.k, h = r[3] * f.k;
    ring(lt, a, b, X0, Y0, w, h); if (o.indexOf('notap') < 0 && o.indexOf('lens') < 0) tap(lt, a + .1, X0 + Math.min(w / 2, 50), Y0 + h / 2);
    if (o.indexOf('lens') >= 0) out.push({ name: name, r: r, a: a, b: b, X: X0, Y: Y0, w: w, h: h }); });
  x.restore();
  return out;
}
function ring(lt, a, b, X, Y, w, h) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return;
  x.save(); x.globalAlpha = u; box(X - 4, Y - 3, w + 8, h + 6, 9, 'rgba(245,165,36,.10)', AMBER, 3); x.restore(); }
function tap(lt, at, X, Y) { var u = (lt - at) / .7; if (u < -.25 || u > 1.1) return; x.save();
  var a = u < 0 ? 1 + u * 4 : 1 - Math.max(0, u - .6) / .5; x.globalAlpha = Math.max(0, a);
  x.fillStyle = 'rgba(245,165,36,.9)'; x.beginPath(); x.arc(X, Y, 10, 0, 6.3); x.fill();
  if (u > 0) { x.strokeStyle = 'rgba(245,165,36,' + (1 - u) + ')'; x.lineWidth = 3; x.beginPath(); x.arc(X, Y, 10 + u * 24, 0, 6.3); x.stroke(); }
  x.restore(); }
/* a magnified copy of a cue's box, lifted out of the phone to the left */
function lens(lt, L) {
  var u = back(fadeIn(lt, L.a + .35, .5)) * (1 - fadeIn(lt, L.b, .3)); if (u <= 0) return;
  var m = META[L.name], im = IM[L.name], pad = 6, sw = L.r[2] + 2 * pad, sh = L.r[3] + 2 * pad;
  var k = Math.min(560 / sw, 250 / sh, 2.3), w = sw * k, h = sh * k, cx = 64 + w / 2, cy = 300 + h / 2 + Math.max(0, (250 - h) / 2);
  var X = cx - w / 2 * u, Y = cy - h / 2 * u, ww = w * u, hh = h * u;
  x.save(); x.globalAlpha = Math.min(1, u);
  x.strokeStyle = 'rgba(245,165,36,.75)'; x.lineWidth = 2; x.setLineDash([5, 5]); x.beginPath(); x.moveTo(X + ww, Y + hh / 2); x.lineTo(L.X - 6, L.Y + L.h / 2); x.stroke(); x.setLineDash([]);
  x.shadowColor = 'rgba(0,0,0,.5)'; x.shadowBlur = 30; x.shadowOffsetY = 12; box(X - 6, Y - 6, ww + 12, hh + 12, 14, '#0f1a2b'); x.shadowColor = 'transparent';
  x.save(); rr(X, Y, ww, hh, 10); x.clip();
  var s3 = im.width / m.w; x.drawImage(im, (L.r[0] - pad) * s3, (L.r[1] - pad) * s3, sw * s3, sh * s3, X, Y, ww, hh); x.restore();
  box(X - 6, Y - 6, ww + 12, hh + 12, 14, null, AMBER, 3);
  x.restore();
}

/* ---------- left column ---------- */
function kicker(lt, s) { var a = fadeIn(lt, .15, .4); x.save(); x.globalAlpha = a; txt(s, 64 - (1 - a) * 12, 150, 15, LIME, 800, 'left', 3); x.restore(); }
function title(lt, lines, sub) {
  lines.forEach(function (l, i) { var a = ease(fadeIn(lt, .25 + i * .12, .5)); x.save(); x.globalAlpha = a; txt(l, 62, 196 + i * 52 + (1 - a) * 16, 44, IVORY, 800); x.restore(); });
  if (sub) { var a = fadeIn(lt, .6, .5); x.save(); x.globalAlpha = a; wrap(sub, 64, 196 + lines.length * 52 + 8, 560, 19, MUTE, 500, 27); x.restore(); }
}
function wrap(s, X, Y, maxW, size, color, weight, lh) { x.font = (weight || 600) + ' ' + size + 'px ' + F; var words = s.split(' '), line = '', yy = Y;
  for (var i = 0; i < words.length; i++) { var t = line ? line + ' ' + words[i] : words[i]; if (x.measureText(t).width > maxW && line) { txt(line, X, yy, size, color, weight); line = words[i]; yy += lh; } else line = t; }
  if (line) txt(line, X, yy, size, color, weight); return yy; }
/* chips: [[label, phrase, kind]] kind: ok | warn | bad | info ; stacked from y0 */
var CHIP = { ok: ['#1f4d2a', LIME], warn: ['#4a3712', '#f6c66b'], bad: ['#4d1d1d', '#ff9a8f'], info: ['#13324a', '#9fd3f5'] };
function chips(lt, list, y0) {
  var yy = y0 || 380;
  list.forEach(function (q, i) { var at = q[1] ? tw(q[1]) : .8 + i * .4, u = back(fadeIn(lt, at, .45)); if (u <= 0) return;
    var col = CHIP[q[2] || 'ok']; x.font = '700 20px ' + F; var w = x.measureText(q[0]).width + 56;
    x.save(); x.globalAlpha = Math.min(1, u) * (1 - .88 * LENSUP); x.translate(64, yy + i * 56); x.scale(u, u);
    box(0, 0, w, 44, 22, col[0], 'rgba(255,255,255,.08)', 1.5);
    x.fillStyle = col[1]; x.beginPath(); x.arc(24, 22, 6, 0, 6.3); x.fill(); txt(q[0], 40, 23, 20, col[1], 700); x.restore(); });
}

/* ---------- caption (Lemo-Opuscar rule: one quiet bar, bottom centre, the sentence being spoken) ---------- */
function caption(sc, lt) {
  var s = (sc.text.replace(/(\d)\.(\d)/g, '$1․$2').match(/[^.!?]+[.!?]+/g) || [sc.text]).map(function (q) { return q.replace(/․/g, '.').trim(); });
  var L = s.reduce(function (a, b) { return a + b.length; }, 0), u = (lt - sc.lead) / sc.speech, acc = 0, cur = s[s.length - 1];
  for (var i = 0; i < s.length; i++) { acc += s[i].length / L; if (u < acc) { cur = s[i]; break; } }
  if (lt < sc.lead * .5) return;
  x.font = '600 22px ' + F; var lines = [cur];
  if (x.measureText(cur).width > 1080) { var wds = cur.split(' '), best = 0, bd = 1e9;
    for (var j = 1; j < wds.length; j++) { var d = Math.abs(x.measureText(wds.slice(0, j).join(' ')).width - x.measureText(wds.slice(j).join(' ')).width); if (d < bd) { bd = d; best = j; } }
    lines = [wds.slice(0, best).join(' '), wds.slice(best).join(' ')]; }
  var w = Math.max.apply(null, lines.map(function (l) { return x.measureText(l).width; })) + 44, hh = lines.length * 30 + 14, top = 708 - hh;
  box(W / 2 - w / 2, top, w, hh, 12, 'rgba(4,12,26,.78)');
  lines.forEach(function (l, j) { txt(l, W / 2, top + 22 + j * 30, 22, '#fff', 600, 'center'); });
}

/* ---------- scene builders ---------- */
/* a content scene: left text + a sequence of shots on the phone. shots: [[name, startPhrase|null, spec]] */
function P(k, t, sub, chipList, shots, chipY) {
  return function (lt, T) {
    brandBar(); kicker(lt, k); title(lt, t, null);
    phoneBody();
    var lenses = [];
    shots.forEach(function (s, i) { var at = s[1] ? tw(s[1]) - .2 : 0, nx = shots[i + 1], end = nx ? tw(nx[1]) - .2 + .35 : 1e9;
      if (lt < at || lt > end) return; var a = i === 0 ? 1 : fadeIn(lt, at, .35);
      var l = shotView(s[0], lt, s[2] || {}, a); if (l) lenses = lenses.concat(l); });
    notch();
    LENSUP = 0; lenses.forEach(function (L) { LENSUP = Math.max(LENSUP, fadeIn(lt, L.a + .25, .3) * (1 - fadeIn(lt, L.b - .1, .3))); });
    chips(lt, chipList || [], 300); lenses.forEach(function (L) { lens(lt, L); });
  };
}
function opening(lt, T) {
  phoneBody(); shotView('hero', lt, { cues: [], from: 0 }); notch();
  var u = back(fadeIn(lt, .2, .6)); x.save(); x.globalAlpha = Math.min(1, u); x.translate(130, 190); x.scale(u, u);
  x.shadowColor = 'rgba(0,0,0,.5)'; x.shadowBlur = 30; rr(-64, -64, 128, 128, 30); x.clip(); x.drawImage(ICON, -64, -64, 128, 128); x.restore();
  var a = ease(fadeIn(lt, tw('Meet Cibus') - .1, .5)); x.save(); x.globalAlpha = a; txt('Cibus', 216 + (1 - a) * 20, 168, 72, IVORY, 800); txt('Food Label Scanner', 220 + (1 - a) * 20, 228, 28, LIME, 700); x.restore();
  var b = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = b; txt('Is this food safe for the kidneys?', 64, 330, 30, IVORY, 700); x.restore();
  chips(lt, [['Barcode Check', 'Meet Cibus', 'ok'], ['Ingredients Check', 'Food Label', 'ok'], ['Nutrition Facts Check', 'Renal Care', 'ok']], 390);
  var c2 = fadeIn(lt, tw('It runs'), .4); x.save(); x.globalAlpha = c2; x.drawImage(LOGO, 64, 586, 30 * 759.14 / 170 * 1.2, 36); x.restore();
}
function ending(lt, T) {
  var a = ease(fadeIn(lt, .2, .7)); x.save(); x.globalAlpha = a;
  var lw = 520, lh = lw * 170 / 759.14; x.drawImage(LOGO, W / 2 - lw / 2, 150 - (1 - a) * 20, lw, lh); x.restore();
  var u = back(fadeIn(lt, .7, .6)); x.save(); x.globalAlpha = Math.min(1, u); x.translate(W / 2 - 200, 362); x.scale(u, u); rr(-44, -44, 88, 88, 22); x.clip(); x.drawImage(ICON, -44, -44, 88, 88); x.restore();
  var b = fadeIn(lt, .9, .5); x.save(); x.globalAlpha = b; txt('Cibus', W / 2 - 138, 345, 46, IVORY, 800); txt('Food Label Scanner', W / 2 - 136, 388, 22, LIME, 700); x.restore();
  var d = fadeIn(lt, tw('Find it'), .5); x.save(); x.globalAlpha = d;
  txt('renalcarematters.com', W / 2, 470, 34, IVORY, 800, 'center');
  txt('App Hub  ·  or  Nutrition Tools  ›  Food Label Scanner', W / 2, 515, 20, MUTE, 600, 'center'); x.restore();
  var e = fadeIn(lt, .5, .5); x.save(); x.globalAlpha = e; txt('Education to support, not replace, the nephrologist and renal dietitian.', W / 2, 580, 17, MUTE, 500, 'center'); x.restore();
}

var scenes = [
  opening,
  P('SET UP ONCE', ['Whose targets?'], 'The patient’s stage, dry weight and latest labs set their own targets for one meal.',
    [['Hemodialysis', 'the stage'], ['Dry weight 58 kg', 'dry weight'], ['Potassium 5.6 · Phosphorus 6.1', 'potassium and'], ['Targets for one meal', 'own targets', 'info']],
    [['prof', null, { cues: [['stage', 'the stage', 'notap'], ['wt', 'dry weight', 'notap'], ['k', 'potassium and', 'notap'], ['budget', 'own targets', 'lens']] }]]),
  P('HOW IT WORKS', ['Three checks,', 'any order'], 'Your targets now fit on one line: Judging for.',
    [['1  Barcode', 'Barcode,'], ['2  Ingredients', 'Ingredients,'], ['3  Nutrition Facts', 'Nutrition Facts.'], ['Skip what you don’t need', 'skip what', 'info']],
    [['checks', null, { cues: [['prof', 'Then run', 'notap'], ['bc', 'Barcode,', 'notap'], ['ing', 'Ingredients,', 'notap'], ['nf', 'Nutrition Facts.', 'notap']] }]], 360),
  P('CHECK 1', ['Barcode Check'], 'Read by the phone’s camera, inside its own frame.',
    [['Read on the phone', 'Point the camera'], ['Asks before looking up', 'Cibus asks', 'info'], ['Only the number is sent', 'only the number', 'info']],
    [['bccam', null, {}], ['bcask', 'Cibus asks', { cues: [['ask', 'Cibus asks', 'notap'], ['num', 'only the number', 'lens']] }]]),
  P('THE ANSWER', ['Answer first'], 'A sample product: real database values under a made-up name.',
    [['One verdict for this patient', 'one verdict', 'bad'], ['Then why, in three groups', 'the reasons', 'info']],
    [['answer', null, { cues: [['verdict', 'one verdict', 'lens'], ['kid', 'three short', 'notap'], ['ing', 'groups', 'notap']] }]]),
  P('WHY · KIDNEY NUMBERS', ['Against the', 'patient’s targets'], null,
    [['Sodium: 185% of the target', 'sodium is', 'bad'], ['Potassium: not on label', 'not listed', 'info'], ['Phosphorus: not on label', 'so they stay', 'info'], ['Unknown is never zero', 'never zero', 'warn']],
    [['answer', null, { from: 400, cues: [['na', 'sodium is', 'lens'], ['k', 'not listed', 'notap'], ['unk', 'never zero', 'notap']] }]], 330),
  P('WHY · INGREDIENTS', ['Additives,', 'for this patient'], 'Judged for hemodialysis.',
    [['Phosphate additives: Avoid', 'phosphate additives', 'bad'], ['Salt: Limit', 'marked avoid', 'warn'], ['Details for each one', 'Tap Details', 'info']],
    [['answer', null, { from: 560, cues: [['ingc', 'phosphate additives', 'lens']] }], ['ingpancit', 'Tap Details', { cues: [['phos', 'each one', 'notap']] }]]),
  P('WHY · PROCESSING', ['What is NOVA?'], 'Four groups, from fresh food to ultra-processed.',
    [['NOVA 4: ultra-processed', 'Processing uses', 'warn'], ['Filipino examples', 'Filipino examples'], ['Kept apart from the kidney verdict', 'stays apart', 'info']],
    [['answer', null, { from: 760, cues: [['nova', 'Processing uses', 'notap']] }], ['nova', 'Tap What', { cues: [['on', 'four groups', 'notap'], ['eg', 'Filipino', 'lens'], ['kid', 'stays apart', 'notap']] }]], 330),
  P('CHECK 1 · NO BARCODE', ['Search by name'], null,
    [['Sold in the Philippines, local and imported', 'sold in'], ['The words go to Open Food Facts, nothing else', 'Search by', 'info']],
    [['search', null, { cues: [['q', 'Search by name'], ['ph', 'sold in', 'notap']] }]]),
  P('NOT IN ANY DATABASE?', ['Photograph', 'the panel'], null,
    [['Its own camera frame', 'Photograph the'], ['Read on the phone', 'It is read'], ['Photo never uploaded', 'never uploaded', 'ok']],
    [['bcnone', null, { cues: [['msg', 'Not in any', 'notap']] }], ['nfcam', 'Photograph the', { cues: [['snap', 'Photograph the']] }], ['nfreview', 'It is read', {}]], 330),
  P('CHECK 3', ['Every value can', 'be corrected'], null,
    [['Read from the photo', 'Check every'], ['Not on label = unknown', 'against the pack', 'info']],
    [['nffields', null, { cues: [['na', 'Check every', 'notap'], ['k', 'against the pack', 'lens']] }]], 330),
  P('CHECK 2', ['Cancer', 'classifications'], 'For everyone. A classification describes the strength of evidence, not the size of the risk.',
    [['Processed meat: IARC Group 1', 'processed meat', 'warn'], ['Nitrite: IARC Group 2A', 'nitrite', 'warn']],
    [['inghotdog', null, { pan: false, cues: [['phos', 'Then photograph', 'notap']] }], ['iarc', 'Cibus also', { cues: [['iarc1', 'processed meat', 'lens'], ['iarc0', 'nitrite', 'lens']] }]], 410),
  P('DONE', ['Save it', 'or share it'], null,
    [['Each check folds to one line', 'folds to one'], ['My scans: on this device only', 'My scans'], ['Share with the Cibus database', 'share the label', 'info'], ['Checked before anyone sees it', 'for review', 'ok']],
    [['donefold', null, { cues: [['bc', 'Each finished', 'notap'], ['nf', 'one line', 'notap'], ['save', 'Save the', 'notap'], ['share', 'share the label']] }], ['share', 'for review', { cues: [['consent', 'for review', 'lens']] }]], 330),
  P('INSTALL', ['Works with', 'no signal'], 'Add to Home Screen. One download of about 15 MB.',
    [['Opens full screen, like an app', 'Home Screen'], ['All three checks offline', 'no signal', 'ok']],
    [['drawer', null, { cues: [['install', 'Home Screen', 'notap'], ['dl', 'download it', 'lens']] }]], 400),
  ending
];

window.render = function (frame) {
  var fps = TL.fps, T = frame / fps, i = 0, start = 0;
  while (i < TL.scenes.length - 1 && frame >= start + TL.scenes[i].frames) { start += TL.scenes[i].frames; i++; }
  var sc = TL.scenes[i], lt = (frame - start) / fps; SC = sc;
  x.setTransform(S, 0, 0, S, 0, 0); backdrop(T);
  scenes[i](lt, T);
  var d = sc.frames / fps, f = Math.max(0, 1 - lt / .28, 1 - (d - lt) / .28);   // dip between lines
  if (f > 0 && i > 0 && i < TL.scenes.length) { x.save(); x.globalAlpha = f * .85; backdrop(T); x.restore(); }
  caption(sc, lt);
  if (frame < 10) { x.fillStyle = 'rgba(6,23,58,' + (1 - frame / 10) + ')'; x.fillRect(0, 0, W, H); }
};
