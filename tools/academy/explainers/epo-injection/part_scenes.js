/* ---------- "How to inject your EPO at home" (Dec 1 2026, Dr. Rivero). Female guide, Lessac voice.
   Every step follows downloads/wgmr-epo-home-injection.html and the labels it cites. Generic devices only; no dose,
   no blood pressure number (the patient's own number comes from the team). ---------- */
var scenes = [

/* 1 · welcome */
function (lt, T) {
  var X = 440, Y = 96;
  fade(lt, .3, function () { box(X, Y, 780, 330, 24, '#fff', LINE, 2);
    tag(X + 30, Y + 30, 'MEDICINES AT HOME', '#fff', ROSE, 13);
    txt('How to inject your EPO', X + 30, Y + 110, 42, NAVY, 800);
    txt('at home', X + 30, Y + 158, 42, TEAL, 800);
    wrapTxt('EPO helps your body make red blood cells.', X + 30, Y + 212, 420, 19, SLATE, 650, 26);
    wrapTxt('Your doctor sets the dose and how often.', X + 30, Y + 266, 420, 19, SLATE, 650, 26); });
  popIn(lt, 1, 1060, 300, function () { syringe(930, 330, -0.35, .8, 0, 0, true); });
  fade(lt, tw('red blood cells'), function () { for (var k = 0; k < 6; k++) { x.fillStyle = '#dc2626'; x.beginPath(); x.ellipse(960 + (k % 3) * 60, 400 + Math.floor(k / 3) * 36 + Math.sin(T * 2 + k) * 4, 22, 14, 0, 0, Math.PI * 2); x.fill(); x.fillStyle = '#ef4444'; x.beginPath(); x.ellipse(960 + (k % 3) * 60, 400 + Math.floor(k / 3) * 36 + Math.sin(T * 2 + k) * 4, 10, 6, 0, 0, Math.PI * 2); x.fill(); } });
  hl(lt, tw('Your doctor sets'), 99, X + 24, Y + 252, 420, 28, TEAL);
},

/* 2 · which ESA, leaflet, iron */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 440, 0, 'Know which medicine you have');
  [['Epoetin alfa', TEAL], ['Epoetin beta', SKY], ['Methoxy polyethylene glycol-epoetin beta', PURPLE]].forEach(function (m, i) {
    fade(lt, tw(m[0].split(' ')[0] === 'Methoxy' ? 'the long-acting' : (i ? 'epoetin beta' : 'epoetin alfa')), function () {
      box(X + 30, Y + 80 + i * 62, 600, 48, 12, '#f8fafc', m[1], 2); txt(m[0], X + 50, Y + 104 + i * 62, 18, m[1], 800);
      if (i === 2) tag(X + 640, Y + 90 + i * 62, 'long-acting', '#fff', PURPLE, 12); }); });
  fade(lt, tw('leaflet'), function () { box(X + 30, Y + 280, 230, 130, 10, '#fff', '#94a3b8', 2); txt('LEAFLET', X + 50, Y + 304, 14, NAVY, 800); bars(X + 50, Y + 326, 190, 5, '#cbd5e1'); tag(X + 280, Y + 300, 'Follow it', '#fff', TEAL, 15); });
  fade(lt, tw('enough iron'), function () { box(X + 440, Y + 280, 310, 130, 14, '#fff7ed', '#c2410c', 2); txt('Fe', X + 500, Y + 345, 46, '#c2410c', 800, 'center');
    wrapTxt('Iron is checked before and during treatment', X + 560, Y + 330, 180, 15, NAVY, 700, 20); });
},

