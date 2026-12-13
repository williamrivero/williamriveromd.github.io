/* Med Scheduler Reel: vertical 9:16 instructional teaser for Facebook / Instagram Reels (Dec 13 2026), adapted from cibus/reel.js.
   Loaded after anim.js: same scene builders and screens, its own script (reel.txt: hook, steps, ending),
   re-laid out for a 1080x1920 frame (logical 720x1280 at 1.5x). Text stays out of the top ~15% and the bottom ~22%,
   where Reels draws its own name, caption and buttons; the right-hand button column is kept clear of captions. */
W = 720; H = 1280;
PX = 185; PY = 372; PW = 350; PH = 700;
function backdrop(T) {
  var g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#06173a'); g.addColorStop(.55, '#0a2433'); g.addColorStop(1, '#0b3236'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  var gx = 360 + Math.sin(T * .25) * 40, gy = 640 + Math.cos(T * .2) * 30, rg = x.createRadialGradient(gx, gy, 10, gx, gy, 460);
  rg.addColorStop(0, 'rgba(0,140,130,.34)'); rg.addColorStop(1, 'rgba(0,140,130,0)'); x.fillStyle = rg; x.fillRect(0, 0, W, H);
  x.fillStyle = 'rgba(143,211,216,.07)'; for (var i = 0; i < 18; i++) for (var j = 0; j < 32; j++) { x.beginPath(); x.arc(20 + i * 40, 20 + j * 40, 1.3, 0, 6.3); x.fill(); }
}
function brandBar() { var h = 26, w = h * 759.14 / 170; x.drawImage(LOGO, W / 2 - w / 2, 184, w, h); }
function kicker(lt, s) { var a = fadeIn(lt, .15, .4); x.save(); x.globalAlpha = a; txt(s, W / 2, 234 - (1 - a) * 8, 14, LIME, 800, 'center', 3); x.restore(); }
function title(lt, lines) {
  var one = lines.join(' ').replace(/,$/, ''), size = 38; x.font = '800 ' + size + 'px ' + F;
  var ls = x.measureText(one).width <= 640 ? [one] : lines;
  ls.forEach(function (l, i) { var a = ease(fadeIn(lt, .25 + i * .12, .5)); x.save(); x.globalAlpha = a; txt(l, W / 2, 270 + i * 42 + (1 - a) * 14, size, IVORY, 800, 'center'); x.restore(); });
  TITLE_N = ls.length;
}
var TITLE_N = 1;
/* only the chip the voice named last, centred under the title */
function chips(lt, list) {
  var cur = -1; list.forEach(function (q, i) { var at = q[1] ? tw(q[1]) : .8 + i * .4; if (lt >= at) cur = i; }); if (cur < 0) return;
  var q = list[cur], at = q[1] ? tw(q[1]) : .8 + cur * .4, u = back(fadeIn(lt, at, .4)), col = CHIP[q[2] || 'ok'];
  x.font = '700 19px ' + F; var w = Math.min(660, x.measureText(q[0]).width + 52), y = TITLE_N > 1 ? 326 : 300;
  x.save(); x.globalAlpha = Math.min(1, u) * (1 - .9 * LENSUP); x.translate(W / 2, y + 21); x.scale(u, u);
  box(-w / 2, -21, w, 42, 21, col[0], 'rgba(255,255,255,.08)', 1.5);
  x.fillStyle = col[1]; x.beginPath(); x.arc(-w / 2 + 22, 0, 6, 0, 6.3); x.fill(); txt(q[0], -w / 2 + 36, 1, 19, col[1], 700); x.restore();
}
/* the magnified copy pops out above the phone, centred */
function lens(lt, L) {
  var u = back(fadeIn(lt, L.a + .35, .5)) * (1 - fadeIn(lt, L.b, .3)); if (u <= 0) return;
  var m = META[L.name], im = IM[L.name], pad = 6, sw = L.r[2] + 2 * pad, sh = L.r[3] + 2 * pad;
  var k = Math.min(640 / sw, 230 / sh, 2.3), w = sw * k, h = sh * k, cx = W / 2, cy = 300 + h / 2 - Math.min(0, 0);
  var X = cx - w / 2 * u, Y = cy - h / 2 * u, ww = w * u, hh = h * u;
  x.save(); x.globalAlpha = Math.min(1, u);
  x.strokeStyle = 'rgba(245,165,36,.75)'; x.lineWidth = 2; x.setLineDash([5, 5]); x.beginPath(); x.moveTo(X + ww / 2, Y + hh); x.lineTo(L.X + L.w / 2, L.Y - 4); x.stroke(); x.setLineDash([]);
  x.shadowColor = 'rgba(0,0,0,.55)'; x.shadowBlur = 30; x.shadowOffsetY = 12; box(X - 6, Y - 6, ww + 12, hh + 12, 14, '#0f1a2b'); x.shadowColor = 'transparent';
  x.save(); rr(X, Y, ww, hh, 10); x.clip();
  var s3 = im.width / m.w; x.drawImage(im, (L.r[0] - pad) * s3, (L.r[1] - pad) * s3, sw * s3, sh * s3, X, Y, ww, hh); x.restore();
  box(X - 6, Y - 6, ww + 12, hh + 12, 14, null, AMBER, 3);
  x.restore();
}
function caption(sc, lt) {
  var s = (sc.text.replace(/(\d)\.(\d)/g, '$1․$2').match(/[^.!?]+[.!?]+/g) || [sc.text]).map(function (q) { return q.replace(/․/g, '.').trim(); });
  var L = s.reduce(function (a, b) { return a + b.length; }, 0), u = (lt - sc.lead) / sc.speech, acc = 0, cur = s[s.length - 1];
  for (var i = 0; i < s.length; i++) { acc += s[i].length / L; if (u < acc) { cur = s[i]; break; } }
  if (lt < sc.lead * .5) return;
  var size = 23, maxW = 540; x.font = '600 ' + size + 'px ' + F;
  var words = cur.split(' '), lines = [], line = '';
  words.forEach(function (wd) { var t = line ? line + ' ' + wd : wd; if (x.measureText(t).width > maxW && line) { lines.push(line); line = wd; } else line = t; }); if (line) lines.push(line);
  var w = Math.max.apply(null, lines.map(function (l) { return x.measureText(l).width; })) + 36, hh = lines.length * 31 + 14, top = 1000;
  box(W / 2 - w / 2, top, w, hh, 12, 'rgba(4,12,26,.82)');
  lines.forEach(function (l, j) { txt(l, W / 2, top + 22 + j * 31, size, '#fff', 600, 'center'); });
}
function wrapC(s, Y, maxW, size, color, weight, lh) { x.font = (weight || 600) + ' ' + size + 'px ' + F; var words = s.split(' '), line = '', yy = Y;
  for (var i = 0; i < words.length; i++) { var t = line ? line + ' ' + words[i] : words[i]; if (x.measureText(t).width > maxW && line) { txt(line, W / 2, yy, size, color, weight, 'center'); line = words[i]; yy += lh; } else line = t; }
  if (line) txt(line, W / 2, yy, size, color, weight, 'center'); return yy; }
