/* Kidney Kitchen: Cook mode step pictures. SOURCE: tools/kitchen/cook_pics/art.js, bundled with the step list by
 * tools/kitchen/build_cook_pics.py into assets/kidney-kitchen-cook.js. Edit here, never the bundle.
 * kidney-kitchen.js loads the bundle only when Cook mode opens. Every picture is drawn from this one set of parts:
 * a scene (pan, pot, oven ...), up to four foods, and optional details (lid, flame size, thermometer, something poured).
 * Key format: "scene;food,food;details"   e.g. "pot;chicken,papaya;l t f1 qbroth" */
(function () {
  'use strict';
  var INK = '#22364f', STEEL = '#b9c6cf', STEEL2 = '#8fa1ad', WATER = '#a9d6e5';
  var LIQ = { water: WATER, broth: '#efd9a0', brown: '#a9693a', red: '#d9694a', cream: '#f4ead2', yellow: '#e9bd4c', oil: '#f0d889', green: '#b9cf8d', choc: '#6d4430' };
  function p(d, f, x) { return '<path d="' + d + '" fill="' + (f || 'none') + '"' + (x || '') + '/>'; }
  function c(x, y, r, f, a) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + f + '"' + (a || '') + '/>'; }
  function e(x, y, a, b, f, k) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + a + '" ry="' + b + '" fill="' + (f || 'none') + '"' + (k || '') + '/>'; }
  function r(x, y, w, h, q, f, k) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + q + '" fill="' + f + '"' + (k || '') + '/>'; }
  function at(x, y, s, body, a) { return '<g transform="translate(' + x + ' ' + y + ')' + (a ? ' rotate(' + a + ')' : '') + ' scale(' + s + ')"' + (s > 1.4 ? ' stroke-width="' + (2.6 / s).toFixed(2) + '"' : '') + '>' + body + '</g>'; }
  var N = ' stroke="none"', T = ' stroke-width="1.6"';
  function dots(pts, rad, f, k) { return pts.map(function (q) { return c(q[0], q[1], rad, f, k || T); }).join(''); }

  // ── foods, each about 40 px wide around 0,0 ──
  var F = {
    garlic: p('M0-17C2-9 14-6 14 4 14 12 7 15 0 15S-14 12-14 4C-14-6-2-9 0-17Z', '#fbf6ec') + p('M-3-8C-8 0-7 8-4 14M3-8C8 0 7 8 4 14', '', T),
    onion: c(0, 0, 15, '#e9d3e6') + c(0, 0, 9.5, '#f8eef6', T) + c(0, 0, 4, '#e3c3de', T),
    ginger: p('M-16 4C-18-4-10-8-5-5-6-14 4-16 6-8 12-13 19-6 14 0 18 7 10 12 4 7-2 14-14 12-16 4Z', '#e3bd7f') + p('M-8 0h4M3-1h5', '', T),
    tomato: c(0, 1, 15, '#dc5540') + p('M-7-12 0-8 7-12 3-5 0-2-3-5Z', '#5c9a4f', T),
    carrot: p('M-17 9C-15-4 2-12 13-7 15 3-2 14-17 9Z', '#ee8f3c') + p('M12-7 20-15M13-5 21-6', '', ' stroke="#4f8f4a" stroke-width="4"') + p('M-6 0 -3 5M3-5 6 0', '', T),
    drum: p('M-15-1C-14-13 4-16 10-6 13 0 9 6 3 9-6 14-16 9-15-1Z', '#e2a869') + p('M8 5 16 12', '', ' stroke-width="7"') + p('M8 5 16 12', '', ' stroke="#fbf3e4" stroke-width="3.4"') + p('M-8-4C-6-8-2-9 1-8', '', ' stroke="#f4cf9d" stroke-width="2.4"'),
    piece: p('M-16-3-3-12 15-8 16 5 2 12-15 8Z', '#efc08d') + p('M-9 0 4-5M-4 6 9 0', '', ' stroke="#cf9355" stroke-width="2"'),
    ground: dots([[-11, 3], [-3, -7], [6, -4], [12, 4], [-2, 5], [6, 9], [-10, -5]], 5, '#dba574'),
    fillet: p('M-19 2C-12-12 8-13 19-3 12 10-8 14-19 2Z', '#f3e2cf') + p('M-8-7C-5-2-5 3-8 8M1-9C4-3 4 3 1 9M10-7C12-3 12 1 10 5', '', ' stroke="#d9b796" stroke-width="2"'),
    salmon: p('M-19 2C-12-12 8-13 19-3 12 10-8 14-19 2Z', '#f2936f') + p('M-8-7C-5-2-5 3-8 8M1-9C4-3 4 3 1 9M10-7C12-3 12 1 10 5', '', ' stroke="#fbd0b9" stroke-width="2"'),
    tuna: p('M-15-6 0-13 15-6V6L0 13-15 6Z', '#d9797a') + p('M-15-6 0 0 15-6M0 0v13', '', T),
    fish: p('M-20 0C-12-13 6-13 13-2L21-9 20 9 13 3C6 13-12 12-20 0Z', '#9dbccb') + c(-11, -2, 1.8, INK, N) + p('M-4-7C-1-2-1 3-4 8', '', T),
    shrimp: p('M13-11C-6-17-18-4-12 6-8 13 3 14 8 8L3 5C-3 7-6 2-3-2 1-6 8-4 13-4Z', '#f3997b') + p('M-3-12-1-6M-11-5-5-3M-10 7-5 3', '', T) + p('M8 8 15 13 13 5Z', '#e97a5d', T),
    squid: p('M-17 0C-10-12 4-11 9-5V5C4 11-10 12-17 0Z', '#efd9e6') + p('M9-4 19-8M9 0h11M9 4l10 5', '', T),
    crab: e(0, 2, 13, 9, '#e5714d') + p('M-12-3C-22-6-19-15-13-13M12-3C22-6 19-15 13-13M-11 8-17 13M11 8 17 13', '') + c(-4, -2, 1.6, INK, N) + c(4, -2, 1.6, INK, N),
    scallop: p('M0 12C-16 6-17-10 0-13 17-10 16 6 0 12Z', '#f6e6d4') + p('M0 12V-12M0 12-10-8M0 12 10-8', '', T),
    egg: p('M-17 2C-17-9-4-15 6-11 17-9 20 4 11 10 0 15-15 13-17 2Z', '#fff') + c(1, 0, 6.5, '#f4b93f', T),
    white: p('M-17 2C-17-9-4-15 6-11 17-9 20 4 11 10 0 15-15 13-17 2Z', '#fff') + p('M-8 2C-4-3 4-4 9 0', '', ' stroke="#c9d3da" stroke-width="2"'),
    whole: p('M0-16C9-16 13-2 13 3 13 11 7 15 0 15S-13 11-13 3C-13-2-9-16 0-16Z', '#f6e3cc'),
    tofu: p('M-15-6 1-12 16-5V7L0 13-15 6Z', '#fdf6e3') + p('M-15-6 0 1 16-5M0 1v12', '', T),
    leaf: p('M0 16C-3 8-14 6-13-4-12-12-4-16 0-15 4-16 12-12 13-4 14 6 3 8 0 16Z', '#6faa57') + p('M0 15V-9M0 2-7-4M0 2 7-4', '', ' stroke="#e5f0d5" stroke-width="2.4"'),
    cabbage: c(0, 0, 15.5, '#bfdb9a') + p('M-11-9C-4-6-3 4-8 12M11-9C4-6 3 4 8 12M0-15V8', '', ' stroke="#7fae5d" stroke-width="2.2"'),
    herb: p('M0 16V-6', '', ' stroke="#4f8f4a"') + e(0, -11, 4, 6, '#77b35d', T) + e(-8, -3, 6, 4, '#77b35d', T) + e(8, -3, 6, 4, '#77b35d', T) + e(-7, 6, 6, 4, '#77b35d', T) + e(7, 6, 6, 4, '#77b35d', T),
    scallion: dots([[-10, 4], [0, -7], [10, 3], [-1, 8]], 5.5, '#8cc06c') + dots([[-10, 4], [0, -7], [10, 3], [-1, 8]], 2, '#eef6df', N),
    chili: p('M-16 9C-4 9 6 2 9-8L14-5C12 8-2 15-16 9Z', '#d8432f') + p('M11-7 15-15', '', ' stroke="#4f8f4a" stroke-width="3.6"'),
    pepper: p('M0-8C6-14 17-9 14 3 12 13 5 16 0 13-5 16-12 13-14 3-17-9-6-14 0-8Z', '#e2553c') + p('M0-8V-15', '', ' stroke="#4f8f4a" stroke-width="4"') + p('M0-7V8', '', T),
    talong: p('M-18 8C-14-4 0-12 11-9 16-3 6 12-6 13-13 14-18 13-18 8Z', '#7b4b8e') + p('M9-13 19-14 14-4Z', '#5c9a4f', T),
    sayote: p('M0-15C9-15 9-6 13 2 17 12 7 16 0 15-7 16-17 12-13 2-9-6-9-15 0-15Z', '#b6d58b') + p('M0-10V11M-6-3C-8 3-7 8-5 11M6-3C8 3 7 8 5 11', '', ' stroke="#7fa85a" stroke-width="2"'),
    papaya: p('M-18 0C-14-14 10-14 18 0 10 14-14 14-18 0Z', '#8fbf6b') + p('M-12 0C-8-8 6-8 12 0 6 8-8 8-12 0Z', '#eaf2c9', T) + dots([[-3, 0], [3, 0]], 1.6, INK, N),
    slice: c(0, 0, 14.5, '#6fa85a') + c(0, 0, 10.5, '#e6f1cc', N) + dots([[-4, -2], [4, -2], [0, 4]], 1.7, '#9cbf78', N),
    beans: p('M-17-5C-6-12 6-10 16-5M-17 3C-6-4 6-2 17 3M-15 11C-6 5 6 6 15 11', '', ' stroke-width="7"') + p('M-17-5C-6-12 6-10 16-5M-17 3C-6-4 6-2 17 3M-15 11C-6 5 6 6 15 11', '', ' stroke="#6fae58" stroke-width="3.6"'),
    okra: p('M-17 8C-10-4 2-11 12-11 13-1 0 13-17 8Z', '#7fb35e') + p('M-12 7C-4 0 4-5 11-8', '', T) + p('M11-11 17-15', ''),
    squash: p('M-17-4C-10 14 10 14 17-4L10-9C5 1-5 1-10-9Z', '#ef9d3f') + p('M-17-4C-10 14 10 14 17-4', '', ' stroke="#4f7f45" stroke-width="3.6"'),
    potato: p('M-14-6-1-12 14-6V6L0 12-14 6Z', '#f1dc9a') + p('M-14-6 0 0 14-6M0 0v12', '', T),
    corn: p('M-17 5C-10-9 6-13 15-8 14 4-4 13-17 5Z', '#f3c94a') + p('M-8-3 0 7M0-8 7 3M-9 6 6-9', '', T),
    peas: dots([[-9, 2], [0, -6], [9, 1], [0, 7]], 6, '#85bd5b'),
    broccoli: p('M-3 14-4 2H4L3 14Z', '#cfe0a6') + c(-8, -2, 7, '#5f9c50') + c(8, -2, 7, '#5f9c50') + c(0, -8, 8, '#6aa85a'),
    cauli: p('M-3 14-4 2H4L3 14Z', '#dbe6bb') + c(-8, -2, 7, '#fbf5e4') + c(8, -2, 7, '#fbf5e4') + c(0, -8, 8, '#fffaf0'),
    radish: c(0, 0, 14, '#fff') + c(0, 0, 9, '#f2f4ee', T) + p('M-6 0h12M0-6V6', '', ' stroke="#cfd8d0" stroke-width="1.6"'),
    sprouts: p('M-14 10C-10-2-4 2-2-10M-3 12C0 2 6 4 6-8M8 11C9 4 14 2 14-5', '', ' stroke-width="5"') + p('M-14 10C-10-2-4 2-2-10M-3 12C0 2 6 4 6-8M8 11C9 4 14 2 14-5', '', ' stroke="#fbf8ea" stroke-width="2.4"') + dots([[-2, -11], [6, -9], [14, -6]], 3.4, '#e7cf62'),
    mushroom: p('M-5 1-4 13H4L5 1Z', '#f7ead6') + p('M-16 2C-15-15 15-15 16 2Z', '#a9764b'),
    ampalaya: p('M-18 4C-12-9 6-13 18-5 12 9-8 13-18 4Z', '#6da04f') + p('M-10-2C-4-6 4-7 11-5M-10 5C-3 5 5 3 11 0', '', ' stroke="#c7dfa1" stroke-width="2.6" stroke-dasharray="3 3"'),
    citrus: c(0, 0, 13.5, '#7fb24a') + c(0, 0, 9.5, '#f6d766', T) + p('M-9 0H9M0-9V9M-6-6 6 6M6-6-6 6', '', ' stroke="#fff6cf" stroke-width="1.6"'),
    lemon: c(0, 0, 14, '#f0c93c') + c(0, 0, 10, '#fbeea2', T) + p('M-9 0H9M0-9V9M-6-6 6 6M6-6-6 6', '', ' stroke="#e6bd2f" stroke-width="1.6"'),
    pine: c(0, 0, 15, '#f3c646') + c(0, 0, 4.5, '#fdf3cf', T) + p('M0-14v7M0 7v7M-14 0h7M7 0h7', '', T),
    apple: p('M0-7C5-13 16-10 14 1 13 11 5 16 0 13-5 16-13 11-14 1-16-10-5-13 0-7Z', '#d9503f') + p('M0-7C0-12 2-15 5-16', ''),
    saba: p('M-16-6C-8 5 6 7 16-3L15 5C6 15-10 12-17 0Z', '#f1cc57'),
    mango: p('M-15 5C-15-9 4-16 12-9 19-2 10 13-3 13-10 14-15 11-15 5Z', '#f5b23e'),
    guava: c(0, 0, 14, '#a9cf6e') + c(0, 0, 9.5, '#f4a49b', T) + dots([[-3, -2], [3, -2], [0, 4]], 1.5, '#fbe5d3', N),
    melon: p('M-17-6H17C15 10-15 10-17-6Z', '#e5564c') + p('M-17-6C-15 10 15 10 17-6', '', ' stroke="#4f8f4a" stroke-width="4"'),
    coco: p('M-15-3C-15 16 15 16 15-3Z', '#8a5a38') + e(0, -3, 15, 7, '#fffdf6'),
    flakes: p('M-13 6-8-4M-5 9-3-3M4 8 5-6M12 7 10-5M-10-9-2-8M4-11 12-9', '', ' stroke-width="5.5"') + p('M-13 6-8-4M-5 9-3-3M4 8 5-6M12 7 10-5M-10-9-2-8M4-11 12-9', '', ' stroke="#fff8e8" stroke-width="2.6"'),
    rice: p('M-18 9C-17-8-8-14 0-14S17-8 18 9Z', '#fff') + p('M-9 1-6-3M-1-6 3-8M6 2 9-1M-2 4 2 2', '', ' stroke="#b9c3cb" stroke-width="2.4"'),
    grains: p('M-12 4-7 0M-5-7 0-10M2 3 7-1M8-7 12-10M-3 10 2 7M9 9 13 5M-14-5-10-8', '', ' stroke-width="6"') + p('M-12 4-7 0M-5-7 0-10M2 3 7-1M8-7 12-10M-3 10 2 7M9 9 13 5M-14-5-10-8', '', ' stroke="#fff" stroke-width="3"'),
    oats: dots([[-10, 2], [-2, -8], [8, -4], [10, 6], [-1, 6]], 5, '#ead3a3'),
    noodles: p('M-17 4C-12-12 12-12 17 4 11 14-11 14-17 4Z', '#f3dc98') + p('M-12 4C-8-5 6-6 9 2M-6 8C-3 0 4 0 5 6M-12-1C-5-10 8-9 13-1', '', ' stroke="#c79a3e" stroke-width="2"'),
    glass: p('M-17 4C-12-12 12-12 17 4 11 14-11 14-17 4Z', '#f7f3ea') + p('M-12 4C-8-5 6-6 9 2M-6 8C-3 0 4 0 5 6M-12-1C-5-10 8-9 13-1', '', ' stroke="#b9b3a4" stroke-width="2"'),
    macaroni: p('M-14-2C-12-12-2-10-3-2M2 6C4-4 14-3 12 6M-10 12C-8 3 0 4-1 11', '', ' stroke-width="8"') + p('M-14-2C-12-12-2-10-3-2M2 6C4-4 14-3 12 6M-10 12C-8 3 0 4-1 11', '', ' stroke="#f3dc98" stroke-width="4.4"'),
    bread: p('M-14 13V-2C-20-10-12-15 0-15S20-10 14-2V13Z', '#e7b878') + p('M-9 9V0C-13-6-8-10 0-10S13-6 9 0V9Z', '#fbeccf', T),
    bun: p('M-17 2C-16-14 16-14 17 2Z', '#e2ab63') + p('M-17 2H17C17 12-17 12-17 2Z', '#f3d6a2') + dots([[-6, -6], [1, -8], [8, -5]], 1.3, '#fff6df', N),
    siopao: p('M-16 9C-18-8-8-14 0-14S18-8 16 9C8 14-8 14-16 9Z', '#fffaf0') + p('M0-13V-6M0-12-6-7M0-12 6-7', '', T),
    roll: '<g transform="rotate(-18)">' + r(-18, -7, 36, 14, 6, '#e5b066') + p('M-10-7-5 7M2-7 7 7', '', T) + '</g>',
    fresh: '<g transform="rotate(-18)">' + r(-18, -8, 36, 16, 7, '#f4f3e6') + p('M-9 0H-2M3-2H10', '', ' stroke="#7fb35e" stroke-width="4"') + '</g>',
    patty: e(0, 2, 16, 10, '#b87a48') + p('M-9 0C-4-3 4-3 9 0', '', ' stroke="#e0ac78" stroke-width="2.2"'),
    fritter: p('M-16 3C-18-6-7-13 1-11 13-13 19-1 14 7 5 14-13 13-16 3Z', '#e8a24a') + p('M-7-2 0-5M4 4 9 1M-6 6-1 4', '', ' stroke="#fbe0aa" stroke-width="2.4"'),
    ball: dots([[-8, 4], [8, 4], [0, -7]], 8, '#c98d5c'),
    wballs: dots([[-8, 4], [8, 4], [0, -7]], 8, '#fdf7ea'),
    dumpling: p('M-16 10C-15-2-8-8-9-13L-3-9 0-14 3-9 9-13C8-8 15-2 16 10Z', '#f8e6b8') + c(0, -5, 3, '#ee8f3c', T),
    log: '<g transform="rotate(-12)">' + r(-20, -9, 36, 18, 9, '#c98d5c') + e(14, 0, 6, 9, '#eec79a') + c(14, 0, 2.4, '#ee8f3c', N) + '</g>',
    cake: p('M-17 2C-17-10 17-10 17 2V8C10 14-10 14-17 8Z', '#f2d28b') + p('M-17 2C-10 8 10 8 17 2', '', T),
    square: p('M-16-3 0-11 16-3V5L0 13-16 5Z', '#f4e3c0') + p('M-16-3 0 5 16-3M0 5v8', '', T),
    jelly: p('M-14-6-1-12 14-6V6L0 12-14 6Z', '#dcefe2', ' fill-opacity=".9"') + p('M-14-6 0 0 14-6M0 0v12', '', T),
    dough: p('M-18 9C-18-7-9-13 1-12 13-12 19-3 18 9 8 14-8 14-18 9Z', '#f7e8c8') + p('M-6-3C-2-6 4-6 8-3', '', T),
    wrapper: p('M-15-3 0-13 15-3 0 9Z', '#fbf1d9') + p('M-15 2 0 12 15 2', '', T),
    pita: e(0, 0, 18, 12, '#efd09b') + dots([[-7, -2], [4, 3], [6, -4]], 2, '#c99b58', N),
    chips: p('M-15 7-4-11M-7 11 5-9M3 12 13-7', '', ' stroke-width="8.5"') + p('M-15 7-4-11M-7 11 5-9M3 12 13-7', '', ' stroke="#f3cf73" stroke-width="4.8"'),
    crumbs: dots([[-11, 3], [-4, -6], [4, 2], [11, -4], [-2, 9], [10, 7]], 3, '#e3b870'),
    chick: dots([[-9, 3], [0, -6], [9, 2], [0, 8]], 6, '#e8c987'),
    mung: dots([[-9, 3], [0, -6], [9, 2], [0, 8], [-10, -6], [10, -7]], 4.4, '#7f9a4c'),
    lentil: dots([[-9, 3], [0, -6], [9, 2], [0, 8], [-10, -6], [10, -7]], 4.4, '#d98746'),
    nuts: dots([[-8, 3], [3, -6], [8, 6]], 5.6, '#c78f55'),
    sesame: p('M-10 2-8-1M-3-7-1-10M3 3 5 0M10-4 12-7M-4 9-2 6M9 9 11 6', '', ' stroke="#b98a43" stroke-width="4"'),
    pearls: dots([[-9, 3], [0, -6], [9, 2], [0, 8], [-9, -7], [10, -8]], 4.8, '#f4f8f8'),
    raisin: dots([[-8, 3], [3, -6], [8, 6]], 4.6, '#6b3b52'),
    butter: p('M-15-3 1-9 16-3V6L0 12-15 6Z', '#f8dc71') + p('M-15-3 0 3 16-3M0 3v9', '', T),
    cheese: p('M-16 8-16 0 14-11 16 8Z', '#f5cf62') + dots([[-6, 4], [7, 1]], 2.6, '#e2b03e', N),
    choc: r(-14, -10, 28, 20, 3, '#6d4430') + p('M0-10V10M-14 0H14', '', ' stroke="#a57a60" stroke-width="2"'),
    grass: p('M-15 13C-5 4 4-6 9-16M-9 15C0 6 9-3 16-11', '', ' stroke-width="6"') + p('M-15 13C-5 4 4-6 9-16M-9 15C0 6 9-3 16-11', '', ' stroke="#cfdc93" stroke-width="3"'),
    bay: p('M-15 9C-13-7 3-14 15-11 14 2 1 13-15 9Z', '#6f8f4f') + p('M-15 9 9-7', '', ' stroke="#d4e0b5" stroke-width="2"'),
    tama: p('M-17 5C-13-8-5-3-1-7 4-12 12-13 17-6 15 4 7 1 3 5-2 11-13 14-17 5Z', '#9a6a3f'),
    flower: p('M0 13C-14 8-13-6-7-13L0-6 7-13C13-6 14 8 0 13Z', '#f3b13c') + p('M0 13V0', '', T),
    langka: p('M-16 4C-13-10 4-15 15-9 17 4 6 13-6 12-13 12-16 9-16 4Z', '#f2c94f') + p('M-10 3C-4-4 4-6 10-5', '', ' stroke="#fbe9a8" stroke-width="2.6"') + e(-9, 6, 4, 3, '#c9974a', T),
    lato: p('M-10 14C-6 4-8-6-2-14M4 14C6 4 6-4 11-11', '', ' stroke="#4f8f4a"') + dots([[-10, 6], [-3, 1], [-9, -4], [1, -10], [3, 6], [11, 2], [5, -3]], 3.4, '#86bf6a'),
    pack: r(-13, -15, 26, 30, 4, '#f6efe0') + p('M-13-7h26', '', T) + p('M-5 5C-2-2 4-2 6 2', '', T)
  };
  // ── things poured or sprinkled from above ──
  var POUR = {
    soy: at(0, 0, 1, '<g transform="rotate(128)">' + r(-9, -10, 18, 32, 4, '#5a3626') + r(-4, -20, 8, 11, 2, '#c7473a') + r(-9, 0, 18, 11, 0, '#f4ead2', T) + '</g>'),
    vinegar: at(0, 0, 1, '<g transform="rotate(128)">' + r(-9, -10, 18, 32, 4, '#f3efdf') + r(-4, -20, 8, 11, 2, '#4d8f8a') + r(-9, 0, 18, 11, 0, '#d8e9d2', T) + '</g>'),
    oil: at(0, 0, 1, '<g transform="rotate(128)">' + r(-9, -10, 18, 32, 4, '#f2d36b') + r(-4, -20, 8, 11, 2, '#c98a2c') + '</g>'),
    water: p('M-14-13 14-6 6 14-14 8Z', '#dff0f6') + p('M-14-3 9 4 6 14-14 8Z', WATER, N) + p('M14-6 6 14-14 8-14-13Z', '') + p('M-15-8C-25-6-24 8-14 5', ''),
    milk: p('M-14-13 14-6 6 14-14 8Z', '#fff') + p('M-15-8C-25-6-24 8-14 5', ''),
    spoon: p('M10-6 27-20', '', ' stroke-width="7"') + p('M10-6 27-20', '', ' stroke="' + STEEL + '" stroke-width="3.4"') + e(0, 2, 13, 8, STEEL) + e(0, 0, 10, 4.6, '#fff', T)
  };
  var DRIP = { soy: '#5a3626', vinegar: '#e6e2c0', oil: '#e6bd4a', water: '#79bcd3', milk: '#fff', spoon: '#fff' };

  function flame(x, y, n) {
    var s = n === 0 ? 0.62 : n === 2 ? 1.25 : 0.95, o = '';
    [-34, -11, 12, 35].forEach(function (d) { o += at(x + d, y, s, p('M0 9C-8 9-9 1-5-4-4-1-2-1-2-3-3-8 0-12 2-14 2-8 9-4 8 3 7 7 4 9 0 9Z', '#f0843c', T) + p('M0 8C-4 8-4 3-1-1 2 1 5 7 0 8Z', '#fbd35a', N)); });
    return p('M' + (x - 62) + ' ' + (y + 11) + 'h124', '', ' stroke-width="4"') + o;
  }
  function steam(x, y) { return '<g stroke="#7f98a6" stroke-width="3" opacity=".75">' + [-26, 0, 26].map(function (d) { return p('M' + (x + d) + ' ' + y + 'c-7-7 6-11 0-19'); }).join('') + '</g>'; }
  function thermo(x, y) { return at(x, y, 1, '<g transform="rotate(24)">' + r(-2.4, 0, 4.8, 44, 2, STEEL) + c(0, -10, 15, '#fff') + p('M-9-5A11 11 0 0 1 2-20', '', ' stroke="#d9e1e6" stroke-width="4"') + p('M4-19A11 11 0 0 1 10-6', '', ' stroke="#4f9d5b" stroke-width="4"') + p('M0-10 6-15', '', ' stroke="#c7372f" stroke-width="2.6"') + '</g>'); }
  function clock(x, y, s) { return at(x, y, s || 1, c(0, 0, 21, '#fff') + p('M0-12V0L8 6', '', ' stroke-width="3.4"') + p('M0-18v2M0 16v2M-18 0h2M16 0h2', '', T)); }
  function spat(x, y) { return p('M' + x + ' ' + y + 'l34-54', '', ' stroke-width="9"') + p('M' + x + ' ' + y + 'l34-54', '', ' stroke="#c99a63" stroke-width="5"') + at(x, y, 1, e(-3, 5, 12, 7.5, '#c99a63')); }
  function put(list, spots, s) { // foods over the spots, back row first
    if (!list.length) return '';
    var o = spots.map(function (q, i) { return { q: q, f: list[i % list.length] }; }).sort(function (a, b) { return a.q[1] - b.q[1]; });
    return o.map(function (z, i) { return at(z.q[0], z.q[1], s, F[z.f] || '', (z.q[2] || 0)); }).join('');
  }
  function pour(k, x, y, y2) { return (k === 'spoon' ? dots([[x, y + 18], [x - 5, y + 27], [x + 5, y + 32]], 2, '#fff', T) : p('M' + (x - 15) + ' ' + (y + 13) + 'V' + y2, '', ' stroke="' + INK + '" stroke-width="7"') + p('M' + (x - 15) + ' ' + (y + 13) + 'V' + y2, '', ' stroke="' + DRIP[k] + '" stroke-width="3.6"')) + at(x, y, 1, POUR[k]); }

  var DEEP = [[118, 70, -10], [160, 58, 8], [202, 70, 12], [136, 88, 14], [182, 89, -12]];
  var WIDE = [[104, 84, -12], [140, 73, 10], [180, 73, -6], [214, 85, 14], [122, 102, 8], [160, 101, -10], [198, 102, 6]];
  var FLAT = [[112, 92, 0], [150, 84, 6], [190, 84, -6], [226, 93, 4], [132, 113, -4], [170, 112, 5], [209, 113, 0]];
  function pick(o, spots) { return o.f.length === 1 && o.one ? spots.slice(1, 4) : spots; }

  var S = {
    pan: function (o) {
      var liq = o.q ? LIQ[o.q] : '';
      return flame(160, 154, o.h) + p('M252 82 306 62', '', ' stroke-width="15"') + p('M252 82 306 62', '', ' stroke="#5b4636" stroke-width="9.5"') +
        p('M62 88C64 128 100 142 160 142S256 128 258 88Z', '#5d6d79') + e(160, 88, 98, 41, '#7a8b97') + e(160, 90, 87, 34, liq || '#46555f') + put(o.f, WIDE, 0.92) + (o.st ? spat(210, 100) : '') + (o.p ? pour(o.p, 96, 26, 82) : '');
    },
    pot: function (o) {
      var body = p('M76 70V124C76 146 244 146 244 124V70Z', STEEL) + p('M92 92V126M104 98V130', '', ' stroke="#dbe4ea" stroke-width="5"') + r(56, 84, 20, 12, 5, STEEL2) + r(244, 84, 20, 12, 5, STEEL2);
      if (o.l) { // lid tipped back so the food still shows
        return flame(160, 158, o.h) + at(160, 32, 1, e(0, 8, 84, 27, '#cfdae1') + e(0, 3, 62, 17, '#e3ebf0', T) + r(-10, -20, 20, 11, 5, '#5b4636')) + body + e(160, 72, 84, 32, STEEL2) + e(160, 75, 75, 26, LIQ[o.q || 'broth']) + put(o.f, [[120, 72, -8], [160, 66, 8], [200, 72, 10], [140, 86, 6], [181, 87, -8]], 0.8) + steam(270, 60);
      }
      return flame(160, 158, o.h) + body + e(160, 70, 84, 36, STEEL2) + e(160, 73, 75, 30, LIQ[o.q || 'broth']) + put(o.f, DEEP, 0.9) + (o.st ? spat(206, 82) : '') + (o.p ? pour(o.p, 82, 24, 66) : steam(o.st ? 128 : 160, 32));
    },
    oven: function (o) {
      return r(46, 12, 228, 154, 14, '#e9eef1') + p('M46 40H274', '') + dots([[72, 26], [92, 26]], 5, STEEL2) + r(126, 20, 68, 12, 4, '#31465e', T) + r(64, 50, 192, 104, 9, '#f7b765') + p('M64 72H256M64 138H256', '', ' stroke="#c77e33" stroke-width="2"') +
        p('M84 122 100 84H220L236 122Z', STEEL) + p('M96 117 108 90H212L224 117Z', o.q ? LIQ[o.q] : '#eef2f4', T) + put(o.f, [[124, 92, 0], [160, 90, 6], [197, 92, 0], [112, 109, -4], [146, 110, 4], [180, 110, -4], [212, 109, 4]], 0.74);
    },
    air: function (o) {
      return p('M84 14H214C228 14 232 26 232 40V160H66V40C66 26 70 14 84 14Z', '#4a5a66') + r(118, 26, 62, 16, 5, '#a9d6c7', T) + p('M58 88H240L230 150C228 160 70 160 68 150Z', '#5d6d79') + e(149, 90, 90, 32, '#7a8b97') + e(149, 93, 78, 25, '#39464f') +
        '<g stroke="#5d6d79" stroke-width="2">' + p('M80 88H218M76 98H222M110 74 104 114M149 69V118M188 74 194 114') + '</g>' + put(o.f, [[100, 90, 0], [134, 82, 6], [168, 82, -6], [200, 90, 4], [118, 104, -4], [151, 106, 5], [184, 104, 0]], 0.8) + r(132, 138, 34, 12, 6, '#22364f') +
        '<g stroke="#e07b3a" stroke-width="3.4">' + p('M256 60c8 8-8 14 0 22s-8 14 0 22M274 60c8 8-8 14 0 22s-8 14 0 22') + '</g>';
    },
    steam: function (o) {
      return flame(160, 160, o.h) + p('M84 116V136C84 150 236 150 236 136V116Z', STEEL) + p('M70 74V108C70 128 250 128 250 108V74Z', '#d9ad69') + p('M70 92C80 112 240 112 250 92', '', ' stroke="#a97c3c" stroke-width="2.4"') + e(160, 74, 90, 35, '#e9c889') + e(160, 77, 80, 29, '#f7e6bf', T) +
        '<g stroke="#cfa862" stroke-width="2">' + p('M100 62 92 94M124 54 118 102M148 50 146 106M172 50 174 106M196 54 202 102M220 62 228 94') + '</g>' + put(o.f, [[114, 76, -6], [150, 66, 6], [188, 68, -4], [212, 80, 6], [134, 92, 4], [174, 92, -6]], 0.88) + steam(160, 32);
    },
    bowl: function (o) {
      return e(160, 158, 60, 7, '#c5d5d3', N) + p('M70 72C72 128 116 156 160 156S248 128 250 72Z', '#e8f0f4') + p('M84 100C96 128 118 142 136 147', '', ' stroke="#fff" stroke-width="6"') + e(160, 72, 90, 36, '#d3dfe6') + e(160, 76, 79, 29, o.q ? LIQ[o.q] : '#c3d1d9', T) + put(o.f, [[112, 74, -8], [148, 63, 8], [188, 64, -4], [212, 78, 8], [134, 92, 6], [174, 92, -10]], 0.94) +
        (o.w ? '<g>' + p('M206 84 248 20', '', ' stroke-width="8"') + p('M206 84 248 20', '', ' stroke="' + STEEL + '" stroke-width="4"') + p('M212 72C186 78 178 100 188 104S216 96 212 72ZM212 72C198 84 192 98 188 104', '', ' stroke-width="2.4"') + '</g>' : o.st ? spat(206, 88) : '') + (o.p ? pour(o.p, 84, 22, 66) : '');
    },
    board: function (o) {
      return p('M52 122 84 58H272L252 122Z', '#d9a866') + p('M52 122V134H252V122M252 134 272 70V58', '#b98644') + p('M80 108H232M92 84H250', '', ' stroke="#c08e4c" stroke-width="2"') + put(o.f, [[110, 84, 0], [152, 80, 4], [194, 84, -4], [96, 108, 5], [138, 106, -5], [180, 109, 3]], 1) +
        at(236, 74, 1, '<g transform="rotate(38)">' + p('M-8-6V44C-2 42 6 34 6 18V-6Z', '#e6edf1') + r(-8, -40, 14, 35, 5, '#5b4636') + '</g>');
    },
    wrap: function (o) { // foods lined up on a wrapper, one finished roll beside it
      return p('M44 124 128 66 214 124 130 168Z', '#fbf1d9') + p('M80 124C96 104 156 104 178 124 156 140 100 140 80 124Z', '#eadfbd', T) + put(o.f, [[104, 121, 0], [130, 119, 8], [156, 122, -6]], 0.86) + p('M130 88C150 70 176 72 186 92', '', ' stroke="#1a7a75" stroke-width="4"') + p('M178 84 187 95 191 81', '', ' stroke="#1a7a75" stroke-width="4"') + at(250, 82, 1.7, F[o.k || 'roll']) + at(262, 124, 1.7, F[o.k || 'roll']);
    },
    shape: function (o) {
      var k = o.k || 'patty';
      return p('M44 134 74 76H262L284 134Z', STEEL) + p('M44 134V144H284V134', STEEL2) + p('M60 127 82 83H254L270 127Z', '#eef2f4', T) + put([k], [[108, 98, 0], [158, 98, 0], [208, 98, 0], [92, 120, 0], [146, 121, 0], [200, 121, 0]], 1.1) +
        at(232, 48, 1, p('M44-32C30-34 18-26 8-16L-14-4C-20 2-14 8-8 5L6-2C-2 8-6 14-12 20-14 27-6 29-2 24L14 10C24 12 36 6 46 2Z', '#f0c29a'));
    },
    blend: function (o) {
      return p('M118 128H202L212 164H108Z', '#4a5a66') + c(160, 147, 7, '#e2b04a') + p('M112 26H208L198 128H122Z', '#e6f1f5') + p('M116 66C132 58 146 74 162 66S192 60 204 66L198 128H122Z', o.q ? LIQ[o.q] : '#c9dba0', T) + r(108, 14, 104, 13, 5, '#5d6d79') + p('M208 40C238 40 236 96 202 98', '') + put(o.f, [[138, 88, 10], [178, 84, -10], [160, 110, 6]], 0.8);
    },
    chill: function (o) {
      return r(86, 8, 120, 158, 12, '#dfeaf0') + p('M86 58H206', '') + p('M98 26V44M98 72V104', '', ' stroke-width="5"') + r(112, 70, 82, 84, 6, '#f8fcfd', T) + p('M112 128H194', '', T) + p('M122 104H184C184 120 172 127 153 127S122 120 122 104Z', '#fff') + e(153, 104, 31, 9, o.q ? LIQ[o.q] : '#eadfca') + put(o.f.slice(0, 2), o.f.length > 1 ? [[141, 98, 0], [167, 99, 0]] : [[153, 98, 0]], 0.62) + '<g stroke="#4f97b5" stroke-width="3">' + p('M153 22V48M142 28 164 42M164 28 142 42') + '</g>' + clock(246, 112, 1.25);
    },
    rest: function (o) {
      return e(136, 132, 88, 22, '#fff') + e(136, 128, 62, 13, '#eef3f6', T) + put(o.f, o.f.length > 1 ? [[104, 112, 0], [136, 106, 0], [168, 112, 0]] : [[110, 114, 0], [160, 114, 0], [136, 104, 0]], 1.15) + clock(252, 66, 1.35);
    },
    // Leach: boil in plenty of water, then the water goes down the drain and is not kept.
    leach: function (o) {
      return at(6, 26, 0.62, flame(110, 158, 1) + p('M26 66V126C26 148 194 148 194 126V66Z', STEEL) + e(110, 66, 84, 34, STEEL2) + e(110, 69, 75, 28, WATER) + put(o.f, [[70, 66, -10], [112, 56, 8], [152, 68, 10], [90, 84, 12], [132, 84, -10]], 1) + steam(110, 26)) +
        p('M140 84H164M155 75 165 84 155 93', '', ' stroke="#1a7a75" stroke-width="4.5"') +
        p('M176 118H312V136C312 158 176 158 176 136Z', '#e8f0f4') + e(244, 118, 68, 15, '#cbd8df') + e(244, 122, 13, 5, '#5d6d79', T) +
        '<g stroke="#5fb0cb" stroke-width="4.5">' + p('M222 88V114M236 92V120M252 92V120M266 88V114') + '</g>' +
        p('M190 54C192 84 216 92 244 92S296 84 298 54Z', '#dfe7ec') + dots([[214, 72], [230, 78], [246, 80], [262, 77], [277, 71]], 2, INK, N) + e(244, 54, 55, 17, STEEL) + put(o.f, [[216, 50, -8], [244, 44, 8], [272, 50, 0], [230, 58, 6], [259, 58, -6]], 0.68);
    },
    drain: function (o) {
      return '<g stroke="#5fb0cb" stroke-width="5">' + p('M124 108V146M144 113V152M166 114V152M188 112V148') + '</g>' + p('M72 60C76 100 114 116 160 116S244 100 248 60Z', '#dfe7ec') + dots([[104, 90], [124, 99], [146, 104], [170, 104], [194, 99], [215, 90]], 2.6, INK, N) + r(44, 56, 28, 10, 5, STEEL2) + r(248, 56, 28, 10, 5, STEEL2) + e(160, 60, 90, 31, STEEL) + e(160, 63, 80, 25, '#eef2f4', T) + put(o.f, [[114, 58, -8], [150, 48, 8], [188, 50, -4], [210, 63, 6], [136, 74, 4], [174, 75, -8]], 0.94) + e(160, 160, 74, 8, '#a9d6e5', T);
    },
    rinse: function (o) {
      return p('M188 6H234V22H206V36H186Z', STEEL2) + r(212, 0, 24, 8, 4, STEEL) + '<g stroke="#5fb0cb" stroke-width="5">' + p('M191 40V76M201 40V80') + '</g>' + p('M66 82C70 124 112 142 156 142S242 124 246 82Z', '#dfe7ec') + dots([[98, 112], [118, 122], [140, 128], [166, 128], [192, 122], [212, 112]], 2.6, INK, N) + e(156, 82, 90, 31, STEEL) + e(156, 85, 80, 25, '#eef2f4', T) + put(o.f, [[110, 80, -8], [146, 70, 8], [170, 86, -4], [206, 85, 6], [132, 96, 4]], 0.94) + '<g stroke="#5fb0cb" stroke-width="4">' + p('M130 146V160M156 148V164M182 146V160') + '</g>';
    },
    soak: function (o) {
      return S.bowl({ f: o.f, q: o.q || 'water' }) + clock(278, 40, 0.95);
    },
    squeeze: function (o) {
      return at(150, 44, 1.5, '<g transform="rotate(14)">' + (F[o.f[0]] || F.leaf) + '</g>') + p('M92 46C104 22 126 26 132 44L124 68C110 74 96 66 92 46ZM212 40C200 18 178 22 170 42L176 66C190 74 206 62 212 40Z', '#f0c29a') + '<g stroke="#5fb0cb" stroke-width="5">' + p('M140 78V100M152 82V108M164 78V100') + '</g>' + p('M88 116C92 146 120 160 152 160S212 146 216 116Z', '#e8f0f4') + e(152, 116, 64, 17, '#d3dfe6') + e(152, 119, 55, 12, WATER, T);
    },
    dough: function (o) {
      return e(160, 140, 118, 24, '#fff', N) + at(126, 104, 2.5, F.dough) + '<g transform="translate(218 104) rotate(-34)">' + r(-34, -11, 68, 22, 9, '#d9a866') + r(-52, -5, 18, 10, 5, '#b98644') + r(34, -5, 18, 10, 5, '#b98644') + '</g>';
    },
    brush: function (o) {
      return p('M40 138 68 86H232L260 138Z', STEEL) + p('M56 131 78 92H222L244 131Z', '#eef2f4', T) + put(o.f, [[106, 104, 0], [152, 103, 4], [196, 105, -4], [90, 122, 3], [136, 124, -4], [184, 124, 4]], 1.05) + '<g transform="translate(214 74) rotate(-52)">' + r(6, -5, 74, 10, 5, '#c99a63') + r(-4, -9, 14, 18, 2, STEEL2) + p('M-4-9C-16-9-24-3-28 4-20 8-10 9-4 9Z', '#e2a13c') + '</g>';
    },
    mince: function (o) { return S.board(o); },
    measure: function (o) { // one measured spoon: all the salt or sauce there is
      return at(98, 78, 2.5, '<g transform="rotate(8)">' + r(-9, -14, 18, 36, 4, o.q ? LIQ[o.q] : '#f3efdf') + r(-4, -23, 8, 10, 2, '#1a7a75') + r(-9, 0, 18, 12, 0, '#fff', T) + '</g>') + p('M208 108 290 66', '', ' stroke-width="13"') + p('M208 108 290 66', '', ' stroke="' + STEEL + '" stroke-width="8"') + e(188, 116, 40, 25, STEEL) + e(188, 111, 32, 16, o.q ? LIQ[o.q] : '#fff', T);
    },
    drizzle: function (o) { // a finished dish with something added on top
      return e(150, 136, 112, 28, '#fff') + e(150, 131, 82, 17, '#eef3f6', T) + put(o.m && o.m.length ? o.m : ['rice'], [[110, 118, 0], [152, 110, 0], [193, 118, 0]], 1.2) + put(o.f, [[96, 52, -10], [138, 40, 8], [180, 50, -8]].slice(0, Math.max(2, o.f.length)), 1.05) + '<g stroke="#1a7a75" stroke-width="3.6">' + p('M96 76V90M138 66V82M180 74V88') + '</g>' + (o.p ? at(248, 46, 1.35, POUR[o.p]) : '');
    },
    citrus: function (o) {
      return e(150, 138, 112, 27, '#fff') + e(150, 133, 82, 16, '#eef3f6', T) + put(o.m && o.m.length ? o.m : ['rice'], [[108, 120, 0], [152, 112, 0], [195, 120, 0]], 1.2) + at(154, 44, 1.75, F[o.f[0] || 'citrus'], 16) + '<g fill="#f2cf4a" stroke-width="1.6">' + [[146, 80], [160, 88], [150, 97]].map(function (q) { return '<path d="M' + q[0] + ' ' + q[1] + 'c-5 7-4 10 0 10s5-3 0-10Z"/>'; }).join('') + '</g>';
    },
    plate: function (o) {
      return e(160, 102, 128, 58, '#fff') + e(160, 100, 94, 40, '#eef3f6', T) + (o.r ? at(118, 86, 1.75, F.rice) : '') + put(o.f, o.r ? [[176, 84, 0], [212, 98, 0], [172, 116, 0], [134, 120, 0]].slice(0, Math.max(3, o.f.length)) : [[112, 92, 0], [160, 82, 0], [208, 92, 0], [138, 114, 0], [184, 115, 0]], 1.15);
    },
    soup: function (o) {
      return e(160, 156, 74, 9, '#c5d5d3', N) + p('M66 74C70 126 112 152 160 152S250 126 254 74Z', '#2f7f7b') + p('M80 98C92 124 112 138 130 143', '', ' stroke="#7fb9b2" stroke-width="5"') + e(160, 74, 94, 37, '#eef5f4') + e(160, 77, 83, 30, LIQ[o.q || 'broth'], T) + put(o.f, [[110, 74, -8], [148, 63, 8], [190, 65, -4], [212, 80, 8], [134, 92, 6], [176, 93, -10]], 0.94);
    },
    cup: function (o) {
      return e(160, 160, 40, 6, '#c5d5d3', N) + p('M112 30H208L196 148C194 158 126 158 124 148Z', '#eaf4f7') + p('M116 62H204L196 146C194 154 126 154 124 146Z', LIQ[o.q || 'cream'], T) + put(o.f, [[140, 66, 0], [178, 68, 0], [160, 92, 6], [142, 116, -6], [178, 118, 6]], 0.8) + p('M190 58 222 10', '', ' stroke-width="7"') + p('M190 58 222 10', '', ' stroke="' + STEEL + '" stroke-width="3.4"');
    },
    // Two plates side by side. Piece counts come from the recipe's own grams per plate.
    pair: function (o) {
      function one(x, n, white, label) {
        var spots = [[x + 24, 74, 0], [x + 44, 88, 0], [x + 18, 98, 0]].slice(0, n), s = '';
        if (o.b) s = p('M' + (x - 60) + ' 72C' + (x - 57) + ' 110 ' + (x - 30) + ' 126 ' + x + ' 126S' + (x + 57) + ' 110 ' + (x + 60) + ' 72Z', '#2f7f7b') + e(x, 72, 60, 27, '#eef5f4') + e(x, 74, 52, 21, LIQ[o.q || 'broth'], T) + put([o.f[0]], [[x + 6, 66, 0], [x + 26, 78, 0], [x - 2, 84, 0]].slice(0, n), 0.8) + (o.f[1] ? at(x - 26, 72, 0.8, F[o.f[1]]) : '') + (white ? at(x + 30, 60, 0.6, F.white) : '');
        else s = e(x, 86, 70, 38, '#fff') + e(x, 85, 53, 27, '#eef3f6', T) + (o.r ? at(x - 24, 76, 1.15, F.rice) : o.f[1] ? at(x - 26, 76, 0.95, F[o.f[1]]) : '') + (o.r && o.f[1] ? at(x - 16, 101, 0.72, F[o.f[1]]) : '') + put([o.f[0]], spots, 0.86) + (white ? at(x + 4, 62, 0.62, F.white) : '');
        return s + '<text x="' + x + '" y="154" text-anchor="middle" stroke="none" fill="' + INK + '" font-family="Inter,system-ui,sans-serif" font-weight="700" font-size="14">' + label + '</text>';
      }
      return one(82, o.n[0], 0, 'Pre-dialysis') + one(238, o.n[1], o.x, 'Dialysis');
    }
  };

  var cache = {};
  function draw(key) {
    if (cache[key]) return cache[key];
    var a = key.split(';'), o = { f: (a[1] || '').split(',').filter(Boolean), h: 1 };
    (a[2] || '').split(' ').forEach(function (k) {
      if (!k) return; var h = k.charAt(0), v = k.slice(1);
      if (h === 'f') o.h = +v; else if (h === 'q') o.q = v; else if (h === 'p') o.p = v; else if (h === 'k') o.k = v; else if (h === 'm') o.m = v.split('+'); else if (h === 'n') o.n = [+v.charAt(0), +v.charAt(1)];
      else if (h === 's') o.st = 1; else o[h] = 1;
    });
    if (!S[a[0]]) return '';
    return (cache[key] = '<svg viewBox="0 0 320 172" aria-hidden="true" focusable="false"><g stroke="' + INK + '" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none">' + S[a[0]](o) + (o.t ? thermo(286, 40) : '') + '</g></svg>');
  }
  window.RCMCookPics = { draw: draw, scenes: Object.keys(S), foods: Object.keys(F), steps: /*STEPS*/{}/*END*/ };
})();
