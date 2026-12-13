/* Vertical 9:16 cut for Facebook / Instagram Reels (Dec 13 2026). Loaded after anim.js: same scenes, voice and screens,
   re-laid out for a 1080x1920 frame (logical 720x1280 at 1.5x). Text stays out of the top ~15% and the bottom ~22%,
   where Reels draws its own name, caption and buttons; the right-hand button column is kept clear of captions. */
W = 720; H = 1280;
PX = 185; PY = 372; PW = 350; PH = 700;
function backdrop(T) {
  var g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#06173a'); g.addColorStop(.55, '#0a2433'); g.addColorStop(1, '#0d2b1f'); x.fillStyle = g; x.fillRect(0, 0, W, H);
  var gx = 360 + Math.sin(T * .25) * 40, gy = 640 + Math.cos(T * .2) * 30, rg = x.createRadialGradient(gx, gy, 10, gx, gy, 460);
  rg.addColorStop(0, 'rgba(62,123,53,.38)'); rg.addColorStop(1, 'rgba(62,123,53,0)'); x.fillStyle = rg; x.fillRect(0, 0, W, H);
  x.fillStyle = 'rgba(158,214,143,.07)'; for (var i = 0; i < 18; i++) for (var j = 0; j < 32; j++) { x.beginPath(); x.arc(20 + i * 40, 20 + j * 40, 1.3, 0, 6.3); x.fill(); }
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
function openingV(lt, T) {
  phoneBody(); shotView('hero', lt, { cues: [], from: 0 }); notch();
  var b = fadeIn(lt, .1, .5); x.save(); x.globalAlpha = b; txt('Is this food safe for the kidneys?', W / 2, 196, 28, IVORY, 700, 'center'); x.restore();
  var u = back(fadeIn(lt, .2, .6)); x.save(); x.globalAlpha = Math.min(1, u); x.translate(196, 285); x.scale(u, u);
  x.shadowColor = 'rgba(0,0,0,.5)'; x.shadowBlur = 30; rr(-46, -46, 92, 92, 22); x.clip(); x.drawImage(ICON, -46, -46, 92, 92); x.restore();
  var a = ease(fadeIn(lt, tw('Meet Cibus') - .1, .5)); x.save(); x.globalAlpha = a; txt('Cibus', 262 + (1 - a) * 16, 270, 56, IVORY, 800); txt('Food Label Scanner', 265 + (1 - a) * 16, 314, 23, LIME, 700); x.restore();
}
function endingV(lt, T) {
  var a = ease(fadeIn(lt, .2, .7)); x.save(); x.globalAlpha = a;
  var lw = 480, lh = lw * 170 / 759.14; x.drawImage(LOGO, W / 2 - lw / 2, 300 - (1 - a) * 20, lw, lh); x.restore();
  var u = back(fadeIn(lt, .7, .6)); x.save(); x.globalAlpha = Math.min(1, u); x.translate(W / 2 - 150, 520); x.scale(u, u); rr(-42, -42, 84, 84, 20); x.clip(); x.drawImage(ICON, -42, -42, 84, 84); x.restore();
  var b = fadeIn(lt, .9, .5); x.save(); x.globalAlpha = b; txt('Cibus', W / 2 - 92, 504, 44, IVORY, 800); txt('Food Label Scanner', W / 2 - 90, 546, 21, LIME, 700); x.restore();
  var d = fadeIn(lt, tw('Find it'), .5); x.save(); x.globalAlpha = d;
  txt('renalcarematters.com', W / 2, 650, 36, IVORY, 800, 'center');
  txt('App Hub  ·  Food Label Scanner', W / 2, 696, 21, MUTE, 600, 'center'); x.restore();
  var e = fadeIn(lt, .5, .5); x.save(); x.globalAlpha = e; wrapC('Education to support, not replace, the nephrologist and renal dietitian.', 770, 560, 19, MUTE, 500, 28); x.restore();
}
scenes[0] = openingV; scenes[scenes.length - 1] = endingV;
