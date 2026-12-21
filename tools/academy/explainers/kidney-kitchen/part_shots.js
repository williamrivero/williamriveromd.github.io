/* ---------- Screenshot scenes: the Kitchen's own screens (capture.py -> img/*.png + META boxes). A scene shows one shot in a
   browser frame; the camera glides to each cue's box as its phrase is spoken, rings it in orange and taps it. Every number on
   screen is what the Kitchen printed for the made-up sample profile. ---------- */
var LINE = '#dfe6f0', SLATE = '#475569';
var IM = {}; window.imgsReady = 0;
var LOGO = new Image(), LOGOW = new Image();
(function () { var names = Object.keys(META), left = names.length + 2; function one() { if (--left === 0) window.imgsReady = 2; }
  LOGO.onload = one; LOGO.src = 'img/logo.svg'; LOGOW.onload = one; LOGOW.src = 'img/logo-h.svg';
  names.forEach(function (n) { var im = new Image(); im.onload = one; im.src = 'img/' + n + '.png'; IM[n] = im; }); })();
var FX = REEL ? 20 : 440, FY = REEL ? 156 : 34, FW = REEL ? 680 : 806, FH = REEL2 ? 880 : REEL ? 750 : 584;
var URL0 = 'renalcarematters.com/kidney-kitchen';
/* sp: {cues, pan, fit, z, from, url, t0}. t0 = when this shot came in (for a shot that follows another in the same scene). */
function frameShot(name, lt, sp) {
  var m = META[name], im = IM[name], vw = FW, vh = FH - 34, t0 = sp.t0 || 0;
  var z = Math.min(sp.z || 9, vw / m.w, REEL ? 1.6 : 1.45), cues = (sp.cues || []).filter(function (c) { return m.hl[c[0]]; });
  if (sp.fit) z = Math.min(z, vh / m.h);
  if (sp.zoom) z = sp.zoom;
  function clampC(cx, cy) { var hw = vw / z / 2, hh = vh / z / 2;
    cx = m.w <= 2 * hw ? m.w / 2 : Math.max(hw, Math.min(m.w - hw, cx)); cy = m.h <= 2 * hh ? m.h / 2 : Math.max(hh, Math.min(m.h - hh, cy)); return [cx, cy]; }
  var cam = clampC(sp.from ? sp.from[0] : m.w / 2, sp.from ? sp.from[1] : 0);
  if (sp.pan) { var end = sp.panEnd || (SC.lead + SC.speech), u = ease((lt - t0 - .6) / Math.max(1, end - t0 - 1.2)); cam = clampC(m.w / 2, (vh / z / 2) + u * (m.h - vh / z)); }
  cues.forEach(function (c) { if (c[2] === 'nomove') return; var r = m.hl[c[0]], t = tw(c[1]) - .5, u = ease((lt - t) / .8); if (u <= 0) return;
    var tgt = clampC(r[0] + r[2] / 2, r[1] + r[3] / 2); cam = [cam[0] + (tgt[0] - cam[0]) * u, cam[1] + (tgt[1] - cam[1]) * u]; });
  var ox = FX + vw / 2 - cam[0] * z, oy = FY + 34 + vh / 2 - cam[1] * z;
  screen(FX, FY, FW, FH, sp.url || URL0);
  x.save(); rr(FX + 2, FY + 34, FW - 4, FH - 36, 14); x.clip(); x.fillStyle = '#f4f7f9'; x.fillRect(FX, FY + 34, FW, FH);
  x.drawImage(im, ox, oy, m.w * z, m.h * z);
  cues.forEach(function (c, i) { var r = m.hl[c[0]], a = tw(c[1]), b = i + 1 < cues.length ? Math.max(tw(cues[i + 1][1]), a + 1.4) : a + 3.2;
    var X0 = ox + r[0] * z, Y0 = oy + r[1] * z, w = r[2] * z, h = r[3] * z;
    hlBox(lt, a, b, X0, Y0, w, h); if (c[2] !== 'notap' && c[2] !== 'nomove') tap(lt, a + .15, X0 + Math.min(w / 2, 60), Y0 + h / 2); });
  x.restore();
}
function hlBox(lt, a, b, X, Y, w, h) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return;
  x.save(); x.globalAlpha = u; box(X - 6, Y - 5, w + 12, h + 10, 10, 'rgba(234,88,12,.07)', ORANGE, 3.5); x.restore(); }
