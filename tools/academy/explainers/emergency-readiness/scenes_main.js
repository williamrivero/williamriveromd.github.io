/* person with a label under it */
function roleCard(X, Y, w, h, col, title, sub, kind, T) {
  box(X, Y, w, h, 18, '#fff', '#dfe6f0', 2); box(X, Y, w, 7, 4, col);
  x.beginPath(); x.arc(X + w / 2, Y + 66, 34, 0, Math.PI * 2); x.fillStyle = col; x.globalAlpha *= 1; x.fill();
  if (kind === 'hands') { x.save(); x.strokeStyle = '#fff'; x.lineWidth = 5; x.lineCap = 'round'; x.beginPath(); x.moveTo(X + w / 2 - 16, Y + 56); x.lineTo(X + w / 2 + 16, Y + 56); x.moveTo(X + w / 2 - 12, Y + 68); x.lineTo(X + w / 2 + 12, Y + 68); x.moveTo(X + w / 2, Y + 44); x.lineTo(X + w / 2, Y + 86); x.stroke(); x.restore(); }
  else if (kind === 'bolt') { x.save(); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(X + w / 2 + 4, Y + 42); x.lineTo(X + w / 2 - 14, Y + 70); x.lineTo(X + w / 2, Y + 70); x.lineTo(X + w / 2 - 6, Y + 92); x.lineTo(X + w / 2 + 14, Y + 60); x.lineTo(X + w / 2, Y + 60); x.closePath(); x.fill(); x.restore(); }
  else if (kind === 'drop') { x.save(); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(X + w / 2, Y + 42); x.bezierCurveTo(X + w / 2 + 22, Y + 66, X + w / 2 + 16, Y + 90, X + w / 2, Y + 90); x.bezierCurveTo(X + w / 2 - 16, Y + 90, X + w / 2 - 22, Y + 66, X + w / 2, Y + 42); x.fill(); x.restore(); }
  else if (kind === 'lead') { x.save(); x.fillStyle = '#fff'; x.beginPath(); x.arc(X + w / 2, Y + 56, 9, 0, Math.PI * 2); x.fill(); rr(X + w / 2 - 16, Y + 68, 32, 20, 9); x.fill(); x.restore(); }
  txt(title, X + w / 2, Y + 128, 17, INK, 800, 'center'); txt(sub, X + w / 2, Y + 152, 14, GRAY, 700, 'center');
}
function ecgLine(X, Y, w, T, col, amp) { x.save(); x.strokeStyle = col; x.lineWidth = 3; x.lineJoin = 'round'; x.beginPath();
  for (var px = 0; px <= w; px += 2) { var t = (px / w) * 3 + T * 0.6, y = Y - ecgAt('s', t, 72) * (amp || 30); if (px) x.lineTo(X + px, y); else x.moveTo(X + px, y); } x.stroke(); x.restore(); }

