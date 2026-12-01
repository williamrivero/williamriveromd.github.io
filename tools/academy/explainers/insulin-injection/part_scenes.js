/* ---------- "How to inject insulin: pen and syringe" (Dec 1 2026, Dr. Rivero). Female guide, Lessac voice.
   Every step follows downloads/wgmr-insulin-injection-guide.html and the labels it cites, plus FIT 2016 (Frid et al.,
   Mayo Clin Proc 2016) for 4 mm needles and rotation at least 1 cm from the last site. Generic devices; no dose shown
   (the pen window shows only the 2-unit safety test). ---------- */
var scenes = [

/* 1 · welcome */
function (lt) {
  var X = 440, Y = 96;
  fade(lt, .3, function () { box(X, Y, 780, 330, 24, '#fff', LINE, 2);
    tag(X + 30, Y + 30, 'MEDICINES AT HOME', '#fff', ROSE, 13);
    txt('How to inject insulin', X + 30, Y + 110, 42, NAVY, 800);
    txt('pen and syringe', X + 30, Y + 158, 42, TEAL, 800); });
  popIn(lt, tw('with a pen'), 900, 380, function () { pen(760, 380, 0, .9, null, true); });
  popIn(lt, tw('vial and syringe'), 1150, 330, function () { vial(1150, 330, .75, false); });
  fade(lt, tw('Always use'), function () { box(X + 30, Y + 200, 520, 52, 26, '#f0fdfa', TEAL, 2); txt('Always use the dose your doctor set', X + 56, Y + 226, 19, TEAL, 800); });
},

/* 2 · know your insulin */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 0, 'Know your insulin');
  fade(lt, .4, function () { pen(X + 60, Y + 140, 0, .9, null, false); vial(X + 560, Y + 150, .7, false); tag(X + 140, Y + 190, 'Check the name', '#fff', NAVY, 15); });
  fade(lt, tw('Each type'), function () { box(X + 40, Y + 250, 700, 70, 14, '#f8fafc', '#94a3b8', 2); txt('Each type has its own timing on its label', X + 64, Y + 285, 18, NAVY, 800); });
  fade(lt, tw('long-acting'), function () { box(X + 40, Y + 330, 340, 90, 14, '#eef2ff', '#4f46e5', 2); txt('Long-acting (glargine)', X + 60, Y + 358, 16, '#4338ca', 800); txt('once a day, same time daily', X + 60, Y + 390, 15, NAVY, 700); });
  fade(lt, tw('Always eat'), function () { box(X + 400, Y + 330, 340, 90, 14, '#f0fdf4', GREEN, 2); txt('Always eat the meal', X + 420, Y + 358, 16, GREEN, 800); txt('you injected for', X + 420, Y + 390, 15, NAVY, 700); });
},

/* 3 · pen: wash, check, mix cloudy */
function (lt, T) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 1, 'Using a pen: get ready');
  fade(lt, .3, function () { hands(X + 130, Y + 230, T); });
  fade(lt, tw('check the insulin'), function () { rule(X + 40, Y + 380, 'Name and expiry date', true, lt, tw('check the insulin'), 300); });
  var cl = lt > tw('cloudy');
  fade(lt, tw('cloudy'), function () {
    var roll = lt < tw('tip it') ? Math.sin(lt * 9) * 14 : 0, tip = lt >= tw('tip it') ? Math.sin(lt * 4) * .35 : 0;
    pen(X + 340 + roll, Y + 190, tip, .75, null, false, true);
    tag(X + 330, Y + 290, 'Roll 10 times', '#fff', TEAL, 15); });
  fade(lt, tw('tip it'), function () { tag(X + 500, Y + 290, 'Tip up and down 10 times', '#fff', NAVY, 15); });
  fade(lt, tw('evenly cloudy'), function () { tag(X + 330, Y + 340, 'Evenly cloudy', '#334155', '#e5e7eb', 15); });
  void cl;
},