/* the paper flies to the drop zone from above the phone */
var _paperFly = paperFly; paperFly = function (lt, at, tx, ty) {
  var u = ease(fadeIn(lt, at, 1.1)); if (lt < at - .6) return; var a = fadeIn(lt, at - .6, .4) * (1 - fadeIn(lt, at + 1.0, .3)); if (a <= 0) return;
  var w0 = 230, h0 = w0 * PAPER.height / PAPER.width, X0 = W / 2, Y0 = 300 + h0 / 2, s = 1 - .7 * u;
  var cx = X0 + (tx - X0) * u, cy = Y0 + (ty - Y0) * u;
  x.save(); x.globalAlpha = a; x.translate(cx, cy); x.rotate((-5 + 8 * u) * Math.PI / 180); x.scale(s, s);
  x.shadowColor = 'rgba(0,0,0,.45)'; x.shadowBlur = 24; x.shadowOffsetY = 10; x.drawImage(PAPER, -w0 / 2, -h0 / 2, w0, h0); x.restore(); };
function hookV(lt, T) {
  phoneBody(); shotView('hero', lt, { cues: [], from: 0 }); notch();
  var b = fadeIn(lt, .1, .4); x.save(); x.globalAlpha = b; txt('Six medicines.', W / 2, 190, 32, IVORY, 800, 'center'); x.restore();
  var b2 = fadeIn(lt, tw('dialysis three'), .4); x.save(); x.globalAlpha = b2; txt('Dialysis three times a week.', W / 2, 232, 28, LIME, 700, 'center'); x.restore();
  var c = fadeIn(lt, tw('one clear'), .4); x.save(); x.globalAlpha = c; txt('One clear timetable', W / 2, 290, 26, IVORY, 700, 'center'); x.restore();
  var d = back(fadeIn(lt, tw('phone alarms'), .45)); if (d > 0) { x.save(); x.globalAlpha = Math.min(1, d); x.translate(W / 2, 336); x.scale(d, d);
    x.font = '700 22px ' + F; var w = x.measureText('+ phone alarms').width + 44; box(-w / 2, -22, w, 44, 22, '#0f3d40', 'rgba(255,255,255,.1)', 1.5); txt('+ phone alarms', 0, 1, 22, LIME, 700, 'center'); x.restore(); }
  banner(lt, tw('phone alarms') + .3, 'Medicine time (3)', 'Open the event for the names', '12:00 PM', 4);
}
function endrV(lt, T) {
  var a = ease(fadeIn(lt, .2, .7)); x.save(); x.globalAlpha = a;
  var lw = 480, lh = lw * 170 / 759.14; x.drawImage(LOGO, W / 2 - lw / 2, 290 - (1 - a) * 20, lw, lh); x.restore();
  iconPop(lt, W / 2 - 190, 520, 42, .6); brandTitle(lt, W / 2 - 132, 508, 44, .8);
  var d = fadeIn(lt, tw('Renal Care'), .5); x.save(); x.globalAlpha = d;
  txt('Free · renalcarematters.com', W / 2, 660, 32, IVORY, 800, 'center');
  txt('Drug Index (Dosis)  ›  Med Scheduler', W / 2, 704, 21, MUTE, 600, 'center'); x.restore();
  var e = fadeIn(lt, tw('Always'), .5); x.save(); x.globalAlpha = e; wrapC('Sample prescription is fictional. Review every schedule before you give it to a patient.', 780, 560, 19, MUTE, 500, 28); x.restore();
}
/* the banner is drawn inside the phone frame: keep it, but no left-column title text overlaps in 9:16 */
SCN.hook = hookV; SCN.endr = endrV;
