/* Site navigation menu for phones (renalcarematters.com, Nov 26 2026, Dr. Rivero).
 *
 * Edit THIS file, then run `python3 patch_site_nav.py`: it writes the fingerprinted copy
 * assets/site-nav.<hash>.js and points every page at it. Never link this unhashed file.
 *
 * Pages load the script synchronously right after </nav> inside <header class="site-header">,
 * so it runs before the header is painted (no layout shift). On screens up to 640 px wide the
 * row of links is replaced by a Menu button in the top-left corner that opens a grouped
 * dropdown (Learn / Broaden / Assess / Explore / Review). Wider screens get a category bar with the same groups as dropdowns. If the script fails
 * to load (an old saved page offline), the page keeps its scrolling row, so nothing breaks.
 */
(function () {
  "use strict";
  // Reject missing values before URL construction; String(null) becomes a real /null request.
  function validLink(value) {
    return typeof value === 'string' && value.trim() !== '' &&
      !/(^|[/?#=&])(?:null|undefined|none)(?=$|[/?#=&.]|%23)/i.test(value);
  }
  var scripts = document.getElementsByTagName("script");
  var me = document.currentScript || scripts[scripts.length - 1];
  var header = (me && me.closest && me.closest(".site-header")) || document.querySelector(".site-header");
  if (!header || header.getAttribute("data-rcm-nav")) return;
  var nav = header.querySelector(".header-nav");
  if (!nav) return;
  header.setAttribute("data-rcm-nav", "1");
  // Unique identity URLs bypass old bookmark/launcher artwork cached under legacy names.
  var careBase = "/brand/care-loop-v2/";
  Array.prototype.forEach.call(document.querySelectorAll('link[rel="icon"]'), function (link) {
    link.href = link.type === "image/svg+xml" ? careBase + "favicon.svg" :
      (link.type === "image/png" ? careBase + "favicon-" + (link.sizes.value === "16x16" ? "16" : "32") + ".png" : careBase + "master/favicon.ico");
  });

  var PHONE = "(max-width: 640px)";
  // Icon tiles in category colors (Dr. Rivero chose this style, Nov 26 2026).
  // Groups (Dr. Rivero, Nov 28 2026): HOME · LEARN (Academy with its tracks, Physiology, Atlas, Emergency Readiness with 4 links) ·
  // BROADEN (Guides, curated topics: New, Updated and one link per audience) · ASSESS (Drug Reference: Monographs,
  // Interaction Analyzer, Med Scheduler; Calculators; renamed from REVIEW Dec 8 2026) · EXPLORE (Handouts, moved here Dec 8 2026) · REVIEW (new Dec 8 2026: About, What's new = /updates, Feedback = /review, Help; How-to videos = /watch/, moved from Explore Dec 13 2026).
  // Colors: Learn teal, Broaden purple, Assess orange; Orient/Connect gold.
  var ITEMS = {
    reasoning: { label: "Renal Rounds", hint: "Work through a case, one decision at a time", icon: '<path d="M4 4h10v16H4zM14 8h6v12h-6M7 8h4M7 12h4M7 16h4M17 12h1M17 16h1"/>' },
    home:        { label: "Home",        hint: "Renal Care Matters",       icon: '<path d="M3.5 10.5 12 3.5l8.5 7V20a1 1 0 0 1-1 1H15v-6H9v6H4.5a1 1 0 0 1-1-1z"/>' },
    handouts:    { label: "Handouts & Booklets", two: 1, hint: "Printable, fillable handouts and booklets (PDF)", icon: '<path d="M6 3h8.5L19 7.5V20a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v5h5"/><path d="M12 11v6"/><path d="m9.5 14.5 2.5 2.5 2.5-2.5"/>' },   // Handouts (Dr. Rivero, Dec 1 2026)
    journal:     { label: "Journal Club", hint: "Appraise new kidney research before you use it", icon: '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H15l5 5v9.5a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18.5z"/><path d="M15 4v5h5"/><circle cx="10.5" cy="13.5" r="2.6"/><path d="m12.4 15.4 2.4 2.4"/>' },   // Journal Club (Dr. Rivero, Nov 30 2026)
    guides:      { label: "Guides",      hint: "Curated topics for patients and clinicians", icon: '<path d="M5 4.5A1.5 1.5 0 0 1 6.5 3H19v15H6.5A1.5 1.5 0 0 0 5 19.5z"/><path d="M5 19.5A1.5 1.5 0 0 0 6.5 21H19v-3"/><path d="M9 7.5h6M9 11h6"/>' },
    physiology:  { label: "Physiology",  hint: "A 13-part course",      icon: '<path d="M9.2 3C5.5 3 3.2 6.8 3.2 11.6S5.6 21 9.2 21c2.3 0 3.4-1.5 3.4-3.3 0-2-1.6-3-1.6-5.4s1.6-3.3 1.6-5.4C12.6 4.6 11.3 3 9.2 3z"/><path d="M11.4 12.4h4.8a3 3 0 0 1 3 3V21"/>' },
    atlas:       { label: "Atlas",       hint: "Illustrations, 3D models, real cases, videos",             icon: '<rect x="3" y="4.5" width="18" height="15" rx="2"/><circle cx="15.5" cy="9.5" r="1.6"/><path d="m3.5 17 5.2-5.2 4.3 4.3 2.5-2.5 5 5"/>' },
    calculators: { label: "Calculators", hint: "Clinical calculators",     icon: '<rect x="5" y="2.8" width="14" height="18.4" rx="2.2"/><path d="M8.5 6.8h7"/><path d="M8.6 11h.01M12 11h.01M15.4 11h.01M8.6 14.4h.01M12 14.4h.01M15.4 14.4h.01M8.6 17.8h.01M12 17.8h.01M15.4 17.8h.01" stroke-width="2.6"/>' },
    rxcheck:     { label: "Renal Rx Check", hint: "Renal dose & safety before you prescribe", icon: '<path d="M7 3.5h7.5L19 8v12.5H7z"/><path d="M14.5 3.5V8H19"/><path d="m10 14 2.2 2.2L16.5 12"/>' },   // Renal Rx Check (Dec 7 2026)
    labs:        { label: "Lab Interpreter", hint: "Read a lab report: typed values, PDF or photo", icon: '<path d="M9 3h6"/><path d="M10 3v6.2L4.8 18a2 2 0 0 0 1.7 3h11a2 2 0 0 0 1.7-3L14 9.2V3"/><path d="M7.5 15h9"/>' },   // Dec 8 2026
    nutrition:   { label: "Nutrition Tools", hint: "Diet prescription, recipes and food labels", icon: '<path d="M12 7c-1.5-2.5-6-2.5-7 1.5-.9 3.6 1.6 9.5 4.6 11.3 1 .6 1.6.2 2.4.2s1.4.4 2.4-.2c3-1.8 5.5-7.7 4.6-11.3C18 4.5 13.5 4.5 12 7z"/><path d="M12 7c0-2 1-3.5 3-4"/>' },   // Dec 8 2026
    drugs:       { label: "Drug Reference",  hint: "Philippine drug monographs",               icon: '<path d="M10.4 3.9a5 5 0 0 1 7.1 7.1l-6.9 6.9a5 5 0 0 1-7.1-7.1z"/><path d="m7 7.3 6.9 6.9"/>' },
    academy:     { label: "Academy",     hint: "Training for every role in kidney care", icon: '<path d="m2.5 9 9.5-4.8L21.5 9 12 13.8z"/><path d="M6.5 11.2v4.6c0 1.5 2.5 3 5.5 3s5.5-1.5 5.5-3v-4.6"/><path d="M21.5 9v5.5"/>' },
    arcade:      { label: "Renal Arcade", hint: "Three one-hand games with kidney learning", icon: '<rect x="3" y="6" width="18" height="13" rx="4"/><path d="M7 10v5M4.5 12.5h5M15.5 11h.01M18 14h.01"/>' },
    locator:     { label: "Kidney Care Finder", hint: "Find facilities, services and assistance near you", icon: '<path d="M3.2 14.4c1.8-1.3 4-1.7 6-1.2l3.3.9c.9.3 1.2 1.3.5 1.9-.4.4-1.1.5-1.7.3l-2.4-.6"/><path d="M3.6 19c2.9 1.4 6.7 1.3 9.4-.3l6.6-4.2c.7-.5.9-1.5.3-2.1-.5-.5-1.2-.5-1.8-.2l-3.3 2"/><path d="M13.07 3.37C11.65 2.99 10.33 4.42 9.82 6.32C9.31 8.22 9.74 10.11 11.16 10.5C12.27 10.79 13.39 10.41 13.63 9.54C13.84 8.75 13.07 8.12 13.31 7.25C13.54 6.38 14.52 6.22 14.73 5.42C14.96 4.55 14.18 3.66 13.07 3.37Z"/>' },
    apphub:      { label: "App Hub", hint: "Four free web apps for kidney care", icon: '<rect x="3.5" y="3.5" width="7" height="7" rx="1.8"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.8"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.8"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.8"/>' },   // App Hub (Dr. Rivero, Dec 6 2026)
    pathways:    { label: "Doctors' Pathways", hint: "Decision points, orders and when to refer", icon: '<path d="M12 21v-6"/><path d="M12 15c0-4-6-3-6-8M12 15c0-4 6-3 6-8"/><circle cx="6" cy="5" r="2"/><circle cx="18" cy="5" r="2"/>' },   // Dec 24 2026
    journey:     { label: "My Kidney Journey", hint: "What to learn, prepare and ask, wherever you are", icon: '<path d="M6 7v10"/><circle cx="6" cy="5" r="2"/><circle cx="6" cy="19" r="2"/><path d="M11 5h9M11 12h7M11 19h9"/>' },   // Dec 23 2026
    kitchen:     { label: "Kidney Kitchen", hint: "Kidney-friendly recipes with a label for your plate", icon: '<path d="M6 11h12v1.5a6 6 0 0 1-12 0z"/><path d="M4 11h16"/><path d="M9 7.5c0-1 1-1 1-2M12 7.5c0-1 1-1 1-2M15 7.5c0-1 1-1 1-2"/>' },   // Kidney Kitchen recipes, under Explore (Dr. Rivero, Dec 20 2026)
    stats:       { label: "Kidney Health Observatory", hint: "Philippine health statistics for kidney care", icon: '<path d="M4 20V4"/><path d="M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6M20 16V6" stroke-width="2.4"/>' },   // Health Statistics (Dr. Rivero, Dec 14 2026)
    whyfree:     { label: "Why it's free", hint: "A word from the author on funding, ties and accuracy", icon: '<path d="M4 4h16v13H8l-4 4z"/><path d="M8 8h8M8 12h6"/>' },
    about:       { label: "About",       hint: "Clinics, schedules and appointments", icon: '<circle cx="12" cy="8" r="3.8"/><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0"/>' },
    emergency:   { label: "Emergency Readiness", hint: "Resuscitation and disaster training, quick cards", icon: '<path d="M2.5 12.5h4l2-5 3.5 10 2.5-7 1.5 2h5.5"/>' },
    videos:      { label: "How-to videos", hint: "Short explainers that show how to use each tool",     icon: '<rect x="2.8" y="5" width="18.4" height="14" rx="2.4"/><path d="M10 9.2v5.6l4.8-2.8z"/>' },
    updates:     { label: "What's new",  hint: "Site updates and new features",              icon: '<path d="M12 3l1.8 4.7L18.5 9.5 13.8 11.3 12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M18.5 15.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>' },
    help:        { label: "Help",        hint: "How do I...? Short answers, videos, report a problem", icon: '<circle cx="12" cy="12" r="9"/><path d="M9.4 9.3a2.7 2.7 0 0 1 5.2 1c0 1.8-2.6 2.4-2.6 4"/><path d="M12 17.3h.01" stroke-width="2.6"/>' },   // Help page (Dr. Rivero, Dec 11 2026)
    review:      { label: "Feedback",    hint: "Rate the site, tell us what to improve",           icon: '<path d="M12 3.2l2.6 5.5 6 .7-4.5 4.1 1.2 6L12 16.6l-5.3 2.9 1.2-6-4.5-4.1 6-.7z"/>' }
  };
  // wide = full-width row card; others pair up two per row
  var APPS = [["Schola", "/academy/", "schola"], ["Dosis", "/drugs/", "dosis"], ["Imago", "/guides/nephrology-atlas", "imago"], ["Paratus", "/paratus/", "paratus"], ["Cibus", "/guides/ckd-label-scanner", "cibus"]];   // Cibus = the Food Label Scanner app (Dec 12 2026)
  var GROUPS = [
    { id: "base",    title: "Orient",  items: [["home", 1]] },
    { id: "learn",   title: "Learn",   items: [["academy", 1], ["physiology", 1], ["atlas", 1], ["emergency", 1]] },
    { id: "broaden", title: "Broaden", items: [["guides", 1], ["pathways", 1], ["journal", 1], ["reasoning", 1]] },   // Journal Club card (Dr. Rivero, Nov 30 2026)
    { id: "tools",   title: "Assess",  items: [["drugs", 1], ["rxcheck", 1], ["calculators", 1], ["labs", 1], ["nutrition", 1]] },   // Renal Rx Check back in the menu (Dr. Rivero, Dec 8 2026)   // Renamed Review -> Assess and Handouts moved to Explore (Dr. Rivero, Dec 8 2026)
    { id: "connect", title: "Explore", items: [["locator", 1], ["journey", 1], ["kitchen", 1], ["arcade", 1], ["apphub", 1], ["handouts", 1], ["stats", 1]] },   // Kidney Care Finder is available from every Explore menu. Videos moved to Review as How-to videos (Dr. Rivero, Dec 13 2026)
    { id: "feedback", title: "Review", items: [["about", 1], ["updates", 1], ["review", 1], ["help", 1], ["videos", 1]] }   // New REVIEW group: About, What's new, Feedback moved from Explore (Dr. Rivero, Dec 8 2026)
  ];

  function keyOf(href) {
    var p;
    try { p = new URL(href, location.href).pathname; } catch (e) { return null; }
    p = p.replace(/\.html$/, "");
    if (/\/guides\/lab-interpreter-guide$/.test(p)) return "labs";   // Lab Interpreter (Dr. Rivero, Dec 8 2026)
    if (/\/guides\/(calc-ckd-nutrition-rx|ckd-recipe-analyzer|ckd-label-scanner)$|^\/nutrition-tools$/.test(p)) return "nutrition";   // Nutrition Tools (Dec 8 2026)
    if (/\/guides\/calc/.test(p)) return "calculators";
    if (/\/guides\/(normal-)?kidney-physiology(-\d\d-[a-z0-9-]+)?$/.test(p)) return "physiology";   // course home, Module 0 tour, Modules 1-12
    if (/\/guides\/nephrology-atlas(-illustrations|-3d|-radiology|-pathology|-videos)?$/.test(p) || /^\/atlas(\/|$)/.test(p)) return "atlas";   // landing /atlas/ (Nov 30 2026)
    if (/^\/clinical-reasoning(\/|$)/.test(p)) return "reasoning";
    if (/^\/journal-club(\/|$)/.test(p)) return "journal";
    if (/^\/downloads(\/|$)/.test(p)) return "handouts";   // handout PDFs and companions (Dec 1 2026)   // Journal Club (Nov 30 2026)
    if (/^\/guides(\/|$)/.test(p)) return "guides";
    if (/^\/drugs\/rx-check$/.test(p)) return "rxcheck";   // Renal Rx Check (Dec 7 2026)
    if (/^\/drugs(\/|$)/.test(p)) return "drugs";
    if (/^\/paratus(\/|$)/.test(p) || /^\/academy\/(emergency-readiness|emergency-cards|resuscitation-lab|disaster-preparedness)/.test(p)) return "emergency";
    if (/^\/academy(\/|$)/.test(p)) return "academy";
    if (/^\/why-free$/.test(p)) return "whyfree";
    if (/^\/health-statistics$/.test(p)) return "stats";   // Dec 14 2026
    if (/^\/kidney-pathways(\/|$)/.test(p)) return "pathways";   // Dec 24 2026
    if (/^\/my-kidney-journey(\/|$)/.test(p)) return "journey";   // Dec 23 2026
    if (/^\/kidney-kitchen(\/|$)/.test(p)) return "kitchen";   // Dec 20 2026
    if (/^\/renal-arcade$/.test(p)) return "arcade";
    if (/^\/kidney-care(\/|$)/.test(p)) return "locator";
    if (/^\/about$/.test(p)) return "about";
    if (/^\/(review(-admin)?|visitor-reviews)$/.test(p)) return "review";   // What visitors say sits under Feedback (Dec 14 2026)
    if (/^\/help$/.test(p)) return "help";
    if (/^\/watch(\/|$)/.test(p)) return "videos";
    if (/^\/updates$/.test(p)) return "updates";
    if (p === "/" || p === "/index") return "home";
    return null;
  }

  // Links on this page, by key (keeps each page's own hrefs)
  var hrefs = {};
  var brand = header.querySelector(".brand");
  hrefs.home = brand ? brand.getAttribute("href") : "/";
  // Approved Care Loop identity. This synchronous script runs before header paint.
  if (brand) {
    brand.classList.add("rcm-care-brand");
    brand.setAttribute("aria-label", "Renal Care Matters home");
    brand.innerHTML = '<img class="rcm-care-wordmark" src="/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" width="185" height="34" alt="Renal Care Matters">' +
      '<img class="rcm-care-symbol" src="/brand/care-loop-v2/master/rcm-symbol-reverse.svg" width="32" height="32" alt="">';
  }
  var currentKey = null;
  Array.prototype.forEach.call(nav.querySelectorAll("a[href]"), function (a) {
    var k = keyOf(a.getAttribute("href"));
    if (!validLink(a.getAttribute("href")) || !k || k === "home" || hrefs[k]) return;
    hrefs[k] = a.getAttribute("href");
    if (a.classList.contains("is-current")) currentKey = k;
  });
  if (!hrefs.review) hrefs.review = "/review";   // not in the desktop row; menu only
  hrefs.atlas = "/atlas/";                              // Atlas landing page (Dr. Rivero, Nov 30 2026)
  hrefs.physiology = "/guides/normal-kidney-physiology";   // course home (Dr. Rivero, Nov 30 2026); the row may still link the Module 0 tour
  hrefs.journal = "/journal-club/";
  hrefs.reasoning = "/clinical-reasoning/";
  hrefs.handouts = "/downloads/";                         // menu only: the Handouts landing page (Dr. Rivero, Dec 1 2026; was /guides/#sec-downloads)                     // menu only (Dr. Rivero, Nov 30 2026)
  hrefs.whyfree = "/why-free";
  hrefs.stats = "/health-statistics";                     // menu only: Health Statistics (Dr. Rivero, Dec 14 2026)
  hrefs.labs = "/guides/lab-interpreter-guide";          // menu only (Dr. Rivero, Dec 8 2026)
  hrefs.nutrition = "/nutrition-tools";     // menu only: the Nutrition Tools landing page (Dec 27 2026; before, the Nutrition category of the calculators index); the three tools are its sub-links
  hrefs.pathways = "/kidney-pathways/";                  // menu only: Kidney Pathways for Doctors (Dec 24 2026)
  hrefs.journey = "/my-kidney-journey/";                 // menu only: My Kidney Journey (Dec 23 2026)
  hrefs.kitchen = "/kidney-kitchen/";                   // menu only: Kidney Kitchen (Dr. Rivero, Dec 20 2026)
  hrefs.arcade = "/renal-arcade";
  hrefs.locator = "/kidney-care/";
  hrefs.apphub = "/";   // App Hub is a container card (not a link); the apps link from inside it (Dr. Rivero, Dec 6 2026)
  hrefs.rxcheck = "/drugs/rx-check";                    // menu only: Renal Rx Check (Dec 7 2026)
  hrefs.help = "/help";                                 // Help, menu only (Dr. Rivero, Dec 11 2026)
  hrefs.updates = "/updates";                           // What's new, menu only (Dr. Rivero, Nov 30 2026)
  hrefs.videos = "/watch/";                             // menu only (Dr. Rivero, Nov 29 2026)
  hrefs.emergency = "/academy/emergency-readiness";     // menu only (Dr. Rivero, Nov 28 2026)
  if (keyOf(location.href) === "emergency") currentKey = "emergency";
  if (keyOf(location.href) === "rxcheck") currentKey = "rxcheck";   // Renal Rx Check sits under /drugs/ but has its own card
  if (!currentKey) currentKey = keyOf(location.href);

  var F = "Inter,system-ui,-apple-system,'Segoe UI',sans-serif";
  // The menu is set in Inter (labels) and Manrope (card hints). A few pages load other fonts (homepage, guides index,
  // About, Verify), so the header fell back to the system font there and looked lighter or heavier. Load the two
  // weights the menu needs when the page has no Inter of its own (Nov 30 2026).
  if (!document.querySelector('link[href*="family=Inter"]')) {
    var fl = document.createElement("link");
    fl.rel = "stylesheet";
    fl.href = "https://fonts.googleapis.com/css2?family=Inter:wght@600;700;800&family=Manrope:wght@500&display=swap";
    (document.head || header).appendChild(fl);
  }
  var css = [
    'img[src*="/images/app/dosis-"],img[src*="/images/app/drug-index-"]{content:url("/brand/care-loop-v2/apps/dosis-192.png")}',
    'img[src*="/images/app/calculo-"]{content:url("/brand/care-loop-v2/apps/calculo-192.png")}',
    'img[src*="/images/app/schola-"]{content:url("/brand/care-loop-v2/apps/schola-192.png")}',
    'img[src*="/images/app/paratus-"]{content:url("/brand/care-loop-v2/apps/paratus-192.png")}',
    ".site-header .rcm-care-brand{display:inline-flex!important;align-items:center;flex-shrink:0;height:44px;line-height:1!important}",
    ".rcm-care-brand img{display:block;object-fit:contain;filter:none!important}.rcm-care-brand .rcm-care-wordmark{width:185px;height:34px}.rcm-care-brand .rcm-care-symbol{display:none;width:32px;height:32px}",
    "@media(min-width:641px) and (max-width:1000px){.rcm-care-brand .rcm-care-wordmark{display:none}.rcm-care-brand .rcm-care-symbol{display:block}}",
    ".rcm-nav .rcm-nav-btn .rcm-care-menu{display:block;width:26px;height:26px;object-fit:contain;filter:none!important}",
    ".rcm-nav-btn,.rcm-nav-cur,.rcm-nav-panel,.rcm-nav-scrim{display:none}",
    // One header type on every page (Dr. Rivero, Nov 30 2026: "the top bar, nav bar, menus have different font weights
    // across all pages"). Pages set the brand and language chips in their own CSS (Manrope 400/500/700, 13-16 px);
    // these rules match them to the category bar: Inter 600, small caps-style uppercase.
    ".site-header.rcm-nav>.brand,.site-header.rcm-nav .header-nav>a{font:600 .78rem/1 " + F + "!important;letter-spacing:.08em!important;text-transform:uppercase!important;font-style:normal!important}",
    ".site-header.rcm-nav .header-lang .lang-lbl,.site-header.rcm-nav .header-lang button{font-family:" + F + "!important;font-weight:600!important;font-style:normal!important}",
    // header letter-spacing must not leak into the menu cards
    ".rsn-host .rsn-nh,.rsn-host a.rsn-trk,.rsn-host .rsn-more{letter-spacing:normal!important}",
    "@media " + PHONE + "{",
    ".site-header.rcm-nav{justify-content:flex-start!important;gap:10px!important;padding:0 8px 0 6px!important}",
    ".site-header.rcm-nav>.brand.rcm-care-brand,.site-header.rcm-nav>.brand,.site-header.rcm-nav>.header-nav{display:none!important}",
    ".site-header.rcm-nav>.header-lang{margin-left:auto}",
    // Menu button: icon + small word, no box
    ".rcm-nav .rcm-nav-btn{display:inline-flex;align-items:center;gap:7px;height:44px;padding:0 10px;margin:0;border:0;border-radius:12px;",
    "background:transparent;color:#fff;font:600 13px/1 " + F + ";letter-spacing:.04em;cursor:pointer;flex-shrink:0;",
    "-webkit-tap-highlight-color:transparent;transition:background .15s}",
    ".rcm-nav .rcm-nav-btn:hover,.rcm-nav.rcm-open .rcm-nav-btn{background:rgba(255,255,255,.08)}",
    ".rcm-nav .rcm-nav-btn:focus-visible{outline:2px solid #e3c26a;outline-offset:1px}",
    ".rcm-nav .rcm-nav-btn svg{width:24px;height:24px;display:block}",
    ".rcm-nav .rcm-nav-btn .rcm-x{display:none}",
    ".rcm-nav .rcm-beacon{--bc:236,208,138;position:relative;display:block;width:24px;height:24px;flex:0 0 24px}",
    ".rcm-nav.rcm-open .rcm-beacon{--bc:255,106,61}",
    ".rcm-nav .rcm-beacon b{position:absolute;left:50%;top:50%;width:9px;height:9px;margin:-4.5px 0 0 -4.5px;border-radius:50%;",
    "background:rgb(var(--bc));box-shadow:0 0 0 2px rgba(var(--bc),.18),0 0 10px rgba(var(--bc),.55);transition:background .2s,box-shadow .2s}",
    ".rcm-nav .rcm-beacon i{position:absolute;left:50%;top:50%;width:9px;height:9px;margin:-4.5px 0 0 -4.5px;border-radius:50%;",
    "border:1.5px solid rgba(var(--bc),.75);opacity:0;animation:rcmBeacon 2.8s cubic-bezier(.15,.55,.35,1) infinite}",
    ".rcm-nav .rcm-beacon i+i{animation-delay:1.4s}",
    "@keyframes rcmBeacon{0%{transform:scale(1);opacity:.8}75%{opacity:.08}100%{transform:scale(2.7);opacity:0}}",
    ".rcm-nav.rcm-open .rcm-nav-btn,.rcm-nav.rcm-open>.header-lang{position:relative;z-index:3}",
    ".rcm-nav.rcm-open .rcm-nav-cur{z-index:3}",
    // current section: small gold pill, centered
    ".rcm-nav .rcm-nav-cur{display:inline-flex;align-items:center;gap:6px;position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);",
    "padding:5px 11px 5px 9px;border-radius:999px;border:1px solid rgba(227,194,106,.42);background:rgba(227,194,106,.1);",
    "color:#ecd08a;font:700 11.5px/1 " + F + ";letter-spacing:.12em;text-transform:uppercase;white-space:nowrap;pointer-events:none}",
    ".rcm-nav .rcm-nav-cur svg{width:14px;height:14px}",
    // a long section name ("Handouts & Booklets", Dec 10 2026) sits on two short lines so it clears Menu/Close and search on 360 px phones
    ".rcm-nav .rcm-nav-cur.rcm-cur-2{white-space:normal;max-width:132px;padding:4px 11px 4px 9px;border-radius:12px;font-size:10.5px;line-height:1.15;letter-spacing:.08em;text-align:center}",
    ".rcm-nav.rcm-has-lang .rcm-nav-cur{display:none}",
    // panel
    ".rcm-nav.rcm-open .rcm-nav-panel{display:block;position:absolute;top:100%;left:0;right:0;z-index:2;",
    "background:radial-gradient(120% 60% at 0% 0%,rgba(94,194,198,.16),transparent 60%),radial-gradient(90% 50% at 100% 100%,rgba(185,163,227,.13),transparent 60%),linear-gradient(170deg,#21406f 0%,#1b3561 50%,#162c52 100%);",
    "border-top:1px solid rgba(255,255,255,.08);border-radius:0 0 20px 20px;box-shadow:0 22px 44px rgba(3,10,25,.45);",
    "max-height:calc(100vh - 56px);max-height:calc(100dvh - 56px);overflow-y:auto;padding:12px 12px 16px;overscroll-behavior:contain;",
    "animation:rcmNavIn .2s cubic-bezier(.2,.8,.2,1)}",
    "@keyframes rcmNavIn{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}",
    ".rcm-nav.rcm-open .rcm-nav-scrim{display:block;position:fixed;inset:0;z-index:1;background:rgba(6,12,24,.5);",
    "-webkit-backdrop-filter:blur(2px);backdrop-filter:blur(2px);animation:rcmFade .2s ease}",
    "@keyframes rcmFade{from{opacity:0}to{opacity:1}}",
    "}",
    ".rsn-host .rsn-g{--g:#ecd08a}",
    ".rsn-host .rsn-g[data-g=learn]{--g:#5ec2c6}",
    ".rsn-host .rsn-g[data-g=tools]{--g:#f2a36b}",
    ".rsn-host .rsn-g[data-g=broaden]{--g:#b9a3e3}",
    ".rsn-host .rsn-g[data-g=connect]{--g:#ecd08a}",
    ".rsn-host .rsn-g[data-g=feedback]{--g:#8fd19e}",
    ".rsn-host .rsn-g+.rsn-g{margin-top:12px}",
    ".rsn-host .rsn-gt{display:flex;align-items:center;gap:10px;margin:2px 4px 8px;color:var(--g);",
    "font:800 11px/1 " + F + ";letter-spacing:.18em;text-transform:uppercase}",
    ".rsn-host .rsn-gt:after{content:'';flex:1;height:1px;background:linear-gradient(90deg,color-mix(in srgb,var(--g) 45%,transparent),transparent)}",
    ".rsn-host .rsn-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}",
    ".rsn-host a.rsn-card{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:9px;padding:12px;",
    "border-radius:14px;text-decoration:none;color:#fff;background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.09);",
    "-webkit-tap-highlight-color:transparent;transition:background .15s,border-color .15s,transform .15s;",
    "animation:rcmCardIn .28s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--i) * 28ms)}",
    "@keyframes rcmCardIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}",
    ".rsn-host .rsn-hub{grid-column:1/-1;position:relative;display:flex;flex-wrap:wrap;align-items:center;gap:12px;padding:12px;border-radius:14px;color:#fff;",
    "background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.09);animation:rcmCardIn .28s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--i) * 28ms)}",
    ".rsn-host .rsn-hub .rsn-hh{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:12px;flex:1 1 100%;min-width:0;cursor:pointer;color:#fff;-webkit-tap-highlight-color:transparent}",
    ".rsn-host .rsn-hub .rsn-hh:focus-visible{outline:2px solid var(--g);outline-offset:4px;border-radius:10px}",
    ".rsn-host .rsn-hub .rsn-hh .rsn-tx{flex:1 1 auto}",
    ".rsn-host .rsn-hc2{flex:0 0 auto;width:18px;height:18px;opacity:.75;transition:transform .2s}",
    ".rsn-host .rsn-hh[aria-expanded=true] .rsn-hc2{transform:rotate(180deg)}",
    ".rsn-host .rsn-apps[hidden]{display:none}",
    ".rsn-host .rsn-apps{flex:1 1 100%;display:grid;grid-template-columns:repeat(4,1fr);gap:8px}",
    ".rsn-host .rsn-apps a{display:flex;flex-direction:column;align-items:center;gap:5px;padding:4px 0;border-radius:12px;color:#fff;text-decoration:none;font:600 12px/1.2 " + F + ";-webkit-tap-highlight-color:transparent;transition:background .15s,transform .15s}",
    ".rsn-host .rsn-apps a:hover{background:rgba(255,255,255,.09)}.rsn-host .rsn-apps a:active{transform:scale(.97)}.rsn-host .rsn-apps a:focus-visible{outline:2px solid var(--g);outline-offset:2px}",
    ".rsn-host .rsn-apps img{width:46px;height:46px;border-radius:12px;display:block}",
    ".rsn-host a.rsn-card.rsn-wide{grid-column:1/-1;flex-direction:row;align-items:center;gap:12px}",
    ".rsn-host a.rsn-card:hover{background:rgba(255,255,255,.09);border-color:color-mix(in srgb,var(--g) 40%,transparent)}",
    ".rsn-host a.rsn-card:active{transform:scale(.98)}",
    ".rsn-host a.rsn-card:focus-visible{outline:2px solid var(--g);outline-offset:2px}",
    ".rsn-host .rsn-ic{flex:0 0 auto;display:grid;place-items:center;width:38px;height:38px;border-radius:11px;color:var(--g);",
    "background:color-mix(in srgb,var(--g) 17%,transparent);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--g) 30%,transparent)}",
    ".rsn-host .rsn-ic svg{width:21px;height:21px}",
    ".rsn-host .rsn-tx{display:flex;flex-direction:column;gap:3px;min-width:0}",
    ".rsn-host .rsn-nl{font:700 15.5px/1.2 " + F + ";letter-spacing:.005em}",
    // Card titles and sub-link pills carry their own color: the homepage's "#iceberg-library a{color:inherit}" (an id
    // rule, so it beats .rsn-host a.rsn-card) made them inherit the light header's dark ink on the navy panel (Dec 13 2026).
    ".rsn-host a.rsn-card .rsn-nl,.rsn-host a.rsn-trk>span{color:#fff}",
    ".rsn-host .rsn-beta{display:inline-block;margin-left:7px;padding:1px 7px;border:1px solid #a9c4ff;border-radius:999px;color:#d6e2ff;font:800 10px/1.5 " + F + ";letter-spacing:.08em;text-transform:uppercase;vertical-align:2px}",
    ".rsn-host .rsn-nh{font:500 12.5px/1.35 Manrope," + F + ";color:rgba(255,255,255,.74)}",
    ".rsn-host a.rsn-card[aria-current]{background:linear-gradient(135deg,rgba(227,194,106,.16),rgba(227,194,106,.05));border-color:rgba(227,194,106,.6)}",
    ".rsn-host a.rsn-card[aria-current] .rsn-nl{color:#ecd08a}",
    ".rsn-host a.rsn-card[aria-current]:after{content:'You are here';position:absolute;top:10px;right:10px;",
    "font:700 9.5px/1 " + F + ";letter-spacing:.1em;text-transform:uppercase;color:#ecd08a}",
    ".rsn-host a.rsn-card:not(.rsn-wide)[aria-current]:after{content:'';width:7px;height:7px;border-radius:50%;background:#ecd08a;top:12px;right:12px}",
    ".rsn-host .rsn-cw{grid-column:1/-1;display:flex;gap:6px;align-items:stretch}",
    ".rsn-host .rsn-cw>a.rsn-card{flex:1 1 auto;min-width:0}",
    ".rsn-host .rsn-cw>a.rsn-card[aria-current]:after{content:'';width:7px;height:7px;border-radius:50%;background:#ecd08a;top:12px;right:12px}",
    ".rsn-host .rsn-more{flex:0 0 46px;display:grid;place-items:center;padding:0;margin:0;border-radius:14px;cursor:pointer;color:var(--g);",
    "background:rgba(255,255,255,.055);border:1px solid rgba(255,255,255,.09);-webkit-tap-highlight-color:transparent;",
    "animation:rcmCardIn .28s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--i) * 28ms)}",
    ".rsn-host .rsn-more:focus-visible{outline:2px solid var(--g);outline-offset:2px}",
    ".rsn-host .rsn-more svg{width:20px;height:20px;transition:transform .2s}",
    ".rsn-host .rsn-more[aria-expanded=true] svg{transform:rotate(180deg)}",
    ".rsn-host .rsn-tracks[hidden]{display:none}",
    ".rsn-host .rsn-tracks{display:grid;grid-template-columns:1fr 1fr;gap:6px;grid-column:1/-1;margin:0 0 4px}",
    ".rsn-host .rsn-trh{grid-column:1/-1;font:800 10.5px/1.2 " + F + ";letter-spacing:.08em!important;text-transform:uppercase;color:rgba(255,255,255,.66);padding:8px 4px 0}",   // group headings in long pill lists (Calculators, Dec 1 2026)
    ".rsn-host .rsn-grouped{gap:3px 6px}.rsn-host .rsn-grouped a.rsn-trk{padding:6px 10px}",
    ".rsn-host a.rsn-trk{display:flex;align-items:center;gap:8px;padding:9px 10px;border-radius:11px;text-decoration:none;color:#fff;",
    "font:600 13px/1.25 " + F + ";background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);transition:background .15s}",
    ".rsn-host a.rsn-trk:hover{background:rgba(255,255,255,.09)}",
    ".rsn-host a.rsn-trk:focus-visible{outline:2px solid var(--g);outline-offset:2px}",
    ".rsn-host a.rsn-trk i{flex:0 0 8px;width:8px;height:8px;border-radius:50%;background:var(--t)}",
    // Desktop / tablet (wider than 640 px): category bar with dropdowns (Dr. Rivero, Nov 26 2026)
    ".rcm-dnav{display:none}",
    "@keyframes rcmDpIn{from{opacity:0;margin-top:-6px}to{opacity:1;margin-top:0}}",
    "@media (min-width: 641px){",
    ".site-header .header-nav.rcm-d{overflow:visible!important;gap:4px!important}",
    ".site-header .header-nav.rcm-d>a{display:none!important}",
    ".rcm-dnav{display:flex;align-items:center;gap:4px}",
    ".rcm-dg{position:relative}",
    ".rcm-dt{display:inline-flex;align-items:center;gap:6px;height:38px;padding:0 11px;margin:0;border:0;border-radius:10px;background:transparent;",
    "color:rgba(255,255,255,.78);font:600 .78rem/1 " + F + ";letter-spacing:.08em;text-transform:uppercase;cursor:pointer;white-space:nowrap;transition:color .15s,background .15s}",
    ".rcm-dt svg{width:14px;height:14px;transition:transform .2s;opacity:.8}",
    ".rcm-dt:hover,.rcm-dg.open .rcm-dt{color:#fff;background:rgba(255,255,255,.09)}",
    ".rcm-dg.open .rcm-dt svg{transform:rotate(180deg)}",
    ".rcm-dg.cur .rcm-dt{color:#e3c26a}",
    ".rcm-dt:focus-visible{outline:2px solid #e3c26a;outline-offset:1px}",
    ".rcm-dp{display:none;position:absolute;top:calc(100% + 9px);left:50%;transform:translateX(calc(-50% + var(--dx,0px)));width:min(400px,calc(100vw - 24px));",
    "padding:12px;border-radius:18px;border:1px solid rgba(255,255,255,.1);z-index:20;text-align:left;",
    "background:radial-gradient(120% 70% at 0% 0%,rgba(94,194,198,.16),transparent 60%),radial-gradient(90% 60% at 100% 100%,rgba(185,163,227,.13),transparent 60%),linear-gradient(170deg,#21406f 0%,#1b3561 50%,#162c52 100%);",
    "box-shadow:0 24px 50px rgba(3,10,25,.45)}",
    ".rcm-dp:before{content:'';position:absolute;left:0;right:0;top:-12px;height:12px}",
    ".rcm-dg.open .rcm-dp{display:block;animation:rcmDpIn .18s cubic-bezier(.2,.8,.2,1)}",
    ".rcm-dp .rsn-gt{margin-top:2px}",
    // the dropdown scrolls when it is taller than the window (Dr. Rivero, Nov 30 2026: Emergency Readiness was cut off)
    ".rcm-dp{max-height:calc(100vh - 90px);max-height:calc(100dvh - 90px);overflow-y:auto;overscroll-behavior:contain;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.3) transparent}",
    ".rcm-dp .rcm-hx{grid-column:1/-1;display:flex;flex-direction:column}",
    ".rcm-dp .rcm-hx>.rsn-tracks{max-height:0;overflow:hidden;opacity:0;margin:0;transition:max-height .22s ease .14s,opacity .14s ease .14s,margin .22s ease .14s}",
    // the pills open only after the pointer rests on the card (Dr. Rivero, Nov 30 2026: passing over Guides pushed the
    // Journal Club card down and he could not catch it). Keyboard focus still opens them at once.
    ".rcm-dp .rcm-hx.rcm-hx-on>.rsn-tracks{max-height:260px;opacity:1;margin:6px 0 2px;transition-delay:0s}",
    ".rcm-dp .rcm-hx:focus-within>.rsn-tracks{max-height:260px;opacity:1;margin:6px 0 2px;transition-delay:0s}",
    ".rcm-dp .rcm-hx.rcm-hx-on>.rsn-tracks.rsn-grouped,.rcm-dp .rcm-hx:focus-within>.rsn-tracks.rsn-grouped{max-height:1000px}",
    ".rcm-dp .rcm-hx>a.rsn-card{padding-right:36px}",
    ".rcm-dp .rcm-hc{position:absolute;right:12px;top:50%;margin-top:-8px;width:16px;height:16px;color:var(--g);opacity:.75;transition:transform .2s}",
    ".rcm-dp .rcm-hc svg{width:16px;height:16px;display:block}",
    ".rcm-dp .rcm-hx.rcm-hx-on .rcm-hc{transform:rotate(180deg);transition-delay:0s}",
    ".rcm-dp .rcm-hx:focus-within .rcm-hc{transform:rotate(180deg);transition-delay:0s}",
    // the dropdowns live inside .header-nav, whose link styles (uppercase, nowrap, small type) must not leak in
    ".site-header .header-nav .rcm-dp a{text-transform:none!important;letter-spacing:normal!important;white-space:normal!important;font-size:14px;line-height:1.3;opacity:1}",
    ".site-header .header-nav .rcm-dp a.rsn-trk{font:600 13px/1.25 " + F + "!important;color:#fff!important}",
    ".site-header .header-nav .rcm-dp a.rsn-card{color:#fff!important}",
    ".site-header .header-nav .rcm-dp a.rsn-card[aria-current] .rsn-nl{color:#ecd08a}",
    "}",
    "@media (prefers-reduced-motion:reduce){.rcm-nav-panel,.rsn-host a.rsn-card,.rcm-nav-scrim,.rcm-dg.open .rcm-dp{animation:none!important;transition:none!important}",
    ".rcm-nav .rcm-beacon i{animation:none!important;opacity:.45;transform:scale(2)}.rcm-nav .rcm-beacon i+i{display:none}}",
    "html[data-shade=epaper] .rcm-nav .rcm-beacon i{animation:none!important;opacity:.45;transform:scale(2)}html[data-shade=epaper] .rcm-nav .rcm-beacon i+i{display:none}",
    "html[data-shade=epaper] .rcm-nav-panel,html[data-shade=epaper] .rsn-host a.rsn-card,html[data-shade=epaper] .rcm-nav-scrim,html[data-shade=epaper] .rcm-dp{animation:none!important;backdrop-filter:none!important}",
    // narrow tablets (641-900 px): the header row overflowed by up to 50 px on multilingual guides (Nov 30 2026)
    "@media (min-width: 641px) and (max-width: 900px){.site-header.rcm-nav .lang-lbl{display:none!important}.site-header.rcm-nav .rcm-dt{padding:0 6px;letter-spacing:.04em;gap:4px}.site-header.rcm-nav .rcm-dnav{gap:0}.site-header.rcm-nav>.brand{letter-spacing:.04em!important}}",
    "@media print{.rcm-nav-btn,.rcm-nav-cur,.rcm-nav-panel,.rcm-nav-scrim,.rcm-dnav{display:none!important}}"
  ].join("") + frameCss();
  // One page frame and one type scale on every page (Dr. Rivero, Nov 30 2026: "It's so hard for people with vision
  // problems ... size changes in the size of the titles, the size of the font, the page, the margins ... make it more
  // uniform"). Same left/right edge for the top bar, every section landing page's hero and its body; one title size for
  // landing pages, one for content pages; one size for section headings, body text and the line under a title.
  function frameCss() {
    var HOME = ':has(link[rel=canonical][href="https://renalcarematters.com/"])';
    // the immersive physiology tour (course Module 0) keeps its own design, like the homepage (Dr. Rivero, Nov 30 2026)
    var TOUR = ':has(link[rel=canonical][href="https://renalcarematters.com/guides/kidney-physiology"])';
    var L = "html:is(:has(#hx-title-css),:has(section.hero.kph))";                       // section landing pages (hero_title.py)
    var A = "html:has(section.ash)";                          // Atlas pages with the shared Atlas hero
    var I = "html:has(header.atlas-header)";                  // Atlas illustrations
    var ABOUT = ':has(link[rel=canonical][href="https://renalcarematters.com/about"])';
    var AB = "html" + ABOUT;
    // About keeps the homepage's typefaces (Newsreader headings, Public Sans text; Dr. Rivero, Dec 1 2026), so it is not a
    // content page: it takes the landing title scale below and sets its own fonts. :where() adds no specificity, so the
    // content-page rules weigh exactly what they did before on every other page.
    var C = "html:not(:has(#hx-title-css)):not(:has(section.hero.kph)):not(" + HOME + "):not(" + TOUR + "):not(:where(" + ABOUT + "))";   // content pages: guides, modules, calculators, drugs, entries
    var OWN = ":not([data-landing]):not(" + HOME + "):not(" + TOUR + "):not(:has(link[rel=canonical]:is([href$='/about/author'],[href$='/why-free'],[href$='/about'])))";
    var DAY = "html:not([data-theme~=dark])" + OWN + ":not(:has(link[rel=canonical]:is([href$='/cooking-oils-fats-guide'],[href$='/kidney-cancers'])))";
    var DUSK = "html[data-shade=dim]" + OWN;
    var OUT = "max-width:none!important;margin-left:0!important;margin-right:0!important;width:auto!important;box-sizing:border-box!important;" +
      "padding-left:var(--rc-edge)!important;padding-right:var(--rc-edge)!important";
    var READ = "max-width:min(var(--rc-read),calc(100% - 2 * var(--rc-edge)))!important;margin-left:var(--rc-edge)!important;margin-right:auto!important;padding-left:0!important;padding-right:0!important;box-sizing:content-box!important;width:auto!important";
    var IN = "max-width:none!important;margin-left:0!important;margin-right:0!important;width:auto!important;padding-left:0!important;padding-right:0!important";
    var outer = [
      L + " body>section.hero", L + " body>.hero", L + " body>main", L + " body>nav.nav-strip", L + " body>.related-guides",
      "html body.rr-page>section.rr-hero", "html body.rr-page>main.rr-main",
      L + " body>.w-hero", L + " body>.edu-disclaimer", L + " body>.library-intro", L + " body>.pathways-section",
      L + " body>.main-layout", L + " body>section.lc-section", L + " body>.cab-wrap", L + " body>footer.site-footer",
      A + " body>section.ash", A + " body>main", A + " body>:is(.va-chips,#va,.va-how,#m3,.m3-flash,.rx-modes,#rx,.rx-how)",
      I + " body>header.atlas-header", I + " body>section.al-land", I + " body>.atlas-body",
      AB + " body>section", "html:not(" + HOME + "):not(" + TOUR + ") body>:is(footer.atlas-footer,footer.w-foot,.guide-toggle-bar,section.rcm-share-panel)"
    ];
    var inner = [
      "html body.rr-page>section.rr-hero>.in",
      L + " body>section.hero>.container", L + " body>.hero>.hero-inner", L + " body>nav.nav-strip>.nav-pills", L + " body>.w-hero>.in",
      L + " .edu-disclaimer-inner", L + " .library-intro-inner", L + " .pathways-inner", L + " footer.site-footer>:is(.footer-inner,.footer-disclaimer)", L + " body>section.lc-section>.container",
      A + " .ash-in", I + " .header-inner", I + " .al-wrap", AB + " .hero-content", AB + " .section-inner"
    ];
    var H1L = "clamp(36px, 4.68vw, 57.6px)", H1C = "clamp(28.8px, 3.24vw + 3.6px, 39.6px)", H2 = "clamp(26px, 1.6vw + 14px, 32px)",
        BODY = "clamp(17px, .3vw + 16px, 18px)", LEAD = "clamp(17px, .4vw + 15.5px, 19px)";
    var S = "main :is(section,.section,article)";
    // hub and landing pages for the section-title style: section landing pages (L), Atlas pages (A), and the hubs that are
    // built as content pages (Observatory, Renal Rounds, Drug Reference, Atlas home). Kidney Care already has the style in its own CSS.
    function secTitleCss(S) {
      var R = "https://renalcarematters.com/";
      var HUB = ":is(" + L + "," + A + ",html:is(:has(link[rel=canonical][href=\"" + R + "health-statistics\"])," +
        ":has(link[rel=canonical][href=\"" + R + "clinical-reasoning/\"]),:has(link[rel=canonical][href=\"" + R + "atlas/\"]),:has(link[rel=canonical][href=\"" + R + "drugs/\"])))";
      // section h2s, plus the "different roles" and "start here" headings that sit in their own wrappers
      var T = ":is(" + S + ">h2,.gl-section-head>h2,.gl-scenarios>h2,.cl-scenarios>h2,.jl-section>h2,.dl-scenarios>h2,.rca-scenarios>h2,.at-scenarios>h2,.atl-intro>div>h2,.atl-main>h2,.atl-find>h2,.atl-sub>h2)";
      return HUB + " " + T + "{font-family:Manrope,Inter,system-ui,sans-serif!important;font-weight:600!important;" +
        "font-size:calc(" + H2 + " / var(--rc-z))!important;line-height:1.15!important;letter-spacing:-.032em!important;text-wrap:balance}";
    }
    return [
      ":root{--rc-gut:clamp(20px,4vw,48px);--rc-max:1180px;--rc-edge:max(var(--rc-gut),calc((100% - var(--rc-max)) / 2));--rc-edgev:max(var(--rc-gut),calc((100vw - var(--rc-max)) / 2));--rc-z:1;--rc-zh:1;--rc-read:800px}",
      "html:has(#academy-type){--rc-z:1.125;--rc-zh:1.12}",
      // landscape screens 1024 px and wider (tablets and desktops; desktop added Dec 1 2026 at Dr. Rivero's request): the reading column fills the frame between the edges, like the Atlas pages
      // (Dr. Rivero, Dec 1 2026: on an iPad in landscape the 800 px column sat flush left with a wide empty area on the
      // right). The right edge (--rc-edge, at least 64 px) still clears the side rail and the floating buttons.
      // Dec 10 2026 (Dr. Rivero: new guides and Journal Club entries "positioned to the left and not centered" on his tablet):
      // in portrait a large tablet (iPad 13" / 12.9" at 1024 px) still got the 800 px column flush left with a 160 px empty
      // band on the right. Every tablet and computer screen now fills the frame, in either orientation, so the text has the
      // same margin on both sides.
      "@media (min-width:641px){:root{--rc-read:100vw}}",
      // tablets and computers: the page edge clears the drawer tabs on the left (Schola, Emergency, Paratus, Calculo, Dosis,
      // Imago, Atlas lists) and the side rail on the right (Dr. Rivero, Nov 30 2026: "no page content collides with drawers")
      "@media (min-width:641px){:root{--rc-gut:clamp(64px,5vw,80px)}}",
      "@media (max-width:640px){html:has(#academy-type){--rc-z:1.09;--rc-zh:1.08}}",
      "@media screen{",
      outer.join(",") + "{" + OUT + "}",
      inner.join(",") + "{" + IN + "}",
      // Atlas pull tabs (atlas-tools.js) need a 42 px gutter on tablets: keep whichever is wider
      A + " body>.atl-gut-l{padding-left:max(42px,var(--rc-edge))!important}" + A + " body>.atl-gut-r{padding-right:max(42px,var(--rc-edge))!important}",
      // top bar: brand at the left edge of the frame, menus at the right edge (the home page keeps its centered bar)
      "@media (min-width:641px){html .site-header.rcm-nav{justify-content:flex-start!important;padding-left:var(--rc-edge)!important;padding-right:max(8px,calc(var(--rc-edge) - 11px))!important}",
      "html .site-header.rcm-nav>.header-nav{margin-left:auto!important}}",
      // titles
      ":is(" + L + "," + A + "," + I + "," + AB + ") :is(.hero,.w-hero,.ash,.atlas-header) h1{font-size:" + H1L + "!important;line-height:1.06!important}",
      "@media (max-width:760px){:is(" + L + "," + A + "," + I + "," + AB + ") :is(.hero,.w-hero,.ash,.atlas-header) h1{font-size:clamp(28.8px,8.55vw,39.6px)!important}}",
      // homepage title, 10% smaller too (Dr. Rivero, Nov 30 2026: "Make the title size in all pages 10% smaller")
      "html" + HOME + " body h1{font-size:clamp(36px,7.2vw,82.8px)!important}",
      C + " :is(section.hero,div.hero,.a-hero) h1{font-size:" + H1C + "!important;line-height:1.12!important}",
      C + ":has(#academy-type) body .hero.hero h1{font-size:" + H1C + "!important}",
      // Academy text sits in a zoomed box (apply_type_scale.py): undo the zoom on the frame padding
      L + ":has(#academy-type) body>:is(main,.related-guides,div.container){padding-left:calc(var(--rc-edgev) / var(--rc-z))!important;padding-right:calc(var(--rc-edgev) / var(--rc-z))!important}",
      // content pages (guides, calculators, modules, Journal Club entries): the reading column starts at the same edge as
      // every other page instead of floating in the middle (Dr. Rivero, Nov 30 2026: "Match it to the other pages")
      C + " :is(body>:is(section,div).hero>.container,body>nav.nav-strip>.nav-pills,body>main.container,body>div.container,body>.related-guides," +
        "body>.calc-cards-wrap,body>.glossary-section,body>.ref-section,body>.dr-card-wrap,body>.audience-tabs>.tabs-inner," +
        "body>.a-hero>.in,body>main.a-main){" + READ + "}",
      // older guides wrap their text in their own .container blocks (inside a mode wrapper, a section or a bare <main>):
      // the outermost one takes the same reading column at the same edge
      C + " .container:not(.container .container):not(.dd-hero-wide):not(.dd-wide):not(.hero-grid .container){" + READ + "}",
      // tablets and computers (see --rc-read above): a .container nested in the reading column fills it instead of
      // sitting as a centered 860 px box in the middle of the wider column
      "@media (min-width:641px){" + C +
        " .container .container:not(.hero-grid .container):not(.dd-hero-wide):not(.dd-wide){max-width:none!important;margin-left:0!important;margin-right:0!important;padding-left:0!important;padding-right:0!important}}",
      C + ":has(#academy-type) :is(body>main.container,body>div.container,body>.related-guides,body>.glossary-section,body>.ref-section)" +
        "{margin-left:calc(var(--rc-edgev) / var(--rc-z))!important;max-width:min(calc(var(--rc-read) / var(--rc-z)),calc(100% - 2 * var(--rc-edgev) / var(--rc-z)))!important}",
      // drug pages are wide (contents list beside the text): the same frame as the landing pages
      C + " :is(.dd-hero-wide,body>.dd-layout){" + OUT + "}",
      // the label above every title: one style everywhere (Dr. Rivero, Nov 30 2026: "make the labels match as well")
      ":is(" + L + "," + A + "," + I + "," + C + "," + AB + ") :is(.hero,.w-hero,.ash,.atlas-header,.a-hero) :is(.hero-tag,.hero-eyebrow,.w-tag,.ash-crumb,.header-eyebrow,.nc-bar,.dd-crumb,.crumb,.cv-kicker)" +
        "{display:inline-flex!important;align-items:center;gap:.5em;width:auto!important;max-width:100%;box-sizing:border-box;margin:0 0 18px!important;padding:6px 14px!important;" +
        "border:1px solid color-mix(in srgb,currentColor 38%,transparent)!important;border-radius:999px!important;" +
        "font:700 11.5px/1.35 var(--rc-label-font,Inter),system-ui,sans-serif!important;letter-spacing:.14em!important;text-transform:uppercase!important;font-style:normal!important}",   // --rc-label-font: About sets Public Sans
      ":is(" + L + "," + A + "," + I + "," + C + "," + AB + ") :is(.hero,.w-hero,.ash,.atlas-header,.a-hero) :is(.hero-tag,.hero-eyebrow,.w-tag,.ash-crumb,.header-eyebrow,.nc-bar,.dd-crumb,.crumb,.cv-kicker) :is(a,span){font:inherit!important;letter-spacing:inherit!important}",
      // a breadcrumb label wraps like text, not one crumb per line
      ":is(" + L + "," + A + "," + I + "," + C + "," + AB + ") :is(.hero,.w-hero,.ash,.atlas-header,.a-hero) :is(.nc-bar,.dd-crumb,.crumb){display:inline-block!important;border-radius:16px!important}",
      ":is(" + L + "," + A + "," + I + "," + C + "," + AB + ") :is(.hero,.w-hero,.ash,.atlas-header,.a-hero) :is(.nc-bar,.dd-crumb,.crumb)>*{display:inline!important;margin:0 .15em!important}",
      ":is(" + L + "," + A + "," + I + "," + C + "," + AB + ") :is(.hero,.w-hero,.ash,.atlas-header,.a-hero) h1{margin-top:0!important}",
      // drug pages: the breadcrumb is the label (the generic "Drug Database · Clinicians" tag is dropped)
      ":is(" + L + "," + A + "," + I + "," + C + "," + AB + ") .hero:has(.dd-crumb) .hero-tag{display:none!important}",
      ".a-hero .a-tags{margin-bottom:14px!important}",
      // the number chips under every landing title: one size, one font, the number in bold
      "@media screen{:is(.w-stat,.dd-chip,.acad-stat,.erh-stat,.kph-stat,.ash-chips>li){display:inline-flex!important;align-items:center!important;gap:.35em!important;min-height:34px!important;height:auto!important;" +
        "box-sizing:border-box!important;padding:5px 14px!important;border-radius:999px!important;border-width:1px!important;border-style:solid!important;font:600 13.5px/1.25 Inter,system-ui,sans-serif!important;letter-spacing:normal!important}" +
        ":is(.w-stat,.dd-chip,.acad-stat,.erh-stat,.kph-stat,.ash-chips>li) :is(b,strong){font:700 15px/1 Inter,system-ui,sans-serif!important}}",
      // the same space above the title on every landing page
      ":is(" + L + "," + A + "," + I + ") body>:is(section.hero,.hero,.w-hero,section.ash,header.atlas-header){padding-top:clamp(36px,4.5vw,60px)!important}",
      ":is(" + L + "," + A + "," + I + ") body>:is(section.hero,.hero,.w-hero,section.ash,header.atlas-header) :is(.container,.hero-inner,.in,.ash-in,.header-inner){padding-top:0!important;margin-top:0!important}",
      // one body font: the guides library intro was the last serif paragraph on a landing page
      L + " .library-intro-inner :is(p,blockquote){font-family:Manrope,system-ui,sans-serif!important}",
      // the line under a title
      ":is(" + L + "," + A + "," + I + ") :is(.hero,.w-hero,.ash,.atlas-header,.hero-inner,.container,.in,.ash-in,.header-text,.kph-head) h1~p{font-size:" + LEAD + "!important;line-height:1.55!important;font-family:Manrope,system-ui,sans-serif!important}",
      ":is(" + C + "," + AB + ") :is(section.hero,div.hero,.a-hero) :is(.hero-sub,h1~p){font-size:calc(" + LEAD + " / var(--rc-zh,1))!important;line-height:1.55!important}",
      // section headings and body text
      ":is(" + L + "," + A + "," + C + ") " + S + ">h2{font-size:calc(" + H2 + " / var(--rc-z))!important;line-height:1.2!important}",
      // Journal Club entries keep most section headings inside a box (section>.box>h2): same size as every section heading
      C + " main.a-main :is(section,.box,article,aside)>h2{font-size:calc(" + H2 + " / var(--rc-z))!important;line-height:1.2!important}",
      // Section titles on hub and landing pages take the Kidney Care "More on the map" style: Manrope 600, tight tracking,
      // balanced lines (Dr. Rivero, Dec 14 2026: "I like the font ... We should use it more often"; scope he chose = hub and
      // landing pages, not guide articles). Hero titles (h1), hero-panel titles, card titles and small labels keep theirs;
      // each page keeps its own heading color; print is unchanged.
      "@media screen{" + secTitleCss(S) + "}",
      ":is(" + L + "," + A + "," + C + ") :is(" + S + ">p," + S + ">:is(ul,ol)>li){font-size:calc(" + BODY + " / var(--rc-z))!important;line-height:1.7!important}",
      "}",
      // floating buttons hug the screen edges so they sit in the margin, not over text (Dr. Rivero, Nov 30 2026:
      // "Move out all floating widgets closer to the edge so it won't obscure any body text")
      "@media screen and (min-width:641px){",
      ":is(.float-controls,.scroll-top-btn,.rcm-srch-fab,.atl-theme){right:8px!important}",
      ":is(.float-controls-left,.print-btn,.dl-fab,.rcn-fab,.rcf-fab){left:8px!important}",
      ".ckd-widget{left:8px!important}.ckd-widget-toggle{width:44px!important;height:44px!important;border-radius:12px!important;padding:0!important;justify-content:center!important;font-size:0!important;gap:0!important}",
      ".ckd-widget-toggle>:not(:first-child){display:none!important}",
      // Symptom Check becomes an icon button above the right-hand stack
      ".sc-fab{right:8px!important;width:44px!important;height:44px!important;padding:0!important;justify-content:center!important;border-radius:12px!important}",
      ".sc-fab .sc-fab-text{display:none!important}",
      "}",
      // one card style across the sections: same corners, outline and lift on hover (Dr. Rivero, Nov 30 2026: cohesion);
      // each section keeps its own colors
      "html:not(" + HOME + "):not(" + TOUR + ") :is(.guide-tile,.latest-card,.lib-nc,.pathway-tile,.how-to-card,.acad-track,.tc-branch,.tc-subtrack," +
        ".related-card,.jc-card,.jc-item,.dd-tool,.atl-sec,.atl-rc,.al-cat,.al-rc,.thumb-card,.kp-mc,.calc-card,.xpl,.lc-card,.tc-card)" +
        "{border-radius:14px!important;border-width:1px!important;border-style:solid!important;transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") :is(.related-card,.dd-tool){border-color:var(--rc-card-bd)!important}",
      // Academy info cards (.tc-card) lose their 4px teal left edge: the same quiet 1px outline on all four sides as every other card (Dec 1 2026)
      "html:not(" + HOME + "):not(" + TOUR + ") .tc-card{border-left-color:var(--border,var(--rc-card-bd))!important}",
      // calm outlines (Dec 1 2026, Dr. Rivero: "The outline of the tiles hurts my eyes"): a card with no border color of
      // its own got the text color (navy / near-white) on every side once the rule above made all four sides solid.
      // Default every card to a quiet neutral line (a page's own border color still wins: :where has no weight).
      ":root{--rc-card-bd:rgba(127,140,160,.22);--rc-ring:#1a6b72}html[data-theme~=dark]{--rc-card-bd:rgba(255,255,255,.10);--rc-ring:#7fd0d6}",
      ":where(.guide-tile,.latest-card,.lib-nc,.pathway-tile,.how-to-card,.acad-track,.tc-branch,.tc-subtrack,.related-card,.jc-card,.jc-item,.dd-tool,.atl-sec,.atl-rc,.al-cat,.al-rc,.thumb-card,.kp-mc,.calc-card,.xpl,.lc-card,.tc-card){border-color:var(--rc-card-bd)}",
      // guides index rows: neutral 1px outline, a thin category edge at reduced strength, a little air between rows;
      // the category color shows on hover / keyboard focus, with a focus ring of at least 3:1
      "html:not(" + HOME + "):not(" + TOUR + ") .guide-tile{border-color:var(--rc-card-bd)!important;border-left:3px solid color-mix(in srgb,var(--cat-color,#64748b) 45%,transparent)!important;margin-bottom:8px!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") .guide-tile:is(:hover,:focus-visible){border-color:color-mix(in srgb,var(--cat-color,#64748b) 55%,transparent)!important;border-left-color:var(--cat-color,#64748b)!important}",
      "html[data-theme~=dark]:not(" + HOME + "):not(" + TOUR + ") .guide-tile:is(:hover,:focus-visible){border-color:color-mix(in srgb,var(--cat-color,#64748b) 45%,#fff 25%)!important;border-left-color:color-mix(in srgb,var(--cat-color,#64748b) 60%,#fff)!important}",
      ":is(.guide-tile,.latest-card,.related-card,.calc-card,.lc-card,.jc-item):focus-visible{outline:2px solid var(--rc-ring)!important;outline-offset:2px!important}",
      "@media (hover:hover){html:not(" + HOME + "):not(" + TOUR + ") :is(.guide-tile,.latest-card,.lib-nc,.pathway-tile,.acad-track,.tc-branch,.tc-subtrack," +
        ".related-card,.jc-item,.dd-tool,.atl-sec,.atl-rc,.al-cat,.al-rc,.thumb-card,.kp-mc,.calc-card,.lc-card):hover" +
        "{transform:translateY(-2px)!important;box-shadow:0 10px 24px rgba(0,0,0,.18)!important}}",
      "@media (prefers-reduced-motion:reduce){:is(.guide-tile,.latest-card,.related-card,.jc-item,.kp-mc,.atl-sec,.al-rc,.calc-card):hover{transform:none!important}}",
      "html[data-shade=epaper] :is(.guide-tile,.latest-card,.related-card,.jc-item,.kp-mc,.atl-sec,.al-rc,.calc-card):hover{transform:none!important;box-shadow:none!important}",
      // one footer line on every page: centered, same size, same rule above it (guides, guides index, Atlas, Videos, Journal Club ...)
      // and one text color (Dec 1 2026): #4a5568 on light pages, #e8eaf0 in Dark (12.4:1 on #0f1520; Dim lifts it via build_theme_dim.py)
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer:is(.guide-footer,.w-foot,.atlas-footer,.site-footer):not(.rcm-ft){text-align:center!important;font:500 13.5px/1.6 Manrope,system-ui,sans-serif!important;" +
        "padding:26px var(--rc-edge)!important;border-top:1px solid rgba(127,140,160,.22)!important;margin-top:40px!important;background:transparent!important;letter-spacing:normal!important;display:block!important;color:#4a5568!important}",
      "html[data-theme~=dark]:not(" + HOME + "):not(" + TOUR + ") body>footer:is(.guide-footer,.w-foot,.atlas-footer,.site-footer):not(.rcm-ft){color:#e8eaf0!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer:is(.guide-footer,.w-foot,.atlas-footer,.site-footer):not(.rcm-ft) :is(p,div,span){color:inherit!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer:is(.guide-footer,.w-foot,.atlas-footer,.site-footer):not(.rcm-ft) a{color:inherit!important;text-decoration:underline!important;text-underline-offset:2px;letter-spacing:normal!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer.atlas-footer:not(.rcm-ft)>*{display:block!important;letter-spacing:normal!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer:is(.guide-footer,.w-foot,.atlas-footer,.site-footer):not(.rcm-ft) :is(.footer-inner,p,div){text-align:center!important;max-width:none!important;margin-left:auto!important;margin-right:auto!important;justify-content:center!important;font:inherit!important}",
      // the guides index footer has three columns (physician, clinic schedule, online) and a disclaimer: the same line style,
      // the columns kept (one column on phones), each column's small heading still in capitals
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer.site-footer .footer-inner{display:grid!important;gap:16px 28px!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer.site-footer .footer-heading{font-weight:700!important;letter-spacing:.1em!important;text-transform:uppercase;margin-bottom:4px!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer.site-footer .footer-name{font-weight:700!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer.site-footer .footer-links{align-items:center!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>footer.site-footer .footer-disclaimer{margin-top:18px!important;padding-top:16px!important;border-top:1px solid rgba(127,140,160,.22)!important}",
      // one top bar color on every page (some older guides set their own darker navy)
      "html .site-header.rcm-nav{background:#1f3864!important;border-bottom:1px solid rgba(255,255,255,.08)!important}",
      // older guides' own section bars (.algo-nav, .toc) look and sit like the standard section bar (.nav-strip)
      "html:not(" + HOME + "):not(" + TOUR + ") body>nav:is(.algo-nav,.toc){background:var(--white,#fff)!important;border-bottom:1px solid var(--border,#d8dee8)!important;border-top:0!important;box-shadow:none!important;top:56px!important}",
      "html[data-theme~=dark]:not(" + HOME + "):not(" + TOUR + ") body>nav:is(.algo-nav,.toc){background:#141c2a!important;border-color:#2a3548!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>nav:is(.algo-nav,.toc)>:is(.algo-nav-inner,.toc-in){display:flex!important;gap:4px!important;padding:12px 0!important;overflow-x:auto!important;scrollbar-width:none;" +
        "max-width:min(var(--rc-read),calc(100% - 2 * var(--rc-edge)))!important;margin-left:var(--rc-edge)!important;margin-right:auto!important;box-sizing:content-box!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>nav:is(.algo-nav,.toc) a{white-space:nowrap!important;font:500 13px/1.4 Manrope,system-ui,sans-serif!important;letter-spacing:normal!important;text-transform:none!important;" +
        "color:var(--text-muted,#5b6578)!important;text-decoration:none!important;padding:6px 14px!important;border-radius:20px!important;border:1px solid transparent!important;background:transparent!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>nav:is(.algo-nav,.toc) a:hover{border-color:var(--border,#d8dee8)!important;background:var(--bg,#f9fafb)!important}",
      "html[data-theme~=dark]:not(" + HOME + "):not(" + TOUR + ") body>nav:is(.algo-nav,.toc) a:hover{background:#1a2535!important;color:var(--text)!important}",
      "html:not(" + HOME + "):not(" + TOUR + ") body>nav:is(.algo-nav,.toc) .anl-num{display:none!important}",
      // responsive content: pictures and videos never wider than their column, long words wrap, card headers wrap
      "html:not(" + HOME + "):not(" + TOUR + ") :is(main,.section,article) :is(img,video){max-width:100%;height:auto}",
      "html:not(" + HOME + "):not(" + TOUR + ") :is(main,.section,article) :is(p,li,dd,td,dt,figcaption){overflow-wrap:anywhere}",
      // A compact explainer may live in a narrow grid column on a tablet. Reserve its caption's
      // min-content width and let the thumbnail shrink, so Share never spills into the gutter.
      ".xpl{grid-template-columns:minmax(0,176px) minmax(min(120px,100%),1fr)!important}.xpl .xpl-thumb{width:100%!important;max-width:176px}.xpl .xpl-cap{overflow-wrap:anywhere}",
      "@media(max-width:520px){.xpl{grid-template-columns:minmax(0,132px) minmax(min(120px,100%),1fr)!important}}",
      ".myth-header{flex-wrap:wrap!important}",
      // grid and two-column cards may shrink below their content width; unit toggles wrap
      "html:not(" + HOME + "):not(" + TOUR + ") :is(.two-col,.three-col,[class*='-grid'],[class$='grid'])>*{min-width:0}",
      ".unit-toggle{flex-wrap:wrap;max-width:100%}",
      ".intro-callout{position:relative;overflow:clip}",
      // clinician badge chips were styled for a navy hero; the pastel hero needs darker gold text
      // Daylight / Twilight on reading pages (Dec 23 2026, Dr. Rivero): the hero band picks up the landing pages' light, the
      // reading surface below stays plain. Night is the original dark design. Landing pages (data-landing) are lit by
      // assets/landing-lighting.css; the author, why-free and physiology tour pages keep their own art.
      ":root{--rc-day:radial-gradient(ellipse at 84% -30%,#ffffffd9,transparent 56%),linear-gradient(125deg,#c9e8f4,#d6f0ee 54%,#eef8f5);" +
        "--rc-day-md:radial-gradient(ellipse at 84% -30%,#ffffffd9,transparent 56%),linear-gradient(125deg,#d2e4f8,#dfedf9 54%,#f1f6fc);" +
        "--rc-dusk:radial-gradient(ellipse at 80% -24%,#c589896b,transparent 56%),linear-gradient(125deg,#29284a,#35355f 54%,#1c2b4e)}",
      "@media screen{" + DAY + " body:not(.physician-mode) :is(section,div).hero{background:var(--rc-day)}" +
        DAY + " body:not(.physician-mode) .audience-tabs{background:#cfebf3}" +
        DAY + " body.physician-mode :is(section,div).hero{background:var(--rc-day-md)}" +
        DAY + " body.physician-mode .audience-tabs{background:#d8e7f8}" +
        DUSK + " body :is(section.hero,div.hero,.a-hero,.hp-hero,.w-hero,.kj-hero){background:var(--rc-dusk)!important}" +
        DUSK + " body :is(.audience-tabs,.nav-strip){background:#25264a!important;border-color:#45466f!important}}",
      // Kidney Kitchen: white on the bright dark-mode teal was 1.7-2.9:1
      "html[data-theme~=dark] .kk :is(.kk-dtab,.kk-seg button[aria-pressed=true],.kk-seg button.on),html[data-theme~=dark] :is(.hero,.kk) .kk-btn:not(.alt):not(.ghost){background:#0f6b72!important;color:#fff!important}",
      "@media screen{" + DAY + " .hero .hero-sub em{color:#805300}}",
      "section.hero .clin-badge{color:#6f5310;border-color:rgba(150,112,28,.45);background:rgba(212,175,79,.14)}",
      "html[data-theme~=\"dark\"] section.hero .clin-badge{color:#e2c06a;border-color:rgba(226,192,106,.45);background:rgba(226,192,106,.08)}",
      // read time per audience tab (patch_reading_time.py writes both)
      "body:not(.physician-mode) .hero-readtime .rt-md,body.physician-mode .hero-readtime .rt-pt{display:none}",
      // homepage decorations (glow orbs, wave lines) must not widen the page on phones
      "html" + HOME + " body{overflow-x:clip}",
      ".rcm-tscroll{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%}",
      // short tips ("Tip: tap the ribbon ...") appear in one place on every page: just below the top bar, never over it
      ".rcn-toast{bottom:auto!important;top:calc(env(safe-area-inset-top,0px) + 68px)!important}",
      // the old "Auto · Dim / Desktop" strip under the menu (calculators): its appearance button repeats the round one, so it
      // goes; Desktop view becomes a round button at the bottom left like on the guides (Dr. Rivero, Nov 30 2026)
      "html:has(.float-controls #darkToggle) .guide-toggle-bar #darkToggle{display:none!important}",
      "html body>.guide-toggle-bar:has(#desktopToggle):not(:has(#tab-pt,#tab-md)){position:fixed!important;left:8px!important;bottom:24px!important;top:auto!important;right:auto!important;z-index:9990!important;" +
        "display:flex!important;flex-direction:column-reverse!important;gap:12px!important;background:none!important;border:0!important;padding:0!important;margin:0!important;width:auto!important;height:auto!important;box-shadow:none!important;backdrop-filter:none!important}",
      "html body>.guide-toggle-bar:has(#desktopToggle):not(:has(#tab-pt,#tab-md)) .toggle-btn{width:44px!important;height:44px!important;padding:0!important;border-radius:12px!important;justify-content:center!important;gap:0!important;" +
        "background:#1e293b!important;color:#e3c26a!important;border:1px solid rgba(255,255,255,.14)!important;box-shadow:0 4px 14px rgba(0,0,0,.28)!important}",
      "html body>.guide-toggle-bar:has(#desktopToggle):not(:has(#tab-pt,#tab-md)) .toggle-btn span{display:none!important}",
      "html body>.guide-toggle-bar:has(#desktopToggle):not(:has(#tab-pt,#tab-md)) .toggle-btn svg{width:20px!important;height:20px!important}",
      "@media print{html body>.guide-toggle-bar{display:none!important}}",
      // phones: there is no margin wide enough, so the floating buttons slide away while you read (scrolling down)
      // and come back when you scroll up, stop near the end, or reach the top
      // form fields: an outline of at least 3:1 against the page in every appearance (WCAG 1.4.11; Dec 1 2026 theme audit).
      // Only the border color: fields drawn without a border keep none.
      ":root{--rc-field-bd:#7a879b}html[data-theme~=dark]{--rc-field-bd:#8a96a8}",
      ":is(input:not([type=checkbox],[type=radio],[type=range],[type=color],[type=file],[type=hidden],[type=submit],[type=button],[type=reset],[type=image]),select,textarea){border-color:var(--rc-field-bd)!important}",
      // One shape for floating icon containers. Keep grouped controls, map pins, pulses and icon artwork intact.
      "html body :is(#darkToggle:not(.toggle-btn),#darkToggleF,#darkToggle2,#floatDarkBtn,#dark-toggle,.float-controls .float-btn,.float-controls-left .float-btn,.rcm-lf-main,.print-btn,.dl-fab,.scroll-top-btn,.rcm-srch-fab,.rcn-fab,.rcf-fab,.sc-fab,.atl-theme,.atl-x){border-radius:12px!important}",
      "html body :is(.maplibregl-ctrl-attrib.maplibregl-compact,.maplibregl-ctrl-attrib-button){border-radius:6px!important}",
      "html body #why-free .leaf-motion-toggle{border-radius:12px!important}",
      "@media(max-width:640px){html body :is(.sch-tab,.pa-tab,.ca-tab,.at-tab,.dd-app-tab,.erd-tab){border-radius:12px!important}}",
      ".rcm-fw-theme{right:max(8px,env(safe-area-inset-right,0px))!important;bottom:max(24px,calc(env(safe-area-inset-bottom,0px) + 8px))!important}",
      "@media screen and (max-width:640px){",
      "html{--rc-dock-h:56px;--rc-dock-offset:var(--rc-dock-pill-h,0px);--rc-dock-size:clamp(38px,10.5vw,44px);--rc-dock-sa:env(safe-area-inset-bottom,0px)}",
      // a bottom bar under the dock (phone tab bar, calculator pill/result bar) already covers the iPhone home-indicator area,
      // so the dock must not add it a second time (Dec 12 2026: a 34 px empty band under the dock buttons on iPhones)
      "html.rcm-dock-lifted{--rc-dock-sa:0px}html.rcm-dock-lifted.rcm-tb-on .rcm-tb{box-shadow:none}",
      "html:has(body.rcm-tts-on){--rc-dock-offset:calc(var(--rcm-tts-h,86px) + var(--rc-dock-pill-h,0px))}",
      "html:has(.rcm-dock-item) body{padding-bottom:calc(var(--rc-dock-h) + var(--rc-dock-offset) + 16px + var(--rc-dock-sa))!important}",
      "html body .rcm-dock{display:block;position:fixed;z-index:9989;left:0;right:0;bottom:var(--rc-dock-offset);height:calc(var(--rc-dock-h) + var(--rc-dock-sa));background:var(--white,#fff);border-top:1px solid var(--border,#d8dee8);transition:transform .25s,opacity .25s;pointer-events:none}",
      "html[data-theme~=dark] body .rcm-dock{background:#141c2a;border-color:#2a3548}",
      "html[data-shade=dim] body .rcm-dock{background:#141c2a!important;border-color:#2a3548!important}",
      "html[data-shade=epaper] body .rcm-dock{background:#fff;border-color:#000;box-shadow:none}",
      "html body :is(#rcm-dock-control,.rcm-fw).rcm-dock-item{position:fixed!important;top:auto!important;bottom:calc(var(--rc-dock-offset) + 8px + var(--rc-dock-sa))!important;margin:0!important;translate:none!important;transform:none!important;z-index:9990!important}",
      "html body .rcm-dock-item:not(.float-controls):not(.float-controls-left):not(.ckd-widget),html body :is(.float-controls,.float-controls-left).rcm-dock-item .float-btn,html body .rcm-dock-item .ckd-widget-toggle{width:var(--rc-dock-size)!important;height:var(--rc-dock-size)!important;min-width:0!important;padding:0!important;box-sizing:border-box!important}",
      "html body :is(.float-controls,.float-controls-left).rcm-dock-item{display:flex;flex-direction:row!important;gap:8px!important;width:auto!important;height:var(--rc-dock-size)!important}",
      "html body .rcm-dock-item .sc-fab-text{display:none!important}html body .rcm-dock-item .rcm-lf,html body .rcm-dock-item .rcm-lf-main{width:var(--rc-dock-size)!important;height:var(--rc-dock-size)!important}html body .rcm-dock-item svg{width:20px!important;height:20px!important}",
      "html body .rcm-dock-item :is(.float-tooltip,.rcn-tip,.rcf-tip){top:auto!important;bottom:calc(100% + 8px)!important;left:0!important;right:auto!important;transform:none!important;max-width:calc(100vw - 40px);white-space:normal}",
      "html body .rcm-dock-right :is(.float-tooltip,.rcn-tip,.rcf-tip){left:auto!important;right:0!important}",
      "html body :is(.rcn-drawer,#rc-theme-toast){bottom:calc(var(--rc-dock-offset) + var(--rc-dock-h) + 8px + var(--rc-dock-sa))!important}",
      "html body .rcm-tts-bar{bottom:env(safe-area-inset-bottom,0px)!important}",
      "html.rcm-fw-hide body:not(.rcm-tts-on) :is(#rcm-dock-control,.rcm-dock,.rcm-dock-item),html body.rcm-tts-playing :is(#rcm-dock-control,.rcm-dock,.rcm-dock-item){transform:translateY(calc(var(--rc-dock-h) + var(--rc-dock-offset) + var(--rc-dock-sa)))!important;opacity:0!important;pointer-events:none!important}",
      "}",
      "@media screen and (max-width:640px){html body :is(.sch-tab,.pa-tab,.ca-tab,.dd-app-tab).rcm-dock-item img{width:24px!important;height:24px!important}html body :is(.sch-tab,.pa-tab,.ca-tab,.dd-app-tab).rcm-dock-item span{display:none!important}}",
      ".rcm-dock{display:none}.rcm-dock[hidden]{display:none!important}.rcm-fw-duplicate{display:none!important}",
      "@media screen and (min-width:641px) and (max-width:1099px){html.cv-tf .cv-out.cv-barred{left:var(--rc-edge)!important;right:var(--rc-edge)!important}}",
      "@media screen and (max-width:640px){html.cv-tf .cv-bbar{right:var(--rc-edge)!important;padding-right:0!important}}",
      "@media(prefers-reduced-motion:reduce){html body :is(.rcm-dock,.rcm-dock-item){transition:none!important}}",
      "@media print{html body .rcm-dock{display:none!important}}",
      // "This page" sheet (one bottom bar on phones, Dec 13 2026)
      "html.rcm-pg body .rcm-dock{display:none!important}",
      "html.rcm-pg:has(.rcm-dock-item) body{padding-bottom:calc(70px + env(safe-area-inset-bottom,0px))!important}",
      "html.rcm-pg body .erd-tab.rcm-dock-item span{display:none!important}html.rcm-pg body :is(#rcm-dock-control,.rcm-fw,.rcm-dock-item).rcm-dock-item{z-index:9996!important;transition:opacity .18s,visibility .18s!important}",
      "html.rcm-pg:not(.rcm-pg-open) body .rcm-dock-item{opacity:0!important;visibility:hidden!important;pointer-events:none!important}",
      ".rcm-pg-sheet,.rcm-pg-scrim{display:none}",
      "html.rcm-pg-open .rcm-pg-scrim{display:block;position:fixed;inset:0;z-index:9993;background:rgba(3,14,30,.45)}",
      "html.rcm-pg-open .rcm-pg-sheet{display:block;position:fixed;left:8px;right:8px;z-index:9994;background:var(--white,#fff);border:1px solid var(--border,#d8dee8);border-radius:18px;box-shadow:0 -10px 30px rgba(12,36,82,.18)}",
      "html[data-theme~=dark] .rcm-pg-sheet{background:#1a2535!important;border-color:#2c3a52!important;box-shadow:0 -10px 30px rgba(3,14,30,.55)!important}",
      "html[data-shade=epaper] .rcm-pg-sheet{background:#fff!important;border-color:#000!important;box-shadow:none!important}",
      ".rcm-pg-h{position:absolute;left:16px;top:13px;font:700 12px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--text-muted,#5a6578)}",
      "html[data-theme~=dark] .rcm-pg-h{color:#9ba6b8}",
      ".rcm-pg-l{position:absolute;text-align:center;font:600 12px/1.2 Inter,system-ui,sans-serif;color:var(--text,#1e2a38);white-space:nowrap}",
      "html[data-theme~=dark] .rcm-pg-l{color:#e8eaf0}html[data-shade=epaper] .rcm-pg-l{color:#000}",
      ".rcm-tb [data-t=page][hidden]{display:none!important}html.rcm-pg-open .rcm-tb{z-index:9995!important}",
      "@media print{.rcm-pg-sheet,.rcm-pg-scrim{display:none!important}}",
      ".rcm-fw{transition:opacity .25s,transform .25s}",
      "@media (max-width:640px){html.rcm-fw-hide .rcm-fw{opacity:0!important;pointer-events:none!important}}",
      "html.rcm-fw-hide .calc-nav-pill{opacity:0!important;pointer-events:none!important;transition:opacity .25s}",
      "@media (prefers-reduced-motion:reduce){.rcm-fw{transition:none}}",
      // Design checklist polish (Dr. Rivero, Dec 12 2026: "I don't want my vibe-coded website to look vibe-coded").
      // 1. Never remove the focus ring: a keyboard focus ring on every link, button and control, even where a page or a
      //    shared script set outline:none and relied on a faint tint. Mouse and touch clicks do not show it (:focus-visible).
      ":root{--rc-ring:#1a6b72}html[data-theme=dark]{--rc-ring:#8fd3d8}html[data-shade=epaper]{--rc-ring:#000}",
      "html body :is(a[href],button,summary,[role=button],[role=tab],[role=link],[role=menuitem],[role=option],[role=switch],[role=checkbox],[role=radio],video[controls],[tabindex]:not([tabindex='-1'])):focus-visible{outline:2px solid var(--rc-ring)!important;outline-offset:2px!important}",
      "html body .site-header :is(a[href],button,[role=button]):focus-visible,html body .rcm-nav-panel :is(a[href],button):focus-visible,html body .rcm-dp :is(a[href],button):focus-visible{outline-color:#ecd08a!important}",
      // 2. Slashed zeros in code, so 0 and O never look alike.
      //    Manrope and Inter body fonts have no slashed zero, so code uses the system monospace (SF Mono / Menlo / Consolas
      //    all draw 0 with a slash or dot) at the size of the text around it.
      "html body :is(code,kbd,samp,pre){font-family:ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace!important;font-variant-numeric:slashed-zero;font-feature-settings:'zero' 1}",
      "html body :is(code,kbd,samp){font-size:.92em}",
      // 3. Highlights stick out a little past the text (search results, study highlights); the negative margin keeps the
      //    words where they were.
      "mark,.rcn-hl{padding:.08em .24em!important;margin:0 -.24em!important;border-radius:.25em!important;-webkit-box-decoration-break:clone;box-decoration-break:clone}",
      // 4. Button labels never wrap: these rows wrap the buttons instead, or the label shrinks a little on small phones.
      ".hp-btns .hp-btn{white-space:nowrap;flex:1 1 auto;justify-content:center}",
      ".rcm-share-big{white-space:nowrap}@media (max-width:400px){.rcm-share-big{padding:0 8px;letter-spacing:.03em}}",
      ".reset-bar .clear-btn{white-space:nowrap;flex:none}",
      ".cv-sh button{white-space:nowrap;max-width:100%}@media (max-width:400px){.cv-sh button{font-size:min(16px,4.2vw)!important}}",
      // 5. Hang opening quote marks outside the text edge. Safari does it natively; elsewhere site-nav.js wraps the mark
      //    in .rcm-hq (hangQuotes below), and Safari then skips the margin so it never hangs twice.
      "body{hanging-punctuation:first}",
      ".rcm-hq{margin-left:-.42em}@supports (hanging-punctuation:first){.rcm-hq{margin-left:0}}",
      // Batch 2, approved Dec 13 2026 (Dr. Rivero: "Both"): one teal/navy family from the Care Loop colors, and fewer lines.
      ':root:not([data-theme=dark]){--teal:#00756d!important;--teal-mid:#008c82!important;--teal-light:#e4f3f1!important;--navy:#0c2452!important;--rc-ring:#00756d}',
      'html[data-theme=dark]:is(:has(main.container .section),:has(#gi-toolbar)){--teal:#2aa89d!important;--teal-mid:#2aa89d!important}',
      'html:has(main.container .section) .section{border-bottom:0!important}',
      'html:has(main.container .section) .section+.section{padding-top:24px!important}',
      'html:has(main.container .section) .alert{border-left:0!important;border-radius:12px!important}',
      'html:has(main.container .section) .section table:not(.heat-map) td{border-left:0!important;border-bottom:0!important}',
      'html:has(main.container .section) .section table:not(.heat-map) tbody tr:nth-child(even) td{background:color-mix(in srgb,var(--teal) 5%,transparent)}',
      'html:has(main.container .section) :is(.nutrition-card,.as-card,.calc-card,.symptom-item,.related-card){border-color:transparent!important;background:color-mix(in srgb,var(--teal) 5%,var(--white,#fff))!important}',
      'html:has(#gi-toolbar) a.guide-tile:not(#rcx1):not(#rcx2):not(#rcx3){border:0!important;background:color-mix(in srgb,var(--cat-color,#00756d) 5%,#fff)!important}',
      'html:has(#gi-toolbar) a.guide-tile:not(#rcx1):not(#rcx2):not(#rcx3):hover{background:color-mix(in srgb,var(--cat-color,#00756d) 10%,#fff)!important}',
      'html[data-theme=dark]:has(#gi-toolbar) a.guide-tile:not(#rcx1):not(#rcx2):not(#rcx3){background:#212d43!important}',
      'html[data-theme=dark]:has(#gi-toolbar) a.guide-tile:not(#rcx1):not(#rcx2):not(#rcx3):hover{background:#283650!important}',
      'html:has(#gi-toolbar) :is(.section-header,.meta-tag){border-color:transparent!important}',
      'html:has(#gi-toolbar) :is(.lib-nc,.pathway-tile){border-color:transparent!important}',
      'html:has(#gi-toolbar) .lib-tool{border:0!important;background:color-mix(in srgb,var(--teal) 6%,#fff)!important}',
      'html[data-theme=dark]:has(#gi-toolbar) .lib-tool{background:#1a2535!important}',
      // Contrast fixes, Dec 13 2026 (Dr. Rivero: check every component's contrast in Light, Dim, Dark and E-paper; fix
      // through CSS, no layout change). Colors only. Measured with a Playwright sweep of all guides (WCAG AA: 4.5:1 text,
      // 3:1 large text).
      // 1. Related-guide cards: Batch 2 gave them a pale tint, but the older guides still paint the title white and the
      //    tag mint, so 226 guides had white-on-white titles in Light and E-paper.
      'html:has(main.container .section) .related-card{color:var(--text-mid,#2c3a4a)!important}',
      'html:has(main.container .section) .related-card :is(.related-card-title,h3,h4,strong,b){color:var(--text,#1e2a38)!important}',
      'html:has(main.container .section) .related-card .related-card-tag{color:var(--teal,#00756d)!important}',
      'html[data-theme~=dark]:has(main.container .section) .related-card{color:#c0cad8!important}',
      'html[data-theme~=dark]:has(main.container .section) .related-card :is(.related-card-title,h3,h4,strong,b){color:#e8eaf0!important}',
      'html[data-theme~=dark]:has(main.container .section) .related-card .related-card-tag{color:#7fd8cb!important}',
      // 2. White text on a teal chip or button in Dark and Dim: the dark-mode teal is bright (it is a text color there),
      //    so white on it fell to 2.9:1. These components take a deep teal instead. Only the --teal variable changes,
      //    so a chip in another color keeps its own color.
      'html[data-theme~=dark] :is(.calc-card-icon,.step-num,.algo-step-num,.mechanism-num,.mech-num,.mech-n,.risk-num,.anl-num,.iief-num,.tk-num,.domain-num,.pill-num,.pill-icon,.tl-dot,.new-badge,.spec-badge,.dim-badge,.ln-wt-badge,.bar-value,.print-btn,.dl-fab,.c3-head,.supp-card-head,.stat-card,.sp-teal,.pill-teal,thead th,' +
        '.calc-btn:not([class*=ghost]):not(.secondary):not(.reset),.calc-run,.btn-primary,.po-btn-primary,.tx-btn-primary,.ob-btn-primary,.tb-btn.primary,.tb-btn:not(.ghost),.prom-calc-btn,.mhs-btn-print,.quiz-btn:not(.qz-retake),.tool-btn.go,.tool-btn:not(.reset),.rx-print-btn,.ipss-btn-print,.hout-dl-btn,.vlog-btn-print,.nt-calc-btn,.sw-btn,.upload-btn:not(.upload-btn-alt),.cta-btn:not(.secondary),' +
        ':is(.prom-tab-btn,.po-tab,.tx-tab,.hd-tab,.ex-tab,.ob-tab,.ln-tab,.mhs-tab-btn):is(.active,[aria-selected=true]),.ln-pill.sel){--teal:#0f5f63;--teal-mid:#0f5f63}',
      // 3. Gold accent words in hero titles and subtitles stay bright on the dark hero.
      'html[data-theme~=dark] .hero .hero-sub em,html[data-theme~=dark] .hero h1 em{color:#e2b95f}',
      // 4. Stat cards on a teal panel in Light and E-paper: the panel goes one step deeper so the gold number (3:1) and the
      //    white label and source (4.5:1) read.
      'html:not([data-theme~=dark]) .stat-card{--teal:#005650}',
      'html:not([data-theme~=dark]) .stat-card .stat-source{color:rgba(255,255,255,.78)!important}',
      // 5. Figure captions inside a figure that stays white in Dark keep dark text.
      'html[data-theme~=dark] .illus-wrap-light :is(figcaption,.fig-desc,dt,dd,figcaption p,figcaption span){color:#2a3548!important}',
      // 6. Navy headings that the dark token swap never reached.
      'html[data-theme~=dark] details.glossary-acc :is(h4,h4 span){color:#e8eaf0!important}',
      // 7. Links with no color of their own (browser blue #0000ee) on dark panels.
      ':where(html[data-theme~=dark]) :where(a:link,a:visited){color:#8ab4f8}',
      // 8. E-paper: section heroes force near-black text, but the explainer card's Share button keeps its colored fill.
      'html[data-shade=epaper] .xpl .xpl-share,html[data-shade=epaper] .xpl .xpl-share *{color:#fff!important;-webkit-text-fill-color:#fff!important}',
      //    Other panels that keep a dark fill in E-paper: the lab tools' hero meta box and reel arrows turn white like the
      //    rest of their hero; the Atlas video durations and the Listen button keep white text.
      'html[data-shade=epaper] :is(.lil-hero,.cnh-hero) .hero-meta,html[data-shade=epaper] :is(.lil-hero,.cnh-hero) .hero-meta :is(time,span,a),html[data-shade=epaper] :is(.lil-controls,.cnh-controls) button{background:#fff!important;border-color:#555!important}',
      'html[data-shade=epaper] .vr-item .vr-thumb .vr-len,html[data-shade=epaper] .rcm-tts-row button.rcm-tts-ui,html[data-shade=epaper] .rcm-tts-row button.rcm-tts-ui *{color:#fff!important;-webkit-text-fill-color:#fff!important}',
      'html[data-shade=epaper] .pl-copy .hero-tag{color:#111!important}',
      // 9. Navy byline text (Published, Read time, References) on the heroes that stay dark in Light.
      'html:not([data-theme~=dark]) :is(.pl-copy,.msl-intro-strip,.pl-layout) .hero-meta :is(time,strong,span,a),html:not([data-theme~=dark]) .msl-intro-strip .dd-crumb{color:#c9d8e4!important}',
      // Tinted shadows (checklist): shadows on the colored landing heroes take the hero's own dark hue, not gray-black.
      'html .glf .glm-slide{box-shadow:0 18px 35px rgba(1,26,30,.55)}',
      'html .cl-scene.rcm-fx-visual{box-shadow:0 28px 80px rgba(1,26,30,.32)}',
      'html .bkf-page.bkf-l{box-shadow:inset -18px 0 22px -14px rgba(3,18,32,.3)}',
      'html .bkf-page.bkf-r{box-shadow:inset 18px 0 22px -14px rgba(3,18,32,.3)}',
      'html .rx-paper{box-shadow:0 18px 40px rgba(3,20,30,.42),inset 0 0 0 1px rgba(3,20,30,.07)}',
      'html .wl-visual.wlsr{box-shadow:0 25px 70px rgba(3,16,32,.36)}',
      'html .wlsr .wlsr-screen{box-shadow:0 0 0 6px #050c15,0 18px 44px rgba(3,14,30,.5)}',
      'html .hl-preview{box-shadow:0 24px 70px rgba(1,30,32,.16)}',
      'html .hl-paper{box-shadow:12px 14px 0 -4px #8ab8af28,24px 26px 0 -8px #8ab8af12,0 24px 40px rgba(1,30,32,.42)}',
      // No thin small text (checklist): the physiology tour's body weight is 300; its small labels and notes read at 400.
      'html'+TOUR+' :is(.cap-num,.cap-tag,label,.egfr-gfr-unit,.egfr-live-head,.egfr-metric-unit,.egfr-elapsed,p,.egfr-disclaimer,.dr-creds,a,.dr-qr-label,.scroll-cue,.rcf-mod,.rcf-hint){font-weight:400}',
      // svh (checklist): video and Journal Club image lightboxes size to the small viewport so phone toolbars never crop them.
      '@supports (height:100svh){html #rx-lb img{max-height:100svh}html :is(.hp-thumbs,.hp-side){max-height:calc(100svh - 150px)}@media (min-width:601px){html :is(.rx-list,.va-list):not(.atl-drw){max-height:calc(100svh - 24px)}html:has(.asb-scope) .atlas-sidebar:not(.atl-drw){max-height:calc(100svh - var(--asb-top,56px) - 104px)!important}html:has(.asb-scope) :is(.rx-list,.va-list,.m3-list):not(.atl-drw){max-height:calc(100svh - var(--asb-top,0px) - 92px)!important}}html #vid-lb .vlb-body{width:min(95vw,1280px,calc((100svh - 190px) * 16 / 9))}html .lb-img{max-height:72svh}@media (max-width:600px){html .lb-img{max-height:58svh}}html:has(link[rel=canonical][href^="https://renalcarematters.com/journal-club/"]) #img-lb .lb-img{max-height:calc(100svh - 80px)}@media (max-width:600px){html #vid-lb .vlb-body{width:100vw}}@media (max-height:500px) and (orientation:landscape){html #vid-lb .vlb-body{width:min(100vw,calc(100svh * 16 / 9))}html #vid-lb video{max-height:100svh}}}',
      // Eased fades (checklist): thumbnail fade masks ease in instead of a straight two-stop ramp.
      ':is(.related-card-thumb,.lc-thumb,.latest-thumb){-webkit-mask-image:linear-gradient(to right,transparent,rgba(0,0,0,.04) 9%,rgba(0,0,0,.15) 18%,rgba(0,0,0,.33) 27%,rgba(0,0,0,.55) 36%,rgba(0,0,0,.78) 45%,rgba(0,0,0,.93) 52%,#000 58%)!important;mask-image:linear-gradient(to right,transparent,rgba(0,0,0,.04) 9%,rgba(0,0,0,.15) 18%,rgba(0,0,0,.33) 27%,rgba(0,0,0,.55) 36%,rgba(0,0,0,.78) 45%,rgba(0,0,0,.93) 52%,#000 58%)!important}',
      // Balanced table columns (Dec 13 2026, Dr. Rivero: "some tables have very narrow columns (1st column) with others very wide").
      // Auto layout gave a short-text column a sliver (one word per line) while a long-text column took the rest, and 15
      // guides kept their first column on one line (nowrap), so it took up to 2/3 of the table. Every column now has a floor
      // (the first a little wider), long words wrap instead of spilling, and on phones a table too wide for the floors
      // scrolls sideways in its own box (.rcm-tscroll / the guides' phone rule) instead of chopping words. Calculator units
      // and heat maps keep their own layouts; tables of 7+ columns get a smaller floor so they still fit a tablet.
      'html body table:not(.heat-map):not(:is(.calc-wrap,.calc-card,[data-calc-unit],.cv-cols) table) :is(td,th){overflow-wrap:break-word}',
      'html body table:not(.heat-map):not(:is(.calc-wrap,.calc-card,[data-calc-unit],.cv-cols) table) tr:not(:has(>:nth-child(7)))>:is(td,th){min-width:6.5em}',
      'html body table:not(.heat-map):not(:is(.calc-wrap,.calc-card,[data-calc-unit],.cv-cols) table) tr:has(>:nth-child(2)):not(:has(>:nth-child(7)))>:is(td,th):first-child{min-width:8.5em;white-space:normal}',
      'html body table:not(.heat-map):not(:is(.calc-wrap,.calc-card,[data-calc-unit],.cv-cols) table) tr:has(>:nth-child(7))>:is(td,th){min-width:5em}',
      '@media (max-width:640px){html body table:not(.heat-map):not(:is(.calc-wrap,.calc-card,[data-calc-unit],.cv-cols) table) tr:not(:has(>:nth-child(7)))>:is(td,th){min-width:7.5em}}',
      // Green Nephrology review on iPad (Dec 13 2026, Dr. Rivero agreed): (1) Related guides fill each row, so an odd last card
      // is not left alone beside an empty slot; (2) justified text inside narrow cards and columns opened gaps and hyphen splits,
      // so it is left-aligned there (long section paragraphs stay justified); (3) the footer reading list (.rcm-refs-list) is
      // left-aligned with one source per line; (4) figure captions inherit the caption's own
      // centered alignment instead of the section's justify, with a small inset so the first letter clears the image edge.
      'html:not(#rcx1):not(#rcx2) body .guide-footer p.rcm-refs-list{text-align:left!important;max-width:none}',
      'html body .related-guides :is(.related-grid,.related-cards){display:flex!important;flex-wrap:wrap}html body .related-guides :is(.related-grid,.related-cards)>*{flex:1 1 240px;min-width:0}',
      'html body .section :is([class*=card],[class*=-col]>*,[class*=grid]>*,[class*=-row]>*,.br,.step-body,.alert-body) p{text-align:left;hyphens:manual;-webkit-hyphens:manual}',
      ':where(main,.container,section) figure>figcaption{padding-left:.6em;padding-right:.6em}html body :is(.section,figure) figure>figcaption p,html body .section figcaption p{text-align:inherit;hyphens:manual;-webkit-hyphens:manual}',
    ].join("");
  }
  // Back-to-top on every lengthy page (Dr. Rivero, Dec 6 2026: "For all lengthy pages ... apply the floating widget to go
  // back to the top of the page", reference /academy/). Pages that already ship the Academy-style .scroll-top-btn keep their
  // own; any other page gets the same button here when it is at least 2.5 screens tall. It shows after 300 px of scrolling,
  // like the Academy, and the stacking code below places it in the right-hand column (or the phone dock).
  (function () {
    var b = null, H = document.documentElement;
    function longPage() { return (H.scrollHeight || 0) >= innerHeight * 2.5; }
    function vis() { if (b) b.classList.toggle("visible", (window.pageYOffset || 0) > 300); }
    function check() { if (b) { b.classList.toggle("rcm-btt-short", !longPage()); vis(); } }
    function make() {
      if (b || document.querySelector(".scroll-top-btn") || !document.body) return;
      var s = document.createElement("style");
      s.id = "rcm-btt-css";
      s.textContent = ".scroll-top-btn.rcm-btt{position:fixed;bottom:80px;right:24px;width:44px;height:44px;border-radius:50%;" +
        "background:#1f3864;color:#fff;border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0;" +
        "box-shadow:0 4px 16px rgba(0,0,0,.25);transition:transform .2s,box-shadow .2s,opacity .2s;z-index:9996;opacity:0;pointer-events:none}" +
        ".scroll-top-btn.rcm-btt.visible{opacity:1;pointer-events:auto}" +
        ".scroll-top-btn.rcm-btt.rcm-btt-short{display:none}" +
        ".scroll-top-btn.rcm-btt:hover{background:#162848;transform:scale(1.1);box-shadow:0 6px 20px rgba(0,0,0,.35)}" +
        ".scroll-top-btn.rcm-btt:focus-visible{outline:3px solid #e2c06a;outline-offset:2px}" +
        ".scroll-top-btn.rcm-btt svg{width:18px;height:18px}" +
        ".scroll-top-btn.rcm-btt .p-tip{position:absolute;right:54px;background:rgba(31,56,100,.92);color:#fff;font:500 12px/1.3 Manrope,system-ui,sans-serif;" +
        "white-space:nowrap;padding:5px 10px;border-radius:6px;opacity:0;pointer-events:none;transition:opacity .15s}" +
        ".scroll-top-btn.rcm-btt:hover .p-tip{opacity:1}" +
        "html[data-theme~=dark] .scroll-top-btn.rcm-btt{background:#22375a;box-shadow:0 0 0 1px rgba(226,232,240,.45),0 4px 16px rgba(0,0,0,.4)}" +
        "html[data-theme~=dark] .scroll-top-btn.rcm-btt:hover{background:#2b4570}" +
        "@media (prefers-reduced-motion:reduce){.scroll-top-btn.rcm-btt{transition:none}.scroll-top-btn.rcm-btt:hover{transform:none}}" +
        "@media print{.scroll-top-btn.rcm-btt{display:none!important}}";
      document.head.appendChild(s);
      b = document.createElement("button");
      b.type = "button";
      b.className = "scroll-top-btn rcm-btt no-print";
      b.setAttribute("aria-label", "Back to top");
      b.innerHTML = '<span class="p-tip">Back to top</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" ' +
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><polyline points="18 15 12 9 6 15"/></svg>';
      b.addEventListener("click", function () {
        var smooth = !matchMedia("(prefers-reduced-motion: reduce)").matches;
        window.scrollTo({ top: 0, behavior: smooth ? "smooth" : "auto" });
        var t = document.querySelector("h1") || document.body;   // keyboard users land at the page title
        if (t && t !== document.body) { if (!t.hasAttribute("tabindex")) t.setAttribute("tabindex", "-1"); try { t.focus({ preventScroll: true }); } catch (e) {} }
      });
      document.body.appendChild(b);
      check();
      var tk = false;
      window.addEventListener("scroll", function () { if (tk) return; tk = true; requestAnimationFrame(function () { tk = false; vis(); }); }, { passive: true });
      window.addEventListener("resize", check, { passive: true });
    }
    // registered before the stacking code's listeners, so the button exists (and has its size) when it is placed
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", make); else make();
    window.addEventListener("load", function () { make(); check(); setTimeout(check, 1500); });
  })();
  // tag the floating buttons and hide them while scrolling down (phones; the calculators' bottom pill everywhere)
  (function () {
    var FW = ".rcm-lf-solo,.float-controls,.float-controls-left,.print-btn,.dl-fab,.scroll-top-btn,.rcm-srch-fab,.rcn-fab,.rcf-fab,.sc-fab,.rcm-help-fab,.ckd-widget," +
      ".atl-theme,.atl-pill,.guide-toggle-bar,.sch-tab,.pa-tab,.ca-tab,.dd-app-tab,.at-tab,.erd-tab,.calc-nav-pill";
    var lastY = window.pageYOffset || 0, ticking = false, H = document.documentElement, SH = 0;
    function measure() { SH = H.scrollHeight || 0; }
    function tag() {
      var l = document.querySelectorAll(FW);
      for (var i = 0; i < l.length; i++) if (!l[i].classList.contains("rcm-fw") && !l[i].querySelector("#tab-pt,#tab-md")) l[i].classList.add("rcm-fw");
      // Older Atlas pages have a fixed Appearance button without a floating-control class.
      // Only adopt fixed buttons: inline Appearance controls keep their page layout.
      var themes = document.querySelectorAll('#darkToggle,#darkToggleF,#darkToggle2,#floatDarkBtn,#dark-toggle');
      for (var j = 0; j < themes.length; j++) {
        var e = themes[j];
        if (!e.closest('.float-controls') && !e.matches('.float-btn,.atl-theme') && getComputedStyle(e).position === 'fixed') {
          e.classList.add('rcm-fw', 'rcm-fw-theme');
        }
      }
    }
    function onScroll() {
      if (ticking) return; ticking = true;
      requestAnimationFrame(function () {
        ticking = false;
        var y = window.pageYOffset || 0, d = y - lastY, nearEnd = SH && y + innerHeight >= SH - 120;
        if (y < 80 || nearEnd || d < -6) { if (H.classList.contains("rcm-fw-hide")) H.classList.remove("rcm-fw-hide"); }
        else if (d > 6) { if (!H.classList.contains("rcm-fw-hide")) H.classList.add("rcm-fw-hide"); }
        if (Math.abs(d) > 6) lastY = y;
      });
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", tag); else tag();
    // One owner for phone positions and both tablet margin columns.
    var owned = [], dockBar;
    // One bottom bar on phones (Dec 13 2026, Dr. Rivero chose "Build it"): where the phone tab bar (nav-aids.js) shows,
    // the page tools leave the dock and sit in a "This page" sheet opened from the tab bar, so the reader keeps ~56 px.
    var pgSheet, pgScrim, pgBtn, pgLabels = [];
    var PG_ICON = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="4" y="4" width="6" height="6" rx="1.5"/><rect x="14" y="4" width="6" height="6" rx="1.5"/><rect x="4" y="14" width="6" height="6" rx="1.5"/><rect x="14" y="14" width="6" height="6" rx="1.5"/></svg>';
    function pgName(e) {
      if (e.matches('.float-controls')) return e.querySelector('.rcm-lf') ? 'Language · Look' : 'Appearance';
      var M = [['.rcf-fab','Focus'],['.print-btn','Print'],['.dl-fab','Download'],['.scroll-top-btn','Top'],['.sc-fab','Symptom check'],['.rcm-help-fab','Help'],['.rcm-srch-fab','Search'],
        ['.sch-tab','Schola'],['.erd-tab','Emergency'],['.pa-tab','Paratus'],['.ca-tab','Calculo'],['.dd-app-tab','Dosis'],['.ckd-widget','CKD Live'],['.rcm-fw-theme,.atl-theme','Appearance'],['.rcm-lf-solo','Language']];
      for (var i = 0; i < M.length; i++) if (e.matches(M[i][0])) return M[i][1];
      if (e.matches('.rcn-fab')) return /note/i.test(e.getAttribute('aria-label') || '') ? 'Notes' : 'Bookmarks';
      return (e.getAttribute('aria-label') || e.title || '').split(/[,(]/)[0].trim().slice(0, 18);
    }
    function pgOpen(on) {
      H.classList.toggle('rcm-pg-open', on);
      if (pgBtn) { pgBtn.setAttribute('aria-expanded', on ? 'true' : 'false'); pgBtn.classList.toggle('on', on); }
      if (on && pgSheet) setTimeout(function () { var f = owned.filter(function (e) { return e.offsetParent !== null || getComputedStyle(e).position === 'fixed'; })[0]; f = f && (f.matches('button,a') ? f : f.querySelector('button,a')); if (f) f.focus({ preventScroll: true }); }, 200);
    }
    function pageSheet(items) {
      var tb = document.querySelector('.rcm-tb'), use = !!(tb && items.length && getComputedStyle(tb).display !== 'none' && getComputedStyle(tb).position === 'fixed');
      H.classList.toggle('rcm-pg', use);
      if (!use) { H.classList.remove('rcm-pg-open'); if (pgBtn) pgBtn.hidden = true; pgLabels.forEach(function (l) { l.remove(); }); pgLabels = []; return; }
      if (!pgBtn || !tb.contains(pgBtn)) {
        pgBtn = document.createElement('button'); pgBtn.type = 'button'; pgBtn.setAttribute('data-t', 'page'); pgBtn.setAttribute('aria-expanded', 'false');
        pgBtn.setAttribute('aria-controls', 'rcm-pg-sheet'); pgBtn.innerHTML = PG_ICON + '<span>This page</span>';
        var menu = tb.querySelector('[data-t=menu]'); tb.insertBefore(pgBtn, menu || null);
        pgBtn.addEventListener('click', function () { pgOpen(!H.classList.contains('rcm-pg-open')); });
      }
      pgBtn.hidden = false;
      if (!pgSheet) {
        pgScrim = document.createElement('div'); pgScrim.className = 'rcm-pg-scrim'; document.body.appendChild(pgScrim);
        pgScrim.addEventListener('click', function () { pgOpen(false); });
        pgSheet = document.createElement('div'); pgSheet.id = 'rcm-pg-sheet'; pgSheet.className = 'rcm-pg-sheet'; pgSheet.setAttribute('role', 'group'); pgSheet.setAttribute('aria-label', 'Tools for this page');
        pgSheet.innerHTML = '<div class="rcm-pg-h">On this page</div>'; document.body.appendChild(pgSheet);
        document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && H.classList.contains('rcm-pg-open')) { pgOpen(false); if (pgBtn) pgBtn.focus(); } });
        // a tap on a page tool closes the sheet, except the language and appearance group, which opens its own choices above itself
        document.addEventListener('click', function (e) { if (!H.classList.contains('rcm-pg-open')) return; var it = e.target.closest && e.target.closest('.rcm-dock-item'); if (it && !it.matches('.float-controls')) setTimeout(function () { pgOpen(false); }, 0); }, true);
      }
      pgLabels.forEach(function (l) { l.remove(); }); pgLabels = [];
      var size = items[0].offsetHeight || 44, pad = 16, colW = Math.floor((innerWidth - 16 - 2 * pad) / 4), rowH = size + 30;
      var col = 0, row = 0, cells = [];
      items.forEach(function (e) {
        var span = Math.min(4, Math.max(1, Math.ceil((e.offsetWidth + 12) / colW)));
        if (col + span > 4) { col = 0; row++; }
        cells.push([e, col, row, span]); col += span;
      });
      var rows = row + 1, base = tb.offsetHeight + 8, top = 38;
      pgSheet.style.height = (top + rows * rowH + 8) + 'px'; pgSheet.style.bottom = base + 'px';
      cells.forEach(function (c) {
        var e = c[0], x = 8 + pad + c[1] * colW + (c[3] * colW - e.offsetWidth) / 2, yb = base + 8 + (rows - 1 - c[2]) * rowH + 24;
        e.style.setProperty('left', Math.round(x) + 'px', 'important'); e.style.setProperty('right', 'auto', 'important');
        e.style.setProperty('bottom', yb + 'px', 'important');
        var l = document.createElement('span'); l.className = 'rcm-pg-l'; l.setAttribute('aria-hidden', 'true'); l.textContent = pgName(e);
        l.style.left = (pad + c[1] * colW) + 'px'; l.style.width = (c[3] * colW) + 'px'; l.style.bottom = ((rows - 1 - c[2]) * rowH + 8) + 'px';
        pgSheet.appendChild(l); pgLabels.push(l);
      });
    }
    // Coalesce every trigger (load timers, resize, body class changes, observers) into one run per frame:
    // each run reads layout, so back-to-back calls forced a reflow each (742 ms on a guide, Dec 9 2026).
    var stackQueued = 0;
    function stack() { if (stackQueued) return; stackQueued = requestAnimationFrame(function () { stackQueued = 0; stackNow(); }); }
    function stackNow() {
      tag();
      // Legacy guides can carry two Appearance controls. Keep one shared entry point.
      var themes=[].slice.call(document.querySelectorAll('.float-controls :is(#darkToggle,#darkToggleF,#darkToggle2,#floatDarkBtn,#dark-toggle)'));
      themes.forEach(function(e,i){e.classList.toggle('rcm-fw-duplicate',i < themes.length-1);});
      owned.forEach(function(e){ ['left','right','bottom','transform','translate'].forEach(function(p){e.style.removeProperty(p);}); e.classList.remove('rcm-dock-item','rcm-dock-right'); });
      owned = [];
      var left = [], right = [];
      function add(list, selector) {
        document.querySelectorAll(selector).forEach(function(e) {
          var c = getComputedStyle(e);
          if (c.display !== 'none' && c.position === 'fixed' && e.offsetWidth && !left.includes(e) && !right.includes(e)) list.push(e);
        });
      }
      add(left,'.rcf-fab'); add(left,'.rcn-fab'); add(left,'.print-btn'); add(left,'.dl-fab'); if(matchMedia('(max-width:640px)').matches){add(left,'.rcm-help-fab');add(left,'.sch-tab,.pa-tab,.ca-tab,.dd-app-tab');var tbOn=document.querySelector('.rcm-tb');if(tbOn&&getComputedStyle(tbOn).display!=='none')add(left,'.erd-tab');} add(left,'.float-controls-left'); add(left,'.ckd-widget');
      var floatGroups=[].slice.call(document.querySelectorAll('.float-controls'));
      if(matchMedia('(max-width:640px)').matches)floatGroups.sort(function(a,b){return Number(!!a.querySelector('.rcm-lf'))-Number(!!b.querySelector('.rcm-lf'));});
      floatGroups.forEach(function(e){
        var c=getComputedStyle(e); if(c.display==='none'||c.position!=='fixed'||!Array.prototype.some.call(e.children,function(k){return getComputedStyle(k).display!=='none';})) return;
        (matchMedia('(max-width:640px)').matches ? right : (c.left!=='auto' && e.getBoundingClientRect().left < innerWidth/2 ? left : right)).push(e);
      });
      add(right,'.rcm-fw-theme,.atl-theme,.rcm-lf-solo'); add(right,'.rcm-srch-fab'); add(right,'.scroll-top-btn'); add(right,'.sc-fab'); add(right,'.rcm-help-fab');
      if (matchMedia('(max-width:640px)').matches) {
        if (!dockBar) { dockBar=document.createElement('div');dockBar.className='rcm-dock';dockBar.setAttribute('aria-hidden','true');document.body.appendChild(dockBar); }
        dockBar.hidden = !left.length && !right.length;
        // Write classes first, read every width once (the dock class resizes buttons), then write positions.
        [left,right].forEach(function(group,side){
          group.forEach(function(e){ e.dataset.rcmPositioned='1'; e.classList.add('rcm-dock-item'); if(side)e.classList.add('rcm-dock-right'); });
        });
        var dockW=[left,right].map(function(group){ return group.map(function(e){ return e.offsetWidth; }); });
        [left,right].forEach(function(group,side){
          var x=0;
          group.forEach(function(e,gi){
            e.style.setProperty('bottom','calc(var(--rc-dock-offset) + 8px + var(--rc-dock-sa))','important');
            e.style.setProperty(side?'right':'left','calc(var(--rc-edge) + '+x+'px)','important');
            e.style.setProperty(side?'left':'right','auto','important');
            x+=dockW[side][gi]+8;owned.push(e);
          });
        });
        pageSheet(left.concat(right));
        var bottomChrome=document.querySelectorAll('.calc-nav-pill,.cv-out.cv-barred,.cv-bbar,.rcm-tb'), lift=0;
        bottomChrome.forEach(function(e){
          var c=getComputedStyle(e);
          if(c.display==='none' || c.position!=='fixed')return;
          var r=e.getBoundingClientRect();
          lift=Math.max(lift,e.classList.contains('rcm-tb')?e.offsetHeight:innerHeight-r.top);   // the phone tab bar (nav-aids.js) slides away, so use its height
          if(window.ResizeObserver && !e._rcmDockObserver){e._rcmDockObserver=new ResizeObserver(stack);e._rcmDockObserver.observe(e);}
        });
        if(lift)H.style.setProperty('--rc-dock-pill-h',lift+'px');
        else H.style.removeProperty('--rc-dock-pill-h');
        if(H.classList.contains('rcm-dock-lifted')!==!!lift)H.classList.toggle('rcm-dock-lifted',!!lift);
      } else {
        pageSheet([]);
        if(dockBar)dockBar.hidden=true;
        H.style.removeProperty('--rc-dock-pill-h');H.classList.remove('rcm-dock-lifted');
        // Print/view controls are the base; bookmarks and Focus follow with 12px gaps.
        left.sort(function(a,b){function rank(e){return e.matches('.print-btn,.float-controls,.float-controls-left')?0:e.matches('.dl-fab')?1:e.matches('.rcn-fab')?2:3;}return rank(a)-rank(b);});
        // Right column, from the corner up: Help, Appearance and language, Search, Symptom Check. Back to top goes last, so while it is hidden it leaves no gap.
        right.sort(function(a,b){function rank(e){return e.matches('.rcm-help-fab')?0:e.matches('.float-controls,.rcm-fw-theme,.atl-theme,.rcm-lf-solo')?1:e.matches('.scroll-top-btn')?3:2;}return rank(a)-rank(b);});
        var rightTop=0;
        [left,right].forEach(function(group,side){var y=24,hs=group.map(function(e){return e.offsetHeight;});group.forEach(function(e,gi){e.dataset.rcmPositioned='1';e.style.setProperty(side?'right':'left','8px','important');e.style.setProperty(side?'left':'right','auto','important');e.style.setProperty('bottom',y+'px','important');y+=hs[gi]+12;owned.push(e);});if(side)rightTop=y;});
        // The guide side rail sits mid-screen: on a short window lift it clear of the column, and if both cannot fit, move the column beside it.
        var rail=document.querySelector('.rcm-rail'), railH=rail&&getComputedStyle(rail).position==='fixed'?rail.offsetHeight:0;
        if(railH&&right.length){
          var mid=Math.min(innerHeight/2,innerHeight-rightTop-railH/2), least=80+railH/2;
          rail.style.top=mid<innerHeight/2?Math.max(mid,Math.min(least,innerHeight/2))+'px':'';
          if(mid<least)right.forEach(function(e){e.style.setProperty('right',(rail.offsetWidth+8)+'px','important');});
        }
      }
      measure();
    }
    window.addEventListener('resize',stack,{passive:true});
    window.addEventListener('load',function(){stack();setTimeout(stack,1600);setTimeout(stack,4200);
      new MutationObserver(function(){stack();}).observe(document.body,{attributes:true,attributeFilter:['class']});
    });

  })();
  // tables wider than their column scroll sideways inside their own box instead of widening the page
  (function () {
    if (document.querySelector('link[rel=canonical][href="https://renalcarematters.com/"]')) return;
    function wrapTables() {
      var ts = document.querySelectorAll("body table");
      for (var i = 0; i < ts.length; i++) {
        var t = ts[i], p = t.parentElement; if (!p || p.classList.contains("rcm-tscroll")) continue;
        var ox = getComputedStyle(p).overflowX; if (ox === "auto" || ox === "scroll") continue;
        if (t.getBoundingClientRect().width > p.clientWidth + 2) {
          var w = document.createElement("div"); w.className = "rcm-tscroll";
          p.insertBefore(w, t); w.appendChild(t);
        }
      }
    }
    var rt = null;
    window.addEventListener("load", wrapTables);
    window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(wrapTables, 250); }, { passive: true });
  })();
  if (!document.getElementById("rcm-site-nav-css")) {
    var st = document.createElement("style");
    st.id = "rcm-site-nav-css";
    st.textContent = css;
    (document.head || header).appendChild(st);
  }

  var SVG = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"';
  var btn = document.createElement("button");
  btn.type = "button";
  btn.className = "rcm-nav-btn";
  btn.setAttribute("aria-expanded", "false");
  btn.setAttribute("aria-controls", "rcm-nav-panel");
  // The approved Care Loop replaces the beacon; the same button still opens/closes the menu.
  btn.innerHTML = '<img class="rcm-care-menu" src="/brand/care-loop-v2/master/rcm-symbol-reverse.svg" width="26" height="26" alt="">' +
    '<span>Menu</span>';

  // a div, not <nav>: some pages style every nav element (e.g. the About page's legacy fixed bar)
  var panel = document.createElement("div");
  panel.className = "rcm-nav-panel";
  panel.id = "rcm-nav-panel";
  panel.setAttribute("role", "navigation");
  panel.setAttribute("aria-label", "Site menu");
  // Sub-links listed right under their card in both menus (Dr. Rivero, Nov 28 2026)
  // Academy: track anchors and the custom curriculum builder
  var TRACKS = [["track-physicians", "Physicians", "#8fb0e8"], ["track-nursing", "Nurses", "#5ec2c6"],
    ["renal-technician-program", "Technicians", "#f2a36b"], ["track-ancillary", "Ancillary Staff", "#7fd39a"],
    ["track-administrative", "Admin Staff", "#b9a3e3"], ["track-patients", "Patients", "#f08cb5"],
    ["/academy/custom-curriculum", "Custom Curriculum Builder", "#5ec2c6"]];   // Patients (Dr. Rivero, Nov 28 2026): the Patients & Care Partners track
  // Emergency Readiness (Dr. Rivero, Nov 28 2026): its own card under Learn
  var EMERGENCY_LINKS = [["/academy/resuscitation-lab", "Resuscitation Lab", "#f0938a"], ["/academy/resuscitation-lab-practice", "Megacode Practice Lab", "#f0938a"],
    ["/academy/disaster-preparedness", "Disaster Readiness", "#f2a36b"], ["/academy/disaster-preparedness-practice", "Disaster Drills", "#f2a36b"]];   // Dr. Rivero, Nov 28 2026: sixth pill
  // Guides: New / Updated open those groups of the Latest & Updated section; ?for= sets the audience filter on /guides/
  var GUIDE_LINKS = [["/guides/#latest-new", "New", "#7fd39a"], ["/guides/#latest-updated", "Updated", "#ecd08a"],
    ["/guides/?for=patients", "Patients & Care Partners", "#5ec2c6"], ["/guides/?for=nurses", "Nephrology Nurses", "#5ec2c6"],
    ["/guides/?for=technicians", "Renal Technicians", "#f2a36b"], ["/guides/?for=physicians", "Physicians", "#8fb0e8"],
    ["/guides/?for=dietitians", "Dietitians", "#7fd39a"]];
  // Journal Club (Dr. Rivero, Nov 30 2026): anchors on the Journal Club landing page
  var JOURNAL_LINKS = [["/journal-club/#latest", "Latest appraisals", "#c9a3e8"], ["/journal-club/#appraise", "Appraise it yourself", "#b9a3e3"],
    ["/journal-club/#method", "How we appraise", "#b9a3e3"], ["/journal-club/#verdicts", "Verdict labels", "#ecd08a"]];
  // Handouts (Dr. Rivero, Dec 1 2026): categories of the Handouts landing page (/downloads/?cat=<key>)
  var HANDOUT_LINKS = [["/downloads/?cat=diet", "Diet & nutrition", "#ecd08a"], ["/downloads/?cat=dialysis", "Dialysis", "#5ec2c6"],
    ["/downloads/?cat=medicines", "Medicines & safety", "#f08cb5"], ["/downloads/?cat=logs", "Logs & trackers", "#7fd39a"],
    ["/downloads/?cat=emergencies", "Emergencies", "#f0938a"]];
  // Drug Reference tools
  // Most-used calculators (Dr. Rivero, Dec 3 2026); the Calculators card opens the full index.
  var K1 = "#5ec2c6", K2 = "#f2a36b";
  var CALC_LINKS = [["/guides/calc-egfr-ckd-epi", "eGFR (CKD-EPI 2021)", K1],
    ["/guides/calc-egfr-cystatin", "eGFR (cystatin C)", K1],
    ["/guides/calc-cockcroft-gault", "CrCl (Cockcroft–Gault)", K1],
    ["/guides/calc-proteinuria-uacr", "UACR", K1],
    ["/guides/calc-icd10-search", "ICD-10 search", K2],
    ["/drugs/scpwd-calculator", "SC/PWD discount", K2]];
  var NUTRI_LINKS = [["/guides/calc-ckd-nutrition-rx", "Nutrition Calculator & Meal Planner", "#8fd19e"], ["/guides/ckd-recipe-analyzer", "Recipe Analyzer", "#8fd19e"],
    ["/guides/ckd-label-scanner", "Food Label Scanner", "#8fd19e"]];   // Dr. Rivero, Dec 8 2026
  var DRUG_LINKS = [["/drugs/#dd-browse", "Monographs", "#f2a36b"], ["/drugs/interactions", "Interaction Analyzer", "#f2a36b"],
    ["/drugs/med-scheduler", "Med Scheduler", "#f2a36b"]];
  // Normal Kidney Physiology course (Nov 30 2026)
  var PHYS_LINKS = [["/guides/normal-kidney-physiology#map", "Course map", "#5ec2c6"], ["/guides/kidney-physiology", "Guided tour", "#5ec2c6"],
    ["/guides/normal-kidney-physiology#modules", "12 modules", "#5ec2c6"], ["/guides/calc-kidney-balance-explorer", "Balance Explorer", "#f2a36b"]];
  // Nephrology Visual Atlas sections (Dr. Rivero, Nov 30 2026: "add sections in the atlas as well")
  // Nov 30 2026 (Dr. Rivero): the Atlas card opens the landing page /atlas/; the five sections in his order
  var ATLAS_LINKS = [["/guides/nephrology-atlas-illustrations", "Illustrations", "#c9a3e8"], ["/guides/nephrology-atlas-3d", "3D Models", "#c9a3e8"],
    ["/guides/nephrology-atlas-pathology", "Biopsy Cases", "#f08cb5"], ["/guides/nephrology-atlas-radiology", "Radiology Cases", "#8fb0e8"],
    ["/guides/nephrology-atlas-videos", "Video Lessons", "#7fd3c8"]];
  // a real mouse or trackpad only: on a touch tablet, sub-links that open on hover could not be reached by a tap
  // Dec 20 2026 (Dr. Rivero: "on android mobile, the menu subcategories do not seem to collapse and expand"): any touch
  // screen counts as touch, even one that also reports a fine pointer (some Samsung phones, styluses, touch laptops)
  var hoverable = !!(window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches && !window.matchMedia("(any-pointer: coarse)").matches);
  var SUBS = { atlas: ATLAS_LINKS, physiology: PHYS_LINKS, academy: TRACKS, emergency: EMERGENCY_LINKS, guides: GUIDE_LINKS, journal: JOURNAL_LINKS, reasoning: [["/clinical-reasoning/#cases", "Choose a case", "#81d8c8"], ["/clinical-reasoning/#how", "How to use it", "#b9a3e3"], ["/clinical-reasoning/#method", "How cases are built", "#ecd08a"]], handouts: HANDOUT_LINKS, drugs: DRUG_LINKS, calculators: CALC_LINKS, nutrition: NUTRI_LINKS,
    review: [["/review", "Rate the site", "#ecd08a"], ["/visitor-reviews", "What visitors say", "#8fd19e"]] };   // results on their own page so they never anchor a rating (Dr. Rivero, Dec 14 2026)
  function subRow(list) {
    var tl = document.createElement("div");
    tl.className = "rsn-tracks";
    list.forEach(function (tr) {
      if (tr[2] === "h") { tl.classList.add("rsn-grouped"); var hd = document.createElement("div"); hd.className = "rsn-trh"; hd.textContent = tr[1]; tl.appendChild(hd); return; }
      var a = document.createElement("a");
      a.className = "rsn-trk";
      a.href = tr[0].charAt(0) === "/" ? tr[0] : "/academy/#" + tr[0];
      a.style.setProperty("--t", tr[2]);
      a.innerHTML = "<i></i><span></span>";
      a.lastChild.textContent = tr[1];
      tl.appendChild(a);
    });
    return tl;
  }
  var n = 0;
  function buildGroup(g, withTitle) {
    var items = g.items.filter(function (it) { return it[0] === "home" || validLink(hrefs[it[0]]); });
    if (!items.length) return null;
    var box = document.createElement("div");
    box.className = "rsn-g";
    box.setAttribute("data-g", g.id);
    if (g.title && withTitle) {
      var t = document.createElement("div");
      t.className = "rsn-gt";
      t.textContent = g.title;
      box.appendChild(t);
    }
    var grid = document.createElement("div");
    grid.className = "rsn-grid";
    items.forEach(function (it) {
      var k = it[0], d = ITEMS[k];
      if (k === "apphub") {
        var hub = document.createElement("div");
        hub.className = "rsn-hub";
        hub.style.setProperty("--i", n++);
        hub.innerHTML = '<button type="button" class="rsn-hh" aria-expanded="false"><span class="rsn-ic"><svg ' + SVG + '>' + d.icon + '</svg></span>' +
          '<span class="rsn-tx"><span class="rsn-nl"></span><span class="rsn-nh"></span></span>' +
          '<svg class="rsn-hc2" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m6 9 6 6 6-6"/></svg></button><div class="rsn-apps" hidden></div>';
        hub.querySelector(".rsn-nl").textContent = d.label;
        hub.querySelector(".rsn-nh").textContent = d.hint;
        APPS.forEach(function (ap) {
          var l = document.createElement("a");
          l.href = ap[1];
          l.setAttribute("aria-label", ap[0]);
          l.innerHTML = '<img width="48" height="48" loading="lazy" decoding="async" alt="" src="/brand/care-loop-v2/apps/' + ap[2] + '-64.png"><span></span>';
          l.querySelector("span").textContent = ap[0];
          hub.querySelector(".rsn-apps").appendChild(l);
        });
        var hh = hub.querySelector(".rsn-hh"), apd = hub.querySelector(".rsn-apps");   // folded until tapped (Dr. Rivero, Dec 6 2026)
        function hubSet(on) { apd.hidden = !on; hh.setAttribute("aria-expanded", on ? "true" : "false"); }
        hh.addEventListener("click", function () { hubSet(apd.hidden); });
        if (hoverable) {
          // Mouse screens (Dr. Rivero, Dec 8 2026: "auto expand and collapse App Hub"): the apps open after the pointer
          // rests on the card (or keyboard focus enters it) and fold again when the pointer or focus leaves.
          var ht = null;
          hub.classList.add("rsn-hub-auto");
          hub.addEventListener("mouseenter", function () { clearTimeout(ht); ht = setTimeout(function () { hubSet(true); }, 300); });
          hub.addEventListener("mouseleave", function () { clearTimeout(ht); ht = setTimeout(function () { if (!hub.contains(document.activeElement)) hubSet(false); }, 400); });
          hub.addEventListener("focusin", function () { clearTimeout(ht); hubSet(true); });
          hub.addEventListener("focusout", function (e) { if (!hub.contains(e.relatedTarget)) { clearTimeout(ht); hubSet(false); } });
        }
        grid.appendChild(hub);
        return;
      }
      var a = document.createElement("a");
      a.className = "rsn-card" + (it[1] ? " rsn-wide" : "");
      a.href = hrefs[k] || "/";
      a.style.setProperty("--i", n++);
      if (k === currentKey) a.setAttribute("aria-current", "page");
      a.innerHTML = '<span class="rsn-ic"><svg ' + SVG + '>' + d.icon + '</svg></span>' +
        '<span class="rsn-tx"><span class="rsn-nl"></span><span class="rsn-nh"></span></span>';
      a.querySelector(".rsn-nl").textContent = d.label;
      a.querySelector(".rsn-nh").textContent = d.hint;
      if (d.beta) {   // Beta tag (Dr. Rivero, Dec 7 2026: Renal Rx Check); the meaning is defined on the tool's page
        var bt = document.createElement("span"); bt.className = "rsn-beta"; bt.textContent = "Beta";
        a.querySelector(".rsn-nl").appendChild(bt);
      }
      if (SUBS[k] && (withTitle || !hoverable)) {
        // Phone menu (Dr. Rivero, Nov 28 2026): the sub-links fold under their card; a chevron button beside it
        // opens them. All start folded (Dr. Rivero, Nov 30 2026); the current card still shows "You are here".
        // Dec 20 2026: the same chevrons in the top-bar dropdowns on touch screens wider than a phone (phones turned
        // sideways, tablets, foldables), where the sub-links used to show fully open with no way to fold them.
        var row = document.createElement("div");
        row.className = "rsn-cw";
        var sub = subRow(SUBS[k]), sid = (withTitle ? "rsn-sub-" : "rsn-dsub-") + k, open = false;   // all folded on phones (Dr. Rivero, Nov 30 2026)
        sub.id = sid;
        if (!open) sub.hidden = true;
        var tg = document.createElement("button");
        tg.type = "button";
        tg.className = "rsn-more";
        tg.setAttribute("aria-controls", sid);
        tg.setAttribute("aria-expanded", open ? "true" : "false");
        tg.setAttribute("aria-label", (open ? "Hide " : "Show ") + d.label + " links");
        tg.style.setProperty("--i", n - 1);
        tg.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m6 9 6 6 6-6"/></svg>';
        tg.addEventListener("click", function () {
          var on = sub.hidden;
          sub.hidden = !on;
          tg.setAttribute("aria-expanded", on ? "true" : "false");
          tg.setAttribute("aria-label", (on ? "Hide " : "Show ") + d.label + " links");
        });
        row.appendChild(a);
        row.appendChild(tg);
        grid.appendChild(row);
        grid.appendChild(sub);
        return;
      }
      if (SUBS[k] && hoverable) {
        // Wide screens with a mouse (Dr. Rivero, Nov 30 2026: "collapse subtopics to better fit the screen, on hover expand"):
        // the sub-links stay folded under their card and open while the pointer (or keyboard focus) is on the card or its links.
        var hx = document.createElement("div");
        hx.className = "rcm-hx";
        a.insertAdjacentHTML("beforeend", '<span class="rcm-hc" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></span>');
        hx.appendChild(a);
        hx.appendChild(subRow(SUBS[k]));
        // once opened (after a short rest of the pointer) the sub-links stay open until the menu closes, so the cards below
        // never jump back up under the pointer (Dr. Rivero, Nov 30 2026: "Journal club impossible to click on mac")
        (function (h) {
          var t = null;
          h.addEventListener("mouseenter", function () { clearTimeout(t); t = setTimeout(function () { h.classList.add("rcm-hx-on"); }, 350); });
          h.addEventListener("mouseleave", function () { clearTimeout(t); });
        })(hx);
        grid.appendChild(hx);
        return;
      }
      grid.appendChild(a);
      if (SUBS[k]) grid.appendChild(subRow(SUBS[k]));
    });
    box.appendChild(grid);
    return box;
  }
  panel.classList.add("rsn-host");
  GROUPS.forEach(function (g) { var box = buildGroup(g, true); if (box) panel.appendChild(box); });

  var scrim = document.createElement("div");
  scrim.className = "rcm-nav-scrim";

  header.insertBefore(btn, header.firstChild);
  if (currentKey && ITEMS[currentKey] && currentKey !== "home") {
    var cur = document.createElement("span");
    cur.className = "rcm-nav-cur" + (ITEMS[currentKey].two ? " rcm-cur-2" : "");
    cur.setAttribute("aria-hidden", "true");
    cur.innerHTML = '<svg ' + SVG + '>' + ITEMS[currentKey].icon + '</svg><span></span>';
    cur.lastChild.textContent = ITEMS[currentKey].label;
    header.appendChild(cur);
  }
  header.appendChild(scrim);
  header.appendChild(panel);
  // the chips are hidden where the floating language switch serves the page (lang-hdr-hide); then the phone header
  // shows the section pill like every other page
  var hl = header.querySelector(".header-lang");
  if (hl && getComputedStyle(hl).display !== "none") header.classList.add("rcm-has-lang");
  header.classList.add("rcm-nav");
  if (getComputedStyle(header).position === "static") header.style.position = "relative";

  /* ---------- desktop / tablet: category bar with dropdowns ---------- */
  var CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m6 9 6 6 6-6"/></svg>';
  var dnav = document.createElement("div");
  dnav.className = "rcm-dnav";
  var dgroups = [], closeTimer = null, hoverOpenedAt = 0;
  GROUPS.forEach(function (g, gi) {
    if (g.title === "Orient") return;                 // the HOME brand link covers Orient on wide screens
    n = 0;                                             // card entrance stagger restarts in each dropdown
    var body = buildGroup(g, false);
    if (!body) return;
    var wrap = document.createElement("div");
    wrap.className = "rcm-dg";
    var keys = g.items.map(function (it) { return it[0]; });
    if (currentKey && keys.indexOf(currentKey) >= 0) wrap.classList.add("cur");
    var t = document.createElement("button");
    t.type = "button";
    t.className = "rcm-dt";
    t.setAttribute("aria-expanded", "false");
    t.setAttribute("aria-controls", "rcm-dp-" + gi);
    t.innerHTML = "<span></span>" + CHEV;
    t.firstChild.textContent = g.title;
    var dp = document.createElement("div");
    dp.className = "rcm-dp rsn-host";
    dp.id = "rcm-dp-" + gi;
    dp.setAttribute("role", "navigation");
    dp.setAttribute("aria-label", g.title);
    dp.appendChild(body);
    wrap.appendChild(t);
    wrap.appendChild(dp);
    dnav.appendChild(wrap);
    dgroups.push(wrap);
    t.addEventListener("click", function () {
      // a click right after the hover opened it keeps it open (otherwise hover + click would toggle it shut)
      if (wrap.classList.contains("open") && Date.now() - hoverOpenedAt < 600) return;
      openD(wrap.classList.contains("open") ? null : wrap);
    });
    if (hoverable) {
      // hover intent: when another menu is already open, switching waits a moment, so a pointer crossing a neighboring
      // title on its way into the open menu does not swap it
      var swapTimer = null;
      wrap.addEventListener("mouseenter", function () {
        clearTimeout(closeTimer); clearTimeout(swapTimer);
        if (wrap.classList.contains("open")) return;
        var other = dgroups.some(function (x) { return x !== wrap && x.classList.contains("open"); });
        swapTimer = setTimeout(function () { hoverOpenedAt = Date.now(); openD(wrap); }, other ? 350 : 60);
      });
      wrap.addEventListener("mouseleave", function () {
        clearTimeout(swapTimer); clearTimeout(closeTimer);
        closeTimer = setTimeout(function () { if (!dgroups.some(function (x) { return x.matches(":hover"); })) openD(null); }, 900);
      });
    }
    wrap.addEventListener("focusout", function (e) { if (!wrap.contains(e.relatedTarget)) { if (wrap.classList.contains("open")) openD(null); } });
  });
  var dZ = null;
  function openD(w) {
    dgroups.forEach(function (x) {
      var on = x === w;
      if (!on) { var hs = x.querySelectorAll(".rcm-hx-on"); for (var i = 0; i < hs.length; i++) hs[i].classList.remove("rcm-hx-on"); var hb = x.querySelectorAll(".rsn-hub-auto"); for (var j = 0; j < hb.length; j++) { hb[j].querySelector(".rsn-apps").hidden = true; hb[j].querySelector(".rsn-hh").setAttribute("aria-expanded", "false"); } }
      x.classList.toggle("open", on);
      x.querySelector(".rcm-dt").setAttribute("aria-expanded", on ? "true" : "false");
    });
    if (w) {
      if (dZ === null) { dZ = header.style.zIndex; header.style.zIndex = "100010"; }
      var dp = w.querySelector(".rcm-dp");
      dp.style.setProperty("--dx", "0px");
      var r = dp.getBoundingClientRect(), vw = document.documentElement.clientWidth, dx = 0;
      if (r.right > vw - 12) dx = vw - 12 - r.right;
      if (r.left + dx < 12) dx = 12 - r.left;
      dp.style.setProperty("--dx", Math.round(dx) + "px");
      dp.style.maxHeight = Math.max(200, window.innerHeight - r.top - 14) + "px";
    } else if (dZ !== null) { header.style.zIndex = dZ || ""; dZ = null; }
  }
  if (dgroups.length) {
    nav.appendChild(dnav);
    nav.classList.add("rcm-d");
    // pointerdown as well as click: iPad Safari sends no click for a tap on plain text or empty space, so an open
    // dropdown stayed open over the page (Nov 30 2026, Dr. Rivero: navigation fails on a tablet)
    var outside = function (e) { if (!dnav.contains(e.target)) openD(null); };
    document.addEventListener("click", outside);
    document.addEventListener("pointerdown", outside, { passive: true });
    dnav.addEventListener("click", function (e) { if (e.target.closest(".rcm-dp a")) openD(null); });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      var open = dnav.querySelector(".rcm-dg.open");
      if (open) { openD(null); open.querySelector(".rcm-dt").focus({ preventScroll: true }); }
    });
  }

  var savedZ = null;
  function setOpen(open, focusBtn) {
    if (open === header.classList.contains("rcm-open")) return;
    header.classList.toggle("rcm-open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.lastChild.textContent = open ? "Close" : "Menu";
    if (open) {
      savedZ = header.style.zIndex;
      header.style.zIndex = "100010";   // above floating buttons, the side rail and Academy notes tips (up to 100003)
      var first = panel.querySelector("a");
      if (first) first.focus({ preventScroll: true });
    } else {
      header.style.zIndex = savedZ || "";
      if (focusBtn) btn.focus({ preventScroll: true });
    }
  }
  btn.addEventListener("click", function () { setOpen(!header.classList.contains("rcm-open")); });
  scrim.addEventListener("click", function () { setOpen(false); });
  panel.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && header.classList.contains("rcm-open")) setOpen(false, true);
  });
  var mq = window.matchMedia ? window.matchMedia(PHONE) : null;
  if (mq) {
    var onChange = function () { if (!mq.matches) setOpen(false); else openD(null); };
    if (mq.addEventListener) mq.addEventListener("change", onChange); else if (mq.addListener) mq.addListener(onChange);
  }
  window.addEventListener("pageshow", function () { setOpen(false); });

  /* ---------- Sitewide search (Dr. Rivero, Dec 8 2026) ----------
   * A magnifier at the right end of the top bar (beside the Menu button on phones) opens an instant-results overlay
   * grouped by Guides, Handouts, Tools, Videos, Drugs, Academy, Journal Club and Pages. "/" and Ctrl/Cmd+K open it
   * (pages with their own search box keep "/" for it: those handlers run first and call preventDefault). The index,
   * data/site-search.json, is built by tools/search/build_site_search.py and fetched on first open only. */
  (function () {
    var SS = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"';
    var GLASS = '<svg ' + SS + '><circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.4-4.4"/></svg>';
    var mac = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent || "");
    var sb = document.createElement("button");
    sb.type = "button";
    sb.className = "rcm-sbtn";
    sb.setAttribute("aria-label", "Search the site");
    sb.setAttribute("aria-haspopup", "dialog");
    sb.title = "Search (/ or " + (mac ? "⌘" : "Ctrl+") + "K)";
    sb.innerHTML = GLASS;
    var st = document.createElement("style");
    st.id = "rcm-search-css";
    st.textContent = [
      ".rcm-sbtn{display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;margin:0 0 0 4px;padding:0;border:0;border-radius:12px;",
      "background:transparent;color:rgba(255,255,255,.86);cursor:pointer;flex-shrink:0;-webkit-tap-highlight-color:transparent;transition:background .15s,color .15s}",
      ".rcm-sbtn:hover{background:rgba(255,255,255,.1);color:#fff}.rcm-sbtn:focus-visible{outline:2px solid #e3c26a;outline-offset:1px}",
      ".rcm-sbtn svg{width:21px;height:21px;display:block}",
      "@media " + PHONE + "{.site-header.rcm-nav>.rcm-sbtn{margin-left:auto;width:44px;height:44px}.site-header.rcm-nav>.header-lang+.rcm-sbtn,.site-header.rcm-nav.rcm-has-lang>.rcm-sbtn{margin-left:4px}}",
      "@media (min-width: 641px) and (max-width: 900px){.rcm-dnav .rcm-sbtn{width:34px;margin-left:0}}",
      "@media print{.rcm-sbtn,.rcm-so{display:none!important}}",
      // overlay
      ".rcm-so{position:fixed;inset:0;z-index:100020;display:none;font-family:" + F + "}",
      ".rcm-so.on{display:block}",
      ".rcm-so-scrim{position:absolute;inset:0;background:rgba(8,16,32,.55);animation:rcmSoF .15s ease}",
      ".rcm-so-box{position:relative;margin:8vh auto 0;width:min(680px,calc(100vw - 32px));max-height:min(78vh,760px);display:flex;flex-direction:column;",
      "background:#fff;color:#1e2a38;border-radius:18px;box-shadow:0 30px 70px rgba(3,10,25,.4);overflow:hidden;animation:rcmSoIn .18s cubic-bezier(.2,.8,.2,1)}",
      "@keyframes rcmSoF{from{opacity:0}}@keyframes rcmSoIn{from{opacity:0;transform:translateY(-8px)}}",
      ".rcm-so-top{display:flex;align-items:center;gap:10px;padding:12px 14px;border-bottom:1px solid #e3e7ee}",
      ".rcm-so-top>svg{width:22px;height:22px;color:#1a6b72;flex:0 0 22px}",
      ".rcm-so-in{flex:1;min-width:0;height:44px;border:0!important;outline:0!important;background:transparent!important;box-shadow:none!important;",
      "font:500 18px/1.2 " + F + ";color:inherit;padding:0!important;margin:0;-webkit-appearance:none;appearance:none}",
      ".rcm-so-in::placeholder{color:#6b7689}",
      ".rcm-so-in::-webkit-search-cancel-button{display:none}",
      ".rcm-so-x{flex:0 0 auto;height:34px;padding:0 10px;border:1px solid #d5dbe5;border-radius:9px;background:transparent;color:#4a5568;",
      "font:600 12px/1 " + F + ";letter-spacing:.04em;cursor:pointer}",
      ".rcm-so-x:hover{background:#f1f4f8}.rcm-so-x:focus-visible{outline:2px solid #1a6b72;outline-offset:1px}",
      ".rcm-so-res{overflow-y:auto;overscroll-behavior:contain;padding:6px 8px 10px;flex:1}",
      ".rcm-so-gh{display:flex;align-items:center;gap:8px;margin:12px 8px 4px;font:800 11px/1.2 " + F + ";letter-spacing:.1em;text-transform:uppercase;color:#4a5568}",
      ".rcm-so-gh i{width:8px;height:8px;border-radius:50%;background:var(--c)}",
      ".rcm-so-gh span{font-weight:600;letter-spacing:.02em;text-transform:none;color:#6b7689}",
      ".rcm-so a.rcm-so-r{display:block;padding:9px 12px;border-radius:11px;text-decoration:none!important;color:inherit;border:1px solid transparent}",
      ".rcm-so a.rcm-so-r:hover,.rcm-so a.rcm-so-r.sel{background:#eef5f6;border-color:#cfe3e5}",
      ".rcm-so a.rcm-so-r:focus-visible{outline:2px solid #1a6b72;outline-offset:1px}",
      ".rcm-so-t{display:block;font:650 15px/1.3 " + F + ";color:#1f3864}",
      ".rcm-so-d{display:block;margin-top:2px;font:400 13px/1.4 " + F + ";color:#4a5568;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}",
      ".rcm-so mark{background:#fde9a8;color:inherit;border-radius:3px;padding:0 1px}",
      ".rcm-so-more{display:block;margin:2px 8px 4px;padding:6px 4px;border:0;background:none;color:#1a6b72;font:600 13px/1.2 " + F + ";cursor:pointer}",
      ".rcm-so-more:hover{text-decoration:underline}",
      ".rcm-so-msg{padding:22px 12px;color:#4a5568;font:400 14.5px/1.5 " + F + "}",
      ".rcm-so-chips{display:flex;flex-wrap:wrap;gap:8px;padding:4px 8px 8px}",
      ".rcm-so a.rcm-so-chip{display:inline-flex;align-items:center;gap:7px;padding:8px 12px;border-radius:999px;border:1px solid #d5dbe5;color:#1f3864;",
      "text-decoration:none!important;font:600 13.5px/1 " + F + "}",
      ".rcm-so a.rcm-so-chip:hover,.rcm-so a.rcm-so-chip.sel{background:#eef5f6;border-color:#9cc9cd}",
      ".rcm-so a.rcm-so-chip i{width:8px;height:8px;border-radius:50%;background:var(--c)}",
      ".rcm-so-foot{display:flex;gap:14px;justify-content:flex-end;padding:8px 14px;border-top:1px solid #e3e7ee;color:#6b7689;font:500 12px/1.2 " + F + "}",
      ".rcm-so-foot kbd{display:inline-block;min-width:18px;padding:2px 5px;margin-right:4px;border:1px solid #d5dbe5;border-radius:5px;font:600 11px/1.2 " + F + ";text-align:center;background:#f6f8fb}",
      "@media " + PHONE + "{.rcm-so-box{margin:0;width:100%;height:100%;max-height:none;border-radius:0;animation:none}",
      ".rcm-so-top{padding:8px 10px 8px 14px;padding-top:max(8px,env(safe-area-inset-top))}.rcm-so-foot{display:none}",
      ".rcm-so-res{padding-bottom:max(16px,env(safe-area-inset-bottom))}.rcm-so-d{white-space:normal;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}}",
      // dark and Dim
      "html[data-theme=dark] .rcm-so-box{background:#1a2535;color:#e8eaf0;box-shadow:0 30px 70px rgba(0,0,0,.6)}",
      "html[data-theme=dark] .rcm-so-top,html[data-theme=dark] .rcm-so-foot{border-color:#2e3b50}",
      "html[data-theme=dark] .rcm-so-top>svg{color:#7fd3d8}",
      "html[data-theme=dark] .rcm-so-in::placeholder{color:#9ba6b8}",
      "html[data-theme=dark] .rcm-so-x{border-color:#3a4860;color:#cfd6e2}html[data-theme=dark] .rcm-so-x:hover{background:#243248}",
      "html[data-theme=dark] .rcm-so-gh{color:#cfd6e2}html[data-theme=dark] .rcm-so-gh span{color:#9ba6b8}",
      "html[data-theme=dark] .rcm-so-t{color:#e8eaf0}html[data-theme=dark] .rcm-so-d,html[data-theme=dark] .rcm-so-msg{color:#b4bfcf}",
      "html[data-theme=dark] .rcm-so a.rcm-so-r:hover,html[data-theme=dark] .rcm-so a.rcm-so-r.sel{background:#22344a;border-color:#335070}",
      "html[data-theme=dark] .rcm-so mark{background:#6b5310;color:#fff}",
      "html[data-theme=dark] .rcm-so-more{color:#7fd3d8}",
      "html[data-theme=dark] .rcm-so a.rcm-so-chip{border-color:#3a4860;color:#e8eaf0}html[data-theme=dark] .rcm-so a.rcm-so-chip:hover,html[data-theme=dark] .rcm-so a.rcm-so-chip.sel{background:#22344a;border-color:#4d7a8c}",
      "html[data-theme=dark] .rcm-so-foot{color:#9ba6b8}html[data-theme=dark] .rcm-so-foot kbd{background:#243248;border-color:#3a4860}",
      "@media (prefers-reduced-motion:reduce){.rcm-so-box,.rcm-so-scrim{animation:none!important}}",
      "html[data-shade=epaper] .rcm-so-box,html[data-shade=epaper] .rcm-so-scrim{animation:none!important}"
    ].join("");
    (document.head || header).appendChild(st);

    // place the button: end of the category bar on wide screens, in the header beside Menu on phones
    var pmq = window.matchMedia ? window.matchMedia(PHONE) : null;
    function place() {
      var phone = pmq ? pmq.matches : false;
      var host = (!phone && dnav.parentNode) ? dnav : header;
      if (sb.parentNode !== host) host.appendChild(sb);
    }
    place();
    if (pmq) { if (pmq.addEventListener) pmq.addEventListener("change", place); else if (pmq.addListener) pmq.addListener(place); }

    var COLORS = { guides: "#7c5cc4", handouts: "#b8860b", tools: "#c2410c", videos: "#1a6b72", drugs: "#be185d",
      academy: "#0e7490", journal: "#6b46c1", pages: "#1f3864" };
    var LIMIT = { drugs: 5, academy: 4 };
    var QUICK = [["Guides", "/guides/", "guides"], ["Handouts & Booklets", "/downloads/", "handouts"], ["Calculators", "/guides/calculators", "tools"],
      ["Drug Reference", "/drugs/", "drugs"], ["How-to videos", "/watch/", "videos"], ["Academy", "/academy/", "academy"], ["Journal Club", "/journal-club/", "journal"]];
    var ov = null, inp, res, data = null, loading = null, items = [], sel = -1, lastFocus = null, expanded = {}, rq = 0;

    function fold(s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[’']/g, ""); }
    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
    function load() {
      if (data || loading) return loading;
      loading = fetch("/data/site-search.json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
        data = { g: j.g, r: j.r.map(function (r) { return { g: r[0], t: r[1], u: r[2], d: r[3], tf: fold(r[1]), df: fold(r[3]), kf: fold(r[4]) }; }) };
        return data;
      }).catch(function () { loading = null; throw 0; });
      return loading;
    }
    function build() {
      ov = document.createElement("div");
      ov.className = "rcm-so";
      ov.setAttribute("role", "dialog");
      ov.setAttribute("aria-modal", "true");
      ov.setAttribute("aria-label", "Search Renal Care Matters");
      ov.innerHTML = '<div class="rcm-so-scrim"></div><div class="rcm-so-box"><div class="rcm-so-top">' + GLASS +
        '<input class="rcm-so-in" type="search" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="go" ' +
        'placeholder="Search guides, tools, drugs…" aria-label="Search the site" role="combobox" aria-expanded="true" aria-controls="rcm-so-res" aria-autocomplete="list">' +
        '<button type="button" class="rcm-so-x">' + (window.matchMedia && matchMedia(PHONE).matches ? "Cancel" : "Esc") + '</button></div>' +
        '<div class="rcm-so-res" id="rcm-so-res" role="listbox" aria-label="Results"></div>' +
        '<div class="rcm-so-foot"><span><kbd>↑</kbd><kbd>↓</kbd>to move</span><span><kbd>Enter</kbd>to open</span><span><kbd>Esc</kbd>to close</span></div></div>';
      document.body.appendChild(ov);
      inp = ov.querySelector(".rcm-so-in");
      res = ov.querySelector(".rcm-so-res");
      ov.querySelector(".rcm-so-scrim").addEventListener("click", close);
      ov.querySelector(".rcm-so-x").addEventListener("click", close);
      var t = 0;
      inp.addEventListener("input", function () { expanded = {}; clearTimeout(t); t = setTimeout(run, 60); });
      inp.addEventListener("keydown", function (e) {
        if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); move(e.key === "ArrowDown" ? 1 : -1); }
        else if (e.key === "Enter") { var a = items[sel >= 0 ? sel : 0]; if (a) { e.preventDefault(); go(a, e); } }
      });
      ov.addEventListener("keydown", function (e) {
        if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); close(); }
        else if (e.key === "Tab") {   // keep focus inside the dialog
          var f = ov.querySelectorAll("input,button,a[href]"), first = f[0], last = f[f.length - 1];
          if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
          else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
        }
      });
      res.addEventListener("mousemove", function (e) { var a = e.target.closest("a"); if (a) { var i = items.indexOf(a); if (i >= 0 && i !== sel) mark(i); } });
      res.addEventListener("click", function (e) {
        var m = e.target.closest(".rcm-so-more");
        if (m) { expanded[m.getAttribute("data-g")] = 1; run(); inp.focus({ preventScroll: true }); return; }
        if (e.target.closest("a")) remember();
      });
    }
    function go(a, e) {
      remember();
      if (e && (e.metaKey || e.ctrlKey) || a.target === "_blank") window.open(a.href, "_blank", "noopener"); else location.href = a.href;
    }
    function remember() { try { var q = inp.value.trim(); if (q) sessionStorage.setItem("rcm-sq", q); } catch (x) {} }
    function mark(i) {
      if (items[sel]) { items[sel].classList.remove("sel"); items[sel].removeAttribute("aria-selected"); }
      sel = i;
      if (items[sel]) {
        items[sel].classList.add("sel"); items[sel].setAttribute("aria-selected", "true");
        inp.setAttribute("aria-activedescendant", items[sel].id);
        items[sel].scrollIntoView({ block: "nearest" });
      } else inp.removeAttribute("aria-activedescendant");
    }
    function move(d) { if (!items.length) return; mark(sel < 0 ? (d > 0 ? 0 : items.length - 1) : (sel + d + items.length) % items.length); }
    function hl(t, toks) {
      var out = esc(t);
      if (!toks.length) return out;
      var re = new RegExp("(^|[^a-z0-9])(" + toks.map(function (w) { return w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }).join("|") + ")", "gi");
      // highlight on the plain title only when accents do not shift positions
      if (fold(t).length !== t.toLowerCase().length) return out;
      return out.replace(re, "$1<mark>$2</mark>");
    }
    function score(r, toks, q) {
      var s = 0;
      for (var i = 0; i < toks.length; i++) {
        var w = toks[i], wb = new RegExp("(^|[^a-z0-9])" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
        if (wb.test(r.tf)) s += r.tf.indexOf(w) === 0 ? 30 : 20;
        else if (r.tf.indexOf(w) >= 0) s += 9;
        else if (wb.test(r.kf)) s += 6;
        else if (wb.test(r.df)) s += 5;
        else if (w.length > 3 && (r.kf.indexOf(w) >= 0 || r.df.indexOf(w) >= 0)) s += 2;
        else return 0;
      }
      if (r.tf === q) s += 1000; else if (r.tf.indexOf(q) === 0) s += 10; else if (toks.length > 1 && r.tf.indexOf(q) >= 0) s += 8;
      return s - Math.min(r.tf.length, 120) / 60;
    }
    function quick() {
      var h = '<div class="rcm-so-gh">Jump to</div><div class="rcm-so-chips">';
      QUICK.forEach(function (q, i) { h += '<a class="rcm-so-chip" id="rcm-so-o' + i + '" role="option" href="' + q[1] + '" style="--c:' + COLORS[q[2]] + '"><i></i>' + esc(q[0]) + '</a>'; });
      h += '</div><p class="rcm-so-msg">Type a topic, medicine, tool or handout, for example <em>potassium</em>, <em>metformin</em>, <em>eGFR</em> or <em>transplant</em>.</p>';
      return h;
    }
    function run() {
      var raw = inp.value.trim(), q = fold(raw).replace(/\s+/g, " ");
      sel = -1; inp.removeAttribute("aria-activedescendant");
      if (!q) { res.innerHTML = quick(); items = Array.prototype.slice.call(res.querySelectorAll("a")); return; }
      if (!data) {
        res.innerHTML = '<p class="rcm-so-msg">Loading the search index…</p>';
        var my = ++rq;
        load().then(function () { if (my === rq) run(); }, function () { res.innerHTML = '<p class="rcm-so-msg">Search could not load. Check your connection and try again.</p>'; });
        return;
      }
      var toks = q.split(" ").filter(function (w, i, a) { return w && a.indexOf(w) === i; });
      var by = {};
      data.r.forEach(function (r) { var s = score(r, toks, q); if (s > 0) (by[r.g] = by[r.g] || []).push([s, r]); });
      var groups = Object.keys(by).map(function (g) { by[g].sort(function (a, b) { return b[0] - a[0]; }); return [+g, by[g]]; });
      // fixed group order (Guides, Handouts, Tools, Videos ...), except that a group holding an exact title match comes first
      groups.sort(function (a, b) { return (b[1][0][0] >= 1000) - (a[1][0][0] >= 1000) || a[0] - b[0]; });
      if (!groups.length) {
        res.innerHTML = '<p class="rcm-so-msg">No results for “' + esc(raw) + '”. Try a shorter word or another spelling.</p>' + quick().replace(/<p class="rcm-so-msg">[\s\S]*$/, "");
        items = Array.prototype.slice.call(res.querySelectorAll("a"));
        return;
      }
      var h = "", n = 0;
      groups.forEach(function (gr) {
        var gid = data.g[gr[0]][0], label = data.g[gr[0]][1], list = gr[1], lim = expanded[gid] ? 60 : (LIMIT[gid] || 5);
        h += '<div class="rcm-so-gh" style="--c:' + (COLORS[gid] || "#1f3864") + '"><i></i>' + esc(label) + ' <span>' + list.length + '</span></div>';
        list.slice(0, lim).forEach(function (x) {
          var r = x[1], ext = /\.pdf($|[?#])/i.test(r.u);
          h += '<a class="rcm-so-r" role="option" id="rcm-so-o' + (n++) + '" href="' + esc(r.u) + '"' + (ext ? ' target="_blank" rel="noopener"' : "") + '>' +
            '<span class="rcm-so-t">' + hl(r.t, toks) + (ext ? ' <small>(PDF)</small>' : "") + '</span>' + (r.d ? '<span class="rcm-so-d">' + esc(r.d) + '</span>' : "") + '</a>';
        });
        if (list.length > lim) h += '<button type="button" class="rcm-so-more" data-g="' + gid + '">Show ' + (Math.min(list.length, 60) - lim) + ' more ' + esc(label.toLowerCase()) + '</button>';
      });
      res.innerHTML = h;
      res.scrollTop = 0;
      items = Array.prototype.slice.call(res.querySelectorAll("a"));
      mark(0);
    }
    function open(prefill) {
      if (!ov) build();
      if (ov.classList.contains("on")) { inp.focus(); return; }
      lastFocus = document.activeElement;
      if (header.classList.contains("rcm-open")) setOpen(false);
      openD(null);
      ov.classList.add("on");
      sb.setAttribute("aria-expanded", "true");
      document.documentElement.style.overflow = "hidden";
      if (typeof prefill === "string") inp.value = prefill;
      else if (!inp.value) { try { inp.value = sessionStorage.getItem("rcm-sq") || ""; } catch (x) {} }
      inp.focus();
      inp.select();
      run();
      load().catch(function () {});
    }
    function close() {
      if (!ov || !ov.classList.contains("on")) return;
      ov.classList.remove("on");
      sb.setAttribute("aria-expanded", "false");
      document.documentElement.style.overflow = "";
      if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true }); else sb.focus({ preventScroll: true });
    }
    sb.addEventListener("click", function (e) { e.stopPropagation(); open(); });
    // warm the index when the pointer heads for the button
    sb.addEventListener("pointerenter", function () { load() && load().catch(function () {}); });
    // window, not document: page-level search boxes listen on document and run first; they keep "/" when they take it
    window.addEventListener("keydown", function (e) {
      if (e.defaultPrevented || e.altKey) return;
      var k = e.key, typing = e.target && e.target.closest && e.target.closest('input,textarea,select,[contenteditable=""],[contenteditable="true"]');
      if ((k === "k" || k === "K") && (e.metaKey || e.ctrlKey) && !e.shiftKey) { e.preventDefault(); if (ov && ov.classList.contains("on")) close(); else open(); }
      else if (k === "/" && !typing && !e.metaKey && !e.ctrlKey) { e.preventDefault(); open(); }
    });
    window.addEventListener("pageshow", function (e) { if (e.persisted) close(); });
    window.rcmSearch = { open: open, close: close };
  })();

  // "New" marks for What's new (Nov 30 2026): one small JSON per session (sessionStorage), compared with the last update the
  // visitor has seen (localStorage, set on the /updates page); shown for 30 days after an update.
  function markNew(info) {
    if (!info || !info.latest) return;
    var seen = ""; try { seen = localStorage.getItem("rcm-updates-seen") || ""; } catch (e) {}
    if (keyOf(location.href) === "updates") { try { localStorage.setItem("rcm-updates-seen", info.latest); } catch (e) {} return; }
    var age = (Date.now() - Date.parse(info.latest + "T00:00:00+08:00")) / 864e5;
    if (!(info.latest > seen) || age > 30) return;
    var st = document.createElement("style");
    st.textContent = ".rsn-card.rcm-new .rsn-nl:after{content:'New';margin-left:7px;padding:2px 7px;border-radius:999px;background:#e3c26a;color:#1f2a44;" +
      "font:800 10px/1.4 " + F + ";letter-spacing:.04em;vertical-align:2px}" +
      ".rcm-dt.rcm-new span:after{content:'';display:inline-block;width:7px;height:7px;margin-left:6px;border-radius:50%;background:#e3c26a;vertical-align:2px}";
    document.head.appendChild(st);
    Array.prototype.forEach.call(document.querySelectorAll("a.rsn-card"), function (a) { if (keyOf(a.href) === "updates") a.classList.add("rcm-new"); });
    Array.prototype.forEach.call(document.querySelectorAll(".rcm-dg"), function (w) { if (w.querySelector("a.rsn-card.rcm-new")) w.querySelector(".rcm-dt").classList.add("rcm-new"); });
  }
  var cached = null; try { cached = JSON.parse(sessionStorage.getItem("rcm-upd") || "null"); } catch (e) {}
  if (cached) markNew(cached);
  else if (window.fetch) {
    var go = function () {
      fetch("/updates-latest.json", { cache: "no-cache" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
        if (!j) return; try { sessionStorage.setItem("rcm-upd", JSON.stringify(j)); } catch (e) {} markNew(j);
      }).catch(function () {});
    };
    if (window.requestIdleCallback) requestIdleCallback(go, { timeout: 4000 }); else setTimeout(go, 2500);
  }
  // Navigation aids (Dr. Rivero, Dec 8 2026): breadcrumb style (pre-paint: the trail is in the page HTML, written by
  // tools/nav/build_nav_aids.py), then assets/nav-aids.js (recently viewed + saved pages, reading progress, section list
  // and "Jump to", "Keep going", phone tab bar). patch_site_nav.py writes the fingerprinted name in place of nav-aids.854ddb3d4f.js.
  (function () {
    var s = document.createElement("style");
    s.id = "rcm-crumbs-css";
    s.textContent = ".rcm-crumbs{display:flex;flex-wrap:wrap;align-items:center;gap:2px 7px;margin:0 0 12px;font:600 13px/1.5 Manrope,system-ui,sans-serif;color:#4a5568}" +
      ".rcm-crumbs a{display:inline-flex;align-items:center;min-height:24px;min-width:24px;color:#1a5d63;text-decoration:none;border-bottom:1px solid transparent}.rcm-crumbs a:hover{border-bottom-color:currentColor}" +
      ".rcm-crumbs a:focus-visible{outline:2px solid #1a6b72;outline-offset:2px;border-radius:3px}.rcm-crumbs span{color:#7a8597}" +
      "html[data-theme~=dark] .rcm-crumbs{color:#c3cbd8}html[data-theme~=dark] .rcm-crumbs a{color:#8fd3d8}html[data-theme~=dark] .rcm-crumbs span{color:#8a96a8}" +
      ".md-hero .rcm-crumbs,.hero-dark .rcm-crumbs{color:rgba(255,255,255,.82)}.md-hero .rcm-crumbs a,.hero-dark .rcm-crumbs a{color:#bfe6e9}" +
      "@media (max-width:640px){.rcm-crumbs{font-size:12.5px;gap:4px 8px}.rcm-crumbs a{display:inline-block;line-height:28px;min-height:28px;max-width:46vw;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}@media print{.rcm-crumbs{display:none}}";
    document.head.appendChild(s);
    var n = document.createElement("script");
    n.src = "/assets/nav-aids.854ddb3d4f.js";
    n.defer = true;
    document.head.appendChild(n);
  })();
  // Hanging quote marks (Dr. Rivero's design checklist, Dec 12 2026): an opening quote at the start of a left-aligned
  // quote, paragraph, list item or caption is wrapped in .rcm-hq, which hangs it just outside the text edge (frameCss).
  // Each language span of a translated block is handled, so switching language keeps the hang. Runs once after parsing.
  (function () {
    var Q = /^[\u201C\u2018"'\u00AB]/;
    var SEL = "blockquote,q,p,li,figcaption,dd,.pull-quote,.quote-block,.axq-quote,.author-quote,.dec-quote,.myth-claim,.script-line";
    function firstText(el) {
      var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), t;
      while ((t = w.nextNode())) { if (/\S/.test(t.nodeValue)) return t; }
      return null;
    }
    function atStart(t, start) {               // only blank text before the quote, through inline wrappers
      for (var n = t; n && n !== start; n = n.parentNode) {
        for (var ps = n.previousSibling; ps; ps = ps.previousSibling) {
          if (ps.nodeType !== 3 || /\S/.test(ps.nodeValue)) return false;
        }
        if (n !== t && n.nodeType === 1 && !/^inline/.test(getComputedStyle(n).display)) return false;
      }
      return true;
    }
    function hang(start) {
      if (!Q.test((start.textContent || "").replace(/^\s+/, ""))) return;
      var t = firstText(start);
      if (!t) return;
      var v = t.nodeValue, i = v.search(/\S/), p = t.parentNode;
      if (!Q.test(v.charAt(i)) || p.classList.contains("rcm-hq") || p.closest("button,a,label,.site-header,nav,header,code,pre,svg")) return;
      if (!atStart(t, start)) return;
      var al = getComputedStyle(start).textAlign;
      if (al === "center" || al === "right" || al === "end") return;
      var span = document.createElement("span");
      span.className = "rcm-hq";
      span.textContent = v.charAt(i);
      t.nodeValue = v.slice(i + 1);
      p.insertBefore(span, t);
    }
    function run() {
      var els = document.querySelectorAll(SEL), k, el, langs, j;
      for (k = 0; k < els.length; k++) {
        el = els[k];
        if (el.querySelector(SEL)) continue;
        langs = el.querySelectorAll(":scope > [data-lang]");
        if (langs.length) { for (j = 0; j < langs.length; j++) hang(langs[j]); }
        else hang(el);
      }
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
  })();
  /* Site footer (Jan 1 2027, William chose option A, "Match the homepage"): every page except the homepage and /why-free gets the
     homepage's footer: logo, education note, site links, social links. It fills the page's own <footer> in place, so scripts that look
     for .guide-footer / .w-foot still find it. A page's own note (Drug Reference data sources, guide disclaimers, Atlas licenses) is moved,
     not copied, to the top, so language switches keep working; only the old copyright / Terms line is dropped. Replaces the
     "Follow us" line of Dec 30 2026. */
  (function () {
    var SITE = [["About", "/about"], ["Why it\u2019s free", "/why-free"], ["Feedback", "/review"], ["What visitors say", "/visitor-reviews"],
      ["What\u2019s new", "/updates"], ["Help", "/help"], ["Terms of use", "/terms"], ["Privacy", "/privacy"]];
    // brand marks: simple-icons (CC0)
    var SOCIAL = [
      ["YouTube", "https://www.youtube.com/@RenalCareMatters", "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"],
      ["Facebook", "https://www.facebook.com/renalcarematters", "M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"],
      ["TikTok", "https://www.tiktok.com/@renalcarematters", "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"],
      ["LinkedIn", "https://www.linkedin.com/company/renalcarematters/", "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"],
      ["Instagram", "https://www.instagram.com/myrenalcarematters/", "M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"]
    ];
    var P = "html:not(#rcx1):not(#rcx2):not(#rcx3) body>footer.rcm-ft";
    var CSS = [
      P + "{display:block!important;box-sizing:border-box!important;position:relative;clear:both;width:auto!important;max-width:none!important;margin:56px 0 0!important;padding:48px max(72px,var(--rc-edge,48px)) 28px max(20px,var(--rc-edge,48px))!important;" +
        "background:#051923!important;box-shadow:0 40px 0 #051923!important;border:0!important;border-radius:0!important;font:400 15px/1.6 Manrope,system-ui,sans-serif!important;letter-spacing:normal!important;color:#c9dbe0!important;text-align:left!important}",
      P + ".ft-flush{margin-top:0!important}",
      P + " *{box-sizing:border-box}",
      P + " :is(p,div,span,strong,em,small,li){color:inherit!important;text-align:left!important;letter-spacing:normal!important;text-transform:none!important}",
      P + " p{margin:0!important;padding:0!important;max-width:52ch!important;font:inherit!important;border:0!important;background:none!important}",
      P + " .ft-note{margin:0 0 32px!important;padding:0 0 24px!important;border-bottom:1px solid rgba(190,220,225,.2)!important;font-size:14px!important;display:grid;gap:12px}",
      P + " .ft-note>*{max-width:96ch!important;margin:0!important;padding:0!important;border:0!important;font-size:14px!important;line-height:1.6!important}",
      P + " a{color:#f2f8f8!important;text-underline-offset:4px;text-decoration:underline!important}",
      P + " a:hover{color:#edcb79!important}",
      P + " a:focus-visible{outline:2px solid #edcb79!important;outline-offset:3px;border-radius:4px}",
      P + " .ft-top{display:grid;grid-template-columns:1.25fr 1fr .5fr;gap:32px 56px}",
      P + " .ft-logo{display:inline-block}",
      P + " .ft-logo img{display:block;width:220px!important;height:auto!important;max-width:100%;margin:0!important;padding:0!important;background:none!important;border:0!important;border-radius:0!important;box-shadow:none!important;filter:none!important}",
      P + " .ft-dis{margin-top:16px!important;font-size:14px!important}",
      P + " nav{display:block!important;position:static!important;background:none!important;border:0!important;padding:0!important;margin:0!important;height:auto!important}",
      P + " ul{list-style:none!important;margin:0!important;padding:0!important}",
      P + " li{display:block!important;margin:0!important;padding:0!important;font:inherit!important}",
      P + " li::before{content:none!important}",
      P + " .ft-two{display:grid;grid-template-columns:1fr 1fr;gap:0 28px}",
      P + " li a{display:inline-flex!important;align-items:center;gap:10px;min-height:36px;font-weight:500!important;text-decoration:none!important}",
      P + " li a:hover{text-decoration:underline!important}",
      P + " li svg{width:18px;height:18px;flex:none;fill:currentColor}",
      P + " .ft-end{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 32px;margin-top:32px!important;padding-top:18px!important;border-top:1px solid rgba(190,220,225,.2)!important;font-size:14px!important}",
      "@media(max-width:900px){" + P + " .ft-top{grid-template-columns:1fr 1fr}" + P + " .ft-top>div{grid-column:1/-1}}",
      "@media(max-width:640px){" + P + "{margin-top:40px!important;padding:36px 20px 28px!important}" + P + " .ft-top{grid-template-columns:1fr;gap:24px}" +
        P + " li a{min-height:44px}" + P + " nav ul{display:grid;grid-template-columns:1fr 1fr;gap:0 28px}" + P + " .ft-end{flex-direction:column}}",
      "@media print{" + P + "{background:none!important;box-shadow:none!important;color:#000!important;margin-top:16px!important;padding:8px 0 0!important}" + P + " a{color:#000!important}" +
        P + " :is(.ft-top,.ft-tag){display:none!important}" + P + " :is(.ft-note,.ft-end){margin:0!important;padding:4px 0!important;border:0!important}}"
    ].join("\n");
    function esc(t) { return t.replace(/&/g, "&amp;").replace(/"/g, "&quot;"); }
    function list(items, cls) {
      return '<ul' + (cls ? ' class="' + cls + '"' : "") + ">" + items.map(function (x) {
        return '<li><a href="' + x[1] + '"' + (x[2] ? ' target="_blank" rel="noopener"' : "") + ">" +
          (x[2] ? '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + x[2] + '"/></svg>' : "") + "<span>" + esc(x[0]) + "</span></a></li>";
      }).join("") + "</ul>";
    }
    // cut everything from the copyright sign on; what is left is the page's own note
    function cutCredit(el) {
      var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), t, n, i;
      while ((t = w.nextNode())) {
        if ((i = t.nodeValue.indexOf("\u00a9")) < 0) continue;
        t.nodeValue = t.nodeValue.slice(0, i);
        for (n = t; n && n !== el; n = n.parentNode) while (n.nextSibling) n.nextSibling.remove();
        return;
      }
    }
    function run() {
      if (/^\/(about\/)?why-free/.test(location.pathname) || document.querySelector(".rcm-ft,footer.ocean-legal")) return;
      var all = document.querySelectorAll("body>footer"), f = all[all.length - 1], top;
      if (!f) {   // about a dozen pages have an unclosed block above the footer, which swallows it: lift the footer out
        all = document.querySelectorAll("footer.guide-footer"); f = top = all[all.length - 1];
        if (!f) return;
        while (top.parentNode !== document.body) top = top.parentNode;
        top.after(f);
      }
      var keep = [], src = f.querySelector(":scope>.footer-inner") || f;
      if (!/^\/(about|renal-arcade)(\.html)?$/.test(location.pathname)) [].slice.call(f.children).concat(src === f ? [] : [].slice.call(src.children)).forEach(function (el) {
        if (el === src || /^(IMG|A|SCRIPT|STYLE|BR|BUTTON)$/.test(el.tagName)) return;
        cutCredit(el);
        if (el.textContent.replace(/\s+/g, " ").trim().length > 12) keep.push(el);
      });
      var tl = /^(tl|fil)/.test(document.documentElement.lang || ""), own = keep.map(function (e) { return e.textContent; }).join(" ");
      var site = SITE.map(function (x) { return tl && x[1] === "/terms" ? ["Mga tuntunin sa paggamit", x[1]] : x; });
      // a page with its own medical disclaimer does not repeat the general one
      var dis = /not a substitute|not replace|not constitute medical advice/i.test(own) ? "" : '<p class="ft-dis">' + (tl ?
        "Para sa edukasyon ang library na ito at hindi kapalit ng payo ng doktor. Kumonsulta sa inyong doktor tungkol sa inyong pangangalaga." :
        "This library is for education and does not replace professional medical advice. Consult your own clinician about your care.") + "</p>";
      var st = document.createElement("style"); st.id = "rcm-ft-css"; st.textContent = CSS; document.head.appendChild(st);
      if (/^\/(about|renal-arcade)(\.html)?$/.test(location.pathname)) f.classList.add("ft-flush");   // dark pages: no gap above
      f.textContent = ""; f.removeAttribute("style"); f.classList.add("rcm-ft");
      if (keep.length) {
        var note = document.createElement("div"); note.className = "ft-note";
        keep.forEach(function (e) { e.removeAttribute("style"); note.appendChild(e); });
        f.appendChild(note);
      }
      f.insertAdjacentHTML("beforeend", '<div class="ft-top"><div><a class="ft-logo" href="/"><img src="/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" width="220" height="49" loading="lazy" alt="Renal Care Matters, home"></a>' + dis +
        '</div><nav aria-label="Site information">' + list(site, "ft-two") + '</nav><nav aria-label="Follow us">' + list(SOCIAL) + "</nav></div>" +
        '<div class="ft-end"><span>\u00a9 ' + new Date().getFullYear() + ' Renal Care Matters</span><span class="ft-tag">Less uncertainty. More understanding.</span></div>');
    }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", run); else run();
  })();
})();

/* Cookie-free usage events (Dec 18 2026, Dr. Rivero said "implement" to the analytics growth plan, action 1).
   Counts only: event name, a short label and the page path, per day, in D1 (functions/api/ev.js). No cookies,
   no IDs, no IP address stored. Skipped for automated browsers, Do Not Track / Global Privacy Control, and
   anywhere but the live site. Events: land (first page of a visit + its source), nav (internal link between
   page types, e.g. guide>calc), tool (first Calculate/Check press on a page), handout (PDF or download
   link), share (share bar), install (app installed). Results: GET /api/ev/admin with the reviews admin key. */
(function () {
  try {
    if (location.hostname !== "renalcarematters.com") return;
    var n = navigator;
    if (n.webdriver || /bot|crawl|spider|headless|lighthouse|preview/i.test(n.userAgent || "")) return;
    if (n.globalPrivacyControl || n.doNotTrack === "1" || window.doNotTrack === "1") return;
  } catch (e) { return; }
  var path = location.pathname.replace(/\.html$/, "").replace(/\/index$/, "/");
  function send(ev, label) {
    var body = JSON.stringify({ e: ev, l: String(label || "").slice(0, 80), p: path.slice(0, 160) });
    try {
      if (navigator.sendBeacon && navigator.sendBeacon("/api/ev", new Blob([body], { type: "application/json" }))) return;
      fetch("/api/ev", { method: "POST", body: body, keepalive: true, headers: { "content-type": "application/json" } });
    } catch (e) {}
  }
  function kind(pth) {
    if (/^\/guides\/calc-|^\/guides\/calculators|ckd-dri-calculator/.test(pth)) return "calc";
    if (/^\/drugs\/(rx-check|interactions|med-scheduler|scpwd-calculator|offline)/.test(pth)) return "tool";
    if (/^\/guides\/(lab-interpreter|symptom-checker|nutrition|recipe-analyzer|food-label)/.test(pth) || /^\/(cibus|kidney-care|nutrition-tools)/.test(pth)) return "tool";
    if (/^\/downloads\/|^\/handouts\//.test(pth) || /\.pdf$/i.test(pth)) return "handout";
    if (/^\/drugs\//.test(pth)) return "drug";
    if (/^\/academy\//.test(pth)) return "academy";
    if (/^\/guides\//.test(pth)) return "guide";
    if (pth === "/" ) return "home";
    return "other";
  }
  var here = kind(path);
  try {
    if (!sessionStorage.getItem("rcm-ev-land")) {
      sessionStorage.setItem("rcm-ev-land", "1");
      var q = new URLSearchParams(location.search), src = q.get("utm_source"), r = document.referrer || "";
      if (!src) {
        src = !r ? "direct" : /google\./.test(r) ? "google" : /bing\.|duckduckgo\.|yahoo\./.test(r) ? "search-other"
          : /facebook\.|fb\.|messenger\./.test(r) ? "facebook" : /renalcarematters\.com/.test(r) ? "internal" : "other";
      }
      var camp = q.get("utm_campaign");
      send("land", src + (camp ? ":" + camp : ""));
    }
  } catch (e) {}
  var toolSent = false;
  document.addEventListener("click", function (e) {
    var t = e.target && e.target.closest ? e.target.closest("a,button,input[type=button],input[type=submit]") : null;
    if (!t) return;
    if (t.closest(".rcm-share")) { send("share", (t.getAttribute("aria-label") || t.textContent || "").trim().split(/\s+/)[0]); return; }
    if (t.tagName === "A") {
      var h = t.getAttribute("href") || "", u;
      try { u = new URL(h, location.href); } catch (x) { return; }
      if (u.host !== location.host) return;
      var to = u.pathname.replace(/\.html$/, "");
      if (t.hasAttribute("download") || /\.pdf$/i.test(to)) { send("handout", to.split("/").pop()); return; }
      var k = kind(to);
      if (to !== path && k !== "other") send("nav", here + ">" + k);
      return;
    }
    if (!toolSent && (here === "calc" || here === "tool") && /calculat|compute|check|analy[sz]e|interpret|generate|schedule|scan/i.test(t.textContent || t.value || "")) {
      toolSent = true; send("tool", (t.textContent || t.value || "").trim().slice(0, 40));
    }
  }, true);
  window.addEventListener("appinstalled", function () { send("install", here); });
})();
