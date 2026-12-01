#!/usr/bin/env python3
"""Build home-preview.html: the homepage with the scroll-craft scroll treatment (Dec 2 2026).

A PREVIEW for Dr. Rivero to try before anything replaces the live homepage. It reads
index.html and applies presentation-only edits, so the words, numbers, links, images,
section order, the HOME-PROOF block and the reach figures stay exactly as on index.html.
Re-run it after index.html changes:

    python3 tools/home/build_home_preview.py           # write home-preview.html
    python3 tools/home/build_home_preview.py --check   # exit 1 if home-preview.html is stale

Rules the treatment follows (CLAUDE.md "Performance rules", "Appearance themes"):
- Only transform and opacity move. Static clip-paths only (never animated).
- Geometry is measured on load / resize / ResizeObserver, never in the scroll handler;
  the scroll handler runs once per frame and only writes styles that changed.
- Everything is visible with JavaScript off. The hidden "before" states exist only under
  html.sc-motion, which a head script sets before first paint when the reader has not asked
  for reduced motion and is not on the E-paper theme. A failsafe removes it if the engine
  does not start.
- Infinite CSS loops (hero light, waves, live ping) pause while their section is off screen;
  the live counter only ticks while visible.

The page is noindex with the homepage canonical, so it stays out of sitemap.xml
(generate_sitemap.py skips noindex pages) and out of every search index and offline list.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "index.html"
OUT = ROOT / "home-preview.html"

HEAD_FLAG = """<!-- SC-PREVIEW-FLAG --><script>(function(){var d=document.documentElement;d.classList.add('sc-js');try{if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&d.getAttribute('data-shade')!=='epaper')d.classList.add('sc-motion');}catch(e){}
addEventListener('load',function(){setTimeout(function(){if(!window.__scReady)d.classList.remove('sc-motion');},1500);});})();</script><!-- /SC-PREVIEW-FLAG -->"""

CSS = r"""<style id="sc-home-css">
/* scroll-craft preview (Dec 2 2026). Hidden "before" states exist only under html.sc-motion. */
:root{--sc-e:cubic-bezier(.23,1,.32,1)}
@keyframes scRise{from{opacity:0;transform:translate3d(0,14px,0)}}
@keyframes scSide{from{opacity:0;transform:translate3d(22px,0,0)}}
/* Hero: the photo plate, the light and the copy separate into depth */
.sc-plate{display:none}
html.sc-motion .rcm-hero{background-image:none;background-color:#0d1934;overflow:clip}
html.sc-motion .sc-plate{display:block;position:absolute;inset:0;z-index:0;pointer-events:none;will-change:transform;
  background:linear-gradient(103deg,rgba(11,20,42,0.94) 0%,rgba(13,25,52,0.78) 42%,rgba(13,25,52,0.42) 100%),url('images/hero-atmos-1600.webp') center/cover no-repeat}
@media (max-width:900px){html.sc-motion .sc-plate{background-image:linear-gradient(103deg,rgba(11,20,42,0.94) 0%,rgba(13,25,52,0.84) 42%,rgba(13,25,52,0.72) 100%),url('images/hero-atmos-900.webp')}}
html.sc-motion :is(.rcm-hero-anim,.rcm-hero-mid,.rcm-hero-foot){will-change:transform,opacity}
.rcm-hero.sc-off :is(.rha-orb,.rha-waves,.rcm-scrolldot),.rcm-live.sc-off .rcm-live-ping{animation-play-state:paused}
/* Staggered arrivals (fire once) */
html.sc-motion :is(.rcm-stats-grid,.rcm-spec-grid,.rcm-pillars).reveal{opacity:1;transform:none}
html.sc-motion :is(.rcm-stats-grid,.rcm-spec-grid,.rcm-pillars).reveal:not(.is-visible)>*{opacity:0}
html.sc-motion .rcm-audience-inner.is-visible .pathway-tile,
html.sc-motion :is(.rcm-stats-grid,.rcm-spec-grid).is-visible>*,
html.sc-motion .hp.is-visible .hp-cell{animation:scRise .62s var(--sc-e) backwards}
html.sc-motion .rcm-pillars.is-visible>*{animation:scSide .62s var(--sc-e) backwards}
html.sc-motion :is(.rcm-audience-row,.rcm-stats-grid,.rcm-spec-grid,.rcm-pillars,.hp-grid,.rcm-cards-grid,.rcm-stack-col)>:nth-child(2){animation-delay:60ms}
html.sc-motion :is(.rcm-audience-row,.rcm-stats-grid,.rcm-spec-grid,.rcm-pillars,.hp-grid,.rcm-cards-grid,.rcm-stack-col)>:nth-child(3){animation-delay:120ms}
html.sc-motion :is(.rcm-audience-row,.rcm-stats-grid,.rcm-spec-grid,.rcm-pillars,.hp-grid,.rcm-cards-grid,.rcm-stack-col)>:nth-child(4){animation-delay:180ms}
html.sc-motion :is(.rcm-audience-row,.rcm-stats-grid,.rcm-spec-grid,.rcm-pillars,.hp-grid,.rcm-cards-grid,.rcm-stack-col)>:nth-child(5){animation-delay:240ms}
html.sc-motion :is(.rcm-audience-row,.rcm-stats-grid,.rcm-spec-grid,.rcm-pillars,.hp-grid,.rcm-cards-grid,.rcm-stack-col)>:nth-child(6){animation-delay:300ms}
html.sc-motion :is(.rcm-spec-grid,.hp-grid)>:nth-child(7){animation-delay:360ms}
html.sc-motion :is(.rcm-spec-grid,.hp-grid)>:nth-child(8){animation-delay:420ms}
html.sc-motion .rcm-spec-grid>:nth-child(9){animation-delay:480ms}
/* Phones: the converging cards and the six words arrive in sequence (no pin below 760px) */
@media (max-width:759px){
  html.sc-motion :is(.rcm-cards-grid,.rcm-stack-col):not(.sc-in)>*{opacity:0}
  html.sc-motion :is(.rcm-cards-grid,.rcm-stack-col).sc-in>*{animation:scRise .62s var(--sc-e) backwards}
}
/* Scroll-driven elements: the engine writes their transform/opacity, so the reveal fade stands down */
html.sc-motion .sc-driven.reveal{opacity:1;transform:none;transition:none}
html.sc-motion :is(.rcm-door,.rcm-tool-card,.rcm-live-tag,.rcm-live-num,.rcm-live-p,.rcm-why-btn,.rcm-live-glow){will-change:transform,opacity}
/* Live estimate: a held breath. The stage pins while the light grows behind the number. */
.sc-live-stage{position:relative}
html.sc-motion .rcm-live{height:220vh;padding:0;overflow:clip}
html.sc-motion .sc-live-stage{position:sticky;top:0;min-height:100vh;min-height:100svh;display:flex;align-items:center;justify-content:center;padding:clamp(74px,12vw,140px) 22px}
.rcm-live.sc-focus :is(.rcm-live-tag,.rcm-live-num,.rcm-live-p,.rcm-why-btn,.rcm-why-panel){opacity:1!important;transform:none!important}
/* Reach: bars grow by transform (width is set once, never animated) */
.rcm-bar-fill{width:attr(data-tw type(<percentage>),0%);transform-origin:0 50%}
html.sc-motion .rcm-bars-card:not(.sc-grow) .rcm-bar-fill{transform:scaleX(0)}
html.sc-motion .rcm-bars-card.sc-grow .rcm-bar-fill{transition:transform 1.05s var(--sc-e)}
.rcm-bars-card.sc-grow .rcm-bar-row:nth-child(2) .rcm-bar-fill{transition-delay:55ms}
.rcm-bars-card.sc-grow .rcm-bar-row:nth-child(3) .rcm-bar-fill{transition-delay:110ms}
.rcm-bars-card.sc-grow .rcm-bar-row:nth-child(4) .rcm-bar-fill{transition-delay:165ms}
.rcm-bars-card.sc-grow .rcm-bar-row:nth-child(5) .rcm-bar-fill{transition-delay:220ms}
.rcm-bars-card.sc-grow .rcm-bar-row:nth-child(6) .rcm-bar-fill{transition-delay:275ms}
.rcm-bars-card.sc-grow .rcm-bar-row:nth-child(7) .rcm-bar-fill{transition-delay:330ms}
.rcm-bars-card.sc-grow .rcm-bar-row:nth-child(8) .rcm-bar-fill{transition-delay:385ms}
.rcm-bars-card.sc-grow .rcm-bar-row:nth-child(9) .rcm-bar-fill{transition-delay:440ms}
/* Reach: the readers' map is uncovered west to east as it scrolls into view */
html.sc-motion .rcm-thanks-map{position:relative;background:inherit}
.sc-map-cover{display:none}
html.sc-motion .sc-map-cover{display:block;position:absolute;inset:0;background:inherit;transform-origin:100% 50%;pointer-events:none;will-change:transform}
/* Closing: the page inverts to navy under an upward chevron and holds (transform wipe, static chevron) */
.sc-wipe{display:none}
html.sc-motion .rcm-closing-stack{position:relative;overflow:hidden}
html.sc-motion .sc-wipe{display:block;position:absolute;left:0;right:0;top:0;height:130%;pointer-events:none;
  clip-path:polygon(0 0,100% 0,100% 100%,50% 76.923%,0 100%);transform:translate3d(0,-100%,0);will-change:transform}
html.sc-motion .sc-wipe>.rcm-closing-layer--dark{position:absolute;left:0;right:0;top:0;height:76.923%;will-change:transform}
html.sc-motion .rcm-closing.sc-focus .sc-wipe{opacity:0}
/* Signature: the filtration thread fills down the left edge and marks each section passed */
.sc-thread{display:none}
html.sc-motion .sc-thread{display:block;position:fixed;left:6px;top:72px;bottom:28px;width:3px;z-index:40;pointer-events:none;border-radius:3px;background:rgba(120,134,156,.30)}
.sc-thread-fill{position:absolute;inset:0;border-radius:3px;background:linear-gradient(180deg,#1A6B72,#3f9aa1 55%,#F0A94A);transform-origin:50% 0;transform:scaleY(0);will-change:transform}
.sc-thread-drop{position:absolute;left:-3px;top:-4.5px;width:9px;height:9px;border-radius:50%;background:#F0A94A;box-shadow:0 0 0 3px rgba(240,169,74,.28);will-change:transform}
.sc-thread-mark{position:absolute;left:-2.5px;width:8px;height:8px;margin-top:-4px;border-radius:50%;background:#FBFAF7;box-shadow:0 0 0 1.5px rgba(120,134,156,.55)}
.sc-thread-mark::after{content:"";position:absolute;inset:1.5px;border-radius:50%;background:#1A6B72;opacity:0;transform:scale(.4);transition:opacity .3s var(--sc-e),transform .3s var(--sc-e)}
.sc-thread-mark.on::after{opacity:1;transform:none}
html[data-theme~="dark"] .sc-thread{background:rgba(160,176,200,.24)}
html[data-theme~="dark"] .sc-thread-mark{background:#0f1724;box-shadow:0 0 0 1.5px rgba(160,176,200,.5)}
html[data-theme~="dark"] .sc-thread-mark::after{background:#6cc5cc}
@media print{.sc-thread,.sc-wipe,.sc-map-cover{display:none!important}}
/* AA fixes for three homepage texts the theme audit could not see on index.html (they sat behind the scroll reveal) */
.rcm-reach-num-label{color:#5d6778}
html[data-theme~="dark"] .rcm-thanks-sign{color:#eef3fa!important}
html[data-theme~="dark"] .hp-apps a{background:#1a2535;border-color:#3a4a63;color:#eef3fa}
html[data-theme~="dark"] .hp-apps small{color:#c3ccd9}
</style>"""

ENGINE = r"""<script id="sc-home-js">
/* scroll-craft preview engine (Dec 2 2026). Geometry is cached; the scroll handler only reads scrollY. */
(function(){
  var d = document.documentElement, W = window;
  W.__scReady = 1;
  var Q = function(s, r){ return (r || document).querySelector(s); };
  var QA = function(s, r){ return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var cl = function(x){ return x < 0 ? 0 : x > 1 ? 1 : x; };
  var lerp = function(a, b, t){ return a + (b - a) * t; };
  var ease = function(x){ return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  var mqR = W.matchMedia('(prefers-reduced-motion: reduce)');
  var motion = false, vh = 0, vw = 0, maxS = 1, G = {}, all = [];
  function set(el, k, v){ if (!el) return; var c = el.__sc; if (!c){ c = el.__sc = {}; all.push(el); } if (c[k] === v) return; c[k] = v; el.style[k] = v; }
  function unset(list){ list.forEach(function(el){ var c = el && el.__sc; if (!c) return; for (var k in c) el.style[k] = ''; el.__sc = {}; }); }
  function cls(el, c, on){ if (el && el.classList.contains(c) !== on) el.classList.toggle(c, on); }
  function top(el){ var t = 0, e = el; while (e){ t += e.offsetTop; e = e.offsetParent; } return { t: t, h: el.offsetHeight }; }

  var hero = Q('.rcm-hero'), plate = Q('.sc-plate'), hAnim = Q('.rcm-hero-anim'), hMid = Q('.rcm-hero-mid'), hFoot = Q('.rcm-hero-foot');
  var cwrap = Q('#converge-wrap'), cards = QA('[data-card]'), chead = Q('#converge-headline'), payoff = Q('#converge-payoff');
  var swrap = Q('#stack-wrap'), words = QA('[data-stackword]');
  var live = Q('.rcm-live'), glow = Q('.rcm-live-glow'), lTag = Q('.rcm-live-tag'), lNum = Q('.rcm-live-num'), lP = Q('.rcm-live-p'), lBtn = Q('#rcm-why-btn');
  var doors = Q('.rcm-doors-section'), dP = Q('.rcm-door-patient'), dC = Q('.rcm-door-clinician');
  var tools = Q('.rcm-tools'), tGrid = Q('.rcm-tools-grid'), tCards = QA('.rcm-tool-card');
  var map = Q('.rcm-thanks-map'), barCard = Q('#bars-card'), bars = QA('.rcm-bar-fill');
  var close = Q('#closing-cta'), wipe = Q('.sc-wipe'), dark = Q('[data-chevron]');
  var thread = Q('.sc-thread'), tFill = Q('.sc-thread-fill'), tDrop = Q('.sc-thread-drop');
  var secs = [hero, Q('#audience'), cwrap, swrap, live, doors, Q('#library'), tools, Q('.rcm-evidence'), Q('.rcm-reach'), close].filter(Boolean);
  [dP, dC, tGrid, Q('.rcm-live-inner')].forEach(function(e){ if (e) e.classList.add('sc-driven'); });

  /* bar lengths are set once in every mode (the live page left them at 0 under reduced motion) */
  bars.forEach(function(b){ if (b.dataset.tw) b.style.width = b.dataset.tw; });

  /* decorative nodes the engine owns */
  var cover = null;
  if (map){ cover = document.createElement('span'); cover.className = 'sc-map-cover'; cover.setAttribute('aria-hidden', 'true'); map.appendChild(cover); }
  var marks = secs.map(function(){ var m = document.createElement('span'); m.className = 'sc-thread-mark'; if (thread) thread.appendChild(m); return m; });

  function measure(){
    vh = W.innerHeight; vw = W.innerWidth; maxS = Math.max(1, d.scrollHeight - vh);
    [['hero', hero], ['cw', cwrap], ['sw', swrap], ['live', live], ['doors', doors], ['tools', tools], ['map', map], ['close', close]]
      .forEach(function(p){ if (p[1]) G[p[0]] = top(p[1]); });
    G.secs = secs.map(function(s){ return top(s).t; });
    G.rail = thread && motion ? thread.offsetHeight : 0;
    marks.forEach(function(m, i){ set(m, 'transform', 'translate3d(0,' + (cl((G.secs[i] - vh * .5) / maxS) * G.rail).toFixed(1) + 'px,0)'); });
  }

  /* the existing converging-cards choreography, unchanged in look */
  function converge(p){
    var f = Math.max(.6, Math.min(1, vw / 1360));
    cards.forEach(function(c){
      var x = lerp(+c.dataset.sx, +c.dataset.gx, p) * f, y = lerp(+c.dataset.sy, +c.dataset.gy, p) * f, r = lerp(+c.dataset.sr, +c.dataset.gr, p);
      set(c, 'transform', 'translate(-50%,-50%) translate(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px) rotate(' + r.toFixed(2) + 'deg)');
      set(c, 'opacity', (.1 + .9 * cl((p - .04) / .62)).toFixed(3));
      set(c, 'zIndex', String(10 + Math.round(p * 6) * (+c.dataset.sr < 0 ? 1 : 0) + (+c.dataset.gy < 0 ? 1 : 2)));
    });
    set(chead, 'opacity', (1 - .9 * p).toFixed(3));
    set(chead, 'transform', 'translate(-50%,-50%) translateY(' + (-28 * p).toFixed(1) + 'px) scale(' + (1 - .1 * p).toFixed(3) + ')');
    var pp = cl((p - .5) / .5);
    set(payoff, 'opacity', pp.toFixed(3));
    set(payoff, 'transform', 'translate(-50%,0) translateY(' + (18 * (1 - pp)).toFixed(1) + 'px)');
  }
  function stack(p){
    var n = words.length || 1;
    words.forEach(function(w){
      var rv = cl(p * n - +w.dataset.i + .35);
      set(w, 'opacity', rv.toFixed(3));
      set(w, 'transform', 'translate3d(0,' + ((1 - rv) * 34).toFixed(1) + 'px,0) scale(' + (.94 + .06 * rv).toFixed(3) + ')');
    });
  }
  function near(g, pad){ var s = W.scrollY; return g && s + vh + (pad || 0) > g.t && s - (pad || 0) < g.t + g.h; }

  var ticking = false;
  function update(){
    ticking = false;
    if (!motion) return;
    var s = W.scrollY;
    /* hero depth: plate lags most, the light next, the copy rides the page and fades out */
    if (G.hero){
      var inH = s < G.hero.t + G.hero.h;
      cls(hero, 'sc-off', !inH);
      if (inH){
        var hp = cl((s - G.hero.t) / G.hero.h);
        set(plate, 'transform', 'translate3d(0,' + (s * .38).toFixed(1) + 'px,0) scale(' + (1 + .06 * hp).toFixed(3) + ')');
        set(hAnim, 'transform', 'translate3d(0,' + (s * .18).toFixed(1) + 'px,0)');
        var fo = (1 - .85 * cl((hp - .18) / .62)).toFixed(3);
        set(hMid, 'opacity', fo); set(hFoot, 'opacity', fo);
        set(hMid, 'transform', 'translate3d(0,' + (-s * .08).toFixed(1) + 'px,0)');
      }
    }
    if (vw >= 760){
      if (G.cw) converge(cl((s - G.cw.t) / Math.max(1, G.cw.h - vh)));
      if (G.sw) stack(cl((s - G.sw.t) / Math.max(1, G.sw.h - vh)));
    } else unset(cards.concat(words, [chead, payoff]));
    /* live estimate: the light grows behind the number; the line and the button arrive */
    if (G.live){
      var inL = near(G.live, 0);
      cls(live, 'sc-off', !inL);
      if (inL){
        var lp = cl((s - G.live.t) / Math.max(1, G.live.h - vh)), ge = cl((s - G.live.t + vh * .6) / (G.live.h - vh * .4));
        set(glow, 'transform', 'translate(-50%,-50%) scale(' + lerp(.5, 1.28, ease(ge)).toFixed(3) + ')');
        set(glow, 'opacity', lerp(.3, 1, cl(ge * 1.6)).toFixed(3));
        set(lNum, 'transform', 'translate3d(0,' + (22 * (1 - cl(lp / .2))).toFixed(1) + 'px,0) scale(' + lerp(.94, 1, cl(lp / .3)).toFixed(3) + ')');
        var a = cl((lp - .03) / .1), b = cl((lp - .1) / .1);
        set(lP, 'opacity', a.toFixed(3)); set(lP, 'transform', 'translate3d(0,' + (14 * (1 - a)).toFixed(1) + 'px,0)');
        set(lBtn, 'opacity', b.toFixed(3)); set(lBtn, 'transform', 'translate3d(0,' + (10 * (1 - b)).toFixed(1) + 'px,0)');
      }
    }
    /* two doors slide in from opposite sides and meet */
    if (G.doors){
      var q = ease(cl((s + vh - G.doors.t) / (vh * .75)));
      set(dP, 'transform', 'translate3d(' + (-(1 - q) * 56).toFixed(1) + 'px,0,0)'); set(dP, 'opacity', (.55 + .45 * q).toFixed(3));
      set(dC, 'transform', 'translate3d(' + ((1 - q) * 56).toFixed(1) + 'px,0,0)'); set(dC, 'opacity', (.55 + .45 * q).toFixed(3));
    }
    /* tool cards settle one after another as the band rises */
    if (G.tools){
      var tq = cl((s + vh - G.tools.t) / (vh * .85));
      tCards.forEach(function(c, i){
        var qi = ease(cl((tq - i * .14) / .5));
        set(c, 'transform', 'translate3d(0,' + ((1 - qi) * 46).toFixed(1) + 'px,0)'); set(c, 'opacity', (.55 + .45 * qi).toFixed(3));
      });
    }
    /* the readers' map is uncovered west to east; fully shown once the whole map is on screen */
    if (cover && G.map){
      var mq = cl((s + vh - G.map.t) / (G.map.h + vh * .1));
      set(cover, 'transform', 'scaleX(' + (1 - ease(mq)).toFixed(4) + ')');
    }
    /* closing: navy rises under an upward chevron and holds */
    if (wipe && G.close){
      var st = G.close.t - vh, en = Math.min(G.close.t - vh * .15, maxS), t = ease(cl((s - st) / Math.max(1, en - st))), H = G.close.h * 1.3;
      set(wipe, 'transform', 'translate3d(0,' + ((t - 1) * H).toFixed(1) + 'px,0)');
      set(dark, 'transform', 'translate3d(0,' + ((1 - t) * H).toFixed(1) + 'px,0)');
    }
    /* the filtration thread */
    if (thread){
      var tp = cl(s / maxS);
      set(tFill, 'transform', 'scaleY(' + tp.toFixed(4) + ')');
      set(tDrop, 'transform', 'translate3d(0,' + (tp * G.rail).toFixed(1) + 'px,0)');
      G.secs.forEach(function(y, i){ cls(marks[i], 'on', s >= y - vh * .5); });
    }
  }
  function req(){ if (!ticking){ ticking = true; requestAnimationFrame(update); } }

  /* staggered arrivals on phones */
  var io = 'IntersectionObserver' in W ? new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add(e.target === barCard ? 'sc-grow' : 'sc-in'); io.unobserve(e.target); } });
  }, { threshold: .15, rootMargin: '0px 0px -8% 0px' }) : null;
  [Q('.rcm-cards-grid'), Q('.rcm-stack-col'), barCard].forEach(function(e){ if (!e) return; if (io) io.observe(e); else e.classList.add(e === barCard ? 'sc-grow' : 'sc-in'); });

  /* keyboard: never leave a focused control under a fading cue or under the closing wipe */
  [[live, 'sc-focus'], [close, 'sc-focus']].forEach(function(p){
    if (!p[0]) return;
    p[0].addEventListener('focusin', function(){ p[0].classList.add(p[1]); });
    p[0].addEventListener('focusout', function(){ p[0].classList.remove(p[1]); });
  });

  /* flag pile (unchanged look); at rest without motion */
  var flagPile = Q('#flagpile');
  if (flagPile){
    var codes = ['us','ph','sg','de','br','cn','fr','gb','mx','vn','pl','it','in','jp','au','nl','ca','hk','tw','es','ch','kr','se','dk','no','is','my','ae','qa','np','gh','pt','ie','za'];
    var seed = 9, rnd = function(){ seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; }, FN = 30, flags = [], frag = document.createDocumentFragment();
    for (var i = 0; i < FN; i++){
      var size = Math.round(38 + rnd() * 20), left = (i + .5) / FN * 100 + (rnd() - .5) * 5, mound = Math.sin((i + .5) / FN * Math.PI) * 32, bottom = Math.round(rnd() * 22 + mound), rot = ((rnd() - .5) * 30).toFixed(1);
      var img = document.createElement('img');
      img.src = 'https://hatscripts.github.io/circle-flags/flags/' + codes[i % codes.length] + '.svg'; img.alt = ''; img.loading = 'lazy'; img.className = 'rcm-flag';
      img.style.cssText = 'width:' + size + 'px;height:' + size + 'px;left:' + left.toFixed(1) + '%;bottom:' + bottom + 'px;z-index:' + Math.round(60 - bottom / 2);
      img.dataset.rest = 'translateX(-50%) translateY(0) rotate(' + rot + 'deg)';
      flags.push(img); frag.appendChild(img);
    }
    flagPile.appendChild(frag);
    var dropped = false;
    var rest = function(){ flags.forEach(function(f){ f.style.transition = 'none'; f.style.opacity = '1'; f.style.transform = f.dataset.rest; }); };
    if (!d.classList.contains('sc-motion') || !io){ rest(); dropped = true; }
    else {
      flags.forEach(function(f){ f.style.transform = f.dataset.rest.replace('translateY(0)', 'translateY(-260px)'); });
      var fo2 = new IntersectionObserver(function(es){
        if (!es[0].isIntersecting) return; fo2.disconnect(); dropped = true;
        flags.forEach(function(f, k){ setTimeout(function(){ f.style.opacity = '1'; f.style.transform = f.dataset.rest; }, k * 42); });
      }, { threshold: .2 });
      fo2.observe(flagPile);
    }
  }

  function setMode(){
    var on = !mqR.matches && d.getAttribute('data-shade') !== 'epaper';
    if (on === motion && d.classList.contains('sc-motion') === on) return;
    motion = on; cls(d, 'sc-motion', on);
    if (!on){
      unset(all);
      QA('.sc-off').forEach(function(e){ e.classList.remove('sc-off'); });
      [Q('.rcm-cards-grid'), Q('.rcm-stack-col')].forEach(function(e){ if (e) e.classList.add('sc-in'); });
      if (barCard) barCard.classList.add('sc-grow');
      if (flagPile && !dropped){ dropped = true; rest(); }
    }
    measure(); req();
  }
  motion = d.classList.contains('sc-motion');
  setMode(); measure(); update();

  var rq = false;
  function remeasure(){ if (rq) return; rq = true; requestAnimationFrame(function(){ rq = false; measure(); update(); }); }
  W.addEventListener('scroll', req, { passive: true });
  W.addEventListener('resize', remeasure, { passive: true });
  W.addEventListener('load', remeasure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(remeasure);
  if ('ResizeObserver' in W) new ResizeObserver(remeasure).observe(document.body);
  if (mqR.addEventListener) mqR.addEventListener('change', setMode);
  new MutationObserver(setMode).observe(d, { attributes: true, attributeFilter: ['data-shade'] });
})();
</script>"""

LIVE_TICK_OLD = """  tick();
  setInterval(tick, 1000);"""
LIVE_TICK_NEW = """  tick();
  /* scroll-craft preview: the counter only ticks while it is on screen */
  var iv = 0;
  function on() { if (!iv) { tick(); iv = setInterval(tick, 1000); } }
  function off() { if (iv) { clearInterval(iv); iv = 0; } }
  if ('IntersectionObserver' in window) new IntersectionObserver(function(e){ e[0].isIntersecting ? on() : off(); }).observe(globalEl);
  else on();"""


def sub_once(s, old, new, label):
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"build_home_preview: expected 1 match for {label}, found {n}")
    return s.replace(old, new)


def build(src: str) -> str:
    s = src
    s = sub_once(s, '<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, follow">', "robots")
    s = sub_once(s, "<!-- /DESKTOP-PREPAINT -->", "<!-- /DESKTOP-PREPAINT -->\n" + HEAD_FLAG, "head flag")
    # hidden "before" states only when motion is on
    s = sub_once(s, "  .reveal { opacity: 0;", "  html.sc-motion .reveal { opacity: 0;", "reveal")
    s = sub_once(s, "  .reveal.is-visible { opacity: 1;", "  html.sc-motion .reveal.is-visible { opacity: 1;", "reveal visible")
    s = sub_once(s, "  .reveal.is-visible.delay-1 {", "  html.sc-motion .reveal.is-visible.delay-1 {", "delay-1")
    s = sub_once(s, "  .reveal.is-visible.delay-2 {", "  html.sc-motion .reveal.is-visible.delay-2 {", "delay-2")
    # converging cards: the pinned, absolutely placed layout only when motion is on
    old_conv = re.search(r"  @media \(min-width: 760px\) \{\n    \.rcm-converge-wrap \{ height: 220vh; \}.*?\n  \}\n", s, re.S)
    if not old_conv:
        raise SystemExit("build_home_preview: converge media block not found")
    block = old_conv.group(0)
    new_block = re.sub(r"(?m)^    \.", "    html.sc-motion .", block)
    s = s.replace(block, new_block, 1)
    s = sub_once(s, "  @media (min-width: 760px) { .rcm-stack-wrap { height: 290vh; } .rcm-stack-sticky { position: sticky; top: 0; min-height: 100vh; } }",
                 "  @media (min-width: 760px) { html.sc-motion .rcm-stack-wrap { height: 210vh; } html.sc-motion .rcm-stack-sticky { position: sticky; top: 0; min-height: 100vh; } }", "stack")
    s = sub_once(s, "width: 0%; transition: width 1.05s cubic-bezier(.2,.7,.3,1); }", "width: 0%; }", "bar width transition")
    s = sub_once(s, "pointer-events: none; will-change: clip-path; transition: clip-path 90ms linear; }", "pointer-events: none; }", "chevron clip-path")
    s = sub_once(s, "\n</head>", "\n" + CSS + "\n</head>", "css")
    # decorative nodes
    s = sub_once(s, '<section class="rcm-hero">\n', '<section class="rcm-hero">\n  <div class="sc-plate" aria-hidden="true"></div>\n', "plate")
    s = sub_once(s, '<main id="main">\n', '<main id="main">\n<div class="sc-thread" aria-hidden="true"><span class="sc-thread-fill"></span><span class="sc-thread-drop"></span></div>\n', "thread")
    s = sub_once(s, '<section class="rcm-live">\n', '<section class="rcm-live">\n<div class="sc-live-stage">\n', "live stage open")
    s = sub_once(s, "  </div>\n</section>\n\n<!-- ======================= TWO DOORS", "  </div>\n</div>\n</section>\n\n<!-- ======================= TWO DOORS", "live stage close")
    s = sub_once(s, '    <div class="rcm-closing-layer rcm-closing-layer--dark" data-chevron aria-hidden="true">',
                 '    <div class="sc-wipe" aria-hidden="true"><div class="rcm-closing-layer rcm-closing-layer--dark" data-chevron aria-hidden="true">', "wipe open")
    s = sub_once(s, "    </div>\n  </div>\n</section>\n\n</main>", "    </div></div>\n  </div>\n</section>\n\n</main>", "wipe close")
    # scripts: live counter only while visible; the scroll engine replaces the old per-frame layout reads
    s = sub_once(s, LIVE_TICK_OLD, LIVE_TICK_NEW, "live tick")
    m = re.search(r"<script>\n// ── SCROLL-DRIVEN MOTION.*?</script>", s, re.S)
    if not m:
        raise SystemExit("build_home_preview: scroll-driven motion script not found")
    s = s.replace(m.group(0), ENGINE, 1)
    s = sub_once(s, "<body>\n", "<body>\n<!-- Preview of the homepage scroll treatment (scroll-craft). Built from index.html by tools/home/build_home_preview.py; do not hand-edit. -->\n", "banner comment")
    return s


def main() -> int:
    out = build(SRC.read_text(encoding="utf-8"))
    if "--check" in sys.argv:
        cur = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if cur != out:
            print("home-preview.html is stale: run python3 tools/home/build_home_preview.py")
            return 1
        print("home-preview.html is current")
        return 0
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(out):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
