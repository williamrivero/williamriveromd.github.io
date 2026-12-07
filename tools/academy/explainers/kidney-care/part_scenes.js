/* ---------- Kidney Care Finder explainer scenes (redone Dec 7 2026, Dr. Rivero: "update the explainer video again from
   scratch"). Female guide in teal scrubs, Lessac voice. Each scene shows a real screenshot of the live Finder
   (img/NN-*.png, taken at 1440 x 900 on Dr. Rivero's Mac, the only place the map tiles load), slowly zooming from the
   whole screen (or `a`) to the focus box `b`; `hl` boxes (screenshot pixels) light up when their phrase is spoken.
   Edit SCN when the Finder changes, then rebuild with make.sh. ---------- */
var SW = 1440, SH = 900, PX = 470, PY = 112, PW = 768, PH = 480;
/* title, subtitle, image, start crop a [x,y,w,h] (default whole screen), end crop b, highlights [[phrase, x,y,w,h], ...] */
var SCN = window.SCN || [];
var IMGS = [], nLoaded = 0;
function loadShots() {
  window.shotsReady = SCN.length === 0;
  SCN.forEach(function (s, i) { var im = new Image(); im.onload = im.onerror = function () { nLoaded++; if (nLoaded === SCN.length) window.shotsReady = true; }; im.src = 'img/' + s.img; IMGS[i] = im; });
}
loadShots();
function lerp(a, b, u) { return a + (b - a) * u; }
function crop(s, u) {
  var A = s.a || [0, 0, SW, SH], B = s.b || A, k = ease(u);
  var c = [lerp(A[0], B[0], k), lerp(A[1], B[1], k), lerp(A[2], B[2], k), lerp(A[3], B[3], k)];
  var r = PW / PH;   // keep the panel's aspect
  if (c[2] / c[3] > r) { var nh = c[2] / r; c[1] -= (nh - c[3]) / 2; c[3] = nh; } else { var nw = c[3] * r; c[0] -= (nw - c[2]) / 2; c[2] = nw; }
  c[0] = Math.max(0, Math.min(SW - c[2], c[0])); c[1] = Math.max(0, Math.min(SH - c[3], c[1]));
  return c;
}
function shotScene(i) {
  return function (lt) {
    var s = SCN[i], d = SC.frames / TL.fps, u = Math.min(1, Math.max(0, (lt - .4) / Math.max(1, d - 1.2)));
    // left column
    txt('Kidney Care Finder', 96, 62, 19, TEAL, 800);
    txt((i + 1) + ' / ' + SCN.length, 1184, 62, 17, '#64748b', 600, 'right');
    fade(lt, .15, function () { wrapTxt(s.title, 96, 136, 340, 38, NAVY, 800, 46); });
    fade(lt, .5, function () { x.fillStyle = GOLD; x.fillRect(96, 252, 5, 34); wrapTxt(s.sub, 114, 269, 320, 21, TEAL, 700, 27); });
    // screenshot panel
    box(PX - 2, PY - 2, PW + 4, PH + 4, 18, '#fff', '#d5dde8', 2);
    x.save(); rr(PX, PY, PW, PH, 16); x.clip();
    var im = IMGS[i], c = crop(s, u);
    if (im && im.complete && im.naturalWidth) x.drawImage(im, c[0] * im.naturalWidth / SW, c[1] * im.naturalHeight / SH, c[2] * im.naturalWidth / SW, c[3] * im.naturalHeight / SH, PX, PY, PW, PH);
    else { x.fillStyle = '#e8edf1'; x.fillRect(PX, PY, PW, PH); txt('screenshot pending: ' + s.img, PX + PW / 2, PY + PH / 2, 18, '#64748b', 700, 'center'); }
    (s.hl || []).forEach(function (h) {
      var at = tw(h[0]), sx = PW / c[2];
      hl(lt, at, at + (h[5] || 2.6), PX + (h[1] - c[0]) * sx, PY + (h[2] - c[1]) * sx, h[3] * sx, h[4] * sx, ORANGE);
      if (h[6]) tap(lt, at + .3, PX + (h[1] + h[3] / 2 - c[0]) * sx, PY + (h[2] + h[4] / 2 - c[1]) * sx);
    });
    x.restore();
    txt('Actual Finder screen', PX + PW / 2, PY + PH + 22, 15, '#64748b', 600, 'center');
    // progress
    box(96, 690, 1088, 4, 2, '#e2e8f0'); box(96, 690, 1088 * (i + Math.min(1, lt / d)) / SCN.length, 4, 2, TEAL);
  };
}
function hl(lt, a, b, X, Y, w, h, col) { var u = fadeIn(lt, a, .25) * (1 - fadeIn(lt, b, .3)); if (u <= 0) return;
  x.save(); x.globalAlpha = u; box(X - 4, Y - 4, w + 8, h + 8, 10, 'rgba(234,88,12,.08)', col || ORANGE, 4); x.restore(); }
var scenes = SCN.map(function (s, i) { return shotScene(i); });
