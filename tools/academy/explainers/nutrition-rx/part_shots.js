/* ---------- Screenshot scenes: the tool's own screens (capture.py -> img/*.png + META boxes). A scene shows one shot in a
   browser frame; the camera glides to each cue's box as its phrase is spoken, rings it in orange and taps it. Every number on
   screen is what the tool printed for the fictional sample patient. ---------- */
var LINE = '#dfe6f0', SLATE = '#475569';
var IM = {}; window.imgsReady = 0;
var LOGO = new Image(), LOGOW = new Image();
(function () { var names = Object.keys(META), left = names.length + 2; function one() { if (--left === 0) window.imgsReady = 2; }
  LOGO.onload = one; LOGO.src = 'img/logo.svg'; LOGOW.onload = one; LOGOW.src = 'img/logo-h.svg';
  names.forEach(function (n) { var im = new Image(); im.onload = one; im.src = 'img/' + n + '.png'; IM[n] = im; }); })();
var FX = REEL ? 20 : 440, FY = REEL ? 156 : 34, FW = REEL ? 680 : 806, FH = REEL ? 750 : 584;
function frameShot(name, lt, sp) {
  var m = META[name], im = IM[name], vw = FW, vh = FH - 34;
  var z = Math.min(sp.z || 9, vw / m.w, REEL ? 1.6 : 1.45), cues = (sp.cues || []).filter(function (c) { return m.hl[c[0]]; });
  if (REEL && cues.length && !sp.fit && !sp.rw) z = Math.min(1.6, vw / m.w * 1.45);
  if (sp.fit) z = Math.min(z, vh / m.h);
  function clampC(cx, cy) { var hw = vw / z / 2, hh = vh / z / 2;
    cx = m.w <= 2 * hw ? m.w / 2 : Math.max(hw, Math.min(m.w - hw, cx)); cy = m.h <= 2 * hh ? m.h / 2 : Math.max(hh, Math.min(m.h - hh, cy)); return [cx, cy]; }
  var cam = clampC(sp.from ? sp.from[0] : m.w / 2, sp.from ? sp.from[1] : 0);
  if (sp.pan) { var u = ease((lt - .6) / Math.max(1, SC.speech + SC.lead - 1.2)); cam = clampC(m.w / 2, (vh / z / 2) + u * (m.h - vh / z)); }
  cues.forEach(function (c) { if (c[2] === 'nomove') return; var r = m.hl[c[0]], t = tw(c[1]) - .5, u = ease((lt - t) / .8); if (u <= 0) return;
    var tgt = clampC(r[0] + r[2] / 2, r[1] + r[3] / 2); cam = [cam[0] + (tgt[0] - cam[0]) * u, cam[1] + (tgt[1] - cam[1]) * u]; });
  var ox = FX + vw / 2 - cam[0] * z, oy = FY + 34 + vh / 2 - cam[1] * z;
  screen(FX, FY, FW, FH, sp.url || 'renalcarematters.com/guides/calc-ckd-nutrition-rx');
  x.save(); rr(FX + 2, FY + 34, FW - 4, FH - 36, 14); x.clip(); x.fillStyle = '#f4f7f9'; x.fillRect(FX, FY + 34, FW, FH);
  x.drawImage(im, ox, oy, m.w * z, m.h * z);
  cues.forEach(function (c, i) { var r = m.hl[c[0]], a = tw(c[1]), b = i + 1 < cues.length ? Math.max(tw(cues[i + 1][1]), a + 1.4) : a + 3.2;
    var X0 = ox + r[0] * z, Y0 = oy + r[1] * z, w = r[2] * z, h = r[3] * z;
    hlBox(lt, a, b, X0, Y0, w, h); if (c[2] !== 'notap' && c[2] !== 'nomove') tap(lt, a + .15, X0 + Math.min(w / 2, 60), Y0 + h / 2); });
  x.restore();
}
function hlBox(lt, a, b, X, Y, w, h) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return;
  x.save(); x.globalAlpha = u; box(X - 6, Y - 5, w + 12, h + 10, 10, 'rgba(234,88,12,.07)', ORANGE, 3.5); x.restore(); }
