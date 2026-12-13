/* Med Scheduler explainer, re-cut Dec 13 2026 (William: "update the animated explainer video"). Replaces the Nov 28 cartoon.
   Built on the Cibus explainer engine. Real phone-size screens of drugs/med-scheduler.html captured by capture.py (img/*.png + META boxes). No drawn guide:
   the phone is the stage. Left column = step kicker, title and keyword chips that pop as the voice names them; the camera
   inside the phone glides to each cue's box, rings it, and for key cues lifts a magnified "lens" of it out of the screen.
   Logical canvas 1280x720, drawn at 1.5x (1920x1080). Every number on screen is what the tool printed. */
var W = 1280, H = 720, S = 1.5;
var c = document.getElementById('c'), x = c.getContext('2d');
var F = 'Inter, system-ui, sans-serif';
var NAVY = '#071B42', GREEN = '#3E7B35', LIME = '#8fd3d8', IVORY = '#FAF7F0', AMBER = '#f5a524', MUTE = '#9fb3c8', TEAL = '#008C82';
var TL = null, SC = null, LENSUP = 0;
var IM = {}, LOGO = new Image(), ICON = new Image(), PAPER = new Image(), SHEET = new Image(); window.imgsReady = 0;
(function () { var names = Object.keys(META), left = names.length + 4; function done() { if (--left === 0) window.imgsReady = 2; }
  names.forEach(function (n) { var im = new Image(); im.onload = done; im.src = 'img/' + n + '.png'; IM[n] = im; });
  LOGO.onload = done; LOGO.src = 'img/logo.svg'; ICON.onload = done; ICON.src = 'img/dosis-icon.svg'; PAPER.onload = done; PAPER.src = 'img/rxpaper.png'; SHEET.onload = done; SHEET.src = 'img/sheet.png'; })();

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
  var g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#06173a'); g.addColorStop(.55, '#0a2433'); g.addColorStop(1, '#0b3236'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  var gx = 880 + Math.sin(T * .25) * 40, gy = 330 + Math.cos(T * .2) * 30, rg = x.createRadialGradient(gx, gy, 10, gx, gy, 420);
  rg.addColorStop(0, 'rgba(0,140,130,.34)'); rg.addColorStop(1, 'rgba(0,140,130,0)'); x.fillStyle = rg; x.fillRect(0, 0, W, H);
  x.fillStyle = 'rgba(143,211,216,.07)'; for (var i = 0; i < 32; i++) for (var j = 0; j < 18; j++) { x.beginPath(); x.arc(20 + i * 40, 20 + j * 40, 1.3, 0, 6.3); x.fill(); }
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
  x.fillStyle = name === 'hero' ? '#0f1a2b' : '#f3f5f8'; x.fillRect(PX, PY, PW, PH);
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
var CHIP = { ok: ['#0f3d40', LIME], warn: ['#4a3712', '#f6c66b'], bad: ['#4d1d1d', '#ff9a8f'], info: ['#13324a', '#9fd3f5'] };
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
/* a content scene: left text + a sequence of shots on the phone. shots: [[name, startPhrase|null, spec]]; extra(lt) draws on top of the screen */
function P(k, t, chipList, shots, chipY, extra) {
  return function (lt, T) {
    brandBar(); kicker(lt, k); title(lt, t, null);
    phoneBody();
    var lenses = [];
    shots.forEach(function (s, i) { var at = s[1] ? tw(s[1]) - .2 : 0, nx = shots[i + 1], end = nx ? tw(nx[1]) - .2 + .35 : 1e9;
      if (lt < at || lt > end) return; var a = i === 0 ? 1 : fadeIn(lt, at, .35);
      var l = shotView(s[0], lt, s[2] || {}, a); if (l) lenses = lenses.concat(l); });
    if (extra && extra.screen) { x.save(); rr(PX, PY, PW, PH, 34); x.clip(); extra.screen(lt); x.restore(); }
    notch();
    LENSUP = 0; lenses.forEach(function (L) { LENSUP = Math.max(LENSUP, fadeIn(lt, L.a + .25, .3) * (1 - fadeIn(lt, L.b - .1, .3))); });
    chips(lt, chipList || [], chipY || 330); lenses.forEach(function (L) { lens(lt, L); });
    if (extra && extra.top) extra.top(lt);
  };
}
/* a lock-screen style calendar alert sliding down over the phone screen (text = what the .ics file says) */
function banner(lt, at, head, body, when, dur) {
  var u = ease(fadeIn(lt, at, .45)) * (1 - ease(fadeIn(lt, at + (dur || 4), .4))); if (u <= 0) return;
  var X = PX + 8, w = PW - 16, h = 70, Y = PY + SB + 6 - (1 - u) * (h + 40);
  x.save(); x.shadowColor = 'rgba(0,0,0,.35)'; x.shadowBlur = 18; x.shadowOffsetY = 6; box(X, Y, w, h, 16, 'rgba(250,250,252,.97)'); x.restore();
  box(X + 10, Y + 12, 26, 26, 7, '#ffffff', '#d4d8de', 1); txt('13', X + 23, Y + 29, 12, '#111', 800, 'center'); box(X + 10, Y + 12, 26, 7, 3, '#e53935');
  txt('CALENDAR', X + 44, Y + 18, 9.5, '#6b7280', 700, 'left', 1); txt(when, X + w - 10, Y + 18, 9.5, '#6b7280', 600, 'right');
  x.save(); rr(X, Y, w - 8, h, 16); x.clip(); txt(head, X + 44, Y + 37, 12, '#111', 800); txt(body, X + 44, Y + 54, 10.5, '#374151', 500); x.restore();
}
/* the fictional prescription page flying into the drop zone */
function paperFly(lt, at, tx, ty) {
  var u = ease(fadeIn(lt, at, 1.1)); if (lt < at - .6) return; var a = fadeIn(lt, at - .6, .4) * (1 - fadeIn(lt, at + 1.0, .3)); if (a <= 0) return;
  var w0 = 250, h0 = w0 * PAPER.height / PAPER.width, X0 = 300, Y0 = 380, s = 1 - .75 * u;
  var cx = X0 + (tx - X0) * u, cy = Y0 + (ty - Y0) * u - Math.sin(u * Math.PI) * 60;
  x.save(); x.globalAlpha = a; x.translate(cx, cy); x.rotate((-6 + 10 * u) * Math.PI / 180); x.scale(s, s);
  x.shadowColor = 'rgba(0,0,0,.45)'; x.shadowBlur = 24; x.shadowOffsetY = 10; x.drawImage(PAPER, -w0 / 2, -h0 / 2, w0, h0); x.restore();
}
/* the printed tick-box sheet sliding out of the phone (print media capture of the same schedule) */
function sheetOut(lt, at, X1, Y1, w1) {
  var u = ease(fadeIn(lt, at, .9)); if (u <= 0) return; var w = w1 * (.35 + .65 * u), h = w * SHEET.height / SHEET.width;
  var cx = PX + PW / 2 + (X1 - PX - PW / 2) * u, cy = PY + PH / 2 + (Y1 - PY - PH / 2) * u;
  x.save(); x.globalAlpha = Math.min(1, u * 2); x.translate(cx, cy); x.rotate(-4 * u * Math.PI / 180);
  x.shadowColor = 'rgba(0,0,0,.5)'; x.shadowBlur = 30; x.shadowOffsetY = 12; x.fillStyle = '#fff'; x.fillRect(-w / 2 - 6, -h / 2 - 6, w + 12, h + 12); x.shadowColor = 'transparent';
  x.drawImage(SHEET, -w / 2, -h / 2, w, h); x.restore();
}
function brandTitle(lt, X, Y, sz, at) {
  var a = ease(fadeIn(lt, at, .5)); x.save(); x.globalAlpha = a;
  txt('Med Scheduler', X + (1 - a) * 20, Y, sz, IVORY, 800); txt('in Dosis · the Drug Index app', X + 4 + (1 - a) * 20, Y + sz * .82, sz * .4, LIME, 700); x.restore();
}
function iconPop(lt, X, Y, r, at) { var u = back(fadeIn(lt, at, .6)); if (u <= 0) return; x.save(); x.globalAlpha = Math.min(1, u); x.translate(X, Y); x.scale(u, u);
  x.shadowColor = 'rgba(0,0,0,.5)'; x.shadowBlur = 30; rr(-r, -r, 2 * r, 2 * r, r * .45); x.clip(); x.drawImage(ICON, -r, -r, 2 * r, 2 * r); x.restore(); }