/* S(shot, cues, {then: [[shot, phrase, cues, opt], ...], notes: [[phrase, text], ...], pill, pan, z, fit, from, url}) */
function S(name, cues, opt) { opt = opt || {}; opt.cues = cues; return function (lt) {
  var thens = opt.then || [];
  fade(lt, 0, function () { frameShot(name, lt, opt); }, .3);
  thens.forEach(function (th, k) { var t = tw(th[1]) - .2, nx = thens[k + 1], o = {};
    for (var key in (th[3] || {})) o[key] = th[3][key];
    o.cues = th[2] || []; o.t0 = t; if (nx && o.pan) o.panEnd = tw(nx[1]) - .2;
    if (lt >= t) fade(lt, t, function () { paper(); frameShot(th[0], lt, o); }, .45); });
  (opt.notes || []).forEach(function (n) { note(lt, tw(n[0]), n[1], n[2]); });
  if (opt.pill) urlPill(lt, tw(opt.pill)); }; }
/* repaint the frame area before a following shot fades in, so the earlier shot does not show through */
function paper() { x.fillStyle = '#f7f9fb'; rr(FX - 4, FY - 4, FW + 8, FH + 8, 18); x.fill(); }
/* a dark note pill over the top of the frame (disclaimers and the sample-profile line) */
function note(lt, at, s, until) { var u = fadeIn(lt, at, .35) * (until ? 1 - fadeIn(lt, tw(until), .3) : 1); if (u <= 0) return;
  var fs = REEL ? 22 : 18; x.font = '700 ' + fs + 'px ' + F; var lines = wrapLines(s, FW - 90), w = Math.max.apply(null, lines.map(function (l) { return x.measureText(l).width; })) + 40;
  var h = lines.length * fs * 1.3 + 22, X = FX + FW / 2 - w / 2, Y = FY + 48;
  x.save(); x.globalAlpha = u; box(X, Y, w, h, 14, 'rgba(14,74,80,.94)');
  lines.forEach(function (l, j) { txt(l, FX + FW / 2, Y + 11 + fs * 0.65 + j * fs * 1.3, fs, '#fff', 700, 'center'); }); x.restore(); }
/* the address, popped in under (16:9) or over (Reels) the frame */
function urlPill(lt, at) { var u = pop(fadeIn(lt, at, .5)); if (u <= 0) return;
  x.save(); var cx = FX + FW / 2, cy = REEL ? FY + FH - 70 : FY + FH - 60; x.translate(cx, cy); x.scale(u, u);
  var fs = REEL ? 32 : 28; x.font = '800 ' + fs + 'px ' + F; var w = x.measureText(URL0).width + 56;
  box(-w / 2, -30, w, 60, 30, TEAL, '#fff', 3); txt(URL0, 0, 1, fs, '#fff', 800, 'center'); x.restore(); }
/* the rice swap list: drawn from the page's own option labels (a native select cannot be filmed open) */
var SWAPS = ['White rice', 'Brown rice', 'Red rice', 'Black rice', 'Adlai', 'Sorghum', 'Millet', 'Corn grits (bigas mais)', 'Couscous', 'Cauliflower rice', 'Konjac rice'];
function swapList(lt, picks) {
  var w = REEL ? 520 : 440, rh = REEL ? 44 : 38, X = FX + FW / 2 - w / 2, Y = FY + (REEL ? 140 : 70), h = SWAPS.length * rh + 70;
  screen(FX, FY, FW, FH, URL0 + '/tinolang-manok-sayote');
  x.save(); rr(FX + 2, FY + 34, FW - 4, FH - 36, 14); x.clip(); x.fillStyle = '#eef6f6'; x.fillRect(FX, FY + 34, FW, FH); x.restore();
  box(X, Y, w, h, 16, '#fff', '#1a6b72', 2.5);
  txt('SWAP YOUR RICE', X + 24, Y + 30, REEL ? 18 : 15, TEAL, 800);
  SWAPS.forEach(function (s, k) { var yy = Y + 56 + k * rh, hit = picks.filter(function (p) { return p[0] === k; })[0], on2 = hit && lt >= tw(hit[1]);
    if (on2) { var a = fadeIn(lt, tw(hit[1]), .25); x.save(); x.globalAlpha = a; box(X + 12, yy, w - 24, rh - 4, 10, 'rgba(234,88,12,.1)', ORANGE, 3); x.restore(); }
    txt(s, X + 30, yy + rh / 2 - 2, REEL ? 22 : 19, k === 0 ? TEAL : INK, k === 0 ? 800 : 600); });
}
