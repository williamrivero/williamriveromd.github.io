function bg(i, T) {
  var g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, ['#fbf3ee', '#f3f7f2', '#eef7f6', '#f8f5ee', '#f4f2fa'][i % 5]); g.addColorStop(1, '#ffffff');
  x.fillStyle = g; x.fillRect(0, 0, W, H);
  // soft produce-colored blobs (tomato, leaf, citrus)
  [['rgba(232,119,95,.07)', .82, .12, 90], ['rgba(124,192,75,.08)', .9, .3, 70], ['rgba(242,180,60,.07)', .7, .06, 60]].forEach(function (b, k) {
    x.fillStyle = b[0]; x.beginPath(); x.arc(W * b[1] + Math.sin(T * .3 + k) * 12, H * b[2] + Math.cos(T * .25 + k) * 8, b[3] * (REEL ? 1.3 : 1), 0, Math.PI * 2); x.fill(); });
  x.fillStyle = 'rgba(31,56,100,.05)'; x.fillRect(0, REEL ? 1215 : 640, W, 80);
}
function chrome(i, lt) {
  if (!REEL) { if (LOGO.complete) { var h = 64, w = h * LOGO.width / LOGO.height; x.drawImage(LOGO, 26, 22, w, h); } return; }
  if (LOGO.complete) { var h2 = 62, w2 = h2 * LOGO.width / LOGO.height; x.drawImage(LOGO, W / 2 - w2 / 2, 18, w2, h2); }
  fade(lt, .1, function () { x.font = '800 26px ' + F; var k = KICK[i], tw3 = Math.min(680, x.measureText(k).width + 40);
    box(W / 2 - tw3 / 2, 96, tw3, 44, 22, i === 0 ? CORAL : TEAL); txt(k, W / 2, 118, 24, '#fff', 800, 'center'); }, .3);
}
window.render = function (frame) {
  x.setTransform(PX, 0, 0, PX, 0, 0);
  var fps = TL.fps, T = frame / fps, i = 0, start = 0;
  while (i < TL.scenes.length - 1 && frame >= start + TL.scenes[i].frames) { start += TL.scenes[i].frames; i++; }
  var sc = TL.scenes[i], lt = (frame - start) / fps; CUR = i;
  bg(i, T); SC = sc; scenes[i](lt, T);
  var d = sc.frames / fps, f = Math.max(0, 1 - lt / .3, 1 - (d - lt) / .3);
  if (f > 0) { x.save(); x.globalAlpha = f; bg(i, T); x.restore(); }
  chrome(i, lt);
  var mode = (i === 0 && lt < 3.5) || (i === TL.scenes.length - 1 && lt > SC.lead + SC.speech - 3) ? 'wave' : 'point';
  if (REEL2) { } else if (REEL) guide(T, mouthOpen(frame), mode, 128, 1262, 0.7); else guide(T, mouthOpen(frame), mode, 210, 640, 1);
  caption(sc, lt);
  if (frame < 12) { x.fillStyle = 'rgba(255,255,255,' + (1 - frame / 12) + ')'; x.fillRect(0, 0, W, H); }
};
</script></body></html>