function opening(lt, T) {
  phoneBody(); shotView('hero', lt, { cues: [], from: 0 }); notch();
  iconPop(lt, 120, 200, 56, .2); brandTitle(lt, 196, 190, 64, tw('Meet the') - .1);
  var b = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = b; txt('One prescription,', 64, 318, 30, IVORY, 700); txt('one clear daily timetable.', 64, 356, 30, IVORY, 700); x.restore();
  chips(lt, [['Read from a PDF or photo', 'Meet the', 'ok'], ['Checked by you', 'in Dosis', 'ok'], ['Phone alarms for the whole supply', 'Drug Index', 'ok']], 400);
  var c2 = fadeIn(lt, tw('Renal Care'), .4); x.save(); x.globalAlpha = c2; x.drawImage(LOGO, 64, 600, 30 * 759.14 / 170 * 1.2, 36); x.restore();
}
function ending(lt, T) {
  var a = ease(fadeIn(lt, .2, .7)); x.save(); x.globalAlpha = a;
  var lw = 520, lh = lw * 170 / 759.14; x.drawImage(LOGO, W / 2 - lw / 2, 130 - (1 - a) * 20, lw, lh); x.restore();
  iconPop(lt, W / 2 - 200, 352, 44, .7); brandTitle(lt, W / 2 - 138, 340, 46, .9);
  var d = fadeIn(lt, tw('Find the'), .5); x.save(); x.globalAlpha = d;
  txt('renalcarematters.com', W / 2, 460, 34, IVORY, 800, 'center');
  txt('Drug Index (Dosis)  ›  Med Scheduler', W / 2, 505, 20, MUTE, 600, 'center'); x.restore();
  var e = fadeIn(lt, .4, .5); x.save(); x.globalAlpha = e; txt('The sample prescription is fictional. Review every schedule before you give it to a patient.', W / 2, 575, 17, MUTE, 500, 'center'); x.restore();
}
var NAMED = 'Take: Sevelamer 800 mg, 1 tab · Amlodipine 10 mg…';
var SCN = {
  open: opening,
  day: P('STEP 1', ["The patient's day"],
    [['Wakes, meals, bedtime', 'wake'], ['Hemodialysis: Mon · Wed · Fri', 'pick the dialysis'], ['Session 6:00 to 10:00 AM', 'session times']],
    [['day', null, { cues: [['wake', 'wake', 'notap'], ['meals', 'eat and', 'notap'], ['bed', 'sleep', 'notap'], ['hd', 'On hemodialysis'], ['preset', 'dialysis days'], ['sess', 'session times', 'lens']] }]], 300),
  drop: P('STEP 2', ['Add the', 'medicines'],
    [['Prescription PDF', 'as a PDF'], ['Or a photo of a typed one', 'take a photo'], ['Read on this device', 'read on this', 'ok'], ['Nothing is uploaded', 'nothing is', 'ok']],
    [['drop', null, { cues: [['drop', 'Drop in', 'notap'], ['cam', 'take a photo'], ['help', 'nothing is', 'lens']] }]], 330,
    { top: function (lt) { var m = META.drop.hl.drop, k = PW / 390; paperFly(lt, tw('Drop in'), PX + (m[0] + m[2] / 2) * k, PY + SB + (m[1] + m[3] / 2) * k); } }),
  read: P('READ ON THE PHONE', ['Six medicines', 'found'],
    [['Medicine, dose, how often', 'each medicine'], ['Brand names matched to the generic', 'how often', 'info'], ['Read 6: check each one', 'found six', 'ok']],
    [['read', null, { cues: [['ta', 'reads each', 'notap'], ['pmsg', 'found six', 'lens']] }]], 330),
  review: P('STEP 3', ['Check each', 'medicine'],
    [['Compared with the original', 'against the original'], ['Fix dose, how often, timing', 'Fix the dose', 'info'], ['Matches the prescription', 'tick Matches', 'ok']],
    [['review', null, { from: 200, cues: [['src', 'against the original', 'lens'], ['dose', 'Fix the dose', 'notap'], ['freq', 'how often', 'notap'], ['slot', 'the timing', 'notap']] }], ['review1', 'tick Matches', { cues: [['ok', 'tick Matches']] }]], 330),
  build: P('BUILD', ['One clear', 'timetable'],
    [['Every row checked', 'every row'], ['Around meals and bedtime', 'meals and bedtime'], ['By the label’s rules', 'label', 'info'], ['Fewest dose times', 'fewest', 'ok']],
    [['reviewed', null, { cues: [['build', 'build the schedule']] }], ['nonhd', 'Doses are placed', { cues: [['r0', 'meals', 'notap'], ['r3', 'bedtime', 'notap'], ['h', 'fewest', 'notap']] }]], 330),
  hd: P('DIALYSIS DAYS', ['Their own', 'timetable'],
    [['Mon · Wed · Fri, session 6:00 to 10:00 AM', 'own timetable'], ['During the session? Moved to after it', 'move to after', 'warn']],
    [['hdday', null, { cues: [['h', 'own timetable', 'notap'], ['r0', 'move to after', 'lens']] }]], 330),
  remind: P('NEW · MEDICATION REMINDER', ['Alarms on the', 'patient’s phone'],
    [['One calendar file (.ics)', 'calendar file'], ['iPhone, Android, Google, Outlook', 'Download one', 'info'], ['An alarm at each dose time', 'sounds an alarm', 'ok']],
    [['remind', null, { cues: [['h', 'Medication Reminder', 'notap']] }], ['remind2a', 'Download one', { cues: [['dl', 'Download one']] }]], 330,
    { screen: function (lt) { banner(lt, tw('sounds an alarm'), NAMED, 'Sevelamer, Amlodipine, Bisoprolol', '12:00 PM', 5); } }),
  supply: P('AS LONG AS THE SUPPLY', ['Ends when the', 'pills run out'],
    [['#90, three a day = 30 days', 'Ninety tablets'], ['Last reminder: Jan 11, 2027', 'thirty days', 'info'], ['Refill and review, 3 days before', 'refill-and-review', 'ok']],
    [['remind', null, { from: 500, cues: [['row0', 'last as long', 'notap'], ['why0', 'Ninety tablets', 'lens'], ['end0', 'thirty days', 'notap']] }]], 330,
    { screen: function (lt) { banner(lt, tw('refill-and-review') - .3, 'Refill and review: Sevelamer, Folic…', 'Before the supply runs out', 'Jan 8 · 7:00 AM', 5); } }),
  private: P('PRIVATE', ['“Medicine time”'],
    [['Dialysis-day doses: Mon, Wed, Fri only', 'dialysis days only'], ['Private titles', 'private titles', 'info'], ['No patient name or details', 'no patient details', 'ok']],
    [['remind2', null, { cues: [['priv', 'private titles', 'lens'], ['sum', 'no patient', 'notap']] }]], 300,
    { screen: function (lt) { banner(lt, tw('just says') , 'Medicine time (3)', 'Open the event for the names', '12:00 PM', 4.5); } }),
  why: P('EVERY PLACEMENT', ['Shows why'],
    [['Label', 'the label', 'info'], ['Practice default', 'practice default', 'info'], ['Set by you', 'what you set', 'info'], ['Interactions listed', 'Interactions', 'warn']],
    [['why', null, { cues: [['lab', 'the label', 'notap'], ['pd', 'practice default', 'notap'], ['you', 'what you set', 'notap'], ['ix', 'Interactions', 'lens']] }]], 300),
  finish: P('FINISH', ['Count, copy,', 'print'],
    [['Pill count for the month', 'pill count'], ['Text for the prescription remarks', 'copy the text'], ['Tick-box sheet for the patient', 'tick-box', 'ok']],
    [['pills', null, { cues: [['burden', 'pill count', 'notap'], ['tab', 'for the month', 'notap']] }], ['finish', 'copy the text', { cues: [['rem', 'copy the text', 'notap'], ['copy', 'remarks'], ['print', 'print a']] }]], 330,
    { top: function (lt) { sheetOut(lt, tw('print a') + .5, 560, 400, 300); } }),
  end: ending
};

window.render = function (frame) {
  var fps = TL.fps, T = frame / fps, i = 0, start = 0;
  while (i < TL.scenes.length - 1 && frame >= start + TL.scenes[i].frames) { start += TL.scenes[i].frames; i++; }
  var sc = TL.scenes[i], lt = (frame - start) / fps; SC = sc;
  x.setTransform(S, 0, 0, S, 0, 0); backdrop(T);
  SCN[sc.id](lt, T);
  var d = sc.frames / fps, f = Math.max(0, 1 - lt / .28, i < TL.scenes.length - 1 ? 1 - (d - lt) / .28 : 0);   // dip between lines
  if (f > 0 && i > 0) { x.save(); x.globalAlpha = f * .85; backdrop(T); x.restore(); }
  caption(sc, lt);
  if (frame < 10) { x.fillStyle = 'rgba(6,23,58,' + (1 - frame / 10) + ')'; x.fillRect(0, 0, W, H); }
};