/* 4 · new needle, 4 mm */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 2, 'A new pen needle every time');
  var u = ease((lt - .5) / .8); pen(X + 300 - 120 * (1 - u), Y + 200, 0, 1, null, u > .95);
  fade(lt, .3, function () { box(X + 60, Y + 170, 90, 60, 10, '#fff', '#94a3b8', 2); txt('new', X + 105, Y + 200, 15, TEAL, 800, 'center'); });
  fade(lt, tw('four millimeters'), function () { box(X + 60, Y + 300, 660, 100, 16, '#f0fdfa', TEAL, 2); txt('4 mm', X + 140, Y + 350, 40, TEAL, 800, 'center');
    wrapTxt('The shortest needles are recommended for most adults (FIT 2016).', X + 230, Y + 340, 470, 18, NAVY, 700, 24); });
},

/* 5 · prime 2 units */
function (lt, T) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 3, 'Prime (safety test)');
  var d = lt > tw('dial two') ? 2 : 0, pr = lt > tw('press') ? ease((lt - tw('press')) / .5) : 0;
  pen(X + 260, Y + 112, Math.PI / 2, .8, pr > .9 ? 0 : d, true, false, pr);   // needle at the top, pointing up
  fade(lt, tw('dial two'), function () { tag(X + 360, Y + 120, 'Dial 2 units', '#fff', NAVY, 17); });
  fade(lt, tw('point the needle up'), function () { tag(X + 360, Y + 180, 'Needle pointing up', '#fff', TEAL, 17); });
  fade(lt, tw('until a drop'), function () { var b = (T * 1.2) % 1; drop(X + 260, Y + 100 - 26 * b, 1.1, '#38bdf8'); tag(X + 360, Y + 240, 'Press until a drop appears', '#fff', SKY, 17); });
  fade(lt, tw('do it again'), function () { tag(X + 360, Y + 300, 'No drop? Do it again', AMBER, '#fef3c7', 17); });
},

/* 6 · dial dose, 90 degrees */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 4, 'Dial your dose, insert at 90°');
  fade(lt, .3, function () { pen(X + 60, Y + 130, 0, .8, '—', true); tag(X + 60, Y + 180, 'The dose your doctor set', '#fff', TEAL, 16); });
  var u = ease((lt - tw('Insert')) / .6);
  skinX(X + 300, Y + 230, 440, 90, u, lt > tw('pinch'));
  fade(lt, tw('ninety'), function () { tag(X + 300, Y + 140, '90°  straight in', '#fff', NAVY, 15); });
  fade(lt, tw('Very thin'), function () { tag(X + 470, Y + 140, 'Very thin? Pinch, as your nurse shows', NAVY, '#e0e7ff', 13); });
},

/* 7 · press and hold, count to 10 */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 5, 'Press, hold, count slowly to 10');
  var pr = ease((lt - tw('Press the button')) / .5);
  pen(X + 130, Y + 420, -Math.PI / 2, .78, 0, true, false, pr);
  var n = Math.max(0, Math.min(10, Math.floor((lt - tw('Count')) / ((tw('Then pull') - tw('Count')) / 10)) + 1));
  fade(lt, tw('Count'), function () { x.fillStyle = TEAL; x.beginPath(); x.arc(X + 470, Y + 200, 90, 0, Math.PI * 2); x.fill(); txt(String(n), X + 470, Y + 204, 80, '#fff', 800, 'center');
    txt('or as long as your pen’s leaflet says', X + 470, Y + 330, 17, SLATE, 700, 'center'); });
  fade(lt, tw('Then pull'), function () { tag(X + 360, Y + 370, 'Then pull the needle out', '#fff', NAVY, 16); });
},