/* 3 · how it is given */
function (lt) {
  var X = 440, Y = 90;
  fade(lt, .2, function () { box(X, Y, 370, 400, 20, '#fff', LINE, 2); tag(X + 24, Y + 24, 'USUALLY: UNDER THE SKIN', '#fff', TEAL, 13);
    syringe(X + 140, Y + 150, -0.8, .55, 0, 0, false);
    ['At home or at the clinic', 'On dialysis or not'].forEach(function (t, i) {
      fade(lt, tw(['at home', 'If you are'][i]), function () { box(X + 24, Y + 230 + i * 74, 320, 56, 12, '#f0fdfa', TEAL, 2); check(X + 52, Y + 258 + i * 74, 1.1, TEAL); txt(t, X + 76, Y + 258 + i * 74, 17, NAVY, 700); }); }); });
  fade(lt, tw('If you are'), function () { box(X + 410, Y, 370, 400, 20, '#fff', LINE, 2); tag(X + 434, Y + 24, 'OPTION ON HEMODIALYSIS', '#fff', NAVY, 13);
    box(X + 470, Y + 100, 120, 180, 14, '#e2e8f0', '#64748b', 2); box(X + 490, Y + 120, 80, 50, 6, '#0f172a'); txt('HD', X + 530, Y + 146, 18, '#5ee08a', 800, 'center');
    x.strokeStyle = RED; x.lineWidth = 5; x.beginPath(); x.moveTo(X + 590, Y + 200); x.quadraticCurveTo(X + 670, Y + 200, X + 710, Y + 250); x.stroke();
    syringe(X + 650, Y + 205, -1.2, .45, 0, 0, false);
    wrapTxt('The unit may give it into the dialysis line (IV).', X + 434, Y + 320, 320, 17, NAVY, 700, 23); });
  fade(lt, tw('Your team decides'), function () { tag(X + 300, Y + 420, 'Your team decides', '#fff', ROSE, 16); });
},

/* 4 · blood pressure first */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 0, 'Before every dose: blood pressure', RED);
  fade(lt, .5, function () { bpMon(X + 40, Y + 90, '— / —'); });
  fade(lt, tw('write it down'), function () { logSheet(X + 300, Y + 90, 440, ['Date', 'BP before', 'Site']); txt('✓', X + 470, Y + 155, 22, GREEN, 800); });
  fade(lt, tw('If it is above'), function () { box(X + 40, Y + 300, 700, 120, 14, '#fef2f2', RED, 2);
    txt('Do not inject. Call your team if:', X + 64, Y + 330, 18, RED, 800);
    var items = ['BP above your team’s number', 'severe headache', 'chest pain', 'new weakness'];
    var cx = X + 64; items.forEach(function (s, i) { fade(lt, tw(['above the number', 'severe headache', 'chest pain', 'new weakness'][i]), function () { tag(cx, Y + 360, s, RED, '#fff', 14); }); x.font = '800 14px ' + F; cx += x.measureText(s).width + 32; }); });
},

/* 5 · wash, check */
function (lt, T) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 1, 'Get ready');
  fade(lt, .3, function () { hands(X + 140, Y + 230, T); txt('Soap and water', X + 140, Y + 360, 16, NAVY, 700, 'center'); });
  fade(lt, tw('Check the box'), function () { carton(X + 300, Y + 90, 200, 120); syringe(X + 520, Y + 160, 0, .7, 0, 0, true);
    var c = [['Right medicine and strength', 'right medicine'], ['Not expired', 'not expired'], ['Clear and colorless', 'clear and colorless']];
    c.forEach(function (r, i) { rule(X + 300, Y + 250 + i * 40, r[0], true, lt, tw(r[1]), 420); }); });
  fade(lt, tw('Never use'), function () { rule(X + 300, Y + 380, 'Never use if it was frozen or shaken', false, lt, tw('Never use'), 440); });
},

/* 6 · do not warm it */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 2, 'Do not warm it', RED);
  fade(lt, .3, function () { fridge(X + 60, Y + 100, 1.0); x.save(); x.strokeStyle = TEAL; x.fillStyle = TEAL; x.lineWidth = 5; x.lineCap = 'round'; x.beginPath(); x.moveTo(X + 240, Y + 190); x.lineTo(X + 395, Y + 190); x.stroke(); x.beginPath(); x.moveTo(X + 410, Y + 190); x.lineTo(X + 392, Y + 179); x.lineTo(X + 392, Y + 201); x.closePath(); x.fill(); x.restore();
    txt('Use it soon after taking it out', X + 580, Y + 160, 18, NAVY, 800, 'center'); txt('Warming can weaken the medicine', X + 580, Y + 192, 15, RED, 700, 'center'); });
  fade(lt, tw('unless'), function () { box(X + 430, Y + 230, 300, 90, 10, '#fff', '#94a3b8', 2); txt('LEAFLET', X + 450, Y + 254, 14, NAVY, 800); bars(X + 450, Y + 274, 140, 3, '#cbd5e1');
    wrapTxt('Follow your brand if it says otherwise', X + 600, Y + 262, 120, 13, TEAL, 800, 17); });
  fade(lt, tw('Never use'), function () { box(X + 40, Y + 360, 700, 70, 14, '#fef2f2', RED, 2);
    rule(X + 60, Y + 395, 'No microwave', false, lt, tw('microwave'), 260); rule(X + 360, Y + 395, 'No hot water', false, lt, tw('hot water'), 260); });
},