/* S(shot, cues, {then: [[shot, phrase], ...], pan, z, fit}) */
function S(name, cues, opt) { opt = opt || {}; opt.cues = cues; return function (lt) {
  var thens = opt.then || [], shown = name, at = 0;
  fade(lt, 0, function () { frameShot(name, lt, opt); }, .3);
  thens.forEach(function (th) { var t = tw(th[1]) + .3; fade(lt, t, function () { frameShot(th[0], lt - t + SC.lead, { cues: th[2] || [], pan: th[3], fit: th[4], url: th[5] }); }, .45); }); }; }
/* the site menu: a mock of the top bar and the Assess dropdown; the Nutrition Tools card opens its sub-links */
function menuScene(group, cards, pick, cueGroup, cuePick, subs) {
  return function (lt) {
    var X = FX, Y = FY + (REEL ? 60 : 40), w = FW, h = REEL ? 640 : 500;
    screen(X, Y, w, h, 'renalcarematters.com');
    box(X + 2, Y + 34, w - 4, 52, 0, NAVY);
    if (LOGOW.complete) { var lh = 30, lw = lh * LOGOW.width / LOGOW.height; x.drawImage(LOGOW, X + 20, Y + 45, lw, lh); }
    var tabs = REEL ? ['LEARN', 'ASSESS', 'EXPLORE'] : ['LEARN', 'BROADEN', 'ASSESS', 'EXPLORE', 'REVIEW'], gx = X + (REEL ? 300 : 300), gs = REEL ? 120 : 98;
    tabs.forEach(function (l, i) { var on2 = l === group && lt > tw(cueGroup); txt(l + ' ▾', gx + i * gs, Y + 60, 12.5, on2 ? '#f2c94c' : '#fff', 800); });
    var ti = tabs.indexOf(group); tap(lt, tw(cueGroup), gx + ti * gs + 26, Y + 60);
    fade(lt, tw(cueGroup) + .3, function () {
      var bx = X + (REEL ? 40 : 200), by = Y + 100, ch = 58, bw = REEL ? 600 : 520, bh = 16 + cards.length * (ch + 8) + (lt > tw(cuePick) ? subs.length * 34 + 10 : 0);
      box(bx, by, bw, bh, 14, '#fff', LINE, 2);
      var cy = by + 10;
      cards.forEach(function (cd) { var isP = cd[0] === pick && lt > tw(cuePick);
        box(bx + 10, cy, bw - 20, ch, 10, isP ? '#fff7e6' : '#fafbfc', isP ? '#b8860b' : '#e6eaf0', isP ? 2.6 : 1.4);
        txt(cd[0], bx + 28, cy + 21, 15.5, NAVY, 800); txt(cd[1], bx + 28, cy + 41, 12.5, SLATE, 600);
        if (cd[0] === pick) tap(lt, tw(cuePick), bx + 120, cy + ch / 2);
        cy += ch + 8;
        if (isP) subs.forEach(function (s, k) { fade(lt, tw(cuePick) + .25 + k * .15, function () {
          box(bx + 34, cy + k * 34, bw - 70, 28, 14, k === 0 ? '#e6f4ea' : '#f4f7f9', k === 0 ? '#2e7d4f' : '#e2e8f0', k === 0 ? 2 : 1);
          txt(s, bx + 52, cy + k * 34 + 14, 13.5, k === 0 ? '#1f5f3a' : SLATE, 700); }); });
        if (isP) cy += subs.length * 34 + 10; });
    });
    fade(lt, tw('Renal Care Matters dot com'), function () { var u = pop(fadeIn(lt, tw('Renal Care Matters dot com'), .5));
      x.save(); var cx = X + w / 2, cyy = Y + h + (REEL ? 80 : 46); x.translate(cx, cyy); x.scale(u, u);
      x.font = '800 ' + (REEL ? 34 : 26) + 'px ' + F; var tw2 = x.measureText('renalcarematters.com').width + 50;
      box(-tw2 / 2, -28, tw2, 56, 28, TEAL); txt('renalcarematters.com', 0, 1, REEL ? 34 : 26, '#fff', 800, 'center'); x.restore(); });
  };
}