var scenes = [
  /* 0 · welcome */
  function title(lt, T) {
    var a = pop(fadeIn(lt, .2, .7)); x.save(); x.globalAlpha = Math.min(1, a); x.translate(0, (1 - a) * 30);
    box(R + 10, 62, 560, 52, 26, 'rgba(185,28,28,.10)'); txt('RENAL CARE ACADEMY  ·  EMERGENCY READINESS', R + 36, 88, 17, RED, 800);
    txt('Emergency', R + 30, 176, 78, NAVY, 800); x.font = 'italic 800 78px ' + F; x.fillStyle = RED; x.textAlign = 'left'; x.textBaseline = 'middle'; x.fillText('Readiness', R + 30, 256);
    txt('Act  ·  Learn  ·  Practice', R + 34, 324, 28, GOLD, 800); x.restore();
    fade(lt, 1.4, function () { ecgLine(R + 30, 420, 820, T, RED, 34); });
    [['typhoon', SKY, 'Typhoon'], ['quake', AMBER, 'Earthquake'], ['fire', RED, 'Fire'], ['clock', NAVY, 'Code at the chair']].forEach(function (h, i) {
      popIn(lt, 2.2 + i * .45, R + 120 + i * 210, 520, function () { var cx = R + 120 + i * 210; x.beginPath(); x.arc(cx, 510, 40, 0, Math.PI * 2); x.fillStyle = '#fff'; x.fill(); x.strokeStyle = h[1]; x.lineWidth = 3; x.stroke();
        hz(h[0], cx, 510, .85, h[1], T); txt(h[2], cx, 572, 15, h[1], 800, 'center'); }); });
  },
  /* 1 · every role */
  function roles(lt, T) {
    txt('Emergencies cut across every role', R + 20, 92, 34, NAVY, 800);
    var rs = [['A nurse assistant', 'Nurse assistant', 'Starts compressions', 'hands', TEAL], ['a technician', 'Technician', 'Brings the defibrillator', 'bolt', AMBER],
              ['the circuit nurse', 'Circuit nurse', 'Manages the machine', 'drop', SKY], ['the physician-on-duty', 'Physician-on-duty', 'Leads', 'lead', NAVY]];
    var tb = tw('beside the role tracks');
    var up = ease(fadeIn(lt, tb - .2, .6));
    rs.forEach(function (r, i) { popIn(lt, tw(r[0]), R + 120 + i * 210, 220, function () { roleCard(R + 20 + i * 210, 130 - up * 20, 196, 170, r[4], r[1], r[2], r[3], T); }); });
    // the tracks with Emergency Readiness beside them
    fade(lt, tb, function () {
      ['Nurses', 'Physicians', 'Technicians', 'Ancillary', 'Admin', 'Patients'].forEach(function (t, i) { var X = R + 20 + i * 140; box(X, 340, 128, 46, 12, '#fff', '#cbd5e1', 1.5); txt(t, X + 64, 363, 15, NAVY, 800, 'center'); });
      txt('Role tracks', R + 20, 324, 14, GRAY, 800);
    });
    popIn(lt, tb + .9, R + 440, 440, function () { box(R + 20, 404, 828, 62, 16, RED); ic('ecg', R + 60, 435, .7, '#fff'); txt('Emergency Readiness · open to everyone', R + 96, 435, 22, '#fff', 800); });
  },
  /* 2 · act, learn, practice + the four tiles */
  function steps(lt, T) {
    var st = [['act', 'Act', RED, 'bolt'], ['learn', 'Learn', NAVY, 'book'], ['practice', 'Practice', TEAL, 'clock']];
    st.forEach(function (s, i) { popIn(lt, tw(s[0] === 'act' ? 'act,' : s[0]), R + 150 + i * 280, 170, function () { var cx = R + 150 + i * 280;
      x.beginPath(); x.arc(cx, 160, 62, 0, Math.PI * 2); x.fillStyle = s[2]; x.fill();
      if (s[3] === 'bolt') { x.save(); x.fillStyle = '#fff'; x.beginPath(); x.moveTo(cx + 6, 120); x.lineTo(cx - 20, 166); x.lineTo(cx, 166); x.lineTo(cx - 8, 202); x.lineTo(cx + 22, 150); x.lineTo(cx + 2, 150); x.closePath(); x.fill(); x.restore(); }
      else ic(s[3] === 'book' ? 'book' : 'clock', cx, 160, 1.15, '#fff');
      txt(s[1], cx, 252, 26, s[2], 800, 'center');
      if (i < 2) { x.save(); x.strokeStyle = '#cbd5e1'; x.lineWidth = 4; x.beginPath(); x.moveTo(cx + 80, 160); x.lineTo(cx + 196, 160); x.stroke(); x.beginPath(); x.moveTo(cx + 196, 160); x.lineTo(cx + 184, 150); x.moveTo(cx + 196, 160); x.lineTo(cx + 184, 170); x.stroke(); x.restore(); } }); });
    var tt = tw('The four tiles');
    fade(lt, tt - .2, function () { box(R + 10, 300, 850, 250, 16, 'rgba(251,228,225,.6)', '#f3c9c2', 2); txt('Emergency Readiness', R + 34, 334, 20, NAVY, 800);
      [['Emergency quick cards', '19 cards', RED, 'quick cards'], ['Resuscitation Lab', '13 modules', NAVY, 'the two courses'], ['Disaster Preparedness', '12 modules', AMBER, 'the two courses'], ['Practice labs', 'Megacode and drills', TEAL, 'practice labs']].forEach(function (t, i) {
        var X = R + 30 + i * 206, on2 = on(lt, tw(t[3]) + (i === 2 ? .3 : 0));
        box(X, 370, 194, 150, 14, '#fff', on2 ? t[2] : '#e2e8f0', on2 ? 3 : 1.5); box(X + 16, 388, 36, 36, 9, t[2]);
        wrapTxt(t[0], X + 16, 448, 170, 16, INK, 800, 20); txt(t[1], X + 16, 498, 13, GRAY, 700);
        if (on2) tap(lt, tw(t[3]) + (i === 2 ? .3 : 0), X + 160, 400); }); });
  },
  /* 3 · a quick card */
  function card(lt, T) {
    var tc = tw('Each card');
    var ev = [['a code on dialysis', 'Code on dialysis', RED], ['a blood leak', 'Blood leak alarm', RED], ['low blood pressure', 'Low blood pressure', AMBER], ['a power failure', 'Power failure', NAVY], ['an earthquake', 'Earthquake', AMBER], ['a fire', 'Fire', RED], ['and more', '+ 13 more', GRAY]];
    txt('Emergency Quick Cards', R + 20, 88, 30, NAVY, 800);
    ev.forEach(function (e, i) { popIn(lt, tw(e[0]), R + 90, 140 + i * 56, function () { var Y = 120 + i * 56; box(R + 20, Y, 250, 44, 12, i === 2 && on(lt, tc - .4) ? '#fff7ed' : '#fff', i === 2 && on(lt, tc - .4) ? AMBER : '#e2e8f0', i === 2 && on(lt, tc - .4) ? 2.5 : 1.5); box(R + 34, Y + 14, 16, 16, 4, e[2]); txt(e[1], R + 62, Y + 22, 15, INK, 800); }); });
    fade(lt, tc - .4, function () { var X = R + 300, Y = 110; box(X, Y, 550, 440, 16, '#fff', '#e2e8f0', 2);
      x.save(); rr(X, Y, 550, 440, 16); x.clip(); x.fillStyle = AMBER; x.fillRect(X, Y, 550, 62); x.restore();
      txt('3 · SEVERE LOW BLOOD PRESSURE OR COLLAPSE', X + 22, Y + 32, 16, '#fff', 800);
      txt('Recognize: pressure falls, with yawning, cramps or dizziness', X + 22, Y + 90, 13.5, GRAY, 700);
      [['Chair nurse', TEAL, 'Lay the chair flat, legs raised.'], ['Chair nurse', TEAL, 'Stop ultrafiltration (UF).'], ['Second nurse', SKY, 'Check pulse, pressure, oxygen and alertness.']].forEach(function (s, i) {
        var yy = Y + 120 + i * 64, on2 = on(lt, tw('who does what') + i * .5); x.save(); x.globalAlpha = on2 ? 1 : .25;
        box(X + 22, yy + 4, 30, 30, 15, s[1]); txt(String(i + 1), X + 37, yy + 19, 14, '#fff', 800, 'center');
        chip(X + 64, yy, s[0], 'rgba(31,56,100,.08)', s[1], 12, 26); txt(s[2], X + 64, yy + 42, 15, INK, 700); x.restore(); });
      fade(lt, tw('in order'), function () { txt('+ 3 more steps', X + 64, Y + 322, 13.5, GRAY, 700); });
      popIn(lt, tw('one critical warning'), X + 275, Y + 384, function () { box(X + 22, Y + 346, 506, 76, 12, '#fef2f2', RED, 2.5); txt('⚠ CRITICAL', X + 40, Y + 368, 14, RED, 800);
        txt('Collapse is not always the fluid removal: check', X + 40, Y + 392, 13.5, INK, 700); txt('for another card before giving more fluid.', X + 40, Y + 410, 13.5, INK, 700); });
    });
  },
  /* 4 · folded details, circuit words, print */
  function details(lt, T) {
    var X = R + 10, Y = 70;
    box(X, Y, 420, 220, 16, '#fff', '#e2e8f0', 2); txt('Quick card', X + 22, Y + 32, 18, NAVY, 800); bars(X + 22, Y + 62, 360, 4, '#e2e8f0', 20);
    var op = on(lt, SC.lead + SC.speech + .2);
    box(X + 22, Y + 150, 376, 46, 12, '#f8fafc', '#cbd5e1', 1.5); txt('Details: other causes, monitoring, restart…', X + 40, Y + 173, 14, GRAY, 700);
    x.save(); x.strokeStyle = GRAY; x.lineWidth = 3; x.beginPath(); x.moveTo(X + 370, Y + 168); x.lineTo(X + 378, Y + 177); x.lineTo(X + 386, Y + 168); x.stroke(); x.restore();
    fade(lt, .6, function () { chip(X + 22, Y + 112, 'Folded until the event is over', 'rgba(14,116,144,.12)', SKY, 13, 26); });
    // circuit words
    txt('Circuit words on every card', R + 470, Y + 32, 18, NAVY, 800);
    [['stop the blood pump', 'Stop the blood pump'], ['clamp', 'Clamp'], ['return the blood', 'Return the blood']].forEach(function (w, i) {
      popIn(lt, tw(w[0]), R + 640, Y + 90 + i * 62, function () { box(R + 470, Y + 66 + i * 62, 360, 48, 24, '#fff7ed', '#fdba74', 2); txt(w[1], R + 650, Y + 90 + i * 62, 18, ORANGE, 800, 'center'); }); });
    fade(lt, tw('every card uses them'), function () { ['Stop UF', 'Disconnect', 'End the treatment'].forEach(function (w, i) { chip(R + 470 + i * 122, Y + 260, w, 'rgba(31,56,100,.08)', NAVY, 12, 26); }); });
    // print
    var tp = tw('print the cards');
    fade(lt, tp - .2, function () { for (var k = 3; k >= 0; k--) { var px = R + 120 + k * 16, py = 390 + k * 10; box(px, py, 150, 190, 6, '#fff', '#cbd5e1', 1.5); x.save(); rr(px, py, 150, 190, 6); x.clip(); x.fillStyle = RED; x.fillRect(px, py, 150, 26); x.restore(); bars(px + 14, py + 44, 120, 6, '#e2e8f0', 18); }
      txt('One card per A4 page', R + 380, 470, 22, NAVY, 800); txt('for your unit', R + 380, 502, 18, GRAY, 700); });
  },
  /* 5 · learn: two courses */
  function learn(lt, T) {
    var tr = tw('The Resuscitation Lab'), td = tw('Disaster Preparedness');
    [[tr, 'Dialysis Team Resuscitation Lab', 'The arrest at the chair', 13, NAVY, ['BLS at the chair', 'Arrest on the machine', 'Hyperkalemia', 'Children', 'Team debrief'], ['basic life support', 'an arrest on the machine', 'hyperkalemia', 'children', 'the team debrief']],
     [td, 'Disaster Preparedness and Response', 'Events that harm many patients', 12, AMBER, ['Typhoons and floods', 'Earthquakes', 'Fire and evacuation', 'Power and water'], null]].forEach(function (c, j) {
      var X = R + 10 + j * 430, Y = 70;
      fade(lt, c[0] - .2, function () { box(X, Y, 418, 490, 16, '#fff', '#e2e8f0', 2); x.save(); rr(X, Y, 418, 490, 16); x.clip(); x.fillStyle = c[4]; x.fillRect(X, Y, 418, 8); x.restore();
        wrapTxt(c[1], X + 22, Y + 44, 370, 21, INK, 800, 26); txt(c[2], X + 22, Y + 104, 15, GRAY, 700);
        for (var i = 0; i < c[3]; i++) { var lit = lt > c[0] + .3 + i * .12, cx = X + 36 + (i % 7) * 52, cy = Y + 150 + Math.floor(i / 7) * 52;
          x.beginPath(); x.arc(cx, cy, 19, 0, Math.PI * 2); x.fillStyle = lit ? c[4] : '#f1f5f9'; x.fill(); txt(String(i + 1), cx, cy, 13, lit ? '#fff' : GRAY, 800, 'center'); }
        c[5].forEach(function (t, k) { var at = c[6] ? tw(c[6][k]) : c[0] + 1.8 + k * .35; popIn(lt, at, X + 120, Y + 290 + k * 40, function () { chip(X + 22, Y + 268 + k * 40, t, j ? 'rgba(180,83,9,.1)' : 'rgba(31,56,100,.08)', c[4], 14, 30); }); }); });
    });
  },
  /* 6 · who needs which level */
  function levels(lt, T) {
    txt('Resuscitation readiness by track', R + 20, 88, 28, NAVY, 800);
    var rows = [['ALS', NAVY, 'Hemodialysis, charge and head nurses · Physician-on-duty · Nephrologists'], ['PALS', PURPLE, 'Pediatric dialysis nurse · Pediatric nephrologist'], ['BLS', TEAL, 'Technicians · Nurse assistants · Support staff · Dietitian · Therapists'], ['BLS recommended', GRAY, 'Unit manager · Billing and claims · Unit owner']];
    rows.forEach(function (r, i) { fade(lt, .5 + i * .35, function () { var Y = 120 + i * 62; box(R + 20, Y, 830, 52, 10, i % 2 ? '#f8fafc' : '#fff', '#e2e8f0', 1.5); chip(R + 34, Y + 11, r[0], r[1], '#fff', 13, 30); txt(r[2], R + 200, Y + 26, 14, INK, 700); }); });
    var tb = tw('Dialysis nurses hold'), ta = tw('the physician-on-duty and at least');
    popIn(lt, tb, R + 230, 420, function () { box(R + 20, 390, 410, 74, 14, '#ecfeff', '#67e8f9', 2); txt('BLS', R + 40, 414, 16, TEAL, 800); txt('Every dialysis nurse, current certificate', R + 40, 442, 14.5, INK, 700); });
    popIn(lt, ta, R + 650, 420, function () { box(R + 440, 390, 410, 74, 14, '#eef2ff', '#a5b4fc', 2); txt('ACLS', R + 460, 414, 16, NAVY, 800); txt('Physician-on-duty + 1 nurse on every shift', R + 460, 442, 14.5, INK, 700); });
    fade(lt, ta + 1.2, function () { txt('Verified Philippine rules: DOH AO 2012-0001 · PSN 2024', R + 20, 490, 13, GRAY, 700); });
    var td = tw('disaster modules');
    popIn(lt, td, R + 435, 540, function () { box(R + 20, 512, 830, 56, 12, '#fff7ed', '#fdba74', 2); hz('typhoon', R + 52, 540, .5, AMBER, T); txt('Disaster modules by role: each role sees which of the 12 to take', R + 84, 540, 15, INK, 800); });
  },
  /* 7 · practice labs */
  function practice(lt, T) {
    var tm = tw('The Megacode'), tdd = tw('Disaster Drills');
    fade(lt, tm - .2, function () { txt('Megacode Practice Lab', R + 20, 88, 22, NAVY, 800);
      monitor(R + 20, 110, 410, 300, T, { rhythm: lt > tm + 6 ? 's' : 'vf', hr: 88, hrShown: lt > tm + 6 ? '88' : '---', spo2: lt > tm + 6 ? '96' : '--', capno: true, co2: lt > tm + 6 ? 38 : 10, co2Shown: lt > tm + 6 ? '38' : '10', rr: 10, alarm: lt > tm + 6 ? '' : 'VENTRICULAR FIBRILLATION' });
      var sec = Math.max(0, Math.floor((lt - tm) * 4)); box(R + 20, 424, 410, 50, 12, '#0f2a44'); txt('Timed scenario', R + 40, 449, 15, 'rgba(255,255,255,.8)', 700); txt('0' + Math.floor(sec / 60) + ':' + ('0' + sec % 60).slice(-2), R + 410, 449, 22, '#fde68a', 800, 'right');
      txt('Live monitor on a second screen', R + 20, 500, 15, GRAY, 700); });
    fade(lt, tdd - .2, function () { var X = R + 460; txt('Disaster Drills', X, 88, 22, NAVY, 800); chip(X + 200, 74, 'Sample drill', 'rgba(180,83,9,.12)', AMBER, 12, 26);
      [['T + 0', 'PAGASA: Signal No. 3 by Thursday', AMBER, 'tabletop exercise'], ['T + 10', 'Water supply pressure falling', SKY, 'timed injects'], ['T + 25', 'Call-down: 14 of 18 staff reached', TEAL, 'call-down timer'], ['T + 40', 'Evacuation sheet: every patient checked off', GREEN, 'evacuation sheet']].forEach(function (r, i) {
        popIn(lt, tw(r[3]), X + 200, 140 + i * 88, function () { var Y = 110 + i * 88; box(X, Y, 390, 74, 12, '#fff', '#e2e8f0', 2); box(X, Y, 8, 74, 4, r[2]); txt(r[0], X + 22, Y + 24, 14, r[2], 800); wrapTxt(r[1], X + 22, Y + 48, 350, 14.5, INK, 700, 18); }); }); });
  },
  /* 8 · getting here + Paratus */
  function nav(lt, T) {
    var tm = tw('open the site menu'), tc = tw('choose Emergency Readiness'), tp = tw('Paratus');
    screen(R + 10, 60, 470, 500, 'Any page on renalcarematters.com');
    box(R + 12, 94, 466, 44, 0, NAVY); ['HOME', 'LEARN', 'BROADEN', 'REVIEW', 'CONNECT'].forEach(function (m, i) { txt(m, R + 34 + i * 88, 116, 12, i === 1 && on(lt, tm + .3) ? '#d4af4f' : 'rgba(255,255,255,.8)', 800); });
    tap(lt, tm + .1, R + 140, 116);
    var dd = ease(fadeIn(lt, tm + .4, .4)); if (dd > 0) { x.save(); x.globalAlpha = dd; box(R + 40, 150, 410, 380, 14, '#16294a');
      txt('LEARN', R + 60, 176, 12, '#7fd6c4', 800);
      [['Academy', 'Training for every role'], ['Physiology', 'How the kidney works'], ['Atlas', 'Visual atlas'], ['Emergency Readiness', 'Resuscitation and disaster training']].forEach(function (c, i) { var Y = 196 + i * 80, hi = i === 3 && on(lt, tc + .3);
        box(R + 60, Y, 370, 68, 12, hi ? 'rgba(227,194,106,.16)' : 'rgba(255,255,255,.06)', hi ? 'rgba(227,194,106,.7)' : 'rgba(255,255,255,.14)', 1.5);
        if (i === 3) ic('ecg', R + 92, Y + 34, .55, '#fca5a5'); else box(R + 78, Y + 20, 28, 28, 7, 'rgba(255,255,255,.14)');
        txt(c[0], R + 120, Y + 26, 16, '#fff', 800); txt(c[1], R + 120, Y + 48, 12.5, 'rgba(255,255,255,.7)', 600); });
      x.restore(); tap(lt, tc + .2, R + 300, 470); }
    // Paratus
    popIn(lt, tp - .2, R + 680, 250, function () { box(R + 600, 130, 160, 160, 34, '#9f1239'); x.save(); x.strokeStyle = '#fff'; x.lineWidth = 7; x.lineJoin = 'round'; x.beginPath(); x.moveTo(R + 620, 214); x.lineTo(R + 650, 214); x.lineTo(R + 662, 184); x.lineTo(R + 680, 246); x.lineTo(R + 696, 200); x.lineTo(R + 708, 214); x.lineTo(R + 740, 214); x.stroke(); x.restore();
      txt('Paratus', R + 680, 320, 26, NAVY, 800, 'center'); txt('Latin for “ready”', R + 680, 350, 15, GRAY, 700, 'center'); });
    [['the cards', 'Quick cards'], ['the courses', 'Both courses'], ['the drills', 'Practice labs']].forEach(function (s, i) { popIn(lt, tw(s[0]), R + 680, 400 + i * 46, function () { box(R + 560, 382 + i * 46, 240, 38, 19, '#ecfdf5', '#86efac', 2); check(R + 584, 401 + i * 46, .7, GREEN); txt(s[1], R + 604, 401 + i * 46, 15, GREEN, 800); }); });
    fade(lt, tw('no signal'), function () { chip(R + 590, 528, 'Works with no signal', '#0f2a44', '#fff', 14, 32); });
  },
  /* 9 · real events, thank you */
  function close(lt, T) {
    popIn(lt, tw('follow your unit protocol'), R + 430, 110, function () { box(R + 80, 82, 700, 56, 28, '#fef2f2', RED, 2); txt('In a real event, follow your unit protocol', R + 430, 110, 20, RED, 800, 'center'); });
    popIn(lt, tw('always ask'), R + 430, 180, function () { box(R + 80, 152, 700, 56, 28, '#eef2ff', '#a5b4fc', 2); txt('Always ask the Attending Nephrologist for guidance', R + 430, 180, 19, NAVY, 800, 'center'); });
    var tt = tw('Thank you');
    var a = pop(fadeIn(lt, tt, .7)); if (a > 0) { x.save(); x.globalAlpha = Math.min(1, a); txt('Thank you for preparing', R + 430, 290, 52, NAVY, 800, 'center'); x.restore(); }
    fade(lt, tw('The minutes you practice'), function () { ecgLine(R + 80, 380, 700, T, RED, 30); });
    popIn(lt, tw('Stay ready'), R + 430, 470, function () { box(R + 300, 446, 260, 54, 27, RED); txt('Stay ready', R + 430, 473, 24, '#fff', 800, 'center'); });
    fade(lt, SC.lead + SC.speech - .4, function () { txt('renalcarematters.com/academy/emergency-readiness', R + 430, 560, 17, TEAL, 800, 'center'); });
  }
];