/* 8 · needle off, never share */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 6, 'Needle off, into the sharps bottle');
  sharps(X + 150, Y + 210, 1.1);
  fade(lt, .3, function () { pen(X + 300, Y + 140, 0, .75, 0, false); });
  rule(X + 300, Y + 230, 'Never store the pen with the needle on', false, lt, tw('Never store'), 420);
  fade(lt, tw('never share'), function () { box(X + 290, Y + 290, 460, 120, 16, '#fef2f2', RED, 2.5); noSign(X + 350, Y + 350, 34);
    txt('Never share your pen,', X + 400, Y + 335, 20, RED, 800); txt('even with a new needle', X + 400, Y + 365, 18, NAVY, 700); });
},

/* 9 · vial and syringe */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 7, 'Using a vial and syringe', '#4f46e5');
  var inv = lt > tw('Turn the vial');
  vial(X + 170, Y + (inv ? 190 : 250), .9, false, inv);
  fade(lt, tw('Clean the top'), function () { tag(X + 330, Y + 100, 'Clean the top of the vial', '#fff', NAVY, 15); });
  fade(lt, tw('Draw air'), function () { tag(X + 330, Y + 150, 'Air in, equal to your dose', '#fff', TEAL, 15); });
  fade(lt, tw('Turn the vial'), function () { tag(X + 330, Y + 200, 'Turn upside down, draw your dose', '#fff', TEAL, 15); });
  fade(lt, tw('tap out'), function () { tag(X + 330, Y + 250, 'Tap out air bubbles', '#fff', SKY, 15); });
  var sy = inv ? Y + 262 : Y + 160; syringe(X + 170, sy, inv ? Math.PI / 2 : -Math.PI / 2, .42, lt > tw('draw your dose') ? .35 : (lt > tw('Draw air') ? .9 : 1), 0, false);
},

/* 10 · clear before cloudy, glargine alone */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 8, 'Mixing? Clear before cloudy', '#4f46e5');
  fade(lt, .4, function () { vial(X + 150, Y + 200, .8, false); txt('1  clear (regular)', X + 150, Y + 290, 16, SKY, 800, 'center'); });
  fade(lt, tw('then the cloudy'), function () { vial(X + 360, Y + 200, .8, true); txt('2  cloudy (NPH)', X + 360, Y + 290, 16, SLATE, 800, 'center'); });
  fade(lt, tw('inject right away'), function () { tag(X + 500, Y + 160, 'Inject right away', '#fff', TEAL, 15); });
  fade(lt, tw('Never mix glargine'), function () { box(X + 40, Y + 330, 700, 50, 12, '#fef2f2', RED, 2); txt('Never mix glargine with any other insulin', X + 64, Y + 355, 18, RED, 800); });
  fade(lt, tw('hold for about'), function () { tag(X + 40, Y + 395, 'Straight in, hold about 10 seconds', '#fff', NAVY, 15); });
},

/* 11 · sites and rotation */
function (lt) {
  var X = 440, Y = 70;
  box(X, Y, 780, 470, 20, '#fff', LINE, 2);
  txt('Where to inject, and how to rotate', X + 28, Y + 40, 22, NAVY, 800);
  bodyFront(X + 190, Y + 262, .8, ['abd', 'thigh', 'arm', 'butt'], lt, [tw('the abdomen'), tw('the thighs'), tw('upper arms'), tw('buttocks')]);
  var L = [['Abdomen, away from the navel', TEAL, 'the abdomen'], ['Thighs', '#7c3aed', 'the thighs'], ['Upper arms', '#c2410c', 'upper arms'], ['Buttocks', '#0e7490', 'buttocks']];
  L.forEach(function (l, i) { fade(lt, tw(l[2]), function () { x.fillStyle = l[1]; x.beginPath(); x.arc(X + 380, Y + 90 + i * 40, 9, 0, Math.PI * 2); x.fill(); txt(l[0], X + 400, Y + 91 + i * 40, 16, NAVY, 700); }); });
  fade(lt, tw('Rotate'), function () { box(X + 370, Y + 260, 380, 96, 12, '#f0fdfa', TEAL, 2); txt('Rotate within the same area', X + 390, Y + 286, 16, NAVY, 800);
    txt('at least 1 cm (about one finger-width)', X + 390, Y + 312, 15, TEAL, 800); txt('from the last site (FIT 2016)', X + 390, Y + 336, 15, TEAL, 800); });
  fade(lt, tw('feel for lumps'), function () { box(X + 370, Y + 370, 380, 74, 12, '#fef2f2', RED, 2); txt('Feel for lumps every week.', X + 390, Y + 394, 15, NAVY, 800); txt('Never inject into a lump.', X + 390, Y + 420, 15, RED, 800); });
},

