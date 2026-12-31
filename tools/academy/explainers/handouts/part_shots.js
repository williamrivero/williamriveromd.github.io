/* ---------- Screenshot scenes (Dec 8 2026): the tool's own screens, captured with sample data by capture.py into img/*.png
   (+ img/meta.json: each shot's CSS size and the boxes of the controls the narration names). A scene shows one shot in a
   browser frame; the camera follows the cues (box key + the phrase that names it): it glides to each box as its phrase is
   spoken, rings it in orange and taps it. No value is invented: every number on screen is what the tool printed. ---------- */
var LINE = '#dfe6f0', SLATE = '#475569';
var IM = {}; window.imgsReady = 0;
(function () { var names = Object.keys(META), left = names.length; if (!left) window.imgsReady = 2;
  names.forEach(function (n) { var im = new Image(); im.onload = function () { if (--left === 0) window.imgsReady = 2; }; im.src = 'img/' + n + '.png'; IM[n] = im; }); })();
var FX = 440, FY = 34, FW = 806, FH = 584;          // the browser frame
function frameShot(name, lt, sp) {
  var m = META[name], im = IM[name], vw = FW, vh = FH - 34;
  var z = sp.z || Math.min(vw / m.w, 1.25), cues = (sp.cues || []).filter(function (c) { return m.hl[c[0]]; });
  // camera centre (image CSS px): starts at sp.from (or the top), moves to each cue's box centre as it is spoken
  function clampC(cx, cy) { var hw = vw / z / 2, hh = vh / z / 2;
    cx = m.w <= 2 * hw ? m.w / 2 : Math.max(hw, Math.min(m.w - hw, cx)); cy = m.h <= 2 * hh ? m.h / 2 : Math.max(hh, Math.min(m.h - hh, cy)); return [cx, cy]; }
  var c0 = sp.from ? [sp.from[0], sp.from[1]] : [m.w / 2, 0], cam = clampC(c0[0], c0[1]);
  if (sp.pan) { var u = ease((lt - .6) / Math.max(1, SC.speech + SC.lead - 1.2)); cam = clampC(m.w / 2, (vh / z / 2) + u * (m.h - vh / z)); }
  cues.forEach(function (c) { if (c[2] === 'nomove') return; var r = m.hl[c[0]], t = tw(c[1]) - .5, u = ease((lt - t) / .8); if (u <= 0) return;
    var tgt = clampC(r[0] + r[2] / 2, r[1] + r[3] / 2); cam = [cam[0] + (tgt[0] - cam[0]) * u, cam[1] + (tgt[1] - cam[1]) * u]; });
  var ox = FX + vw / 2 - cam[0] * z, oy = FY + 34 + vh / 2 - cam[1] * z;
  screen(FX, FY, FW, FH, sp.url || 'renalcarematters.com');
  x.save(); rr(FX + 2, FY + 34, FW - 4, FH - 36, 14); x.clip(); x.fillStyle = '#f8fafc'; x.fillRect(FX, FY + 34, FW, FH);
  x.drawImage(im, ox, oy, m.w * z, m.h * z);
  cues.forEach(function (c, i) { var r = m.hl[c[0]], a = tw(c[1]), b = i + 1 < cues.length ? Math.max(tw(cues[i + 1][1]), a + 1.4) : a + 3.2;
    var X0 = ox + r[0] * z, Y0 = oy + r[1] * z, w = r[2] * z, h = r[3] * z;
    hlBox(lt, a, b, X0, Y0, w, h); if (c[2] !== 'notap') tap(lt, a + .15, X0 + Math.min(w / 2, 60), Y0 + h / 2); });
  x.restore();
}
function hlBox(lt, a, b, X, Y, w, h) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return;
  x.save(); x.globalAlpha = u; box(X - 6, Y - 5, w + 12, h + 10, 10, 'rgba(234,88,12,.07)', ORANGE, 3.5); x.restore(); }