/* 7 · sites */
function (lt) {
  var X = 440, Y = 70;
  box(X, Y, 780, 470, 20, '#fff', LINE, 2);
  txt('Where to inject', X + 28, Y + 40, 22, NAVY, 800);
  bodyFront(X + 200, Y + 262, .8, ['abd', 'thigh', 'arm', 'butt'], lt, [tw('the abdomen'), tw('middle thighs'), tw('outer upper arms'), tw('buttocks')]);
  var L = [['Abdomen: not within 5 cm of the navel', TEAL, 'the abdomen'], ['Front of the middle thighs', '#7c3aed', 'middle thighs'], ['Outer upper arms', '#c2410c', 'outer upper arms'], ['Upper outer buttocks', '#0e7490', 'buttocks']];
  L.forEach(function (l, i) { fade(lt, tw(l[2]), function () { x.fillStyle = l[1]; x.beginPath(); x.arc(X + 400, Y + 90 + i * 44, 9, 0, Math.PI * 2); x.fill(); txt(l[0], X + 420, Y + 91 + i * 44, 16, NAVY, 700); }); });
  fade(lt, tw('new spot'), function () { box(X + 390, Y + 280, 360, 64, 12, '#f0fdfa', TEAL, 2); txt('A new spot each time,', X + 410, Y + 302, 16, NAVY, 800); txt('at least 2.5 cm from the last', X + 410, Y + 326, 16, TEAL, 800); });
  fade(lt, tw('Avoid'), function () { box(X + 390, Y + 360, 360, 80, 12, '#fef2f2', RED, 2); txt('Avoid skin that is', X + 410, Y + 384, 15, RED, 800); txt('tender, red, bruised, hard or scarred', X + 410, Y + 412, 15, NAVY, 700); });
},

/* 8 · clean, pinch, insert */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 3, 'Clean, pinch, insert');
  fade(lt, .3, function () { box(X + 40, Y + 90, 180, 110, 12, '#f8fafc', '#94a3b8', 2); box(X + 70, Y + 115, 120, 60, 8, '#fff', '#cbd5e1', 2); txt('alcohol swab', X + 130, Y + 145, 14, SLATE, 700, 'center'); txt('let it dry', X + 130, Y + 225, 16, TEAL, 800, 'center'); });
  var u = ease((lt - tw('dart-like')) / .5), pinch = lt > tw('Pinch');
  skinX(X + 260, Y + 190, 460, lt > tw('forty-five') ? 45 : 90, u, pinch);
  fade(lt, tw('Pinch'), function () { tag(X + 260, Y + 90, 'Pinch a fold', '#fff', TEAL, 14); });
  fade(lt, tw('straight in'), function () { tag(X + 420, Y + 90, '90°  straight in', '#fff', NAVY, 14); });
  fade(lt, tw('forty-five'), function () { tag(X + 590, Y + 90, '45° if your leaflet allows', NAVY, '#e0e7ff', 13); });
},

/* 9 · push, guard, cotton */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 4, 'Push slowly, all the way');
  var p = ease((lt - tw('Push')) / 3), g = ease((lt - tw('needle guard')) / .6);
  syringe(X + 120, Y + 190, 0, 1.25, p, g, false);
  fade(lt, tw('needle guard'), function () { tag(X + 60, Y + 260, 'The guard covers the needle after the full dose', '#fff', TEAL, 14); });
  fade(lt, tw('cotton ball'), function () { x.fillStyle = '#fff'; x.strokeStyle = '#cbd5e1'; x.lineWidth = 2; x.beginPath(); x.arc(X + 180, Y + 370, 34, 0, Math.PI * 2); x.fill(); x.stroke(); txt('Press a few seconds', X + 240, Y + 370, 17, NAVY, 700); });
  fade(lt, tw('Do not rub'), function () { rule(X + 470, Y + 370, 'Do not rub', false, lt, tw('Do not rub'), 220); });
},