/* 12 · storage */
function (lt) {
  var X = 440, Y = 80;
  panel(X, Y, 780, 450, 0, 'Storing insulin in Philippine heat', SKY);
  fade(lt, .3, function () { fridge(X + 50, Y + 100, 1.1); vial(X + 125, Y + 245, .45, false); });
  fade(lt, tw('two to eight'), function () { txt('Unopened', X + 270, Y + 110, 15, SLATE, 800); thermo(X + 270, Y + 125, '2–8 °C'); });
  rule(X + 440, Y + 152, 'Never freeze it', false, lt, tw('never freeze'), 280);
  fade(lt, tw('In use'), function () { txt('In use', X + 270, Y + 220, 15, SLATE, 800); thermo(X + 270, Y + 235, 'up to 30 °C', AMBER); });
  fade(lt, tw('away from heat'), function () { txt('away from heat and sunlight', X + 440, Y + 262, 16, NAVY, 700); });
  fade(lt, tw('write the date'), function () { box(X + 270, Y + 320, 330, 56, 12, '#fff', '#94a3b8', 2); txt('Opened: ____ / ____ / ____', X + 290, Y + 348, 17, NAVY, 700); });
},

/* 13 · lows, thanks */
function (lt) {
  var X = 440, Y = 70;
  fade(lt, .2, function () { box(X, Y, 780, 470, 20, '#fff', AMBER, 2.5); txt('Low blood sugar', X + 28, Y + 40, 24, AMBER, 800); });
  var cx = X + 28; ['shaking', 'sweating', 'a fast heartbeat', 'hunger', 'confusion'].forEach(function (s) { x.font = '800 15px ' + F; var w = x.measureText(s).width + 26;
    (function (c2) { fade(lt, tw(s), function () { tag(c2, Y + 72, s, AMBER, '#fef3c7', 15); }); })(cx); cx += w + 10; });
  fade(lt, tw('Below seventy'), function () { box(X + 28, Y + 130, 220, 80, 14, '#fff7ed', AMBER, 2); txt('below 70', X + 138, Y + 162, 28, AMBER, 800, 'center'); txt('mg/dL is low', X + 138, Y + 192, 15, NAVY, 700, 'center'); });
  var steps = [['15–20 g fast sugar', 'fifteen to twenty'], ['Check again after 15 min', 'check again'], ['Then eat', 'then eat']];
  steps.forEach(function (s, i) { fade(lt, tw(s[1]), function () { box(X + 270 + i * 165, Y + 130, 155, 80, 14, '#f0fdfa', TEAL, 2); wrapTxt(s[0], X + 284 + i * 165, Y + 160, 130, 15, NAVY, 800, 20); }); });
  fade(lt, tw('Kidney disease'), function () { box(X + 28, Y + 240, 720, 90, 14, '#fef2f2', RED, 2);
    txt('Kidney disease makes lows more likely.', X + 52, Y + 272, 18, RED, 800); txt('Tell your doctor about every low.', X + 52, Y + 302, 17, NAVY, 700); });
  fade(lt, tw('Thank you'), function () { txt('renalcarematters.com', X + 390, Y + 390, 20, TEAL, 800, 'center'); });
},
];