function S(name, cues, opt) { opt = opt || {}; opt.cues = cues; return function (lt) {
  fade(lt, 0, function () { frameShot(name, lt, opt); }, .3);
  // then: [[shot, phrase, cues, opts], ...]: later shots of the same scene; cues keep the scene's own clock
  (opt.then || []).forEach(function (q) { var t = tw(q[1]) + (q[4] == null ? .7 : q[4]); fade(lt, t, function () { var o = q[3] || {}; o.cues = q[2] || []; frameShot(q[0], o.pan ? lt - t + SC.lead : lt, o); }, .45); }); }; }
/* the site menu: a mock of the top bar and one group's dropdown, with the named card ringed */
function menuScene(group, cards, pick, cueGroup, cuePick) {
  return function (lt) {
    var X = FX, Y = FY + 40, w = FW, h = 540;
    screen(X, Y, w, h, 'renalcarematters.com');
    box(X + 2, Y + 34, w - 4, 52, 0, NAVY);
    txt('Renal Care Matters', X + 30, Y + 60, 15, '#fff', 800);
    var tabs = ['LEARN', 'BROADEN', 'ASSESS', 'EXPLORE', 'REVIEW'], gx = X + 300;
    tabs.forEach(function (l, i) { var on2 = l === group && lt > tw(cueGroup); txt(l + ' ▾', gx + i * 98, Y + 60, 12.5, on2 ? '#f2c94c' : '#fff', 800); });
    var ti = tabs.indexOf(group); tap(lt, tw(cueGroup), gx + ti * 98 + 26, Y + 60);
    fade(lt, tw(cueGroup) + .3, function () {
      var bx = X + 250, by = Y + 92, ch = cards.length > 5 ? 52 : 62; box(bx, by, 470, 16 + cards.length * (ch + 8), 14, '#fff', LINE, 2);
      cards.forEach(function (c, i) { var cy = by + 10 + i * (ch + 8), isP = c[0] === pick && lt > tw(cuePick);
        box(bx + 10, cy, 450, ch, 10, isP ? '#fff7e6' : '#fafbfc', isP ? '#b8860b' : '#e6eaf0', isP ? 2.6 : 1.4);
        txt(c[0], bx + 28, cy + ch * .35, 15.5, NAVY, 800); txt(c[1], bx + 28, cy + ch * .7, 12.5, SLATE, 600);
        if (c[2]) tag(bx + 40 + (function () { x.font = '800 15.5px ' + F; return x.measureText(c[0]).width; })(), cy + 12, c[2], '#6b4a00', '#fde68a', 10.5);
        if (c[0] === pick) tap(lt, tw(cuePick), bx + 120, cy + ch / 2); });
    });
  };
}
function tag(X, Y, label, fg, bg2, sz) { sz = sz || 12; x.font = '800 ' + sz + 'px ' + F; var w = x.measureText(label).width + 20;
  box(X, Y, w, sz + 12, (sz + 12) / 2, bg2); txt(label, X + w / 2, Y + (sz + 12) / 2, sz, fg, 800, 'center'); return w; }
/* a title card: tool name, one line, and three icon chips */
/* a drawn note card: title + short lines (each line is the tool's own wording), each popping in as its cue is spoken */
function noteScene(title, lines) {
  return function (lt) {
    var X = FX + 10, Y = FY + 40, w = FW - 20, h = 470;
    fade(lt, .1, function () { box(X, Y, w, h, 20, '#fff', LINE, 2); x.save(); rr(X, Y, w, h, 20); x.clip(); x.fillStyle = TEAL; x.fillRect(X, Y, w, 8); x.restore();
      txt(title, X + 40, Y + 62, 30, NAVY, 800); });
    lines.forEach(function (l, i) { var at = l[1] ? tw(l[1]) : .6 + i * .5, yy = Y + 130 + i * 78;
      fade(lt, at, function () { x.fillStyle = TEAL; x.beginPath(); x.arc(X + 52, yy, 7, 0, Math.PI * 2); x.fill();
        wrapTxt(l[0], X + 76, yy, w - 120, 20, INK, 600, 28); }); });
  };
}