/* 10 · sharps */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 5, 'Straight into a sharps container');
  sharps(X + 200, Y + 240, 1.2);
  var u = ease((lt - .6) / 1); fade(lt, .6, function () { syringe(X + 200, Y + 190 + 30 * u, -Math.PI / 2, .38, 1, 1, false); });
  fade(lt, tw('hard plastic'), function () { wrapTxt('A hard plastic bottle with a screw cap, labeled SHARPS', X + 360, Y + 150, 380, 18, NAVY, 700, 26); });
  [['Never recap', 'recap'], ['Never reuse', 'reuse'], ['Never share', 'share a syringe']].forEach(function (r, i) { rule(X + 360, Y + 270 + i * 44, r[0], false, lt, tw(r[1]), 300); });
},

/* 11 · cold storage, the whole way */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 0, 'Keep it cold the whole way', SKY);
  /* cooler bag on the way home or when travelling */
  fade(lt, tw('From the pharmacy'), function () {
    box(X + 40, Y + 120, 330, 170, 18, '#e0f2fe', SKY, 3); box(X + 40, Y + 120, 330, 34, 18, SKY); txt('COOLER BAG', X + 205, Y + 138, 15, '#fff', 800, 'center');
    carton(X + 70, Y + 180, 140, 80);
    box(X + 250, Y + 180, 90, 80, 10, '#bae6fd', '#0284c7', 2.5); txt('cold', X + 295, Y + 212, 15, '#075985', 800, 'center'); txt('pack', X + 295, Y + 232, 15, '#075985', 800, 'center');
    x.save(); x.setLineDash([6, 6]); x.strokeStyle = '#0284c7'; x.lineWidth = 2; x.beginPath(); x.moveTo(X + 230, Y + 172); x.lineTo(X + 230, Y + 268); x.stroke(); x.restore(); });
  fade(lt, tw('not touching'), function () { txt('Not touching the ice', X + 205, Y + 312, 16, NAVY, 800, 'center'); });
  /* at home: fridge 2–8 °C */
  fade(lt, tw('At home'), function () { fridge(X + 420, Y + 90, .95); carton(X + 437, Y + 185, 92, 52);
    x.save(); x.strokeStyle = RED; x.lineWidth = 3; x.setLineDash([5, 5]); rr(X + 425, Y + 95, 132, 66, 12); x.stroke(); x.restore(); txt('freezer', X + 491, Y + 128, 14, RED, 800, 'center'); });
  fade(lt, tw('two to eight'), function () { thermo(X + 590, Y + 110, '2–8 °C'); txt('Middle shelf,', X + 665, Y + 200, 16, NAVY, 800, 'center'); txt('in its carton', X + 665, Y + 222, 16, NAVY, 800, 'center'); });
  fade(lt, tw('back wall'), function () { txt('Away from the freezer', X + 665, Y + 256, 14, RED, 700, 'center'); txt('and the back wall', X + 665, Y + 276, 14, RED, 700, 'center'); });
  fade(lt, tw('Never freeze'), function () { box(X + 40, Y + 350, 700, 70, 14, '#fef2f2', RED, 2); });
  rule(X + 60, Y + 385, 'Never freeze it', false, lt, tw('Never freeze'), 300);
  rule(X + 380, Y + 385, 'Never leave it in a parked car', false, lt, tw('parked car'), 340);
},

/* 12 · emergencies, log, thanks */
function (lt) {
  var X = 440, Y = 70;
  fade(lt, .2, function () { box(X, Y, 780, 250, 20, '#fff', RED, 2.5); erSign(X + 24, Y + 24);
    var L = ['seizure', 'chest pain', 'trouble breathing', 'weakness on one side', 'a painful, swollen leg'], cx = X + 24, cy = Y + 120;
    L.forEach(function (s, i) { x.font = '800 15px ' + F; var w = x.measureText(s).width + 26; if (cx + w > X + 760) { cx = X + 24; cy += 46; }
      (function (cx2, cy2) { fade(lt, tw(s.replace('a ', '')), function () { tag(cx2, cy2, s, RED, '#fef2f2', 15); }); })(cx, cy); cx += w + 10; }); });
  fade(lt, tw('Log every dose'), function () { logSheet(X, Y + 280, 520, ['Date', 'BP before', 'Dose given', 'Site']); });
  fade(lt, tw('Thank you'), function () { txt('renalcarematters.com', X + 650, Y + 370, 18, TEAL, 800, 'center'); });
},
];
